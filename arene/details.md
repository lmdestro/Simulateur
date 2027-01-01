# Détails

## Comment c'est compté

- Vrais échanges de Pump.fun, lus sur la blockchain avec environ 2.6 s de retard.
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
| 1. Créateur qui garde trop ou qui a vendu | 655 |
| 2. Achats groupés au lancement | 212 |
| 3. Pas assez de gros ou de bons portefeuilles | 224 |
| 4. Volume qui n'accélère pas | 44 |
| **Achats demandés** | 65 |

477 bons portefeuilles repérés sur 12715 suivis.

## Pourquoi les trades se ferment

| Joueur | Raison | Nombre | Résultat |
|---|---|---|---|
| Ta règle 50 → 100 | jeton mort | 39 | -122.97 $ |
| Ta règle 50 → 100 | durée | 2 | -3.65 $ |
| Ta règle 50 → 100 | 100 détenteurs | 38 | +52.50 $ |
| Ta règle 50 → 100 | achat raté, prix parti trop vite | 19 | -1.15 $ |
| Ta règle + stop 30 % | stop | 51 | -128.15 $ |
| Ta règle + stop 30 % | jeton mort | 8 | -5.75 $ |
| Ta règle + stop 30 % | 100 détenteurs | 34 | +34.95 $ |
| Ta règle + stop 30 % | achat raté, prix parti trop vite | 21 | -1.27 $ |
| Copie du post | stop | 44 | -63.81 $ |
| Copie du post | changement de session | 5 | -2.55 $ |
| Copie du post | recul du sommet | 6 | +33.63 $ |
| Copie du post | durée | 3 | +42.69 $ |
| Copie du post | achat raté, prix parti trop vite | 7 | -0.42 $ |
| Notre bot | achat raté, prix parti trop vite | 0 | -0.00 $ |
| Hasard | stop | 36 | -81.46 $ |
| Hasard | durée | 5 | -3.11 $ |
| Hasard | changement de session | 4 | -2.97 $ |
| Hasard | recul du sommet | 6 | +10.60 $ |
| Hasard | achat raté, prix parti trop vite | 4 | -0.24 $ |

## Ce que notre bot a appris

Appris sur 1213 essais, vérifié sur 685 plus récents. Sortie choisie : large.

| Mesure | Effet |
|---|---|
| prix | 📈 +30.5 |
| recul du sommet | 📈 +10.8 |
| hausse 30 s | 📈 +7.1 |
| argent entré | 📉 -6.4 |
| remplissage | 📉 -5.2 |
| achats 30 s | 📈 +4.1 |
| part des 10 plus gros | 📉 -4.0 |
| taille des achats | 📈 +2.3 |
| âge | 📈 +2.1 |
| accélération | 📉 -1.9 |

## Et si on achetait tout ?

| Sortie | Essais | Gagnants | Moyenne |
|---|---|---|---|
| post | 2493 | 11 % | -19.1 % |
| court | 2706 | 14 % | -17.6 % |
| large | 2294 | 12 % | -21.3 % |

## Journal


Technique : 0 coupures du flux. api.mainnet-beta.solana.com 15893508, solana-rpc.publicnode.com 5187945, solana.drpc.org 0
