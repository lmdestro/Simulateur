# Arène memecoins (argent fictif)

Session en cours, 0.4 h simulées au total.

| Stratégie | Capital | Résultat | Trades | Gagnants | Sans les 3 meilleurs |
|---|---|---|---|---|---|
| **IA** | 322.65 $ | +7.5 % | 2 | 1 | - |
| **Sélective** | 321.33 $ | +7.1 % | 0 | 0 | - |
| **Repli** | 293.84 $ | -2.1 % | 2 | 0 | - |
| **Indice** | 289.78 $ | -3.4 % | 3 | 0 | - |
| **Hasard** | 285.87 $ | -4.7 % | 4 | 0 | -15.76 $ |

**Trop tôt pour conclure : 0 trades pour la stratégie la moins active, 200 minimum.** Une stratégie qui ne bat ni 0 % ni « Hasard » ne vaut rien.

## Indice

Achète les coins les mieux notés (la version d'avant, avec de plus grosses mises).

| En portefeuille | Mise | Variation |
|---|---|---|
| [ZANT](https://dexscreener.com/solana/4sef85vCU9NE7NUF6UfbeuudwvLrGs6kUYXbpsb4Q3WF) | 47.15 $ | +67.5 % |
| [ARRAKEEN](https://dexscreener.com/solana/DSsiYKmsC1Xz5m41iWPgBjeXs4f6EAdZZtAygsA7Csah) | 46.65 $ | +3.5 % |
| [BLASTED](https://dexscreener.com/solana/E6eoUTtQqCmokUg7wh7yXjaTCRBovhdUg8YhsM2cFidQ) | 43.57 $ | -14.8 % |

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| FRIED | -16.91 $ | -37.3 | stop-loss | 3 min |
| Scanny | -6.71 $ | -14.3 | recul de 13 % depuis le plus haut | 8 min |
| Freenet | -7.74 $ | -16.7 | recul de 15 % depuis le plus haut | 11 min |

## Sélective

Exige un indice de 60 tenu pendant 3 relevés d'affilée, puis mise le maximum.

| En portefeuille | Mise | Variation |
|---|---|---|
| [ZANT](https://dexscreener.com/solana/4sef85vCU9NE7NUF6UfbeuudwvLrGs6kUYXbpsb4Q3WF) | 60.00 $ | +40.1 % |

## Repli

Attend une baisse de 8 à 25 % après un sommet, puis achète au rebond.

| En portefeuille | Mise | Variation |
|---|---|---|
| [Pyon](https://dexscreener.com/solana/Ez1erCioiqdBX7bKF6QhbDv3NL24gtCjKeABCt3smu9m) | 54.00 $ | -4.7 % |
| [ZANT](https://dexscreener.com/solana/4sef85vCU9NE7NUF6UfbeuudwvLrGs6kUYXbpsb4Q3WF) | 52.73 $ | +38.3 % |
| [ARRAKEEN](https://dexscreener.com/solana/DSsiYKmsC1Xz5m41iWPgBjeXs4f6EAdZZtAygsA7Csah) | 52.41 $ | +0.6 % |
| [BLASTED](https://dexscreener.com/solana/E6eoUTtQqCmokUg7wh7yXjaTCRBovhdUg8YhsM2cFidQ) | 53.60 $ | +1.1 % |

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| Freenet | -8.23 $ | -16.1 | recul de 13 % depuis le plus haut | 6 min |
| Scanny | -8.10 $ | -15.2 | recul de 13 % depuis le plus haut | 8 min |

## Hasard

Témoin : quand « Indice » achète, tire au sort un coin sûr et mise autant.

| En portefeuille | Mise | Variation |
|---|---|---|
| [ZANT](https://dexscreener.com/solana/4sef85vCU9NE7NUF6UfbeuudwvLrGs6kUYXbpsb4Q3WF) | 46.11 $ | +77.8 % |
| [ARRAKEEN](https://dexscreener.com/solana/DSsiYKmsC1Xz5m41iWPgBjeXs4f6EAdZZtAygsA7Csah) | 42.29 $ | -4.2 % |

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| Freenet | -8.33 $ | -18.4 | recul de 15 % depuis le plus haut | 13 min |
| BLASTED | -13.45 $ | -30.9 | stop-loss | 4 min |
| Scanny | -6.50 $ | -14.3 | recul de 13 % depuis le plus haut | 8 min |
| FRIED | -15.76 $ | -33.4 | stop-loss | 5 min |

## IA

Une IA (qwen2.5:7b) avec carte blanche : mises, stops, objectifs, rythme et règles, elle décide de tout.

Appels à l'IA cette session : 5, dont 0 ratés. [Son carnet de leçons](carnet-ia.md) : 2 version(s).

| En portefeuille | Mise | Variation |
|---|---|---|
| [TELEPAD](https://dexscreener.com/solana/dFvCoh4wVhFn4srKEkwSatfzMCnffyypTVPWP26pqio) | 251.49 $ | +0.9 % |

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| HIGHER | +69.88 $ | +35.1 | objectif de l'IA (+40 %) | 7 min |
| ZANT | -34.56 $ | -15.4 | stop-loss | 3 min |

Relevés : 79, erreurs réseau : 0. Refus fréquents : liquidité, âge, données manquantes, volume, presque personne ne vend, arnaque probable.

Hypothèses : 1% de frais + 0.30 $ par ordre, glissement selon la liquidité, exécution au relevé suivant.
