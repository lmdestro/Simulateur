# Ce que l'IA apprend

Après chaque trade (ou 20 minutes sans position), elle cherche ce qui a marché ou raté et réécrit ses règles.

## Version 12 (27/12 07:38), approche : cassure

Résultat avec ces règles : 7 trades, 1 gagnants, moyenne -13.55% par trade, total -47.43$.

Son bilan : 72 trades, 16 gagnants, moyenne -6.46% par trade, total -232.69$

Causes des pertes, selon elle :

- PERDU XLM long x10: Entrée collée à une résistance, levier trop gros (x10), stop trop serré (1.2%).
- PERDU AAVE long x20: Entrée collée à une résistance, levier trop gros (x20), stop trop serré (1.2%).
- PERDU ETH long x10: Entrée collée à une résistance, levier trop gros (x10), stop trop serré (1.2%).
- PERDU POL long x20: Entrée collée à une résistance, levier trop gros (x20), stop trop serré (1.2%).

Ses nouvelles règles :

- Sens du trade: Préférer les shorts en dessous de la MA200 1h et les longs au-dessus.
- Entrée: Utiliser des signaux de graphique (score graphique, croisement MACD, rebond sur moyenne mobile) avec un volume suffisant (x1.5 minimum).
- Levier: 10 si le score est de 3 à 5, 20 si le score est de 4 ou 5.
- Stop: 0.5 à 1.2 % du prix, ajusté en fonction de l'agitation du marché (stop de 1% plus petit que l'agitation normale sur 1h).
- Objectif: 0.8 à 2 % du prix, ajusté en fonction des conditions du marché.
- Mise: 50$

## Version 11 (27/12 06:59), approche : suivi de tendance

Résultat avec ces règles : 11 trades, 3 gagnants, moyenne -6.86% par trade, total -37.72$.

Son bilan : 68 trades, 14 gagnants, moyenne -6.98% par trade, total -237.35$

Causes des pertes, selon elle :

- POL: Entrée collée à l'obstacle, stop trop serré (1.2% du prix) et levier trop gros (20x).
- STRK: Stop trop serré (1.5% du prix) et levier trop gros (20x).
- ASTER: Volume pendant le trade trop faible (x0.5) et levier trop gros (10x).
- ADA: Volume pendant le trade trop faible (x0.5) et levier trop gros (10x).

Ses nouvelles règles :

- Sens du trade: Préférer les shorts en dessous de la MA200 1h et les longs au-dessus.
- Entrée: Utiliser des signaux de graphique (score graphique, croisement MACD, rebond sur moyenne mobile) avec un volume suffisant (x1.5 minimum).
- Levier: 10 si le score est de 3 à 5, 20 si le score est de 4 ou 5.
- Stop: 0.5 à 1.2 % du prix, ajusté en fonction de l'agitation du marché (stop de 1% plus petit que l'agitation normale sur 1h).
- Objectif: 0.8 à 2 % du prix, ajusté en fonction des conditions du marché.
- Mise: 50$

## Version 10 (27/12 06:41), approche : suivi de tendance

Résultat avec ces règles : 2 trades, 0 gagnants, moyenne -3.71% par trade, total -3.71$.

Son bilan : 66 trades, 14 gagnants, moyenne -7.08% par trade, total -233.64$

Causes des pertes, selon elle :

- LINK: Stop trop serré, le prix a reparti dans ton sens après la sortie.
- ALGO: Gain laissé filer, au mieux positif, fini perdant.
- TAO: Levier trop gros, le trade a été très négatif.
- SOL: Stop trop serré, le prix a reparti dans ton sens après la sortie.

Ses nouvelles règles :

- Sens du trade: Préférer les shorts en dessous de la MA200 1h et les longs au-dessus.
- Entrée: Utiliser des signaux de graphique (score graphique, croisement MACD, rebond sur moyenne mobile) avec un volume suffisant (x1,5 minimum).
- Levier: 10 si le score est de 3 à 5, 20 si le score est de 4 ou 5.
- Stop: 0,5 à 1,2 % du prix, ajusté en fonction de l'agitation du marché (stop de 1% plus petit que l'agitation normale sur 1h).
- Objectif: 0,8 à 2 % du prix, ajusté en fonction des conditions du marché.
- Mise: 50$

## Version 9 (27/12 06:18), approche : suivi de tendance

Résultat avec ces règles : 1 trades, 0 gagnants, moyenne -32.83% par trade, total -16.42$.

Son bilan : 65 trades, 14 gagnants, moyenne -6.68% par trade, total -217.23$

Causes des pertes, selon elle :

- DOGE: Entrée collée à une résistance, stop trop serré (0.5%), objectif manqué (1.5%)
- LINK: Entrée trop tardive (score graphique négatif), stop trop serré (1.0%), objectif manqué (1.5%)
- TAO: Entrée trop tardive (score graphique négatif), stop trop serré (1.5%), objectif manqué (2.5%)
- SOL: Entrée collée à une résistance, stop trop serré (1.0%), objectif manqué (1.5%)

Ses nouvelles règles :

- Sens du trade: Préférer les shorts en dessous de la MA200 1h et les longs au-dessus
- Entrée: Utiliser des signaux de graphique (score graphique, croisement MACD, rebond sur moyenne mobile) avec un volume suffisant (x1.5 minimum)
- Levier: 10 si le score est de 3 à 5, 20 si le score est de 4 ou 5
- Stop: 0.5 à 1.2 % du prix, ajusté en fonction de l'agitation du marché (stop de 1% plus petit que l'agitation normale sur 1h)
- Objectif: 0.8 à 2 % du prix, ajusté en fonction des conditions du marché
- Mise: 50$

## Version 8 (27/12 05:57), approche : suivi de tendance

Résultat avec ces règles : 7 trades, 2 gagnants, moyenne -4.52% par trade, total -15.82$.

Son bilan : 12 gagnants, 46 perdants, moyenne -6.95% par trade, total -201.41$

Causes des pertes, selon elle :

- ALGO: Entrée collée à l'obstacle (résistance) et stop trop serré (0.5% vs agitation normale 0.7%).
- TAO: Graphique à l'entrée négatif et stop trop serré (1% vs agitation normale 1.0%).
- RENDER: Stop trop serré (1.2% vs agitation normale 0.6%).
- ARB: Stop trop serré (1.2% vs agitation normale 0.8%).

Ses nouvelles règles :

- Sens du trade: Préférer les shorts en dessous de la MA200 1h et les longs au-dessus.
- Entrée: Utiliser des signaux de graphique (score graphique, croisement MACD, rebond sur moyenne mobile) avec un volume suffisant (x1,5 minimum).
- Levier: 10 si le score est de 3 à 5, 20 si le score est de 4 ou 5.
- Stop: 0,5 à 1,2 % du prix, ajusté en fonction de l'agitation du marché (stop de 1% plus petit que l'agitation normale sur 1h).
- Objectif: 0,8 à 2 % du prix, ajusté en fonction des conditions du marché.
- Mise: 50$

## Version 7 (27/12 05:27), approche : suivi de tendance

Résultat avec ces règles : 3 trades, 1 gagnants, moyenne -4.97% par trade, total -7.45$.

Son bilan : 55 trades, 11 gagnants, moyenne -7.05% par trade, total -193.96$

Causes des pertes, selon elle :

- BTC: Volume pendant le trade: x0.5 la normale (x0.4 à l'entrée), part des achats pendant le trade: 53%, support à 0.10% du prix d'entrée: entrée collée à l'obst
- LINK: Volume pendant le trade: x0.7 la normale (x0.3 à l'entrée), part des achats pendant le trade: 41%, Bitcoin a fait +0.10% pendant le trade, résistance à 0.
- UNI: Entrée collée à un support, avant ton objectif de 1.2%
- ZRO: Entrée collée à une résistance, avant ton objectif de 1.2%

Ses nouvelles règles :

- Sens du trade: Préférer les longs en dessous de la MA200 1h et les shorts au-dessus
- Entrée: Utiliser des signaux de graphique (score graphique, croisement MACD, rebond sur moyenne mobile) avec un volume suffisant (x1,5 minimum)
- Levier: 10 si le score est de 3 à 5, 20 si le score est de 4 ou 5
- Stop: 0,5 à 1,2 % du prix, ajusté en fonction de l'agitation du marché (stop de 1% plus petit que l'agitation normale sur 1h)
- Objectif: 0,8 à 2 % du prix, ajusté en fonction des conditions du marché
- Mise: 50$

## Version 6 (27/12 04:49), approche : suivi de tendance

Résultat avec ces règles : 7 trades, 2 gagnants, moyenne -5.75% par trade, total -20.12$.

Son bilan : Après 48 trades, l'approche actuelle perd. Il est nécessaire de changer d'approche.

Causes des pertes, selon elle :

- ZRO short x10: Entrée collée à un support, stop trop serré, levier trop gros. Le prix a rebondi dans le sens de la tendance.
- STRK short x10: Entrée collée à un support, stop trop serré, levier trop gros. Le prix a rebondi dans le sens de la tendance.
- PEPE short x10: Entrée collée à un support, stop trop serré, levier trop gros. Le prix a rebondi dans le sens de la tendance.
- DASH long x20: Entrée trop tardive, levier trop gros. Le prix a retourné dans le sens de la tendance.

Ses nouvelles règles :

- Sens du trade: Préférer les longs en dessous de la MA200 1h et les shorts au-dessus.
- Entrée: Utiliser des signaux de graphique (score graphique, croisement MACD, rebond sur moyenne mobile) avec un volume suffisant (x1,5 minimum).
- Levier: 10 si le score est de 3 à 5, 20 si le score est de 4 ou 5.
- Stop: 0,5 à 1,2 % du prix, ajusté en fonction de l'agitation du marché (stop de 1% plus petit que l'agitation normale sur 1h).
- Objectif: 0,8 à 2 % du prix, ajusté en fonction des conditions du marché.
- Mise: 50$

## Version 5 (27/12 04:29), approche : suivi de tendance

Résultat avec ces règles : 3 trades, 1 gagnants, moyenne -0.45% par trade, total -0.67$.

Son bilan : 44 trades, 7 gagnants, moyenne -8.51% par trade, total -187.25$

Causes des pertes, selon elle :

- ZRO short x10 : volume pendant le trade : x0.7 la normale (x1.1 à l'entrée) ; stop de 0.8% plus petit que l'agitation normale sur 1h (1.0%) ;
- STRK short x10 : stop de 1% plus petit que l'agitation normale sur 1h (1.2%) ;
- PEPE short x10 : stop de 1% plus petit que l'agitation normale sur 1h (1.2%) ;
- DASH long x20 : stop de 1% plus petit que l'agitation normale sur 1h (1.2%) ;

Ses nouvelles règles :

- Sens du trade: Préférer les shorts au-dessus de la MA200 1h et les longs en dessous /
- Entrée: Utiliser des signaux de graphique (score graphique, croisement MACD, rebond sur moyenne mobile) avec un volume suffisant (x1,5 minimum) /
- Levier: 10 si le score est de 3 à 5, 20 si le score est de 4 ou 5 /
- Stop: 0,5 à 1,2 % du prix, ajusté en fonction de l'agitation du marché (stop de 1% plus petit que l'agitation normale sur 1h) /
- Objectif: 0,8 à 2 % du prix, ajusté en fonction des conditions du marché /
- Mise: 50$ /

## Version 4 (27/12 02:59), approche : suivi de tendance

Résultat avec ces règles : 13 trades, 3 gagnants, moyenne -5.17% par trade, total -33.59$.

Son bilan : Après 31 trades, l'approche actuelle (suivi de tendance) a perdu. Il est nécessaire de changer d'approche.

Causes des pertes, selon elle :

- ATOM long x20: Entrée collée à une résistance, stop trop serré, levier trop gros, volume faible, graphique contre la tendance.
- UNI long x20: Entrée collée à une résistance, stop trop serré, levier trop gros, volume faible, graphique contre la tendance.
- FIL long x10: Entrée trop tardive, stop trop serré, levier trop gros, volume faible, graphique contre la tendance.
- ICP long x10: Entrée trop tardive, stop trop serré, levier trop gros, volume faible, graphique contre la tendance.

Ses nouvelles règles :

- Sens du trade: Préférer les longs en dessous de la MA200 1h et les shorts au-dessus
- Entrée: Utiliser des signaux de graphique (score graphique, croisement MACD, rebond sur moyenne mobile) avec un volume suffisant (x1,5 minimum)
- Levier: 10 si le score est de 3 à 5, 20 si le score est de 4 ou 5
- Stop: 0,5 à 1,2 % du prix, ajusté en fonction de l'agitation du marché (stop de 1% plus petit que l'agitation normale sur 1h)
- Objectif: 0,8 à 2 % du prix, ajusté en fonction des conditions du marché
- Mise: 50$

## Version 3 (27/12 02:27), approche : suivi de tendance

Résultat avec ces règles : 6 trades, 2 gagnants, moyenne -2.37% par trade, total -7.10$.

Son bilan : 26 trades, 3 gagnants, moyenne -10.19% par trade, total -132.47$

Causes des pertes, selon elle :

- WLD: Entrée collée à une résistance, stop trop serré, levier trop gros, mauvais sens par rapport à la tendance de fond.
- INJ: Entrée trop tardive, stop trop serré, levier trop gros, volume faible.
- JUP: Entrée trop tardive, stop trop serré, levier trop gros, volume faible.
- ENA: Entrée trop tardive, stop trop serré, levier trop gros, mauvais sens par rapport à la tendance de fond.

Ses nouvelles règles :

- Sens du trade: Préférer les longs en dessous de la MA200 1h et les shorts au-dessus /
- Entrée: Utiliser des signaux de graphique (score graphique, croisement MACD, rebond sur moyenne mobile) avec un volume suffisant (x1,5 minimum) /
- Levier: 10 si le score est de 3 à 5, 20 si le score est de 4 ou 5 /
- Stop: 0,5 à 1,2 % du prix, ajusté en fonction de l'agitation du marché (stop de 1% plus petit que l'agitation normale sur 1h) /
- Objectif: 0,8 à 2 % du prix, ajusté en fonction des conditions du marché /
- Mise: 50$ /

## Version 2 (26/12 23:11), approche : suivi de tendance

Résultat avec ces règles : 22 trades, 2 gagnants, moyenne -11.19% par trade, total -123.11$.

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
| suivi de tendance | 84 | 17 | -7.34 % | -308.40 $ |
| cassure (en cours) | 2 | 1 | -14.10 % | -14.10 $ |

Elle peut abandonner une approche seulement après 8 trades, et si elle perd.

## Ce qui gagne et ce qui perd

- long : 48 trades, 9 gagnants, moyenne -8.56% par trade, total -205.34$
- short : 38 trades, 9 gagnants, moyenne -6.17% par trade, total -117.16$
- dans le sens de 1h et 4h : 35 trades, 4 gagnants, moyenne -9.27% par trade, total -162.28$
- contre 1h ou 4h : 51 trades, 14 gagnants, moyenne -6.28% par trade, total -160.22$
- levier 10 : 49 trades, 9 gagnants, moyenne -5.52% par trade, total -135.18$
- levier 20 : 37 trades, 9 gagnants, moyenne -10.13% par trade, total -187.32$
- avec la MA200 1h : 51 trades, 12 gagnants, moyenne -6.26% par trade, total -159.52$
- contre la MA200 1h : 35 trades, 6 gagnants, moyenne -9.31% par trade, total -162.98$
- score graphique 3 à 5 dans le sens du trade : 36 trades, 6 gagnants, moyenne -7.18% par trade, total -129.29$
- score graphique négatif dans le sens du trade : 32 trades, 9 gagnants, moyenne -7.35% par trade, total -117.65$
- MACD qui vient de croiser dans le bon sens : 7 trades, 1 gagnants, moyenne -5.21% par trade, total -18.24$
- volume fort à l'entrée (x1,5 et plus) : 20 trades, 6 gagnants, moyenne -4.95% par trade, total -49.46$
- volume faible (moins de x0,8) : 39 trades, 6 gagnants, moyenne -8.39% par trade, total -163.51$
- entrée collée à une résistance (long) ou un support (short) : 68 trades, 14 gagnants, moyenne -6.33% par trade, total -215.24$
- RSI déjà extrême dans le sens du trade : 2 trades, 0 gagnants, moyenne -19.82% par trade, total -19.82$
- moins de 15 min : 9 trades, 1 gagnants, moyenne -10.49% par trade, total -47.21$
- 15 min et plus : 77 trades, 17 gagnants, moyenne -7.15% par trade, total -275.30$
- sortie au stop : 48 trades, 0 gagnants, moyenne -15.05% par trade, total -361.11$
- sortie à l'objectif : 10 trades, 10 gagnants, moyenne +20.06% par trade, total +100.28$
- sortie décidée par toi : 28 trades, 8 gagnants, moyenne -4.40% par trade, total -61.67$

## Analyse de chaque trade

**27/12 07:57, ICP : estimé +1.5 %, obtenu -13.1 % (-6.56 $) ; POL : estimé +1.5 %, obtenu -13.0 % (-6.52 $)**

- Bilan : 81 trades, 17 gagnants, moyenne -7.11% par trade, total -288.15$
- Ce qui marche : Sortie à l'objectif
- Enquête ICP : volume pendant le trade : x0.6 la normale (x3.2 à l'entrée) ; part des achats pendant le trade : 42% ; Bitcoin a fait +0.14% pendant le trade ; support à 0.07% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +3/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- Enquête POL : volume pendant le trade : x0.5 la normale (x0.7 à l'entrée) ; part des achats pendant le trade : 57% ; Bitcoin a fait +0.25% pendant le trade : le marché entier est allé contre toi ; support à 0.05% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +3/5 dans ton sens ; entrée au bord de la bande de Bollinger : mouvement déjà étiré ; actualité sur ce coin : aucune trouvée
- Cause selon l'IA : ICP: Volume pendant le trade x0.6 la normale, part des achats pendant le trade 42%, Bitcoin a fait +0.14% pendant le trade, support à 0.07% du prix d'entrée, gr
- Cause selon l'IA : +3/5 dans ton sens, actualité: aucune trouvée
- Cause selon l'IA : POL: Volume pendant le trade x0.5 la normale, part des achats pendant le trade 57%, Bitcoin a fait +0.25% pendant le trade, support à 0.05% du prix d'entrée, gr
- Cause selon l'IA : +3/5 dans ton sens, entrée collée à l'obstacle, avant ton objectif de 1.2%, entrée au bord de la bande de Bollinger, mouvement déjà étiré, actualité: aucune tro
- Cause selon l'IA : STRK: Ecart MA200 1h +17.5%, Bollinger 85, RSI 65, volume x5.3, agitation 1.9%, stop -1.5% objectif +1.5%, sortie par stop
- Cause selon l'IA : SUI: Volume x0.8, stop -1.2% objectif +1.2%, sortie par stop, entrée collée à l'obstacle, avant ton objectif de 1.2%, actualité: aucune trouvée
- Décision : règles gardées

**27/12 07:38, NEXO : estimé +1.5 %, obtenu -14.7 % (-7.36 $) ; AVAX : estimé +1.2 %, obtenu -7.2 % (-3.58 $) ; STRK : estimé +3.2 %, obtenu -35.6 % (-17.79 $) ; UNI : estimé +2.5 %, obtenu +14.0 % (+7.02 $) ; SUI : estimé +1.4 %, obtenu -13.7 % (-6.83 $) ; ZRO : estimé +1.2 %, obtenu -7.5 % (-3.77 $) ; INJ : estimé +1.5 %, obtenu -13.7 % (-6.83 $) ; ALGO : estimé +1.5 %, obtenu -14.2 % (-7.08 $) ; DASH : estimé +1.5 %, obtenu -14.2 % (-7.09 $)**

- Bilan : 72 trades, 16 gagnants, moyenne -6.46% par trade, total -232.69$
- Ce qui marche : Sortie à l'objectif
- Enquête NEXO : volume pendant le trade : x0.7 la normale (x0.5 à l'entrée) ; part des achats pendant le trade : 66% ; Bitcoin a fait -0.27% pendant le trade ; support à 0.19% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +3/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- Enquête AVAX : volume pendant le trade : x0.3 la normale (x0.3 à l'entrée) ; part des achats pendant le trade : 45% ; Bitcoin a fait -0.09% pendant le trade ; support à 0.07% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +5/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- Enquête STRK : volume pendant le trade : x3.9 la normale (x5.3 à l'entrée) ; part des achats pendant le trade : 46% ; Bitcoin a fait +0.04% pendant le trade ; support à 4.74% du prix d'entrée ; stop de 1.5% plus petit que l'agitation normale sur 1h (1.9%) ; graphique à l'entrée : score -5/5 dans ton sens : tu es entré contre le graphique ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- Enquête SUI : volume pendant le trade : x0.4 la normale (x0.8 à l'entrée) ; part des achats pendant le trade : 57% ; Bitcoin a fait +0.22% pendant le trade : le marché entier est allé contre toi ; support à 0.07% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +5/5 dans ton sens ; entrée au bord de la bande de Bollinger : mouvement déjà étiré ; actualité sur ce coin : aucune trouvée
- Enquête ZRO : volume pendant le trade : x1.4 la normale (x0.9 à l'entrée) ; part des achats pendant le trade : 41% ; Bitcoin a fait +0.04% pendant le trade ; support à 0.16% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; stop de 0.6% plus petit que l'agitation normale sur 1h (1.0%) ; graphique à l'entrée : score +1/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- Enquête INJ : volume pendant le trade : x0.2 la normale (x0.2 à l'entrée) ; part des achats pendant le trade : 61% ; Bitcoin a fait +0.25% pendant le trade : le marché entier est allé contre toi ; support à 0.10% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score -3/5 dans ton sens : tu es entré contre le graphique ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- Enquête ALGO : volume pendant le trade : x0.7 la normale (x0.4 à l'entrée) ; part des achats pendant le trade : 68% ; Bitcoin a fait +0.26% pendant le trade : le marché entier est allé contre toi ; support à 0.19% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +1/5 dans ton sens ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- Enquête DASH : volume pendant le trade : x0.7 la normale (x2.1 à l'entrée) ; part des achats pendant le trade : 48% ; Bitcoin a fait +0.26% pendant le trade : le marché entier est allé contre toi ; support à 0.07% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score -1/5 dans ton sens : tu es entré contre le graphique ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- Cause selon l'IA : PERDU XLM long x10: Entrée collée à une résistance, levier trop gros (x10), stop trop serré (1.2%).
- Cause selon l'IA : PERDU AAVE long x20: Entrée collée à une résistance, levier trop gros (x20), stop trop serré (1.2%).
- Cause selon l'IA : PERDU ETH long x10: Entrée collée à une résistance, levier trop gros (x10), stop trop serré (1.2%).
- Cause selon l'IA : PERDU POL long x20: Entrée collée à une résistance, levier trop gros (x20), stop trop serré (1.2%).
- Cause selon l'IA : PERDU ASTER short x10: Entrée collée à un support, levier trop gros (x10), stop trop serré (0.5%).
- Cause selon l'IA : PERDU ADA short x10: Entrée collée à un support, levier trop gros (x10), stop trop serré (0.5%).
- Décision : nouvelle approche, cassure

**27/12 07:19, STRK : estimé +2.5 %, obtenu +28.7 % (+14.34 $) ; LTC : estimé +1.5 %, obtenu +2.5 % (+1.26 $)**

- Bilan : 70 trades, 16 gagnants, moyenne -6.34% par trade, total -221.75$
- Ce qui marche : Sortie à l'objectif
- Cause selon l'IA : STRK short x20: Stop trop serré (le prix est reparti dans ton sens après la sortie).
- Cause selon l'IA : POL long x20: Entrée trop tardive (le prix a continué à baisser après l'entrée).
- Cause selon l'IA : ASTR short x10: Gain laissé filer (au mieux positif, fini perdant).
- Cause selon l'IA : ADA short x10: Stop trop serré (le prix est reparti dans ton sens après la sortie).
- Cause selon l'IA : STRK short x20: Stop trop serré (le prix est reparti dans ton sens après la sortie).
- Cause selon l'IA : LTC short x10: Stop trop serré (le prix est reparti dans ton sens après la sortie).
- Décision : règles gardées

**27/12 06:59, ASTER : estimé +2 %, obtenu -6.4 % (-3.18 $) ; ADA : estimé +1.5 %, obtenu -1.1 % (-0.53 $)**

- Bilan : 68 trades, 14 gagnants, moyenne -6.98% par trade, total -237.35$
- Ce qui marche : Sortie à l'objectif : 8 trades, 8 gagnants, moyenne +19.73% par trade, total +78.91$
- Enquête ASTER : volume pendant le trade : x1.0 la normale (x1.1 à l'entrée) ; part des achats pendant le trade : 39% ; Bitcoin a fait +0.10% pendant le trade ; support à 0.46% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score +3/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- Enquête ADA : volume pendant le trade : x0.5 la normale (x0.5 à l'entrée) ; part des achats pendant le trade : 48% ; Bitcoin a fait -0.21% pendant le trade ; support à 0.24% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +5/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- Cause selon l'IA : POL: Entrée collée à l'obstacle, stop trop serré (1.2% du prix) et levier trop gros (20x).
- Cause selon l'IA : STRK: Stop trop serré (1.5% du prix) et levier trop gros (20x).
- Cause selon l'IA : ASTER: Volume pendant le trade trop faible (x0.5) et levier trop gros (10x).
- Cause selon l'IA : ADA: Volume pendant le trade trop faible (x0.5) et levier trop gros (10x).
- Décision : règles corrigées

**27/12 06:41, STRK : estimé +1.5 %, obtenu -32.8 % (-16.42 $)**

- Bilan : 66 trades, 14 gagnants, moyenne -7.08% par trade, total -233.64$
- Ce qui marche : Sortie à l'objectif
- Enquête STRK : volume pendant le trade : x0.8 la normale (x1.1 à l'entrée) ; part des achats pendant le trade : 54% ; Bitcoin a fait -0.08% pendant le trade ; support à 1.21% du prix d'entrée, avant ton objectif de 2.5% ; graphique à l'entrée : score -3/5 dans ton sens : tu es entré contre le graphique ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- Cause selon l'IA : LINK: Stop trop serré, le prix a reparti dans ton sens après la sortie.
- Cause selon l'IA : ALGO: Gain laissé filer, au mieux positif, fini perdant.
- Cause selon l'IA : TAO: Levier trop gros, le trade a été très négatif.
- Cause selon l'IA : SOL: Stop trop serré, le prix a reparti dans ton sens après la sortie.
- Cause selon l'IA : XLM: Gain laissé filer, au mieux positif, fini perdant.
- Cause selon l'IA : AAVE: Gain laissé filer, au mieux positif, fini perdant.
- Décision : règles corrigées

**27/12 06:18, PUMP : estimé +2.5 %, obtenu +11.7 % (+5.87 $) ; SOL : estimé +1.5 %, obtenu -7.8 % (-3.92 $) ; XLM : estimé +0.5 %, obtenu -4.6 % (-2.28 $) ; AAVE : estimé +1.5 %, obtenu -9.7 % (-4.87 $) ; ETH : estimé +1.5 %, obtenu -1.1 % (-0.55 $) ; JST : estimé +1.5 %, obtenu +1.9 % (+0.94 $) ; POL : estimé +1.5 %, obtenu -22.0 % (-11.01 $)**

- Bilan : 65 trades, 14 gagnants, moyenne -6.68% par trade, total -217.23$
- Ce qui marche : Sortie à l'objectif
- Enquête SOL : volume pendant le trade : x0.6 la normale (x0.9 à l'entrée) ; part des achats pendant le trade : 49% ; Bitcoin a fait -0.26% pendant le trade : le marché entier est allé contre toi ; résistance à 0.05% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score -3/5 dans ton sens : tu es entré contre le graphique ; actualité sur ce coin : aucune trouvée
- Enquête XLM : volume pendant le trade : x0.3 la normale (x2.5 à l'entrée) ; part des achats pendant le trade : 48% ; Bitcoin a fait +0.14% pendant le trade ; résistance à 0.09% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score -3/5 dans ton sens : tu es entré contre le graphique ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- Enquête AAVE : volume pendant le trade : x0.3 la normale (x0.3 à l'entrée) ; part des achats pendant le trade : 40% ; Bitcoin a fait -0.12% pendant le trade ; résistance à 0.31% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score +3/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- Enquête ETH : volume pendant le trade : x0.5 la normale (x0.4 à l'entrée) ; part des achats pendant le trade : 44% ; Bitcoin a fait -0.20% pendant le trade : le marché entier est allé contre toi ; résistance à 0.13% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score +3/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- Enquête POL : volume pendant le trade : x0.4 la normale (x0.3 à l'entrée) ; part des achats pendant le trade : 45% ; Bitcoin a fait -0.19% pendant le trade : le marché entier est allé contre toi ; résistance à 0.07% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score +3/5 dans ton sens ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- Cause selon l'IA : DOGE: Entrée collée à une résistance, stop trop serré (0.5%), objectif manqué (1.5%)
- Cause selon l'IA : LINK: Entrée trop tardive (score graphique négatif), stop trop serré (1.0%), objectif manqué (1.5%)
- Cause selon l'IA : TAO: Entrée trop tardive (score graphique négatif), stop trop serré (1.5%), objectif manqué (2.5%)
- Cause selon l'IA : SOL: Entrée collée à une résistance, stop trop serré (1.0%), objectif manqué (1.5%)
- Cause selon l'IA : XLM: Entrée trop tardive (score graphique négatif), stop trop serré (0.5%), objectif manqué (1.5%)
- Cause selon l'IA : AAVE: Entrée trop tardive (score graphique négatif), stop trop serré (1.2%), objectif manqué (1.5%)
- Décision : règles corrigées

**27/12 05:57, INJ : estimé +1.4 %, obtenu +11.6 % (+5.81 $) ; ALGO : estimé +1 %, obtenu -4.8 % (-2.38 $) ; TAO : estimé +2 %, obtenu -21.8 % (-10.88 $)**

- Bilan : 12 gagnants, 46 perdants, moyenne -6.95% par trade, total -201.41$
- Ce qui marche : Sortie à l'objectif
- Enquête ALGO : volume pendant le trade : x0.4 la normale (x0.7 à l'entrée) ; part des achats pendant le trade : 61% ; Bitcoin a fait -0.06% pendant le trade ; résistance à 0.37% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; stop de 0.5% plus petit que l'agitation normale sur 1h (0.7%) ; graphique à l'entrée : score +1/5 dans ton sens ; entrée au bord de la bande de Bollinger : mouvement déjà étiré ; actualité sur ce coin : aucune trouvée
- Enquête TAO : volume pendant le trade : x0.5 la normale (x0.6 à l'entrée) ; part des achats pendant le trade : 42% ; Bitcoin a fait -0.06% pendant le trade ; résistance à 2.70% du prix d'entrée ; graphique à l'entrée : score -1/5 dans ton sens : tu es entré contre le graphique ; actualité sur ce coin : aucune trouvée
- Cause selon l'IA : ALGO: Entrée collée à l'obstacle (résistance) et stop trop serré (0.5% vs agitation normale 0.7%).
- Cause selon l'IA : TAO: Graphique à l'entrée négatif et stop trop serré (1% vs agitation normale 1.0%).
- Cause selon l'IA : RENDER: Stop trop serré (1.2% vs agitation normale 0.6%).
- Cause selon l'IA : ARB: Stop trop serré (1.2% vs agitation normale 0.8%).
- Cause selon l'IA : ONDO: Stop trop serré (0.8% vs agitation normale 0.8%).
- Cause selon l'IA : BTC: Stop trop serré (0.6% vs agitation normale 0.3%).
- Décision : règles corrigées

**27/12 05:27, BTC : estimé +1.5 %, obtenu -3.0 % (-1.49 $) ; DOGE : estimé +1.5 %, obtenu +6.3 % (+3.14 $) ; LINK : estimé +1.5 %, obtenu -5.4 % (-2.70 $)**

- Bilan : 55 trades, 11 gagnants, moyenne -7.05% par trade, total -193.96$
- Ce qui marche : Sortie à l'objectif
- Enquête BTC : volume pendant le trade : x0.5 la normale (x0.4 à l'entrée) ; part des achats pendant le trade : 53% ; support à 0.10% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +1/5 dans ton sens ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- Enquête LINK : volume pendant le trade : x0.7 la normale (x0.3 à l'entrée) ; part des achats pendant le trade : 41% ; Bitcoin a fait +0.10% pendant le trade ; résistance à 0.06% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score +3/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- Cause selon l'IA : BTC: Volume pendant le trade: x0.5 la normale (x0.4 à l'entrée), part des achats pendant le trade: 53%, support à 0.10% du prix d'entrée: entrée collée à l'obst
- Cause selon l'IA : LINK: Volume pendant le trade: x0.7 la normale (x0.3 à l'entrée), part des achats pendant le trade: 41%, Bitcoin a fait +0.10% pendant le trade, résistance à 0.
- Cause selon l'IA : UNI: Entrée collée à un support, avant ton objectif de 1.2%
- Cause selon l'IA : ZRO: Entrée collée à une résistance, avant ton objectif de 1.2%
- Cause selon l'IA : RENDER: Entrée collée à une résistance, avant ton objectif de 1.5%
- Cause selon l'IA : ARB: Entrée collée à une résistance, avant ton objectif de 1.5%
- Décision : règles corrigées

**27/12 05:08, HYPE : estimé +1.5 %, obtenu +0.8 % (+0.41 $) ; RENDER : estimé +1.5 %, obtenu -15.9 % (-7.94 $) ; ARB : estimé +1.5 %, obtenu -13.5 % (-6.77 $) ; ONDO : estimé +1 %, obtenu -9.5 % (-4.77 $)**

- Bilan : Après 51 trades, l'approche actuelle perd. Il est temps de changer d'approche.
- Ce qui marche : STRK long x20 : entrée en accord avec le graphique, volume suffisant, stop et objectif bien ajustés.
- Enquête RENDER : volume pendant le trade : x1.1 la normale (x0.2 à l'entrée) ; part des achats pendant le trade : 40% ; Bitcoin a fait -0.05% pendant le trade ; résistance à 0.39% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score -3/5 dans ton sens : tu es entré contre le graphique ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- Enquête ARB : volume pendant le trade : x0.5 la normale (x2.1 à l'entrée) ; part des achats pendant le trade : 49% ; Bitcoin a fait +0.03% pendant le trade ; résistance à 0.86% du prix d'entrée, avant ton objectif de 1.5% ; graphique à l'entrée : score -5/5 dans ton sens : tu es entré contre le graphique ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- Enquête ONDO : volume pendant le trade : x0.5 la normale (x1.0 à l'entrée) ; part des achats pendant le trade : 51% ; Bitcoin a fait +0.32% pendant le trade : le marché entier est allé contre toi ; support à 0.26% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +5/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- Cause selon l'IA : RENDER long x20 : entrée collée à une résistance, contre la tendance de fond, volume faible pendant le trade, graphique contre le sens du trade, actualité négat
- Cause selon l'IA : ARB long x20 : entrée contre le graphique, volume faible pendant le trade, actualité négative, stop trop serré.
- Cause selon l'IA : PERDU DASH long x20 : estimé +1.5%, obtenu -18.1% de la mise (-9.06$), prix -0.80% (au mieux +0.10%), stop trop serré, volume faible pendant le trade, entrée co
- Décision : règles gardées

**27/12 04:49, UNI : estimé +1.3 %, obtenu -13.1 % (-6.54 $) ; ETC : estimé +1.5 %, obtenu -7.2 % (-3.60 $) ; STRK : estimé +2 %, obtenu +18.9 % (+9.47 $)**

- Bilan : Après 48 trades, l'approche actuelle perd. Il est nécessaire de changer d'approche.
- Ce qui marche : Sortie à l'objectif
- Enquête UNI : volume pendant le trade : x0.8 la normale (x1.1 à l'entrée) ; part des achats pendant le trade : 54% ; Bitcoin a fait +0.20% pendant le trade : le marché entier est allé contre toi ; support à 0.27% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score -1/5 dans ton sens : tu es entré contre le graphique ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- Enquête ETC : volume pendant le trade : x0.5 la normale (x1.1 à l'entrée) ; part des achats pendant le trade : 55% ; Bitcoin a fait +0.16% pendant le trade : le marché entier est allé contre toi ; support à 0.00% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score +5/5 dans ton sens ; entrée au bord de la bande de Bollinger : mouvement déjà étiré ; actualité sur ce coin : aucune trouvée
- Cause selon l'IA : ZRO short x10: Entrée collée à un support, stop trop serré, levier trop gros. Le prix a rebondi dans le sens de la tendance.
- Cause selon l'IA : STRK short x10: Entrée collée à un support, stop trop serré, levier trop gros. Le prix a rebondi dans le sens de la tendance.
- Cause selon l'IA : PEPE short x10: Entrée collée à un support, stop trop serré, levier trop gros. Le prix a rebondi dans le sens de la tendance.
- Cause selon l'IA : DASH long x20: Entrée trop tardive, levier trop gros. Le prix a retourné dans le sens de la tendance.
- Cause selon l'IA : WLD long x10: Entrée trop tardive, levier trop gros. Le prix a retourné dans le sens de la tendance.
- Cause selon l'IA : PUMP long x20: Entrée trop tardive, levier trop gros. Le prix a retourné dans le sens de la tendance.
- Décision : règles corrigées

**27/12 04:29, ZRO : estimé +1 %, obtenu -9.2 % (-4.59 $) ; NIGHT : estimé +2 %, obtenu +28.2 % (+14.09 $)**

- Bilan : 44 trades, 7 gagnants, moyenne -8.51% par trade, total -187.25$
- Ce qui marche : GAGNÉ ZRO short x10 : stop -1.2% objectif +1.2% ; GAGNÉ PEPE short x10 : stop -1.2% objectif +1.2% ;
- Enquête ZRO : volume pendant le trade : x0.7 la normale (x1.1 à l'entrée) ; part des achats pendant le trade : 72% ; Bitcoin a fait +0.04% pendant le trade ; support à 0.33% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; stop de 0.8% plus petit que l'agitation normale sur 1h (1.0%) ; graphique à l'entrée : score +5/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- Cause selon l'IA : ZRO short x10 : volume pendant le trade : x0.7 la normale (x1.1 à l'entrée) ; stop de 0.8% plus petit que l'agitation normale sur 1h (1.0%) ;
- Cause selon l'IA : STRK short x10 : stop de 1% plus petit que l'agitation normale sur 1h (1.2%) ;
- Cause selon l'IA : PEPE short x10 : stop de 1% plus petit que l'agitation normale sur 1h (1.2%) ;
- Cause selon l'IA : DASH long x20 : stop de 1% plus petit que l'agitation normale sur 1h (1.2%) ;
- Cause selon l'IA : WLD long x10 : stop de 1% plus petit que l'agitation normale sur 1h (1.2%) ;
- Cause selon l'IA : PUMP long x20 : stop de 1% plus petit que l'agitation normale sur 1h (1.2%) ;
- Décision : règles corrigées

**27/12 04:10, PEPE : estimé +2 %, obtenu -3.7 % (-1.83 $) ; DASH : estimé +1.5 %, obtenu -18.1 % (-9.06 $) ; WLD : estimé +0.5 %, obtenu -13.2 % (-6.62 $) ; PUMP : estimé +1.5 %, obtenu -12.4 % (-6.20 $) ; AVAX : estimé +1.5 %, obtenu -12.1 % (-6.07 $)**

- Bilan : 43 trades, 7 gagnants, moyenne -8.50% par trade, total -182.66$
- Ce qui marche : sortie à l'objectif
- Enquête PEPE : volume pendant le trade : x1.1 la normale (x7.2 à l'entrée) ; part des achats pendant le trade : 59% ; Bitcoin a fait -0.04% pendant le trade ; support à 1.06% du prix d'entrée, avant ton objectif de 1.5% ; graphique à l'entrée : score +5/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- Enquête DASH : volume pendant le trade : x1.5 la normale (x0.1 à l'entrée) ; part des achats pendant le trade : 42% ; Bitcoin a fait -0.20% pendant le trade : le marché entier est allé contre toi ; résistance à 0.20% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score +3/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- Enquête WLD : volume pendant le trade : x0.8 la normale (x0.4 à l'entrée) ; part des achats pendant le trade : 45% ; Bitcoin a fait -0.26% pendant le trade : le marché entier est allé contre toi ; résistance à 0.83% du prix d'entrée, avant ton objectif de 1.5% ; graphique à l'entrée : score -3/5 dans ton sens : tu es entré contre le graphique ; actualité sur ce coin : aucune trouvée
- Enquête PUMP : volume pendant le trade : x0.7 la normale (x0.6 à l'entrée) ; part des achats pendant le trade : 48% ; Bitcoin a fait -0.19% pendant le trade : le marché entier est allé contre toi ; résistance à 0.16% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; stop de 0.5% plus petit que l'agitation normale sur 1h (0.9%) ; graphique à l'entrée : score +5/5 dans ton sens ; entrée au bord de la bande de Bollinger : mouvement déjà étiré ; actualité sur ce coin : aucune trouvée
- Enquête AVAX : volume pendant le trade : x0.4 la normale (x0.5 à l'entrée) ; part des achats pendant le trade : 58% ; Bitcoin a fait -0.30% pendant le trade : le marché entier est allé contre toi ; résistance à 0.26% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score +1/5 dans ton sens ; trade contre la MA200 1h, donc contre la tendance de fond ; entrée au bord de la bande de Bollinger : mouvement déjà étiré ; actualité sur ce coin : aucune trouvée
- Cause selon l'IA : STRK long x20 : entrée trop tardive, stop trop serré (le prix est reparti dans ton sens après la sortie)
- Cause selon l'IA : TAO long x20 : levier trop gros (20) et entrée trop tardive
- Cause selon l'IA : ALGO long x20 : estimé +1.5% vs obtenu -15.2% -> écart important, peut-être un problème de timing ou de volume
- Cause selon l'IA : ONDO long x10 : levier trop gros (10) et entrée trop tardive
- Cause selon l'IA : DASH long x20 : levier trop gros (20) et entrée trop tardive, marché entier allé contre toi
- Cause selon l'IA : WLD long x10 : levier trop gros (10) et entrée trop tardive, marché entier allé contre toi
- Décision : règles gardées

**27/12 03:37, PEPE : estimé +1.5 %, obtenu +22.3 % (+11.17 $) ; TAO : estimé +1.6 %, obtenu -27.0 % (-13.51 $) ; ALGO : estimé +1.5 %, obtenu -15.2 % (-7.58 $) ; ONDO : estimé +1.2 %, obtenu -6.9 % (-3.46 $) ; ZRO : estimé +1.5 %, obtenu +11.9 % (+5.94 $) ; STRK : estimé +2 %, obtenu -11.7 % (-5.86 $)**

- Bilan : 37 trades, 7 gagnants, moyenne -7.95% par trade, total -147.02$
- Ce qui marche : Sortie à l'objectif
- Enquête TAO : volume pendant le trade : x0.5 la normale (x0.6 à l'entrée) ; part des achats pendant le trade : 43% ; Bitcoin a fait -0.05% pendant le trade ; résistance à 1.47% du prix d'entrée, avant ton objectif de 1.5% ; stop de 1.2% plus petit que l'agitation normale sur 1h (1.4%) ; graphique à l'entrée : score +1/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- Enquête ALGO : volume pendant le trade : x1.2 la normale (x0.4 à l'entrée) ; part des achats pendant le trade : 45% ; Bitcoin a fait -0.13% pendant le trade ; résistance à 0.38% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score -3/5 dans ton sens : tu es entré contre le graphique ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- Enquête ONDO : volume pendant le trade : x0.8 la normale (x1.1 à l'entrée) ; part des achats pendant le trade : 41% ; Bitcoin a fait +0.07% pendant le trade ; résistance à 0.98% du prix d'entrée, avant ton objectif de 1.5% ; stop de 0.5% plus petit que l'agitation normale sur 1h (0.7%) ; graphique à l'entrée : score -1/5 dans ton sens : tu es entré contre le graphique ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- Enquête STRK : volume pendant le trade : x1.1 la normale (x2.4 à l'entrée) ; part des achats pendant le trade : 74% ; Bitcoin a fait -0.07% pendant le trade ; support à 0.43% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; stop de 1% plus petit que l'agitation normale sur 1h (1.1%) ; graphique à l'entrée : score -1/5 dans ton sens : tu es entré contre le graphique ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- Cause selon l'IA : STRK short x10: Entrée trop tardive, stop trop serré (le prix est reparti dans ton sens après la sortie).
- Cause selon l'IA : XRP long x20: Mauvais sens par rapport à la tendance, stop trop serré (le prix est reparti dans ton sens après la sortie).
- Cause selon l'IA : ALGO short x10: Mauvais sens par rapport à la tendance, stop trop serré (le prix est reparti dans ton sens après la sortie).
- Cause selon l'IA : BTC long x10: Mauvais sens par rapport à la tendance, stop trop serré (le prix est reparti dans ton sens après la sortie).
- Cause selon l'IA : TAO long x20: Mauvais sens par rapport à la tendance, stop trop serré (le prix est reparti dans ton sens après la sortie).
- Cause selon l'IA : ALGO long x20: Mauvais sens par rapport à la tendance, stop trop serré (le prix est reparti dans ton sens après la sortie).
- Décision : règles gardées

**27/12 02:59, XRP : estimé +1.5 %, obtenu -11.0 % (-5.52 $) ; NEAR : estimé +2 %, obtenu +0.6 % (+0.30 $) ; ALGO : estimé +2.5 %, obtenu -2.0 % (-0.98 $) ; BTC : estimé +1.5 %, obtenu -2.3 % (-1.15 $) ; NIGHT : estimé +1.5 %, obtenu +30.3 % (+15.16 $) ; STRK : estimé +1.5 %, obtenu -29.8 % (-14.91 $)**

- Bilan : Après 31 trades, l'approche actuelle (suivi de tendance) a perdu. Il est nécessaire de changer d'approche.
- Ce qui marche : Shorts bien gérés (TAO, NEAR, NIGHT)
- Enquête XRP : volume pendant le trade : x0.4 la normale (x0.8 à l'entrée) ; part des achats pendant le trade : 39% ; Bitcoin a fait +0.01% pendant le trade ; résistance à 0.17% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score -3/5 dans ton sens : tu es entré contre le graphique ; actualité sur ce coin : aucune trouvée
- Enquête ALGO : volume pendant le trade : x0.6 la normale (x1.5 à l'entrée) ; part des achats pendant le trade : 31% ; Bitcoin a fait -0.11% pendant le trade ; support à 0.47% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; stop de 0.6% plus petit que l'agitation normale sur 1h (0.7%) ; graphique à l'entrée : score +3/5 dans ton sens ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- Enquête BTC : volume pendant le trade : x0.4 la normale (x0.6 à l'entrée) ; part des achats pendant le trade : 54% ; résistance à 0.09% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score +1/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- Enquête STRK : volume pendant le trade : x1.6 la normale (x0.8 à l'entrée) ; part des achats pendant le trade : 35% ; Bitcoin a fait +0.04% pendant le trade ; résistance à 0.18% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score +3/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- Cause selon l'IA : ATOM long x20: Entrée collée à une résistance, stop trop serré, levier trop gros, volume faible, graphique contre la tendance.
- Cause selon l'IA : UNI long x20: Entrée collée à une résistance, stop trop serré, levier trop gros, volume faible, graphique contre la tendance.
- Cause selon l'IA : FIL long x10: Entrée trop tardive, stop trop serré, levier trop gros, volume faible, graphique contre la tendance.
- Cause selon l'IA : ICP long x10: Entrée trop tardive, stop trop serré, levier trop gros, volume faible, graphique contre la tendance.
- Cause selon l'IA : ARB long x20: Entrée collée à une résistance, stop trop serré, levier trop gros, volume faible, graphique contre la tendance.
- Cause selon l'IA : XRP long x20: Entrée collée à une résistance, stop trop serré, levier trop gros, volume faible, graphique contre la tendance, volume pendant le trade faible, pa
- Décision : règles corrigées

**27/12 02:27, ICP : estimé +1.5 %, obtenu -13.7 % (-6.86 $) ; ARB : estimé +1.5 %, obtenu -23.0 % (-11.51 $) ; STRK : estimé +2 %, obtenu -14.0 % (-7.00 $)**

- Bilan : 26 trades, 3 gagnants, moyenne -10.19% par trade, total -132.47$
- Ce qui marche : Sortie à l'objectif
- Enquête ICP : volume pendant le trade : x1.8 la normale (x1.2 à l'entrée) ; part des achats pendant le trade : 48% ; Bitcoin a fait -0.18% pendant le trade : le marché entier est allé contre toi ; résistance à 0.21% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score -5/5 dans ton sens : tu es entré contre le graphique ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- Enquête ARB : volume pendant le trade : x0.7 la normale (x1.0 à l'entrée) ; part des achats pendant le trade : 49% ; Bitcoin a fait -0.10% pendant le trade ; résistance à 0.67% du prix d'entrée, avant ton objectif de 1.5% ; graphique à l'entrée : score -5/5 dans ton sens : tu es entré contre le graphique ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- Enquête STRK : volume pendant le trade : x0.6 la normale (x0.5 à l'entrée) ; part des achats pendant le trade : 49% ; Bitcoin a fait -0.12% pendant le trade ; support à 0.56% du prix d'entrée, avant ton objectif de 1.5% ; graphique à l'entrée : score -3/5 dans ton sens : tu es entré contre le graphique ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- Cause selon l'IA : WLD: Entrée collée à une résistance, stop trop serré, levier trop gros, mauvais sens par rapport à la tendance de fond.
- Cause selon l'IA : INJ: Entrée trop tardive, stop trop serré, levier trop gros, volume faible.
- Cause selon l'IA : JUP: Entrée trop tardive, stop trop serré, levier trop gros, volume faible.
- Cause selon l'IA : ENA: Entrée trop tardive, stop trop serré, levier trop gros, mauvais sens par rapport à la tendance de fond.
- Cause selon l'IA : SUI: Entrée trop tardive, stop trop serré, levier trop gros, volume faible.
- Cause selon l'IA : ATOM: Entrée trop tardive, stop trop serré, levier trop gros, volume faible.
- Décision : règles corrigées

**27/12 02:06, HBAR : estimé +1 %, obtenu -11.0 % (-5.52 $) ; ZRO : estimé +1 %, obtenu -2.0 % (-1.02 $) ; DOT : estimé +1.5 %, obtenu -9.4 % (-4.70 $) ; WLD : estimé +1.5 %, obtenu -22.3 % (-11.16 $) ; INJ : estimé +1.5 %, obtenu -11.2 % (-5.62 $) ; JUP : estimé +0.8 %, obtenu -6.1 % (-3.06 $) ; ENA : estimé +2.5 %, obtenu -26.6 % (-13.32 $) ; SUI : estimé +1.5 %, obtenu -14.0 % (-7.02 $) ; ATOM : estimé +1.5 %, obtenu -12.7 % (-6.33 $) ; TAO : estimé +10 %, obtenu +16.6 % (+8.31 $) ; UNI : estimé +1.5 %, obtenu -26.7 % (-13.37 $) ; FIL : estimé +1.5 %, obtenu -11.0 % (-5.52 $)**

- Bilan : 16 trades, 2 gagnants, moyenne -8.35% par trade, total -66.80$
- Ce qui marche : Sortie à l'objectif
- Enquête HBAR : volume pendant le trade : x0.5 la normale (x1.0 à l'entrée) ; part des achats pendant le trade : 39% ; Bitcoin a fait +0.26% pendant le trade ; résistance à 0.11% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score +1/5 dans ton sens ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- Enquête ZRO : volume pendant le trade : x0.4 la normale (x0.8 à l'entrée) ; part des achats pendant le trade : 49% ; Bitcoin a fait +0.32% pendant le trade ; résistance à 0.32% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score -5/5 dans ton sens : tu es entré contre le graphique ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- Enquête DOT : volume pendant le trade : x0.4 la normale (x0.8 à l'entrée) ; part des achats pendant le trade : 50% ; Bitcoin a fait +0.26% pendant le trade ; résistance à 0.18% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score +1/5 dans ton sens ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- Enquête WLD : volume pendant le trade : x0.5 la normale (x1.4 à l'entrée) ; part des achats pendant le trade : 54% ; Bitcoin a fait +0.11% pendant le trade ; résistance à 0.19% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score +1/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- Enquête INJ : volume pendant le trade : x0.1 la normale (x0.1 à l'entrée) ; part des achats pendant le trade : 55% ; Bitcoin a fait -0.02% pendant le trade ; résistance à 0.06% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score +5/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- Enquête JUP : volume pendant le trade : x0.4 la normale (x1.1 à l'entrée) ; part des achats pendant le trade : 46% ; Bitcoin a fait +0.28% pendant le trade ; résistance à 0.05% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; stop de 0.5% plus petit que l'agitation normale sur 1h (0.5%) ; graphique à l'entrée : score +3/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- Enquête ENA : volume pendant le trade : x1.1 la normale (x3.1 à l'entrée) ; part des achats pendant le trade : 33% ; Bitcoin a fait -0.05% pendant le trade ; résistance à 0.08% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score +3/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- Enquête SUI : volume pendant le trade : x0.3 la normale (x0.7 à l'entrée) ; part des achats pendant le trade : 48% ; Bitcoin a fait -0.00% pendant le trade ; résistance à 0.44% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score -5/5 dans ton sens : tu es entré contre le graphique ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- Enquête ATOM : volume pendant le trade : x1.0 la normale (x1.3 à l'entrée) ; part des achats pendant le trade : 29% ; Bitcoin a fait -0.29% pendant le trade : le marché entier est allé contre toi ; résistance à 0.21% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score -3/5 dans ton sens : tu es entré contre le graphique ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- Enquête UNI : volume pendant le trade : x1.5 la normale (x1.2 à l'entrée) ; part des achats pendant le trade : 55% ; Bitcoin a fait -0.05% pendant le trade ; résistance à 0.38% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score +5/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- Enquête FIL : volume pendant le trade : x0.4 la normale (x0.9 à l'entrée) ; part des achats pendant le trade : 40% ; Bitcoin a fait -0.22% pendant le trade : le marché entier est allé contre toi ; résistance à 0.39% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score +1/5 dans ton sens ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- Cause selon l'IA : ZEC: Entrée trop tardive, stop trop serré (le prix est reparti dans ton sens après la sortie). Levier trop gros.
- Cause selon l'IA : NEAR: Entrée trop tardive, stop trop serré (le prix est reparti dans ton sens après la sortie). Levier trop gros.
- Cause selon l'IA : ALGO: Entrée trop tardive, stop trop serré (le prix est reparti dans ton sens après la sortie). Levier trop gros.
- Cause selon l'IA : INJ: Entrée trop tardive, stop trop serré (le prix est reparti dans ton sens après la sortie). Levier trop gros.
- Cause selon l'IA : TAO: Entrée trop tardive, stop trop serré (le prix est reparti dans ton sens après la sortie). Levier trop gros.
- Cause selon l'IA : GRAM: Entrée trop tardive, stop trop serré (le prix est reparti dans ton sens après la sortie). Levier trop gros. Volume insuffisant pendant le trade, entrée co
- Décision : règles gardées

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

