# ---------------------------------------------------------------------------
# Movie fixtures
# ---------------------------------------------------------------------------
from entities import Movie

WWS_1929 = Movie(
    tconst="tt0020596",
    title="The Wolf of Wall Street",
    year=1929,
    genres={"Drama"},
    actor_names=[
        "Arthur Rankin", "Brandon Hurst", "Crauford Kent", "George Bancroft", "Lane Chandler", "Nancy Carroll",
        "Olga Baclanova", "Paul Guertzman", "Paul Lukas", "Thomas A. Curran"
    ]

)
WWS_2013 = Movie(
    tconst="tt0993846",
    title="The Wolf of Wall Street",
    year=2013,
    genres={"Crime", "Biography", "Comedy"},
    actor_names=[
        "Jean Dujardin", "Joanna Lumley", "Jonah Hill", "Jon Bernthal", "Jon Favreau", "Kyle Chandler",
        "Leonardo DiCaprio", "Margot Robbie", "Matthew McConaughey", "Rob Reiner"
    ]
)

WIB_2009 = Movie(
    tconst="tt22502636",
    title="Willkommen in Berlin",
    year=2009,
    genres={"Documentary"},
)

ANH_1977 = Movie(
    tconst="tt0076759",
    title="Star Wars: Episode IV - A New Hope",
    year=1977,
    genres={"Action", "Adventure", "Fantasy"},
    actor_names=[
        'Alec Guinness', 'Anthony Daniels', 'Carrie Fisher', 'David Prowse', 'Harrison Ford', 'Kenny Baker',
        'Mark Hamill', 'Peter Cushing', 'Peter Mayhew', 'Phil Brown'
    ]
)

RTT_2007 = Movie(
    tconst="tt0382932",
    title="Ratatouille",
    year=2007,
    genres={"Adventure", "Animation", "Comedy"},
    actor_names=[
        'Brad Garrett', 'Brian Dennehy', 'Ian Holm', 'Janeane Garofalo', 'Julius Callahan', 'Julius Callahan',
        'Lou Romano', 'Patton Oswalt', "Peter O'Toole", 'Peter Sohn', 'Will Arnett'
    ]
)

GITS_1995 = Movie(
    tconst="tt0113568",
    title="Ghost in the Shell",
    year=1995,
    genres={"Animation", "Crime", "Action"},
)
GITS_1995.actor_names = [
    "Akio Ôtsuka",
    "Atsuko Tanaka",
    "Iemasa Kayumi",
    "Kôichi Yamadera",
    "Masato Yamanouchi",
    "Namaki Masakazu",
    "Shinji Ogawa",
    "Tamio Ôki",
    "Tesshô Genda",
    "Yutaka Nakano",
]

GITS_TNM_2015 = Movie(
    tconst="tt4337072",
    title="Ghost in the Shell: The New Movie",
    year=2015,
    genres={"Animation", "Sci-Fi", "Action"},
)
GITS_TNM_2015.actor_names = [
    "Ikkyû Jaku",
    "Kazuya Nakai",
    "Ken'ichirô Matsuda",
    "Kenji Nojima",
    "Maaya Sakamoto",
    "Mayumi Asano",
    "Megumi Han",
    "Miyuki Sawashiro",
    "Mugihito",
    "Naoto",
]

HYP_1916 = Movie(
    tconst='tt0006840',
    title='Hypocrisy',
    year=1916,
    genres={'Drama'},
    actor_names=[
        'Adella Barker', 'Alfred Swenson', 'Gladys Morris', 'Henry Leone', 'Ida Darling',
        'John Webb Dillion', 'Lydia Dickson', 'Virginia Pearson'
    ])
HYP_1968 = Movie(
    tconst='tt0291730',
    title='The Land of Hypocrisy',
    year=1968,
    genres={'Drama', 'Comedy', 'Fantasy'},
    actor_names=[
        'Abdel Azim Abdel Haq', 'Abdulrahim El-Zurqani', 'Eskandar Mansy', 'Fouad El-Mohandes',
        'Hassan Mustafa', 'Hussein Ismail', 'Mohamad Shawqi', 'Salama Elias', 'Samihah Ayyoob',
        'Shouweikar'
    ])

