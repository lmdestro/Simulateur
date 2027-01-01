# Détails

## Comment c'est compté

- Vrais échanges de Pump.fun, lus sur la blockchain avec environ 5.9 s de retard.
- Chaque ordre part 1.5 s après la décision, plus ce retard. Si le prix a pris plus de 15 % entre-temps, l'achat échoue.
- Frais de Pump.fun : environ 1,25 % à l'achat et à la vente, plus 0.001 SOL de réseau par ordre.
- Mise : 10 % du solde, 50 $ au maximum pour ne pas bouger le prix, 5 trades ouverts au maximum.
- Un jeton est revendu avant de quitter Pump.fun pour PumpSwap : les très gros gains d'après ne sont pas comptés.
- Tout est revendu à chaque changement de session, environ toutes les 5 heures.

## Les quatre portes du post

Jetons avec au moins 10 acheteurs après 30 secondes, et la porte qui les arrête.

| Porte | Éliminés |
|---|---|
| 1. Créateur qui garde trop ou qui a vendu | 145 |
| 2. Achats groupés au lancement | 54 |
| 3. Pas assez de gros ou de bons portefeuilles | 54 |
| 4. Volume qui n'accélère pas | 30 |
| **Achats demandés** | 35 |

60 bons portefeuilles repérés sur 3150 suivis.

## Pourquoi les trades se ferment

| Joueur | Raison | Nombre | Résultat |
|---|---|---|---|
| Copie du post | stop | 24 | -38.14 $ |
| Copie du post | durée | 2 | -0.82 $ |
| Copie du post | recul du sommet | 3 | +13.02 $ |
| Copie du post | achat raté, prix parti trop vite | 2 | -0.12 $ |
| Notre bot | achat raté, prix parti trop vite | 0 | -0.00 $ |
| Hasard | stop | 14 | -44.37 $ |
| Hasard | durée | 3 | -2.26 $ |
| Hasard | recul du sommet | 4 | +10.69 $ |
| Hasard | achat raté, prix parti trop vite | 2 | -0.12 $ |

## Ce que notre bot a appris

Appris sur 463 essais, vérifié sur 199 plus récents. Sortie choisie : court.

| Mesure | Effet |
|---|---|
| prix | 📈 +24.9 |
| part du créateur | 📈 +4.6 |
| argent entré | 📉 -4.4 |
| hausse 30 s | 📈 +2.9 |
| part des 10 plus gros | 📉 -2.2 |
| remplissage | 📉 -2.1 |
| créateur a vendu | 📈 +1.7 |
| taille des achats | 📈 +1.7 |
| achats groupés | 📉 -1.6 |
| recul du sommet | 📈 +1.3 |

## Et si on achetait tout ?

| Sortie | Essais | Gagnants | Moyenne |
|---|---|---|---|
| post | 611 | 9 % | -25.5 % |
| court | 688 | 14 % | -23.3 % |
| large | 491 | 13 % | -29.4 % |

## Journal


Technique : 1 coupures du flux. api.mainnet-beta.solana.com 6085923, solana-rpc.publicnode.com 3234197, solana.drpc.org 0
