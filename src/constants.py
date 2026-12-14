ENABLE_PITCHERS = False

OPPONENTS = [
    "Den Bosch H5",
    "Drunen H3",
    "Geel-Zwart H2-O",
    "Helmond H4",
    "Hopbel H2-O",
    "Push H4",
    "Shot H2-O",
    "Warande H3",
    "Were Di H4",
    "Were Di H5",
    "Overig / Oefenwedstrijd",
]

STARTING_PLAYERS = [
    "Dobby", "Maarten", "Smatje", "Flappie", "Menno", "Schenk", "Marko",
    "Tito", "Joep", "Mees", "Padt", "Kliko",
    "Tim (K)", "Loek", "Tijl",
]

SUBSTITUTE_PLAYERS = [
    "Floris", "Birk",
    "Wob", "Buffel", "Bram", "Tibbe",
    "Lukas (K)", "Willem", "Bram (K)", "Sem", "Duarte (K)", "Broertje Schenk", "Paulus",
]

PLAYERS = STARTING_PLAYERS + SUBSTITUTE_PLAYERS + ["Eigen doelpunt tegenstander"]
SQUAD_PLAYERS = STARTING_PLAYERS + SUBSTITUTE_PLAYERS
ASSIST_OPTIONS = ["Geen assist"] + SQUAD_PLAYERS
CARD_TYPES = ["Groen", "Geel", "Rood"]

REISTIJDEN_MINUTEN = {
    "helmondh4": 20,
    "hopbelh2o": 25,
    "geelzwarth2o": 25,
    "weredih4": 30,
    "weredih5": 30,
    "denboschh5": 35,
    "shoth2o": 35,
    "drunenh3": 40,
    "pushh4": 45,
    "warandeh3": 50,
}