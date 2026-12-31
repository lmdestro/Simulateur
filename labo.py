"""Le labo : mesures toutes les 10 secondes, stratégies, recherche et corrections."""
import collections
import ctypes
import json
import math
import random
import subprocess
import threading
import time
from pathlib import Path

import numpy as np

import atelier as A
import modele as MO

ICI = Path(__file__).parent
FEN = (5, 10, 20, 30, 60, 120, 300, 600)
MEMOIRE = 900                       # minutes servant à mesurer l'agitation normale
PAS = A.PAS
ANALYSE = 1                         # il cherche une ouverture à chaque bougie
ATTENTE = 14                        # minutes pendant lesquelles l'ordre placé attend d'être servi
COUT_PLACE = 0.0004                 # entrée et sortie par ordres placés : 0,02 % chacun
CACHE = 2600                        # indicateurs gardés en mémoire, environ 0,5 Mo chacun
EXAMEN = 0.2                        # part la plus récente des prix, jamais montrée à la recherche
ACTIVATION = 0.0001
GLISSEMENT = 0.0001                 # un stop est exécuté un peu moins bien que son niveau
RAISONS = ("stop", "stop suiveur", "objectif", "durée", "liquidation", "retournement")
# Techniques connues des scalpeurs professionnels, chacune jouable dans les deux sens.
FAMILLES = {
    "elan": ("suivre l'élan", "jouer le retour après un élan"),
    "cassure": ("suivre la cassure du plus haut ou du plus bas", "jouer la fausse cassure"),
    "flux": ("suivre les acheteurs ou vendeurs agressifs", "jouer contre les acheteurs ou vendeurs agressifs"),
    "vwap": ("s'éloigner du prix moyen (VWAP)", "revenir vers le prix moyen (VWAP)"),
    "moyennes": ("suivre le croisement des moyennes", "jouer contre le croisement des moyennes"),
    "meneur": ("rattraper le Bitcoin", "jouer contre l'écart avec le Bitcoin"),
    "rsi": ("suivre un RSI fort", "jouer le retour d'un RSI extrême"),
    "bollinger": ("suivre la sortie des bandes de Bollinger", "jouer le retour dans les bandes de Bollinger"),
    "meche": ("suivre le rejet visible dans les mèches", "jouer contre le rejet des mèches"),
    "absorption": ("suivre les gros ordres que le prix n'a pas encore suivis", "jouer l'absorption des gros ordres"),
    "compression": ("suivre la sortie d'une période calme", "jouer contre la sortie d'une période calme"),
    "place": ("suivre un prix en haut ou en bas de sa zone", "jouer support et résistance"),
}


def compiler():
    so = ICI / "moteur.so"
    if not so.exists() or so.stat().st_mtime < (ICI / "moteur.c").stat().st_mtime:
        subprocess.run(["gcc", "-O3", "-shared", "-fPIC", "-o", str(so), str(ICI / "moteur.c"), "-lm"], check=True)
    f = ctypes.CDLL(str(so)).rejouer
    f.moyenne = ctypes.CDLL(str(so)).moyenne_expo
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
    """Maximum ou minimum des w minutes précédentes, minute en cours exclue."""
    r, pas = x.copy(), 1
    while pas < w:
        d = min(pas, w - pas)
        r[d:] = f(r[d:], r[:-d].copy())
        pas += d
    return np.concatenate([x[:1], r[:-1]])


def ema(x, w):
    x, r = np.ascontiguousarray(x, dtype=np.float64), np.empty(len(x))
    REJOUER.moyenne(len(x), P(x), ctypes.c_double(2 / (w + 1)), P(r))
    return r


class Donnees:
    """Bougies de 10 secondes : X = {coin: tableau 6 x n (ouverture, haut, bas, clôture, volume, volume acheteur)}."""
    def __init__(self, X, fin=0, meneur="BTC", reference=None):
        self.X, self.coins, self.meneur, self.cache, self.verrou = X, list(X), meneur, {}, threading.Lock()
        self.recentes = collections.deque()
        self.reference = [c for c in (reference or X) if c in X]      # « tout le marché » veut toujours dire les mêmes cryptos
        self.n, self.fin, self.modele = min(x.shape[1] for x in X.values()), fin, None
        # première bougie, après l'échauffement, qui se termine sur un quart d'heure
        self.debut = 1500 + (-(fin // PAS + 1 - (self.n - 1) + 1500)) % ANALYSE
        self.sigma = {}
        for c, x in X.items():
            r = np.diff(np.log(x[3]), prepend=math.log(x[3, 0]))
            self.sigma[c] = np.maximum(np.sqrt(somme(r * r, MEMOIRE) / MEMOIRE), 1e-6)

    def mesure(self, c, nom, w):
        k = (c, nom, w)
        m = self.cache.get(k)
        if m is None:
            if nom.startswith("f:"):
                m = A.calculer(lambda x, y: self.mesure(c, x, y), json.loads(nom[2:]))
            else:
                m = self._calcul(c, nom, w)
            m = self.cache[k] = np.ascontiguousarray(np.clip(np.nan_to_num(m), -12, 12).astype(np.float32))
            if not nom.startswith("f:") and len(self.cache) > CACHE:                  # mémoire bornée : les indicateurs les plus anciens seront recalculés au besoin
                for v in list(self.cache)[:CACHE // 4]:
                    self.cache.pop(v, None)
            if nom.startswith("f:"):                       # les formules sont innombrables : seules les dernières restent en mémoire
                self.recentes.append(k)
                while len(self.recentes) > 100:
                    self.cache.pop(self.recentes.popleft(), None)
        return m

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
        if nom == "modele":
            return MO.prevoir(self, c, w)
        if nom == "btc":
            return self.mesure(self.meneur, "elan", w)
        if nom == "heure":
            return ((self.fin // PAS - (self.n - 1) + np.arange(len(p))) % (86400 // PAS)) * PAS / 7200
        if nom == "agit24":                                # agitation comparée à celle des dernières 24 h
            s = self.sigma[c]
            return s / np.maximum(somme(s, 1440) / np.minimum(np.arange(len(s)) + 1, 1440), 1e-9)
        if nom == "meneur":
            return self.mesure(self.meneur, "elan", w) - self.mesure(c, "elan", w)
        if nom == "rsi":
            d = np.diff(p, prepend=p[0])
            return (somme(np.maximum(d, 0), w) / np.maximum(somme(np.abs(d), w), 1e-12) - 0.5) * 2 * math.sqrt(w) / 1.4
        if nom == "bollinger":
            q = p / p[0] - 1                                   # recentré : la variance reste précise
            moy = somme(q, w) / w
            return (q - moy) / np.maximum(np.sqrt(np.maximum(somme(q * q, w) / w - moy * moy, 0)), 1e-7)
        if nom == "meche":
            bas, haut = np.minimum(o, p) - l, h - np.maximum(o, p)
            f = somme(bas - haut, w) / p
            return f / np.maximum(np.sqrt(somme(f * f, MEMOIRE) / MEMOIRE), 1e-7)
        if nom == "absorption":
            return self.mesure(c, "flux", w) - self.mesure(c, "elan", w)
        if nom == "compression":
            k = min(MEMOIRE, w * 3)
            r2 = np.diff(np.log(p), prepend=math.log(p[0])) ** 2
            calme = np.sqrt(somme(r2, k) / k)
            calme = np.concatenate([np.full(w, calme[0]), calme[:-w]]) / self.sigma[c]
            return self.mesure(c, "elan", w) * np.clip(1.6 - calme, 0, 1) * 1.6
        if nom == "place":
            haut, bas = avant(h, w, np.maximum), avant(l, w, np.minimum)
            return np.clip((p - bas) / np.maximum(haut - bas, 1e-12) * 2 - 1, -2, 2) * 2
        if nom == "volume":
            return somme(v, w) / w / np.maximum(somme(v, MEMOIRE) / MEMOIRE, 1e-9)
        return A.indicateur(nom, w, self.X[c], self.sigma[c], somme, avant, ema, lambda x, y: self.mesure(c, x, y),
                            lambda x, y: [self.mesure(d, x, y)[-len(p):] for d in self.reference if d != c])


def faux_marche(X, graine=None):
    """Mêmes secousses, direction tirée à pile ou face chaque minute : aucun signal n'y est réel."""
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


def formule(r):
    return json.loads(r["famille"][2:]) if r["famille"].startswith("f:") else [r["famille"], r["w"]]


def ecrire(r, a):
    """Range une formule dans la stratégie ; un indicateur seul garde l'écriture simple."""
    if a[0] in A.DIRECTION:
        r["famille"], r["w"] = a
    else:
        r["famille"], r["w"] = "f:" + json.dumps(a), 0


def idee(r):
    """Deux réglages de la même idée ont la même signature : ils ne comptent pas pour deux stratégies."""
    return "+".join(sorted({x[0] for x in A.feuilles(formule(r))})) + "|" + str(r["sens"])


def technique(r):
    f = r["famille"]
    if not f.startswith("f:"):
        return A.DIRECTION[f] + (" suivi" if r["sens"] > 0 else " à contre-pied")
    return "création " + " + ".join(sorted({{**A.DIRECTION, **A.AMBIANCE}[x[0]] for x in A.feuilles(formule(r))})) + ("" if r["sens"] > 0 else " à contre-pied")


def borner(r, cout):
    """Garde une stratégie dans des limites jouables : le stop doit toujours passer avant la liquidation à x100."""
    r = dict(r)
    lim = lambda v, a, b: min(b, max(a, float(v)))
    r["seuil"] = round(lim(r["seuil"], 0.8, 6), 2)
    r["stop"] = round(lim(r["stop"], 0.05, 0.35), 3)          # en % du prix
    r["objectif"] = round(lim(r["objectif"], cout * 100 + 0.03, 1.2), 3)
    r["suiveur"] = round(lim(r["suiveur"], 0.03, 0.5), 3)
    r["duree"] = int(lim(r["duree"], 3, 30))
    if r["famille"].startswith("f:"):
        r["w"] = 0
    elif r["w"] not in FEN:
        r["w"] = 60
    r["recul"] = -1                                        # toujours une entrée immédiate : la plateforme ne la fait pas payer
    r.setdefault("confirme", None)
    r.setdefault("sortie", None)
    return r


def confirmation():
    return [random.choice(list(A.DIRECTION)), random.choice(FEN), random.choice((-2, -1, 0, 0.7, 1.5))]


def surveillance():
    return [random.choice(("elan", "flux", "moyennes", "vwap", "rsi")), random.choice((30, 60, 120, 300)), random.choice((0.5, 1, 1.5, 2.2))]


def inventer(cout):
    recul = random.choice((-1, -1, 0, 0, 0.05, 0.1, 0.2, 0.35))
    u = random.random()
    f = "modele" if u < 0.2 else "f:" + json.dumps(A.creer()) if u < 0.72 else random.choice(list(A.DIRECTION))
    r = {"recul": recul, "famille": f, "w": random.choice(FEN), "seuil": random.uniform(1, 3.5), "sens": random.choice((1, -1)),
         "stop": random.choice((0.06, 0.09, 0.13, 0.18, 0.25, 0.35)), "objectif": random.choice((0.08, 0.13, 0.2, 0.3, 0.45, 0.8)),
         "suiveur": random.choice((0.04, 0.07, 0.12, 0.2, 0.3, 0.5)), "duree": random.choice((3, 6, 9, 12, 18, 30)),
         "tendance": None, "volume": None}
    if random.random() < 0.45:
        r["tendance"] = [random.choice((120, 300, 600)), random.choice((0, 0.5, 1, -3))]      # -3 : filtre presque neutre
    if random.random() < 0.45:
        r["volume"] = [random.choice((5, 10, 30, 60)), random.choice((0.7, 1.2, 1.8, 3))]
    if random.random() < 0.4:
        r["confirme"] = confirmation()
    if random.random() < 0.4:
        r["sortie"] = surveillance()
    return borner(r, cout)


def croiser(a, b, cout):
    """Crée une stratégie à partir de deux bonnes : la première décide, la seconde confirme ou dit quand sortir."""
    r = dict(a)
    if random.random() < 0.5:                              # une formule nouvelle, née des deux
        ecrire(r, A.marier(formule(a), formule(b)))
    elif not b["famille"].startswith("f:"):
        r["confirme"] = [b["famille"], b["w"], random.choice((0, 0.5, 1)) if a["sens"] == b["sens"] else random.choice((-1, 0))]
    for k in ("stop", "objectif", "suiveur", "duree", "recul", "sortie", "tendance", "volume"):
        if random.random() < 0.35:
            r[k] = b.get(k)
    return borner(r, cout)


def muter(r, cout):
    r = dict(r)
    for _ in range(random.choice((1, 1, 2))):
        q = random.random()
        if q < 0.5:
            k = random.choice(("seuil", "stop", "objectif", "suiveur", "duree", "recul"))
            r[k] = r[k] * random.uniform(0.6, 1.6) + (random.choice((0, 0.04, 0.1)) if k == "recul" else 0)
        elif q < 0.6:
            ecrire(r, A.changer(formule(r)))
        elif q < 0.68:
            r["confirme"] = random.choice((None, confirmation(), confirmation()))
        elif q < 0.77:
            r["sortie"] = random.choice((None, surveillance(), surveillance()))
        elif q < 0.86:
            r["recul"] = random.choice((-1, 0, 0.1, r.get("recul", 0), r.get("recul", 0)))
            r["tendance"] = random.choice((None, [random.choice((120, 300, 600)), random.choice((0, 0.5, 1))]))
        elif q < 0.95:
            r["volume"] = random.choice((None, [random.choice((5, 10, 30, 60)), random.choice((0.7, 1.2, 1.8, 3))]))
        else:
            r["sens"] *= -1
    return borner(r, cout)


def cle(r):
    return (r["famille"], r["w"], r["sens"], r["seuil"], r["stop"], r["objectif"], r["suiveur"], r["duree"], str(r["tendance"]), str(r["volume"]), str(r.get("confirme")), str(r.get("sortie")), r["recul"])


def decrire(r):
    if r["famille"] in FAMILLES:
        x = f"{FAMILLES[r['famille']][0 if r['sens'] > 0 else 1]} sur {A.duree(r['w'])} (force {r['seuil']:g})"
    else:
        x = f"{'✨ ' if r['famille'].startswith('f:') else ''}{'suivre' if r['sens'] > 0 else 'jouer contre'} {A.lire(formule(r))} (force {r['seuil']:g})"
    if r["tendance"]:
        x += f", tendance {A.duree(r['tendance'][0])} ≥ {r['tendance'][1]:g}"
    if r["volume"]:
        x += f", volume ≥ {r['volume'][1]:g} fois la normale"
    if r.get("confirme"):
        x += f", confirmé par {r['confirme'][0]} {A.duree(r['confirme'][1])} ≥ {r['confirme'][2]:g}"
    if r.get("sortie"):
        x += f", sort si {r['sortie'][0]} {A.duree(r['sortie'][1])} se retourne de {r['sortie'][2]:g}"
    if r.get("recul", 0) < 0:
        x += ""
    elif r.get("recul"):
        x += f", ordre placé {r['recul']:g} % en retrait"
    return x + f" ; stop {r['stop']:g} %, objectif {r['objectif']:g} %, suiveur {r['suiveur']:g} %, {A.duree(r['duree'])} maximum"


def signal(r, D, c, t=-1):
    x = D.mesure(c, r["famille"], r["w"])[t]
    s = (1 if x >= r["seuil"] else -1 if x <= -r["seuil"] else 0) * r["sens"]
    if s and r["tendance"] and not D.mesure(c, "elan", r["tendance"][0])[t] * s >= r["tendance"][1]:
        return 0
    if s and r["volume"] and not D.mesure(c, "volume", r["volume"][0])[t] >= r["volume"][1]:
        return 0
    if s and r.get("confirme") and not D.mesure(c, *r["confirme"][:2])[t] * s >= r["confirme"][2]:
        return 0
    return int(s)


def retourne(regle, D, c, sens, t=-1):
    """Le trade a-t-il perdu sa raison d'être ? Même règle qu'au labo."""
    return bool(regle) and D.mesure(c, regle[0], regle[1])[t] * sens <= -regle[2]


def P(x, t=ctypes.c_double):
    return x.ctypes.data_as(ctypes.POINTER(t))


def situations(tendance, agitation, volume):
    """Les mêmes mots au labo et en direct, pour que les souvenirs se comparent."""
    T = np.where(tendance < -0.5, "contre la tendance", np.where(tendance > 0.5, "avec la tendance", "sans tendance"))
    A_ = np.where(agitation > 1.25, "marché agité", np.where(agitation < 0.8, "marché calme", "marché normal"))
    V = np.where(volume > 1.5, "volume fort", np.where(volume < 0.6, "volume faible", "volume normal"))
    return list(zip(T.tolist(), A_.tolist(), V.tolist()))


def rejouer(r, D, couts):
    return [np.concatenate(y) for y in zip(*par_coin(r, D, couts))][:4]


def par_coin(r, D, couts, coins=None):
    """Tous les trades de la stratégie, crypto par crypto : (minute, gain en fraction du prix, meilleur moment, raison)."""
    lots, d = [], ctypes.c_double
    for c in coins or D.coins:
        if r["famille"] == "meneur" and c == D.meneur:
            continue
        x, M = D.X[c], 30000
        q, g, m, z, s = np.empty(M, np.int32), np.empty(M), np.empty(M), np.empty(M, np.int32), np.empty(M, np.int32)
        f = D.mesure(c, r["famille"], r["w"])
        te = D.mesure(c, "elan", r["tendance"][0]) if r["tendance"] else None
        vo = D.mesure(c, "volume", r["volume"][0]) if r["volume"] else None
        co = D.mesure(c, *r["confirme"][:2]) if r.get("confirme") else None
        so = D.mesure(c, *r["sortie"][:2]) if r.get("sortie") else None
        F = ctypes.c_float
        k = REJOUER(D.n, P(x[0]), P(x[1]), P(x[2]), P(x[3]), P(f, F), d(r["seuil"]), r["sens"],
                    P(te, F) if te is not None else None, d(r["tendance"][1] if r["tendance"] else 0),
                    P(vo, F) if vo is not None else None, d(r["volume"][1] if r["volume"] else 0),
                    P(co, F) if co is not None else None, d(r["confirme"][2] if co is not None else 0),
                    P(so, F) if so is not None else None, d(r["sortie"][2] if so is not None else 0),
                    d(r["stop"] / 100), d(r["objectif"] / 100), d(r["suiveur"] / 100), d(couts[c] + ACTIVATION), r["duree"], d(couts[c]), d(couts[c]), d(0.0), d(r["recul"] / 100), ATTENTE, d(0.009),
                    D.debut, ANALYSE, M, P(q, ctypes.c_int), P(g), P(m), P(z, ctypes.c_int), P(s, ctypes.c_int))
        lots.append((q[:k], g[:k], m[:k], z[:k], s[:k]))
    return lots


def evaluer(r, D, couts):
    """Note = solidité du gain, la plus faible entre l'apprentissage (60 %) et le contrôle (20 %). Les 20 % les plus récents restent cachés : c'est l'examen."""
    q, g, m, z = rejouer(r, D, couts)
    long = D.n - 1500
    a, b = 1500 + long * 0.75 * (1 - EXAMEN), 1500 + long * (1 - EXAMEN)
    res = []
    for masque, mini in ((q < a, 150), ((q >= a) & (q + r["duree"] < b), 50)):
        x, y = g[masque] * 100, q[masque]
        if len(x) < mini:
            return None
        blocs = np.unique(y // max(15, r["duree"]), return_inverse=True)[1]    # trades simultanés = un seul avis
        moy = np.bincount(blocs, x) / np.bincount(blocs)
        moy = np.append(moy, [-r["stop"] - 0.02] * 2)      # deux stops en plus : petits gains réguliers et grosse perte rare ne font plus illusion
        if len(moy) < mini * 0.6:
            return None
        res.append((float(moy.mean() / (moy.std() + 0.02) * math.sqrt(len(moy))), float(x.mean()), len(x), float((x > 0).mean() * 100)))
    complexe = 0.08 * (len(A.feuilles(formule(r))) - 1 + bool(r.get("confirme")) + bool(r.get("sortie")))      # à résultat égal, la plus simple gagne
    note, pire = min(res[0][0], res[1][0]), min(res[0][1], res[1][1])
    if pire <= 0:                                          # perdante en moyenne : jamais bien notée
        note = min(note, 0) + pire * 5
    six = [g[(q >= 1500 + (b - 1500) * i / 6) & (q < 1500 + (b - 1500) * (i + 1) / 6)] for i in range(6)]
    return {"regulier": sum(len(x) > 3 and x.mean() > 0 for x in six), "note": note - complexe, "appris": res[0], "controle": res[1], "par_jour": len(g) / max(1, long) * (86400 // PAS), "idee": idee(r)}


def resume(x, y, duree, stop):
    """(solidité, gain moyen en %, nombre) ; les trades simultanés ne comptent que pour un avis."""
    if len(x) < 2:
        return 0.0, float(x.mean()) if len(x) else 0.0, len(x)
    blocs = np.unique(y // max(15, duree), return_inverse=True)[1]
    moy = np.append(np.bincount(blocs, x) / np.bincount(blocs), [-stop - 0.02] * 2)
    return float(moy.mean() / (moy.std() + 0.02) * math.sqrt(len(moy))), float(x.mean()), len(x)


SOUVENT = 60                    # trades par jour, BTC et ETH ensemble, pour une stratégie « active »


def divers(entrees, n, par=2):
    """Les meilleures, mais pas plus de quelques-unes par idée : sinon la recherche tourne en rond."""
    compte, res = {}, []
    for x in sorted(entrees, key=lambda z: -z[1]["note"]):
        k = x[1]["idee"]
        if compte.get(k, 0) < par:
            compte[k] = compte.get(k, 0) + 1
            res.append(x)
            if len(res) >= n:
                break
    return res


class Labo:
    def __init__(self, couts, garder=(), barre=0.0):
        self.couts, self.garder, self.barre_memoire = couts, [dict(r) for r in garder], barre * 0.9
        self.D = self.F = self.G = None
        self.couts_larges = {}
        self.parents, self.compte = {}, 0
        self.fin = 0                                     # heure de la dernière minute connue du labo
        self.vrais, self.faux = {}, {}
        self.tests, self.total, self.actif, self.verrou, self.erreur = [0, 0], 0, False, threading.RLock(), ""

    def inedit(self, r, ne, vrai=True):
        """Examen : résultat sur des prix que la recherche n'a jamais vus."""
        D = self.D if vrai else self.F
        q, g, _, _ = rejouer(r, D, self.couts)
        masque = q > D.n - 1 - (self.fin - ne) / PAS
        return resume(g[masque] * 100, q[masque], r["duree"], r["stop"])

    def ailleurs(self, r):
        """Second examen : la stratégie, telle quelle, sur les cryptos que le labo n'a jamais étudiées."""
        if self.G is None:
            return None
        coins = [c for c in self.G.coins if c not in self.G.reference and c in self.couts_larges]
        if len(coins) < 10:
            return None
        q, g = [np.concatenate(x) for x in list(zip(*par_coin(r, self.G, self.couts_larges, coins)))[:2]]
        return list(resume(g * 100, q, r["duree"], r["stop"]))

    def debut_examen(self):
        return self.fin - (self.D.n - 1500) * PAS * EXAMEN

    def empreinte(self, r):
        """Les moments où la stratégie joue. Deux stratégies aux mêmes moments sont des clones, même si leurs formules diffèrent."""
        res, D = set(), self.D
        for i, (q, *_) in enumerate(par_coin(r, D, self.couts)):
            res.update((i, int(t) // 30) for t in q)
        return res

    @staticmethod
    def clones(a, b):
        return len(a & b) > 0.6 * max(1, min(len(a), len(b)))

    def souvenirs(self, r):
        """Ce que la stratégie a vécu selon l'ambiance : base, puis correction prudente pour chaque situation."""
        D, G, S = self.D, [], []
        lots = [(c, x) for c, x in zip([c for c in D.coins if not (r["famille"] == "meneur" and c == D.meneur)], par_coin(r, D, self.couts))]
        for c, (q, g, _, _, t) in lots:
            if not len(q):
                continue
            neuf = t >= 1500 + (D.n - 1500) * 0.75 * (1 - EXAMEN)      # seulement ce qu'il n'a pas appris : sinon il se promet trop
            t, g = t[neuf], g[neuf]
            f = D.mesure(c, r["famille"], r["w"])[t]
            S += situations(D.mesure(c, "elan", 60)[t] * np.sign(f) * r["sens"], D.mesure(c, "agit24", 60)[t], D.mesure(c, "volume", 60)[t])
            G += (g * 100).tolist()
        if len(G) < 20:
            return {"base": 0.0}
        G = np.array(G)
        base = float(G.mean())
        res = {"base": base * len(G) / (len(G) + 60)}      # peu d'expérience : il se croit moins
        for i in range(3):
            noms = np.array([s[i] for s in S])
            for nom in set(noms):
                x = G[noms == nom]
                res[str(nom)] = float((x.mean() - base) * len(x) / (len(x) + 60)) * 0.6
        return res

    def robuste(self, r, vrai=True):
        """Une vraie bonne idée reste bonne quand on change un peu ses réglages ; un coup de chance s'effondre."""
        notes = []
        for k in ("seuil", "stop", "objectif", "duree"):
            for f in (0.85, 1.18):
                j = evaluer(borner({**r, k: r[k] * f}, max(self.couts.values())), self.D if vrai else self.F, self.couts)
                notes.append(j is not None and j["appris"][1] > 0 and j["controle"][1] > 0)
        return sum(notes) >= 6

    def cadence(self, r, heures=4):
        """Trades par heure sur les dernières heures de vrais prix : le marché du moment, pas la moyenne de deux semaines."""
        q = rejouer(r, self.D, self.couts)[0]
        return float((q > self.D.n - 1 - heures * 3600 // PAS).sum() / heures)

    def actives(self, n, deja=()):
        """Les stratégies fréquentes les plus prometteuses qui jouent en ce moment, et à des moments différents les unes des autres."""
        with self.verrou:
            t = [x for x in self.vrais.values() if x[1]["par_jour"] >= SOUVENT and x[1]["idee"] not in deja]
        res, vues = [], []
        for r, _ in divers(t, 250, 1):
            if self.cadence(r) < 1:
                continue
            e = self.empreinte(r)
            if any(self.clones(e, v) for v in vues):
                continue
            vues.append(e)
            res.append(dict(r))
            if len(res) >= n:
                break
        return res

    def candidates(self, n, deja=(), vrai=True):
        """Stratégies rentables partout, régulières et robustes, une seule par idée."""
        with self.verrou:
            t = sorted((self.vrais if vrai else self.faux).values(), key=lambda z: -z[1]["note"])
        vues, res = set(deja), []
        for r, j in t:
            k = j["idee"]
            if j["appris"][1] <= 0 or j["controle"][1] <= 0 or j["regulier"] < 4 or k in vues:
                continue
            vues.add(k)                                  # on ne juge que la meilleure version de chaque idée
            if self.robuste(r, vrai):
                res.append(dict(r))
            if len(res) >= n:
                break
        return res

    def charger(self, X, fin=0):
        """Nouvelles données : les meilleures stratégies connues sont toutes renotées."""
        D, F = Donnees(X, fin), Donnees(faux_marche(X), fin)
        for Z in (D, F):                                   # le modèle complet réapprend, sur le vrai et sur le faux marché, avec les mêmes chances
            long = Z.n - 1500
            Z.modele = MO.apprendre(Z, 1500, int(1500 + long * 0.75 * (1 - EXAMEN)), int(1500 + long * (1 - EXAMEN)))
        with self.verrou:
            haut, basf = [r for r, _ in divers(self.vrais.values(), 150, 3)] + self.garder, [r for r, _ in divers(self.faux.values(), 150, 3)]
            if self.tests[1] >= 1500:
                self.barre_memoire = max(self.barre_memoire * 0.97, self.barre())
            self.garder, self.D, self.F, self.vrais, self.faux, self.fin = [], D, F, {}, {}, fin
        for r in haut:
            self.essayer(r, True)
        for r in basf:
            self.essayer(r, False)
        for w in (5, 20, 60):
            for seuil in (1, 1.5, 2, 2.5, 3):
                for _ in range(3):
                    x = inventer(max(self.couts.values()))
                    x.update(famille="modele", w=w, seuil=seuil, sens=1, confirme=None)
                    self.essayer(x, True)
                    self.essayer(x, False)
        for a in A.CLASSIQUES.values():                      # les classiques repassent l'examen à chaque mise à jour, sur le vrai et le faux marché
            for sens in (1, -1):
                x = inventer(max(self.couts.values()))
                ecrire(x, a)
                x.update(sens=sens, seuil=1.8, confirme=None)
                self.essayer(x, True)
                self.essayer(x, False)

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
                    gardees = divers(table.values(), 700, 12) + divers([x for x in table.values() if x[1]["par_jour"] >= SOUVENT], 250, 8)
                    table.clear()
                    table.update({cle(x): (x, y) for x, y in gardees})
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
        self.compte += 1
        for vrai in (True, False):                       # autant d'essais sur le vrai et sur le faux marché
            if vrai not in self.parents or self.compte % 25 == 0:
                with self.verrou:
                    t = list((self.vrais if vrai else self.faux).values())
                self.parents[vrai] = divers(t, 50) + divers([x for x in t if x[1]["par_jour"] >= SOUVENT], 50)      # la moitié de la recherche vise les stratégies rapides et fréquentes
            haut = self.parents[vrai]
            c = max(self.couts.values())
            u = random.random()
            if haut and u < 0.45:
                x = muter(random.choice(haut)[0], c)
            elif len(haut) > 1 and u < 0.65:
                x = croiser(random.choice(haut)[0], random.choice(haut)[0], c)
            else:
                x = inventer(c)
            self.essayer(x, vrai)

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
        if part(lambda x: x.get("tendance", 0) < -0.3) >= 0.6 and sum(x.get("tendance", 0) < -0.3 for x in T if x["gain"] > 0) < sum(x["gain"] > 0 for x in T) * 0.5:
            pistes.append(("les pertes viennent des trades à contre-tendance : tendance exigée", [{"tendance": [w, v]} for w in (120, 300, 600) for v in (0, 0.5, 1)]))
        if part(lambda x: x["raison"] == "stop" and x.get("apres", 0) > x["cout"] * 2) >= 0.4:
            pistes.append(("stoppé juste avant que le prix parte du bon côté : stop plus large", [{"stop": r["stop"] * k} for k in (1.4, 1.8, 2.5)]))
        if part(lambda x: x["mieux"] < x["cout"] or x.get("apres", 0) < -x["cout"]) >= 0.4:
            pistes.append(("trades perdants gardés trop longtemps : sortie dès que le marché se retourne", [{"sortie": [f, w, v]} for f in ("elan", "flux", "moyennes") for w in (60, 120) for v in (0.7, 1.5)]))
        if not pistes:
            pistes.append(("pertes sans cause nette : réglages voisins", []))
        essais = [({**r, **k}, nom) for nom, L in pistes for k in L] + [(muter(r, c), pistes[0][0]) for _ in range(30)]
        notes = [(j["note"], borner(q, c), nom, j) for q, nom in essais for j in [self.essayer(q)] if j and cle(borner(q, c)) != cle(r)]
        if not notes:
            return None
        note, q, nom, j = max(notes, key=lambda z: z[0])
        return q, j, nom
