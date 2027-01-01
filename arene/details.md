# Détails

## Comment c'est compté

- Vrais échanges de Pump.fun, lus sur la blockchain avec environ 7.6 s de retard.
- Chaque ordre part 1.5 s après la décision, plus ce retard. Si le prix a pris plus de 15 % entre-temps, l'achat échoue.
- Frais de Pump.fun : environ 1,25 % à l'achat et à la vente, plus 0.001 SOL de réseau par ordre.
- Mise : 10 % du solde, 50 $ au maximum pour ne pas bouger le prix, 5 trades ouverts au maximum.
- Un jeton est revendu avant de quitter Pump.fun pour PumpSwap : les très gros gains d'après ne sont pas comptés.
- Tout est revendu à chaque changement de session, environ toutes les 5 heures.

## Les quatre portes du post

Jetons avec au moins 10 acheteurs après 30 secondes, et la porte qui les arrête.

| Porte | Éliminés |
|---|---|
| 1. Créateur qui garde trop ou qui a vendu | 177 |
| 2. Achats groupés au lancement | 61 |
| 3. Pas assez de gros ou de bons portefeuilles | 66 |
| 4. Volume qui n'accélère pas | 31 |
| **Achats demandés** | 36 |

82 bons portefeuilles repérés sur 4286 suivis.

## Pourquoi les trades se ferment

| Joueur | Raison | Nombre | Résultat |
|---|---|---|---|
| Copie du post | stop | 24 | -38.14 $ |
| Copie du post | durée | 2 | -0.82 $ |
| Copie du post | recul du sommet | 3 | +13.02 $ |
| Copie du post | achat raté, prix parti trop vite | 2 | -0.12 $ |
| Notre bot | achat raté, prix parti trop vite | 0 | -0.00 $ |
| Hasard | stop | 14 | -44.37 $ |
| Hasard | durée | 4 | -2.79 $ |
| Hasard | recul du sommet | 4 | +10.69 $ |
| Hasard | achat raté, prix parti trop vite | 3 | -0.18 $ |

## Ce que notre bot a appris

Appris sur 474 essais, vérifié sur 203 plus récents. Sortie choisie : post.

| Mesure | Effet |
|---|---|
| prix | 📈 +25.6 |
| argent entré | 📉 -6.3 |
| lancements du créateur | 📉 -3.3 |
| créateur a vendu | 📈 +3.1 |
| recul du sommet | 📈 +2.2 |
| part du créateur | 📈 +1.7 |
| taille des achats | 📈 +1.6 |
| achats 30 s | 📉 -1.3 |
| remplissage | 📉 -1.0 |
| part des 10 plus gros | 📉 -0.8 |

## Et si on achetait tout ?

| Sortie | Essais | Gagnants | Moyenne |
|---|---|---|---|
| post | 685 | 9 % | -26.3 % |
| court | 798 | 14 % | -22.6 % |
| large | 544 | 13 % | -29.2 % |

## Journal


Technique : 2 coupures du flux. api.mainnet-beta.solana.com 7021113, solana-rpc.publicnode.com 3733066, solana.drpc.org 0
