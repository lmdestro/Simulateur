# Journal du labo

5040 stratégies testées sur environ 9 jours de vrais prix. Idées de l'IA : 3, dont 0 retenues.

Note à battre : **13.50**. C'est la meilleure note obtenue par pure chance sur un faux marché. Au-dessus, une stratégie est dite solide ; en dessous, elle peut n'être qu'un coup de chance.

## Stratégies en direct

- **S1** (labo, « trouvaille ») : acheteurs < 43.5 et force < 0.358 et ma200 < -2.33 et ma50 < -2.18 ; long et short en miroir ; stop 2 %, objectif 5.84 %, 240 min max. En direct : 0 trades, +0.00 $. Attendu au labo : +0.19 % du prix par trade.
- **S2** (labo, « trouvaille ») : bollinger < -3.89e+11 et ma20 < 2030 et ma50 < 0.15 et rsi < 0.979 ; long et short en miroir ; stop 1.22 %, objectif 6 %, 480 min max. En direct : 0 trades, +0.00 $. Attendu au labo : +0.25 % du prix par trade.
- **S3** (labo, « croisement ») : fond < -0.0201 et force < -1.04 et foule > 52 ; long seulement ; stop 0.63 %, objectif 6 %, 180 min max. En direct : 0 trades, +0.00 $. Attendu au labo : +0.23 % du prix par trade.
- **S4** (labo, « croisement ») : ma200 < -1.72 et rsi < 0.992 ; long seulement ; stop 2.49 %, objectif 6 %, 430 min max. En direct : 0 trades, +0.00 $. Attendu au labo : +0.31 % du prix par trade.
- **S5** (labo, « trouvaille ») : bollinger < -4.06e+11 et ma50 < 0.15 ; long et short en miroir ; stop 0.8 %, objectif 6 %, 480 min max. En direct : 0 trades, +0.00 $. Attendu au labo : +0.08 % du prix par trade.

## Meilleures au labo

| Règles | Note | Gain moyen | Réussite | Contrôle récent |
|---|---|---|---|---|
| fond < 1.04 et ma200 < -1.72 et ma200 > -2.42 et rsi < 1.28 ; long seulement ; stop 3.45 %, objectif 5.35 %, 480 min max | 3.68 | +0.88 % | 58 % | +0.45 % |
| acheteurs < 45.2 et btc1h < -0.406 et ma200 < -1.38 ; long seulement ; stop 3.16 %, objectif 5.9 %, 480 min max | 3.49 | +0.70 % | 59 % | +0.32 % |
| fond < 1.04 et ma200 < -1.72 et ma200 > -2.42 et rsi < 1.28 ; long seulement ; stop 3.45 %, objectif 6 %, 480 min max | 3.46 | +0.89 % | 57 % | +0.47 % |
| fond < 1.14 et ma200 < -1.72 et ma200 > -2.42 et rsi < 1.28 ; long seulement ; stop 3.45 %, objectif 6 %, 480 min max | 3.32 | +0.83 % | 57 % | +0.46 % |
| acheteurs < 45.2 et btc1h < -0.406 et ma200 < -1.38 et rsi < 0.987 ; long seulement ; stop 3.5 %, objectif 5.9 %, 480 min max | 3.18 | +0.72 % | 60 % | +0.35 % |
| acheteurs < 41.8 et btc1h < -0.406 et force < 1.74 et ma200 < -1.27 ; long seulement ; stop 2.8 %, objectif 6 %, 480 min max | 2.97 | +0.61 % | 58 % | +0.49 % |
| acheteurs < 41.8 et btc1h < -0.406 et force < 1.95 et ma200 < -1.27 ; long seulement ; stop 2.8 %, objectif 6 %, 480 min max | 2.97 | +0.61 % | 58 % | +0.49 % |
| btc15 < 0.219 et btc1h < -0.31 et ma200 < -1.03 ; long seulement ; stop 2 %, objectif 7.81 %, 480 min max | 2.96 | +0.41 % | 50 % | +0.10 % |
| btc15 < 0.219 et btc1h < -0.31 et h4 < 1.3 et ma200 < -1.03 ; long seulement ; stop 2 %, objectif 7.81 %, 480 min max | 2.96 | +0.41 % | 50 % | +0.10 % |
| btc15 < 0.214 et btc1h < -0.31 et h4 < 1.3 et ma200 < -1.03 ; long seulement ; stop 2 %, objectif 7.81 %, 480 min max | 2.96 | +0.41 % | 50 % | +0.10 % |

## Ce que l'IA retient

Les pertes récentes montrent des caractéristiques communes, notamment des volumes élevés pendant les trades, des entrées collées à des obstacles support ou résistance, et des conditions où le marché est globalement en désaccord avec la position prise. Les conditions de forte pression acheteure et le comportement du BTC sont souvent absents, ce qui pourrait expliquer certaines pertes.

## Journal

- 27/12 08:36 : Idée de l'IA « Stratégie de Mèches et de Volume » : rejetée par le labo. btc1h < -0.8 et ma200 > 0.9 et meche > 90 et volume < 0.5 ; long seulement ; stop 2 %, objectif 4 %, 180 min max
- 27/12 08:36 : Idée de l'IA « Mélange de Bollinger et de la Foule » : rejetée par le labo. bollinger > 1.25 et foule < 25 et ma50 < -1.5 et place24 < 10 ; long seulement ; stop 1.2 %, objectif 3 %, 300 min max
- 27/12 08:36 : Idée de l'IA « Combinaison Volume et Force relative » : rejetée par le labo. acheteurs < 25 et btc1h < -0.5 et ma200 > 1.2 et volume1h > 1.8 ; long seulement ; stop 1.5 %, objectif 3 %, 240 min max
- 27/12 08:36 : S5 entre en direct (à l'essai) : bollinger < -4.06e+11 et ma50 < 0.15 ; long et short en miroir ; stop 0.8 %, objectif 6 %, 480 min max
- 27/12 08:36 : S4 entre en direct (à l'essai) : ma200 < -1.72 et rsi < 0.992 ; long seulement ; stop 2.49 %, objectif 6 %, 430 min max
- 27/12 08:36 : S3 entre en direct (à l'essai) : fond < -0.0201 et force < -1.04 et foule > 52 ; long seulement ; stop 0.63 %, objectif 6 %, 180 min max
- 27/12 08:36 : S2 entre en direct (à l'essai) : bollinger < -3.89e+11 et ma20 < 2030 et ma50 < 0.15 et rsi < 0.979 ; long et short en miroir ; stop 1.22 %, objectif 6 %, 480 min max
- 27/12 08:36 : S1 entre en direct (à l'essai) : acheteurs < 43.5 et force < 0.358 et ma200 < -2.33 et ma50 < -2.18 ; long et short en miroir ; stop 2 %, objectif 5.84 %, 240 min max

## Enquêtes sur les dernières pertes

- ALGO (cassure, -7.84 $) : volume pendant le trade : x1.7 la normale (x0.8 à l'entrée) ; part des achats pendant le trade : 46% ; Bitcoin a fait +0.32% pendant le trade ; résistance à 1.47% du prix d'entrée, avant ton objectif de 1.5% ; graphique à l'entrée : score +5/5 dans ton sens ; entrée au bord de la bande de Bollinger : mouvement déjà étiré ; actualité sur ce coin : aucune trouvée
- XRP (suivi de tendance, -3.65 $) : volume pendant le trade : x0.7 la normale (x0.5 à l'entrée) ; part des achats pendant le trade : 41% ; Bitcoin a fait +0.56% pendant le trade : le marché entier est allé contre toi ; support à 0.11% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +1/5 dans ton sens ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- STRK (cassure, -16.22 $) : volume pendant le trade : x2.9 la normale (x5.7 à l'entrée) ; part des achats pendant le trade : 49% ; Bitcoin a fait +0.24% pendant le trade ; résistance à 0.98% du prix d'entrée, avant ton objectif de 1.5% ; stop de 1.2% plus petit que l'agitation normale sur 1h (2.2%) ; graphique à l'entrée : score +5/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- JUP (suivi de tendance, -6.69 $) : volume pendant le trade : x0.5 la normale (x3.1 à l'entrée) ; part des achats pendant le trade : 54% ; Bitcoin a fait +0.41% pendant le trade : le marché entier est allé contre toi ; support à 0.15% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +5/5 dans ton sens ; entrée au bord de la bande de Bollinger : mouvement déjà étiré ; actualité sur ce coin : aucune trouvée
- RENDER (suivi de tendance, -6.96 $) : volume pendant le trade : x0.3 la normale (x0.7 à l'entrée) ; part des achats pendant le trade : 46% ; Bitcoin a fait +0.32% pendant le trade : le marché entier est allé contre toi ; support à 0.10% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +1/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- AAVE (suivi de tendance, -6.60 $) : volume pendant le trade : x0.8 la normale (x0.2 à l'entrée) ; part des achats pendant le trade : 41% ; Bitcoin a fait +0.35% pendant le trade : le marché entier est allé contre toi ; support à 0.12% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +1/5 dans ton sens ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- POL (suivi de tendance, -6.52 $) : volume pendant le trade : x0.5 la normale (x0.7 à l'entrée) ; part des achats pendant le trade : 57% ; Bitcoin a fait +0.25% pendant le trade : le marché entier est allé contre toi ; support à 0.05% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +3/5 dans ton sens ; entrée au bord de la bande de Bollinger : mouvement déjà étiré ; actualité sur ce coin : aucune trouvée
- ICP (suivi de tendance, -6.56 $) : volume pendant le trade : x0.6 la normale (x3.2 à l'entrée) ; part des achats pendant le trade : 42% ; Bitcoin a fait +0.14% pendant le trade ; support à 0.07% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +3/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- DASH (suivi de tendance, -7.09 $) : volume pendant le trade : x0.7 la normale (x2.1 à l'entrée) ; part des achats pendant le trade : 48% ; Bitcoin a fait +0.26% pendant le trade : le marché entier est allé contre toi ; support à 0.07% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score -1/5 dans ton sens : tu es entré contre le graphique ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- ALGO (suivi de tendance, -7.08 $) : volume pendant le trade : x0.7 la normale (x0.4 à l'entrée) ; part des achats pendant le trade : 68% ; Bitcoin a fait +0.26% pendant le trade : le marché entier est allé contre toi ; support à 0.19% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +1/5 dans ton sens ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- INJ (suivi de tendance, -6.83 $) : volume pendant le trade : x0.2 la normale (x0.2 à l'entrée) ; part des achats pendant le trade : 61% ; Bitcoin a fait +0.25% pendant le trade : le marché entier est allé contre toi ; support à 0.10% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score -3/5 dans ton sens : tu es entré contre le graphique ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- ZRO (suivi de tendance, -3.77 $) : volume pendant le trade : x1.4 la normale (x0.9 à l'entrée) ; part des achats pendant le trade : 41% ; Bitcoin a fait +0.04% pendant le trade ; support à 0.16% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; stop de 0.6% plus petit que l'agitation normale sur 1h (1.0%) ; graphique à l'entrée : score +1/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- SUI (suivi de tendance, -6.83 $) : volume pendant le trade : x0.4 la normale (x0.8 à l'entrée) ; part des achats pendant le trade : 57% ; Bitcoin a fait +0.22% pendant le trade : le marché entier est allé contre toi ; support à 0.07% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +5/5 dans ton sens ; entrée au bord de la bande de Bollinger : mouvement déjà étiré ; actualité sur ce coin : aucune trouvée
- STRK (suivi de tendance, -17.79 $) : volume pendant le trade : x3.9 la normale (x5.3 à l'entrée) ; part des achats pendant le trade : 46% ; Bitcoin a fait +0.04% pendant le trade ; support à 4.74% du prix d'entrée ; stop de 1.5% plus petit que l'agitation normale sur 1h (1.9%) ; graphique à l'entrée : score -5/5 dans ton sens : tu es entré contre le graphique ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- AVAX (suivi de tendance, -3.58 $) : volume pendant le trade : x0.3 la normale (x0.3 à l'entrée) ; part des achats pendant le trade : 45% ; Bitcoin a fait -0.09% pendant le trade ; support à 0.07% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +5/5 dans ton sens ; actualité sur ce coin : aucune trouvée
