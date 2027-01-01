# Détails

## Comment c'est compté

- Vrais échanges de Pump.fun, lus sur la blockchain avec environ 6.6 s de retard.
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
| 1. Créateur qui garde trop ou qui a vendu | 340 |
| 2. Achats groupés au lancement | 108 |
| 3. Pas assez de gros ou de bons portefeuilles | 128 |
| 4. Volume qui n'accélère pas | 35 |
| **Achats demandés** | 46 |

156 bons portefeuilles repérés sur 3594 suivis.

## Pourquoi les trades se ferment

| Joueur | Raison | Nombre | Résultat |
|---|---|---|---|
| Ta règle 50 → 100 | jeton mort | 11 | -43.65 $ |
| Ta règle 50 → 100 | 100 détenteurs | 8 | +1.75 $ |
| Ta règle 50 → 100 | achat raté, prix parti trop vite | 5 | -0.30 $ |
| Ta règle + stop 30 % | stop | 20 | -60.11 $ |
| Ta règle + stop 30 % | jeton mort | 3 | -1.91 $ |
| Ta règle + stop 30 % | 100 détenteurs | 6 | +2.52 $ |
| Ta règle + stop 30 % | achat raté, prix parti trop vite | 6 | -0.37 $ |
| Copie du post | stop | 31 | -38.73 $ |
| Copie du post | changement de session | 5 | -2.55 $ |
| Copie du post | durée | 2 | -0.82 $ |
| Copie du post | recul du sommet | 3 | +13.02 $ |
| Copie du post | achat raté, prix parti trop vite | 4 | -0.24 $ |
| Notre bot | achat raté, prix parti trop vite | 0 | -0.00 $ |
| Hasard | stop | 22 | -55.41 $ |
| Hasard | changement de session | 4 | -2.97 $ |
| Hasard | durée | 4 | -2.79 $ |
| Hasard | recul du sommet | 4 | +10.69 $ |
| Hasard | achat raté, prix parti trop vite | 3 | -0.18 $ |

## Ce que notre bot a appris

Appris sur 856 essais, vérifié sur 369 plus récents. Sortie choisie : post.

| Mesure | Effet |
|---|---|
| prix | 📈 +25.9 |
| argent entré | 📉 -5.0 |
| recul du sommet | 📈 +3.5 |
| hausse 30 s | 📈 +2.9 |
| part des 10 plus gros | 📉 -2.8 |
| taille des achats | 📈 +1.4 |
| bons portefeuilles | 📉 -1.4 |
| remplissage | 📉 -1.1 |
| créateur a vendu | 📉 -0.5 |
| acheteurs | 📉 -0.4 |

## Et si on achetait tout ?

| Sortie | Essais | Gagnants | Moyenne |
|---|---|---|---|
| post | 1247 | 9 % | -23.5 % |
| court | 1451 | 13 % | -20.4 % |
| large | 995 | 12 % | -27.4 % |

## Journal


Technique : 0 coupures du flux. api.mainnet-beta.solana.com 5477818, solana-rpc.publicnode.com 2137941, solana.drpc.org 0
