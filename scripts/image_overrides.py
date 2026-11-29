"""Verified Commons filenames where seed URLs 404 via Special:FilePath."""

# family -> Commons file title (without the File: prefix)
COMMONS_FILES: dict[str, str] = {
    # Art
    "img:art:the-persistence-of-memory": "The Persistence of Memory crop.jpg",
    "img:art:guernica": 'Mural del "Guernica" de Picasso.jpg',
    "img:art:where-do-we-come-from-what-are-we-where-are-we-going": (
        "Gauguin - Where Do We Come From? What Are We? Where Are We Going? (1897-98).jpg"
    ),
    "img:art:christina-s-world": "Christina's World.jpg",
    "img:art:campbell-s-soup-cans": "Campbells Soup Cans 2.jpg",
    "img:art:the-sleeping-gypsy": "Henri Rousseau - Sleeping Gypsy - Google Art Project.jpg",
    "img:art:the-fighting-temeraire": "The Fighting Temeraire, JMW Turner, National Gallery.jpg",
    "img:art:the-death-of-marat": "Jacques-Louis David - The Death of Marat - Google Cultural Institute.jpg",
    "img:art:las-hilanderas": "Diego Velázquez - The Spinners (Las Hilanderas) - WGA23018.jpg",
    "img:art:napoleon-crossing-the-alps": "Napoleon at the Great St. Bernard - Jacques-Louis David - Google Cultural Institute.jpg",
    "img:art:the-japanese-footbridge": "Claude Monet, The Japanese Footbridge, 1899, NGA 74796.jpg",
    "img:art:judith-slaying-holofernes": "Artemisia Gentileschi - Judith Beheading Holofernes - WGA8563.jpg",
    "img:art:supper-at-emmaus": "Supper at Emmaus-Caravaggio (1601).jpg",
    # People
    "img:person:marilyn-monroe": "Marilyn Monroe, 1953 (2).jpg",
    "img:person:martin-luther-king-jr": "Martin Luther King Jr., Washington, D.C. (1963-08-28) (retouched).jpg",
    "img:person:john-lennon": "John Lennon 1974.jpg",
    "img:person:rosa-parks": "Rosa Parks, Montgomery Alabama bus boycott, 1955 (28887577833).jpg",
    "img:person:ibn-sina": "Anonymous - Portrait of Avicenna - Google Art Project.jpg",
    "img:person:emmy-noether": "Noether J M 12040.png",
    "img:person:toussaint-louverture": "Toussaint Louverture par Girard.jpg",
    "img:person:zheng-he": "Zheng He.jpg",
    "img:person:hypatia": "Hypatia of Alexandria (bsma).png",
    # Landmarks
    "img:landmark:petra": "Al Khazneh, Petra, Jordan - Doorways of dazzle3d.JPG",
    "img:landmark:uluru": "Uluru (Ayers Rock) panorama.jpg",
    "img:landmark:hagia-sophia": "Hagia Sophia Mars 2013 02.jpg",
    "img:landmark:great-zimbabwe": "Great Zimbabwe Walls I.JPG",
    "img:landmark:lalibela": "Bet Giyorgis, Lalibela.jpg",
    "img:landmark:borobudur": "Borobudur-Nothwest-view.jpg",
    "img:landmark:meteora": "Meteora, Monasteries of Meteora - panoramio.jpg",
    "img:landmark:sacsayhuamán": "Sacsayhuamán, Cusco, Peru (9844334443).jpg",
    "img:landmark:göbekli-tepe": "Göbekli Tepe, Şanlıurfa 2023.jpg",
    "img:landmark:ellora-caves": "Kailasa temple, Ellora caves 2.jpg",
    "img:landmark:nan-madol": "Nan Madol - Nan Dowas.jpg",
    "img:landmark:derinkuyu": "Derinkuyu Underground City 9965.jpg",
    "img:landmark:rapa-nui-orongo": "Orongo Easter Island.jpg",
}