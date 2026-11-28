"""Generate flag cards for all ISO 3166-1 countries (flagcdn), with hand-tuned notes where we have them."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pycountry

# Hand-written notes keyed by ISO 3166-1 alpha-2 (matches the original Flags bank).
MANUAL_NOTES: dict[str, str] = json.loads(
    (Path(__file__).parent / "flag_notes.json").read_text(encoding="utf-8")
)

MANUAL_DIFFICULTY: dict[str, int] = json.loads(
    (Path(__file__).parent / "flag_difficulty.json").read_text(encoding="utf-8")
)

EXTRA_NAMES: dict[str, list[str]] = {
    "us": ["United States", "USA", "US", "America", "United States of America"],
    "gb": ["United Kingdom", "UK", "Britain", "Great Britain"],
    "cn": ["China", "People's Republic of China"],
    "kr": ["South Korea", "Republic of Korea"],
    "ie": ["Ireland", "Republic of Ireland"],
    "va": ["Vatican City", "Vatican", "Holy See"],
    "tr": ["Turkey", "Türkiye"],
    "mm": ["Burmese", "Myanmar"],
}


def _difficulty(iso: str) -> int:
    if iso in MANUAL_DIFFICULTY:
        return MANUAL_DIFFICULTY[iso]
    digest = hashlib.sha1(iso.encode("utf-8")).digest()[0]
    return 1 + (digest % 5)


def _note(name: str, iso: str) -> str:
    if iso in MANUAL_NOTES:
        return MANUAL_NOTES[iso]
    return (
        f"The national flag of {name} is one of the sovereign emblems flown at the United Nations; "
        f"its colours and symbols are the standard reference in atlases and at international events."
    )


def _foils(iso: str, correct: str, pool: list[str]) -> list[str]:
    others = [name for name in sorted(pool) if name != correct]
    if len(others) < 3:
        raise ValueError(f"not enough countries to build foils for {iso}")
    seed = int(hashlib.sha1(f"foils:{iso}".encode("utf-8")).hexdigest()[:8], 16)
    picks: list[str] = []
    used: set[str] = set()
    index = 0
    while len(picks) < 3:
        pick = others[(seed + index * 41) % len(others)]
        index += 1
        if pick in used:
            continue
        used.add(pick)
        picks.append(pick)
    return [correct, *picks]


def flag_rows() -> list[tuple[int, str, str, list[str], list[str]]]:
    """Rows: difficulty, iso, display name, answers, choices."""
    countries: list[tuple[str, str]] = []
    for entry in pycountry.countries:
        iso = entry.alpha_2.lower()
        name = entry.name
        countries.append((iso, name))
    countries.sort(key=lambda pair: pair[1].casefold())
    all_names = [name for _, name in countries]
    rows: list[tuple[int, str, str, list[str], list[str]]] = []
    for iso, name in countries:
        difficulty = _difficulty(iso)
        answers = EXTRA_NAMES.get(iso, [name])
        if name not in answers:
            answers = [name, *answers]
        choices = _foils(iso, name, all_names)
        rows.append((difficulty, iso, name, answers, choices))
    return rows