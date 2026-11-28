#!/usr/bin/env python3
"""Curated geographical features for the Maps topic.

Polygons come from Natural Earth 10m geography regions (land) and marine polys.
`match` is the dataset's English name, matched case-insensitively.
"""

from __future__ import annotations

# difficulty, kind, layer (land|marine), canonical, match, aliases, note
FEATURES: list[tuple[int, str, str, str, str, list[str], str]] = [
    (1, "desert", "land", "Sahara", "Sahara", ["Sahara Desert", "The Sahara"], "The Sahara is the largest hot desert on Earth, stretching from the Atlantic to the Red Sea across North Africa."),
    (1, "range", "land", "Alps", "Alps", ["The Alps", "Alpes", "Alpen"], "The Alps arc from France to Slovenia; Mont Blanc is the highest summit, on the French-Italian border."),
    (1, "range", "land", "Himalayas", "Himalayas", ["Himalaya", "The Himalayas"], "The Himalayas hold Everest and the rest of the world's highest peaks, between the Tibetan Plateau and the Indian plains."),
    (1, "range", "land", "Andes", "Andes", ["The Andes"], "The Andes run the length of western South America and are the longest continental mountain chain on Earth."),
    (1, "range", "land", "Rocky Mountains", "Rocky Mountains", ["Rockies", "The Rockies"], "The Rockies form the eastern edge of the American Cordillera, from New Mexico up into Canada."),
    (1, "sea", "marine", "Mediterranean Sea", "Mediterranean Sea", ["Mediterranean", "The Mediterranean", "Méditerranée", "Mittelmeer"], "The Mediterranean sits between Europe, Africa, and Asia and has been a highway of empires since antiquity."),
    (1, "basin", "land", "Amazon Basin", "Amazon basin", ["Amazon", "The Amazon", "Amazon rainforest"], "The Amazon Basin drains the world's largest rainforest, mostly in Brazil but shared with eight other countries."),
    (1, "peninsula", "land", "Arabian Peninsula", "Arabian Peninsula", ["Arabia"], "The Arabian Peninsula holds the Empty Quarter and is bordered by the Red Sea, the Persian Gulf, and the Arabian Sea."),
    (1, "peninsula", "land", "Iberian Peninsula", "Iberian Peninsula", ["Iberia", "Péninsule Ibérique"], "Spain and Portugal share the Iberian Peninsula, cut off from the rest of Europe by the Pyrenees."),
    (1, "strait", "marine", "English Channel", "English Channel", ["The Channel", "La Manche", "Ärmelkanal"], "The English Channel is the narrow sea between southern England and northern France, and the route of countless invasions and swims."),
    (1, "strait", "marine", "Strait of Gibraltar", "Strait of Gibraltar", ["Gibraltar", "Straits of Gibraltar"], "The Strait of Gibraltar is the gate between the Atlantic and the Mediterranean, only about fourteen kilometres wide at its narrowest."),
    (1, "peninsula", "land", "Scandinavia", "Scandinavia", ["Scandinavian Peninsula"], "The Scandinavian Peninsula is Norway and Sweden, with the mountains of the Scandes along its spine."),
    (1, "sea", "marine", "North Sea", "North Sea", ["Mer du Nord", "Nordsee"], "The North Sea sits between Britain, Scandinavia, and the Low Countries and has been an oil and fishing ground for generations."),
    (1, "sea", "marine", "Red Sea", "Red Sea", ["Mer Rouge"], "The Red Sea is a long rift between Africa and Arabia, linked to the Mediterranean by the Suez Canal."),
    (1, "sea", "marine", "Black Sea", "Black Sea", ["Mer Noire", "Schwarzes Meer"], "The Black Sea is nearly enclosed, with the Bosporus as its narrow outlet toward the Mediterranean."),
    (1, "gulf", "marine", "Gulf of Mexico", "Gulf of Mexico", ["Golfo de México"], "The Gulf of Mexico is the Atlantic's great pocket between the United States, Mexico, and Cuba."),
    (1, "peninsula", "land", "Florida", "Florida", ["Florida Peninsula"], "Florida is a low limestone peninsula between the Gulf of Mexico and the Atlantic, famous for the Everglades at its southern tip."),
    (1, "island", "land", "Hawaiian Islands", "Hawaiian Islands", ["Hawaii"], "The Hawaiian Islands are a volcanic chain in the middle of the Pacific, formed as the plate slid over a hotspot."),
    (1, "range", "land", "Ural Mountains", "Ural Mountains", ["Urals", "The Urals"], "The Urals are the conventional line between Europe and Asia, running from the Arctic down toward Kazakhstan."),
    (1, "range", "land", "Pyrenees", "Pyrenees", ["Pyrénées", "The Pyrenees"], "The Pyrenees wall off the Iberian Peninsula from France, with Andorra tucked in a high valley."),
    (2, "sea", "marine", "Baltic Sea", "Baltic Sea", ["Baltic", "Mer Baltique", "Ostsee"], "The Baltic is a brackish inland sea of northern Europe, fresher in the Gulf of Bothnia where rivers dilute it."),
    (2, "delta", "land", "Nile Delta", "Nile Delta", ["The Nile Delta"], "The Nile Delta is the fertile fan where the river meets the Mediterranean, and the historic breadbasket of Egypt."),
    (2, "range", "land", "Atlas Mountains", "Atlas Mountains", ["Atlas", "The Atlas"], "The Atlas Mountains run through Morocco, Algeria, and Tunisia, separating the Mediterranean coast from the Sahara."),
    (2, "sea", "marine", "Caribbean Sea", "Caribbean Sea", ["Caribbean"], "The Caribbean Sea lies between the Antilles, Central America, and the north coast of South America."),
    (2, "gulf", "marine", "Persian Gulf", "Persian Gulf", ["The Gulf", "Arabian Gulf"], "The Persian Gulf is the shallow oil-rich sea between Iran and the Arabian Peninsula, exiting through the Strait of Hormuz."),
    (2, "sea", "marine", "South China Sea", "South China Sea", [], "The South China Sea is the busy, disputed water between China, the Philippines, Vietnam, and Borneo."),
    (2, "gulf", "marine", "Bay of Bengal", "Bay of Bengal", [], "The Bay of Bengal is the huge northeastern arm of the Indian Ocean, fed by the Ganges and the Brahmaputra."),
    (2, "range", "land", "Caucasus Mountains", "Caucasus Mountains", ["Caucasus", "The Caucasus"], "The Caucasus runs between the Black Sea and the Caspian and is often taken as a border of Europe and Asia."),
    (2, "range", "land", "Appalachian Mountains", "Appalachian Mountains", ["Appalachians", "The Appalachians"], "The Appalachians are an old, worn range in eastern North America, much lower than the Rockies."),
    (2, "desert", "land", "Gobi Desert", "Gobi Desert", ["Gobi", "The Gobi"], "The Gobi is a cold desert of gravel and rock across southern Mongolia and northern China, not a sea of dunes."),
    (2, "desert", "land", "Kalahari Desert", "Kalahari Desert", ["Kalahari", "The Kalahari"], "The Kalahari covers much of Botswana and spills into Namibia and South Africa; parts of it still support seasonal grass."),
    (2, "plateau", "land", "Tibetan Plateau", "Tibetan Plateau", ["Tibet", "Roof of the World"], "The Tibetan Plateau is the highest and largest plateau on Earth, often called the roof of the world."),
    (2, "island", "land", "British Isles", "British Isles", [], "The British Isles are the archipelago of Great Britain, Ireland, and the smaller islands around them."),
    (2, "island", "land", "Canary Islands", "Canary Islands", ["Canaries"], "The Canary Islands are Spanish volcanic islands off northwest Africa, named for dogs rather than the birds."),
    (2, "peninsula", "land", "Balkans", "Balkans", ["Balkan Peninsula"], "The Balkan Peninsula is the mountainous southeast of Europe, from the Adriatic across to the Black Sea."),
    (2, "peninsula", "land", "Korean Peninsula", "Korean Peninsula", [], "The Korean Peninsula juts south from China toward Japan, divided since the mid-twentieth century."),
    (2, "range", "land", "Ardennes", "Ardennes", [], "The Ardennes are the forested hills shared by Belgium, Luxembourg, France, and a corner of Germany."),
    (2, "peninsula", "land", "Crimean Peninsula", "Crimean Peninsula", ["Crimea"], "Crimea hangs into the Black Sea from Ukraine, linked to the mainland by the narrow Isthmus of Perekop."),
    (2, "isthmus", "land", "Isthmus of Panama", "Isthmus of Panama", ["Panama Isthmus"], "The Isthmus of Panama is the thin land bridge between the Americas, cut by the canal that joins the oceans."),
    (2, "sea", "marine", "Aegean Sea", "Aegean Sea", ["Aegean"], "The Aegean is the island-scattered sea between Greece and Turkey, the setting of much of classical myth."),
    (3, "strait", "marine", "Strait of Malacca", "Strait of Malacca", ["Malacca Strait"], "The Strait of Malacca is the shipping bottleneck between the Malay Peninsula and Sumatra, on the way from Europe to East Asia."),
    (3, "strait", "marine", "Bosporus", "Bosporus", ["Bosphorus", "Bosphore"], "The Bosporus is the narrow strait through Istanbul that joins the Black Sea to the Sea of Marmara."),
    (3, "strait", "marine", "Strait of Magellan", "Strait of Magellan", ["Magellan Strait"], "The Strait of Magellan threads between mainland South America and Tierra del Fuego, a stormy alternative to Cape Horn."),
    (3, "strait", "marine", "Drake Passage", "Drake Passage", [], "The Drake Passage is the violent stretch of ocean between Cape Horn and Antarctica, named for the Elizabethan sailor."),
    (3, "sea", "marine", "Adriatic Sea", "Adriatic Sea", ["Adriatic"], "The Adriatic is the long arm of the Mediterranean between Italy and the Balkans, with Venice at its northern end."),
    (3, "sea", "marine", "Irish Sea", "Irish Sea", [], "The Irish Sea separates Ireland from Great Britain, with the Isle of Man in the middle."),
    (3, "gulf", "marine", "Bay of Biscay", "Bay of Biscay", ["Golfe de Gascogne"], "The Bay of Biscay is the Atlantic bite between western France and northern Spain, notorious for its storms."),
    (3, "gulf", "marine", "Gulf of Guinea", "Gulf of Guinea", [], "The Gulf of Guinea is the great inward curve of West Africa, from Côte d'Ivoire around to Gabon."),
    (3, "gulf", "marine", "Hudson Bay", "Hudson Bay", [], "Hudson Bay is the huge inland sea of northern Canada, ice-covered for much of the year."),
    (3, "sea", "marine", "Caspian Sea", "Caspian Sea", ["Caspian"], "The Caspian is the world's largest inland body of water, a salty lake between Europe and Asia despite the name."),
    (3, "plateau", "land", "Deccan Plateau", "Deccan Plateau", ["Deccan"], "The Deccan is the great lava plateau of peninsular India, south of the Narmada river."),
    (3, "range", "land", "Ethiopian Highlands", "Ethiopian Highlands", [], "The Ethiopian Highlands are a rugged volcanic massif split by the Rift, and the source of the Blue Nile."),
    (3, "range", "land", "Hindu Kush", "Hindu Kush", [], "The Hindu Kush runs through Afghanistan and northern Pakistan, a western neighbour of the Himalayas."),
    (3, "peninsula", "land", "Kamchatka Peninsula", "Kamchatka Peninsula", ["Kamchatka"], "Kamchatka is Russia's far-eastern peninsula of volcanoes, sticking into the Pacific opposite Alaska."),
    (3, "peninsula", "land", "Malay Peninsula", "Malay Peninsula", [], "The Malay Peninsula runs from Thailand down to Singapore, with the Strait of Malacca on its western side."),
    (3, "peninsula", "land", "Horn of Africa", "horn of Africa", ["The Horn of Africa"], "The Horn of Africa is the Somali peninsula that juts into the Arabian Sea, opposite Yemen."),
    (3, "peninsula", "land", "Baja California", "Baja California Peninsula", ["Baja California Peninsula"], "Baja California is the long Mexican peninsula west of the Gulf of California, arid and mountainous."),
    (3, "peninsula", "land", "Yucatán Peninsula", "Yucatan Peninsula", ["Yucatán", "Yucatan"], "The Yucatán is the flat limestone shelf of southeastern Mexico, pitted with cenotes and Maya cities."),
    (3, "plain", "land", "Serengeti", "Serengeti", [], "The Serengeti is the East African plain of the great migration, mostly in Tanzania and spilling into Kenya's Maasai Mara."),
    (3, "valley", "land", "Great Rift Valley", "Great Rift Valley", ["Rift Valley", "East African Rift"], "The Great Rift Valley is the long tear in the Earth's crust from the Middle East down through East Africa."),
    (4, "range", "land", "Carpathian Mountains", "Carpathian Mountains", ["Carpathians", "The Carpathians"], "The Carpathians hook through Central and Eastern Europe, a forested arc around the Hungarian plain."),
    (4, "range", "land", "Zagros Mountains", "Zagros Mountains", ["Zagros"], "The Zagros run down western Iran, a folded range that has shaped Persian history and oil geology."),
    (4, "range", "land", "Karakoram", "Karakoram", ["Karakoram Range"], "The Karakoram holds K2 and a knot of the world's highest peaks where Pakistan, India, and China meet."),
    (4, "range", "land", "Pamir Mountains", "Pamir mountains", ["Pamirs", "The Pamirs"], "The Pamirs are the high knot of Central Asia, sometimes called the roof of the world alongside Tibet."),
    (4, "range", "land", "Altai Mountains", "Altai Mountains", ["Altai"], "The Altai rise where Russia, China, Mongolia, and Kazakhstan meet, a range of gold, steppe, and Scythian graves."),
    (4, "range", "land", "Drakensberg", "Drakensberg", [], "The Drakensberg is the high escarpment of South Africa and Lesotho, named for a dragon's ridge in Afrikaans and Dutch."),
    (4, "range", "land", "Great Dividing Range", "Great Dividing Range", [], "The Great Dividing Range is Australia's eastern highland, separating the wet coast from the dry interior."),
    (4, "range", "land", "Scandinavian Mountains", "Scandinavian Mountains", ["Scandes"], "The Scandinavian Mountains, or Scandes, are the spine of Norway and the Swedish border, older than the Alps."),
    (4, "range", "land", "Vosges", "Vosges Mountains", ["Vosges Mountains"], "The Vosges are the rounded, forested mountains of Alsace and Lorraine, facing the Black Forest across the Rhine."),
    (4, "range", "land", "Jura Mountains", "Jura Mountains", ["Jura"], "The Jura Mountains give their name to the Jurassic and form the border hills between France and Switzerland."),
    (4, "plateau", "land", "Massif Central", "Massif Central", [], "The Massif Central is the volcanic upland of southern France, older and lower than the Alps."),
    (4, "region", "land", "Brittany", "Brittany", ["Bretagne"], "Brittany is the rocky peninsula of northwest France, a Celtic country with a coast of capes and tides."),
    (4, "region", "land", "Jutland", "Jutland", ["Jylland"], "Jutland is the peninsula Denmark shares with a strip of northern Germany, between the North Sea and the Baltic."),
    (4, "region", "land", "Anatolia", "Anatolia", ["Asia Minor"], "Anatolia is the great peninsula of Asian Turkey, between the Black Sea, the Mediterranean, and the Aegean."),
    (4, "region", "land", "Mesopotamia", "Mesopotamia", [], "Mesopotamia is the land between the Tigris and the Euphrates, the river plain where Sumerian cities first rose."),
    (4, "plain", "land", "Sahel", "Sahel", [], "The Sahel is the semi-arid belt along the southern edge of the Sahara, from Senegal across to Sudan."),
    (4, "plain", "land", "Pampas", "Pampas", ["The Pampas"], "The Pampas are the fertile grasslands of Argentina and Uruguay, the historic country of gauchos and cattle."),
    (4, "plain", "land", "Great Plains", "Great Plains", [], "The Great Plains are the broad grassland east of the Rockies, from Texas up into the Canadian prairies."),
    (4, "desert", "land", "Atacama Desert", "Atacama Desert", ["Atacama"], "The Atacama, along the Pacific coast of Chile, is among the driest deserts on Earth; some weather stations have never recorded rain."),
    (4, "desert", "land", "Namib", "Namib", ["Namib Desert"], "The Namib is the ancient coastal desert of Namibia, famous for its red dunes meeting the Atlantic fog."),
    (5, "desert", "land", "Taklamakan", "Taklamakan", ["Takla Makan", "Taklamakan Desert"], "The Taklamakan fills the Tarim Basin in Xinjiang; its name is often glossed as 'you go in and never come out'."),
    (5, "desert", "land", "Rub' al Khali", "Rub' al Khali", ["Empty Quarter", "The Empty Quarter"], "The Rub' al Khali, the Empty Quarter, is the vast sand sea of southern Arabia, larger than France."),
    (5, "desert", "land", "Thar Desert", "Thar Desert", ["Thar", "Great Indian Desert"], "The Thar is the desert along the India-Pakistan border, east of the Indus, with dunes and seasonal salt flats."),
    (5, "desert", "land", "Syrian Desert", "Syrian Desert", [], "The Syrian Desert is the stony steppe-desert between the Euphrates and the Mediterranean hinterland."),
    (5, "desert", "land", "Karakum Desert", "Karakum Desert", ["Karakum", "Kara-Kum"], "The Karakum, the black sand, covers most of Turkmenistan, north of the mountains of Iran."),
    (5, "range", "land", "Tibesti Mountains", "Tibesti Mountains", ["Tibesti"], "The Tibesti are a volcanic massif in the central Sahara, mostly in Chad, and the desert's highest ground."),
    (5, "range", "land", "Dinaric Alps", "Dinaric Alps", ["Dinarides"], "The Dinaric Alps run down the eastern Adriatic from Slovenia through Croatia, Bosnia, and Montenegro."),
    (5, "range", "land", "Pindus", "Pindus", ["Pindus Mountains"], "The Pindus is the mountain backbone of mainland Greece, from the Albanian border down toward the Gulf of Corinth."),
    (5, "range", "land", "Harz", "Harz", ["Harz Mountains"], "The Harz is an isolated, forested massif in northern Germany, the source of the Brocken and of Goethe's Walpurgis Night."),
    (5, "range", "land", "Rif", "Rif", ["Rif Mountains"], "The Rif is the coastal mountain arc of northern Morocco, facing Spain across the Strait of Gibraltar."),
    (5, "range", "land", "Tatra Mountains", "Tatra Mountains", ["Tatras", "The Tatras"], "The Tatras are the highest knot of the Carpathians, shared by Poland and Slovakia, and a classic Alpine landscape in miniature."),
    (5, "plateau", "land", "Altiplano", "Altiplano", ["Andean Altiplano"], "The Altiplano is the high plateau of the central Andes, shared by Bolivia, Peru, and Chile, and home to Lake Titicaca."),
    (5, "wetland", "land", "Pantanal", "Pantanal", [], "The Pantanal is the enormous seasonal wetland of Brazil, Bolivia, and Paraguay, the largest tropical wetland on Earth."),
    (5, "strait", "marine", "Bab-el-Mandeb", "Bab-el-Mandeb", ["Bab el Mandeb"], "Bab-el-Mandeb, the Gate of Tears, is the strait between Yemen and Djibouti where the Red Sea meets the Gulf of Aden."),
    (5, "strait", "marine", "Davis Strait", "Davis Strait", [], "The Davis Strait lies between Greenland and Baffin Island, the cold gateway from the Atlantic into Baffin Bay."),
    (5, "gulf", "marine", "Gulf of Carpentaria", "Gulf of Carpentaria", [], "The Gulf of Carpentaria is the broad shallow bite in northern Australia, between Cape York and Arnhem Land."),
    (5, "sea", "marine", "Sea of Okhotsk", "Sea of Okhotsk", ["Okhotsk"], "The Sea of Okhotsk is the icy Pacific gulf between the Russian mainland, Kamchatka, and the Kuril Islands."),
    (5, "plain", "land", "West Siberian Plain", "West Siberian Plain", [], "The West Siberian Plain is one of the largest flatlands on Earth, a swampy expanse between the Urals and the Yenisei."),
    (5, "range", "land", "Kunlun Mountains", "Kunlun Mountains", ["Kunlun"], "The Kunlun form the northern rim of the Tibetan Plateau, a long barrier between Tibet and the Tarim Basin."),
    (5, "range", "land", "Tian Shan", "Tian Shan", ["Tien Shan", "Celestial Mountains"], "The Tian Shan, the celestial mountains, run across Xinjiang and Kyrgyzstan, north of the Tarim Basin."),
]


def name_key(feature: dict, layer: str) -> str:
    props = feature["properties"]
    if layer == "marine":
        return str(props.get("name_en") or props.get("name") or "").strip()
    return str(props.get("NAME_EN") or props.get("NAME") or "").strip()


def index_features(features: list[dict], layer: str) -> dict[str, list[dict]]:
    grouped: dict[str, list[dict]] = {}
    for feature in features:
        name = name_key(feature, layer)
        if not name:
            continue
        grouped.setdefault(name.casefold(), []).append(feature)
    return grouped
