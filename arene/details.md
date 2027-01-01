# Détails

## Comment c'est compté

- Vrais échanges de Pump.fun, lus sur la blockchain avec environ 5.9 s de retard.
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
| 1. Créateur qui garde trop ou qui a vendu | 474 |
| 2. Achats groupés au lancement | 152 |
| 3. Pas assez de gros ou de bons portefeuilles | 179 |
| 4. Volume qui n'accélère pas | 40 |
| **Achats demandés** | 59 |

305 bons portefeuilles repérés sur 7302 suivis.

## Pourquoi les trades se ferment

| Joueur | Raison | Nombre | Résultat |
|---|---|---|---|
| Ta règle 50 → 100 | jeton mort | 19 | -72.43 $ |
| Ta règle 50 → 100 | durée | 1 | -2.17 $ |
| Ta règle 50 → 100 | 100 détenteurs | 22 | +14.65 $ |
| Ta règle 50 → 100 | achat raté, prix parti trop vite | 10 | -0.61 $ |
| Ta règle + stop 30 % | stop | 37 | -96.71 $ |
| Ta règle + stop 30 % | jeton mort | 3 | -1.91 $ |
| Ta règle + stop 30 % | 100 détenteurs | 21 | +8.11 $ |
| Ta règle + stop 30 % | achat raté, prix parti trop vite | 12 | -0.73 $ |
| Copie du post | stop | 41 | -57.89 $ |
| Copie du post | changement de session | 5 | -2.55 $ |
| Copie du post | durée | 2 | -0.82 $ |
| Copie du post | recul du sommet | 4 | +22.21 $ |
| Copie du post | achat raté, prix parti trop vite | 6 | -0.36 $ |
| Notre bot | achat raté, prix parti trop vite | 0 | -0.00 $ |
| Hasard | stop | 32 | -77.47 $ |
| Hasard | changement de session | 4 | -2.97 $ |
| Hasard | durée | 4 | -2.79 $ |
| Hasard | recul du sommet | 5 | +10.15 $ |
| Hasard | achat raté, prix parti trop vite | 4 | -0.24 $ |

## Ce que notre bot a appris

Appris sur 1078 essais, vérifié sur 463 plus récents. Sortie choisie : large.

| Mesure | Effet |
|---|---|
| prix | 📈 +30.5 |
| recul du sommet | 📈 +9.1 |
| argent entré | 📉 -5.4 |
| remplissage | 📉 -5.0 |
| hausse 30 s | 📈 +4.7 |
| achats 30 s | 📈 +3.7 |
| acheteurs | 📉 -3.4 |
| part des 10 plus gros | 📉 -2.6 |
| âge | 📈 +1.9 |
| accélération | 📉 -1.0 |

## Et si on achetait tout ?

| Sortie | Essais | Gagnants | Moyenne |
|---|---|---|---|
| post | 1821 | 10 % | -21.5 % |
| court | 2027 | 14 % | -19.0 % |
| large | 1563 | 12 % | -23.6 % |

## Journal


Technique : 0 coupures du flux. api.mainnet-beta.solana.com 9601909, solana-rpc.publicnode.com 3617399, solana.drpc.org 0
