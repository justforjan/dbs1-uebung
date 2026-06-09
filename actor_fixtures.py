# ---------------------------------------------------------------------------
# Actor fixtures
# ---------------------------------------------------------------------------
from entities import Actor

ANNE_HATHAWAY = Actor(nconst="nm0004266", name="Anne Hathaway")
ANNE_HATHAWAY.played_in = [
    "Mothers' Instinct",
    "The Idea of You",
    "She Came to Me",
    "Armageddon Time",
    "Locked Down",
]
ANNE_HATHAWAY.costar_name_to_count = {
    "Hector Elizondo": 3,
    "Helena Bonham Carter": 3,
    "Heather Matarazzo": 2,
    "Jeremy Strong": 2,
    "Jesse Eisenberg": 2,
}

MORGAN_FREEMAN = Actor(nconst="nm0000151", name="Morgan Freeman")
MORGAN_FREEMAN.played_in = [
    "My Dead Friend Zoe",
    "57 Seconds",
    "A Good Person",
    "The Ritual Killer",
    "Paradise Highway",
]
MORGAN_FREEMAN.costar_name_to_count = {
    "Michael Caine": 5,
    "Aaron Eckhart": 4,
    "Ashley Judd": 4,
    "Bruce Willis": 3,
    "Cary Elwes": 3,
}

FREEMAN_WOOD = Actor(nconst="nm0939706", name="Freeman Wood")
FREEMAN_WOOD.played_in = ["Kept Husbands", "Ladies in Love", "The Swellhead", "Young Eagles", "Lilies of the Field"]
FREEMAN_WOOD.costar_name_to_count = {
    "Clarissa Selwynne": 3,
    "DeWitt Jennings": 3,
    "Gladys Walton": 3,
    "Johnnie Walker": 3,
    "Kate Lester": 3,
}
KATHLEEN_FREEMAN = Actor(nconst="nm0293466", name="Kathleen Freeman")
KATHLEEN_FREEMAN.played_in = ["Seven Girlfriends", "Blues Brothers 2000", "Naked Gun 33 1/3: The Final Insult", "Reckless Kelly", "Nickel & Dime"]
KATHLEEN_FREEMAN.costar_name_to_count = {
    "Jerry Lewis": 5,
    "Buddy Lester": 3,
    "Dan Aykroyd": 3,
    "Alex Gerry": 2,
    "Ann Doran": 2,
}
HOWARD_FREEMAN = Actor(nconst="nm0293418", name="Howard Freeman")
HOWARD_FREEMAN.played_in = ["Dear Brigitte", "Million Dollar Mermaid", "Double Dynamite", "Perfect Strangers", "Take One False Step"]
HOWARD_FREEMAN.costar_name_to_count = {
    "Steven Geray": 3,
    "Alan Curtis": 2,
    "Alan Mowbray": 2,
    "Al Bridge": 2,
    "Ann Dvorak": 2,
}
MONA_FREEMAN = Actor(nconst="nm0293530", name="Mona Freeman")
MONA_FREEMAN.played_in = ["The World Was His Jury", "Dragoon Wells Massacre", "Hold Back the Night", "Huk!", "Battle Cry"]
MONA_FREEMAN.costar_name_to_count = {
    "Billy De Wolfe": 4,
    "Edward Arnold": 3,
    "Mary Philips": 3,
    "William Holden": 3,
    "Andrea King": 2,
}

ALVARO_LUNA = Actor(nconst="nm0209968", name="Álvaro de Luna")
ALVARO_LUNA.played_in = ["Miau", "El prado de las estrellas", "Theresa: The Body of Christ", "¿Y tú quién eres?", "Carol's Journey"]
ALVARO_LUNA.costar_name_to_count = {
    "Manuel Alexandre": 5,
    "Francisco Algora": 4,
    "Goyo Lebrero": 4,
    "Agustín González": 3,
    "Alfredo Landa": 3,
}
MANUEL_LUNA = Actor(nconst="nm0209963", name="Manuel Luna")
MANUEL_LUNA.played_in = ["María de la O", "Bugles of Fear", "El piyayo", "La hermana alegría", "La lupa"]
MANUEL_LUNA.costar_name_to_count = {
    "Jesús Tordesillas": 14,
    "Nicolás D. Perchicot": 10,
    "Jorge Mistral": 9,
    "Arturo Marín": 7,
    "Amparo Rivelles": 6,
}
CONSUELO_LUNA = Actor(nconst="nm0346141", name="Consuelo Guerrero de Luna")
CONSUELO_LUNA.played_in = ["Little Red Riding Hood and Her Three Friends", "Locura de terror", "Virtually Married", "Dormitorio para señoritas", "La casa del terror"]
CONSUELO_LUNA.costar_name_to_count = {
    "Agustín Isunza": 9,
    "Jorge Reyes": 8,
    "Mapy Cortés": 8,
    "Andrés Soler": 7,
    "Domingo Soler": 7,
}
DIEGO_LUNA = Actor(nconst="nm0526019", name="Diego Luna")
DIEGO_LUNA.played_in = [
    "DC League of Super-Pets",
    "Wander Darkly",
    "Berlin, I Love You",
    "Flatliners",
    "Blood Father",
]
DIEGO_LUNA.costar_name_to_count = {
    "Gael García Bernal": 4,
    "José María Yazpik": 4,
    "Jesús Ochoa": 3,
    "Juan Carlos Colombo": 3,
    "Alfredo Alfonso": 2,
}

DIEGO_LUNA_ACTORS_ONLY = Actor(nconst="nm0526019", name="Diego Luna")
DIEGO_LUNA_ACTORS_ONLY.played_in = [
    "DC League of Super-Pets",
    "Wander Darkly",
    "Berlin, I Love You",
    "Flatliners",
    "Blood Father",
]
DIEGO_LUNA_ACTORS_ONLY.costar_name_to_count = {
    "Gael García Bernal": 3,
    "Jesús Ochoa": 3,
    "Juan Carlos Colombo": 3,
    "Alfredo Alfonso": 2,
    "Alice Braga": 2,
}

LUNA_MAYA = Actor(nconst="nm2532164", name="Luna Maya")
LUNA_MAYA.played_in = ["Suzzanna: Kliwon Friday Night", "The Haunted Hotel", "Ben & Jody", "Mendarat Darurat", "Sabar Ini Ujian"]
LUNA_MAYA.costar_name_to_count = {
    "Christian Sugiono": 4,
    "Lukman Sardi": 3,
    "Tara Basro": 3,
    "Verdi Solaiman": 3,
    "Vino G. Bastian": 3,
}

JACK_BLACK = Actor(nconst="nm0085312", name="Jack Black")
JACK_BLACK.played_in = [
    "Borderlands",
    "Kung Fu Panda 4",
    "Free LSD",
    "The Super Mario Bros. Movie",
    "Apollo 10\u00bd: A Space Age Childhood",
]
JACK_BLACK.costar_name_to_count = {
    "Angelina Jolie": 4,
    "David Cross": 4,
    "Dustin Hoffman": 4,
    "Andy Dick": 3,
    "Ben Stiller": 3,
}

JACK_BLACK2 = Actor(nconst="nm4795107", name="Jack Black")
JACK_BLACK2.played_in = ["Treasures from the Rubble"]
JACK_BLACK2.costar_name_to_count = {
    "Alexandra Branyon": 1,
    "Billie Wilson May": 1,
    "Jimmy Lee Sudduth": 1,
    "Margaret Kitchings": 1,
}