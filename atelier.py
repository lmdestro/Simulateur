"""L'atelier : indicateurs, stratégies classiques et création de formules nouvelles.
Une formule est un arbre : ["macd", 60] est un indicateur ; ["et", A, B] les combine."""
import json
import math
import random

import numpy as np

FEN = (5, 10, 20, 30, 60, 120, 300, 600)
MEMOIRE = 900
# Indicateurs qui donnent une direction (positif = hausse), à une échelle comparable.
DIRECTION = {
    "elan": "élan", "cassure": "cassure (Donchian)", "flux": "flux d'ordres", "vwap": "VWAP", "moyennes": "moyennes mobiles", "meneur": "écart au Bitcoin",
    "rsi": "RSI", "bollinger": "Bollinger", "meche": "mèches", "absorption": "absorption", "compression": "sortie de calme", "place": "support et résistance",
    "macd": "MACD", "stochastique": "stochastique", "mfi": "MFI", "obv": "OBV", "chaikin": "Chaikin", "dmi": "DMI", "keltner": "Keltner", "ichimoku": "Ichimoku",
    "bougies": "suite de bougies", "pente": "pente de régression", "acceleration": "accélération", "repli": "repli dans la tendance",
    "englobante": "bougie englobante", "rond": "chiffre rond", "peloton": "écart aux autres cryptos", "delta": "accélération du flux", "divergence": "divergence prix et volume",
    "btc": "élan du Bitcoin", "foule": "élan de tout le marché", "modele": "modèle complet"}
# Indicateurs qui décrivent l'ambiance, sans direction : ils servent de filtre.
AMBIANCE = {"volume": "volume", "agitation": "volatilité (ATR)", "efficacite": "efficacité de Kaufman", "memoire": "mémoire du prix", "adx": "force de tendance (ADX)", "heure": "heure de la journée (UTC, divisée par 2)"}
SEUILS = {"volume": (0.7, 1.2, 1.8, 3), "agitation": (0.7, 1, 1.4), "efficacite": (0.8, 1.3, 2), "memoire": (-0.7, 0, 0.7), "adx": (0.8, 1.3, 2), "heure": (3.5, 6.5, 10)}
OPS = ("+", "-", "et", "ou", "x", "puis")
# Grandes stratégies connues, adaptées à la seconde : des points de départ que le labo teste, déforme et mélange.
CLASSIQUES = {
    "Modèle complet, marché actif": ["si", ["modele", 20], ["volume", 20], 1.2, 1],
    "Modèle complet et flux d'ordres": ["et", ["modele", 20], ["flux", 10]],
    "Modèle rapide confirmé par le lent": ["et", ["modele", 5], ["modele", 60]],
    "Modèle complet, marché agité": ["si", ["modele", 60], ["agitation", 60], 1.4, 1],
    "Tortues (cassure de Donchian)": ["si", ["cassure", 300], ["volume", 30], 1.2, 1],
    "Squeeze Bollinger et Keltner": ["et", ["bollinger", 60], ["compression", 60]],
    "MACD confirmé par le RSI": ["et", ["macd", 120], ["rsi", 60]],
    "Triple écran d'Elder": ["et", ["moyennes", 600], ["repli", 60]],
    "RSI 2 de Connors": ["-", ["moyennes", 600], ["rsi", 5]],
    "Nuage d'Ichimoku": ["et", ["ichimoku", 300], ["elan", 60]],
    "Rebond sur le VWAP": ["-", ["elan", 600], ["vwap", 60]],
    "Croisement stochastique": ["et", ["stochastique", 120], ["moyennes", 300]],
    "Tendance DMI et ADX": ["si", ["dmi", 120], ["adx", 300], 1.3, 1],
    "Flux d'ordres institutionnel": ["et", ["flux", 60], ["obv", 300]],
    "Absorption au support": ["-", ["absorption", 30], ["place", 300]],
    "Élan de Kaufman": ["si", ["elan", 60], ["efficacite", 120], 1.3, 1],
    "Arbitrage statistique": ["-", ["peloton", 120], ["bollinger", 120]],
    "Canal de Keltner": ["si", ["keltner", 120], ["agitation", 60], 1.4, 1],
    "Englobante avec volume": ["si", ["englobante", 30], ["volume", 30], 1.8, 1],
    "Money flow de Chaikin": ["+", ["chaikin", 300], ["mfi", 120]],
    "Fausse cassure de Wyckoff": ["puis", ["meche", 20], ["divergence", 60], 20],
    "Rebond sur chiffre rond": ["et", ["rond", 60], ["delta", 60]],
    "Régression et retour": ["-", ["pente", 600], ["bollinger", 30]],
    "Suivi du marché": ["et", ["foule", 120], ["repli", 60]],
    "Séance américaine": ["si", ["cassure", 120], ["heure", 60], 6.5, 1],
    "Rattrapage du Bitcoin": ["et", ["meneur", 30], ["flux", 30]],
}


PAS = 10                        # secondes par bougie


def duree(n):
    s = int(n) * PAS
    return f"{s} s" if s < 60 else f"{s // 60} min" + (f" {s % 60}" if s % 60 else "")


def feuille():
    return [random.choice(list(DIRECTION)), random.choice(FEN)]


def filtre(a):
    f = random.choice(list(AMBIANCE))
    return ["si", a, [f, random.choice(FEN)], random.choice(SEUILS[f]), random.choice((1, 1, -1))]


def feuilles(a):
    if a[0] in OPS:
        return feuilles(a[1]) + feuilles(a[2])
    return feuilles(a[1]) + [a[2]] if a[0] == "si" else [a]


def assembler(a, b):
    o = random.choice(OPS)
    return [o, a, b] + ([random.choice((5, 10, 20, 45, 90))] if o == "puis" else [])


def creer():
    """Une idée neuve : un classique déformé, ou un assemblage libre."""
    if random.random() < 0.3:
        a = random.choice(list(CLASSIQUES.values()))
        return a if random.random() < 0.4 else changer(a)
    a = assembler(feuille(), feuille())
    if random.random() < 0.3:
        a = assembler(a, feuille())
    return filtre(a) if random.random() < 0.45 else a


def changer(a):
    """Déforme une formule à un endroit au hasard."""
    a = json.loads(json.dumps(a))
    if a[0] not in OPS and a[0] != "si":
        return [a[0], random.choice(FEN)] if random.random() < 0.6 else feuille()
    u = random.random()
    if a[0] == "si":
        if u < 0.25:
            return a[1]
        if u < 0.5:
            return filtre(a[1])
        a[1] = changer(a[1])
        return a
    if u < 0.2:
        return assembler(a[1], a[2])
    if u < 0.28:
        return a[random.choice((1, 2))]
    i = random.choice((1, 2))
    a[i] = changer(a[i])
    return a


def marier(a, b):
    n = assembler(a, b)
    return n if len(feuilles(n)) <= 5 else creer()


def lire(a):
    if a[0] == "si":
        return f"{lire(a[1])} si {AMBIANCE[a[2][0]]} {duree(a[2][1])} {'≥' if a[4] > 0 else '≤'} {a[3]:g}"
    if a[0] in OPS:
        m = {"+": "plus", "-": "moins", "et": "et", "ou": "ou", "x": "renforcé par", "puis": f"{duree((a + [0])[3])} après"}[a[0]]
        return f"({lire(a[1])} {m} {lire(a[2])})"
    return f"{DIRECTION[a[0]]} {duree(a[1])}"


def calculer(mesure, a):
    """Valeur de la formule à chaque seconde, avec les seules données passées."""
    if a[0] == "si":
        x, f = calculer(mesure, a[1]), mesure(a[2][0], a[2][1])
        return np.where(f >= a[3] if a[4] > 0 else f <= a[3], x, 0)
    if a[0] not in OPS:
        return mesure(a[0], a[1])
    x, y = calculer(mesure, a[1]), calculer(mesure, a[2])
    if a[0] == "+":
        return (x + y) / 1.414
    if a[0] == "-":
        return (x - y) / 1.414
    if a[0] == "et":
        return np.where(x * y > 0, np.sign(x) * np.minimum(np.abs(x), np.abs(y)) * 1.5, 0)
    if a[0] == "ou":
        return np.where(np.abs(x) >= np.abs(y), x, y)
    if a[0] == "x":
        return x * np.clip(np.abs(y), 0, 2)
    d = a[3]
    return np.where(x * np.concatenate([np.zeros(d), y[:-d]]) > 0, x, 0)


def indicateur(nom, w, X, sigma, somme, avant, ema, mesure, autres):
    """Les indicateurs ajoutés par l'atelier. somme et ema ne regardent que le passé."""
    o, h, l, p, v, a = X
    ech = sigma * math.sqrt(w)
    court = max(2, w // 4)
    recul = lambda x, k: np.concatenate([np.full(k, x[0]), x[:-k]])
    if nom == "macd":
        m = np.log(ema(p, max(2, w // 2)) / ema(p, w))
        return (m - ema(m, max(2, w // 3))) / ech * 22
    if nom == "stochastique":
        haut, bas = np.maximum(avant(h, w, np.maximum), h), np.minimum(avant(l, w, np.minimum), l)
        k = somme((p - bas) / np.maximum(haut - bas, 1e-12), court) / court
        return (k - somme(k, w) / w) * 4
    if nom == "mfi":
        t = (h + l + p) / 3
        d = np.diff(t, prepend=t[0])
        f = somme(np.sign(d) * t * v, w) / np.maximum(somme(np.where(d != 0, t * v, 0), w), 1e-9)
        return f * math.sqrt(w) / 1.5
    if nom == "obv":
        f = somme(np.sign(np.diff(p, prepend=p[0])) * v, w)
        return f / np.maximum(np.sqrt(somme(f * f, MEMOIRE) / MEMOIRE), 1e-9)
    if nom == "chaikin":
        f = somme(np.where(h > l, (2 * p - h - l) / np.maximum(h - l, 1e-12), 0) * v, w)
        return f / np.maximum(np.sqrt(somme(f * f, MEMOIRE) / MEMOIRE), 1e-9)
    if nom in ("dmi", "adx"):
        up, dn = np.maximum(np.diff(h, prepend=h[0]), 0), np.maximum(-np.diff(l, prepend=l[0]), 0)
        up, dn = np.where(up > dn, up, 0), np.where(dn > up, dn, 0)
        d = (somme(up, w) - somme(dn, w)) / np.maximum(somme(up + dn, w), 1e-12) * math.sqrt(w) / 1.8
        return d if nom == "dmi" else np.abs(d)
    if nom == "keltner":
        atr = somme(np.maximum(h, recul(p, 1)) - np.minimum(l, recul(p, 1)), w) / w
        return (p - ema(p, w)) / np.maximum(atr * math.sqrt(w), p * 1e-6) * 3.5
    if nom == "ichimoku":
        milieu = lambda k: (avant(h, k, np.maximum) + avant(l, k, np.minimum)) / 2
        return np.log(milieu(max(2, w // 3)) / milieu(w)) / ech * 3
    if nom == "bougies":
        return somme(np.sign(p - o), w) / math.sqrt(w)
    if nom == "pente":                                      # pente des moindres carrés, par différence de moyennes
        moit = max(1, w // 2)
        s = somme(np.log(p / p[0]), moit) / moit
        return (s - recul(s, moit)) / ech * 2
    if nom == "acceleration":
        e = mesure("elan", w)
        return (e - recul(e, w)) / 1.414
    if nom == "repli":
        g, c = mesure("elan", w), np.log(p / recul(p, court)) / (sigma * math.sqrt(court))
        return np.where((g * c < 0) & (np.abs(c) > 0.7), g * 1.8, 0)
    if nom == "englobante":
        c1 = np.log(p / recul(p, w)) / ech
        c0 = recul(c1, w)
        return np.where((c1 * c0 < 0) & (np.abs(c1) > np.abs(c0)), c1 * 1.3, 0)
    if nom == "rond":                                       # juste au-dessus d'un chiffre rond : positif ; juste en dessous : négatif
        pas = 10 ** np.floor(np.log10(p)) / 100
        d = (p - np.round(p / pas) * pas) / p / ech
        return np.where(np.abs(d) < 1.5, np.sign(d) * (3 - 2 * np.abs(d)), 0)
    if nom == "foule":
        return (sum(autres("elan", w)) + mesure("elan", w)) / (len(autres("elan", w)) + 1) * 1.3
    if nom == "peloton":
        return (sum(autres("elan", w)) / max(1, len(autres("elan", w))) - mesure("elan", w)) * 1.2
    if nom == "delta":
        f = somme(2 * a - v, court) / np.maximum(somme(v, court), 1e-9) - somme(2 * a - v, w) / np.maximum(somme(v, w), 1e-9)
        return f / np.maximum(np.sqrt(somme(f * f, MEMOIRE) / MEMOIRE), 0.02)
    if nom == "divergence":                                 # le prix monte sans que le volume acheteur suive : négatif
        e, f = mesure("elan", w), mesure("flux", w)
        return np.where(e * f < 0, f * 1.2, 0)
    if nom == "agitation":
        r = np.diff(np.log(p), prepend=math.log(p[0]))
        return np.sqrt(somme(r * r, w) / w) / sigma
    if nom == "efficacite":
        return np.abs(p - recul(p, w)) / np.maximum(somme(np.abs(np.diff(p, prepend=p[0])), w), 1e-12) * math.sqrt(w)
    if nom == "memoire":
        r = np.diff(np.log(p), prepend=math.log(p[0]))
        return somme(r * recul(r, 1), w) / np.maximum(somme(r * r, w), 1e-15) * math.sqrt(w)
    raise KeyError(nom)
