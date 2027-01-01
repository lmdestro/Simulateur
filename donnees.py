"""Prix publics de Binance, sans compte ni clé."""
import json, time, urllib.request, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np

COINS = ["BTC", "ETH", "SOL", "XRP", "BNB", "DOGE", "ADA", "LINK", "AVAX", "LTC"]
API = "https://data-api.binance.vision/api/v3/"
HEURES = 8 * 365 * 24


def lire(chemin, essais=4):
    for k in range(essais):
        try:
            with urllib.request.urlopen(API + chemin, timeout=15) as r:
                return json.load(r)
        except Exception as e:
            err = e
            time.sleep(1 + 2 * k)
    raise err


def bougies(c, debut, fin, pas="1h", sec=3600):
    L, t = [], debut
    while t < fin:
        x = lire(f"klines?symbol={c}USDT&interval={pas}&startTime={int(t * 1000)}&endTime={int(fin * 1000) - 1}&limit=1000")
        if not x:
            break
        L += x
        t = x[-1][0] / 1000 + sec
        if len(x) < 1000:
            break
    return np.array([[float(v) for v in k[:6]] for k in L]) if L else np.zeros((0, 6))


def grille(Z, debut, fin):
    """Toutes les cryptos sur les mêmes heures ; une heure manquante garde le dernier prix, sans volume."""
    t = np.arange(debut, fin, 3600)
    X = np.full((len(Z), 5, len(t)), np.nan)
    for a, z in enumerate(Z):
        if len(z):
            i = ((z[:, 0] / 1000 - debut) // 3600).astype(int)
            X[a, :, i] = z[:, 1:6]
        trous = np.isnan(X[a, 3])
        if trous.any() and not trous.all():
            i = np.maximum.accumulate(np.where(trous, 0, np.arange(len(t))))
            q = trous & (np.arange(len(t)) > np.argmin(trous))
            X[a, :4, q] = X[a, 3, i[q]][:, None]
            X[a, 4, q] = 0
    return X, t


def histoire(heures=None):
    fin = int(time.time()) // 3600 * 3600
    debut = fin - (heures or HEURES) * 3600
    with ThreadPoolExecutor(5) as p:
        return grille(list(p.map(lambda c: bougies(c, debut, fin), COINS)), debut, fin)


if __name__ == "__main__":      # mode recherche : montre les résultats des 75 % connus, jamais la partie cachée
    import idees, examen
    X, t = histoire()
    D = idees.Prix(X, t, COINS)
    print("heures", D.C.shape, "trous", int((X[:, 4] == 0).sum()), "absents", int(np.isnan(X[:, 3]).sum()))
    for i in idees.IDEES.values():
        z = examen.recherche(D, i)
        print(f"{i['nom']:18} n {z['n']:4} moy {z['moyenne']:+.3f} pf {z['pf']:.2f} gagn {z['gagnants']:.2f} tiers {[round(x, 3) for x in z['tiers']]} jum {[(round(a, 3), b) for a, b in z['jumeaux']]} hasard {z['hasard']:.3f} chute {z['chute']:.3f} | {z['refus']}", flush=True)
