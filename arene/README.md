# Arène memecoins (argent fictif)

Session terminée, 0.3 h simulées au total.

| Stratégie | Capital | Résultat | Trades | Gagnants | Sans les 3 meilleurs |
|---|---|---|---|---|---|
| **Sélective** | 106.05 $ | +6.1 % | 1 | 1 | - |
| **Indice** | 102.01 $ | +2.0 % | 4 | 1 | -3.69 $ |
| **Hasard** | 95.20 $ | -4.8 % | 4 | 0 | -2.61 $ |
| **Repli** | 94.44 $ | -5.6 % | 7 | 1 | -11.12 $ |
| **IA** | 91.13 $ | -8.9 % | 6 | 1 | -11.07 $ |

**Trop tôt pour conclure : 1 trades pour la stratégie la moins active, 200 minimum.** Une stratégie qui ne bat ni 0 % ni « Hasard » ne vaut rien.

## Que deviennent les coins notés ?

0 observations suivies au moins 30 minutes, achetées ou non. Avant frais.

| Groupe | Coins | Variation médiane à 30 min | En hausse |
|---|---|---|---|
| Indice 45 et plus | 0 | - | - |
| Indice sous 45 | 0 | - | - |
| Refusés par l'anti-arnaque | 0 | - | - |

## Indice

Achète les coins les mieux notés (la version d'avant, avec de plus grosses mises).

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| Freenet | -1.11 $ | -7.1 | fin de session | 3 min |
| TAPP | -0.39 $ | -2.6 | fin de session | 9 min |
| Pyon | +7.20 $ | +43.4 | fin de session | 10 min |
| ARRAKEEN | -3.69 $ | -24.2 | recul de 22 % depuis le plus haut | 7 min |

## Sélective

Exige un indice de 60 tenu pendant 3 relevés d'affilée, puis mise le maximum.

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| Pyon | +6.05 $ | +30.3 | fin de session | 9 min |

## Repli

Attend une baisse de 8 à 25 % après un sommet, puis achète au rebond.

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| Freenet | -0.95 $ | -8.6 | fin de session | 3 min |
| TAPP | -0.67 $ | -4.0 | fin de session | 8 min |
| Pyon | +7.18 $ | +43.4 | fin de session | 10 min |
| WLCCC | -2.62 $ | -15.4 | fin de session | 11 min |
| ARRAKEEN | -1.77 $ | -9.8 | fin de session | 14 min |
| FlyTrader | -3.99 $ | -22.4 | recul de 18 % depuis le plus haut | 13 min |
| GOAT | -2.74 $ | -20.0 | recul de 17 % depuis le plus haut | 5 min |

## Hasard

Témoin : quand « Indice » achète, tire au sort un coin sûr et mise autant.

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| GOAT | -1.00 $ | -6.7 | fin de session | 3 min |
| TAPP | -0.39 $ | -2.6 | fin de session | 9 min |
| ARRAKEEN | -0.81 $ | -4.8 | fin de session | 10 min |
| Freenet | -2.61 $ | -17.1 | recul de 12 % depuis le plus haut | 12 min |

## IA

Une IA (qwen2.5:7b) décide seule et réécrit ses règles tous les 5 trades.

Appels à l'IA cette session : 11, dont 0 ratés. [Son carnet de leçons](carnet-ia.md) : 0 version(s).

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| GOAT | -3.20 $ | -17.9 | fin de session | 5 min |
| Pyon | +5.52 $ | +30.6 | fin de session | 7 min |
| Freenet | -1.63 $ | -18.0 | fin de session | 10 min |
| FlyTrader | -1.69 $ | -18.1 | fin de session | 12 min |
| ARRAKEEN | -3.74 $ | -18.7 | fin de session | 17 min |
| WLCCC | -4.13 $ | -42.9 | stop-loss | 5 min |

Relevés : 54, erreurs réseau : 0. Refus fréquents : âge, liquidité, données manquantes, arnaque probable, volume, presque personne ne vend.

Hypothèses : 1% de frais + 0.30 $ par ordre, glissement selon la liquidité, exécution au relevé suivant.
