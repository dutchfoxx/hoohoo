#!/usr/bin/env python3
"""Build and validate the pub-quiz bank from scripts/bank/*.json."""

from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from pathlib import Path

from subtypes import assign_subtypes

ROOT = Path(__file__).resolve().parents[1]
BANK_DIR = Path(__file__).resolve().parent / "bank"
OUT = ROOT / "src" / "data" / "questions.json"

CATEGORY_FILES: list[tuple[str, str]] = [
    ("Geography", "geography.json"),
    ("History & Treaties", "history.json"),
    ("History & Treaties", "treaties.json"),
    ("Politics", "politics.json"),
    ("Science & Astronomy", "science.json"),
    ("Science & Astronomy", "astronomy.json"),
    ("Nature", "nature.json"),
    ("Literature", "literature.json"),
    ("Film & Television", "film_and_television.json"),
    ("Music", "music.json"),
    ("Art", "art.json"),
    ("Sports", "sports.json"),
    ("Gaming", "gaming.json"),
    ("Food & Drink", "food_and_drink.json"),
    ("Linguistics", "language.json"),
    ("Mythology", "mythology.json"),
    ("Technology", "technology.json"),
    ("Mathematics", "mathematics.json"),
    ("Miscellaneous", "miscellaneous.json"),
    ("Images", "images.json"),
    ("Maps", "maps.json"),
    ("Audio", "audio.json"),
]

KINDS = {"text", "name", "place", "year", "number", "formula", "short"}
IMAGE_TOPICS = {"People", "Landmarks", "Animals", "Flags", "Art pieces", "Brands", "Languages"}
MAP_TOPICS = {
    "Countries",
    "Outlines",
    "Capitals",
    "Rivers & Lakes",
    "Pin the country",
    "Pin the capital",
    "Geographic features",
}
MAX_DIFFICULTY = 5
GENERAL_MINIMUM = 500
CATEGORY_MINIMUM = 33
IMAGES_MINIMUM = 32
FLAGS_MINIMUM = 193
MAPS_MINIMUM = 400
AUDIO_MINIMUM = 16
AUDIO_TOPICS = {"Languages"}


def clean_answers(raw: list[str]) -> list[str]:
    cleaned: list[str] = []
    seen: set[str] = set()
    for answer in raw:
        text = " ".join(str(answer).split())
        if not text:
            continue
        key = text.casefold()
        if key in seen:
            continue
        seen.add(key)
        cleaned.append(text)
    return cleaned


def validate_entry(category: str, index: int, entry: dict) -> dict:
    prompt = " ".join(str(entry.get("prompt", "")).split())
    if not prompt or not prompt.endswith("?"):
        raise SystemExit(f"{category}[{index}]: prompt must end with '?': {prompt!r}")

    difficulty = entry.get("difficulty")
    if not isinstance(difficulty, int) or not 1 <= difficulty <= MAX_DIFFICULTY:
        raise SystemExit(f"{category}[{index}]: bad difficulty {difficulty!r} for {prompt!r}")

    kind = entry.get("kind")
    if kind not in KINDS:
        raise SystemExit(f"{category}[{index}]: bad kind {kind!r} for {prompt!r}")

    answers = clean_answers(entry.get("answers", []))
    if not answers:
        raise SystemExit(f"{category}[{index}]: missing answers for {prompt!r}")

    choices = clean_answers(entry.get("choices", []))
    if len(choices) != 4:
        raise SystemExit(f"{category}[{index}]: need exactly 4 choices for {prompt!r}")
    if choices[0].casefold() != answers[0].casefold():
        raise SystemExit(
            f"{category}[{index}]: choices[0] must be the canonical answer {answers[0]!r}, got {choices[0]!r}"
        )
    accepted = {answer.casefold() for answer in answers}
    for foil in choices[1:]:
        if foil.casefold() in accepted:
            raise SystemExit(f"{category}[{index}]: distractor {foil!r} is also an accepted answer")

    letter = re.search(r"letter ['‘’\"]([A-Za-z])['‘’\"]", prompt)
    if letter and re.search(r"phonetic alphabet|stands for", prompt, re.I):
        wanted = letter.group(1).upper()
        for option in choices:
            first = re.search(r"[A-Za-z]", option)
            if not first or first.group(0).upper() != wanted:
                raise SystemExit(
                    f"{category}[{index}]: all choices must start with {wanted} for {prompt!r}: {option!r}"
                )

    count_name = re.search(r"(three|four|five|six|seven|eight)-letter", prompt, re.I)
    if count_name:
        needed = {"three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8}[count_name.group(1).lower()]
        for option in choices:
            letters = re.sub(r"[^A-Za-z]", "", option)
            if len(letters) != needed:
                raise SystemExit(
                    f"{category}[{index}]: all choices must have {needed} letters for {prompt!r}: {option!r}"
                )

    if re.search(r"\btwo-word\b", prompt, re.I):
        for option in choices:
            if len(option.split()) != 2:
                raise SystemExit(
                    f"{category}[{index}]: all choices must be two words for {prompt!r}: {option!r}"
                )

    canonical = answers[0]
    if kind == "year" and not re.fullmatch(r"\d{3,4}", canonical):
        raise SystemExit(f"{category}[{index}]: year answer must be 3-4 digits: {canonical!r}")
    if kind == "number" and not re.fullmatch(r"-?\d+", canonical.replace(",", "")):
        raise SystemExit(f"{category}[{index}]: number answer must be an integer: {canonical!r}")

    note = " ".join(str(entry.get("note", "")).split())
    if not note:
        raise SystemExit(f"{category}[{index}]: missing note for {prompt!r}")

    family = str(entry.get("family", "")).strip()
    id_source = family if family else prompt.casefold()
    item: dict = {
        "id": hashlib.sha1(id_source.encode("utf-8")).hexdigest()[:12],
        "category": category,
        "difficulty": difficulty,
        "prompt": prompt,
        "answers": answers,
        "choices": choices,
        "kind": kind,
        "note": note,
    }
    if family:
        item["family"] = family
    subtype = str(entry.get("subtype", "")).strip()
    if subtype:
        item["subtype"] = subtype
    topic = str(entry.get("topic", "")).strip()
    if category == "Maps":
        if topic not in MAP_TOPICS:
            raise SystemExit(f"{category}[{index}]: bad map topic {topic!r}")
        item["topic"] = topic
    elif category == "Images":
        if topic not in IMAGE_TOPICS:
            raise SystemExit(f"{category}[{index}]: bad image topic {topic!r}")
        item["topic"] = topic
    elif category == "Audio":
        if topic not in AUDIO_TOPICS:
            raise SystemExit(f"{category}[{index}]: bad audio topic {topic!r}")
        item["topic"] = topic
    elif topic:
        raise SystemExit(f"{category}[{index}]: unexpected topic {topic!r}")
    pin_target = str(entry.get("pinTarget", "")).strip()
    if pin_target:
        item["pinTarget"] = pin_target
    pin_max = entry.get("pinMax")
    if isinstance(pin_max, int) and pin_max > 0:
        item["pinMax"] = pin_max
    if kind == "name" and entry.get("surname") is False:
        item["surname"] = False
    audio = str(entry.get("audio", "")).strip()
    if audio:
        public_audio = ROOT / "public" / audio.lstrip("/")
        if not public_audio.is_file():
            raise SystemExit(f"{category}[{index}]: missing audio file {public_audio} for {prompt!r}")
        item["audio"] = audio
        credit = " ".join(str(entry.get("imageCredit", "")).split())
        if credit:
            item["imageCredit"] = credit
    if category == "Audio" and not audio:
        raise SystemExit(f"{category}[{index}]: Audio questions need an audio file for {prompt!r}")

    image = str(entry.get("image", "")).strip()
    if image.startswith("http://") or image.startswith("https://"):
        if category == "Images":
            raise SystemExit(
                f"{category}[{index}]: Images must use local /images paths (run scripts/fetch_images.py): {entry.get('family')!r}"
            )
        item["image"] = image
        # Alt is omitted in the app so a spoiler label never flashes while images load.
        credit = " ".join(str(entry.get("imageCredit", "")).split())
        if credit:
            item["imageCredit"] = credit
    elif image:
        public = ROOT / "public" / image.lstrip("/")
        if not public.is_file():
            raise SystemExit(f"{category}[{index}]: missing image file {public} for {prompt!r}")
        item["image"] = image
        # Alt is omitted in the app so a spoiler label never flashes while images load.
        credit = " ".join(str(entry.get("imageCredit", "")).split())
        item["imageCredit"] = credit or "Natural Earth, public domain"
    elif category in {"Maps", "Images"}:
        raise SystemExit(f"{category}[{index}]: {category} questions need an image for {prompt!r}")
    fields = entry.get("fields")
    if isinstance(fields, list) and fields:
        item["fields"] = [validate_field(category, index, prompt, field) for field in fields]
    return item


def validate_field(category: str, index: int, prompt: str, field: object) -> dict:
    if not isinstance(field, dict):
        raise SystemExit(f"{category}[{index}]: field must be an object for {prompt!r}")
    key = str(field.get("key", "")).strip()
    label = str(field.get("label", "")).strip()
    if not key or not label:
        raise SystemExit(f"{category}[{index}]: field needs key and label for {prompt!r}")
    answers = clean_answers(field.get("answers", []))
    if not answers:
        raise SystemExit(f"{category}[{index}]: field {key} missing answers for {prompt!r}")
    choices = clean_answers(field.get("choices", []))
    if len(choices) != 4:
        raise SystemExit(f"{category}[{index}]: field {key} needs 4 choices for {prompt!r}")
    if choices[0].casefold() != answers[0].casefold():
        raise SystemExit(
            f"{category}[{index}]: field {key} choices[0] must be {answers[0]!r}, got {choices[0]!r}"
        )
    accepted = {answer.casefold() for answer in answers}
    for foil in choices[1:]:
        if foil.casefold() in accepted:
            raise SystemExit(f"{category}[{index}]: field {key} distractor {foil!r} is an accepted answer")
    item: dict = {
        "key": key,
        "label": label,
        "answers": answers,
        "choices": choices,
    }
    icon = str(field.get("icon", "")).strip()
    if icon:
        item["icon"] = icon
    kind = field.get("kind")
    if kind:
        if kind not in KINDS:
            raise SystemExit(f"{category}[{index}]: field {key} bad kind {kind!r}")
        item["kind"] = kind
    if field.get("surname") is False:
        item["surname"] = False
    return item


def main() -> None:
    questions: list[dict] = []
    seen_prompts: set[str] = set()
    seen_ids: set[str] = set()
    seen_families: set[str] = set()

    for category, filename in CATEGORY_FILES:
        path = BANK_DIR / filename
        if not path.exists():
            raise SystemExit(f"Missing bank file: {path}")
        raw_items = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(raw_items, list):
            raise SystemExit(f"{path} must contain a JSON array")

        cat_diffs: Counter[int] = Counter()
        for index, entry in enumerate(raw_items):
            item = validate_entry(category, index, entry)
            norm = item["prompt"].casefold()
            if category not in {"Maps", "Images", "Audio"}:
                if norm in seen_prompts:
                    raise SystemExit(f"Duplicate prompt: {item['prompt']!r}")
                seen_prompts.add(norm)
            if item["id"] in seen_ids:
                raise SystemExit(f"Duplicate id: {item['id']!r}")
            seen_ids.add(item["id"])
            if "family" in item:
                if item["family"] in seen_families:
                    raise SystemExit(f"Duplicate family {item['family']!r} in {category}[{index}]")
                seen_families.add(item["family"])
            cat_diffs[item["difficulty"]] += 1
            questions.append(item)

        if category == "Maps":
            if len(raw_items) < MAPS_MINIMUM:
                raise SystemExit(f"Maps has {len(raw_items)} questions; expected at least {MAPS_MINIMUM}")
            topics = Counter(item.get("topic") for item in questions if item["category"] == "Maps")
            for topic in MAP_TOPICS:
                if topics[topic] < 8:
                    raise SystemExit(f"Maps topic {topic} has only {topics[topic]} questions")
        elif category == "Images":
            if len(raw_items) < IMAGES_MINIMUM:
                raise SystemExit(f"Images has {len(raw_items)} questions; expected at least {IMAGES_MINIMUM}")
            topics = Counter(item.get("topic") for item in questions if item["category"] == "Images")
            for topic in IMAGE_TOPICS:
                if topics[topic] < 8:
                    raise SystemExit(f"Images topic {topic} has only {topics[topic]} questions")
            if topics["Flags"] < FLAGS_MINIMUM:
                raise SystemExit(f"Flags has only {topics['Flags']} questions; expected at least {FLAGS_MINIMUM}")
        elif category == "Audio":
            if len(raw_items) < AUDIO_MINIMUM:
                raise SystemExit(f"Audio has {len(raw_items)} questions; expected at least {AUDIO_MINIMUM}")
            topics = Counter(item.get("topic") for item in questions if item["category"] == "Audio")
            for topic in AUDIO_TOPICS:
                if topics[topic] < 8:
                    raise SystemExit(f"Audio topic {topic} has only {topics[topic]} questions")
            for level in range(1, MAX_DIFFICULTY + 1):
                if cat_diffs[level] < 2:
                    raise SystemExit(f"{category} has only {cat_diffs[level]} questions at difficulty {level}")
        elif len(raw_items) < CATEGORY_MINIMUM:
            raise SystemExit(f"{category} has {len(raw_items)} questions; expected at least {CATEGORY_MINIMUM}")
        if category != "Audio":
            for level in range(1, MAX_DIFFICULTY + 1):
                if cat_diffs[level] < 2:
                    raise SystemExit(f"{category} has only {cat_diffs[level]} questions at difficulty {level}")

    general = sum(1 for question in questions if question["category"] not in {"Maps", "Images", "Audio"})
    if general < GENERAL_MINIMUM:
        raise SystemExit(f"Expected at least {GENERAL_MINIMUM} general questions, got {general}")

    assign_subtypes(questions)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(
        json.dumps(questions, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    by_category = Counter(q["category"] for q in questions)
    by_difficulty = Counter(q["difficulty"] for q in questions)
    print(f"Wrote {len(questions)} questions to {OUT}")
    print("Categories:", dict(sorted(by_category.items())))
    print("Difficulties:", dict(sorted(by_difficulty.items())))


if __name__ == "__main__":
    main()
