# Détails

## Comment c'est compté

- Vrais échanges de Pump.fun, lus sur la blockchain avec environ 5.4 s de retard.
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
| 1. Créateur qui garde trop ou qui a vendu | 780 |
| 2. Achats groupés au lancement | 286 |
| 3. Pas assez de gros ou de bons portefeuilles | 264 |
| 4. Volume qui n'accélère pas | 50 |
| **Achats demandés** | 71 |

495 bons portefeuilles repérés sur 16298 suivis.

## Pourquoi les trades se ferment

| Joueur | Raison | Nombre | Résultat |
|---|---|---|---|
| Ta règle 50 → 100 | jeton mort | 48 | -154.80 $ |
| Ta règle 50 → 100 | durée | 2 | -3.65 $ |
| Ta règle 50 → 100 | 100 détenteurs | 45 | +58.72 $ |
| Ta règle 50 → 100 | achat raté, prix parti trop vite | 25 | -1.52 $ |
| Ta règle + stop 30 % | stop | 67 | -191.54 $ |
| Ta règle + stop 30 % | jeton mort | 8 | -5.75 $ |
| Ta règle + stop 30 % | 100 détenteurs | 53 | +59.74 $ |
| Ta règle + stop 30 % | achat raté, prix parti trop vite | 27 | -1.64 $ |
| Copie du post | stop | 49 | -66.25 $ |
| Copie du post | changement de session | 5 | -2.55 $ |
| Copie du post | durée | 3 | +42.69 $ |
| Copie du post | recul du sommet | 7 | +43.02 $ |
| Copie du post | achat raté, prix parti trop vite | 7 | -0.42 $ |
| Notre bot | achat raté, prix parti trop vite | 0 | -0.00 $ |
| Hasard | stop | 39 | -84.61 $ |
| Hasard | durée | 6 | -3.51 $ |
| Hasard | changement de session | 4 | -2.97 $ |
| Hasard | recul du sommet | 7 | +11.13 $ |
| Hasard | achat raté, prix parti trop vite | 5 | -0.30 $ |

## Ce que notre bot a appris

Appris sur 1659 essais, vérifié sur 913 plus récents. Sortie choisie : post.

| Mesure | Effet |
|---|---|
| prix | 📈 +27.4 |
| argent entré | 📉 -5.4 |
| recul du sommet | 📈 +3.3 |
| part des 10 plus gros | 📉 -2.6 |
| remplissage | 📉 -1.9 |
| part de ventes | 📈 +1.4 |
| taille des achats | 📈 +1.4 |
| achats groupés | 📉 -1.2 |
| hausse 30 s | 📈 +1.1 |
| âge | 📉 -0.7 |

## Et si on achetait tout ?

| Sortie | Essais | Gagnants | Moyenne |
|---|---|---|---|
| post | 3056 | 11 % | -17.5 % |
| court | 3263 | 13 % | -16.8 % |
| large | 2830 | 12 % | -19.7 % |

## Journal

- 01/01 17:10 : Ta règle + stop 30 % est ruiné. Il repart avec 109 $ (fois n° 1).

Technique : 0 coupures du flux. api.mainnet-beta.solana.com 21101494, solana-rpc.publicnode.com 6391341, solana.drpc.org 0
