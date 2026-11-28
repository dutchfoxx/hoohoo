#!/usr/bin/env python3
"""Download Images bank pictures, compress to WebP, and rewrite paths under /images/."""

from __future__ import annotations

import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from io import BytesIO
from pathlib import Path

from PIL import Image

from commons_media import download_bytes, search_filename, wiki_lead_bytes
from image_overrides import COMMONS_FILES

ROOT = Path(__file__).resolve().parents[1]
BANK = Path(__file__).resolve().parent / "bank" / "images.json"
OUT = ROOT / "public" / "images"

TOPIC_DIR = {
    "People": "people",
    "Landmarks": "landmarks",
    "Animals": "animals",
    "Flags": "flags",
    "Art pieces": "art",
    "Brands": "brands",
    "Languages": "languages",
}

MAX_WIDTH = {
    "Flags": 320,
    "People": 800,
    "Landmarks": 800,
    "Animals": 800,
    "Art pieces": 800,
    "Brands": 256,
}
WEBP_QUALITY = 82
BRAND_ICON_SIZE = 256
BRAND_ICON_PAD = 0.18
SIMPLE_ICONS_UA = "whos-the-hoohoo/1.0 (quiz brand icons)"


def local_path(item: dict) -> Path | None:
    topic = item.get("topic", "")
    folder = TOPIC_DIR.get(topic)
    if not folder:
        return None
    family = str(item.get("family", ""))
    parts = family.split(":")
    slug = parts[-1] if len(parts) >= 3 else "unknown"
    return OUT / folder / f"{slug}.webp"


def public_path(path: Path) -> str:
    rel = path.relative_to(ROOT / "public")
    return f"/{rel.as_posix()}"


def commons_filename_from_url(url: str) -> str | None:
    if "Special:FilePath/" not in url:
        return None
    encoded = url.split("Special:FilePath/", 1)[1].split("?", 1)[0]
    return urllib.parse.unquote(encoded)


def resolve_commons_file(item: dict) -> str:
    family = str(item.get("family", ""))
    if family in COMMONS_FILES:
        return COMMONS_FILES[family]

    image = str(item.get("image", "")).strip()
    from_url = commons_filename_from_url(image) if image.startswith("http") else None
    if from_url:
        return from_url

    raise RuntimeError(f"no Commons filename for {family!r}")


def fetch_item_bytes(item: dict) -> bytes:
    topic = item.get("topic", "")
    width = MAX_WIDTH.get(topic, 800)
    family = str(item.get("family", ""))
    candidates: list[str] = []
    if family in COMMONS_FILES:
        candidates.append(COMMONS_FILES[family])
    image = str(item.get("image", "")).strip()
    from_url = commons_filename_from_url(image)
    if from_url and from_url not in candidates:
        candidates.append(from_url)
    alt = str(item.get("imageAlt", "")).strip()
    if alt:
        candidates.append(alt)
    candidates.append(str(item.get("answers", [""])[0]))

    last_error: Exception | None = None
    seen: set[str] = set()
    for candidate in candidates:
        text = candidate.strip()
        if not text or text in seen:
            continue
        seen.add(text)
        try:
            return download_bytes(text, max_width=width)
        except (FileNotFoundError, RuntimeError, OSError) as error:
            last_error = error
            if not text.endswith((".jpg", ".png", ".jpeg", ".svg", ".webp")):
                hit = search_filename(text)
                if hit and hit not in seen:
                    seen.add(hit)
                    try:
                        return download_bytes(hit, max_width=width)
                    except (FileNotFoundError, RuntimeError, OSError) as nested:
                        last_error = nested
    raise RuntimeError(last_error or "download failed")


def _hex_luminance(hex_color: str) -> float:
    value = hex_color.removeprefix("#")
    red = int(value[0:2], 16)
    green = int(value[2:4], 16)
    blue = int(value[4:6], 16)
    return (0.2126 * red + 0.7152 * green + 0.0722 * blue) / 255


def _download_url(url: str) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": SIMPLE_ICONS_UA})
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read()


def _svg_to_png(svg: str, size: int) -> Image.Image:
    try:
        import cairosvg
    except ImportError as error:
        raise RuntimeError("cairosvg is required to render brand icons") from error
    png = cairosvg.svg2png(bytestring=svg.encode("utf-8"), output_width=size, output_height=size)
    return Image.open(BytesIO(png)).convert("RGBA")


def _square_on_white(image: Image.Image, size: int = BRAND_ICON_SIZE, pad: float = BRAND_ICON_PAD) -> Image.Image:
    image = image.convert("RGBA")
    bbox = image.getbbox()
    if bbox:
        image = image.crop(bbox)
    inner = max(1, int(size * (1 - 2 * pad)))
    image.thumbnail((inner, inner), Image.Resampling.LANCZOS)
    canvas = Image.new("RGBA", (size, size), (255, 255, 255, 255))
    x = (size - image.width) // 2
    y = (size - image.height) // 2
    canvas.alpha_composite(image, (x, y))
    return canvas.convert("RGB")


def render_simple_icon(slug: str, version: str, hex_color: str) -> Image.Image:
    url = f"https://cdn.jsdelivr.net/npm/simple-icons@{version}/icons/{slug}.svg"
    try:
        svg = _download_url(url).decode("utf-8")
    except urllib.error.HTTPError as error:
        raise RuntimeError(f"Simple Icons {slug}@{version}: HTTP {error.code}") from error
    svg = re.sub(r"<title>[^<]*</title>", "", svg)
    fill = hex_color.removeprefix("#").upper()
    if _hex_luminance(fill) > 0.72:
        fill = "111111"
    if "fill=" not in svg:
        svg = svg.replace("<path ", f'<path fill="#{fill}" ')
        svg = svg.replace("<path\n", f'<path fill="#{fill}"\n')
    return _square_on_white(_svg_to_png(svg, BRAND_ICON_SIZE * 2))


def render_commons_icon(filename: str) -> Image.Image:
    raw = download_bytes(filename, max_width=800)
    head = raw.lstrip()[:200].lower()
    if head.startswith(b"<svg") or head.startswith(b"<?xml"):
        image = _svg_to_png(raw.decode("utf-8", errors="ignore"), BRAND_ICON_SIZE * 2)
    else:
        image = Image.open(BytesIO(raw)).convert("RGBA")
    return _square_on_white(image)


def render_brand_icon(spec: str) -> Image.Image:
    kind, _, rest = spec.partition(":")
    if kind == "simple":
        slug, version, hex_color = rest.split(":", 2)
        return render_simple_icon(slug, version, hex_color)
    if kind == "commons":
        return render_commons_icon(rest)
    raise RuntimeError(f"unknown brand icon source {spec!r}")


def save_brand_webp(item: dict, dest: Path) -> None:
    spec = str(item.get("iconSource", "")).strip()
    if not spec:
        raise RuntimeError(f"brand card {item.get('family')!r} is missing iconSource")
    dest.parent.mkdir(parents=True, exist_ok=True)
    render_brand_icon(spec).save(dest, format="WEBP", quality=WEBP_QUALITY, method=6)


def save_webp(raw: bytes, dest: Path, max_width: int) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(BytesIO(raw)) as image:
        if image.mode in ("RGBA", "LA", "P"):
            image = image.convert("RGBA")
            background = Image.new("RGBA", image.size, (255, 255, 255, 255))
            background.paste(image, mask=image.split()[-1])
            image = background.convert("RGB")
        elif image.mode != "RGB":
            image = image.convert("RGB")
        if image.width > max_width:
            ratio = max_width / image.width
            size = (max_width, max(1, round(image.height * ratio)))
            image = image.resize(size, Image.Resampling.LANCZOS)
        image.save(dest, format="WEBP", quality=WEBP_QUALITY, method=6)


def process_item(item: dict, force: bool) -> bool:
    if item.get("topic") == "Languages":
        return False
    dest = local_path(item)
    if dest is None:
        raise SystemExit(f"unknown topic for {item.get('family')!r}")

    image = str(item.get("image", "")).strip()
    if dest.is_file() and not force:
        if image != public_path(dest):
            item["image"] = public_path(dest)
            return True
        return False

    if item.get("topic") == "Brands":
        try:
            save_brand_webp(item, dest)
        except Exception as error:
            raise RuntimeError(error) from error
        item["image"] = public_path(dest)
        return True

    if str(item.get("family", "")) in COMMONS_FILES:
        raw = fetch_item_bytes(item)
        save_webp(raw, dest, MAX_WIDTH.get(item.get("topic", ""), 800))
        item["image"] = public_path(dest)
        return True

    wiki = str(item.get("wiki", "")).strip()
    if wiki:
        try:
            raw = wiki_lead_bytes(wiki, max_width=MAX_WIDTH.get(item.get("topic", ""), 800))
        except (FileNotFoundError, RuntimeError, OSError) as error:
            raise RuntimeError(error) from error
        save_webp(raw, dest, MAX_WIDTH.get(item.get("topic", ""), 800))
        item["image"] = public_path(dest)
        return True

    if image.startswith("/") and dest.is_file():
        return False

    raw = fetch_item_bytes(item)
    save_webp(raw, dest, MAX_WIDTH.get(item.get("topic", ""), 800))
    item["image"] = public_path(dest)
    return True


def topic_rank(item: dict) -> int:
    topic = item.get("topic")
    if topic == "Flags":
        return 0
    if topic == "Brands":
        return 1
    if topic == "Languages":
        return 9
    return 2


def main() -> None:
    force = "--force" in sys.argv[1:]
    only_missing = "--missing" in sys.argv[1:]
    if not BANK.exists():
        raise SystemExit(f"missing bank file {BANK}; run seed_images.py first")

    try:
        sys.stdout.reconfigure(line_buffering=True)
    except Exception:
        pass

    items: list[dict] = json.loads(BANK.read_text(encoding="utf-8"))
    changed = 0
    failures: list[str] = []
    order = sorted(range(len(items)), key=lambda index: topic_rank(items[index]))
    for step, index in enumerate(order, start=1):
        item = items[index]
        dest = local_path(item)
        if only_missing and dest and dest.is_file():
            if str(item.get("image", "")).startswith("/"):
                continue
        try:
            if process_item(item, force):
                changed += 1
                print(f"[{step}/{len(items)}] {item['family']} -> {item['image']}", flush=True)
        except RuntimeError as error:
            failures.append(f"{item.get('family')}: {error}")
            print(f"[{step}/{len(items)}] FAIL {item.get('family')}: {error}", flush=True)

    BANK.write_text(json.dumps(items, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(items)} cards to {BANK}; refreshed {changed} image(s) under {OUT}")
    if failures:
        print("\nFailed downloads:")
        for line in failures:
            print(f"  - {line}")
        raise SystemExit(len(failures))


if __name__ == "__main__":
    main()