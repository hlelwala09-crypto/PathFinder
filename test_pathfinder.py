import unittest

from graphe import GRAPHE_TUNISIE, construire_graphe
from pathfinder import PathFinder


class TestPathFinder(unittest.TestCase):
    def test_trajet_direct(self):
        chemin, d = PathFinder(GRAPHE_TUNISIE).rechercher("Sousse", "Monastir")
        self.assertEqual(chemin, ["Sousse", "Monastir"])
        self.assertEqual(d, 22)

    def test_elagage_meme_resultat(self):
        avec = PathFinder(GRAPHE_TUNISIE, elagage=True).rechercher("Mahdia", "Tunis")
        sans = PathFinder(GRAPHE_TUNISIE, elagage=False).rechercher("Mahdia", "Tunis")
        self.assertEqual(avec[1], sans[1])

    def test_meme_ville(self):
        chemin, d = PathFinder(GRAPHE_TUNISIE).rechercher("Sfax", "Sfax")
        self.assertEqual((chemin, d), (["Sfax"], 0))

    def test_ville_inconnue(self):
        with self.assertRaises(ValueError):
            PathFinder(GRAPHE_TUNISIE).rechercher("Paris", "Tunis")

    def test_graphe_non_connexe(self):
        g = construire_graphe([("A", "B", 1), ("C", "D", 1)])
        chemin, d = PathFinder(g).rechercher("A", "D")
        self.assertIsNone(chemin)

    def test_plus_court_que_detour(self):
        g = construire_graphe([("A", "B", 10), ("A", "C", 1), ("C", "B", 2)])
        chemin, d = PathFinder(g).rechercher("A", "B")
        self.assertEqual(chemin, ["A", "C", "B"])
        self.assertEqual(d, 3)


if __name__ == "__main__":
    unittest.main()
