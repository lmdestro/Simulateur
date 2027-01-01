"""Le mur de risque. Du code simple : aucune stratégie ne peut le contourner ni changer ses limites."""
PAR_TRADE, PAR_FAMILLE, EN_TOUT, TRADES = 0.005, 0.005, 0.015, 4
JOUR, SEMAINE, CHUTE = 0.01, 0.025, 0.05


def taille(solde, distance, cout):
    """Montant de la position pour perdre au plus 0,5 % du solde si le stop est touché, frais compris. Jamais plus que le solde : pas de levier."""
    return min(solde, solde * PAR_TRADE / (distance + cout))


def refuse(solde, sommet, perte_jour, perte_semaine, ouverts, famille, montant, risque, ecart=0.0, ecart_normal=1.0):
    """Renvoie la raison du refus, ou None si le trade est permis. ouverts : liste de (famille, montant, risque)."""
    if solde <= sommet * (1 - CHUTE):
        return "arrêt d'urgence : 5 % sous le sommet"
    if perte_jour <= -JOUR * solde:
        return "1 % perdu aujourd'hui"
    if perte_semaine <= -SEMAINE * solde:
        return "2,5 % perdus cette semaine"
    if len(ouverts) >= TRADES:
        return "déjà 4 trades ouverts"
    if sum(r for f, _, r in ouverts if f == famille) + risque > PAR_FAMILLE * solde * 1.001:
        return "même famille déjà en jeu"
    if sum(r for _, _, r in ouverts) + risque > EN_TOUT * solde * 1.001:
        return "risque total atteint"
    if sum(m for _, m, _ in ouverts) + montant > solde * 1.001:
        return "plus assez d'argent sans levier"
    if ecart > 3 * ecart_normal:
        return "écart achat/vente trop large"
    return None
