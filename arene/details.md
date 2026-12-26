# Arène memecoins (argent fictif)

Session en cours, 0.4 h simulées au total.

| Stratégie | Capital | Résultat | Trades | Gagnants | Sans les 3 meilleurs |
|---|---|---|---|---|---|
| **IA** | 103.36 $ | +3.4 % | 3 | 1 | - |
| **Sélective** | 100.00 $ | +0.0 % | 0 | 0 | - |
| **Hasard** | 92.89 $ | -7.1 % | 1 | 0 | - |
| **Repli** | 92.44 $ | -7.6 % | 1 | 0 | - |
| **Indice** | 92.25 $ | -7.7 % | 0 | 0 | - |

**Trop tôt pour conclure : 0 trades pour la stratégie la moins active, 200 minimum.** Une stratégie qui ne bat ni 0 % ni « Hasard » ne vaut rien.

## Indice

Achète les coins les mieux notés (la version d'avant, avec de plus grosses mises).

| En portefeuille | Mise | Variation |
|---|---|---|
| [Scanny](https://dexscreener.com/solana/4ZYNT5Z7hDuauhiEvA7UH4ENk6aXXcLGDm9grd92Mysq) | 15.02 $ | -3.5 % |
| [FlyTrader](https://dexscreener.com/solana/AjZjdVYBcEApSRwWNpDP9Qwa68KWcmjd21kDTk1BoQPz) | 15.27 $ | -7.9 % |
| [Freenet](https://dexscreener.com/solana/3RU5s2zzUJ21oZ7JPqnJajcVUfkhcV6Tb7tiEvRWFyAx) | 16.31 $ | -1.3 % |
| [TAPP](https://dexscreener.com/solana/HQoce93WzqivuD65QCUzKJwTAoW1D1HeRWSSwqU4gBfN) | 15.22 $ | -2.4 % |
| [SolZ](https://dexscreener.com/solana/7NmdEvcugSoMPrps5ijNSJd9DFQj6EnnNSzE3ERGxY1x) | 14.72 $ | -6.1 % |

## Sélective

Exige un indice de 60 tenu pendant 3 relevés d'affilée, puis mise le maximum.

## Repli

Attend une baisse de 8 à 25 % après un sommet, puis achète au rebond.

| En portefeuille | Mise | Variation |
|---|---|---|
| [Freenet](https://dexscreener.com/solana/3RU5s2zzUJ21oZ7JPqnJajcVUfkhcV6Tb7tiEvRWFyAx) | 18.00 $ | +2.0 % |
| [FlyTrader](https://dexscreener.com/solana/AjZjdVYBcEApSRwWNpDP9Qwa68KWcmjd21kDTk1BoQPz) | 17.93 $ | -13.6 % |
| [GOAT](https://dexscreener.com/solana/4vYMspirbk2BwbLPMQnJi5GaHQwX4gqBbWCLDfC9pZPP) | 17.34 $ | -6.0 % |

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| Pyon | -1.58 $ | -8.9 | recul de 31 % depuis le plus haut | 3 min |

## Hasard

Témoin : quand « Indice » achète, tire au sort un coin sûr et mise autant.

| En portefeuille | Mise | Variation |
|---|---|---|
| [ARRAKEEN](https://dexscreener.com/solana/DSsiYKmsC1Xz5m41iWPgBjeXs4f6EAdZZtAygsA7Csah) | 15.02 $ | +3.8 % |
| [Freenet](https://dexscreener.com/solana/3RU5s2zzUJ21oZ7JPqnJajcVUfkhcV6Tb7tiEvRWFyAx) | 15.34 $ | +4.4 % |
| [FlyTrader](https://dexscreener.com/solana/AjZjdVYBcEApSRwWNpDP9Qwa68KWcmjd21kDTk1BoQPz) | 15.31 $ | -7.2 % |
| [SolZ](https://dexscreener.com/solana/7NmdEvcugSoMPrps5ijNSJd9DFQj6EnnNSzE3ERGxY1x) | 14.64 $ | -6.1 % |

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| WLCCC | -2.70 $ | -16.7 | recul de 22 % depuis le plus haut | 6 min |

## IA

Une IA (qwen2.5:7b) avec carte blanche : mises, stops, objectifs, rythme et règles, elle décide de tout.

Appels à l'IA cette session : 4, dont 0 ratés. [Son carnet de leçons](carnet-ia.md) : 0 version(s).

| En portefeuille | Mise | Variation |
|---|---|---|
| [SINCO](https://dexscreener.com/solana/26sM1jhVsfWoaUBwuxEhxK4YLZY14QQeCYZG84UnMgfK) | 20.70 $ | +4.6 % |

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| Freenet | -0.32 $ | -1.5 | IA : P1 a atteint son stop-loss et il n'y a pas de signe de reprise proche. | 6 min |
| WLCCC | -4.57 $ | -9.1 | stop-loss | 17 min |
| SINCO | +8.41 $ | +43.1 | objectif de l'IA (+50 %) | 5 min |

Relevés : 67, erreurs réseau : 31. Refus fréquents : liquidité, âge, volume, données manquantes, arnaque probable, liquidité trop mince pour sa valeur.

Hypothèses : 1% de frais + 0.30 $ par ordre, glissement selon la liquidité, exécution au relevé suivant.
