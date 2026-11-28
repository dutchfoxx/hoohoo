#!/usr/bin/env python3
"""Build the Maps question bank from a curated Natural Earth catalog."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from render_maps import country_code, load_layer  # noqa: E402

OUT = Path(__file__).resolve().parent / "bank" / "maps.json"

# code, name, aliases, difficulty, pad, render
COUNTRIES: list[tuple[str, str, list[str], int, float, str]] = [
    ("ITA", "Italy", [], 1, 6, "silhouette"),
    ("FRA", "France", [], 1, 6, "silhouette"),
    ("GBR", "United Kingdom", ["UK", "Great Britain", "Britain"], 1, 6, "silhouette"),
    ("AUS", "Australia", [], 1, 8, "silhouette"),
    ("BRA", "Brazil", [], 1, 4, "silhouette"),
    ("IND", "India", [], 1, 5, "silhouette"),
    ("USA", "United States", ["USA", "US", "America", "United States of America"], 1, 4, "silhouette"),
    ("JPN", "Japan", [], 1, 8, "silhouette"),
    ("ESP", "Spain", [], 1, 5, "silhouette"),
    ("DEU", "Germany", [], 1, 5, "silhouette"),
    ("CHN", "China", [], 1, 4, "silhouette"),
    ("CAN", "Canada", [], 1, 3, "silhouette"),
    ("MEX", "Mexico", [], 1, 5, "silhouette"),
    ("EGY", "Egypt", [], 1, 5, "silhouette"),
    ("ZAF", "South Africa", [], 1, 5, "silhouette"),
    ("NOR", "Norway", [], 2, 4, "silhouette"),
    ("GRC", "Greece", [], 2, 8, "silhouette"),
    ("CHL", "Chile", [], 2, 4, "silhouette"),
    ("SWE", "Sweden", [], 2, 5, "silhouette"),
    ("TUR", "Turkey", ["Türkiye"], 2, 5, "silhouette"),
    ("ARG", "Argentina", [], 2, 4, "silhouette"),
    ("NZL", "New Zealand", ["NZ"], 2, 8, "silhouette"),
    ("IRL", "Ireland", [], 2, 6, "silhouette"),
    ("PRT", "Portugal", [], 2, 6, "highlight"),
    ("FIN", "Finland", [], 2, 5, "silhouette"),
    ("POL", "Poland", [], 2, 5, "silhouette"),
    ("THA", "Thailand", [], 2, 6, "silhouette"),
    ("VNM", "Vietnam", [], 2, 6, "silhouette"),
    ("IDN", "Indonesia", [], 2, 8, "silhouette"),
    ("MDG", "Madagascar", [], 2, 6, "silhouette"),
    ("CUB", "Cuba", [], 2, 8, "silhouette"),
    ("ISL", "Iceland", [], 2, 8, "silhouette"),
    ("KOR", "South Korea", ["Republic of Korea"], 2, 8, "highlight"),
    ("NLD", "Netherlands", ["Holland"], 2, 8, "silhouette"),
    ("BEL", "Belgium", [], 2, 8, "silhouette"),
    ("AUT", "Austria", [], 2, 6, "silhouette"),
    ("PER", "Peru", [], 3, 5, "silhouette"),
    ("COL", "Colombia", [], 3, 5, "silhouette"),
    ("MAR", "Morocco", [], 3, 5, "silhouette"),
    ("NGA", "Nigeria", [], 3, 5, "silhouette"),
    ("KEN", "Kenya", [], 3, 5, "silhouette"),
    ("UKR", "Ukraine", [], 3, 5, "silhouette"),
    ("ROU", "Romania", [], 3, 5, "silhouette"),
    ("HUN", "Hungary", [], 3, 6, "silhouette"),
    ("CZE", "Czechia", ["Czech Republic"], 3, 6, "silhouette"),
    ("CHE", "Switzerland", [], 3, 8, "silhouette"),
    ("DNK", "Denmark", [], 3, 8, "silhouette"),
    ("PHL", "Philippines", [], 3, 8, "silhouette"),
    ("MYS", "Malaysia", [], 3, 8, "silhouette"),
    ("PAK", "Pakistan", [], 3, 5, "silhouette"),
    ("IRN", "Iran", ["Persia"], 3, 5, "silhouette"),
    ("SAU", "Saudi Arabia", [], 3, 5, "silhouette"),
    ("DZA", "Algeria", [], 3, 4, "silhouette"),
    ("TUN", "Tunisia", [], 3, 6, "silhouette"),
    ("ETH", "Ethiopia", [], 3, 5, "silhouette"),
    ("TZA", "Tanzania", [], 3, 5, "silhouette"),
    ("MOZ", "Mozambique", [], 3, 5, "silhouette"),
    ("VEN", "Venezuela", [], 3, 5, "silhouette"),
    ("ECU", "Ecuador", [], 3, 6, "silhouette"),
    ("BOL", "Bolivia", [], 3, 5, "silhouette"),
    ("PRY", "Paraguay", [], 3, 6, "silhouette"),
    ("URY", "Uruguay", [], 3, 6, "silhouette"),
    ("HRV", "Croatia", [], 4, 8, "silhouette"),
    ("SRB", "Serbia", [], 4, 6, "silhouette"),
    ("BGR", "Bulgaria", [], 4, 6, "silhouette"),
    ("SVK", "Slovakia", [], 4, 6, "silhouette"),
    ("LTU", "Lithuania", [], 4, 6, "silhouette"),
    ("LVA", "Latvia", [], 4, 6, "silhouette"),
    ("EST", "Estonia", [], 4, 6, "silhouette"),
    ("SVN", "Slovenia", [], 4, 8, "silhouette"),
    ("BIH", "Bosnia and Herzegovina", ["Bosnia"], 4, 6, "silhouette"),
    ("GEO", "Georgia", [], 4, 6, "silhouette"),
    ("KAZ", "Kazakhstan", [], 4, 4, "silhouette"),
    ("MNG", "Mongolia", [], 4, 4, "silhouette"),
    ("NPL", "Nepal", [], 4, 6, "silhouette"),
    ("LKA", "Sri Lanka", ["Ceylon"], 4, 8, "silhouette"),
    ("MMR", "Myanmar", ["Burma"], 4, 6, "silhouette"),
    ("KHM", "Cambodia", [], 4, 6, "silhouette"),
    ("BGD", "Bangladesh", [], 4, 6, "highlight"),
    ("OMN", "Oman", [], 4, 6, "silhouette"),
    ("JOR", "Jordan", [], 4, 6, "silhouette"),
    ("SEN", "Senegal", [], 4, 6, "silhouette"),
    ("GHA", "Ghana", [], 4, 6, "silhouette"),
    ("CMR", "Cameroon", [], 4, 6, "silhouette"),
    ("UGA", "Uganda", [], 4, 6, "silhouette"),
    ("NAM", "Namibia", [], 4, 5, "silhouette"),
    ("BWA", "Botswana", [], 4, 5, "silhouette"),
    ("GTM", "Guatemala", [], 4, 6, "silhouette"),
    ("PAN", "Panama", [], 4, 8, "silhouette"),
    ("CRI", "Costa Rica", [], 4, 8, "silhouette"),
    ("DOM", "Dominican Republic", [], 4, 8, "silhouette"),
    ("JAM", "Jamaica", [], 4, 8, "silhouette"),
    ("BTN", "Bhutan", [], 5, 8, "silhouette"),
    ("LSO", "Lesotho", [], 5, 6, "highlight"),
    ("MDA", "Moldova", [], 5, 8, "silhouette"),
    ("SUR", "Suriname", [], 5, 6, "silhouette"),
    ("ERI", "Eritrea", [], 5, 6, "silhouette"),
    ("ARM", "Armenia", [], 5, 8, "silhouette"),
    ("GUY", "Guyana", [], 5, 6, "silhouette"),
    ("MKD", "North Macedonia", ["Macedonia"], 5, 8, "silhouette"),
    ("SWZ", "Eswatini", ["Swaziland"], 5, 8, "highlight"),
    ("LUX", "Luxembourg", [], 5, 10, "highlight"),
    ("QAT", "Qatar", [], 5, 10, "highlight"),
    ("BLZ", "Belize", [], 5, 8, "silhouette"),
    ("RWA", "Rwanda", [], 5, 8, "highlight"),
    ("TJK", "Tajikistan", [], 5, 6, "silhouette"),
    ("KGZ", "Kyrgyzstan", [], 5, 6, "silhouette"),
    ("PNG", "Papua New Guinea", ["PNG"], 5, 6, "silhouette"),
    ("FJI", "Fiji", [], 5, 10, "silhouette"),
    ("GAB", "Gabon", [], 5, 6, "silhouette"),
    ("COG", "Republic of the Congo", ["Congo", "Congo-Brazzaville"], 5, 5, "silhouette"),
    ("TGO", "Togo", [], 5, 8, "silhouette"),
    ("BEN", "Benin", [], 5, 8, "silhouette"),
    ("MWI", "Malawi", [], 5, 6, "silhouette"),
    ("MNE", "Montenegro", [], 5, 8, "silhouette"),
    ("LAO", "Laos", [], 5, 6, "silhouette"),
    ("ALB", "Albania", [], 4, 8, "silhouette"),
    ("IRQ", "Iraq", [], 3, 5, "silhouette"),
    ("AZE", "Azerbaijan", [], 4, 6, "silhouette"),
    ("LBY", "Libya", [], 3, 4, "silhouette"),
    ("AGO", "Angola", [], 3, 5, "silhouette"),
    ("RUS", "Russia", ["Russian Federation"], 1, 2, "silhouette"),
]

# country code, capital, aliases, difficulty
CAPITALS: list[tuple[str, str, list[str], int]] = [
    ("FRA", "Paris", [], 1),
    ("GBR", "London", [], 1),
    ("JPN", "Tokyo", [], 1),
    ("USA", "Washington, D.C.", ["Washington DC", "Washington", "DC", "D.C."], 1),
    ("ITA", "Rome", ["Roma"], 1),
    ("DEU", "Berlin", [], 1),
    ("ESP", "Madrid", [], 1),
    ("CHN", "Beijing", ["Peking"], 1),
    ("RUS", "Moscow", ["Moskva"], 1),
    ("EGY", "Cairo", [], 1),
    ("AUS", "Canberra", [], 1),
    ("CAN", "Ottawa", [], 1),
    ("BRA", "Brasília", ["Brasilia"], 1),
    ("IND", "New Delhi", ["Delhi"], 1),
    ("MEX", "Mexico City", ["Ciudad de México", "CDMX"], 1),
    ("GRC", "Athens", [], 2),
    ("NOR", "Oslo", [], 2),
    ("SWE", "Stockholm", [], 2),
    ("PRT", "Lisbon", ["Lisboa"], 2),
    ("IRL", "Dublin", [], 2),
    ("POL", "Warsaw", ["Warszawa"], 2),
    ("THA", "Bangkok", [], 2),
    ("KOR", "Seoul", [], 2),
    ("ARG", "Buenos Aires", [], 2),
    ("ZAF", "Pretoria", [], 2),
    ("NZL", "Wellington", [], 2),
    ("NLD", "Amsterdam", [], 2),
    ("BEL", "Brussels", ["Bruxelles", "Brussel"], 2),
    ("AUT", "Vienna", ["Wien"], 2),
    ("CHE", "Bern", ["Berne"], 2),
    ("DNK", "Copenhagen", ["København"], 2),
    ("FIN", "Helsinki", [], 2),
    ("TUR", "Ankara", [], 2),
    ("IDN", "Jakarta", [], 2),
    ("VNM", "Hanoi", ["Ha Noi"], 2),
    ("PER", "Lima", [], 3),
    ("COL", "Bogotá", ["Bogota"], 3),
    ("MAR", "Rabat", [], 3),
    ("NGA", "Abuja", [], 3),
    ("KEN", "Nairobi", [], 3),
    ("UKR", "Kyiv", ["Kiev"], 3),
    ("ROU", "Bucharest", ["București"], 3),
    ("HUN", "Budapest", [], 3),
    ("CZE", "Prague", ["Praha"], 3),
    ("PHL", "Manila", [], 3),
    ("MYS", "Kuala Lumpur", ["KL"], 3),
    ("PAK", "Islamabad", [], 3),
    ("IRN", "Tehran", [], 3),
    ("SAU", "Riyadh", [], 3),
    ("DZA", "Algiers", ["Alger"], 3),
    ("TUN", "Tunis", [], 3),
    ("ETH", "Addis Ababa", ["Addis Abeba"], 3),
    ("TZA", "Dodoma", [], 3),
    ("CHL", "Santiago", [], 3),
    ("CUB", "Havana", ["La Habana"], 3),
    ("ISL", "Reykjavík", ["Reykjavik"], 3),
    ("IRQ", "Baghdad", [], 3),
    ("HRV", "Zagreb", [], 4),
    ("SRB", "Belgrade", ["Beograd"], 4),
    ("BGR", "Sofia", [], 4),
    ("SVK", "Bratislava", [], 4),
    ("LTU", "Vilnius", [], 4),
    ("LVA", "Riga", [], 4),
    ("EST", "Tallinn", [], 4),
    ("SVN", "Ljubljana", [], 4),
    ("GEO", "Tbilisi", [], 4),
    ("KAZ", "Astana", ["Nur-Sultan"], 4),
    ("MNG", "Ulaanbaatar", ["Ulan Bator"], 4),
    ("NPL", "Kathmandu", [], 4),
    ("LKA", "Colombo", [], 4),
    ("KHM", "Phnom Penh", [], 4),
    ("BGD", "Dhaka", [], 4),
    ("OMN", "Muscat", [], 4),
    ("JOR", "Amman", [], 4),
    ("SEN", "Dakar", [], 4),
    ("GHA", "Accra", [], 4),
    ("NAM", "Windhoek", [], 4),
    ("CRI", "San José", ["San Jose"], 4),
    ("JAM", "Kingston", [], 4),
    ("BTN", "Thimphu", [], 5),
    ("LSO", "Maseru", [], 5),
    ("MDA", "Chișinău", ["Chisinau"], 5),
    ("SUR", "Paramaribo", [], 5),
    ("ERI", "Asmara", [], 5),
    ("ARM", "Yerevan", [], 5),
    ("GUY", "Georgetown", [], 5),
    ("MKD", "Skopje", [], 5),
    ("LUX", "Luxembourg", ["Luxembourg City"], 5),
    ("QAT", "Doha", [], 5),
    ("RWA", "Kigali", [], 5),
    ("TJK", "Dushanbe", [], 5),
    ("KGZ", "Bishkek", [], 5),
    ("PNG", "Port Moresby", [], 5),
    ("FJI", "Suva", [], 5),
    ("LAO", "Vientiane", [], 5),
    ("ALB", "Tirana", [], 5),
    ("MNE", "Podgorica", [], 5),
    ("AZE", "Baku", [], 4),
    ("BOL", "Sucre", [], 4),
    ("PRY", "Asunción", ["Asuncion"], 4),
    ("URY", "Montevideo", [], 3),
    ("VEN", "Caracas", [], 3),
    ("ECU", "Quito", [], 3),
    ("MOZ", "Maputo", [], 4),
    ("UGA", "Kampala", [], 4),
    ("CMR", "Yaoundé", ["Yaounde"], 4),
    ("BWA", "Gaborone", [], 5),
    ("PAN", "Panama City", ["Panamá"], 4),
    ("GTM", "Guatemala City", [], 4),
    ("DOM", "Santo Domingo", [], 4),
    ("BIH", "Sarajevo", [], 4),
    ("LBY", "Tripoli", [], 3),
    ("AGO", "Luanda", [], 4),
    ("MDG", "Antananarivo", [], 4),
]

# slug, answers, extra river names to draw, difficulty
RIVERS: list[tuple[str, list[str], list[str], int]] = [
    ("nile", ["Nile", "The Nile", "River Nile"], ["Nile", "White Nile", "Blue Nile"], 1),
    ("amazon", ["Amazon", "Amazon River", "Amazonas"], ["Amazonas"], 1),
    ("mississippi", ["Mississippi", "Mississippi River", "The Mississippi"], ["Mississippi"], 1),
    ("danube", ["Danube", "The Danube", "River Danube", "Donau"], ["Danube", "Donau"], 1),
    ("thames", ["Thames", "River Thames", "The Thames"], ["Thames"], 1),
    ("seine", ["Seine", "River Seine", "The Seine"], ["Seine"], 1),
    ("rhine", ["Rhine", "River Rhine", "The Rhine"], ["Rhine"], 1),
    ("yangtze", ["Yangtze", "Yangtze River", "Chang Jiang"], ["Yangtze"], 1),
    ("ganges", ["Ganges", "Ganga", "The Ganges"], ["Ganges"], 1),
    ("volga", ["Volga", "The Volga", "Volga River"], ["Volga"], 1),
    ("congo", ["Congo", "Congo River", "Zaire", "Zaire River"], ["Congo", "Lualaba"], 2),
    ("mekong", ["Mekong", "Mekong River"], ["Mekong"], 2),
    ("indus", ["Indus", "Indus River"], ["Indus"], 2),
    ("niger", ["Niger", "Niger River"], ["Niger"], 2),
    ("murray", ["Murray", "Murray River"], ["Murray"], 2),
    ("loire", ["Loire", "River Loire", "The Loire"], ["Loire"], 2),
    ("elbe", ["Elbe", "River Elbe"], ["Elbe"], 2),
    ("po", ["Po", "River Po", "The Po"], ["Po"], 2),
    ("st-lawrence", ["St. Lawrence", "Saint Lawrence", "St Lawrence"], ["St. Lawrence"], 2),
    ("colorado", ["Colorado", "Colorado River"], ["Colorado"], 2),
    ("zambezi", ["Zambezi", "Zambezi River", "Zambesi"], ["Zambezi"], 3),
    ("orinoco", ["Orinoco", "Orinoco River"], ["Orinoco"], 3),
    ("parana", ["Paraná", "Parana", "Paraná River"], ["Paraná"], 3),
    ("brahmaputra", ["Brahmaputra", "Brahmaputra River"], ["Brahmaputra"], 3),
    ("euphrates", ["Euphrates", "Euphrates River"], ["Euphrates"], 3),
    ("tigris", ["Tigris", "Tigris River"], ["Tigris"], 3),
    ("hudson", ["Hudson", "Hudson River"], ["Hudson"], 3),
    ("columbia", ["Columbia", "Columbia River"], ["Columbia"], 3),
    ("ohio", ["Ohio", "Ohio River"], ["Ohio"], 3),
    ("missouri", ["Missouri", "Missouri River"], ["Missouri"], 3),
    ("vistula", ["Vistula", "Vistula River", "Wisła"], ["Vistula"], 3),
    ("tagus", ["Tagus", "Tagus River", "Tajo", "Tejo"], ["Tagus"], 3),
    ("rhone", ["Rhône", "Rhone", "Rhône River"], ["Rhône"], 3),
    ("oder", ["Oder", "Oder River", "Odra"], ["Oder"], 3),
    ("lena", ["Lena", "Lena River"], ["Lena"], 4),
    ("ob", ["Ob", "Ob River"], ["Ob"], 4),
    ("amur", ["Amur", "Amur River"], ["Amur"], 4),
    ("mackenzie", ["Mackenzie", "Mackenzie River"], ["Mackenzie"], 4),
    ("yukon", ["Yukon", "Yukon River"], ["Yukon"], 4),
    ("darling", ["Darling", "Darling River"], ["Darling"], 4),
    ("irrawaddy", ["Irrawaddy", "Ayeyarwady", "Irrawaddy River"], ["Ayeyarwady"], 4),
    ("salween", ["Salween", "Salween River", "Nu River"], ["Salween"], 4),
    ("limpopo", ["Limpopo", "Limpopo River"], ["Limpopo"], 4),
    ("orange", ["Orange", "Orange River"], ["Orange"], 4),
    ("dnieper", ["Dnieper", "Dnipro", "Dnieper River"], ["Dnieper"], 4),
    ("don", ["Don", "Don River"], ["Don"], 4),
    ("ebro", ["Ebro", "Ebro River"], ["Ebro"], 4),
    ("garonne", ["Garonne", "Garonne River"], ["Garonne"], 4),
    ("yenisey", ["Yenisey", "Yenisei", "Yenisey River"], ["Yenisey"], 5),
    ("kolyma", ["Kolyma", "Kolyma River"], ["Kolyma"], 5),
    ("helmand", ["Helmand", "Helmand River"], ["Helmand"], 5),
    ("syr-darya", ["Syr Darya", "Syr Darya River"], ["Syr Darya"], 5),
    ("ural", ["Ural", "Ural River"], ["Ural"], 5),
    ("pechora", ["Pechora", "Pechora River"], ["Pechora"], 5),
    ("tisza", ["Tisza", "Tisza River", "Tisa"], ["Tisza"], 5),
    ("fraser", ["Fraser", "Fraser River"], ["Fraser"], 5),
    ("songhua", ["Songhua", "Songhua River"], ["Songhua"], 5),
    ("neva", ["Neva", "Neva River"], ["Neva"], 5),
    ("daugava", ["Daugava", "Daugava River", "Western Dvina"], ["Daugava"], 5),
    ("jordan", ["Jordan", "Jordan River", "River Jordan"], ["Jordan"], 5),
]

# slug, names to match in NE, answers, difficulty
LAKES: list[tuple[str, str, list[str], int]] = [
    ("superior", "Superior", ["Lake Superior", "Superior"], 1),
    ("victoria", "Victoria", ["Lake Victoria", "Victoria", "Nyanza"], 1),
    ("michigan", "Michigan", ["Lake Michigan", "Michigan"], 1),
    ("huron", "Huron", ["Lake Huron", "Huron"], 1),
    ("erie", "Erie", ["Lake Erie", "Erie"], 2),
    ("ontario", "Ontario", ["Lake Ontario", "Ontario"], 2),
    ("baikal", "Baikal", ["Lake Baikal", "Baikal"], 2),
    ("tanganyika", "Tanganyika", ["Lake Tanganyika", "Tanganyika"], 2),
    ("malawi", "Malawi", ["Lake Malawi", "Lake Nyasa", "Malawi", "Nyasa"], 3),
    ("titicaca", "Titicaca", ["Lake Titicaca", "Titicaca"], 3),
    ("great-salt", "Great Salt", ["Great Salt Lake"], 3),
    ("nicaragua", "Nicaragua", ["Lake Nicaragua", "Lago de Nicaragua", "Nicaragua"], 3),
    ("ladoga", "Ladoga", ["Lake Ladoga", "Ladoga"], 4),
    ("balkhash", "Balkhash", ["Lake Balkhash", "Balkhash"], 4),
    ("winnipeg", "Winnipeg", ["Lake Winnipeg", "Winnipeg"], 4),
    ("great-bear", "Great Bear", ["Great Bear Lake"], 4),
    ("onega", "Onega", ["Lake Onega", "Onega"], 5),
    ("vanern", "Vänern", ["Vänern", "Vanern", "Lake Vänern"], 5),
    ("tana", "Tana", ["Lake Tana", "Tana"], 5),
    ("athabasca", "Athabasca", ["Lake Athabasca", "Athabasca"], 5),
    ("great-slave", "Great Slave", ["Great Slave Lake"], 5),
    ("okeechobee", "Okeechobee", ["Lake Okeechobee", "Okeechobee"], 5),
]

PROMPTS = {
    "Countries": {
        "silhouette": "Which country is shown in this unlabelled outline?",
        "highlight": "Which country is highlighted on this map?",
        "alt": "Unlabelled country outline from Natural Earth",
        "subtype": "map-country",
    },
    "Capitals": {
        "prompt": "Which capital is marked on this map?",
        "alt": "Map with a capital city marked",
        "subtype": "map-capital",
    },
    "Rivers": {
        "prompt": "Which river is highlighted on this map?",
        "alt": "Map with a river highlighted",
        "subtype": "map-river",
    },
    "Lakes": {
        "prompt": "Which lake is filled in on this map?",
        "alt": "Map with a lake filled in",
        "subtype": "map-lake",
    },
}


def slug(value: str) -> str:
    return (
        value.lower()
        .replace("&", " and ")
        .replace(".", "")
        .replace(",", "")
        .replace("'", "")
        .replace(" ", "-")
    )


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


def continent_for(countries: list[dict], code: str) -> str:
    for feature in countries:
        if country_code(feature) == code:
            return str(feature["properties"].get("CONTINENT") or "Unknown")
    return "Unknown"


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
) -> dict:
    return {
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


def main() -> None:
    countries = load_layer("countries")
    places = load_layer("places")
    known = {country_code(feature) for feature in countries if country_code(feature)}

    country_pool: list[tuple[str, str, str]] = []
    for code, name, _aliases, _diff, _pad, _render in COUNTRIES:
        if code not in known:
            raise SystemExit(f"Unknown country {code} ({name})")
        country_pool.append((code, name, continent_for(countries, code)))

    capital_codes = {code for code, *_ in CAPITALS}
    capital_pool: list[tuple[str, str, str]] = []
    place_by_code: dict[str, dict] = {}
    for feature in places:
        if feature["properties"].get("FEATURECLA") != "Admin-0 capital":
            continue
        code = feature["properties"].get("ADM0_A3") or ""
        if code in capital_codes and code not in place_by_code:
            place_by_code[code] = feature
    for code, name, _aliases, _diff in CAPITALS:
        if code not in known:
            raise SystemExit(f"Capital {name} has no country polygon {code}")
        if code not in place_by_code:
            raise SystemExit(f"No Admin-0 capital for {code} ({name})")
        capital_pool.append((code, name, continent_for(countries, code)))

    river_pool = [(key, answers[0], "") for key, answers, _names, _diff in RIVERS]
    lake_pool = [(key, answers[0], "") for key, _match, answers, _diff in LAKES]

    items: list[dict] = []
    meta = PROMPTS["Countries"]
    for code, name, aliases, difficulty, pad, render in COUNTRIES:
        continent = continent_for(countries, code)
        extra = foils(code, continent, country_pool)
        prompt = meta[render]
        items.append(
            card(
                topic="Countries",
                difficulty=difficulty,
                prompt=prompt,
                answers=[name, *aliases],
                choices=[name, *extra],
                note="Natural Earth, public domain. The unlabelled shape is the clue.",
                family=f"maps:country:{code.lower()}",
                subtype=meta["subtype"],
                image=f"/maps/country-{code.lower()}.svg",
                image_alt=meta["alt"],
                spec={"type": render, "country": code, "pad": pad},
            )
        )

    meta = PROMPTS["Capitals"]
    for code, name, aliases, difficulty in CAPITALS:
        continent = continent_for(countries, code)
        extra = foils(code, continent, capital_pool)
        items.append(
            card(
                topic="Capitals",
                difficulty=difficulty,
                prompt=meta["prompt"],
                answers=[name, *aliases],
                choices=[name, *extra],
                note="The marker sits on the country's Natural Earth capital.",
                family=f"maps:capital:{code.lower()}",
                subtype=meta["subtype"],
                image=f"/maps/capital-{code.lower()}.svg",
                image_alt=meta["alt"],
                spec={"type": "city", "country": code},
            )
        )

    meta = PROMPTS["Rivers"]
    for key, answers, names, difficulty in RIVERS:
        extra = foils(key, "", river_pool)
        items.append(
            card(
                topic="Rivers",
                difficulty=difficulty,
                prompt=meta["prompt"],
                answers=answers,
                choices=[answers[0], *extra],
                note="Natural Earth river centreline, drawn on unlabelled land.",
                family=f"maps:river:{key}",
                subtype=meta["subtype"],
                image=f"/maps/river-{key}.svg",
                image_alt=meta["alt"],
                spec={"type": "river", "names": names},
            )
        )

    meta = PROMPTS["Lakes"]
    for key, match, answers, difficulty in LAKES:
        extra = foils(key, "", lake_pool)
        items.append(
            card(
                topic="Lakes",
                difficulty=difficulty,
                prompt=meta["prompt"],
                answers=answers,
                choices=[answers[0], *extra],
                note="Natural Earth lake polygon, filled darker than its neighbours.",
                family=f"maps:lake:{key}",
                subtype=meta["subtype"],
                image=f"/maps/lake-{key}.svg",
                image_alt=meta["alt"],
                spec={"type": "lake", "name": match},
            )
        )

    OUT.write_text(json.dumps(items, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    from collections import Counter

    print(f"Wrote {len(items)} maps to {OUT}")
    print("Topics:", dict(Counter(item["topic"] for item in items)))
    print("Difficulties:", dict(sorted(Counter(item["difficulty"] for item in items).items())))


if __name__ == "__main__":
    main()
