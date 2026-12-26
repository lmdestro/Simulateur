# Arène memecoins (argent fictif)

Session en cours, 0.2 h simulées au total.

| Stratégie | Capital | Résultat | Trades | Gagnants | Sans les 3 meilleurs |
|---|---|---|---|---|---|
| **Sélective** | 304.69 $ | +1.6 % | 0 | 0 | - |
| **Indice** | 295.28 $ | -1.6 % | 0 | 0 | - |
| **Repli** | 292.26 $ | -2.6 % | 0 | 0 | - |
| **Hasard** | 287.29 $ | -4.2 % | 1 | 0 | - |
| **IA** | 265.44 $ | -11.5 % | 1 | 0 | - |

**Trop tôt pour conclure : 0 trades pour la stratégie la moins active, 200 minimum.** Une stratégie qui ne bat ni 0 % ni « Hasard » ne vaut rien.

## Indice

Achète les coins les mieux notés (la version d'avant, avec de plus grosses mises).

| En portefeuille | Mise | Variation |
|---|---|---|
| [ZANT](https://dexscreener.com/solana/4sef85vCU9NE7NUF6UfbeuudwvLrGs6kUYXbpsb4Q3WF) | 47.15 $ | +33.3 % |
| [Freenet](https://dexscreener.com/solana/3RU5s2zzUJ21oZ7JPqnJajcVUfkhcV6Tb7tiEvRWFyAx) | 46.30 $ | -10.8 % |
| [Scanny](https://dexscreener.com/solana/4ZYNT5Z7hDuauhiEvA7UH4ENk6aXXcLGDm9grd92Mysq) | 46.88 $ | -7.0 % |
| [ARRAKEEN](https://dexscreener.com/solana/DSsiYKmsC1Xz5m41iWPgBjeXs4f6EAdZZtAygsA7Csah) | 46.65 $ | +4.0 % |
| [FRIED](https://dexscreener.com/solana/8XZX8XDwxURpbo8ZyGL2KURbsFbrR77WVM9jLyp6CWya) | 45.36 $ | -11.3 % |

## Sélective

Exige un indice de 60 tenu pendant 3 relevés d'affilée, puis mise le maximum.

| En portefeuille | Mise | Variation |
|---|---|---|
| [ZANT](https://dexscreener.com/solana/4sef85vCU9NE7NUF6UfbeuudwvLrGs6kUYXbpsb4Q3WF) | 60.00 $ | +11.5 % |

## Repli

Attend une baisse de 8 à 25 % après un sommet, puis achète au rebond.

| En portefeuille | Mise | Variation |
|---|---|---|
| [Pyon](https://dexscreener.com/solana/Ez1erCioiqdBX7bKF6QhbDv3NL24gtCjKeABCt3smu9m) | 54.00 $ | -3.1 % |
| [Scanny](https://dexscreener.com/solana/4ZYNT5Z7hDuauhiEvA7UH4ENk6aXXcLGDm9grd92Mysq) | 53.34 $ | -8.0 % |
| [ZANT](https://dexscreener.com/solana/4sef85vCU9NE7NUF6UfbeuudwvLrGs6kUYXbpsb4Q3WF) | 52.73 $ | +10.1 % |
| [ARRAKEEN](https://dexscreener.com/solana/DSsiYKmsC1Xz5m41iWPgBjeXs4f6EAdZZtAygsA7Csah) | 52.41 $ | +1.1 % |

## Hasard

Témoin : quand « Indice » achète, tire au sort un coin sûr et mise autant.

| En portefeuille | Mise | Variation |
|---|---|---|
| [ZANT](https://dexscreener.com/solana/4sef85vCU9NE7NUF6UfbeuudwvLrGs6kUYXbpsb4Q3WF) | 46.11 $ | +41.5 % |
| [Scanny](https://dexscreener.com/solana/4ZYNT5Z7hDuauhiEvA7UH4ENk6aXXcLGDm9grd92Mysq) | 45.31 $ | -7.0 % |
| [Freenet](https://dexscreener.com/solana/3RU5s2zzUJ21oZ7JPqnJajcVUfkhcV6Tb7tiEvRWFyAx) | 45.16 $ | -9.0 % |
| [BLASTED](https://dexscreener.com/solana/E6eoUTtQqCmokUg7wh7yXjaTCRBovhdUg8YhsM2cFidQ) | 43.52 $ | -3.7 % |

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| FRIED | -15.76 $ | -33.4 | stop-loss | 5 min |

## IA

Une IA (qwen2.5:7b) avec carte blanche : mises, stops, objectifs, rythme et règles, elle décide de tout.

Appels à l'IA cette session : 2, dont 0 ratés. [Son carnet de leçons](carnet-ia.md) : 1 version(s).

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| ZANT | -34.56 $ | -15.4 | stop-loss | 3 min |

Relevés : 37, erreurs réseau : 0. Refus fréquents : âge, liquidité, volume, données manquantes, presque personne ne vend, liquidité trop mince pour sa valeur.

Hypothèses : 1% de frais + 0.30 $ par ordre, glissement selon la liquidité, exécution au relevé suivant.
