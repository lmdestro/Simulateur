# Arène memecoins (argent fictif)

Session en cours, 0.4 h simulées au total.

| Stratégie | Capital | Résultat | Trades | Gagnants | Sans les 3 meilleurs |
|---|---|---|---|---|---|
| **IA** | 106.07 $ | +6.1 % | 3 | 1 | - |
| **Sélective** | 100.00 $ | +0.0 % | 0 | 0 | - |
| **Repli** | 93.37 $ | -6.6 % | 1 | 0 | - |
| **Hasard** | 91.66 $ | -8.3 % | 2 | 0 | - |
| **Indice** | 91.53 $ | -8.5 % | 4 | 0 | -3.30 $ |

**Trop tôt pour conclure : 0 trades pour la stratégie la moins active, 200 minimum.** Une stratégie qui ne bat ni 0 % ni « Hasard » ne vaut rien.

## Indice

Achète les coins les mieux notés (la version d'avant, avec de plus grosses mises).

| En portefeuille | Mise | Variation |
|---|---|---|
| [Freenet](https://dexscreener.com/solana/3RU5s2zzUJ21oZ7JPqnJajcVUfkhcV6Tb7tiEvRWFyAx) | 16.31 $ | +9.0 % |
| [Pyon](https://dexscreener.com/solana/Ez1erCioiqdBX7bKF6QhbDv3NL24gtCjKeABCt3smu9m) | 14.29 $ | +1.6 % |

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
| [Freenet](https://dexscreener.com/solana/3RU5s2zzUJ21oZ7JPqnJajcVUfkhcV6Tb7tiEvRWFyAx) | 18.00 $ | +12.6 % |
| [FlyTrader](https://dexscreener.com/solana/AjZjdVYBcEApSRwWNpDP9Qwa68KWcmjd21kDTk1BoQPz) | 17.93 $ | -16.8 % |
| [GOAT](https://dexscreener.com/solana/4vYMspirbk2BwbLPMQnJi5GaHQwX4gqBbWCLDfC9pZPP) | 17.34 $ | -8.3 % |

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| Pyon | -1.58 $ | -8.9 | recul de 31 % depuis le plus haut | 3 min |

## Hasard

Témoin : quand « Indice » achète, tire au sort un coin sûr et mise autant.

| En portefeuille | Mise | Variation |
|---|---|---|
| [ARRAKEEN](https://dexscreener.com/solana/DSsiYKmsC1Xz5m41iWPgBjeXs4f6EAdZZtAygsA7Csah) | 15.02 $ | +4.7 % |
| [Freenet](https://dexscreener.com/solana/3RU5s2zzUJ21oZ7JPqnJajcVUfkhcV6Tb7tiEvRWFyAx) | 15.34 $ | +15.3 % |
| [FlyTrader](https://dexscreener.com/solana/AjZjdVYBcEApSRwWNpDP9Qwa68KWcmjd21kDTk1BoQPz) | 15.31 $ | -10.6 % |
| [TAPP](https://dexscreener.com/solana/HQoce93WzqivuD65QCUzKJwTAoW1D1HeRWSSwqU4gBfN) | 14.36 $ | -0.5 % |

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| SolZ | -3.28 $ | -22.4 | stop-loss | 3 min |
| WLCCC | -2.70 $ | -16.7 | recul de 22 % depuis le plus haut | 6 min |

## IA

Une IA (qwen2.5:7b) avec carte blanche : mises, stops, objectifs, rythme et règles, elle décide de tout.

Appels à l'IA cette session : 5, dont 0 ratés. [Son carnet de leçons](carnet-ia.md) : 0 version(s).

| En portefeuille | Mise | Variation |
|---|---|---|
| [SINCO](https://dexscreener.com/solana/26sM1jhVsfWoaUBwuxEhxK4YLZY14QQeCYZG84UnMgfK) | 20.70 $ | +18.2 % |

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| Freenet | -0.32 $ | -1.5 | IA : P1 a atteint son stop-loss et il n'y a pas de signe de reprise proche. | 6 min |
| WLCCC | -4.57 $ | -9.1 | stop-loss | 17 min |
| SINCO | +8.41 $ | +43.1 | objectif de l'IA (+50 %) | 5 min |

Relevés : 79, erreurs réseau : 34. Refus fréquents : liquidité, âge, volume, données manquantes, arnaque probable, liquidité trop mince pour sa valeur.

Hypothèses : 1% de frais + 0.30 $ par ordre, glissement selon la liquidité, exécution au relevé suivant.
