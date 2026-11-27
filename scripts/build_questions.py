#!/usr/bin/env python3
"""Build the pub-quiz bank. Facts come from a trimmed country file plus curated tables."""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TABLES = Path(__file__).resolve().parent / "tables"
SOURCE = Path(__file__).resolve().parent / "source" / "countries.json"
OUT = ROOT / "src" / "data" / "questions.json"

CATEGORIES = {
    "Geography",
    "History",
    "Science",
    "Nature",
    "Literature",
    "Film & Television",
    "Music",
    "Art",
    "Sports",
    "Food & Drink",
    "Language",
    "Mythology",
    "Technology",
    "Mathematics",
    "General Knowledge",
}
KINDS = {"text", "name", "place", "year", "number", "formula", "short"}

QUESTIONS: list[dict] = []
SEEN_PROMPTS: set[str] = set()


def add(prompt, answers, difficulty, kind, category, note="", family="", surname=True):
    prompt = " ".join(str(prompt).split())
    if prompt.endswith("."):
        prompt = prompt[:-1].rstrip()
    if not prompt.endswith("?"):
        prompt += "?"
    if isinstance(answers, str):
        answers = [answers]
    answers = [str(a).strip() for a in answers if str(a).strip()]
    # Drop pure spelling duplicates while keeping order.
    cleaned = []
    seen = set()
    for answer in answers:
        key = answer.casefold()
        if key in seen:
            continue
        seen.add(key)
        cleaned.append(answer)
    if not cleaned or category not in CATEGORIES or kind not in KINDS:
        raise SystemExit(f"Bad question: {prompt!r} {category} {kind} {answers}")
    from rate import rate

    difficulty = rate(prompt, cleaned, category, kind, int(difficulty))
    if not 1 <= difficulty <= 10:
        raise SystemExit(f"Bad difficulty {difficulty}: {prompt}")
    norm_prompt = prompt.casefold()
    if norm_prompt in SEEN_PROMPTS:
        return
    SEEN_PROMPTS.add(norm_prompt)
    item = {
        "id": hashlib.sha1(norm_prompt.encode()).hexdigest()[:12],
        "category": category,
        "difficulty": difficulty,
        "prompt": prompt,
        "answers": cleaned,
        "kind": kind,
    }
    if note:
        from rate import public_note

        cleaned_note = public_note(" ".join(str(note).split()))
        if cleaned_note:
            item["note"] = cleaned_note
    if family:
        item["family"] = family
    if kind == "name" and surname is False:
        item["surname"] = False
    QUESTIONS.append(item)


def table(path, category, kind, template, family, surname=True):
    file = TABLES / path
    if not file.exists():
        raise SystemExit(f"Missing table {file}")
    for lineno, raw in enumerate(file.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = [part.strip() for part in line.split("|")]
        if len(parts) < 3:
            raise SystemExit(f"{file.name}:{lineno} needs subject|answers|difficulty")
        subject, answer_field, difficulty = parts[0], parts[1], parts[2]
        note = parts[3] if len(parts) > 3 else ""
        extra_family = parts[4] if len(parts) > 4 else ""
        kind_override = parts[5] if len(parts) > 5 and parts[5] else kind
        surname_flag = False if len(parts) > 6 and parts[6] == "nosurname" else surname
        answers = [piece.strip() for piece in answer_field.split("/") if piece.strip()]
        fam = extra_family or f"{family}:{subject.casefold()}"
        add(
            template.format(subject=subject),
            answers,
            int(difficulty),
            kind_override,
            category,
            note=note,
            family=fam,
            surname=surname_flag,
        )


def load_countries():
    return json.loads(SOURCE.read_text(encoding="utf-8"))


def country_bank():
    countries = load_countries()
    by_code = {c["cca3"]: c for c in countries}
    by_code["UNK"] = {"cca3": "UNK", "name": "Kosovo", "capital": ["Pristina"]}

    phrase = {}
    country_answers = {}

    def register(code, spoken, answers):
        phrase[code] = spoken
        country_answers[code] = answers

    for country in countries:
        register(country["cca3"], country["name"], [country["name"]])

    overrides = {
        "TUR": ("Turkey", ["Turkey", "Türkiye", "Turkiye"]),
        "CZE": ("Czechia", ["Czechia", "the Czech Republic", "Czech Republic"]),
        "CIV": ("Ivory Coast", ["Ivory Coast", "Côte d'Ivoire", "Cote d'Ivoire"]),
        "CPV": ("Cape Verde", ["Cape Verde", "Cabo Verde"]),
        "TLS": ("East Timor", ["East Timor", "Timor-Leste", "Timor Leste"]),
        "COD": (
            "the Democratic Republic of the Congo",
            ["Democratic Republic of the Congo", "DR Congo", "DRC", "Congo-Kinshasa"],
        ),
        "COG": (
            "the Republic of the Congo",
            ["Republic of the Congo", "Congo-Brazzaville"],
        ),
        "SWZ": ("Eswatini", ["Eswatini", "Swaziland"]),
        "MMR": ("Myanmar", ["Myanmar", "Burma"]),
        "MKD": ("North Macedonia", ["North Macedonia", "Macedonia"]),
        "USA": (
            "the United States",
            ["United States", "USA", "US", "United States of America"],
        ),
        "GBR": ("the United Kingdom", ["United Kingdom", "UK", "Britain", "Great Britain"]),
        "ARE": ("the United Arab Emirates", ["United Arab Emirates", "UAE"]),
        "NLD": ("the Netherlands", ["Netherlands", "Holland"]),
        "GMB": ("the Gambia", ["Gambia", "The Gambia"]),
        "BHS": ("the Bahamas", ["Bahamas", "The Bahamas"]),
        "PHL": ("the Philippines", ["Philippines", "The Philippines"]),
        "VAT": ("Vatican City", ["Vatican City", "the Vatican", "Holy See"]),
        "FSM": (
            "the Federated States of Micronesia",
            ["Micronesia", "Federated States of Micronesia"],
        ),
        "KOR": ("South Korea", ["South Korea", "Korea", "Republic of Korea"]),
        "PRK": ("North Korea", ["North Korea", "DPRK"]),
        "DOM": ("the Dominican Republic", ["Dominican Republic"]),
        "CAF": ("the Central African Republic", ["Central African Republic"]),
        "SLB": ("the Solomon Islands", ["Solomon Islands"]),
        "MHL": ("the Marshall Islands", ["Marshall Islands"]),
        "SYC": ("the Seychelles", ["Seychelles"]),
        "COM": ("the Comoros", ["Comoros"]),
        "MDV": ("the Maldives", ["Maldives"]),
        "CZE": ("Czechia", ["Czechia", "the Czech Republic", "Czech Republic"]),
    }
    for code, (spoken, answers) in overrides.items():
        register(code, spoken, answers)

    # Capital difficulty. Unlisted countries land at 6; tiny islands are pushed later.
    levels = {
        1: "FRA GBR USA ITA ESP DEU JPN CHN AUS BRA CAN MEX EGY GRC IRL RUS IND",
        2: "PRT NLD BEL CHE SWE NOR DNK POL AUT ARG ZAF NZL TUR THA KOR SAU KEN MAR CUB PER CHL COL VNM IDN PHL PAK BGD FIN HUN CZE ISL UKR HRV SGP ISR",
        3: "NGA MYS ROU BGR SRB SVN SVK EST LVA LTU LUX IRQ IRN AFG SYR JOR LBN ARE QAT ETH GHA TZA DZA TUN JAM CRI PAN VEN ECU URY NPL LKA MMR KAZ PRK KHM SEN MLT CYP MCO AND SCO",
        4: "ALB MKD BIH MNE GEO ARM AZE UZB TJK KGZ MNG LAO BTN BRN TLS FJI GTM HND SLV NIC DOM HTI TTO BHR OMN YEM LBY SDN UGA RWA MOZ AGO CMR ZWE ZMB NAM BWA MDG BOL PRY KWT LBN",
        5: "BLR MDA ARM GEO AZE KHM LAO NPL MMR KAZ PRY URY ECU BOL PAN CRI JAM TTO DZA TUN LBN JOR SYR IRQ IRN AFG ETH GHA SEN CMR AGO MOZ ZMB ZWE UGA RWA NAM BWA MDG NPL LKA",
        8: "GNB GNQ CAF TCD DJI ERI SWZ LSO SLB VUT WSM TON COM STP BEN TGO NER MLI BFA GIN LBR SLE MWI BDI SSD TKM BRN BTN MDV PNG FJI",
        9: "GNB GNQ CAF TCD ERI SWZ LSO COM STP SSD TKM",
        10: "PLW NRU TUV KIR MHL FSM",
    }
    cap_diff = {}
    for level, codes in levels.items():
        for code in codes.split():
            cap_diff.setdefault(code, level)

    trick = {"AUS", "BRA", "CAN", "TUR", "NZL", "CHE", "NGA", "MAR", "MMR", "KAZ", "TZA", "CIV", "BOL", "ZAF", "LKA", "BEN", "BDI", "SWZ", "GNQ"}

    city_alias = {
        "Kyiv": ["Kyiv", "Kiev"],
        "Beijing": ["Beijing", "Peking"],
        "Ulan Bator": ["Ulaanbaatar", "Ulan Bator"],
        "Washington, D.C.": ["Washington, D.C.", "Washington DC", "Washington"],
        "Chișinău": ["Chișinău", "Chisinau"],
        "Bogotá": ["Bogotá", "Bogota"],
        "Brasília": ["Brasília", "Brasilia"],
        "Yaoundé": ["Yaoundé", "Yaounde"],
        "Asunción": ["Asunción", "Asuncion"],
        "Lomé": ["Lomé", "Lome"],
        "Malé": ["Malé", "Male"],
        "São Tomé": ["São Tomé", "Sao Tome"],
        "N'Djamena": ["N'Djamena", "Ndjamena"],
        "Saint John's": ["Saint John's", "St John's", "St. John's"],
        "St. George's": ["St. George's", "Saint George's"],
        "Nuku'alofa": ["Nuku'alofa", "Nukualofa"],
        "Sana'a": ["Sana'a", "Sanaa"],
        "Porto-Novo": ["Porto-Novo", "Porto Novo"],
        "Sri Jayawardenepura Kotte": ["Sri Jayawardenepura Kotte", "Kotte"],
        "Naypyidaw": ["Naypyidaw", "Nay Pyi Taw", "Naypyitaw"],
        "Astana": ["Astana", "Nur-Sultan"],
        "New Delhi": ["New Delhi", "Delhi"],
        "Bern": ["Bern", "Berne"],
        "Vienna": ["Vienna", "Wien"],
        "Prague": ["Prague", "Praha"],
        "Warsaw": ["Warsaw", "Warszawa"],
        "Rome": ["Rome", "Roma"],
        "Athens": ["Athens", "Athina"],
        "Brussels": ["Brussels", "Bruxelles"],
        "Moscow": ["Moscow", "Moskva"],
        "Cairo": ["Cairo", "Al Qahirah"],
        "Algiers": ["Algiers", "Alger"],
        "Tunis": ["Tunis"],
        "Dhaka": ["Dhaka", "Dacca"],
        "Kathmandu": ["Kathmandu", "Katmandu"],
        "Yangon": ["Yangon", "Rangoon"],
        "Reykjavik": ["Reykjavik", "Reykjavík"],
        "Nuuk": ["Nuuk", "Godthåb"],
        "The Hague": ["The Hague", "Den Haag"],
        "Mexico City": ["Mexico City", "Ciudad de México", "Mexico DF"],
        "Addis Ababa": ["Addis Ababa", "Addis Abeba"],
        "Khartoum": ["Khartoum", "Khartum"],
        "Tehran": ["Tehran", "Teheran"],
        "Bucharest": ["Bucharest", "București"],
        "Lisbon": ["Lisbon", "Lisboa"],
        "Seoul": ["Seoul"],
        "Tokyo": ["Tokyo"],
        "Bangkok": ["Bangkok", "Krung Thep"],
    }

    multi = {
        "ZAF": {
            "answers": ["Pretoria", "Cape Town", "Bloemfontein"],
            "prompt": "Name one of South Africa's three capital cities.",
            "note": "Pretoria is administrative, Cape Town legislative, and Bloemfontein judicial.",
            "difficulty": 5,
        },
        "BOL": {
            "answers": ["Sucre", "La Paz"],
            "prompt": "Name either of Bolivia's two capitals.",
            "note": "Sucre is the constitutional capital. La Paz is the seat of government.",
            "difficulty": 5,
        },
        "SWZ": {
            "answers": ["Mbabane", "Lobamba"],
            "prompt": "Name a capital city of Eswatini.",
            "note": "Mbabane is the administrative capital. Lobamba is the legislative and royal capital.",
            "difficulty": 8,
        },
        "CIV": {
            "answers": ["Yamoussoukro", "Abidjan"],
            "prompt": "Name either the official capital or the de facto seat of Ivory Coast.",
            "note": "Yamoussoukro is the official capital. Abidjan is the largest city and the de facto seat.",
            "difficulty": 6,
        },
        "BEN": {
            "answers": ["Porto-Novo", "Cotonou"],
            "prompt": "Name either the official capital or the de facto seat of Benin.",
            "note": "Porto-Novo is the official capital. Cotonou is the seat of government and the largest city.",
            "difficulty": 8,
        },
        "BDI": {
            "answers": ["Gitega", "Bujumbura"],
            "prompt": "Name either the political capital or the largest city of Burundi.",
            "note": "Gitega has been the political capital since 2019. Bujumbura is the largest city.",
            "difficulty": 8,
        },
        "GNQ": {
            "answers": ["Malabo", "Ciudad de la Paz"],
            "prompt": "Name a city that has served as a capital of Equatorial Guinea.",
            "note": "Malabo, on Bioko, is the long-standing capital. Ciudad de la Paz, formerly Oyala, is the designated new capital.",
            "difficulty": 9,
        },
        "LKA": {
            "answers": ["Sri Jayawardenepura Kotte", "Colombo", "Kotte"],
            "prompt": "Name either the official capital or the commercial capital of Sri Lanka.",
            "note": "Sri Jayawardenepura Kotte is the official capital. Colombo is the commercial capital and largest city.",
            "difficulty": 5,
        },
    }

    continent_extra = {
        "RUS": (["Europe", "Asia"], "Russia stretches across Europe and Asia, so either continent is accepted."),
        "TUR": (["Asia", "Europe"], "Turkey lies in both Asia and Europe, so either continent is accepted."),
        "KAZ": (["Asia", "Europe"], "Most of Kazakhstan is in Asia, with a western portion in Europe. Either is accepted."),
        "GEO": (["Asia", "Europe"], "Georgia sits on the boundary of Europe and Asia. Either continent is accepted."),
        "AUS": (["Oceania", "Australia"], "Australia is the country. As a continent it is often called Australia or Oceania."),
    }

    sub_names = {
        "Northern Europe": "Northern Europe",
        "Western Europe": "Western Europe",
        "Southern Europe": "Southern Europe",
        "Southeast Europe": "Southeast Europe",
        "Eastern Europe": "Eastern Europe",
        "Central Europe": "Central Europe",
        "Eastern Africa": "East Africa",
        "Western Africa": "West Africa",
        "Middle Africa": "Central Africa",
        "Northern Africa": "North Africa",
        "Southern Africa": "Southern Africa",
        "Eastern Asia": "East Asia",
        "South-Eastern Asia": "Southeast Asia",
        "Southern Asia": "South Asia",
        "Western Asia": "Western Asia",
        "Central Asia": "Central Asia",
        "Central America": "Central America",
        "Caribbean": "the Caribbean",
        "Australia and New Zealand": "Australasia",
        "Melanesia": "Melanesia",
        "Micronesia": "Micronesia",
        "Polynesia": "Polynesia",
    }
    sub_alias = {
        "the Caribbean": ["the Caribbean", "Caribbean"],
        "Australasia": ["Australasia", "Australia and New Zealand"],
        "Southeast Europe": ["Southeast Europe", "South-Eastern Europe"],
        "Southeast Asia": ["Southeast Asia", "South-East Asia"],
    }

    currency_fix = {
        "GMB": ["Gambian dalasi", "dalasi"],
        "GEO": ["Georgian lari", "lari"],
        "MKD": ["Macedonian denar", "denar"],
        "MNG": ["Mongolian tugrik", "tögrög", "tugrik", "togrog"],
        "UZB": ["Uzbekistani som", "som", "sum"],
        "ISL": ["Icelandic króna", "Icelandic krona", "króna", "krona"],
        "CZE": ["Czech koruna", "koruna"],
        "BTN": ["Bhutanese ngultrum", "ngultrum", "Indian rupee"],
        "PAN": ["Panamanian balboa", "balboa", "United States dollar", "US dollar"],
        "ECU": ["United States dollar", "US dollar", "dollar"],
        "SLV": ["United States dollar", "US dollar", "dollar"],
        "TLS": ["United States dollar", "US dollar", "dollar"],
        "MHL": ["United States dollar", "US dollar", "dollar"],
        "PLW": ["United States dollar", "US dollar", "dollar"],
        "VAT": ["euro", "Euro"],
        "AND": ["euro", "Euro"],
        "MCO": ["euro", "Euro"],
        "XKX": ["euro", "Euro"],
    }
    surprising_usd = {"ECU", "SLV", "TLS", "MHL", "PLW"}

    def continent_of(country):
        region = country["region"]
        sub = country["subregion"]
        if region == "Americas":
            return "South America" if sub == "South America" else "North America"
        if region == "Oceania":
            return "Oceania"
        return region

    def capital_difficulty(code):
        base = cap_diff.get(code, 6)
        if code in trick and base < 8:
            return min(10, base + 1)
        return base

    for country in countries:
        code = country["cca3"]
        spoken = phrase[code]
        asked = "the country of Georgia" if code == "GEO" else spoken
        ctry_answers = country_answers[code]
        base = capital_difficulty(code)
        family = f"geo-capital:{code}"

        if code in multi:
            spec = multi[code]
            add(spec["prompt"], spec["answers"], spec["difficulty"], "place", "Geography", spec["note"], family)
            for city in spec["answers"][:2]:
                add(
                    f"Which country counts {city} among its capitals?",
                    ctry_answers,
                    min(10, spec["difficulty"] + 1),
                    "place",
                    "Geography",
                    spec["note"],
                    family,
                )
        else:
            capitals = country["capital"] or []
            if capitals:
                city = capitals[0]
                answers = city_alias.get(city, [city])
                note = ""
                if code == "AUS":
                    note = "Canberra is the capital. Sydney is the largest city."
                elif code == "BRA":
                    note = "Brasília is the capital. São Paulo and Rio de Janeiro are larger."
                elif code == "TUR":
                    note = "Ankara is the capital. Istanbul is the largest city."
                elif code == "CAN":
                    note = "Ottawa is the capital. Toronto is the largest city."
                elif code == "NZL":
                    note = "Wellington is the capital. Auckland is the largest city."
                elif code == "CHE":
                    note = "Bern is the federal city. Zürich and Geneva are larger."
                elif code == "NGA":
                    note = "Abuja has been the capital since 1991. Lagos is larger."
                elif code == "MAR":
                    note = "Rabat is the capital. Casablanca is the largest city."
                elif code == "MMR":
                    note = "Naypyidaw replaced Yangon, also called Rangoon, as the capital in 2006."
                elif code == "KAZ":
                    note = "The capital is Astana. It was called Nur-Sultan from 2019 to 2022."
                elif code == "TZA":
                    note = "Dodoma is the official capital. Dar es Salaam is the largest city."
                elif code == "ISR":
                    note = "Israel designates Jerusalem as its capital. Tel Aviv is the largest city."
                elif code == "NLD":
                    note = "Amsterdam is the capital. The government sits in The Hague."
                elif code == "USA":
                    note = "The capital is Washington, D.C., not New York."
                add(
                    f"What is the capital of {asked}?",
                    answers,
                    base,
                    "place",
                    "Geography",
                    note,
                    family,
                )
                add(
                    f"Which country has {answers[0]} as its capital?",
                    ctry_answers,
                    base if base <= 3 else min(10, base + 1),
                    "place",
                    "Geography",
                    note,
                    family,
                )

        continent = continent_of(country)
        extra = continent_extra.get(code)
        if extra:
            cont_answers, cont_note = extra
        else:
            cont_answers, cont_note = [continent], ""
        cont_diff = 1 if base <= 2 else 2 if base <= 4 else 3 if base <= 6 else 4
        if extra and code != "AUS":
            cont_diff = max(cont_diff, 4)
        add(
            f"On which continent is {asked}?",
            cont_answers,
            cont_diff,
            "place",
            "Geography",
            cont_note,
            f"geo-continent:{code}",
        )

        sub_label = sub_names.get(country["subregion"] or "")
        if sub_label and sub_label not in cont_answers and sub_label != continent:
            add(
                f"In which region is {asked}?",
                sub_alias.get(sub_label, [sub_label]),
                min(10, max(3, base + 1)),
                "place",
                "Geography",
                "",
                f"geo-region:{code}",
            )

        if code not in {"ZWE", "FSM"} and country["currencies"]:
            if code in currency_fix:
                money = currency_fix[code]
            else:
                money = []
                for currency in country["currencies"]:
                    name = currency["name"]
                    if name and name not in money:
                        money.append(name[0].upper() + name[1:] if name[:1].islower() else name)
                    code_alias = currency["code"]
                    if code_alias and code_alias not in money:
                        money.append(code_alias)
                    bits = name.split()
                    if bits:
                        unit = bits[-1]
                        if unit.casefold() not in {m.casefold() for m in money}:
                            money.append(unit)
            if code == "BGR":
                note = "Bulgaria adopted the euro on 1 January 2026."
            elif code in surprising_usd:
                note = "The US dollar is legal tender here."
            elif "euro" in {m.casefold() for m in money} or "Euro" in money:
                note = ""
            else:
                note = ""
            money_diff = 2 if base <= 2 and code not in surprising_usd else min(10, base + 2)
            if code in surprising_usd:
                money_diff = 7
            add(
                f"What is the currency of {asked}?",
                money,
                money_diff,
                "text",
                "Geography",
                note,
                f"geo-currency:{code}",
            )

        demonyms = [part.strip() for part in re.split(r",|\bor\b", country["demonym"]) if part.strip()]
        demonyms = [d for d in demonyms if d.lower() not in {"", spoken.lower()}]
        if demonyms:
            demo_diff = 1 if base == 1 else min(10, base + 2)
            add(
                f"What do you call a person from {asked}?",
                demonyms,
                demo_diff,
                "text",
                "Geography",
                "",
                f"geo-demonym:{code}",
            )

        neighbors = []
        for border in country["borders"]:
            other = by_code.get(border)
            if not other:
                continue
            neighbor_code = other["cca3"]
            if neighbor_code == "UNK":
                neighbors.append(["Kosovo"])
            elif neighbor_code in country_answers:
                neighbors.append(country_answers[neighbor_code])
            else:
                neighbors.append([other["name"]])
        flat = []
        for group in neighbors:
            for name in group:
                if name not in flat:
                    flat.append(name)
        if flat:
            border_diff = 1 if code in {"CAN", "USA", "FRA", "DEU", "MEX"} else min(10, max(2, base + 1))
            add(
                f"Name a country that shares a land border with {asked}?",
                flat,
                border_diff,
                "place",
                "Geography",
                "",
                f"geo-border:{code}",
            )

        iso_diff = min(10, 6 + (1 if base >= 4 else 0) + (2 if base >= 7 else 0))
        if code in {"USA", "GBR", "FRA", "DEU", "JPN", "CHN", "ITA", "ESP", "AUS", "BRA", "CAN", "IND"}:
            iso_diff = 7
        elif code in {"CHE", "ZAF", "NOR", "SWE", "DNK", "AUT", "GRC", "PRT"}:
            iso_diff = 8
        iso_note = "The ISO code is GB. UK is the everyday abbreviation, not the ISO code." if code == "GBR" else ""
        add(
            f"What is the two-letter ISO country code for {asked}?",
            [country["cca2"]],
            iso_diff,
            "short",
            "Geography",
            iso_note,
            f"geo-iso:{code}",
        )


ELEMENTS = """
Hydrogen H
Helium He
Lithium Li
Beryllium Be
Boron B
Carbon C
Nitrogen N
Oxygen O
Fluorine F
Neon Ne
Sodium Na
Magnesium Mg
Aluminium Al
Silicon Si
Phosphorus P
Sulfur S
Chlorine Cl
Argon Ar
Potassium K
Calcium Ca
Scandium Sc
Titanium Ti
Vanadium V
Chromium Cr
Manganese Mn
Iron Fe
Cobalt Co
Nickel Ni
Copper Cu
Zinc Zn
Gallium Ga
Germanium Ge
Arsenic As
Selenium Se
Bromine Br
Krypton Kr
Rubidium Rb
Strontium Sr
Yttrium Y
Zirconium Zr
Niobium Nb
Molybdenum Mo
Technetium Tc
Ruthenium Ru
Rhodium Rh
Palladium Pd
Silver Ag
Cadmium Cd
Indium In
Tin Sn
Antimony Sb
Tellurium Te
Iodine I
Xenon Xe
Caesium Cs
Barium Ba
Lanthanum La
Cerium Ce
Praseodymium Pr
Neodymium Nd
Promethium Pm
Samarium Sm
Europium Eu
Gadolinium Gd
Terbium Tb
Dysprosium Dy
Holmium Ho
Erbium Er
Thulium Tm
Ytterbium Yb
Lutetium Lu
Hafnium Hf
Tantalum Ta
Tungsten W
Rhenium Re
Osmium Os
Iridium Ir
Platinum Pt
Gold Au
Mercury Hg
Thallium Tl
Lead Pb
Bismuth Bi
Polonium Po
Astatine At
Radon Rn
Francium Fr
Radium Ra
Actinium Ac
Thorium Th
Protactinium Pa
Uranium U
Neptunium Np
Plutonium Pu
Americium Am
Curium Cm
Berkelium Bk
Californium Cf
Einsteinium Es
Fermium Fm
Mendelevium Md
Nobelium No
Lawrencium Lr
Rutherfordium Rf
Dubnium Db
Seaborgium Sg
Bohrium Bh
Hassium Hs
Meitnerium Mt
Darmstadtium Ds
Roentgenium Rg
Copernicium Cn
Nihonium Nh
Flerovium Fl
Moscovium Mc
Livermorium Lv
Tennessine Ts
Oganesson Og
""".strip().splitlines()

# Xenon was duplicated above; the loader will keep the first occurrence via atomic order.
# Fix: the string accidentally lists Xenon twice and skips nothing else if we dedupe by name.
# Caesium follows Iodine's neighbour. Rebuild carefully below if the count is wrong.


def element_bank():
    seen = set()
    elements = []
    for line in ELEMENTS:
        name, symbol = line.split()
        if name in seen:
            continue
        seen.add(name)
        elements.append((name, symbol))
    if len(elements) != 118:
        raise SystemExit(f"Expected 118 elements, got {len(elements)}: missing check")
    easy = {"Hydrogen", "Helium", "Carbon", "Nitrogen", "Oxygen", "Sodium", "Iron", "Copper", "Silver", "Gold", "Chlorine", "Calcium"}
    medium = {
        "Lithium", "Beryllium", "Boron", "Fluorine", "Neon", "Magnesium", "Aluminium", "Silicon",
        "Phosphorus", "Sulfur", "Argon", "Potassium", "Titanium", "Chromium", "Manganese", "Cobalt",
        "Nickel", "Zinc", "Bromine", "Iodine", "Tin", "Lead", "Mercury", "Uranium", "Platinum", "Tungsten",
    }
    aliases = {
        "Aluminium": ["Aluminium", "Aluminum"],
        "Sulfur": ["Sulfur", "Sulphur"],
        "Caesium": ["Caesium", "Cesium"],
    }
    for index, (name, symbol) in enumerate(elements, 1):
        if name in easy:
            diff = 2
        elif name in medium:
            diff = 4
        elif index <= 54:
            diff = 6
        elif index <= 86:
            diff = 8
        else:
            diff = 10
        names = aliases.get(name, [name])
        family = f"element:{symbol}"
        add(f"What is the chemical symbol for {name.lower()}?", [symbol], diff, "short", "Science", "", family)
        add(f"Which element has the chemical symbol {symbol}?", names, diff, "text", "Science", "", family)
        # One atomic-number card per element (same family as symbol cards so a round does not
        # pile symbol + Z for the same element). Skip the heaviest 32: pub-quiz fare, not
        # rote-memorise-through-the-table. No "element with atomic number N" reverses — they
        # dominated Science and are miserable for large N.
        if index <= 86:
            add(
                f"What is the atomic number of {name.lower()}?",
                [str(index)],
                min(10, diff + 2),
                "number",
                "Science",
                "",
                family,
            )


US_STATES = [
    ("Alabama", "Montgomery", "AL", "Yellowhammer State", "South", 4),
    ("Alaska", "Juneau", "AK", "The Last Frontier", "West", 4),
    ("Arizona", "Phoenix", "AZ", "Grand Canyon State", "West", 3),
    ("Arkansas", "Little Rock", "AR", "Natural State", "South", 5),
    ("California", "Sacramento", "CA", "Golden State", "West", 2),
    ("Colorado", "Denver", "CO", "Centennial State", "West", 4),
    ("Connecticut", "Hartford", "CT", "Constitution State", "Northeast", 5),
    ("Delaware", "Dover", "DE", "First State", "South", 5),
    ("Florida", "Tallahassee", "FL", "Sunshine State", "South", 3),
    ("Georgia", "Atlanta", "GA", "Peach State", "South", 3),
    ("Hawaii", "Honolulu", "HI", "Aloha State", "West", 3),
    ("Idaho", "Boise", "ID", "Gem State", "West", 5),
    ("Illinois", "Springfield", "IL", "Prairie State", "Midwest", 4),
    ("Indiana", "Indianapolis", "IN", "Hoosier State", "Midwest", 4),
    ("Iowa", "Des Moines", "IA", "Hawkeye State", "Midwest", 5),
    ("Kansas", "Topeka", "KS", "Sunflower State", "Midwest", 5),
    ("Kentucky", "Frankfort", "KY", "Bluegrass State", "South", 4),
    ("Louisiana", "Baton Rouge", "LA", "Pelican State", "South", 4),
    ("Maine", "Augusta", "ME", "Pine Tree State", "Northeast", 5),
    ("Maryland", "Annapolis", "MD", "Old Line State", "South", 5),
    ("Massachusetts", "Boston", "MA", "Bay State", "Northeast", 3),
    ("Michigan", "Lansing", "MI", "Great Lakes State", "Midwest", 4),
    ("Minnesota", "Saint Paul", "MN", "North Star State", "Midwest", 4),
    ("Mississippi", "Jackson", "MS", "Magnolia State", "South", 5),
    ("Missouri", "Jefferson City", "MO", "Show-Me State", "Midwest", 5),
    ("Montana", "Helena", "MT", "Treasure State", "West", 6),
    ("Nebraska", "Lincoln", "NE", "Cornhusker State", "Midwest", 5),
    ("Nevada", "Carson City", "NV", "Silver State", "West", 4),
    ("New Hampshire", "Concord", "NH", "Granite State", "Northeast", 5),
    ("New Jersey", "Trenton", "NJ", "Garden State", "Northeast", 4),
    ("New Mexico", "Santa Fe", "NM", "Land of Enchantment", "West", 5),
    ("New York", "Albany", "NY", "Empire State", "Northeast", 3),
    ("North Carolina", "Raleigh", "NC", "Tar Heel State", "South", 4),
    ("North Dakota", "Bismarck", "ND", "Peace Garden State", "Midwest", 6),
    ("Ohio", "Columbus", "OH", "Buckeye State", "Midwest", 4),
    ("Oklahoma", "Oklahoma City", "OK", "Sooner State", "South", 4),
    ("Oregon", "Salem", "OR", "Beaver State", "West", 4),
    ("Pennsylvania", "Harrisburg", "PA", "Keystone State", "Northeast", 4),
    ("Rhode Island", "Providence", "RI", "Ocean State", "Northeast", 4),
    ("South Carolina", "Columbia", "SC", "Palmetto State", "South", 5),
    ("South Dakota", "Pierre", "SD", "Mount Rushmore State", "Midwest", 6),
    ("Tennessee", "Nashville", "TN", "Volunteer State", "South", 3),
    ("Texas", "Austin", "TX", "Lone Star State", "South", 2),
    ("Utah", "Salt Lake City", "UT", "Beehive State", "West", 4),
    ("Vermont", "Montpelier", "VT", "Green Mountain State", "Northeast", 5),
    ("Virginia", "Richmond", "VA", "Old Dominion", "South", 4),
    ("Washington", "Olympia", "WA", "Evergreen State", "West", 4),
    ("West Virginia", "Charleston", "WV", "Mountain State", "South", 5),
    ("Wisconsin", "Madison", "WI", "Badger State", "Midwest", 4),
    ("Wyoming", "Cheyenne", "WY", "Equality State", "West", 6),
]

NICKNAME_ALIASES = {
    "Illinois": ["Prairie State", "Land of Lincoln"],
    "Maryland": ["Old Line State", "Free State"],
    "Michigan": ["Great Lakes State", "Wolverine State"],
    "Minnesota": ["North Star State", "Gopher State"],
    "Missouri": ["Show-Me State", "Show Me State"],
    "North Dakota": ["Peace Garden State", "Flickertail State"],
    "Wyoming": ["Equality State", "Cowboy State"],
    "Alabama": ["Yellowhammer State", "Heart of Dixie"],
    "Connecticut": ["Constitution State", "Nutmeg State"],
    "Alaska": ["The Last Frontier", "Last Frontier"],
    "New Mexico": ["Land of Enchantment"],
    "Virginia": ["Old Dominion", "The Old Dominion"],
}


def state_bank():
    for name, capital, abbr, nickname, region, diff in US_STATES:
        family = f"us-capital:{abbr}"
        cap_answers = [capital]
        if capital == "Saint Paul":
            cap_answers = ["Saint Paul", "St Paul", "St. Paul"]
        add(
            f"What is the capital of the US state of {name}?",
            cap_answers,
            diff,
            "place",
            "Geography",
            "",
            family,
        )
        add(
            f"Which US state has {capital} as its capital?",
            [name],
            min(10, diff + 1),
            "place",
            "Geography",
            "",
            family,
        )
        add(
            f"What is the postal abbreviation for the US state of {name}?",
            [abbr],
            2 if abbr in {"CA", "NY", "TX", "FL"} else 5 if diff <= 4 else 7,
            "short",
            "Geography",
            "",
            f"us-post:{abbr}",
        )
        add(
            f"What is a common nickname for the US state of {name}?",
            NICKNAME_ALIASES.get(name, [nickname]),
            min(10, diff + 1),
            "text",
            "Geography",
            "",
            f"us-nick:{abbr}",
        )
        add(
            f"In which of the four US Census regions — Northeast, Midwest, South, or West — is {name}?",
            [region],
            5 if name in {"California", "New York", "Texas", "Florida"} else 7,
            "text",
            "Geography",
            "This uses the US Census Bureau regions.",
            f"us-region:{abbr}",
        )


PROVINCES = [
    ("Alberta", "Edmonton", 5),
    ("British Columbia", "Victoria", 4),
    ("Manitoba", "Winnipeg", 5),
    ("New Brunswick", "Fredericton", 7),
    ("Newfoundland and Labrador", "St. John's", 6),
    ("Nova Scotia", "Halifax", 5),
    ("Ontario", "Toronto", 3),
    ("Prince Edward Island", "Charlottetown", 7),
    ("Quebec", "Quebec City", 4),
    ("Saskatchewan", "Regina", 6),
    ("the Northwest Territories", "Yellowknife", 7),
    ("Nunavut", "Iqaluit", 8),
    ("Yukon", "Whitehorse", 7),
]

AU_STATES = [
    ("New South Wales", "Sydney", 3),
    ("Victoria", "Melbourne", 3),
    ("Queensland", "Brisbane", 4),
    ("South Australia", "Adelaide", 5),
    ("Western Australia", "Perth", 4),
    ("Tasmania", "Hobart", 5),
    ("the Australian Capital Territory", "Canberra", 4),
    ("the Northern Territory", "Darwin", 5),
]


def region_bank():
    for name, capital, diff in PROVINCES:
        add(
            f"What is the capital of the Canadian province or territory of {name.removeprefix('the ')}?",
            ["St. John's", "Saint John's", "St John's"] if capital == "St. John's" else [capital],
            diff,
            "place",
            "Geography",
            "",
            f"ca-capital:{name}",
        )
        add(
            f"Which Canadian province or territory has {capital} as its capital?",
            [name.removeprefix("the ")],
            min(10, diff + 1),
            "place",
            "Geography",
            "",
            f"ca-capital:{name}",
        )
    for name, capital, diff in AU_STATES:
        label = name.removeprefix("the ")
        add(
            f"What is the capital of the Australian state or territory of {label}?",
            [capital],
            diff,
            "place",
            "Geography",
            "",
            f"au-capital:{label}",
        )


def load_tables():
    if not TABLES.exists():
        return
    specs = [
        ("books.txt", "Literature", "name", "Who wrote {subject}?", "book", True),
        ("films.txt", "Film & Television", "name", "Who directed {subject}?", "film", True),
        ("music.txt", "Music", "name", "Who performed {subject}?", "music", True),
        ("art.txt", "Art", "name", "Who created {subject}?", "art", True),
        ("history-who.txt", "History", "name", "{subject}", "history-who", True),
        ("history-year.txt", "History", "year", "In which year did {subject}?", "history-year", True),
        ("sports.txt", "Sports", "text", "{subject}", "sport", True),
        ("food.txt", "Food & Drink", "text", "{subject}", "food", True),
        ("language.txt", "Language", "text", "{subject}", "language", True),
        ("myth.txt", "Mythology", "text", "{subject}", "myth", True),
        ("nature.txt", "Nature", "text", "{subject}", "nature", True),
        ("science.txt", "Science", "text", "{subject}", "science-extra", True),
        ("geo-extra.txt", "Geography", "place", "{subject}", "geo-extra", True),
        ("tech.txt", "Technology", "text", "{subject}", "tech", True),
        ("math.txt", "Mathematics", "text", "{subject}", "math", True),
        ("general.txt", "General Knowledge", "text", "{subject}", "general", True),
    ]
    for spec in specs:
        table(*spec)


def main():
    country_bank()
    element_bank()
    state_bank()
    region_bank()
    sys_path = str(Path(__file__).resolve().parent)
    if sys_path not in sys.path:
        sys.path.insert(0, sys_path)
    import extras
    import more_culture
    import more_facts
    import pub_breadth

    extras.contribute(add)
    more_culture.contribute(add)
    more_facts.contribute(add)
    pub_breadth.contribute(add)
    load_tables()
    from subtypes import assign_subtypes

    assign_subtypes(QUESTIONS)
    if len(QUESTIONS) < 5000:
        raise SystemExit(f"Only {len(QUESTIONS)} questions. Need at least 5000.")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(QUESTIONS, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    from collections import Counter

    cats = Counter(q["category"] for q in QUESTIONS)
    diffs = Counter(q["difficulty"] for q in QUESTIONS)
    subtypes = Counter(q.get("subtype") for q in QUESTIONS if q.get("subtype"))
    print(f"Wrote {len(QUESTIONS)} questions to {OUT}")
    print(f"  subtypes: {len(subtypes)} shapes, {sum(subtypes.values())} tagged")
    for cat, count in cats.most_common():
        print(f"  {cat}: {count}")
    print("difficulty", dict(sorted(diffs.items())))


if __name__ == "__main__":
    main()
