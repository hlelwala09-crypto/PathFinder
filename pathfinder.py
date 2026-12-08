"""
PathFinder - Recherche du plus court chemin entre deux villes tunisiennes
par exploration exhaustive (backtracking) avec elagage.

Auteur : Wala Helal - ISIMA Mahdia
"""

from __future__ import annotations

import argparse
import sys
from typing import Dict, List, Optional, Tuple

from graphe import GRAPHE_TUNISIE

Graphe = Dict[str, Dict[str, int]]


class PathFinder:
    """Explore tous les trajets possibles entre deux villes et garde le plus court."""

    def __init__(self, graphe: Graphe, elagage: bool = True) -> None:
        self.graphe = graphe
        self.elagage = elagage
        self.meilleur_chemin: Optional[List[str]] = None
        self.meilleure_distance = float("inf")
        self.chemins_explores = 0
        self.tous_les_chemins: List[Tuple[List[str], int]] = []

    def _backtrack(self, ville: str, arrivee: str, chemin: List[str],
                   visitees: set, distance: int) -> None:
        # Elagage : inutile de continuer si on depasse deja le meilleur trajet
        if self.elagage and distance >= self.meilleure_distance:
            return

        if ville == arrivee:
            self.chemins_explores += 1
            self.tous_les_chemins.append((list(chemin), distance))
            if distance < self.meilleure_distance:
                self.meilleure_distance = distance
                self.meilleur_chemin = list(chemin)
            return

        for voisine, km in self.graphe.get(ville, {}).items():
            if voisine not in visitees:
                visitees.add(voisine)      # choix
                chemin.append(voisine)
                self._backtrack(voisine, arrivee, chemin, visitees, distance + km)
                chemin.pop()               # retour arriere
                visitees.remove(voisine)

    def rechercher(self, depart: str, arrivee: str) -> Tuple[Optional[List[str]], float]:
        for v in (depart, arrivee):
            if v not in self.graphe:
                raise ValueError(f"Ville inconnue : {v}")
        self.meilleur_chemin, self.meilleure_distance = None, float("inf")
        self.chemins_explores, self.tous_les_chemins = 0, []
        self._backtrack(depart, arrivee, [depart], {depart}, 0)
        return self.meilleur_chemin, self.meilleure_distance


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="PathFinder - plus court trajet (backtracking)")
    parser.add_argument("depart", help="Ville de depart (ex. Mahdia)")
    parser.add_argument("arrivee", help="Ville d'arrivee (ex. Tunis)")
    parser.add_argument("--sans-elagage", action="store_true",
                        help="Explorer tous les chemins sans elagage (comparaison)")
    parser.add_argument("--top", type=int, default=3, help="Nombre d'alternatives a afficher")
    args = parser.parse_args(argv)

    pf = PathFinder(GRAPHE_TUNISIE, elagage=not args.sans_elagage)
    try:
        chemin, distance = pf.rechercher(args.depart, args.arrivee)
    except ValueError as e:
        print(e)
        print("Villes disponibles :", ", ".join(sorted(GRAPHE_TUNISIE)))
        return 1

    if chemin is None:
        print(f"Aucun trajet entre {args.depart} et {args.arrivee}.")
        return 1

    print(f"Plus court trajet : {' -> '.join(chemin)}")
    print(f"Distance totale   : {distance} km")
    print(f"Chemins complets explores : {pf.chemins_explores}")

    if not pf.elagage:
        alternatives = sorted(pf.tous_les_chemins, key=lambda c: c[1])[1:args.top + 1]
        if alternatives:
            print("\nAlternatives :")
            for c, d in alternatives:
                print(f"  {d:>4} km  {' -> '.join(c)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
