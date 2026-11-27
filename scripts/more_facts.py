"""History, language, food, myth, sport, science, and general knowledge."""


def line_bank(add, blob):
    for raw in blob.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = [part.strip() for part in line.split("|")]
        if len(parts) < 5:
            raise SystemExit(f"Bad fact line: {line}")
        prompt, answers, difficulty, category, kind = parts[:5]
        note = parts[5] if len(parts) > 5 else ""
        surname = parts[6] != "nosurname" if len(parts) > 6 else True
        parsed = [answer.strip() for answer in answers.split("/") if answer.strip()]
        add(prompt, parsed, int(difficulty), kind, category, note, "", surname)


def contribute(add):
    myths(add)
    languages(add)
    line_bank(add, FACTS)


def myths(add):
    greek = [
        ("Zeus", "the sky and thunder", "Jupiter", 1),
        ("Hera", "marriage", "Juno", 2),
        ("Poseidon", "the sea", "Neptune", 1),
        ("Hades", "the underworld", "Pluto", 2),
        ("Athena", "wisdom and war", "Minerva", 2),
        ("Ares", "war", "Mars", 2),
        ("Aphrodite", "love", "Venus", 1),
        ("Hephaestus", "the forge and fire", "Vulcan", 3),
        ("Hermes", "messengers and travellers", "Mercury", 2),
        ("Artemis", "the hunt", "Diana", 2),
        ("Apollo", "music, the sun, and prophecy", "Apollo", 1),
        ("Demeter", "the harvest", "Ceres", 3),
        ("Dionysus", "wine", "Bacchus", 2),
        ("Hestia", "the hearth", "Vesta", 4),
        ("Persephone", "spring, and queen of the underworld", "Proserpina", 3),
        ("Eros", "desire", "Cupid", 2),
    ]
    for name, domain, roman, diff in greek:
        family = f"myth:{name}"
        add(f"In Greek myth, what is {name} associated with?", [domain], diff, "text", "Mythology", "", family)
        if roman != name:
            add(
                f"What is the Roman name of the Greek god {name}?",
                [roman],
                diff,
                "name",
                "Mythology",
                "",
                family,
            )
            add(
                f"What is the Greek name of the Roman god {roman}?",
                [name],
                min(10, diff + 1),
                "name",
                "Mythology",
                "",
                family,
            )
    norse = [
        ("Odin", "wisdom, war, and the dead", 2),
        ("Thor", "thunder", 1),
        ("Loki", "mischief", 1),
        ("Freyja", "love and magic", 3),
        ("Frigg", "marriage and motherhood", 4),
        ("Baldr", "light and beauty", 4),
        ("Heimdall", "watching the rainbow bridge", 4),
        ("Tyr", "war and justice", 5),
        ("Hel", "the realm of the dead who did not die in battle", 4),
        ("Idun", "the apples of youth", 6),
    ]
    for name, domain, diff in norse:
        add(f"In Norse myth, what is {name} associated with?", [domain], diff, "text", "Mythology", "", f"norse:{name}")


def languages(add):
    numbers = {
        "French": ["un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit", "neuf", "dix"],
        "Spanish": ["uno", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve", "diez"],
        "German": ["eins", "zwei", "drei", "vier", "fünf", "sechs", "sieben", "acht", "neun", "zehn"],
        "Italian": ["uno", "due", "tre", "quattro", "cinque", "sei", "sette", "otto", "nove", "dieci"],
    }
    aliases = {
        ("Spanish", 1): ["uno", "una"],
        ("Italian", 1): ["uno", "una"],
        ("German", 1): ["eins", "ein"],
        ("French", 1): ["un", "une"],
        ("German", 5): ["fünf", "funf"],
    }
    for language, words in numbers.items():
        for index, word in enumerate(words, 1):
            answers = aliases.get((language, index), [word])
            diff = 2 if index <= 5 else 4
            add(
                f"What is the {language} word for the number {index}?",
                answers,
                diff,
                "text",
                "Language",
                "",
                f"num:{language}:{index}",
            )


FACTS = r"""
In which year was the Battle of Hastings?|1066|1|History|year|William of Normandy defeated Harold II.
In which year was Magna Carta sealed?|1215|2|History|year|At Runnymede, in the reign of King John.
In which year did the Black Death reach Sicily and then Europe?|1347|5|History|year|The pandemic then tore through Europe for several years.
In which year was the Battle of Agincourt?|1415|4|History|year|Henry V's army defeated the French.
In which year did Constantinople fall to the Ottomans?|1453|3|History|year|It is often taken as an end of the Middle Ages.
In which year did Columbus's first voyage reach the Caribbean?|1492|1|History|year|He sailed for the Catholic Monarchs of Spain.
In which year did Martin Luther publish his Ninety-five Theses?|1517|3|History|year|Traditionally pinned to the door at Wittenberg.
In which year did the Spanish Armada sail against England?|1588|2|History|year|Elizabeth I was queen.
In which year was the Gunpowder Plot?|1605|2|History|year|Remember, remember, the fifth of November.
In which year did the Mayflower reach New England?|1620|3|History|year|The settlers landed at Plymouth.
In which year did the English Civil War break out?|1642|4|History|year|Charles I against Parliament.
In which year was Charles I executed?|1649|3|History|year|Outside the Banqueting House in Whitehall.
In which year was the monarchy restored in England?|1660|4|History|year|Charles II returned.
In which year was the Great Fire of London?|1666|2|History|year|It followed the plague year of 1665.
In which year was the Glorious Revolution?|1688|4|History|year|William and Mary replaced James II.
In which year was the Boston Tea Party?|1773|3|History|year|
In which year was the American Declaration of Independence adopted?|1776|1|History|year|4 July.
In which year was the storming of the Bastille?|1789|1|History|year|14 July, the flashpoint of the French Revolution.
In which year did Haiti declare independence?|1804|5|History|year|The first Black republic of the modern era.
In which year was the Battle of Trafalgar?|1805|3|History|year|Nelson died in the victory.
In which year was the Battle of Waterloo?|1815|2|History|year|Wellington and Blücher defeated Napoleon.
In which year did Britain abolish slavery in most of the empire?|1833|4|History|year|The slave trade itself had been abolished in 1807.
In which year was the Irish potato famine's blight first devastating?|1845|4|History|year|An Gorta Mór lasted into the early 1850s.
In which year was The Communist Manifesto published?|1848|3|History|year|A year of revolutions across Europe.
In which year was On the Origin of Species published?|1859|3|History|year|
In which year did the American Civil War begin?|1861|2|History|year|
In which year was the Emancipation Proclamation issued?|1863|3|History|year|Lincoln's proclamation took effect on 1 January.
In which year was Abraham Lincoln assassinated?|1865|2|History|year|John Wilkes Booth shot him at Ford's Theatre.
In which year did the Suez Canal open?|1869|4|History|year|
In which year was Germany first unified as an empire?|1871|4|History|year|After the Franco-Prussian War, in the Hall of Mirrors.
In which year did New Zealand grant women the vote?|1893|4|History|year|The first self-governing country to do so.
In which year were the first modern Olympic Games held?|1896|3|History|year|In Athens.
In which year did the Wright brothers make their first powered flight?|1903|2|History|year|At Kitty Hawk.
In which year did the Titanic sink?|1912|1|History|year|15 April, on her maiden voyage.
In which year did the First World War begin?|1914|1|History|year|After the assassination at Sarajevo.
In which year was the Easter Rising?|1916|3|History|year|In Dublin.
In which year was the Battle of the Somme?|1916|3|History|year|
In which year were the two Russian revolutions?|1917|2|History|year|February and October, old style.
In which year did the First World War armistice take effect?|1918|2|History|year|The eleventh hour of the eleventh day of the eleventh month.
In which year was the Treaty of Versailles signed?|1919|3|History|year|
In which year did the Nineteenth Amendment give American women the vote?|1920|4|History|year|
In which year was Tutankhamun's tomb opened?|1922|3|History|year|Howard Carter, in the Valley of the Kings.
In which year was the Irish Free State established?|1922|4|History|year|
In which year did Alexander Fleming notice penicillin?|1928|3|History|year|
In which year was the Wall Street crash that began the Great Depression?|1929|2|History|year|Black Tuesday was in October.
In which year did Hitler become chancellor of Germany?|1933|2|History|year|30 January.
In which year did the Spanish Civil War begin?|1936|3|History|year|
In which year did the Second World War begin in Europe?|1939|1|History|year|Germany invaded Poland on 1 September.
In which year was the Battle of Britain?|1940|2|History|year|
In which year was the attack on Pearl Harbor?|1941|2|History|year|7 December.
In which year was D-Day?|1944|2|History|year|6 June, the Normandy landings.
In which year did the Second World War end?|1945|1|History|year|Victory in Europe in May, and Japan surrendered in September.
In which year did India and Pakistan become independent?|1947|2|History|year|Partition accompanied independence.
In which year was the National Health Service founded in Britain?|1948|3|History|year|Aneurin Bevan was the minister.
In which year was the state of Israel established?|1948|3|History|year|
In which year was NATO founded?|1949|4|History|year|
In which year was the People's Republic of China proclaimed?|1949|3|History|year|Mao Zedong, on 1 October.
In which year did the Korean War begin?|1950|3|History|year|
In which year was Mount Everest first climbed?|1953|2|History|year|Edmund Hillary and Tenzing Norgay.
In which year was the structure of DNA published by Watson and Crick?|1953|3|History|year|Rosalind Franklin's images were crucial.
In which year was the Battle of Dien Bien Phu?|1954|6|History|year|It ended French rule in Vietnam.
In which year did Rosa Parks refuse to give up her bus seat?|1955|3|History|year|In Montgomery, Alabama.
In which year was the Suez Crisis?|1956|4|History|year|
In which year was the Hungarian uprising crushed?|1956|4|History|year|
In which year was the Treaty of Rome signed?|1957|5|History|year|It created the European Economic Community.
In which year did Ghana become independent?|1957|4|History|year|The first of the major sub-Saharan independences of that wave.
In which year was Sputnik launched?|1957|3|History|year|
In which year did the Cuban Revolution bring Fidel Castro to power?|1959|3|History|year|
In which year was the Berlin Wall built?|1961|2|History|year|
In which year was Yuri Gagarin's flight?|1961|2|History|year|12 April.
In which year was the Cuban Missile Crisis?|1962|2|History|year|
In which year was John F. Kennedy assassinated?|1963|1|History|year|22 November, in Dallas.
In which year was the US Civil Rights Act signed?|1964|3|History|year|
In which year did the Six-Day War take place?|1967|4|History|year|
In which year was Martin Luther King Jr assassinated?|1968|2|History|year|In Memphis.
In which year was the Prague Spring?|1968|4|History|year|
In which year did humans first walk on the Moon?|1969|1|History|year|20 July.
In which year did Britain decimalise its currency?|1971|4|History|year|15 February, D-Day for decimalisation.
In which year did Britain join the European Economic Community?|1973|3|History|year|
In which year did Richard Nixon resign?|1974|3|History|year|Because of Watergate.
In which year did the Vietnam War end with the fall of Saigon?|1975|3|History|year|
In which year was Margaret Thatcher first elected prime minister?|1979|2|History|year|
In which year was the Iranian Revolution?|1979|3|History|year|
In which year did the Soviet Union invade Afghanistan?|1979|4|History|year|
In which year did Zimbabwe gain independence under that name?|1980|4|History|year|Rhodesia became Zimbabwe.
In which year was the Falklands War?|1982|2|History|year|
In which year was the Chernobyl disaster?|1986|2|History|year|26 April.
In which year did the Berlin Wall fall?|1989|1|History|year|9 November.
In which year was the Tiananmen Square crackdown?|1989|3|History|year|4 June.
In which year was Nelson Mandela released from prison?|1990|2|History|year|11 February.
In which year was Germany reunified?|1990|3|History|year|3 October.
In which year did the Soviet Union dissolve?|1991|2|History|year|The flag came down on 25 December.
In which year did Nelson Mandela become president of South Africa?|1994|2|History|year|
In which year was the Rwandan genocide?|1994|3|History|year|
In which year did the Channel Tunnel open?|1994|3|History|year|
In which year was Hong Kong handed back to China?|1997|2|History|year|1 July.
In which year was the Good Friday Agreement signed?|1998|3|History|year|
In which year were euro banknotes and coins introduced?|2002|3|History|year|The currency had existed for accounting since 1999.
In which year was the 11 September attack on the United States?|2001|1|History|year|
In which year did the US-led invasion of Iraq begin?|2003|3|History|year|
In which year was the global financial crisis, marked by the fall of Lehman Brothers?|2008|2|History|year|
In which year was the Brexit referendum?|2016|2|History|year|23 June.
In which year did Russia begin its full-scale invasion of Ukraine?|2022|2|History|year|24 February.
Who was king of England when Magna Carta was sealed?|King John / John|2|History|name|
Who led the Norman army at Hastings?|William the Conqueror / William I / William of Normandy|2|History|name|
Who was the English king killed at the Battle of Hastings?|Harold Godwinson / Harold II|3|History|name|
Who was queen of England during the Spanish Armada?|Elizabeth I|1|History|name|
Who was the English king executed in 1649?|Charles I|2|History|name|
Who was restored to the English throne in 1660?|Charles II|3|History|name|
Who was the British monarch during most of the Victorian age?|Queen Victoria / Victoria|1|History|name|
Who was the British king during the Second World War?|George VI|3|History|name|Edward VIII had abdicated in 1936.
Who succeeded Elizabeth II?|Charles III / King Charles|2|History|name|He became king in 2022.
Who was British prime minister at the start of the Second World War?|Neville Chamberlain|4|History|name|Churchill replaced him in May 1940.
Who was British prime minister during the Battle of Britain?|Winston Churchill|1|History|name|
Who was British prime minister when the NHS was founded?|Clement Attlee|4|History|name|Nye Bevan was the health minister.
Who was the first woman to be British prime minister?|Margaret Thatcher|1|History|name|
Who was British prime minister during the Falklands War?|Margaret Thatcher|2|History|name|
Who became British prime minister in the Labour landslide of 1997?|Tony Blair|2|History|name|
Who was US president during the American Civil War?|Abraham Lincoln|1|History|name|
Who was US president during the Cuban Missile Crisis?|John F. Kennedy / JFK|1|History|name|
Who was US president when the Berlin Wall fell?|George H. W. Bush|4|History|name|
Who was the first Black president of the United States?|Barack Obama|1|History|name|
Who was the first emperor of Rome?|Augustus / Octavian|2|History|name|He took the name Augustus in 27 BC.
Who was assassinated on the Ides of March?|Julius Caesar|1|History|name|44 BC.
Who was the Carthaginian general who crossed the Alps with elephants?|Hannibal|2|History|name|
Who was the Macedonian king who conquered the Persian Empire?|Alexander the Great|1|History|name|
Who was the Egyptian queen allied with Julius Caesar and Mark Antony?|Cleopatra|1|History|name|
Who was the first Holy Roman Emperor, crowned in 800?|Charlemagne|3|History|name|
Who led the Franks at the Battle of Tours in 732?|Charles Martel|5|History|name|
Who was the Mongol conqueror who founded the largest contiguous land empire?|Genghis Khan|2|History|name|
Who was the Aztec emperor when Cortés arrived?|Moctezuma II / Montezuma|4|History|name|
Who was the Inca emperor captured by Pizarro?|Atahualpa|5|History|name|
Who was the first Tudor monarch of England?|Henry VII|4|History|name|
Who had six wives as king of England?|Henry VIII|1|History|name|
Who was Henry VIII's second wife, and the mother of Elizabeth I?|Anne Boleyn|2|History|name|
Who was Henry VIII's first wife?|Catherine of Aragon|2|History|name|
Who was the French king executed in 1793?|Louis XVI|2|History|name|
Who was the French queen guillotined in 1793?|Marie Antoinette|1|History|name|
Who crowned himself emperor of the French in 1804?|Napoleon / Napoleon Bonaparte|1|History|name|
Who was the British admiral killed at Trafalgar?|Horatio Nelson / Nelson|2|History|name|
Who commanded the British army at Waterloo?|The Duke of Wellington / Wellington / Arthur Wellesley|2|History|name|
Who was the Prussian statesman who drove German unification?|Otto von Bismarck|3|History|name|
Who was the last tsar of Russia?|Nicholas II|2|History|name|
Who led the Bolsheviks in the October Revolution?|Vladimir Lenin / Lenin|2|History|name|
Who was the Soviet leader during the Second World War?|Joseph Stalin / Stalin|2|History|name|
Who was the fascist leader of Italy from 1922?|Benito Mussolini|2|History|name|
Who was the Nazi dictator of Germany?|Adolf Hitler|1|History|name|
Who was the Japanese emperor during the Second World War?|Hirohito|4|History|name|
Who was the US president who ordered the atomic bombing of Hiroshima and Nagasaki?|Harry S. Truman / Harry Truman|3|History|name|
Who was the British prime minister who attended Yalta with Roosevelt and Stalin?|Winston Churchill|3|History|name|
Who was the Indian independence leader known for nonviolent resistance?|Mahatma Gandhi / Gandhi|1|History|name|
Who was the first prime minister of independent India?|Jawaharlal Nehru|3|History|name|
Who founded the Republic of Turkey?|Mustafa Kemal Atatürk / Ataturk|3|History|name|
Who was the Chinese communist leader who proclaimed the People's Republic?|Mao Zedong / Mao|2|History|name|
Who was the South African president who dismantled apartheid in office?|F. W. de Klerk|4|History|name|Mandela was the president who followed him.
Who was the Cuban revolutionary leader who ruled after 1959?|Fidel Castro|2|History|name|
Who was the Argentine first lady known as Evita?|Eva Perón / Evita|2|History|name|
Who was the Chilean president overthrown in 1973?|Salvador Allende|4|History|name|
Who was the dictator who then ruled Chile?|Augusto Pinochet|3|History|name|
Who was the Ethiopian emperor deposed in 1974?|Haile Selassie|5|History|name|
Who was the Zulu king who built a powerful kingdom in the early 19th century?|Shaka|4|History|name|
Who was the Mali emperor famous for his pilgrimage to Mecca?|Mansa Musa|3|History|name|
Who was the queen of Ndongo who resisted the Portuguese?|Nzinga|6|History|name|
Who discovered the sea route around the Cape to India in 1498?|Vasco da Gama|3|History|name|
Who led the first circumnavigation, though he died on the way?|Ferdinand Magellan|3|History|name|Juan Sebastián Elcano completed it.
Who was the first European known to sail to Newfoundland, around 1000?|Leif Erikson|4|History|name|
Who was the Florentine navigator sailing for Spain in 1492?|Christopher Columbus|1|History|name|
Who painted no pictures but wrote the 95 Theses?|Martin Luther|3|History|name|
Who was burned at the stake in Rouen in 1431?|Joan of Arc|2|History|name|
Who was the maid of Orléans?|Joan of Arc|2|History|name|
What is the traditional cheese of Parma in Italy?|Parmesan / Parmigiano Reggiano|2|Food & Drink|text|
Which country is feta cheese traditionally from?|Greece|2|Food & Drink|place|
Which country is brie from?|France|2|Food & Drink|place|
Which country is gorgonzola from?|Italy|3|Food & Drink|place|
Which country is manchego from?|Spain|4|Food & Drink|place|
Which country is halloumi from?|Cyprus|3|Food & Drink|place|
Which country is roquefort from?|France|4|Food & Drink|place|
Which region of France is champagne from?|Champagne|2|Food & Drink|place|
Which country is paella most associated with?|Spain|1|Food & Drink|place|
Which country is sushi most associated with?|Japan|1|Food & Drink|place|
Which country is falafel most widely associated with in the Levant?|the Levant / Lebanon / Palestine / Egypt / Israel|4|Food & Drink|place|It is shared across the region. Any of those is accepted.
Which country gave the world the croissant's usual home, whatever its older roots?|France|2|Food & Drink|place|
What grain is risotto made from?|rice|1|Food & Drink|text|
What grain is couscous made from?|wheat / durum wheat / semolina|3|Food & Drink|text|
What is the main ingredient of hummus, besides tahini?|chickpeas|1|Food & Drink|text|
What is tofu made from?|soya beans / soybeans|2|Food & Drink|text|
What spirit is the base of a mojito?|rum|2|Food & Drink|text|
What spirit is the base of a martini, classically?|gin|2|Food & Drink|text|Vodka martinis are a later variation. Gin is the classic.
What spirit is the base of a margarita?|tequila|2|Food & Drink|text|
What fruit is a daiquiri made with?|lime|3|Food & Drink|text|
What is the fortified wine of Jerez?|sherry|3|Food & Drink|text|
What is the fortified wine of the Douro valley?|port|2|Food & Drink|text|
Which country is tequila from?|Mexico|1|Food & Drink|place|
Which country is whisky from, in the spelling without an e?|Scotland|2|Food & Drink|place|Ireland and others also make whiskey. Scotch is the usual answer to this spelling.
What is wasabi traditionally made from?|a root / Japanese horseradish|4|Food & Drink|text|
What nut is marzipan made from?|almonds|2|Food & Drink|text|
What is the Italian ice cream called?|gelato|1|Food & Drink|text|
What is the French word for a pastry chef's kitchen, often used in English?|patisserie|3|Food & Drink|text|
What sauce is mayonnaise, pickles, and often herbs, served with chips in Belgium?|tartare / sauce tartare|5|Food & Drink|text|
Which country is poutine from?|Canada|2|Food & Drink|place|
What three things are in a classic poutine?|chips, cheese curds, and gravy / fries, cheese curds, and gravy|4|Food & Drink|text|
Which country is kimchi from?|Korea / South Korea|1|Food & Drink|place|
Which country is guacamole from?|Mexico|1|Food & Drink|place|
What fruit is guacamole made from?|avocado|1|Food & Drink|text|
Which country is naan bread most associated with?|India|2|Food & Drink|place|
What spice gives saffron its name and its price?|crocus stigmas / the crocus|4|Food & Drink|text|
What is the hottest part of a chilli, often?|the seeds and pith / the placenta|5|Food & Drink|text|The capsaicin is concentrated in the pith.
What is the main grape of red burgundy?|pinot noir|5|Food & Drink|text|
What is the main grape of champagne?|chardonnay / pinot noir / pinot meunier|5|Food & Drink|text|Three grapes are allowed. Any one is accepted.
What is the Japanese rice wine called?|sake|2|Food & Drink|text|
What is the anise-flavoured spirit of Greece?|ouzo|3|Food & Drink|text|
What is the anise-flavoured spirit of France, clouding with water?|pastis|4|Food & Drink|text|
Who is the Greek god who stole fire for humans, in the famous myth?|Prometheus|3|Mythology|name|
Who is the Greek hero who slew the Minotaur?|Theseus|3|Mythology|name|
What is the name of the maze that held the Minotaur?|the Labyrinth|2|Mythology|text|
Who flew too close to the sun on wax wings?|Icarus|1|Mythology|name|
Who is the Greek hero of the twelve labours?|Heracles / Hercules|1|Mythology|name|
Who is the enchantress who turned Odysseus's men into pigs?|Circe|3|Mythology|name|
Who is the one-eyed giant Odysseus blinds?|Polyphemus|4|Mythology|name|
What is the name of the ship that fetched the Golden Fleece?|the Argo|3|Mythology|text|
Who led the Argonauts?|Jason|2|Mythology|name|
Who is the Norse squirrel of Yggdrasil, if you know him?|Ratatoskr|8|Mythology|name|
What is the name of the Norse world tree?|Yggdrasil|3|Mythology|text|
What is the name of Thor's hammer?|Mjölnir / Mjolnir|2|Mythology|text|
What is the name of Odin's eight-legged horse?|Sleipnir|3|Mythology|text|
How many players are on a curling team on the ice?|4|4|Sports|number|
How many holes are played in a standard round of golf?|18|1|Sports|number|
How many points is a touchdown worth in American football, excluding the kick?|6|2|Sports|number|
How many points is a converted try worth in rugby union?|7|4|Sports|number|Five for the try and two for the kick.
How many rings are on the Olympic flag?|5|1|Sports|number|
What do the five Olympic rings represent?|the continents / five continents|3|Sports|text|The inhabited continents, in the Olympic reading.
Which country has won the most men's FIFA World Cups?|Brazil|2|Sports|place|Five titles.
Which country won the first men's FIFA World Cup?|Uruguay|4|Sports|place|1930, at home.
Who is the only English manager to win the men's World Cup?|Alf Ramsey|5|Sports|name|In 1966.
Which club plays at Old Trafford?|Manchester United|1|Sports|text|
Which club plays at Anfield?|Liverpool|1|Sports|text|
Which club plays at the Bernabéu?|Real Madrid|2|Sports|text|
Which club plays at the Camp Nou?|Barcelona / FC Barcelona|2|Sports|text|
Which club plays at San Siro?|AC Milan / Inter Milan|3|Sports|text|Both Milan clubs share it.
How many Grand Slam tennis tournaments are there each year?|4|2|Sports|number|
Name one of the four tennis Grand Slams.|Wimbledon / the US Open / the French Open / the Australian Open|1|Sports|text|
On what surface is the French Open played?|clay|2|Sports|text|
On what surface is Wimbledon played?|grass|1|Sports|text|
How many players are on a beach volleyball team?|2|3|Sports|number|
How long is an Olympic swimming pool, in metres?|50|2|Sports|number|
How many minutes are in a standard football match, excluding stoppage time?|90|1|Sports|number|
What colour jersey does the leader of the Tour de France wear?|yellow|2|Sports|text|
Which country invented the modern game of golf, by the usual account?|Scotland|2|Sports|place|
What is a score of one under par called on a hole?|a birdie|3|Sports|text|
What is a score of one over par called on a hole?|a bogey|3|Sports|text|
What is a score of two under par called on a hole?|an eagle|4|Sports|text|
Who is the sprinter with the 100-metre world record of 9.58 seconds?|Usain Bolt|1|Sports|name|
Which country is Usain Bolt from?|Jamaica|1|Sports|place|
What is the diameter of a basketball hoop, in inches?|18|6|Sports|number|
How many bases are there on a baseball diamond, including home?|4|2|Sports|number|
What is the maximum break in snooker?|147|4|Sports|number|
How many red balls are on a snooker table at the start?|15|4|Sports|number|
Which piece of winter equipment has a stone and a house?|curling|4|Sports|text|
Who founded Microsoft with Paul Allen?|Bill Gates|2|Technology|name|
Who founded Microsoft with Bill Gates?|Paul Allen|3|Technology|name|
Who founded Amazon?|Jeff Bezos|2|Technology|name|
Who founded SpaceX?|Elon Musk|2|Technology|name|
Who were the two founders of Apple, besides the early partner Ronald Wayne?|Steve Jobs / Steve Wozniak|2|Technology|name|Either of the two famous founders is accepted.
Who founded Facebook, now Meta?|Mark Zuckerberg|2|Technology|name|
Who invented the World Wide Web?|Tim Berners-Lee|3|Technology|name|
What does HTTP stand for?|Hypertext Transfer Protocol|4|Technology|text|
What does HTML stand for?|Hypertext Markup Language|3|Technology|text|
What does URL stand for?|Uniform Resource Locator|4|Technology|text|
What does CPU stand for?|central processing unit|2|Technology|text|
What does GPU stand for?|graphics processing unit|3|Technology|text|
What does RAM stand for?|random access memory|2|Technology|text|
What does Wi-Fi's governing idea, a wireless local network, commonly connect?|devices to a network / a local network|4|Technology|text|
What does GPS stand for?|Global Positioning System|2|Technology|text|
What does USB stand for?|Universal Serial Bus|3|Technology|text|
What does PDF stand for?|Portable Document Format|3|Technology|text|
What does NASA stand for?|National Aeronautics and Space Administration|2|Technology|text|
What does laser stand for, as an acronym?|light amplification by stimulated emission of radiation|6|Technology|text|
Who is credited with inventing the telephone?|Alexander Graham Bell|2|Technology|name|
Who is credited with the practical incandescent light bulb in the usual quiz answer?|Thomas Edison|2|Technology|name|Others, including Joseph Swan, also developed bulbs.
Who invented the printing press with movable type in Europe?|Johannes Gutenberg|2|Technology|name|
What was the first successful mass-market personal computer from IBM called, by its initials?|the IBM PC|4|Technology|text|Introduced in 1981.
What programming language is named after a comedy troupe, not a snake, despite the logo?|Python|3|Technology|text|Monty Python.
Who created the Python programming language?|Guido van Rossum|6|Technology|name|
What does the '@' in an email address separate?|the name from the domain / user from host|3|Technology|text|
What year is generally given for the public release of the World Wide Web?|1991|5|Technology|year|Berners-Lee's proposal was 1989. The web opened to the public in 1991.
What is the name of the first widely used graphical web browser, from 1993?|Mosaic|6|Technology|text|
Which company makes the iPhone?|Apple|1|Technology|text|
Which company makes the Windows operating system?|Microsoft|1|Technology|text|
What is the binary number for decimal 2?|10|4|Mathematics|text|
What is the binary number for decimal 1?|1|3|Mathematics|text|
How many bits are in a byte?|8|2|Mathematics|number|
What is 2 to the power of 10?|1024|4|Mathematics|number|
What is 9 times 9?|81|1|Mathematics|number|
What is 7 times 8?|56|2|Mathematics|number|
What is 12 times 12?|144|2|Mathematics|number|
How many edges does a cube have?|12|3|Mathematics|number|
How many faces does a cube have?|6|1|Mathematics|number|
How many vertices does a cube have?|8|3|Mathematics|number|
What is the name of a polygon with twelve sides?|dodecagon|6|Mathematics|text|
What is an angle of more than 90 degrees and less than 180 called?|obtuse|3|Mathematics|text|
What is an angle of less than 90 degrees called?|acute|2|Mathematics|text|
What is a straight angle, in degrees?|180|2|Mathematics|number|
What is the value of any number to the power of 0, except 0 itself in some debates?|1|4|Mathematics|number|
How many millimetres are in a centimetre?|10|1|Mathematics|number|
How many centimetres are in a metre?|100|1|Mathematics|number|
How many metres are in a kilometre?|1000|1|Mathematics|number|
How many grams are in a kilogram?|1000|1|Mathematics|number|
How many seconds are in an hour?|3600|2|Mathematics|number|
What is the boiling point of water in Fahrenheit?|212|3|Science|number|
What is the freezing point of water in Fahrenheit?|32|2|Science|number|
What planet is known as the Morning Star or Evening Star?|Venus|3|Science|text|
What is the largest moon of Saturn?|Titan|4|Science|text|
What is the largest moon of Jupiter?|Ganymede|5|Science|text|
What are the two moons of Mars called? Name one.|Phobos / Deimos|4|Science|text|
What is the nearest large galaxy to the Milky Way?|Andromeda|3|Science|text|
What particle has a positive charge in the nucleus?|proton|2|Science|text|
What particle in the nucleus has no charge?|neutron|2|Science|text|
What is the process by which a liquid becomes a gas?|evaporation / vaporisation / boiling|2|Science|text|
What is the process by which a gas becomes a liquid?|condensation|2|Science|text|
What is the process by which a solid becomes a gas without becoming liquid?|sublimation|5|Science|text|
What scale of temperature has absolute zero as its zero?|Kelvin|3|Science|text|
What is absolute zero in Celsius, approximately?|-273|5|Science|number|-273.15.
Who developed the polio vaccine that was injected in the 1950s?|Jonas Salk|5|Science|name|
Who co-discovered the structure of DNA with James Watson?|Francis Crick|3|Science|name|
Whose X-ray image, Photo 51, was central to finding the structure of DNA?|Rosalind Franklin|4|Science|name|
What is the common name for ascorbic acid?|vitamin C|3|Science|text|
What is the common name for sodium bicarbonate?|baking soda|2|Science|text|
What gas do plants take in for photosynthesis?|carbon dioxide|2|Science|text|
What gas do plants release in photosynthesis?|oxygen|1|Science|text|
What is the unit of electrical resistance?|the ohm|3|Science|text|
What is the unit of electric current?|the ampere / the amp|3|Science|text|
What is the unit of potential difference?|the volt|2|Science|text|
Who gave his name to the unit of force?|Isaac Newton|3|Science|name|
What is H2SO4, in ordinary words?|sulfuric acid / sulphuric acid|4|Science|text|
What metal is liquid at room temperature, in ordinary conditions?|mercury|2|Science|text|
What is the most abundant metal in the Earth's crust?|aluminium / aluminum|5|Science|text|
What is the brightest star in the night sky?|Sirius|3|Science|text|
What is the North Star also called?|Polaris|2|Science|text|
How many official languages does the United Nations have? Name the count.|6|4|Language|number|Arabic, Chinese, English, French, Russian, and Spanish.
Name one official language of the United Nations.|Arabic / Chinese / English / French / Russian / Spanish|2|Language|text|
What is the most widely spoken first language in the world?|Mandarin / Mandarin Chinese|2|Language|text|
What language are the words 'kindergarten' and 'rucksack' borrowed from?|German|2|Language|text|
What language gave English the word 'piano'?|Italian|3|Language|text|
What language gave English the word 'robot'?|Czech|5|Language|text|Karel Čapek's play.
What language gave English the word 'algebra'?|Arabic|4|Language|text|
What does 'espresso' refer to, in the coffee?|a method of forcing hot water through coffee / pressed-out coffee|4|Food & Drink|text|
What is the Japanese word for goodbye, the formal one taught in school?|sayonara|3|Language|text|
What is the Mandarin word for hello, in the usual pinyin?|ni hao|3|Language|text|
What is the Arabic word for peace, also used as a greeting?|salaam|3|Language|text|
What is the Hebrew word for peace, also used as a greeting?|shalom|2|Language|text|
What is the Hawaiian word for hello and goodbye?|aloha|1|Language|text|
What is the Italian word for goodbye?|arrivederci / ciao|2|Language|text|
What is the Spanish word for goodbye?|adiós / adios|2|Language|text|
What is the French word for goodbye?|au revoir|1|Language|text|
What is the German word for goodbye, the full one?|auf Wiedersehen|3|Language|text|
What is the Russian word for thank you, in the usual transliteration?|spasibo|4|Language|text|
What is the Swahili word for thank you?|asante|4|Language|text|
What is the Welsh word for thank you?|diolch|5|Language|text|
What is the Irish for thank you, in the usual phrase?|go raibh maith agat|6|Language|text|
What animal is on the Welsh flag?|a dragon|2|General Knowledge|text|A red dragon.
How many stripes are on the flag of the United States?|13|2|General Knowledge|number|For the original colonies.
How many stars are on the flag of the United States?|50|1|General Knowledge|number|One for each state.
What is the nickname of the flag of the United States?|the Stars and Stripes / Old Glory|2|General Knowledge|text|
What colours are on the French tricolour, from the hoist?|blue, white, and red|2|General Knowledge|text|
What simple shape is on the flag of Japan?|a red circle / a red disc|1|General Knowledge|text|
What leaf is on the flag of Canada?|a maple leaf|1|General Knowledge|text|
What colours are on the Italian flag?|green, white, and red|2|General Knowledge|text|
How many crosses are on the Union Jack?|3|4|General Knowledge|number|St George, St Andrew, and St Patrick.
Whose cross is the red one on the white of England's flag?|St George|2|General Knowledge|name|
Whose cross is the white saltire on the blue of Scotland's flag?|St Andrew|2|General Knowledge|name|
What is the capital of the ancient empire that used cuneiform in the land between the rivers?|Babylon|5|History|place|A broad question: Babylon is the expected city.
What does 'Mesopotamia' mean?|the land between the rivers|4|History|text|The Tigris and the Euphrates.
Which two rivers bound Mesopotamia?|the Tigris and the Euphrates|3|History|text|
What writing system did ancient Egypt use for monuments?|hieroglyphs|2|History|text|
What is the Rosetta Stone famous for unlocking?|Egyptian hieroglyphs|2|History|text|
In which museum is the Rosetta Stone?|the British Museum|3|History|place|
Who was the nurse who reformed military hospitals in the Crimean War?|Florence Nightingale|2|History|name|
Who was the Jamaican nurse who served in the Crimean War?|Mary Seacole|3|History|name|
Who was the suffragette who died at the Derby in 1913?|Emily Davison|4|History|name|
Who founded the Women's Social and Political Union?|Emmeline Pankhurst|3|History|name|
Who wrote the 95 Theses?|Martin Luther|2|History|name|
Who painted the Sistine ceiling?|Michelangelo|1|Art|name|
Who sculpted The Thinker?|Auguste Rodin|2|Art|name|
Who sculpted David in Florence?|Michelangelo|1|Art|name|
Who painted Guernica?|Pablo Picasso|2|Art|name|
Who painted The Starry Night?|Vincent van Gogh|1|Art|name|
Who painted Sunflowers, the famous still lifes?|Vincent van Gogh|1|Art|name|
Who painted The Persistence of Memory, with the melting clocks?|Salvador Dalí|2|Art|name|
Who painted The Scream?|Edvard Munch|2|Art|name|
Who painted American Gothic?|Grant Wood|3|Art|name|
Who painted Campbell's Soup Cans?|Andy Warhol|2|Art|name|
Who painted Water Lilies, the late series?|Claude Monet|2|Art|name|
Who painted Impression, Sunrise, which named a movement?|Claude Monet|3|Art|name|
Who painted The Dance, the large red figures?|Henri Matisse|4|Art|name|
Who painted Les Demoiselles d'Avignon?|Pablo Picasso|4|Art|name|
Who painted The Night Watch?|Rembrandt|2|Art|name|
Who painted Girl with a Pearl Earring?|Johannes Vermeer / Vermeer|2|Art|name|
What art movement is Monet, Renoir, and Degas grouped in?|Impressionism|2|Art|text|
What art movement is Dalí and Magritte grouped in?|Surrealism|2|Art|text|
What art movement is Picasso's Cubism a break from, in one word?|perspective / realism|6|Art|text|
Who designed the dome of the Florence cathedral?|Filippo Brunelleschi|5|Art|name|
Who designed St Paul's Cathedral in London?|Christopher Wren|3|Art|name|
Who designed the Guggenheim Museum in Bilbao?|Frank Gehry|4|Art|name|
What is the architectural style of Notre-Dame in Paris?|Gothic|2|Art|text|
What is the architectural style of the Parthenon?|classical / Doric / Greek|3|Art|text|
How many columns are across the front of the Parthenon?|8|6|Art|number|
What is the name of the coloured part of a peacock's display?|the train / tail|4|Nature|text|
What is a group of owls called?|a parliament|5|Nature|text|
What is a group of flamingos called?|a flamboyance|6|Nature|text|
What is a male peacock called?|a peacock|3|Nature|text|The female is a peahen.
What is a female chicken called?|a hen|1|Nature|text|
What is a male chicken called?|a rooster / a cockerel|1|Nature|text|
What do bees collect from flowers to make honey?|nectar|1|Nature|text|
What insect makes silk?|the silkworm / silkworm|2|Nature|text|
What is the largest bird?|the ostrich|2|Nature|text|
What is the fastest bird in a dive?|the peregrine falcon|3|Nature|text|
What mammal lays eggs?|the platypus / the echidna|3|Nature|text|Either monotreme is accepted.
What is the only continent with no native ants, by the usual account?|Antarctica|6|Nature|place|
What gas do yeast produce when they ferment sugar?|carbon dioxide|4|Science|text|And alcohol.
What is the main acid in vinegar?|acetic acid|4|Science|text|
What is the main acid in lemon juice?|citric acid|3|Science|text|
What is the scientific study of mushrooms and moulds called?|mycology|6|Science|text|
What is a scientist who studies the mind and behaviour called?|a psychologist|2|Science|text|
What is a doctor who treats children called?|a paediatrician / a pediatrician|2|Science|text|
How many hearts does an octopus have?|3|4|Nature|number|
How many arms does a squid have, not counting the two longer tentacles?|8|5|Nature|number|
What is the largest species of penguin?|the emperor penguin|3|Nature|text|
What is the smallest planet in the solar system?|Mercury|2|Science|text|
What is the Great Red Spot?|a storm on Jupiter|3|Science|text|
What is the name of our moon, simply?|the Moon / Luna|1|Science|text|
How many Earth days does the Moon take to orbit, roughly?|27|5|Science|number|About 27.3 days.
What causes the seasons?|the tilt of the Earth|2|Science|text|
What is the line called where the Sun is overhead at the equinox?|the equator|4|Science|text|
What are the two days when day and night are about equal called?|equinoxes|3|Science|text|
What is the longest day in the northern hemisphere called?|the summer solstice|2|Science|text|
What instrument measures atmospheric pressure?|a barometer|3|Science|text|
What instrument measures temperature?|a thermometer|1|Science|text|
What instrument measures earthquakes?|a seismograph / a seismometer|3|Science|text|
What is the Richter scale a measure of?|earthquake magnitude|2|Science|text|
What is the Mohs scale a measure of?|hardness|5|Science|text|
What mineral is number 10, the hardest, on the Mohs scale?|diamond|3|Science|text|
What is the softest mineral on the Mohs scale, number 1?|talc|4|Science|text|
What is the chemical symbol of iron?|Fe|2|Science|short|
What is the chemical symbol of potassium?|K|3|Science|short|
What is the chemical symbol of silver?|Ag|3|Science|short|
What is the chemical symbol of tin?|Sn|4|Science|short|
What is the chemical symbol of lead?|Pb|4|Science|short|
What is the chemical symbol of tungsten?|W|6|Science|short|
Which element has the symbol Hg?|mercury|3|Science|text|
Which element has the symbol K?|potassium|3|Science|text|
Which element has the symbol Na?|sodium|2|Science|text|
Which element has the symbol Fe?|iron|2|Science|text|
Which element has the symbol Au?|gold|1|Science|text|
Which element has the symbol Pb?|lead|3|Science|text|
What is the first element on the periodic table?|hydrogen|1|Science|text|
What is the atomic number of carbon?|6|3|Science|number|
What is the atomic number of oxygen?|8|3|Science|number|
What is the atomic number of gold?|79|5|Science|number|
In which city is the Spanish Steps?|Rome|3|Geography|place|
In which city is the Trevi Fountain?|Rome|2|Geography|place|
In which city is La Scala opera house?|Milan|3|Geography|place|
In which city is the Doge's Palace?|Venice|2|Geography|place|
In which city is the Alhambra?|Granada|3|Geography|place|
In which city is the Prado?|Madrid|3|Geography|place|
In which city is the Rijksmuseum?|Amsterdam|3|Geography|place|
In which city is Anne Frank's house?|Amsterdam|2|Geography|place|
In which city is the Little Mermaid statue?|Copenhagen|2|Geography|place|
In which city is the Charles Bridge?|Prague|2|Geography|place|
In which city is Schönbrunn Palace?|Vienna|3|Geography|place|
In which city is the Blue Mosque?|Istanbul|2|Geography|place|
In which city is Hagia Sophia?|Istanbul|2|Geography|place|
In which city is the Wailing Wall, or Western Wall?|Jerusalem|2|Geography|place|
In which city is the Parthenon?|Athens|1|Geography|place|
In which city is the leaning tower?|Pisa|1|Geography|place|
In which country is the leaning tower of Pisa?|Italy|1|Geography|place|
In which country is the Matterhorn?|Switzerland / Italy|3|Geography|place|It stands on the border. Either country is accepted.
In which country is Table Mountain?|South Africa|2|Geography|place|
In which city is Table Mountain?|Cape Town|2|Geography|place|
In which country is the Serengeti?|Tanzania|3|Geography|place|
In which country is Victoria Falls?|Zambia / Zimbabwe|3|Geography|place|The falls sit on the border.
In which country is the fjord landscape most famous?|Norway|1|Geography|place|
What is the largest country in South America by area?|Brazil|2|Geography|place|
What is the largest country in Africa by area?|Algeria|4|Geography|place|
What is the smallest country in the world?|Vatican City / the Vatican|2|Geography|place|
What is the largest country in the world by area?|Russia|1|Geography|place|
What is the most populous country in the world, as of the mid-2020s?|India|3|Geography|place|India overtook China in 2023.
Which African country was never colonised, with Liberia often named beside it?|Ethiopia|4|Geography|place|Liberia was founded by freed people from the United States and is a separate case. Ethiopia is the usual answer.
What is the capital of Tibet's best-known historic city, home of the Potala?|Lhasa|4|Geography|place|
In which country is the Potala Palace?|China|3|Geography|place|It is in Lhasa, in the Tibet Autonomous Region.
What strait separates Spain from Morocco?|the Strait of Gibraltar|2|Geography|place|
What channel separates England from France?|the English Channel|1|Geography|place|
What sea lies between Italy and the Balkans?|the Adriatic|3|Geography|place|
What sea lies between Greece and Turkey?|the Aegean|3|Geography|place|
What is the sea east of Italy, between Italy and Croatia?|the Adriatic|3|Geography|place|
What desert covers much of Mongolia and northern China?|the Gobi|3|Geography|place|
What desert is in southern Botswana and neighbouring countries?|the Kalahari|3|Geography|place|
What is the highest mountain in Africa?|Mount Kilimanjaro / Kilimanjaro|2|Geography|place|
What is the highest mountain in western Europe?|Mont Blanc|3|Geography|place|
What is the highest mountain in North America?|Denali / Mount McKinley|4|Geography|place|The official name is Denali.
What is the longest river in the United States?|the Missouri|5|Geography|place|It edges the Mississippi on some measures.
Which river is longer, by the usual school answer, the Nile or the Amazon?|the Nile|3|Geography|place|Surveys disagree. The Nile is the usual quiz answer.
What is the capital of Puerto Rico?|San Juan|4|Geography|place|
What is the capital of the Faroe Islands?|Tórshavn / Torshavn|7|Geography|place|
Which country are the Faroe Islands part of?|Denmark|4|Geography|place|
What is the name of the island state south of India?|Sri Lanka|2|Geography|place|
What is the former name of Sri Lanka?|Ceylon|3|Geography|place|
What is the former name of Thailand?|Siam|3|Geography|place|
What is the former name of Iran?|Persia|2|Geography|place|
What is the former name of Istanbul?|Constantinople|2|Geography|place|
What was the city of Istanbul called before Constantinople?|Byzantium|4|Geography|place|
What is the former name of St Petersburg, used in the Soviet period?|Leningrad|3|Geography|place|
What is the former name of Volgograd?|Stalingrad|3|Geography|place|
What is the currency of Japan?|yen|1|Geography|text|
What is the currency of India?|rupee / the rupee|2|Geography|text|
What is the currency of Mexico?|peso / the peso|3|Geography|text|
What is the currency of South Africa?|rand|3|Geography|text|
What is the currency of Poland?|złoty / zloty|4|Geography|text|
What is the currency of Sweden?|krona|3|Geography|text|
What is the currency of Denmark?|krone|4|Geography|text|
What is the currency of Switzerland?|franc / Swiss franc|2|Geography|text|
What is the currency of China?|yuan / renminbi|3|Geography|text|
How many states are in the United States?|50|1|Geography|number|
How many countries are in the United Kingdom?|4|2|Geography|number|England, Scotland, Wales, and Northern Ireland.
Name one country of the United Kingdom.|England / Scotland / Wales / Northern Ireland|1|Geography|place|
What is the largest US state by area?|Alaska|2|Geography|place|
What is the smallest US state by area?|Rhode Island|3|Geography|place|
What is the most populous US state?|California|2|Geography|place|
Which US state is an archipelago?|Hawaii|2|Geography|place|
Which two US states do not share a border with any other US state? Name one.|Alaska / Hawaii|3|Geography|place|
What is the only US state whose name is one syllable?|Maine|5|Geography|place|
Which country is due north of the contiguous United States?|Canada|1|Geography|place|
Which country is due south of the contiguous United States?|Mexico|1|Geography|place|
What ocean is on the west coast of the United States?|the Pacific|1|Geography|place|
What ocean is on the east coast of the United States?|the Atlantic|1|Geography|place|
What is the line of latitude at 0 degrees called?|the equator|1|Geography|text|
What is the line of longitude at 0 degrees called?|the prime meridian / the Greenwich meridian|2|Geography|text|
Through which London borough does the prime meridian pass?|Greenwich|2|Geography|place|
What is the latitude of the North Pole?|90|3|Geography|number|90 degrees north.
How many time zones are there, in the usual count of hourly zones?|24|3|Geography|number|
What is the international date line roughly opposite?|the prime meridian|5|Geography|text|
Which way do you set your clock when you fly east across time zones, as a rule?|forward|3|Geography|text|
"""
