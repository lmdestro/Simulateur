# Détails

## Comment c'est compté

- Vrais échanges de Pump.fun, lus sur la blockchain avec environ 6.4 s de retard.
- Chaque ordre part 1.5 s après la décision, plus ce retard. Si le prix a pris plus de 15 % entre-temps, l'achat échoue.
- Frais de Pump.fun : environ 1,25 % à l'achat et à la vente, plus 0.001 SOL de réseau par ordre.
- Mise : 10 % du solde, 50 $ au maximum pour ne pas bouger le prix, 5 trades ouverts au maximum.
- Un jeton est revendu avant de quitter Pump.fun pour PumpSwap : les très gros gains d'après ne sont pas comptés.
- Tout est revendu à chaque changement de session, environ toutes les 5 heures.

## Les quatre portes du post

Jetons avec au moins 10 acheteurs après 30 secondes, et la porte qui les arrête.

| Porte | Éliminés |
|---|---|
| 1. Créateur qui garde trop ou qui a vendu | 77 |
| 2. Achats groupés au lancement | 17 |
| 3. Pas assez de gros ou de bons portefeuilles | 27 |
| 4. Volume qui n'accélère pas | 12 |
| **Achats demandés** | 18 |

15 bons portefeuilles repérés sur 1120 suivis.

## Pourquoi les trades se ferment

| Joueur | Raison | Nombre | Résultat |
|---|---|---|---|
| Copie du post | stop | 12 | -23.24 $ |
| Copie du post | recul du sommet | 1 | +2.96 $ |
| Copie du post | achat raté, prix parti trop vite | 1 | -0.06 $ |
| Notre bot | achat raté, prix parti trop vite | 0 | -0.00 $ |
| Hasard | stop | 6 | -20.22 $ |
| Hasard | recul du sommet | 2 | +3.05 $ |
| Hasard | achat raté, prix parti trop vite | 1 | -0.06 $ |

## Et si on achetait tout ?

| Sortie | Essais | Gagnants | Moyenne |
|---|---|---|---|
| post | 271 | 9 % | -29.8 % |
| court | 329 | 16 % | -25.5 % |
| large | 182 | 13 % | -39.0 % |

## Journal


Technique : 0 coupures du flux. api.mainnet-beta.solana.com 3075402, solana-rpc.publicnode.com 1604971, solana.drpc.org 0
