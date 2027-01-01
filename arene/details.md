# Détails

## Comment c'est compté

- Vrais échanges de Pump.fun, lus sur la blockchain avec environ 1.1 s de retard.
- Chaque ordre part 1.5 s après la décision, plus ce retard. Si le prix a pris plus de 15 % entre-temps, l'achat échoue.
- Frais de Pump.fun : environ 1,25 % à l'achat et à la vente, plus 0.001 SOL de réseau par ordre.
- Mise : 10 % du solde, 50 $ au maximum pour ne pas bouger le prix, 5 trades ouverts au maximum.
- Un jeton est revendu avant de quitter Pump.fun pour PumpSwap : les très gros gains d'après ne sont pas comptés.
- Tout est revendu à chaque changement de session, environ toutes les 5 heures.

## Les quatre portes du post

Jetons avec au moins 10 acheteurs après 30 secondes, et la porte qui les arrête.

| Porte | Éliminés |
|---|---|
| 1. Créateur qui garde trop ou qui a vendu | 30 |
| 2. Achats groupés au lancement | 5 |
| 3. Pas assez de gros ou de bons portefeuilles | 7 |
| 4. Volume qui n'accélère pas | 7 |
| **Achats demandés** | 9 |

2 bons portefeuilles repérés sur 32 suivis.

## Pourquoi les trades se ferment

| Joueur | Raison | Nombre | Résultat |
|---|---|---|---|
| Copie du post | stop | 7 | -12.62 $ |
| Copie du post | recul du sommet | 1 | +2.96 $ |
| Copie du post | achat raté, prix parti trop vite | 1 | -0.06 $ |
| Notre bot | achat raté, prix parti trop vite | 0 | -0.00 $ |
| Hasard | stop | 2 | -4.12 $ |
| Hasard | recul du sommet | 1 | +1.22 $ |
| Hasard | achat raté, prix parti trop vite | 0 | -0.00 $ |

## Et si on achetait tout ?

| Sortie | Essais | Gagnants | Moyenne |
|---|---|---|---|
| post | 87 | 9 % | -29.2 % |
| court | 98 | 12 % | -30.7 % |
| large | 55 | 11 % | -38.8 % |

## Journal


Technique : 0 coupures du flux. api.mainnet-beta.solana.com 1185034, solana-rpc.publicnode.com 518503, solana.drpc.org 0
