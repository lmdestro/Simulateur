# Arène memecoins (argent fictif)

Session en cours, 0.5 h simulées au total.

| Stratégie | Capital | Résultat | Trades | Gagnants | Sans les 3 meilleurs |
|---|---|---|---|---|---|
| **IA** | 107.78 $ | +7.8 % | 3 | 1 | - |
| **Sélective** | 100.00 $ | +0.0 % | 0 | 0 | - |
| **Repli** | 93.93 $ | -6.1 % | 1 | 0 | - |
| **Hasard** | 92.25 $ | -7.8 % | 2 | 0 | - |
| **Indice** | 91.97 $ | -8.0 % | 4 | 0 | -3.30 $ |

**Trop tôt pour conclure : 0 trades pour la stratégie la moins active, 200 minimum.** Une stratégie qui ne bat ni 0 % ni « Hasard » ne vaut rien.

## Indice

Achète les coins les mieux notés (la version d'avant, avec de plus grosses mises).

| En portefeuille | Mise | Variation |
|---|---|---|
| [Freenet](https://dexscreener.com/solana/3RU5s2zzUJ21oZ7JPqnJajcVUfkhcV6Tb7tiEvRWFyAx) | 16.31 $ | +9.5 % |
| [Pyon](https://dexscreener.com/solana/Ez1erCioiqdBX7bKF6QhbDv3NL24gtCjKeABCt3smu9m) | 14.29 $ | +4.2 % |

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| SolZ | -3.30 $ | -22.4 | stop-loss | 3 min |
| FlyTrader | -2.05 $ | -13.4 | recul de 17 % depuis le plus haut | 14 min |
| TAPP | -1.44 $ | -9.5 | essoufflement (santé 23) | 9 min |
| Scanny | -1.44 $ | -9.6 | recul de 13 % depuis le plus haut | 18 min |

## Sélective

Exige un indice de 60 tenu pendant 3 relevés d'affilée, puis mise le maximum.

## Repli

Attend une baisse de 8 à 25 % après un sommet, puis achète au rebond.

| En portefeuille | Mise | Variation |
|---|---|---|
| [Freenet](https://dexscreener.com/solana/3RU5s2zzUJ21oZ7JPqnJajcVUfkhcV6Tb7tiEvRWFyAx) | 18.00 $ | +13.2 % |
| [FlyTrader](https://dexscreener.com/solana/AjZjdVYBcEApSRwWNpDP9Qwa68KWcmjd21kDTk1BoQPz) | 17.93 $ | -14.0 % |
| [GOAT](https://dexscreener.com/solana/4vYMspirbk2BwbLPMQnJi5GaHQwX4gqBbWCLDfC9pZPP) | 17.34 $ | -8.4 % |

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| Pyon | -1.58 $ | -8.9 | recul de 31 % depuis le plus haut | 3 min |

## Hasard

Témoin : quand « Indice » achète, tire au sort un coin sûr et mise autant.

| En portefeuille | Mise | Variation |
|---|---|---|
| [ARRAKEEN](https://dexscreener.com/solana/DSsiYKmsC1Xz5m41iWPgBjeXs4f6EAdZZtAygsA7Csah) | 15.02 $ | +3.5 % |
| [Freenet](https://dexscreener.com/solana/3RU5s2zzUJ21oZ7JPqnJajcVUfkhcV6Tb7tiEvRWFyAx) | 15.34 $ | +15.9 % |
| [FlyTrader](https://dexscreener.com/solana/AjZjdVYBcEApSRwWNpDP9Qwa68KWcmjd21kDTk1BoQPz) | 15.31 $ | -7.6 % |
| [TAPP](https://dexscreener.com/solana/HQoce93WzqivuD65QCUzKJwTAoW1D1HeRWSSwqU4gBfN) | 14.36 $ | +1.2 % |

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| SolZ | -3.28 $ | -22.4 | stop-loss | 3 min |
| WLCCC | -2.70 $ | -16.7 | recul de 22 % depuis le plus haut | 6 min |

## IA

Une IA (qwen2.5:7b) avec carte blanche : mises, stops, objectifs, rythme et règles, elle décide de tout.

Appels à l'IA cette session : 5, dont 0 ratés. [Son carnet de leçons](carnet-ia.md) : 0 version(s).

| En portefeuille | Mise | Variation |
|---|---|---|
| [SINCO](https://dexscreener.com/solana/26sM1jhVsfWoaUBwuxEhxK4YLZY14QQeCYZG84UnMgfK) | 20.70 $ | +24.4 % |
| [INFR](https://dexscreener.com/solana/GVCyuyTtrVoy86J7UsQGo81Gf7Gibt7K5hzmMVxyvcSn) | 32.11 $ | +5.9 % |

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| Freenet | -0.32 $ | -1.5 | IA : P1 a atteint son stop-loss et il n'y a pas de signe de reprise proche. | 6 min |
| WLCCC | -4.57 $ | -9.1 | stop-loss | 17 min |
| SINCO | +8.41 $ | +43.1 | objectif de l'IA (+50 %) | 5 min |

Relevés : 85, erreurs réseau : 38. Refus fréquents : liquidité, âge, volume, données manquantes, arnaque probable, liquidité trop mince pour sa valeur.

Hypothèses : 1% de frais + 0.30 $ par ordre, glissement selon la liquidité, exécution au relevé suivant.
