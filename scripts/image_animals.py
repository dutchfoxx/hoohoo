"""Images › Animals: guess the species from a photograph."""

from __future__ import annotations

WIKI = "Wikimedia Commons"

# difficulty, canonical, aliases, wikipedia title, foils, note
ROWS: list[tuple[int, str, list[str], str, tuple[str, str, str], str]] = [
    # Level 1 — household faces
    (
        1,
        "Lion",
        ["Lion", "African lion"],
        "Lion",
        ("Tiger", "Leopard", "Cheetah"),
        "The only truly social big cat, a pride's roar can carry eight kilometres across open savanna.",
    ),
    (
        1,
        "Elephant",
        ["Elephant", "African elephant", "African bush elephant"],
        "African bush elephant",
        ("Rhinoceros", "Hippopotamus", "Tapir"),
        "The largest land animal; those ears dump heat, and the trunk is a fused nose and upper lip with tens of thousands of muscles.",
    ),
    (
        1,
        "Giraffe",
        ["Giraffe"],
        "Giraffe",
        ("Okapi", "Camel", "Llama"),
        "The tallest living land mammal; a blue-black tongue of up to 45 centimetres strips acacia thorns that would stop most mouths.",
    ),
    (
        1,
        "Panda",
        ["Panda", "Giant panda"],
        "Giant panda",
        ("Red panda", "Spectacled bear", "Sloth bear"),
        "A bear that lives almost entirely on bamboo, with a wrist bone that works like a thumb to grip stalks.",
    ),
    (
        1,
        "Penguin",
        ["Penguin", "Emperor penguin"],
        "Emperor penguin",
        ("Puffin", "Auk", "Albatross"),
        "The largest penguin, it breeds on Antarctic ice and takes turns incubating a single egg on its feet through the polar night.",
    ),
    (
        1,
        "Tiger",
        ["Tiger", "Bengal tiger"],
        "Tiger",
        ("Lion", "Jaguar", "Leopard"),
        "The largest living cat; each stripe pattern is unique, and a roar can freeze deer at a hundred metres.",
    ),
    (
        1,
        "Dolphin",
        ["Dolphin", "Bottlenose dolphin"],
        "Bottlenose dolphin",
        ("Porpoise", "Orca", "Manatee"),
        "It sleeps with one brain hemisphere at a time so it can keep swimming and surfacing to breathe.",
    ),
    (
        1,
        "Horse",
        ["Horse", "Domestic horse"],
        "Horse",
        ("Donkey", "Zebra", "Onager"),
        "Domesticated on the steppe some 5,500 years ago; a horse can sleep standing thanks to a stay apparatus in its legs.",
    ),
    (
        1,
        "Kangaroo",
        ["Kangaroo", "Red kangaroo"],
        "Red kangaroo",
        ("Wallaby", "Wallaroo", "Quokka"),
        "Australia's largest marsupial cannot walk backwards; a red kangaroo can bound nine metres in a single hop.",
    ),
    (
        1,
        "Eagle",
        ["Eagle", "Bald eagle"],
        "Bald eagle",
        ("Hawk", "Falcon", "Osprey"),
        "The bald eagle is a sea eagle, not bald: the name is old English for white-headed, and it snatches fish with yellow talons.",
    ),
    (
        1,
        "Rhinoceros",
        ["Rhinoceros", "Rhino", "White rhinoceros"],
        "White rhinoceros",
        ("Hippopotamus", "Elephant", "Tapir"),
        "The name means nose-horn; a white rhino's square lip is for grazing, and the horn is keratin, the same stuff as hoof and nail.",
    ),
    (
        1,
        "Leopard",
        ["Leopard"],
        "Leopard",
        ("Cheetah", "Jaguar", "Lion"),
        "A spotted big cat that hauls kills into trees; rosettes, not solid spots, and a more powerful build than a cheetah.",
    ),
    (
        1,
        "Great white shark",
        ["Great white shark", "Great white", "White shark"],
        "Great white shark",
        ("Tiger shark", "Orca", "Hammerhead shark"),
        "The largest predatory fish; it often inspects a surfboard from below and can smell blood at vanishingly small concentrations.",
    ),
    (
        1,
        "Camel",
        ["Camel", "Dromedary", "Dromedary camel"],
        "Dromedary",
        ("Llama", "Alpaca", "Guanaco"),
        "The one-hump working camel of the Sahara and Arabia; the hump is fat, not water, and it can drink a hundred litres at a go.",
    ),
    # Level 2 — easy once you look
    (
        2,
        "Zebra",
        ["Zebra", "Plains zebra"],
        "Plains zebra",
        ("Horse", "Onager", "Okapi"),
        "No two stripe patterns are the same; the dazzle may confuse biting flies more than lions.",
    ),
    (
        2,
        "Hippopotamus",
        ["Hippopotamus", "Hippo"],
        "Hippopotamus",
        ("Rhinoceros", "Tapir", "Elephant"),
        "The name means river horse, but its closest living relatives are whales; a red oily sweat acts as sunscreen.",
    ),
    (
        2,
        "Gorilla",
        ["Gorilla", "Western gorilla", "Mountain gorilla"],
        "Western gorilla",
        ("Chimpanzee", "Orangutan", "Bonobo"),
        "The largest living primate; silverbacks are named for the saddle of grey hair that marks a mature male.",
    ),
    (
        2,
        "Flamingo",
        ["Flamingo", "American flamingo", "Greater flamingo"],
        "American flamingo",
        ("Ibis", "Spoonbill", "Crane"),
        "The pink comes from brine-shrimp pigments; a flamingo feeds with its bill upside-down, filtering mud through lamellae.",
    ),
    (
        2,
        "Koala",
        ["Koala", "Koala bear"],
        "Koala",
        ("Wombat", "Slow loris", "Sloth"),
        "Not a bear: a marsupial that sleeps up to twenty hours a day on a diet of toxic eucalyptus leaves.",
    ),
    (
        2,
        "Crocodile",
        ["Crocodile", "Nile crocodile"],
        "Nile crocodile",
        ("Alligator", "Gharial", "Caiman"),
        "Unlike an alligator, a crocodile shows its fourth lower tooth when the jaws close; the Nile species is Africa's largest reptile.",
    ),
    (
        2,
        "Owl",
        ["Owl", "Barn owl"],
        "Barn owl",
        ("Hawk", "Nightjar", "Falcon"),
        "A heart-shaped face funnels sound to offset ears, so a barn owl can strike in total darkness by hearing alone.",
    ),
    (
        2,
        "Cheetah",
        ["Cheetah"],
        "Cheetah",
        ("Leopard", "Cougar", "Lion"),
        "The fastest land animal, it can hit roughly 100 kilometres an hour, but only in a short sprint before it overheats.",
    ),
    (
        2,
        "Polar bear",
        ["Polar bear"],
        "Polar bear",
        ("Brown bear", "Kodiak bear", "Panda"),
        "The world's largest land carnivore; the fur is translucent over black skin, which is why it photographs white.",
    ),
    (
        2,
        "Peacock",
        ["Peacock", "Indian peafowl", "Peafowl"],
        "Indian peafowl",
        ("Pheasant", "Lyrebird", "Bird of paradise"),
        "The train is not the tail but elongated coverts; each male's eye-spots are unique, like a fingerprint in iridescence.",
    ),
    (
        2,
        "Orangutan",
        ["Orangutan", "Orang-utan", "Bornean orangutan"],
        "Bornean orangutan",
        ("Gorilla", "Chimpanzee", "Gibbon"),
        "The name means person of the forest; orangutans are Asian great apes, long-armed, and the males grow cheek flanges.",
    ),
    (
        2,
        "Wolf",
        ["Wolf", "Grey wolf", "Gray wolf"],
        "Wolf",
        ("Coyote", "Dingo", "Jackal"),
        "The ancestor of the domestic dog; grey wolves hunt in packs and still range from Alaska to the Arabian desert.",
    ),
    (
        2,
        "Blue whale",
        ["Blue whale"],
        "Blue whale",
        ("Humpback whale", "Sperm whale", "Orca"),
        "The largest animal that has ever lived; a blue whale's tongue weighs as much as an elephant, and it feeds on krill.",
    ),
    (
        2,
        "Sea turtle",
        ["Sea turtle", "Green sea turtle", "Turtle"],
        "Green sea turtle",
        ("Tortoise", "Terrapin", "Seal"),
        "A marine turtle that grazes seagrass; adults return to natal beaches to nest, and the shell is fused to the spine.",
    ),
    # Level 3 — known, not instant
    (
        3,
        "Red panda",
        ["Red panda"],
        "Red panda",
        ("Raccoon", "Giant panda", "Coati"),
        "Not a bear and only a distant cousin of the giant panda; it lives in Himalayan bamboo and was the original 'panda' in English.",
    ),
    (
        3,
        "Sloth",
        ["Sloth", "Three-toed sloth", "Brown-throated sloth"],
        "Brown-throated sloth",
        ("Koala", "Slow loris", "Wombat"),
        "Algae grow in its coat, and it descends about once a week to defecate; three-toed sloths are the world's slowest mammals.",
    ),
    (
        3,
        "Platypus",
        ["Platypus", "Duck-billed platypus"],
        "Platypus",
        ("Echidna", "Otter", "Beaver"),
        "A venomous, egg-laying mammal that hunts with electroreception in its bill; early zoologists thought the skin was a hoax.",
    ),
    (
        3,
        "Axolotl",
        ["Axolotl"],
        "Axolotl",
        ("Newt", "Salamander", "Mudpuppy"),
        "A Mexican salamander that keeps its larval gills for life and can regenerate whole limbs, which is why labs keep it.",
    ),
    (
        3,
        "Meerkat",
        ["Meerkat", "Suricate"],
        "Meerkat",
        ("Prairie dog", "Mongoose", "Ground squirrel"),
        "A Kalahari mongoose that posts sentries; a standing meerkat is watching for eagles, not posing for a postcard.",
    ),
    (
        3,
        "Toucan",
        ["Toucan", "Toco toucan"],
        "Toco toucan",
        ("Hornbill", "Macaw", "Toucanet"),
        "The oversized bill is a radiator as much as a tool; toco toucans toss fruit with a flick of that colourful keel.",
    ),
    (
        3,
        "Chameleon",
        ["Chameleon", "Veiled chameleon"],
        "Veiled chameleon",
        ("Iguana", "Gecko", "Anole"),
        "It does not change colour only for camouflage: mood, light, and temperature all shift the skin, and each eye aims separately.",
    ),
    (
        3,
        "Lemur",
        ["Lemur", "Ring-tailed lemur"],
        "Ring-tailed lemur",
        ("Meerkat", "Coati", "Mongoose"),
        "Madagascar's most photographed primate; troops 'stink-fight' by wiping scent on their striped tails and waving them.",
    ),
    (
        3,
        "Narwhal",
        ["Narwhal"],
        "Narwhal",
        ("Beluga", "Orca", "Sperm whale"),
        "The tusk is a spiralled left tooth packed with nerves; Arctic hunters called it the sea unicorn long before zoologists agreed.",
    ),
    (
        3,
        "Okapi",
        ["Okapi"],
        "Okapi",
        ("Zebra", "Kudu", "Giraffe"),
        "The giraffe's only living close relative, striped at the rump; Western science did not describe it until 1901.",
    ),
    # Level 4 — pub-quiz hard
    (
        4,
        "Capybara",
        ["Capybara"],
        "Capybara",
        ("Guinea pig", "Nutria", "Mara"),
        "The world's largest rodent, a water-loving cousin of the guinea pig that grazes in herds on South American riverbanks.",
    ),
    (
        4,
        "Quokka",
        ["Quokka"],
        "Quokka",
        ("Pademelon", "Potoroo", "Wallaby"),
        "A small wallaby of Rottnest Island whose resting face looks like a grin; feeding them is illegal in Western Australia.",
    ),
    (
        4,
        "Fennec fox",
        ["Fennec fox", "Fennec"],
        "Fennec fox",
        ("Arctic fox", "Bat-eared fox", "Kit fox"),
        "The Sahara's smallest fox; those huge ears dump heat and catch the scratch of insects under sand.",
    ),
    (
        4,
        "Pangolin",
        ["Pangolin", "Ground pangolin", "Cape pangolin"],
        "Ground pangolin",
        ("Armadillo", "Aardvark", "Anteater"),
        "The only mammal with keratin scales; it rolls into a ball and is, grimly, the most trafficked mammal on Earth.",
    ),
    (
        4,
        "Cassowary",
        ["Cassowary", "Southern cassowary"],
        "Southern cassowary",
        ("Emu", "Ostrich", "Rhea"),
        "A flightless New Guinea bird with a casque and a dagger inner claw; cassowaries have killed people who blocked a path.",
    ),
    (
        4,
        "Tapir",
        ["Tapir", "Malayan tapir"],
        "Malayan tapir",
        ("Peccary", "Capybara", "Pygmy hippo"),
        "An odd-toed ungulate related to horses and rhinos; the Malayan species wears a black-and-white saddle that breaks up its outline.",
    ),
    (
        4,
        "Mandrill",
        ["Mandrill"],
        "Mandrill",
        ("Baboon", "Gelada", "Drill"),
        "The largest monkey; a male's blue-and-red face gets brighter with rank, and the rump matches for good measure.",
    ),
    (
        4,
        "Kiwi",
        ["Kiwi", "North Island brown kiwi"],
        "Kiwi (bird)",
        ("Emu", "Kakapo", "Takahe"),
        "A flightless New Zealand bird with nostrils at the tip of its bill; it sniffs out worms like a mammal and lays a huge egg.",
    ),
    (
        4,
        "Shoebill",
        ["Shoebill", "Shoebill stork", "Whale-headed stork"],
        "Shoebill",
        ("Marabou stork", "Pelican", "Secretarybird"),
        "A still-hunting East African marsh bird whose bill looks like a wooden shoe and can decapitate a lungfish.",
    ),
    (
        4,
        "Maned wolf",
        ["Maned wolf"],
        "Maned wolf",
        ("Red fox", "Grey wolf", "Bush dog"),
        "Not a wolf: a long-legged South American canid that hunts alone in grassland and smells, unkindly, of cannabis.",
    ),
    # Level 5 — specialist wipeouts
    (
        5,
        "Aye-aye",
        ["Aye-aye"],
        "Aye-aye",
        ("Tarsier", "Slow loris", "Bushbaby"),
        "A nocturnal Madagascan lemur that taps on wood and fishes grubs with a skeletal middle finger, like a woodpecker in fur.",
    ),
    (
        5,
        "Kakapo",
        ["Kakapo", "Kākāpō", "Owl parrot"],
        "Kākāpō",
        ("Kea", "Kaka", "Takahe"),
        "The world's only flightless parrot; males boom from hilltop leks in Fiordland, and the surviving birds all have names.",
    ),
    (
        5,
        "Saiga",
        ["Saiga", "Saiga antelope"],
        "Saiga antelope",
        ("Takin", "Markhor", "Chiru"),
        "A steppe antelope whose swollen nose filters dust and warms freezing air; mass die-offs still hammer the remaining herds.",
    ),
    (
        5,
        "Markhor",
        ["Markhor"],
        "Markhor",
        ("Ibex", "Tur", "Tahr"),
        "Pakistan's national animal, a wild goat with corkscrew horns that can exceed 1.5 metres on an old male.",
    ),
    (
        5,
        "Gharial",
        ["Gharial", "Gavial"],
        "Gharial",
        ("Crocodile", "Alligator", "Tomistoma"),
        "A fish-eating crocodilian of Indian rivers; the male's bulbous snout-boss is a ghara, a pot, and it is critically endangered.",
    ),
    (
        5,
        "Tarsier",
        ["Tarsier", "Philippine tarsier"],
        "Philippine tarsier",
        ("Aye-aye", "Slow loris", "Galago"),
        "Each eyeball is as large as its brain; a tarsier cannot move those eyes, so it rotates its head like an owl to hunt insects.",
    ),
    (
        5,
        "Tuatara",
        ["Tuatara"],
        "Tuatara",
        ("Iguana", "Gecko", "Bearded dragon"),
        "Not a lizard: the last rhynchocephalian, a living fossil of New Zealand that can live well past a century.",
    ),
    (
        5,
        "Fossa",
        ["Fossa"],
        "Fossa (animal)",
        ("Civet", "Mongoose", "Jaguarundi"),
        "Madagascar's top predator, a mongoose relative that looks like a small cougar and hunts lemurs through the canopy.",
    ),
    (
        5,
        "Leafy seadragon",
        ["Leafy seadragon", "Leafy sea dragon", "Glauert's seadragon"],
        "Leafy seadragon",
        ("Weedy seadragon", "Seahorse", "Pipefish"),
        "An Australian seahorse cousin whose leaf-like fins drift like seaweed; males brood the eggs on a tail patch.",
    ),
    (
        5,
        "Pink fairy armadillo",
        ["Pink fairy armadillo", "Pichiciego"],
        "Pink fairy armadillo",
        ("Pangolin", "Mole", "Nine-banded armadillo"),
        "The smallest armadillo, a pink-plated sand-swimmer of Argentina that is almost never seen above ground in daylight.",
    ),
]


def _slug(text: str) -> str:
    raw = "".join(ch.lower() if ch.isalnum() else "-" for ch in text).strip("-")
    while "--" in raw:
        raw = raw.replace("--", "-")
    return raw


def animals() -> list[dict]:
    out: list[dict] = []
    seen: set[str] = set()
    for difficulty, canonical, aliases, wiki, foils, note in ROWS:
        answers: list[str] = []
        used: set[str] = set()
        for answer in aliases:
            key = answer.casefold()
            if key in used:
                continue
            used.add(key)
            answers.append(answer)
        family = f"img:animal:{_slug(canonical)}"
        if family in seen:
            raise SystemExit(f"duplicate animal family {family}")
        seen.add(family)
        choices = [answers[0], *foils]
        accepted = {answer.casefold() for answer in answers}
        if len({choice.casefold() for choice in choices}) != 4:
            raise SystemExit(f"bad choices for {family}: {choices}")
        if any(choice.casefold() in accepted for choice in foils):
            raise SystemExit(f"foil collides with answer for {family}")
        if len(note) < 40:
            raise SystemExit(f"thin note: {family}")
        out.append(
            {
                "difficulty": difficulty,
                "prompt": "Which animal is this?",
                "answers": answers,
                "kind": "text",
                "note": note,
                "family": family,
                "subtype": "image-animal",
                "topic": "Animals",
                "choices": choices,
                "image": "",
                "imageCredit": WIKI,
                "wiki": wiki,
            }
        )
    return out
