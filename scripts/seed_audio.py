#!/usr/bin/env python3
"""Write the Audio › Languages bank (spoken clips, levels 1–5) and merge into questions.json.

Compress new clips with ffmpeg, then run scripts/normalize_audio.py so every
file sits at the same speech loudness (-16 LUFS).
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BANK = Path(__file__).resolve().parent / "bank" / "audio.json"
QUESTIONS = ROOT / "src" / "data" / "questions.json"
AUDIO_DIR = ROOT / "public" / "audio" / "languages"

# Same-family foils so a four-choice pick is not "that's obviously not French".
# Famous, instantly recognisable languages sit low; sibling clusters sit high.
# The play UI hides the stake on language cards so the level cannot leak the answer.
AUDIO_LEVELS: dict[str, int] = {
    "french": 1,
    "spanish": 1,
    "italian": 1,
    "german": 1,
    "chinese": 1,
    "japanese": 1,
    "arabic": 1,
    "russian": 1,
    "korean": 1,
    "portuguese": 2,
    "dutch": 2,
    "greek": 2,
    "hindi": 2,
    "turkish": 2,
    "polish": 2,
    "hebrew": 2,
    "vietnamese": 2,
    "swahili": 2,
    "romanian": 3,
    "hungarian": 3,
    "indonesian-malay": 3,
    "filipino": 3,
    "persian-farsi": 3,
    "thai": 3,
    "tamil": 3,
    "gaelic-irish": 3,
    "finnish": 3,
    "danish": 4,
    "norwegian": 4,
    "swedish": 4,
    "estonian": 4,
    "latvian": 4,
    "lithuanian": 4,
    "czech-slovak": 4,
    "catalan": 4,
    "afrikaans": 5,
    "luxembourgish": 5,
    "serbian-croatian": 5,
    "kazakh": 5,
    "bengali": 5,
    "burmese": 5,
    "georgian": 5,
    "bulgarian": 5,
}

ROWS: list[tuple[str, list[str], list[str], str]] = [
    (
        "french",
        ["French", "Français"],
        ["French", "Spanish", "Catalan", "Italian"],
        "French is a Romance language; Parisian school French travelled with empire from Quebec to Dakar and still sets the written standard.",
    ),
    (
        "spanish",
        ["Spanish", "Español", "Castilian"],
        ["Spanish", "Catalan", "Portuguese", "French"],
        "Spanish is the most spoken Romance language; Latin America remade its vocabulary while the Real Academia still sits in Madrid.",
    ),
    (
        "italian",
        ["Italian", "Italiano"],
        ["Italian", "Spanish", "French", "Romanian"],
        "Modern Italian grew from Tuscan used by Dante; the Accademia della Crusca in Florence has watched the language since 1583.",
    ),
    (
        "portuguese",
        ["Portuguese", "Português"],
        ["Portuguese", "Spanish", "Catalan", "French"],
        "Portuguese sailed with explorers; Brazil alone now has more speakers than Portugal, Angola, and Mozambique combined.",
    ),
    (
        "catalan",
        ["Catalan", "Català"],
        ["Catalan", "Spanish", "French", "Portuguese"],
        "Catalan is the Romance language of Catalonia, Valencia, and the Balearics; it sits between French and Spanish without being a dialect of either.",
    ),
    (
        "romanian",
        ["Romanian", "Română"],
        ["Romanian", "Italian", "French", "Spanish"],
        "Romanian is the easternmost major Romance language, surrounded by Slavic and Hungarian neighbours yet still plainly Latin at its core.",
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
        ["Dutch", "Afrikaans", "German", "Luxembourgish"],
        "Dutch straddles German and English; it is West Germanic, and Afrikaans later split from Cape Dutch without quite becoming a dialect.",
    ),
    (
        "german",
        ["German", "Deutsch"],
        ["German", "Luxembourgish", "Dutch", "Afrikaans"],
        "German is the EU's largest mother tongue; Hochdeutsch was forged by printers, Luther's Bible, and nineteenth-century school reform.",
    ),
    (
        "afrikaans",
        ["Afrikaans"],
        ["Afrikaans", "Dutch", "German", "Luxembourgish"],
        "Afrikaans grew from Cape Dutch in South Africa and Namibia; it shed much of Dutch grammar while staying close enough for careful readers to follow.",
    ),
    (
        "luxembourgish",
        ["Luxembourgish", "Lëtzebuergesch"],
        ["Luxembourgish", "German", "Dutch", "Afrikaans"],
        "Luxembourgish is a Moselle Franconian tongue now official in Luxembourg; German and French sit beside it on street signs and in school.",
    ),
    (
        "polish",
        ["Polish", "Polski"],
        ["Polish", "Czech or Slovak", "Russian", "Bulgarian"],
        "Polish is West Slavic in Latin script; stubborn consonant clusters and nasal vowels set it apart from its Czech and Slovak cousins.",
    ),
    (
        "russian",
        ["Russian", "Russkiy"],
        ["Russian", "Polish", "Bulgarian", "Serbian or Croatian"],
        "Russian is East Slavic; Church Slavonic and a Peter-the-Great trim of Cyrillic still sit under the modern literary language.",
    ),
    (
        "bulgarian",
        ["Bulgarian"],
        ["Bulgarian", "Serbian or Croatian", "Russian", "Polish"],
        "Bulgarian is South Slavic; it dropped noun cases and uses a definite article as a suffix, unlike Russian or Polish.",
    ),
    (
        "serbian-croatian",
        ["Serbian or Croatian", "Serbian", "Croatian", "Bosnian", "Serbo-Croatian"],
        ["Serbian or Croatian", "Bulgarian", "Russian", "Czech or Slovak"],
        "Serbian and Croatian are one South Slavic language with two names and two scripts; Bosnian and Montenegrin sit on the same continuum.",
    ),
    (
        "czech-slovak",
        ["Czech or Slovak", "Czech", "Slovak"],
        ["Czech or Slovak", "Polish", "Russian", "Bulgarian"],
        "Czech and Slovak were one literary world for centuries; speakers still follow each other with little trouble across the old federal border.",
    ),
    (
        "chinese",
        ["Chinese", "Mandarin", "Mandarin Chinese", "Putonghua"],
        ["Chinese", "Japanese", "Korean", "Burmese"],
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
        ["Vietnamese", "Thai", "Burmese", "Chinese"],
        "Vietnamese is Austroasiatic and tonal; a Latin script with tone marks replaced chữ Nôm after French colonial schooling.",
    ),
    (
        "thai",
        ["Thai"],
        ["Thai", "Vietnamese", "Burmese", "Chinese"],
        "Thai is a tonal Tai language with no spaces between words; politeness particles do much of the social work that European grammar puts in endings.",
    ),
    (
        "burmese",
        ["Burmese", "Myanmar"],
        ["Burmese", "Thai", "Chinese", "Vietnamese"],
        "Burmese is Tibeto-Burman; its circular script and register of polite particles mark official Myanmar speech in Yangon and Mandalay.",
    ),
    (
        "finnish",
        ["Finnish", "Suomi"],
        ["Finnish", "Estonian", "Hungarian", "Turkish"],
        "Finnish is Uralic, not Indo-European; vowel harmony and long compound words make it a cousin of Estonian, not of Swedish.",
    ),
    (
        "estonian",
        ["Estonian", "Eesti"],
        ["Estonian", "Finnish", "Hungarian", "Latvian"],
        "Estonian is Finnic like Finnish; three degrees of consonant length and a lost vowel harmony make it the southern sibling across the gulf.",
    ),
    (
        "hungarian",
        ["Hungarian", "Magyar"],
        ["Hungarian", "Finnish", "Estonian", "Turkish"],
        "Hungarian is Ugric, not Indo-European; Magyar stands alone in Central Europe with vowel harmony and case piled on case.",
    ),
    (
        "turkish",
        ["Turkish", "Türkçe"],
        ["Turkish", "Kazakh", "Persian", "Hungarian"],
        "Turkish is Turkic with vowel harmony; Atatürk's 1920s alphabet reform swapped Arabic letters for Latin almost overnight.",
    ),
    (
        "kazakh",
        ["Kazakh", "Qazaq"],
        ["Kazakh", "Turkish", "Persian", "Hungarian"],
        "Kazakh is a Turkic language of the steppe; it has toggled Arabic, Latin, and Cyrillic scripts in a century and still shares agglutination with Turkish.",
    ),
    (
        "arabic",
        ["Arabic", "Al-Arabiyya"],
        ["Arabic", "Hebrew", "Persian", "Turkish"],
        "Arabic is Semitic and written right to left; Modern Standard Arabic is the news language tying dialects from Rabat to Baghdad.",
    ),
    (
        "hebrew",
        ["Hebrew"],
        ["Hebrew", "Arabic", "Persian", "Turkish"],
        "Modern Hebrew was revived for daily life in the twentieth century; biblical grammar returned as a spoken national language.",
    ),
    (
        "persian-farsi",
        ["Persian", "Farsi"],
        ["Persian", "Turkish", "Arabic", "Hindi"],
        "Persian, often called Farsi, is Iranian; it dropped most of the old case system and wrote Arabic script around an Indo-European core.",
    ),
    (
        "hindi",
        ["Hindi"],
        ["Hindi", "Bengali", "Tamil", "Persian"],
        "Hindi is Indo-Aryan in Devanagari; it shares grammar with Urdu while the two usually part company on script and formal vocabulary.",
    ),
    (
        "bengali",
        ["Bengali", "Bangla"],
        ["Bengali", "Hindi", "Tamil", "Persian"],
        "Bengali is Indo-Aryan; it is the language of Bangladesh and West Bengal, with its own script and a literary world from Tagore onward.",
    ),
    (
        "tamil",
        ["Tamil"],
        ["Tamil", "Hindi", "Bengali", "Thai"],
        "Tamil is Dravidian, not Indo-Aryan; it is classical and modern at once, spoken from Tamil Nadu to northern Sri Lanka and Singapore.",
    ),
    (
        "greek",
        ["Greek", "Ellinika"],
        ["Greek", "Turkish", "Bulgarian", "Serbian or Croatian"],
        "Greek is its own Hellenic branch of Indo-European; the alphabet has been stable in spirit since classical Athens.",
    ),
    (
        "latvian",
        ["Latvian", "Latviešu"],
        ["Latvian", "Lithuanian", "Estonian", "Finnish"],
        "Latvian is Baltic, a small Indo-European branch shared only with Lithuanian; Estonian next door is Uralic and only a neighbour, not a cousin.",
    ),
    (
        "lithuanian",
        ["Lithuanian", "Lietuvių"],
        ["Lithuanian", "Latvian", "Estonian", "Polish"],
        "Lithuanian is the more archaic Baltic language; its conservative grammar is a favourite of linguists reconstructing Proto-Indo-European.",
    ),
    (
        "indonesian-malay",
        ["Indonesian or Malay", "Indonesian", "Malay", "Bahasa Indonesia", "Bahasa Melayu"],
        ["Indonesian or Malay", "Filipino", "Thai", "Vietnamese"],
        "Indonesian and Malay are one Austronesian language with two school standards; Bahasa Indonesia was agreed as a national language in 1928.",
    ),
    (
        "filipino",
        ["Filipino", "Tagalog"],
        ["Filipino", "Indonesian or Malay", "Thai", "Vietnamese"],
        "Filipino is built on Tagalog with Spanish and English loans; it is Austronesian, like Malay, and the capital Manila is its anchor.",
    ),
    (
        "swahili",
        ["Swahili", "Kiswahili"],
        ["Swahili", "Arabic", "Indonesian or Malay", "Hindi"],
        "Swahili spread as a coastal Bantu trade language on the Indian Ocean; Arabic loanwords sit on a grammar that is still firmly Bantu.",
    ),
    (
        "georgian",
        ["Georgian", "Kartuli"],
        ["Georgian", "Turkish", "Russian", "Kazakh"],
        "Georgian is Kartvelian, a family of the Caucasus with no proven cousins; its unique alphabet and consonant clusters mark speech from Tbilisi.",
    ),
    (
        "gaelic-irish",
        ["Irish", "Irish Gaelic", "Gaeilge"],
        ["Irish", "Luxembourgish", "Catalan", "Romanian"],
        "Irish is a Celtic language; broad and slender consonants and initial mutations make it a cousin of Scottish Gaelic, not of English.",
    ),
]


def card(slug: str, answers: list[str], choices: list[str], note: str) -> dict:
    audio = f"/audio/languages/{slug}.mp3"
    path = ROOT / "public" / audio.lstrip("/")
    if not path.is_file():
        raise SystemExit(f"Missing audio file {path}")
    return {
        "difficulty": AUDIO_LEVELS[slug],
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
    slugs = [slug for slug, *_ in ROWS]
    missing_levels = [slug for slug in slugs if slug not in AUDIO_LEVELS]
    extra_levels = [slug for slug in AUDIO_LEVELS if slug not in slugs]
    if missing_levels or extra_levels:
        raise SystemExit(f"AUDIO_LEVELS mismatch missing={missing_levels} extra={extra_levels}")
    missing = [slug for slug in slugs if not (AUDIO_DIR / f"{slug}.mp3").is_file()]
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
