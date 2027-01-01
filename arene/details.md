# Détails

## Comment c'est compté

- Vrais échanges de Pump.fun, lus sur la blockchain avec environ 2.3 s de retard.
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
| 1. Créateur qui garde trop ou qui a vendu | 255 |
| 2. Achats groupés au lancement | 87 |
| 3. Pas assez de gros ou de bons portefeuilles | 90 |
| 4. Volume qui n'accélère pas | 33 |
| **Achats demandés** | 41 |

113 bons portefeuilles repérés sur 1780 suivis.

## Pourquoi les trades se ferment

| Joueur | Raison | Nombre | Résultat |
|---|---|---|---|
| Ta règle 50 → 100 | jeton mort | 1 | -6.31 $ |
| Ta règle 50 → 100 | 100 détenteurs | 2 | -1.89 $ |
| Ta règle 50 → 100 | achat raté, prix parti trop vite | 4 | -0.24 $ |
| Ta règle + stop 30 % | stop | 7 | -26.48 $ |
| Ta règle + stop 30 % | 100 détenteurs | 1 | -1.57 $ |
| Ta règle + stop 30 % | achat raté, prix parti trop vite | 4 | -0.24 $ |
| Copie du post | stop | 28 | -43.63 $ |
| Copie du post | changement de session | 5 | -2.55 $ |
| Copie du post | durée | 2 | -0.82 $ |
| Copie du post | recul du sommet | 3 | +13.02 $ |
| Copie du post | achat raté, prix parti trop vite | 3 | -0.18 $ |
| Notre bot | achat raté, prix parti trop vite | 0 | -0.00 $ |
| Hasard | stop | 19 | -53.29 $ |
| Hasard | changement de session | 4 | -2.97 $ |
| Hasard | durée | 4 | -2.79 $ |
| Hasard | recul du sommet | 4 | +10.69 $ |
| Hasard | achat raté, prix parti trop vite | 3 | -0.18 $ |

## Ce que notre bot a appris

Appris sur 700 essais, vérifié sur 301 plus récents. Sortie choisie : court.

| Mesure | Effet |
|---|---|
| prix | 📈 +25.5 |
| part des 10 plus gros | 📉 -4.3 |
| argent entré | 📉 -3.6 |
| recul du sommet | 📈 +3.6 |
| part du créateur | 📈 +2.2 |
| taille des achats | 📈 +1.8 |
| créateur a vendu | 📈 +1.5 |
| achats 30 s | 📉 -1.5 |
| achats groupés | 📉 -1.3 |
| hausse 30 s | 📈 +1.1 |

## Et si on achetait tout ?

| Sortie | Essais | Gagnants | Moyenne |
|---|---|---|---|
| post | 857 | 10 % | -25.5 % |
| court | 1040 | 14 % | -21.4 % |
| large | 656 | 13 % | -31.0 % |

## Journal


Technique : 0 coupures du flux. api.mainnet-beta.solana.com 2302845, solana-rpc.publicnode.com 758059, solana.drpc.org 0
