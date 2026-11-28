#!/usr/bin/env python3
"""Render Images › Languages cards (script only) to WebP under public/images/languages/."""

from __future__ import annotations

import json
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
BANK = Path(__file__).resolve().parent / "bank" / "images.json"
OUT = ROOT / "public" / "images" / "languages"
FONT_CACHE = Path(__file__).resolve().parent / ".font-cache"
FONT_ROOT = Path("/usr/share/fonts")

PAPER = (243, 234, 216)
INK = (29, 26, 21)
CANVAS = (760, 280)
TEXT_WIDTH = 680

FONT_FILES = {
    "latin": "NotoSans-Regular.ttf",
    "cyrillic": "NotoSans-Regular.ttf",
    "greek": "NotoSans-Regular.ttf",
    "arabic": "NotoSansArabic-Regular.ttf",
    "hebrew": "NotoSansHebrew-Regular.ttf",
    "devanagari": "NotoSansDevanagari-Regular.ttf",
    "thai": "NotoSansThai-Regular.ttf",
    "armenian": "NotoSansArmenian-Regular.ttf",
    "georgian": "NotoSansGeorgian-Regular.ttf",
    "ethiopic": "NotoSansEthiopic-Regular.ttf",
    "myanmar": "NotoSansMyanmar-Regular.ttf",
    "khmer": "NotoSansKhmer-Regular.ttf",
    "tibetan": "NotoSerifTibetan-Regular.ttf",
    "sinhala": "NotoSansSinhala-Regular.ttf",
    "lao": "NotoSansLao-Regular.ttf",
    "mongolian": "NotoSansMongolian-Regular.ttf",
}

FONT_DOWNLOADS = {
    "hangul": (
        "https://cdn.jsdelivr.net/fontsource/fonts/noto-sans-kr@5.2.5/korean-400-normal.ttf",
        "NotoSansKR-Regular.ttf",
    ),
    "japanese": (
        "https://cdn.jsdelivr.net/fontsource/fonts/noto-sans-jp@5.2.5/japanese-400-normal.ttf",
        "NotoSansJP-Regular.ttf",
    ),
    "chinese": (
        "https://cdn.jsdelivr.net/fontsource/fonts/noto-sans-sc@5.2.5/chinese-simplified-400-normal.ttf",
        "NotoSansSC-Regular.ttf",
    ),
}


def resolve_font(key: str) -> Path:
    if key in FONT_DOWNLOADS:
        url, filename = FONT_DOWNLOADS[key]
        FONT_CACHE.mkdir(parents=True, exist_ok=True)
        path = FONT_CACHE / filename
        if not path.is_file():
            print(f"Downloading {filename} …")
            urllib.request.urlretrieve(url, path)
        return path
    name = FONT_FILES.get(key, FONT_FILES["latin"])
    matches = sorted(FONT_ROOT.rglob(name))
    if not matches:
        raise SystemExit(f"Missing font {name} for key {key!r}")
    return matches[0]


def font_size_for_text(text: str) -> int:
    length = max(len(text), len(text.split()))
    if length <= 24:
        return 52
    if length <= 48:
        return 40
    if length <= 80:
        return 34
    return 28


def wrap_phrase(text: str, draw: ImageDraw.ImageDraw, font: ImageFont.FreeTypeFont) -> str:
    if " " not in text.strip():
        chunks: list[str] = []
        line = ""
        for char in text:
            trial = line + char
            if draw.textlength(trial, font=font) <= TEXT_WIDTH:
                line = trial
            else:
                if line:
                    chunks.append(line)
                line = char
        if line:
            chunks.append(line)
        return "\n".join(chunks)

    words = text.split()
    lines: list[str] = []
    current = words[0]
    for word in words[1:]:
        trial = f"{current} {word}"
        if draw.textlength(trial, font=font) <= TEXT_WIDTH:
            current = trial
        else:
            lines.append(current)
            current = word
    lines.append(current)
    return "\n".join(lines)


def render_phrase(text: str, font_key: str, direction: str) -> Image.Image:
    font_path = resolve_font(font_key)
    size = font_size_for_text(text)
    font = ImageFont.truetype(str(font_path), size=size)
    image = Image.new("RGB", CANVAS, PAPER)
    draw = ImageDraw.Draw(image)
    wrapped = wrap_phrase(text, draw, font)
    anchor = "ra" if direction == "rtl" else "mm"
    x = CANVAS[0] / 2 if direction != "rtl" else CANVAS[0] - 40
    y = CANVAS[1] / 2
    draw.multiline_text(
        (x, y),
        wrapped,
        fill=INK,
        font=font,
        direction=direction,
        align="center",
        anchor=anchor,
        spacing=8,
    )
    return image


def local_slug(item: dict) -> str:
    family = str(item.get("family", ""))
    return family.split(":")[-1] if ":" in family else "unknown"


def public_path(path: Path) -> str:
    rel = path.relative_to(ROOT / "public")
    return f"/{rel.as_posix()}"


def render_item(item: dict, force: bool) -> bool:
    if item.get("topic") != "Languages":
        return False
    script = str(item.get("scriptText", "")).strip()
    if not script:
        raise SystemExit(f"Languages card missing scriptText: {item.get('family')}")
    dest = OUT / f"{local_slug(item)}.webp"
    if dest.is_file() and not force and item.get("image", "").startswith("/images/"):
        return False
    OUT.mkdir(parents=True, exist_ok=True)
    font_key = str(item.get("scriptFont", "latin"))
    direction = str(item.get("scriptDirection", "ltr"))
    frame = render_phrase(script, font_key, direction)
    frame.save(dest, format="WEBP", quality=86, method=6)
    item["image"] = public_path(dest)
    return True


def main() -> None:
    import sys

    force = "--force" in sys.argv[1:]
    items: list[dict] = json.loads(BANK.read_text(encoding="utf-8"))
    changed = 0
    for item in items:
        if render_item(item, force):
            changed += 1
            print(f"{item['family']} -> {item['image']}")
    BANK.write_text(json.dumps(items, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Rendered {changed} language card(s) into {OUT}")


if __name__ == "__main__":
    main()