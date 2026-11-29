#!/usr/bin/env python3
"""Write the Audio › Languages bank (spoken clips at level 3) and merge into questions.json."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BANK = Path(__file__).resolve().parent / "bank" / "audio.json"
QUESTIONS = ROOT / "src" / "data" / "questions.json"
AUDIO_DIR = ROOT / "public" / "audio" / "languages"

# Same-family foils so a four-choice pick is not "that's obviously not French".
# All cards sit at level 3 so difficulty cannot leak which sibling it is.
ROWS: list[tuple[str, list[str], list[str], str]] = [
    (
        "french",
        ["French", "Français"],
        ["French", "Spanish", "Italian", "Portuguese"],
        "French is a Romance language; Parisian school French travelled with empire from Quebec to Dakar and still sets the written standard.",
    ),
    (
        "spanish",
        ["Spanish", "Español", "Castilian"],
        ["Spanish", "French", "Italian", "Portuguese"],
        "Spanish is the most spoken Romance language; Latin America remade its vocabulary while the Real Academia still sits in Madrid.",
    ),
    (
        "italian",
        ["Italian", "Italiano"],
        ["Italian", "Spanish", "French", "Portuguese"],
        "Modern Italian grew from Tuscan used by Dante; the Accademia della Crusca in Florence has watched the language since 1583.",
    ),
    (
        "portuguese",
        ["Portuguese", "Português"],
        ["Portuguese", "Spanish", "Italian", "French"],
        "Portuguese sailed with explorers; Brazil alone now has more speakers than Portugal, Angola, and Mozambique combined.",
    ),
    (
        "danish",
        ["Danish", "Dansk"],
        ["Danish", "Norwegian", "Swedish", "Dutch"],
        "Danish is North Germanic; stød and swallowed consonants make it the Scandinavian language its neighbours joke they can read but not hear.",
    ),
    (
        "norwegian",
        ["Norwegian", "Norsk"],
        ["Norwegian", "Danish", "Swedish", "Dutch"],
        "Norwegian sits between Danish writing and Swedish speech; Bokmål and Nynorsk are two official standards of the same language.",
    ),
    (
        "swedish",
        ["Swedish", "Svenska"],
        ["Swedish", "Danish", "Norwegian", "German"],
        "Swedish is East Scandinavian; pitch accent and a singsong melody mark it off from Danish even when the words still match.",
    ),
    (
        "dutch",
        ["Dutch", "Nederlands"],
        ["Dutch", "German", "Danish", "Swedish"],
        "Dutch straddles German and English; it is West Germanic, and Afrikaans later split from Cape Dutch without quite becoming a dialect.",
    ),
    (
        "german",
        ["German", "Deutsch"],
        ["German", "Dutch", "Danish", "Swedish"],
        "German is the EU's largest mother tongue; Hochdeutsch was forged by printers, Luther's Bible, and nineteenth-century school reform.",
    ),
    (
        "polish",
        ["Polish", "Polski"],
        ["Polish", "Russian", "Greek", "Turkish"],
        "Polish is West Slavic in Latin script; stubborn consonant clusters and nasal vowels set it apart from its Czech and Slovak cousins.",
    ),
    (
        "russian",
        ["Russian", "Russkiy"],
        ["Russian", "Polish", "Greek", "Turkish"],
        "Russian is East Slavic; Church Slavonic and a Peter-the-Great trim of Cyrillic still sit under the modern literary language.",
    ),
    (
        "chinese",
        ["Chinese", "Mandarin", "Mandarin Chinese", "Putonghua"],
        ["Chinese", "Japanese", "Korean", "Vietnamese"],
        "Mandarin Chinese is Sinitic and tonal; Putonghua is the school standard, while Cantonese and other varieties remain everyday speech.",
    ),
    (
        "japanese",
        ["Japanese", "Nihongo"],
        ["Japanese", "Chinese", "Korean", "Vietnamese"],
        "Japanese is Japonic; a sentence may mix hiragana, katakana, and kanji without changing how it sounds on the ear.",
    ),
    (
        "korean",
        ["Korean", "Hangugeo"],
        ["Korean", "Japanese", "Chinese", "Vietnamese"],
        "Korean is Koreanic; Hangul was designed in the 1440s so letter shapes echo the mouth, and King Sejong is still celebrated for it.",
    ),
    (
        "vietnamese",
        ["Vietnamese", "Tiếng Việt"],
        ["Vietnamese", "Chinese", "Japanese", "Korean"],
        "Vietnamese is Austroasiatic and tonal; a Latin script with tone marks replaced chữ Nôm after French colonial schooling.",
    ),
    (
        "finnish",
        ["Finnish", "Suomi"],
        ["Finnish", "Turkish", "Greek", "Arabic"],
        "Finnish is Uralic, not Indo-European; vowel harmony and long compound words make it a cousin of Estonian, not of Swedish.",
    ),
    (
        "turkish",
        ["Turkish", "Türkçe"],
        ["Turkish", "Finnish", "Arabic", "Greek"],
        "Turkish is Turkic with vowel harmony; Atatürk's 1920s alphabet reform swapped Arabic letters for Latin almost overnight.",
    ),
    (
        "arabic",
        ["Arabic", "Al-Arabiyya"],
        ["Arabic", "Turkish", "Hindi", "Greek"],
        "Arabic is Semitic and written right to left; Modern Standard Arabic is the news language tying dialects from Rabat to Baghdad.",
    ),
    (
        "hindi",
        ["Hindi"],
        ["Hindi", "Arabic", "Turkish", "Greek"],
        "Hindi is Indo-Aryan in Devanagari; it shares grammar with Urdu while the two usually part company on script and formal vocabulary.",
    ),
    (
        "greek",
        ["Greek", "Ellinika"],
        ["Greek", "Turkish", "Arabic", "Hindi"],
        "Greek is its own Hellenic branch of Indo-European; the alphabet has been stable in spirit since classical Athens.",
    ),
]


def card(slug: str, answers: list[str], choices: list[str], note: str) -> dict:
    audio = f"/audio/languages/{slug}.mp3"
    path = ROOT / "public" / audio.lstrip("/")
    if not path.is_file():
        raise SystemExit(f"Missing audio file {path}")
    return {
        "difficulty": 3,
        "prompt": "Which language is this?",
        "answers": answers,
        "kind": "text",
        "note": note,
        "family": f"audio:language:{slug}",
        "subtype": "audio-language",
        "topic": "Languages",
        "choices": choices,
        "audio": audio,
        "imageCredit": "Spoken clip for Who’s the hoohoo?",
    }


def built_item(entry: dict) -> dict:
    family = entry["family"]
    item = {
        "id": hashlib.sha1(family.encode("utf-8")).hexdigest()[:12],
        "category": "Audio",
        "difficulty": entry["difficulty"],
        "prompt": entry["prompt"],
        "answers": entry["answers"],
        "choices": entry["choices"],
        "kind": entry["kind"],
        "note": entry["note"],
        "family": family,
        "subtype": entry["subtype"],
        "topic": entry["topic"],
        "audio": entry["audio"],
        "imageCredit": entry["imageCredit"],
    }
    return item


def main() -> None:
    missing = [slug for slug, *_ in ROWS if not (AUDIO_DIR / f"{slug}.mp3").is_file()]
    if missing:
        raise SystemExit(f"Missing compressed clips: {', '.join(missing)}")

    bank = [card(*row) for row in ROWS]
    BANK.parent.mkdir(parents=True, exist_ok=True)
    BANK.write_text(json.dumps(bank, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    built = [built_item(entry) for entry in bank]
    existing = json.loads(QUESTIONS.read_text(encoding="utf-8"))
    kept = [question for question in existing if question.get("category") != "Audio"]
    QUESTIONS.write_text(
        json.dumps(kept + built, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Wrote {len(bank)} Audio › Languages cards ({BANK.name} + questions.json)")


if __name__ == "__main__":
    main()
