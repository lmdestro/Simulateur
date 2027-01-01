# Détails

## Comment c'est compté

- Vrais échanges de Pump.fun, lus sur la blockchain avec environ 1.9 s de retard.
- Chaque ordre part 1.5 s après la décision, plus ce retard. Si le prix a pris plus de 15 % entre-temps, l'achat échoue.
- Frais de Pump.fun : environ 1,25 % à l'achat et à la vente, plus 0.001 SOL de réseau par ordre.
- Mise : 10 % du solde, 50 $ au maximum pour ne pas bouger le prix, 5 trades ouverts au maximum.
- Un jeton est revendu avant de quitter Pump.fun pour PumpSwap : les très gros gains d'après ne sont pas comptés.
- Tout est revendu à chaque changement de session, environ toutes les 5 heures.

## Les quatre portes du post

Jetons avec au moins 10 acheteurs après 30 secondes, et la porte qui les arrête.

| Porte | Éliminés |
|---|---|
| 1. Créateur qui garde trop ou qui a vendu | 128 |
| 2. Achats groupés au lancement | 40 |
| 3. Pas assez de gros ou de bons portefeuilles | 43 |
| 4. Volume qui n'accélère pas | 25 |
| **Achats demandés** | 30 |

43 bons portefeuilles repérés sur 2707 suivis.

## Pourquoi les trades se ferment

| Joueur | Raison | Nombre | Résultat |
|---|---|---|---|
| Copie du post | stop | 21 | -32.06 $ |
| Copie du post | durée | 2 | -0.82 $ |
| Copie du post | recul du sommet | 2 | +3.61 $ |
| Copie du post | achat raté, prix parti trop vite | 2 | -0.12 $ |
| Notre bot | achat raté, prix parti trop vite | 0 | -0.00 $ |
| Hasard | stop | 13 | -43.07 $ |
| Hasard | durée | 2 | -1.71 $ |
| Hasard | recul du sommet | 4 | +10.69 $ |
| Hasard | achat raté, prix parti trop vite | 1 | -0.06 $ |

## Ce que notre bot a appris

Appris sur 394 essais, vérifié sur 169 plus récents. Sortie choisie : court.

| Mesure | Effet |
|---|---|
| prix | 📈 +23.7 |
| part du créateur | 📈 +4.9 |
| argent entré | 📉 -4.6 |
| hausse 30 s | 📈 +4.0 |
| remplissage | 📉 -2.5 |
| taille des achats | 📈 +2.4 |
| achats 30 s | 📉 -1.5 |
| créateur a vendu | 📈 +1.4 |
| part de ventes | 📈 +1.1 |
| recul du sommet | 📈 +1.1 |

## Et si on achetait tout ?

| Sortie | Essais | Gagnants | Moyenne |
|---|---|---|---|
| post | 512 | 9 % | -26.2 % |
| court | 588 | 14 % | -23.5 % |
| large | 421 | 13 % | -28.3 % |

## Journal


Technique : 0 coupures du flux. api.mainnet-beta.solana.com 5059651, solana-rpc.publicnode.com 2728781, solana.drpc.org 0
