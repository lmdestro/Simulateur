# Arène memecoins (argent fictif)

Session en cours, 0.7 h simulées au total.

| Stratégie | Capital | Résultat | Trades | Gagnants | Sans les 3 meilleurs |
|---|---|---|---|---|---|
| **Sélective** | 304.20 $ | +1.4 % | 0 | 0 | - |
| **Hasard** | 283.48 $ | -5.5 % | 4 | 0 | -15.76 $ |
| **Indice** | 275.83 $ | -8.1 % | 4 | 0 | -19.63 $ |
| **Repli** | 274.06 $ | -8.6 % | 4 | 0 | -18.55 $ |
| **IA** | 266.41 $ | -11.2 % | 4 | 1 | -41.88 $ |

**Trop tôt pour conclure : 0 trades pour la stratégie la moins active, 200 minimum.** Une stratégie qui ne bat ni 0 % ni « Hasard » ne vaut rien.

## Indice

Achète les coins les mieux notés (la version d'avant, avec de plus grosses mises).

| En portefeuille | Mise | Variation |
|---|---|---|
| [ZANT](https://dexscreener.com/solana/4sef85vCU9NE7NUF6UfbeuudwvLrGs6kUYXbpsb4Q3WF) | 47.15 $ | +62.7 % |
| [ARRAKEEN](https://dexscreener.com/solana/DSsiYKmsC1Xz5m41iWPgBjeXs4f6EAdZZtAygsA7Csah) | 46.65 $ | +3.2 % |

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| BLASTED | -19.63 $ | -45.0 | stop-loss | 14 min |
| FRIED | -16.91 $ | -37.3 | stop-loss | 3 min |
| Scanny | -6.71 $ | -14.3 | recul de 13 % depuis le plus haut | 8 min |
| Freenet | -7.74 $ | -16.7 | recul de 15 % depuis le plus haut | 11 min |

## Sélective

Exige un indice de 60 tenu pendant 3 relevés d'affilée, puis mise le maximum.

| En portefeuille | Mise | Variation |
|---|---|---|
| [ZANT](https://dexscreener.com/solana/4sef85vCU9NE7NUF6UfbeuudwvLrGs6kUYXbpsb4Q3WF) | 60.00 $ | +36.1 % |
| [FRIED](https://dexscreener.com/solana/8XZX8XDwxURpbo8ZyGL2KURbsFbrR77WVM9jLyp6CWya) | 64.08 $ | -20.0 % |

## Repli

Attend une baisse de 8 à 25 % après un sommet, puis achète au rebond.

| En portefeuille | Mise | Variation |
|---|---|---|
| [ZANT](https://dexscreener.com/solana/4sef85vCU9NE7NUF6UfbeuudwvLrGs6kUYXbpsb4Q3WF) | 52.73 $ | +34.4 % |
| [ARRAKEEN](https://dexscreener.com/solana/DSsiYKmsC1Xz5m41iWPgBjeXs4f6EAdZZtAygsA7Csah) | 52.41 $ | +0.3 % |

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| BLASTED | -18.55 $ | -34.6 | stop-loss | 7 min |
| Pyon | -5.24 $ | -9.7 | recul de 6 % depuis le plus haut | 23 min |
| Freenet | -8.23 $ | -16.1 | recul de 13 % depuis le plus haut | 6 min |
| Scanny | -8.10 $ | -15.2 | recul de 13 % depuis le plus haut | 8 min |

## Hasard

Témoin : quand « Indice » achète, tire au sort un coin sûr et mise autant.

| En portefeuille | Mise | Variation |
|---|---|---|
| [ZANT](https://dexscreener.com/solana/4sef85vCU9NE7NUF6UfbeuudwvLrGs6kUYXbpsb4Q3WF) | 46.11 $ | +72.8 % |
| [ARRAKEEN](https://dexscreener.com/solana/DSsiYKmsC1Xz5m41iWPgBjeXs4f6EAdZZtAygsA7Csah) | 42.29 $ | -4.5 % |

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| Freenet | -8.33 $ | -18.4 | recul de 15 % depuis le plus haut | 13 min |
| BLASTED | -13.45 $ | -30.9 | stop-loss | 4 min |
| Scanny | -6.50 $ | -14.3 | recul de 13 % depuis le plus haut | 8 min |
| FRIED | -15.76 $ | -33.4 | stop-loss | 5 min |

## IA

Une IA (qwen2.5:7b) avec carte blanche : mises, stops, objectifs, rythme et règles, elle décide de tout.

Appels à l'IA cette session : 9, dont 0 ratés. [Son carnet de leçons](carnet-ia.md) : 3 version(s).

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| TELEPAD | -27.03 $ | -12.3 | stop-loss | 1 min |
| TELEPAD | -41.88 $ | -16.7 | stop-loss | 3 min |
| HIGHER | +69.88 $ | +35.1 | objectif de l'IA (+40 %) | 7 min |
| ZANT | -34.56 $ | -15.4 | stop-loss | 3 min |

Relevés : 127, erreurs réseau : 0. Refus fréquents : liquidité, âge, données manquantes, presque personne ne vend, volume, arnaque probable.

Hypothèses : 1% de frais + 0.30 $ par ordre, glissement selon la liquidité, exécution au relevé suivant.
