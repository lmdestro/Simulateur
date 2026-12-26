# Arène memecoins (argent fictif)

Session en cours, 1.0 h simulées au total.

| Stratégie | Capital | Résultat | Trades | Gagnants | Sans les 3 meilleurs |
|---|---|---|---|---|---|
| **Repli** | 87.71 $ | -12.3 % | 4 | 0 | -4.45 $ |
| **Sélective** | 81.21 $ | -18.8 % | 1 | 0 | - |
| **Hasard** | 77.38 $ | -22.6 % | 7 | 0 | -24.30 $ |
| **Indice** | 68.93 $ | -31.1 % | 8 | 0 | -26.14 $ |
| **IA** | 56.91 $ | -43.1 % | 6 | 3 | -61.80 $ |

**Trop tôt pour conclure : 1 trades pour la stratégie la moins active, 200 minimum.** Une stratégie qui ne bat ni 0 % ni « Hasard » ne vaut rien.

## Indice

Achète les coins les mieux notés (la version d'avant, avec de plus grosses mises).

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| BTC3 | -13.61 $ | -100.0 | stop-loss | 1 min |
| GOAT | -4.27 $ | -32.4 | stop-loss | 4 min |
| Pyon | -2.55 $ | -17.8 | recul de 17 % depuis le plus haut | 9 min |
| Freenet | -2.41 $ | -14.8 | recul de 17 % depuis le plus haut | 19 min |
| SolZ | -3.30 $ | -22.4 | stop-loss | 3 min |
| FlyTrader | -2.05 $ | -13.4 | recul de 17 % depuis le plus haut | 14 min |
| TAPP | -1.44 $ | -9.5 | essoufflement (santé 23) | 9 min |
| Scanny | -1.44 $ | -9.6 | recul de 13 % depuis le plus haut | 18 min |

## Sélective

Exige un indice de 60 tenu pendant 3 relevés d'affilée, puis mise le maximum.

| En portefeuille | Mise | Variation |
|---|---|---|
| [GOAT](https://dexscreener.com/solana/4vYMspirbk2BwbLPMQnJi5GaHQwX4gqBbWCLDfC9pZPP) | 20.00 $ | +13.7 % |

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| BTC3 | -20.36 $ | -100.0 | stop-loss | 1 min |

## Repli

Attend une baisse de 8 à 25 % après un sommet, puis achète au rebond.

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| Freenet | -3.14 $ | -17.5 | recul de 23 % depuis le plus haut | 32 min |
| GOAT | -3.12 $ | -18.0 | recul de 13 % depuis le plus haut | 14 min |
| FlyTrader | -4.45 $ | -24.8 | recul de 20 % depuis le plus haut | 17 min |
| Pyon | -1.58 $ | -8.9 | recul de 31 % depuis le plus haut | 3 min |

## Hasard

Témoin : quand « Indice » achète, tire au sort un coin sûr et mise autant.

| En portefeuille | Mise | Variation |
|---|---|---|
| [Pyon](https://dexscreener.com/solana/Ez1erCioiqdBX7bKF6QhbDv3NL24gtCjKeABCt3smu9m) | 13.29 $ | +62.9 % |

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| BTC3 | -15.32 $ | -100.0 | stop-loss | 1 min |
| TAPP | -2.19 $ | -15.2 | recul de 11 % depuis le plus haut | 18 min |
| Freenet | -2.45 $ | -16.0 | recul de 23 % depuis le plus haut | 30 min |
| FlyTrader | -3.00 $ | -19.6 | recul de 20 % depuis le plus haut | 15 min |
| ARRAKEEN | -0.76 $ | -5.1 | recul de 5 % depuis le plus haut | 25 min |
| SolZ | -3.28 $ | -22.4 | stop-loss | 3 min |
| WLCCC | -2.70 $ | -16.7 | recul de 22 % depuis le plus haut | 6 min |

## IA

Une IA (qwen2.5:7b) avec carte blanche : mises, stops, objectifs, rythme et règles, elle décide de tout.

Appels à l'IA cette session : 10, dont 0 ratés. [Son carnet de leçons](carnet-ia.md) : 1 version(s).

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| NEXAi | -56.91 $ | -100.0 | liquidité retirée | 2 min |
| INFR | +5.01 $ | +15.6 | IA : P1 a atteint son stop-loss et il n'y a pas de signe de reprise proche, il est donc judicieux de vendre. | 7 min |
| SINCO | +5.28 $ | +25.5 | objectif de l'IA (+30 %) | 9 min |
| Freenet | -0.32 $ | -1.5 | IA : P1 a atteint son stop-loss et il n'y a pas de signe de reprise proche. | 6 min |
| WLCCC | -4.57 $ | -9.1 | stop-loss | 17 min |
| SINCO | +8.41 $ | +43.1 | objectif de l'IA (+50 %) | 5 min |

Relevés : 175, erreurs réseau : 47. Refus fréquents : liquidité, âge, arnaque probable, données manquantes, volume, presque personne ne vend.

Hypothèses : 1% de frais + 0.30 $ par ordre, glissement selon la liquidité, exécution au relevé suivant.
