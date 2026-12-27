"""Laboratoire de stratégies : il en invente, les teste sur ~9 jours de vrais prix, frais et spread compris, et garde les meilleures.

Une stratégie (recette) = 2 à 4 conditions sur des mesures + stop, objectif, durée. Elle sert dans les deux sens :
pour un short, chaque mesure est lue en miroir. Garde-fous contre les illusions, car en essayant des milliers de
recettes, certaines tombent juste par chance :
1. la recherche ne se guide que sur les 70 % les plus anciens des prix ; les 30 % récents servent seulement de contrôle ;
2. la même recherche tourne sur un faux marché, où le sens de chaque bougie est tiré à pile ou face. Une recette n'est
   dite « solide » que si elle bat la meilleure trouvée là-bas, où rien n'est prévisible.
"""
import json
import math
import random
import threading
import time

import numpy as np

from marche import fond

PAS = 300_000                      # bougies de 5 minutes, en ms
LONGUEUR, CHAUFFE = 5000, 2400     # la moyenne de fond (200 h) demande 2400 bougies
FRAIS_AR = 0.10                    # frais d'un aller-retour, en % de la position
TRADES_APPRIS, TRADES_VERIFIES = 80, 25

# nom -> (explication, type). d = signé autour de 0, c = de 0 à 100 centré sur 50, n = sans direction
MESURES = {
    "m15": ("variation 15 min en %", "d"), "h1": ("variation 1 h en %", "d"), "h4": ("variation 4 h en %", "d"), "h24": ("variation 24 h en %", "d"),
    "rsi": ("RSI 14", "c"), "bollinger": ("place dans les bandes de Bollinger", "c"), "place24": ("place entre le plus bas et le plus haut de 24 h", "c"),
    "ma20": ("écart à la MA20 en %", "d"), "ma50": ("écart à la MA50 en %", "d"), "ma200": ("écart à la MA200 en %", "d"),
    "fond": ("écart à la MA200 des bougies 1 h en %", "d"), "macd": ("histogramme du MACD, en % du prix", "d"),
    "volume": ("volume de la dernière bougie / normale", "n"), "volume1h": ("volume de la dernière heure / normale", "n"),
    "compression": ("largeur des bandes / normale, petit = le prix se comprime avant d'exploser", "n"),
    "meche": ("rejet : positif = longue mèche basse, de -100 à 100", "d"), "acheteurs": ("part des achats au marché sur 1 h en %", "c"),
    "btc15": ("variation de Bitcoin sur 15 min en %", "d"), "btc1h": ("variation de Bitcoin sur 1 h en %", "d"),
    "force": ("coin moins Bitcoin sur 1 h : force relative en %", "d"), "foule": ("part des 50 coins en hausse sur 1 h en %", "c"),
    "serie": ("bougies de suite dans le même sens, signé", "d"),
}


def verifier_calcul():
    """Un numpy trop vieux pour son Python réutilise à tort des tableaux et fausse les formules en silence. On refuse alors de démarrer."""
    def formule(g, p):
        return 100 * g / (g + p)
    g, p = np.full((50, 5000), 2.0), np.full((50, 5000), 2.0)
    x = formule(g, p)
    if not (np.all(x == 50) and np.all(g == 2)):
        raise SystemExit(f"numpy {np.__version__} calcule faux sur ce Python : arrêt.")
    b = 100 * np.exp(np.cumsum(np.random.default_rng(0).normal(0, 0.002, (3, 3000)), axis=1))
    m = mesurer(b, b * 1.001, b * 0.999, b, np.ones_like(b), np.ones_like(b) / 2, 0)
    if not 35 < np.nanmedian(m["rsi"]) < 65 or not 25 < np.nanmedian(m["bollinger"]) < 75 or abs(np.nanmedian(m["acheteurs"]) - 50) > 0.1:
        raise SystemExit("Mesures incohérentes : arrêt.")


def glisse(x, n):
    """Moyenne mobile sur n colonnes, NaN tant qu'il manque des données."""
    vide = np.isnan(x)
    s = np.cumsum(np.where(vide, 0, x), axis=1, dtype=np.float64)
    m = np.cumsum(vide, axis=1)
    r = np.full(x.shape, np.nan)
    r[:, n - 1:] = s[:, n - 1:] - np.concatenate([np.zeros((len(x), 1)), s[:, :-n]], axis=1)
    m2 = m[:, n - 1:] - np.concatenate([np.zeros((len(x), 1)), m[:, :-n]], axis=1)
    r[:, n - 1:][m2 > 0] = np.nan
    return r / n


def expo(x, n):
    k, r = 2 / (n + 1), np.empty_like(x)
    e = x[:, 0].copy()
    for i in range(x.shape[1]):
        v = x[:, i]
        e = np.where(np.isnan(e), v, np.where(np.isnan(v), e, v * k + e * (1 - k)))
        r[:, i] = e
    return r


def variation(p, n):
    r = np.full(p.shape, np.nan)
    r[:, n:] = (p[:, n:] / p[:, :-n] - 1) * 100
    return r


def extreme(x, n, f):
    r = np.full(x.shape, np.nan)
    r[:, n - 1:] = f(np.lib.stride_tricks.sliding_window_view(x, n, axis=1), axis=2)
    return r


def mesurer(o, h, b, c, v, a, btc):
    """Toutes les mesures, pour chaque coin (ligne) et chaque bougie (colonne)."""
    m20, m50, m200 = glisse(c, 20), glisse(c, 50), glisse(c, 200)
    ecart = np.sqrt(np.maximum(0, glisse(c * c, 20) - m20 ** 2))
    d = np.diff(c, axis=1, prepend=np.nan)
    gains, pertes = glisse(np.where(np.isnan(d), np.nan, np.maximum(d, 0)), 14), glisse(np.where(np.isnan(d), np.nan, np.maximum(-d, 0)), 14)
    macd = expo(c, 12) - expo(c, 26)
    normal, taille = glisse(v, 288), h - b
    haut, bas = extreme(h, 288, np.max), extreme(b, 288, np.min)
    ecart = np.where(ecart > m20 * 1e-4, ecart, np.nan)        # prix figé : la mesure n'a pas de sens
    gains = np.where(gains + pertes > m20 * 1e-5, gains, np.nan)
    largeur = ecart / m20
    signe, serie = np.sign(d), np.zeros_like(c)
    for i in range(1, c.shape[1]):
        serie[:, i] = np.where(signe[:, i] == np.sign(serie[:, i - 1]), serie[:, i - 1] + signe[:, i], signe[:, i])
    h1 = variation(c, 12)
    pareil = lambda x: np.repeat(x[btc:btc + 1], len(c), axis=0)
    vivants = np.sum(~np.isnan(h1), axis=0)
    foule = np.where(vivants > 0, np.sum(h1 > 0, axis=0) / np.maximum(1, vivants) * 100, np.nan)
    m15 = variation(c, 3)
    return {"m15": m15, "h1": h1, "h4": variation(c, 48), "h24": variation(c, 288),
            "rsi": 100 * gains / (gains + pertes), "bollinger": np.clip((c - m20 + 2 * ecart) / (4 * ecart) * 100, -100, 200), "place24": (c - bas) / (haut - bas) * 100,
            "ma20": (c / m20 - 1) * 100, "ma50": (c / m50 - 1) * 100, "ma200": (c / m200 - 1) * 100, "fond": (c / glisse(c, 2400) - 1) * 100,
            "macd": (macd - expo(macd, 9)) / c * 100, "volume": v / normal, "volume1h": glisse(v, 12) / normal, "compression": largeur / glisse(largeur, 288),
            "meche": ((np.minimum(o, c) - b) - (h - np.maximum(o, c))) / taille * 100, "acheteurs": glisse(a, 12) / glisse(v, 12) * 100,
            "btc15": pareil(m15), "btc1h": pareil(h1), "force": h1 - pareil(h1), "foule": np.repeat(foule[None, :], len(c), axis=0), "serie": serie}


class Donnees:
    """Photo figée du marché : prix, mesures et coût d'un aller-retour par coin."""

    def __init__(self, coins, t, o, h, b, c, v, a, spread):
        self.coins, self.t, self.o, self.h, self.b, self.c = coins, t, o, h, b, c
        with np.errstate(all="ignore"):
            self.m = mesurer(o, h, b, c, v, a, coins.index("BTC") if "BTC" in coins else 0)
        self.cout = np.array([FRAIS_AR + spread.get(x, 0.05) for x in coins])
        self.debut = min(CHAUFFE, c.shape[1] // 2)
        self.coupe = self.debut + int((c.shape[1] - self.debut) * 0.7)

    def lue(self, nom, sens):
        x = self.m[nom]
        return x if sens > 0 or MESURES[nom][1] == "n" else -x if MESURES[nom][1] == "d" else 100 - x

    def signal(self, r, sens):
        ok = np.ones(self.c.shape, bool)
        with np.errstate(invalid="ignore"):
            for nom, op, val in r["conditions"]:
                x = self.lue(nom, sens)
                ok &= (x > val) if op == ">" else (x < val)
        return ok


def faux_marche(D, brut, graine):
    """Même volatilité et mêmes volumes, mais le sens de chaque bougie est tiré à pile ou face : rien n'y est prévisible."""
    o, h, b, c, v, a, spread = brut
    pile = np.random.default_rng(graine).random(c.shape[1]) < 0.5
    avant = np.concatenate([o[:, :1], c[:, :-1]], axis=1)
    lo, lh, lb, lc = (np.log(x / avant) for x in (o, h, b, c))
    lo, lc = np.where(pile, -lo, lo), np.where(pile, -lc, lc)
    lh, lb = np.where(pile, -lb, lh), np.where(pile, -lh, lb)
    fin = np.exp(np.cumsum(np.nan_to_num(lc), axis=1)) * 100
    base = np.concatenate([np.full((len(c), 1), 100.0), fin[:, :-1]], axis=1)
    fin = np.where(np.isnan(c), np.nan, fin)
    return Donnees(D.coins, D.t, base * np.exp(lo), base * np.exp(lh), base * np.exp(lb), fin, v, np.where(pile, v - a, a), spread)


def tester(r, D):
    """Rejoue la recette bougie par bougie. Entrée à l'ouverture suivante ; stop et objectif dans la même bougie : on compte le stop."""
    T, st, ob, su, n = D.c.shape[1], r["stop"] / 100, r["objectif"] / 100, r["suiveur"] / 100, r["duree"]
    quand, gains = [], []
    libre = np.zeros(len(D.coins), int)
    for sens in ((1, -1) if r["sens"] == "deux" else (1,) if r["sens"] == "long" else (-1,)):
        ok = D.signal(r, sens)
        ok[:, :D.debut] = False
        ok[:, T - n - 2:] = False
        if ok.sum() < 30:
            continue
        for c in np.flatnonzero(ok.any(axis=1)):
            I, i, dispo = np.flatnonzero(ok[c]), 0, 0
            while i < len(I):
                e = I[i] + 1
                p = D.o[c, e]
                if not p > 0:
                    i += 1
                    continue
                H, B = D.h[c, e:e + n], D.b[c, e:e + n]
                perdu, gagne = (B <= p * (1 - st), H >= p * (1 + ob)) if sens > 0 else (H >= p * (1 + st), B <= p * (1 - ob))
                # Stop suiveur : sommet connu jusqu'à la bougie d'avant, jamais celui de la bougie en cours.
                cote = (H / p - 1) if sens > 0 else (1 - B / p)
                creux = (B / p - 1) if sens > 0 else (1 - H / p)
                sommet = np.concatenate([[0.0], np.maximum.accumulate(cote)[:-1]])
                touche = (sommet >= su + 0.002) & (creux <= sommet - su)
                ks = int(touche.argmax()) if touche.any() else n
                kp, kg = (int(perdu.argmax()) if perdu.any() else n), (int(gagne.argmax()) if gagne.any() else n)
                if ks <= kp and ks <= kg and ks < n:
                    depart = (D.o[c, e + ks] / p - 1) * sens       # ouverture déjà sous le niveau : on sort à l'ouverture
                    g, k = min(sommet[ks] - su, depart) * 100, ks
                elif kp <= kg and kp < n:
                    g, k = -r["stop"], kp
                elif kg < n:
                    g, k = r["objectif"], kg
                else:
                    g, k = (D.c[c, e + n - 1] / p - 1) * 100 * sens, n - 1
                if g == g:
                    quand.append(e)
                    gains.append(g - D.cout[c])
                dispo = e + k
                i = int(np.searchsorted(I, dispo, side="left"))
                if len(gains) > 6000:
                    return None                   # trop de trades : ce n'est plus une stratégie, c'est du bruit
    return np.array(quand), np.array(gains)


def juger(q, g, r):
    """Moyenne par trade et solidité.

    Les trades ouverts pendant la durée d'un même trade comptent pour un seul : ils vivent le même mouvement.
    On ajoute d'office 2 périodes perdantes au stop, sinon une petite série sans perte aurait une note infinie."""
    if len(g) < 2:
        return {"n": len(g), "periodes": 0, "moyenne": 0.0, "reussite": 0.0, "solidite": -9.0}
    _, groupe = np.unique(q // max(12, r["duree"]), return_inverse=True)
    m = np.bincount(groupe, g) / np.bincount(groupe)
    p = np.concatenate([m, [-r["stop"], -r["stop"]]])
    return {"n": len(g), "periodes": len(m), "moyenne": float(g.mean()), "reussite": float((g > 0).mean() * 100), "solidite": float(p.mean() / p.std(ddof=1) * math.sqrt(len(p)))}


def evaluer(r, D):
    x = tester(r, D)
    if x is None or len(x[1]) < TRADES_APPRIS:
        return None
    q, g = x
    vieux = q < D.coupe
    A, V = juger(q[vieux], g[vieux], r), juger(q[~vieux], g[~vieux], r)
    if A["periodes"] < 12:                                     # tout s'est joué en quelques heures : un seul coup de chance
        return None
    ok = V["periodes"] >= 4 and A["n"] >= TRADES_APPRIS and V["n"] >= TRADES_VERIFIES and A["moyenne"] > 0 and V["moyenne"] > 0 and V["solidite"] > 0
    return {"appris": A, "verifie": V, "valide": bool(ok), "note": A["solidite"]}


def propre(r):
    """Remet une recette dans des bornes jouables ; None si elle n'a pas de sens."""
    try:
        C = {}
        for nom, op, val in r["conditions"]:
            if nom in MESURES and op in "<>" and len(op) == 1 and math.isfinite(float(val)):
                C[(nom, op)] = float(f"{float(val):.3g}")
        if not 2 <= len(C) <= 5:
            return None
        borne = lambda k, a, b: min(b, max(a, float(r[k])))
        return {"nom": " ".join("".join(x for x in str(r.get("nom", "")) if x.isalnum() or x in " '-+").split())[:40] or "sans nom",
                "conditions": [[n, o, v] for (n, o), v in sorted(C.items())], "sens": r.get("sens") if r.get("sens") in ("deux", "long", "short") else "deux",
                "stop": round(borne("stop", 0.3, 3.5), 2), "objectif": round(borne("objectif", 0.4, 8), 2), "duree": int(borne("duree", 3, 96)),
                "suiveur": round(min(4, max(0.3, float(r.get("suiveur") or 1.3))), 2), "origine": r.get("origine", "labo")}
    except (KeyError, TypeError, ValueError):
        return None


def signature(r):
    return json.dumps([r["conditions"], r["sens"], r["stop"], r["objectif"], r["duree"], r["suiveur"]])


def famille(r):
    return {n for n, _, _ in r["conditions"]}


def decrire(r):
    C = " et ".join(f"{n} {o} {v:g}" for n, o, v in r["conditions"])
    return f"{C} ; {'long et short en miroir' if r['sens'] == 'deux' else r['sens'] + ' seulement'} ; stop {r['stop']:g} %, objectif {r['objectif']:g} %, suiveur {r['suiveur']:g} %, {r['duree'] * 5} min max"


class Labo:
    def __init__(self, etat=None):
        self.D, self.verrou, self.idees = None, threading.Lock(), []
        self.archive = {signature(r): (r, None) for r in map(propre, (etat or {}).get("recettes", [])) if r}
        self.testees, self.record = (etat or {}).get("testees", 0), (etat or {}).get("record", 0.0)
        self.actif, self.fil, self.interdites = True, None, set()
        self.bornes = (None, {})
        self.temoin = None                                 # le même labo, sur le faux marché

    def etat(self):
        return {"recettes": [r for r, _ in self.classement(40)], "testees": self.testees, "record": self.barre()}

    # --- Inventer
    def condition(self):
        nom = random.choice(list(MESURES))
        x = self.D.lue(nom, 1)[:, self.D.debut:]
        for _ in range(20):
            v = x[random.randrange(x.shape[0]), random.randrange(x.shape[1])]
            if np.isfinite(v):
                return [nom, random.choice("<>"), float(v)]
        return ["rsi", "<", 30.0]

    def inventer(self):
        ob = random.choice((0.6, 0.8, 1, 1.5, 2, 3, 4, 6))
        return propre({"nom": "trouvaille", "conditions": [self.condition() for _ in range(random.choice((2, 3, 3, 4)))],
                       "sens": random.choice(("deux", "deux", "deux", "long", "short")), "stop": random.choice((0.5, 0.8, 1, 1.5, 2, 3)), "objectif": ob,
                       "suiveur": random.choice((0.4, 0.6, 0.9, 1.3, 2, 3)), "duree": random.choice((6, 12, 24, 36, 48, 72, 96))})

    def muter(self, r, force=1):
        n = json.loads(json.dumps(r))
        for _ in range(force):
            quoi, C = random.random(), n["conditions"]
            if quoi < 0.45:
                k = random.choice(C)
                k[2] = k[2] * random.uniform(0.6, 1.5) + random.gauss(0, 0.02)
            elif quoi < 0.55 and len(C) < 4:
                C.append(self.condition())
            elif quoi < 0.62 and len(C) > 2:
                C.remove(random.choice(C))
            elif quoi < 0.7:
                C[random.randrange(len(C))] = self.condition()
            elif quoi < 0.8:
                n["stop"] *= random.uniform(0.6, 1.7)
            elif quoi < 0.86:
                n["suiveur"] *= random.uniform(0.6, 1.7)
            elif quoi < 0.94:
                n["objectif"] *= random.uniform(0.6, 1.7)
            else:
                n["duree"] = n["duree"] * random.uniform(0.5, 2)
        return propre(n)

    def croiser(self, a, b):
        C = a["conditions"] + b["conditions"]
        return propre({**a, "nom": "croisement", "conditions": random.sample(C, min(len(C), random.choice((2, 3, 4)))), "objectif": b["objectif"], "origine": "labo"})

    # --- Tester
    def borner(self, r):
        """Ramène chaque seuil dans ce que la mesure vaut réellement : pas de « ma20 < 350 milliards »."""
        if self.bornes[0] is not self.D:
            with np.errstate(all="ignore"):
                self.bornes = (self.D, {n: np.nanquantile(self.D.m[n][:, self.D.debut:], (0.01, 0.99)) for n in MESURES})
        return propre({**r, "conditions": [[n, o, min(self.bornes[1][n][1], max(self.bornes[1][n][0], v))] for n, o, v in r["conditions"]]})

    def essayer(self, r):
        r = self.borner(r) if r and self.D is not None else None
        if not r:
            return None
        s = signature(r)
        if s in self.interdites:
            return None
        with np.errstate(all="ignore"):
            j = evaluer(r, self.D)
        self.testees += 1
        if j:
            with self.verrou:
                self.archive[s] = (r, j)
                if len(self.archive) > 400:
                    garde, par_famille = {}, {}            # 3 par famille au plus : on veut des idées variées
                    for k, z in sorted(self.archive.items(), key=lambda z: -self._rang(z[1][1])):
                        f = frozenset(famille(z[0]))
                        par_famille[f] = par_famille.get(f, 0) + 1
                        if par_famille[f] <= 3 and len(garde) < 250:
                            garde[k] = z
                    self.archive = garde
        return j

    @staticmethod
    def _rang(j):
        return -99 if j is None else j["note"]             # sans regarder le contrôle, sinon il ne contrôle plus rien

    def classement(self, n=20):
        with self.verrou:
            return sorted(self.archive.values(), key=lambda z: -self._rang(z[1]))[:n]

    def varies(self, n):
        """La meilleure recette de chaque famille de mesures."""
        vues, L = set(), []
        for r, j in self.classement(400):
            f = frozenset(famille(r))
            if j and f not in vues:
                vues.add(f)
                L.append(r)
        return L[:n]

    def etape(self):
        if self.idees:
            r = self.idees.pop(0)
            return r, self.essayer(r)
        haut, x = self.varies(60), random.random()
        r = self.inventer() if len(haut) < 5 or x < 0.4 else self.muter(random.choice(haut), random.choice((1, 1, 2))) if x < 0.85 else self.croiser(*random.sample(haut, 2))
        return r, self.essayer(r)

    def barre(self):
        """Meilleure note obtenue par pure chance, sur le faux marché."""
        x = max((j["note"] for _, j in self.temoin.classement(1) if j), default=0.0) if self.temoin else 0.0
        self.record = max(self.record, x)                  # gardé d'une session à l'autre
        return self.record

    def solide(self, j):
        return bool(self.temoin and self.temoin.testees >= 500 and j and j["valide"] and j["note"] > self.barre())

    def boucle(self):
        while self.actif:
            t = time.time()
            try:
                self.etape()
                if self.temoin:
                    self.temoin.etape()                    # autant d'essais des deux côtés
            except Exception as err:
                fond("Labo :", str(err)[:120], flush=True)
            time.sleep(min(2, time.time() - t) + 0.02)     # laisse la moitié du temps au reste

    def demarrer(self):
        self.fil = threading.Thread(target=self.boucle, daemon=True)
        self.fil.start()

    def rafraichir(self, D, tout=False):
        self.D = D
        if tout:                                           # les prix ont avancé : on renote les meilleures
            for r, _ in self.classement(40):
                j = evaluer(r, D)
                with self.verrou:
                    self.archive[signature(r)] = (r, j)

    def ajuster(self, r, essais=30):
        """Cherche une variante proche qui marche mieux sur les prix récents."""
        mieux = None                                       # la meilleure sur le passé, à condition de passer le contrôle
        for i in range(essais):
            n = self.muter(r, 1 + i % 3)
            j = self.essayer(n)
            if j and j["valide"] and (mieux is None or j["note"] > mieux[1]["note"]):
                mieux = (n, j)
        return mieux

    def choisir(self, deja, minimum=0.7):
        """Meilleure recette valide, assez différente de celles déjà en direct."""
        for r, j in self.classement(400):
            if not j or not j["valide"] or j["note"] < minimum or signature(r) in self.interdites:
                continue
            if self.D is not None:                         # note du moment, pas celle d'il y a une heure
                with np.errstate(all="ignore"):
                    j = evaluer(r, self.D)
                if not j or not j["valide"] or j["note"] < minimum:
                    continue
            if all(len(famille(r) & famille(x)) / len(famille(r) | famille(x)) <= 0.5 for x in deja):
                return r, j
        return None


class Histoire:
    """Bougies de 5 minutes terminées, alignées sur une même grille de temps."""

    def __init__(self, marche, url):
        self.m, self.url, self.k, self.brutes = marche, url, {}, {}

    def _prendre(self, c, suite):
        k = self.m.essai("Bougies " + c, f"{self.url}/klines?symbol={c}USDT&interval=5m{suite}")
        time.sleep(self.m.pause)
        return [x for x in k or [] if int(x[0]) + PAS <= self.m.horloge() * 1000]

    def charger(self):
        for c in self.m.coins:
            fin, tout = "", {}
            for _ in range(LONGUEUR // 1000):
                k = self._prendre(c, f"&limit=1000{fin}")
                if not k:
                    break
                tout.update((int(x[0]), x) for x in k)
                fin = f"&endTime={int(k[0][0]) - 1}"
            self.k[c] = tout

    def completer(self):
        for c in self.m.coins:
            self.k.setdefault(c, {}).update((int(x[0]), x) for x in self._prendre(c, "&limit=15"))

    def donnees(self):
        """(Donnees, tableaux bruts), ou None s'il n'y a pas assez de prix."""
        coins = [c for c in self.m.coins if len(self.k.get(c, {})) > 400]
        if len(coins) < 5:
            return None
        fin = max(max(self.k[c]) for c in coins)
        t = np.arange(fin - (LONGUEUR - 1) * PAS, fin + PAS, PAS)
        X = np.full((6, len(coins), LONGUEUR), np.nan)
        for i, c in enumerate(coins):
            self.k[c] = {a: x for a, x in self.k[c].items() if a >= t[0]}
            L = [(a, x) for a, x in self.k[c].items() if (a - t[0]) % PAS == 0]
            ou = np.array([(a - t[0]) // PAS for a, _ in L], int)
            X[:, i, ou] = np.array([[float(x[j]) for j in (1, 2, 3, 4, 7, 10)] for _, x in L]).T
            self.brutes[c] = [self.k[c][a] for a in sorted(self.k[c])[-300:]]
        # Données douteuses : saut de plus de 25 % en 5 min, trop de trous, ou prix figé la plupart du temps. Le labo y trouverait de faux trésors.
        with np.errstate(all="ignore"):
            saut = np.abs(np.diff(np.log(X[3]), axis=1))
            mouvement = (X[1] / X[2] - 1) * 100
        garde = []
        for i, c in enumerate(coins):
            vus = ~np.isnan(X[3, i])
            ok = vus.sum() > 1500 and np.nanmax(saut[i]) < 0.25 and np.nanmax(mouvement[i]) < 40
            ok = ok and vus[vus.argmax():].mean() > 0.98 and np.nanmean(saut[i] == 0) < 0.35 and np.nanmedian(mouvement[i]) > 0.03
            if ok:
                garde.append(i)
        ecartes = [c for i, c in enumerate(coins) if i not in garde]
        if ecartes != getattr(self, "ecartes", None):
            self.ecartes = ecartes
            fond("Écartés du labo, prix douteux ou figés :", " ".join(ecartes) or "aucun", flush=True)
        if len(garde) < 5:
            return None
        X, coins = X[:, garde], [coins[i] for i in garde]
        spread = {c: min(1.0, max(0.0, (a - v) / a * 100)) for c, (a, v) in self.m.cote.items()}
        brut = (*X, spread)
        return Donnees(coins, t, *X, spread), brut
