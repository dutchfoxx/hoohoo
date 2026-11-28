#!/usr/bin/env python3
"""Build the Maps question bank from Natural Earth 50m layers."""

from __future__ import annotations

import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from map_difficulty import (  # noqa: E402
    PIN_CAPITAL,
    capital_difficulty,
    country_difficulty,
    lake_difficulty,
    outline_difficulty,
    river_difficulty,
)
from map_facts import capital_fact, country_fact, lake_fact, river_fact  # noqa: E402
from geo_features import FEATURES, index_features  # noqa: E402
from render_maps import CONTINENT_SLUG, country_code, feature_bbox, load_layer  # noqa: E402

OUT = Path(__file__).resolve().parent / "bank" / "maps.json"

# Dependencies, SARs, and unrecognised states we do not treat as quiz countries.
SKIP_CODES = {
    "ALD",  # Åland
    "ABW",  # Aruba
    "CUW",  # Curaçao
    "GRL",  # Greenland
    "GGY",  # Guernsey
    "HKG",
    "IMN",
    "JEY",
    "MAC",
    "CYN",  # Northern Cyprus
    "SXM",
    "SOL",  # Somaliland
    "ATA",
}

COUNTRY_NAMES = {
    "USA": "United States",
    "GBR": "United Kingdom",
    "COD": "Democratic Republic of the Congo",
    "COG": "Republic of the Congo",
    "CIV": "Ivory Coast",
    "TZA": "Tanzania",
    "SRB": "Serbia",
    "SWZ": "Eswatini",
    "TLS": "East Timor",
    "CZE": "Czechia",
    "NLD": "Netherlands",
    "VAT": "Vatican City",
    "KOR": "South Korea",
    "PRK": "North Korea",
    "LAO": "Laos",
    "MDA": "Moldova",
    "MKD": "North Macedonia",
    "BHS": "The Bahamas",
    "FSM": "Micronesia",
    "BRN": "Brunei",
    "GMB": "The Gambia",
}

COUNTRY_ALIASES: dict[str, list[str]] = {
    "USA": ["USA", "US", "America", "United States of America"],
    "GBR": ["UK", "Great Britain", "Britain"],
    "NLD": ["Holland", "Nederland"],
    "DEU": ["Deutschland"],
    "ESP": ["España", "Espana"],
    "ITA": ["Italia"],
    "GRC": ["Hellas", "Ellada"],
    "FIN": ["Suomi"],
    "SWE": ["Sverige"],
    "NOR": ["Norge"],
    "DNK": ["Danmark"],
    "AUT": ["Österreich", "Osterreich"],
    "POL": ["Polska"],
    "HUN": ["Magyarország", "Magyarorszag"],
    "JPN": ["Nihon", "Nippon"],
    "EGY": ["Misr"],
    "CZE": ["Czech Republic", "Česko", "Cesko"],
    "CHE": ["Schweiz", "Suisse", "Svizzera"],
    "CIV": ["Côte d'Ivoire", "Cote d'Ivoire"],
    "COD": ["DRC", "DR Congo", "Congo-Kinshasa"],
    "COG": ["Congo", "Congo-Brazzaville"],
    "MMR": ["Burma"],
    "IRN": ["Persia"],
    "TUR": ["Türkiye"],
    "KOR": ["Republic of Korea"],
    "PRK": ["DPRK", "DPR Korea"],
    "SWZ": ["Swaziland"],
    "TLS": ["Timor-Leste", "Timor Leste"],
    "VAT": ["Vatican", "Holy See"],
    "TZA": ["United Republic of Tanzania"],
    "ARE": ["UAE", "Emirates"],
    "RUS": ["Russian Federation"],
    "LAO": ["Lao PDR"],
    "MDA": ["Republic of Moldova"],
    "MKD": ["Macedonia"],
    "BHS": ["Bahamas"],
    "GMB": ["Gambia"],
    "FSM": ["Federated States of Micronesia"],
    "KNA": ["St Kitts and Nevis", "St. Kitts and Nevis"],
    "VCT": ["St Vincent and the Grenadines", "St. Vincent"],
    "STP": ["Sao Tome and Principe", "São Tomé and Príncipe"],
    "BFA": ["Burkina"],
    "CAF": ["CAR", "Central African Rep."],
    "DOM": ["Dominican Rep."],
    "BIH": ["Bosnia"],
    "GNQ": ["Equatorial Guinea"],
    "PNG": ["PNG"],
    "NZL": ["NZ"],
}

CAPITAL_ALIASES: dict[str, list[str]] = {
    "USA": ["Washington DC", "Washington", "DC", "D.C.", "Washington D.C."],
    "KAZ": ["Astana", "Nur-Sultan"],
    "ZAF": ["Pretoria", "Cape Town"],
    "BOL": ["Sucre", "La Paz"],
    "MMR": ["Naypyidaw", "Nay Pyi Taw", "Rangoon", "Yangon"],
    "CIV": ["Yamoussoukro", "Abidjan"],
    "TZA": ["Dodoma", "Dar es Salaam"],
    "LKA": ["Sri Jayawardenepura Kotte", "Sri Jayawardenepura", "Kotte", "Colombo"],
    "NLD": ["The Hague", "Den Haag", "Amsterdam"],
    "BRA": ["Brasilia"],
    "MEX": ["Ciudad de México", "CDMX"],
    "CHN": ["Peking"],
    "UKR": ["Kiev"],
    "BLR": ["Minsk"],
    "IND": ["Delhi"],
    "VAT": ["Vatican", "Holy See"],
}

CAPITAL_CANONICAL: dict[str, str] = {
    "USA": "Washington, D.C.",
    "KAZ": "Astana",
    "ZAF": "Pretoria",
    "BOL": "Sucre",
    "MMR": "Naypyidaw",
    "CIV": "Yamoussoukro",
    "TZA": "Dodoma",
    "LKA": "Colombo",
}

# Tributaries, distributaries, and headwaters — drawn with the parent instead.
SKIP_RIVERS = {
    "Albert Nile",
    "White Nile",
    "Blue Nile",
    "Victoria Nile",
    "Mountain Nile",
    "Kagera",
    "Abay",
    "Tongtian",
    "Tuotuo",
    "Damqogkanbab",
    "Dihang",
    "Nmai",
    "Borcea",
    "Braco Menor",
    "Nederrijn",
    "Waal",
    "Lek",
    "Madison",
    "Lualaba",
    "Ucayali",
    "Hongshui",
    "Nanpan",
    "Xi",
    "Xun",
    "Za",
    "Quan",
    "Shiquan",
    "Hailar",
    "Ergun",
    "Ideriyn",
    "Kyzyl-Khem",
    "Malyy Yenisey",
    "Verkhniy Yenisey",
    "Shishhid Gol",
    "Teslin",
    "Sukhona",
    "St. Clair",
    "Weir",
    "Barwon",
    "Bafing",
    "Kibali",
    "Uele",
    "Indaiá",
    "Neuquén",
    "Gharraf Canal",
    "Shatt al Arab",
    "Paranaíba",
    "Araguaia",
    "Guaporé",
    "Mamoré",
    "Benue",
    "Bénoué",
    "Kasai",
    "Ubangi",
    "Shire",
    "Vaal",
    "Peace",
    "Slave",
    "North Saskatchewan",
    "Saskatchewan",
    "Allegheny",
    "Angara",
    "Aldan",
    "Selenge (Selenga)",
    "Severnaya Dvina",
    "Niagara",
}

RIVER_CANON = {
    "Amazonas": "Amazon",
    "Ayeyarwady": "Irrawaddy",
    "Al Furat": "Euphrates",
    "Firat": "Euphrates",
    "Dicle": "Tigris",
    "Rhein": "Rhine",
    "Dnepre": "Dnieper",
    "Ertis": "Irtysh",
    "Sénégal": "Senegal",
    "São  Francisco": "São Francisco",
    "São Francisco": "São Francisco",
    "Huang": "Yellow",
    "Donau": "Danube",
    "Paraná": "Paraná",
    "Nu": "Salween",
}

RIVER_ALIASES: dict[str, list[str]] = {
    "Amazon": ["Amazon River", "Amazonas"],
    "Nile": ["The Nile", "River Nile"],
    "Mississippi": ["Mississippi River", "The Mississippi"],
    "Danube": ["The Danube", "River Danube", "Donau"],
    "Yangtze": ["Yangtze River", "Chang Jiang"],
    "Congo": ["Congo River", "Zaire", "Zaire River"],
    "Yellow": ["Yellow River", "Huang He", "Huang"],
    "Rhine": ["River Rhine", "The Rhine", "Rhein"],
    "Ganges": ["Ganga", "The Ganges"],
    "Volga": ["The Volga", "Volga River"],
    "Thames": ["River Thames", "The Thames"],
    "Seine": ["River Seine", "The Seine"],
    "Irrawaddy": ["Ayeyarwady", "Irrawaddy River"],
    "Euphrates": ["Euphrates River", "Al Furat", "Firat"],
    "Tigris": ["Tigris River", "Dicle"],
    "Paraná": ["Parana", "Paraná River"],
    "St. Lawrence": ["Saint Lawrence", "St Lawrence"],
    "São Francisco": ["Sao Francisco", "São Francisco River"],
    "Senegal": ["Sénégal", "Senegal River"],
    "Salween": ["Salween River", "Nu River", "Nu"],
    "Dnieper": ["Dnipro", "Dnieper River", "Dnepre"],
    "Yenisey": ["Yenisei", "Yenisey River"],
    "Irtysh": ["Ertis", "Irtysh River"],
    "Jordan": ["Jordan River", "River Jordan"],
}

RIVER_DRAW: dict[str, list[str]] = {
    "Nile": ["Nile", "White Nile", "Blue Nile", "Victoria Nile", "Albert Nile"],
    "Amazon": ["Amazonas"],
    "Congo": ["Congo", "Lualaba"],
    "Yangtze": ["Yangtze"],
    "Danube": ["Danube", "Donau"],
    "Rhine": ["Rhine", "Rhein"],
    "Yellow": ["Yellow", "Huang"],
}

MUST_RIVERS = {
    "Thames",
    "Seine",
    "Rhine",
    "Loire",
    "Po",
    "Elbe",
    "Hudson",
    "Jordan",
    "Tagus",
    "Rhône",
    "Rhone",
    "Vistula",
    "Garonne",
    "Ebro",
    "Fraser",
}

FAMOUS_LAKES = {
    "Superior",
    "Huron",
    "Michigan",
    "Erie",
    "Ontario",
    "Victoria",
    "Tanganyika",
    "Malawi",
    "Baikal",
    "Titicaca",
    "Great Bear",
    "Great Slave",
    "Winnipeg",
    "Ladoga",
    "Onega",
    "Chad",
    "Geneva",
    "Dead Sea",
    "Volta",
    "Nasser",
    "Kariba",
    "Turkana",
    "Albert",
    "Edward",
    "Kivu",
    "Tana",
    "Nicaragua",
    "Great Salt",
    "Issyk-Kul",
    "Urmia",
    "Van",
    "Sevan",
    "Qinghai",
    "Tonlé Sap",
    "Balaton",
    "Tahoe",
    "Toba",
    "Taupo",
    "Biwa",
    "Constance",
    "Peipus",
    "Okeechobee",
    "Athabasca",
    "Balkhash",
    "Eyre North",
    "Assal",
    "Managua",
    "Galilee",
    "Sea of Galilee",
    "Aral",
    "Vänern",
    "Vättern",
    "Mälaren",
    "Skadar",
    "Como",
    "Garda",
    "Nyasa",
}


def unique_names(*values: str) -> list[str]:
    seen: set[str] = set()
    out: list[str] = []
    for value in values:
        text = " ".join(value.replace("  ", " ").split()).strip()
        if not text:
            continue
        key = text.casefold()
        if key in seen:
            continue
        seen.add(key)
        out.append(text)
    return out


def place_names(props: dict) -> list[str]:
    chunks: list[str] = []
    for key in ("NAME_EN", "NAME", "NAMEASCII", "NAMEPAR", "NAMEALT", "LS_NAME"):
        raw = str(props.get(key) or "")
        for chunk in raw.replace("|", "/").replace(";", "/").split("/"):
            chunk = chunk.strip()
            if not chunk:
                continue
            chunks.append(chunk)
            if "-" in chunk:
                left, right = chunk.split("-", 1)
                if left.isalpha() and right.isalpha() and len(left) >= 4 and len(right) >= 4:
                    chunks.append(left)
                    chunks.append(right)
    return unique_names(*chunks)


def slug(value: str) -> str:
    text = (
        value.lower()
        .replace("&", " and ")
        .replace(".", "")
        .replace(",", "")
        .replace("'", "")
        .replace("é", "e")
        .replace("á", "a")
        .replace("ã", "a")
        .replace("ó", "o")
        .replace("ö", "o")
        .replace("ä", "a")
        .replace("ü", "u")
        .replace("ø", "o")
        .replace("/", " ")
        .replace(" ", "-")
    )
    return "".join(ch if ch.isalnum() or ch == "-" else "-" for ch in text).strip("-")


def included_country(feature: dict) -> bool:
    props = feature["properties"]
    code = country_code(feature)
    if not code or code in SKIP_CODES:
        return False
    if props.get("CONTINENT") == "Antarctica":
        return False
    kind = props.get("TYPE")
    if kind in {"Sovereign country", "Country", "Sovereignty", "Disputed"}:
        return True
    return code == "PSX"


def display_country(feature: dict) -> str:
    props = feature["properties"]
    code = country_code(feature)
    if code in COUNTRY_NAMES:
        return COUNTRY_NAMES[code]
    name = str(props.get("NAME") or "")
    admin = str(props.get("ADMIN") or name)
    if "." in name or len(name) < 3:
        return admin
    return name


def country_aliases(feature: dict, canonical: str) -> list[str]:
    props = feature["properties"]
    code = country_code(feature)
    extras = list(COUNTRY_ALIASES.get(code, []))
    for key in ("NAME", "ADMIN", "ABBREV", "FORMAL_EN", "NAME_LONG"):
        value = str(props.get(key) or "").strip()
        if value and value.casefold() != canonical.casefold() and "." not in value:
            extras.append(value)
    seen = {canonical.casefold()}
    out: list[str] = []
    for extra in extras:
        if extra.casefold() in seen:
            continue
        seen.add(extra.casefold())
        out.append(extra)
    return out


# Same-continent hash picks can leave a hard capital next to famous names.
# Play feedback: Thimphu was deductible because Nicosia / Islamabad / Beirut
# are too well known; African level-5 capitals keep all four options obscure.
CAPITAL_FOIL_OVERRIDES: dict[str, list[str]] = {
    "BTN": ["Maseru", "Mbabane", "Lilongwe"],
}


def foils(answer_key: str, continent: str, pool: list[tuple[str, str, str]], n: int = 3) -> list[str]:
    rest = [item for item in pool if item[0] != answer_key]
    rest.sort(key=lambda item: hashlib.sha1(f"{answer_key}:{item[0]}".encode()).hexdigest())
    same = [item for item in rest if item[2] == continent]
    picked = same + [item for item in rest if item not in same]
    names: list[str] = []
    seen = {answer_key.casefold()}
    for _, name, _ in picked:
        if name.casefold() in seen:
            continue
        names.append(name)
        seen.add(name.casefold())
        if len(names) == n:
            break
    if len(names) < n:
        raise SystemExit(f"Not enough foils for {answer_key}")
    return names


def card(
    *,
    topic: str,
    difficulty: int,
    prompt: str,
    answers: list[str],
    choices: list[str],
    note: str,
    family: str,
    subtype: str,
    image: str,
    image_alt: str,
    spec: dict,
    pin_target: str | None = None,
    pin_max: int | None = None,
) -> dict:
    item = {
        "difficulty": difficulty,
        "prompt": prompt,
        "answers": answers,
        "kind": "place",
        "note": note,
        "family": family,
        "subtype": subtype,
        "topic": topic,
        "choices": choices,
        "image": image,
        "imageAlt": image_alt,
        "map": spec,
    }
    if pin_target:
        item["pinTarget"] = pin_target
    if pin_max is not None:
        item["pinMax"] = pin_max
    return item


def lake_area(feature: dict) -> float:
    box = feature_bbox(feature)
    if box is None:
        return 0.0
    return max(0.0, (box[2] - box[0]) * (box[3] - box[1]))


def lake_answers(name: str, name_en: str) -> list[str]:
    english = name_en or name
    canonical = english
    lower = english.casefold()
    if lower in {"dead sea", "sea of galilee", "north aral sea", "south aral sea"}:
        if "aral" in lower:
            canonical = "Aral Sea"
        else:
            canonical = english
    elif lower.startswith("lake "):
        canonical = english
    elif " " not in english and lower not in {"vänern", "vättern", "mälaren", "issyk-kul"}:
        canonical = f"Lake {english}"
    elif english in {"Bodensee"}:
        canonical = "Lake Constance"
    elif english in {"Qinghai"}:
        canonical = "Qinghai Lake"
    elif english in {"Biwa"}:
        canonical = "Lake Biwa"
    elif english in {"Tonlé Sap"}:
        canonical = "Tonlé Sap"
    answers = [canonical]
    if canonical.casefold().startswith("lake "):
        answers.append(canonical[5:])
    if english.casefold() != canonical.casefold():
        answers.append(english)
    if name.casefold() not in {item.casefold() for item in answers}:
        answers.append(name)
    return answers


def collect_rivers(rivers: list[dict]) -> list[tuple[str, list[str], list[str], int]]:
    grouped: dict[str, dict] = {}
    for feature in rivers:
        if feature["properties"].get("featurecla") != "River":
            continue
        raw = (feature["properties"].get("name_en") or feature["properties"].get("name") or "").strip()
        if not raw or raw in SKIP_RIVERS:
            continue
        lowered = raw.casefold()
        if any(token in lowered for token in ("branch", "protoka", "bratul", "delta")):
            continue
        rank = int(feature["properties"].get("scalerank") or 99)
        if rank > 4 and raw not in MUST_RIVERS and RIVER_CANON.get(raw, raw) not in MUST_RIVERS:
            continue
        canon = RIVER_CANON.get(raw, raw)
        entry = grouped.setdefault(canon, {"rank": rank, "draw": set(), "raw": set()})
        entry["rank"] = min(entry["rank"], rank)
        entry["draw"].add(raw)
        entry["raw"].add(raw)
    extra = []
    for canon, entry in grouped.items():
        for name in RIVER_DRAW.get(canon, []):
            entry["draw"].add(name)
        answers = [canon, *RIVER_ALIASES.get(canon, [])]
        extra.append((slug(canon), answers, sorted(entry["draw"]), river_difficulty(canon)))
    extra.sort(key=lambda item: (item[3], item[1][0]))
    return extra


def collect_lakes(lakes: list[dict]) -> list[tuple[str, str, list[str], int]]:
    candidates: list[tuple[float, str, str]] = []
    for feature in lakes:
        props = feature["properties"]
        if props.get("featurecla") not in {"Lake", "Alkaline Lake"}:
            continue
        name = (props.get("name") or "").strip()
        name_en = (props.get("name_en") or "").strip()
        if not name:
            continue
        if "reservoir" in name.casefold() or "represa" in name.casefold():
            continue
        candidates.append((lake_area(feature), name, name_en))
    candidates.sort(key=lambda item: item[0], reverse=True)

    picked: dict[str, tuple[str, list[str], int, float]] = {}
    for area, name, name_en in candidates:
        english = name_en or name
        answers = lake_answers(name, name_en)
        canon = answers[0]
        famous = any(token.casefold() in english.casefold() or token.casefold() in name.casefold() for token in FAMOUS_LAKES)
        if not famous and area < 0.35 and len(picked) > 40:
            continue
        if lake_difficulty(canon) >= 5:
            continue
        key = canon.casefold()
        if "aral" in key:
            key = "aral sea"
            canon = "Aral Sea"
            answers = ["Aral Sea", "Aral", "North Aral Sea", "South Aral Sea"]
        if "nyanza" in key or "victoria" in key:
            key = "lake victoria"
            canon = "Lake Victoria"
            answers = ["Lake Victoria", "Victoria", "Nyanza", "Lake Nyanza"]
        if key in picked and picked[key][3] >= area:
            continue
        picked[key] = (name, answers, lake_difficulty(canon), area)

    items = []
    for key, (match, answers, rank, _area) in sorted(picked.items(), key=lambda item: item[1][3], reverse=True):
        items.append((slug(answers[0]), match, answers, rank))
    return items


def main() -> None:
    countries = load_layer("countries")
    places = load_layer("places")
    rivers = load_layer("rivers")
    lakes = load_layer("lakes")

    selected = [feature for feature in countries if included_country(feature)]
    if len(selected) < 180:
        raise SystemExit(f"Expected a full country set, got {len(selected)}")

    country_rows: list[tuple[str, str, list[str], int, str, list[str]]] = []
    country_pool: list[tuple[str, str, str]] = []
    for feature in selected:
        code = country_code(feature)
        name = display_country(feature)
        aliases = country_aliases(feature, name)
        continent = str(feature["properties"].get("CONTINENT") or "Unknown")
        iso = str(feature["properties"].get("ISO_A3") or "")
        also = [iso] if iso and iso not in {code, "-99"} else []
        difficulty = country_difficulty(code, feature["properties"].get("LABELRANK"))
        country_rows.append((code, name, aliases, difficulty, continent, also))
        country_pool.append((code, name, continent))

    capital_rows: list[tuple[str, str, list[str], int, str, list[str]]] = []
    capital_pool: list[tuple[str, str, str]] = []
    for feature, (code, country_name, _aliases, difficulty, continent, also) in zip(selected, country_rows):
        codes = {code, *also}
        place = None
        for wanted in ("Admin-0 capital", "Admin-0 capital alt", "Admin-0 region capital"):
            for candidate in places:
                if candidate["properties"].get("ADM0_A3") in codes and candidate["properties"].get("FEATURECLA") == wanted:
                    place = candidate
                    break
            if place:
                break
        if place is None:
            continue
        names = place_names(place["properties"])
        english = str(place["properties"].get("NAME_EN") or "").replace("  ", " ").strip()
        capital = CAPITAL_CANONICAL.get(code, english or (names[0] if names else ""))
        aliases = [
            name
            for name in unique_names(*CAPITAL_ALIASES.get(code, []), *names)
            if name.casefold() != capital.casefold()
        ]
        capital_rows.append((code, capital, aliases, difficulty, continent, also))
        capital_pool.append((code, capital, continent))

    river_rows = collect_rivers(rivers)
    lake_rows = collect_lakes(lakes)
    river_pool = [(key, answers[0], "") for key, answers, _names, _diff in river_rows]
    lake_pool = [(key, answers[0], "") for key, _match, answers, _diff in lake_rows]

    items: list[dict] = []
    for code, name, aliases, difficulty, continent, also in country_rows:
        extra = foils(code, continent, country_pool)
        fact = country_fact(code, name)
        items.append(
            card(
                topic="Countries",
                difficulty=difficulty,
                prompt="Which country is highlighted on this map?",
                answers=[name, *aliases],
                choices=[name, *extra],
                note=fact,
                family=f"maps:country:{code.lower()}",
                subtype="map-country",
                image=f"/maps/country-{code.lower()}.svg",
                image_alt="Country highlighted within its continent",
                spec={"type": "highlight", "country": code, "pad": 6},
            )
        )
        items.append(
            card(
                topic="Outlines",
                difficulty=outline_difficulty(code, difficulty),
                prompt="Which country's outline is this?",
                answers=[name, *aliases],
                choices=[name, *extra],
                note=fact,
                family=f"maps:outline:{code.lower()}",
                subtype="map-outline",
                image=f"/maps/outline-{code.lower()}.svg",
                image_alt="Unlabelled country outline from Natural Earth",
                spec={"type": "silhouette", "country": code, "pad": 6},
            )
        )
        continent_slug = CONTINENT_SLUG.get(continent)
        if continent_slug:
            items.append(
                card(
                    topic="Pin the country",
                    difficulty=difficulty,
                    prompt=f"Where is {name}?",
                    answers=[name, *aliases],
                    choices=[name, *extra],
                    note=fact,
                    family=f"maps:pin:{code.lower()}",
                    subtype="map-pin",
                    image=f"/maps/pin-{continent_slug}.svg",
                    image_alt=f"Unlabelled map of {continent}",
                    spec={"type": "pin", "continent": continent},
                    pin_target=code,
                )
            )

    for code, name, aliases, difficulty, continent, also in capital_rows:
        extra = CAPITAL_FOIL_OVERRIDES.get(code) or foils(code, continent, capital_pool)
        spec: dict = {"type": "city", "country": code}
        if also:
            spec["also"] = also
        items.append(
            card(
                topic="Capitals",
                difficulty=capital_difficulty(code, difficulty),
                prompt="Which capital is marked on this map?",
                answers=[name, *aliases],
                choices=[name, *extra],
                note=capital_fact(code, name),
                family=f"maps:capital:{code.lower()}",
                subtype="map-capital",
                image=f"/maps/capital-{code.lower()}.svg",
                image_alt="Map with a capital city marked",
                spec=spec,
            )
        )

    by_code = {row[0]: row for row in capital_rows}
    pin_capitals: list[tuple[str, str, list[str], int, str, list[str]]] = []
    for code in PIN_CAPITAL:
        row = by_code.get(code)
        if row is None:
            continue
        pin_capitals.append(row)
        if len(pin_capitals) == 100:
            break
    if len(pin_capitals) < 80:
        raise SystemExit(f"Pin the capital only found {len(pin_capitals)} easy countries")

    for code, name, aliases, difficulty, continent, also in pin_capitals:
        extra = foils(code, continent, capital_pool)
        spec = {"type": "pin-capital", "country": code}
        if also:
            spec["also"] = also
        country_name = next((row[1] for row in country_rows if row[0] == code), code)
        items.append(
            card(
                topic="Pin the capital",
                difficulty=capital_difficulty(code, difficulty),
                prompt=f"Where is {name} on this map of {country_name}?",
                answers=[name, *aliases],
                choices=[name, *extra],
                note=capital_fact(code, name),
                family=f"maps:pincap:{code.lower()}",
                subtype="map-pin-capital",
                image=f"/maps/pincap-{code.lower()}.svg",
                image_alt=f"Unlabelled outline of {country_name}",
                spec=spec,
                pin_target=code,
                pin_max=100,
            )
        )

    for key, answers, names, difficulty in river_rows:
        extra = foils(key, "", river_pool)
        items.append(
            card(
                topic="Rivers & Lakes",
                difficulty=river_difficulty(answers[0]),
                prompt="Which river is highlighted on this map?",
                answers=answers,
                choices=[answers[0], *extra],
                note=river_fact(key, answers[0]),
                family=f"maps:river:{key}",
                subtype="map-river",
                image=f"/maps/river-{key}.svg",
                image_alt="Map with a river highlighted",
                spec={"type": "river", "names": names},
            )
        )

    for key, match, answers, difficulty in lake_rows:
        extra = foils(key, "", lake_pool)
        items.append(
            card(
                topic="Rivers & Lakes",
                difficulty=lake_difficulty(answers[0]),
                prompt="Which lake is filled in on this map?",
                answers=answers,
                choices=[answers[0], *extra],
                note=lake_fact(key, answers[0]),
                family=f"maps:lake:{key}",
                subtype="map-lake",
                image=f"/maps/lake-{key}.svg",
                image_alt="Map with a lake filled in",
                spec={"type": "lake", "name": match},
            )
        )

    regions = load_layer("regions")
    marine_layer = load_layer("marine")
    land_index = index_features(regions, "land")
    marine_index = index_features(marine_layer, "marine")
    feature_rows: list[dict] = []
    for difficulty, kind, layer, canonical, match, aliases, note in FEATURES:
        grouped = land_index if layer == "land" else marine_index
        hits = grouped.get(match.casefold())
        if not hits:
            raise SystemExit(f"No geometry for {canonical!r} (match {match!r})")
        boxes = [box for box in (feature_bbox(hit) for hit in hits) if box]
        if not boxes:
            raise SystemExit(f"{canonical} has no extent")
        west = min(box[0] for box in boxes)
        east = max(box[2] for box in boxes)
        if east - west > 200:
            raise SystemExit(f"{canonical} crosses the antimeridian")
        feature_rows.append(
            {
                "difficulty": difficulty,
                "kind": kind,
                "layer": layer,
                "canonical": canonical,
                "match": match,
                "aliases": aliases,
                "note": note,
            }
        )
    if len(feature_rows) < 80:
        raise SystemExit(f"Expected about 100 geographical features, got {len(feature_rows)}")
    by_kind: dict[str, list[str]] = {}
    for row in feature_rows:
        by_kind.setdefault(row["kind"], []).append(row["canonical"])
    all_names = [row["canonical"] for row in feature_rows]

    def feature_foils(canonical: str, kind: str) -> list[str]:
        pool = [name for name in by_kind.get(kind, []) if name.casefold() != canonical.casefold()]
        if len(pool) < 3:
            pool = [name for name in all_names if name.casefold() != canonical.casefold()]
        pool.sort(key=lambda name: hashlib.sha1(f"{canonical}:{name}".encode()).hexdigest())
        return pool[:3]

    for row in feature_rows:
        extra = feature_foils(row["canonical"], row["kind"])
        if len(extra) != 3:
            raise SystemExit(f"Not enough foils for {row['canonical']}")
        key = slug(row["canonical"])
        accepted = {row["canonical"].casefold(), *(alias.casefold() for alias in row["aliases"])}
        if any(name.casefold() in accepted for name in extra):
            raise SystemExit(f"Foil collides with an alias of {row['canonical']}")
        items.append(
            card(
                topic="Geographic features",
                difficulty=row["difficulty"],
                prompt="Which geographical feature is highlighted?",
                answers=[row["canonical"], *row["aliases"]],
                choices=[row["canonical"], *extra],
                note=row["note"],
                family=f"maps:feature:{key}",
                subtype="map-feature",
                image=f"/maps/feature-{key}.svg",
                image_alt=f"Map with {row['canonical']} highlighted",
                spec={"type": "feature", "layer": row["layer"], "name": row["match"]},
            )
        )

    OUT.write_text(json.dumps(items, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(items)} maps to {OUT}")
    print("Topics:", dict(Counter(item["topic"] for item in items)))
    print("Difficulties:", dict(sorted(Counter(item["difficulty"] for item in items).items())))
    print(
        f"Countries {len(country_rows)}, capitals {len(capital_rows)}, "
        f"pin-capitals {len(pin_capitals)}, rivers {len(river_rows)}, lakes {len(lake_rows)}"
    )


if __name__ == "__main__":
    main()
