# Détails

## Comment c'est compté

- Vrais échanges de Pump.fun, lus sur la blockchain avec environ 7.5 s de retard.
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
| 1. Créateur qui garde trop ou qui a vendu | 214 |
| 2. Achats groupés au lancement | 78 |
| 3. Pas assez de gros ou de bons portefeuilles | 77 |
| 4. Volume qui n'accélère pas | 33 |
| **Achats demandés** | 40 |

112 bons portefeuilles repérés sur 1731 suivis.

## Pourquoi les trades se ferment

| Joueur | Raison | Nombre | Résultat |
|---|---|---|---|
| Ta règle 50 → 100 | 100 détenteurs | 1 | -0.44 $ |
| Ta règle 50 → 100 | achat raté, prix parti trop vite | 2 | -0.12 $ |
| Ta règle + stop 30 % | stop | 5 | -20.20 $ |
| Ta règle + stop 30 % | achat raté, prix parti trop vite | 2 | -0.12 $ |
| Copie du post | stop | 27 | -41.87 $ |
| Copie du post | changement de session | 5 | -2.55 $ |
| Copie du post | durée | 2 | -0.82 $ |
| Copie du post | recul du sommet | 3 | +13.02 $ |
| Copie du post | achat raté, prix parti trop vite | 3 | -0.18 $ |
| Notre bot | achat raté, prix parti trop vite | 0 | -0.00 $ |
| Hasard | stop | 18 | -48.99 $ |
| Hasard | changement de session | 4 | -2.97 $ |
| Hasard | durée | 4 | -2.79 $ |
| Hasard | recul du sommet | 4 | +10.69 $ |
| Hasard | achat raté, prix parti trop vite | 3 | -0.18 $ |

## Ce que notre bot a appris

Appris sur 535 essais, vérifié sur 229 plus récents. Sortie choisie : post.

| Mesure | Effet |
|---|---|
| prix | 📈 +25.8 |
| argent entré | 📉 -7.2 |
| lancements du créateur | 📉 -3.5 |
| recul du sommet | 📈 +3.1 |
| créateur a vendu | 📈 +2.9 |
| taille des achats | 📈 +2.3 |
| part des 10 plus gros | 📉 -1.4 |
| hausse 30 s | 📈 +1.2 |
| achats 30 s | 📉 -1.0 |
| remplissage | 📉 -0.7 |

## Et si on achetait tout ?

| Sortie | Essais | Gagnants | Moyenne |
|---|---|---|---|
| post | 768 | 10 % | -26.0 % |
| court | 909 | 14 % | -22.3 % |
| large | 590 | 13 % | -30.7 % |

## Journal


Technique : 0 coupures du flux. api.mainnet-beta.solana.com 1242515, solana-rpc.publicnode.com 303130, solana.drpc.org 0
