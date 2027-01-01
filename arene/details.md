# Détails

## Comment c'est compté

- Vrais échanges de Pump.fun, lus sur la blockchain avec environ 9.1 s de retard.
- Chaque ordre part 1.5 s après la décision, plus ce retard. Si le prix a pris plus de 15 % entre-temps, l'achat échoue.
- Frais de Pump.fun : environ 1,25 % à l'achat et à la vente, plus 0.001 SOL de réseau par ordre.
- Mise : 10 % du solde, 50 $ au maximum pour ne pas bouger le prix, 5 trades ouverts au maximum.
- Un jeton est revendu avant de quitter Pump.fun pour PumpSwap : les très gros gains d'après ne sont pas comptés.
- Tout est revendu à chaque changement de session, environ toutes les 5 heures.

## Les quatre portes du post

Jetons avec au moins 10 acheteurs après 30 secondes, et la porte qui les arrête.

| Porte | Éliminés |
|---|---|
| 1. Créateur qui garde trop ou qui a vendu | 96 |
| 2. Achats groupés au lancement | 23 |
| 3. Pas assez de gros ou de bons portefeuilles | 37 |
| 4. Volume qui n'accélère pas | 16 |
| **Achats demandés** | 21 |

34 bons portefeuilles repérés sur 1931 suivis.

## Pourquoi les trades se ferment

| Joueur | Raison | Nombre | Résultat |
|---|---|---|---|
| Copie du post | stop | 15 | -26.99 $ |
| Copie du post | recul du sommet | 1 | +2.96 $ |
| Copie du post | achat raté, prix parti trop vite | 1 | -0.06 $ |
| Notre bot | achat raté, prix parti trop vite | 0 | -0.00 $ |
| Hasard | stop | 8 | -30.20 $ |
| Hasard | durée | 2 | -1.71 $ |
| Hasard | recul du sommet | 3 | +8.81 $ |
| Hasard | achat raté, prix parti trop vite | 1 | -0.06 $ |

## Ce que notre bot a appris

Appris sur 302 essais, vérifié sur 130 plus récents. Sortie choisie : court.

| Mesure | Effet |
|---|---|
| prix | 📈 +20.5 |
| argent entré | 📉 -5.5 |
| achats 30 s | 📉 -3.9 |
| part du créateur | 📈 +3.9 |
| taille des achats | 📈 +3.3 |
| hausse 30 s | 📈 +3.0 |
| bons portefeuilles | 📉 -2.0 |
| âge | 📉 -1.6 |
| créateur a vendu | 📈 +1.6 |
| recul du sommet | 📉 -1.6 |

## Et si on achetait tout ?

| Sortie | Essais | Gagnants | Moyenne |
|---|---|---|---|
| post | 377 | 10 % | -27.2 % |
| court | 454 | 15 % | -23.1 % |
| large | 289 | 15 % | -30.4 % |

## Journal


Technique : 0 coupures du flux. api.mainnet-beta.solana.com 4073005, solana-rpc.publicnode.com 2145845, solana.drpc.org 0
