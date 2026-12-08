# PathFinder

Système de recherche du **plus court trajet entre deux villes tunisiennes** basé sur l'algorithme de **Backtracking** (retour arrière), avec élagage pour accélérer la recherche.

Projet réalisé dans le cadre du module d'Intelligence Artificielle, Licence Génie Logiciel, ISIMA Mahdia.

## Principe

1. On part de la ville de départ et on explore récursivement chaque ville voisine non encore visitée.
2. Quand on atteint la ville d'arrivée, on compare la distance du trajet avec le meilleur trouvé.
3. On revient en arrière (backtrack) pour essayer les autres possibilités.
4. **Élagage** : dès que la distance courante dépasse le meilleur trajet connu, la branche est abandonnée.

| Mode | Chemins complets explorés (Mahdia vers Tunis) |
|---|---|
| Backtracking sans élagage | 270 |
| Backtracking avec élagage | 2 |

## Utilisation

Aucune dépendance externe : Python 3.8 ou plus.

```bash
python pathfinder.py Mahdia Tunis
```

```
Plus court trajet : Mahdia -> Sousse -> Hammamet -> Tunis
Distance totale   : 214 km
Chemins complets explores : 2
```

Comparer avec l'exploration complète et afficher des alternatives :

```bash
python pathfinder.py Mahdia Tunis --sans-elagage --top 3
```

```
Plus court trajet : Mahdia -> Sousse -> Hammamet -> Tunis
Distance totale   : 214 km
Chemins complets explores : 270

Alternatives :
   215 km  Mahdia -> Sousse -> Enfidha -> Hammamet -> Tunis
   216 km  Mahdia -> Sousse -> Enfidha -> Zaghouan -> Tunis
   230 km  Mahdia -> Sousse -> Hammamet -> Nabeul -> Tunis
```

## Tests

```bash
python -m unittest -v
```

## Structure

```
PathFinder/
├── pathfinder.py        # Algorithme de backtracking + interface en ligne de commande
├── graphe.py            # Réseau routier (24 villes, distances en km)
└── test_pathfinder.py   # Tests unitaires
```

## Technologies

Python, Backtracking, Intelligence Artificielle (recherche dans un espace d'états)

## Auteur

**Wala Helal** - Étudiante en Génie Logiciel et Systèmes d'Information, ISIMA Mahdia
