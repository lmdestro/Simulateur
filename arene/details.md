# Détails

Résultat cumulé, toutes remises comprises : **+0.00 $** en 0 trades, dont 0 gagnants. 0.3 h simulées.

## Stratégies en jeu

Il cherche une ouverture toutes les 10 secondes sur BTC et ETH. Les trades ouverts sont surveillés chaque seconde.

✨ = stratégie qu'il a inventée, à partir de 37 indicateurs et 22 stratégies classiques.

- **B1** : ✨ jouer contre (moyennes mobiles 1 min 40 renforcé par (cassure (Donchian) 100 min plus élan 100 min)) (force 3.89), volume ≥ 1.8 fois la normale ; stop 0.213 %, objectif 1.2 %, suiveur 0.088 %, 40 s maximum. Depuis son dernier réglage : 0 trades, +0.00 $. Corrections : 0. Attendu : +0.031 % du prix par trade. Note 3.31.  Sur prix inédits : 195 trades, +0.004 % en moyenne.

🏆 = meilleure que la chance. Note à atteindre : 4.84. 173786 stratégies testées sur 15 jours de vrais prix, par tranches de 10 secondes. Examens passés : 12, réussis : 5 (42 %). Sur un faux marché, où tout est dû à la chance : 0 sur 12 (0 %).

## Banc d'essai

Stratégies suivies sans argent, jugées sur 3 jours de prix cachés à la recherche, puis sur les nouveaux prix. Il faut y gagner nettement, sur au moins 40 trades, pour jouer avec de l'argent.

| Règles | Note | Prix inédits |
|---|---|---|
| ✨ jouer contre (Bollinger 50 min renforcé par sortie de calme 20 min) (force 4.67), volume ≥ 1.2 fois la normale ; stop 0.09 %, objectif 0.8 %, suiveur 0.04 %, 9 min 40 maximum | 3.39 | 375 trades, -0.009 % |
| ✨ jouer contre (Keltner 10 min et (élan du Bitcoin 5 min plus MACD 50 min)) (force 3.77), volume ≥ 3 fois la normale, confirmé par stochastique 10 min ≥ -2 ; stop 0.159 %, objectif 0.795 %, suiveur 0.048 %, 8 min 30 maximum | 3.30 | 163 trades, -0.001 % |
| ✨ jouer contre ((sortie de calme 20 min renforcé par moyennes mobiles 50 s) plus (chiffre rond 50 s ou sortie de calme 20 min)) (force 4.73), volume ≥ 1.2 fois la normale ; stop 0.147 %, objectif 0.57 %, suiveur 0.067 %, 10 min maximum | 3.44 | 180 trades, +0.006 % |
| ✨ jouer contre ((sortie de calme 20 min renforcé par moyennes mobiles 50 s) plus (Bollinger 10 min ou sortie de calme 20 min)) (force 4.73), volume ≥ 1.2 fois la normale ; stop 0.219 %, objectif 1.2 %, suiveur 0.067 %, 8 min 40 maximum | 3.42 | 204 trades, +0.006 % |
| ✨ jouer contre (((sortie de calme 20 min plus DMI 3 min 20) renforcé par mèches 50 s) ou (élan de tout le marché 20 min et élan 5 min)) (force 5.02), volume ≥ 1.8 fois la normale ; stop 0.147 %, objectif 0.852 %, suiveur 0.047 %, 2 min 40 maximum | 3.34 | 176 trades, -0.006 % |
| ✨ jouer contre ((DMI 20 min et Keltner 3 min 20) et (élan du Bitcoin 5 min plus MACD 50 min)) (force 3.94), volume ≥ 1.2 fois la normale ; stop 0.211 %, objectif 1.148 %, suiveur 0.067 %, 9 min 30 maximum | 3.95 | 121 trades, +0.002 % |
| ✨ jouer contre ((sortie de calme 20 min renforcé par moyennes mobiles 1 min 40) et (élan de tout le marché 20 min et élan 5 min)) (force 5.04), volume ≥ 1.2 fois la normale ; stop 0.144 %, objectif 0.605 %, suiveur 0.058 %, 8 min 40 maximum | 3.62 | 143 trades, -0.011 % |
| ✨ jouer contre ((sortie de calme 20 min renforcé par moyennes mobiles 1 min 40) plus (Bollinger 10 min ou RSI 10 min)) (force 4.73), volume ≥ 1.2 fois la normale ; stop 0.213 %, objectif 0.233 %, suiveur 0.068 %, 8 min 40 maximum | 3.38 | 189 trades, +0.000 % |
| ✨ jouer contre (élan de tout le marché 20 min et Keltner 10 min) (force 3.31), volume ≥ 1.2 fois la normale ; stop 0.171 %, objectif 1.2 %, suiveur 0.054 %, 1 min 10 maximum | 3.49 | 295 trades, -0.007 % |

## Apprenties (sans argent)

- **A1** : ✨ suivre (élan de tout le marché 20 min et repli dans la tendance 10 min) (force 1.8), volume ≥ 0.7 fois la normale ; stop 0.13 %, objectif 0.45 %, suiveur 0.04 %, 3 min maximum. Examen : 209 trades, -0.008 %. 
- **A2** : ✨ suivre (élan 100 min moins VWAP 10 min) (force 1.8), sort si vwap 20 min se retourne de 1 ; stop 0.06 %, objectif 0.3 %, suiveur 0.3 %, 5 min maximum. Examen : 311 trades, -0.013 %. 
- **A5** : ✨ jouer contre (moyennes mobiles 1 min 40 renforcé par (cassure (Donchian) 100 min plus élan 100 min)) (force 3.89), volume ≥ 1.8 fois la normale ; stop 0.213 %, objectif 1.2 %, suiveur 0.088 %, 40 s maximum. Examen : 195 trades, +0.004 %. 

## Meilleures au labo

| Règles | Note | Apprentissage | Contrôle | Trades par jour |
|---|---|---|---|---|
| ✨ jouer contre ((sortie de calme 20 min renforcé par support et résistance 10 min) ou (élan de tout le marché 20 min et Keltner 3 min 20)) (force 3.59), volume ≥ 1.2 fois la normale ; stop 0.232 %, objectif 0.259 %, suiveur 0.067 %, 9 min 30 maximum | 4.65 | +0.006 % | +0.037 % | 90 |
| ✨ jouer contre ((sortie de calme 20 min renforcé par support et résistance 10 min) ou (élan de tout le marché 20 min et Keltner 3 min 20)) (force 3.59), volume ≥ 1.2 fois la normale ; stop 0.232 %, objectif 0.268 %, suiveur 0.067 %, 9 min 30 maximum | 4.64 | +0.006 % | +0.038 % | 89 |
| ✨ jouer contre ((sortie de calme 20 min renforcé par support et résistance 10 min) ou (élan de tout le marché 20 min et Keltner 3 min 20)) (force 3.59), volume ≥ 1.2 fois la normale ; stop 0.207 %, objectif 0.283 %, suiveur 0.067 %, 9 min 30 maximum | 4.64 | +0.005 % | +0.036 % | 93 |
| ✨ jouer contre ((sortie de calme 20 min renforcé par support et résistance 10 min) ou (élan de tout le marché 20 min et Keltner 3 min 20)) (force 3.59), volume ≥ 1.2 fois la normale ; stop 0.232 %, objectif 0.273 %, suiveur 0.067 %, 9 min 30 maximum | 4.63 | +0.007 % | +0.038 % | 89 |
| ✨ jouer contre ((sortie de calme 20 min renforcé par support et résistance 10 min) ou (élan de tout le marché 20 min et Keltner 10 min)) (force 3.59), volume ≥ 1.2 fois la normale ; stop 0.251 %, objectif 0.268 %, suiveur 0.067 %, 9 min 30 maximum | 4.63 | +0.007 % | +0.034 % | 94 |
| ✨ jouer contre ((sortie de calme 20 min renforcé par support et résistance 10 min) ou (élan de tout le marché 20 min et Keltner 3 min 20)) (force 3.59), volume ≥ 1.2 fois la normale ; stop 0.251 %, objectif 0.268 %, suiveur 0.067 %, 9 min 30 maximum | 4.62 | +0.006 % | +0.039 % | 88 |
| ✨ jouer contre ((sortie de calme 20 min renforcé par support et résistance 10 min) ou (élan de tout le marché 20 min et Keltner 3 min 20)) (force 3.59), volume ≥ 1.2 fois la normale ; stop 0.194 %, objectif 0.283 %, suiveur 0.067 %, 9 min 30 maximum | 4.62 | +0.004 % | +0.035 % | 95 |
| ✨ jouer contre ((sortie de calme 20 min renforcé par support et résistance 10 min) ou (élan de tout le marché 20 min et Keltner 10 min)) (force 3.59), volume ≥ 1.2 fois la normale ; stop 0.251 %, objectif 0.272 %, suiveur 0.067 %, 9 min 30 maximum | 4.62 | +0.007 % | +0.033 % | 94 |

## Pourquoi les trades se ferment

| Sortie | Nombre | Résultat |
|---|---|---|

## Journal

- 13:05 : B1 entre en jeu : ✨ jouer contre (moyennes mobiles 1 min 40 renforcé par (cassure (Donchian) 100 min plus élan 100 min)) (force 3.89), volume ≥ 1.8 fois la normale ; stop 0.213 %, objectif 1.2 %, suiveur 0.088 %, 40 s maximum. Labo : +0.002 % puis +0.031 % par trade, frais déduits. Examen : 195 trades, +0.004 %.

## Derniers trades

| Heure | Trade | Tenu | Sortie | Prévu | Résultat | Ce qu'il en retient |
|---|---|---|---|---|---|---|

Coût compté par trade, aller-retour : BTC 0.0100 %, ETH 0.0106 % de la position : vrai spread, plus 0,01 % pour l'écart de prix de la plateforme. Aucun frais d'ouverture. La plateforme garde 2 % de chaque gain, déjà déduits. Un stop sort en plus 0,01 % moins bien que prévu.

Technique : 1016 relevés, 0 erreurs. Labo : 173786 essais réels, 173765 sur faux marché. 

