"""Le modèle complet : il regarde tous les indicateurs à la fois et apprend le poids de chacun.
Il n'apprend que sur les 60 % les plus anciens des prix ; le contrôle et l'examen restent inconnus pour lui."""
import numpy as np

import atelier as A

FENETRES = (5, 20, 60, 300)                 # 50 s, 3 min 20, 10 min, 50 min
HORIZONS = (6, 18, 30)                      # ce qu'il prévoit : 1, 3 ou 5 minutes
AMBIANCES = (("volume", 20), ("agitation", 60), ("efficacite", 60), ("adx", 60))
PORTEURS = ("elan", "flux", "vwap", "bollinger", "meneur")      # leur effet dépend de l'ambiance : on le laisse varier


def horizon(w):
    return HORIZONS[0] if w <= 10 else HORIZONS[1] if w <= 30 else HORIZONS[2]


def colonnes():
    base = [(f, w) for f in A.DIRECTION if f != "modele" for w in FENETRES]
    return [(f, w, None) for f, w in base] + [(f, w, x) for f in PORTEURS for w in (5, 20, 60) for x in AMBIANCES]


COLONNES = colonnes()


def matrice(D, c, zone):
    M = np.empty((zone.stop - zone.start, len(COLONNES)), np.float32)
    for j, (f, w, x) in enumerate(COLONNES):
        v = D.mesure(c, f, w)[zone]
        if x:                                               # croisement avec l'ambiance, centrée sur 1
            v = v * (np.clip(D.mesure(c, *x)[zone], 0, 4) - 1)
        M[:, j] = np.clip(v, -6, 6)
    return M


def apprendre(D, debut, fin, controle):
    """Régression régularisée. Le résultat à prévoir est compté en « agitations normales », pour que les jours calmes et agités pèsent pareil."""
    n = len(COLONNES)
    G, cibles, ech = np.zeros((n, n)), {h: np.zeros(n) for h in HORIZONS}, np.zeros(n)
    total = 0
    for c in D.coins:
        z = slice(debut, fin - max(HORIZONS) - 2)
        M = matrice(D, c, z).astype(np.float64)
        lp = np.log(D.X[c][3])
        G += M.T @ M
        ech += (M ** 2).sum(0)
        total += len(M)
        for h in HORIZONS:
            y = (lp[z.start + h:z.stop + h] - lp[z]) / (D.sigma[c][z] * np.sqrt(h))
            cibles[h] += M.T @ np.clip(y, -4, 4)
    ech = np.sqrt(ech / total) + 1e-6                       # pas de moyenne retirée : hausse et baisse restent symétriques
    G = G / np.outer(ech, ech) / total
    res = {"poids": {}, "echelle": {}, "qualite": {}, "force": {}}
    for h in HORIZONS:
        b = cibles[h] / ech / total
        w = np.linalg.solve(G + np.eye(n) * 0.3, b) / ech
        res["poids"][h], res["force"][h] = w.astype(np.float32), w * ech      # force : poids à échelle égale
    P = {h: [] for h in HORIZONS}
    R = {h: [] for h in HORIZONS}
    for c in D.coins:                                       # qualité mesurée sur le contrôle, que le modèle n'a pas appris
        z = slice(fin, controle - max(HORIZONS) - 2)
        M, lp = matrice(D, c, z), np.log(D.X[c][3])
        for h in HORIZONS:
            P[h].append(M @ res["poids"][h])
            R[h].append(np.clip((lp[z.start + h:z.stop + h] - lp[z]) / (D.sigma[c][z] * np.sqrt(h)), -4, 4))
    for h in HORIZONS:
        p, y = np.concatenate(P[h]), np.concatenate(R[h])
        res["echelle"][h] = float(p.std()) + 1e-9
        res["qualite"][h] = float(np.corrcoef(p, y)[0, 1])
    return res


def prevoir(D, c, w):
    if not D.modele:
        return np.zeros(D.X[c].shape[1], np.float32)
    h = horizon(w)
    return matrice(D, c, slice(0, D.X[c].shape[1])) @ D.modele["poids"][h] / D.modele["echelle"][h]


def principaux(m, h, n=8):
    """Ce qui pèse le plus dans sa décision."""
    w = m["force"][h]
    noms = {**A.DIRECTION, **A.AMBIANCE}
    return [f"{noms[COLONNES[j][0]]} {A.duree(COLONNES[j][1])}" + (f" selon {noms[COLONNES[j][2][0]]}" if COLONNES[j][2] else "") + (" (à suivre)" if w[j] > 0 else " (à contre-pied)") for j in np.argsort(-np.abs(w))[:n]]
