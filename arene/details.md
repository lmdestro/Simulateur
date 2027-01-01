# Détails

## Comment c'est compté

- Vrais échanges de Pump.fun, lus sur la blockchain avec environ 4.0 s de retard.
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
| 1. Créateur qui garde trop ou qui a vendu | 1121 |
| 2. Achats groupés au lancement | 438 |
| 3. Pas assez de gros ou de bons portefeuilles | 393 |
| 4. Volume qui n'accélère pas | 55 |
| **Achats demandés** | 76 |

628 bons portefeuilles repérés sur 15851 suivis.

## Pourquoi les trades se ferment

| Joueur | Raison | Nombre | Résultat |
|---|---|---|---|
| Ta règle 50 → 100 | jeton mort | 90 | -328.20 $ |
| Ta règle 50 → 100 | durée | 4 | -10.81 $ |
| Ta règle 50 → 100 | changement de session | 1 | -4.20 $ |
| Ta règle 50 → 100 | 100 détenteurs | 94 | +143.64 $ |
| Ta règle 50 → 100 | achat raté, prix parti trop vite | 40 | -2.43 $ |
| Ta règle + stop 30 % | stop | 120 | -348.41 $ |
| Ta règle + stop 30 % | jeton mort | 10 | -7.08 $ |
| Ta règle + stop 30 % | durée | 1 | -0.63 $ |
| Ta règle + stop 30 % | 100 détenteurs | 107 | +143.25 $ |
| Ta règle + stop 30 % | achat raté, prix parti trop vite | 42 | -2.56 $ |
| Copie du post | stop | 53 | -79.89 $ |
| Copie du post | changement de session | 5 | -2.55 $ |
| Copie du post | durée | 3 | +42.69 $ |
| Copie du post | recul du sommet | 8 | +47.29 $ |
| Copie du post | achat raté, prix parti trop vite | 7 | -0.43 $ |
| Notre bot | achat raté, prix parti trop vite | 0 | -0.00 $ |
| Hasard | stop | 41 | -87.60 $ |
| Hasard | durée | 10 | -4.56 $ |
| Hasard | changement de session | 4 | -2.97 $ |
| Hasard | recul du sommet | 7 | +11.13 $ |
| Hasard | achat raté, prix parti trop vite | 5 | -0.30 $ |

## Ce que notre bot a appris

Appris sur 2810 essais, vérifié sur 1348 plus récents. Sortie choisie : post.

| Mesure | Effet |
|---|---|
| prix | 📈 +26.7 |
| argent entré | 📉 -5.4 |
| remplissage | 📉 -2.0 |
| acheteurs | 📉 -1.7 |
| recul du sommet | 📈 +1.7 |
| part des 10 plus gros | 📉 -1.6 |
| part de ventes | 📈 +1.4 |
| bons portefeuilles | 📈 +1.1 |
| part du créateur | 📈 +1.0 |
| lancements du créateur | 📉 -0.9 |

## Et si on achetait tout ?

| Sortie | Essais | Gagnants | Moyenne |
|---|---|---|---|
| post | 4521 | 11 % | -17.9 % |
| court | 4777 | 13 % | -17.1 % |
| large | 4244 | 12 % | -20.4 % |

## Journal

- 01/01 20:25 : Ta règle + stop 30 % est ruiné. Il repart avec 109 $ (fois n° 2).
- 01/01 17:59 : Ta règle 50 → 100 est ruiné. Il repart avec 109 $ (fois n° 1).
- 01/01 17:10 : Ta règle + stop 30 % est ruiné. Il repart avec 109 $ (fois n° 1).

Technique : 0 coupures du flux. api.mainnet-beta.solana.com 9826882, solana-rpc.publicnode.com 776395, solana.drpc.org 0
