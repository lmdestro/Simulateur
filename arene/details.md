# Détails

## Comment c'est compté

- Vrais échanges de Pump.fun, lus sur la blockchain avec environ 1.3 s de retard.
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
| 1. Créateur qui garde trop ou qui a vendu | 295 |
| 2. Achats groupés au lancement | 94 |
| 3. Pas assez de gros ou de bons portefeuilles | 103 |
| 4. Volume qui n'accélère pas | 33 |
| **Achats demandés** | 41 |

118 bons portefeuilles repérés sur 2011 suivis.

## Pourquoi les trades se ferment

| Joueur | Raison | Nombre | Résultat |
|---|---|---|---|
| Ta règle 50 → 100 | jeton mort | 3 | -19.17 $ |
| Ta règle 50 → 100 | 100 détenteurs | 4 | +0.40 $ |
| Ta règle 50 → 100 | achat raté, prix parti trop vite | 4 | -0.24 $ |
| Ta règle + stop 30 % | stop | 11 | -37.61 $ |
| Ta règle + stop 30 % | 100 détenteurs | 3 | +0.99 $ |
| Ta règle + stop 30 % | achat raté, prix parti trop vite | 5 | -0.30 $ |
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

Appris sur 819 essais, vérifié sur 352 plus récents. Sortie choisie : court.

| Mesure | Effet |
|---|---|
| prix | 📈 +26.3 |
| recul du sommet | 📈 +5.2 |
| part des 10 plus gros | 📉 -4.4 |
| argent entré | 📉 -4.1 |
| hausse 30 s | 📈 +2.9 |
| remplissage | 📉 -1.7 |
| taille des achats | 📈 +1.4 |
| achats groupés | 📉 -1.4 |
| lancements du créateur | 📉 -1.1 |
| achats 30 s | 📉 -0.7 |

## Et si on achetait tout ?

| Sortie | Essais | Gagnants | Moyenne |
|---|---|---|---|
| post | 972 | 10 % | -25.2 % |
| court | 1204 | 13 % | -20.8 % |
| large | 725 | 13 % | -30.7 % |

## Journal


Technique : 0 coupures du flux. api.mainnet-beta.solana.com 3361756, solana-rpc.publicnode.com 1236222, solana.drpc.org 0
