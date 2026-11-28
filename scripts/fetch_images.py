#!/usr/bin/env python3
"""Download Images bank pictures, compress to WebP, and rewrite paths under /images/."""

from __future__ import annotations

import json
import sys
import time
import urllib.error
import urllib.request
from io import BytesIO
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
BANK = Path(__file__).resolve().parent / "bank" / "images.json"
OUT = ROOT / "public" / "images"

TOPIC_DIR = {
    "People": "people",
    "Landmarks": "landmarks",
    "Flags": "flags",
    "Art pieces": "art",
    "Languages": "languages",
}

MAX_WIDTH = {"Flags": 320, "People": 800, "Landmarks": 800, "Art pieces": 800}
WEBP_QUALITY = 82
USER_AGENT = "the-snug/1.0 (quiz image fetch; contact via repo)"
TIMEOUT = 60
RETRIES = 3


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


def download(url: str) -> bytes:
    last_error: Exception | None = None
    for attempt in range(RETRIES):
        try:
            request = urllib.request.Request(
                url,
                headers={"User-Agent": USER_AGENT},
            )
            with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
                return response.read()
        except (urllib.error.URLError, TimeoutError, OSError) as error:
            last_error = error
            if attempt + 1 < RETRIES:
                time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"download failed for {url}: {last_error}")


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

    if not image.startswith("http://") and not image.startswith("https://"):
        raise SystemExit(f"missing remote URL and on-disk file for {item.get('family')!r}")

    raw = download(image)
    save_webp(raw, dest, MAX_WIDTH.get(item.get("topic", ""), 800))
    item["image"] = public_path(dest)
    return True


def main() -> None:
    force = "--force" in sys.argv[1:]
    if not BANK.exists():
        raise SystemExit(f"missing bank file {BANK}; run seed_images.py first")

    items: list[dict] = json.loads(BANK.read_text(encoding="utf-8"))
    changed = 0
    failures: list[str] = []
    for index, item in enumerate(items):
        try:
            if process_item(item, force):
                changed += 1
                print(f"[{index + 1}/{len(items)}] {item['family']} -> {item['image']}")
        except RuntimeError as error:
            failures.append(f"{item.get('family')}: {error}")
            print(f"[{index + 1}/{len(items)}] SKIP {item.get('family')}: {error}")

    BANK.write_text(json.dumps(items, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(items)} cards to {BANK}; refreshed {changed} image(s) under {OUT}")
    if failures:
        print("\nFailed downloads:")
        for line in failures:
            print(f"  - {line}")
        raise SystemExit(len(failures))


if __name__ == "__main__":
    main()