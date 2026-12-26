# Ce que l'IA apprend

Après chaque trade (ou 20 minutes sans position), elle cherche ce qui a marché ou raté et réécrit ses règles.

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
| suivi de tendance (en cours) | 4 | 1 | -4.68 % | -9.36 $ |

Elle peut abandonner une approche seulement après 8 trades, et si elle perd.

## Ce qui gagne et ce qui perd

- long : 2 trades, 1 gagnants, moyenne -0.14% par trade, total -0.14$
- short : 2 trades, 0 gagnants, moyenne -9.23% par trade, total -9.23$
- dans le sens de 1h et 4h : 1 trades, 0 gagnants, moyenne -12.35% par trade, total -6.17$
- contre 1h ou 4h : 3 trades, 1 gagnants, moyenne -2.12% par trade, total -3.19$
- levier 10 : 2 trades, 0 gagnants, moyenne -9.23% par trade, total -9.23$
- levier 20 : 2 trades, 1 gagnants, moyenne -0.14% par trade, total -0.14$
- avec la MA200 1h : 3 trades, 1 gagnants, moyenne -4.21% par trade, total -6.31$
- contre la MA200 1h : 1 trades, 0 gagnants, moyenne -6.10% par trade, total -3.05$
- score graphique 3 à 5 dans le sens du trade : 2 trades, 0 gagnants, moyenne -9.23% par trade, total -9.23$
- score graphique négatif dans le sens du trade : 1 trades, 1 gagnants, moyenne +22.26% par trade, total +11.13$
- volume fort à l'entrée (x1,5 et plus) : 1 trades, 0 gagnants, moyenne -6.10% par trade, total -3.05$
- entrée collée à une résistance (long) ou un support (short) : 3 trades, 1 gagnants, moyenne +1.27% par trade, total +1.90$
- moins de 15 min : 1 trades, 0 gagnants, moyenne -6.10% par trade, total -3.05$
- 15 min et plus : 3 trades, 1 gagnants, moyenne -4.21% par trade, total -6.31$
- sortie au stop : 3 trades, 0 gagnants, moyenne -13.66% par trade, total -20.49$
- sortie à l'objectif : 1 trades, 1 gagnants, moyenne +22.26% par trade, total +11.13$

## Analyse de chaque trade

