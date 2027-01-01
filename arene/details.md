# Détails

## Comment c'est compté

- Vrais échanges de Pump.fun, lus sur la blockchain avec environ 3.0 s de retard.
- Chaque ordre part 1.5 s après la décision, plus ce retard. Si le prix a pris plus de 15 % entre-temps, l'achat échoue.
- Frais de Pump.fun : environ 1,25 % à l'achat et à la vente, plus 0.001 SOL de réseau par ordre.
- Mise : 10 % du solde, 50 $ au maximum pour ne pas bouger le prix, 5 trades ouverts au maximum (10 pour ta règle).
- Ta règle : achat quand un jeton lancé depuis 3 minutes au plus atteint 50 détenteurs, vente à 100. S'il n'y arrive jamais, vente après 7 minutes sans aucun échange, après 45 minutes, ou juste avant qu'il quitte Pump.fun.
- Un jeton est revendu avant de quitter Pump.fun pour PumpSwap : les très gros gains d'après ne sont pas comptés.
- Tout est revendu à chaque changement de session, environ toutes les 5 heures.

## Les quatre portes du post

Jetons avec au moins 10 acheteurs après 30 secondes, et la porte qui les arrête.

| Porte | Éliminés |
|---|---|
| 1. Créateur qui garde trop ou qui a vendu | 947 |
| 2. Achats groupés au lancement | 367 |
| 3. Pas assez de gros ou de bons portefeuilles | 339 |
| 4. Volume qui n'accélère pas | 54 |
| **Achats demandés** | 75 |

555 bons portefeuilles repérés sur 22000 suivis.

## Pourquoi les trades se ferment

| Joueur | Raison | Nombre | Résultat |
|---|---|---|---|
| Ta règle 50 → 100 | jeton mort | 71 | -268.22 $ |
| Ta règle 50 → 100 | durée | 4 | -10.81 $ |
| Ta règle 50 → 100 | changement de session | 1 | -4.20 $ |
| Ta règle 50 → 100 | 100 détenteurs | 72 | +112.77 $ |
| Ta règle 50 → 100 | achat raté, prix parti trop vite | 31 | -1.88 $ |
| Ta règle + stop 30 % | stop | 94 | -261.72 $ |
| Ta règle + stop 30 % | jeton mort | 10 | -7.08 $ |
| Ta règle + stop 30 % | durée | 1 | -0.63 $ |
| Ta règle + stop 30 % | 100 détenteurs | 79 | +89.32 $ |
| Ta règle + stop 30 % | achat raté, prix parti trop vite | 33 | -2.00 $ |
| Copie du post | stop | 53 | -79.89 $ |
| Copie du post | changement de session | 5 | -2.55 $ |
| Copie du post | durée | 3 | +42.69 $ |
| Copie du post | recul du sommet | 7 | +43.02 $ |
| Copie du post | achat raté, prix parti trop vite | 7 | -0.43 $ |
| Notre bot | achat raté, prix parti trop vite | 0 | -0.00 $ |
| Hasard | stop | 41 | -87.60 $ |
| Hasard | durée | 9 | -4.29 $ |
| Hasard | changement de session | 4 | -2.97 $ |
| Hasard | recul du sommet | 7 | +11.13 $ |
| Hasard | achat raté, prix parti trop vite | 5 | -0.30 $ |

## Ce que notre bot a appris

Appris sur 2348 essais, vérifié sur 1157 plus récents. Sortie choisie : post.

| Mesure | Effet |
|---|---|
| prix | 📈 +26.6 |
| argent entré | 📉 -6.0 |
| remplissage | 📉 -2.6 |
| part des 10 plus gros | 📉 -2.2 |
| recul du sommet | 📈 +2.0 |
| hausse 30 s | 📈 +1.6 |
| part de ventes | 📈 +1.4 |
| part du créateur | 📈 +1.1 |
| acheteurs | 📉 -0.9 |
| achats 30 s | 📈 +0.9 |

## Et si on achetait tout ?

| Sortie | Essais | Gagnants | Moyenne |
|---|---|---|---|
| post | 3855 | 10 % | -17.7 % |
| court | 4046 | 13 % | -16.6 % |
| large | 3645 | 12 % | -19.4 % |

## Journal

- 01/01 17:59 : Ta règle 50 → 100 est ruiné. Il repart avec 109 $ (fois n° 1).
- 01/01 17:10 : Ta règle + stop 30 % est ruiné. Il repart avec 109 $ (fois n° 1).

Technique : 0 coupures du flux. api.mainnet-beta.solana.com 30611444, solana-rpc.publicnode.com 8157335, solana.drpc.org 0
