# Arène memecoins (argent fictif)

Session terminée, 1.1 h simulées au total.

| Stratégie | Capital | Résultat | Trades | Gagnants | Sans les 3 meilleurs |
|---|---|---|---|---|---|
| **Sélective** | 99.22 $ | -0.8 % | 4 | 1 | -6.19 $ |
| **Hasard** | 91.80 $ | -8.2 % | 8 | 1 | -18.20 $ |
| **Indice** | 91.48 $ | -8.5 % | 8 | 1 | -16.86 $ |
| **Repli** | 88.74 $ | -11.3 % | 9 | 1 | -17.59 $ |
| **IA** | 25.52 $ | -74.5 % | 7 | 3 | -102.04 $ |

**Trop tôt pour conclure : 4 trades pour la stratégie la moins active, 200 minimum.** Une stratégie qui ne bat ni 0 % ni « Hasard » ne vaut rien.

## Que deviennent les coins notés ?

23 observations suivies au moins 30 minutes, achetées ou non. Avant frais.

| Groupe | Coins | Variation médiane à 30 min | En hausse |
|---|---|---|---|
| Indice 45 et plus | 2 | +80.1 % | 50% |
| Indice sous 45 | 6 | +0.1 % | 50% |
| Refusés par l'anti-arnaque | 15 | -100.0 % | 13% |

## Indice

Achète les coins les mieux notés (la version d'avant, avec de plus grosses mises).

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| BLASTED | +12.01 $ | +77.0 | fin de session | 36 min |
| didi | -3.22 $ | -20.5 | recul de 31 % depuis le plus haut | 6 min |
| FlyTrader | -2.78 $ | -20.2 | recul de 14 % depuis le plus haut | 6 min |
| Freenet | -1.55 $ | -10.3 | recul de 15 % depuis le plus haut | 20 min |
| GOAT | -2.65 $ | -18.0 | recul de 24 % depuis le plus haut | 13 min |
| WIN | -5.79 $ | -33.1 | stop-loss | 5 min |
| ARRAKEEN | -2.12 $ | -12.9 | recul de 11 % depuis le plus haut | 20 min |
| Pyon | -2.42 $ | -16.0 | recul de 15 % depuis le plus haut | 10 min |

## Sélective

Exige un indice de 60 tenu pendant 3 relevés d'affilée, puis mise le maximum.

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| BLASTED | +10.82 $ | +55.7 | fin de session | 31 min |
| didi | -2.42 $ | -11.4 | recul de 31 % depuis le plus haut | 5 min |
| WIN | -6.19 $ | -30.7 | stop-loss | 7 min |
| ARRAKEEN | -2.99 $ | -14.9 | recul de 11 % depuis le plus haut | 19 min |

## Repli

Attend une baisse de 8 à 25 % après un sommet, puis achète au rebond.

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| FlyTrader | -1.34 $ | -7.9 | fin de session | 9 min |
| Scanny | -1.50 $ | -9.3 | fin de session | 16 min |
| Pyon | -1.35 $ | -8.2 | fin de session | 20 min |
| BLASTED | +8.94 $ | +51.5 | fin de session | 32 min |
| didi | -3.48 $ | -20.2 | recul de 31 % depuis le plus haut | 6 min |
| Freenet | -3.16 $ | -18.2 | recul de 17 % depuis le plus haut | 13 min |
| WIN | -5.83 $ | -33.1 | stop-loss | 5 min |
| GOAT | -1.26 $ | -7.3 | recul de 8 % depuis le plus haut | 17 min |
| ARRAKEEN | -2.27 $ | -12.6 | recul de 11 % depuis le plus haut | 20 min |

## Hasard

Témoin : quand « Indice » achète, tire au sort un coin sûr et mise autant.

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| Pyon | -1.16 $ | -8.5 | fin de session | 19 min |
| BLASTED | +11.87 $ | +76.9 | fin de session | 36 min |
| didi | -3.22 $ | -20.5 | recul de 31 % depuis le plus haut | 6 min |
| FlyTrader | -0.71 $ | -4.8 | recul de 14 % depuis le plus haut | 22 min |
| GOAT | -2.62 $ | -18.0 | recul de 24 % depuis le plus haut | 13 min |
| WIN | -5.71 $ | -33.1 | stop-loss | 5 min |
| Freenet | -4.53 $ | -30.1 | recul de 21 % depuis le plus haut | 26 min |
| ARRAKEEN | -2.12 $ | -12.9 | recul de 11 % depuis le plus haut | 20 min |

## IA

Une IA (qwen2.5:7b) avec carte blanche : mises, stops, objectifs, rythme et règles, elle décide de tout.

Appels à l'IA cette session : 12, dont 0 ratés. [Son carnet de leçons](carnet-ia.md) : 0 version(s).

| Vendu | Gain | % | Raison | Durée |
|---|---|---|---|---|
| SLOTLY | -25.52 $ | -100.0 | liquidité retirée | 3 min |
| ZCAT | +9.21 $ | +22.0 | IA : P1 a atteint son objectif de +50%, il est temps de prendre de la liquidité. | 12 min |
| QLAUNCH | +9.34 $ | +57.5 | objectif de l'IA (+50 %) | 4 min |
| Freenet | +9.01 $ | +38.4 | objectif de l'IA (+40 %) | 16 min |
| didi | -23.48 $ | -100.0 | liquidité retirée | 1 min |
| Pyon | -4.46 $ | -8.9 | IA : Position en forte baisse et stop à perte déjà en place. | 18 min |
| BLASTED | -48.58 $ | -100.0 | liquidité retirée | 5 min |

Relevés : 197, erreurs réseau : 0. Refus fréquents : âge, liquidité, arnaque probable, presque personne ne vend, données manquantes, volume.

Hypothèses : 1% de frais + 0.30 $ par ordre, glissement selon la liquidité, exécution au relevé suivant.
