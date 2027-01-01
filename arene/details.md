# Détails

## Comment c'est compté

- Vrais échanges de Pump.fun, lus sur la blockchain avec environ 2.2 s de retard.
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
| 1. Créateur qui garde trop ou qui a vendu | 682 |
| 2. Achats groupés au lancement | 234 |
| 3. Pas assez de gros ou de bons portefeuilles | 232 |
| 4. Volume qui n'accélère pas | 45 |
| **Achats demandés** | 66 |

493 bons portefeuilles repérés sur 13345 suivis.

## Pourquoi les trades se ferment

| Joueur | Raison | Nombre | Résultat |
|---|---|---|---|
| Ta règle 50 → 100 | jeton mort | 41 | -130.20 $ |
| Ta règle 50 → 100 | durée | 2 | -3.65 $ |
| Ta règle 50 → 100 | 100 détenteurs | 40 | +52.20 $ |
| Ta règle 50 → 100 | achat raté, prix parti trop vite | 19 | -1.16 $ |
| Ta règle + stop 30 % | stop | 55 | -140.62 $ |
| Ta règle + stop 30 % | jeton mort | 8 | -5.75 $ |
| Ta règle + stop 30 % | 100 détenteurs | 40 | +32.21 $ |
| Ta règle + stop 30 % | achat raté, prix parti trop vite | 21 | -1.28 $ |
| Copie du post | stop | 45 | -65.65 $ |
| Copie du post | changement de session | 5 | -2.55 $ |
| Copie du post | recul du sommet | 6 | +33.63 $ |
| Copie du post | durée | 3 | +42.69 $ |
| Copie du post | achat raté, prix parti trop vite | 7 | -0.43 $ |
| Notre bot | achat raté, prix parti trop vite | 0 | -0.00 $ |
| Hasard | stop | 37 | -84.68 $ |
| Hasard | durée | 5 | -3.11 $ |
| Hasard | changement de session | 4 | -2.97 $ |
| Hasard | recul du sommet | 6 | +10.60 $ |
| Hasard | achat raté, prix parti trop vite | 4 | -0.24 $ |

## Ce que notre bot a appris

Appris sur 1244 essais, vérifié sur 715 plus récents. Sortie choisie : large.

| Mesure | Effet |
|---|---|
| prix | 📈 +30.7 |
| recul du sommet | 📈 +10.3 |
| argent entré | 📉 -7.5 |
| hausse 30 s | 📈 +6.9 |
| remplissage | 📉 -4.9 |
| achats 30 s | 📈 +4.2 |
| part des 10 plus gros | 📉 -4.0 |
| taille des achats | 📈 +2.2 |
| âge | 📈 +2.0 |
| acheteurs | 📉 -1.9 |

## Et si on achetait tout ?

| Sortie | Essais | Gagnants | Moyenne |
|---|---|---|---|
| post | 2614 | 11 % | -18.5 % |
| court | 2817 | 14 % | -17.3 % |
| large | 2404 | 12 % | -20.6 % |

## Journal

- 01/01 17:10 : Ta règle + stop 30 % est ruiné. Il repart avec 109 $ (fois n° 1).

Technique : 0 coupures du flux. api.mainnet-beta.solana.com 16915055, solana-rpc.publicnode.com 5457196, solana.drpc.org 0
