# Détails

Résultat cumulé, toutes remises comprises : **-135.29 $** en 101 trades, dont 49 gagnants. 9.5 h simulées.

## Stratégies en jeu

Il cherche une ouverture toutes les 10 secondes sur BTC et ETH. Les trades ouverts sont surveillés chaque seconde. Rythme attendu : environ 15 trades par heure. ⚡ = mode actif : elle joue souvent, mais n'a pas encore fait ses preuves.

✨ = stratégie qu'il a inventée, à partir de 38 indicateurs et 26 stratégies classiques.

- **B21** : ✨ jouer contre ((sortie de calme 20 min renforcé par support et résistance 10 min) ou (élan de tout le marché 20 min et Keltner 3 min 20)) (force 3.59), volume ≥ 1.2 fois la normale ; stop 0.232 %, objectif 0.259 %, suiveur 0.067 %, 9 min 30 maximum. Depuis son dernier réglage : 3 trades, +0.73 $. Corrections : 0. Attendu : +0.024 % du prix par trade. Note 3.04.  Sur prix inédits : 247 trades, +0.003 % en moyenne.
- **B41 ⚡** : ✨ jouer contre (chiffre rond 50 s plus sortie de calme 5 min) si volatilité (ATR) 50 s ≤ 1 (force 2.23), sort si moyennes 50 min se retourne de 2.2 ; stop 0.18 %, objectif 0.3 %, suiveur 0.2 %, 1 min maximum. Depuis son dernier réglage : 5 trades, -2.36 $. Corrections : 0. Attendu : -0.009 % du prix par trade. Note -4.64.  Sur prix inédits : 741 trades, -0.009 % en moyenne.
- **B42 ⚡** : ✨ suivre modèle complet 3 min 20 si volume 3 min 20 ≥ 1.2 (force 1.8), sort si flux 10 min se retourne de 2.2 ; stop 0.13 %, objectif 0.13 %, suiveur 0.07 %, 1 min maximum. Depuis son dernier réglage : 5 trades, -2.91 $. Corrections : 0. Attendu : -0.003 % du prix par trade. Note -0.69.  Sur prix inédits : 679 trades, -0.011 % en moyenne.
- **B43 ⚡** : ✨ jouer contre (sortie de calme 3 min 20 renforcé par stochastique 50 s) si volatilité (ATR) 5 min ≥ 0.7 (force 3.17) ; stop 0.35 %, objectif 0.3 %, suiveur 0.04 %, 1 min 30 maximum. Depuis son dernier réglage : 1 trades, -2.43 $. Corrections : 0. Attendu : -0.004 % du prix par trade. Note -1.64.  Sur prix inédits : 237 trades, -0.009 % en moyenne.

🏆 = meilleure que la chance. Note à atteindre : 5.51. 5896792 stratégies testées sur 15 jours de vrais prix, par tranches de 10 secondes. Examens passés : 129, réussis : 46 (36 %). Sur un faux marché, où tout est dû à la chance : 4 sur 131 (3 %).

## Banc d'essai

Stratégies suivies sans argent, jugées sur 3 jours de prix cachés à la recherche, puis sur les nouveaux prix. Il faut y gagner nettement, sur au moins 40 trades, pour jouer avec de l'argent.

| Règles | Note | Prix inédits |
|---|---|---|
| ✨ jouer contre (flux d'ordres 50 min ou ((sortie de calme 20 min renforcé par support et résistance 50 min) ou accélération 10 min)) (force 3.62), volume ≥ 1.2 fois la normale, confirmé par modele 3 min 20 ≥ 0 ; stop 0.156 %, objectif 0.389 %, suiveur 0.051 %, 4 min 40 maximum | 4.17 | 264 trades, -0.000 % |
| ✨ jouer contre (flux d'ordres 50 min ou ((sortie de calme 20 min renforcé par support et résistance 20 min) ou élan 10 min)) (force 3.62), volume ≥ 1.2 fois la normale, confirmé par modele 5 min ≥ 0 ; stop 0.146 %, objectif 0.292 %, suiveur 0.052 %, 4 min 20 maximum | 4.06 | 240 trades, -0.001 % |
| ✨ jouer contre ((sortie de calme 20 min renforcé par support et résistance 10 min) ou (élan de tout le marché 20 min et Keltner 3 min 20)) (force 3.59), volume ≥ 1.2 fois la normale ; stop 0.232 %, objectif 0.259 %, suiveur 0.067 %, 9 min 30 maximum | 3.04 | 247 trades, +0.003 % |
| ✨ jouer contre ((sortie de calme 20 min renforcé par support et résistance 10 min) ou DMI 5 min) (force 3.59), volume ≥ 1.2 fois la normale, confirmé par ichimoku 50 min ≥ -2 ; stop 0.162 %, objectif 1.12 %, suiveur 0.066 %, 10 min maximum | 2.84 | 243 trades, +0.001 % |
| ✨ jouer contre ((sortie de calme 20 min renforcé par support et résistance 10 min) ou stochastique 10 min) (force 3.59), volume ≥ 1.2 fois la normale, confirmé par ichimoku 50 min ≥ -2 ; stop 0.162 %, objectif 1.12 %, suiveur 0.066 %, 10 min maximum | 2.84 | 243 trades, +0.001 % |
| ✨ jouer contre (cassure (Donchian) 100 min ou ((sortie de calme 20 min renforcé par support et résistance 50 min) ou accélération 10 min)) (force 3.61), volume ≥ 1.2 fois la normale, confirmé par modele 3 min 20 ≥ 0 ; stop 0.156 %, objectif 0.284 %, suiveur 0.051 %, 4 min 40 maximum | 4.14 | 260 trades, -0.002 % |
| ✨ jouer contre (écart au Bitcoin 5 min ou ((sortie de calme 20 min renforcé par support et résistance 50 min) ou accélération 10 min)) (force 3.61), volume ≥ 1.2 fois la normale, confirmé par modele 3 min 20 ≥ 0 ; stop 0.156 %, objectif 0.283 %, suiveur 0.051 %, 4 min 40 maximum | 4.14 | 260 trades, -0.002 % |
| ✨ jouer contre (VWAP 50 min ou ((sortie de calme 20 min renforcé par support et résistance 50 min) ou accélération 10 min)) (force 3.61), volume ≥ 1.2 fois la normale, confirmé par modele 3 min 20 ≥ 0 ; stop 0.156 %, objectif 0.283 %, suiveur 0.051 %, 4 min 40 maximum | 4.14 | 260 trades, -0.002 % |
| ✨ jouer contre (flux d'ordres 50 min ou ((sortie de calme 20 min renforcé par support et résistance 50 min) ou divergence prix et volume 3 min 20)) (force 3.62), volume ≥ 1.2 fois la normale, confirmé par modele 3 min 20 ≥ 0 ; stop 0.156 %, objectif 0.248 %, suiveur 0.051 %, 4 min 40 maximum | 3.66 | 237 trades, -0.003 % |
| ✨ jouer contre ((sortie de calme 20 min renforcé par support et résistance 10 min) ou Ichimoku 50 min) (force 3.59), volume ≥ 1.2 fois la normale, confirmé par ichimoku 50 min ≥ -2 ; stop 0.195 %, objectif 0.269 %, suiveur 0.067 %, 5 min maximum | 3.00 | 225 trades, +0.001 % |
| ✨ jouer contre (élan 10 min ou ((sortie de calme 20 min renforcé par support et résistance 20 min) ou accélération du flux 50 s)) (force 3.62), volume ≥ 1.2 fois la normale, confirmé par modele 3 min 20 ≥ 0 ; stop 0.144 %, objectif 0.266 %, suiveur 0.052 %, 4 min 30 maximum | 4.08 | 232 trades, -0.004 % |
| ✨ jouer contre (suite de bougies 50 min ou ((sortie de calme 20 min renforcé par support et résistance 50 min) ou accélération 10 min)) (force 3.61), volume ≥ 1.2 fois la normale, confirmé par modele 3 min 20 ≥ 0 ; stop 0.156 %, objectif 0.283 %, suiveur 0.051 %, 4 min 40 maximum | 4.14 | 261 trades, -0.003 % |

## Apprenties (sans argent)


## Son modèle complet

Il pèse 184 mesures à la fois, et réapprend toutes les 15 minutes.

| Il prévoit à | Justesse sur des prix inconnus | Sur un marché au hasard |
|---|---|---|
| 1 min | +5.0 % | +0.8 % |
| 3 min | +0.2 % | -0.2 % |
| 5 min | -1.5 % | -0.3 % |

0 % = aucune prévision, 100 % = parfaite. Quelques pour cent suffisent, si le mouvement paie les frais.

Ce qui pèse le plus à 3 minutes : flux d'ordres 50 s selon volume (à contre-pied), Chaikin 10 min (à contre-pied), flux d'ordres 10 min selon volatilité (ATR) (à suivre), flux d'ordres 3 min 20 selon volatilité (ATR) (à suivre), flux d'ordres 10 min selon volume (à contre-pied), écart au Bitcoin 10 min selon volume (à suivre), sortie de calme 10 min (à contre-pied), écart au Bitcoin 10 min selon efficacité de Kaufman (à contre-pied).

## Meilleures au labo

| Règles | Note | Apprentissage | Contrôle | Trades par jour |
|---|---|---|---|---|
| ✨ jouer contre (flux d'ordres 50 min ou ((sortie de calme 20 min renforcé par support et résistance 50 min) ou accélération 10 min)) (force 3.62), volume ≥ 1.2 fois la normale, confirmé par modele 5 min ≥ 0 ; stop 0.158 %, objectif 0.271 %, suiveur 0.052 %, 4 min 50 maximum | 4.68 | +0.007 % | +0.030 % | 92 |
| ✨ jouer contre (flux d'ordres 50 min ou ((sortie de calme 20 min renforcé par support et résistance 50 min) ou accélération 10 min)) (force 3.62), volume ≥ 1.2 fois la normale, confirmé par modele 5 min ≥ 0 ; stop 0.158 %, objectif 0.273 %, suiveur 0.052 %, 4 min 50 maximum | 4.68 | +0.007 % | +0.030 % | 92 |
| ✨ jouer contre (flux d'ordres 50 min ou ((sortie de calme 20 min renforcé par support et résistance 50 min) ou accélération 10 min)) (force 3.62), volume ≥ 1.2 fois la normale, confirmé par modele 5 min ≥ 0 ; stop 0.158 %, objectif 0.274 %, suiveur 0.052 %, 4 min 50 maximum | 4.68 | +0.007 % | +0.030 % | 92 |
| ✨ jouer contre (flux d'ordres 50 min ou ((sortie de calme 20 min renforcé par support et résistance 50 min) ou accélération 10 min)) (force 3.62), volume ≥ 1.2 fois la normale, confirmé par modele 5 min ≥ 0 ; stop 0.158 %, objectif 0.275 %, suiveur 0.052 %, 4 min 50 maximum | 4.68 | +0.007 % | +0.030 % | 92 |
| ✨ jouer contre (flux d'ordres 50 min ou ((sortie de calme 20 min renforcé par support et résistance 50 min) ou accélération 10 min)) (force 3.62), volume ≥ 1.2 fois la normale, confirmé par modele 5 min ≥ 0 ; stop 0.158 %, objectif 0.276 %, suiveur 0.052 %, 4 min 50 maximum | 4.68 | +0.007 % | +0.031 % | 92 |
| ✨ jouer contre (flux d'ordres 50 min ou ((sortie de calme 20 min renforcé par support et résistance 50 min) ou accélération 10 min)) (force 3.62), volume ≥ 1.2 fois la normale, confirmé par modele 5 min ≥ 0 ; stop 0.158 %, objectif 0.268 %, suiveur 0.052 %, 4 min 50 maximum | 4.68 | +0.007 % | +0.030 % | 92 |
| ✨ jouer contre (flux d'ordres 50 min ou ((sortie de calme 20 min renforcé par support et résistance 50 min) ou accélération 10 min)) (force 3.62), volume ≥ 1.2 fois la normale, confirmé par modele 5 min ≥ 0 ; stop 0.158 %, objectif 0.269 %, suiveur 0.052 %, 4 min 50 maximum | 4.68 | +0.007 % | +0.030 % | 92 |
| ✨ jouer contre (flux d'ordres 50 min ou ((sortie de calme 20 min renforcé par support et résistance 50 min) ou accélération 10 min)) (force 3.62), volume ≥ 1.2 fois la normale, confirmé par modele 5 min ≥ 0 ; stop 0.158 %, objectif 0.278 %, suiveur 0.052 %, 4 min 50 maximum | 4.68 | +0.007 % | +0.031 % | 92 |

## Pourquoi les trades se ferment

| Sortie | Nombre | Résultat |
|---|---|---|
| durée | 40 | -11.72 $ |
| stop | 27 | -253.11 $ |
| objectif | 13 | +70.86 $ |
| stop suiveur | 21 | +58.68 $ |

## Journal

- 22:17 : B43 entre en jeu (mode actif, pas encore prouvée) : ✨ jouer contre (sortie de calme 3 min 20 renforcé par stochastique 50 s) si volatilité (ATR) 5 min ≥ 0.7 (force 3.17) ; stop 0.35 %, objectif 0.3 %, suiveur 0.04 %, 1 min 30 maximum. Labo : -0.005 % puis -0.003 % par trade, frais déduits. Examen : 234 trades, -0.009 %.
- 22:17 : B40 sort du jeu, +0.00 $ au total : aucun trade en 25 minutes, elle bloquait une place.
- 22:02 : B39 sort du jeu, +0.00 $ au total : aucun trade en 25 minutes, elle bloquait une place.
- 22:02 : B38 sort du jeu, +0.00 $ au total : aucun trade en 25 minutes, elle bloquait une place.
- 22:02 : B37 sort du jeu, +0.00 $ au total : aucun trade en 25 minutes, elle bloquait une place.
- 22:02 : B42 entre en jeu (mode actif, pas encore prouvée) : ✨ suivre modèle complet 3 min 20 si volume 3 min 20 ≥ 1.2 (force 1.8), sort si flux 10 min se retourne de 2.2 ; stop 0.13 %, objectif 0.13 %, suiveur 0.07 %, 1 min maximum. Labo : -0.003 % puis -0.003 % par trade, frais déduits. Examen : 675 trades, -0.010 %.
- 21:54 : Ses refus lui donnent tort : 14 trades écartés par « signal un peu trop faible » auraient gagné +0.06 % en moyenne. Il fait tester cette stratégie sans cet obstacle.
- 21:47 : B36 sort du jeu, +0.00 $ au total : aucun trade en 25 minutes, elle bloquait une place.
- 21:47 : B35 sort du jeu, +0.00 $ au total : aucun trade en 25 minutes, elle bloquait une place.
- 21:47 : B34 sort du jeu, +0.00 $ au total : aucun trade en 25 minutes, elle bloquait une place.
- 21:47 : B33 sort du jeu, +0.00 $ au total : aucun trade en 25 minutes, elle bloquait une place.
- 21:47 : B32 sort du jeu, +0.00 $ au total : aucun trade en 25 minutes, elle bloquait une place.
- 21:47 : B41 entre en jeu (mode actif, pas encore prouvée) : ✨ jouer contre (chiffre rond 50 s plus sortie de calme 5 min) si volatilité (ATR) 50 s ≤ 1 (force 2.23), sort si moyennes 50 min se retourne de 2.2 ; stop 0.18 %, objectif 0.3 %, suiveur 0.2 %, 1 min maximum. Labo : -0.010 % puis -0.010 % par trade, frais déduits. Examen : 731 trades, -0.009 %.
- 21:47 : B40 entre en jeu (mode actif, pas encore prouvée) : suivre modèle complet 50 s (force 2.5), volume ≥ 1.2 fois la normale ; stop 0.25 %, objectif 0.2 %, suiveur 0.07 %, 1 min 30 maximum. Labo : +0.010 % puis +0.004 % par trade, frais déduits. Examen : 324 trades, +0.005 %.
- 21:32 : B31 sort du jeu, +0.00 $ au total : aucun trade en 25 minutes, elle bloquait une place.
- 21:32 : B30 sort du jeu, +0.00 $ au total : aucun trade en 25 minutes, elle bloquait une place.
- 21:32 : B22 sort du jeu, +0.00 $ au total : aucun trade en 2 heures, elle bloquait une place.
- 21:32 : B39 entre en jeu (mode actif, pas encore prouvée) : ✨ jouer contre (flux d'ordres 10 min et OBV 50 min) (force 1.8) ; stop 0.35 %, objectif 0.3 %, suiveur 0.12 %, 5 min maximum. Labo : -0.018 % puis +0.004 % par trade, frais déduits. Examen : 183 trades, -0.007 %.
- 21:32 : B38 entre en jeu (mode actif, pas encore prouvée) : ✨ jouer contre ((sortie de calme 100 min plus moyennes mobiles 1 min 40) renforcé par accélération 3 min 20) si heure de la journée (UTC, divisée par 2) 3 min 20 ≤ 10 (force 3.62), volume ≥ 1.2 fois la normale, confirmé par modele 5 min ≥ 0 ; stop 0.144 %, objectif 0.773 %, suiveur 0.052 %, 4 min 30 maximum. Labo : +0.008 % puis +0.017 % par trade, frais déduits. Examen : 231 trades, +0.003 %.
- 21:32 : B37 entre en jeu (mode actif, pas encore prouvée) : ✨ jouer contre (bougie englobante 100 min ou ((sortie de calme 20 min renforcé par support et résistance 20 min) ou accélération 10 min)) (force 3.62), volume ≥ 1.2 fois la normale, confirmé par modele 5 min ≥ 0 ; stop 0.144 %, objectif 1.074 %, suiveur 0.052 %, 4 min 30 maximum. Labo : +0.011 % puis +0.035 % par trade, frais déduits. Examen : 257 trades, -0.004 %.
- 21:17 : B36 entre en jeu (mode actif, pas encore prouvée) : ✨ jouer contre (flux d'ordres 10 min et OBV 50 min) (force 1.8) ; stop 0.35 %, objectif 0.3 %, suiveur 0.12 %, 5 min maximum. Labo : -0.018 % puis +0.004 % par trade, frais déduits. Examen : 183 trades, -0.007 %.
- 21:17 : B35 entre en jeu (mode actif, pas encore prouvée) : ✨ jouer contre ((sortie de calme 100 min plus moyennes mobiles 1 min 40) renforcé par accélération 3 min 20) si heure de la journée (UTC, divisée par 2) 3 min 20 ≤ 10 (force 3.62), volume ≥ 1.2 fois la normale, confirmé par modele 5 min ≥ 0 ; stop 0.144 %, objectif 0.773 %, suiveur 0.052 %, 4 min 30 maximum. Labo : +0.008 % puis +0.017 % par trade, frais déduits. Examen : 231 trades, +0.003 %.
- 21:17 : B29 sort du jeu, +0.00 $ au total : aucun trade en 25 minutes, elle bloquait une place.
- 21:17 : B28 sort du jeu, +0.00 $ au total : aucun trade en 25 minutes, elle bloquait une place.
- 21:17 : B27 sort du jeu, -4.03 $ au total : aucun trade en 25 minutes, elle bloquait une place.
- 21:17 : B34 entre en jeu (mode actif, pas encore prouvée) : ✨ suivre (élan de tout le marché 20 min et repli dans la tendance 10 min) (force 1.8) ; stop 0.09 %, objectif 0.3 %, suiveur 0.12 %, 30 s maximum. Labo : -0.005 % puis -0.009 % par trade, frais déduits. Examen : 308 trades, -0.001 %.
- 21:17 : B33 entre en jeu (mode actif, pas encore prouvée) : ✨ suivre (pente de régression 100 min moins Bollinger 5 min) (force 1.8), volume ≥ 1.8 fois la normale ; stop 0.13 %, objectif 0.3 %, suiveur 0.5 %, 5 min maximum. Labo : -0.006 % puis +0.002 % par trade, frais déduits. Examen : 266 trades, -0.011 %.
- 21:17 : B32 entre en jeu (mode actif, pas encore prouvée) : ✨ jouer contre (flux d'ordres 50 min ou ((sortie de calme 20 min renforcé par support et résistance 20 min) ou accélération 10 min)) (force 3.62), volume ≥ 1.2 fois la normale, confirmé par modele 5 min ≥ 0 ; stop 0.15 %, objectif 0.274 %, suiveur 0.052 %, 4 min 30 maximum. Labo : +0.008 % puis +0.034 % par trade, frais déduits. Examen : 256 trades, -0.006 %.
- 21:02 : B31 entre en jeu (mode actif, pas encore prouvée) : ✨ jouer contre (chiffre rond 10 min ou OBV 1 min 40) (force 3.62), volume ≥ 0.7 fois la normale, confirmé par modele 5 min ≥ 0 ; stop 0.148 %, objectif 0.293 %, suiveur 0.052 %, 4 min 50 maximum. Labo : -0.005 % puis +0.005 % par trade, frais déduits. Examen : 189 trades, -0.014 %.
- 21:02 : B30 entre en jeu (mode actif, pas encore prouvée) : ✨ jouer contre (absorption 50 min ou ((sortie de calme 20 min renforcé par support et résistance 20 min) ou accélération 10 min)) (force 3.62), volume ≥ 1.2 fois la normale, confirmé par modele 5 min ≥ 0 ; stop 0.144 %, objectif 1.2 %, suiveur 0.052 %, 4 min 50 maximum. Labo : +0.011 % puis +0.031 % par trade, frais déduits. Examen : 259 trades, -0.005 %.
- 20:47 : B29 entre en jeu (mode actif, pas encore prouvée) : ✨ jouer contre (MFI 3 min 20 moins accélération 10 min) (force 1.81), tendance 100 min ≥ -3, volume ≥ 0.7 fois la normale, confirmé par pente 50 s ≥ -2 ; stop 0.35 %, objectif 0.2 %, suiveur 0.5 %, 30 s maximum. Labo : -0.014 % puis -0.010 % par trade, frais déduits. Examen : 564 trades, -0.009 %.
- 20:47 : B28 entre en jeu (mode actif, pas encore prouvée) : ✨ jouer contre (chiffre rond 10 min ou OBV 1 min 40) (force 3.62), volume ≥ 0.7 fois la normale, confirmé par modele 5 min ≥ 0 ; stop 0.148 %, objectif 0.293 %, suiveur 0.052 %, 4 min 50 maximum. Labo : -0.005 % puis +0.005 % par trade, frais déduits. Examen : 189 trades, -0.014 %.
- 20:47 : B26 sort du jeu, +0.00 $ au total : aucun trade en 25 minutes, elle bloquait une place.
- 20:47 : B25 sort du jeu, +0.00 $ au total : aucun trade en 25 minutes, elle bloquait une place.
- 20:47 : B24 sort du jeu, +0.00 $ au total : aucun trade en 25 minutes, elle bloquait une place.
- 20:32 : B27 entre en jeu (mode actif, pas encore prouvée) : ✨ suivre (mèches 3 min 20 3 min 20 après divergence prix et volume 10 min) (force 1.8) ; stop 0.06 %, objectif 0.8 %, suiveur 0.12 %, 1 min maximum. Labo : -0.004 % puis -0.004 % par trade, frais déduits. Examen : 209 trades, -0.008 %.
- 20:32 : B23 sort du jeu, +0.00 $ au total : aucun trade en 25 minutes, elle bloquait une place.
- 20:17 : B20 sort du jeu, +0.00 $ au total : aucun trade en 2 heures, elle bloquait une place.
- 20:17 : B26 entre en jeu (mode actif, pas encore prouvée) : ✨ jouer contre bougie englobante 5 min si volume 5 min ≥ 1.8 (force 1.8), sort si vwap 10 min se retourne de 1 ; stop 0.18 %, objectif 0.13 %, suiveur 0.3 %, 2 min maximum. Labo : -0.015 % puis -0.005 % par trade, frais déduits. Examen : 278 trades, -0.009 %.
- 20:17 : B25 entre en jeu (mode actif, pas encore prouvée) : ✨ jouer contre (écart aux autres cryptos 20 min plus OBV 3 min 20) si volume 10 min ≥ 0.7 (force 2.49) ; stop 0.25 %, objectif 0.13 %, suiveur 0.2 %, 1 min maximum. Labo : -0.022 % puis -0.002 % par trade, frais déduits. Examen : 206 trades, -0.013 %.
- 20:17 : B24 entre en jeu (mode actif, pas encore prouvée) : ✨ jouer contre ((sortie de calme 20 min renforcé par VWAP 20 min) ou ((sortie de calme 20 min renforcé par support et résistance 20 min) 3 min 20 après élan 1 min 40)) (force 3.71), volume ≥ 0.7 fois la normale, confirmé par modele 50 s ≥ 0 ; stop 0.129 %, objectif 0.269 %, suiveur 0.052 %, 4 min 50 maximum. Labo : +0.005 % puis +0.026 % par trade, frais déduits. Examen : 291 trades, -0.005 %.
- 20:02 : B19 sort du jeu, +0.00 $ au total : aucun trade en 2 heures, elle bloquait une place.
- 20:02 : B23 entre en jeu (mode actif, pas encore prouvée) : ✨ jouer contre ((sortie de calme 20 min renforcé par VWAP 20 min) ou ((sortie de calme 20 min renforcé par support et résistance 20 min) 3 min 20 après flux d'ordres 100 min)) (force 3.62), volume ≥ 1.2 fois la normale, confirmé par modele 50 s ≥ 0 ; stop 0.131 %, objectif 0.237 %, suiveur 0.052 %, 4 min 20 maximum. Labo : +0.003 % puis +0.029 % par trade, frais déduits. Examen : 272 trades, -0.005 %.
- 19:32 : B22 entre en jeu : ✨ jouer contre ((sortie de calme 20 min renforcé par support et résistance 10 min) ou (élan de tout le marché 20 min et Keltner 3 min 20)) (force 3.59), volume ≥ 1.2 fois la normale ; stop 0.232 %, objectif 0.259 %, suiveur 0.067 %, 9 min 30 maximum. Labo : +0.005 % puis +0.023 % par trade, frais déduits. Examen : 244 trades, +0.003 %.
- 19:16 : B18 sort du jeu, +2.45 $ au total : aucun trade en 2 heures, elle bloquait une place.
- 18:40 : B21 entre en jeu : ✨ jouer contre ((sortie de calme 20 min renforcé par support et résistance 10 min) ou (élan de tout le marché 20 min et Keltner 3 min 20)) (force 3.59), volume ≥ 1.2 fois la normale ; stop 0.232 %, objectif 0.259 %, suiveur 0.067 %, 9 min 30 maximum. Labo : +0.005 % puis +0.023 % par trade, frais déduits. Examen : 242 trades, +0.005 %.
- 18:11 : B15 sort du jeu, -29.70 $ au total : aucun trade en 25 minutes, elle bloquait une place.
- 18:11 : B7 sort du jeu, -3.69 $ au total : aucun trade en 2 heures, elle bloquait une place.
- 18:11 : B20 entre en jeu : ✨ jouer contre ((sortie de calme 20 min renforcé par support et résistance 10 min) ou Ichimoku 50 min) (force 3.59), volume ≥ 1.2 fois la normale, confirmé par ichimoku 50 min ≥ -2 ; stop 0.195 %, objectif 0.269 %, suiveur 0.067 %, 5 min maximum. Labo : +0.009 % puis +0.025 % par trade, frais déduits. Examen : 223 trades, +0.001 %.
- 17:55 : B19 entre en jeu : ✨ jouer contre ((sortie de calme 20 min renforcé par support et résistance 10 min) ou (élan de tout le marché 20 min et Keltner 3 min 20)) (force 3.59), volume ≥ 1.2 fois la normale ; stop 0.232 %, objectif 0.259 %, suiveur 0.067 %, 9 min 30 maximum. Labo : +0.005 % puis +0.023 % par trade, frais déduits. Examen : 242 trades, +0.005 %.
- 17:11 : B17 sort du jeu, -4.51 $ au total : une stratégie plus prometteuse prend sa place.
- 16:55 : B16 sort du jeu, -10.03 $ au total : aucun trade en 25 minutes, elle bloquait une place.
- 16:55 : B18 entre en jeu : ✨ jouer contre ((sortie de calme 20 min renforcé par support et résistance 10 min) ou Ichimoku 50 min) (force 3.59), volume ≥ 1.2 fois la normale, confirmé par ichimoku 50 min ≥ -2 ; stop 0.195 %, objectif 0.269 %, suiveur 0.067 %, 5 min maximum. Labo : +0.009 % puis +0.025 % par trade, frais déduits. Examen : 219 trades, +0.001 %.
- 16:25 : B17 entre en jeu (mode actif, pas encore prouvée) : jouer contre Chaikin 5 min (force 2.25), tendance 100 min ≥ -3, confirmé par rond 5 min ≥ -1 ; stop 0.13 %, objectif 0.13 %, suiveur 0.04 %, 2 min maximum. Labo : -0.014 % puis -0.009 % par trade, frais déduits. Examen : 407 trades, -0.011 %.
- 16:25 : B16 entre en jeu (mode actif, pas encore prouvée) : ✨ suivre modèle complet 3 min 20 si volume 3 min 20 ≥ 1.2 (force 1.8), tendance 100 min ≥ 0, volume ≥ 1.2 fois la normale ; stop 0.18 %, objectif 0.45 %, suiveur 0.3 %, 2 min maximum. Labo : +0.019 % puis +0.006 % par trade, frais déduits. Examen : 164 trades, -0.015 %.
- 16:25 : B15 entre en jeu (mode actif, pas encore prouvée) : suivre modèle complet 50 s (force 3), volume ≥ 1.2 fois la normale ; stop 0.13 %, objectif 0.3 %, suiveur 0.04 %, 5 min maximum. Labo : +0.005 % puis +0.005 % par trade, frais déduits. Examen : 245 trades, -0.011 %.
- 16:25 : B10 sort du jeu, +5.66 $ au total : aucun trade en 25 minutes, elle bloquait une place.
- 16:25 : B8 sort du jeu, -9.14 $ au total : aucun trade en 25 minutes, elle bloquait une place.
- 16:10 : B13 sort du jeu, +0.00 $ au total : aucun trade en 25 minutes, elle bloquait une place.
- 16:10 : B14 sort du jeu, -10.94 $ au total : perdante après 0 corrections, aucune version rentable trouvée.
- 15:57 : B7 perd 3.69 $ sur ses 9 derniers trades (il prévoyait +0.32 $). Diagnostic : mauvaise direction dès l'entrée : signal plus exigeant, tendance ou sens inverse. Correction 1 sur 2 : ✨ jouer contre ((sortie de calme 20 min renforcé par support et résistance 10 min) ou élan de tout le marché 100 min) (force 3.59), volume ≥ 1.2 fois la normale, confirmé par ichimoku 50 min ≥ -2 ; stop 0.173 %, objectif 1.097 %, suiveur 0.066 %, 5 min maximum.
- 15:50 : Je me trompe trop : mes promesses ne tiennent plus (0 %). Je continue sans argent jusqu'à redevenir fiable.
- 15:48 : B14 entre en jeu (mode actif, pas encore prouvée) : ✨ jouer contre ((bougie englobante 20 min renforcé par MFI 50 min) renforcé par Chaikin 50 min) (force 1.29), tendance 100 min ≥ -3 ; stop 0.18 %, objectif 0.2 %, suiveur 0.12 %, 2 min maximum. Labo : -0.009 % puis -0.013 % par trade, frais déduits. Examen : 572 trades, -0.002 %.
- 15:48 : B12 sort du jeu, -37.64 $ au total : perdante après 0 corrections, aucune version rentable trouvée.
- 15:40 : B13 entre en jeu (mode actif, pas encore prouvée) : ✨ suivre (mèches 3 min 20 3 min 20 après divergence prix et volume 10 min) (force 1.8), sort si vwap 50 min se retourne de 1 ; stop 0.25 %, objectif 0.2 %, suiveur 0.07 %, 2 min maximum. Labo : -0.008 % puis -0.006 % par trade, frais déduits. Examen : 211 trades, +0.003 %.
- 15:40 : B12 entre en jeu (mode actif, pas encore prouvée) : ✨ suivre modèle complet 10 min si volatilité (ATR) 10 min ≥ 1.4 (force 1.8) ; stop 0.35 %, objectif 0.8 %, suiveur 0.07 %, 1 min 30 maximum. Labo : +0.013 % puis -0.004 % par trade, frais déduits. Examen : 200 trades, +0.019 %.
- 15:40 : B9 sort du jeu, +1.04 $ au total : aucun trade en 25 minutes, elle bloquait une place.
- 15:30 : B11 sort du jeu, -13.65 $ au total : perdante après 0 corrections, aucune version rentable trouvée.
- 14:58 : B11 entre en jeu (mode actif, pas encore prouvée) : ✨ suivre ((mèches 20 min ou Bollinger 50 s) plus Ichimoku 3 min 20) si heure de la journée (UTC, divisée par 2) 50 s ≥ 6.5 (force 1.41), tendance 20 min ≥ 0.5 ; stop 0.25 %, objectif 0.8 %, suiveur 0.5 %, 1 min 30 maximum. Labo : -0.005 % puis -0.006 % par trade, frais déduits. Examen : 543 trades, -0.013 %.
- 14:58 : B10 entre en jeu (mode actif, pas encore prouvée) : ✨ suivre (pente de régression 100 min moins Bollinger 5 min) (force 1.8), volume ≥ 1.8 fois la normale ; stop 0.18 %, objectif 0.08 %, suiveur 0.5 %, 1 min maximum. Labo : -0.018 % puis -0.009 % par trade, frais déduits. Examen : 291 trades, -0.010 %.
- 14:58 : B9 entre en jeu (mode actif, pas encore prouvée) : ✨ jouer contre (flux d'ordres 10 min et OBV 50 min) (force 1.8), tendance 50 min ≥ -3 ; stop 0.18 %, objectif 0.3 %, suiveur 0.5 %, 30 s maximum. Labo : -0.012 % puis -0.011 % par trade, frais déduits. Examen : 597 trades, -0.006 %.
- 14:58 : B8 entre en jeu (mode actif, pas encore prouvée) : ✨ suivre (écart aux autres cryptos 20 min moins Bollinger 20 min) (force 2.54) ; stop 0.13 %, objectif 0.8 %, suiveur 0.5 %, 1 min maximum. Labo : -0.012 % puis -0.005 % par trade, frais déduits. Examen : 237 trades, -0.000 %.
- 14:58 : B6 sort du jeu, -14.13 $ au total : perdante après 0 corrections, aucune version rentable trouvée.
- 14:55 : B7 entre en jeu : ✨ jouer contre ((sortie de calme 20 min renforcé par support et résistance 10 min) ou élan de tout le marché 100 min) (force 3.59), volume ≥ 1.2 fois la normale, confirmé par ichimoku 50 min ≥ -2 ; stop 0.2 %, objectif 1.097 %, suiveur 0.066 %, 10 min maximum. Labo : +0.010 % puis +0.025 % par trade, frais déduits. Examen : 203 trades, +0.006 %.
- 14:55 : B5 sort du jeu, +0.00 $ au total : aucun trade en 25 minutes, elle bloquait une place.
- 14:55 : B4 sort du jeu, +0.00 $ au total : aucun trade en 25 minutes, elle bloquait une place.
- 14:55 : B3 sort du jeu, +0.00 $ au total : aucun trade en 25 minutes, elle bloquait une place.
- 14:55 : B1 sort du jeu, +0.00 $ au total : le banc d'essai a nettement mieux.
- 14:40 : B2 sort du jeu, +0.00 $ au total : aucun trade en 25 minutes, elle bloquait une place.
- 14:25 : B6 entre en jeu (mode actif, pas encore prouvée) : ✨ jouer contre (chiffre rond 10 min et accélération du flux 10 min) (force 1.93) ; stop 0.13 %, objectif 0.3 %, suiveur 0.04 %, 2 min maximum. Labo : -0.007 % puis -0.009 % par trade, frais déduits. Examen : 954 trades, -0.010 %.

## Derniers trades

| Heure | Trade | Tenu | Sortie | Prévu | Résultat | Ce qu'il en retient |
|---|---|---|---|---|---|---|
| 22:37:02 | ETH Short x100 (B21) | 7.4 min | stop suiveur | +0.00 $ | 🟢 +0.44 $ | bonne sortie, ça a encore baissé contre lui |
| 22:28:21 | ETH Short x100 (B42) | 1.0 min | durée | -0.00 $ | 🔴 -1.08 $ | bonne sortie, ça a encore baissé contre lui ; était en gain, gain rendu, à contre-tendance |
| 22:28:21 | BTC Short x100 (B42) | 1.0 min | durée | -0.00 $ | 🟢 +0.18 $ | sortie correcte |
| 22:27:01 | BTC Short x100 (B42) | 1.0 min | durée | -0.00 $ | 🟢 +0.41 $ | sorti trop tôt |
| 22:26:21 | ETH Short x100 (B42) | 1.0 min | durée | -0.00 $ | 🔴 -2.18 $ | bonne sortie, ça a encore baissé contre lui ; était en gain, gain rendu, à contre-tendance |
| 22:23:52 | ETH Short x100 (B43) | 1.5 min | durée | -0.00 $ | 🔴 -2.43 $ | bonne sortie, ça a encore baissé contre lui ; jamais en gain : mauvaise entrée, à contre-tendance |
| 22:23:22 | BTC Short x100 (B41) | 1.0 min | durée | -0.00 $ | 🔴 -1.67 $ | bonne sortie, ça a encore baissé contre lui ; jamais en gain : mauvaise entrée, à contre-tendance |
| 22:22:02 | BTC Short x100 (B42) | 1.0 min | durée | -0.00 $ | 🔴 -0.23 $ | bonne sortie, ça a encore baissé contre lui ; était en gain, gain rendu, à contre-tendance |
| 22:21:50 | ETH Short x100 (B21) | 1.0 min | stop suiveur | +0.00 $ | 🟢 +0.07 $ | sortie correcte |
| 22:12:22 | BTC Long x100 (B41) | 1.0 min | durée | -0.00 $ | 🟢 +1.96 $ | sorti trop tôt |
| 22:02:12 | BTC Short x100 (B41) | 1.0 min | durée | -0.00 $ | 🟢 +1.25 $ | bonne sortie, ça a encore baissé contre lui |
| 21:57:22 | BTC Short x100 (B41) | 1.0 min | durée | -0.00 $ | 🔴 -4.05 $ | bonne sortie, ça a encore baissé contre lui ; jamais en gain : mauvaise entrée |
| 21:54:42 | BTC Long x100 (B41) | 1.0 min | durée | -0.00 $ | 🟢 +0.15 $ | sorti trop tôt |
| 20:46:22 | ETH Short x100 (B21) | 8.5 min | stop suiveur | +0.00 $ | 🟢 +0.21 $ | sortie correcte |
| 20:37:34 | ETH Short x100 (B27) | 0.4 min | stop | -0.00 $ | 🔴 -4.03 $ | bonne sortie, ça a encore baissé contre lui ; jamais en gain : mauvaise entrée, à contre-tendance |
| 17:31:21 | ETH Long x100 (B15) | 0.7 min | stop suiveur | +0.00 $ | 🟢 +1.00 $ | sorti trop tôt |
| 17:30:28 | ETH Long x100 (B15) | 0.9 min | stop | +0.00 $ | 🔴 -7.76 $ | stop trop serré, le prix est reparti du bon côté ; était en gain, gain rendu, à contre-tendance |
| 17:29:14 | ETH Long x100 (B15) | 0.5 min | stop | +0.00 $ | 🔴 -7.53 $ | stop trop serré, le prix est reparti du bon côté ; était en gain, gain rendu, à contre-tendance |
| 17:24:13 | ETH Long x100 (B15) | 0.5 min | stop | +0.00 $ | 🔴 -7.91 $ | bonne sortie, ça a encore baissé contre lui ; jamais en gain : mauvaise entrée, à contre-tendance |
| 17:10:58 | ETH Long x100 (B17) | 0.4 min | stop | -0.00 $ | 🔴 -7.53 $ | stop trop serré, le prix est reparti du bon côté ; était en gain, gain rendu, à contre-tendance |
| 17:10:19 | ETH Long x100 (B17) | 1.5 min | stop | -0.00 $ | 🔴 -7.60 $ | stop trop serré, le prix est reparti du bon côté ; était en gain, gain rendu, à contre-tendance |
| 17:08:41 | BTC Long x100 (B18) | 0.5 min | stop suiveur | +0.00 $ | 🟢 +7.79 $ | sortie correcte |
| 17:08:40 | ETH Long x100 (B18) | 1.2 min | stop suiveur | +0.00 $ | 🟢 +4.86 $ | bonne sortie, ça a encore baissé contre lui |
| 17:07:51 | BTC Long x100 (B18) | 0.2 min | stop suiveur | +0.00 $ | 🟢 +0.34 $ | sorti trop tôt |
| 17:07:26 | BTC Long x100 (B18) | 0.4 min | stop suiveur | +0.00 $ | 🟢 +0.21 $ | sorti trop tôt |
| 17:06:18 | BTC Long x100 (B18) | 0.3 min | stop | +0.00 $ | 🔴 -10.75 $ | bonne sortie, ça a encore baissé contre lui ; était en gain, gain rendu, à contre-tendance |
| 17:06:00 | ETH Short x100 (B17) | 0.5 min | objectif | -0.00 $ | 🟢 +5.85 $ | sorti trop tôt |
| 16:57:36 | BTC Long x100 (B17) | 1.9 min | stop | -0.00 $ | 🔴 -7.50 $ | bonne sortie, ça a encore baissé contre lui ; était en gain, gain rendu, à contre-tendance |
| 16:55:25 | BTC Long x100 (B17) | 1.1 min | stop | -0.00 $ | 🔴 -7.50 $ | bonne sortie, ça a encore baissé contre lui ; était en gain, gain rendu, à contre-tendance |
| 16:54:02 | BTC Long x100 (B17) | 0.5 min | stop suiveur | -0.00 $ | 🟢 +1.17 $ | bonne sortie, ça a encore baissé contre lui |
| 16:53:23 | ETH Long x100 (B17) | 0.5 min | objectif | -0.00 $ | 🟢 +5.85 $ | bonne sortie, ça a encore baissé contre lui |
| 16:53:16 | BTC Long x100 (B17) | 0.3 min | objectif | -0.00 $ | 🟢 +5.88 $ | bonne sortie, ça a encore baissé contre lui |
| 16:52:43 | BTC Long x100 (B15) | 0.5 min | stop | +0.00 $ | 🔴 -7.50 $ | bonne sortie, ça a encore baissé contre lui ; était en gain, gain rendu, à contre-tendance |
| 16:32:12 | BTC Short x100 (B17) | 0.5 min | stop suiveur | -0.00 $ | 🟢 +3.61 $ | sorti trop tôt |
| 16:31:28 | BTC Short x100 (B17) | 0.8 min | objectif | -0.00 $ | 🟢 +5.88 $ | sorti trop tôt |
| 16:30:15 | BTC Short x100 (B17) | 0.9 min | stop suiveur | -0.00 $ | 🟢 +0.64 $ | sorti trop tôt |
| 16:29:10 | BTC Short x100 (B17) | 0.5 min | objectif | -0.00 $ | 🟢 +5.88 $ | sorti trop tôt |
| 16:28:33 | ETH Short x100 (B16) | 0.7 min | stop | -0.00 $ | 🔴 -10.03 $ | stop trop serré, le prix est reparti du bon côté ; était en gain, gain rendu |
| 16:28:28 | BTC Short x100 (B17) | 0.8 min | stop | -0.00 $ | 🔴 -7.50 $ | stop trop serré, le prix est reparti du bon côté ; était en gain, gain rendu |
| 16:27:25 | BTC Short x100 (B17) | 0.1 min | objectif | -0.00 $ | 🟢 +5.88 $ | sorti trop tôt |
| 16:27:03 | BTC Short x100 (B17) | 0.2 min | stop | -0.00 $ | 🔴 -7.50 $ | stop trop serré, le prix est reparti du bon côté ; jamais en gain : mauvaise entrée |
| 16:10:04 | BTC Long x100 (B14) | 0.5 min | stop | +0.00 $ | 🔴 -10.00 $ | stop trop serré, le prix est reparti du bon côté ; était en gain, gain rendu, à contre-tendance |
| 16:09:13 | BTC Long x100 (B14) | 1.0 min | stop | -0.00 $ | 🔴 -10.00 $ | bonne sortie, ça a encore baissé contre lui ; jamais en gain : mauvaise entrée |
| 16:07:52 | BTC Long x100 (B14) | 1.3 min | stop | -0.00 $ | 🔴 -10.00 $ | bonne sortie, ça a encore baissé contre lui ; était en gain, gain rendu |
| 16:06:05 | BTC Long x100 (B14) | 1.4 min | objectif | -0.00 $ | 🟢 +9.31 $ | bonne sortie, ça a encore baissé contre lui |
| 16:04:21 | BTC Long x100 (B14) | 1.7 min | stop suiveur | -0.00 $ | 🟢 +0.78 $ | bonne sortie, ça a encore baissé contre lui |
| 16:02:21 | BTC Long x100 (B14) | 2.0 min | durée | -0.00 $ | 🔴 -0.58 $ | bonne sortie, ça a encore baissé contre lui ; était en gain, gain rendu, à contre-tendance |
| 16:00:03 | BTC Long x100 (B14) | 0.5 min | stop suiveur | +0.00 $ | 🟢 +0.25 $ | sortie correcte |
| 15:59:18 | BTC Long x100 (B14) | 1.3 min | objectif | +0.00 $ | 🟢 +9.31 $ | sorti trop tôt |
| 15:57:49 | BTC Long x100 (B7) | 2.0 min | stop suiveur | +0.00 $ | 🟢 +10.90 $ | sorti trop tôt |
| 15:57:49 | ETH Long x100 (B7) | 2.5 min | stop suiveur | +0.00 $ | 🟢 +8.90 $ | sorti trop tôt |
| 15:55:03 | ETH Long x100 (B7) | 1.2 min | stop suiveur | +0.00 $ | 🟢 +6.00 $ | sorti trop tôt |
| 15:54:50 | BTC Long x100 (B7) | 3.5 min | stop suiveur | +0.00 $ | 🟢 +1.75 $ | sorti trop tôt |
| 15:52:48 | ETH Long x100 (B7) | 0.5 min | stop | +0.00 $ | 🔴 -12.41 $ | stop trop serré, le prix est reparti du bon côté ; jamais en gain : mauvaise entrée, à contre-tendance |
| 15:52:01 | ETH Long x100 (B7) | 0.5 min | stop | +0.00 $ | 🔴 -11.53 $ | stop trop serré, le prix est reparti du bon côté ; était en gain, gain rendu, à contre-tendance |
| 15:51:19 | ETH Long x100 (B7) | 0.1 min | stop | +0.00 $ | 🔴 -11.03 $ | bonne sortie, ça a encore baissé contre lui ; jamais en gain : mauvaise entrée, à contre-tendance |
| 15:50:59 | ETH Long x100 (B7) | 0.6 min | stop suiveur | +0.00 $ | 🟢 +2.54 $ | bonne sortie, ça a encore baissé contre lui |
| 15:50:11 | ETH Long x100 (B8) | 1.0 min | stop | +0.27 $ | 🔴 -7.53 $ | bonne sortie, ça a encore baissé contre lui ; était en gain, gain rendu, à contre-tendance |
| 15:49:35 | BTC Long x100 (B10) | 0.2 min | objectif | -0.20 $ | 🟢 +3.41 $ | bonne sortie, ça a encore baissé contre lui |
| 15:48:41 | BTC Long x100 (B12) | 1.5 min | durée | +0.60 $ | 🔴 -2.08 $ | bonne sortie, ça a encore baissé contre lui ; était en gain, gain rendu |
| 15:48:09 | ETH Long x100 (B12) | 1.1 min | stop | +0.31 $ | 🔴 -18.53 $ | bonne sortie, ça a encore baissé contre lui ; était en gain, gain rendu |
| 15:46:55 | BTC Long x100 (B12) | 0.4 min | stop suiveur | +0.31 $ | 🟢 +3.23 $ | bonne sortie, ça a encore baissé contre lui |
| 15:46:41 | ETH Long x100 (B10) | 1.0 min | objectif | -0.34 $ | 🟢 +3.40 $ | bonne sortie, ça a encore baissé contre lui |
| 15:46:13 | BTC Long x100 (B12) | 0.4 min | stop suiveur | +0.31 $ | 🟢 +2.78 $ | bonne sortie, ça a encore baissé contre lui |
| 15:45:32 | BTC Long x100 (B12) | 1.5 min | durée | +0.17 $ | 🔴 -3.16 $ | bonne sortie, ça a encore baissé contre lui ; jamais en gain : mauvaise entrée, à contre-tendance |
| 15:44:22 | ETH Long x100 (B12) | 1.5 min | durée | -0.06 $ | 🔴 -12.08 $ | bonne sortie, ça a encore baissé contre lui ; était en gain, gain rendu |
| 15:42:42 | BTC Long x100 (B12) | 1.5 min | durée | -0.06 $ | 🔴 -3.98 $ | bonne sortie, ça a encore baissé contre lui ; était en gain, gain rendu |
| 15:42:31 | ETH Long x100 (B12) | 1.5 min | durée | -0.06 $ | 🔴 -3.82 $ | bonne sortie, ça a encore baissé contre lui ; était en gain, gain rendu |
| 15:39:18 | BTC Short x100 (B7) | 0.3 min | stop suiveur | +0.32 $ | 🟢 +1.20 $ | sorti trop tôt |
| 15:36:30 | ETH Long x100 (B10) | 0.3 min | objectif | -0.27 $ | 🟢 +3.40 $ | sorti trop tôt |
| 15:35:58 | BTC Long x100 (B10) | 0.6 min | objectif | -0.14 $ | 🟢 +3.42 $ | sorti trop tôt |
| 15:35:51 | ETH Long x100 (B10) | 1.0 min | durée | -0.14 $ | 🔴 -1.37 $ | sorti trop tôt ; était en gain, gain rendu |
| 15:31:04 | ETH Short x100 (B8) | 0.5 min | stop | -0.13 $ | 🔴 -7.53 $ | stop trop serré, le prix est reparti du bon côté ; était en gain, gain rendu, à contre-tendance |
| 15:31:04 | BTC Short x100 (B10) | 0.5 min | stop | -0.28 $ | 🔴 -10.00 $ | stop trop serré, le prix est reparti du bon côté ; était en gain, gain rendu, à contre-tendance |
| 15:30:14 | BTC Short x100 (B11) | 1.4 min | stop | -0.26 $ | 🔴 -15.31 $ | bonne sortie, ça a encore baissé contre lui ; était en gain, gain rendu |
| 15:30:12 | ETH Short x100 (B11) | 0.8 min | stop | -0.12 $ | 🔴 -13.53 $ | stop trop serré, le prix est reparti du bon côté ; était en gain, gain rendu |
| 15:26:12 | BTC Long x100 (B8) | 1.0 min | durée | -0.31 $ | 🟢 +5.92 $ | sorti trop tôt |
| 15:25:15 | ETH Long x100 (B10) | 0.4 min | objectif | -0.28 $ | 🟢 +3.40 $ | sorti trop tôt |
| 15:24:52 | BTC Short x100 (B11) | 1.5 min | durée | -0.28 $ | 🟢 +10.67 $ | bonne sortie, ça a encore baissé contre lui |
| 15:23:42 | ETH Short x100 (B11) | 1.5 min | durée | -0.28 $ | 🔴 -0.06 $ | bonne sortie, ça a encore baissé contre lui ; était en gain, gain rendu |
| 15:23:02 | BTC Short x100 (B11) | 1.5 min | durée | -0.28 $ | 🟢 +2.98 $ | sorti trop tôt |
| 15:14:12 | ETH Long x100 (B11) | 1.5 min | durée | -0.28 $ | 🔴 -0.94 $ | bonne sortie, ça a encore baissé contre lui ; était en gain, gain rendu |
| 15:12:32 | BTC Long x100 (B11) | 1.5 min | durée | -0.15 $ | 🔴 -0.13 $ | bonne sortie, ça a encore baissé contre lui ; était en gain, gain rendu |
| 15:12:12 | ETH Long x100 (B11) | 1.5 min | durée | -0.15 $ | 🔴 -0.46 $ | bonne sortie, ça a encore baissé contre lui ; était en gain, gain rendu |
| 15:10:02 | ETH Long x100 (B11) | 1.5 min | durée | -0.30 $ | 🟢 +5.67 $ | sorti trop tôt |
| 15:08:12 | ETH Long x100 (B9) | 0.5 min | durée | -0.18 $ | 🔴 -0.70 $ | sorti trop tôt ; était en gain, gain rendu |
| 15:07:22 | ETH Long x100 (B9) | 0.5 min | durée | -0.26 $ | 🟢 +1.73 $ | sorti trop tôt |
| 15:04:02 | BTC Long x100 (B11) | 1.5 min | durée | -0.30 $ | 🔴 -10.04 $ | sorti trop tôt ; jamais en gain : mauvaise entrée |
| 15:01:42 | ETH Long x100 (B11) | 1.5 min | durée | -0.30 $ | 🟢 +5.04 $ | bonne sortie, ça a encore baissé contre lui |
| 15:01:42 | BTC Long x100 (B11) | 1.5 min | durée | -0.19 $ | 🟢 +3.00 $ | bonne sortie, ça a encore baissé contre lui |
| 14:59:52 | ETH Long x100 (B11) | 1.5 min | durée | -0.30 $ | 🔴 -0.82 $ | bonne sortie, ça a encore baissé contre lui ; était en gain, gain rendu |
| 14:59:42 | BTC Long x100 (B11) | 1.5 min | durée | -0.19 $ | 🟢 +0.27 $ | bonne sortie, ça a encore baissé contre lui |
| 14:58:02 | ETH Short x100 (B6) | 2.0 min | durée | -0.17 $ | 🔴 -1.86 $ | bonne sortie, ça a encore baissé contre lui ; était en gain, gain rendu, à contre-tendance |
| 14:57:52 | BTC Short x100 (B6) | 2.0 min | durée | -0.18 $ | 🔴 -0.39 $ | bonne sortie, ça a encore baissé contre lui ; était en gain, gain rendu, à contre-tendance |
| 14:54:01 | ETH Long x100 (B6) | 2.0 min | durée | -0.31 $ | 🔴 -1.68 $ | sorti trop tôt ; était en gain, gain rendu |
| 14:47:37 | BTC Short x100 (B6) | 1.4 min | stop | -0.35 $ | 🔴 -7.50 $ | stop trop serré, le prix est reparti du bon côté ; était en gain, gain rendu |
| 14:44:11 | BTC Long x100 (B6) | 2.0 min | durée | -0.31 $ | 🔴 -0.77 $ | sorti trop tôt ; était en gain, gain rendu |
| 14:41:51 | BTC Long x100 (B6) | 2.0 min | durée | -0.19 $ | 🟢 +4.38 $ | sorti trop tôt |
| 14:39:31 | BTC Long x100 (B6) | 2.0 min | durée | -0.36 $ | 🔴 -3.24 $ | sorti trop tôt ; jamais en gain : mauvaise entrée, à contre-tendance |
| 14:38:06 | ETH Long x100 (B6) | 0.9 min | stop | -0.30 $ | 🔴 -7.53 $ | stop trop serré, le prix est reparti du bon côté ; jamais en gain : mauvaise entrée |

Coût compté par trade, aller-retour : BTC 0.0100 %, ETH 0.0107 % de la position : vrai spread, plus 0,01 % pour l'écart de prix de la plateforme. Aucun frais d'ouverture. La plateforme garde 2 % de chaque gain, déjà déduits. Un stop sort en plus 0,01 % moins bien que prévu.

Technique : 13612 relevés, 0 erreurs. Labo : 2280567 essais réels, 2279554 sur faux marché. 

