# Détails

## Comment c'est compté

- Vrais échanges de Pump.fun, lus sur la blockchain avec environ 4.7 s de retard.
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
| 1. Créateur qui garde trop ou qui a vendu | 886 |
| 2. Achats groupés au lancement | 329 |
| 3. Pas assez de gros ou de bons portefeuilles | 312 |
| 4. Volume qui n'accélère pas | 53 |
| **Achats demandés** | 73 |

529 bons portefeuilles repérés sur 19603 suivis.

## Pourquoi les trades se ferment

| Joueur | Raison | Nombre | Résultat |
|---|---|---|---|
| Ta règle 50 → 100 | jeton mort | 60 | -219.15 $ |
| Ta règle 50 → 100 | durée | 2 | -3.65 $ |
| Ta règle 50 → 100 | 100 détenteurs | 67 | +96.36 $ |
| Ta règle 50 → 100 | achat raté, prix parti trop vite | 30 | -1.83 $ |
| Ta règle + stop 30 % | stop | 83 | -238.06 $ |
| Ta règle + stop 30 % | jeton mort | 10 | -7.08 $ |
| Ta règle + stop 30 % | 100 détenteurs | 75 | +80.66 $ |
| Ta règle + stop 30 % | achat raté, prix parti trop vite | 32 | -1.96 $ |
| Copie du post | stop | 51 | -68.90 $ |
| Copie du post | changement de session | 5 | -2.55 $ |
| Copie du post | durée | 3 | +42.69 $ |
| Copie du post | recul du sommet | 7 | +43.02 $ |
| Copie du post | achat raté, prix parti trop vite | 7 | -0.43 $ |
| Notre bot | achat raté, prix parti trop vite | 0 | -0.00 $ |
| Hasard | stop | 39 | -84.61 $ |
| Hasard | durée | 7 | -3.94 $ |
| Hasard | changement de session | 4 | -2.97 $ |
| Hasard | recul du sommet | 7 | +11.13 $ |
| Hasard | achat raté, prix parti trop vite | 5 | -0.31 $ |

## Ce que notre bot a appris

Appris sur 2151 essais, vérifié sur 1061 plus récents. Sortie choisie : post.

| Mesure | Effet |
|---|---|
| prix | 📈 +26.5 |
| argent entré | 📉 -5.9 |
| part des 10 plus gros | 📉 -2.4 |
| remplissage | 📉 -2.1 |
| recul du sommet | 📈 +1.8 |
| part de ventes | 📈 +1.5 |
| hausse 30 s | 📈 +1.4 |
| part du créateur | 📈 +0.9 |
| taille des achats | 📈 +0.8 |
| achats 30 s | 📈 +0.8 |

## Et si on achetait tout ?

| Sortie | Essais | Gagnants | Moyenne |
|---|---|---|---|
| post | 3542 | 10 % | -17.5 % |
| court | 3739 | 13 % | -16.7 % |
| large | 3333 | 12 % | -19.8 % |

## Journal

- 01/01 17:59 : Ta règle 50 → 100 est ruiné. Il repart avec 109 $ (fois n° 1).
- 01/01 17:10 : Ta règle + stop 30 % est ruiné. Il repart avec 109 $ (fois n° 1).

Technique : 0 coupures du flux. api.mainnet-beta.solana.com 26494005, solana-rpc.publicnode.com 7428912, solana.drpc.org 0
