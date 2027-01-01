# Détails

## Comment c'est compté

- Vrais échanges de Pump.fun, lus sur la blockchain avec environ 4.2 s de retard.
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
| 1. Créateur qui garde trop ou qui a vendu | 568 |
| 2. Achats groupés au lancement | 182 |
| 3. Pas assez de gros ou de bons portefeuilles | 199 |
| 4. Volume qui n'accélère pas | 43 |
| **Achats demandés** | 63 |

377 bons portefeuilles repérés sur 10038 suivis.

## Pourquoi les trades se ferment

| Joueur | Raison | Nombre | Résultat |
|---|---|---|---|
| Ta règle 50 → 100 | jeton mort | 32 | -106.50 $ |
| Ta règle 50 → 100 | durée | 2 | -3.65 $ |
| Ta règle 50 → 100 | 100 détenteurs | 25 | +24.31 $ |
| Ta règle 50 → 100 | achat raté, prix parti trop vite | 17 | -1.03 $ |
| Ta règle + stop 30 % | stop | 41 | -105.32 $ |
| Ta règle + stop 30 % | jeton mort | 6 | -5.13 $ |
| Ta règle + stop 30 % | 100 détenteurs | 22 | +11.09 $ |
| Ta règle + stop 30 % | achat raté, prix parti trop vite | 19 | -1.15 $ |
| Copie du post | stop | 44 | -63.81 $ |
| Copie du post | changement de session | 5 | -2.55 $ |
| Copie du post | recul du sommet | 5 | +31.47 $ |
| Copie du post | durée | 3 | +42.69 $ |
| Copie du post | achat raté, prix parti trop vite | 6 | -0.36 $ |
| Notre bot | achat raté, prix parti trop vite | 0 | -0.00 $ |
| Hasard | stop | 35 | -79.12 $ |
| Hasard | durée | 5 | -3.11 $ |
| Hasard | changement de session | 4 | -2.97 $ |
| Hasard | recul du sommet | 6 | +10.60 $ |
| Hasard | achat raté, prix parti trop vite | 4 | -0.24 $ |

## Ce que notre bot a appris

Appris sur 1358 essais, vérifié sur 582 plus récents. Sortie choisie : large.

| Mesure | Effet |
|---|---|
| prix | 📈 +30.4 |
| recul du sommet | 📈 +8.7 |
| argent entré | 📉 -8.5 |
| hausse 30 s | 📈 +7.4 |
| achats 30 s | 📈 +5.4 |
| remplissage | 📉 -4.6 |
| part des 10 plus gros | 📉 -3.9 |
| âge | 📈 +2.4 |
| part de ventes | 📈 +2.1 |
| accélération | 📉 -1.8 |

## Et si on achetait tout ?

| Sortie | Essais | Gagnants | Moyenne |
|---|---|---|---|
| post | 2154 | 10 % | -20.4 % |
| court | 2377 | 14 % | -18.4 % |
| large | 1952 | 12 % | -22.4 % |

## Journal


Technique : 0 coupures du flux. api.mainnet-beta.solana.com 12841903, solana-rpc.publicnode.com 4391172, solana.drpc.org 0
