# Détails

## Comment c'est compté

- Vrais échanges de Pump.fun, lus sur la blockchain avec environ 8.2 s de retard.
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
| 1. Créateur qui garde trop ou qui a vendu | 322 |
| 2. Achats groupés au lancement | 99 |
| 3. Pas assez de gros ou de bons portefeuilles | 113 |
| 4. Volume qui n'accélère pas | 34 |
| **Achats demandés** | 42 |

134 bons portefeuilles repérés sur 2648 suivis.

## Pourquoi les trades se ferment

| Joueur | Raison | Nombre | Résultat |
|---|---|---|---|
| Ta règle 50 → 100 | jeton mort | 10 | -41.05 $ |
| Ta règle 50 → 100 | 100 détenteurs | 5 | +1.45 $ |
| Ta règle 50 → 100 | achat raté, prix parti trop vite | 5 | -0.30 $ |
| Ta règle + stop 30 % | stop | 18 | -54.17 $ |
| Ta règle + stop 30 % | jeton mort | 3 | -1.91 $ |
| Ta règle + stop 30 % | 100 détenteurs | 4 | +1.96 $ |
| Ta règle + stop 30 % | achat raté, prix parti trop vite | 6 | -0.37 $ |
| Copie du post | stop | 29 | -44.44 $ |
| Copie du post | changement de session | 5 | -2.55 $ |
| Copie du post | durée | 2 | -0.82 $ |
| Copie du post | recul du sommet | 3 | +13.02 $ |
| Copie du post | achat raté, prix parti trop vite | 3 | -0.18 $ |
| Notre bot | achat raté, prix parti trop vite | 0 | -0.00 $ |
| Hasard | stop | 20 | -54.37 $ |
| Hasard | changement de session | 4 | -2.97 $ |
| Hasard | durée | 4 | -2.79 $ |
| Hasard | recul du sommet | 4 | +10.69 $ |
| Hasard | achat raté, prix parti trop vite | 3 | -0.18 $ |

## Ce que notre bot a appris

Appris sur 749 essais, vérifié sur 322 plus récents. Sortie choisie : post.

| Mesure | Effet |
|---|---|
| prix | 📈 +25.5 |
| argent entré | 📉 -7.0 |
| part des 10 plus gros | 📉 -2.5 |
| part du créateur | 📉 -2.5 |
| recul du sommet | 📈 +2.4 |
| lancements du créateur | 📉 -2.3 |
| taille des achats | 📈 +2.1 |
| bons portefeuilles | 📉 -1.1 |
| acheteurs | 📈 +0.8 |
| hausse 30 s | 📈 +0.8 |

## Et si on achetait tout ?

| Sortie | Essais | Gagnants | Moyenne |
|---|---|---|---|
| post | 1093 | 10 % | -24.3 % |
| court | 1334 | 13 % | -20.7 % |
| large | 841 | 12 % | -29.5 % |

## Journal


Technique : 0 coupures du flux. api.mainnet-beta.solana.com 4415404, solana-rpc.publicnode.com 1693568, solana.drpc.org 0
