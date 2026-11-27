"""Curated facts that are awkward to generate from the country file."""


def contribute(add):
    presidents(add)
    sport_sets(add)
    alphabets(add)
    formulas(add)
    shakespeare(add)
    bodies(add)
    driving(add)
    landmarks(add)
    misc_sets(add)


PRESIDENTS = [
    (1, "George Washington", True),
    (2, "John Adams", False),
    (3, "Thomas Jefferson", True),
    (4, "James Madison", True),
    (5, "James Monroe", True),
    (6, "John Quincy Adams", False),
    (7, "Andrew Jackson", True),
    (8, "Martin Van Buren", True),
    (9, "William Henry Harrison", False),
    (10, "John Tyler", True),
    (11, "James K. Polk", True),
    (12, "Zachary Taylor", True),
    (13, "Millard Fillmore", True),
    (14, "Franklin Pierce", True),
    (15, "James Buchanan", True),
    (16, "Abraham Lincoln", True),
    (17, "Andrew Johnson", False),
    (18, "Ulysses S. Grant", True),
    (19, "Rutherford B. Hayes", True),
    (20, "James A. Garfield", True),
    (21, "Chester A. Arthur", True),
    (22, "Grover Cleveland", True),
    (23, "Benjamin Harrison", False),
    (24, "Grover Cleveland", True),
    (25, "William McKinley", True),
    (26, "Theodore Roosevelt", False),
    (27, "William Howard Taft", True),
    (28, "Woodrow Wilson", True),
    (29, "Warren G. Harding", True),
    (30, "Calvin Coolidge", True),
    (31, "Herbert Hoover", True),
    (32, "Franklin D. Roosevelt", False),
    (33, "Harry S. Truman", True),
    (34, "Dwight D. Eisenhower", True),
    (35, "John F. Kennedy", True),
    (36, "Lyndon B. Johnson", False),
    (37, "Richard Nixon", True),
    (38, "Gerald Ford", True),
    (39, "Jimmy Carter", True),
    (40, "Ronald Reagan", True),
    (41, "George H. W. Bush", False),
    (42, "Bill Clinton", True),
    (43, "George W. Bush", False),
    (44, "Barack Obama", True),
    (45, "Donald Trump", True),
    (46, "Joe Biden", True),
    (47, "Donald Trump", True),
]

ORDINALS = {
    1: "1st",
    2: "2nd",
    3: "3rd",
    21: "21st",
    22: "22nd",
    23: "23rd",
    31: "31st",
    32: "32nd",
    33: "33rd",
    41: "41st",
    42: "42nd",
    43: "43rd",
}


def ordinal(n):
    return ORDINALS.get(n, f"{n}th")


def presidents(add):
    aliases = {
        "John F. Kennedy": ["John F. Kennedy", "JFK", "John Fitzgerald Kennedy"],
        "Franklin D. Roosevelt": ["Franklin D. Roosevelt", "FDR", "Franklin Roosevelt"],
        "Theodore Roosevelt": ["Theodore Roosevelt", "Teddy Roosevelt"],
        "Ulysses S. Grant": ["Ulysses S. Grant", "Ulysses Grant"],
        "Dwight D. Eisenhower": ["Dwight D. Eisenhower", "Dwight Eisenhower", "Ike"],
        "James K. Polk": ["James K. Polk", "James Polk"],
        "William Howard Taft": ["William Howard Taft", "William Taft"],
        "Warren G. Harding": ["Warren G. Harding", "Warren Harding"],
        "Rutherford B. Hayes": ["Rutherford B. Hayes", "Rutherford Hayes"],
        "James A. Garfield": ["James A. Garfield", "James Garfield"],
        "Chester A. Arthur": ["Chester A. Arthur", "Chester Arthur"],
        "Harry S. Truman": ["Harry S. Truman", "Harry Truman"],
        "Lyndon B. Johnson": ["Lyndon B. Johnson", "LBJ", "Lyndon Johnson"],
        "Richard Nixon": ["Richard Nixon", "Richard M. Nixon"],
        "Jimmy Carter": ["Jimmy Carter", "James Earl Carter"],
        "Bill Clinton": ["Bill Clinton", "William Jefferson Clinton"],
        "George H. W. Bush": ["George H. W. Bush", "George Herbert Walker Bush", "George Bush Senior"],
        "George W. Bush": ["George W. Bush", "George Walker Bush"],
        "Barack Obama": ["Barack Obama", "Barack Hussein Obama"],
        "Joe Biden": ["Joe Biden", "Joseph Biden", "Joseph R. Biden"],
        "Donald Trump": ["Donald Trump", "Donald J. Trump"],
    }
    famous = {1, 3, 16, 18, 26, 32, 35, 40, 44}
    for number, name, surname_ok in PRESIDENTS:
        answers = aliases.get(name, [name])
        diff = 2 if number in famous else 4 if number <= 20 or number >= 42 else 6
        if number in {9, 10, 13, 14, 15, 21, 23, 29, 30}:
            diff = 7
        add(
            f"Who was the {ordinal(number)} president of the United States?",
            answers,
            diff,
            "name",
            "History",
            "Grover Cleveland served non-consecutive terms, as the 22nd and 24th president. Donald Trump served as the 45th and, from 2025, the 47th."
            if name in {"Grover Cleveland", "Donald Trump"}
            else "",
            f"us-president:{number}",
            surname_ok,
        )


WORLD_CUPS = [
    (1930, "Uruguay", "Uruguay"),
    (1934, "Italy", "Italy"),
    (1938, "Italy", "France"),
    (1950, "Uruguay", "Brazil"),
    (1954, "West Germany", "Switzerland"),
    (1958, "Brazil", "Sweden"),
    (1962, "Brazil", "Chile"),
    (1966, "England", "England"),
    (1970, "Brazil", "Mexico"),
    (1974, "West Germany", "West Germany"),
    (1978, "Argentina", "Argentina"),
    (1982, "Italy", "Spain"),
    (1986, "Argentina", "Mexico"),
    (1990, "West Germany", "Italy"),
    (1994, "Brazil", "the United States"),
    (1998, "France", "France"),
    (2002, "Brazil", "South Korea and Japan"),
    (2006, "Italy", "Germany"),
    (2010, "Spain", "South Africa"),
    (2014, "Germany", "Brazil"),
    (2018, "France", "Russia"),
    (2022, "Argentina", "Qatar"),
]

WINNER_ALIASES = {
    "West Germany": ["West Germany", "Germany"],
    "the United States": ["United States", "USA", "US"],
}


def sport_sets(add):
    for year, winner, host in WORLD_CUPS:
        answers = WINNER_ALIASES.get(winner, [winner])
        diff = 3 if year >= 1998 else 5 if year >= 1966 else 7
        add(
            f"Who won the FIFA World Cup in {year}?",
            answers,
            diff,
            "place",
            "Sports",
            "West Germany is accepted as Germany for the tournaments it won.",
            f"worldcup:{year}",
        )
        host_answers = {
            "South Korea and Japan": ["South Korea and Japan", "Japan and South Korea", "Korea and Japan"],
            "the United States": ["United States", "USA", "US"],
        }.get(host, [host])
        add(
            f"Which country hosted the FIFA World Cup in {year}?",
            host_answers,
            min(10, diff + 1),
            "place",
            "Sports",
            "",
            f"worldcup-host:{year}",
        )

    summers = [
        (1896, "Athens", 6),
        (1900, "Paris", 7),
        (1904, "St. Louis", 8),
        (1908, "London", 6),
        (1912, "Stockholm", 7),
        (1920, "Antwerp", 8),
        (1924, "Paris", 6),
        (1928, "Amsterdam", 7),
        (1932, "Los Angeles", 6),
        (1936, "Berlin", 4),
        (1948, "London", 5),
        (1952, "Helsinki", 6),
        (1956, "Melbourne", 6),
        (1960, "Rome", 5),
        (1964, "Tokyo", 5),
        (1968, "Mexico City", 5),
        (1972, "Munich", 4),
        (1976, "Montreal", 5),
        (1980, "Moscow", 4),
        (1984, "Los Angeles", 4),
        (1988, "Seoul", 5),
        (1992, "Barcelona", 3),
        (1996, "Atlanta", 4),
        (2000, "Sydney", 3),
        (2004, "Athens", 4),
        (2008, "Beijing", 3),
        (2012, "London", 2),
        (2016, "Rio de Janeiro", 3),
        (2020, "Tokyo", 3),
        (2024, "Paris", 2),
    ]
    for year, city, diff in summers:
        answers = [city]
        if city == "St. Louis":
            answers = ["St. Louis", "Saint Louis"]
        if city == "Rio de Janeiro":
            answers = ["Rio de Janeiro", "Rio"]
        note = "The 2020 Games were postponed to 2021 and still called Tokyo 2020." if year == 2020 else ""
        add(
            f"Which city hosted the Summer Olympics in {year}?",
            answers,
            diff,
            "place",
            "Sports",
            note,
            f"olympics:{year}",
        )

    teams = [
        ("association football, or soccer", ["11"], 1),
        ("rugby union", ["15"], 3),
        ("rugby league", ["13"], 5),
        ("basketball", ["5"], 1),
        ("volleyball", ["6"], 3),
        ("ice hockey", ["6"], 3),
        ("baseball", ["9"], 3),
        ("cricket", ["11"], 2),
        ("American football", ["11"], 3),
        ("field hockey", ["11"], 5),
        ("water polo", ["7"], 5),
        ("handball", ["7"], 6),
        ("netball", ["7"], 4),
    ]
    for sport, answers, diff in teams:
        add(
            f"How many players does one side field in {sport}?",
            answers,
            diff,
            "number",
            "Sports",
            "",
            f"players:{sport}",
        )


NATO = [
    "Alpha", "Bravo", "Charlie", "Delta", "Echo", "Foxtrot", "Golf", "Hotel",
    "India", "Juliet", "Kilo", "Lima", "Mike", "November", "Oscar", "Papa",
    "Quebec", "Romeo", "Sierra", "Tango", "Uniform", "Victor", "Whiskey",
    "X-ray", "Yankee", "Zulu",
]
GREEK = [
    "alpha", "beta", "gamma", "delta", "epsilon", "zeta", "eta", "theta",
    "iota", "kappa", "lambda", "mu", "nu", "xi", "omicron", "pi", "rho",
    "sigma", "tau", "upsilon", "phi", "chi", "psi", "omega",
]


def alphabets(add):
    for index, word in enumerate(NATO):
        letter = chr(ord("A") + index)
        aliases = [word]
        if word == "X-ray":
            aliases = ["X-ray", "Xray"]
        diff = 2 if letter in "ABC" else 4 if letter <= "M" else 5
        add(
            f"In the NATO phonetic alphabet, which word stands for the letter {letter}?",
            aliases,
            diff,
            "text",
            "Language",
            "",
            f"nato:{letter}",
        )
    for index, name in enumerate(GREEK, 1):
        diff = 2 if index <= 4 or name in {"pi", "omega"} else 5 if index <= 12 else 7
        add(
            f"What is the name of letter number {index} in the Greek alphabet?",
            [name],
            diff,
            "text",
            "Language",
            "",
            f"greek:{name}",
        )
    romans = [
        ("IV", "4", 2), ("VI", "6", 2), ("IX", "9", 2), ("XI", "11", 3),
        ("XIV", "14", 3), ("XL", "40", 4), ("XLII", "42", 5), ("L", "50", 3),
        ("XC", "90", 5), ("C", "100", 3), ("CD", "400", 6), ("D", "500", 4),
        ("CM", "900", 6), ("M", "1000", 3), ("XLIX", "49", 6), ("XCIX", "99", 6),
        ("MCMXC", "1990", 7), ("MM", "2000", 4), ("III", "3", 1), ("XII", "12", 2),
    ]
    for roman, number, diff in romans:
        add(
            f"What number is written as the Roman numeral {roman}?",
            [number],
            diff,
            "number",
            "Mathematics",
            "",
            f"roman:{roman}",
        )


FORMULAS = [
    ("water", "H2O", 1),
    ("carbon dioxide", "CO2", 2),
    ("carbon monoxide", "CO", 4),
    ("table salt, sodium chloride", "NaCl", 2),
    ("oxygen gas", "O2", 2),
    ("ozone", "O3", 4),
    ("ammonia", "NH3", 4),
    ("methane", "CH4", 4),
    ("glucose", "C6H12O6", 6),
    ("ethanol", "C2H5OH", 6),
    ("sulfuric acid", "H2SO4", 5),
    ("hydrochloric acid", "HCl", 4),
    ("nitric acid", "HNO3", 6),
    ("sodium hydroxide", "NaOH", 5),
    ("calcium carbonate", "CaCO3", 6),
    ("hydrogen peroxide", "H2O2", 4),
    ("nitrogen gas", "N2", 3),
    ("hydrogen gas", "H2", 2),
    ("sulfur dioxide", "SO2", 6),
    ("baking soda, sodium bicarbonate", "NaHCO3", 6),
]


def formulas(add):
    for name, formula, diff in FORMULAS:
        add(
            f"What is the chemical formula of {name}?",
            [formula],
            diff,
            "formula",
            "Science",
            "",
            f"formula:{formula}-{name}",
        )


SHAKESPEARE = [
    ("Hamlet", "Hamlet", 1),
    ("Ophelia", "Hamlet", 3),
    ("Claudius", "Hamlet", 4),
    ("Gertrude", "Hamlet", 4),
    ("Polonius", "Hamlet", 5),
    ("Horatio", "Hamlet", 4),
    ("Macbeth", "Macbeth", 1),
    ("Lady Macbeth", "Macbeth", 2),
    ("Banquo", "Macbeth", 4),
    ("Duncan", "Macbeth", 4),
    ("Macduff", "Macbeth", 4),
    ("Othello", "Othello", 2),
    ("Desdemona", "Othello", 3),
    ("Iago", "Othello", 3),
    ("King Lear", "King Lear", 2),
    ("Cordelia", "King Lear", 4),
    ("Goneril", "King Lear", 6),
    ("Regan", "King Lear", 6),
    ("Romeo", "Romeo and Juliet", 1),
    ("Juliet", "Romeo and Juliet", 1),
    ("Mercutio", "Romeo and Juliet", 4),
    ("Tybalt", "Romeo and Juliet", 4),
    ("Puck", "A Midsummer Night's Dream", 3),
    ("Bottom", "A Midsummer Night's Dream", 4),
    ("Oberon", "A Midsummer Night's Dream", 4),
    ("Titania", "A Midsummer Night's Dream", 4),
    ("Prospero", "The Tempest", 3),
    ("Miranda", "The Tempest", 4),
    ("Ariel", "The Tempest", 4),
    ("Caliban", "The Tempest", 4),
    ("Shylock", "The Merchant of Venice", 3),
    ("Portia", "The Merchant of Venice", 4),
    ("Brutus", "Julius Caesar", 3),
    ("Cassius", "Julius Caesar", 5),
    ("Mark Antony", "Julius Caesar", 4),
    ("Viola", "Twelfth Night", 5),
    ("Malvolio", "Twelfth Night", 5),
    ("Beatrice", "Much Ado About Nothing", 4),
    ("Benedick", "Much Ado About Nothing", 4),
    ("Rosalind", "As You Like It", 5),
    ("Falstaff", "Henry IV", 4),
    ("Cleopatra", "Antony and Cleopatra", 3),
]


def shakespeare(add):
    for character, play, diff in SHAKESPEARE:
        note = (
            "Falstaff also appears in The Merry Wives of Windsor. Henry IV is accepted here."
            if character == "Falstaff"
            else ""
        )
        add(
            f"In which Shakespeare play is {character} a character?",
            [play],
            diff,
            "text",
            "Literature",
            note,
            f"shakespeare:{character.casefold()}",
        )


def bodies(add):
    rows = [
        ("What is the longest bone in the human body?", ["femur", "thigh bone"], 2, "text", "The femur, or thigh bone."),
        ("How many bones are in the adult human skeleton?", ["206"], 3, "number", "Babies have more, because some later fuse."),
        ("How many chambers does the human heart have?", ["4"], 2, "number", ""),
        ("Which organ produces insulin?", ["pancreas"], 3, "text", ""),
        ("Which organ detoxifies the blood and produces bile?", ["liver"], 2, "text", ""),
        ("What is the coloured part of the eye called?", ["iris"], 2, "text", ""),
        ("What is the light-sensitive layer at the back of the eye?", ["retina"], 3, "text", ""),
        ("Which blood cells carry oxygen?", ["red blood cells", "erythrocytes"], 2, "text", ""),
        ("What is the largest organ of the human body?", ["skin"], 2, "text", ""),
        ("How many pairs of ribs does a typical human have?", ["12"], 4, "number", ""),
        ("What is the common name for the scapula?", ["shoulder blade"], 3, "text", ""),
        ("What is the common name for the patella?", ["kneecap"], 2, "text", ""),
        ("What is the common name for the clavicle?", ["collarbone"], 3, "text", ""),
        ("What is the common name for the tibia?", ["shinbone", "shin bone"], 4, "text", ""),
        ("Which gas do humans exhale in greater quantity than they inhale?", ["carbon dioxide", "CO2"], 1, "text", ""),
        ("What is the powerhouse organelle of the cell, in the schoolbook phrase?", ["mitochondrion", "mitochondria"], 3, "text", ""),
        ("What molecule carries genetic information in the chromosomes?", ["DNA", "deoxyribonucleic acid"], 1, "text", ""),
        ("How many chromosomes are in a typical human body cell?", ["46"], 3, "number", "23 pairs."),
        ("Which vitamin is produced in the skin when it is exposed to sunlight?", ["vitamin D", "D"], 2, "text", ""),
        ("What is the medical name for the windpipe?", ["trachea"], 4, "text", ""),
        ("What is the medical name for the voice box?", ["larynx"], 4, "text", ""),
        ("Which side of the body is the appendix usually on?", ["the right", "right"], 4, "text", ""),
        ("What is the smallest bone in the human body?", ["stapes", "stirrup"], 6, "text", "It is in the middle ear."),
        ("How many teeth does a full adult set usually contain, including wisdom teeth?", ["32"], 3, "number", ""),
        ("What is the pigment that colours skin and hair?", ["melanin"], 3, "text", ""),
    ]
    for prompt, answers, diff, kind, note in rows:
        add(prompt, answers, diff, kind, "Science", note, "")


LEFT_DRIVERS = [
    ("Japan", 2), ("the United Kingdom", 1), ("Ireland", 2), ("Australia", 2),
    ("New Zealand", 2), ("India", 2), ("South Africa", 3), ("Thailand", 4),
    ("Indonesia", 4), ("Malaysia", 4), ("Singapore", 3), ("Cyprus", 5),
    ("Malta", 5), ("Jamaica", 4), ("Kenya", 5), ("Hong Kong", 4),
]
RIGHT_DRIVERS = [
    ("the United States", 1), ("France", 1), ("Germany", 1), ("China", 2),
    ("Canada", 2), ("Brazil", 2), ("Russia", 2), ("Italy", 2), ("Spain", 2),
    ("Mexico", 2), ("Nigeria", 4), ("Egypt", 3), ("Sweden", 4),
]


def driving(add):
    for place, diff in LEFT_DRIVERS:
        add(
            f"On which side of the road do people drive in {place}?",
            ["left", "the left"],
            diff,
            "text",
            "Geography",
            "",
            f"drive:{place}",
        )
    for place, diff in RIGHT_DRIVERS:
        add(
            f"On which side of the road do people drive in {place}?",
            ["right", "the right"],
            diff,
            "text",
            "Geography",
            "Sweden switched from left to right in 1967." if place == "Sweden" else "",
            f"drive:{place}",
        )


def landmarks(add):
    rows = [
        ("In which city is the Colosseum?", ["Rome"], 1, "It is the Flavian Amphitheatre."),
        ("In which city is the Eiffel Tower?", ["Paris"], 1, ""),
        ("In which city is the Statue of Liberty?", ["New York", "New York City"], 1, "It stands on Liberty Island."),
        ("In which city is the Christ the Redeemer statue?", ["Rio de Janeiro", "Rio"], 2, ""),
        ("In which city is the Taj Mahal?", ["Agra"], 2, "It is in Uttar Pradesh, not Delhi."),
        ("In which city is the Kremlin?", ["Moscow"], 1, ""),
        ("In which city is the Acropolis?", ["Athens"], 1, ""),
        ("In which city is the Sagrada Família?", ["Barcelona"], 2, ""),
        ("In which city is the Brandenburg Gate?", ["Berlin"], 2, ""),
        ("In which city is Big Ben, the clock tower?", ["London"], 1, "The tower is officially Elizabeth Tower. The bell is Big Ben."),
        ("In which city is the Sydney Opera House?", ["Sydney"], 1, ""),
        ("In which city is the CN Tower?", ["Toronto"], 2, ""),
        ("In which city is the Burj Khalifa?", ["Dubai"], 2, ""),
        ("In which city is the Petronas Towers?", ["Kuala Lumpur"], 3, ""),
        ("In which city is Machu Picchu's nearest major historic capital, Cusco?", ["Cusco", "Cuzco"], 4, "Machu Picchu itself is not in the city."),
        ("In which country is Machu Picchu?", ["Peru"], 2, ""),
        ("In which country is the Angkor Wat temple complex?", ["Cambodia"], 3, ""),
        ("In which country is Petra?", ["Jordan"], 3, ""),
        ("In which country is Chichen Itza?", ["Mexico"], 3, ""),
        ("In which country are the Great Pyramids of Giza?", ["Egypt"], 1, ""),
        ("In which country is Stonehenge?", ["England", "the United Kingdom", "Britain", "UK"], 1, ""),
        ("In which country is the Great Wall?", ["China"], 1, ""),
        ("In which country is Mount Kilimanjaro?", ["Tanzania"], 3, ""),
        ("In which country is Mount Fuji?", ["Japan"], 1, ""),
        ("In which country is Uluru?", ["Australia"], 2, "It was long called Ayers Rock."),
        ("In which mountain range is Mont Blanc?", ["the Alps", "Alps"], 2, ""),
        ("In which mountain range is K2?", ["the Karakoram", "Karakoram"], 5, "It is not in the Himalaya proper."),
        ("In which mountain range is Aconcagua?", ["the Andes", "Andes"], 4, ""),
        ("What is the highest mountain on Earth above sea level?", ["Mount Everest", "Everest"], 1, ""),
        ("What is the world's longest river, by the most commonly cited measure?", ["the Nile", "Nile"], 2, "The Amazon is a close rival, and some surveys give it the edge. The Nile is the usual quiz answer."),
        ("What is the largest hot desert in the world?", ["the Sahara", "Sahara"], 1, ""),
        ("What is the largest ocean on Earth?", ["the Pacific", "Pacific", "Pacific Ocean"], 1, ""),
        ("What is the smallest ocean on Earth?", ["the Arctic", "Arctic", "Arctic Ocean"], 3, ""),
        ("Which sea lies between Europe and Africa?", ["the Mediterranean", "Mediterranean", "Mediterranean Sea"], 1, ""),
        ("Which canal connects the Mediterranean and the Red Sea?", ["the Suez Canal", "Suez", "Suez Canal"], 2, ""),
        ("Which canal crosses the isthmus of Panama?", ["the Panama Canal", "Panama Canal"], 2, ""),
        ("What is the largest island in the world that is not a continent?", ["Greenland"], 3, ""),
        ("Which country is Greenland part of?", ["Denmark"], 3, ""),
        ("What is the capital of Greenland?", ["Nuuk"], 6, "The former Danish name is Godthåb."),
        ("What is the capital of Scotland?", ["Edinburgh"], 2, ""),
        ("What is the capital of Wales?", ["Cardiff"], 2, ""),
        ("What is the capital of Northern Ireland?", ["Belfast"], 2, ""),
        ("What is the capital of England?", ["London"], 1, ""),
        ("Which US state is the Grand Canyon in?", ["Arizona"], 2, ""),
        ("Which US state is Yellowstone National Park mostly in?", ["Wyoming"], 4, "Small parts reach Montana and Idaho."),
        ("In which city is the Louvre?", ["Paris"], 1, ""),
        ("In which city is the Hermitage Museum?", ["St. Petersburg", "Saint Petersburg"], 4, ""),
        ("In which city is the Uffizi Gallery?", ["Florence"], 4, ""),
        ("In which city is the Guggenheim Museum designed by Frank Lloyd Wright?", ["New York", "New York City"], 4, "There is also a Guggenheim in Bilbao."),
        ("Which architect designed the Sagrada Família?", ["Antoni Gaudí", "Gaudi"], 3, "name"),
    ]
    for row in rows:
        prompt, answers, diff, note = row[0], row[1], row[2], row[3]
        kind = "name" if note == "name" else "place"
        real_note = "" if note == "name" else note
        add(prompt, answers, diff, kind, "Geography", real_note, "")


def misc_sets(add):
    # A spread of fixed, checkable pub questions. Kind is chosen per row.
    rows = [
        ("How many sides does a hexagon have?", ["6"], 1, "number", "Mathematics", ""),
        ("How many sides does an octagon have?", ["8"], 1, "number", "Mathematics", ""),
        ("How many sides does a pentagon have?", ["5"], 1, "number", "Mathematics", ""),
        ("How many sides does a heptagon have?", ["7"], 3, "number", "Mathematics", ""),
        ("How many sides does a decagon have?", ["10"], 3, "number", "Mathematics", ""),
        ("How many degrees are in a right angle?", ["90"], 1, "number", "Mathematics", ""),
        ("How many degrees are in a full circle?", ["360"], 1, "number", "Mathematics", ""),
        ("How many degrees are in a triangle's interior angles, added together?", ["180"], 2, "number", "Mathematics", ""),
        ("What is the name for a triangle with all sides equal?", ["equilateral"], 2, "text", "Mathematics", ""),
        ("What is the name for a triangle with two sides equal?", ["isosceles"], 3, "text", "Mathematics", ""),
        ("What is pi, roughly, to two decimal places?", ["3.14"], 2, "text", "Mathematics", "Two decimal places is 3.14."),
        ("What is the square root of 144?", ["12"], 2, "number", "Mathematics", ""),
        ("What is the square root of 81?", ["9"], 1, "number", "Mathematics", ""),
        ("What is 12 squared?", ["144"], 2, "number", "Mathematics", ""),
        ("What is 13 squared?", ["169"], 4, "number", "Mathematics", ""),
        ("What is 15 squared?", ["225"], 4, "number", "Mathematics", ""),
        ("How many zeroes are in one million, written out?", ["6"], 2, "number", "Mathematics", ""),
        ("How many zeroes are in one billion in the short scale used in Britain and the US?", ["9"], 4, "number", "Mathematics", "The old British long scale called this a thousand million."),
        ("What is the next prime number after 7?", ["11"], 2, "number", "Mathematics", ""),
        ("What is the only even prime number?", ["2"], 3, "number", "Mathematics", ""),
        ("How many strings does a standard violin have?", ["4"], 2, "number", "Music", ""),
        ("How many strings does a standard guitar have?", ["6"], 1, "number", "Music", ""),
        ("How many strings does a standard bass guitar have?", ["4"], 3, "number", "Music", ""),
        ("How many keys does a standard piano have?", ["88"], 4, "number", "Music", ""),
        ("What is the highest female singing voice?", ["soprano"], 3, "text", "Music", ""),
        ("What is the lowest male singing voice in the usual choir lineup?", ["bass"], 3, "text", "Music", ""),
        ("Which family of instruments does the trumpet belong to?", ["brass"], 2, "text", "Music", ""),
        ("Which family of instruments does the violin belong to?", ["strings", "string"], 1, "text", "Music", ""),
        ("Which family of instruments does the flute belong to?", ["woodwind"], 3, "text", "Music", ""),
        ("Which family of instruments do the timpani belong to?", ["percussion"], 3, "text", "Music", ""),
        ("Who composed The Four Seasons?", ["Antonio Vivaldi", "Vivaldi"], 3, "name", "Music", ""),
        ("Who composed the Brandenburg Concertos?", ["Johann Sebastian Bach", "Bach"], 3, "name", "Music", ""),
        ("Who composed The Magic Flute?", ["Wolfgang Amadeus Mozart", "Mozart"], 3, "name", "Music", ""),
        ("Who composed the opera Carmen?", ["Georges Bizet", "Bizet"], 4, "name", "Music", ""),
        ("Who composed The Nutcracker?", ["Pyotr Ilyich Tchaikovsky", "Tchaikovsky"], 3, "name", "Music", ""),
        ("Who composed the Messiah oratorio?", ["George Frideric Handel", "Handel"], 4, "name", "Music", ""),
        ("Who composed the New World Symphony?", ["Antonín Dvořák", "Dvorak"], 5, "name", "Music", "Symphony No. 9."),
        ("Who composed Für Elise?", ["Ludwig van Beethoven", "Beethoven"], 2, "name", "Music", ""),
        ("Who composed The Rite of Spring?", ["Igor Stravinsky", "Stravinsky"], 5, "name", "Music", ""),
        ("Who composed Boléro?", ["Maurice Ravel", "Ravel"], 4, "name", "Music", ""),
        ("How many players are there in a string quartet?", ["4"], 2, "number", "Music", ""),
        ("What does a conductor's baton help them do?", ["keep time", "conduct", "beat time"], 2, "text", "Music", ""),
        ("Which planet is closest to the Sun?", ["Mercury"], 1, "text", "Science", ""),
        ("Which planet is known as the Red Planet?", ["Mars"], 1, "text", "Science", ""),
        ("Which planet is the largest in the solar system?", ["Jupiter"], 1, "text", "Science", ""),
        ("Which planet has the most prominent rings?", ["Saturn"], 1, "text", "Science", ""),
        ("Which planet is farthest from the Sun among the eight?", ["Neptune"], 3, "text", "Science", "Pluto was reclassified as a dwarf planet in 2006."),
        ("What is the hottest planet in the solar system, at the surface?", ["Venus"], 3, "text", "Science", "Its thick atmosphere traps heat."),
        ("What is the name of the galaxy that contains the solar system?", ["the Milky Way", "Milky Way"], 1, "text", "Science", ""),
        ("What is the closest star to Earth?", ["the Sun", "Sun"], 1, "text", "Science", ""),
        ("What is the closest star to the Sun?", ["Proxima Centauri", "Proxima"], 5, "text", "Science", ""),
        ("Who was the first person in space?", ["Yuri Gagarin", "Gagarin"], 2, "name", "History", "He flew on 12 April 1961."),
        ("Who was the first person to walk on the Moon?", ["Neil Armstrong", "Armstrong"], 1, "name", "History", "20 July 1969."),
        ("Who was the second person to walk on the Moon?", ["Buzz Aldrin", "Edwin Aldrin", "Aldrin"], 3, "name", "History", ""),
        ("In which year did humans first walk on the Moon?", ["1969"], 2, "year", "History", ""),
        ("What was the name of the first artificial satellite?", ["Sputnik", "Sputnik 1"], 3, "text", "History", "Launched by the Soviet Union in 1957."),
        ("Who wrote the Principia, the 1687 book of natural philosophy?", ["Isaac Newton", "Newton"], 3, "name", "Science", "The full title is Philosophiæ Naturalis Principia Mathematica."),
        ("Who proposed the three laws of motion taught in school physics?", ["Isaac Newton", "Newton"], 2, "name", "Science", ""),
        ("Who developed the theory of general relativity?", ["Albert Einstein", "Einstein"], 2, "name", "Science", ""),
        ("Who discovered penicillin?", ["Alexander Fleming", "Fleming"], 3, "name", "Science", "In 1928."),
        ("Who is credited with developing the polio vaccine used in the 1950s?", ["Jonas Salk", "Salk"], 5, "name", "Science", "Albert Sabin later developed an oral vaccine."),
        ("What is the hardest known natural substance?", ["diamond"], 2, "text", "Science", ""),
        ("What is the chemical symbol for table salt's metal, sodium?", ["Na"], 3, "short", "Science", ""),
        ("At what temperature, in Celsius, does water boil at standard pressure?", ["100"], 1, "number", "Science", ""),
        ("At what temperature, in Celsius, does water freeze?", ["0"], 1, "number", "Science", ""),
        ("What is the speed of light in a vacuum, in round kilometres per second?", ["300000", "300,000"], 5, "number", "Science", "The exact figure is about 299,792 km/s."),
        ("What force keeps the planets in orbit around the Sun?", ["gravity"], 1, "text", "Science", ""),
        ("What is the centre of an atom called?", ["nucleus"], 2, "text", "Science", ""),
        ("What charge does a proton carry?", ["positive"], 2, "text", "Science", ""),
        ("What charge does an electron carry?", ["negative"], 2, "text", "Science", ""),
        ("What is the common name for sodium chloride?", ["salt", "table salt"], 1, "text", "Science", ""),
        ("What is the common name for dihydrogen monoxide?", ["water"], 2, "text", "Science", "The name is a joke that still describes H2O."),
        ("Which gas makes up most of Earth's atmosphere?", ["nitrogen"], 3, "text", "Science", "About 78 percent."),
        ("What is the second most abundant gas in Earth's atmosphere?", ["oxygen"], 2, "text", "Science", ""),
        ("What scale measures earthquake magnitude?", ["Richter", "the Richter scale", "moment magnitude"], 3, "text", "Science", "The moment magnitude scale has largely replaced the original Richter scale. Either name is accepted."),
        ("What is the fastest land animal?", ["cheetah"], 1, "text", "Nature", ""),
        ("What is the largest animal alive today?", ["blue whale"], 1, "text", "Nature", ""),
        ("What is the tallest living land animal?", ["giraffe"], 1, "text", "Nature", ""),
        ("What is the largest land animal?", ["African elephant", "elephant"], 2, "text", "Nature", ""),
        ("What is a group of lions called?", ["a pride", "pride"], 2, "text", "Nature", ""),
        ("What is a group of wolves called?", ["a pack", "pack"], 2, "text", "Nature", ""),
        ("What is a group of fish called?", ["a school", "school", "shoal"], 2, "text", "Nature", ""),
        ("What is a group of crows called?", ["a murder", "murder"], 3, "text", "Nature", ""),
        ("What is a group of geese in flight called?", ["a skein", "skein"], 6, "text", "Nature", "On the ground they are a gaggle."),
        ("What is a baby horse called?", ["a foal", "foal"], 2, "text", "Nature", ""),
        ("What is a baby goat called?", ["a kid", "kid"], 2, "text", "Nature", ""),
        ("What is a baby sheep called?", ["a lamb", "lamb"], 1, "text", "Nature", ""),
        ("What is a baby cow called?", ["a calf", "calf"], 1, "text", "Nature", ""),
        ("What is a baby kangaroo called?", ["a joey", "joey"], 2, "text", "Nature", ""),
        ("What is a baby swan called?", ["a cygnet", "cygnet"], 5, "text", "Nature", ""),
        ("What do you call a female fox?", ["a vixen", "vixen"], 3, "text", "Nature", ""),
        ("What do you call a male duck?", ["a drake", "drake"], 4, "text", "Nature", ""),
        ("Which bird is the universal symbol of peace in the West?", ["dove"], 2, "text", "Nature", ""),
        ("What is the largest species of big cat?", ["tiger"], 3, "text", "Nature", "Siberian tigers are the heaviest."),
        ("Which bear is native to the Arctic?", ["polar bear"], 1, "text", "Nature", ""),
        ("Which continent is the natural home of the kangaroo?", ["Australia"], 1, "text", "Nature", ""),
        ("What is the process by which plants make food from sunlight?", ["photosynthesis"], 2, "text", "Nature", ""),
        ("What pigment makes leaves green?", ["chlorophyll"], 3, "text", "Nature", ""),
        ("What is a tree's rings a rough record of?", ["age", "its age", "years"], 2, "text", "Nature", ""),
        ("What is the world's largest rainforest?", ["the Amazon", "Amazon"], 1, "text", "Nature", ""),
        ("What is the world's largest coral reef system?", ["the Great Barrier Reef", "Great Barrier Reef"], 2, "text", "Nature", ""),
        ("Which country is the Great Barrier Reef beside?", ["Australia"], 1, "place", "Geography", ""),
        ("What is the fear of spiders called?", ["arachnophobia"], 2, "text", "General Knowledge", ""),
        ("What is the fear of heights called?", ["acrophobia"], 3, "text", "General Knowledge", ""),
        ("What is the fear of enclosed spaces called?", ["claustrophobia"], 2, "text", "General Knowledge", ""),
        ("What is the fear of open or public places called?", ["agoraphobia"], 4, "text", "General Knowledge", ""),
        ("How many cards are in a standard deck, excluding jokers?", ["52"], 1, "number", "General Knowledge", ""),
        ("How many suits are in a standard deck of cards?", ["4"], 1, "number", "General Knowledge", ""),
        ("Name one of the four suits in a standard deck of cards.", ["hearts", "diamonds", "clubs", "spades"], 1, "text", "General Knowledge", ""),
        ("How many squares are on a chessboard?", ["64"], 2, "number", "General Knowledge", ""),
        ("How many pieces does each player start with in chess?", ["16"], 3, "number", "General Knowledge", ""),
        ("What is the only piece that can jump over others in standard chess?", ["knight"], 2, "text", "General Knowledge", ""),
        ("What do you call it when a king is attacked and cannot escape?", ["checkmate"], 2, "text", "General Knowledge", ""),
        ("How many dots are there in total on a standard pair of dice?", ["42"], 6, "number", "General Knowledge", "Each die has 21 dots."),
        ("How many sides does a standard die have?", ["6"], 1, "number", "General Knowledge", ""),
        ("What is the Spanish word for beer?", ["cerveza"], 3, "text", "Language", ""),
        ("What is the French word for beer?", ["bière", "biere"], 4, "text", "Language", ""),
        ("What is the German word for beer?", ["Bier"], 2, "text", "Language", ""),
        ("What is the Italian word for beer?", ["birra"], 4, "text", "Language", ""),
        ("What is the French word for water?", ["eau"], 2, "text", "Language", ""),
        ("What is the Spanish word for water?", ["agua"], 2, "text", "Language", ""),
        ("What is the German word for water?", ["Wasser"], 3, "text", "Language", ""),
        ("What is the Italian word for water?", ["acqua"], 3, "text", "Language", ""),
        ("What is the Japanese word for water?", ["mizu"], 5, "text", "Language", ""),
        ("What is a common way to say thank you in French?", ["merci"], 1, "text", "Language", ""),
        ("What is a common way to say thank you in Spanish?", ["gracias"], 1, "text", "Language", ""),
        ("What is a common way to say thank you in German?", ["danke"], 1, "text", "Language", ""),
        ("What is a common way to say thank you in Italian?", ["grazie"], 2, "text", "Language", ""),
        ("What is a common way to say thank you in Japanese?", ["arigato", "arigatou", "arigatō"], 3, "text", "Language", ""),
        ("What is a common way to say thank you in Mandarin?", ["xie xie", "xièxie"], 4, "text", "Language", ""),
        ("What is a common way to say hello in Spanish?", ["hola"], 1, "text", "Language", ""),
        ("What is a common way to say hello in French?", ["bonjour"], 1, "text", "Language", ""),
        ("What is a common way to say hello in Italian?", ["ciao", "buongiorno"], 1, "text", "Language", "Ciao is used both coming and going."),
        ("What is a common way to say hello in German?", ["hallo", "guten tag"], 2, "text", "Language", ""),
        ("What is a common daytime greeting in Japanese?", ["konnichiwa"], 3, "text", "Language", ""),
        ("What is the French word for the number four?", ["quatre"], 2, "text", "Language", ""),
        ("What is the Spanish word for the number four?", ["cuatro"], 2, "text", "Language", ""),
        ("What is the German word for the number four?", ["vier"], 3, "text", "Language", ""),
        ("What is the Italian word for the number four?", ["quattro"], 3, "text", "Language", ""),
        ("What is the French word for bread?", ["pain"], 2, "text", "Language", ""),
        ("What is the Spanish word for bread?", ["pan"], 3, "text", "Language", ""),
        ("What is the Italian word for bread?", ["pane"], 3, "text", "Language", ""),
        ("What is the German word for bread?", ["Brot"], 3, "text", "Language", ""),
        ("What does the Latin phrase 'carpe diem' mean?", ["seize the day"], 2, "text", "Language", ""),
        ("What does the French phrase 'c'est la vie' mean?", ["that's life", "such is life"], 2, "text", "Language", ""),
        ("What is the study of earthquakes called?", ["seismology"], 4, "text", "Science", ""),
        ("What is the study of fossils called?", ["palaeontology", "paleontology"], 4, "text", "Science", ""),
        ("What is the study of weather called?", ["meteorology"], 3, "text", "Science", ""),
        ("What is the study of living things called?", ["biology"], 1, "text", "Science", ""),
        ("What is the study of the stars and the universe called?", ["astronomy"], 2, "text", "Science", ""),
        ("What is the study of the Earth's physical structure called?", ["geology"], 2, "text", "Science", ""),
        ("What is the study of insects called?", ["entomology"], 5, "text", "Science", ""),
        ("What is the study of birds called?", ["ornithology"], 5, "text", "Science", ""),
        ("What is the fear of the number 13 sometimes called?", ["triskaidekaphobia"], 8, "text", "General Knowledge", ""),
        ("How many years are there in a decade?", ["10"], 1, "number", "General Knowledge", ""),
        ("How many years are there in a century?", ["100"], 1, "number", "General Knowledge", ""),
        ("How many years are there in a millennium?", ["1000", "1,000"], 1, "number", "General Knowledge", ""),
        ("How many days are there in a leap year?", ["366"], 2, "number", "General Knowledge", ""),
        ("How many days are there in a common year?", ["365"], 1, "number", "General Knowledge", ""),
        ("Which month has the fewest days in a common year?", ["February"], 1, "text", "General Knowledge", ""),
        ("How many days does September have?", ["30"], 2, "number", "General Knowledge", ""),
        ("How many days does August have?", ["31"], 2, "number", "General Knowledge", ""),
        ("What is the first month of the year?", ["January"], 1, "text", "General Knowledge", ""),
        ("What is the last month of the year?", ["December"], 1, "text", "General Knowledge", ""),
        ("How many continents are there in the usual school model?", ["7"], 1, "number", "Geography", "Some models count six, joining Europe and Asia. Seven is the usual quiz answer."),
        ("What is the largest continent by area?", ["Asia"], 1, "place", "Geography", ""),
        ("What is the smallest continent by area in the seven-continent model?", ["Australia", "Oceania"], 3, "place", "Geography", ""),
        ("Which continent is also a country?", ["Australia"], 2, "place", "Geography", ""),
        ("What is the longest mountain range above water?", ["the Andes", "Andes"], 4, "place", "Geography", ""),
        ("What is the deepest lake in the world?", ["Lake Baikal", "Baikal"], 5, "place", "Geography", "It is in Siberia."),
        ("In which country is Lake Baikal?", ["Russia"], 4, "place", "Geography", ""),
        ("What is the largest lake in Africa?", ["Lake Victoria", "Victoria"], 4, "place", "Geography", ""),
        ("Which river runs through London?", ["the Thames", "Thames"], 1, "place", "Geography", ""),
        ("Which river runs through Paris?", ["the Seine", "Seine"], 2, "place", "Geography", ""),
        ("Which river runs through Rome?", ["the Tiber", "Tiber"], 4, "place", "Geography", ""),
        ("Which river runs through Cairo?", ["the Nile", "Nile"], 2, "place", "Geography", ""),
        ("Which river runs through Baghdad?", ["the Tigris", "Tigris"], 5, "place", "Geography", ""),
        ("Which river runs through Budapest?", ["the Danube", "Danube"], 3, "place", "Geography", ""),
        ("Which river runs through Vienna?", ["the Danube", "Danube"], 3, "place", "Geography", ""),
        ("Which river runs through New Orleans?", ["the Mississippi", "Mississippi"], 3, "place", "Geography", ""),
        ("Which river runs through Cologne?", ["the Rhine", "Rhine"], 4, "place", "Geography", ""),
        ("What is the capital of the US state people most often confuse with the capital itself, if the question is Washington, D.C.?", ["Washington"], 8, "place", "Geography", ""),
    ]
    for prompt, answers, diff, kind, category, note in rows:
        # The last gag question is a bad question. Skip it by not including awkward ones.
        if prompt.startswith("What is the capital of the US state people"):
            continue
        add(prompt, answers, diff, kind, category, note, "")
