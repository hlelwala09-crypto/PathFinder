"""Reseau routier simplifie entre villes tunisiennes (distances approximatives en km)."""

_ROUTES = [
    ("Tunis", "Bizerte", 66),
    ("Tunis", "Nabeul", 67),
    ("Tunis", "Zaghouan", 57),
    ("Tunis", "Beja", 105),
    ("Tunis", "Hammamet", 64),
    ("Nabeul", "Hammamet", 13),
    ("Hammamet", "Sousse", 86),
    ("Zaghouan", "Kairouan", 96),
    ("Zaghouan", "Enfidha", 50),
    ("Enfidha", "Sousse", 45),
    ("Hammamet", "Enfidha", 42),
    ("Beja", "Le Kef", 106),
    ("Le Kef", "Kasserine", 125),
    ("Kairouan", "Sousse", 57),
    ("Kairouan", "Kasserine", 154),
    ("Kairouan", "Sidi Bouzid", 99),
    ("Sousse", "Monastir", 22),
    ("Monastir", "Mahdia", 62),
    ("Sousse", "Mahdia", 64),
    ("Sousse", "El Jem", 66),
    ("Mahdia", "El Jem", 44),
    ("El Jem", "Sfax", 64),
    ("Mahdia", "Sfax", 106),
    ("Sfax", "Sidi Bouzid", 136),
    ("Sfax", "Gabes", 137),
    ("Kasserine", "Gafsa", 104),
    ("Sidi Bouzid", "Gafsa", 104),
    ("Gafsa", "Tozeur", 93),
    ("Gafsa", "Gabes", 146),
    ("Gabes", "Medenine", 76),
    ("Medenine", "Djerba", 75),
    ("Gabes", "Kebili", 117),
    ("Kebili", "Tozeur", 92),
]


def construire_graphe(routes):
    graphe = {}
    for a, b, km in routes:
        graphe.setdefault(a, {})[b] = km
        graphe.setdefault(b, {})[a] = km
    return graphe


GRAPHE_TUNISIE = construire_graphe(_ROUTES)
