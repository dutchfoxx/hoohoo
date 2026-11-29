#!/usr/bin/env python3
"""Fetch new People, Landmarks, Animals, and Art pieces pictures and merge them into questions.json."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from art_double import attach_art_fields  # noqa: E402
from fetch_images import process_item  # noqa: E402
from image_animals import animals  # noqa: E402
from image_more import extra_art, extra_landmarks, extra_people  # noqa: E402

OUT = ROOT / "src" / "data" / "questions.json"
DROP = {
    "img:landmark:rapa-nui-orongo",
    "img:landmark:moai-ahu-tongariki",
}


def compiled(item: dict) -> dict:
    family = str(item["family"])
    image = str(item["image"])
    folder = {
        "People": "people",
        "Landmarks": "landmarks",
        "Animals": "animals",
        "Art pieces": "art",
    }[item["topic"]]
    if not image.startswith(f"/images/{folder}/"):
        raise SystemExit(f"{family}: expected local {folder} image, got {image!r}")
    dest = ROOT / "public" / image.lstrip("/")
    if not dest.is_file():
        raise SystemExit(f"{family}: missing file {dest}")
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
        "topic": item["topic"],
        "image": image,
        "imageCredit": item.get("imageCredit") or "Wikimedia Commons",
    }
    if card["topic"] == "Art pieces":
        attach_art_fields(card)
    return card


def fetch(items: list[dict]) -> None:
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


def main() -> None:
    bank = json.loads(OUT.read_text(encoding="utf-8"))
    have = {str(question.get("family")) for question in bank}
    people = [item for item in extra_people() if item["family"] not in have]
    landmarks = [item for item in extra_landmarks() if item["family"] not in have]
    animal_items = animals()
    art = [item for item in extra_art() if item["family"] not in have]
    pending = people + landmarks + art + [
        item for item in animal_items if item["family"] not in have
    ]
    print(
        f"Fetching {len(people)} people, {len(landmarks)} landmarks, "
        f"{sum(1 for item in animal_items if item['family'] not in have)} new animals, "
        f"{len(art)} art"
    )
    fetch(pending)
    # Refresh local paths on animals that already existed.
    for item in animal_items:
        if item["family"] in have:
            process_item(item, force=False)

    new_cards = [compiled(item) for item in people + landmarks + animal_items + art]
    keep = [
        question
        for question in bank
        if str(question.get("family")) not in DROP
        and not str(question.get("family", "")).startswith("img:animal:")
    ]
    ids = {question["id"] for question in keep}
    families = {question.get("family") for question in keep}
    merged: list[dict] = []
    for card in new_cards:
        if card["family"] in families:
            if card["family"].startswith("img:animal:"):
                continue
            raise SystemExit(f"family collision {card['family']}")
        if card["id"] in ids:
            raise SystemExit(f"id collision {card['id']} for {card['family']}")
        ids.add(card["id"])
        families.add(card["family"])
        merged.append(card)

    insert_at = next(index for index, question in enumerate(keep) if question.get("category") == "Maps")
    keep[insert_at:insert_at] = merged
    OUT.write_text(json.dumps(keep, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Merged {len(merged)} cards into {OUT} ({len(keep)} total)")


if __name__ == "__main__":
    main()
