"""General pub-quiz breadth for categories thin at difficulty 2–6.

Art prompts avoid “Who painted/created…” so they are not pushed to specialist
difficulty by the catalogue rater.
"""

from more_facts import line_bank


BREADTH = r"""
# General Knowledge
What country invented the sandwich, by the usual story of the Earl?|England|3|General Knowledge|place|John Montagu, Earl of Sandwich.
What is the only country that is also a continent?|Australia|2|General Knowledge|place|
What is the largest ocean on Earth?|the Pacific / Pacific Ocean|1|General Knowledge|text|
What is the longest river in Africa?|the Nile / Nile|2|General Knowledge|text|
What is the highest mountain in the world above sea level?|Mount Everest / Everest|1|General Knowledge|place|
What is the smallest continent by land area?|Australia|2|General Knowledge|text|
How many players are on a football team on the pitch at one time?|11|1|General Knowledge|number|Association football.
How many players are on a rugby union team on the pitch?|15|3|General Knowledge|number|
How many holes are there on a standard full golf course?|18|2|General Knowledge|number|
What is the maximum score on a single throw of a dart?|60|3|General Knowledge|number|Triple twenty.
What shape is a stop sign, in much of the world?|an octagon / octagonal|2|General Knowledge|text|
What colour are taxi cabs famously in New York City?|yellow|1|General Knowledge|text|
What metal is the Olympic gold medal mostly made from?|silver|4|General Knowledge|text|It is gilt; not solid gold.
What metal is the Olympic bronze medal mostly made from?|copper|6|General Knowledge|text|Bronze is mainly copper and tin.
What sport uses a shuttlecock?|badminton|1|General Knowledge|text|
What sport is played at Wimbledon?|tennis|1|General Knowledge|text|
What sport is played at Lord's in London?|cricket|2|General Knowledge|text|
What is the national sport of Canada, in the winter sense?|ice hockey / hockey|1|General Knowledge|text|
What is the traditional dish of England often served on Sundays?|a roast dinner / Sunday roast|2|General Knowledge|text|
What is the fear of snakes called?|ophidiophobia|4|General Knowledge|text|
What is the fear of dogs called?|cynophobia|5|General Knowledge|text|
What is the fear of flying called?|aerophobia|3|General Knowledge|text|
How many legs does a spider have?|8|1|General Knowledge|number|
How many legs does an insect have?|6|1|General Knowledge|number|
How many wings does a bee have?|4|3|General Knowledge|number|Two pairs.
What is a baby cat called?|a kitten|1|General Knowledge|text|
What is a baby dog called?|a puppy|1|General Knowledge|text|
What is the hardest natural substance on Earth?|diamond|2|General Knowledge|text|
What gas do humans need to breathe?|oxygen|1|General Knowledge|text|
What planet do humans live on?|Earth|1|General Knowledge|text|
How many planets are in the Solar System?|8|2|General Knowledge|number|Pluto is a dwarf planet.
What is the chemical symbol for gold?|Au|3|General Knowledge|short|From Latin aurum.
What is the chemical symbol for silver?|Ag|3|General Knowledge|short|From Latin argentum.
What is the chemical symbol for iron?|Fe|2|General Knowledge|short|From Latin ferrum.
What currency is used in Japan?|the yen|1|General Knowledge|text|
What currency is used in the United Kingdom?|the pound / pound sterling|1|General Knowledge|text|
What currency is used in the United States?|the dollar / US dollar|1|General Knowledge|text|
What currency is used in the eurozone?|the euro|1|General Knowledge|text|
What is the main language of Brazil?|Portuguese|2|General Knowledge|text|
What is the main language of Austria?|German|2|General Knowledge|text|
What is the capital city of Scotland?|Edinburgh|2|General Knowledge|place|
What is the capital city of Wales?|Cardiff|2|General Knowledge|place|
What sea lies between Britain and continental Europe?|the English Channel|2|General Knowledge|text|Often classed as a channel, not a sea.
What is the name of the clock tower at the Houses of Parliament, often misnamed?|Elizabeth Tower / Big Ben|2|General Knowledge|place|Big Ben is the bell.
How many time zones does mainland France span, thanks to overseas territories?|12|6|General Knowledge|number|Metropolitan France is one zone.
What is the largest desert in the world?|the Antarctic / Antarctica|4|General Knowledge|text|By definition of low precipitation.
What is the largest hot desert in the world?|the Sahara|2|General Knowledge|text|
What is the most spoken language in the world by total speakers?|English|3|General Knowledge|text|Mandarin has more native speakers.
What is the most spoken native language in the world?|Mandarin / Mandarin Chinese|2|General Knowledge|text|
How many strings does a standard guitar have?|6|1|General Knowledge|number|
How many keys are on a standard piano?|88|3|General Knowledge|number|
What instrument does a drummer play?|drums|1|General Knowledge|text|
What is the day after Shrove Tuesday often called?|Ash Wednesday|3|General Knowledge|text|
What is the day before Ash Wednesday often called?|Shrove Tuesday / Pancake Day|2|General Knowledge|text|
What is the Jewish day of rest called?|the Sabbath / Shabbat|3|General Knowledge|text|
What is the Islamic month of fasting called?|Ramadan|2|General Knowledge|text|
What is the Christian festival celebrating the resurrection?|Easter|1|General Knowledge|text|
What is the Christian festival celebrating the birth of Jesus?|Christmas|1|General Knowledge|text|
# Technology
What does AI commonly stand for?|artificial intelligence|2|Technology|text|
What does VPN stand for?|virtual private network|4|Technology|text|
What does SMS stand for?|short message service|3|Technology|text|
What does LED stand for?|light-emitting diode|3|Technology|text|
What does CD stand for?|compact disc|2|Technology|text|
What does DVD stand for?|digital versatile disc / digital video disc|3|Technology|text|
What does MP3 refer to, in ordinary terms?|a compressed audio file format / digital music format|3|Technology|text|
What company makes the Pixel phone?|Google|3|Technology|text|
What company makes the Galaxy smartphone line?|Samsung|2|Technology|text|
What company makes the PlayStation console?|Sony|2|Technology|text|
What company makes the Xbox console?|Microsoft|2|Technology|text|
What company makes the Kindle e-reader?|Amazon|2|Technology|text|
What search engine is the core business of Alphabet?|Google|1|Technology|text|
What social network did Mark Zuckerberg launch from Harvard?|Facebook|2|Technology|text|
What does the Android operating system run on?|phones and tablets / smartphones|2|Technology|text|
What does Bluetooth name itself after?|a Viking king / Harald Bluetooth|6|Technology|text|
What is the name of Apple's voice assistant?|Siri|2|Technology|text|
What is the name of Amazon's voice assistant?|Alexa|2|Technology|text|
What is the name of Google's smart speaker assistant?|Google Assistant|3|Technology|text|
What does CAPTCHA try to tell humans and computers apart for?|security / stopping bots|3|Technology|text|
What does a QR code stand for, in expanded form?|quick response|5|Technology|text|
What year did the first iPhone go on sale?|2007|4|Technology|year|
What does SSD mean in storage?|solid-state drive|4|Technology|text|
What does HDD mean in storage?|hard disk drive|3|Technology|text|
What does OLED describe in screens?|organic light-emitting diode|5|Technology|text|
What programming language runs in most web browsers for interactivity?|JavaScript|3|Technology|text|
What markup language are most web pages written in?|HTML|2|Technology|short|
What does CSS style on a webpage?|presentation / layout and appearance|4|Technology|text|
Who co-founded Google with Sergey Brin?|Larry Page|3|Technology|name|
Who co-founded Google with Larry Page?|Sergey Brin|4|Technology|name|
What does IBM stand for?|International Business Machines|4|Technology|text|
What does IEEE stand for, in the engineers' organisation?|Institute of Electrical and Electronics Engineers|7|Technology|text|
What is the unit of data storage often used for file size, eight bits?|a byte|3|Technology|text|
What does phishing imitate, in cybersecurity?|trusted messages / emails to steal secrets|3|Technology|text|
What is the term for malicious software?|malware|3|Technology|text|
What is the term for software you do not have to pay for, with open code?|open source|4|Technology|text|
What company bought LinkedIn in 2016?|Microsoft|4|Technology|text|
What company bought WhatsApp in 2014?|Meta / Facebook|3|Technology|text|
What does NASA's Cape Canaveral launch site mainly face?|the Atlantic / east|5|Technology|text|
What material are optical fibres made from?|glass|4|Technology|text|
What does 4G refer to in mobile networks?|fourth generation|3|Technology|text|
What does 5G refer to in mobile networks?|fifth generation|2|Technology|text|
What does GPS use to find position?|satellites|2|Technology|text|
What does a firewall protect a network from?|unauthorised access / hackers|3|Technology|text|
What is the cloud, in ordinary IT speech?|remote servers on the internet|3|Technology|text|
What company makes Tesla electric cars?|Tesla|1|Technology|text|
Who is the CEO most associated with Tesla?|Elon Musk|2|Technology|name|
What does radar stand for?|radio detection and ranging|5|Technology|text|
What does sonar stand for?|sound navigation and ranging|5|Technology|text|
What device converts sound to electrical signals for phones?|a microphone|2|Technology|text|
What device converts electrical signals back to sound?|a speaker / loudspeaker|2|Technology|text|
# Nature
What is the largest bird that can fly?|the wandering albatross / albatross|4|Nature|text|By wingspan.
What bird is the national symbol of the United States?|the bald eagle|2|Nature|text|
What is the national animal of Scotland?|the unicorn|3|Nature|text|On the royal arms.
What is a male cattle beast called, if castrated and raised for beef?|a steer|5|Nature|text|
What is a female cattle beast called?|a cow|1|Nature|text|
What is a male sheep called?|a ram|2|Nature|text|
What is a female sheep called?|a ewe|2|Nature|text|
What is a young frog called?|a tadpole|1|Nature|text|
What is a group of whales called?|a pod|3|Nature|text|
What is a group of elephants called?|a herd|2|Nature|text|
What is the only mammal capable of true sustained flight?|the bat|2|Nature|text|
What is the fastest bird in level flight, by common quiz answer?|the common swift|6|Nature|text|Peregrine is faster in a dive.
What animal is the giant panda?|a bear|2|Nature|text|
What bamboo-eating bear lives in China?|the giant panda / panda|1|Nature|text|
What striped big cat is the national animal of India?|the tiger|2|Nature|text|
What is the largest type of penguin?|the emperor penguin|3|Nature|text|
What is the only egg-laying mammal in Australia, by famous example?|the platypus|2|Nature|text|
What pouched mammal is a symbol of Australia?|the kangaroo|1|Nature|text|
What tree produces acorns?|the oak|1|Nature|text|
What tree produces maple syrup?|the maple|2|Nature|text|
What part of the plant conducts water from roots?|the stem / xylem|3|Nature|text|
What gas do plants absorb for photosynthesis?|carbon dioxide|2|Nature|text|
What is the world's tallest type of tree?|the coast redwood / redwood|4|Nature|text|
What ocean animal has eight arms?|the octopus|1|Nature|text|
What sea creature has five arms and can regenerate them?|the starfish / sea star|2|Nature|text|
What is the largest species of shark?|the whale shark|3|Nature|text|
What fish is Nemo in the film?|a clownfish|2|Nature|text|
What big cat cannot roar, among lions, tigers, and the rest?|the cheetah|5|Nature|text|It purrs.
What insect produces honey?|the bee|1|Nature|text|
What is a caterpillar the larva of?|a butterfly or moth|2|Nature|text|
What is the study of plants called?|botany|3|Nature|text|
What is the frozen layer of soil found in Arctic regions called?|permafrost|6|Nature|text|
What is the ring of coral around a lagoon called?|an atoll|5|Nature|text|
What is the world's largest land carnivore?|the polar bear|2|Nature|text|
What snake is famous for shaking its tail as a warning?|the rattlesnake|2|Nature|text|
What is the only continent with no native wild bees?|Antarctica|4|Nature|text|
What bird cannot fly and lives in Antarctica?|the penguin|1|Nature|text|
What is the largest reptile alive today?|the saltwater crocodile|4|Nature|text|
What is the longest venomous snake in the world?|the king cobra|4|Nature|text|
What mammal lives in the sea and is often called a cow of the sea?|the manatee / dugong|4|Nature|text|
What is the usual colour of a flamingo, from its diet?|pink|1|Nature|text|
What season do leaves often fall in temperate climates?|autumn / fall|1|Nature|text|
What is the process of a caterpillar becoming a butterfly called?|metamorphosis|3|Nature|text|
What is the driest non-polar desert often named in quizzes?|the Atacama|6|Nature|text|In Chile.
What mountain range runs along the west of South America?|the Andes|2|Nature|text|
What river runs through the Grand Canyon?|the Colorado|3|Nature|text|
What waterfall lies on the border of Zambia and Zimbabwe?|Victoria Falls|3|Nature|place|
What sea creature has a hard shell and claws?|a crab|1|Nature|text|
What is the largest rodent in the world?|the capybara|4|Nature|text|
# Food & Drink
What main ingredient is in bread besides water?|flour|1|Food & Drink|text|
What leavening gas makes bread rise, traditionally from yeast?|carbon dioxide|4|Food & Drink|text|
What is yeast used for in baking?|making dough rise|2|Food & Drink|text|
What is the main ingredient of pesto, besides oil?|basil|2|Food & Drink|text|
What nut is pesto traditionally made with?|pine nuts|3|Food & Drink|text|
What country is the croissant most associated with today?|France|1|Food & Drink|place|
What country is pizza from, in its modern form?|Italy|1|Food & Drink|place|
What country is pasta most associated with?|Italy|1|Food & Drink|place|
What country is vodka traditionally associated with?|Russia / Poland|3|Food & Drink|place|Both claim it; either is accepted.
What country is sauerkraut most associated with?|Germany|2|Food & Drink|place|
What country is wiener schnitzel from?|Austria|3|Food & Drink|place|
What country is pad thai from?|Thailand|2|Food & Drink|place|
What country is pho from?|Vietnam|2|Food & Drink|place|
What country is tagine cooking from?|Morocco|3|Food & Drink|place|
What grain is beer made from?|barley|2|Food & Drink|text|
What grain is whiskey often made from?|barley|3|Food & Drink|text|
What is the main ingredient of whisky besides grain?|water|2|Food & Drink|text|
What fruit is cider usually made from?|apples|1|Food & Drink|text|
What fruit is wine usually made from?|grapes|1|Food & Drink|text|
What is the Italian word for a starter, often used in English?|antipasto|4|Food & Drink|text|
What is the Italian word for a main course?|secondo|5|Food & Drink|text|
What is sushi rice seasoned with, besides vinegar?|sugar and salt|4|Food & Drink|text|
What is wasabi often served with?|sushi / sashimi|2|Food & Drink|text|
What is the Mexican flatbread used for tacos?|a tortilla|2|Food & Drink|text|
What bean is used in baked beans and chilli?|the haricot / navy bean|4|Food & Drink|text|
What is the main ingredient of guacamole?|avocado|1|Food & Drink|text|
What is the main ingredient of hummus besides tahini?|chickpeas|1|Food & Drink|text|
What is tahini made from?|sesame seeds|3|Food & Drink|text|
What is the base of a traditional Irish stew, besides lamb?|potatoes|2|Food & Drink|text|
What fish is used in traditional fish and chips?|cod / haddock|2|Food & Drink|text|Either is accepted.
What sauce is served with a full English breakfast, on the side?|tomato ketchup / brown sauce|3|Food & Drink|text|HP is brown sauce.
What is black pudding made from, in the British sense?|blood|4|Food & Drink|text|Usually pork blood.
What is the Scottish soup often made with chicken and leeks?|cock-a-leekie|6|Food & Drink|text|
What herb is in a classic mojito besides mint?|none, mint is the herb|5|Food & Drink|text|Lime and sugar are not herbs.
What citrus is in a gin and tonic?|lime or lemon|2|Food & Drink|text|Either wedge is accepted.
What is the French name for a stew of meat and vegetables?|boeuf bourguignon / casserole|4|Food & Drink|text|Many stews count.
What is the Italian coffee with steamed milk?|cappuccino|1|Food & Drink|text|
What is the Italian coffee with a small amount of milk?|macchiato|3|Food & Drink|text|
What is espresso topped with hot water called?|an americano|2|Food & Drink|text|
What is the layered coffee and milk drink from Ireland?|Irish coffee|3|Food & Drink|text|
What is champagne legally only called if from which region?|Champagne|2|Food & Drink|place|In France.
What cheese is traditionally in a Greek salad?|feta|2|Food & Drink|text|
What cheese has blue veins?|Stilton / Roquefort / Gorgonzola|3|Food & Drink|text|Any blue cheese.
What is the main ingredient of a quiche Lorraine?|eggs and cream / custard|3|Food & Drink|text|
What pastry is used for profiteroles?|choux|5|Food & Drink|text|
What is the spice that colours curry yellow?|turmeric|3|Food & Drink|text|
What is the hottest chilli often named in shops?|the Carolina Reaper / habanero|5|Food & Drink|text|Either very hot chilli is fair.
What nut is Nutella made with?|hazelnuts|2|Food & Drink|text|
What is the Italian cured ham often served with melon?|prosciutto|3|Food & Drink|text|
What is the Mexican sauce of chocolate and chilli called?|mole|5|Food & Drink|text|
# Art
In which city is the Louvre Museum?|Paris|1|Art|place|
In which city is the Uffizi Gallery?|Florence|3|Art|place|
In which city is the Rijksmuseum?|Amsterdam|3|Art|place|
In which city is the Prado Museum?|Madrid|3|Art|place|
In which city is the Tate Modern?|London|2|Art|place|
In which city is the Guggenheim Museum's famous spiral building?|New York|3|Art|place|
What is the famous glass pyramid outside the Louvre made of?|glass and metal|4|Art|text|Designed by I. M. Pei.
What art movement is Claude Monet associated with?|Impressionism|2|Art|text|
What art movement is Salvador Dalí associated with?|Surrealism|2|Art|text|
What art movement is Andy Warhol associated with?|Pop Art|2|Art|text|
What art movement is Pablo Picasso a leading figure of, with Georges Braque?|Cubism|3|Art|text|
What nationality was Vincent van Gogh?|Dutch|2|Art|place|
What nationality was Claude Monet?|French|2|Art|place|
What nationality was Michelangelo?|Italian|2|Art|place|
What nationality was Rembrandt?|Dutch|3|Art|place|
What is the name of the chapel whose ceiling Michelangelo painted in Rome?|the Sistine Chapel|2|Art|place|
What famous statue by Michelangelo shows the biblical hero with a sling?|David|2|Art|text|
What is the name of da Vinci's portrait of a woman with an enigmatic smile?|the Mona Lisa|1|Art|text|
In which museum is the Mona Lisa usually displayed?|the Louvre|2|Art|place|
What is the name of Munch's painting of a figure on a bridge?|The Scream|2|Art|text|
What is the name of Wood's painting of a farmer and his daughter?|American Gothic|4|Art|text|
What is the name of Vermeer's painting of a girl with an earring?|Girl with a Pearl Earring|3|Art|text|
What primary colours are mixed to make purple on a painter's palette?|red and blue|2|Art|text|
What primary colours are mixed to make green?|blue and yellow|1|Art|text|
What primary colours are mixed to make orange?|red and yellow|1|Art|text|
What are the three primary colours in paint, not light?|red, yellow, and blue|2|Art|text|
What is a sculpture of a person's head and shoulders called?|a bust|3|Art|text|
What is a painting done on wet plaster called?|a fresco|4|Art|text|
What is the art of beautiful handwriting called?|calligraphy|3|Art|text|
What is the art of folding paper called?|origami|2|Art|text|
What Japanese art form uses coloured woodblock prints?|ukiyo-e|6|Art|text|
What is the term for a painting of a bowl of fruit?|a still life|3|Art|text|
What is the term for a painting of a person?|a portrait|1|Art|text|
What is the term for a painting of countryside?|a landscape|1|Art|text|
What material is a marble statue carved from?|marble|1|Art|text|
What tool does a painter apply paint with?|a brush|1|Art|text|
What sticky substance holds pigment in oil paint?|oil|3|Art|text|Linseed oil is typical.
What is the art museum on the Acropolis hill's slopes in Athens called, by nickname?|the Acropolis Museum|4|Art|place|
What colours are on the Dutch flag, from the hoist?|red, white, and blue|3|Art|text|Often confused with France.
What famous tower did Gustav Eiffel design?|the Eiffel Tower|1|Art|place|
What desert land-art spiral is on the shore of Great Salt Lake?|Spiral Jetty|7|Art|text|Robert Smithson.
What street artist's real name is often given as Robin Banks?|Banksy|2|Art|name|
What is the nickname of Rodin's bronze of a thinker?|The Thinker|1|Art|text|
What is the name of the huge statue in New York harbour?|the Statue of Liberty|1|Art|text|
What is the name of the ancient Greek temple on the Athenian Acropolis?|the Parthenon|2|Art|place|
What style of art uses dots of pure colour, as in Seurat?|Pointillism|5|Art|text|
What art period came before the Renaissance in Europe?|the Middle Ages / Medieval|4|Art|text|
What cathedral has flying buttresses and gargoyles in Paris?|Notre-Dame|2|Art|place|
What is the tubular sculpture in Chicago often called?|the Bean / Cloud Gate|3|Art|text|
What colour period is Picasso's early work of 1901–1904 often called?|the Blue Period|4|Art|text|
# Mathematics
What is 15 plus 27?|42|2|Mathematics|number|
What is 100 minus 37?|63|2|Mathematics|number|
What is 11 times 11?|121|2|Mathematics|number|
What is 144 divided by 12?|12|2|Mathematics|number|
What is the square root of 64?|8|2|Mathematics|number|
What is the square root of 81?|9|2|Mathematics|number|
What is 2 to the power of 3?|8|2|Mathematics|number|
What is 3 to the power of 3?|27|3|Mathematics|number|
How many sides does a triangle have?|3|1|Mathematics|number|
How many sides does a hexagon have?|6|1|Mathematics|number|
How many sides does an octagon have?|8|1|Mathematics|number|
How many sides does a pentagon have?|5|1|Mathematics|number|
What is the name of a shape with five sides?|a pentagon|1|Mathematics|text|
What is the sum of the angles in a triangle, in degrees?|180|3|Mathematics|number|
What is a straight line that touches a circle at one point called?|a tangent|5|Mathematics|text|
What is the distance around a circle called?|the circumference|3|Mathematics|text|
What is the ratio of a circle's circumference to its diameter called?|pi|2|Mathematics|text|The symbol π.
What is pi often rounded to, to two decimal places?|3.14|2|Mathematics|text|
What is the formula for the area of a rectangle?|length times width|2|Mathematics|text|
What is the formula for the area of a triangle, using base and height?|half base times height|4|Mathematics|text|
How many degrees are in a right angle?|90|1|Mathematics|number|
How many degrees are in a full turn?|360|2|Mathematics|number|
What is the name for a number with only two factors, 1 and itself?|a prime number|3|Mathematics|text|
What is the smallest prime number?|2|2|Mathematics|number|
What is the only even prime number?|2|2|Mathematics|number|
What is the average of 4, 6, and 8?|6|3|Mathematics|number|
What is 50 percent of 80?|40|2|Mathematics|number|
What is 25 percent of 200?|50|2|Mathematics|number|
What fraction is the same as one half?|2/4 / 50%|2|Mathematics|text|
How many pence are in one pound?|100|1|Mathematics|number|
How many cents are in one euro?|100|1|Mathematics|number|
How many cents are in one dollar?|100|1|Mathematics|number|
What is the next prime after 7?|11|3|Mathematics|number|
What is 0.5 as a fraction in simplest form?|1/2|2|Mathematics|text|
What is the long name for the number 10 to the power 9?|a billion|3|Mathematics|text|UK billion is 10^12 historically; 10^9 is the usual modern quiz sense.
What is the Roman numeral for 50?|L|2|Mathematics|short|
What is the Roman numeral for 500?|D|3|Mathematics|short|
What is the Roman numeral for 100?|C|2|Mathematics|short|
What is the Roman numeral for 5?|V|1|Mathematics|short|
How many faces does a cylinder have, counting flat ends?|3|4|Mathematics|number|Two circles and the curved side.
How many edges does a pyramid with a square base have?|8|4|Mathematics|number|
What is the term for two lines that never meet?|parallel|2|Mathematics|text|
What is the term for lines that meet at right angles?|perpendicular|3|Mathematics|text|
What is the top number in a fraction called?|the numerator|3|Mathematics|text|
What is the bottom number in a fraction called?|the denominator|3|Mathematics|text|
What is the term for the result of addition?|the sum|1|Mathematics|text|
What is the term for the result of subtraction?|the difference|2|Mathematics|text|
What is the term for the result of multiplication?|the product|3|Mathematics|text|
"""


def contribute(add):
    line_bank(add, BREADTH)