"""Les épreuves : sept ans pour juger, la dernière année cachée, qu'on n'ouvre qu'une seule fois par idée."""
import zlib
import numpy as np

FRAIS, GLISSE, FINANCEMENT = 0.0005, 0.0001, 0.0001      # OKX : 0,05 % par ordre ; glissement 0,01 % ; financement 0,01 % toutes les 8 h, toujours contre nous
CACHE, DEBUT = 8760, 750


def limite(D):
    """Début de la partie cachée."""
    n = D.C.shape[1]
    return n - min(CACHE, (n - DEBUT) // 4)


def cout(heures_paiement, glisse):
    return 2 * (FRAIS + GLISSE * glisse) + FINANCEMENT * heures_paiement


def jouer(D, c, i, sens, duree, k, glisse=3, retard=0):
    """Signal à la clôture de l'heure i, entrée à l'ouverture suivante. Renvoie (résultat en nombre de risques, sortie)."""
    a = i + 1 + retard
    b = a + duree
    if b >= D.C.shape[1]:
        return None
    e, d = D.O[c, a], k * D.atr[c, i]
    if not (e > 0 and d > 0):
        return None
    d = min(d, .25)
    s = e * (1 - sens * d)
    X = D.L[c, a:b] <= s if sens > 0 else D.H[c, a:b] >= s
    if X.any():
        j = a + int(X.argmax())
        p = (min if sens > 0 else max)(s, D.O[c, j])      # si le prix saute par-dessus le stop, on sort au prix du saut
        b = j + 1
    else:
        p = D.O[c, b]
    paie = int(D.t[min(b, len(D.t) - 1)] // 28800 - D.t[a] // 28800)
    return ((p / e - 1) * sens - cout(paie, glisse)) / (d + cout(0, glisse)), b


def signaux(D, idee, fin=None):
    S, F = idee["signal"](D)
    S = S.copy()
    S[:, :DEBUT] = 0
    c, i = np.nonzero(S[:, :fin])
    o = np.lexsort((-F[c, i], i))
    return [(int(i[x]), int(c[x]), int(S[c[x], i[x]])) for x in o]


def parcours(D, idee, E, debut, fin, **kw):
    """Un seul trade à la fois par idée, comme en direct. Les trades qui débordent de la période sont écartés."""
    libre, R = 0, []
    for i, c, s in E:
        if i < debut or i < libre:
            continue
        r = jouer(D, c, i, s, idee["duree"], idee["stop"], **kw)
        if r is None or i + 1 + kw.get("retard", 0) + idee["duree"] >= fin:
            continue
        R.append((i, c, s, r[0]))
        libre = r[1]
    return R


def chiffres(R):
    x = np.array([r[3] for r in R])
    if not len(x):
        return {"n": 0, "moyenne": 0.0, "gagnants": 0.0, "pf": 0.0, "chute": 0.0}
    s = np.cumsum(x) * .005
    return {"n": len(x), "moyenne": float(x.mean()), "gagnants": float((x > 0).mean()), "pf": float(x[x > 0].sum() / max(1e-9, -x[x < 0].sum())), "chute": float((np.maximum.accumulate(np.r_[0, s]) - np.r_[0, s]).max())}


def jumeau(E, k, duree):
    """Les mêmes trades décalés de k heures ; on jette ceux qui tombent sur un vrai signal."""
    vrais = {}
    for i, c, _ in E:
        vrais.setdefault(c, []).append(i)
    res = []
    for i, c, s in E:
        v = np.array(vrais[c])
        if i + k >= DEBUT and np.abs(v - (i + k)).min() >= min(duree, abs(k)):
            res.append((i + k, c, s))
    return sorted(res)


def recherche(D, idee):
    """Première épreuve, sur les 75 % connus."""
    n = D.C.shape[1]
    lim = limite(D)
    E = signaux(D, idee, lim)
    R = parcours(D, idee, E, DEBUT, lim)
    z = chiffres(R)
    z["tiers"] = [chiffres([r for r in R if DEBUT + (lim - DEBUT) * k / 3 <= r[0] < DEBUT + (lim - DEBUT) * (k + 1) / 3])["moyenne"] for k in range(3)]
    z["jumeaux"] = [(lambda q: (q["moyenne"], q["n"]))(chiffres(parcours(D, idee, jumeau(E, k, idee["duree"]), DEBUT, lim))) for k in (idee["jumeau"],)]      # seulement plus tard : un jumeau avancé profite du mouvement qui a déclenché le signal
    g = np.random.default_rng(zlib.crc32(idee["nom"].encode()))
    sup = 0
    for _ in range(200):                                  # mêmes cryptos, mêmes sens, heures tirées au sort
        x = [jouer(D, c, int(g.integers(DEBUT, lim - idee["duree"] - 2)), s, idee["duree"], idee["stop"]) for _, c, s, _ in R]
        sup += bool(x) and np.mean([y[0] for y in x if y]) >= z["moyenne"]
    z["hasard"] = sup / 200 if R else 1.0
    z["refus"] = next((m for ok, m in (
        (z["n"] >= 90, f"pas assez de cas : {z['n']} sur 90"), (z["moyenne"] > 0, "perdante une fois les frais payés"), (sum(x > 0 for x in z["tiers"]) >= 2, "ne gagne que sur une période"),
        (z["pf"] >= 1.2, f"gains trop faibles face aux pertes ({z['pf']:.2f} pour 1, il faut 1,20)"), (all(z["moyenne"] > m for m, k in z["jumeaux"] if k >= 20), "un faux signal décalé fait aussi bien"),
        (z["hasard"] <= .05, f"le hasard fait aussi bien {z['hasard'] * 100:.0f} fois sur 100"), (z["chute"] <= .08, f"chute trop forte : {z['chute'] * 100:.0f} %")) if not ok), None)
    return z


def cache(D, idee):
    """L'examen caché. L'appelant garantit qu'il n'est passé qu'une fois."""
    n = D.C.shape[1]
    lim = limite(D)
    E = signaux(D, idee)
    R = parcours(D, idee, E, lim, n)
    if len(R) < 30:                                        # trop peu de cas : on ne regarde pas le résultat, l'examen reste fermé
        return {"n": len(R), "attente": True, "refus": f"seulement {len(R)} cas cachés sur 30"}
    z = chiffres(R)
    z["retard"] = chiffres(parcours(D, idee, E, lim, n, retard=1))["moyenne"]
    x = sorted((r[3] for r in R), reverse=True)[3:]
    z["sans_top3"] = float(np.mean(x)) if x else 0.0
    z["refus"] = next((m for ok, m in (
        (z["n"] >= 30, f"pas assez de cas cachés : {z['n']} sur 30"), (z["pf"] >= 1.2, f"examen caché raté ({z['pf']:.2f} pour 1, il faut 1,20)"), (z["chute"] <= .08, f"chute trop forte : {z['chute'] * 100:.0f} %"),
        (z["retard"] > 0, "perdante si l'on entre une heure plus tard"), (z["sans_top3"] > 0, "tout le gain vient de 3 trades")) if not ok), None)
    return z
