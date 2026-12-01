# Ordonnancement des atterrissages d'avions sous incertitude

Projet du cours *Optimisation sous incertitude*, Master 2 Recherche Opérationnelle et Optimisation (Université Paul Sabatier / ENAC).

**Problème :** des avions arrivent à proximité d'un aéroport et doivent être affectés à une piste, avec une date d'atterrissage comprise dans une fenêtre [au plus tôt, au plus tard]. Deux atterrissages successifs sur une même piste doivent respecter un temps de séparation de sécurité. L'objectif est de minimiser le coût total des avances et des retards par rapport à la date préférentielle de chaque avion.

Le projet compare quatre façons de prendre en compte l'incertitude sur les dates d'arrivée, toutes modélisées en **programmation linéaire en nombres entiers (PLNE)** :

| Modèle | Idée |
|---|---|
| **Statique** | Toutes les dates sont connues à l'avance. |
| **Stochastique à deux niveaux** | Les dates suivent des scénarios probabilisés ; l'affectation aux pistes est décidée avant, les dates d'atterrissage après. On minimise le coût **espéré**. |
| **Robuste** | Mêmes scénarios, mais on minimise le coût du **pire scénario**. |
| **Dynamique (en ligne)** | Les avions sont révélés au fil de leur apparition ; on replanifie à chaque arrivée en limitant les modifications du planning déjà annoncé (paramètre Δ). |

## Résultats

Résolution avec CBC, limite de 60 s par problème. Le statut distingue les solutions **prouvées optimales** de celles obtenues à la **limite de temps** (réalisables mais sans preuve d'optimalité).

### Modèle statique : coût selon le nombre de pistes

Instances de référence de la littérature (Beasley, OR-Library) :

| Instance | Avions | 1 piste | 2 pistes | 3 pistes |
|---|---|---|---|---|
| airland1 | 10 | 700 | 90 | 0 |
| airland2 | 15 | 1 480 | 210 | 0 |
| airland3 | 20 | 820 | 60 | 0 |
| airland4 | 20 | 2 520 | 640 | 130 * |
| airland8 | 50 | 1 950 | — | — |

\* limite de temps atteinte. — : aucune solution trouvée en 60 s. Au-delà de 20 avions et d'une piste, la formulation devient difficile pour CBC.

### Stochastique contre robuste (1 piste)

| Instance | Scénarios | Coût espéré (stochastique) | Coût du pire cas (robuste) |
|---|---|---|---|
| airland1 | jeu 1 | 1 357 | 2 080 |
| airland1 | jeu 2 | 1 327,5 | 1 720 |
| airland1 | jeu 3 | 1 145 | 1 390 |
| airland2 | jeu 1 | 2 472 | 3 040 |
| airland2 | jeu 2 | 2 077,5 | 2 240 |
| airland2 | jeu 3 | 1 459 | 1 990 |

Toutes les valeurs de ce tableau sont prouvées optimales. Les résultats complets (2 et 3 pistes, airland3) sont dans le notebook.

**Principaux enseignements :**
- le modèle robuste coûte toujours plus cher que le modèle stochastique : c'est le prix d'une protection contre le pire scénario plutôt que contre le scénario moyen ;
- ajouter une piste réduit fortement le coût ; avec 3 pistes, la plupart des instances atteignent un coût nul ;
- sur airland1, le modèle dynamique retrouve le coût du modèle statique quel que soit Δ : l'information progressive ne dégrade pas la solution sur cette instance ;
- la taille des instances résolues à l'optimum reste limitée (formulation à grand M) : une formulation plus forte ou une heuristique serait nécessaire pour airland8 et au-delà.

## Contenu du dépôt

| Fichier | Rôle |
|---|---|
| `aircraft_landing_uncertainty.ipynb` | Modèles, expériences et analyse |
| `airland/` | Lecture des instances et des scénarios |
| `verifier.py` | Vérification indépendante des solutions |
| `instances/` | Instances airland1 à airland13 (OR-Library) |
| `scenarios/` | Jeux de scénarios pour airland1 à airland3 |
| `docs/rapport.pdf` | Rapport du projet |

Les fichiers `airland/`, `verifier.py`, `test_pulp.py` et `scenarios/` ont été fournis par l'ENAC avec l'énoncé du TP.

## Lancer le projet

```bash
pip install -r requirements.txt
jupyter notebook aircraft_landing_uncertainty.ipynb
```

Le notebook utilise `pulp.LpStatus`, retiré de PuLP 3 : il faut une version 2.x (`pulp<3`). L'exécution complète prend environ 30 minutes, à cause des limites de temps sur les plus grandes instances.

## Technologies

Python · PuLP · solveur CBC

## Auteur

Ahmed Kandji
