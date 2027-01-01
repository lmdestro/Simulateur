# Détails

## Comment c'est compté

- Vrais échanges de Pump.fun, lus sur la blockchain avec environ 1.4 s de retard.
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
| 1. Créateur qui garde trop ou qui a vendu | 705 |
| 2. Achats groupés au lancement | 254 |
| 3. Pas assez de gros ou de bons portefeuilles | 241 |
| 4. Volume qui n'accélère pas | 46 |
| **Achats demandés** | 67 |

513 bons portefeuilles repérés sur 14341 suivis.

## Pourquoi les trades se ferment

| Joueur | Raison | Nombre | Résultat |
|---|---|---|---|
| Ta règle 50 → 100 | jeton mort | 44 | -140.88 $ |
| Ta règle 50 → 100 | durée | 2 | -3.65 $ |
| Ta règle 50 → 100 | 100 détenteurs | 42 | +56.16 $ |
| Ta règle 50 → 100 | achat raté, prix parti trop vite | 23 | -1.40 $ |
| Ta règle + stop 30 % | stop | 60 | -162.66 $ |
| Ta règle + stop 30 % | jeton mort | 8 | -5.75 $ |
| Ta règle + stop 30 % | 100 détenteurs | 45 | +46.63 $ |
| Ta règle + stop 30 % | achat raté, prix parti trop vite | 25 | -1.52 $ |
| Copie du post | stop | 46 | -61.22 $ |
| Copie du post | changement de session | 5 | -2.55 $ |
| Copie du post | recul du sommet | 6 | +33.63 $ |
| Copie du post | durée | 3 | +42.69 $ |
| Copie du post | achat raté, prix parti trop vite | 7 | -0.43 $ |
| Notre bot | achat raté, prix parti trop vite | 0 | -0.00 $ |
| Hasard | stop | 37 | -84.68 $ |
| Hasard | durée | 6 | -3.51 $ |
| Hasard | changement de session | 4 | -2.97 $ |
| Hasard | recul du sommet | 6 | +10.60 $ |
| Hasard | achat raté, prix parti trop vite | 5 | -0.30 $ |

## Ce que notre bot a appris

Appris sur 1283 essais, vérifié sur 749 plus récents. Sortie choisie : large.

| Mesure | Effet |
|---|---|
| prix | 📈 +30.8 |
| recul du sommet | 📈 +10.4 |
| argent entré | 📉 -7.5 |
| hausse 30 s | 📈 +7.1 |
| remplissage | 📉 -4.7 |
| achats 30 s | 📈 +4.1 |
| part des 10 plus gros | 📉 -3.9 |
| acheteurs | 📉 -2.3 |
| taille des achats | 📈 +2.2 |
| accélération | 📉 -2.0 |

## Et si on achetait tout ?

| Sortie | Essais | Gagnants | Moyenne |
|---|---|---|---|
| post | 2730 | 11 % | -18.2 % |
| court | 2934 | 14 % | -17.1 % |
| large | 2519 | 12 % | -20.3 % |

## Journal

- 01/01 17:10 : Ta règle + stop 30 % est ruiné. Il repart avec 109 $ (fois n° 1).

Technique : 0 coupures du flux. api.mainnet-beta.solana.com 17960775, solana-rpc.publicnode.com 5729434, solana.drpc.org 0
