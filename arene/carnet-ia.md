# Ce que l'IA apprend

Tous les 5 trades, si ça ne marche pas (solde sous le départ ou derniers trades perdants), elle cherche pourquoi et réécrit ses règles.

## Version 1 (au départ)

Résultat avec ces règles : aucun trade.

Son bilan : Règles classiques de trader professionnel, données au départ.

- Suivre la tendance : long si 4h et 24h montent, short si 4h et 24h baissent, rien si elles se contredisent
- Entrer sur une pause, pas sur un excès : RSI entre 40 et 60 ; jamais de long au-dessus de 70 ni de short sous 30
- Risquer 2 % du capital au plus par trade : mise_pct x levier x stop_pct / 100 ne dépasse pas 2
- Objectif au moins 2 fois plus grand que le stop, et stop plus large que l'agitation sur 1h
- Levier 3 par défaut, 5 si le volume dépasse 1,5 fois la normale, 10 seulement avec un stop de 1 % ou moins
- 3 positions au plus, et fermer si la tendance 1h et 4h se retourne contre la position

