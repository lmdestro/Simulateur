# Détails

## Comment c'est compté

- Vrais échanges de Pump.fun, lus sur la blockchain avec environ 1.0 s de retard.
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
| 1. Créateur qui garde trop ou qui a vendu | 434 |
| 2. Achats groupés au lancement | 139 |
| 3. Pas assez de gros ou de bons portefeuilles | 166 |
| 4. Volume qui n'accélère pas | 38 |
| **Achats demandés** | 52 |

239 bons portefeuilles repérés sur 5842 suivis.

## Pourquoi les trades se ferment

| Joueur | Raison | Nombre | Résultat |
|---|---|---|---|
| Ta règle 50 → 100 | jeton mort | 17 | -65.59 $ |
| Ta règle 50 → 100 | durée | 1 | -2.17 $ |
| Ta règle 50 → 100 | 100 détenteurs | 20 | +10.94 $ |
| Ta règle 50 → 100 | achat raté, prix parti trop vite | 9 | -0.54 $ |
| Ta règle + stop 30 % | stop | 31 | -82.29 $ |
| Ta règle + stop 30 % | jeton mort | 3 | -1.91 $ |
| Ta règle + stop 30 % | 100 détenteurs | 18 | +11.72 $ |
| Ta règle + stop 30 % | achat raté, prix parti trop vite | 10 | -0.60 $ |
| Copie du post | stop | 36 | -48.80 $ |
| Copie du post | changement de session | 5 | -2.55 $ |
| Copie du post | durée | 2 | -0.82 $ |
| Copie du post | recul du sommet | 3 | +13.02 $ |
| Copie du post | achat raté, prix parti trop vite | 4 | -0.24 $ |
| Notre bot | achat raté, prix parti trop vite | 0 | -0.00 $ |
| Hasard | stop | 29 | -70.22 $ |
| Hasard | changement de session | 4 | -2.97 $ |
| Hasard | durée | 4 | -2.79 $ |
| Hasard | recul du sommet | 4 | +10.69 $ |
| Hasard | achat raté, prix parti trop vite | 4 | -0.24 $ |

## Ce que notre bot a appris

Appris sur 973 essais, vérifié sur 418 plus récents. Sortie choisie : large.

| Mesure | Effet |
|---|---|
| prix | 📈 +30.3 |
| recul du sommet | 📈 +9.7 |
| hausse 30 s | 📈 +5.1 |
| remplissage | 📉 -4.7 |
| argent entré | 📉 -4.7 |
| achats 30 s | 📈 +4.2 |
| acheteurs | 📉 -3.2 |
| part des 10 plus gros | 📉 -2.6 |
| âge | 📈 +2.1 |
| bons portefeuilles | 📉 -1.6 |

## Et si on achetait tout ?

| Sortie | Essais | Gagnants | Moyenne |
|---|---|---|---|
| post | 1677 | 10 % | -22.0 % |
| court | 1847 | 14 % | -19.4 % |
| large | 1416 | 12 % | -24.3 % |

## Journal


Technique : 0 coupures du flux. api.mainnet-beta.solana.com 8542446, solana-rpc.publicnode.com 3260157, solana.drpc.org 0
