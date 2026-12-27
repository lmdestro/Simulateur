# Journal du labo

17298 stratégies testées sur environ 9 jours de vrais prix. Idées de l'IA : 12, dont 1 retenues.

Note à battre : **14.36**. C'est la meilleure note obtenue par pure chance sur un faux marché. Au-dessus, une stratégie est dite solide ; en dessous, elle peut n'être qu'un coup de chance.

## Stratégies en direct

- **S9** (labo, « croisement ») : btc1h > 0.415 et fond < -2.13 et rsi < 0.995 et serie > -4.13 ; long seulement ; stop 3.5 %, objectif 6.41 %, 325 min max. En direct : 0 trades, +0.00 $. Attendu au labo : +0.58 % du prix par trade.
- **S10** (labo, « croisement ») : btc1h > 0.273 et h24 < -3.52 ; long seulement ; stop 2.94 %, objectif 8 %, 480 min max. En direct : 0 trades, +0.00 $. Attendu au labo : +0.24 % du prix par trade.
- **S11** (labo, « croisement ») : btc1h > 0.415 et fond < -2.55 et m15 > -0.313 ; long seulement ; stop 1.52 %, objectif 6 %, 415 min max. En direct : 0 trades, +0.00 $. Attendu au labo : +1.03 % du prix par trade.
- **S12** (labo, « croisement ») : fond < -1.87 et h24 < -1.41 ; long seulement ; stop 2.94 %, objectif 4.92 %, 480 min max. En direct : 0 trades, +0.00 $. Attendu au labo : +0.50 % du prix par trade.
- **S13** (labo, « croisement ») : h24 < -2.82 et ma50 < 0.0292 ; long seulement ; stop 2.94 %, objectif 8 %, 480 min max. En direct : 0 trades, +0.00 $. Attendu au labo : +0.20 % du prix par trade.
- **S14** (labo, « croisement ») : h24 < -2.82 et rsi < 0.995 et serie > -1.35 ; long seulement ; stop 1.47 %, objectif 8 %, 480 min max. En direct : 0 trades, +0.00 $. Attendu au labo : +0.08 % du prix par trade.
- **S15** (labo, « trouvaille ») : compression < 0.592 et fond < -2.55 et foule < 17.4 et volume > 0.21 ; long et short en miroir ; stop 3 %, objectif 8 %, 480 min max. En direct : 0 trades, +0.00 $. Attendu au labo : +0.50 % du prix par trade.
- **S16** (labo, « croisement ») : btc1h > 0.415 et fond < -1.96 et ma50 < 0.0222 ; long seulement ; stop 3.5 %, objectif 3.35 %, 480 min max. En direct : 0 trades, +0.00 $. Attendu au labo : +1.00 % du prix par trade.

## Meilleures au labo

| Règles | Note | Gain moyen | Réussite | Contrôle récent |
|---|---|---|---|---|
| fond < -2.23 et h24 > -1.31 et place24 < 67.3 et volume > 0.388 ; long seulement ; stop 3.5 %, objectif 4.98 %, 480 min max | 5.88 | +1.64 % | 76 % | +0.04 % |
| acheteurs < 58.1 et fond < -2.23 et h24 > -1.67 et m15 < 0.685 ; long seulement ; stop 3.5 %, objectif 4.92 %, 480 min max | 5.54 | +1.52 % | 75 % | +0.30 % |
| fond < -2.23 et h24 > -1.54 et meche > 0 et place24 < 70.1 ; long seulement ; stop 3.5 %, objectif 3.84 %, 480 min max | 5.36 | +1.42 % | 77 % | +0.23 % |
| fond < -2.23 et force < 0.261 et h24 > -1.8 ; long seulement ; stop 3.5 %, objectif 6.43 %, 480 min max | 5.26 | +1.68 % | 76 % | +0.23 % |
| fond < -2.23 et force < 0.233 et h24 > -1.8 et serie < 1.04 ; long seulement ; stop 3.49 %, objectif 6.43 %, 480 min max | 5.25 | +1.65 % | 75 % | +0.27 % |
| btc1h > 0.415 et fond < -1.96 et ma50 < 0.0372 et serie > -2.24 ; long seulement ; stop 3.5 %, objectif 3.41 %, 480 min max | 4.37 | +1.00 % | 69 % | +0.42 % |
| fond < -2.24 et foule < 94.6 et serie > 1 ; long seulement ; stop 3.5 %, objectif 4.87 %, 480 min max | 1.76 | +0.52 % | 59 % | +0.07 % |
| fond < -2.24 et foule < 94.6 et ma20 > 1.86e+11 et serie > 1 ; long seulement ; stop 3.5 %, objectif 4.87 %, 480 min max | 0.88 | +0.22 % | 51 % | +0.04 % |

## Ce que l'IA retient

Les pertes et les abandons ont montré que des conditions telles que le volume élevé, la part des achats au marché et la réaction de Bitcoin étaient souvent des indicateurs de trades perdants. Il est donc important d'éviter ces signaux potentiellement négatifs.

## Journal

- 27/12 09:21 : Idée de l'IA « Stratégie de volume et de pression des a » : rejetée par le labo. acheteurs > 50 et btc1h < -0.25 et foule < 10 et volume > 0.5 ; long seulement ; stop 3 %, objectif 8 %, 480 min max
- 27/12 09:21 : Idée de l'IA « Stratégie de volatilité et de réaction à » : rejetée par le labo. btc1h > 0.35 et compression < 0.6 et ma200 > 0.02 et place24 < 30 ; long seulement ; stop 2.5 %, objectif 6 %, 360 min max
- 27/12 09:21 : Idée de l'IA « Stratégie du mélange de pression et de m » : rejetée par le labo. fond < -2.25 et foule > 20 et h24 < -2.54 et meche > 60 ; long seulement ; stop 3.5 %, objectif 8 %, 420 min max
- 27/12 09:15 : S16 entre en direct (à l'essai) : btc1h > 0.415 et fond < -1.96 et ma50 < 0.0222 ; long seulement ; stop 3.5 %, objectif 3.35 %, 480 min max
- 27/12 09:11 : Idée de l'IA « Stratégie des bougies haussières avec éx » : rejetée par le labo. btc1h < -0.416 et ma200 < -0.84 et serie > 3 ; long seulement ; stop 0.8 %, objectif 2 %, 360 min max
- 27/12 09:11 : Idée de l'IA « Stratégie du volume et de la foule » : rejetée par le labo. acheteurs > 60 et btc1h > 0.416 et foule > 75 et volume > 1.2 ; long seulement ; stop 1 %, objectif 2.5 %, 240 min max
- 27/12 09:11 : Idée de l'IA « Stratégie de compression avant explosion » : rejetée par le labo. btc1h < 0.416 et compression < 0.2 et ma200 > 0.84 et meche > 0 ; long seulement ; stop 0.5 %, objectif 1.5 %, 120 min max
- 27/12 09:10 : S15 entre en direct (à l'essai) : compression < 0.592 et fond < -2.55 et foule < 17.4 et volume > 0.21 ; long et short en miroir ; stop 3 %, objectif 8 %, 480 min max
- 27/12 09:10 : S14 entre en direct (à l'essai) : h24 < -2.82 et rsi < 0.995 et serie > -1.35 ; long seulement ; stop 1.47 %, objectif 8 %, 480 min max
- 27/12 09:10 : S13 entre en direct (à l'essai) : h24 < -2.82 et ma50 < 0.0292 ; long seulement ; stop 2.94 %, objectif 8 %, 480 min max
- 27/12 09:10 : S12 entre en direct (à l'essai) : fond < -1.87 et h24 < -1.41 ; long seulement ; stop 2.94 %, objectif 4.92 %, 480 min max
- 27/12 09:10 : S11 entre en direct (à l'essai) : btc1h > 0.415 et fond < -2.55 et m15 > -0.313 ; long seulement ; stop 1.52 %, objectif 6 %, 415 min max
- 27/12 09:10 : S10 entre en direct (à l'essai) : btc1h > 0.273 et h24 < -3.52 ; long seulement ; stop 2.94 %, objectif 8 %, 480 min max
- 27/12 09:10 : S9 entre en direct (à l'essai) : btc1h > 0.415 et fond < -2.13 et rsi < 0.995 et serie > -4.13 ; long seulement ; stop 3.5 %, objectif 6.41 %, 325 min max
- 27/12 08:46 : Idée de l'IA « Stratégie Bollinger et RSI » : retenue par le labo (+0.12 % par trade). bollinger < -2.5 et h4 < -2.36 et rsi > 0.435 ; long seulement ; stop 3 %, objectif 7 %, 420 min max
- 27/12 08:46 : Idée de l'IA « Stratégie RSI et Volume » : rejetée par le labo. rsi < 0.5 et volume1h > 10 ; long seulement ; stop 2 %, objectif 6 %, 180 min max
- 27/12 08:46 : Idée de l'IA « Stratégie Foule et Compression avant Exp » : rejetée par le labo. compression < 0.3 et foule > 50 ; long seulement ; stop 3 %, objectif 5 %, 300 min max
- 27/12 08:41 : S8 entre en direct (à l'essai) : acheteurs < 41.8 et btc15 < 0.101 et ma200 < -2.27 et serie > -1 ; long seulement ; stop 2 %, objectif 6 %, 480 min max
- 27/12 08:41 : S7 entre en direct (à l'essai) : fond < 1.04 et ma200 < -1.72 et ma200 > -2.42 ; long seulement ; stop 3.45 %, objectif 5.35 %, 480 min max
- 27/12 08:41 : S6 entre en direct (à l'essai) : acheteurs < 45.2 et btc1h < -0.406 et ma200 < -1.5 et rsi < 0.987 ; long seulement ; stop 3.16 %, objectif 5.9 %, 480 min max
- 27/12 08:36 : Idée de l'IA « Stratégie de Mèches et de Volume » : rejetée par le labo. btc1h < -0.8 et ma200 > 0.9 et meche > 90 et volume < 0.5 ; long seulement ; stop 2 %, objectif 4 %, 180 min max
- 27/12 08:36 : Idée de l'IA « Mélange de Bollinger et de la Foule » : rejetée par le labo. bollinger > 1.25 et foule < 25 et ma50 < -1.5 et place24 < 10 ; long seulement ; stop 1.2 %, objectif 3 %, 300 min max
- 27/12 08:36 : Idée de l'IA « Combinaison Volume et Force relative » : rejetée par le labo. acheteurs < 25 et btc1h < -0.5 et ma200 > 1.2 et volume1h > 1.8 ; long seulement ; stop 1.5 %, objectif 3 %, 240 min max
- 27/12 08:36 : S5 entre en direct (à l'essai) : bollinger < -4.06e+11 et ma50 < 0.15 ; long et short en miroir ; stop 0.8 %, objectif 6 %, 480 min max
- 27/12 08:36 : S4 entre en direct (à l'essai) : ma200 < -1.72 et rsi < 0.992 ; long seulement ; stop 2.49 %, objectif 6 %, 430 min max
- 27/12 08:36 : S3 entre en direct (à l'essai) : fond < -0.0201 et force < -1.04 et foule > 52 ; long seulement ; stop 0.63 %, objectif 6 %, 180 min max
- 27/12 08:36 : S2 entre en direct (à l'essai) : bollinger < -3.89e+11 et ma20 < 2030 et ma50 < 0.15 et rsi < 0.979 ; long et short en miroir ; stop 1.22 %, objectif 6 %, 480 min max
- 27/12 08:36 : S1 entre en direct (à l'essai) : acheteurs < 43.5 et force < 0.358 et ma200 < -2.33 et ma50 < -2.18 ; long et short en miroir ; stop 2 %, objectif 5.84 %, 240 min max

## Enquêtes sur les dernières pertes

- ENA (suivi de tendance, -6.83 $) : volume pendant le trade : x0.9 la normale (x0.8 à l'entrée) ; part des achats pendant le trade : 48% ; Bitcoin a fait +0.91% pendant le trade : le marché entier est allé contre toi ; support à 0.08% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +1/5 dans ton sens ; trade contre la MA200 1h, donc contre la tendance de fond ; entrée au bord de la bande de Bollinger : mouvement déjà étiré ; actualité sur ce coin : aucune trouvée
- FIL (suivi de tendance, -6.73 $) : volume pendant le trade : x0.7 la normale (x0.7 à l'entrée) ; part des achats pendant le trade : 46% ; Bitcoin a fait +0.68% pendant le trade : le marché entier est allé contre toi ; support à 0.21% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +5/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- TAO (suivi de tendance, -17.08 $) : volume pendant le trade : x0.7 la normale (x0.4 à l'entrée) ; part des achats pendant le trade : 53% ; Bitcoin a fait +0.73% pendant le trade : le marché entier est allé contre toi ; support à 0.39% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 2.5% ; graphique à l'entrée : score +1/5 dans ton sens ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- XLM (suivi de tendance, -6.61 $) : volume pendant le trade : x0.6 la normale (x0.2 à l'entrée) ; part des achats pendant le trade : 41% ; Bitcoin a fait +0.87% pendant le trade : le marché entier est allé contre toi ; support à 0.09% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +5/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- LINK (suivi de tendance, -3.99 $) : volume pendant le trade : x0.8 la normale (x0.6 à l'entrée) ; part des achats pendant le trade : 48% ; Bitcoin a fait +0.60% pendant le trade : le marché entier est allé contre toi ; support à 0.05% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +1/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- ETC (suivi de tendance, -6.70 $) : volume pendant le trade : x0.6 la normale (x0.6 à l'entrée) ; part des achats pendant le trade : 53% ; Bitcoin a fait +0.71% pendant le trade : le marché entier est allé contre toi ; support à 0.21% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +1/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- CAKE (suivi de tendance, -3.84 $) : volume pendant le trade : x0.3 la normale (x0.5 à l'entrée) ; part des achats pendant le trade : 53% ; Bitcoin a fait +0.61% pendant le trade : le marché entier est allé contre toi ; support à 0.07% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score -1/5 dans ton sens : tu es entré contre le graphique ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- ZEC (suivi de tendance, -7.27 $) : volume pendant le trade : x0.8 la normale (x0.5 à l'entrée) ; part des achats pendant le trade : 59% ; Bitcoin a fait +0.69% pendant le trade : le marché entier est allé contre toi ; support à 0.07% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score -1/5 dans ton sens : tu es entré contre le graphique ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- ALGO (cassure, -7.84 $) : volume pendant le trade : x1.7 la normale (x0.8 à l'entrée) ; part des achats pendant le trade : 46% ; Bitcoin a fait +0.32% pendant le trade ; résistance à 1.47% du prix d'entrée, avant ton objectif de 1.5% ; graphique à l'entrée : score +5/5 dans ton sens ; entrée au bord de la bande de Bollinger : mouvement déjà étiré ; actualité sur ce coin : aucune trouvée
- XRP (suivi de tendance, -3.65 $) : volume pendant le trade : x0.7 la normale (x0.5 à l'entrée) ; part des achats pendant le trade : 41% ; Bitcoin a fait +0.56% pendant le trade : le marché entier est allé contre toi ; support à 0.11% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +1/5 dans ton sens ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- STRK (cassure, -16.22 $) : volume pendant le trade : x2.9 la normale (x5.7 à l'entrée) ; part des achats pendant le trade : 49% ; Bitcoin a fait +0.24% pendant le trade ; résistance à 0.98% du prix d'entrée, avant ton objectif de 1.5% ; stop de 1.2% plus petit que l'agitation normale sur 1h (2.2%) ; graphique à l'entrée : score +5/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- JUP (suivi de tendance, -6.69 $) : volume pendant le trade : x0.5 la normale (x3.1 à l'entrée) ; part des achats pendant le trade : 54% ; Bitcoin a fait +0.41% pendant le trade : le marché entier est allé contre toi ; support à 0.15% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +5/5 dans ton sens ; entrée au bord de la bande de Bollinger : mouvement déjà étiré ; actualité sur ce coin : aucune trouvée
- RENDER (suivi de tendance, -6.96 $) : volume pendant le trade : x0.3 la normale (x0.7 à l'entrée) ; part des achats pendant le trade : 46% ; Bitcoin a fait +0.32% pendant le trade : le marché entier est allé contre toi ; support à 0.10% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +1/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- AAVE (suivi de tendance, -6.60 $) : volume pendant le trade : x0.8 la normale (x0.2 à l'entrée) ; part des achats pendant le trade : 41% ; Bitcoin a fait +0.35% pendant le trade : le marché entier est allé contre toi ; support à 0.12% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +1/5 dans ton sens ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- POL (suivi de tendance, -6.52 $) : volume pendant le trade : x0.5 la normale (x0.7 à l'entrée) ; part des achats pendant le trade : 57% ; Bitcoin a fait +0.25% pendant le trade : le marché entier est allé contre toi ; support à 0.05% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +3/5 dans ton sens ; entrée au bord de la bande de Bollinger : mouvement déjà étiré ; actualité sur ce coin : aucune trouvée
