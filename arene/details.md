# Arène memecoins (argent fictif)

Session en cours, 0.5 h simulées au total.

| Stratégie | Capital | Résultat | Trades | Gagnants | Sans les 3 meilleurs |
|---|---|---|---|---|---|
| **Sélective** | 330.15 $ | +10.1 % | 0 | 0 | - |
| **Hasard** | 294.84 $ | -1.7 % | 4 | 0 | -15.76 $ |
| **IA** | 293.44 $ | -2.2 % | 3 | 1 | - |
| **Indice** | 286.89 $ | -4.4 % | 3 | 0 | - |
| **Repli** | 284.38 $ | -5.2 % | 3 | 0 | - |

**Trop tôt pour conclure : 0 trades pour la stratégie la moins active, 200 minimum.** Une stratégie qui ne bat ni 0 % ni « Hasard » ne vaut rien.

## Indice

Achète les coins les mieux notés (la version d'avant, avec de plus grosses mises).

| En portefeuille | Mise | Variation |
|---|---|---|
| [ZANT](https://dexscreener.com/solana/4sef85vCU9NE7NUF6UfbeuudwvLrGs6kUYXbpsb4Q3WF) | 47.15 $ | +85.6 % |
| [ARRAKEEN](https://dexscreener.com/solana/DSsiYKmsC1Xz5m41iWPgBjeXs4f6EAdZZtAygsA7Csah) | 46.65 $ | +4.5 % |
| [BLASTED](https://dexscreener.com/solana/E6eoUTtQqCmokUg7wh7yXjaTCRBovhdUg8YhsM2cFidQ) | 43.57 $ | -42.4 % |

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| FRIED | -16.91 $ | -37.3 | stop-loss | 3 min |
| Scanny | -6.71 $ | -14.3 | recul de 13 % depuis le plus haut | 8 min |
| Freenet | -7.74 $ | -16.7 | recul de 15 % depuis le plus haut | 11 min |

## Sélective

Exige un indice de 60 tenu pendant 3 relevés d'affilée, puis mise le maximum.

| En portefeuille | Mise | Variation |
|---|---|---|
| [ZANT](https://dexscreener.com/solana/4sef85vCU9NE7NUF6UfbeuudwvLrGs6kUYXbpsb4Q3WF) | 60.00 $ | +55.2 % |

## Repli

Attend une baisse de 8 à 25 % après un sommet, puis achète au rebond.

| En portefeuille | Mise | Variation |
|---|---|---|
| [ZANT](https://dexscreener.com/solana/4sef85vCU9NE7NUF6UfbeuudwvLrGs6kUYXbpsb4Q3WF) | 52.73 $ | +53.3 % |
| [ARRAKEEN](https://dexscreener.com/solana/DSsiYKmsC1Xz5m41iWPgBjeXs4f6EAdZZtAygsA7Csah) | 52.41 $ | +1.6 % |
| [BLASTED](https://dexscreener.com/solana/E6eoUTtQqCmokUg7wh7yXjaTCRBovhdUg8YhsM2cFidQ) | 53.60 $ | -31.7 % |

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| Pyon | -5.24 $ | -9.7 | recul de 6 % depuis le plus haut | 23 min |
| Freenet | -8.23 $ | -16.1 | recul de 13 % depuis le plus haut | 6 min |
| Scanny | -8.10 $ | -15.2 | recul de 13 % depuis le plus haut | 8 min |

## Hasard

Témoin : quand « Indice » achète, tire au sort un coin sûr et mise autant.

| En portefeuille | Mise | Variation |
|---|---|---|
| [ZANT](https://dexscreener.com/solana/4sef85vCU9NE7NUF6UfbeuudwvLrGs6kUYXbpsb4Q3WF) | 46.11 $ | +97.1 % |
| [ARRAKEEN](https://dexscreener.com/solana/DSsiYKmsC1Xz5m41iWPgBjeXs4f6EAdZZtAygsA7Csah) | 42.29 $ | -3.3 % |

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| Freenet | -8.33 $ | -18.4 | recul de 15 % depuis le plus haut | 13 min |
| BLASTED | -13.45 $ | -30.9 | stop-loss | 4 min |
| Scanny | -6.50 $ | -14.3 | recul de 13 % depuis le plus haut | 8 min |
| FRIED | -15.76 $ | -33.4 | stop-loss | 5 min |

## IA

Une IA (qwen2.5:7b) avec carte blanche : mises, stops, objectifs, rythme et règles, elle décide de tout.

Appels à l'IA cette session : 6, dont 0 ratés. [Son carnet de leçons](carnet-ia.md) : 2 version(s).

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| TELEPAD | -41.88 $ | -16.7 | stop-loss | 3 min |
| HIGHER | +69.88 $ | +35.1 | objectif de l'IA (+40 %) | 7 min |
| ZANT | -34.56 $ | -15.4 | stop-loss | 3 min |

Relevés : 91, erreurs réseau : 0. Refus fréquents : liquidité, âge, données manquantes, volume, presque personne ne vend, arnaque probable.

Hypothèses : 1% de frais + 0.30 $ par ordre, glissement selon la liquidité, exécution au relevé suivant.
