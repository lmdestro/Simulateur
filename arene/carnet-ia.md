# Ce que l'IA apprend

Après chaque trade (ou 20 minutes sans position), elle cherche ce qui a marché ou raté et réécrit ses règles.

## Version 2 (26/12 23:11), approche : suivi de tendance

Résultat avec ces règles : 18 trades, 2 gagnants, moyenne -10.25% par trade, total -92.23$.

Son bilan : 3 trades, 0 gagnants, moyenne -13.66% par trade, total -20.49$

Causes des pertes, selon elle :

- JUP short x10: Entrée collée à un support, stop trop serré (0.5%) par rapport à l'agitation normale (0.5%), levier 10, graphique à l'entrée score +3/5 dans le s
- >// Entrée collée à l'obstacle, stop trop serré, levier 10, graphique à l'entrée favorable, volume normal.
- ZRO short x10: Entrée collée à un support, stop trop serré (1%) par rapport à l'agitation normale (0.8%), levier 10, graphique à l'entrée score +5/5 dans le sen
- >// Entrée collée à l'obstacle, stop trop serré, levier 10, graphique à l'entrée favorable, volume faible.

Ses nouvelles règles :

- Sens du trade: Préférer les longs au-dessus de la MA200 1h et les shorts en dessous
- Entrée: Utiliser des signaux de graphique (score graphique, croisement MACD, rebond sur moyenne mobile) avec un volume suffisant (x1,5 minimum)
- Levier: 10 si le score est de 3 à 5, 20 si le score est de 4 ou 5
- Stop: 0,5 à 1,2 % du prix, ajusté en fonction de l'agitation du marché (stop de 1% plus petit que l'agitation normale sur 1h)
- Objectif: 0,8 à 2 % du prix, ajusté en fonction des conditions du marché
- Mise: 50$

## Version 1 (au départ), approche : suivi de tendance

Résultat avec ces règles : 4 trades, 1 gagnants, moyenne -4.68% par trade, total -9.36$.

Son bilan : Bases souples et très agressives données au départ. Mise fixe de 50 $. Levier, stop et objectif : à elle de juger.

- Lire d'abord le graphique : long si le score est de +2 ou plus, short s'il est de -2 ou moins
- Tendance de fond : préférer les longs au-dessus de la MA200 1h et les shorts en dessous
- Signaux d'entrée : croisement du MACD, croix dorée ou croix de la mort, rebond sur la MA20, la MA50 ou la MA200, avec du volume
- Rebonds : long près d'un support ou sous 5 de Bollinger avec un marteau, short près d'une résistance ou au-dessus de 95 avec une étoile filante
- Plusieurs trades à chaque décision ; objectif de 0,8 à 2 % du prix, stop de 0,5 à 1,2 %, levier 20 si le score est de 4 ou 5, sinon 10
- Fermer dès que le graphique se retourne et réutiliser l'argent

## Approches essayées

| Approche | Trades | Gagnants | Moyenne par trade | Total |
|---|---|---|---|---|
| suivi de tendance (en cours) | 22 | 3 | -9.24 % | -101.59 $ |

Elle peut abandonner une approche seulement après 8 trades, et si elle perd.

## Ce qui gagne et ce qui perd

- long : 17 trades, 2 gagnants, moyenne -10.66% par trade, total -90.64$
- short : 5 trades, 1 gagnants, moyenne -4.38% par trade, total -10.95$
- dans le sens de 1h et 4h : 9 trades, 0 gagnants, moyenne -15.77% par trade, total -70.97$
- contre 1h ou 4h : 13 trades, 3 gagnants, moyenne -4.71% par trade, total -30.62$
- levier 10 : 9 trades, 2 gagnants, moyenne -3.59% par trade, total -16.14$
- levier 20 : 13 trades, 1 gagnants, moyenne -13.15% par trade, total -85.44$
- avec la MA200 1h : 13 trades, 2 gagnants, moyenne -10.50% par trade, total -68.25$
- contre la MA200 1h : 9 trades, 1 gagnants, moyenne -7.41% par trade, total -33.34$
- score graphique 3 à 5 dans le sens du trade : 10 trades, 1 gagnants, moyenne -11.12% par trade, total -55.61$
- score graphique négatif dans le sens du trade : 7 trades, 2 gagnants, moyenne -1.88% par trade, total -6.57$
- MACD qui vient de croiser dans le bon sens : 2 trades, 0 gagnants, moyenne -15.00% par trade, total -15.00$
- volume fort à l'entrée (x1,5 et plus) : 5 trades, 1 gagnants, moyenne -7.24% par trade, total -18.09$
- volume faible (moins de x0,8) : 7 trades, 0 gagnants, moyenne -10.61% par trade, total -37.13$
- entrée collée à une résistance (long) ou un support (short) : 18 trades, 2 gagnants, moyenne -9.33% par trade, total -84.00$
- moins de 15 min : 5 trades, 0 gagnants, moyenne -11.43% par trade, total -28.58$
- 15 min et plus : 17 trades, 3 gagnants, moyenne -8.59% par trade, total -73.00$
- sortie au stop : 16 trades, 0 gagnants, moyenne -14.63% par trade, total -117.03$
- sortie à l'objectif : 3 trades, 3 gagnants, moyenne +17.79% par trade, total +26.68$
- sortie décidée par toi : 3 trades, 0 gagnants, moyenne -7.49% par trade, total -11.24$

## Analyse de chaque trade

**27/12 00:53, ENA : estimé +0.9 %, obtenu +14.5 % (+7.25 $)**

- Bilan : 11 trades, 2 gagnants, moyenne -7.05% par trade, total -38.79$
- Ce qui marche : Sortir à l'objectif : 2 trades, 2 gagnants, moyenne +18.38% par trade, total +18.38$
- Cause selon l'IA : JUP short x10 : Le sens du trade était mauvais (short), le prix a rebondi après la sortie. Entrée trop tardive, stop trop serré.
- Cause selon l'IA : ZRO short x10 : Le sens du trade était mauvais (short), le prix a rebondi après la sortie. Entrée trop tardive, stop trop serré.
- Cause selon l'IA : TAO long x20 : Le levier était trop important (20), ce qui a amplifié la perte. Le stop était trop serré.
- Cause selon l'IA : ZEC long x20 : Le levier était trop important (20), ce qui a amplifié la perte. Le stop était trop serré.
- Cause selon l'IA : NEAR long x20 : Le levier était trop important (20), ce qui a amplifié la perte. Le stop était trop serré.
- Cause selon l'IA : ALGO long x10 : Le levier était trop important (10), ce qui a amplifié la perte. Le stop était trop serré. Entrée trop tardive, stop trop serré.
- Décision : règles gardées

**27/12 00:15, GRAM : estimé +1.5 %, obtenu -6.5 % (-3.27 $)**

- Bilan : 1 gagnant, 9 perdants, -46.04$ sur 10 trades
- Ce qui marche : STRK long x20 : Entrée collée à une résistance, stop -1% objectif +1.2% : Entrée collée à un obstacle et stop correctement ajusté.
- Enquête GRAM : volume pendant le trade : x1.0 la normale (x2.5 à l'entrée) ; part des achats pendant le trade : 61% ; Bitcoin a fait +0.16% pendant le trade : le marché entier est allé contre toi ; support à 0.14% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; stop de 0.5% plus petit que l'agitation normale sur 1h (0.8%) ; graphique à l'entrée : score +5/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- Cause selon l'IA : JUP short x10 : Volume x2.1, stop -0.5% objectif +1.5% : Volume élevé mais stop trop serré (le prix a reparti dans mon sens après la sortie).
- Cause selon l'IA : ZRO short x10 : Volume x1.0, stop -1% objectif +1.5% : Volume insuffisant et stop trop serré (le prix a reparti dans mon sens après la sortie).
- Cause selon l'IA : TAO long x20 : Volume x1.1, stop -1% objectif +1.5% : Volume insuffisant et stop trop serré (le prix a reparti dans mon sens après la sortie).
- Cause selon l'IA : ZEC long x20 : Volume x1.5, stop -0.5% objectif +1.5% : Volume élevé mais stop trop serré (le prix a reparti dans mon sens après la sortie).
- Cause selon l'IA : NEAR long x20 : Volume x0.6, stop -0.6% objectif +1.5% : Volume insuffisant et stop trop serré (le prix a reparti dans mon sens après la sortie).
- Cause selon l'IA : ALGO long x10 : Volume x0.5, stop -0.5% objectif +1.5% : Volume insuffisant et stop trop serré (le prix a reparti dans mon sens après la sortie).
- Décision : règles gardées

**26/12 23:58, TAO : estimé +2.5 %, obtenu -13.5 % (-6.76 $)**

- Bilan : 9 trades, 1 gagnant, moyenne -9.50% par trade, total -42.76$
- Ce qui marche : Les trades longs avec un bon score graphique et un volume suffisant ont tendance à réussir. Le MACD qui vient de croiser dans le bon sens semble être un bon indicateur.
- Enquête TAO : volume pendant le trade : x2.9 la normale (x1.6 à l'entrée) ; part des achats pendant le trade : 51% ; Bitcoin a fait +0.17% pendant le trade : le marché entier est allé contre toi ; support à 3.43% du prix d'entrée ; stop de 1.2% plus petit que l'agitation normale sur 1h (1.5%) ; graphique à l'entrée : score +1/5 dans ton sens ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- Cause selon l'IA : JUP short x10 : le prix a fait +0.46% après la sortie, indiquant un stop trop serré. Le volume était faible (x2.1) et le score graphique négatif, ce qui a peut-
- Cause selon l'IA : ZRO short x10 : le prix a fait +1.44% après la sortie, indiquant un stop trop serré. Le volume était faible (x1.0) et le score graphique très négatif (-5), ce q
- Décision : règles gardées

**26/12 23:35, ZEC : estimé +1.5 %, obtenu -15.7 % (-7.87 $) ; NEAR : estimé +1 %, obtenu -14.5 % (-7.25 $) ; ALGO : estimé +0.7 %, obtenu -7.5 % (-3.77 $) ; INJ : estimé +1 %, obtenu -15.5 % (-7.76 $)**

- Bilan : 5 trades, 1 gagnant, moyenne -6.89% par trade, total -17.23$
- Ce qui marche : STRK long x20: Bonne entrée, objectif atteint. Le trade a été bien géré.
- Enquête ZEC : volume pendant le trade : x0.7 la normale (x1.5 à l'entrée) ; part des achats pendant le trade : 42% ; Bitcoin a fait -0.35% pendant le trade : le marché entier est allé contre toi ; résistance à 0.62% du prix d'entrée, avant ton objectif de 1.5% ; stop de 0.5% plus petit que l'agitation normale sur 1h (0.6%) ; graphique à l'entrée : score -3/5 dans ton sens : tu es entré contre le graphique ; actualité sur ce coin : aucune trouvée
- Enquête NEAR : volume pendant le trade : x1.2 la normale (x0.6 à l'entrée) ; part des achats pendant le trade : 28% ; Bitcoin a fait -0.50% pendant le trade : le marché entier est allé contre toi ; résistance à 0.13% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; stop de 0.6% plus petit que l'agitation normale sur 1h (0.6%) ; graphique à l'entrée : score +3/5 dans ton sens ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- Enquête ALGO : volume pendant le trade : x1.0 la normale (x0.5 à l'entrée) ; part des achats pendant le trade : 50% ; Bitcoin a fait -0.26% pendant le trade : le marché entier est allé contre toi ; résistance à 0.28% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; stop de 0.5% plus petit que l'agitation normale sur 1h (0.7%) ; graphique à l'entrée : score -1/5 dans ton sens : tu es entré contre le graphique ; actualité sur ce coin : aucune trouvée
- Enquête INJ : volume pendant le trade : x0.3 la normale (x0.2 à l'entrée) ; part des achats pendant le trade : 37% ; Bitcoin a fait -0.47% pendant le trade : le marché entier est allé contre toi ; résistance à 0.21% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score +5/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- Cause selon l'IA : JUP short x10: Entrée trop tardive, stop trop serré. Le prix a reparti dans le sens du trade après la sortie.
- Cause selon l'IA : ZRO short x10: Mauvais sens par rapport à la tendance, stop trop serré. Le prix a reparti dans le sens du trade après la sortie.
- Cause selon l'IA : TAO long x20: Mauvais sens par rapport à la tendance, stop trop serré. Le prix a reparti dans le sens du trade après la sortie.
- Cause selon l'IA : ZEC long x20: Mauvais sens par rapport à la tendance, stop trop serré. Le prix a reparti dans le sens du trade après la sortie.
- Décision : règles gardées

**26/12 23:11, JUP : estimé +1.5 %, obtenu -6.1 % (-3.05 $) ; ZRO : estimé +1.5 %, obtenu -12.3 % (-6.17 $) ; TAO : estimé +1.5 %, obtenu -22.5 % (-11.26 $) ; STRK : estimé +1.2 %, obtenu +22.3 % (+11.13 $)**

- Bilan : 3 trades, 0 gagnants, moyenne -13.66% par trade, total -20.49$
- Ce qui marche : Suivre la tendance de fond, utiliser des leviers adaptés aux conditions du marché, ajuster les stops en fonction de l'agitation du marché, utiliser un volume suffisant pour la taille du trade.
- Enquête JUP : volume pendant le trade : x2.0 la normale (x2.1 à l'entrée) ; part des achats pendant le trade : 74% ; Bitcoin a fait +0.24% pendant le trade : le marché entier est allé contre toi ; support à 0.05% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score +3/5 dans ton sens ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- Enquête ZRO : volume pendant le trade : x0.5 la normale (x1.0 à l'entrée) ; part des achats pendant le trade : 9% ; Bitcoin a fait +0.31% pendant le trade : le marché entier est allé contre toi ; support à 0.16% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score +5/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- Enquête TAO : volume pendant le trade : x1.7 la normale (x1.1 à l'entrée) ; part des achats pendant le trade : 61% ; Bitcoin a fait +0.27% pendant le trade ; résistance à 2.91% du prix d'entrée ; stop de 1% plus petit que l'agitation normale sur 1h (1.5%) ; graphique à l'entrée : score +1/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- Cause selon l'IA : JUP short x10: Entrée collée à un support, stop trop serré (0.5%) par rapport à l'agitation normale (0.5%), levier 10, graphique à l'entrée score +3/5 dans le s
- Cause selon l'IA : >// Entrée collée à l'obstacle, stop trop serré, levier 10, graphique à l'entrée favorable, volume normal.
- Cause selon l'IA : ZRO short x10: Entrée collée à un support, stop trop serré (1%) par rapport à l'agitation normale (0.8%), levier 10, graphique à l'entrée score +5/5 dans le sen
- Cause selon l'IA : >// Entrée collée à l'obstacle, stop trop serré, levier 10, graphique à l'entrée favorable, volume faible.
- Cause selon l'IA : TAO long x20: Entrée trop tardive, stop trop serré (1%) par rapport à l'agitation normale (1.5%), levier 20, graphique à l'entrée score +1/5 dans le sens du tra
- Cause selon l'IA : >// Entrée trop tardive, stop trop serré, levier 20, graphique à l'entrée défavorable, volume normal.
- Décision : règles corrigées

