# Arène memecoins (argent fictif)

Session terminée, 1.1 h simulées au total.

| Stratégie | Capital | Résultat | Trades | Gagnants | Sans les 3 meilleurs |
|---|---|---|---|---|---|
| **Repli** | 87.71 $ | -12.3 % | 4 | 0 | -4.45 $ |
| **Hasard** | 80.69 $ | -19.3 % | 8 | 1 | -26.75 $ |
| **Sélective** | 78.30 $ | -21.7 % | 2 | 0 | - |
| **Indice** | 68.93 $ | -31.1 % | 8 | 0 | -26.14 $ |
| **IA** | 56.59 $ | -43.4 % | 7 | 3 | -62.11 $ |

**Trop tôt pour conclure : 2 trades pour la stratégie la moins active, 200 minimum.** Une stratégie qui ne bat ni 0 % ni « Hasard » ne vaut rien.

## Que deviennent les coins notés ?

21 observations suivies au moins 30 minutes, achetées ou non. Avant frais.

| Groupe | Coins | Variation médiane à 30 min | En hausse |
|---|---|---|---|
| Indice 45 et plus | 1 | -78.5 % | 0% |
| Indice sous 45 | 12 | -4.0 % | 33% |
| Refusés par l'anti-arnaque | 8 | -100.0 % | 25% |

## Indice

Achète les coins les mieux notés (la version d'avant, avec de plus grosses mises).

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| BTC3 | -13.61 $ | -100.0 | stop-loss | 1 min |
| GOAT | -4.27 $ | -32.4 | stop-loss | 4 min |
| Pyon | -2.55 $ | -17.8 | recul de 17 % depuis le plus haut | 9 min |
| Freenet | -2.41 $ | -14.8 | recul de 17 % depuis le plus haut | 19 min |
| SolZ | -3.30 $ | -22.4 | stop-loss | 3 min |
| FlyTrader | -2.05 $ | -13.4 | recul de 17 % depuis le plus haut | 14 min |
| TAPP | -1.44 $ | -9.5 | essoufflement (santé 23) | 9 min |
| Scanny | -1.44 $ | -9.6 | recul de 13 % depuis le plus haut | 18 min |

## Sélective

Exige un indice de 60 tenu pendant 3 relevés d'affilée, puis mise le maximum.

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| GOAT | -1.34 $ | -6.7 | recul de 12 % depuis le plus haut | 17 min |
| BTC3 | -20.36 $ | -100.0 | stop-loss | 1 min |

## Repli

Attend une baisse de 8 à 25 % après un sommet, puis achète au rebond.

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| Freenet | -3.14 $ | -17.5 | recul de 23 % depuis le plus haut | 32 min |
| GOAT | -3.12 $ | -18.0 | recul de 13 % depuis le plus haut | 14 min |
| FlyTrader | -4.45 $ | -24.8 | recul de 20 % depuis le plus haut | 17 min |
| Pyon | -1.58 $ | -8.9 | recul de 31 % depuis le plus haut | 3 min |

## Hasard

Témoin : quand « Indice » achète, tire au sort un coin sûr et mise autant.

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| Pyon | +10.40 $ | +78.2 | fin de session | 26 min |
| BTC3 | -15.32 $ | -100.0 | stop-loss | 1 min |
| TAPP | -2.19 $ | -15.2 | recul de 11 % depuis le plus haut | 18 min |
| Freenet | -2.45 $ | -16.0 | recul de 23 % depuis le plus haut | 30 min |
| FlyTrader | -3.00 $ | -19.6 | recul de 20 % depuis le plus haut | 15 min |
| ARRAKEEN | -0.76 $ | -5.1 | recul de 5 % depuis le plus haut | 25 min |
| SolZ | -3.28 $ | -22.4 | stop-loss | 3 min |
| WLCCC | -2.70 $ | -16.7 | recul de 22 % depuis le plus haut | 6 min |

## IA

Une IA (qwen2.5:7b) avec carte blanche : mises, stops, objectifs, rythme et règles, elle décide de tout.

Appels à l'IA cette session : 11, dont 0 ratés. [Son carnet de leçons](carnet-ia.md) : 1 version(s).

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| FCR | -0.31 $ | -1.1 | fin de session | 4 min |
| NEXAi | -56.91 $ | -100.0 | liquidité retirée | 2 min |
| INFR | +5.01 $ | +15.6 | IA : P1 a atteint son stop-loss et il n'y a pas de signe de reprise proche, il est donc judicieux de vendre. | 7 min |
| SINCO | +5.28 $ | +25.5 | objectif de l'IA (+30 %) | 9 min |
| Freenet | -0.32 $ | -1.5 | IA : P1 a atteint son stop-loss et il n'y a pas de signe de reprise proche. | 6 min |
| WLCCC | -4.57 $ | -9.1 | stop-loss | 17 min |
| SINCO | +8.41 $ | +43.1 | objectif de l'IA (+50 %) | 5 min |

Relevés : 192, erreurs réseau : 47. Refus fréquents : liquidité, âge, arnaque probable, données manquantes, volume, presque personne ne vend.

Hypothèses : 1% de frais + 0.30 $ par ordre, glissement selon la liquidité, exécution au relevé suivant.
