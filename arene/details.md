# Arène memecoins (argent fictif)

Session en cours, 0.2 h simulées au total.

| Stratégie | Capital | Résultat | Trades | Gagnants | Sans les 3 meilleurs |
|---|---|---|---|---|---|
| **Indice** | 305.59 $ | +1.9 % | 0 | 0 | - |
| **Sélective** | 304.99 $ | +1.7 % | 0 | 0 | - |
| **Hasard** | 293.88 $ | -2.0 % | 1 | 0 | - |
| **Repli** | 290.94 $ | -3.0 % | 0 | 0 | - |
| **IA** | 288.85 $ | -3.7 % | 0 | 0 | - |

**Trop tôt pour conclure : 0 trades pour la stratégie la moins active, 200 minimum.** Une stratégie qui ne bat ni 0 % ni « Hasard » ne vaut rien.

## Indice

Achète les coins les mieux notés (la version d'avant, avec de plus grosses mises).

| En portefeuille | Mise | Variation |
|---|---|---|
| [ZANT](https://dexscreener.com/solana/4sef85vCU9NE7NUF6UfbeuudwvLrGs6kUYXbpsb4Q3WF) | 47.15 $ | +33.9 % |
| [Freenet](https://dexscreener.com/solana/3RU5s2zzUJ21oZ7JPqnJajcVUfkhcV6Tb7tiEvRWFyAx) | 46.30 $ | -1.8 % |
| [Scanny](https://dexscreener.com/solana/4ZYNT5Z7hDuauhiEvA7UH4ENk6aXXcLGDm9grd92Mysq) | 46.88 $ | -9.3 % |
| [ARRAKEEN](https://dexscreener.com/solana/DSsiYKmsC1Xz5m41iWPgBjeXs4f6EAdZZtAygsA7Csah) | 46.65 $ | +4.6 % |

## Sélective

Exige un indice de 60 tenu pendant 3 relevés d'affilée, puis mise le maximum.

| En portefeuille | Mise | Variation |
|---|---|---|
| [ZANT](https://dexscreener.com/solana/4sef85vCU9NE7NUF6UfbeuudwvLrGs6kUYXbpsb4Q3WF) | 60.00 $ | +12.0 % |

## Repli

Attend une baisse de 8 à 25 % après un sommet, puis achète au rebond.

| En portefeuille | Mise | Variation |
|---|---|---|
| [Pyon](https://dexscreener.com/solana/Ez1erCioiqdBX7bKF6QhbDv3NL24gtCjKeABCt3smu9m) | 54.00 $ | -4.4 % |
| [Scanny](https://dexscreener.com/solana/4ZYNT5Z7hDuauhiEvA7UH4ENk6aXXcLGDm9grd92Mysq) | 53.34 $ | -10.3 % |
| [ZANT](https://dexscreener.com/solana/4sef85vCU9NE7NUF6UfbeuudwvLrGs6kUYXbpsb4Q3WF) | 52.73 $ | +10.6 % |
| [ARRAKEEN](https://dexscreener.com/solana/DSsiYKmsC1Xz5m41iWPgBjeXs4f6EAdZZtAygsA7Csah) | 52.41 $ | +1.6 % |

## Hasard

Témoin : quand « Indice » achète, tire au sort un coin sûr et mise autant.

| En portefeuille | Mise | Variation |
|---|---|---|
| [ZANT](https://dexscreener.com/solana/4sef85vCU9NE7NUF6UfbeuudwvLrGs6kUYXbpsb4Q3WF) | 46.11 $ | +42.2 % |
| [Scanny](https://dexscreener.com/solana/4ZYNT5Z7hDuauhiEvA7UH4ENk6aXXcLGDm9grd92Mysq) | 45.31 $ | -9.3 % |
| [Freenet](https://dexscreener.com/solana/3RU5s2zzUJ21oZ7JPqnJajcVUfkhcV6Tb7tiEvRWFyAx) | 45.16 $ | +0.2 % |

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| FRIED | -15.76 $ | -33.4 | stop-loss | 5 min |

## IA

Une IA (qwen2.5:7b) avec carte blanche : mises, stops, objectifs, rythme et règles, elle décide de tout.

Appels à l'IA cette session : 2, dont 0 ratés. [Son carnet de leçons](carnet-ia.md) : 1 version(s).

| En portefeuille | Mise | Variation |
|---|---|---|
| [ZANT](https://dexscreener.com/solana/4sef85vCU9NE7NUF6UfbeuudwvLrGs6kUYXbpsb4Q3WF) | 225.00 $ | -1.5 % |

Relevés : 31, erreurs réseau : 0. Refus fréquents : âge, liquidité, volume, données manquantes, liquidité trop mince pour sa valeur, presque personne ne vend.

Hypothèses : 1% de frais + 0.30 $ par ordre, glissement selon la liquidité, exécution au relevé suivant.
