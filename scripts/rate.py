"""One scale for the whole bank, aimed at a general pub quiz.

1 Opening — almost everyone.
2 Easy — a casual player.
3 Steady — fair without being obvious.
4 Pub regular — a normal team has a chance.
5 Proper quiz — someone on the team should know.
6 Tricky — the hard end of a normal round. Still not specialist.
7 Keen — you follow the subject, or you guess.
8 Specialist.
9 Fiendish.
10 Wipeout.

Levels 2–6 are the Pub setting. A question only stays there when a general
team could attempt it. Niche catalogue items, obscure countries' currencies
and codes, and numbered trivia sit at 7 or above.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COUNTRIES = json.loads((Path(__file__).resolve().parent / "source" / "countries.json").read_text())

# How well a general audience knows the country, not how hard any one fact is.
FAME = {
    1: "FRA GBR USA ITA ESP DEU JPN CHN EGY GRC IRL RUS IND MEX AUS BRA CAN",
    2: "PRT NLD BEL CHE SWE NOR DNK POL AUT ARG ZAF NZL TUR THA KOR SAU KEN MAR CUB PER CHL COL VNM IDN PHL PAK BGD FIN HUN CZE ISL UKR HRV SGP ISR NGA MYS ROU LUX",
    3: "BGR SRB SVN SVK EST LVA LTU IRQ IRN AFG SYR JOR LBN ARE QAT KWT ETH GHA TZA DZA TUN JAM VEN LKA MMR KAZ PRK CYP MLT GEO UKR",
}
TRICK_CAPITALS = {"AUS", "BRA", "CAN", "TUR", "CHE", "NZL", "NGA", "MAR", "MMR", "KAZ", "TZA", "ZAF", "BOL", "CIV", "LKA"}
EURO = {
    "FRA", "DEU", "ITA", "ESP", "NLD", "BEL", "PRT", "AUT", "IRL", "FIN", "GRC", "LUX",
    "SVN", "SVK", "EST", "LVA", "LTU", "HRV", "CYP", "MLT", "AND", "MCO", "SMR", "VAT", "BGR",
}
FAMOUS_ISO = {"US", "GB", "FR", "DE", "IT", "ES", "JP", "CN", "AU", "CA", "BR", "IN", "RU", "MX"}
KNOWN_MONEY = {
    "euro", "euros", "dollar", "dollars", "pound", "pounds", "sterling", "yen", "yuan",
    "renminbi", "rupee", "rupees", "franc", "francs", "peso", "pesos", "krone", "krona",
    "kroner", "kronor", "won", "real", "reais", "lira", "rand", "ruble", "rouble", "rubles",
}
COMMON_DEMONYMS = {
    "french", "german", "spanish", "italian", "british", "english", "american", "chinese",
    "japanese", "russian", "indian", "irish", "greek", "dutch", "swiss", "swedish", "polish",
    "australian", "brazilian", "canadian", "mexican", "egyptian", "portuguese", "belgian",
    "austrian", "argentine", "argentinian", "turkish", "korean", "thai", "danish", "norwegian",
    "finnish", "czech", "israeli", "scottish", "welsh", "cuban", "moroccan",
}
LANDMARK_YEARS = {
    1066, 1215, 1492, 1588, 1666, 1776, 1789, 1815, 1914, 1918, 1929, 1939, 1945, 1963, 1969, 1989, 2001,
}
# Asking for the president by number. Knowing the person is not the same as knowing the count.
PRESIDENT_NUMBER = {
    1: 2, 16: 3, 3: 5, 26: 5, 32: 5, 35: 4, 40: 5, 37: 5, 42: 5, 43: 5, 44: 5, 45: 4, 46: 5, 47: 4,
    2: 7, 4: 7, 7: 6, 28: 7, 33: 7, 34: 6, 36: 7, 39: 6, 41: 7,
}
EASY_ELEMENTS = {"hydrogen", "helium", "carbon", "nitrogen", "oxygen", "sodium", "iron", "copper", "silver", "gold", "chlorine", "calcium"}
MEDIUM_ELEMENTS = {
    "lithium", "beryllium", "boron", "fluorine", "neon", "magnesium", "aluminium", "aluminum",
    "silicon", "phosphorus", "sulfur", "sulphur", "argon", "potassium", "titanium", "chromium",
    "manganese", "cobalt", "nickel", "zinc", "bromine", "iodine", "tin", "lead", "mercury",
    "uranium", "platinum", "tungsten",
}
EASY_ATOMIC = {1: 3, 2: 5, 6: 4, 7: 5, 8: 4, 26: 5, 47: 5, 79: 4}
WELL_KNOWN_STATES = {
    "California", "Texas", "New York", "Florida", "Hawaii", "Alaska", "Georgia", "Illinois",
    "Massachusetts", "Colorado", "Arizona", "Nevada", "Tennessee", "Louisiana", "Washington",
}
TRICK_STATE_CAPITALS = {
    "Sacramento", "Albany", "Tallahassee", "Olympia", "Springfield", "Juneau", "Carson City",
    "Baton Rouge", "Lansing", "Saint Paul",
}
FAMOUS_NICKNAMES = {"golden state", "lone star state", "empire state", "sunshine state", "aloha state"}
SPOKEN = {
    "USA": "the united states",
    "GBR": "the united kingdom",
    "NLD": "the netherlands",
    "CZE": "czechia",
    "ARE": "the united arab emirates",
    "GEO": "the country of georgia",
    "CIV": "ivory coast",
    "COD": "the democratic republic of the congo",
    "COG": "the republic of the congo",
    "KOR": "south korea",
    "PRK": "north korea",
    "TUR": "turkey",
    "SWZ": "eswatini",
    "MMR": "myanmar",
    "MKD": "north macedonia",
    "TLS": "east timor",
    "CPV": "cape verde",
    "DOM": "the dominican republic",
    "CAF": "the central african republic",
    "GMB": "the gambia",
    "BHS": "the bahamas",
    "PHL": "the philippines",
    "VAT": "vatican city",
}


def clamp(level: int) -> int:
    return max(1, min(10, int(level)))


def _fame_by_name() -> dict[str, int]:
    by_code = {1: set(), 2: set(), 3: set()}
    for level, codes in FAME.items():
        by_code[level] = set(codes.split())
    names: dict[str, int] = {}
    for country in COUNTRIES:
        code = country["cca3"]
        fame = 1 if code in by_code[1] else 2 if code in by_code[2] else 3 if code in by_code[3] else 4
        spoken = SPOKEN.get(code, country["name"].casefold())
        names[spoken] = fame
        names[country["name"].casefold()] = fame
        bare = re.sub(r"^the ", "", spoken)
        names[bare] = fame
    names["england"] = 1
    names["scotland"] = 2
    names["wales"] = 2
    names["northern ireland"] = 3
    return names


FAME_OF = _fame_by_name()
TRICK_NAMES = set()
for country in COUNTRIES:
    if country["cca3"] in TRICK_CAPITALS:
        spoken = SPOKEN.get(country["cca3"], country["name"].casefold())
        TRICK_NAMES.add(spoken)
        TRICK_NAMES.add(re.sub(r"^the ", "", spoken))
        TRICK_NAMES.add(country["name"].casefold())


def fame_of(name: str) -> int:
    key = name.casefold().strip()
    key = re.sub(r"^the ", "", key)
    if key in FAME_OF:
        return FAME_OF[key]
    return FAME_OF.get(name.casefold().strip(), 4)


def capital_level(name: str) -> int:
    fame = fame_of(name)
    base = {1: 1, 2: 3, 3: 6, 4: 8}[fame]
    key = re.sub(r"^the ", "", name.casefold().strip())
    if key in TRICK_NAMES or name.casefold().strip() in TRICK_NAMES:
        return clamp(base + (3 if fame <= 2 else 2))
    return base


def catalogue(original: int) -> int:
    """A hand rank of 1 is a household work. 4 and above is a deep cut."""
    ladder = {1: 1, 2: 3, 3: 5, 4: 7, 5: 8, 6: 9}
    if original >= 7:
        return 10
    return ladder.get(original, 8)


def composer(original: int) -> int:
    ladder = {1: 2, 2: 3, 3: 4, 4: 5, 5: 7, 6: 8}
    if original >= 7:
        return 9
    return ladder.get(original, 7)


def shakespeare(original: int) -> int:
    ladder = {1: 1, 2: 3, 3: 5, 4: 6, 5: 7, 6: 8}
    if original >= 7:
        return 9
    return ladder.get(original, 6)


def public_note(note: str) -> str:
    if not note:
        return ""
    sentences = re.split(r"(?<=[.!?])\s+", note.strip())
    kept = [
        sentence
        for sentence in sentences
        if not re.search(r"accept|allowed|any of those|any one is", sentence, re.I)
    ]
    return " ".join(kept).strip()


def _tail(prompt: str, prefix: str) -> str:
    if prompt.casefold().startswith(prefix.casefold()):
        return prompt[len(prefix) :].rstrip("?").strip()
    return ""


def rate(prompt: str, answers: list[str], category: str, kind: str, original: int) -> int:
    text = prompt.strip()
    lower = text.casefold()
    answer = (answers[0] if answers else "").strip()
    answer_l = answer.casefold()

    ordinal = re.search(r"the (\d+)(?:st|nd|rd|th) president of the united states", lower)
    if ordinal:
        number = int(ordinal.group(1))
        return PRESIDENT_NUMBER.get(number, 8)

    if lower.startswith("what is the chemical symbol for "):
        element = _tail(text, "What is the chemical symbol for ").casefold()
        if element in EASY_ELEMENTS:
            return 2
        if element in MEDIUM_ELEMENTS:
            return 6
        return 8
    if lower.startswith("which element has the chemical symbol "):
        if answer_l in EASY_ELEMENTS:
            return 3
        if answer_l in MEDIUM_ELEMENTS:
            return 6
        return 8
    if lower.startswith("what is the atomic number of "):
        element = _tail(text, "What is the atomic number of ").casefold()
        if element in {"hydrogen", "carbon", "oxygen", "gold"}:
            return 4
        if element in EASY_ELEMENTS:
            return 5
        if element in MEDIUM_ELEMENTS:
            return 8
        return 10
    atomic = re.search(r"atomic number (\d+)", lower)
    if atomic and lower.startswith("which element has atomic number"):
        number = int(atomic.group(1))
        if number in EASY_ATOMIC:
            return EASY_ATOMIC[number]
        if number <= 10:
            return 7
        if number <= 36:
            return 8
        return 10

    if "postal abbreviation for the us state" in lower:
        return 6 if answer in {"CA", "NY", "TX", "FL"} else 8
    if "common nickname for the us state" in lower:
        return 6 if answer_l in FAMOUS_NICKNAMES else 8
    if "us census regions" in lower:
        return 8
    state = _tail(text, "What is the capital of the US state of ")
    if state:
        if state not in WELL_KNOWN_STATES:
            return 8
        if answer in TRICK_STATE_CAPITALS:
            return 6
        return 4
    if lower.startswith("which us state has "):
        return 8

    if "canadian province" in lower or "canadian territory" in lower:
        return 5 if any(name in lower for name in ("ontario", "quebec", "british columbia")) else 7
    if "australian state or territory" in lower:
        easy = ("new south wales", "victoria", "queensland")
        return 4 if any(name in lower for name in easy) else 7

    subject = _tail(text, "What is the capital of ")
    if subject and "us state" not in lower:
        return capital_level(subject)
    if lower.startswith("which country has ") and " as its capital" in lower:
        # The country is the answer, so fame follows that.
        return clamp(capital_level(answer) + 1)
    subject = _tail(text, "On which continent is ")
    if subject:
        fame = fame_of(subject)
        return {1: 1, 2: 1, 3: 2, 4: 3}[fame]
    subject = _tail(text, "In which region is ")
    if subject:
        fame = fame_of(subject)
        return {1: 5, 2: 6, 3: 8, 4: 9}[fame]
    subject = _tail(text, "What is the currency of ")
    if subject:
        fame = fame_of(subject)
        tokens = set(re.findall(r"[a-z]+", answer_l))
        if tokens & {"euro", "euros"}:
            return 2 if fame <= 2 else 4 if fame == 3 else 6
        if tokens & KNOWN_MONEY and fame == 1:
            return 3
        if tokens & KNOWN_MONEY and fame == 2:
            return 5
        return 8 if fame <= 3 else 9
    subject = _tail(text, "What do you call a person from ")
    if subject:
        if answer_l in COMMON_DEMONYMS:
            return 2
        fame = fame_of(subject)
        return {1: 4, 2: 6, 3: 8, 4: 9}[fame]
    if "shares a land border with" in lower:
        subject = text.split(" with ", 1)[-1].rstrip("?").strip()
        fame = fame_of(subject)
        return {1: 4, 2: 5, 3: 7, 4: 9}[fame]
    if "iso country code" in lower:
        if answer.upper() in FAMOUS_ISO:
            return 6
        subject = _tail(text, "What is the two-letter ISO country code for ")
        fame = fame_of(subject)
        return 8 if fame <= 2 else 9

    nato = re.search(r"letter ([a-z])\?$", lower)
    if "nato phonetic alphabet" in lower and nato:
        letter = nato.group(1).upper()
        if letter in "ABC":
            return 3
        if letter in "DEFGHIJKL":
            return 6
        return 8
    greek = re.search(r"letter number (\d+) in the greek alphabet", lower)
    if greek:
        number = int(greek.group(1))
        if number <= 3:
            return 2
        if number <= 7:
            return 5
        return 8

    if "shakespeare play" in lower:
        return shakespeare(original)
    if lower.startswith("who recorded ") or lower.startswith("who wrote ") or lower.startswith("who directed "):
        return catalogue(original)
    if lower.startswith("who created ") or lower.startswith("who sculpted ") or lower.startswith("who painted "):
        return catalogue(original)
    if lower.startswith("who composed "):
        return composer(original)

    if kind == "year":
        years = [int(piece) for piece in re.findall(r"\d{3,4}", answer)]
        if years and years[0] in LANDMARK_YEARS:
            return min(original, 4)
        if original >= 4:
            return clamp(max(7, original + 2))
        if original == 3:
            return 5

    if category == "Mythology" and original >= 5:
        return clamp(max(7, original))

    return clamp(original)
