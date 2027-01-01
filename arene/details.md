# Détails

## Comment c'est compté

- Vrais échanges de Pump.fun, lus sur la blockchain avec environ 4.3 s de retard.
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
| 1. Créateur qui garde trop ou qui a vendu | 1239 |
| 2. Achats groupés au lancement | 477 |
| 3. Pas assez de gros ou de bons portefeuilles | 451 |
| 4. Volume qui n'accélère pas | 57 |
| **Achats demandés** | 79 |

636 bons portefeuilles repérés sur 19498 suivis.

## Pourquoi les trades se ferment

| Joueur | Raison | Nombre | Résultat |
|---|---|---|---|
| Ta règle 50 → 100 | jeton mort | 94 | -336.65 $ |
| Ta règle 50 → 100 | durée | 4 | -10.81 $ |
| Ta règle 50 → 100 | changement de session | 1 | -4.20 $ |
| Ta règle 50 → 100 | 100 détenteurs | 105 | +149.21 $ |
| Ta règle 50 → 100 | achat raté, prix parti trop vite | 48 | -2.90 $ |
| Ta règle + stop 30 % | stop | 138 | -402.90 $ |
| Ta règle + stop 30 % | jeton mort | 11 | -7.60 $ |
| Ta règle + stop 30 % | durée | 1 | -0.63 $ |
| Ta règle + stop 30 % | 100 détenteurs | 123 | +169.40 $ |
| Ta règle + stop 30 % | achat raté, prix parti trop vite | 50 | -3.02 $ |
| Copie du post | stop | 56 | -85.36 $ |
| Copie du post | changement de session | 5 | -2.55 $ |
| Copie du post | durée | 3 | +42.69 $ |
| Copie du post | recul du sommet | 8 | +47.29 $ |
| Copie du post | achat raté, prix parti trop vite | 7 | -0.42 $ |
| Notre bot | achat raté, prix parti trop vite | 0 | -0.00 $ |
| Hasard | stop | 44 | -90.32 $ |
| Hasard | durée | 10 | -4.56 $ |
| Hasard | changement de session | 4 | -2.97 $ |
| Hasard | recul du sommet | 7 | +11.13 $ |
| Hasard | achat raté, prix parti trop vite | 5 | -0.30 $ |

## Ce que notre bot a appris

Appris sur 3278 essais, vérifié sur 1524 plus récents. Sortie choisie : post.

| Mesure | Effet |
|---|---|
| prix | 📈 +27.2 |
| argent entré | 📉 -6.3 |
| acheteurs | 📉 -1.9 |
| recul du sommet | 📈 +1.9 |
| part des 10 plus gros | 📉 -1.7 |
| remplissage | 📉 -1.6 |
| part de ventes | 📈 +1.6 |
| bons portefeuilles | 📈 +1.4 |
| achats 30 s | 📈 +1.0 |
| achats groupés | 📉 -0.9 |

## Et si on achetait tout ?

| Sortie | Essais | Gagnants | Moyenne |
|---|---|---|---|
| post | 5107 | 10 % | -18.3 % |
| court | 5351 | 13 % | -17.9 % |
| large | 4822 | 12 % | -21.3 % |

## Journal

- 01/01 21:33 : Ta règle 50 → 100 est ruiné. Il repart avec 109 $ (fois n° 2).
- 01/01 20:25 : Ta règle + stop 30 % est ruiné. Il repart avec 109 $ (fois n° 2).
- 01/01 17:59 : Ta règle 50 → 100 est ruiné. Il repart avec 109 $ (fois n° 1).
- 01/01 17:10 : Ta règle + stop 30 % est ruiné. Il repart avec 109 $ (fois n° 1).

Technique : 0 coupures du flux. api.mainnet-beta.solana.com 15256898, solana-rpc.publicnode.com 1809411, solana.drpc.org 0
