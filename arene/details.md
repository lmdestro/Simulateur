# Détails

## Comment c'est compté

- Vrais échanges de Pump.fun, lus sur la blockchain avec environ 2.5 s de retard.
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
| 1. Créateur qui garde trop ou qui a vendu | 627 |
| 2. Achats groupés au lancement | 205 |
| 3. Pas assez de gros ou de bons portefeuilles | 219 |
| 4. Volume qui n'accélère pas | 44 |
| **Achats demandés** | 65 |

461 bons portefeuilles repérés sur 12394 suivis.

## Pourquoi les trades se ferment

| Joueur | Raison | Nombre | Résultat |
|---|---|---|---|
| Ta règle 50 → 100 | jeton mort | 34 | -112.54 $ |
| Ta règle 50 → 100 | durée | 2 | -3.65 $ |
| Ta règle 50 → 100 | 100 détenteurs | 33 | +48.67 $ |
| Ta règle 50 → 100 | achat raté, prix parti trop vite | 19 | -1.15 $ |
| Ta règle + stop 30 % | stop | 46 | -113.34 $ |
| Ta règle + stop 30 % | jeton mort | 6 | -5.13 $ |
| Ta règle + stop 30 % | 100 détenteurs | 29 | +31.12 $ |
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

Appris sur 1525 essais, vérifié sur 654 plus récents. Sortie choisie : large.

| Mesure | Effet |
|---|---|
| prix | 📈 +31.3 |
| argent entré | 📉 -8.6 |
| recul du sommet | 📈 +7.5 |
| hausse 30 s | 📈 +6.1 |
| achats 30 s | 📈 +5.5 |
| remplissage | 📉 -4.4 |
| part des 10 plus gros | 📉 -3.5 |
| acheteurs | 📉 -3.2 |
| âge | 📈 +2.7 |
| part de ventes | 📈 +2.6 |

## Et si on achetait tout ?

| Sortie | Essais | Gagnants | Moyenne |
|---|---|---|---|
| post | 2406 | 11 % | -19.2 % |
| court | 2617 | 14 % | -18.0 % |
| large | 2201 | 12 % | -21.5 % |

## Journal


Technique : 0 coupures du flux. api.mainnet-beta.solana.com 14887071, solana-rpc.publicnode.com 5094919, solana.drpc.org 0
