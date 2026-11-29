#!/usr/bin/env python3
"""Write the Images bank: People, Landmarks, Animals, Flags, Art, and Languages picture cards."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent))
from brand_more import EXTRA as EXTRA_BRANDS, RECALIBRATE
from flag_set import flag_rows
from image_animals import animals
from art_double import attach_art_fields
from image_more import extra_art, extra_landmarks, extra_people

BANK = Path(__file__).resolve().parent / "bank" / "images.json"
WIKI = "Wikimedia Commons"
FLAG_CREDIT = "Flags via Flagcdn"


def commons(filename: str) -> str:
    return f"https://commons.wikimedia.org/wiki/Special:FilePath/{quote(filename)}?width=800"


def flag_url(iso: str) -> str:
    return f"https://flagcdn.com/w320/{iso.lower()}.png"


def card(
    difficulty: int,
    topic: str,
    prompt: str,
    answers: list[str],
    kind: str,
    note: str,
    family: str,
    choices: list[str],
    image: str,
    image_alt: str,
    credit: str,
    subtype: str,
) -> dict:
    return {
        "difficulty": difficulty,
        "prompt": prompt,
        "answers": answers,
        "kind": kind,
        "note": note,
        "family": family,
        "subtype": subtype,
        "topic": topic,
        "choices": choices,
        "image": image,
        "imageAlt": image_alt,
        "imageCredit": credit,
    }


def people() -> list[dict]:
    rows = [
        (1, "Albert Einstein", ["Albert Einstein", "Einstein"], ["Albert Einstein", "Niels Bohr", "Max Planck", "Erwin Schrödinger"], "Albert Einstein Head.jpg", "His 1905 papers remade physics; the wild hair became shorthand for genius."),
        (1, "Abraham Lincoln", ["Abraham Lincoln", "Lincoln"], ["Abraham Lincoln", "Ulysses S. Grant", "Andrew Johnson", "James A. Garfield"], "Abraham Lincoln O-77 matte collodion print.jpg", "The 16th US president issued the Emancipation Proclamation and was shot at Ford's Theatre."),
        (1, "Charlie Chaplin", ["Charlie Chaplin", "Chaplin", "Charles Chaplin"], ["Charlie Chaplin", "Buster Keaton", "Harold Lloyd", "Stan Laurel"], "Charlie Chaplin.jpg", "The London-born silent-film clown built the Little Tramp into early Hollywood's most famous face."),
        (1, "Marilyn Monroe", ["Marilyn Monroe", "Monroe", "Norma Jeane"], ["Marilyn Monroe", "Audrey Hepburn", "Grace Kelly", "Rita Hayworth"], "Marilyn Monroe publicity photo.jpg", "Born Norma Jeane, she became Hollywood's blonde icon in Gentlemen Prefer Blondes and Some Like It Hot."),
        (1, "Elvis Presley", ["Elvis Presley", "Elvis"], ["Elvis Presley", "Buddy Holly", "Chuck Berry", "Little Richard"], "Elvis Presley promoting Jailhouse Rock.jpg", "The Mississippi-born singer mixed blues and country into rock and roll and was nicknamed the King."),
        (1, "Nelson Mandela", ["Nelson Mandela", "Mandela", "Madiba"], ["Nelson Mandela", "Desmond Tutu", "Thabo Mbeki", "Oliver Tambo"], "Nelson Mandela 1994.jpg", "After 27 years in prison he became South Africa's first Black president and a symbol of reconciliation."),
        (1, "Elizabeth II", ["Elizabeth II", "Queen Elizabeth II", "Queen Elizabeth"], ["Elizabeth II", "Victoria", "Mary of Teck", "Alexandra of Denmark"], "Queen Elizabeth II official portrait for 1959 tour.jpg", "She reigned over the United Kingdom for seventy years, the longest of any British monarch."),
        (1, "Muhammad Ali", ["Muhammad Ali", "Ali", "Cassius Clay"], ["Muhammad Ali", "Joe Frazier", "George Foreman", "Sonny Liston"], "Muhammad Ali NYWTS.jpg", "Born Cassius Clay, he won Olympic gold and three world heavyweight titles, and talked as fast as he punched."),
        (2, "Winston Churchill", ["Winston Churchill", "Churchill"], ["Winston Churchill", "Clement Attlee", "Neville Chamberlain", "Anthony Eden"], "Sir Winston Churchill - 19086236948.jpg", "Britain's wartime prime minister, famous for cigars, V-signs, and speeches that held the country in 1940."),
        (2, "Mahatma Gandhi", ["Mahatma Gandhi", "Gandhi", "Mohandas Gandhi"], ["Mahatma Gandhi", "Jawaharlal Nehru", "Sardar Patel", "Subhas Chandra Bose"], "Mahatma-Gandhi, studio, 1931.jpg", "He led India to independence through non-violent civil disobedience and the Salt March."),
        (2, "Martin Luther King Jr.", ["Martin Luther King Jr.", "Martin Luther King", "MLK"], ["Martin Luther King Jr.", "Malcolm X", "Jesse Jackson", "John Lewis"], "Martin Luther King, Jr..jpg", "The Baptist minister's I Have a Dream speech defined the US civil rights movement."),
        (2, "Frida Kahlo", ["Frida Kahlo", "Kahlo"], ["Frida Kahlo", "Diego Rivera", "Georgia O'Keeffe", "Tamara de Lempicka"], "Frida Kahlo, by Guillermo Kahlo.jpg", "The Mexican painter's self-portraits, unibrow and all, made her one of the most recognisable artists of the century."),
        (2, "John Lennon", ["John Lennon", "Lennon"], ["John Lennon", "Paul McCartney", "George Harrison", "Ringo Starr"], "John Lennon, 1974 (border cropped).jpg", "A Beatle who wrote Imagine, he was shot outside the Dakota in New York in 1980."),
        (2, "Che Guevara", ["Che Guevara", "Che", "Ernesto Guevara"], ["Che Guevara", "Fidel Castro", "Camilo Cienfuegos", "Raúl Castro"], "CheHigh.jpg", "The Argentine Marxist became the face of revolution after Korda's photograph at a Havana memorial."),
        (2, "Malala Yousafzai", ["Malala Yousafzai", "Malala"], ["Malala Yousafzai", "Greta Thunberg", "Aung San Suu Kyi", "Nadiya Hussain"], "Malala Yousafzai at Girl Summit 2014.jpg", "Shot by the Taliban for going to school, she became the youngest Nobel Peace Prize laureate."),
        (2, "Stephen Hawking", ["Stephen Hawking", "Hawking"], ["Stephen Hawking", "Roger Penrose", "Carl Sagan", "Richard Feynman"], "Stephen Hawking.StarChild.jpg", "The Cambridge cosmologist wrote A Brief History of Time and kept working after motor neurone disease took his speech."),
        (3, "Charles Darwin", ["Charles Darwin", "Darwin"], ["Charles Darwin", "Alfred Russel Wallace", "Thomas Huxley", "Joseph Hooker"], "Charles Darwin seated crop.jpg", "On the Origin of Species set out evolution by natural selection after the Beagle voyage."),
        (3, "Marie Curie", ["Marie Curie", "Curie", "Maria Skłodowska-Curie"], ["Marie Curie", "Lise Meitner", "Rosalind Franklin", "Dorothy Hodgkin"], "Marie Curie c. 1920s.jpg", "She discovered polonium and radium and remains the only person with Nobel Prizes in both physics and chemistry."),
        (3, "Neil Armstrong", ["Neil Armstrong", "Armstrong"], ["Neil Armstrong", "Buzz Aldrin", "Michael Collins", "John Glenn"], "Neil Armstrong pose.jpg", "The Apollo 11 commander was the first human to step onto the Moon, in July 1969."),
        (3, "Audrey Hepburn", ["Audrey Hepburn", "Hepburn"], ["Audrey Hepburn", "Grace Kelly", "Ingrid Bergman", "Katharine Hepburn"], "Audrey Hepburn 1956.jpg", "The Breakfast at Tiffany's star later devoted herself to UNICEF; the little black dress became her silhouette."),
        (3, "Nikola Tesla", ["Nikola Tesla", "Tesla"], ["Nikola Tesla", "Thomas Edison", "George Westinghouse", "Guglielmo Marconi"], "Tesla circa 1890.jpeg", "The Serbian-American inventor championed alternating current and dreamed of wireless power in Colorado Springs."),
        (3, "Rosa Parks", ["Rosa Parks", "Parks"], ["Rosa Parks", "Harriet Tubman", "Sojourner Truth", "Ida B. Wells"], "Rosaparks.jpg", "Her 1955 refusal to give up a Montgomery bus seat helped launch the boycott that made King a national figure."),
        (3, "Ada Lovelace", ["Ada Lovelace", "Lovelace"], ["Ada Lovelace", "Charles Babbage", "Grace Hopper", "Mary Somerville"], "Ada Lovelace portrait.jpg", "Byron's daughter wrote notes on Babbage's Analytical Engine that are often called the first computer program."),
        (3, "Ernest Hemingway", ["Ernest Hemingway", "Hemingway"], ["Ernest Hemingway", "F. Scott Fitzgerald", "John Steinbeck", "William Faulkner"], "Ernest Hemingway 1950.jpg", "The spare-prose novelist of The Old Man and the Sea won the Nobel Prize and made Key West and Havana his haunts."),
        (4, "Alan Turing", ["Alan Turing", "Turing"], ["Alan Turing", "John von Neumann", "Alonzo Church", "Claude Shannon"], "Alan Turing Aged 16.jpg", "He broke Enigma codes at Bletchley Park and set out the mathematical idea of a universal computing machine."),
        (4, "Simone de Beauvoir", ["Simone de Beauvoir", "de Beauvoir", "Beauvoir"], ["Simone de Beauvoir", "Jean-Paul Sartre", "Hannah Arendt", "Simone Weil"], "Simone de Beauvoir.jpg", "The Second Sex argued one is not born a woman but becomes one, a founding text of modern feminism."),
        (4, "Haile Selassie", ["Haile Selassie", "Selassie", "Ras Tafari"], ["Haile Selassie", "Menelik II", "Jomo Kenyatta", "Kwame Nkrumah"], "Haile Selassie in full dress.jpg", "Ethiopia's emperor addressed the League of Nations after the Italian invasion and is revered in Rastafari."),
        (4, "Ibn Sina", ["Ibn Sina", "Avicenna"], ["Ibn Sina", "Al-Farabi", "Averroes", "Al-Kindi"], "Portrait of Avicenna on a silver vase.jpg", "Known in Latin as Avicenna, the Persian polymath's Canon of Medicine was a European textbook for centuries."),
        (4, "Hedy Lamarr", ["Hedy Lamarr", "Lamarr"], ["Hedy Lamarr", "Ingrid Bergman", "Greta Garbo", "Marlene Dietrich"], "Hedy Lamarr Publicity Photo for The Heavenly Body 1944.jpg", "The Hollywood star co-patented frequency-hopping spread spectrum, a cousin of the idea behind Wi-Fi."),
        (4, "James Baldwin", ["James Baldwin", "Baldwin"], ["James Baldwin", "Richard Wright", "Langston Hughes", "Ralph Ellison"], "James Baldwin 37 Allan Warren.jpg", "The Harlem essayist of The Fire Next Time wrote about race and sexuality from Paris as much as New York."),
        (4, "Emmy Noether", ["Emmy Noether", "Noether"], ["Emmy Noether", "Sophie Germain", "Sofia Kovalevskaya", "Maryam Mirzakhani"], "Emmy Noether (1882-1935).jpg", "Her theorem linking symmetries to conservation laws is a pillar of modern physics; Göttingen long refused her a proper post."),
        (4, "Frederick Douglass", ["Frederick Douglass", "Douglass"], ["Frederick Douglass", "Booker T. Washington", "W. E. B. Du Bois", "Sojourner Truth"], "Frederick Douglass (circa 1879).jpg", "The escaped slave became the 19th century's most photographed American and a fierce abolitionist orator."),
        (5, "Søren Kierkegaard", ["Søren Kierkegaard", "Kierkegaard"], ["Søren Kierkegaard", "Friedrich Nietzsche", "Arthur Schopenhauer", "G. W. F. Hegel"], "Kierkegaard.jpg", "The Danish thinker of Either/Or and Fear and Trembling is often called the first existentialist."),
        (5, "Sei Shōnagon", ["Sei Shōnagon", "Shōnagon", "Sei Shonagon"], ["Sei Shōnagon", "Murasaki Shikibu", "Izumi Shikibu", "Ono no Komachi"], "Sei Shonagon.jpg", "A Heian court lady, she wrote The Pillow Book, a miscellany of lists, gossip, and razor observation."),
        (5, "Toussaint Louverture", ["Toussaint Louverture", "Toussaint L'Ouverture", "Louverture"], ["Toussaint Louverture", "Jean-Jacques Dessalines", "Henri Christophe", "Alexandre Pétion"], "General Toussaint Louverture.jpg", "He led the Haitian Revolution that defeated Napoleon's army and made Haiti the first Black republic."),
        (5, "Mary Anning", ["Mary Anning", "Anning"], ["Mary Anning", "Georges Cuvier", "Richard Owen", "Gideon Mantell"], "Mary Anning.jpg", "The Lyme Regis fossil hunter found ichthyosaurs and plesiosaurs that forced Victorian science to rethink deep time."),
        (5, "Patrice Lumumba", ["Patrice Lumumba", "Lumumba"], ["Patrice Lumumba", "Mobutu Sese Seko", "Joseph Kasa-Vubu", "Moïse Tshombe"], "Patrice Lumumba, 1960.jpg", "Congo's first prime minister was deposed and murdered in 1961; he remains an icon of African independence."),
        (5, "Hannah Arendt", ["Hannah Arendt", "Arendt"], ["Hannah Arendt", "Theodor Adorno", "Walter Benjamin", "Karl Jaspers"], "Hannah Arendt 1975.jpg", "The German-American political theorist coined 'the banality of evil' covering the Eichmann trial."),
        (5, "Zheng He", ["Zheng He", "Cheng Ho"], ["Zheng He", "Kublai Khan", "Yongle Emperor", "Marco Polo"], "ZhengHe.jpg", "The Ming admiral's treasure fleets reached East Africa decades before Vasco da Gama rounded the Cape."),
        (5, "Hypatia", ["Hypatia"], ["Hypatia", "Cleopatra", "Aspasia", "Sappho"], "Hypatia portrait.jpg", "The Alexandrian mathematician and philosopher was murdered by a Christian mob in 415, a cautionary tale of late antiquity."),
    ]
    out = []
    for difficulty, name, answers, choices, filename, note in rows:
        slug = "".join(ch.lower() if ch.isalnum() else "-" for ch in name).strip("-")
        out.append(
            card(
                difficulty,
                "People",
                "Who is this?",
                answers,
                "name",
                note,
                f"img:person:{slug}",
                choices,
                commons(filename),
                f"Portrait of {answers[0]}",
                WIKI,
                "image-person",
            )
        )
    return out


def landmarks() -> list[dict]:
    rows = [
        (1, "Eiffel Tower", ["Eiffel Tower", "the Eiffel Tower", "Tour Eiffel"], ["Eiffel Tower", "Arc de Triomphe", "Notre-Dame", "Sacré-Cœur"], "Tour Eiffel Wikimedia Commons.jpg", "Gustave Eiffel's 1889 iron lattice was meant to be temporary; Parisians now treat it as the city's signature."),
        (1, "Statue of Liberty", ["Statue of Liberty", "Liberty Enlightening the World"], ["Statue of Liberty", "Christ the Redeemer", "Colossus of Rhodes", "Motherland Calls"], "Statue of Liberty 7.jpg", "France's gift to the United States, she has stood in New York Harbour since 1886 with a broken chain at her feet."),
        (1, "Taj Mahal", ["Taj Mahal"], ["Taj Mahal", "Red Fort", "Humayun's Tomb", "Jama Masjid"], "Taj Mahal (Edited).jpeg", "Shah Jahan built this white-marble mausoleum at Agra for Mumtaz Mahal; it took some twenty thousand workers."),
        (1, "Colosseum", ["Colosseum", "the Colosseum", "Coliseum", "Flavian Amphitheatre"], ["Colosseum", "Pantheon", "Circus Maximus", "Roman Forum"], "Colosseum in Rome, Italy - April 2007.jpg", "Rome's Flavian amphitheatre held fifty thousand spectators for gladiator fights and staged sea battles."),
        (1, "Big Ben", ["Big Ben", "Elizabeth Tower", "the Elizabeth Tower"], ["Big Ben", "Tower Bridge", "Nelson’s Column", "The Monument"], "Clock Tower - Palace of Westminster, London - May 2007.jpg", "Strictly the great bell, the name stuck to the clock tower of the Palace of Westminster, now Elizabeth Tower."),
        (1, "Sydney Opera House", ["Sydney Opera House"], ["Sydney Opera House", "Guggenheim Bilbao", "Walt Disney Concert Hall", "Harbour Bridge"], "Sydney Opera House - Dec 2008.jpg", "Jørn Utzon's shell roofs on Bennelong Point took fourteen years and a political storm to finish."),
        (1, "Great Wall of China", ["Great Wall of China", "the Great Wall", "Great Wall"], ["Great Wall of China", "Hadrian's Wall", "Berlin Wall", "Maginot Line"], "The Great Wall of China at Jinshanling-edit.jpg", "Ming-era brick walls snake across northern China; contrary to the myth, they are not visible from the Moon."),
        (1, "Pyramids of Giza", ["Pyramids of Giza", "Great Pyramid", "Giza pyramids", "Pyramids of Egypt"], ["Pyramids of Giza", "Ziggurat of Ur", "Chichén Itzá", "Teotihuacan"], "All Gizah Pyramids.jpg", "Khufu's Great Pyramid was the world's tallest building for nearly four thousand years."),
        (2, "Christ the Redeemer", ["Christ the Redeemer", "Cristo Redentor"], ["Christ the Redeemer", "Statue of Liberty", "Christ of the Ozarks", "Cristo de la Concordia"], "Cristo Redentor Rio de Janeiro 4.jpg", "The Art Deco Christ with open arms has stood on Rio's Corcovado since 1931, watching over Guanabara Bay."),
        (2, "Machu Picchu", ["Machu Picchu"], ["Machu Picchu", "Cusco", "Choquequirao", "Ollantaytambo"], "Machu Picchu, Peru.jpg", "Hiram Bingham brought the Inca citadel above the Urubamba to world notice in 1911; it was never really lost to locals."),
        (2, "Golden Gate Bridge", ["Golden Gate Bridge"], ["Golden Gate Bridge", "Brooklyn Bridge", "Tower Bridge", "Ponte Vecchio"], "GoldenGateBridge-001.jpg", "San Francisco's International Orange span opened in 1937 and was, for a time, the longest suspension bridge on Earth."),
        (2, "Stonehenge", ["Stonehenge"], ["Stonehenge", "Avebury", "Carnac", "Newgrange"], "Stonehenge2007 07 30.jpg", "The Wiltshire sarsen circle was raised in stages from about 3000 BCE; bluestones came all the way from Wales."),
        (2, "Mount Fuji", ["Mount Fuji", "Fuji", "Fujisan"], ["Mount Fuji", "Mount Kilimanjaro", "Mount Etna", "Mount Rainier"], "Mount Fuji from Lake Kawaguchi.jpg", "Japan's sacred stratovolcano last erupted in 1707 and has been a pilgrimage and woodblock-print subject for centuries."),
        (2, "Acropolis of Athens", ["Acropolis", "the Acropolis", "Acropolis of Athens", "Parthenon"], ["Acropolis", "Delphi", "Olympia", "Knossos"], "The Parthenon in Athens.jpg", "The marble Parthenon on the Athenian rock was a temple to Athena and is now a shorthand for classical Greece."),
        (2, "Petra", ["Petra"], ["Petra", "Palmyra", "Jerash", "Madain Saleh"], "Al Khazneh Petra Front.jpg", "The Nabataean treasury façade is cut from rose-red sandstone in a Siq that Indiana Jones made famous."),
        (2, "Sagrada Família", ["Sagrada Família", "Sagrada Familia"], ["Sagrada Família", "Notre-Dame", "Duomo di Milano", "St Peter's Basilica"], "Sagrada Familia 01.jpg", "Gaudí's still-unfinished Barcelona basilica has been a building site since 1882, paid for by visitors."),
        (3, "Angkor Wat", ["Angkor Wat"], ["Angkor Wat", "Bagan", "Borobudur", "Ayutthaya"], "Angkor Wat.jpg", "The 12th-century Khmer temple city in Cambodia began as Hindu and became Buddhist; it is on the national flag."),
        (3, "Neuschwanstein Castle", ["Neuschwanstein", "Neuschwanstein Castle"], ["Neuschwanstein", "Hohenzollern Castle", "Versailles", "Windsor Castle"], "Neuschwanstein Castle LOC print.jpg", "Ludwig II's fairy-tale pile in Bavaria later inspired Disney's Sleeping Beauty Castle."),
        (3, "Uluru", ["Uluru", "Ayers Rock"], ["Uluru", "Kata Tjuta", "Wave Rock", "Twelve Apostles"], "Uluru (Ayers Rock), Northern Territory, Australia.jpg", "The sandstone monolith in the Northern Territory is sacred to the Anangu; climbing it is now banned."),
        (3, "Hagia Sophia", ["Hagia Sophia"], ["Hagia Sophia", "Blue Mosque", "Topkapi Palace", "Süleymaniye Mosque"], "Hagia Sophia 1.jpg", "Justinian's great church in Constantinople later served as a mosque, a museum, and a mosque again."),
        (3, "Moai of Rapa Nui", ["Moai", "Easter Island statues", "Rapa Nui moai"], ["Moai", "Olmec heads", "Terracotta Army", "Sphinx"], "Moai Rano raraku.jpg", "The ancestral figures of Rapa Nui, Easter Island, were carved from tuff and walked into place with ropes."),
        (3, "Alhambra", ["Alhambra", "the Alhambra"], ["Alhambra", "Mezquita of Córdoba", "Alcázar of Seville", "Generalife"], "Alhambra Granada Spain.jpg", "The Nasrid palace in Granada is a last masterpiece of al-Andalus, all stucco, water, and inscribed verse."),
        (3, "Chichén Itzá", ["Chichén Itzá", "Chichen Itza", "El Castillo"], ["Chichén Itzá", "Tikal", "Palenque", "Teotihuacan"], "Chichen Itza 3.jpg", "The Maya-Toltec pyramid of Kukulcán throws a serpent of shadow down its stair at the equinox."),
        (3, "St Basil's Cathedral", ["St Basil's Cathedral", "Saint Basil's Cathedral", "Pokrovsky Cathedral"], ["St Basil's Cathedral", "St Isaac's Cathedral", "Church of the Savior on Spilled Blood", "Assumption Cathedral"], "Saint Basil's Cathedral in Moscow.jpg", "Ivan the Terrible's carnival of onion domes sits on Red Square; the architect was later said, wrongly, to have been blinded."),
        (4, "Great Zimbabwe", ["Great Zimbabwe"], ["Great Zimbabwe", "Timbuktu", "Lalibela", "Kilwa"], "Great Zimbabwe 1.jpg", "The dry-stone city that gave Zimbabwe its name flourished on gold and cattle from the 11th century."),
        (4, "Lalibela", ["Lalibela", "Rock churches of Lalibela"], ["Lalibela", "Axum", "Gondar", "Debre Damo"], "Bet Giyorgis 02.jpg", "A 13th-century Ethiopian king had eleven churches hewn down into the rock, including the cruciform Bet Giyorgis."),
        (4, "Sigiriya", ["Sigiriya"], ["Sigiriya", "Anuradhapura", "Polonnaruwa", "Dambulla"], "Sigiriya.jpg", "Kashyapa I's 5th-century rock fortress in Sri Lanka is famous for frescoes of cloud maidens and a lion-gate stair."),
        (4, "Potala Palace", ["Potala Palace", "the Potala"], ["Potala Palace", "Jokhang", "Norbulingka", "Tashilhunpo"], "Potala Palace.jpg", "The Dalai Lamas' winter palace in Lhasa climbs thirteen storeys up Red Hill, a statement in white and ochre."),
        (4, "Newgrange", ["Newgrange"], ["Newgrange", "Stonehenge", "Knowth", "Maeshowe"], "Newgrange.jpg", "This Irish passage tomb is older than the pyramids; the roof-box lights the chamber at the winter solstice."),
        (4, "Borobudur", ["Borobudur"], ["Borobudur", "Prambanan", "Angkor Wat", "Bayon"], "Borobudur 2011.jpg", "The world's largest Buddhist temple is a stone mandala of stupas on a Java hill, buried under ash until the 19th century."),
        (4, "Meteora", ["Meteora"], ["Meteora", "Mount Athos", "Mystras", "Delphi"], "Meteora monasteries.jpg", "Greek Orthodox monasteries perch on sandstone pillars in Thessaly, once reached only by nets and ladders."),
        (4, "Sacsayhuamán", ["Sacsayhuamán", "Sacsayhuaman"], ["Sacsayhuamán", "Machu Picchu", "Qorikancha", "Pisac"], "Sacsayhuaman, Cusco, Perú.jpg", "Inca masons fitted cyclopean limestone above Cusco so tightly a knife blade still will not go between the stones."),
        (5, "Göbekli Tepe", ["Göbekli Tepe", "Gobekli Tepe"], ["Göbekli Tepe", "Çatalhöyük", "Jericho", "Stonehenge"], "Gobekli Tepe.jpg", "These T-shaped pillars in southeast Turkey are about 11,000 years old, a temple before farming had even settled."),
        (5, "Ellora Caves", ["Ellora", "Ellora Caves", "Kailasa temple"], ["Ellora", "Ajanta", "Elephanta", "Mahabalipuram"], "Kailasa temple, Ellora 02.jpg", "The Kailasa temple at Ellora was carved downward from a basalt cliff, a Hindu, Buddhist, and Jain complex in one hillside."),
        (5, "Nan Madol", ["Nan Madol"], ["Nan Madol", "Easter Island", "Rapa Nui", "Moai platforms"], "Nan Madol.jpg", "A ruined city of basalt islets off Pohnpei in Micronesia, built on a lagoon and sometimes called the Venice of the Pacific."),
        (5, "Derinkuyu", ["Derinkuyu", "Derinkuyu underground city"], ["Derinkuyu", "Cappadocia caves", "Petra", "Kaymakli"], "Derinkuyu Underground City.jpg", "This Cappadocian underground city could hold thousands, complete with stables, churches, and millstones for doors."),
        (5, "Rapa Nui Orongo", ["Orongo", "Orongo village"], ["Orongo", "Anakena", "Ahu Tongariki", "Rano Raraku"], "Orongo Easter Island.jpg", "The ceremonial village on Rapa Nui's crater rim was the seat of the birdman cult that succeeded the moai era."),
        (5, "Great Mosque of Djenné", ["Great Mosque of Djenné", "Djenné Mosque"], ["Great Mosque of Djenné", "Sankore Mosque", "Kairouan", "Hassan II Mosque"], "Great Mosque of Djenné 3.jpg", "The world's largest mud-brick building is replastered by the whole town of Djenné every year after the rains."),
        (5, "Moai ahu Tongariki", ["Ahu Tongariki", "Tongariki"], ["Ahu Tongariki", "Ahu Akivi", "Anakena", "Rano Raraku"], "Ahu Tongariki.jpg", "Fifteen restored moai stand in a line on Rapa Nui's largest ahu, toppled by a tsunami and raised again in the 1990s."),
        (5, "Skara Brae", ["Skara Brae"], ["Skara Brae", "Maeshowe", "Jarlshof", "Callanish"], "Skara Brae.jpg", "A Neolithic village in Orkney, complete with stone dressers, was revealed when a storm stripped the dunes in 1850."),
    ]
    out = []
    for difficulty, name, answers, choices, filename, note in rows:
        slug = "".join(ch.lower() if ch.isalnum() else "-" for ch in name).strip("-")
        out.append(
            card(
                difficulty,
                "Landmarks",
                "What is this landmark?",
                answers,
                "place",
                note,
                f"img:landmark:{slug}",
                choices,
                commons(filename),
                f"Photograph of {answers[0]}",
                WIKI,
                "image-landmark",
            )
        )
    return out


def flags() -> list[dict]:
    out = []
    for difficulty, iso, name, answers, choices, note in flag_rows():
        out.append(
            card(
                difficulty,
                "Flags",
                "Which country is this flag?",
                answers,
                "place",
                note,
                f"img:flag:{iso}",
                choices,
                flag_url(iso),
                f"Flag of {name}",
                FLAG_CREDIT,
                "image-flag",
            )
        )
    return out


def art() -> list[dict]:
    rows = [
        (1, "Mona Lisa", ["Mona Lisa", "La Gioconda", "La Joconde"], ["Mona Lisa", "Girl with a Pearl Earring", "The Lady of Shalott", "Whistler's Mother"], "Mona Lisa, by Leonardo da Vinci, from C2RMF retouched.jpg", "Leonardo's portrait of Lisa Gherardini hangs behind glass in the Louvre and is the most visited painting on Earth."),
        (1, "The Starry Night", ["The Starry Night", "Starry Night"], ["The Starry Night", "Wheatfield with Crows", "The Scream", "Impression, Sunrise"], "Van Gogh - Starry Night - Google Art Project.jpg", "Van Gogh painted the swirling sky in 1889 from the asylum at Saint-Rémy; the village is invented."),
        (1, "The Scream", ["The Scream"], ["The Scream", "The Starry Night", "The Kiss", "Composition VIII"], "The Scream.jpg", "Munch wrote of feeling a 'great infinite scream' through nature; the most famous version is in Oslo's National Gallery."),
        (1, "Girl with a Pearl Earring", ["Girl with a Pearl Earring"], ["Girl with a Pearl Earring", "Mona Lisa", "The Milkmaid", "Las Meninas"], "Girl with a Pearl Earring.jpg", "Vermeer's tronie of a girl in a turban is often called the Dutch Mona Lisa; the pearl may be glass."),
        (1, "The Birth of Venus", ["The Birth of Venus"], ["The Birth of Venus", "Primavera", "Venus of Urbino", "Olympia"], "Sandro Botticelli - La nascita di Venere - Google Art Project - edited.jpg", "Botticelli's Venus arrives on a scallop shell, a Medici-era hymn to classical myth painted in Florence."),
        (1, "American Gothic", ["American Gothic"], ["American Gothic", "Nighthawks", "Christina's World", "Campbell's Soup Cans"], "Grant Wood - American Gothic - Google Art Project.jpg", "Grant Wood used his sister and his dentist as the pitchfork pair in front of a Carpenter Gothic house in Iowa."),
        (1, "The Persistence of Memory", ["The Persistence of Memory"], ["The Persistence of Memory", "The Elephants", "Swans Reflecting Elephants", "The Lovers"], "The Persistence of Memory.jpg", "Dalí's melting watches on a Catalan shore became the postcard of Surrealism."),
        (1, "The Night Watch", ["The Night Watch"], ["The Night Watch", "The Anatomy Lesson", "Las Meninas", "The Ambassadors"], "The Night Watch - HD.jpg", "Rembrandt's huge militia portrait is not actually a night scene; varnish made it look that way for centuries."),
        (2, "The Great Wave off Kanagawa", ["The Great Wave off Kanagawa", "The Great Wave", "Under the Wave off Kanagawa"], ["The Great Wave off Kanagawa", "Red Fuji", "Sudden Shower over Shin-Ōhashi", "Ejiri in Suruga Province"], "Tsunami by hokusai 19th century.jpg", "Hokusai's woodblock of a clawing wave with Mount Fuji beyond is the most famous image in Japanese art."),
        (2, "Guernica", ["Guernica"], ["Guernica", "Les Demoiselles d'Avignon", "The Weeping Woman", "Massacre in Korea"], "PicassoGuernica.jpg", "Picasso painted the bombing of a Basque town in black, white, and grey for the 1937 Paris Exposition."),
        (2, "The Kiss", ["The Kiss"], ["The Kiss", "Judith and the Head of Holofernes", "Portrait of Adele Bloch-Bauer I", "Danaë"], "The Kiss - Gustav Klimt - Google Cultural Institute.jpg", "Klimt's gold-leaf couple is the jewel of Viennese Jugendstil, two figures dissolving into pattern."),
        (2, "Water Lilies", ["Water Lilies", "Nymphéas"], ["Water Lilies", "Impression, Sunrise", "Woman with a Parasol", "Haystacks"], "Claude Monet - Water Lilies - 1906, Ryerson.jpg", "Monet spent his last decades painting the pond at Giverny until the lilies filled entire walls."),
        (2, "Las Meninas", ["Las Meninas"], ["Las Meninas", "The Night Watch", "Arnolfini Portrait", "The Ambassadors"], "Las Meninas, by Diego Velázquez, from Prado in Google Earth.jpg", "Velázquez paints himself painting the Infanta, with the king and queen only visible in a mirror."),
        (2, "The Creation of Adam", ["The Creation of Adam"], ["The Creation of Adam", "The Last Judgement", "School of Athens", "The Expulsion"], "Michelangelo - Creation of Adam (cropped).jpg", "The nearly touching fingers of God and Adam are the most quoted detail of the Sistine Chapel ceiling."),
        (2, "Nighthawks", ["Nighthawks"], ["Nighthawks", "American Gothic", "Early Sunday Morning", "Automat"], "Nighthawks by Edward Hopper 1942.jpg", "Hopper's all-night diner, all glass and loneliness, has no visible door; the street is empty."),
        (2, "Impression, Sunrise", ["Impression, Sunrise"], ["Impression, Sunrise", "Water Lilies", "The Houses of Parliament", "Woman with a Parasol"], "Claude Monet, Impression, soleil levant.jpg", "A hazy Le Havre dawn that gave Impressionism its name after a critic used the title as an insult."),
        (3, "The Arnolfini Portrait", ["Arnolfini Portrait", "The Arnolfini Portrait", "Arnolfini Wedding"], ["Arnolfini Portrait", "The Ambassadors", "Las Meninas", "Giovanni Arnolfini"], "Van Eyck - Arnolfini Portrait.jpg", "Van Eyck's 1434 couple, a convex mirror, and a signature that says he 'was here' — still argued over as wedding or contract."),
        (3, "The School of Athens", ["The School of Athens"], ["The School of Athens", "The Disputation of the Sacrament", "Parnassus", "The Fire in the Borgo"], "Sanzio 01.jpg", "Raphael put Plato and Aristotle at the centre of a Vatican fresco packed with ancient philosophers in Renaissance dress."),
        (3, "Liberty Leading the People", ["Liberty Leading the People"], ["Liberty Leading the People", "The Raft of the Medusa", "The Death of Marat", "The Third of May 1808"], "Eugène Delacroix - Liberty Leading the People (28th July 1830) - WGA6177.jpg", "Delacroix's bare-breasted Liberty on the barricades commemorates the July Revolution of 1830, not 1789."),
        (3, "A Sunday Afternoon on the Island of La Grande Jatte", ["A Sunday Afternoon on the Island of La Grande Jatte", "La Grande Jatte"], ["A Sunday Afternoon on the Island of La Grande Jatte", "Bathers at Asnières", "Luncheon of the Boating Party", "Le Déjeuner sur l'herbe"], "Georges Seurat - A Sunday on La Grande Jatte -- 1884 - Google Art Project.jpg", "Seurat's pointillist park scene took two years of tiny dots and froze a Paris Sunday into geometry."),
        (3, "The Ambassadors", ["The Ambassadors"], ["The Ambassadors", "Arnolfini Portrait", "Las Meninas", "The Night Watch"], "Hans Holbein the Younger - The Ambassadors - Google Art Project.jpg", "Holbein's two Frenchmen hide a distorted skull that only resolves when you stand to the side."),
        (3, "The Raft of the Medusa", ["The Raft of the Medusa"], ["The Raft of the Medusa", "Liberty Leading the People", "The Death of Sardanapalus", "Scene of the Deluge"], "JEAN LOUIS THÉODORE GÉRICAULT - La Balsa de la Medusa (Museo del Louvre, 1818-19).jpg", "Géricault turned a real French shipwreck and cannibalism scandal into a vast Romantic history painting."),
        (3, "Composition with Red, Blue and Yellow", ["Composition with Red, Blue and Yellow"], ["Composition with Red, Blue and Yellow", "Broadway Boogie Woogie", "Black Square", "Who's Afraid of Red, Yellow and Blue"], "Piet Mondriaan, 1930 - Mondrian Composition II in Red, Blue, and Yellow.jpg", "Mondrian's grid and primary colours are De Stijl in a nutshell, painted in 1930."),
        (3, "The Son of Man", ["The Son of Man"], ["The Son of Man", "The Treachery of Images", "Golconda", "The Human Condition"], "The Son of Man.jpg", "Magritte's bowler-hatted man with a hovering green apple hiding the face is a self-portrait of concealment."),
        (4, "The Garden of Earthly Delights", ["The Garden of Earthly Delights"], ["The Garden of Earthly Delights", "The Haywain Triptych", "The Last Judgement", "The Temptation of St Anthony"], "The Garden of Earthly Delights by Bosch High Resolution.jpg", "Bosch's triptych of Paradise, a surreal orgy, and Hell still refuses a single agreed meaning."),
        (4, "Les Demoiselles d'Avignon", ["Les Demoiselles d'Avignon"], ["Les Demoiselles d'Avignon", "Guernica", "Les Demoiselles de la Seine", "Woman with Pears"], "Les Demoiselles d'Avignon.jpg", "Picasso's 1907 brothel scene, with Iberian and African mask faces, is treated as Cubism's big bang."),
        (4, "Whistler's Mother", ["Whistler's Mother", "Arrangement in Grey and Black No. 1"], ["Whistler's Mother", "American Gothic", "Portrait of Madame X", "Arrangement in Grey and Black No. 2"], "Whistlers Mother high res.jpg", "Whistler insisted it was an arrangement in grey and black; the world insisted on calling it his mother."),
        (4, "The Death of Marat", ["The Death of Marat"], ["The Death of Marat", "The Death of Socrates", "The Oath of the Horatii", "Napoleon Crossing the Alps"], "Jacques-Louis David - The Death of Marat - Google Cultural Institute 2.jpg", "David painted the murdered revolutionary in his bath as a Jacobin Pietà, the letter from Charlotte Corday still in his hand."),
        (4, "Christina's World", ["Christina's World"], ["Christina's World", "Nighthawks", "American Gothic", "Early Sunday Morning"], "Christina's World.jpg", "Wyeth's neighbour Anna Christina Olson crawls through a Maine field toward a grey house; she had a degenerative disease."),
        (4, "The Tower of Babel", ["The Tower of Babel"], ["The Tower of Babel", "The Hunters in the Snow", "Netherlandish Proverbs", "The Census at Bethlehem"], "Pieter Bruegel the Elder - The Tower of Babel (Vienna) - Google Art Project - edited.jpg", "Bruegel's unfinished ziggurat is Rome's Colosseum recast as Genesis pride, busy with tiny labourers."),
        (4, "Olympia", ["Olympia"], ["Olympia", "Venus of Urbino", "The Birth of Venus", "Grande Odalisque"], "Edouard Manet - Olympia - Google Art Project.jpg", "Manet's 1863 nude stares back; the black cat and orchid made a Titian pose into a Paris scandal."),
        (4, "The Fighting Temeraire", ["The Fighting Temeraire"], ["The Fighting Temeraire", "Rain, Steam and Speed", "The Slave Ship", "Snow Storm"], "The Fighting Temeraire.jpg", "Turner towed the veteran of Trafalgar to the breaker's yard in a blaze of sunset, sail giving way to steam."),
        (5, "The Ghent Altarpiece", ["Ghent Altarpiece", "The Adoration of the Mystic Lamb", "Het Lam Gods"], ["Ghent Altarpiece", "Isenheim Altarpiece", "Portinari Altarpiece", "Beaune Altarpiece"], "Lamgods open.jpg", "Van Eyck's polyptych has been stolen, split, and copied more than almost any work; the Just Judges panel is still missing."),
        (5, "Las Hilanderas", ["Las Hilanderas", "The Fable of Arachne", "The Spinners"], ["Las Hilanderas", "Las Meninas", "The Surrender of Breda", "Vulcan's Forge"], "Las Hilanderas, by Diego Velázquez, from Prado in Google Earth.jpg", "Velázquez stages Arachne's contest with Minerva as a tapestry workshop, a painting about painting."),
        (5, "The Isenheim Altarpiece", ["Isenheim Altarpiece"], ["Isenheim Altarpiece", "Ghent Altarpiece", "Beaune Altarpiece", "Portinari Altarpiece"], "Grunewald Isenheim1.jpg", "Grünewald's crucified Christ, pitted with plague sores, was made for a hospital chapel at Isenheim."),
        (5, "Black Square", ["Black Square"], ["Black Square", "White on White", "Composition with Red, Blue and Yellow", "Who's Afraid of Red, Yellow and Blue"], "Kazimir Malevich, 1915, Black Suprematic Square, oil on linen canvas, 79.5 x 79.5 cm, Tretyakov Gallery, Moscow.jpg", "Malevich hung this black-on-white square in the icon corner of a 1915 Petrograd show and called it the zero of painting."),
        (5, "The Hay Wain", ["The Hay Wain"], ["The Hay Wain", "Salisbury Cathedral from the Meadows", "Flatford Mill", "The Cornfield"], "John Constable The Hay Wain.jpg", "Constable's Dedham Vale cart crossing the Stour looked radical in 1821 for being a working landscape, not a history scene."),
        (5, "Where Do We Come From? What Are We? Where Are We Going?", ["Where Do We Come From? What Are We? Where Are We Going?"], ["Where Do We Come From? What Are We? Where Are We Going?", "Spirit of the Dead Watching", "The Yellow Christ", "Vision After the Sermon"], "Paul Gauguin-D'ou venons-nous.jpg", "Gauguin painted this huge Tahitian allegory in 1897 and said he intended it as a last testament."),
        (5, "The Sleeping Gypsy", ["The Sleeping Gypsy"], ["The Sleeping Gypsy", "The Dream", "The Snake Charmer", "Tiger in a Tropical Storm"], "The Sleeping Gypsy.jpg", "Rousseau's lion sniffing a sleeping lute-player in the desert is naïve, moonlit, and oddly tender."),
        (5, "Campbell's Soup Cans", ["Campbell's Soup Cans", "32 Campbell's Soup Cans"], ["Campbell's Soup Cans", "Marilyn Diptych", "Brillo Boxes", "Whaam!"], "Campbells Soup Cans 2.jpg", "Warhol's 32 canvases of soup flavours, one per variety, made the supermarket shelf into a museum wall."),
    ]
    out = []
    for difficulty, name, answers, choices, filename, note in rows:
        slug = "".join(ch.lower() if ch.isalnum() else "-" for ch in answers[0]).strip("-")
        out.append(
            card(
                difficulty,
                "Art pieces",
                "Which painting is this?",
                answers,
                "text",
                note,
                f"img:art:{slug}",
                choices,
                commons(filename),
                f"Painting: {answers[0]}",
                WIKI,
                "image-art",
            )
        )
    return out


SIMPLE_ICONS = "Simple Icons"
CREDIT = SIMPLE_ICONS


def brands() -> list[dict]:
    # Pictograms and favicons only — no readable wordmarks.
    # iconSource: simple:<slug>:<version>:<hex>  or  commons:<filename>
    rows = [
        (1, "Nike", ["Nike"], ["Nike", "Adidas", "Puma", "Reebok"], "nike", "simple:nike:13.21.0:111111", SIMPLE_ICONS, "The Swoosh was drawn in 1971 by a Portland student, Carolyn Davidson, who was paid thirty-five dollars."),
        (1, "Adidas", ["Adidas"], ["Adidas", "Nike", "Puma", "Umbro"], "adidas", "simple:adidas:13.21.0:000000", SIMPLE_ICONS, "The three-bar mountain is Adi Dassler's mark; the name stitches Adi and the first letters of Dassler."),
        (1, "McDonald's", ["McDonald's", "McDonalds"], ["McDonald's", "Burger King", "KFC", "Wendy's"], "mcdonalds", "simple:mcdonalds:13.21.0:FBC817", SIMPLE_ICONS, "The Golden Arches began as the real parabolic beams of early restaurants, then became the M."),
        (1, "Apple", ["Apple"], ["Apple", "Microsoft", "IBM", "Dell"], "apple", "simple:apple:13.21.0:000000", SIMPLE_ICONS, "The bitten apple, in use since 1977, replaced a fiddly Newton-under-the-tree illustration nobody could read at small size."),
        (1, "Google", ["Google"], ["Google", "Bing", "Yahoo", "DuckDuckGo"], "google", "simple:google:13.21.0:4285F4", SIMPLE_ICONS, "The four-colour G is the favicon of the search giant; the old serif wordmark was retired in 2015."),
        (1, "Amazon", ["Amazon"], ["Amazon", "eBay", "Alibaba", "Walmart"], "amazon", "simple:amazon:13.21.0:FF9900", SIMPLE_ICONS, "The smile-arrow from a to z is the shop's app icon, a boast that it sells everything from A to Z."),
        (1, "YouTube", ["YouTube"], ["YouTube", "Vimeo", "Twitch", "Dailymotion"], "youtube", "simple:youtube:13.21.0:FF0000", SIMPLE_ICONS, "A play button on a rounded red rectangle has meant online video since Google bought the site in 2006."),
        (1, "Starbucks", ["Starbucks"], ["Starbucks", "Costa", "Pret A Manger", "Dunkin'"], "starbucks", "simple:starbucks:13.21.0:006241", SIMPLE_ICONS, "The twin-tailed siren comes from a 16th-century Norse woodcut; the green version dates from 1987."),
        (2, "Microsoft", ["Microsoft"], ["Microsoft", "Apple", "Google", "IBM"], "microsoft", "commons:Windows logo - 2021.svg", WIKI, "The four-square window mark has stood for Windows and the parent company since a 2012 redesign."),
        (2, "Pepsi", ["Pepsi"], ["Pepsi", "Coca-Cola", "RC Cola", "Fanta"], "pepsi", "simple:pepsi:9.21.0:2150A0", SIMPLE_ICONS, "The red, white, and blue globe has been restyled for decades; it began as a patriotic nod after the Second World War."),
        (2, "BMW", ["BMW"], ["BMW", "Mercedes-Benz", "Audi", "Volkswagen"], "bmw", "simple:bmw:13.21.0:0066B1", SIMPLE_ICONS, "The roundel is often said to be a spinning propeller; BMW says it is simply Bavarian blue and white."),
        (2, "Mercedes-Benz", ["Mercedes-Benz", "Mercedes"], ["Mercedes-Benz", "BMW", "Audi", "Lexus"], "mercedes", "simple:mercedes:13.21.0:242424", SIMPLE_ICONS, "The three-pointed star was meant to show engines on land, water, and air."),
        (2, "PlayStation", ["PlayStation"], ["PlayStation", "Xbox", "Nintendo", "Sega"], "playstation", "simple:playstation:13.21.0:0070D1", SIMPLE_ICONS, "The overlapping P and S have badged Sony's console line since the original PlayStation launched in 1994."),
        (2, "Netflix", ["Netflix"], ["Netflix", "Disney+", "HBO", "Amazon Prime"], "netflix", "simple:netflix:13.21.0:E50914", SIMPLE_ICONS, "The stacked red N replaced the old scrolling-film mark when the DVD-by-post firm became a streamer."),
        (2, "Spotify", ["Spotify"], ["Spotify", "Apple Music", "Deezer", "Tidal"], "spotify", "simple:spotify:13.21.0:1ED760", SIMPLE_ICONS, "Three curved sound waves on green are the badge of the Swedish streaming service launched in 2008."),
        (2, "Instagram", ["Instagram"], ["Instagram", "TikTok", "Snapchat", "Facebook"], "instagram", "simple:instagram:13.21.0:FF0069", SIMPLE_ICONS, "A rounded camera with a rainbow gradient is the app icon Facebook kept after buying the photo network."),
        (3, "Facebook", ["Facebook", "Meta"], ["Facebook", "Instagram", "Twitter", "TikTok"], "facebook", "simple:facebook:13.21.0:0866FF", SIMPLE_ICONS, "A lowercase f on blue is still the favicon, even after the parent company renamed itself Meta."),
        (3, "Twitter", ["Twitter", "X"], ["Twitter", "Facebook", "Instagram", "Threads"], "twitter", "simple:twitter:9.21.0:1DA1F2", SIMPLE_ICONS, "The blue bird was the face of the network before the 2023 rebrand to X."),
        (3, "Snapchat", ["Snapchat"], ["Snapchat", "Instagram", "TikTok", "WhatsApp"], "snapchat", "simple:snapchat:13.21.0:FFFC00", SIMPLE_ICONS, "A ghost on yellow stands for photos that vanish; Evan Spiegel's app made ephemeral sharing mainstream."),
        (3, "TikTok", ["TikTok"], ["TikTok", "Instagram", "YouTube", "Snapchat"], "tiktok", "simple:tiktok:13.21.0:000000", SIMPLE_ICONS, "A stylised musical note is the badge of ByteDance's short-video app that ate the 2020s."),
        (3, "Target", ["Target"], ["Target", "Walmart", "Kmart", "Costco"], "target", "simple:target:13.21.0:CC0000", SIMPLE_ICONS, "A red bullseye has marked the Minneapolis discounter since the 1960s, on stores and ads alike."),
        (3, "Airbnb", ["Airbnb"], ["Airbnb", "Booking.com", "Vrbo", "Expedia"], "airbnb", "simple:airbnb:13.21.0:FF5A5F", SIMPLE_ICONS, "The Bélo symbol is meant to look like a heart, a location pin, and a person at once."),
        (3, "Shell", ["Shell"], ["Shell", "BP", "Exxon", "Total"], "shell", "simple:shell:13.21.0:FFD500", SIMPLE_ICONS, "The pecten scallop has advertised the oil company since the 1900s, redrawn into today's red-and-yellow shell."),
        (3, "Wikipedia", ["Wikipedia"], ["Wikipedia", "Britannica", "Wiktionary", "Encarta"], "wikipedia", "commons:Wikipedia-logo-v2.svg", WIKI, "A globe of puzzle pieces, some still missing, stands for a free encyclopaedia anyone can edit."),
        (4, "Android", ["Android"], ["Android", "iOS", "Windows", "HarmonyOS"], "android", "simple:android:13.21.0:34A853", SIMPLE_ICONS, "A little green robot, nicknamed Bugdroid, has stood for Google's phone OS since 2007."),
        (4, "Xbox", ["Xbox"], ["Xbox", "PlayStation", "Nintendo", "Sega"], "xbox", "simple:xbox:9.21.0:107C10", SIMPLE_ICONS, "A sphere with a glowing X is the badge of Microsoft's console line, launched in 2001."),
        (4, "Volkswagen", ["Volkswagen", "VW"], ["Volkswagen", "Audi", "BMW", "Mercedes-Benz"], "volkswagen", "simple:volkswagen:13.21.0:151F5D", SIMPLE_ICONS, "A V stacked on a W in a circle has badged the Wolfsburg people's car since the 1930s."),
        (4, "Audi", ["Audi"], ["Audi", "BMW", "Mercedes-Benz", "Volkswagen"], "audi", "simple:audi:13.21.0:BB0A30", SIMPLE_ICONS, "Four interlocking rings stand for the four firms that merged into Auto Union, later Audi."),
        (4, "Tesla", ["Tesla"], ["Tesla", "Rivian", "Ford", "BMW"], "tesla", "simple:tesla:13.21.0:CC0000", SIMPLE_ICONS, "A stylised T, read as a cross-section of an electric motor, is Elon Musk's car marque."),
        (4, "GitHub", ["GitHub"], ["GitHub", "GitLab", "Bitbucket", "SourceForge"], "github", "simple:github:13.21.0:181717", SIMPLE_ICONS, "The Octocat — a cat with octopus arms — is the mascot of the Git host Microsoft bought in 2018."),
        (4, "Reddit", ["Reddit"], ["Reddit", "Twitter", "Tumblr", "Digg"], "reddit", "simple:reddit:13.21.0:FF4500", SIMPLE_ICONS, "Snoo, an alien in a red spacesuit, has been the mascot of the link-and-forum site since 2005."),
        (4, "Mastercard", ["Mastercard", "MasterCard"], ["Mastercard", "Visa", "American Express", "PayPal"], "mastercard", "simple:mastercard:13.21.0:EB001B", SIMPLE_ICONS, "Two overlapping red and yellow circles have marked the card network since the 1960s."),
        (5, "Discord", ["Discord"], ["Discord", "Slack", "Teams", "Skype"], "discord", "simple:discord:13.21.0:5865F2", SIMPLE_ICONS, "A game-controller face, nicknamed Clyde, is the badge of the chat app that ate online gaming."),
        (5, "Twitch", ["Twitch"], ["Twitch", "YouTube", "Kick", "Facebook Gaming"], "twitch", "simple:twitch:13.21.0:9146FF", SIMPLE_ICONS, "A speech-bubble with a sideways smirk, the Glitch, is the icon of Amazon's live-streaming site."),
        (5, "WhatsApp", ["WhatsApp"], ["WhatsApp", "Telegram", "Signal", "Messenger"], "whatsapp", "simple:whatsapp:13.21.0:25D366", SIMPLE_ICONS, "A phone in a speech bubble on green is the favicon of the messenger Facebook bought in 2014."),
        (5, "Puma", ["Puma"], ["Puma", "Nike", "Adidas", "Reebok"], "puma", "simple:puma:13.21.0:242B2F", SIMPLE_ICONS, "A leaping big cat, drawn in 1968, is the mark Rudolf Dassler chose after splitting from Adidas."),
        (5, "Ferrari", ["Ferrari"], ["Ferrari", "Lamborghini", "Porsche", "Maserati"], "ferrari", "simple:ferrari:13.21.0:D40000", SIMPLE_ICONS, "The prancing horse was the badge of First World War ace Francesco Baracca, given to Enzo Ferrari."),
        (5, "Olympics", ["Olympics", "Olympic Games", "IOC"], ["Olympics", "FIFA", "UEFA", "Commonwealth Games"], "olympics", "commons:Olympic rings without rims.svg", WIKI, "Five interlocking rings for the inhabited continents, designed by Pierre de Coubertin in 1913."),
        (5, "Toyota", ["Toyota"], ["Toyota", "Honda", "Nissan", "Hyundai"], "toyota", "simple:toyota:13.21.0:EB0A1E", SIMPLE_ICONS, "Three overlapping ovals are said to make a T, a steering wheel, and the hearts of customer and company."),
        (5, "Chevrolet", ["Chevrolet", "Chevy"], ["Chevrolet", "Ford", "Dodge", "GMC"], "chevrolet", "simple:chevrolet:13.21.0:CD9834", SIMPLE_ICONS, "The bowtie, registered in 1913, is often told as a pattern William Durant saw on wallpaper in Paris."),
    ]
    out = []
    for difficulty, _name, answers, choices, slug, icon_source, credit, note in rows:
        item = card(
            difficulty,
            "Brands",
            "Which brand is this?",
            answers,
            "text",
            note,
            f"img:brand:{slug}",
            choices,
            f"/images/brands/{slug}.webp",
            f"Icon of {answers[0]}",
            credit,
            "image-brand",
        )
        item["iconSource"] = icon_source
        out.append(item)
    for item in out:
        slug = str(item["family"]).rsplit(":", 1)[-1]
        if slug in RECALIBRATE:
            item["difficulty"] = RECALIBRATE[slug]
    for difficulty, answers, choices, slug, icon_source, note in EXTRA_BRANDS:
        item = card(
            difficulty,
            "Brands",
            "Which brand is this?",
            answers,
            "text",
            note,
            f"img:brand:{slug}",
            choices,
            f"/images/brands/{slug}.webp",
            f"Icon of {answers[0]}",
            CREDIT,
            "image-brand",
        )
        item["iconSource"] = icon_source
        out.append(item)
    return out


def language_card(
    difficulty: int,
    slug: str,
    answers: list[str],
    choices: list[str],
    script: str,
    font: str,
    direction: str,
    note: str,
) -> dict:
    return {
        "difficulty": difficulty,
        "prompt": "Which language is this?",
        "answers": answers,
        "kind": "text",
        "note": note,
        "family": f"img:language:{slug}",
        "subtype": "image-language",
        "topic": "Languages",
        "choices": choices,
        "image": "",
        "scriptText": script,
        "scriptFont": font,
        "scriptDirection": direction,
        "imageAlt": "",
        "imageCredit": "Phrase rendered for Who’s the hoohoo?",
    }


def languages() -> list[dict]:
    # Neutral pangram-style phrase in each language (script only on the card).
    rows = [
        (1, "french", "French", ["French"], ["French", "Spanish", "Italian", "Portuguese"], "Le rapide renard brun saute par-dessus le chien paresseux.", "latin", "ltr", "French spread with the monarchy and Revolution; Parisian French became the school standard spoken from Dakar to Quebec."),
        (1, "spanish", "Spanish", ["Spanish"], ["Spanish", "French", "Catalan", "Portuguese"], "El rápido zorro marrón salta sobre el perro perezoso.", "latin", "ltr", "Spanish carries more than 500 million speakers; the Real Academia still guards grammar from Madrid while Latin America remade the vocabulary."),
        (1, "italian", "Italian", ["Italian"], ["Italian", "Spanish", "Romanian", "French"], "La rapida volpe marrone salta sopra il cane pigro.", "latin", "ltr", "Modern Italian grew from Tuscan used by Dante and Petrarch; the Accademia della Crusca in Florence has watched the language since 1583."),
        (1, "german", "German", ["German"], ["German", "Dutch", "English", "Swedish"], "Der schnelle braune Fuchs springt über den faulen Hund.", "latin", "ltr", "German is the most spoken mother tongue in the European Union; Hochdeutsch was forged by printers, Luther's Bible, and school reform."),
        (1, "portuguese", "Portuguese", ["Portuguese"], ["Portuguese", "Spanish", "Italian", "Galician"], "A rápida raposa marrom salta sobre o cão preguiçoso.", "latin", "ltr", "Portuguese sailed with explorers; Brazil alone has more speakers than Portugal, Angola, and Mozambique combined."),
        (1, "dutch", "Dutch", ["Dutch"], ["Dutch", "German", "Afrikaans", "English"], "De snelle bruine vos springt over de luie hond.", "latin", "ltr", "Dutch straddles German and English; Afrikaans split off from Cape Dutch and is still close enough for careful readers to follow."),
        (1, "swedish", "Swedish", ["Swedish"], ["Swedish", "Norwegian", "Danish", "Finnish"], "Den snabba bruna räven hoppar över den lata hunden.", "latin", "ltr", "Swedish is East Scandinavian; Norway and Denmark can follow Swedish media without subtitles more often than the other way around."),
        (1, "romanian", "Romanian", ["Romanian"], ["Romanian", "Italian", "Spanish", "Hungarian"], "Vulpea maro rapidă sare peste câinele leneș.", "latin", "ltr", "Romanian is the easternmost major Romance language, surrounded by Slavic and Hungarian neighbours yet still plainly Latin at its core."),
        (2, "polish", "Polish", ["Polish"], ["Polish", "Czech", "Slovak", "Russian"], "Szybki brązowy lis przeskakuje przez leniwiego psa.", "latin", "ltr", "Polish uses Latin script with diacritics; the language kept Church Slavonic borrowings and a stubborn consonant clusters reputation."),
        (2, "czech", "Czech", ["Czech"], ["Czech", "Polish", "Slovak", "Croatian"], "Rychlá hnědá liška skáče přes líného psa.", "latin", "ltr", "Czech and Slovak were one literary tradition for centuries; Czech split into a national standard when Bohemia joined the Austrian empire."),
        (2, "hungarian", "Hungarian", ["Hungarian"], ["Hungarian", "Finnish", "Estonian", "Turkish"], "A gyors barna róka átugrik a lusta kutyán.", "latin", "ltr", "Hungarian is Finno-Ugric, not Indo-European; Magyar stands alone in Central Europe with vowel harmony and agglutinative grammar."),
        (2, "turkish", "Turkish", ["Turkish"], ["Turkish", "Azerbaijani", "Uzbek", "Persian"], "Çabuk kahverengi tilki tembel köpeğin üzerinden atlar.", "latin", "ltr", "Turkish shifted from Arabic to Latin letters in the 1920s; Atatürk's alphabet reform aimed to boost literacy almost overnight."),
        (2, "vietnamese", "Vietnamese", ["Vietnamese"], ["Vietnamese", "Thai", "Khmer", "Chinese"], "Con cáo nâu nhanh nhảy qua con chó lười.", "latin", "ltr", "Vietnamese is tonal and now uses a Latin-based script with tone marks; French missionaries and courts shaped the modern spelling."),
        (2, "indonesian", "Indonesian", ["Indonesian"], ["Indonesian", "Malay", "Tagalog", "Javanese"], "Rubah cokelat yang cepat melompati anjing yang malas.", "latin", "ltr", "Bahasa Indonesia was agreed as a national language in 1928; it is Malay at heart, understood across thousands of islands."),
        (2, "filipino", "Filipino", ["Filipino", "Tagalog"], ["Filipino", "Indonesian", "Malay", "Cebuano"], "Ang mabilis na kayumangging soro ay tumatalon sa tamad na aso.", "latin", "ltr", "Filipino is built on Tagalog with vocabulary from Spanish, English, and other Philippine languages; the capital is its anchor."),
        (2, "swahili", "Swahili", ["Swahili"], ["Swahili", "Zulu", "Hausa", "Amharic"], "Mbweha mwekundu wa haraka huruka juu ya mbwa mvivu.", "latin", "ltr", "Swahili spread as a coastal trade language on the Indian Ocean; Arabic loanwords sit on a Bantu grammar frame."),
        (3, "russian", "Russian", ["Russian"], ["Russian", "Bulgarian", "Ukrainian", "Belarusian"], "Быстрая коричневая лиса перепрыгивает через ленивую собаку.", "cyrillic", "ltr", "Russian Cyrillic came from monks; Peter the Great trimmed letters and the 1918 reform cut more still."),
        (3, "ukrainian", "Ukrainian", ["Ukrainian"], ["Ukrainian", "Russian", "Polish", "Belarusian"], "Швидка руда лисиця стрибає через ледачого пса.", "cyrillic", "ltr", "Ukrainian has the letters ґ, ї, and і that mark it off from Russian; the literary standard rose in the nineteenth century."),
        (3, "greek", "Greek", ["Greek"], ["Greek", "Russian", "Bulgarian", "Armenian"], "Η γρήγορη καφέ αλεπού πηδάει πάνω από τον τεμπέλη σκύλο.", "greek", "ltr", "Modern Greek simplifies classical accent and spelling; the alphabet has been stable in spirit since classical Athens."),
        (3, "bulgarian", "Bulgarian", ["Bulgarian"], ["Bulgarian", "Russian", "Serbian", "Macedonian"], "Бързата кафява лисица прескача мързеливото куче.", "cyrillic", "ltr", "Bulgaria adopted Cyrillic early; Bulgarian is the Slavic language that keeps definite articles as suffixes."),
        (3, "serbian", "Serbian", ["Serbian"], ["Serbian", "Croatian", "Bosnian", "Bulgarian"], "Брза смеђа лисица скаче преко лењог пса.", "cyrillic", "ltr", "Serbian is one language with two official scripts; schools may teach Cyrillic or Latin, and both appear on the same street signs."),
        (3, "belarusian", "Belarusian", ["Belarusian"], ["Belarusian", "Russian", "Ukrainian", "Polish"], "Хуткая рыжая лісіца пераскачвае ленявую сабаку.", "cyrillic", "ltr", "Belarusian has the letter ў and a softer sound than Russian; it was standard in schools before Soviet policy pushed Russian harder."),
        (3, "macedonian", "Macedonian", ["Macedonian"], ["Macedonian", "Bulgarian", "Serbian", "Albanian"], "Брзата кафеава лисица скока над мрзеливото куче.", "cyrillic", "ltr", "Macedonian was codified in the twentieth century; it is South Slavic with its own academy and standard Cyrillic."),
        (3, "kazakh", "Kazakh", ["Kazakh"], ["Kazakh", "Uzbek", "Kyrgyz", "Tatar"], "Қоңыр түсті түлкі жалқау иттің үстінен секіреді.", "cyrillic", "ltr", "Kazakh has toggled between Arabic, Latin, and Cyrillic scripts in a century; the country plans another Latin shift for the future."),
        (4, "arabic", "Arabic", ["Arabic"], ["Arabic", "Persian", "Urdu", "Hebrew"], "الثعلب البني السريع يقفز فوق الكلب الكسول.", "arabic", "rtl", "Arabic is written right to left and has dozens of dialects; Modern Standard Arabic is the formal thread tying news from Rabat to Baghdad."),
        (4, "hebrew", "Hebrew", ["Hebrew"], ["Hebrew", "Arabic", "Yiddish", "Aramaic"], "השועל החום המהיר קופץ מעל הכלב העצלן.", "hebrew", "rtl", "Modern Hebrew was revived for daily life in the twentieth century; biblical grammar returned as a spoken national language."),
        (4, "hindi", "Hindi", ["Hindi"], ["Hindi", "Urdu", "Bengali", "Punjabi"], "तेज़ भूरी लोमड़ी आलसी कुत्ते के ऊपर से कूदती है।", "devanagari", "ltr", "Hindi in Devanagari is India's most spoken official language; Urdu shares much grammar but usually writes in Perso-Arabic script."),
        (4, "thai", "Thai", ["Thai"], ["Thai", "Lao", "Khmer", "Vietnamese"], "สุนัขจิ้งจอกสีน้ำตาลที่รวดเร็วกระโดดข้ามสุนัขขี้เกียจ", "thai", "ltr", "Thai has no spaces between words and no capital letters; tone and politeness particles do much of the social work."),
        (4, "korean", "Korean", ["Korean"], ["Korean", "Japanese", "Chinese", "Mongolian"], "재빠른 갈색 여우가 게으른 개를 뛰어넘는다.", "hangul", "ltr", "Hangul was designed in the 1440s with letter shapes that echo mouth position; South Korea still celebrates its inventor, King Sejong."),
        (4, "japanese", "Japanese", ["Japanese"], ["Japanese", "Chinese", "Korean", "Ainu"], "素早い茶色の狐が怠け者の犬を飛び越える。", "japanese", "ltr", "Japanese mixes hiragana, katakana, and kanji; a single sentence may jump between all three without changing sound."),
        (4, "chinese", "Chinese", ["Chinese", "Mandarin"], ["Chinese", "Japanese", "Korean", "Vietnamese"], "敏捷的棕色狐狸跳过了懒惰的狗。", "chinese", "ltr", "Mandarin is the official standard; simplified characters are used in mainland China while Taiwan and Hong Kong often prefer traditional forms."),
        (4, "armenian", "Armenian", ["Armenian"], ["Armenian", "Georgian", "Greek", "Russian"], "Արագ շագանակագույն աղվեսը ցատկում է տառապած շան վրայով։", "armenian", "ltr", "Armenian has had its own alphabet since about 405 CE; eastern and western dialects diverged across empires and diaspora."),
        (5, "georgian", "Georgian", ["Georgian"], ["Georgian", "Armenian", "Russian", "Turkish"], "სწრაფი ყავისფერი მელა ხტულობს ზეზაპიან ძაღლს.", "georgian", "ltr", "Georgian script is curvilinear and unique to the Caucasus; the language sits in its own Kartvelian family beside Svan and Mingrelian."),
        (5, "amharic", "Amharic", ["Amharic"], ["Amharic", "Swahili", "Arabic", "Tigrinya"], "በፍጥነት ቡናማው ቀበሮ ላስታውቃ የከልያለውን ውሻ ቀድሞ ይዘላል።", "ethiopic", "ltr", "Amharic uses the Ethiopic syllabary; it is Ethiopia's working language and has been an imperial court tongue for centuries."),
        (5, "burmese", "Burmese", ["Burmese", "Myanmar"], ["Burmese", "Thai", "Khmer", "Lao"], "လျင်မြန်သော မီးခိုးရောင်မြေခွေးသည် ပျင်းရိသော ခွေးပေါ်မှ ခုန်ကျော်သွားသည်။", "myanmar", "ltr", "Burmese is written in a circular script with no spaces; Myanmar is the political name, but the language is still called Burmese in linguistics."),
        (5, "khmer", "Khmer", ["Khmer", "Cambodian"], ["Khmer", "Thai", "Lao", "Vietnamese"], "កញ្ជ្រោងពណ៌ត្នោតលឿនលោតលើឆ្កែខ្ជិល។", "khmer", "ltr", "Khmer script carries ornate vowel signs; Cambodia's classical literature flowed through palm-leaf manuscripts at Angkor."),
        (5, "tibetan", "Tibetan", ["Tibetan"], ["Tibetan", "Chinese", "Nepali", "Mongolian"], "ཙ་མ་དེམ་པོ་སྐྱིམས་པའི་ཝ་སྐྱེལ་གཅིག་གི་སྟེང་ནས་མཆོང་།", "tibetan", "ltr", "Tibetan is written in an abugida; Lhasa dialect is the prestige form, while Amdo and Khams sound very different to outsiders."),
        (5, "sinhala", "Sinhala", ["Sinhala"], ["Sinhala", "Tamil", "Malayalam", "Bengali"], "වේගවත් දුවං වලින් ලේන්නගෙන සුමට නායක බල්ලන් ඉදිරියට පනී.", "sinhala", "ltr", "Sinhala has looping letters unlike Tamil on the same island; Sri Lanka's majority language grew from Pali Buddhist scholarship."),
        (5, "lao", "Lao", ["Lao"], ["Lao", "Thai", "Khmer", "Vietnamese"], "ສຸນັກຈິງຈອກສີນຳຕານແລວເກີນໂດດຂ້າມສຸນັກຂີ້ຄ້າ.", "lao", "ltr", "Lao script resembles Thai with national spelling rules; Laos and Thailand share a long border and many cognates."),
        (5, "mongolian", "Mongolian", ["Mongolian"], ["Mongolian", "Russian", "Kazakh", "Chinese"], "Хурдан бор өнгийн үнэг залхуу нохойг алгасан.", "mongolian", "ltr", "Mongolia writes in Cyrillic in daily life; the traditional vertical script survives on monuments and in Inner Mongolia."),
    ]
    return [
        language_card(difficulty, slug, answers, choices, script, font, direction, note)
        for difficulty, slug, _name, answers, choices, script, font, direction, note in rows
    ]


TOPIC_DIR = {
    "People": "people",
    "Landmarks": "landmarks",
    "Animals": "animals",
    "Flags": "flags",
    "Art pieces": "art",
    "Brands": "brands",
}


def keep_local_image(item: dict) -> None:
    folder = TOPIC_DIR.get(str(item.get("topic", "")))
    if not folder:
        return
    family = str(item.get("family", ""))
    parts = family.split(":")
    slug = parts[-1] if len(parts) >= 3 else ""
    if not slug:
        return
    dest = Path(__file__).resolve().parents[1] / "public" / "images" / folder / f"{slug}.webp"
    if dest.is_file():
        item["image"] = f"/images/{folder}/{slug}.webp"


def main() -> None:
    items = (
        people()
        + extra_people()
        + landmarks()
        + extra_landmarks()
        + animals()
        + flags()
        + art()
        + extra_art()
        + brands()
        + languages()
    )
    for item in items:
        keep_local_image(item)
        if item.get("topic") == "Art pieces":
            attach_art_fields(item)
    BANK.write_text(json.dumps(items, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    from collections import Counter

    topics = Counter(item["topic"] for item in items)
    diffs = Counter((item["topic"], item["difficulty"]) for item in items)
    print(f"Wrote {len(items)} image cards to {BANK}")
    print("Topics:", dict(topics))
    print("By topic and level:", dict(sorted(diffs.items())))
    for item in items:
        if len(item["note"]) < 40:
            raise SystemExit(f"thin note: {item['family']}")
        if item["choices"][0] != item["answers"][0]:
            raise SystemExit(f"choices[0] mismatch {item['family']}")


if __name__ == "__main__":
    main()
