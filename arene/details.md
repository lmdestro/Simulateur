# Détails

## Comment c'est compté

- Vrais échanges de Pump.fun, lus sur la blockchain avec environ 2.0 s de retard.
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
| 1. Créateur qui garde trop ou qui a vendu | 361 |
| 2. Achats groupés au lancement | 117 |
| 3. Pas assez de gros ou de bons portefeuilles | 143 |
| 4. Volume qui n'accélère pas | 35 |
| **Achats demandés** | 48 |

194 bons portefeuilles repérés sur 4570 suivis.

## Pourquoi les trades se ferment

| Joueur | Raison | Nombre | Résultat |
|---|---|---|---|
| Ta règle 50 → 100 | jeton mort | 13 | -50.99 $ |
| Ta règle 50 → 100 | 100 détenteurs | 9 | +2.34 $ |
| Ta règle 50 → 100 | achat raté, prix parti trop vite | 6 | -0.36 $ |
| Ta règle + stop 30 % | stop | 22 | -64.77 $ |
| Ta règle + stop 30 % | jeton mort | 3 | -1.91 $ |
| Ta règle + stop 30 % | 100 détenteurs | 7 | +3.12 $ |
| Ta règle + stop 30 % | achat raté, prix parti trop vite | 7 | -0.42 $ |
| Copie du post | stop | 32 | -39.75 $ |
| Copie du post | changement de session | 5 | -2.55 $ |
| Copie du post | durée | 2 | -0.82 $ |
| Copie du post | recul du sommet | 3 | +13.02 $ |
| Copie du post | achat raté, prix parti trop vite | 4 | -0.24 $ |
| Notre bot | achat raté, prix parti trop vite | 0 | -0.00 $ |
| Hasard | stop | 25 | -59.19 $ |
| Hasard | changement de session | 4 | -2.97 $ |
| Hasard | durée | 4 | -2.79 $ |
| Hasard | recul du sommet | 4 | +10.69 $ |
| Hasard | achat raté, prix parti trop vite | 4 | -0.24 $ |

## Ce que notre bot a appris

Appris sur 776 essais, vérifié sur 333 plus récents. Sortie choisie : large.

| Mesure | Effet |
|---|---|
| prix | 📈 +29.7 |
| recul du sommet | 📈 +9.4 |
| hausse 30 s | 📈 +5.4 |
| remplissage | 📉 -4.7 |
| argent entré | 📉 -4.0 |
| achats 30 s | 📈 +3.5 |
| bons portefeuilles | 📉 -3.3 |
| achats groupés | 📉 -2.5 |
| part des 10 plus gros | 📉 -2.2 |
| âge | 📈 +2.0 |

## Et si on achetait tout ?

| Sortie | Essais | Gagnants | Moyenne |
|---|---|---|---|
| post | 1391 | 9 % | -23.3 % |
| court | 1552 | 13 % | -20.8 % |
| large | 1138 | 11 % | -26.6 % |

## Journal


Technique : 0 coupures du flux. api.mainnet-beta.solana.com 6425519, solana-rpc.publicnode.com 2440769, solana.drpc.org 0
