# Détails

## Comment c'est compté

- Vrais échanges de Pump.fun, lus sur la blockchain avec environ 2.9 s de retard.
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
| 1. Créateur qui garde trop ou qui a vendu | 601 |
| 2. Achats groupés au lancement | 189 |
| 3. Pas assez de gros ou de bons portefeuilles | 203 |
| 4. Volume qui n'accélère pas | 43 |
| **Achats demandés** | 64 |

409 bons portefeuilles repérés sur 11188 suivis.

## Pourquoi les trades se ferment

| Joueur | Raison | Nombre | Résultat |
|---|---|---|---|
| Ta règle 50 → 100 | jeton mort | 33 | -108.95 $ |
| Ta règle 50 → 100 | durée | 2 | -3.65 $ |
| Ta règle 50 → 100 | 100 détenteurs | 30 | +41.43 $ |
| Ta règle 50 → 100 | achat raté, prix parti trop vite | 18 | -1.09 $ |
| Ta règle + stop 30 % | stop | 43 | -108.33 $ |
| Ta règle + stop 30 % | jeton mort | 6 | -5.13 $ |
| Ta règle + stop 30 % | 100 détenteurs | 27 | +26.25 $ |
| Ta règle + stop 30 % | achat raté, prix parti trop vite | 20 | -1.21 $ |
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

Appris sur 1421 essais, vérifié sur 609 plus récents. Sortie choisie : large.

| Mesure | Effet |
|---|---|
| prix | 📈 +30.8 |
| argent entré | 📉 -9.0 |
| recul du sommet | 📈 +7.7 |
| hausse 30 s | 📈 +6.5 |
| achats 30 s | 📈 +5.5 |
| remplissage | 📉 -4.4 |
| part des 10 plus gros | 📉 -3.9 |
| âge | 📈 +2.7 |
| part de ventes | 📈 +2.3 |
| acheteurs | 📉 -2.2 |

## Et si on achetait tout ?

| Sortie | Essais | Gagnants | Moyenne |
|---|---|---|---|
| post | 2268 | 10 % | -19.9 % |
| court | 2475 | 14 % | -18.2 % |
| large | 2065 | 12 % | -21.9 % |

## Journal


Technique : 0 coupures du flux. api.mainnet-beta.solana.com 13904911, solana-rpc.publicnode.com 4698183, solana.drpc.org 0
