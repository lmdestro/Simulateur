# Journal du labo

520984 stratégies testées sur environ 9 jours de vrais prix. Idées de l'IA : 234, dont 12 retenues.

Note à battre : **7.66**. C'est la meilleure note obtenue par pure chance sur un faux marché. Au-dessus, une stratégie est dite solide ; en dessous, elle peut n'être qu'un coup de chance.

Contrôle des mesures, valeur médiane : rsi 49.1, bollinger 46.9, acheteurs 49.0, place24 51.8 (attendu : vers 50).

## Stratégies en direct

- **S25** (labo, « croisement ») : bollinger < 12.8 et h24 < 20.9 et ma200 < -2.64 ; long seulement ; stop 0.79 %, objectif 6.38 %, suiveur 3 %, 320 min max. En direct : 11 trades, -44.39 $. Attendu au labo : +0.09 % du prix par trade.
- **S26** (labo, « croisement ») : h4 < -1.28 et m15 < -0.159 et ma200 < -2.64 ; long seulement ; stop 0.48 %, objectif 7.92 %, suiveur 3 %, 320 min max. En direct : 7 trades, -27.75 $. Attendu au labo : +0.02 % du prix par trade.
- **S27** (labo, « croisement ») : ma200 < -2.64 et rsi < 34 ; long seulement ; stop 0.48 %, objectif 6.38 %, suiveur 3 %, 320 min max. En direct : 1 trades, -3.10 $. Attendu au labo : +0.01 % du prix par trade.
- **S30** (labo, « croisement ») : acheteurs < 41.6 et btc15 < 0.24 et ma200 < -2.38 et rsi < 85.7 ; long seulement ; stop 0.86 %, objectif 8 %, suiveur 2 %, 320 min max. En direct : 1 trades, -4.85 $. Attendu au labo : +0.26 % du prix par trade.
- **S31** (labo, « croisement ») : acheteurs < 44.8 et btc1h < -0.318 et ma200 < -2.17 ; long seulement ; stop 0.62 %, objectif 6.65 %, suiveur 1.64 %, 415 min max. En direct : 1 trades, -3.81 $. Attendu au labo : +0.27 % du prix par trade.
- **S32** (labo, « croisement ») : acheteurs < 44.8 et ma200 < -1.96 et serie < -1.32 ; long seulement ; stop 0.61 %, objectif 6.65 %, suiveur 1.69 %, 315 min max. En direct : 1 trades, -3.73 $. Attendu au labo : +0.10 % du prix par trade.
- **S33** (labo, « croisement ») : acheteurs < 44.9 et bollinger < 9.51 et h4 < -1.41 ; long seulement ; stop 0.61 %, objectif 2.67 %, suiveur 2.3 %, 430 min max. En direct : 0 trades, +0.00 $. Attendu au labo : +0.04 % du prix par trade.
- **S34** (labo, « croisement ») : bollinger < 11.3 et btc1h < -0.32 et ma200 < -2.42 et meche > 0.0175 ; long seulement ; stop 0.59 %, objectif 3.33 %, suiveur 3.53 %, 260 min max. En direct : 0 trades, +0.00 $. Attendu au labo : +0.24 % du prix par trade.

## Meilleures au labo

| Règles | Note | Gain moyen | Réussite | Contrôle récent |
|---|---|---|---|---|
| acheteurs < 44.8 et btc1h < -0.333 et ma20 < -0.505 et ma200 < -2.3 ; long seulement ; stop 0.61 %, objectif 6.46 %, suiveur 1.69 %, 480 min max | 2.80 | +0.43 % | 37 % | +0.29 % |
| acheteurs < 44.9 et m15 < -0.0924 et ma200 < -2.33 et volume1h < 1.68 ; long seulement ; stop 0.57 %, objectif 6.65 %, suiveur 1.84 %, 320 min max | 2.08 | +0.18 % | 31 % | +0.28 % |
| acheteurs < 44.9 et btc1h < -0.39 et h4 < 0.112 et ma200 < -2.23 ; long seulement ; stop 0.61 %, objectif 6.65 %, suiveur 1.69 %, 480 min max | 1.75 | +0.25 % | 32 % | +0.30 % |
| acheteurs < 44.8 et foule < 87 et ma200 < -2.63 ; long seulement ; stop 0.61 %, objectif 6.65 %, suiveur 1.8 %, 325 min max | 1.70 | +0.19 % | 32 % | +0.20 % |

## Ce que l'IA retient

Les pertes et les abandons des stratégies antérieures suggèrent que les volumes élevés pendant le trade, les graphiques contre le sens initial et les petites marge de sécurité peuvent être des facteurs négatifs. Il est donc crucial de limiter ces risques dans les nouvelles stratégies.

## Journal

- 28/12 01:58 : Idée de l'IA « Bande de Bollinger + RSI Haussier + BTC1 » : rejetée par le labo. bollinger < 10 et btc1h < -0.2 et ma200 > -2 et rsi > 70 ; long seulement ; stop 0.7 %, objectif 5 %, suiveur 1.3 %, 360 min max
- 28/12 01:58 : Idée de l'IA « Force Relative + Ma200 + Volume1h + Achè » : retenue par le labo (+0.02 % par trade). acheteurs < 45 et force < -0.5 et ma200 < -2 et volume1h < 1.23 ; long seulement ; stop 0.5 %, objectif 7.58 %, suiveur 1.55 %, 240 min max
- 28/12 01:58 : Idée de l'IA « Mèche de Rejet + RSI Bas + BTC15 + Ma200 » : retenue par le labo (+0.01 % par trade). ma200 < -2 et meche < -10 et rsi < 30 ; long seulement ; stop 0.75 %, objectif 6 %, suiveur 1.3 %, 300 min max
- 28/12 01:48 : Idée de l'IA « Stratégie de long terme basée sur la » : rejetée par le labo. btc15 < -0.125 et rsi < 34 et volume < 2.2 ; long seulement ; stop 0.5 %, objectif 7.5 %, suiveur 1.3 %, 320 min max
- 28/12 01:48 : Idée de l'IA « Stratégie basée sur la compression et la » : rejetée par le labo. bollinger > 4.2 et ma200 < -2.64 et meche > 0.015 ; long seulement ; stop 0.55 %, objectif 6.3 %, suiveur 1.3 %, 280 min max
- 28/12 01:48 : Idée de l'IA « Stratégie de long terme basée sur la fou » : rejetée par le labo. force < -0.7 et foule < 44.9 et ma200 < -3.31 et volume1h > 2.5 ; long seulement ; stop 0.55 %, objectif 6.8 %, suiveur 1.3 %, 350 min max
- 28/12 01:37 : Idée de l'IA « Combinaison Acheteurs et Compression » : rejetée par le labo. acheteurs < 44.5 et compression < 0.5 ; long seulement ; stop 0.6 %, objectif 6.5 %, suiveur 1.3 %, 240 min max
- 28/12 01:37 : Idée de l'IA « Combinaison Bollinger et Volume » : rejetée par le labo. bollinger < 13 et volume > 0.8 ; long seulement ; stop 0.55 %, objectif 6 %, suiveur 1.3 %, 300 min max
- 28/12 01:37 : Idée de l'IA « Combinaison Force Relative et Mèches de拒 » : rejetée par le labo. force < -0.25 et meche > 0.02 ; long seulement ; stop 0.7 %, objectif 4 %, suiveur 1.3 %, 180 min max
- 28/12 01:27 : Idée de l'IA « Acheteurs et RSI » : rejetée par le labo. acheteurs > 50 et ma200 < -2.5 et rsi < 30 ; long seulement ; stop 0.4 %, objectif 7 %, suiveur 1.3 %, 360 min max
- 28/12 01:27 : Idée de l'IA « Mèches de Rejet et Compression » : rejetée par le labo. bollinger < 15 et compression < 5 et ma200 < -3.5 et meche > 100 ; long seulement ; stop 0.6 %, objectif 8 %, suiveur 1.3 %, 300 min max
- 28/12 01:27 : Idée de l'IA « Foule et Force » : rejetée par le labo. btc1h > 0.3 et foule > 50 et place24 > 10 et volume1h > 1.2 ; long seulement ; stop 0.5 %, objectif 6.5 %, suiveur 1.3 %, 240 min max
- 28/12 01:17 : Idée de l'IA « Mèches de Rejet et Force Relative » : rejetée par le labo. btc1h > 0.3 et force < -1 et meche > 0.015 ; long seulement ; stop 0.7 %, objectif 6.2 %, suiveur 1.3 %, 180 min max
- 28/12 01:17 : Idée de l'IA « Mèches de Rejet et Acheteurs Faibles » : rejetée par le labo. acheteurs < 40 et btc1h < -0.2 et meche > 0.02 ; long seulement ; stop 0.5 %, objectif 6 %, suiveur 1.3 %, 240 min max
- 28/12 01:17 : Idée de l'IA « Foule et Compression avant Explosion » : rejetée par le labo. btc1h < -0.3 et compression < 15 et foule > 48 ; long seulement ; stop 0.6 %, objectif 6.5 %, suiveur 1.3 %, 360 min max
- 28/12 01:06 : Idée de l'IA « Stratégie des fluctuations et de la boll » : rejetée par le labo. bollinger > 10 et btc1h < -0.3 et place24 > 25 ; long seulement ; stop 0.65 %, objectif 8 %, suiveur 1.3 %, 240 min max
- 28/12 01:06 : Idée de l'IA « Stratégie de la force relative et de la » : rejetée par le labo. btc1h < -0.3 et force > -1.25 et ma200 < -2.5 ; long seulement ; stop 0.5 %, objectif 6.5 %, suiveur 1.3 %, 360 min max
- 28/12 01:06 : Idée de l'IA « Stratégie des mèches de rejet et de la m » : rejetée par le labo. btc1h < -0.35 et ma200 < -3.01 et meche > 0.015 ; long seulement ; stop 0.75 %, objectif 7.5 %, suiveur 1.3 %, 240 min max
- 28/12 00:56 : Idée de l'IA « Acheteurs et Ma200 » : retenue par le labo (+0.09 % par trade). acheteurs < 65.5 et btc1h < -0.32 et ma200 < -2.64 ; long seulement ; stop 0.66 %, objectif 6.38 %, suiveur 1.3 %, 320 min max
- 28/12 00:56 : Idée de l'IA « Volume et Meche » : rejetée par le labo. btc15 < -0.159 et meche > 0.0175 et volume1h > 3 ; long seulement ; stop 0.59 %, objectif 3.33 %, suiveur 1.3 %, 260 min max
- 28/12 00:56 : Idée de l'IA « Bollinger et RSI » : rejetée par le labo. bollinger < 12.8 et btc1h < -0.335 et rsi < 34 ; long seulement ; stop 0.61 %, objectif 6.65 %, suiveur 1.3 %, 320 min max
- 28/12 00:50 : S34 entre en direct (à l'essai) : bollinger < 11.3 et btc1h < -0.32 et ma200 < -2.42 et meche > 0.0175 ; long seulement ; stop 0.59 %, objectif 3.33 %, suiveur 3.53 %, 260 min max
- 28/12 00:45 : Idée de l'IA « Stratégie de foule et RSI » : rejetée par le labo. foule > 0.6 et rsi < 35 ; long seulement ; stop 0.4 %, objectif 5.5 %, suiveur 1.3 %, 300 min max
- 28/12 00:45 : Idée de l'IA « Stratégie de force relative et mèche » : rejetée par le labo. btc1h > 0.2 et force > 0.5 et meche > 80 ; long seulement ; stop 0.7 %, objectif 7 %, suiveur 1.3 %, 180 min max
- 28/12 00:45 : Idée de l'IA « Stratégie de compression avec rejet et é » : rejetée par le labo. btc1h < -0.5 et compression < 2.5 et ma200 < -2.5 et meche > 60 ; long seulement ; stop 0.5 %, objectif 6 %, suiveur 1.3 %, 240 min max
- 28/12 00:36 : Idée de l'IA « Stratégie de consolidation et explosion » : rejetée par le labo. bollinger > 12.8 et btc1h < -0.15 et foule < 45 et place24 > 33.3 ; long seulement ; stop 0.61 %, objectif 6.8 %, suiveur 1.3 %, 320 min max
- 28/12 00:36 : Idée de l'IA « Stratégie de tendance forte et pression » : rejetée par le labo. acheteurs > 45 et btc1h > 0.335 et force > 0.2 et ma200 < -2.97 ; long seulement ; stop 0.62 %, objectif 7.5 %, suiveur 1.3 %, 350 min max
- 28/12 00:36 : Idée de l'IA « Stratégie du marché général et volume fa » : rejetée par le labo. acheteurs > 44.9 et btc1h < 0.21 et volume1h < 2.5 et volume1h > 1.5 ; long seulement ; stop 0.61 %, objectif 6.65 %, suiveur 1.3 %, 280 min max
- 28/12 00:35 : S25 perd -27.94 $ : ajustement 1/3 -> bollinger < 12.8 et h24 < 20.9 et ma200 < -2.64 ; long seulement ; stop 0.79 %, objectif 6.38 %, suiveur 3 %, 320 min max
- 28/12 00:34 : S29 abandonnée après 8 trades (-27.95 $), place à une autre
- 28/12 00:30 : S33 entre en direct (à l'essai) : acheteurs < 44.9 et bollinger < 9.51 et h4 < -1.41 ; long seulement ; stop 0.61 %, objectif 2.67 %, suiveur 2.3 %, 430 min max
- 28/12 00:26 : S24 abandonnée après 9 trades (-10.22 $), place à une autre
- 28/12 00:25 : Idée de l'IA « RSI et m15 en convergence » : rejetée par le labo. m15 < -0.1 et ma200 < -2 et rsi > 20 ; long seulement ; stop 0.3 %, objectif 5.5 %, suiveur 1.3 %, 240 min max
- 28/12 00:25 : Idée de l'IA « Foule en baisse + volume de rejet » : rejetée par le labo. btc1h > -0.15 et foule < 40 et meche > 50 ; long seulement ; stop 0.3 %, objectif 5.5 %, suiveur 1.3 %, 300 min max
- 28/12 00:25 : Idée de l'IA « Bougie 1h contre tendance avec part achè » : rejetée par le labo. acheteurs < 35 et h1 < -0.15 et volume1h > 1.5 ; long seulement ; stop 0.3 %, objectif 5.5 %, suiveur 1.3 %, 300 min max
- 28/12 00:15 : Idée de l'IA « Stratégie de RSI et de Mèches » : rejetée par le labo. h1 < -0.15 et meche < -50 et rsi < 34 ; long seulement ; stop 0.48 %, objectif 8 %, suiveur 1.3 %, 360 min max
- 28/12 00:15 : Idée de l'IA « Stratégie de Volume et de Foule » : rejetée par le labo. acheteurs > 41.6 et btc1h < -0.335 et foule > 0.4 et volume1h < 1 ; long seulement ; stop 0.84 %, objectif 7.92 %, suiveur 1.3 %, 300 min max
- 28/12 00:15 : Idée de l'IA « Stratégie du Fondamental Foule » : rejetée par le labo. acheteurs < 44.9 et bollinger < 10.6 et btc1h < -0.335 et compression < 0.5 ; long seulement ; stop 0.61 %, objectif 6.65 %, suiveur 1.3 %, 350 min max
- 28/12 00:04 : Idée de l'IA « Stratégie de force relative » : rejetée par le labo. btc1h < -0.3 et force > -0.1 ; long seulement ; stop 0.6 %, objectif 7 %, suiveur 1.3 %, 360 min max
- 28/12 00:04 : Idée de l'IA « Stratégie de rejet de la foule » : rejetée par le labo. acheteurs < 40 et meche > 50 ; long seulement ; stop 0.5 %, objectif 6 %, suiveur 1.3 %, 240 min max
- 28/12 00:04 : Idée de l'IA « Stratégie de compression avant explosion » : rejetée par le labo. compression < 2 et ma200 < -3 ; long seulement ; stop 0.6 %, objectif 6.5 %, suiveur 1.3 %, 300 min max
- 27/12 23:54 : Idée de l'IA « Stratégie de la Corrélation de la Ma » : rejetée par le labo. btc15 < -0.25 et btc1h < -0.3 et force > -0.1 et ma200 < -3 ; long seulement ; stop 0.55 %, objectif 7.2 %, suiveur 1.3 %, 360 min max
- 27/12 23:54 : Idée de l'IA « Stratégie de la Compression et de la Me » : rejetée par le labo. compression < 0.75 et ma200 < -2.2 et meche > 20 et place24 > 25 ; long seulement ; stop 0.65 %, objectif 5.5 %, suiveur 1.3 %, 240 min max
- 27/12 23:54 : Idée de l'IA « Stratégie du Miroir de la Foule et de l' » : retenue par le labo (+0.11 % par trade). btc1h < -0.2 et force < -0.15 et foule < 45 et ma200 < -2.57 ; long seulement ; stop 0.61 %, objectif 6.65 %, suiveur 1.62 %, 300 min max
- 27/12 23:43 : Idée de l'IA « Stratégie des mèches de rejet » : rejetée par le labo. btc1h > 0.2 et ma200 < -3 et meche < -30 ; long seulement ; stop 0.5 %, objectif 4.5 %, suiveur 1.3 %, 300 min max
- 27/12 23:43 : Idée de l'IA « Stratégie de la compression avant l'expé » : rejetée par le labo. btc1h < -0.2 et compression < 20 et meche > 70 ; long seulement ; stop 0.7 %, objectif 5.5 %, suiveur 1.3 %, 240 min max
- 27/12 23:43 : Idée de l'IA « Stratégie des désaccords » : rejetée par le labo. btc1h > 0.3 et foule < 30 et m15 > 0.2 ; long seulement ; stop 0.6 %, objectif 3.5 %, suiveur 1.3 %, 120 min max
- 27/12 23:40 : S32 entre en direct (à l'essai) : acheteurs < 44.8 et ma200 < -1.96 et serie < -1.32 ; long seulement ; stop 0.61 %, objectif 6.65 %, suiveur 1.69 %, 315 min max
- 27/12 23:33 : Idée de l'IA « Stratégie de miroir entre les coins » : rejetée par le labo. btc1h < -0.4 et ma200 < -2.5 et place24 > 35 et serie > 1 ; long seulement ; stop 0.6 %, objectif 6 %, suiveur 1.3 %, 240 min max
- 27/12 23:33 : Idée de l'IA « Stratégie de meche de rejet et épuisemem » : rejetée par le labo. btc15 < -0.3 et foule > 55 et meche > 70 et volume > 1.5 ; long seulement ; stop 0.5 %, objectif 3.5 %, suiveur 1.3 %, 300 min max
- 27/12 23:33 : Idée de l'IA « Stratégie de compression avant explosion » : rejetée par le labo. btc1h < -0.35 et compression < 1.5 et ma50 < -0.6 et place24 > 45 ; long seulement ; stop 0.55 %, objectif 5 %, suiveur 1.3 %, 240 min max
- 27/12 23:33 : S23 abandonnée après 8 trades (-26.03 $), place à une autre
- 27/12 23:23 : Idée de l'IA « Stratégie de force relative et de volume » : rejetée par le labo. btc1h < -0.25 et force > 10 et ma200 < -2 et volume1h > 2 ; long seulement ; stop 0.6 %, objectif 4 %, suiveur 1.3 %, 300 min max
- 27/12 23:23 : Idée de l'IA « Stratégie de compression et de rejet » : rejetée par le labo. compression < 2 et ma200 < -2.5 et meche > 50 et volume1h > 2.5 ; long seulement ; stop 0.5 %, objectif 7 %, suiveur 1.3 %, 360 min max
- 27/12 23:23 : Idée de l'IA « Stratégie de pression de foule » : rejetée par le labo. btc1h < -0.35 et foule > 52 et ma200 < -3 et volume1h > 3 ; long seulement ; stop 0.7 %, objectif 5 %, suiveur 1.3 %, 240 min max
- 27/12 23:13 : Idée de l'IA « Force relative forte et agglomération de » : rejetée par le labo. force > 5 et foule < 30 et ma200 < -2 et macd > 10 ; long seulement ; stop 0.5 %, objectif 8 %, suiveur 1.3 %, 360 min max
- 27/12 23:13 : Idée de l'IA « Volume accru avec rejet bas » : rejetée par le labo. btc1h < -0.2 et ma50 < -1 et meche < -50 et volume > 2 ; long seulement ; stop 1 %, objectif 7 %, suiveur 1.3 %, 120 min max
- 27/12 23:13 : Idée de l'IA « Marge de sécurité avec forte compression » : rejetée par le labo. btc1h < -0.1 et compression < 0.3 et ma200 < -3 et place24 > 60 ; long seulement ; stop 1.5 %, objectif 5 %, suiveur 1.3 %, 240 min max
- 27/12 23:02 : Idée de l'IA « Strategy C Comportement de la foule et » : rejetée par le labo. btc15 < -0.2 et btc1h < -0.35 et foule > 45 et place24 < 25 ; long seulement ; stop 0.55 %, objectif 5.5 %, suiveur 1.3 %, 300 min max
- 27/12 23:02 : Idée de l'IA « Strategy B Fusion de la MA et de la R » : retenue par le labo (+0.28 % par trade). acheteurs < 53.7 et btc1h < -0.31 et ma200 < -2.6 et rsi < 34 ; long seulement ; stop 0.64 %, objectif 6 %, suiveur 1.3 %, 250 min max
- 27/12 23:02 : Idée de l'IA « Strategy A Intégration de la foule etR » : rejetée par le labo. acheteurs < 45 et btc15 < -0.333 et compression < 5 et meche > 50 ; long seulement ; stop 0.65 %, objectif 4.5 %, suiveur 1.3 %, 200 min max
- 27/12 22:53 : Idée de l'IA « Stratégie de Mèches de Rejet et de RSI » : rejetée par le labo. btc1h < -0.15 et ma200 < -2 et meche > 70 et rsi < 50 ; long seulement ; stop 0.45 %, objectif 7 %, suiveur 1.3 %, 300 min max
- 27/12 22:53 : Idée de l'IA « Stratégie de Comportement de la Foule et » : rejetée par le labo. acheteurs > 50 et btc15 > 0.1 et btc1h < -0.2 et foule < 35 ; long seulement ; stop 0.6 %, objectif 6.5 %, suiveur 1.3 %, 180 min max
- 27/12 22:53 : Idée de l'IA « Stratégie de Mélange de Volume et de RSI » : rejetée par le labo. btc1h < -0.25 et ma200 < -2.5 et rsi > 65 et volume1h < 2 ; long seulement ; stop 0.5 %, objectif 7 %, suiveur 1.3 %, 240 min max
- 27/12 22:34 : Idée de l'IA « Compresseur avant éclatement » : rejetée par le labo. compression < 3 et ma50 < 0.5 et volume1h > 2.5 ; long seulement ; stop 0.6 %, objectif 6.8 %, suiveur 1.3 %, 240 min max
- 27/12 22:34 : Idée de l'IA « Concentration de volume et pression de l » : rejetée par le labo. btc1h < -0.25 et force > 0.4 et volume1h > 3.5 ; long seulement ; stop 0.55 %, objectif 5.95 %, suiveur 1.3 %, 240 min max
- 27/12 22:34 : Idée de l'IA « Foule contre la tendance avec rejet » : rejetée par le labo. acheteurs < 44.8 et btc1h < -0.335 et meche > 100 ; long seulement ; stop 0.61 %, objectif 6.65 %, suiveur 1.3 %, 300 min max
- 27/12 22:25 : Idée de l'IA « Stratégie 3 Mèche + RSI + Volume1h » : rejetée par le labo. btc1h < -0.2 et meche > -60 et rsi < 30 et volume1h > 3 ; long seulement ; stop 0.5 %, objectif 6 %, suiveur 1.3 %, 280 min max
- 27/12 22:25 : Idée de l'IA « Stratégie 2 Volume + Bollinger + PartA » : rejetée par le labo. acheteurs > 50 et bollinger > 15 et btc1h < -0.3 et volume > 2 ; long seulement ; stop 0.65 %, objectif 6.5 %, suiveur 1.3 %, 240 min max
- 27/12 22:25 : Idée de l'IA « Stratégie 1 Compression + Rejet + Mèch » : rejetée par le labo. btc1h < -0.25 et compression < 0.15 et ma200 < -2.5 et meche > -50 ; long seulement ; stop 0.6 %, objectif 6 %, suiveur 1.3 %, 180 min max
- 27/12 22:15 : Idée de l'IA « Stratégie Bataille » : rejetée par le labo. acheteurs < 40 et btc1h < -0.15 et ma200 < -3.5 et rsi < 32 ; long seulement ; stop 0.7 %, objectif 6 %, suiveur 1.3 %, 240 min max
- 27/12 22:15 : Idée de l'IA « Stratégie Rumble » : rejetée par le labo. acheteurs < 40 et ma200 < -3.5 et meche > -80 et volume < 1.2 ; long seulement ; stop 0.62 %, objectif 6.3 %, suiveur 1.3 %, 280 min max
- 27/12 22:15 : Idée de l'IA « Stratégie Morpho » : rejetée par le labo. acheteurs < 35 et btc1h < -0.14 et rsi < 32 et volume > 2.5 ; long seulement ; stop 0.75 %, objectif 6.5 %, suiveur 1.3 %, 300 min max
- 27/12 22:04 : Idée de l'IA « Stratégie Désordre Cryptographique » : rejetée par le labo. btc1h < 0.1 et compression > 0.3 et foule > 60 et ma200 < -2.5 ; long seulement ; stop 0.5 %, objectif 8 %, suiveur 1.3 %, 180 min max
- 27/12 22:04 : Idée de l'IA « Stratégie Foule de l'Embarcation » : rejetée par le labo. acheteurs > 45 et btc15 > 0.25 et btc1h > 0.5 et foule < 50 ; long seulement ; stop 0.7 %, objectif 5 %, suiveur 1.3 %, 300 min max
- 27/12 22:04 : Idée de l'IA « Stratégie Volcanique » : rejetée par le labo. btc1h < -0.5 et compression < 0.2 et meche > 40 ; long seulement ; stop 0.6 %, objectif 7 %, suiveur 1.3 %, 120 min max
- 27/12 21:54 : Idée de l'IA « Strategy Gamma » : rejetée par le labo. btc1h < -0.32 et ma200 < -2.75 et meche > 50 et volume1h > 2.5 ; long seulement ; stop 0.6 %, objectif 6.25 %, suiveur 1.3 %, 300 min max
- 27/12 21:54 : Idée de l'IA « Strategy Beta » : rejetée par le labo. btc1h < -0.3 et compression < 20 et ma200 < -3 et place24 > 70 ; long seulement ; stop 0.5 %, objectif 7 %, suiveur 1.3 %, 360 min max
- 27/12 21:54 : Idée de l'IA « Strategy Alpha » : rejetée par le labo. acheteurs < 41.5 et btc1h < -0.35 et ma200 < -2.5 et volume1h > 2.5 ; long seulement ; stop 0.65 %, objectif 6.5 %, suiveur 1.3 %, 300 min max
- 27/12 21:43 : Idée de l'IA « Stratégie de foule et place24 » : rejetée par le labo. btc15 > -0.1 et foule < 40 et place24 > 40 ; long seulement ; stop 0.6 %, objectif 6 %, suiveur 1.3 %, 220 min max
- 27/12 21:43 : Idée de l'IA « Stratégie de volume et mèche de rejet » : rejetée par le labo. btc1h < -0.3 et meche > 50 et volume1h > 1.5 ; long seulement ; stop 0.7 %, objectif 7 %, suiveur 1.3 %, 300 min max
- 27/12 21:43 : Idée de l'IA « Stratégie de compression avant explosion » : rejetée par le labo. btc15 > -0.3 et compression < 2 et ma200 < -3 ; long seulement ; stop 0.5 %, objectif 6.5 %, suiveur 1.3 %, 240 min max
- 27/12 21:33 : Idée de l'IA « Stratégie des mèches de » : rejetée par le labo. btc1h < -0.3 et foule > 70 et meche > 30 et place24 < 25 ; long seulement ; stop 0.66 %, objectif 7.38 %, suiveur 1.3 %, 360 min max
- 27/12 21:33 : Idée de l'IA « Stratégie des réactions au » : retenue par le labo (+0.09 % par trade). btc1h < -0.335 et ma20 < -0.2 et ma200 < -2.64 ; long seulement ; stop 0.61 %, objectif 6.65 %, suiveur 1.3 %, 390 min max
- 27/12 21:33 : Idée de l'IA « Stratégie des zones de compréhension du » : rejetée par le labo. btc15 < 0.151 et foule > 65 et meche > 20 et place24 < 10 ; long seulement ; stop 0.48 %, objectif 6.38 %, suiveur 1.3 %, 320 min max
- 27/12 21:22 : Idée de l'IA « Volume réduit et MA200 baissier » : rejetée par le labo. ma200 < -2 et volume1h < 0.8 ; long seulement ; stop 0.7 %, objectif 6 %, suiveur 1.3 %, 240 min max
- 27/12 21:22 : Idée de l'IA « Foule déconnectée et ma200 baissier » : rejetée par le labo. foule < 20 et ma200 < -2.5 ; long seulement ; stop 0.6 %, objectif 5 %, suiveur 1.3 %, 240 min max
- 27/12 21:22 : Idée de l'IA « Compression avant explosion et rejet » : rejetée par le labo. btc1h < -0.25 et compression < 0.2 et meche > 50 ; long seulement ; stop 0.8 %, objectif 7 %, suiveur 1.3 %, 180 min max
- 27/12 21:12 : Idée de l'IA « Stratégie des forces asymétriques » : rejetée par le labo. btc15 > 0.2 et btc1h > 0.4 et force < -0.2 et meche < 20 ; long seulement ; stop 0.5 %, objectif 6 %, suiveur 1.3 %, 300 min max
- 27/12 21:12 : Idée de l'IA « Stratégie des foules en contre-marche » : rejetée par le labo. btc1h > 0.5 et foule < 33 et ma200 < -2.5 et volume1h > 2 ; long seulement ; stop 0.5 %, objectif 7 %, suiveur 1.3 %, 180 min max
- 27/12 21:12 : Idée de l'IA « Stratégie du miroitement des bandes de B » : rejetée par le labo. bollinger < 10 et ma200 < -2 et meche > 80 et volume1h > 2.4 ; long seulement ; stop 0.6 %, objectif 6.5 %, suiveur 1.3 %, 240 min max
- 27/12 21:02 : Idée de l'IA « Stratégie de Bollinger et de Foule » : rejetée par le labo. bollinger < 10 et foule < 45 et place24 < 25 ; long seulement ; stop 0.7 %, objectif 7 %, suiveur 1.3 %, 240 min max
- 27/12 21:02 : Idée de l'IA « Stratégie de Force Relative et de Volume » : rejetée par le labo. btc1h < -0.3 et force > 0.25 et volume1h < 1.5 ; long seulement ; stop 0.5 %, objectif 6 %, suiveur 1.3 %, 360 min max
- 27/12 21:02 : Idée de l'IA « Stratégie de Compression et de Meche » : rejetée par le labo. btc15 < 0 et compression < 5 et meche > 50 et place24 > 50 ; long seulement ; stop 1 %, objectif 5 %, suiveur 1.3 %, 120 min max
- 27/12 20:52 : Idée de l'IA « Stratégie de la foule des investisseurs » : rejetée par le labo. btc1h < -0.25 et foule > 55 et ma200 > 0 et volume1h > 2 ; long seulement ; stop 0.8 %, objectif 7 %, suiveur 1.3 %, 240 min max
- 27/12 20:52 : Idée de l'IA « Stratégie de mèches de rejet et de force » : rejetée par le labo. btc15 > 0.5 et force > 0.2 et meche > 80 et place24 > 66.7 ; long seulement ; stop 1 %, objectif 5 %, suiveur 1.3 %, 300 min max
- 27/12 20:52 : Idée de l'IA « Stratégie de compression avant explosion » : rejetée par le labo. acheteurs < 40 et btc1h < -0.3 et compression < 20 et volume1h < 1.5 ; long seulement ; stop 1.5 %, objectif 6 %, suiveur 1.3 %, 120 min max
- 27/12 20:42 : Idée de l'IA « Stratégie 3 Mèches de Rejet et Volume » : rejetée par le labo. btc1h < -0.25 et meche > 80 et volume1h > 1.8 ; long seulement ; stop 0.5 %, objectif 7 %, suiveur 1.3 %, 360 min max
- 27/12 20:42 : Idée de l'IA « Stratégie 2 Part des Acheteurs et Réf » : rejetée par le labo. acheteurs < 39.2 et btc15 < -0.22 et btc1h < -0.32 ; long seulement ; stop 0.8 %, objectif 8 %, suiveur 1.3 %, 180 min max
- 27/12 20:42 : Idée de l'IA « Stratégie 1 Compression avant Exploser » : rejetée par le labo. btc1h < -0.35 et compression < 0.7 et volume1h > 2.46 ; long seulement ; stop 0.7 %, objectif 6.38 %, suiveur 1.3 %, 240 min max

## Abandonnées

- S29 : -27.95 $ en 8 trades. ma20 < -0.159 et ma200 < -1.8 et rsi < 34.9 et volume1h < 2.7 ; long seulement ; stop 0.48 %, objectif 6.38 %, suiveur 3 %, 320 min max
- S24 : -10.22 $ en 9 trades. ma200 < -1.7 et meche < 0 ; long seulement ; stop 0.66 %, objectif 6.38 %, suiveur 2 %, 320 min max
- S23 : -26.03 $ en 8 trades. ma200 < -1.73 et volume1h < 2.46 ; long seulement ; stop 0.66 %, objectif 6.38 %, suiveur 3 %, 320 min max
- S28 : -3.95 $ en 8 trades. acheteurs < 34.2 et bollinger < 13.2 et btc1h < -0.135 ; long seulement ; stop 0.84 %, objectif 8 %, suiveur 2 %, 200 min max

## Enquêtes sur les dernières pertes

- ZRO (S27, -3.10 $) : volume pendant le trade : x3.9 la normale (x8.6 à l'entrée) ; part des achats pendant le trade : 57% ; Bitcoin a fait -0.03% pendant le trade ; résistance à 3.83% du prix d'entrée, avant ton objectif de 6.38% ; stop de 0.48% plus petit que l'agitation normale sur 1h (1.7%) ; graphique à l'entrée : score -4/5 dans ton sens : tu es entré contre le graphique ; actualité sur ce coin : aucune trouvée
- ZRO (S26, -4.00 $) : volume pendant le trade : x14.2 la normale (x10.1 à l'entrée) ; part des achats pendant le trade : 22% ; Bitcoin a fait -0.12% pendant le trade ; résistance à 4.55% du prix d'entrée, avant ton objectif de 7.92% ; stop de 0.48% plus petit que l'agitation normale sur 1h (1.7%) ; graphique à l'entrée : score -4/5 dans ton sens : tu es entré contre le graphique ; actualité sur ce coin : aucune trouvée
- STRK (S25, -5.09 $) : volume pendant le trade : x1.1 la normale (x2.7 à l'entrée) ; part des achats pendant le trade : 39% ; Bitcoin a fait -0.14% pendant le trade ; résistance à 4.48% du prix d'entrée, avant ton objectif de 6.38% ; stop de 0.79% plus petit que l'agitation normale sur 1h (1.3%) ; graphique à l'entrée : score -4/5 dans ton sens : tu es entré contre le graphique ; actualité sur ce coin : aucune trouvée
- WLD (S24, -4.16 $) : volume pendant le trade : x1.9 la normale (x2.3 à l'entrée) ; part des achats pendant le trade : 36% ; Bitcoin a fait +0.10% pendant le trade ; résistance à 2.68% du prix d'entrée, avant ton objectif de 6.38% ; stop de 0.66% plus petit que l'agitation normale sur 1h (1.0%) ; graphique à l'entrée : score -4/5 dans ton sens : tu es entré contre le graphique ; actualité sur ce coin : aucune trouvée
- ZRO (S26, -4.00 $) : volume pendant le trade : x10.1 la normale (x10.0 à l'entrée) ; part des achats pendant le trade : 48% ; Bitcoin a fait +0.04% pendant le trade ; résistance à 4.37% du prix d'entrée, avant ton objectif de 7.92% ; stop de 0.48% plus petit que l'agitation normale sur 1h (1.7%) ; graphique à l'entrée : score -4/5 dans ton sens : tu es entré contre le graphique ; actualité sur ce coin : aucune trouvée
- ZRO (S26, -4.84 $) : volume pendant le trade : x17.1 la normale (x0.4 à l'entrée) ; part des achats pendant le trade : 69% ; Bitcoin a fait +0.09% pendant le trade ; résistance à 5.03% du prix d'entrée, avant ton objectif de 7.92% ; stop de 0.48% plus petit que l'agitation normale sur 1h (1.7%) ; graphique à l'entrée : score -4/5 dans ton sens : tu es entré contre le graphique ; actualité sur ce coin : aucune trouvée
- STRK (S25, -7.62 $) : volume pendant le trade : x4.1 la normale (x2.0 à l'entrée) ; part des achats pendant le trade : 48% ; Bitcoin a fait -0.24% pendant le trade : le marché entier est allé contre toi ; résistance à 3.64% du prix d'entrée, avant ton objectif de 6.38% ; stop de 0.79% plus petit que l'agitation normale sur 1h (1.3%) ; graphique à l'entrée : score -4/5 dans ton sens : tu es entré contre le graphique ; actualité sur ce coin : aucune trouvée
- ENA (S26, -3.29 $) : volume pendant le trade : x1.2 la normale (x1.2 à l'entrée) ; part des achats pendant le trade : 39% ; Bitcoin a fait -0.23% pendant le trade : le marché entier est allé contre toi ; résistance à 1.67% du prix d'entrée, avant ton objectif de 7.92% ; stop de 0.48% plus petit que l'agitation normale sur 1h (1.1%) ; graphique à l'entrée : score -4/5 dans ton sens : tu es entré contre le graphique ; actualité sur ce coin : aucune trouvée
- ZRO (S26, -5.58 $) : volume pendant le trade : x0.8 la normale (x1.9 à l'entrée) ; part des achats pendant le trade : 23% ; Bitcoin a fait +0.23% pendant le trade ; résistance à 2.71% du prix d'entrée, avant ton objectif de 7.92% ; stop de 0.48% plus petit que l'agitation normale sur 1h (1.3%) ; graphique à l'entrée : score -4/5 dans ton sens : tu es entré contre le graphique ; actualité sur ce coin : aucune trouvée
- STRK (S25, -3.75 $) : volume pendant le trade : x1.9 la normale (x1.0 à l'entrée) ; part des achats pendant le trade : 51% ; Bitcoin a fait +0.12% pendant le trade ; résistance à 3.21% du prix d'entrée, avant ton objectif de 6.38% ; stop de 0.5% plus petit que l'agitation normale sur 1h (1.3%) ; graphique à l'entrée : score -4/5 dans ton sens : tu es entré contre le graphique ; actualité sur ce coin : aucune trouvée
- ENA (S25, -3.28 $) : volume pendant le trade : x3.5 la normale (x0.7 à l'entrée) ; part des achats pendant le trade : 34% ; Bitcoin a fait -0.13% pendant le trade ; résistance à 2.07% du prix d'entrée, avant ton objectif de 6.38% ; stop de 0.5% plus petit que l'agitation normale sur 1h (1.1%) ; graphique à l'entrée : score -4/5 dans ton sens : tu es entré contre le graphique ; actualité sur ce coin : aucune trouvée
- XLM (S29, -3.15 $) : volume pendant le trade : x5.6 la normale (x1.9 à l'entrée) ; part des achats pendant le trade : 65% ; Bitcoin a fait -0.20% pendant le trade : le marché entier est allé contre toi ; résistance à 1.33% du prix d'entrée, avant ton objectif de 6.38% ; stop de 0.48% plus petit que l'agitation normale sur 1h (0.6%) ; graphique à l'entrée : score -4/5 dans ton sens : tu es entré contre le graphique ; actualité sur ce coin : aucune trouvée
- ZRO (S26, -3.03 $) : volume pendant le trade : x0.4 la normale (x1.2 à l'entrée) ; part des achats pendant le trade : 62% ; Bitcoin a fait -0.20% pendant le trade : le marché entier est allé contre toi ; résistance à 3.88% du prix d'entrée, avant ton objectif de 7.92% ; stop de 0.48% plus petit que l'agitation normale sur 1h (1.3%) ; graphique à l'entrée : score -4/5 dans ton sens : tu es entré contre le graphique ; actualité sur ce coin : aucune trouvée
- ZEC (S29, -3.21 $) : volume pendant le trade : x6.5 la normale (x1.0 à l'entrée) ; part des achats pendant le trade : 45% ; Bitcoin a fait -0.14% pendant le trade ; résistance à 1.26% du prix d'entrée, avant ton objectif de 6.38% ; stop de 0.48% plus petit que l'agitation normale sur 1h (1.2%) ; graphique à l'entrée : score -4/5 dans ton sens : tu es entré contre le graphique ; actualité sur ce coin : aucune trouvée
- LTC (S24, -3.86 $) : volume pendant le trade : x2.5 la normale (x1.8 à l'entrée) ; part des achats pendant le trade : 38% ; Bitcoin a fait -1.10% pendant le trade : le marché entier est allé contre toi ; résistance à 0.60% du prix d'entrée, avant ton objectif de 6.38% ; graphique à l'entrée : score -4/5 dans ton sens : tu es entré contre le graphique ; actualité sur ce coin : aucune trouvée
