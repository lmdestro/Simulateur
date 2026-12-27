# Journal du labo

48390 stratégies testées sur environ 9 jours de vrais prix. Idées de l'IA : 15, dont 0 retenues.

Note à battre : **5.21**. C'est la meilleure note obtenue par pure chance sur un faux marché. Au-dessus, une stratégie est dite solide ; en dessous, elle peut n'être qu'un coup de chance.

Contrôle des mesures, valeur médiane : rsi 50.9, bollinger 53.3, acheteurs 50.3, place24 37.3 (attendu : vers 50).

## Stratégies en direct

- **S23** (labo, « croisement ») : ma200 < -1.73 et volume1h < 2.46 ; long seulement ; stop 0.66 %, objectif 6.38 %, suiveur 3 %, 320 min max. En direct : 0 trades, +0.00 $. Attendu au labo : +0.08 % du prix par trade.
- **S24** (labo, « croisement ») : ma200 < -1.7 et meche < 0 ; long seulement ; stop 0.66 %, objectif 6.38 %, suiveur 2 %, 320 min max. En direct : 0 trades, +0.00 $. Attendu au labo : +0.05 % du prix par trade.
- **S25** (labo, « croisement ») : bollinger < 12.8 et ma200 < -2.64 et place24 < 33.3 ; long seulement ; stop 0.5 %, objectif 6.38 %, suiveur 3 %, 320 min max. En direct : 0 trades, +0.00 $. Attendu au labo : +0.02 % du prix par trade.
- **S26** (labo, « croisement ») : h4 < -1.28 et m15 < -0.159 et ma200 < -2.64 ; long seulement ; stop 0.48 %, objectif 7.92 %, suiveur 3 %, 320 min max. En direct : 0 trades, +0.00 $. Attendu au labo : +0.02 % du prix par trade.
- **S27** (labo, « croisement ») : ma200 < -2.64 et rsi < 34 ; long seulement ; stop 0.48 %, objectif 6.38 %, suiveur 3 %, 320 min max. En direct : 0 trades, +0.00 $. Attendu au labo : +0.01 % du prix par trade.
- **S28** (labo, « croisement ») : acheteurs < 34.2 et bollinger < 13.2 et btc1h < -0.135 ; long seulement ; stop 0.84 %, objectif 8 %, suiveur 2 %, 200 min max. En direct : 0 trades, +0.00 $. Attendu au labo : +0.04 % du prix par trade.
- **S29** (labo, « croisement ») : ma20 < -0.159 et ma200 < -1.8 et rsi < 34.9 et volume1h < 2.7 ; long seulement ; stop 0.48 %, objectif 6.38 %, suiveur 3 %, 320 min max. En direct : 0 trades, +0.00 $. Attendu au labo : +0.03 % du prix par trade.
- **S30** (labo, « croisement ») : acheteurs < 41.6 et btc15 < 0.24 et ma200 < -2.38 et rsi < 85.7 ; long seulement ; stop 0.86 %, objectif 8 %, suiveur 2 %, 320 min max. En direct : 0 trades, +0.00 $. Attendu au labo : +0.26 % du prix par trade.

## Meilleures au labo

| Règles | Note | Gain moyen | Réussite | Contrôle récent |
|---|---|---|---|---|
| btc1h < -0.33 et force < 0.741 et h4 < -0.699 et ma200 < -3.19 ; long seulement ; stop 0.58 %, objectif 2.91 %, suiveur 1.92 %, 350 min max | 2.89 | +0.15 % | 32 % | +0.03 % |
| btc1h < -0.31 et compression < 3.28 et ma200 < -3.17 et ma50 < 0.578 ; long seulement ; stop 0.58 %, objectif 3 %, suiveur 1.79 %, 320 min max | 2.73 | +0.16 % | 33 % | +0.11 % |
| ma200 < -3.31 et rsi < 47.6 et volume1h < 1.63 ; long seulement ; stop 0.58 %, objectif 5.81 %, suiveur 1.61 %, 435 min max | 2.72 | +0.07 % | 30 % | +0.25 % |
| btc1h < -0.33 et h1 < 0.202 et ma20 < 1.13 et ma200 < -2.89 ; long seulement ; stop 0.59 %, objectif 2.91 %, suiveur 2.03 %, 355 min max | 2.66 | +0.13 % | 31 % | +0.29 % |
| acheteurs < 41.6 et btc1h < -0.298 et ma200 < -2.19 ; long seulement ; stop 0.6 %, objectif 7.09 %, suiveur 1.89 %, 215 min max | 2.19 | +0.29 % | 42 % | +0.31 % |
| acheteurs < 47.4 et btc1h < -0.303 et ma200 < -2.36 et ma50 < 0.399 ; long seulement ; stop 0.58 %, objectif 3 %, suiveur 1.79 %, 320 min max | 1.93 | +0.09 % | 32 % | +0.37 % |
| btc1h < -0.335 et h4 < -1.11 et ma200 < -2.64 et volume > 0.184 ; long seulement ; stop 0.62 %, objectif 2.98 %, suiveur 1.79 %, 320 min max | 1.79 | +0.06 % | 31 % | +0.27 % |
| btc1h < -0.335 et m15 < -0.0103 et ma200 < -2.41 et serie < 1.81 ; long seulement ; stop 0.58 %, objectif 3.53 %, suiveur 2.16 %, 320 min max | 1.10 | +0.00 % | 27 % | +0.32 % |
| btc1h < -0.308 et ma200 < -1.69 et serie < -1 et volume > 0.209 ; long seulement ; stop 0.58 %, objectif 3.29 %, suiveur 2.06 %, 320 min max | 1.06 | +0.04 % | 30 % | +0.21 % |

## Ce que l'IA retient

Les analyses précédentes suggèrent que des conditions de surachat (RSI) et des conditions de faible volume peuvent être pertinentes. De plus, le fait que le marché global (Bitcoin) aille contre la position peut être un signal important à ignorer. Les conditions de mèche longue peuvent également être pertinentes, car elles peuvent indiquer une résistance à la vente. Les conditions de la foule et la

## Journal

- 27/12 13:16 : Idée de l'IA « Stratégie de la force relative » : rejetée par le labo. btc15 < -0.3 et force < -0.5 et ma200 < -2.5 et place24 < 70 ; long seulement ; stop 0.4 %, objectif 6 %, suiveur 1.3 %, 360 min max
- 27/12 13:15 : Idée de l'IA « Stratégie de la mèche de rejet » : rejetée par le labo. btc1h < -0.5 et ma200 < -2 et meche > 50 et place24 < 65 ; long seulement ; stop 0.7 %, objectif 4 %, suiveur 1.3 %, 180 min max
- 27/12 13:15 : Idée de l'IA « Stratégie de pression de volume » : rejetée par le labo. btc1h < -0.2 et ma200 < -2.6 et serie < 1.5 et volume1h > 2.5 ; long seulement ; stop 0.5 %, objectif 5 %, suiveur 1.3 %, 240 min max
- 27/12 13:06 : Idée de l'IA « Stratégie du miroir du marché » : rejetée par le labo. btc1h < -0.35 et force < 0 et foule < 40 et ma200 > -2.5 ; long seulement ; stop 0.8 %, objectif 4.5 %, suiveur 1.3 %, 300 min max
- 27/12 13:06 : Idée de l'IA « Stratégie de compression avant explosion » : rejetée par le labo. btc1h < -0.1 et compression < 1.5 et meche > 40 et volume1h > 3 ; long seulement ; stop 1 %, objectif 5 %, suiveur 1.3 %, 180 min max
- 27/12 13:06 : Idée de l'IA « Stratégie du marché à suivre » : rejetée par le labo. btc1h > 0.125 et force > 0 et foule > 60 et volume1h > 2 ; long seulement ; stop 0.5 %, objectif 3.5 %, suiveur 1.3 %, 240 min max
- 27/12 13:06 : S30 reçoit un stop suiveur à 2 %
- 27/12 13:06 : S29 reçoit un stop suiveur à 3 %
- 27/12 13:06 : S28 reçoit un stop suiveur à 2 %
- 27/12 13:06 : S27 reçoit un stop suiveur à 3 %
- 27/12 13:06 : S26 reçoit un stop suiveur à 3 %
- 27/12 13:06 : S25 reçoit un stop suiveur à 3 %
- 27/12 13:06 : S24 reçoit un stop suiveur à 2 %
- 27/12 13:06 : S23 reçoit un stop suiveur à 3 %
- 27/12 12:45 : Idée de l'IA « Strategy de Croissance de la BTC » : rejetée par le labo. btc15 > 0.2 et btc1h > 0.3 et ma50 < -1.5 ; long seulement ; stop 0.4 %, objectif 8 %, 360 min max
- 27/12 12:45 : Idée de l'IA « Strategy de Récession de la Foule » : rejetée par le labo. btc1h < -0.25 et foule < 40 et place24 > 60 ; long seulement ; stop 0.5 %, objectif 6 %, 150 min max
- 27/12 12:45 : Idée de l'IA « Strategy de Croissance de Volume » : rejetée par le labo. btc1h < -0.3 et compression < 0.5 et volume > 3 ; long seulement ; stop 0.3 %, objectif 5 %, 240 min max
- 27/12 12:35 : Idée de l'IA « Stratégie de force relative et de majeur » : rejetée par le labo. btc15 > 0.2 et force > 2.5 et place24 < 10 ; long seulement ; stop 0.7 %, objectif 4.5 %, 300 min max
- 27/12 12:35 : Idée de l'IA « Stratégie de compression et de mèche » : rejetée par le labo. btc1h > 0.15 et compression < 0.5 et meche > 75 ; long seulement ; stop 0.5 %, objectif 3.29 %, 120 min max
- 27/12 12:35 : Idée de l'IA « Stratégie de pression sur la foule et le » : rejetée par le labo. acheteurs > 50 et btc1h > 0.3 et ma200 < -2.5 ; long seulement ; stop 0.65 %, objectif 2.5 %, 240 min max
- 27/12 12:30 : S30 entre en direct (à l'essai) : acheteurs < 41.6 et btc15 < 0.24 et ma200 < -2.38 et rsi < 85.7 ; long seulement ; stop 0.86 %, objectif 8 %, 320 min max
- 27/12 12:25 : S29 entre en direct (à l'essai) : ma20 < -0.159 et ma200 < -1.8 et rsi < 34.9 et volume1h < 2.7 ; long seulement ; stop 0.48 %, objectif 6.38 %, 320 min max
- 27/12 12:25 : S28 entre en direct (à l'essai) : acheteurs < 34.2 et bollinger < 13.2 et btc1h < -0.135 ; long seulement ; stop 0.84 %, objectif 8 %, 200 min max
- 27/12 12:25 : S27 entre en direct (à l'essai) : ma200 < -2.64 et rsi < 34 ; long seulement ; stop 0.48 %, objectif 6.38 %, 320 min max
- 27/12 12:25 : S26 entre en direct (à l'essai) : h4 < -1.28 et m15 < -0.159 et ma200 < -2.64 ; long seulement ; stop 0.48 %, objectif 7.92 %, 320 min max
- 27/12 12:25 : S25 entre en direct (à l'essai) : bollinger < 12.8 et ma200 < -2.64 et place24 < 33.3 ; long seulement ; stop 0.5 %, objectif 6.38 %, 320 min max
- 27/12 12:25 : S24 entre en direct (à l'essai) : ma200 < -1.7 et meche < 0 ; long seulement ; stop 0.66 %, objectif 6.38 %, 320 min max
- 27/12 12:25 : S23 entre en direct (à l'essai) : ma200 < -1.73 et volume1h < 2.46 ; long seulement ; stop 0.66 %, objectif 6.38 %, 320 min max
- 27/12 12:24 : Idée de l'IA « Stratégie de croisement de bandes de B » : rejetée par le labo. bollinger > 0.75 et btc15 < -0.1 et meche < -50 ; long seulement ; stop 2 %, objectif 4 %, 240 min max
- 27/12 12:24 : Idée de l'IA « Stratégie basée sur la force relative et » : rejetée par le labo. force > 0.85 et ma50 > 1.5 et place24 < 35 ; long seulement ; stop 2 %, objectif 5 %, 360 min max
- 27/12 12:24 : Idée de l'IA « Stratégie de compression avant explosion » : rejetée par le labo. btc15 > -0.15 et compression < 1.5 et ma20 > -2.5 ; long seulement ; stop 2.5 %, objectif 5 %, 180 min max
- 27/12 12:08 : Idée de l'IA « Stratégie du miroir du volume » : rejetée par le labo. fond > -3 et ma50 < 0.05 et place24 < 10 et volume1h < 0.8 ; long seulement ; stop 2 %, objectif 4 %, 240 min max
- 27/12 12:08 : Idée de l'IA « Stratégie du volume et des rejets » : rejetée par le labo. h1 > 0.5 et meche > 50 et place24 > 25 et volume > 1.5 ; long seulement ; stop 3 %, objectif 6 %, 240 min max
- 27/12 12:08 : Idée de l'IA « Stratégie de la force relative et du mou » : rejetée par le labo. btc15 > -0.25 et compression < 0.8 et force > 0.45 ; long seulement ; stop 2 %, objectif 5 %, 360 min max
- 27/12 12:05 : S22 entre en direct (à l'essai) : btc1h > -0.401 et ma200 < -2.08 et volume > 0.588 et volume1h < 1.66 ; long seulement ; stop 3 %, objectif 2.57 %, 355 min max
- 27/12 12:05 : S13 retirée avant tout trade : ne passe plus le nouveau barème
- 27/12 11:51 : Idée de l'IA « Compression et force relative forte » : rejetée par le labo. btc15 > -0.1 et compression < 0.65 et force > 0.15 et foule > 25 ; long seulement ; stop 2.5 %, objectif 5.5 %, 300 min max
- 27/12 11:51 : Idée de l'IA « Volume et mèches de rejet » : rejetée par le labo. ma50 < -0.6 et meche > 60 et place24 > 20 et volume > 1.5 ; long seulement ; stop 2 %, objectif 6 %, 360 min max
- 27/12 11:51 : Idée de l'IA « Comportement de la foule et forte force » : rejetée par le labo. btc1h > 0.5 et foule > 20 et ma50 < -0.8 et place24 > 15 ; long seulement ; stop 2 %, objectif 5 %, 300 min max
- 27/12 11:41 : Idée de l'IA « Stratégie de support et résistance » : retenue par le labo (+0.22 % par trade). acheteurs < 40 et ma200 < -1.4 et place24 > 18 ; long seulement ; stop 2.5 %, objectif 5 %, 320 min max
- 27/12 11:41 : Idée de l'IA « Stratégie de force relative et de rejet » : rejetée par le labo. btc1h > -0.5 et force < -0.1 et meche > -70 et volume1h > 0.2 ; long seulement ; stop 3 %, objectif 8 %, 360 min max
- 27/12 11:41 : Idée de l'IA « Stratégie de consolidation et de rejet » : rejetée par le labo. btc1h < 0.45 et foule < 18 et ma50 < -0.65 et meche > -60 ; long seulement ; stop 2 %, objectif 6 %, 240 min max
- 27/12 11:31 : Idée de l'IA « Force relative faible et fond prof » : retenue par le labo (+0.49 % par trade). fond < -2.5 et force < -0.2 et ma50 < -0.1 et place24 < 25 ; long seulement ; stop 2.5 %, objectif 8 %, 360 min max
- 27/12 11:31 : Idée de l'IA « Bande de Bollinger étirée et rejet » : rejetée par le labo. btc1h < -0.2 et compression > 1.3 et meche > 85 et place24 < 20 ; long seulement ; stop 1.5 %, objectif 5 %, 15 min max
- 27/12 11:31 : Idée de l'IA « Cross de pression acheteuse et fond prof » : rejetée par le labo. fond < -2.3 et foule < 15 et volume > 0.25 et volume1h < 0.15 ; long seulement ; stop 2.5 %, objectif 7 %, 240 min max
- 27/12 11:25 : S21 entre en direct (à l'essai) : acheteurs < 43.9 et ma200 < -1.62 et place24 < 31.7 ; long seulement ; stop 1.28 %, objectif 3.54 %, 435 min max
- 27/12 11:25 : S20 entre en direct (à l'essai) : acheteurs < 42 et force < 0.0835 et ma200 < -1.51 et meche > -72.7 ; long seulement ; stop 1.28 %, objectif 3.64 %, 435 min max
- 27/12 11:25 : S19 entre en direct (à l'essai) : compression < 1.13 et fond < -1.75 et place24 < 20.7 ; long seulement ; stop 1.28 %, objectif 3.35 %, 435 min max
- 27/12 11:25 : S18 entre en direct (à l'essai) : acheteurs < 43.9 et fond < 1.6 et ma200 < -1.62 et rsi < 0.996 ; long seulement ; stop 1.28 %, objectif 3.22 %, 435 min max
- 27/12 11:21 : Idée de l'IA « Stratégie de la foule contrariée » : rejetée par le labo. btc15 > 0.0729 et btc1h > 0.415 et foule < 15 et ma200 < -0.25 ; long seulement ; stop 3.5 %, objectif 4.5 %, 300 min max
- 27/12 11:21 : Idée de l'IA « Stratégie de la compression et du rejet » : rejetée par le labo. compression < 0.757 et force > 0.3 et meche > 70 ; long seulement ; stop 3 %, objectif 6.41 %, 240 min max
- 27/12 11:21 : Idée de l'IA « Stratégie du volume réduit et contre-tâl » : rejetée par le labo. btc1h > 0.415 et foule < 17.4 et ma50 < 0.25 et volume < 0.21 ; long seulement ; stop 3 %, objectif 8 %, 15 min max
- 27/12 11:20 : S17 entre en direct (à l'essai) : btc15 > -0.108 et compression < 0.68 et h24 > -0.685 et rsi < 0.993 ; long et short en miroir ; stop 1 %, objectif 2 %, 240 min max
- 27/12 11:20 : S16 retirée avant tout trade : ne passe plus le nouveau barème
- 27/12 11:20 : S14 retirée avant tout trade : ne passe plus le nouveau barème
- 27/12 11:20 : S12 retirée avant tout trade : ne passe plus le nouveau barème
- 27/12 11:20 : S10 retirée avant tout trade : ne passe plus le nouveau barème
- 27/12 11:20 : S9 retirée avant tout trade : ne passe plus le nouveau barème
- 27/12 11:03 : Idée de l'IA « Strategy Gamma » : rejetée par le labo. compression < 0.6 et rsi > 0.985 ; long seulement ; stop 3 %, objectif 5.5 %, 120 min max
- 27/12 11:03 : Idée de l'IA « Strategy Beta » : rejetée par le labo. acheteurs > 60 et meche > 60 et volume1h < 0.7 ; long seulement ; stop 2.5 %, objectif 8 %, 360 min max
- 27/12 11:03 : Idée de l'IA « Strategy Alpha » : retenue par le labo (+0.11 % par trade). ma200 < -1.21 et place24 < 21.7 ; long seulement ; stop 3.5 %, objectif 6 %, 240 min max
- 27/12 10:53 : Idée de l'IA « Stratégie Compression et Mèches de Rejet » : rejetée par le labo. btc1h > 0.1 et compression < 0.5 et meche > 80 ; long seulement ; stop 3 %, objectif 8 %, 180 min max
- 27/12 10:53 : Idée de l'IA « Stratégie Épuisement du Volume et Moulin » : rejetée par le labo. btc1h > 0.2 et force > 0.5 et volume1h < 0.8 ; long seulement ; stop 2 %, objectif 6 %, 360 min max
- 27/12 10:53 : Idée de l'IA « Stratégie Mélange de Pression et de Vol » : rejetée par le labo. acheteurs > 95 et btc1h > 0.3 et volume > 0.25 ; long seulement ; stop 3.5 %, objectif 4 %, 240 min max
- 27/12 10:44 : Idée de l'IA « Stratégie de force relative et pression » : rejetée par le labo. btc1h < 0.2 et force > 0.15 et place24 > 0.5 et volume1h > 0.3 ; long seulement ; stop 1.5 %, objectif 4 %, 240 min max
- 27/12 10:44 : Idée de l'IA « Stratégie de mèche de rejet et pression » : rejetée par le labo. btc15 > 0.3 et meche > 40 et place24 > 0.7 et volume1h > 0.4 ; long seulement ; stop 1.2 %, objectif 5 %, 300 min max
- 27/12 10:44 : Idée de l'IA « Stratégie de pression de volume » : rejetée par le labo. btc15 > 0.3 et place24 > 0.5 et volume > 0.3 et volume1h < 0.3 ; long seulement ; stop 1.2 %, objectif 3 %, 240 min max
- 27/12 10:33 : Idée de l'IA « Stratégie de la foule et de la variance » : rejetée par le labo. compression < 0.5 et foule > 25 et h1 > 0 ; long seulement ; stop 3.5 %, objectif 6 %, 240 min max
- 27/12 10:33 : Idée de l'IA « Stratégie de la force relative et du fo » : rejetée par le labo. force > 1.5 et h1 > 0 ; long seulement ; stop 2.5 %, objectif 4 %, 180 min max
- 27/12 10:33 : Idée de l'IA « Stratégie des mèches de rejet et du fond » : rejetée par le labo. fond < -3 et meche > 40 ; long seulement ; stop 3.5 %, objectif 2 %, 300 min max
- 27/12 10:23 : Idée de l'IA « Stratégie de consolidation avant l'explo » : rejetée par le labo. compression < 0.7 et h1 < 0.2 ; long seulement ; stop 1.5 %, objectif 6 %, 300 min max
- 27/12 10:23 : Idée de l'IA « Stratégie de croisement avec la foule » : rejetée par le labo. btc1h < -0.5 et foule < 50 et volume1h < 0.15 ; long seulement ; stop 2.5 %, objectif 4 %, 360 min max
- 27/12 10:23 : Idée de l'IA « Stratégie de pression de volume » : rejetée par le labo. btc1h > 0.2 et meche < -50 et volume1h < 0.25 ; long seulement ; stop 2 %, objectif 3 %, 120 min max
- 27/12 10:12 : Idée de l'IA « Compression avant explosion et variation » : rejetée par le labo. btc15 > 0.62 et compression < 0.6 et fond < -2.65 et h24 > -2.25 ; long seulement ; stop 3.2 %, objectif 8 %, 420 min max
- 27/12 10:12 : Idée de l'IA « Mèches de rejet et variation 15 min » : rejetée par le labo. bollinger < -1.4 et m15 > -0.21 et meche > 85 et volume1h > 0.3 ; long seulement ; stop 2.8 %, objectif 4 %, 240 min max
- 27/12 10:12 : Idée de l'IA « Comportement de la foule et variation de » : rejetée par le labo. acheteurs > 47 et btc1h > 0.565 et compression < 0.58 et ma200 < 0.25 ; long seulement ; stop 2.94 %, objectif 6 %, 360 min max
- 27/12 10:03 : Idée de l'IA « Stratégie basée sur la force relative et » : rejetée par le labo. btc1h > 0.3 et force > 0.25 et macd < 0 et volume1h > 0.25 ; long seulement ; stop 2.94 %, objectif 5.2 %, 360 min max
- 27/12 10:03 : Idée de l'IA « Stratégie basée sur la foule et l'épuis » : rejetée par le labo. btc1h > 0.5 et foule < 15 et ma200 < 0.25 et meche < -10 ; long seulement ; stop 2.94 %, objectif 8 %, 400 min max
- 27/12 10:03 : Idée de l'IA « Stratégie de compression avant explosion » : rejetée par le labo. btc1h > 0.3 et compression < 0.5 et fond < -2.3 et serie > -3 ; long seulement ; stop 3.5 %, objectif 6.4 %, 300 min max
- 27/12 09:52 : Idée de l'IA « Strategy Gamma » : rejetée par le labo. foule > 40 et meche > 50 et serie > 5 et volume1h > 0.7 ; long seulement ; stop 2 %, objectif 8 %, 240 min max
- 27/12 09:52 : Idée de l'IA « Strategy Beta » : rejetée par le labo. btc1h > 0.5 et force > -0.5 et foule > 20 et ma200 > 0.5 ; long seulement ; stop 2.5 %, objectif 4 %, 360 min max
- 27/12 09:52 : Idée de l'IA « Strategy Alpha » : rejetée par le labo. acheteurs > 70 et compression < 0.4 et fond < -2.5 et volume > 0.8 ; long seulement ; stop 3.5 %, objectif 6 %, 480 min max
- 27/12 09:42 : Idée de l'IA « Stratégie du marronnier » : rejetée par le labo. btc15 < -0.45 et fond < -1.5 et ma200 < -0.5 et place24 > 200 ; long seulement ; stop 1.2 %, objectif 6 %, 240 min max
- 27/12 09:42 : Idée de l'IA « Stratégie de pression volumétrique » : rejetée par le labo. acheteurs > 75 et ma50 > 0.15 et rsi < 0.75 et volume > 1.5 ; long seulement ; stop 1 %, objectif 8 %, 420 min max
- 27/12 09:42 : Idée de l'IA « Stratégie du marché adverse » : rejetée par le labo. bollinger < 0.592 et h1 > 0.33 et meche < -40 et rsi > 1.25 ; long seulement ; stop 0.8 %, objectif 6 %, 360 min max
- 27/12 09:30 : Idée de l'IA « Stratégie de Force Relative et de Meche » : rejetée par le labo. force > 10 et meche > 70 ; long seulement ; stop 3 %, objectif 5 %, 420 min max
- 27/12 09:30 : Idée de l'IA « Stratégie de Compression et de Bollinger » : rejetée par le labo. bollinger < -1.5 et compression < 0.6 ; long seulement ; stop 2 %, objectif 7 %, 240 min max
- 27/12 09:30 : Idée de l'IA « Stratégie de Comportement de la Foule et » : retenue par le labo (+0.09 % par trade). foule > 20 et h1 < -0.5 et ma200 < -1 ; long seulement ; stop 2.5 %, objectif 6 %, 325 min max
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

## Enquêtes sur les dernières pertes

- SOL (suivi de tendance, -7.05 $) : volume pendant le trade : x0.9 la normale (x0.9 à l'entrée) ; part des achats pendant le trade : 56% ; Bitcoin a fait +1.73% pendant le trade : le marché entier est allé contre toi ; support à 0.17% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score -1/5 dans ton sens : tu es entré contre le graphique ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- NIGHT (suivi de tendance, -5.44 $) : volume pendant le trade : x1.5 la normale (x1.5 à l'entrée) ; part des achats pendant le trade : 43% ; Bitcoin a fait +1.54% pendant le trade ; résistance à 0.33% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score +5/5 dans ton sens ; entrée au bord de la bande de Bollinger : mouvement déjà étiré ; actualité sur ce coin : aucune trouvée
- MORPHO (suivi de tendance, -3.43 $) : volume pendant le trade : x1.1 la normale (x3.3 à l'entrée) ; part des achats pendant le trade : 43% ; Bitcoin a fait +1.69% pendant le trade : le marché entier est allé contre toi ; support à 0.19% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +5/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- QNT (suivi de tendance, -1.54 $) : volume pendant le trade : x0.8 la normale (x0.8 à l'entrée) ; part des achats pendant le trade : 36% ; Bitcoin a fait +1.62% pendant le trade : le marché entier est allé contre toi ; support à 0.05% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +5/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- GRAM (suivi de tendance, -1.95 $) : volume pendant le trade : x0.6 la normale (x0.3 à l'entrée) ; part des achats pendant le trade : 52% ; Bitcoin a fait +1.53% pendant le trade : le marché entier est allé contre toi ; support à 0.14% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; stop de 0.6% plus petit que l'agitation normale sur 1h (0.8%) ; graphique à l'entrée : score +1/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- DOT (S11, -8.74 $) : volume pendant le trade : x0.7 la normale (x0.4 à l'entrée) ; part des achats pendant le trade : 40% ; Bitcoin a fait +0.14% pendant le trade ; résistance à 0.18% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 6% ; graphique à l'entrée : score +4/5 dans ton sens ; entrée au bord de la bande de Bollinger : mouvement déjà étiré ; actualité sur ce coin : aucune trouvée
- HBAR (suivi de tendance, -6.58 $) : volume pendant le trade : x0.8 la normale (x0.6 à l'entrée) ; part des achats pendant le trade : 52% ; Bitcoin a fait +1.03% pendant le trade : le marché entier est allé contre toi ; support à 0.15% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +3/5 dans ton sens ; entrée au bord de la bande de Bollinger : mouvement déjà étiré ; actualité sur ce coin : aucune trouvée
- SHIB (suivi de tendance, -6.90 $) : volume pendant le trade : x0.5 la normale (x1.1 à l'entrée) ; part des achats pendant le trade : 53% ; Bitcoin a fait +1.45% pendant le trade : le marché entier est allé contre toi ; support à 0.32% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +3/5 dans ton sens ; entrée au bord de la bande de Bollinger : mouvement déjà étiré ; actualité sur ce coin : aucune trouvée
- ONDO (suivi de tendance, -14.78 $) : volume pendant le trade : x0.6 la normale (x0.9 à l'entrée) ; part des achats pendant le trade : 47% ; Bitcoin a fait +1.03% pendant le trade : le marché entier est allé contre toi ; support à 0.20% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score +3/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- WLD (suivi de tendance, -16.12 $) : volume pendant le trade : x0.5 la normale (x0.7 à l'entrée) ; part des achats pendant le trade : 54% ; Bitcoin a fait +0.94% pendant le trade : le marché entier est allé contre toi ; support à 0.67% du prix d'entrée, avant ton objectif de 1.5% ; graphique à l'entrée : score +3/5 dans ton sens ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- NEAR (suivi de tendance, -3.67 $) : volume pendant le trade : x0.6 la normale (x0.5 à l'entrée) ; part des achats pendant le trade : 48% ; Bitcoin a fait +0.94% pendant le trade : le marché entier est allé contre toi ; support à 0.22% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; stop de 0.6% plus petit que l'agitation normale sur 1h (0.6%) ; graphique à l'entrée : score +1/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- NEXO (cassure, -7.36 $) : volume pendant le trade : x2.0 la normale (x10.5 à l'entrée) ; part des achats pendant le trade : 78% ; Bitcoin a fait +0.52% pendant le trade : le marché entier est allé contre toi ; support à 0.20% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +3/5 dans ton sens ; entrée au bord de la bande de Bollinger : mouvement déjà étiré ; actualité sur ce coin : aucune trouvée
- DOT (suivi de tendance, -7.03 $) : volume pendant le trade : x0.6 la normale (x0.6 à l'entrée) ; part des achats pendant le trade : 66% ; Bitcoin a fait +0.80% pendant le trade : le marché entier est allé contre toi ; support à 0.18% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score -1/5 dans ton sens : tu es entré contre le graphique ; actualité sur ce coin : aucune trouvée
- ETH (suivi de tendance, -6.68 $) : volume pendant le trade : x1.2 la normale (x0.7 à l'entrée) ; part des achats pendant le trade : 54% ; Bitcoin a fait +1.09% pendant le trade : le marché entier est allé contre toi ; support à 0.09% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score -1/5 dans ton sens : tu es entré contre le graphique ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- ARB (suivi de tendance, -6.78 $) : volume pendant le trade : x1.1 la normale (x0.5 à l'entrée) ; part des achats pendant le trade : 59% ; Bitcoin a fait +1.03% pendant le trade : le marché entier est allé contre toi ; support à 0.10% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +3/5 dans ton sens ; actualité sur ce coin : aucune trouvée
