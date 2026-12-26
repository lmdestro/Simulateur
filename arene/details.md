# Arène memecoins (argent fictif)

Session en cours, 0.3 h simulées au total.

| Stratégie | Capital | Résultat | Trades | Gagnants | Sans les 3 meilleurs |
|---|---|---|---|---|---|
| **Sélective** | 318.41 $ | +6.1 % | 0 | 0 | - |
| **Repli** | 299.77 $ | -0.1 % | 1 | 0 | - |
| **Indice** | 289.18 $ | -3.6 % | 3 | 0 | - |
| **Hasard** | 286.47 $ | -4.5 % | 3 | 0 | - |
| **IA** | 267.87 $ | -10.7 % | 1 | 0 | - |

**Trop tôt pour conclure : 0 trades pour la stratégie la moins active, 200 minimum.** Une stratégie qui ne bat ni 0 % ni « Hasard » ne vaut rien.

## Indice

Achète les coins les mieux notés (la version d'avant, avec de plus grosses mises).

| En portefeuille | Mise | Variation |
|---|---|---|
| [ZANT](https://dexscreener.com/solana/4sef85vCU9NE7NUF6UfbeuudwvLrGs6kUYXbpsb4Q3WF) | 47.15 $ | +61.5 % |
| [ARRAKEEN](https://dexscreener.com/solana/DSsiYKmsC1Xz5m41iWPgBjeXs4f6EAdZZtAygsA7Csah) | 46.65 $ | +5.9 % |
| [BLASTED](https://dexscreener.com/solana/E6eoUTtQqCmokUg7wh7yXjaTCRBovhdUg8YhsM2cFidQ) | 43.57 $ | -12.2 % |

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| FRIED | -16.91 $ | -37.3 | stop-loss | 3 min |
| Scanny | -6.71 $ | -14.3 | recul de 13 % depuis le plus haut | 8 min |
| Freenet | -7.74 $ | -16.7 | recul de 15 % depuis le plus haut | 11 min |

## Sélective

Exige un indice de 60 tenu pendant 3 relevés d'affilée, puis mise le maximum.

| En portefeuille | Mise | Variation |
|---|---|---|
| [ZANT](https://dexscreener.com/solana/4sef85vCU9NE7NUF6UfbeuudwvLrGs6kUYXbpsb4Q3WF) | 60.00 $ | +35.0 % |

## Repli

Attend une baisse de 8 à 25 % après un sommet, puis achète au rebond.

| En portefeuille | Mise | Variation |
|---|---|---|
| [Pyon](https://dexscreener.com/solana/Ez1erCioiqdBX7bKF6QhbDv3NL24gtCjKeABCt3smu9m) | 54.00 $ | -3.7 % |
| [ZANT](https://dexscreener.com/solana/4sef85vCU9NE7NUF6UfbeuudwvLrGs6kUYXbpsb4Q3WF) | 52.73 $ | +33.4 % |
| [ARRAKEEN](https://dexscreener.com/solana/DSsiYKmsC1Xz5m41iWPgBjeXs4f6EAdZZtAygsA7Csah) | 52.41 $ | +2.9 % |
| [Freenet](https://dexscreener.com/solana/3RU5s2zzUJ21oZ7JPqnJajcVUfkhcV6Tb7tiEvRWFyAx) | 51.19 $ | -2.2 % |

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| Scanny | -8.10 $ | -15.2 | recul de 13 % depuis le plus haut | 8 min |

## Hasard

Témoin : quand « Indice » achète, tire au sort un coin sûr et mise autant.

| En portefeuille | Mise | Variation |
|---|---|---|
| [ZANT](https://dexscreener.com/solana/4sef85vCU9NE7NUF6UfbeuudwvLrGs6kUYXbpsb4Q3WF) | 46.11 $ | +71.5 % |
| [Freenet](https://dexscreener.com/solana/3RU5s2zzUJ21oZ7JPqnJajcVUfkhcV6Tb7tiEvRWFyAx) | 45.16 $ | -9.1 % |
| [ARRAKEEN](https://dexscreener.com/solana/DSsiYKmsC1Xz5m41iWPgBjeXs4f6EAdZZtAygsA7Csah) | 42.29 $ | -2.0 % |

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| BLASTED | -13.45 $ | -30.9 | stop-loss | 4 min |
| Scanny | -6.50 $ | -14.3 | recul de 13 % depuis le plus haut | 8 min |
| FRIED | -15.76 $ | -33.4 | stop-loss | 5 min |

## IA

Une IA (qwen2.5:7b) avec carte blanche : mises, stops, objectifs, rythme et règles, elle décide de tout.

Appels à l'IA cette session : 4, dont 0 ratés. [Son carnet de leçons](carnet-ia.md) : 2 version(s).

| En portefeuille | Mise | Variation |
|---|---|---|
| [HIGHER](https://dexscreener.com/solana/G25sfmo3F9wdseVC2WKHaWdnvQvzZ2esquqdEkDZj3MK) | 199.08 $ | +5.7 % |

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| ZANT | -34.56 $ | -15.4 | stop-loss | 3 min |

Relevés : 55, erreurs réseau : 0. Refus fréquents : âge, liquidité, données manquantes, volume, presque personne ne vend, liquidité trop mince pour sa valeur.

Hypothèses : 1% de frais + 0.30 $ par ordre, glissement selon la liquidité, exécution au relevé suivant.
