#!/usr/bin/env python3
"""Fetch Animals pictures and merge the cards into src/data/questions.json."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from fetch_images import process_item  # noqa: E402
from image_animals import animals  # noqa: E402

OUT = ROOT / "src" / "data" / "questions.json"


def compiled(item: dict) -> dict:
    family = str(item["family"])
    card = {
        "id": hashlib.sha1(family.encode("utf-8")).hexdigest()[:12],
        "category": "Images",
        "difficulty": item["difficulty"],
        "prompt": item["prompt"],
        "answers": item["answers"],
        "choices": item["choices"],
        "kind": item["kind"],
        "note": item["note"],
        "family": family,
        "subtype": item["subtype"],
        "topic": "Animals",
        "image": item["image"],
        "imageCredit": item.get("imageCredit") or "Wikimedia Commons",
    }
    if not str(card["image"]).startswith("/images/animals/"):
        raise SystemExit(f"{family}: expected local animal image, got {card['image']!r}")
    dest = ROOT / "public" / str(card["image"]).lstrip("/")
    if not dest.is_file():
        raise SystemExit(f"{family}: missing file {dest}")
    return card


def main() -> None:
    items = animals()
    failures: list[str] = []
    for index, item in enumerate(items, start=1):
        try:
            process_item(item, force=False)
            print(f"[{index}/{len(items)}] {item['family']} -> {item['image']}", flush=True)
        except RuntimeError as error:
            failures.append(f"{item['family']}: {error}")
            print(f"[{index}/{len(items)}] FAIL {item['family']}: {error}", flush=True)
    if failures:
        print("\nFailed downloads:")
        for line in failures:
            print(f"  - {line}")
        raise SystemExit(len(failures))

    cards = [compiled(item) for item in items]
    bank = json.loads(OUT.read_text(encoding="utf-8"))
    bank = [question for question in bank if not str(question.get("family", "")).startswith("img:animal:")]
    ids = {question["id"] for question in bank}
    families = {question.get("family") for question in bank}
    for card in cards:
        if card["id"] in ids:
            raise SystemExit(f"id collision {card['id']} for {card['family']}")
        if card["family"] in families:
            raise SystemExit(f"family collision {card['family']}")
        ids.add(card["id"])
        families.add(card["family"])
    insert_at = next(index for index, question in enumerate(bank) if question.get("category") == "Maps")
    bank[insert_at:insert_at] = cards
    OUT.write_text(json.dumps(bank, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Merged {len(cards)} Animals cards into {OUT} ({len(bank)} total)")


if __name__ == "__main__":
    main()
