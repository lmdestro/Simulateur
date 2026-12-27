# Journal du labo

234017 stratégies testées sur environ 9 jours de vrais prix. Idées de l'IA : 96, dont 4 retenues.

Note à battre : **5.21**. C'est la meilleure note obtenue par pure chance sur un faux marché. Au-dessus, une stratégie est dite solide ; en dessous, elle peut n'être qu'un coup de chance.

Contrôle des mesures, valeur médiane : rsi 50.0, bollinger 52.0, acheteurs 49.8, place24 46.1 (attendu : vers 50).

## Stratégies en direct

- **S23** (labo, « croisement ») : ma200 < -1.73 et volume1h < 2.46 ; long seulement ; stop 0.66 %, objectif 6.38 %, suiveur 3 %, 320 min max. En direct : 1 trades, -4.27 $. Attendu au labo : +0.08 % du prix par trade.
- **S24** (labo, « croisement ») : ma200 < -1.7 et meche < 0 ; long seulement ; stop 0.66 %, objectif 6.38 %, suiveur 2 %, 320 min max. En direct : 0 trades, +0.00 $. Attendu au labo : +0.05 % du prix par trade.
- **S25** (labo, « croisement ») : bollinger < 12.8 et ma200 < -2.64 et place24 < 33.3 ; long seulement ; stop 0.5 %, objectif 6.38 %, suiveur 3 %, 320 min max. En direct : 0 trades, +0.00 $. Attendu au labo : +0.02 % du prix par trade.
- **S26** (labo, « croisement ») : h4 < -1.28 et m15 < -0.159 et ma200 < -2.64 ; long seulement ; stop 0.48 %, objectif 7.92 %, suiveur 3 %, 320 min max. En direct : 0 trades, +0.00 $. Attendu au labo : +0.02 % du prix par trade.
- **S27** (labo, « croisement ») : ma200 < -2.64 et rsi < 34 ; long seulement ; stop 0.48 %, objectif 6.38 %, suiveur 3 %, 320 min max. En direct : 0 trades, +0.00 $. Attendu au labo : +0.01 % du prix par trade.
- **S29** (labo, « croisement ») : ma20 < -0.159 et ma200 < -1.8 et rsi < 34.9 et volume1h < 2.7 ; long seulement ; stop 0.48 %, objectif 6.38 %, suiveur 3 %, 320 min max. En direct : 0 trades, +0.00 $. Attendu au labo : +0.03 % du prix par trade.
- **S30** (labo, « croisement ») : acheteurs < 41.6 et btc15 < 0.24 et ma200 < -2.38 et rsi < 85.7 ; long seulement ; stop 0.86 %, objectif 8 %, suiveur 2 %, 320 min max. En direct : 0 trades, +0.00 $. Attendu au labo : +0.26 % du prix par trade.

## Meilleures au labo

| Règles | Note | Gain moyen | Réussite | Contrôle récent |
|---|---|---|---|---|
| ma200 < -3.01 et ma50 < -0.532 et macd < -0.0132 ; long seulement ; stop 0.63 %, objectif 6.78 %, suiveur 1.61 %, 480 min max | 1.32 | +0.10 % | 29 % | +0.00 % |

## Ce que l'IA retient

Les pertes et les abandons révèlent que les conditions trop spécifiques et les entrées collées à des obstacles ou des résistances peuvent nuire à la performance des stratégies. Il est également crucial de prendre en compte le comportement du marché global (BTC) et le sentiment de la foule (part des achats).

## Journal

- 27/12 18:05 : S28 abandonnée après 8 trades (-3.95 $), place à une autre
- 27/12 17:58 : Idée de l'IA « Long sur place haute et MACD négatif » : rejetée par le labo. btc15 > 0.1 et ma200 < -3 et macd < -0.02 et place24 > 90 ; long seulement ; stop 0.35 %, objectif 8 %, suiveur 1.3 %, 300 min max
- 27/12 17:58 : Idée de l'IA « Long sur épuisement du volume et mèches » : rejetée par le labo. btc15 < -0.3 et ma200 > -2 et meche > 80 et volume1h < 1.5 ; long seulement ; stop 0.4 %, objectif 6.5 %, suiveur 1.3 %, 240 min max
- 27/12 17:58 : Idée de l'IA « Long sur compression avant explosion et » : rejetée par le labo. btc15 > 0.2 et compression < 0.8 et foule < 40 et place24 > 60 ; long seulement ; stop 0.5 %, objectif 7 %, suiveur 1.3 %, 360 min max
- 27/12 17:43 : Idée de l'IA « Stratégie de bougie avec comportement de » : rejetée par le labo. foule > 50 et macd > 0.1 et volume1h > 3 ; long seulement ; stop 0.4 %, objectif 5 %, suiveur 1.3 %, 180 min max
- 27/12 17:43 : Idée de l'IA « Stratégie basée sur la force relative » : rejetée par le labo. force > 0.75 et ma200 < -2.5 et rsi < 30 ; long seulement ; stop 0.6 %, objectif 7 %, suiveur 1.3 %, 240 min max
- 27/12 17:43 : Idée de l'IA « Stratégie de compression et mèche » : rejetée par le labo. btc1h < -0.3 et compression < 1 et meche > 50 et place24 > 50 ; long seulement ; stop 0.5 %, objectif 6 %, suiveur 1.3 %, 320 min max
- 27/12 17:33 : Idée de l'IA « Combinaison de volume MACD et mèche » : rejetée par le labo. btc1h < -0.25 et macd < -0.15 et meche > 50 et volume1h > 3 ; long seulement ; stop 0.5 %, objectif 6.5 %, suiveur 1.3 %, 360 min max
- 27/12 17:33 : Idée de l'IA « Combinaison de compression et de force » : rejetée par le labo. btc1h < -0.35 et compression < 0.75 et force > 5 et ma200 < -3 ; long seulement ; stop 0.6 %, objectif 7 %, suiveur 1.3 %, 240 min max
- 27/12 17:33 : Idée de l'IA « Combinaison de pression acheteurs mèche » : rejetée par le labo. acheteurs < 45 et btc1h < -0.1 et ma200 < -2.5 et meche > 50 ; long seulement ; stop 0.5 %, objectif 6 %, suiveur 1.3 %, 180 min max
- 27/12 17:23 : Idée de l'IA « Stratégie de la foule et de la mèche » : rejetée par le labo. foule > 40 et meche > 70 et place24 < 50 ; long seulement ; stop 0.5 %, objectif 6.5 %, suiveur 1.3 %, 300 min max
- 27/12 17:23 : Idée de l'IA « Stratégie de la pression du volume et du » : rejetée par le labo. compression < 0.2 et force < -0.1 et ma200 > -2.8 et volume1h > 2.8 ; long seulement ; stop 0.6 %, objectif 6.8 %, suiveur 1.3 %, 360 min max
- 27/12 17:23 : Idée de l'IA « Stratégie des signaux sociaux et de la m » : rejetée par le labo. acheteurs < 43.2 et btc15 < -0.3 et meche > 50 ; long seulement ; stop 0.65 %, objectif 7.2 %, suiveur 1.3 %, 240 min max
- 27/12 17:12 : Idée de l'IA « Stratégie de l'épuisement du volume » : rejetée par le labo. bollinger > 10 et btc1h < -0.1 et place24 < 20 ; long seulement ; stop 0.5 %, objectif 6 %, suiveur 1.3 %, 240 min max
- 27/12 17:12 : Idée de l'IA « Stratégie de la compression avant l'expé » : rejetée par le labo. compression < 0.5 et h1 > 0.1 et ma200 > -1.5 ; long seulement ; stop 0.6 %, objectif 7 %, suiveur 1.3 %, 360 min max
- 27/12 17:12 : Idée de l'IA « Stratégie du marché adverse » : rejetée par le labo. btc1h < -0.2 et foule > 50 et meche > 50 ; long seulement ; stop 0.5 %, objectif 6 %, suiveur 1.3 %, 240 min max
- 27/12 17:01 : Idée de l'IA « Strategy Bollinger Band Breakout » : rejetée par le labo. bollinger > 20 et compression < 0.05 ; long seulement ; stop 0.55 %, objectif 8 %, suiveur 1.3 %, 420 min max
- 27/12 17:01 : Idée de l'IA « Strategy Volatile Momentum » : rejetée par le labo. meche > 50 et volume1h > 3 ; long seulement ; stop 0.6 %, objectif 6 %, suiveur 1.3 %, 240 min max
- 27/12 17:01 : Idée de l'IA « Strategy Cryptoluna » : rejetée par le labo. btc15 < -0.2 et foule > 45 et place24 < 30 ; long seulement ; stop 0.65 %, objectif 7 %, suiveur 1.3 %, 360 min max
- 27/12 16:52 : Idée de l'IA « Strategy 3 Croisement de moyennes » : rejetée par le labo. foule > 50 et ma20 > 1.5 et ma200 < -2 ; long seulement ; stop 0.5 %, objectif 4 %, suiveur 1.3 %, 240 min max
- 27/12 16:52 : Idée de l'IA « Strategy 2 Corrélation entre la foule » : rejetée par le labo. force > 2 et foule > 50 et h24 > 0.5 ; long seulement ; stop 0.55 %, objectif 5.5 %, suiveur 1.3 %, 360 min max
- 27/12 16:52 : Idée de l'IA « Strategy 1 Fusion du comportement de l » : rejetée par le labo. btc1h < -0.5 et compression < 0.5 et meche > 50 ; long seulement ; stop 0.65 %, objectif 6.5 %, suiveur 1.3 %, 120 min max
- 27/12 16:42 : Idée de l'IA « Foule Haussière et RSI » : rejetée par le labo. foule > 50 et ma200 < -3.31 et rsi < 35 et volume1h > 2.84 ; long seulement ; stop 1.17 %, objectif 3.3 %, suiveur 1.3 %, 360 min max
- 27/12 16:42 : Idée de l'IA « Même Sens et Bollinger » : rejetée par le labo. bollinger < 12.8 et ma200 < -3.31 et ma50 > 0.679 et serie > 3 ; long seulement ; stop 1 %, objectif 3.3 %, suiveur 1.3 %, 300 min max
- 27/12 16:42 : Idée de l'IA « Bullish Force et Volume » : rejetée par le labo. btc1h < -0.3 et force > 0.7 et macd > 0 et volume1h > 3.5 ; long seulement ; stop 0.3 %, objectif 6 %, suiveur 1.3 %, 360 min max
- 27/12 16:31 : Idée de l'IA « Stratégie du Respi » : rejetée par le labo. acheteurs < 40 et ma200 < -3.5 et volume1h < 3 ; long seulement ; stop 1.1 %, objectif 3.5 %, suiveur 1.3 %, 240 min max
- 27/12 16:31 : Idée de l'IA « Stratégie de la Force Silencieuse » : rejetée par le labo. ma200 < -3.2 et place24 < 20 et volume1h > 5 ; long seulement ; stop 0.8 %, objectif 5 %, suiveur 1.3 %, 360 min max
- 27/12 16:31 : Idée de l'IA « Stratégie de l'Écho de la Foule » : rejetée par le labo. btc1h < -0.4 et compression < 1.5 et foule > 0.75 ; long seulement ; stop 1.2 %, objectif 4.5 %, suiveur 1.3 %, 180 min max
- 27/12 16:21 : Idée de l'IA « Bande de Bollinger étroite et volume réc » : rejetée par le labo. bollinger < 10 et btc1h < -0.3 et ma200 < -2.5 et volume1h > 3 ; long seulement ; stop 1 %, objectif 6 %, suiveur 1.3 %, 240 min max
- 27/12 16:21 : Idée de l'IA « Foule et compression avant explosion » : rejetée par le labo. btc1h < -0.2 et compression < 1.5 et foule > 50 et volume1h > 2.5 ; long seulement ; stop 0.8 %, objectif 4 %, suiveur 1.3 %, 300 min max
- 27/12 16:21 : Idée de l'IA « Croisement de pression » : rejetée par le labo. btc1h < -0.25 et force < 0.45 et meche > 50 et volume1h > 3.5 ; long seulement ; stop 1.2 %, objectif 5 %, suiveur 1.3 %, 180 min max
- 27/12 16:10 : Idée de l'IA « Stratégie de Compression avant Explosion » : rejetée par le labo. btc15 < -0.2 et btc1h < -0.2 et compression < 0.15 et ma200 < -3 ; long seulement ; stop 0.98 %, objectif 7 %, suiveur 1.3 %, 240 min max
- 27/12 16:10 : Idée de l'IA « Stratégie de Mèches de Rejet » : rejetée par le labo. ma200 < -2.5 et meche > -75 et rsi < 30 ; long seulement ; stop 0.97 %, objectif 6.5 %, suiveur 1.3 %, 180 min max
- 27/12 16:10 : Idée de l'IA « Stratégie de Pression Volatile » : rejetée par le labo. btc1h < -0.25 et foule < 40 et volume > 3 et volume1h < 2.5 ; long seulement ; stop 0.95 %, objectif 7 %, suiveur 1.3 %, 300 min max
- 27/12 16:01 : Idée de l'IA « Foule et tendance Bullish » : rejetée par le labo. btc15 > 0.1 et btc1h > 0.2 et foule > 60 et ma200 < 2 ; long seulement ; stop 0.85 %, objectif 8 %, suiveur 1.3 %, 480 min max
- 27/12 16:01 : Idée de l'IA « Force relative avec épuisement du volume » : rejetée par le labo. btc1h < -0.25 et force < -1 et place24 < 20 et volume1h < 1.5 ; long seulement ; stop 1 %, objectif 6 %, suiveur 1.3 %, 300 min max
- 27/12 16:01 : Idée de l'IA « Compression de volume avec rejet » : rejetée par le labo. btc1h < -0.3 et compression < 2 et meche > 50 et volume1h > 3 ; long seulement ; stop 0.95 %, objectif 6.5 %, suiveur 1.3 %, 240 min max
- 27/12 15:50 : Idée de l'IA « Stratégie du comportement de la foule et » : rejetée par le labo. foule > 55 et ma200 < -2.8 et macd < 0 et place24 < 50 ; long seulement ; stop 0.6 %, objectif 6.5 %, suiveur 1.3 %, 300 min max
- 27/12 15:50 : Idée de l'IA « Stratégie de la force relative et de laM » : rejetée par le labo. bollinger < 15 et force > 5 et ma20 < -0.2 et ma200 < -2.5 ; long seulement ; stop 0.66 %, objectif 6.38 %, suiveur 1.3 %, 320 min max
- 27/12 15:50 : Idée de l'IA « Stratégie du volume et de la foule » : rejetée par le labo. acheteurs < 35 et foule > 60 et volume1h < 2.5 ; long seulement ; stop 0.59 %, objectif 6.23 %, suiveur 1.3 %, 240 min max
- 27/12 15:40 : Idée de l'IA « Stratégie du comportement de la foule et » : rejetée par le labo. acheteurs < 38.5 et foule > 55 et ma200 < -2.95 ; long seulement ; stop 1.5 %, objectif 6.52 %, suiveur 1.3 %, 240 min max
- 27/12 15:40 : Idée de l'IA « Stratégie de la compression et du volume » : rejetée par le labo. compression > 1.1 et ma200 < -2.8 et volume1h < 2.5 et volume1h > 1.5 ; long seulement ; stop 0.95 %, objectif 7.3 %, suiveur 1.3 %, 360 min max
- 27/12 15:40 : Idée de l'IA « Stratégie des mèches de rejet et de la v » : rejetée par le labo. force > 0 et ma200 < -2.5 et meche > 35 ; long seulement ; stop 1.2 %, objectif 6.8 %, suiveur 1.3 %, 180 min max
- 27/12 15:29 : Idée de l'IA « Stratégie de la pression haussière en mè » : rejetée par le labo. acheteurs < 40 et btc1h > 0.15 et foule > 45 et meche > 60 ; long seulement ; stop 0.5 %, objectif 5 %, suiveur 1.3 %, 240 min max
- 27/12 15:29 : Idée de l'IA « Stratégie de l'épuisement du volume et d » : retenue par le labo (+0.00 % par trade). btc1h < 0.15 et ma200 < -1.84 et macd < 0.05 et volume1h < 1.5 ; long seulement ; stop 0.6 %, objectif 5.66 %, suiveur 1.3 %, 390 min max
- 27/12 15:29 : Idée de l'IA « Stratégie des signaux de foule inversée » : rejetée par le labo. btc15 < 0.1 et btc1h < 0.15 et foule < 30 et volume1h < 1.5 ; long seulement ; stop 0.75 %, objectif 5 %, suiveur 1.3 %, 180 min max
- 27/12 15:19 : Idée de l'IA « Volume et Meche » : rejetée par le labo. btc1h < -0.1 et ma200 < -2.5 et meche > 50 et volume1h > 3 ; long seulement ; stop 0.6 %, objectif 8 %, suiveur 1.3 %, 300 min max
- 27/12 15:19 : Idée de l'IA « Compression et RSI » : rejetée par le labo. btc15 < -0.2 et btc1h < -0.25 et compression < 10 et rsi < 40 ; long seulement ; stop 0.4 %, objectif 7 %, suiveur 1.3 %, 240 min max
- 27/12 15:19 : Idée de l'IA « Foule et Récession » : rejetée par le labo. acheteurs < 41.6 et btc1h < -0.25 et foule < 40 et volume1h < 1.5 ; long seulement ; stop 0.5 %, objectif 6 %, suiveur 1.3 %, 180 min max
- 27/12 15:08 : Idée de l'IA « Stratégie des acheteurs dominants » : rejetée par le labo. acheteurs > 50 et btc1h < -0.1 et foule > 60 ; long seulement ; stop 1 %, objectif 3 %, suiveur 1.3 %, 120 min max
- 27/12 15:08 : Idée de l'IA « Stratégie de compression avant explosion » : rejetée par le labo. btc1h < -0.1 et compression < 2 et place24 > 60 ; long seulement ; stop 0.9 %, objectif 6 %, suiveur 1.3 %, 180 min max
- 27/12 15:08 : Idée de l'IA « Stratégie des mèches haussières et force » : rejetée par le labo. btc1h < -0.15 et force > 0 et meche > 70 ; long seulement ; stop 1.1 %, objectif 4 %, suiveur 1.3 %, 240 min max
- 27/12 14:58 : Idée de l'IA « Stratégie de la compression avant l'expé » : rejetée par le labo. btc1h < -0.25 et compression < 2.5 et ma200 < -2 ; long seulement ; stop 1.2 %, objectif 5 %, suiveur 1.3 %, 120 min max
- 27/12 14:58 : Idée de l'IA « Stratégie de l'épuisement des acheteurs » : rejetée par le labo. acheteurs < 30 et btc1h > 0.2 et ma200 > 1 ; long seulement ; stop 1 %, objectif 6 %, suiveur 1.3 %, 60 min max
- 27/12 14:58 : Idée de l'IA « Stratégie du renversement de tendance » : rejetée par le labo. btc15 < -0.2 et ma200 < -1.5 et meche > -80 ; long seulement ; stop 1.5 %, objectif 4 %, suiveur 1.3 %, 30 min max
- 27/12 14:48 : Idée de l'IA « Mèche de Rejet et Volume » : rejetée par le labo. btc1h < -0.15 et meche > 30 et volume1h > 3 ; long seulement ; stop 1 %, objectif 6 %, suiveur 1.3 %, 240 min max
- 27/12 14:48 : Idée de l'IA « Bande de Bollinger et Meche » : rejetée par le labo. bollinger < 15 et btc1h < -0.25 et meche > -30 ; long seulement ; stop 0.8 %, objectif 7 %, suiveur 1.3 %, 180 min max
- 27/12 14:48 : Idée de l'IA « Foule et Compression » : rejetée par le labo. compression < 2.5 et foule > 55 ; long seulement ; stop 1.5 %, objectif 5 %, suiveur 1.3 %, 240 min max
- 27/12 14:38 : Idée de l'IA « Comprimé » : rejetée par le labo. compression < 2.5 et h24 < -0.2 et macd > 0.5 ; long seulement ; stop 0.3 %, objectif 6 %, suiveur 1.3 %, 240 min max
- 27/12 14:38 : Idée de l'IA « Bottin de volume » : rejetée par le labo. btc1h > 0.15 et foule < 0.3 et macd > 0 et volume1h > 2.5 ; long seulement ; stop 0.3 %, objectif 7 %, suiveur 1.3 %, 300 min max
- 27/12 14:38 : Idée de l'IA « Folie du marché » : rejetée par le labo. btc1h < -0.25 et foule > 0.45 et macd < -0.5 et volume1h < 1.5 ; long seulement ; stop 0.3 %, objectif 4 %, suiveur 1.3 %, 120 min max
- 27/12 14:28 : Idée de l'IA « Stratégie de la foule contre la tendance » : rejetée par le labo. btc1h > 0.2 et foule > 60 et ma20 < -1 et ma200 < -3 ; long seulement ; stop 1.2 %, objectif 4.5 %, suiveur 1.3 %, 240 min max
- 27/12 14:28 : Idée de l'IA « Stratégie de force relative à Bitcoin et » : rejetée par le labo. btc1h < -0.2 et force > -0.2 et ma200 > -3.2 et meche > 50 ; long seulement ; stop 1 %, objectif 3.2 %, suiveur 1.3 %, 360 min max
- 27/12 14:28 : Idée de l'IA « Stratégie de compression avant explosion » : rejetée par le labo. btc1h < -0.2 et compression < 1.5 et ma200 > -3.5 et meche > 30 ; long seulement ; stop 0.8 %, objectif 3.5 %, suiveur 1.3 %, 240 min max
- 27/12 14:17 : Idée de l'IA « Stratégie Force Relative et Compression » : rejetée par le labo. btc1h < -0.4 et compression < 0.7 et force < -0.6 ; long seulement ; stop 0.45 %, objectif 6 %, suiveur 1.3 %, 240 min max
- 27/12 14:17 : Idée de l'IA « Stratégie Rejet et Volume » : rejetée par le labo. btc1h < -0.2 et meche > 60 et volume1h > 3 ; long seulement ; stop 0.5 %, objectif 5 %, suiveur 1.3 %, 120 min max
- 27/12 14:17 : Idée de l'IA « Stratégie Mélange de Tendance et de Boll » : rejetée par le labo. bollinger > 0.85 et btc15 < -0.25 et btc1h < -0.3 et foule > 0.5 ; long seulement ; stop 0.55 %, objectif 7 %, suiveur 1.3 %, 180 min max
- 27/12 14:07 : Idée de l'IA « Foule de Vendeurs » : retenue par le labo (+0.07 % par trade). btc1h < -0.1 et foule < 41.8 et ma200 < -2.23 et meche > -50 ; long seulement ; stop 1.3 %, objectif 6 %, suiveur 1.3 %, 245 min max
- 27/12 14:07 : Idée de l'IA « Compression avant Explosion » : retenue par le labo (+0.12 % par trade). bollinger < 15 et btc1h < -0.05 et ma200 < -2 et place24 < 50 ; long seulement ; stop 1.1 %, objectif 7 %, suiveur 1.3 %, 300 min max
- 27/12 14:07 : Idée de l'IA « Bougie de Force » : retenue par le labo (+0.08 % par trade). btc1h < -0.05 et h1 < -0.1 et ma200 < -1.29 ; long seulement ; stop 1.2 %, objectif 6 %, suiveur 1.3 %, 240 min max
- 27/12 13:56 : Idée de l'IA « Stratégie de la Foule Haussière » : rejetée par le labo. btc1h < -0.25 et foule > 0.5 et ma20 < -0.8 et ma200 < -3 ; long seulement ; stop 0.4 %, objectif 5.5 %, suiveur 1.3 %, 300 min max
- 27/12 13:56 : Idée de l'IA « Stratégie de Compression avant Explosion » : rejetée par le labo. btc1h < -0.3 et compression < 0.8 et h24 < -1.5 et ma200 < -3.5 ; long seulement ; stop 0.5 %, objectif 6.5 %, suiveur 1.3 %, 360 min max
- 27/12 13:56 : Idée de l'IA « Stratégie du Rejet Haussier » : rejetée par le labo. btc1h < -0.2 et force < -0.6 et h1 < -1.5 et meche > 80 ; long seulement ; stop 0.3 %, objectif 3 %, suiveur 1.3 %, 240 min max
- 27/12 13:45 : Idée de l'IA « Stratégie du rebond majeur » : rejetée par le labo. btc1h < -0.1 et ma200 < -2 et meche > 60 et place24 > 50 ; long seulement ; stop 0.6 %, objectif 6 %, suiveur 1.3 %, 180 min max
- 27/12 13:45 : Idée de l'IA « Stratégie de volume mitigé et de tendanc » : rejetée par le labo. btc1h < -0.15 et ma200 < -2 et ma50 > 0 et volume1h > 1.5 ; long seulement ; stop 0.3 %, objectif 4 %, suiveur 1.3 %, 240 min max
- 27/12 13:45 : Idée de l'IA « Stratégie du miroitement de Bitcoin » : rejetée par le labo. btc1h < -0.25 et ma200 < -3 ; long seulement ; stop 0.5 %, objectif 5 %, suiveur 1.3 %, 120 min max
- 27/12 13:35 : Idée de l'IA « Combinaison BTC1h et Compression » : rejetée par le labo. btc1h < -2 et compression < 0.5 ; long seulement ; stop 1 %, objectif 6 %, suiveur 1.3 %, 240 min max
- 27/12 13:35 : Idée de l'IA « Combinaison Meche et Acheteurs » : rejetée par le labo. acheteurs < 25 et meche > 80 ; long seulement ; stop 0.5 %, objectif 7 %, suiveur 1.3 %, 180 min max
- 27/12 13:35 : Idée de l'IA « Combinaison Foule et Ma200 » : rejetée par le labo. foule > 75 et ma200 < -2.5 ; long seulement ; stop 1.5 %, objectif 5.5 %, suiveur 1.3 %, 240 min max
- 27/12 13:25 : Idée de l'IA « Croisement de Volume et de Part des Achè » : rejetée par le labo. acheteurs > 60 et volume1h < 0.5 ; long seulement ; stop 0.3 %, objectif 6 %, suiveur 1.3 %, 180 min max
- 27/12 13:25 : Idée de l'IA « Réaction à la Balle de Bollinger » : rejetée par le labo. bollinger > 18 et compression < 1 ; long seulement ; stop 0.5 %, objectif 5 %, suiveur 1.3 %, 240 min max
- 27/12 13:25 : Idée de l'IA « Force Relative Croisée avec Volume et R套 » : rejetée par le labo. btc1h < -0.2 et force < -2.5 et volume1h > 1.5 ; long seulement ; stop 0.3 %, objectif 4 %, suiveur 1.3 %, 300 min max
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

## Abandonnées

- S28 : -3.95 $ en 8 trades. acheteurs < 34.2 et bollinger < 13.2 et btc1h < -0.135 ; long seulement ; stop 0.84 %, objectif 8 %, suiveur 2 %, 200 min max

## Enquêtes sur les dernières pertes

- NEXO (S28, -1.49 $) : volume pendant le trade : x0.5 la normale (x2.7 à l'entrée) ; part des achats pendant le trade : 75% ; Bitcoin a fait +0.84% pendant le trade ; résistance à 0.19% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 8% ; stop de 0.84% plus petit que l'agitation normale sur 1h (1.6%) ; graphique à l'entrée : score -2/5 dans ton sens : tu es entré contre le graphique ; actualité sur ce coin : aucune trouvée ; actualité générale : The Year in Prediction Markets 2026: Insider Trading Rumbles Regulators and Lawmakers ; Bitcoin s government adoption came with a hefty price tag in 2026
- CAKE (S15, -3.17 $) : volume pendant le trade : x0.7 la normale (x0.3 à l'entrée) ; part des achats pendant le trade : 49% ; Bitcoin a fait +0.31% pendant le trade : le marché entier est allé contre toi ; support à 0.33% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 8% ; graphique à l'entrée : score -4/5 dans ton sens : tu es entré contre le graphique ; actualité sur ce coin : aucune trouvée ; actualité générale : The Year in Prediction Markets 2026: Insider Trading Rumbles Regulators and Lawmakers ; Bitcoin s government adoption came with a hefty price tag in 2026
- ONDO (S11, -3.77 $) : volume pendant le trade : x0.9 la normale (x0.9 à l'entrée) ; part des achats pendant le trade : 47% ; Bitcoin a fait +0.12% pendant le trade ; résistance à 0.06% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 6% ; graphique à l'entrée : score +4/5 dans ton sens ; entrée au bord de la bande de Bollinger : mouvement déjà étiré ; actualité sur ce coin : aucune trouvée ; actualité générale : The Year in Prediction Markets 2026: Insider Trading Rumbles Regulators and Lawmakers ; Bitcoin s government adoption came with a hefty price tag in 2026
- STRK (S23, -4.27 $) : volume pendant le trade : x1.2 la normale (x1.1 à l'entrée) ; part des achats pendant le trade : 52% ; Bitcoin a fait +0.78% pendant le trade ; résistance à 0.08% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 6.38% ; stop de 0.66% plus petit que l'agitation normale sur 1h (2.0%) ; graphique à l'entrée : score -4/5 dans ton sens : tu es entré contre le graphique ; actualité sur ce coin : aucune trouvée ; actualité générale : Bitcoin s government adoption came with a hefty price tag in 2026
- AVAX (cassure, -5.76 $) : volume pendant le trade : x1.0 la normale (x0.9 à l'entrée) ; part des achats pendant le trade : 50% ; Bitcoin a fait +1.36% pendant le trade : le marché entier est allé contre toi ; support à 0.26% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1% ; graphique à l'entrée : score -3/5 dans ton sens : tu es entré contre le graphique ; actualité sur ce coin : aucune trouvée ; actualité générale : Bitcoin s government adoption came with a hefty price tag in 2026
- XLM (S28, -7.42 $) : volume pendant le trade : x1.0 la normale (x0.5 à l'entrée) ; part des achats pendant le trade : 46% ; Bitcoin a fait -0.52% pendant le trade : le marché entier est allé contre toi ; résistance à 0.17% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 8% ; graphique à l'entrée : score -2/5 dans ton sens : tu es entré contre le graphique ; actualité sur ce coin : aucune trouvée ; actualité générale : Bitcoin s government adoption came with a hefty price tag in 2026
- DASH (cassure, -6.37 $) : volume pendant le trade : x1.7 la normale (x1.2 à l'entrée) ; part des achats pendant le trade : 41% ; Bitcoin a fait +0.28% pendant le trade ; résistance à 0.07% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score +5/5 dans ton sens ; entrée au bord de la bande de Bollinger : mouvement déjà étiré ; actualité sur ce coin : aucune trouvée ; actualité générale : Bitcoin s government adoption came with a hefty price tag in 2026
- PEPE (suivi de tendance, -6.45 $) : volume pendant le trade : x1.0 la normale (x2.1 à l'entrée) ; part des achats pendant le trade : 57% ; Bitcoin a fait +0.42% pendant le trade ; résistance à 2.39% du prix d'entrée, avant ton objectif de 2.5% ; graphique à l'entrée : score -5/5 dans ton sens : tu es entré contre le graphique ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée ; actualité générale : Bitcoin s government adoption came with a hefty price tag in 2026
- NEXO (S28, -5.28 $) : volume pendant le trade : x2.9 la normale (x3.5 à l'entrée) ; part des achats pendant le trade : 77% ; Bitcoin a fait +0.06% pendant le trade ; résistance à 3.64% du prix d'entrée, avant ton objectif de 8% ; stop de 0.84% plus petit que l'agitation normale sur 1h (1.6%) ; graphique à l'entrée : score +0/5 dans ton sens ; actualité sur ce coin : aucune trouvée ; actualité générale : Bitcoin s government adoption came with a hefty price tag in 2026
- SOL (suivi de tendance, -7.05 $) : volume pendant le trade : x0.9 la normale (x0.9 à l'entrée) ; part des achats pendant le trade : 56% ; Bitcoin a fait +1.73% pendant le trade : le marché entier est allé contre toi ; support à 0.17% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score -1/5 dans ton sens : tu es entré contre le graphique ; trade contre la MA200 1h, donc contre la tendance de fond ; actualité sur ce coin : aucune trouvée
- NIGHT (suivi de tendance, -5.44 $) : volume pendant le trade : x1.5 la normale (x1.5 à l'entrée) ; part des achats pendant le trade : 43% ; Bitcoin a fait +1.54% pendant le trade ; résistance à 0.33% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.5% ; graphique à l'entrée : score +5/5 dans ton sens ; entrée au bord de la bande de Bollinger : mouvement déjà étiré ; actualité sur ce coin : aucune trouvée
- MORPHO (suivi de tendance, -3.43 $) : volume pendant le trade : x1.1 la normale (x3.3 à l'entrée) ; part des achats pendant le trade : 43% ; Bitcoin a fait +1.69% pendant le trade : le marché entier est allé contre toi ; support à 0.19% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +5/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- QNT (suivi de tendance, -1.54 $) : volume pendant le trade : x0.8 la normale (x0.8 à l'entrée) ; part des achats pendant le trade : 36% ; Bitcoin a fait +1.62% pendant le trade : le marché entier est allé contre toi ; support à 0.05% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; graphique à l'entrée : score +5/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- GRAM (suivi de tendance, -1.95 $) : volume pendant le trade : x0.6 la normale (x0.3 à l'entrée) ; part des achats pendant le trade : 52% ; Bitcoin a fait +1.53% pendant le trade : le marché entier est allé contre toi ; support à 0.14% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 1.2% ; stop de 0.6% plus petit que l'agitation normale sur 1h (0.8%) ; graphique à l'entrée : score +1/5 dans ton sens ; actualité sur ce coin : aucune trouvée
- DOT (S11, -8.74 $) : volume pendant le trade : x0.7 la normale (x0.4 à l'entrée) ; part des achats pendant le trade : 40% ; Bitcoin a fait +0.14% pendant le trade ; résistance à 0.18% du prix d'entrée : entrée collée à l'obstacle, avant ton objectif de 6% ; graphique à l'entrée : score +4/5 dans ton sens ; entrée au bord de la bande de Bollinger : mouvement déjà étiré ; actualité sur ce coin : aucune trouvée
