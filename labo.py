"""Le labo : mesures à la seconde, stratégies de scalping, recherche et corrections."""
import ctypes
import math
import random
import subprocess
import threading
import time
from pathlib import Path

import numpy as np

ICI = Path(__file__).parent
FEN = (5, 10, 20, 30, 60, 120, 300, 600)
MEMOIRE = 900                       # secondes servant à mesurer l'agitation normale
RETARD = 2                          # secondes entre le signal et l'entrée
ACTIVATION = 0.0001
RAISONS = ("stop", "stop suiveur", "objectif", "durée", "liquidation")
# Techniques connues des scalpeurs professionnels, chacune jouable dans les deux sens.
FAMILLES = {
    "elan": ("suivre l'élan", "jouer le retour après un élan"),
    "cassure": ("suivre la cassure du plus haut ou du plus bas", "jouer la fausse cassure"),
    "flux": ("suivre les acheteurs ou vendeurs agressifs", "jouer contre les acheteurs ou vendeurs agressifs"),
    "vwap": ("s'éloigner du prix moyen (VWAP)", "revenir vers le prix moyen (VWAP)"),
    "moyennes": ("suivre le croisement des moyennes", "jouer contre le croisement des moyennes"),
    "meneur": ("rattraper le Bitcoin", "jouer contre l'écart avec le Bitcoin"),
}


def compiler():
    so = ICI / "moteur.so"
    if not so.exists() or so.stat().st_mtime < (ICI / "moteur.c").stat().st_mtime:
        subprocess.run(["gcc", "-O3", "-shared", "-fPIC", "-o", str(so), str(ICI / "moteur.c"), "-lm"], check=True)
    f = ctypes.CDLL(str(so)).rejouer
    f.restype = ctypes.c_int
    return f


REJOUER = compiler()


def somme(x, w):
    s = np.cumsum(np.concatenate([np.zeros(1), x]))
    r = np.empty(len(x))
    r[w - 1:] = s[w:] - s[:-w]
    r[:w - 1] = s[1:w]
    return r


def avant(x, w, f):
    """Maximum ou minimum des w secondes précédentes, seconde en cours exclue."""
    r, pas = x.copy(), 1
    while pas < w:
        d = min(pas, w - pas)
        r[d:] = f(r[d:], r[:-d].copy())
        pas += d
    return np.concatenate([x[:1], r[:-1]])


def ema(x, w):
    a, r, v = 2 / (w + 1), np.empty(len(x)), x[0]
    for i, y in enumerate(x.tolist()):
        v += a * (y - v)
        r[i] = v
    return r


class Donnees:
    """Bougies d'une seconde : X = {coin: tableau 6 x n (ouverture, haut, bas, clôture, volume, volume acheteur)}."""
    def __init__(self, X, meneur="BTC"):
        self.X, self.coins, self.meneur, self.cache, self.verrou = X, list(X), meneur, {}, threading.Lock()
        self.n = min(x.shape[1] for x in X.values())
        self.sigma = {}
        for c, x in X.items():
            r = np.diff(np.log(x[3]), prepend=math.log(x[3, 0]))
            self.sigma[c] = np.maximum(np.sqrt(somme(r * r, MEMOIRE) / MEMOIRE), 1e-6)

    def mesure(self, c, nom, w):
        k = (c, nom, w)
        if k not in self.cache:
            m = np.nan_to_num(self._calcul(c, nom, w)).astype(np.float32)
            self.cache[k] = np.ascontiguousarray(m)
        return self.cache[k]

    def _calcul(self, c, nom, w):
        o, h, l, p, v, a = self.X[c]
        ech = self.sigma[c] * math.sqrt(w)
        if nom == "elan":
            return np.log(p / np.concatenate([np.full(w, p[0]), p[:-w]])) / ech
        if nom == "cassure":
            haut, bas = avant(h, w, np.maximum), avant(l, w, np.minimum)
            return np.where(p > haut, 1 + np.log(p / haut) / ech * 5, np.where(p < bas, -1 + np.log(p / bas) / ech * 5, 0))
        if nom == "flux":
            f = somme(2 * a - v, w) / np.maximum(somme(v, w), 1e-9)
            return f / np.maximum(np.sqrt(somme(f * f, MEMOIRE) / MEMOIRE), 0.02)
        if nom == "vwap":
            return np.log(p / (somme((h + l + p) / 3 * v, w) / np.maximum(somme(v, w), 1e-9)).clip(l.min(), h.max())) / ech * 1.5
        if nom == "moyennes":
            return np.log(ema(p, max(2, w // 4)) / ema(p, w)) / ech * 3
        if nom == "meneur":
            return self.mesure(self.meneur, "elan", w) - self.mesure(c, "elan", w)
        if nom == "volume":
            return somme(v, w) / w / np.maximum(somme(v, MEMOIRE) / MEMOIRE, 1e-9)
        raise KeyError(nom)


def faux_marche(X, graine=None):
    """Mêmes secousses, direction tirée à pile ou face chaque seconde : aucun signal n'y est réel."""
    n = min(x.shape[1] for x in X.values())
    s = np.random.default_rng(graine).choice((-1.0, 1.0), n)
    F = {}
    for c, x in X.items():
        o, h, l, p, v, a = x[:, -n:]
        saut = np.log(o / np.concatenate([o[:1], p[:-1]]))
        lo, lh, ll = np.cumsum(s * (np.log(p / o) + saut)), np.log(h / o), np.log(l / o)
        cl = lo
        ou = cl - s * np.log(p / o)
        F[c] = np.array([np.exp(ou) * o[0], np.exp(ou + np.where(s > 0, lh, -ll)) * o[0], np.exp(ou + np.where(s > 0, ll, -lh)) * o[0],
                         np.exp(cl) * o[0], v, np.where(s > 0, a, v - a)])
    return F


def borner(r, cout):
    """Garde une stratégie dans des limites jouables : le stop doit toujours passer avant la liquidation à x100."""
    r = dict(r)
    lim = lambda v, a, b: min(b, max(a, float(v)))
    r["seuil"] = round(lim(r["seuil"], 0.8, 6), 2)
    r["stop"] = round(lim(r["stop"], 0.03, 0.7), 3)          # en % du prix
    r["objectif"] = round(lim(r["objectif"], cout * 100 + 0.03, 2), 3)
    r["suiveur"] = round(lim(r["suiveur"], 0.02, 1), 3)
    r["duree"] = int(lim(r["duree"], 15, 600))
    return r


def inventer(cout):
    r = {"famille": random.choice(list(FAMILLES)), "w": random.choice(FEN), "seuil": random.uniform(1, 3.5), "sens": random.choice((1, -1)),
         "stop": random.choice((0.05, 0.08, 0.12, 0.18, 0.28, 0.45)), "objectif": random.choice((0.08, 0.13, 0.2, 0.35, 0.6, 1)),
         "suiveur": random.choice((0.04, 0.07, 0.12, 0.2, 0.35, 0.7)), "duree": random.choice((20, 45, 90, 180, 360, 600)),
         "tendance": None, "volume": None}
    if random.random() < 0.45:
        r["tendance"] = [random.choice((120, 300, 600)), random.choice((0, 0.5, 1, -3))]      # -3 : filtre presque neutre
    if random.random() < 0.45:
        r["volume"] = [random.choice((5, 10, 30, 60)), random.choice((0.7, 1.2, 1.8, 3))]
    return borner(r, cout)


def muter(r, cout):
    r = dict(r)
    for _ in range(random.choice((1, 1, 2))):
        q = random.random()
        if q < 0.5:
            k = random.choice(("seuil", "stop", "objectif", "suiveur", "duree"))
            r[k] *= random.uniform(0.6, 1.6)
        elif q < 0.65:
            r["w"] = random.choice(FEN)
        elif q < 0.8:
            r["tendance"] = random.choice((None, [random.choice((120, 300, 600)), random.choice((0, 0.5, 1))]))
        elif q < 0.95:
            r["volume"] = random.choice((None, [random.choice((5, 10, 30, 60)), random.choice((0.7, 1.2, 1.8, 3))]))
        else:
            r["sens"] *= -1
    return borner(r, cout)


def cle(r):
    return (r["famille"], r["w"], r["sens"], r["seuil"], r["stop"], r["objectif"], r["suiveur"], r["duree"], str(r["tendance"]), str(r["volume"]))


def decrire(r):
    x = f"{FAMILLES[r['famille']][0 if r['sens'] > 0 else 1]} sur {r['w']} s (force {r['seuil']:g})"
    if r["tendance"]:
        x += f", tendance {r['tendance'][0] // 60} min ≥ {r['tendance'][1]:g}"
    if r["volume"]:
        x += f", volume ≥ {r['volume'][1]:g} fois la normale"
    return x + f" ; stop {r['stop']:g} %, objectif {r['objectif']:g} %, suiveur {r['suiveur']:g} %, {r['duree']} s maximum"


def signal(r, D, c, t=-1):
    x = D.mesure(c, r["famille"], r["w"])[t]
    s = (1 if x >= r["seuil"] else -1 if x <= -r["seuil"] else 0) * r["sens"]
    if s and r["tendance"] and not D.mesure(c, "elan", r["tendance"][0])[t] * s >= r["tendance"][1]:
        return 0
    if s and r["volume"] and not D.mesure(c, "volume", r["volume"][0])[t] >= r["volume"][1]:
        return 0
    return int(s)


def P(x, t=ctypes.c_double):
    return x.ctypes.data_as(ctypes.POINTER(t))


def rejouer(r, D, couts):
    """Tous les trades de la stratégie : (seconde, gain en fraction du prix, meilleur moment, raison)."""
    lots, d = [], ctypes.c_double
    for c in D.coins:
        if r["famille"] == "meneur" and c == D.meneur:
            continue
        x, M = D.X[c], 6000
        q, g, m, z = np.empty(M, np.int32), np.empty(M), np.empty(M), np.empty(M, np.int32)
        f = D.mesure(c, r["famille"], r["w"])
        te = D.mesure(c, "elan", r["tendance"][0]) if r["tendance"] else None
        vo = D.mesure(c, "volume", r["volume"][0]) if r["volume"] else None
        F = ctypes.c_float
        k = REJOUER(D.n, P(x[0]), P(x[1]), P(x[2]), P(x[3]), P(f, F), d(r["seuil"]), r["sens"],
                    P(te, F) if te is not None else None, d(r["tendance"][1] if r["tendance"] else 0),
                    P(vo, F) if vo is not None else None, d(r["volume"][1] if r["volume"] else 0),
                    d(r["stop"] / 100), d(r["objectif"] / 100), d(r["suiveur"] / 100), d(couts[c] + ACTIVATION), r["duree"], d(couts[c]), d(1 / 100),
                    1500, RETARD, M, P(q, ctypes.c_int), P(g), P(m), P(z, ctypes.c_int))
        lots.append((q[:k], g[:k], m[:k], z[:k]))
    return [np.concatenate(y) for y in zip(*lots)]


def evaluer(r, D, couts):
    """Note = solidité du gain moyen, la plus faible entre la période d'apprentissage (70 %) et le contrôle (30 % récents)."""
    q, g, m, z = rejouer(r, D, couts)
    coupe = 1500 + (D.n - 1500) * 0.7
    res = []
    for masque, mini in ((q < coupe, 30), (q >= coupe, 15)):
        x, y = g[masque] * 100, q[masque]
        if len(x) < mini:
            return None
        blocs = np.unique(y // max(60, r["duree"]), return_inverse=True)[1]    # trades simultanés = un seul avis
        moy = np.bincount(blocs, x) / np.bincount(blocs)
        if len(moy) < mini * 0.6:
            return None
        res.append((float(moy.mean() / (moy.std() + 0.02) * math.sqrt(len(moy))), float(x.mean()), len(x), float((x > 0).mean() * 100)))
    return {"note": min(res[0][0], res[1][0]), "appris": res[0], "controle": res[1], "par_jour": len(g) / max(1, D.n - 1500) * 86400}


class Labo:
    def __init__(self, couts, garder=(), barre=0.0):
        self.couts, self.garder, self.barre_memoire = couts, [dict(r) for r in garder], barre * 0.9
        self.D = self.F = None
        self.vrais, self.faux = {}, {}
        self.tests, self.total, self.actif, self.verrou, self.erreur = [0, 0], 0, False, threading.RLock(), ""

    def charger(self, X):
        """Nouvelles données : les meilleures stratégies connues sont toutes renotées."""
        D, F = Donnees(X), Donnees(faux_marche(X))
        with self.verrou:
            haut, basf = [r for r, _ in self.classement(150)] + self.garder, [r for r, _ in sorted(self.faux.values(), key=lambda z: -z[1]["note"])[:150]]
            if self.tests[1] >= 1500:
                self.barre_memoire = max(self.barre_memoire * 0.97, self.barre())
            self.garder, self.D, self.F, self.vrais, self.faux = [], D, F, {}, {}
        for r in haut:
            self.essayer(r, True)
        for r in basf:
            self.essayer(r, False)

    def essayer(self, r, vrai=True):
        r = borner(r, max(self.couts.values()))
        with self.verrou:
            D, table = (self.D, self.vrais) if vrai else (self.F, self.faux)
        j = evaluer(r, D, self.couts)
        with self.verrou:
            self.tests[0 if vrai else 1] += 1
            self.total += vrai
            if j:
                table[cle(r)] = (r, j)
                if len(table) > 1200:
                    for k in sorted(table, key=lambda k: table[k][1]["note"])[:600]:
                        del table[k]
        return j

    def classement(self, n=20):
        with self.verrou:
            return sorted(self.vrais.values(), key=lambda z: -z[1]["note"])[:n]

    def barre(self):
        with self.verrou:
            return max([self.barre_memoire, 1.5] + [j["note"] for _, j in self.faux.values()])

    def solide(self, j):
        """Vraiment mieux que la chance : positive partout et au-dessus de tout ce que le faux marché a produit."""
        return bool(j) and self.tests[1] >= 1500 and j["note"] > max(4, 1.25 * self.barre()) and j["appris"][1] > 0 and j["controle"][1] > 0

    def tour(self):
        for vrai in (True, False):                       # autant d'essais sur le vrai et sur le faux marché
            with self.verrou:
                t = self.vrais if vrai else self.faux
                haut = sorted(t.values(), key=lambda z: -z[1]["note"])[:40]
            c = max(self.couts.values())
            self.essayer(muter(random.choice(haut)[0], c) if haut and random.random() < 0.6 else inventer(c), vrai)

    def demarrer(self):
        def boucle():
            while self.actif:
                try:
                    self.tour()
                except Exception as err:
                    self.erreur = f"{type(err).__name__} : {err}"
                    time.sleep(1)
                time.sleep(0.002)
        self.actif = True
        threading.Thread(target=boucle, daemon=True).start()

    def choisir(self, prises=(), bannies=()):
        """Meilleure stratégie d'une famille pas encore en jeu."""
        for r, j in self.classement(1200):
            if (r["famille"], r["sens"]) not in prises and (r["famille"], r["w"], r["sens"]) not in bannies:
                return dict(r), j
        return None

    def corriger(self, r, trades):
        """Diagnostic des derniers trades, puis essais ciblés sur la cause. Renvoie (recette, note, explication)."""
        c = max(self.couts.values())
        T = trades[-12:]
        pertes = [x for x in T if x["gain"] <= 0]
        part = lambda f: sum(map(f, pertes)) / max(1, len(pertes))
        pistes = []
        if part(lambda x: x["raison"] == "liquidation") >= 0.25:
            pistes.append(("trop de liquidations : stop plus court", [{"stop": r["stop"] * k} for k in (0.5, 0.65, 0.8)]))
        if part(lambda x: x["mieux"] >= x["cout"] * 1.5) >= 0.4:
            pistes.append(("des gains rendus : suiveur ou objectif plus proche", [{"suiveur": r["suiveur"] * a, "objectif": r["objectif"] * b} for a in (0.4, 0.65, 1) for b in (0.5, 0.75, 1)]))
        if part(lambda x: x["raison"] == "durée") >= 0.4:
            pistes.append(("le prix ne bouge pas assez : volume exigé ou plus de temps", [{"volume": [w, v]} for w in (10, 60) for v in (1.8, 3)] + [{"duree": r["duree"] * 2}]))
        if part(lambda x: x["mieux"] < x["cout"]) >= 0.5:
            pistes.append(("mauvaise direction dès l'entrée : signal plus exigeant, tendance ou sens inverse",
                           [{"seuil": r["seuil"] * k} for k in (1.25, 1.6, 2)] + [{"tendance": [w, v]} for w in (120, 600) for v in (0, 1)] + [{"sens": -r["sens"]}]))
        if not pistes:
            pistes.append(("pertes sans cause nette : réglages voisins", []))
        essais = [({**r, **k}, nom) for nom, L in pistes for k in L] + [(muter(r, c), pistes[0][0]) for _ in range(30)]
        notes = [(j["note"], borner(q, c), nom, j) for q, nom in essais for j in [self.essayer(q)] if j and cle(borner(q, c)) != cle(r)]
        if not notes:
            return None
        note, q, nom, j = max(notes, key=lambda z: z[0])
        return q, j, nom
