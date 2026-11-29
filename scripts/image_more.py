#!/usr/bin/env python3
"""Extra People, Landmarks, and Art pieces so each topic reaches about 100."""

from __future__ import annotations

import hashlib

WIKI = "Wikimedia Commons"

# difficulty, canonical, aliases, wikipedia title, note
PEOPLE: list[tuple[int, str, list[str], str, str]] = [
    (1, "Napoleon", ["Napoleon", "Napoleon Bonaparte", "Napoleon I"], "Napoleon", "The Corsican artillery officer crowned himself emperor in 1804 and redrew the map of Europe before Waterloo."),
    (1, "Queen Victoria", ["Queen Victoria", "Victoria"], "Queen Victoria", "She gave her name to an age, reigning from 1837 to 1901 as the British Empire reached its widest extent."),
    (1, "Wolfgang Amadeus Mozart", ["Wolfgang Amadeus Mozart", "Mozart"], "Wolfgang Amadeus Mozart", "The Salzburg prodigy wrote more than forty symphonies and operas including The Magic Flute before dying at thirty-five."),
    (1, "Ludwig van Beethoven", ["Ludwig van Beethoven", "Beethoven"], "Ludwig van Beethoven", "He wrote the symphonies that bridge the classical and romantic eras, including the Ninth, after he had gone deaf."),
    (1, "William Shakespeare", ["William Shakespeare", "Shakespeare"], "William Shakespeare", "The Stratford playwright's plays, from Hamlet to the comedies, are the most performed body of work in English."),
    (1, "Pablo Picasso", ["Pablo Picasso", "Picasso"], "Pablo Picasso", "The Spanish painter co-founded Cubism and kept reinventing himself from the Blue Period through Guernica."),
    (1, "Vincent van Gogh", ["Vincent van Gogh", "Van Gogh"], "Vincent van Gogh", "The Dutch painter sold almost nothing in his lifetime; the sunflowers and starry skies made him famous afterwards."),
    (1, "Barack Obama", ["Barack Obama", "Obama"], "Barack Obama", "He was the 44th president of the United States and the first Black person elected to the office, serving from 2009 to 2017."),
    (1, "Diana, Princess of Wales", ["Diana, Princess of Wales", "Princess Diana", "Diana"], "Diana, Princess of Wales", "The Princess of Wales became the most photographed woman of the 1980s and campaigned against landmines before her death in 1997."),
    (1, "Michael Jackson", ["Michael Jackson", "Jackson"], "Michael Jackson", "The King of Pop turned the music video into an event with Thriller and kept the moonwalk as his signature step."),
    (1, "Walt Disney", ["Walt Disney", "Disney"], "Walt Disney", "He built an animation studio on a mouse and then a theme park, and his name is still on both."),
    (1, "Pelé", ["Pelé", "Pele", "Edson Arantes do Nascimento"], "Pelé", "The Brazilian forward won three World Cups and is still the name people reach for when they mean the greatest footballer."),
    (2, "Leonardo da Vinci", ["Leonardo da Vinci", "Leonardo"], "Leonardo da Vinci", "The Renaissance polymath painted the Mona Lisa and the Last Supper and filled notebooks with machines that the age could not yet build."),
    (2, "Isaac Newton", ["Isaac Newton", "Newton"], "Isaac Newton", "The Cambridge mathematician set out gravity and the laws of motion and shares credit for calculus with Leibniz."),
    (2, "John F. Kennedy", ["John F. Kennedy", "JFK", "Kennedy"], "John F. Kennedy", "The 35th US president faced the Cuban missile crisis and was assassinated in Dallas in November 1963."),
    (2, "Freddie Mercury", ["Freddie Mercury", "Mercury", "Farrokh Bulsara"], "Freddie Mercury", "Queen's singer, born Farrokh Bulsara in Zanzibar, had a four-octave voice and wrote Bohemian Rhapsody."),
    (2, "David Bowie", ["David Bowie", "Bowie", "David Jones"], "David Bowie", "Born David Jones, he invented Ziggy Stardust and spent five decades changing costume, voice, and style."),
    (2, "Usain Bolt", ["Usain Bolt", "Bolt"], "Usain Bolt", "The Jamaican sprinter won Olympic 100 m and 200 m gold three times and still holds both world records."),
    (2, "Margaret Thatcher", ["Margaret Thatcher", "Thatcher"], "Margaret Thatcher", "Britain's first woman prime minister, the Iron Lady led the Conservatives from 1979 to 1990."),
    (2, "Angela Merkel", ["Angela Merkel", "Merkel"], "Angela Merkel", "The physicist-turned-chancellor led Germany for sixteen years and was the central figure of European politics in that time."),
    (2, "Charles de Gaulle", ["Charles de Gaulle", "de Gaulle", "General de Gaulle", "Général de Gaulle"], "Charles de Gaulle", "He led Free France from London and later founded the Fifth Republic, serving as its first president."),
    (2, "Cleopatra", ["Cleopatra", "Cleopatra VII"], "Cleopatra", "The last active ruler of the Ptolemaic kingdom allied with Caesar and Antony before Egypt fell to Rome."),
    (2, "Julius Caesar", ["Julius Caesar", "Caesar"], "Julius Caesar", "The Roman general crossed the Rubicon, ended the Republic in all but name, and was stabbed on the Ides of March."),
    (2, "Galileo Galilei", ["Galileo Galilei", "Galileo"], "Galileo Galilei", "He turned a telescope on Jupiter's moons and was tried by the Inquisition for saying the Earth moves around the Sun."),
    (3, "Anne Frank", ["Anne Frank", "Frank"], "Anne Frank", "Her diary, written in a hidden Amsterdam annex, is the most widely read document of a child's life under Nazi occupation."),
    (3, "Amelia Earhart", ["Amelia Earhart", "Earhart"], "Amelia Earhart", "She was the first woman to fly the Atlantic solo and vanished over the Pacific in 1937 while attempting a circumnavigation."),
    (3, "Jane Austen", ["Jane Austen", "Austen"], "Jane Austen", "The Hampshire novelist of Pride and Prejudice wrote six novels that still define the comedy of manners."),
    (3, "Oscar Wilde", ["Oscar Wilde", "Wilde"], "Oscar Wilde", "The Irish wit of The Importance of Being Earnest was imprisoned for gross indecency and died in Paris in 1900."),
    (3, "Alexander the Great", ["Alexander the Great", "Alexander"], "Alexander the Great", "The Macedonian king carried Greek armies to Egypt and India and died at thirty-two with no heir ready."),
    (3, "Joan of Arc", ["Joan of Arc", "Jeanne d'Arc"], "Joan of Arc", "The peasant teenager who heard voices led a French army at Orléans and was burned at Rouen in 1431."),
    (3, "Florence Nightingale", ["Florence Nightingale", "Nightingale"], "Florence Nightingale", "The Lady with the Lamp reformed British military nursing in the Crimea and made statistics part of hospital reform."),
    (3, "Marie Antoinette", ["Marie Antoinette"], "Marie Antoinette", "The Austrian-born queen of France was guillotined in 1793; the line about cake was never reliably hers."),
    (3, "Nefertiti", ["Nefertiti"], "Nefertiti", "The painted limestone bust in Berlin is the face everyone means by Nefertiti, Great Royal Wife of Akhenaten."),
    (3, "Otto von Bismarck", ["Otto von Bismarck", "Bismarck"], "Otto von Bismarck", "The Iron Chancellor unified Germany under Prussia and ran European diplomacy until Wilhelm II dismissed him."),
    (3, "Horatio Nelson", ["Horatio Nelson", "Nelson"], "Horatio Nelson, 1st Viscount Nelson", "The one-armed admiral died on the deck of Victory at Trafalgar in 1805, having already lost an eye years earlier."),
    (3, "Vladimir Lenin", ["Vladimir Lenin", "Lenin"], "Vladimir Lenin", "He led the Bolsheviks in 1917 and founded the Soviet state; his embalmed body is still on Red Square."),
    (4, "Harriet Tubman", ["Harriet Tubman", "Tubman"], "Harriet Tubman", "Born into slavery, she escaped and then returned south again and again as a conductor on the Underground Railroad."),
    (4, "Sitting Bull", ["Sitting Bull", "Tatanka Iyotake"], "Sitting Bull", "The Hunkpapa Lakota leader defeated Custer at the Little Bighorn and later toured with Buffalo Bill's show."),
    (4, "Catherine the Great", ["Catherine the Great", "Catherine II"], "Catherine the Great", "The German princess who became empress of Russia expanded the empire and corresponded with Voltaire and Diderot."),
    (4, "Simón Bolívar", ["Simón Bolívar", "Simon Bolivar", "Bolívar", "Bolivar"], "Simón Bolívar", "The Liberator led independence wars across northern South America and gave his name to Bolivia."),
    (4, "Genghis Khan", ["Genghis Khan", "Chinggis Khan", "Temüjin"], "Genghis Khan", "Born Temüjin, he united the Mongol tribes and built an empire that reached from China to the edge of Europe."),
    (4, "Confucius", ["Confucius", "Kong Fuzi", "Kongzi"], "Confucius", "The Chinese teacher of the Analects argued that good government starts with ritual, family, and the moral example of rulers."),
    (4, "Marco Polo", ["Marco Polo", "Polo"], "Marco Polo", "The Venetian merchant dictated a book of his years at Kublai Khan's court that Europe read as marvel and guidebook."),
    (4, "Emmeline Pankhurst", ["Emmeline Pankhurst", "Pankhurst"], "Emmeline Pankhurst", "She led the suffragettes of the WSPU, arguing that deeds, not words, would win women the vote."),
    (4, "Virginia Woolf", ["Virginia Woolf", "Woolf"], "Virginia Woolf", "The Bloomsbury novelist of Mrs Dalloway and To the Lighthouse also argued, in A Room of One's Own, for money and privacy."),
    (4, "George Orwell", ["George Orwell", "Orwell", "Eric Blair"], "George Orwell", "Eric Blair took the name Orwell and wrote Animal Farm and Nineteen Eighty-Four as warnings about political language and power."),
    (4, "Mark Twain", ["Mark Twain", "Twain", "Samuel Clemens"], "Mark Twain", "Samuel Clemens, the river pilot turned humorist, wrote Adventures of Huckleberry Finn and took his pen name from a leadsman's call."),
    (4, "Grigori Rasputin", ["Grigori Rasputin", "Rasputin"], "Grigori Rasputin", "The Siberian mystic gained influence at the court of Nicholas II and proved remarkably hard to kill in 1916."),
    (5, "Hatshepsut", ["Hatshepsut"], "Hatshepsut", "She ruled Egypt as pharaoh, not only as regent, and built the terraced temple at Deir el-Bahri before later kings tried to erase her."),
    (5, "Mansa Musa", ["Mansa Musa", "Musa I"], "Mansa Musa", "The emperor of Mali's 1324 pilgrimage to Mecca, with so much gold that Cairo's prices shook, put his kingdom on European maps."),
    (5, "Ibn Battuta", ["Ibn Battuta", "Battuta"], "Ibn Battuta", "The Moroccan traveller spent nearly thirty years on the road, from West Africa to China, and dictated a rihla of the journey."),
    (5, "Rumi", ["Rumi", "Jalal al-Din Rumi", "Jalāl ad-Dīn Rūmī"], "Rumi", "The thirteenth-century Persian poet of the Masnavi is the best-selling poet in modern America, usually in very free translation."),
    (5, "Al-Khwarizmi", ["Al-Khwarizmi", "Khwarizmi", "al-Khwarizmi"], "Muhammad ibn Musa al-Khwarizmi", "The Persian mathematician working in Baghdad gave his name to algebra and to the word algorithm."),
    (5, "Euclid", ["Euclid"], "Euclid", "The Alexandrian geometer's Elements was the textbook of geometry for two thousand years, from axioms to the Pythagorean theorem."),
    (5, "Archimedes", ["Archimedes"], "Archimedes", "The Syracusan mathematician shouted eureka over displacement and was killed when the Romans took the city, still drawing in the sand."),
    (5, "Pythagoras", ["Pythagoras"], "Pythagoras", "The Samian philosopher's name sits on the right-triangle theorem, though the Babylonians knew the relation long before his school."),
    (5, "Homer", ["Homer"], "Homer", "The name attached to the Iliad and the Odyssey may be one poet or a tradition; antiquity pictured him as a blind singer."),
    (5, "Mary Wollstonecraft", ["Mary Wollstonecraft", "Wollstonecraft"], "Mary Wollstonecraft", "Her 1792 Vindication of the Rights of Woman argued that girls should be educated as rational beings, not ornaments."),
    (5, "Sappho", ["Sappho"], "Sappho", "The poet of Lesbos was called the tenth Muse in antiquity; almost all of her work survives only in fragments."),
    (5, "Christine de Pizan", ["Christine de Pizan", "Christine de Pisan"], "Christine de Pizan", "A professional writer at the French court, she answered the Romance of the Rose with The Book of the City of Ladies."),
    (1, "George Washington", ["George Washington", "Washington"], "George Washington", "The Virginia planter commanded the Continental Army and became the first president of the United States."),
    (1, "Steve Jobs", ["Steve Jobs", "Jobs"], "Steve Jobs", "He co-founded Apple, was pushed out, came back, and turned the iPhone into the object that ate the music player and the camera."),
    (1, "Michael Jordan", ["Michael Jordan", "Jordan", "MJ"], "Michael Jordan", "The Chicago Bulls shooting guard won six NBA titles and made the silhouette of a dunk into a shoe logo."),
    (1, "Lionel Messi", ["Lionel Messi", "Messi", "Leo Messi"], "Lionel Messi", "The Rosario forward spent most of his career at Barcelona, won the World Cup with Argentina in 2022, and is the all-time Ballon d'Or leader."),
    (1, "Bob Marley", ["Bob Marley", "Marley"], "Bob Marley", "The Jamaican reggae singer of One Love and Redemption Song made Rastafari and Kingston audible everywhere."),
    (1, "Madonna", ["Madonna"], "Madonna", "The Michigan-born pop star of Like a Virgin and Like a Prayer spent the 1980s turning music videos into provocations."),
    (1, "Paul McCartney", ["Paul McCartney", "McCartney"], "Paul McCartney", "The Beatle who wrote Yesterday and Hey Jude, he was the left-handed bassist with the boyish face next to Lennon."),
    (1, "Cristiano Ronaldo", ["Cristiano Ronaldo", "Ronaldo", "CR7"], "Cristiano Ronaldo", "The Portuguese forward went from Sporting to Manchester United, Real Madrid, and the rest, and is football's other global face beside Messi."),
    (1, "Serena Williams", ["Serena Williams", "Serena"], "Serena Williams", "She won 23 Grand Slam singles titles and, with her sister Venus, remade what a tennis champion looked like."),
    (2, "Mao Zedong", ["Mao Zedong", "Mao", "Chairman Mao", "Mao Tse-tung"], "Mao Zedong", "The Chinese Communist Party chairman proclaimed the People's Republic in 1949; his portrait still hangs on Tiananmen."),
    (2, "Joseph Stalin", ["Joseph Stalin", "Stalin", "Iosif Stalin"], "Joseph Stalin", "The Soviet dictator industrialised the USSR, won the war against Hitler, and ran a terror whose death toll is still argued over."),
    (2, "Diego Maradona", ["Diego Maradona", "Maradona"], "Diego Maradona", "The Argentine playmaker scored the Hand of God and the Goal of the Century in the same 1986 World Cup quarter-final."),
    (2, "Bruce Lee", ["Bruce Lee", "Lee"], "Bruce Lee", "The San Francisco-born martial artist of Enter the Dragon made nunchaku and one-inch punches a global language of film."),
    (2, "Mother Teresa", ["Mother Teresa", "Saint Teresa of Calcutta", "Teresa of Calcutta"], "Mother Teresa", "The Albanian-born nun who founded the Missionaries of Charity in Calcutta was canonised in 2016."),
    (2, "Dalai Lama", ["Dalai Lama", "Tenzin Gyatso", "14th Dalai Lama"], "14th Dalai Lama", "Tenzin Gyatso, the 14th Dalai Lama, fled Tibet in 1959 and became the world's best-known Buddhist exile."),
    (2, "Tiger Woods", ["Tiger Woods", "Woods"], "Tiger Woods", "He won the Masters by twelve shots as a 21-year-old and spent a decade as the face of golf, red shirt on Sunday."),
    (2, "David Beckham", ["David Beckham", "Beckham"], "David Beckham", "Manchester United's right-footed free-kicks, the England captaincy, and a move to LA made him a fashion brand as much as a footballer."),
    (3, "Jesse Owens", ["Jesse Owens", "Owens"], "Jesse Owens", "At the 1936 Berlin Olympics the American sprinter won four golds and undercut Nazi ideas of Aryan supremacy on their own track."),
    (3, "Ayrton Senna", ["Ayrton Senna", "Senna"], "Ayrton Senna", "The Brazilian Formula One driver won three world titles and died at Imola in 1994; wet-weather qualifying was his theatre."),
    (3, "Roger Federer", ["Roger Federer", "Federer"], "Roger Federer", "The Swiss tennis player of the one-handed backhand won 20 Grand Slam singles titles and made elegance look like a tactic."),
    (3, "Mike Tyson", ["Mike Tyson", "Tyson", "Iron Mike"], "Mike Tyson", "The youngest heavyweight champion, he bit Holyfield's ear and later became as famous for the face tattoo as for the punch."),
    (4, "Nadia Comăneci", ["Nadia Comăneci", "Nadia Comaneci", "Comăneci"], "Nadia Comăneci", "At the 1976 Montreal Olympics the Romanian gymnast scored the first perfect 10, and the scoreboard had to show 1.00."),
    (4, "Jonah Lomu", ["Jonah Lomu", "Lomu"], "Jonah Lomu", "The All Black wing who ran through Mike Catt in 1995 made rugby a global television sport; he was 1.96 metres and unstoppable."),
]

LANDMARKS: list[tuple[int, str, list[str], str, str]] = [
    (1, "Leaning Tower of Pisa", ["Leaning Tower of Pisa", "Tower of Pisa", "Leaning Tower"], "Leaning Tower of Pisa", "The bell tower of Pisa cathedral began to lean during construction in the twelfth century because the ground would not hold it."),
    (1, "Notre-Dame", ["Notre-Dame", "Notre Dame", "Notre-Dame de Paris"], "Notre-Dame de Paris", "The Gothic cathedral on the Île de la Cité lost its spire in the 2019 fire and has since been rebuilt."),
    (1, "Arc de Triomphe", ["Arc de Triomphe", "Arc de Triomphe de l'Étoile"], "Arc de Triomphe", "Napoleon ordered the arch at the top of the Champs-Élysées; the unknown soldier lies beneath it."),
    (1, "Buckingham Palace", ["Buckingham Palace"], "Buckingham Palace", "The London palace has been the monarch's official residence since Victoria, and the flag tells you whether they are home."),
    (1, "White House", ["White House", "The White House"], "White House", "The president's house in Washington was burned by British troops in 1814 and painted white in the rebuilding."),
    (1, "Empire State Building", ["Empire State Building"], "Empire State Building", "The Art Deco tower on Fifth Avenue was the world's tallest building when it opened in 1931, in the depth of the Depression."),
    (1, "Mount Everest", ["Mount Everest", "Everest", "Sagarmatha", "Chomolungma"], "Mount Everest", "The highest point on Earth stands on the Nepal-China border; Hillary and Tenzing reached the summit in 1953."),
    (1, "Niagara Falls", ["Niagara Falls", "Niagara"], "Niagara Falls", "The falls on the US-Canada border are three cascades; most of the water goes over the Canadian Horseshoe."),
    (1, "Grand Canyon", ["Grand Canyon", "The Grand Canyon"], "Grand Canyon", "The Colorado River cut this gorge in Arizona over millions of years, exposing nearly two billion years of rock."),
    (1, "Great Sphinx", ["Great Sphinx", "The Sphinx", "Sphinx", "Great Sphinx of Giza"], "Great Sphinx of Giza", "The limestone lion with a human head guards the Giza plateau and is usually linked to the pharaoh Khafre."),
    (1, "Tower Bridge", ["Tower Bridge"], "Tower Bridge", "The Victorian bascule bridge next to the Tower of London opens for tall ships and is often mistaken for London Bridge."),
    (1, "Brandenburg Gate", ["Brandenburg Gate"], "Brandenburg Gate", "The neoclassical gate in Berlin stood in the no-man's-land of the Wall and became the symbol of the city reunited."),
    (2, "Louvre", ["Louvre", "The Louvre", "Louvre Museum"], "Louvre", "The former royal palace in Paris is the world's most visited museum, with the glass pyramid in the courtyard."),
    (2, "Palace of Versailles", ["Palace of Versailles", "Versailles"], "Palace of Versailles", "Louis XIV turned a hunting lodge into the palace that set the pattern for absolute monarchy, gardens and all."),
    (2, "Moscow Kremlin", ["Moscow Kremlin", "Kremlin", "The Kremlin"], "Moscow Kremlin", "The fortified complex on the Moskva is both a medieval citadel and the seat of the Russian government."),
    (2, "Forbidden City", ["Forbidden City", "The Forbidden City"], "Forbidden City", "The Ming and Qing imperial palace in Beijing is a walled city of halls; ordinary people were kept out."),
    (2, "Hollywood Sign", ["Hollywood Sign", "Hollywood"], "Hollywood Sign", "The white letters in the Hollywood Hills began in 1923 as a real-estate advertisement that read Hollywoodland."),
    (2, "Burj Khalifa", ["Burj Khalifa"], "Burj Khalifa", "The Dubai tower has been the world's tallest building since 2010, and it opens onto the desert sky rather than a skyline of rivals."),
    (2, "CN Tower", ["CN Tower"], "CN Tower", "Toronto's concrete communications tower was the world's tallest free-standing structure for more than thirty years."),
    (2, "Kilimanjaro", ["Kilimanjaro", "Mount Kilimanjaro"], "Mount Kilimanjaro", "Africa's highest mountain is a dormant volcano in Tanzania, with glaciers on the summit above the savannah."),
    (2, "Matterhorn", ["Matterhorn", "Mont Cervin"], "Matterhorn", "The pyramid peak on the Swiss-Italian border became the archetype of an Alpine summit after it was climbed in 1865."),
    (2, "Table Mountain", ["Table Mountain"], "Table Mountain", "The flat-topped sandstone mountain above Cape Town is often covered by a 'tablecloth' of cloud spilling over the edge."),
    (2, "Victoria Falls", ["Victoria Falls", "Mosi-oa-Tunya"], "Victoria Falls", "The Zambezi drops into a narrow gorge on the Zambia-Zimbabwe border; the local name means 'the smoke that thunders'."),
    (2, "St. Peter's Basilica", ["St. Peter's Basilica", "Saint Peter's Basilica", "St Peter's"], "St. Peter's Basilica", "The Renaissance church in the Vatican, with Michelangelo's dome, stands over the traditional tomb of Saint Peter."),
    (3, "Blue Mosque", ["Blue Mosque", "Sultan Ahmed Mosque"], "Sultan Ahmed Mosque", "Sultan Ahmed's mosque in Istanbul is famous for the blue Iznik tiles inside and for facing Hagia Sophia across the square."),
    (3, "Mont-Saint-Michel", ["Mont-Saint-Michel", "Mont Saint-Michel"], "Mont-Saint-Michel", "The abbey on a tidal island off Normandy is cut off at high tide and has been a pilgrimage site since the Middle Ages."),
    (3, "Château de Chambord", ["Château de Chambord", "Chambord", "Chateau de Chambord"], "Château de Chambord", "Francis I's hunting palace on the Loire is a French Renaissance fantasy of towers, possibly with Leonardo's hand in the staircase."),
    (3, "Mount Rushmore", ["Mount Rushmore", "Rushmore"], "Mount Rushmore", "Gutzon Borglum carved Washington, Jefferson, Theodore Roosevelt, and Lincoln into a granite cliff in South Dakota."),
    (3, "Iguazu Falls", ["Iguazu Falls", "Iguaçu Falls", "Iguazu", "Iguaçu"], "Iguazu Falls", "Hundreds of cascades drop on the Argentina-Brazil border where the Iguazu river meets a basalt edge."),
    (3, "Tower of London", ["Tower of London", "The Tower"], "Tower of London", "William the Conqueror's fortress on the Thames has been a palace, a prison, and the home of the Crown Jewels."),
    (3, "Edinburgh Castle", ["Edinburgh Castle"], "Edinburgh Castle", "The fortress on the plug of volcanic rock has dominated the Scottish capital since the Middle Ages and still fires the one o'clock gun."),
    (3, "Charles Bridge", ["Charles Bridge", "Karlův most"], "Charles Bridge", "The stone bridge Charles IV ordered across the Vltava is lined with statues and has been the pedestrian spine of Prague for centuries."),
    (3, "Berlin Wall", ["Berlin Wall", "The Wall"], "Berlin Wall", "The concrete barrier divided the city from 1961 until 1989; stretches of painted concrete are all that stand of it now."),
    (3, "Pompeii", ["Pompeii"], "Pompeii", "The Roman city was buried by Vesuvius in 79 CE and excavated as a street plan of everyday life, down to the bakeries."),
    (3, "Terracotta Army", ["Terracotta Army", "Terracotta Warriors"], "Terracotta Army", "Thousands of life-size clay soldiers were buried with China's first emperor, Qin Shi Huang, and found by well-diggers in 1974."),
    (3, "Ephesus", ["Ephesus"], "Ephesus", "The ancient Greek and Roman city on the Turkish coast still has the Library of Celsus and the theatre where Paul is said to have preached."),
    (4, "Himeji Castle", ["Himeji Castle", "Himeji"], "Himeji Castle", "Japan's white Heron Castle is the finest surviving example of feudal castle architecture, never burned or bombed flat."),
    (4, "Schönbrunn Palace", ["Schönbrunn Palace", "Schönbrunn", "Schonbrunn"], "Schönbrunn Palace", "The Habsburg summer palace in Vienna, yellow and vast, was Maria Theresa's court and the childhood home of Marie Antoinette."),
    (4, "Winter Palace", ["Winter Palace"], "Winter Palace", "The green-and-white Baroque palace on the Neva was the Romanov residence and is now part of the Hermitage Museum."),
    (4, "Alcatraz", ["Alcatraz", "Alcatraz Island"], "Alcatraz Island", "The island in San Francisco Bay was a military fort and then a federal prison so close to the city that escape meant the cold current."),
    (4, "Cliffs of Moher", ["Cliffs of Moher"], "Cliffs of Moher", "The sheer shale and sandstone cliffs on the Atlantic edge of County Clare rise more than two hundred metres."),
    (4, "Giant's Causeway", ["Giant's Causeway", "Giants Causeway"], "Giant's Causeway", "About forty thousand basalt columns step into the sea in County Antrim, a cooling lava flow that myth credits to a giant."),
    (4, "Dubrovnik", ["Dubrovnik"], "Dubrovnik", "The walled city on the Adriatic, once the republic of Ragusa, is a limestone circuit of walls above the sea."),
    (4, "Stari Most", ["Stari Most", "Mostar Bridge"], "Stari Most", "The Ottoman stone arch in Mostar was destroyed in the Bosnian war and rebuilt, stone by stone, in 2004."),
    (4, "Teotihuacan", ["Teotihuacan", "Teotihuacán"], "Teotihuacan", "The Avenue of the Dead and the Pyramids of the Sun and Moon belong to a city that was already a ruin when the Aztecs found it."),
    (4, "Tikal", ["Tikal"], "Tikal", "The Maya city's temples rise out of the Guatemalan rainforest, once a rival of Calakmul for control of the lowlands."),
    (4, "Bagan", ["Bagan", "Pagan"], "Bagan", "Thousands of Buddhist temples cover the plain in Myanmar, mostly built in a burst of construction between the eleventh and thirteenth centuries."),
    (4, "Prambanan", ["Prambanan"], "Prambanan", "The Hindu temple compound on Java is a forest of shrines to Brahma, Vishnu, and Shiva, raised in the ninth century."),
    (5, "Persepolis", ["Persepolis"], "Persepolis", "The ceremonial capital of the Achaemenid empire, near Shiraz, was burned by Alexander and still shows the stairways of tribute-bearers."),
    (5, "Abu Simbel", ["Abu Simbel"], "Abu Simbel", "Ramesses II's rock-cut temples were moved in the 1960s, block by block, to save them from the rising waters of Lake Nasser."),
    (5, "Karnak", ["Karnak", "Karnak Temple"], "Karnak", "The temple complex at Luxor grew for two thousand years; the great hypostyle hall is a forest of columns."),
    (5, "Ajanta Caves", ["Ajanta Caves", "Ajanta"], "Ajanta Caves", "Buddhist monks cut these caves into a horseshoe gorge in Maharashtra, and the murals inside are among India's oldest paintings."),
    (5, "Shore Temple", ["Shore Temple", "Mahabalipuram"], "Shore Temple", "The eighth-century granite temple at Mahabalipuram stands on the Bay of Bengal, one of the last Pallava monuments."),
    (5, "Wat Arun", ["Wat Arun"], "Wat Arun", "The Temple of Dawn on the Thonburi bank of the Chao Phraya is a Khmer-style prang covered in broken Chinese porcelain."),
    (5, "Shwedagon Pagoda", ["Shwedagon Pagoda", "Shwedagon"], "Shwedagon Pagoda", "The gilded stupa in Yangon is Myanmar's most sacred Buddhist site, said to hold relics of four Buddhas."),
    (5, "Fushimi Inari", ["Fushimi Inari", "Fushimi Inari-taisha"], "Fushimi Inari-taisha", "Thousands of vermilion torii gates tunnel up the mountain behind the shrine in southern Kyoto."),
    (5, "Itsukushima Shrine", ["Itsukushima Shrine", "Itsukushima", "Miyajima"], "Itsukushima Shrine", "The vermilion torii of Miyajima appears to float at high tide, marking a shrine that commoners were once forbidden to approach by land."),
    (5, "Leptis Magna", ["Leptis Magna", "Leptis"], "Leptis Magna", "The Roman city on the Libyan coast, birthplace of Septimius Severus, is one of the best-preserved urban plans of the empire."),
    (5, "Palmyra", ["Palmyra", "Tadmur"], "Palmyra", "The caravan city in the Syrian desert, queen Zenobia's capital, is a colonnade of Roman and local gods in the oasis."),
    (5, "Timgad", ["Timgad"], "Timgad", "Trajan's colony in Algeria was laid out as a perfect Roman grid and then abandoned to the sand, theatre and all."),
    (1, "Grand Canal", ["Grand Canal", "Grand Canal of Venice", "Canal Grande"], "Grand Canal (Venice)", "Venice's main waterway is an S of palaces from the railway station to San Marco; the vaporetti are the buses."),
    (1, "Trevi Fountain", ["Trevi Fountain", "Fontana di Trevi"], "Trevi Fountain", "Rome's Baroque fountain, with Oceanus in the middle, is where visitors throw a coin to guarantee a return."),
    (2, "Sydney Harbour Bridge", ["Sydney Harbour Bridge", "Harbour Bridge", "the Coathanger"], "Sydney Harbour Bridge", "The steel arch over Port Jackson opened in 1932 and is the other half of the postcard that already has the Opera House."),
    (2, "Lincoln Memorial", ["Lincoln Memorial"], "Lincoln Memorial", "The seated marble Lincoln in a Doric temple on the National Mall is where King gave the I Have a Dream speech."),
    (2, "Pantheon", ["Pantheon", "the Pantheon", "Pantheon of Rome"], "Pantheon, Rome", "Hadrian's Roman temple to all the gods still has the largest unreinforced concrete dome, with an oculus open to the rain."),
    (3, "Florence Cathedral", ["Florence Cathedral", "Duomo of Florence", "Santa Maria del Fiore", "Brunelleschi's Dome"], "Florence Cathedral", "Brunelleschi’s brick dome still dominates Florence; it was the largest in the world when it was closed in the 1430s."),
    (3, "Golden Temple", ["Golden Temple", "Harmandir Sahib", "Darbar Sahib"], "Golden Temple", "The Sikh gurdwara in Amritsar sits in a sacred pool, gold leaf above white marble, and feeds thousands in its langar every day."),
    (4, "Varanasi", ["Varanasi", "Benares", "Kashi"], "Varanasi", "The ghats on the Ganges at Varanasi are Hinduism's great cremation and pilgrimage shore, a city older than the word India."),
    (5, "Hampi", ["Hampi"], "Hampi", "The ruined capital of Vijayanagara is a boulder landscape of temples and bazaars on the Tungabhadra in Karnataka."),
    (5, "Pont du Gard", ["Pont du Gard"], "Pont du Gard", "The three-tier Roman aqueduct over the Gardon in Provence is the best-preserved stretch of the Nîmes water supply."),
]

ART: list[tuple[int, str, list[str], str, str]] = [
    (1, "The Last Supper", ["The Last Supper"], "The Last Supper (Leonardo)", "Leonardo painted the mural in the refectory of Santa Maria delle Grazie in Milan; it began to flake almost at once."),
    (1, "Sunflowers", ["Sunflowers", "Sunflower"], "Sunflowers (Van Gogh series)", "Van Gogh painted the sunflower still lifes in Arles to decorate the room he hoped Gauguin would take."),
    (1, "Café Terrace at Night", ["Café Terrace at Night", "Cafe Terrace at Night"], "Café Terrace at Night", "Van Gogh painted the yellow café in the Place du Forum in Arles in 1888, one of his first night scenes."),
    (1, "Napoleon Crossing the Alps", ["Napoleon Crossing the Alps"], "Napoleon Crossing the Alps", "David's portrait shows Bonaparte calm on a rearing horse; the real crossing was made on a mule in bad weather."),
    (1, "Wanderer above the Sea of Fog", ["Wanderer above the Sea of Fog", "Wanderer above the Mist"], "Wanderer above the Sea of Fog", "Friedrich's man in a dark coat, back to us, looks out over a German peak and became the postcard of Romanticism."),
    (1, "Bal du moulin de la Galette", ["Bal du moulin de la Galette", "Dance at Le Moulin de la Galette", "Moulin de la Galette"], "Bal du moulin de la Galette", "Renoir painted the Sunday dance in Montmartre in 1876, all dappled light and straw hats."),
    (1, "Primavera", ["Primavera"], "Primavera (Botticelli)", "Botticelli's allegory of spring, painted for the Medici, lines Venus, the Graces, and Flora across an orange grove."),
    (1, "Irises", ["Irises"], "Irises (painting)", "Van Gogh painted the irises in the garden of the asylum at Saint-Rémy in 1889, the year of The Starry Night."),
    (1, "Almond Blossom", ["Almond Blossom", "Almond Blossoms"], "Almond Blossoms", "Van Gogh painted the flowering branches in 1890 for the birth of his nephew, who was named after him."),
    (1, "The Night Café", ["The Night Café", "The Night Cafe"], "The Night Café", "Van Gogh wrote that he had tried to show a place where one could ruin oneself, with clashing reds and greens in an Arles café."),
    (1, "Venus of Urbino", ["Venus of Urbino"], "Venus of Urbino", "Titian's nude looks straight out of a Venetian bedroom; Manet's Olympia would answer her three centuries later."),
    (1, "The Bedroom", ["The Bedroom", "Bedroom in Arles"], "Bedroom in Arles", "Van Gogh painted his simple bedroom in the Yellow House three times, the chairs and bed pulled into uneasy perspective."),
    (2, "The Swing", ["The Swing"], "The Swing (Fragonard)", "Fragonard's rococo garden scene, a slipper flying, was painted for a series about the progress of love."),
    (2, "The Milkmaid", ["The Milkmaid"], "The Milkmaid (Vermeer)", "Vermeer's servant pours milk in a quiet Delft kitchen, a small panel that is now one of the Rijksmuseum's treasures."),
    (2, "The Gleaners", ["The Gleaners"], "The Gleaners", "Millet's three women picking leftover grain made rural labour a subject for the Salon, and later for socialist posters."),
    (2, "The Third of May 1808", ["The Third of May 1808", "The Third of May"], "The Third of May 1808", "Goya painted the execution of Spanish rebels by Napoleon's troops, the white shirt of the victim lit like a lamp."),
    (2, "Saturn Devouring His Son", ["Saturn Devouring His Son"], "Saturn Devouring His Son", "Goya painted the black mural directly on the wall of his house, the Quinta del Sordo, near the end of his life."),
    (2, "Haystacks", ["Haystacks", "Wheatstacks"], "Haystacks (Monet series)", "Monet painted the grain stacks at Giverny in every light, a series that taught collectors to buy paintings as a set."),
    (2, "Woman with a Parasol", ["Woman with a Parasol"], "Woman with a Parasol – Madame Monet and Her Son", "Monet painted Camille and their son on a windy hillside, the sketch left loose on purpose."),
    (2, "The Card Players", ["The Card Players"], "The Card Players", "Cézanne painted Provençal peasants at cards in several versions, all weight and silence rather than anecdote."),
    (2, "Dance", ["Dance", "The Dance"], "Dance (Matisse)", "Matisse's ring of red figures was painted for a Russian collector and is now in the Hermitage, a manifesto of pure colour."),
    (2, "The Japanese Footbridge", ["The Japanese Footbridge", "Japanese Footbridge"], "The Japanese Footbridge", "Monet's green bridge over the water-lily pond at Giverny appears in a long series, later dissolving into colour."),
    (2, "Wheatfield with Crows", ["Wheatfield with Crows", "Wheat Field with Crows"], "Wheatfield with Crows", "Often called Van Gogh's last painting, the wheatfield under a dark sky was made in Auvers in July 1890."),
    (2, "Starry Night Over the Rhône", ["Starry Night Over the Rhône", "Starry Night over the Rhone"], "Starry Night Over the Rhône", "Van Gogh painted the gaslights on the river at Arles in 1888, a year before the more famous swirling night at Saint-Rémy."),
    (3, "The Two Fridas", ["The Two Fridas"], "The Two Fridas", "Kahlo painted her two selves, hearts exposed and hands joined, in 1939 as her marriage to Diego Rivera was ending."),
    (3, "Marilyn Diptych", ["Marilyn Diptych"], "Marilyn Diptych", "Warhol silkscreened Monroe fifty times after her death, half in colour and half fading to black."),
    (3, "The Treachery of Images", ["The Treachery of Images", "Ceci n'est pas une pipe"], "The Treachery of Images", "Magritte's pipe with the caption 'this is not a pipe' is a painting of a pipe, not a pipe you can smoke."),
    (3, "Golconda", ["Golconda"], "Golconda (Magritte)", "Magritte's raining men in bowler hats and overcoats fill a suburban sky, a deadpan dream of conformity."),
    (3, "The Death of Socrates", ["The Death of Socrates"], "The Death of Socrates", "David painted the philosopher reaching for the hemlock, a neoclassical lesson in civic virtue on the eve of the Revolution."),
    (3, "The Oath of the Horatii", ["The Oath of the Horatii", "Oath of the Horatii"], "Oath of the Horatii", "David's three brothers swear on their swords while the women collapse, a manifesto of neoclassical history painting."),
    (3, "The Coronation of Napoleon", ["The Coronation of Napoleon"], "The Coronation of Napoleon", "David's huge canvas shows Napoleon crowning Josephine; the emperor had already crowned himself, and the pope only watches."),
    (3, "Grande Odalisque", ["Grande Odalisque"], "Grande Odalisque", "Ingres lengthened the back of his reclining nude by several vertebrae, and critics counted them."),
    (3, "The Lovers", ["The Lovers"], "The Lovers (Magritte)", "Magritte's couple kiss through cloth veils, a painting about desire and about not being able to see."),
    (3, "Automat", ["Automat"], "Automat (painting)", "Hopper's woman sits alone with a cup of coffee in an automat at night, the window giving nothing back but a reflection."),
    (3, "Early Sunday Morning", ["Early Sunday Morning"], "Early Sunday Morning", "Hopper's row of empty shops in a low morning light is a New York street with nobody on it yet."),
    (3, "The Potato Eaters", ["The Potato Eaters"], "The Potato Eaters", "Van Gogh's dark early masterpiece shows a peasant family at their meal, painted before Paris and the bright south."),
    (4, "The Hunters in the Snow", ["The Hunters in the Snow"], "The Hunters in the Snow", "Bruegel's winter landscape sends hunters and dogs down into a valley of skaters, part of a series of the seasons."),
    (4, "Netherlandish Proverbs", ["Netherlandish Proverbs"], "Netherlandish Proverbs", "Bruegel packed more than a hundred literal proverbs into one village scene, from 'banging your head against a brick wall' onward."),
    (4, "Portrait of Madame X", ["Portrait of Madame X", "Madame X"], "Portrait of Madame X", "Sargent's portrait of Virginie Gautreau, with one strap slipped, caused a scandal at the 1884 Salon and made his Paris career impossible."),
    (4, "Rain, Steam and Speed", ["Rain, Steam and Speed", "Rain, Steam and Speed – The Great Western Railway"], "Rain, Steam and Speed – The Great Western Railway", "Turner's train crosses the Maidenhead bridge in a smear of weather, the industrial future arriving through the rain."),
    (4, "The Slave Ship", ["The Slave Ship"], "The Slave Ship", "Turner's painting of slavers throwing the dead and dying overboard is a sunset and an indictment at once."),
    (4, "Salisbury Cathedral from the Meadows", ["Salisbury Cathedral from the Meadows"], "Salisbury Cathedral from the Meadows", "Constable set the spire under a rainbow and a storm, a late landscape that is also a statement of faith."),
    (4, "Le Déjeuner sur l'herbe", ["Le Déjeuner sur l'herbe", "The Luncheon on the Grass"], "Le Déjeuner sur l'herbe", "Manet's picnic, with a nude woman looking out at the viewer, was refused by the Salon and helped start the Salon des Refusés."),
    (4, "A Bar at the Folies-Bergère", ["A Bar at the Folies-Bergère", "Un bar aux Folies Bergère"], "A Bar at the Folies-Bergère", "Manet's last major painting sets a barmaid in front of a mirror that does not quite agree with the room."),
    (4, "Bathers at Asnières", ["Bathers at Asnières", "Bathers at Asnieres"], "Bathers at Asnières", "Seurat's working-class boys on the Seine, painted before La Grande Jatte, already uses his systematic dots of colour."),
    (4, "The Yellow Christ", ["The Yellow Christ"], "The Yellow Christ", "Gauguin painted the crucifixion in acid yellow among Breton women, a symbolist Christ rather than a biblical illustration."),
    (4, "The Cornfield", ["The Cornfield"], "The Cornfield", "Constable's boy drinking from a stream on the path to Dedham was a landscape he hoped would finally win him full Academy honours."),
    (4, "Ophelia", ["Ophelia"], "Ophelia (Millais)", "Millais painted Shakespeare's drowned Ophelia in a Surrey river, the flowers copied from life and the model kept warm by lamps under the bath."),
    (5, "The Burial of the Count of Orgaz", ["The Burial of the Count of Orgaz"], "The Burial of the Count of Orgaz", "El Greco's altarpiece in Toledo shows saints lowering the count into the grave while heaven opens above the mourners."),
    (5, "View of Toledo", ["View of Toledo"], "View of Toledo", "El Greco's only surviving landscape piles the city on a hill under a green-black sky, more vision than map."),
    (5, "The Surrender of Breda", ["The Surrender of Breda"], "The Surrender of Breda", "Velázquez shows the Dutch governor handing the key of Breda to a Spanish general who refuses to gloat."),
    (5, "Portinari Altarpiece", ["Portinari Altarpiece", "Portinari Triptych"], "Portinari Altarpiece", "Hugo van der Goes painted this huge nativity for an Italian banker; the shepherds and the still life of flowers arrived in Florence like a shock."),
    (5, "Wilton Diptych", ["Wilton Diptych"], "Wilton Diptych", "The small English or French panel shows Richard II kneeling before the Virgin, and it is now in the National Gallery."),
    (5, "Judith Slaying Holofernes", ["Judith Slaying Holofernes", "Judith Beheading Holofernes"], "Judith Slaying Holofernes (Artemisia Gentileschi)", "Artemisia Gentileschi's Judith saws through the general's neck with a maid's help, a painting often read against the artist's own trial."),
    (5, "The Calling of Saint Matthew", ["The Calling of Saint Matthew"], "The Calling of Saint Matthew", "Caravaggio's beam of light picks Matthew out of a group of tax collectors in a bare Roman room."),
    (5, "Supper at Emmaus", ["Supper at Emmaus"], "Supper at Emmaus (Caravaggio)", "Caravaggio's disciples recognise Christ as he blesses the bread, one chair about to tip into the viewer's space."),
    (5, "The Anatomy Lesson of Dr. Nicolaes Tulp", ["The Anatomy Lesson of Dr. Nicolaes Tulp", "The Anatomy Lesson"], "The Anatomy Lesson of Dr. Nicolaes Tulp", "Rembrandt's group portrait shows the Amsterdam surgeons' guild leaning in as Tulp lifts a tendon in the corpse's arm."),
    (5, "The Jewish Bride", ["The Jewish Bride"], "The Jewish Bride", "Rembrandt's couple, his hand on her breast and hers over his, is less a portrait of a known pair than a painting about touch."),
    (5, "Syndics of the Drapers' Guild", ["Syndics of the Drapers' Guild", "The Syndics"], "Syndics of the Drapers' Guild", "Rembrandt's sampling officials of the cloth guild look up as if the viewer has just walked in on their meeting."),
    (5, "Self-Portrait with Two Circles", ["Self-Portrait with Two Circles"], "Self-Portrait with Two Circles", "Rembrandt, late and unflattered, stands before two arcs on the wall, a geometry nobody has fully explained."),
    (1, "Washington Crossing the Delaware", ["Washington Crossing the Delaware"], "Washington Crossing the Delaware (1851 painting)", "Leutze painted Washington standing in the boat on Christmas night 1776; the flag is a later design and the river is the Rhine."),
    (1, "Self-Portrait with Bandaged Ear", ["Self-Portrait with Bandaged Ear", "Self Portrait with Bandaged Ear"], "Self-Portrait with Bandaged Ear", "Van Gogh painted himself after the ear incident, fur cap on, with a Japanese print on the wall of the Yellow House studio."),
    (1, "Vitruvian Man", ["Vitruvian Man", "The Vitruvian Man"], "Vitruvian Man", "Leonardo's ink study of a man in two superimposed poses, square and circle, is the most famous drawing of the Renaissance."),
    (2, "The Lady of Shalott", ["The Lady of Shalott", "Lady of Shalott"], "The Lady of Shalott (Waterhouse)", "Waterhouse's 1888 canvas sends Tennyson's cursed woman downstream in a boat, tapestry trailing, toward Camelot and her death."),
    (2, "The Angelus", ["The Angelus", "L'Angélus", "L'Angelus"], "The Angelus (painting)", "Millet's two peasants bow in a potato field as the evening bell sounds; Van Gogh later copied it in his own dark early years."),
    (2, "Flaming June", ["Flaming June"], "Flaming June", "Leighton's sleeping woman in a molten orange dress was unsold in his lifetime and is now the postcard of Victorian classicism."),
    (2, "The Blue Boy", ["The Blue Boy", "Blue Boy"], "The Blue Boy", "Gainsborough dressed a youth in Van Dyck satin as a retort to the claim that blue could not carry a painting."),
    (2, "The Laughing Cavalier", ["The Laughing Cavalier", "Laughing Cavalier"], "The Laughing Cavalier", "Hals's 1624 officer is not quite laughing; the upturned moustache and the title stuck in the nineteenth century."),
    (2, "Portrait of Adele Bloch-Bauer I", ["Portrait of Adele Bloch-Bauer I", "Woman in Gold", "The Woman in Gold", "Adele Bloch-Bauer I"], "Portrait of Adele Bloch-Bauer I", "Klimt's gold-leaf portrait of a Viennese sugar heiress was restituted after a long court fight and is now in New York."),
    (2, "Luncheon of the Boating Party", ["Luncheon of the Boating Party", "The Luncheon of the Boating Party", "Le Déjeuner des canotiers"], "Luncheon of the Boating Party", "Renoir packed friends, straw hats, and leftover wine onto a balcony at the Maison Fournaise on the Seine."),
    (2, "The Last Judgement", ["The Last Judgement", "The Last Judgment", "Last Judgement", "Last Judgment", "Sistine Last Judgement"], "The Last Judgment (Michelangelo)", "Michelangelo's altar wall of the Sistine Chapel, painted twenty-five years after the ceiling, wraps Christ in a swirl of saved and damned."),
    (3, "The Weeping Woman", ["The Weeping Woman", "Weeping Woman"], "The Weeping Woman", "Picasso's 1937 portrait of Dora Maar in tears is a close-up of the grief he had already spread across Guernica."),
    (3, "Lady with an Ermine", ["Lady with an Ermine", "The Lady with an Ermine", "Lady with the Ermine"], "Lady with an Ermine", "Leonardo's portrait of Cecilia Gallerani, mistress of Ludovico Sforza, turns both woman and ermine as if something has just entered the room."),
    (3, "Rokeby Venus", ["Rokeby Venus", "The Rokeby Venus", "Venus at her Mirror", "The Toilet of Venus"], "Rokeby Venus", "Velázquez's only surviving nude looks into a mirror held by Cupid; a suffragette slashed it in 1914."),
    (3, "Tiger in a Tropical Storm", ["Tiger in a Tropical Storm", "Surprised!", "Surprised"], "Tiger in a Tropical Storm", "Rousseau's tiger, tail low, hunts in a lightning-struck jungle he never visited; the National Gallery also calls it Surprised!"),
    (3, "Christ of Saint John of the Cross", ["Christ of Saint John of the Cross", "Christ of St John of the Cross"], "Christ of Saint John of the Cross", "Dalí painted the crucifixion from above, over a dark bay, from a drawing by the sixteenth-century mystic John of the Cross."),
    (3, "Whaam!", ["Whaam!", "Whaam"], "Whaam!", "Lichtenstein blew a comic-book fighter into two huge panels, Ben-Day dots and all, and hung the onomatopoeia across the sky."),
    (4, "Sistine Madonna", ["Sistine Madonna", "The Sistine Madonna", "Madonna di San Sisto"], "Sistine Madonna", "Raphael's Madonna floats on clouds; the two bored cherubs at the bottom became more famous than the rest of the altarpiece."),
    (4, "View of Delft", ["View of Delft"], "View of Delft", "Vermeer's hometown under a break in the clouds, the New Church tower catching the light, is the cityscape Proust's narrator fainted for."),
    (4, "Landscape with the Fall of Icarus", ["Landscape with the Fall of Icarus", "The Fall of Icarus", "Landscape with Fall of Icarus"], "Landscape with the Fall of Icarus", "Bruegel hides Icarus as a pair of legs in the sea while a ploughman keeps working; Auden wrote that about suffering they were never wrong."),
]


def _slug(text: str) -> str:
    raw = "".join(ch.lower() if ch.isalnum() else "-" for ch in text).strip("-")
    while "--" in raw:
        raw = raw.replace("--", "-")
    return raw


def _foils(canonical: str, pool: list[str]) -> list[str]:
    rest = [name for name in pool if name.casefold() != canonical.casefold()]
    rest.sort(key=lambda name: hashlib.sha1(f"{canonical}:{name}".encode()).hexdigest())
    picked: list[str] = []
    seen = {canonical.casefold()}
    for name in rest:
        if name.casefold() in seen:
            continue
        picked.append(name)
        seen.add(name.casefold())
        if len(picked) == 3:
            break
    if len(picked) != 3:
        raise SystemExit(f"not enough foils for {canonical}")
    return picked


def _cards(
    topic: str,
    prompt: str,
    kind: str,
    family_prefix: str,
    subtype: str,
    rows: list[tuple[int, str, list[str], str, str]],
    foil_pool: list[str],
) -> list[dict]:
    out: list[dict] = []
    for difficulty, canonical, aliases, wiki, note in rows:
        answers = []
        seen: set[str] = set()
        for answer in [canonical, *aliases]:
            key = answer.casefold()
            if key in seen:
                continue
            seen.add(key)
            answers.append(answer)
        choices = [answers[0], *_foils(answers[0], foil_pool)]
        out.append(
            {
                "difficulty": difficulty,
                "prompt": prompt,
                "answers": answers,
                "kind": kind,
                "note": note,
                "family": f"{family_prefix}:{_slug(answers[0])}",
                "subtype": subtype,
                "topic": topic,
                "choices": choices,
                "image": "",
                "imageAlt": f"Picture of {answers[0]}",
                "imageCredit": WIKI,
                "wiki": wiki,
            }
        )
    return out


def extra_people() -> list[dict]:
    pool = [row[1] for row in PEOPLE] + [
        "Albert Einstein",
        "Marilyn Monroe",
        "Nelson Mandela",
        "Winston Churchill",
        "Frida Kahlo",
        "Marie Curie",
        "Abraham Lincoln",
        "Pelé",
        "Muhammad Ali",
        "Usain Bolt",
    ]
    return _cards("People", "Who is this?", "name", "img:person", "image-person", PEOPLE, pool)


def extra_landmarks() -> list[dict]:
    pool = [row[1] for row in LANDMARKS] + [
        "Eiffel Tower",
        "Taj Mahal",
        "Colosseum",
        "Stonehenge",
        "Machu Picchu",
        "Sydney Opera House",
    ]
    return _cards(
        "Landmarks",
        "What is this landmark?",
        "place",
        "img:landmark",
        "image-landmark",
        LANDMARKS,
        pool,
    )


def extra_art() -> list[dict]:
    pool = [row[1] for row in ART] + [
        "Mona Lisa",
        "The Starry Night",
        "The Scream",
        "Guernica",
        "The Kiss",
        "Water Lilies",
        "Girl with a Pearl Earring",
        "The Night Watch",
        "American Gothic",
        "Nighthawks",
        "The Birth of Venus",
        "The Creation of Adam",
        "Las Meninas",
        "The Persistence of Memory",
    ]
    return _cards("Art pieces", "Which painting is this?", "text", "img:art", "image-art", ART, pool)


def _check() -> None:
    for name, rows in (("people", PEOPLE), ("landmarks", LANDMARKS), ("art", ART)):
        shipped = list(rows)
        if len(shipped) < 60:
            raise SystemExit(f"{name} extras are {len(shipped)}, expected at least 60")
        for level in range(1, 6):
            count = sum(1 for row in shipped if row[0] == level)
            if count < 12:
                raise SystemExit(f"{name} level {level} has {count}, expected at least 12")
        for row in shipped:
            if len(row[4]) < 40:
                raise SystemExit(f"thin note: {row[1]}")


_check()
