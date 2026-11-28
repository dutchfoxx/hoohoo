"""UN members plus a few atlas extras, for Images › Flags."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

NOTES_PATH = Path(__file__).parent / "flag_notes.json"

# ISO 3166-1 alpha-2: UN members, then Vatican, Taiwan, Kosovo, Palestine.
FLAG_COUNTRIES: list[tuple[str, str]] = [
    ("af", "Afghanistan"),
    ("al", "Albania"),
    ("dz", "Algeria"),
    ("ad", "Andorra"),
    ("ao", "Angola"),
    ("ag", "Antigua and Barbuda"),
    ("ar", "Argentina"),
    ("am", "Armenia"),
    ("au", "Australia"),
    ("at", "Austria"),
    ("az", "Azerbaijan"),
    ("bs", "The Bahamas"),
    ("bh", "Bahrain"),
    ("bd", "Bangladesh"),
    ("bb", "Barbados"),
    ("by", "Belarus"),
    ("be", "Belgium"),
    ("bz", "Belize"),
    ("bj", "Benin"),
    ("bt", "Bhutan"),
    ("bo", "Bolivia"),
    ("ba", "Bosnia and Herzegovina"),
    ("bw", "Botswana"),
    ("br", "Brazil"),
    ("bn", "Brunei"),
    ("bg", "Bulgaria"),
    ("bf", "Burkina Faso"),
    ("bi", "Burundi"),
    ("cv", "Cabo Verde"),
    ("kh", "Cambodia"),
    ("cm", "Cameroon"),
    ("ca", "Canada"),
    ("cf", "Central African Republic"),
    ("td", "Chad"),
    ("cl", "Chile"),
    ("cn", "China"),
    ("co", "Colombia"),
    ("km", "Comoros"),
    ("cd", "Democratic Republic of the Congo"),
    ("cg", "Republic of the Congo"),
    ("cr", "Costa Rica"),
    ("ci", "Ivory Coast"),
    ("hr", "Croatia"),
    ("cu", "Cuba"),
    ("cy", "Cyprus"),
    ("cz", "Czechia"),
    ("dk", "Denmark"),
    ("dj", "Djibouti"),
    ("dm", "Dominica"),
    ("do", "Dominican Republic"),
    ("ec", "Ecuador"),
    ("eg", "Egypt"),
    ("sv", "El Salvador"),
    ("gq", "Equatorial Guinea"),
    ("er", "Eritrea"),
    ("ee", "Estonia"),
    ("sz", "Eswatini"),
    ("et", "Ethiopia"),
    ("fj", "Fiji"),
    ("fi", "Finland"),
    ("fr", "France"),
    ("ga", "Gabon"),
    ("gm", "The Gambia"),
    ("ge", "Georgia"),
    ("de", "Germany"),
    ("gh", "Ghana"),
    ("gr", "Greece"),
    ("gd", "Grenada"),
    ("gt", "Guatemala"),
    ("gn", "Guinea"),
    ("gw", "Guinea-Bissau"),
    ("gy", "Guyana"),
    ("ht", "Haiti"),
    ("hn", "Honduras"),
    ("hu", "Hungary"),
    ("is", "Iceland"),
    ("in", "India"),
    ("id", "Indonesia"),
    ("ir", "Iran"),
    ("iq", "Iraq"),
    ("ie", "Ireland"),
    ("il", "Israel"),
    ("it", "Italy"),
    ("jm", "Jamaica"),
    ("jp", "Japan"),
    ("jo", "Jordan"),
    ("kz", "Kazakhstan"),
    ("ke", "Kenya"),
    ("ki", "Kiribati"),
    ("kp", "North Korea"),
    ("kr", "South Korea"),
    ("kw", "Kuwait"),
    ("kg", "Kyrgyzstan"),
    ("la", "Laos"),
    ("lv", "Latvia"),
    ("lb", "Lebanon"),
    ("ls", "Lesotho"),
    ("lr", "Liberia"),
    ("ly", "Libya"),
    ("li", "Liechtenstein"),
    ("lt", "Lithuania"),
    ("lu", "Luxembourg"),
    ("mg", "Madagascar"),
    ("mw", "Malawi"),
    ("my", "Malaysia"),
    ("mv", "Maldives"),
    ("ml", "Mali"),
    ("mt", "Malta"),
    ("mh", "Marshall Islands"),
    ("mr", "Mauritania"),
    ("mu", "Mauritius"),
    ("mx", "Mexico"),
    ("fm", "Micronesia"),
    ("md", "Moldova"),
    ("mc", "Monaco"),
    ("mn", "Mongolia"),
    ("me", "Montenegro"),
    ("ma", "Morocco"),
    ("mz", "Mozambique"),
    ("mm", "Myanmar"),
    ("na", "Namibia"),
    ("nr", "Nauru"),
    ("np", "Nepal"),
    ("nl", "Netherlands"),
    ("nz", "New Zealand"),
    ("ni", "Nicaragua"),
    ("ne", "Niger"),
    ("ng", "Nigeria"),
    ("mk", "North Macedonia"),
    ("no", "Norway"),
    ("om", "Oman"),
    ("pk", "Pakistan"),
    ("pw", "Palau"),
    ("pa", "Panama"),
    ("pg", "Papua New Guinea"),
    ("py", "Paraguay"),
    ("pe", "Peru"),
    ("ph", "Philippines"),
    ("pl", "Poland"),
    ("pt", "Portugal"),
    ("qa", "Qatar"),
    ("ro", "Romania"),
    ("ru", "Russia"),
    ("rw", "Rwanda"),
    ("kn", "Saint Kitts and Nevis"),
    ("lc", "Saint Lucia"),
    ("vc", "Saint Vincent and the Grenadines"),
    ("ws", "Samoa"),
    ("sm", "San Marino"),
    ("st", "São Tomé and Príncipe"),
    ("sa", "Saudi Arabia"),
    ("sn", "Senegal"),
    ("rs", "Serbia"),
    ("sc", "Seychelles"),
    ("sl", "Sierra Leone"),
    ("sg", "Singapore"),
    ("sk", "Slovakia"),
    ("si", "Slovenia"),
    ("sb", "Solomon Islands"),
    ("so", "Somalia"),
    ("za", "South Africa"),
    ("ss", "South Sudan"),
    ("es", "Spain"),
    ("lk", "Sri Lanka"),
    ("sd", "Sudan"),
    ("sr", "Suriname"),
    ("se", "Sweden"),
    ("ch", "Switzerland"),
    ("sy", "Syria"),
    ("tj", "Tajikistan"),
    ("tz", "Tanzania"),
    ("th", "Thailand"),
    ("tl", "East Timor"),
    ("tg", "Togo"),
    ("to", "Tonga"),
    ("tt", "Trinidad and Tobago"),
    ("tn", "Tunisia"),
    ("tr", "Turkey"),
    ("tm", "Turkmenistan"),
    ("tv", "Tuvalu"),
    ("ug", "Uganda"),
    ("ua", "Ukraine"),
    ("ae", "United Arab Emirates"),
    ("gb", "United Kingdom"),
    ("us", "United States"),
    ("uy", "Uruguay"),
    ("uz", "Uzbekistan"),
    ("vu", "Vanuatu"),
    ("ve", "Venezuela"),
    ("vn", "Vietnam"),
    ("ye", "Yemen"),
    ("zm", "Zambia"),
    ("zw", "Zimbabwe"),
    ("va", "Vatican City"),
    ("tw", "Taiwan"),
    ("xk", "Kosovo"),
    ("ps", "Palestine"),
]

EXTRA_ANSWERS: dict[str, list[str]] = {
    "us": ["United States", "USA", "US", "America", "United States of America"],
    "gb": ["United Kingdom", "UK", "Britain", "Great Britain"],
    "cn": ["China", "People's Republic of China"],
    "kr": ["South Korea", "Republic of Korea"],
    "kp": ["North Korea", "DPRK"],
    "ie": ["Ireland", "Republic of Ireland"],
    "va": ["Vatican City", "Vatican", "Holy See"],
    "tr": ["Turkey", "Türkiye"],
    "mm": ["Myanmar", "Burma"],
    "cz": ["Czechia", "Czech Republic"],
    "nl": ["Netherlands", "Holland"],
    "ae": ["United Arab Emirates", "UAE"],
    "cd": ["Democratic Republic of the Congo", "DRC", "DR Congo"],
    "cg": ["Republic of the Congo", "Congo-Brazzaville"],
    "ci": ["Ivory Coast", "Côte d'Ivoire", "Cote d'Ivoire"],
    "tl": ["East Timor", "Timor-Leste"],
    "sz": ["Eswatini", "Swaziland"],
    "mk": ["North Macedonia", "Macedonia"],
    "fm": ["Micronesia", "Federated States of Micronesia"],
    "bs": ["The Bahamas", "Bahamas"],
    "gm": ["The Gambia", "Gambia"],
    "ru": ["Russia", "Russian Federation"],
    "tw": ["Taiwan", "Republic of China"],
    "ps": ["Palestine", "State of Palestine"],
    "xk": ["Kosovo"],
    "st": ["São Tomé and Príncipe", "Sao Tome and Principe"],
}

LEVEL_1 = {
    "us", "gb", "fr", "de", "jp", "it", "ca", "au", "br", "in",
    "cn", "es", "mx", "ru", "za", "kr", "nl", "be", "se", "no",
}
LEVEL_2 = {
    "ch", "pt", "pl", "ie", "gr", "tr", "eg", "ar", "nz", "ng",
    "sa", "il", "ua", "at", "dk", "fi", "cl", "th", "id", "tw",
}
LEVEL_3 = {
    "ph", "vn", "my", "sg", "pk", "bd", "ro", "hu", "cz", "sk",
    "hr", "bg", "rs", "pe", "co", "ve", "cu", "jm", "ke", "gh",
    "ma", "dz", "tn", "ae", "qa", "kw", "ir", "iq", "np", "lk",
    "mm", "kh", "kz", "uz", "ge", "am", "va", "is", "hu", "pe",
}


def difficulty(iso: str) -> int:
    if iso in LEVEL_1:
        return 1
    if iso in LEVEL_2:
        return 2
    if iso in LEVEL_3:
        return 3
    digest = hashlib.sha1(iso.encode("utf-8")).digest()[0]
    return 4 if digest % 2 == 0 else 5


def _answers(iso: str, name: str) -> list[str]:
    extra = EXTRA_ANSWERS.get(iso)
    if extra:
        answers = list(extra)
        if name not in answers:
            answers = [name, *answers]
        return answers
    return [name]


def _foils(iso: str, name: str, pool: list[str]) -> list[str]:
    # Chile's lone white star is easily confused with other starred banners, not with a US state.
    if iso == "cl":
        return [name, "Cuba", "Liberia", "Somalia"]
    others = [item for item in pool if item != name]
    seed = int(hashlib.sha1(f"flag-foil:{iso}".encode("utf-8")).hexdigest()[:8], 16)
    picks: list[str] = []
    used = {name}
    index = 0
    while len(picks) < 3:
        pick = others[(seed + index * 47) % len(others)]
        index += 1
        if pick in used:
            continue
        used.add(pick)
        picks.append(pick)
    return [name, *picks]


def _note(iso: str, name: str, manual: dict[str, str]) -> str:
    if iso in manual:
        return manual[iso]
    return (
        f"The national flag of {name} is the banner flown at the United Nations and at "
        f"international sport; atlases treat it as the standard emblem of {name}."
    )


def flag_rows() -> list[tuple[int, str, str, list[str], list[str], str]]:
    manual: dict[str, str] = {}
    if NOTES_PATH.exists():
        manual = json.loads(NOTES_PATH.read_text(encoding="utf-8"))
    names = [name for _, name in FLAG_COUNTRIES]
    rows = []
    for iso, name in FLAG_COUNTRIES:
        answers = _answers(iso, name)
        choices = _foils(iso, answers[0], names)
        rows.append((difficulty(iso), iso, name, answers, choices, _note(iso, name, manual)))
    return rows
