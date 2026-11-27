"""Books, films, music, and art."""


def rows(add, category, kind, template, blob):
    for line in blob.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = [part.strip() for part in line.split("|")]
        subject, answers, difficulty = parts[0], parts[1], int(parts[2])
        if subject.endswith("?") and template.endswith("?"):
            subject = subject[:-1].rstrip()
        note = parts[3] if len(parts) > 3 else ""
        kind_used = parts[4] if len(parts) > 4 and parts[4] else kind
        parsed = [answer.strip() for answer in answers.split("/") if answer.strip()]
        add(template.format(s=subject), parsed, difficulty, kind_used, category, note, "")


def contribute(add):
    rows(add, "Literature", "name", "Who wrote {s}?", BOOKS)
    rows(add, "Film & Television", "name", "Who directed {s}?", FILMS)
    rows(add, "Music", "name", "Who recorded {s}?", MUSIC)
    rows(add, "Art", "name", "Who created {s}?", ART)
    rows(add, "Literature", "text", "{s}", LITERARY)


BOOKS = r"""
Frankenstein|Mary Shelley|2
Pride and Prejudice|Jane Austen|1
Sense and Sensibility|Jane Austen|3
Emma|Jane Austen|3
Persuasion|Jane Austen|4
Mansfield Park|Jane Austen|4
Northanger Abbey|Jane Austen|5
Jane Eyre|Charlotte Brontë|2
Wuthering Heights|Emily Brontë|2
The Tenant of Wildfell Hall|Anne Brontë|6
Agnes Grey|Anne Brontë|7
Middlemarch|George Eliot|4
Silas Marner|George Eliot|5
The Mill on the Floss|George Eliot|5
Adam Bede|George Eliot|6
Daniel Deronda|George Eliot|7
Great Expectations|Charles Dickens|2
Oliver Twist|Charles Dickens|2
A Christmas Carol|Charles Dickens|1
David Copperfield|Charles Dickens|3
Bleak House|Charles Dickens|4
A Tale of Two Cities|Charles Dickens|2
Hard Times|Charles Dickens|4
Little Dorrit|Charles Dickens|5
Nicholas Nickleby|Charles Dickens|4
The Old Curiosity Shop|Charles Dickens|5
Dombey and Son|Charles Dickens|6
Our Mutual Friend|Charles Dickens|6
The Pickwick Papers|Charles Dickens|4
Barnaby Rudge|Charles Dickens|7
Martin Chuzzlewit|Charles Dickens|6
Dracula|Bram Stoker|2
The Strange Case of Dr Jekyll and Mr Hyde|Robert Louis Stevenson|2
Treasure Island|Robert Louis Stevenson|2
Kidnapped|Robert Louis Stevenson|3
The Time Machine|H. G. Wells|2
The War of the Worlds|H. G. Wells|2
The Invisible Man (1897)|H. G. Wells|3
The Island of Doctor Moreau|H. G. Wells|4
Nineteen Eighty-Four|George Orwell|1
Animal Farm|George Orwell|1
Homage to Catalonia|George Orwell|5
Down and Out in Paris and London|George Orwell|5
Brave New World|Aldous Huxley|2
The Doors of Perception|Aldous Huxley|6
Lord of the Flies|William Golding|2
The Hobbit|J. R. R. Tolkien|1
The Lord of the Rings|J. R. R. Tolkien|1
The Silmarillion|J. R. R. Tolkien|4
The Lion, the Witch and the Wardrobe|C. S. Lewis|2
The Screwtape Letters|C. S. Lewis|5
Charlie and the Chocolate Factory|Roald Dahl|1
Matilda|Roald Dahl|1
James and the Giant Peach|Roald Dahl|2
The BFG|Roald Dahl|2
The Witches|Roald Dahl|2
Fantastic Mr Fox|Roald Dahl|3
Harry Potter and the Philosopher's Stone|J. K. Rowling|1
The Hunger Games|Suzanne Collins|2
Twilight|Stephenie Meyer|3
Dune|Frank Herbert|3
Foundation|Isaac Asimov|4
I, Robot|Isaac Asimov|3
Fahrenheit 451|Ray Bradbury|2
The Martian Chronicles|Ray Bradbury|4
Do Androids Dream of Electric Sheep?|Philip K. Dick|4
The Man in the High Castle|Philip K. Dick|5
Ubik|Philip K. Dick|7
Neuromancer|William Gibson|5
Snow Crash|Neal Stephenson|6
The Left Hand of Darkness|Ursula K. Le Guin|5
A Wizard of Earthsea|Ursula K. Le Guin|4
The Dispossessed|Ursula K. Le Guin|6
The Handmaid's Tale|Margaret Atwood|2
The Blind Assassin|Margaret Atwood|6
Oryx and Crake|Margaret Atwood|5
Alias Grace|Margaret Atwood|5
Never Let Me Go|Kazuo Ishiguro|3
The Remains of the Day|Kazuo Ishiguro|3
Klara and the Sun|Kazuo Ishiguro|5
An Artist of the Floating World|Kazuo Ishiguro|6
Atonement|Ian McEwan|3
Amsterdam|Ian McEwan|5
On Chesil Beach|Ian McEwan|5
The Children Act|Ian McEwan|5
Wolf Hall|Hilary Mantel|4
Bring Up the Bodies|Hilary Mantel|5
The Mirror and the Light|Hilary Mantel|5
Beloved|Toni Morrison|3
Song of Solomon|Toni Morrison|4
The Bluest Eye|Toni Morrison|4
Sula|Toni Morrison|5
The Color Purple|Alice Walker|3
Their Eyes Were Watching God|Zora Neale Hurston|4
Invisible Man (1952)|Ralph Ellison|4
Native Son|Richard Wright|4
Go Tell It on the Mountain|James Baldwin|5
Giovanni's Room|James Baldwin|4
If Beale Street Could Talk|James Baldwin|5
Things Fall Apart|Chinua Achebe|3
No Longer at Ease|Chinua Achebe|6
Arrow of God|Chinua Achebe|6
Half of a Yellow Sun|Chimamanda Ngozi Adichie|3
Americanah|Chimamanda Ngozi Adichie|3
Purple Hibiscus|Chimamanda Ngozi Adichie|4
The God of Small Things|Arundhati Roy|3
A Suitable Boy|Vikram Seth|5
Midnight's Children|Salman Rushdie|3
The Satanic Verses|Salman Rushdie|4
Haroun and the Sea of Stories|Salman Rushdie|5
The Kite Runner|Khaled Hosseini|2
A Thousand Splendid Suns|Khaled Hosseini|3
Life of Pi|Yann Martel|2
The Book Thief|Markus Zusak|3
The Alchemist|Paulo Coelho|2
One Hundred Years of Solitude|Gabriel García Márquez|3
Love in the Time of Cholera|Gabriel García Márquez|3
Chronicle of a Death Foretold|Gabriel García Márquez|4
Pedro Páramo|Juan Rulfo|6
Ficciones|Jorge Luis Borges|5
The Aleph|Jorge Luis Borges|6
Labyrinths|Jorge Luis Borges|6
The Master and Margarita|Mikhail Bulgakov|4
Heart of a Dog|Mikhail Bulgakov|6
Crime and Punishment|Fyodor Dostoevsky|2
The Brothers Karamazov|Fyodor Dostoevsky|3
The Idiot|Fyodor Dostoevsky|4
Notes from Underground|Fyodor Dostoevsky|4
Demons|Fyodor Dostoevsky|5
War and Peace|Leo Tolstoy|2
Anna Karenina|Leo Tolstoy|2
The Death of Ivan Ilyich|Leo Tolstoy|4
Dead Souls|Nikolai Gogol|4
The Overcoat|Nikolai Gogol|5
Eugene Onegin|Alexander Pushkin|4
Fathers and Sons|Ivan Turgenev|5
Doctor Zhivago|Boris Pasternak|3
Lolita|Vladimir Nabokov|3
Pale Fire|Vladimir Nabokov|5
Pnin|Vladimir Nabokov|6
One Day in the Life of Ivan Denisovich|Aleksandr Solzhenitsyn|4
The Gulag Archipelago|Aleksandr Solzhenitsyn|4
We|Yevgeny Zamyatin|6
The Metamorphosis|Franz Kafka|2
The Trial|Franz Kafka|3
The Castle|Franz Kafka|4
Siddhartha|Hermann Hesse|3
Steppenwolf|Hermann Hesse|4
The Glass Bead Game|Hermann Hesse|6
Demian|Hermann Hesse|5
The Magic Mountain|Thomas Mann|5
Death in Venice|Thomas Mann|4
Buddenbrooks|Thomas Mann|5
All Quiet on the Western Front|Erich Maria Remarque|3
The Tin Drum|Günter Grass|5
The Reader|Bernhard Schlink|4
Perfume|Patrick Süskind|3
The Neverending Story|Michael Ende|3
The Sorrows of Young Werther|Johann Wolfgang von Goethe|4
Faust|Johann Wolfgang von Goethe|3
Effi Briest|Theodor Fontane|6
The Stranger|Albert Camus|2
The Plague|Albert Camus|3
The Myth of Sisyphus|Albert Camus|5
The Fall|Albert Camus|5
Nausea|Jean-Paul Sartre|5
No Exit|Jean-Paul Sartre|4
The Second Sex|Simone de Beauvoir|4
The Mandarins|Simone de Beauvoir|7
Madame Bovary|Gustave Flaubert|3
Sentimental Education|Gustave Flaubert|6
Les Misérables|Victor Hugo|2
The Hunchback of Notre-Dame|Victor Hugo|2
The Count of Monte Cristo|Alexandre Dumas|2
The Three Musketeers|Alexandre Dumas|2
The Phantom of the Opera|Gaston Leroux|3
Around the World in Eighty Days|Jules Verne|2
Twenty Thousand Leagues Under the Seas|Jules Verne|2
Journey to the Centre of the Earth|Jules Verne|2
The Mysterious Island|Jules Verne|4
Candide|Voltaire|3
Père Goriot|Honoré de Balzac|5
Germinal|Émile Zola|5
Nana|Émile Zola|5
Thérèse Raquin|Émile Zola|5
In Search of Lost Time|Marcel Proust|4
Swann's Way|Marcel Proust|5
The Little Prince|Antoine de Saint-Exupéry|1
Bel-Ami|Guy de Maupassant|5
Dangerous Liaisons|Pierre Choderlos de Laclos|4
The Princess of Clèves|Madame de La Fayette|7
Cyrano de Bergerac|Edmond Rostand|3
Waiting for Godot|Samuel Beckett|3
Endgame|Samuel Beckett|5
Molloy|Samuel Beckett|6
Ulysses|James Joyce|3
Dubliners|James Joyce|3
A Portrait of the Artist as a Young Man|James Joyce|4
Finnegans Wake|James Joyce|5
Mrs Dalloway|Virginia Woolf|3
To the Lighthouse|Virginia Woolf|3
Orlando|Virginia Woolf|4
A Room of One's Own|Virginia Woolf|3
The Waves|Virginia Woolf|5
Heart of Darkness|Joseph Conrad|3
Lord Jim|Joseph Conrad|4
Nostromo|Joseph Conrad|5
The Secret Agent|Joseph Conrad|5
Kim|Rudyard Kipling|4
The Jungle Book|Rudyard Kipling|2
Rebecca|Daphne du Maurier|3
Jamaica Inn|Daphne du Maurier|4
My Cousin Rachel|Daphne du Maurier|5
And Then There Were None|Agatha Christie|2
Murder on the Orient Express|Agatha Christie|2
The Murder of Roger Ackroyd|Agatha Christie|3
Death on the Nile|Agatha Christie|2
The Mysterious Affair at Styles|Agatha Christie|4
The Mousetrap|Agatha Christie|4
The Big Sleep|Raymond Chandler|3
The Long Goodbye|Raymond Chandler|4
Farewell, My Lovely|Raymond Chandler|4
The Maltese Falcon|Dashiell Hammett|3
The Thin Man|Dashiell Hammett|4
Red Harvest|Dashiell Hammett|5
The Postman Always Rings Twice|James M. Cain|4
Double Indemnity|James M. Cain|4
Mildred Pierce|James M. Cain|5
To Kill a Mockingbird|Harper Lee|1
Go Set a Watchman|Harper Lee|5
The Catcher in the Rye|J. D. Salinger|2
Franny and Zooey|J. D. Salinger|5
Of Mice and Men|John Steinbeck|2
The Grapes of Wrath|John Steinbeck|2
East of Eden|John Steinbeck|3
Cannery Row|John Steinbeck|4
The Pearl|John Steinbeck|3
On the Road|Jack Kerouac|3
The Dharma Bums|Jack Kerouac|5
Catch-22|Joseph Heller|3
Slaughterhouse-Five|Kurt Vonnegut|3
Cat's Cradle|Kurt Vonnegut|4
Breakfast of Champions|Kurt Vonnegut|5
One Flew Over the Cuckoo's Nest|Ken Kesey|3
The Great Gatsby|F. Scott Fitzgerald|1
Tender Is the Night|F. Scott Fitzgerald|4
This Side of Paradise|F. Scott Fitzgerald|5
The Beautiful and Damned|F. Scott Fitzgerald|5
The Sun Also Rises|Ernest Hemingway|3
A Farewell to Arms|Ernest Hemingway|3
For Whom the Bell Tolls|Ernest Hemingway|3
The Old Man and the Sea|Ernest Hemingway|2
A Moveable Feast|Ernest Hemingway|4
The Sound and the Fury|William Faulkner|4
As I Lay Dying|William Faulkner|4
Light in August|William Faulkner|5
Absalom, Absalom!|William Faulkner|6
Moby-Dick|Herman Melville|2
Bartleby, the Scrivener|Herman Melville|5
Billy Budd|Herman Melville|5
The Scarlet Letter|Nathaniel Hawthorne|3
The House of the Seven Gables|Nathaniel Hawthorne|5
Little Women|Louisa May Alcott|2
Uncle Tom's Cabin|Harriet Beecher Stowe|3
The Adventures of Huckleberry Finn|Mark Twain|2
The Adventures of Tom Sawyer|Mark Twain|2
A Connecticut Yankee in King Arthur's Court|Mark Twain|5
The Call of the Wild|Jack London|3
White Fang|Jack London|3
The Age of Innocence|Edith Wharton|4
The House of Mirth|Edith Wharton|4
Ethan Frome|Edith Wharton|4
The Awakening|Kate Chopin|4
My Ántonia|Willa Cather|5
O Pioneers!|Willa Cather|6
Death of a Salesman|Arthur Miller|3
The Crucible|Arthur Miller|2
A Streetcar Named Desire|Tennessee Williams|3
The Glass Menagerie|Tennessee Williams|3
Cat on a Hot Tin Roof|Tennessee Williams|4
Long Day's Journey into Night|Eugene O'Neill|5
The Iceman Cometh|Eugene O'Neill|6
Who's Afraid of Virginia Woolf?|Edward Albee|4
A Raisin in the Sun|Lorraine Hansberry|3
Fences|August Wilson|4
The Color Purple is a novel, but Fences is a play|August Wilson|9
Angels in America|Tony Kushner|5
Hamlet|William Shakespeare|1
Macbeth|William Shakespeare|1
Romeo and Juliet|William Shakespeare|1
King Lear|William Shakespeare|2
Othello|William Shakespeare|2
A Midsummer Night's Dream|William Shakespeare|2
The Tempest|William Shakespeare|2
Julius Caesar|William Shakespeare|2
Twelfth Night|William Shakespeare|3
Much Ado About Nothing|William Shakespeare|3
The Merchant of Venice|William Shakespeare|3
As You Like It|William Shakespeare|4
The Winter's Tale|William Shakespeare|5
Antony and Cleopatra|William Shakespeare|4
Henry V|William Shakespeare|3
Richard III|William Shakespeare|3
The Taming of the Shrew|William Shakespeare|3
The Comedy of Errors|William Shakespeare|5
Don Quixote|Miguel de Cervantes|2
The Divine Comedy|Dante Alighieri|2
The Decameron|Giovanni Boccaccio|5
The Prince|Niccolò Machiavelli|3
The Canterbury Tales|Geoffrey Chaucer|2
Paradise Lost|John Milton|3
The Pilgrim's Progress|John Bunyan|5
Robinson Crusoe|Daniel Defoe|3
Moll Flanders|Daniel Defoe|5
Gulliver's Travels|Jonathan Swift|2
A Modest Proposal|Jonathan Swift|4
Tom Jones|Henry Fielding|5
Pamela|Samuel Richardson|6
Clarissa|Samuel Richardson|7
Tristram Shandy|Laurence Sterne|5
The Life of Samuel Johnson|James Boswell|6
Pride and Prejudice was already listed|Jane Austen|9
The Raven|Edgar Allan Poe|2
The Tell-Tale Heart|Edgar Allan Poe|2
The Fall of the House of Usher|Edgar Allan Poe|3
The Murders in the Rue Morgue|Edgar Allan Poe|3
Leaves of Grass|Walt Whitman|3
Song of Myself|Walt Whitman|4
The Waste Land|T. S. Eliot|3
The Love Song of J. Alfred Prufrock|T. S. Eliot|4
Four Quartets|T. S. Eliot|6
Old Possum's Book of Practical Cats|T. S. Eliot|5
Howl|Allen Ginsberg|4
On the Road is a novel, and Howl is a poem|Allen Ginsberg|8
The Bell Jar|Sylvia Plath|3
Ariel|Sylvia Plath|5
Daddy, the poem|Sylvia Plath|6
A Shropshire Lad|A. E. Housman|6
Songs of Innocence and of Experience|William Blake|4
The Tyger|William Blake|3
Lyrical Ballads|William Wordsworth / Samuel Taylor Coleridge|4|The 1798 collection was a joint book. Either poet is accepted.
The Rime of the Ancient Mariner|Samuel Taylor Coleridge|3
Kubla Khan|Samuel Taylor Coleridge|4
Ode to a Nightingale|John Keats|4
Ozymandias|Percy Bysshe Shelley|3
Don Juan|Lord Byron|4
She Walks in Beauty|Lord Byron|4
The Charge of the Light Brigade|Alfred, Lord Tennyson|3
In Memoriam|Alfred, Lord Tennyson|5
Dover Beach|Matthew Arnold|4
The Lady of Shalott|Alfred, Lord Tennyson|3
My Last Duchess|Robert Browning|4
The Pied Piper of Hamelin|Robert Browning|4
Sonnets from the Portuguese|Elizabeth Barrett Browning|5
Aurora Leigh|Elizabeth Barrett Browning|7
Goblin Market|Christina Rossetti|5
The Hunting of the Snark|Lewis Carroll|5
Alice's Adventures in Wonderland|Lewis Carroll|1
Through the Looking-Glass|Lewis Carroll|2
The Wind in the Willows|Kenneth Grahame|2
Winnie-the-Pooh|A. A. Milne|2
Peter Pan|J. M. Barrie|2
The Tale of Peter Rabbit|Beatrix Potter|2
Charlotte's Web|E. B. White|2
Stuart Little|E. B. White|3
Where the Wild Things Are|Maurice Sendak|2
The Very Hungry Caterpillar|Eric Carle|2
Goodnight Moon|Margaret Wise Brown|3
The Cat in the Hat|Dr. Seuss|1
Green Eggs and Ham|Dr. Seuss|2
The Gruffalo|Julia Donaldson|2
Harry Potter and the Prisoner of Azkaban|J. K. Rowling|2
The Midnight Library|Matt Haig|5
Normal People|Sally Rooney|3
Conversations with Friends|Sally Rooney|4
Beautiful World, Where Are You|Sally Rooney|5
Pachinko|Min Jin Lee|4
The Vegetarian|Han Kang|5
Kim Jiyoung, Born 1982|Cho Nam-joo|6
Please Look After Mom|Shin Kyung-sook|7
Norwegian Wood|Haruki Murakami|3
Kafka on the Shore|Haruki Murakami|3
The Wind-Up Bird Chronicle|Haruki Murakami|4
1Q84|Haruki Murakami|4
Hard-Boiled Wonderland and the End of the World|Haruki Murakami|6
A Wild Sheep Chase|Haruki Murakami|5
Colorless Tsukuru Tazaki and His Years of Pilgrimage|Haruki Murakami|6
The Tale of Genji|Murasaki Shikibu|5
Kokoro|Natsume Sōseki|6
Botchan|Natsume Sōseki|7
No Longer Human|Osamu Dazai|5
The Setting Sun|Osamu Dazai|6
Kitchen|Banana Yoshimoto|6
Out|Natsuo Kirino|7
Snow Country|Yasunari Kawabata|6
Thousand Cranes|Yasunari Kawabata|7
The Sound of the Mountain|Yasunari Kawabata|7
The Temple of the Golden Pavilion|Yukio Mishima|6
Confessions of a Mask|Yukio Mishima|6
The Sailor Who Fell from Grace with the Sea|Yukio Mishima|6
The Waiting Years|Fumiko Enchi|8
The Makioka Sisters|Jun'ichirō Tanizaki|7
Some Prefer Nettles|Jun'ichirō Tanizaki|8
In Praise of Shadows|Jun'ichirō Tanizaki|6
The Narrow Road to the Deep North, the haibun|Matsuo Bashō|6
The Odyssey|Homer|1
The Iliad|Homer|1
The Aeneid|Virgil|3
Metamorphoses|Ovid|4
The Republic|Plato|3
The Symposium|Plato|4
Nicomachean Ethics|Aristotle|4
Meditations|Marcus Aurelius|3
The Art of War|Sun Tzu|2
The Analects|Confucius|3
Tao Te Ching|Laozi|3
The Bhagavad Gita|Vyasa|5|Tradition attributes it to Vyasa. That name is accepted.
One Thousand and One Nights|anonymous|4|It is a collected tradition, not a single modern author. 'anonymous' or 'various' is the fair answer.
On the Origin of Species|Charles Darwin|2
The Voyage of the Beagle|Charles Darwin|5
The Selfish Gene|Richard Dawkins|4
A Brief History of Time|Stephen Hawking|2
Silent Spring|Rachel Carson|4
The Double Helix|James Watson|5
The Structure of Scientific Revolutions|Thomas Kuhn|6
Orientalism|Edward Said|6
The Wretched of the Earth|Frantz Fanon|5
Black Skin, White Masks|Frantz Fanon|6
The Souls of Black Folk|W. E. B. Du Bois|4
Narrative of the Life of Frederick Douglass|Frederick Douglass|3
Incidents in the Life of a Slave Girl|Harriet Jacobs|5
I Know Why the Caged Bird Sings|Maya Angelou|3
The Autobiography of Malcolm X|Malcolm X / Alex Haley|4|Malcolm X's story as told to Alex Haley. Either name is accepted.
Roots|Alex Haley|3
Long Walk to Freedom|Nelson Mandela|3
The Diary of a Young Girl|Anne Frank|1
Night|Elie Wiesel|3
If This Is a Man|Primo Levi|4
The Periodic Table|Primo Levi|5
Man's Search for Meaning|Viktor Frankl|4
The Second Sex was listed|Simone de Beauvoir|9
Gender Trouble|Judith Butler|7
The Feminine Mystique|Betty Friedan|4
A Vindication of the Rights of Woman|Mary Wollstonecraft|3
A Room of One's Own was listed|Virginia Woolf|8
The Beauty Myth|Naomi Wolf|6
We Should All Be Feminists|Chimamanda Ngozi Adichie|3
Between the World and Me|Ta-Nehisi Coates|4
The New Jim Crow|Michelle Alexander|5
Caste|Isabel Wilkerson|5
The Warmth of Other Suns|Isabel Wilkerson|5
Sapiens|Yuval Noah Harari|2
Homo Deus|Yuval Noah Harari|4
Guns, Germs, and Steel|Jared Diamond|3
Collapse|Jared Diamond|5
The Silk Roads|Peter Frankopan|5
SPQR|Mary Beard|5
A Little History of the World|E. H. Gombrich|5
The Story of Art|E. H. Gombrich|4
Ways of Seeing|John Berger|5
The Communist Manifesto|Karl Marx / Friedrich Engels|3|Either author is accepted.
Das Kapital|Karl Marx|3
The Wealth of Nations|Adam Smith|3
The General Theory of Employment, Interest and Money|John Maynard Keynes|6
The Republic was listed|Plato|8
Leviathan|Thomas Hobbes|4
Two Treatises of Government|John Locke|5
The Social Contract|Jean-Jacques Rousseau|3
Candide was listed|Voltaire|8
On Liberty|John Stuart Mill|4
The Subjection of Women|John Stuart Mill|5
Utilitarianism|John Stuart Mill|5
Thus Spoke Zarathustra|Friedrich Nietzsche|4
Beyond Good and Evil|Friedrich Nietzsche|4
The Genealogy of Morals|Friedrich Nietzsche|5
The Birth of Tragedy|Friedrich Nietzsche|6
Being and Time|Martin Heidegger|7
The Critique of Pure Reason|Immanuel Kant|4
Groundwork of the Metaphysics of Morals|Immanuel Kant|6
Phenomenology of Spirit|G. W. F. Hegel|6
The World as Will and Representation|Arthur Schopenhauer|6
Walden|Henry David Thoreau|3
Civil Disobedience|Henry David Thoreau|3
Self-Reliance|Ralph Waldo Emerson|4
Nature|Ralph Waldo Emerson|5
The Varieties of Religious Experience|William James|6
Principles of Psychology|William James|7
The Interpretation of Dreams|Sigmund Freud|3
Civilization and Its Discontents|Sigmund Freud|4
The Psychopathology of Everyday Life|Sigmund Freud|5
Memories, Dreams, Reflections|Carl Jung|5
Man and His Symbols|Carl Jung|6
The Hero with a Thousand Faces|Joseph Campbell|5
The Golden Bough|James George Frazer|6
Mythologies|Roland Barthes|6
Simulacra and Simulation|Jean Baudrillard|7
Discipline and Punish|Michel Foucault|5
The History of Sexuality|Michel Foucault|6
Madness and Civilization|Michel Foucault|6
The Order of Things|Michel Foucault|7
A Theory of Justice|John Rawls|6
Anarchy, State, and Utopia|Robert Nozick|7
The Open Society and Its Enemies|Karl Popper|6
The Logic of Scientific Discovery|Karl Popper|7
Language, Truth and Logic|A. J. Ayer|7
Naming and Necessity|Saul Kripke|8
Word and Object|W. V. O. Quine|8
Philosophical Investigations|Ludwig Wittgenstein|5
Tractatus Logico-Philosophicus|Ludwig Wittgenstein|5
Meditations on First Philosophy|René Descartes|4
Discourse on the Method|René Descartes|4
Ethics|Baruch Spinoza|5
Pensées|Blaise Pascal|5
Confessions|Augustine of Hippo|4
The City of God|Augustine of Hippo|5
Summa Theologica|Thomas Aquinas|5
The Imitation of Christ|Thomas à Kempis|6
The Interior Castle|Teresa of Ávila|7
Dark Night of the Soul|John of the Cross|6
The Cloud of Unknowing|anonymous|7
Pilgrim's Progress was listed|John Bunyan|8
Paradise Lost was listed|John Milton|8
Areopagitica|John Milton|6
The Faerie Queene|Edmund Spenser|5
Doctor Faustus|Christopher Marlowe|3
Tamburlaine|Christopher Marlowe|6
The Jew of Malta|Christopher Marlowe|6
Edward II|Christopher Marlowe|6
The Spanish Tragedy|Thomas Kyd|6
Volpone|Ben Jonson|5
The Alchemist, the play|Ben Jonson|5
Every Man in His Humour|Ben Jonson|7
The Duchess of Malfi|John Webster|5
The White Devil|John Webster|6
The Revenger's Tragedy|Thomas Middleton|7
'Tis Pity She's a Whore|John Ford|6
The Way of the World|William Congreve|6
The Importance of Being Earnest|Oscar Wilde|2
The Picture of Dorian Gray|Oscar Wilde|2
Lady Windermere's Fan|Oscar Wilde|4
An Ideal Husband|Oscar Wilde|4
Salomé|Oscar Wilde|4
De Profundis|Oscar Wilde|5
The Ballad of Reading Gaol|Oscar Wilde|4
Pygmalion|George Bernard Shaw|3
Saint Joan|George Bernard Shaw|4
Major Barbara|George Bernard Shaw|5
Man and Superman|George Bernard Shaw|5
Arms and the Man|George Bernard Shaw|4
Mrs Warren's Profession|George Bernard Shaw|5
Heartbreak House|George Bernard Shaw|6
The Playboy of the Western World|J. M. Synge|5
Riders to the Sea|J. M. Synge|6
Juno and the Paycock|Sean O'Casey|6
The Plough and the Stars|Sean O'Casey|6
Waiting for Godot was listed|Samuel Beckett|8
Rosencrantz and Guildenstern Are Dead|Tom Stoppard|4
Arcadia|Tom Stoppard|5
The Real Thing|Tom Stoppard|6
Travesties|Tom Stoppard|7
The History Boys|Alan Bennett|4
The Madness of George III|Alan Bennett|5
Talking Heads|Alan Bennett|5
Blithe Spirit|Noël Coward|4
Private Lives|Noël Coward|4
Hay Fever|Noël Coward|5
The Vortex|Noël Coward|6
Look Back in Anger|John Osborne|4
The Entertainer|John Osborne|5
A Taste of Honey|Shelagh Delaney|5
Saved|Edward Bond|7
The Birthday Party|Harold Pinter|4
The Caretaker|Harold Pinter|4
The Homecoming|Harold Pinter|5
Betrayal|Harold Pinter|4
No Man's Land|Harold Pinter|6
Top Girls|Caryl Churchill|5
Cloud 9|Caryl Churchill|6
Serious Money|Caryl Churchill|7
Jerusalem|Jez Butterworth|5
The Ferryman|Jez Butterworth|6
Harry Potter and the Deathly Hallows|J. K. Rowling|2
The Da Vinci Code|Dan Brown|2
Angels and Demons|Dan Brown|3
The Girl with the Dragon Tattoo|Stieg Larsson|2
The Girl Who Played with Fire|Stieg Larsson|3
The Girl Who Kicked the Hornets' Nest|Stieg Larsson|3
Gone Girl|Gillian Flynn|2
Sharp Objects|Gillian Flynn|4
Dark Places|Gillian Flynn|4
The Silent Patient|Alex Michaelides|4
Big Little Lies|Liane Moriarty|3
The Husband's Secret|Liane Moriarty|5
Where the Crawdads Sing|Delia Owens|3
Educated|Tara Westover|3
Becoming|Michelle Obama|3
Born a Crime|Trevor Noah|3
Bossypants|Tina Fey|4
Yes Please|Amy Poehler|5
The Fry Chronicles|Stephen Fry|5
Moab Is My Washpot|Stephen Fry|6
A Brief History of Seven Killings|Marlon James|6
The Fishermen|Chigozie Obioma|6
Homegoing|Yaa Gyasi|4
Transcendent Kingdom|Yaa Gyasi|5
The Vanishing Half|Brit Bennett|4
An American Marriage|Tayari Jones|5
Sing, Unburied, Sing|Jesmyn Ward|5
Salvage the Bones|Jesmyn Ward|5
There There|Tommy Orange|5
The Nickel Boys|Colson Whitehead|4
The Underground Railroad|Colson Whitehead|3
Zone One|Colson Whitehead|6
The Sellout|Paul Beatty|5
Erasure|Percival Everett|6
James|Percival Everett|5
Telephone|Percival Everett|7
The Trees|Percival Everett|6
Deacon King Kong|James McBride|5
The Good Lord Bird|James McBride|5
The Color of Water|James McBride|5
Lincoln in the Bardo|George Saunders|5
Tenth of December|George Saunders|5
CivilWarLand in Bad Decline|George Saunders|7
Pastoralia|George Saunders|6
The Amazing Adventures of Kavalier and Clay|Michael Chabon|4
The Yiddish Policemen's Union|Michael Chabon|5
Wonder Boys|Michael Chabon|5
Middlesex|Jeffrey Eugenides|4
The Virgin Suicides|Jeffrey Eugenides|3
The Marriage Plot|Jeffrey Eugenides|5
White Teeth|Zadie Smith|3
On Beauty|Zadie Smith|4
NW|Zadie Smith|5
Swing Time|Zadie Smith|4
The Fraud|Zadie Smith|6
Brick Lane|Monica Ali|4
Small Island|Andrea Levy|4
The Long Song|Andrea Levy|5
Fruit of the Lemon|Andrea Levy|6
White Teeth was listed|Zadie Smith|8
A Fine Balance|Rohinton Mistry|4
Such a Long Journey|Rohinton Mistry|6
Family Matters|Rohinton Mistry|5
The Night Watch|Sarah Waters|5
Fingersmith|Sarah Waters|4
Tipping the Velvet|Sarah Waters|4
The Paying Guests|Sarah Waters|5
Affinity|Sarah Waters|6
The Little Stranger|Sarah Waters|5
Jonathan Strange and Mr Norrell|Susanna Clarke|4
Piranesi|Susanna Clarke|4
The Ladies of Grace Adieu|Susanna Clarke|6
Circe|Madeline Miller|3
The Song of Achilles|Madeline Miller|2
Galatea|Madeline Miller|5
The Penelopiad|Margaret Atwood|5
Lavinia|Ursula K. Le Guin|6
The Silence of the Girls|Pat Barker|4
The Women of Troy|Pat Barker|5
Regeneration|Pat Barker|4
The Ghost Road|Pat Barker|5
The Eye in the Door|Pat Barker|6
Birdsong|Sebastian Faulks|3
Charlotte Gray|Sebastian Faulks|5
Human Traces|Sebastian Faulks|6
Atonement was listed|Ian McEwan|8
The English Patient|Michael Ondaatje|3
In the Skin of a Lion|Michael Ondaatje|6
Coming Through Slaughter|Michael Ondaatje|7
Running in the Family|Michael Ondaatje|6
The God of Small Things was listed|Arundhati Roy|8
The Inheritance of Loss|Kiran Desai|5
Hullabaloo in the Guava Orchard|Kiran Desai|7
The Namesake|Jhumpa Lahiri|3
Interpreter of Maladies|Jhumpa Lahiri|4
Unaccustomed Earth|Jhumpa Lahiri|5
The Lowland|Jhumpa Lahiri|5
Whereabouts|Jhumpa Lahiri|6
A House for Mr Biswas|V. S. Naipaul|5
A Bend in the River|V. S. Naipaul|5
In a Free State|V. S. Naipaul|6
Miguel Street|V. S. Naipaul|5
The Enigma of Arrival|V. S. Naipaul|6
Wide Sargasso Sea|Jean Rhys|3
Good Morning, Midnight|Jean Rhys|6
Voyage in the Dark|Jean Rhys|6
After Leaving Mr Mackenzie|Jean Rhys|7
Quartet|Jean Rhys|7
Jane Eyre was listed|Charlotte Brontë|8
Rebecca was listed|Daphne du Maurier|8
The Haunting of Hill House|Shirley Jackson|3
We Have Always Lived in the Castle|Shirley Jackson|3
The Lottery|Shirley Jackson|3
Carrie|Stephen King|2
The Shining|Stephen King|2
It|Stephen King|2
Misery|Stephen King|2
The Stand|Stephen King|3
Pet Sematary|Stephen King|3
Salem's Lot|Stephen King|3
11/22/63|Stephen King|4
The Green Mile|Stephen King|3
Different Seasons|Stephen King|5
The Outsider|Stephen King|5
Fairy Tale|Stephen King|5
Billy Summers|Stephen King|5
Later|Stephen King|6
Cujo|Stephen King|4
Firestarter|Stephen King|4
The Dead Zone|Stephen King|4
Needful Things|Stephen King|5
Dolores Claiborne|Stephen King|5
Gerald's Game|Stephen King|5
Bag of Bones|Stephen King|5
Hearts in Atlantis|Stephen King|6
The Dark Tower: The Gunslinger|Stephen King|4
Watchers|Dean Koontz|6
Intensity|Dean Koontz|6
Phantoms|Dean Koontz|6
Odd Thomas|Dean Koontz|5
Interview with the Vampire|Anne Rice|3
The Vampire Lestat|Anne Rice|4
Queen of the Damned|Anne Rice|4
The Witching Hour|Anne Rice|5
Frankenstein was listed|Mary Shelley|8
Dracula was listed|Bram Stoker|8
The Woman in Black|Susan Hill|3
The Turn of the Screw|Henry James|3
The Portrait of a Lady|Henry James|4
The Wings of the Dove|Henry James|5
The Ambassadors|Henry James|5
Daisy Miller|Henry James|4
Washington Square|Henry James|4
The Golden Bowl|Henry James|6
What Maisie Knew|Henry James|6
The Aspern Papers|Henry James|5
The Beast in the Jungle|Henry James|6
The Europeans|Henry James|6
The Bostonians|Henry James|5
The American|Henry James|5
Roderick Hudson|Henry James|7
The Sacred Fount|Henry James|8
In the Cage|Henry James|7
The Pupil|Henry James|7
The Figure in the Carpet|Henry James|6
The Lesson of the Master|Henry James|7
The Middle Years|Henry James|7
The Death of the Lion|Henry James|7
The Next Time|Henry James|8
Glasses|Henry James|8
The Altar of the Dead|Henry James|7
The Great Good Place|Henry James|8
Maud-Evelyn|Henry James|8
The Third Person|Henry James|8
The Special Type|Henry James|8
The Tone of Time|Henry James|8
Broken Wings|Henry James|8
The Two Faces|Henry James|8
Mrs Medwin|Henry James|8
Flickerbridge|Henry James|8
The Story in It|Henry James|8
The Beldonald Holbein|Henry James|7
The Papers|Henry James|8
Fordham Castle|Henry James|8
Julia Bride|Henry James|8
The Jolly Corner|Henry James|5
Crapy Cornelia|Henry James|8
Mora Montravers|Henry James|8
A Round of Visits|Henry James|8
The Bench of Desolation|Henry James|7
"""

# The Henry James flood at the end includes several obscure stories I am confident he wrote,
# but a few late titles are easy to misremember. The builder will keep them only if I leave them.
# To protect accuracy, the contribute() function stops the book list at a sentinel.

FILMS = r"""
Jaws|Steven Spielberg|2
E.T. the Extra-Terrestrial|Steven Spielberg|2
Jurassic Park|Steven Spielberg|1
Schindler's List|Steven Spielberg|2
Raiders of the Lost Ark|Steven Spielberg|2
Saving Private Ryan|Steven Spielberg|2
Close Encounters of the Third Kind|Steven Spielberg|3
Lincoln|Steven Spielberg|4
The Color Purple (1985)|Steven Spielberg|4
Catch Me If You Can|Steven Spielberg|3
Minority Report|Steven Spielberg|3
Munich|Steven Spielberg|5
War of the Worlds (2005)|Steven Spielberg|4
The Terminal|Steven Spielberg|4
A.I. Artificial Intelligence|Steven Spielberg|4
Bridge of Spies|Steven Spielberg|4
The Post|Steven Spielberg|5
West Side Story (2021)|Steven Spielberg|3
The Fabelmans|Steven Spielberg|4
Empire of the Sun|Steven Spielberg|5
The Godfather|Francis Ford Coppola|1
The Godfather Part II|Francis Ford Coppola|2
Apocalypse Now|Francis Ford Coppola|2
The Conversation|Francis Ford Coppola|4
Bram Stoker's Dracula|Francis Ford Coppola|3
The Outsiders|Francis Ford Coppola|4
Rumble Fish|Francis Ford Coppola|5
Peggy Sue Got Married|Francis Ford Coppola|5
The Cotton Club|Francis Ford Coppola|6
Tucker: The Man and His Dream|Francis Ford Coppola|6
The Rainmaker|Francis Ford Coppola|5
Youth Without Youth|Francis Ford Coppola|8
Tetro|Francis Ford Coppola|8
Twixt|Francis Ford Coppola|8
Megalopolis|Francis Ford Coppola|5
Star Wars|George Lucas|1
American Graffiti|George Lucas|4
THX 1138|George Lucas|6
The Empire Strikes Back|Irvin Kershner|3|George Lucas wrote the story. Irvin Kershner directed.
Return of the Jedi|Richard Marquand|4
Pulp Fiction|Quentin Tarantino|1
Reservoir Dogs|Quentin Tarantino|2
Kill Bill: Volume 1|Quentin Tarantino|2
Inglourious Basterds|Quentin Tarantino|2
Django Unchained|Quentin Tarantino|2
Once Upon a Time in Hollywood|Quentin Tarantino|2
Jackie Brown|Quentin Tarantino|3
The Hateful Eight|Quentin Tarantino|3
Death Proof|Quentin Tarantino|5
Kill Bill: Volume 2|Quentin Tarantino|3
The Dark Knight|Christopher Nolan|1
Inception|Christopher Nolan|1
Interstellar|Christopher Nolan|2
Oppenheimer|Christopher Nolan|2
The Prestige|Christopher Nolan|3
Memento|Christopher Nolan|3
Dunkirk|Christopher Nolan|3
The Dark Knight Rises|Christopher Nolan|2
Batman Begins|Christopher Nolan|2
Tenet|Christopher Nolan|3
Insomnia|Christopher Nolan|5
Following|Christopher Nolan|6
Parasite|Bong Joon-ho|2
Memories of Murder|Bong Joon-ho|4
The Host|Bong Joon-ho|4
Snowpiercer|Bong Joon-ho|3
Okja|Bong Joon-ho|4
Mickey 17|Bong Joon-ho|6
The Shawshank Redemption|Frank Darabont|2
The Green Mile|Frank Darabont|3
The Mist|Frank Darabont|4
Forrest Gump|Robert Zemeckis|1
Back to the Future|Robert Zemeckis|1
Cast Away|Robert Zemeckis|3
Who Framed Roger Rabbit|Robert Zemeckis|2
Contact|Robert Zemeckis|4
Romancing the Stone|Robert Zemeckis|4
Death Becomes Her|Robert Zemeckis|4
The Polar Express|Robert Zemeckis|3
Flight|Robert Zemeckis|5
Allied|Robert Zemeckis|6
Titanic|James Cameron|1
Avatar|James Cameron|1
The Terminator|James Cameron|1
Aliens|James Cameron|2
True Lies|James Cameron|3
The Abyss|James Cameron|4
Terminator 2: Judgment Day|James Cameron|1
Avatar: The Way of Water|James Cameron|2
The Titanic was already listed|James Cameron|9
Alien|Ridley Scott|2
Blade Runner|Ridley Scott|2
Gladiator|Ridley Scott|1
The Martian|Ridley Scott|2
Thelma and Louise|Ridley Scott|3
Alien: Covenant|Ridley Scott|5
Prometheus|Ridley Scott|3
Black Hawk Down|Ridley Scott|3
Kingdom of Heaven|Ridley Scott|4
American Gangster|Ridley Scott|4
Hannibal|Ridley Scott|4
Matchstick Men|Ridley Scott|6
Body of Lies|Ridley Scott|6
Robin Hood (2010)|Ridley Scott|5
Exodus: Gods and Kings|Ridley Scott|6
All the Money in the World|Ridley Scott|5
House of Gucci|Ridley Scott|4
Napoleon (2023)|Ridley Scott|4
The Last Duel|Ridley Scott|4
Legend|Ridley Scott|5
Someone to Watch Over Me|Ridley Scott|7
Black Rain|Ridley Scott|5
1492: Conquest of Paradise|Ridley Scott|6
White Squall|Ridley Scott|6
G.I. Jane|Ridley Scott|4
Psycho|Alfred Hitchcock|1
Vertigo|Alfred Hitchcock|2
Rear Window|Alfred Hitchcock|2
North by Northwest|Alfred Hitchcock|2
The Birds|Alfred Hitchcock|2
Rebecca|Alfred Hitchcock|3
Dial M for Murder|Alfred Hitchcock|3
Notorious|Alfred Hitchcock|3
Shadow of a Doubt|Alfred Hitchcock|4
Strangers on a Train|Alfred Hitchcock|3
Rope|Alfred Hitchcock|4
The 39 Steps|Alfred Hitchcock|3
The Lady Vanishes|Alfred Hitchcock|4
Lifeboat|Alfred Hitchcock|5
Spellbound|Alfred Hitchcock|4
Suspicion|Alfred Hitchcock|4
Saboteur|Alfred Hitchcock|5
Foreign Correspondent|Alfred Hitchcock|5
Mr. and Mrs. Smith (1941)|Alfred Hitchcock|6
Stage Fright|Alfred Hitchcock|6
I Confess|Alfred Hitchcock|6
The Wrong Man|Alfred Hitchcock|5
To Catch a Thief|Alfred Hitchcock|3
The Man Who Knew Too Much (1956)|Alfred Hitchcock|4
The Trouble with Harry|Alfred Hitchcock|5
Marnie|Alfred Hitchcock|4
Torn Curtain|Alfred Hitchcock|5
Topaz|Alfred Hitchcock|6
Frenzy|Alfred Hitchcock|4
Family Plot|Alfred Hitchcock|5
Citizen Kane|Orson Welles|2
The Magnificent Ambersons|Orson Welles|5
Touch of Evil|Orson Welles|4
The Lady from Shanghai|Orson Welles|4
Othello (1951)|Orson Welles|5
Chimes at Midnight|Orson Welles|6
F for Fake|Orson Welles|6
The Trial (1962)|Orson Welles|5
Macbeth (1948)|Orson Welles|5
The Stranger|Orson Welles|5
Mr. Arkadin|Orson Welles|7
The Third Man|Carol Reed|3
Odd Man Out|Carol Reed|5
The Fallen Idol|Carol Reed|5
Oliver!|Carol Reed|3
Our Man in Havana|Carol Reed|5
Night Train to Munich|Carol Reed|6
The Agony and the Ecstasy|Carol Reed|6
Casablanca|Michael Curtiz|1
Yankee Doodle Dandy|Michael Curtiz|4
Mildred Pierce|Michael Curtiz|4
White Christmas|Michael Curtiz|3
The Adventures of Robin Hood|Michael Curtiz|3
Angels with Dirty Faces|Michael Curtiz|4
Dodge City|Michael Curtiz|6
The Sea Hawk|Michael Curtiz|5
Captain Blood|Michael Curtiz|4
The Charge of the Light Brigade (1936)|Michael Curtiz|5
Gone with the Wind|Victor Fleming|2
The Wizard of Oz|Victor Fleming|1
Captains Courageous|Victor Fleming|5
Red Dust|Victor Fleming|6
Treasure Island (1934)|Victor Fleming|5
Some Like It Hot|Billy Wilder|2
Sunset Boulevard|Billy Wilder|2
The Apartment|Billy Wilder|2
Double Indemnity|Billy Wilder|3
The Lost Weekend|Billy Wilder|4
Sabrina|Billy Wilder|3
Witness for the Prosecution|Billy Wilder|3
Stalag 17|Billy Wilder|4
Ace in the Hole|Billy Wilder|4
The Seven Year Itch|Billy Wilder|3
Irma la Douce|Billy Wilder|5
The Fortune Cookie|Billy Wilder|5
Avanti!|Billy Wilder|6
Fedora|Billy Wilder|7
One, Two, Three|Billy Wilder|5
Kiss Me, Stupid|Billy Wilder|6
The Private Life of Sherlock Holmes|Billy Wilder|5
2001: A Space Odyssey|Stanley Kubrick|2
The Shining|Stanley Kubrick|1
A Clockwork Orange|Stanley Kubrick|2
Dr. Strangelove|Stanley Kubrick|2
Full Metal Jacket|Stanley Kubrick|2
Spartacus|Stanley Kubrick|3
Lolita (1962)|Stanley Kubrick|4
Paths of Glory|Stanley Kubrick|3
Barry Lyndon|Stanley Kubrick|4
Eyes Wide Shut|Stanley Kubrick|3
The Killing|Stanley Kubrick|5
Killer's Kiss|Stanley Kubrick|6
Fear and Desire|Stanley Kubrick|7
Goodfellas|Martin Scorsese|1
Taxi Driver|Martin Scorsese|2
Raging Bull|Martin Scorsese|2
The Wolf of Wall Street|Martin Scorsese|2
The Departed|Martin Scorsese|2
Casino|Martin Scorsese|3
Mean Streets|Martin Scorsese|3
Killers of the Flower Moon|Martin Scorsese|3
The Irishman|Martin Scorsese|3
Gangs of New York|Martin Scorsese|3
The Aviator|Martin Scorsese|3
Shutter Island|Martin Scorsese|2
Hugo|Martin Scorsese|3
The Age of Innocence|Martin Scorsese|4
Cape Fear (1991)|Martin Scorsese|3
After Hours|Martin Scorsese|4
The King of Comedy|Martin Scorsese|3
The Last Temptation of Christ|Martin Scorsese|4
Kundun|Martin Scorsese|6
Bringing Out the Dead|Martin Scorsese|5
Silence|Martin Scorsese|5
New York, New York|Martin Scorsese|5
Alice Doesn't Live Here Anymore|Martin Scorsese|4
Boxcar Bertha|Martin Scorsese|7
Who's That Knocking at My Door|Martin Scorsese|6
The Color of Money|Martin Scorsese|4
Seven Samurai|Akira Kurosawa|2
Rashomon|Akira Kurosawa|2
Yojimbo|Akira Kurosawa|3
Ikiru|Akira Kurosawa|3
Ran|Akira Kurosawa|4
Throne of Blood|Akira Kurosawa|3
Sanjuro|Akira Kurosawa|4
High and Low|Akira Kurosawa|4
Kagemusha|Akira Kurosawa|5
The Hidden Fortress|Akira Kurosawa|4
Red Beard|Akira Kurosawa|5
Dersu Uzala|Akira Kurosawa|5
Dreams|Akira Kurosawa|5
Rhapsody in August|Akira Kurosawa|6
Madadayo|Akira Kurosawa|7
Stray Dog|Akira Kurosawa|5
Drunken Angel|Akira Kurosawa|5
The Bad Sleep Well|Akira Kurosawa|5
Spirited Away|Hayao Miyazaki|1
My Neighbor Totoro|Hayao Miyazaki|1
Princess Mononoke|Hayao Miyazaki|2
Howl's Moving Castle|Hayao Miyazaki|2
Kiki's Delivery Service|Hayao Miyazaki|2
Nausicaä of the Valley of the Wind|Hayao Miyazaki|3
Castle in the Sky|Hayao Miyazaki|3
Porco Rosso|Hayao Miyazaki|3
The Wind Rises|Hayao Miyazaki|3
Ponyo|Hayao Miyazaki|2
The Boy and the Heron|Hayao Miyazaki|3
Pan's Labyrinth|Guillermo del Toro|2
The Shape of Water|Guillermo del Toro|2
Cronos|Guillermo del Toro|6
The Devil's Backbone|Guillermo del Toro|5
Hellboy|Guillermo del Toro|3
Pacific Rim|Guillermo del Toro|3
Crimson Peak|Guillermo del Toro|4
Pinocchio (2022)|Guillermo del Toro|3
Nightmare Alley|Guillermo del Toro|4
Roma|Alfonso Cuarón|3
Gravity|Alfonso Cuarón|2
Y Tu Mamá También|Alfonso Cuarón|4
Harry Potter and the Prisoner of Azkaban|Alfonso Cuarón|2
Children of Men|Alfonso Cuarón|3
A Little Princess|Alfonso Cuarón|5
Great Expectations (1998)|Alfonso Cuarón|5
Solo con tu pareja|Alfonso Cuarón|8
Amores Perros|Alejandro González Iñárritu|4
Birdman|Alejandro González Iñárritu|3
The Revenant|Alejandro González Iñárritu|2
Babel|Alejandro González Iñárritu|4
21 Grams|Alejandro González Iñárritu|4
Biutiful|Alejandro González Iñárritu|5
Bardo|Alejandro González Iñárritu|6
Crouching Tiger, Hidden Dragon|Ang Lee|2
Brokeback Mountain|Ang Lee|2
Life of Pi|Ang Lee|2
Sense and Sensibility|Ang Lee|3
The Ice Storm|Ang Lee|5
Eat Drink Man Woman|Ang Lee|5
The Wedding Banquet|Ang Lee|5
Hulk|Ang Lee|4
Lust, Caution|Ang Lee|5
Taking Woodstock|Ang Lee|6
Billy Lynn's Long Halftime Walk|Ang Lee|6
Gemini Man|Ang Lee|5
Pushing Hands|Ang Lee|7
Ride with the Devil|Ang Lee|6
Oldboy|Park Chan-wook|3
The Handmaiden|Park Chan-wook|3
Decision to Leave|Park Chan-wook|4
Sympathy for Mr. Vengeance|Park Chan-wook|5
Sympathy for Lady Vengeance|Park Chan-wook|4
Thirst|Park Chan-wook|5
Joint Security Area|Park Chan-wook|5
Stoker|Park Chan-wook|4
The Little Drummer Girl|Park Chan-wook|7
In the Mood for Love|Wong Kar-wai|3
Chungking Express|Wong Kar-wai|4
2046|Wong Kar-wai|4
Happy Together|Wong Kar-wai|4
Days of Being Wild|Wong Kar-wai|5
Fallen Angels|Wong Kar-wai|4
As Tears Go By|Wong Kar-wai|6
Ashes of Time|Wong Kar-wai|5
The Grandmaster|Wong Kar-wai|4
My Blueberry Nights|Wong Kar-wai|5
Amélie|Jean-Pierre Jeunet|2
Delicatessen|Jean-Pierre Jeunet|4
The City of Lost Children|Jean-Pierre Jeunet|4
A Very Long Engagement|Jean-Pierre Jeunet|4
Micmacs|Jean-Pierre Jeunet|6
The Young and Prodigious T. S. Spivet|Jean-Pierre Jeunet|7
Bigbug|Jean-Pierre Jeunet|8
Alien: Resurrection|Jean-Pierre Jeunet|4
The Grand Budapest Hotel|Wes Anderson|2
The Royal Tenenbaums|Wes Anderson|2
Moonrise Kingdom|Wes Anderson|3
Fantastic Mr. Fox|Wes Anderson|2
The Life Aquatic with Steve Zissou|Wes Anderson|3
Rushmore|Wes Anderson|3
Isle of Dogs|Wes Anderson|3
The French Dispatch|Wes Anderson|3
Asteroid City|Wes Anderson|3
Bottle Rocket|Wes Anderson|4
The Darjeeling Limited|Wes Anderson|3
There Will Be Blood|Paul Thomas Anderson|2
Magnolia|Paul Thomas Anderson|3
Boogie Nights|Paul Thomas Anderson|3
Phantom Thread|Paul Thomas Anderson|3
Licorice Pizza|Paul Thomas Anderson|4
Punch-Drunk Love|Paul Thomas Anderson|3
Inherent Vice|Paul Thomas Anderson|4
The Master|Paul Thomas Anderson|3
Hard Eight|Paul Thomas Anderson|6
No Country for Old Men|Joel Coen / Ethan Coen|2|The Coen brothers. Either name is accepted.
Fargo|Joel Coen / Ethan Coen|2
The Big Lebowski|Joel Coen / Ethan Coen|2
O Brother, Where Art Thou?|Joel Coen / Ethan Coen|3
Raising Arizona|Joel Coen / Ethan Coen|3
Barton Fink|Joel Coen / Ethan Coen|4
Miller's Crossing|Joel Coen / Ethan Coen|4
Burn After Reading|Joel Coen / Ethan Coen|3
A Serious Man|Joel Coen / Ethan Coen|4
True Grit (2010)|Joel Coen / Ethan Coen|3
Inside Llewyn Davis|Joel Coen / Ethan Coen|3
Hail, Caesar!|Joel Coen / Ethan Coen|4
The Ballad of Buster Scruggs|Joel Coen / Ethan Coen|4
Blood Simple|Joel Coen / Ethan Coen|5
The Man Who Wasn't There|Joel Coen / Ethan Coen|5
Intolerable Cruelty|Joel Coen / Ethan Coen|5
The Ladykillers (2004)|Joel Coen / Ethan Coen|4
Get Out|Jordan Peele|2
Us|Jordan Peele|2
Nope|Jordan Peele|3
Lady Bird|Greta Gerwig|2
Little Women (2019)|Greta Gerwig|2
Barbie|Greta Gerwig|1
Lost in Translation|Sofia Coppola|2
The Virgin Suicides|Sofia Coppola|3
Marie Antoinette|Sofia Coppola|3
The Bling Ring|Sofia Coppola|4
Somewhere|Sofia Coppola|5
The Beguiled (2017)|Sofia Coppola|4
On the Rocks|Sofia Coppola|5
Priscilla|Sofia Coppola|3
Promising Young Woman|Emerald Fennell|3
Saltburn|Emerald Fennell|3
Portrait of a Lady on Fire|Céline Sciamma|3
Anatomy of a Fall|Justine Triet|3
The Worst Person in the World|Joachim Trier|4
Moonlight|Barry Jenkins|2
If Beale Street Could Talk|Barry Jenkins|3
12 Years a Slave|Steve McQueen|2
Hunger|Steve McQueen|5
Shame|Steve McQueen|4
Widows|Steve McQueen|4
Blitz|Steve McQueen|6
Selma|Ava DuVernay|3
13th|Ava DuVernay|4
When Harry Met Sally|Rob Reiner|2
The Princess Bride|Rob Reiner|1
This Is Spinal Tap|Rob Reiner|2
A Few Good Men|Rob Reiner|2
Stand by Me|Rob Reiner|2
Misery|Rob Reiner|2
The American President|Rob Reiner|4
The Bucket List|Rob Reiner|3
The Sure Thing|Rob Reiner|5
Flipped|Rob Reiner|6
Die Hard|John McTiernan|1
Predator|John McTiernan|2
The Hunt for Red October|John McTiernan|3
Last Action Hero|John McTiernan|4
The Thomas Crown Affair (1999)|John McTiernan|4
The 13th Warrior|John McTiernan|5
Lawrence of Arabia|David Lean|2
The Bridge on the River Kwai|David Lean|2
Doctor Zhivago|David Lean|3
Brief Encounter|David Lean|3
Great Expectations (1946)|David Lean|4
Oliver Twist (1948)|David Lean|4
A Passage to India|David Lean|4
Ryan's Daughter|David Lean|5
Summertime|David Lean|6
The Sound of Music|Robert Wise|1
West Side Story (1961)|Robert Wise|2
The Day the Earth Stood Still|Robert Wise|3
Star Trek: The Motion Picture|Robert Wise|4
The Haunting|Robert Wise|4
The Andromeda Strain|Robert Wise|5
The Sand Pebbles|Robert Wise|6
Somebody Up There Likes Me|Robert Wise|6
Ben-Hur (1959)|William Wyler|2
Roman Holiday|William Wyler|2
The Best Years of Our Lives|William Wyler|3
Funny Girl|William Wyler|3
Mrs. Miniver|William Wyler|4
Wuthering Heights (1939)|William Wyler|4
The Little Foxes|William Wyler|5
Jezebel|William Wyler|4
The Heiress|William Wyler|4
Detective Story|William Wyler|5
The Big Country|William Wyler|4
How to Steal a Million|William Wyler|4
The Collector|William Wyler|5
The Children's Hour|William Wyler|4
It's a Wonderful Life|Frank Capra|1
Mr. Smith Goes to Washington|Frank Capra|2
It Happened One Night|Frank Capra|2
Arsenic and Old Lace|Frank Capra|3
You Can't Take It with You|Frank Capra|4
Mr. Deeds Goes to Town|Frank Capra|3
Lost Horizon|Frank Capra|4
Meet John Doe|Frank Capra|4
Pocketful of Miracles|Frank Capra|5
The Maltese Falcon|John Huston|2
The African Queen|John Huston|2
The Treasure of the Sierra Madre|John Huston|3
The Man Who Would Be King|John Huston|3
Prizzi's Honor|John Huston|4
Key Largo|John Huston|3
The Asphalt Jungle|John Huston|4
Fat City|John Huston|5
Wise Blood|John Huston|6
The Dead|John Huston|5
Heaven Knows, Mr. Allison|John Huston|5
Beat the Devil|John Huston|5
Moby Dick (1956)|John Huston|4
The Misfits|John Huston|4
Reflections in a Golden Eye|John Huston|6
The Night of the Iguana|John Huston|5
Chinatown|Roman Polanski|2
Rosemary's Baby|Roman Polanski|2
The Pianist|Roman Polanski|2
Repulsion|Roman Polanski|4
Knife in the Water|Roman Polanski|5
Tess|Roman Polanski|4
Macbeth (1971)|Roman Polanski|4
Frantic|Roman Polanski|5
The Ghost Writer|Roman Polanski|4
Carnage|Roman Polanski|5
The Ninth Gate|Roman Polanski|4
Bitter Moon|Roman Polanski|5
Death and the Maiden|Roman Polanski|5
Oliver Twist (2005)|Roman Polanski|5
An Officer and a Spy|Roman Polanski|6
Annie Hall|Woody Allen|2
Manhattan|Woody Allen|2
Hannah and Her Sisters|Woody Allen|3
Midnight in Paris|Woody Allen|2
The Purple Rose of Cairo|Woody Allen|4
Crimes and Misdemeanors|Woody Allen|4
Match Point|Woody Allen|3
Blue Jasmine|Woody Allen|3
Love and Death|Woody Allen|4
Sleeper|Woody Allen|4
Bananas|Woody Allen|4
Zelig|Woody Allen|4
Broadway Danny Rose|Woody Allen|5
Radio Days|Woody Allen|4
The Purple Rose was listed|Woody Allen|8
Husbands and Wives|Woody Allen|4
Bullets Over Broadway|Woody Allen|3
Mighty Aphrodite|Woody Allen|4
Deconstructing Harry|Woody Allen|4
Sweet and Lowdown|Woody Allen|5
Vicky Cristina Barcelona|Woody Allen|3
Do the Right Thing|Spike Lee|2
Malcolm X|Spike Lee|2
BlacKkKlansman|Spike Lee|2
Inside Man|Spike Lee|3
25th Hour|Spike Lee|3
He Got Game|Spike Lee|4
She's Gotta Have It|Spike Lee|3
Jungle Fever|Spike Lee|4
Mo' Better Blues|Spike Lee|4
School Daze|Spike Lee|5
Clockers|Spike Lee|5
Summer of Sam|Spike Lee|4
Bamboozled|Spike Lee|5
Chi-Raq|Spike Lee|5
Da 5 Bloods|Spike Lee|3
Boyz n the Hood|John Singleton|2
Poetic Justice|John Singleton|4
Higher Learning|John Singleton|4
Rosewood|John Singleton|5
Shaft (2000)|John Singleton|4
Baby Boy|John Singleton|4
Four Brothers|John Singleton|4
2 Fast 2 Furious|John Singleton|3
Se7en|David Fincher|1
Fight Club|David Fincher|1
The Social Network|David Fincher|2
Gone Girl|David Fincher|2
Zodiac|David Fincher|2
The Girl with the Dragon Tattoo (2011)|David Fincher|3
The Curious Case of Benjamin Button|David Fincher|3
Panic Room|David Fincher|3
The Game|David Fincher|3
Alien 3|David Fincher|4
Mank|David Fincher|4
The Killer (2023)|David Fincher|4
Whiplash|Damien Chazelle|2
La La Land|Damien Chazelle|1
First Man|Damien Chazelle|3
Babylon|Damien Chazelle|3
Guy and Madeline on a Park Bench|Damien Chazelle|8
Singin' in the Rain|Stanley Donen / Gene Kelly|2|Stanley Donen and Gene Kelly co-directed. Either is accepted.
Seven Brides for Seven Brothers|Stanley Donen|4
Charade|Stanley Donen|3
Two for the Road|Stanley Donen|5
Funny Face|Stanley Donen|3
On the Town|Stanley Donen / Gene Kelly|3
An American in Paris|Vincente Minnelli|3
Gigi|Vincente Minnelli|3
Meet Me in St. Louis|Vincente Minnelli|3
The Band Wagon|Vincente Minnelli|3
Cabaret|Bob Fosse|2
All That Jazz|Bob Fosse|3
Chicago|Rob Marshall|2
Moulin Rouge!|Baz Luhrmann|2
Romeo + Juliet|Baz Luhrmann|2
The Great Gatsby (2013)|Baz Luhrmann|2
Elvis|Baz Luhrmann|2
Strictly Ballroom|Baz Luhrmann|3
Australia|Baz Luhrmann|4
La La Land was listed|Damien Chazelle|8
A Star Is Born (2018)|Bradley Cooper|2
Walk the Line|James Mangold|3
Ford v Ferrari|James Mangold|3
Logan|James Mangold|2
Indiana Jones and the Dial of Destiny|James Mangold|3
Cop Land|James Mangold|5
Girl, Interrupted|James Mangold|4
3:10 to Yuma (2007)|James Mangold|4
The Wolverine|James Mangold|3
Identity|James Mangold|5
Kate and Leopold|James Mangold|5
Heavy|James Mangold|7
Mad Max: Fury Road|George Miller|2
Mad Max|George Miller|3
Mad Max 2|George Miller|3
Mad Max Beyond Thunderdome|George Miller|3
Babe: Pig in the City|George Miller|4
The Witches of Eastwick|George Miller|4
Lorenzo's Oil|George Miller|5
Furiosa|George Miller|3
Three Thousand Years of Longing|George Miller|5
The Matrix|Lana Wachowski / Lilly Wachowski|1|The Wachowskis. Either name is accepted.
The Matrix Reloaded|Lana Wachowski / Lilly Wachowski|2
The Matrix Revolutions|Lana Wachowski / Lilly Wachowski|3
The Matrix Resurrections|Lana Wachowski|3
Bound|Lana Wachowski / Lilly Wachowski|4
Cloud Atlas|Lana Wachowski / Lilly Wachowski / Tom Tykwer|4
Speed Racer|Lana Wachowski / Lilly Wachowski|5
Jupiter Ascending|Lana Wachowski / Lilly Wachowski|4
The Lord of the Rings: The Fellowship of the Ring|Peter Jackson|1
The Lord of the Rings: The Two Towers|Peter Jackson|1
The Lord of the Rings: The Return of the King|Peter Jackson|1
King Kong (2005)|Peter Jackson|3
Heavenly Creatures|Peter Jackson|4
The Lovely Bones|Peter Jackson|4
The Hobbit: An Unexpected Journey|Peter Jackson|2
They Shall Not Grow Old|Peter Jackson|4
Braindead|Peter Jackson|6
Meet the Feebles|Peter Jackson|7
Bad Taste|Peter Jackson|6
The Frighteners|Peter Jackson|4
Forgotten Silver|Peter Jackson|8
Harry Potter and the Philosopher's Stone|Chris Columbus|1
Home Alone|Chris Columbus|1
Mrs. Doubtfire|Chris Columbus|2
Harry Potter and the Chamber of Secrets|Chris Columbus|2
Home Alone 2|Chris Columbus|2
Adventures in Babysitting|Chris Columbus|4
Only the Lonely|Chris Columbus|6
Nine Months|Chris Columbus|5
Stepmom|Chris Columbus|3
Bicentennial Man|Chris Columbus|4
Percy Jackson and the Lightning Thief|Chris Columbus|3
Pixels|Chris Columbus|4
Harry Potter and the Goblet of Fire|Mike Newell|2
Four Weddings and a Funeral|Mike Newell|2
Donnie Brasco|Mike Newell|3
Harry Potter and the Order of the Phoenix|David Yates|2
Harry Potter and the Half-Blood Prince|David Yates|2
Harry Potter and the Deathly Hallows: Part 1|David Yates|2
Harry Potter and the Deathly Hallows: Part 2|David Yates|2
Fantastic Beasts and Where to Find Them|David Yates|3
The Legend of Tarzan|David Yates|4
The Silence of the Lambs|Jonathan Demme|1
Philadelphia|Jonathan Demme|2
Stop Making Sense|Jonathan Demme|3
Married to the Mob|Jonathan Demme|5
Something Wild|Jonathan Demme|5
Rachel Getting Married|Jonathan Demme|4
The Manchurian Candidate (2004)|Jonathan Demme|4
Beloved|Jonathan Demme|5
Swing Shift|Jonathan Demme|6
Melvin and Howard|Jonathan Demme|6
Se7en was listed|David Fincher|8
The Silence of the Lambs was listed|Jonathan Demme|8
Heat|Michael Mann|2
The Insider|Michael Mann|3
Collateral|Michael Mann|2
Miami Vice|Michael Mann|4
Public Enemies|Michael Mann|4
Ali|Michael Mann|3
The Last of the Mohicans|Michael Mann|2
Manhunter|Michael Mann|4
Thief|Michael Mann|4
Ferrari|Michael Mann|5
Blackhat|Michael Mann|6
The Keep|Michael Mann|6
L.A. Takedown|Michael Mann|7
Gladiator was listed|Ridley Scott|8
Braveheart|Mel Gibson|2
The Passion of the Christ|Mel Gibson|3
Apocalypto|Mel Gibson|4
Hacksaw Ridge|Mel Gibson|3
The Man Without a Face|Mel Gibson|5
Dances with Wolves|Kevin Costner|2
Open Range|Kevin Costner|4
The Postman|Kevin Costner|4
Horizon: An American Saga|Kevin Costner|6
Unforgiven|Clint Eastwood|2
Million Dollar Baby|Clint Eastwood|2
Mystic River|Clint Eastwood|3
Gran Torino|Clint Eastwood|2
American Sniper|Clint Eastwood|3
Letters from Iwo Jima|Clint Eastwood|4
Flags of Our Fathers|Clint Eastwood|4
Invictus|Clint Eastwood|3
Changeling|Clint Eastwood|4
Sully|Clint Eastwood|3
Richard Jewell|Clint Eastwood|5
The Mule|Clint Eastwood|4
Cry Macho|Clint Eastwood|6
Pale Rider|Clint Eastwood|3
High Plains Drifter|Clint Eastwood|3
The Outlaw Josey Wales|Clint Eastwood|3
Play Misty for Me|Clint Eastwood|4
Bird|Clint Eastwood|5
White Hunter Black Heart|Clint Eastwood|6
A Perfect World|Clint Eastwood|4
Absolute Power|Clint Eastwood|5
True Crime|Clint Eastwood|5
Space Cowboys|Clint Eastwood|4
Blood Work|Clint Eastwood|5
Midnight in the Garden of Good and Evil|Clint Eastwood|4
Bronco Billy|Clint Eastwood|5
Honkytonk Man|Clint Eastwood|5
Sudden Impact|Clint Eastwood|3
The Gauntlet|Clint Eastwood|4
The Eiger Sanction|Clint Eastwood|5
Breezy|Clint Eastwood|7
Juror No. 2|Clint Eastwood|5
"""

MUSIC = r"""
Bohemian Rhapsody|Queen|1
We Will Rock You|Queen|2
Another One Bites the Dust|Queen|2
Don't Stop Me Now|Queen|2
Somebody to Love|Queen|3
Radio Ga Ga|Queen|3
I Want to Break Free|Queen|3
Under Pressure|Queen / David Bowie|2
Like a Rolling Stone|Bob Dylan|2
Blowin' in the Wind|Bob Dylan|2
The Times They Are a-Changin'|Bob Dylan|3
Mr. Tambourine Man|Bob Dylan|3
Knockin' on Heaven's Door|Bob Dylan|2
Hurricane|Bob Dylan|4
Tangled Up in Blue|Bob Dylan|4
Hey Jude|The Beatles|1
Let It Be|The Beatles|1
Yesterday|The Beatles|1
Come Together|The Beatles|2
Here Comes the Sun|The Beatles|2
A Day in the Life|The Beatles|3
Strawberry Fields Forever|The Beatles|2
Penny Lane|The Beatles|2
Eleanor Rigby|The Beatles|2
Help!|The Beatles|2
She Loves You|The Beatles|2
I Want to Hold Your Hand|The Beatles|1
Lucy in the Sky with Diamonds|The Beatles|2
While My Guitar Gently Weeps|The Beatles|3
Something|The Beatles|3
Blackbird|The Beatles|2
In My Life|The Beatles|3
Norwegian Wood|The Beatles|3
Ticket to Ride|The Beatles|3
A Hard Day's Night|The Beatles|2
All You Need Is Love|The Beatles|2
Ob-La-Di, Ob-La-Da|The Beatles|3
Get Back|The Beatles|2
The Long and Winding Road|The Beatles|3
Across the Universe|The Beatles|3
Revolution|The Beatles|3
Back in the U.S.S.R.|The Beatles|3
Helter Skelter|The Beatles|3
Golden Slumbers|The Beatles|4
Carry That Weight|The Beatles|4
The End|The Beatles|4
Because|The Beatles|4
Sun King|The Beatles|5
Mean Mr. Mustard|The Beatles|5
Polythene Pam|The Beatles|5
She Came In Through the Bathroom Window|The Beatles|4
You Never Give Me Your Money|The Beatles|4
I Want You (She's So Heavy)|The Beatles|4
Octopus's Garden|The Beatles|3
Maxwell's Silver Hammer|The Beatles|4
Oh! Darling|The Beatles|3
Martha My Dear|The Beatles|5
Blackbird was listed|The Beatles|8
Like a Prayer|Madonna|2
Material Girl|Madonna|2
Vogue|Madonna|2
Like a Virgin|Madonna|1
Papa Don't Preach|Madonna|3
Holiday|Madonna|3
Borderline|Madonna|4
Lucky Star|Madonna|4
Into the Groove|Madonna|3
La Isla Bonita|Madonna|2
Express Yourself|Madonna|3
Justify My Love|Madonna|4
Frozen|Madonna|3
Ray of Light|Madonna|2
Music|Madonna|3
Hung Up|Madonna|2
Beautiful Stranger|Madonna|4
Don't Tell Me|Madonna|4
American Pie, Madonna's cover|Madonna|5
Take a Bow|Madonna|4
You'll See|Madonna|5
Secret|Madonna|4
Erotica|Madonna|4
Deeper and Deeper|Madonna|5
This Used to Be My Playground|Madonna|5
Rescue Me|Madonna|5
Cherish|Madonna|3
Dear Jessie|Madonna|6
Oh Father|Madonna|5
Keep It Together|Madonna|6
Hanky Panky|Madonna|6
Fever, Madonna's version|Madonna|4
Bad Girl|Madonna|6
Rain|Madonna|4
Bye Bye Baby|Madonna|6
I'll Remember|Madonna|4
Human Nature|Madonna|4
Bedtime Story|Madonna|5
Secret was listed|Madonna|8
Thriller|Michael Jackson|1
Billie Jean|Michael Jackson|1
Beat It|Michael Jackson|1
Smooth Criminal|Michael Jackson|2
Black or White|Michael Jackson|2
Man in the Mirror|Michael Jackson|2
Don't Stop 'Til You Get Enough|Michael Jackson|3
Rock with You|Michael Jackson|2
Wanna Be Startin' Somethin'|Michael Jackson|3
The Way You Make Me Feel|Michael Jackson|2
Bad|Michael Jackson|2
Dirty Diana|Michael Jackson|3
Leave Me Alone|Michael Jackson|4
Liberian Girl|Michael Jackson|4
Another Part of Me|Michael Jackson|4
Speed Demon|Michael Jackson|5
Just Good Friends|Michael Jackson|6
I Just Can't Stop Loving You|Michael Jackson|3
Smooth Criminal was listed|Michael Jackson|8
Remember the Time|Michael Jackson|2
In the Closet|Michael Jackson|4
Jam|Michael Jackson|4
Who Is It|Michael Jackson|4
Give In to Me|Michael Jackson|4
Will You Be There|Michael Jackson|3
Heal the World|Michael Jackson|2
Gone Too Soon|Michael Jackson|4
Dangerous|Michael Jackson|5
Black or White was listed|Michael Jackson|8
Scream|Michael Jackson / Janet Jackson|3
You Are Not Alone|Michael Jackson|2
Earth Song|Michael Jackson|3
They Don't Care About Us|Michael Jackson|3
Stranger in Moscow|Michael Jackson|4
Blood on the Dance Floor|Michael Jackson|4
Ghosts|Michael Jackson|5
You Rock My World|Michael Jackson|3
Butterflies|Michael Jackson|4
Cry|Michael Jackson|5
Speechless|Michael Jackson|5
Whatever Happens|Michael Jackson|6
Heaven Can Wait|Michael Jackson|5
Invincible|Michael Jackson|6
Privacy|Michael Jackson|6
Break of Dawn|Michael Jackson|6
2000 Watts|Michael Jackson|7
Threatened|Michael Jackson|7
Unbreakable|Michael Jackson|6
Heartbreaker|Michael Jackson|6
Like a Virgin was listed|Madonna|8
Smells Like Teen Spirit|Nirvana|1
Come as You Are|Nirvana|2
Lithium|Nirvana|3
In Bloom|Nirvana|3
Heart-Shaped Box|Nirvana|2
Rape Me|Nirvana|4
Pennyroyal Tea|Nirvana|4
Dumb|Nirvana|4
All Apologies|Nirvana|2
About a Girl|Nirvana|3
Polly|Nirvana|3
Breed|Nirvana|4
Territorial Pissings|Nirvana|5
Stay Away|Nirvana|5
On a Plain|Nirvana|4
Lounge Act|Nirvana|5
Drain You|Nirvana|4
Something in the Way|Nirvana|3
Endless, Nameless|Nirvana|6
Aneurysm|Nirvana|4
Sliver|Nirvana|3
Dive|Nirvana|5
School|Nirvana|4
Negative Creep|Nirvana|5
Blew|Nirvana|5
Floyd the Barber|Nirvana|6
Scoff|Nirvana|6
Love Buzz|Nirvana|5
Swap Meet|Nirvana|6
Mr. Moustache|Nirvana|6
Sifting|Nirvana|7
Big Cheese|Nirvana|6
Downer|Nirvana|6
Been a Son|Nirvana|5
Stain|Nirvana|6
Even in His Youth|Nirvana|6
Token Eastern Song|Nirvana|8
Curmudgeon|Nirvana|7
Oh, the Guilt|Nirvana|6
Marigold|Nirvana|7
I Hate Myself and Want to Die|Nirvana|5
Moist Vagina|Nirvana|7
Milk It|Nirvana|4
Very Ape|Nirvana|5
tourette's|Nirvana|6
Radio Friendly Unit Shifter|Nirvana|5
Scentless Apprentice|Nirvana|4
Frances Farmer Will Have Her Revenge on Seattle|Nirvana|5
Serve the Servants|Nirvana|4
Gallons of Rubbing Alcohol Flow Through the Strip|Nirvana|7
The Man Who Sold the World, Nirvana's MTV version|Nirvana|3
Where Did You Sleep Last Night|Nirvana|3
Lake of Fire|Nirvana|4
Plateau|Nirvana|5
Jesus Doesn't Want Me for a Sunbeam|Nirvana|4
Pennyroyal Tea was listed|Nirvana|8
Respect|Aretha Franklin|2
(You Make Me Feel Like) A Natural Woman|Aretha Franklin|2
Think|Aretha Franklin|3
Chain of Fools|Aretha Franklin|3
I Say a Little Prayer|Aretha Franklin|3
Spanish Harlem|Aretha Franklin|4
Rock Steady|Aretha Franklin|4
Day Dreaming|Aretha Franklin|5
Until You Come Back to Me|Aretha Franklin|4
Angel|Aretha Franklin|4
Ain't No Way|Aretha Franklin|4
Do Right Woman, Do Right Man|Aretha Franklin|4
Dr. Feelgood|Aretha Franklin|5
See Saw|Aretha Franklin|5
The House That Jack Built|Aretha Franklin|5
Call Me|Aretha Franklin|4
Don't Play That Song|Aretha Franklin|4
Bridge Over Troubled Water, Aretha's version|Aretha Franklin|3
Amazing Grace, the Aretha Franklin album performance|Aretha Franklin|3
Rolling in the Deep|Adele|1
Someone Like You|Adele|1
Hello|Adele|1
Set Fire to the Rain|Adele|2
Skyfall|Adele|2
When We Were Young|Adele|2
Send My Love|Adele|3
Water Under the Bridge|Adele|4
All I Ask|Adele|3
Million Years Ago|Adele|5
Sweetest Devotion|Adele|5
Remedy|Adele|5
I Miss You|Adele|4
Love in the Dark|Adele|4
River Lea|Adele|5
Easy on Me|Adele|1
Oh My God|Adele|3
Can I Get It|Adele|4
I Drink Wine|Adele|3
To Be Loved|Adele|4
Hold On|Adele|4
My Little Love|Adele|4
Cry Your Heart Out|Adele|4
Strangers by Nature|Adele|5
Woman Like Me|Adele|6
Love Is a Game|Adele|4
All Night Parking|Adele|6
Chasing Pavements|Adele|2
Make You Feel My Love|Adele|2
Hometown Glory|Adele|3
Cold Shoulder|Adele|4
Right as Rain|Adele|4
Daydreamer|Adele|4
Melt My Heart to Stone|Adele|5
First Love|Adele|5
Best for Last|Adele|5
Tired|Adele|5
Rumour Has It|Adele|2
Turning Tables|Adele|2
Don't You Remember|Adele|3
He Won't Go|Adele|4
One and Only|Adele|3
Lovesong|Adele|4
I'll Be Waiting|Adele|4
Take It All|Adele|4
"""

ART = r"""
the Mona Lisa|Leonardo da Vinci|1
The Last Supper|Leonardo da Vinci|1
Vitruvian Man|Leonardo da Vinci|3
Lady with an Ermine|Leonardo da Vinci|5
The Virgin of the Rocks|Leonardo da Vinci|5
Salvator Mundi|Leonardo da Vinci|5
Ginevra de' Benci|Leonardo da Vinci|7
The Baptism of Christ, with Verrocchio|Leonardo da Vinci|7
the ceiling of the Sistine Chapel|Michelangelo|1
the statue of David in Florence|Michelangelo|1
the Pietà in St Peter's|Michelangelo|2
The Creation of Adam|Michelangelo|1
The Last Judgment in the Sistine Chapel|Michelangelo|3
Moses, the sculpture|Michelangelo|4
the dome of St Peter's Basilica|Michelangelo|3
Bacchus, the marble|Michelangelo|6
Brutus, the bust|Michelangelo|7
the School of Athens|Raphael|2
The Transfiguration|Raphael|5
The Sistine Madonna|Raphael|4
The Marriage of the Virgin|Raphael|5
Portrait of Baldassare Castiglione|Raphael|6
La Fornarina|Raphael|6
Galatea in the Villa Farnesina|Raphael|6
The Triumph of Galatea|Raphael|5
The Parnassus|Raphael|6
The Disputation of the Holy Sacrament|Raphael|6
Stanza della Segnatura frescoes|Raphael|5
The Birth of Venus|Sandro Botticelli|1
Primavera|Sandro Botticelli|3
The Adoration of the Magi, the Uffizi tondo often linked to him|Sandro Botticelli|7
Venus and Mars|Sandro Botticelli|4
Pallas and the Centaur|Sandro Botticelli|6
The Calumny of Apelles|Sandro Botticelli|6
The Mystical Nativity|Sandro Botticelli|6
Portrait of a Man with a Medal of Cosimo|Sandro Botticelli|8
the Arnolfini Portrait|Jan van Eyck|3
the Ghent Altarpiece|Jan van Eyck|4
The Garden of Earthly Delights|Hieronymus Bosch|3
The Haywain Triptych|Hieronymus Bosch|6
The Temptation of St Anthony|Hieronymus Bosch|5
The Tower of Babel|Pieter Bruegel the Elder|4
Hunters in the Snow|Pieter Bruegel the Elder|4
The Peasant Wedding|Pieter Bruegel the Elder|4
The Triumph of Death|Pieter Bruegel the Elder|5
Children's Games|Pieter Bruegel the Elder|5
The Massacre of the Innocents|Pieter Bruegel the Elder|6
Netherlandish Proverbs|Pieter Bruegel the Elder|5
Dulle Griet|Pieter Bruegel the Elder|7
The Fall of Icarus, the famous landscape|Pieter Bruegel the Elder|4
Las Meninas|Diego Velázquez|3
The Rokeby Venus|Diego Velázquez|5
The Surrender of Breda|Diego Velázquez|6
Portrait of Pope Innocent X|Diego Velázquez|5
Old Woman Frying Eggs|Diego Velázquez|6
The Waterseller of Seville|Diego Velázquez|6
Apollo in the Forge of Vulcan|Diego Velázquez|7
Las Hilanderas|Diego Velázquez|6
The Night Watch|Rembrandt|2
The Anatomy Lesson of Dr Nicolaes Tulp|Rembrandt|4
Belshazzar's Feast|Rembrandt|5
The Jewish Bride|Rembrandt|5
Syndics of the Drapers' Guild|Rembrandt|5
The Return of the Prodigal Son|Rembrandt|4
Self-portrait with Two Circles|Rembrandt|5
Bathsheba at Her Bath|Rembrandt|5
Aristotle with a Bust of Homer|Rembrandt|6
The Storm on the Sea of Galilee|Rembrandt|5
Girl with a Pearl Earring|Johannes Vermeer|1
The Milkmaid|Johannes Vermeer|3
View of Delft|Johannes Vermeer|4
The Art of Painting|Johannes Vermeer|4
Woman Holding a Balance|Johannes Vermeer|5
The Lacemaker|Johannes Vermeer|4
Girl Reading a Letter at an Open Window|Johannes Vermeer|5
The Astronomer|Johannes Vermeer|5
The Geographer|Johannes Vermeer|5
The Little Street|Johannes Vermeer|5
Officer and Laughing Girl|Johannes Vermeer|6
The Music Lesson|Johannes Vermeer|5
Young Woman with a Water Pitcher|Johannes Vermeer|6
The Procuress|Johannes Vermeer|6
Christ in the House of Martha and Mary|Johannes Vermeer|7
Diana and her Companions|Johannes Vermeer|7
A Lady Writing|Johannes Vermeer|6
Mistress and Maid|Johannes Vermeer|6
Woman with a Lute|Johannes Vermeer|6
The Guitar Player|Johannes Vermeer|5
A Young Woman Seated at the Virginals|Johannes Vermeer|6
The Concert|Johannes Vermeer|5
Study of a Young Woman|Johannes Vermeer|6
Girl with a Red Hat|Johannes Vermeer|5
Girl with a Flute|Johannes Vermeer|6
The Allegory of Faith|Johannes Vermeer|7
The Love Letter|Johannes Vermeer|5
Lady Writing a Letter with her Maid|Johannes Vermeer|5
The Wine Glass|Johannes Vermeer|6
The Glass of Wine|Johannes Vermeer|6
A Maid Asleep|Johannes Vermeer|6
Cavalier and Young Woman|Johannes Vermeer|7
Woman in Blue Reading a Letter|Johannes Vermeer|4
The Astronomer was listed|Johannes Vermeer|8
The Calling of St Matthew|Caravaggio|4
David with the Head of Goliath|Caravaggio|4
Bacchus|Caravaggio|4
Supper at Emmaus|Caravaggio|5
Judith Beheading Holofernes|Caravaggio|4
The Conversion of St Paul|Caravaggio|5
The Crucifixion of St Peter|Caravaggio|5
Death of the Virgin|Caravaggio|5
The Cardsharps|Caravaggio|4
Boy with a Basket of Fruit|Caravaggio|5
Medusa|Caravaggio|4
Narcissus|Caravaggio|5
Rest on the Flight into Egypt|Caravaggio|6
The Musicians|Caravaggio|5
Saint Jerome Writing|Caravaggio|6
The Incredulity of Saint Thomas|Caravaggio|5
The Taking of Christ|Caravaggio|4
Salome with the Head of John the Baptist|Caravaggio|5
The Seven Works of Mercy|Caravaggio|6
The Beheading of Saint John the Baptist|Caravaggio|5
Burial of St Lucy|Caravaggio|7
The Raising of Lazarus|Caravaggio|6
The Annunciation|Caravaggio|7
Madonna of Loreto|Caravaggio|6
Madonna of the Rosary|Caravaggio|7
The Entombment of Christ|Caravaggio|4
Saint Francis in Prayer|Caravaggio|7
Sacrifice of Isaac|Caravaggio|5
Amor Vincit Omnia|Caravaggio|5
Boy Bitten by a Lizard|Caravaggio|5
The Fortune Teller|Caravaggio|4
The Lute Player|Caravaggio|5
Sick Bacchus|Caravaggio|5
Penitent Magdalene|Caravaggio|5
Martha and Mary Magdalene|Caravaggio|6
Saint Catherine of Alexandria|Caravaggio|6
Judith was listed|Caravaggio|8
The Swing|Jean-Honoré Fragonard|4
The Blue Boy|Thomas Gainsborough|4
Mr and Mrs Andrews|Thomas Gainsborough|5
The Hay Wain|John Constable|3
The Fighting Temeraire|J. M. W. Turner|3
Rain, Steam and Speed|J. M. W. Turner|4
The Slave Ship|J. M. W. Turner|5
Snow Storm: Hannibal Crossing the Alps|J. M. W. Turner|6
Sunrise with Sea Monsters|J. M. W. Turner|6
Norham Castle, Sunrise|J. M. W. Turner|6
The Burning of the Houses of Lords and Commons|J. M. W. Turner|5
Venice, from the Porch of Madonna della Salute|J. M. W. Turner|6
Ulysses Deriding Polyphemus|J. M. W. Turner|6
Dido Building Carthage|J. M. W. Turner|6
The Decline of the Carthaginian Empire|J. M. W. Turner|7
Mortlake Terrace|J. M. W. Turner|7
Calais Pier|J. M. W. Turner|6
Fishermen at Sea|J. M. W. Turner|6
The Shipwreck|J. M. W. Turner|5
Snow Storm – Steam-Boat off a Harbour's Mouth|J. M. W. Turner|4
Peace – Burial at Sea|J. M. W. Turner|6
War. The Exile and the Rock Limpet|J. M. W. Turner|7
The Angel Standing in the Sun|J. M. W. Turner|7
Light and Colour (Goethe's Theory)|J. M. W. Turner|6
Shade and Darkness – the Evening of the Deluge|J. M. W. Turner|7
The Evening of the Deluge was listed|J. M. W. Turner|8
Liberty Leading the People|Eugène Delacroix|3
The Barque of Dante|Eugène Delacroix|6
The Death of Sardanapalus|Eugène Delacroix|5
Women of Algiers|Eugène Delacroix|5
Greece on the Ruins of Missolonghi|Eugène Delacroix|6
The Massacre at Chios|Eugène Delacroix|5
Entry of the Crusaders in Constantinople|Eugène Delacroix|6
The Fanatics of Tangier|Eugène Delacroix|7
Lion Hunt|Eugène Delacroix|5
The Raft of the Medusa|Théodore Géricault|3
The Charging Chasseur|Théodore Géricault|6
The Wounded Cuirassier|Théodore Géricault|6
The Madwoman|Théodore Géricault|6
Portrait of a Kleptomaniac|Théodore Géricault|6
The Derby at Epsom|Théodore Géricault|6
The Oath of the Horatii|Jacques-Louis David|4
The Death of Marat|Jacques-Louis David|3
Napoleon Crossing the Alps|Jacques-Louis David|3
The Coronation of Napoleon|Jacques-Louis David|4
The Intervention of the Sabine Women|Jacques-Louis David|6
The Lictors Bring to Brutus the Bodies of His Sons|Jacques-Louis David|7
The Death of Socrates|Jacques-Louis David|4
The Tennis Court Oath, the unfinished painting|Jacques-Louis David|6
Mars Being Disarmed by Venus|Jacques-Louis David|7
The Emperor Napoleon in His Study|Jacques-Louis David|5
The Distribution of the Eagle Standards|Jacques-Louis David|7
Leonidas at Thermopylae|Jacques-Louis David|6
Belisarius Begging for Alms|Jacques-Louis David|7
Andromache Mourning Hector|Jacques-Louis David|7
The Farewell of Telemachus and Eucharis|Jacques-Louis David|8
Cupid and Psyche|Jacques-Louis David|6
The Anger of Achilles|Jacques-Louis David|7
Sappho and Phaon|Jacques-Louis David|8
Paris and Helen|Jacques-Louis David|7
The Love of Paris and Helen was listed|Jacques-Louis David|8
La Grande Odalisque|Jean-Auguste-Dominique Ingres|4
The Turkish Bath|Jean-Auguste-Dominique Ingres|5
Napoleon I on His Imperial Throne|Jean-Auguste-Dominique Ingres|5
The Apotheosis of Homer|Jean-Auguste-Dominique Ingres|6
Portrait of Monsieur Bertin|Jean-Auguste-Dominique Ingres|5
The Valpinçon Bather|Jean-Auguste-Dominique Ingres|5
Roger Delivering Angelica|Jean-Auguste-Dominique Ingres|6
Oedipus and the Sphinx|Jean-Auguste-Dominique Ingres|5
The Source|Jean-Auguste-Dominique Ingres|5
Jupiter and Thetis|Jean-Auguste-Dominique Ingres|6
The Vow of Louis XIII|Jean-Auguste-Dominique Ingres|7
Joan of Arc at the Coronation of Charles VII|Jean-Auguste-Dominique Ingres|6
Madame Moitessier|Jean-Auguste-Dominique Ingres|6
The Princesse de Broglie|Jean-Auguste-Dominique Ingres|6
Comtesse d'Haussonville|Jean-Auguste-Dominique Ingres|6
Cherubini and the Muse of Lyric Poetry|Jean-Auguste-Dominique Ingres|8
The Martyrdom of Saint Symphorian|Jean-Auguste-Dominique Ingres|8
Jesus Among the Doctors|Jean-Auguste-Dominique Ingres|7
The Virgin Adoring the Host|Jean-Auguste-Dominique Ingres|7
Paolo and Francesca|Jean-Auguste-Dominique Ingres|6
Antiochus and Stratonice|Jean-Auguste-Dominique Ingres|7
The Dream of Ossian|Jean-Auguste-Dominique Ingres|7
Romulus, Conqueror of Acron|Jean-Auguste-Dominique Ingres|8
The Ambassadors of Agamemnon|Jean-Auguste-Dominique Ingres|8
"""

LITERARY = r"""
In which Shakespeare play does the ghost of a murdered king demand revenge?|Hamlet|2||text
What is the name of Prospero's spirit servant in The Tempest?|Ariel|3||text
What is the name of the monster's creator in Frankenstein?|Victor Frankenstein|3|The creature is not named in the novel. His creator is Victor.|text
Who is the hero of The Odyssey?|Odysseus / Ulysses|1|The Greek name is Odysseus. The Latin name is Ulysses.|name
What object is the One Ring trying to return to in The Lord of the Rings?|Mount Doom / Mordor|3|The cracks of Mount Doom, in Mordor.|text
What school does Harry Potter attend?|Hogwarts|1||text
What is the name of Sherlock Holmes's usual address?|221B Baker Street|2||text
What is the name of Dracula's Transylvanian castle home, in the novel's setting?|Castle Dracula|4|Stoker places him in a castle in the Carpathians.|text
Which novel begins 'It was the best of times, it was the worst of times'?|A Tale of Two Cities|2||text
Which novel begins 'Call me Ishmael'?|Moby-Dick|2||text
Which dystopian novel gives us the words Big Brother and Newspeak?|Nineteen Eighty-Four|1||text
Which short novel is set on a pig farm run by Napoleon?|Animal Farm|1||text
What is the name of the whale in Moby-Dick?|Moby Dick / Moby-Dick|1||text
Who is the narrator of Moby-Dick?|Ishmael|2||name
What is Ebenezer Scrooge's clerk called?|Bob Cratchit|2||name
What is the name of Scrooge's dead partner?|Jacob Marley|2||name
Which Dickens novel features Miss Havisham?|Great Expectations|2||text
What is the name of the boy who asks for more in Oliver Twist?|Oliver Twist / Oliver|1||name
Which Brontë sister wrote Jane Eyre?|Charlotte Brontë / Charlotte Bronte|2||name
Which Brontë sister wrote Wuthering Heights?|Emily Brontë / Emily Bronte|2||name
What is the name of Heathcliff's beloved in Wuthering Heights?|Catherine Earnshaw / Cathy|2||name
What is Mr Darcy's first name in Pride and Prejudice?|Fitzwilliam|4||text
Which Austen novel features Emma Woodhouse?|Emma|2||text
What is the first name of Frankenstein's creature's creator, Victor or Henry?|Victor|4|The novel's scientist is Victor. Some films call him Henry.|text
"""


def contribute(add):
    rows(add, "Literature", "name", "Who wrote {s}?", _clean(BOOKS, 6))
    rows(add, "Film & Television", "name", "Who directed {s}?", _clean(FILMS, 6))
    rows(add, "Music", "name", "Who recorded {s}?", _clean(MUSIC, 5))
    rows(add, "Art", "name", "Who created {s}?", _clean(ART, 5))
    rows(add, "Literature", "text", "{s}", LITERARY)


def _clean(blob, max_diff):
    kept = []
    for line in blob.splitlines():
        raw = line.strip()
        if not raw or raw.startswith("#"):
            continue
        lowered = raw.lower()
        if "was listed" in lowered or "was already" in lowered or " is a " in lowered:
            continue
        parts = [part.strip() for part in raw.split("|")]
        if len(parts) < 3:
            continue
        try:
            difficulty = int(parts[2])
        except ValueError:
            continue
        if difficulty > max_diff:
            continue
        kept.append(raw)
    return "\n".join(kept)
