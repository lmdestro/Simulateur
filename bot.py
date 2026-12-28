"""Barjot : scalping à très fort levier, argent FICTIF, vrais prix. Aucun ordre réel, aucune clé."""
import json
import os
import signal
import subprocess
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from zoneinfo import ZoneInfo
import datetime as dt

import numpy as np

import labo as L
from conscience import Conscience

API = "https://data-api.binance.vision/api/v3"
COINS = ("BTC", "ETH", "SOL", "XRP", "BNB")      # les plus liquides : les seuls où ce levier existe
DOSSIER = Path(os.environ.get("DOSSIER", "arene"))
MISE, LEVIER = 50, 50            # mise minimum en dollars ; même levier pour tous les trades
FRAIS = 0.0010                 # 0,05 % à l'ouverture + 0,05 % à la fermeture, tarif de base courant (Bybit, Kraken, Hyperliquid), en plus du vrai spread
EQUIPE, ESSAI, FENETRE, AJUSTEMENTS = 3, 10, 20, 3
BANC, MEME_SENS, EPREUVE = 40, 2, 8        # stratégies suivies sans argent ; positions maximum dans le même sens
HISTOIRE, QUEUE = 3 * 86400, 2400
PAUSE_PERTES = 300             # comme un pro : cinq minutes d'arrêt après trois pertes de suite
TECH = []


def fond(x):
    TECH.append(time.strftime("%H:%M ", time.gmtime()) + str(x)[:200])
    del TECH[:-40]


def heure(t, s=False):
    return dt.datetime.fromtimestamp(t, ZoneInfo("Europe/Brussels")).strftime("%H:%M:%S" if s else "%H:%M")


def prix(x):
    return f"{x:,.2f} $".replace(",", " ") if x >= 1000 else f"{x:.5g} $"


def lire(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "simulateur-papier/1.0"}), timeout=8) as r:
        return json.load(r)


class Marche:
    """Bougies d'une seconde et carnet Binance (données publiques)."""
    def __init__(self, lire=lire, horloge=time.time):
        self.lire, self.horloge, self.fils = lire, horloge, ThreadPoolExecutor(8)
        self.t, self.X, self.cote, self.ecart = {}, {}, {}, {c: 0.00002 for c in COINS}
        self.erreurs = self.releves = 0

    def essai(self, url):
        try:
            return self.lire(url)
        except Exception as err:
            self.erreurs += 1
            fond(f"Binance : {err}")

    def bougies(self, c, debut, nb):
        q = f"{API}/klines?symbol={c}USDT&interval=1s&limit={nb}&startTime={int(debut) * 1000}"
        r = self.essai(q)
        return None if r is None else [(x[0] // 1000, *(float(x[i]) for i in (1, 2, 3, 4, 5, 9))) for x in r]

    def charger(self):
        fin = int(self.horloge()) - 1
        def un(a):
            for essai in range(4):
                r = self.bougies(*a, 1000)
                if r:
                    return a[0], r
                time.sleep(1 + essai)
            return a[0], []
        lots = {c: {} for c in COINS}
        for c, r in self.fils.map(un, [(c, d) for c in COINS for d in range(fin - HISTOIRE, fin, 1000)]):
            lots[c].update({x[0]: x for x in r if x[0] < fin})
        for c in COINS:
            if len(lots[c]) < HISTOIRE * 0.8:
                raise SystemExit(f"Historique {c} incomplet : {len(lots[c])} secondes.")
            t0, t1 = fin - HISTOIRE, max(lots[c])
            lignes, avant = [], lots[c][min(lots[c])]
            for t in range(t0, t1 + 1):                    # seconde manquante : prix inchangé, volume nul
                x = lots[c].get(t)
                avant = x or (t, avant[4], avant[4], avant[4], avant[4], 0.0, 0.0)
                lignes.append(avant[1:])
            self.X[c], self.t[c] = np.array(lignes).T.copy(), t1

    def suivre(self):
        """Ajoute les secondes terminées. Renvoie {coin: nouvelles bougies}."""
        maintenant = int(self.horloge())
        livre = self.fils.submit(self.essai, f"{API}/ticker/bookTicker?symbols=" + urllib.parse.quote(json.dumps([c + "USDT" for c in COINS], separators=(",", ":"))))
        rep = list(self.fils.map(lambda c: self.bougies(c, self.t[c] + 1, 1000), COINS))
        neuves = {}
        for c, r in zip(COINS, rep):
            r = [x for x in r or [] if self.t[c] < x[0] < maintenant]
            if r:
                lignes, der = [], self.X[c][3, -1]
                vus = {x[0]: x for x in r}
                for t in range(self.t[c] + 1, r[-1][0] + 1):
                    x = vus.get(t) or (t, der, der, der, der, 0.0, 0.0)
                    der = x[4]
                    lignes.append(x)
                self.X[c] = np.concatenate([self.X[c], np.array([x[1:] for x in lignes]).T], axis=1)[:, -HISTOIRE:]
                self.t[c] = lignes[-1][0]
                neuves[c] = lignes
        for x in livre.result() or []:
            a, v = float(x["askPrice"]), float(x["bidPrice"])
            if a >= v > 0:
                c = x["symbol"][:-4]
                self.cote[c] = (a + v) / 2
                self.ecart[c] += 0.05 * ((a - v) / a - self.ecart[c])
        self.releves += bool(neuves)
        return neuves

    def aligner(self, queue=0):
        """Mêmes secondes pour toutes les cryptos."""
        fin, n = min(self.t.values()), min(x.shape[1] for x in self.X.values())
        n -= max(self.t.values()) - fin
        n = min(n, queue) if queue else n
        return {c: np.ascontiguousarray(self.X[c][:, self.X[c].shape[1] - (self.t[c] - fin) - n:self.X[c].shape[1] - (self.t[c] - fin)]) for c in COINS}, fin

    def cout(self, c):
        return self.ecart[c] + FRAIS


class Barjot:
    def __init__(self, marche, capital=100, etat=None):
        e = etat or {}
        if e and e.get("capital", 100) != capital:         # nouvelle bankroll : compteurs à zéro, savoir gardé
            e = {k: v for k, v in e.items() if k in ("equipe", "banc", "bannies", "recettes", "barre", "testees", "num", "journal", "cimetiere", "conscience")}
            for z in e.get("equipe", []):
                z.update(n=0, total=0.0, bilan=0.0, trades=[], entree=marche.horloge())
            e["journal"] = e.get("journal", []) + [f"{heure(marche.horloge())} : Nouveau départ avec {capital} $, {MISE} $ minimum par trade et levier x{LEVIER}. Le savoir est gardé."]
        if e and e.get("nb") and e.get("frais", 0.00015) != FRAIS:      # nouveau tarif : on garde le solde, mais on compte à part
            d = (FRAIS - e.get("frais", 0.00015)) * 100
            e["repere"] = {"t": marche.horloge(), "cumul": e["cumul"], "nb": e["nb"], "gagnes": e["nb_gagnes"]}
            for v in e.get("conscience", {}).get("vecu", {}).values():      # ses souvenirs sont recalculés au nouveau tarif
                v[1], v[2] = v[1] - d * v[0], v[2] - 2 * d * v[1] + d * d * v[0]
            e["journal"] = e.get("journal", []) + [f"{heure(marche.horloge())} : Frais alignés sur les vraies plateformes : {FRAIS * 100:.2f} % aller-retour, plus le spread."]
        self.repere = e.get("repere")
        self.m, self.capital = marche, capital
        self.conscience, self.fantomes = Conscience(e.get("conscience")), {}
        self.libre, self.positions = e.get("libre", float(capital)), {}
        self.trades, self.equipe, self.journal = e.get("trades", []), e.get("equipe", []), e.get("journal", [])
        self.cimetiere, self.vies, self.num = e.get("cimetiere", []), e.get("vies", []), e.get("num", 0)
        self.bannies = e.get("bannies", {})
        self.banc = e.get("banc", [])
        for z in self.equipe:
            z.setdefault("ne", marche.horloge())
            z.setdefault("direct", [0, 0, 0])
        self.debut_vie, self.secondes = e.get("debut_vie") or marche.horloge(), e.get("secondes", 0)
        self.nb, self.nb_gagnes, self.cumul = e.get("nb", 0), e.get("nb_gagnes", 0), e.get("cumul", 0.0)
        self.par_raison = e.get("par_raison", {})
        self.pause, self.apres, self.vu, self.a_revoir = 0, {}, 0, False
        self.labo = L.Labo({c: marche.cout(c) for c in COINS}, e.get("recettes", []), e.get("barre", 0))
        self.labo.total = e.get("testees", 0)

    def etat(self):
        return {"capital": self.capital, "frais": FRAIS, "repere": self.repere, "conscience": self.conscience.etat(), "libre": self.libre + sum(p["mise"] for p in list(self.positions.values())), "trades": self.trades[-400:], "equipe": self.equipe, "journal": self.journal[-200:], "cimetiere": self.cimetiere[-60:],
                "vies": self.vies, "num": self.num, "banc": self.banc, "bannies": self.bannies, "debut_vie": self.debut_vie, "secondes": self.secondes, "nb": self.nb,
                "nb_gagnes": self.nb_gagnes, "cumul": self.cumul, "par_raison": self.par_raison, "testees": self.labo.total,
                "recettes": [r for r, _ in self.labo.classement(60)] or self.labo.garder, "barre": self.labo.barre()}

    def noter(self, x):
        self.journal.append(f"{heure(self.m.horloge())} : {x}")

    # --- Compte
    def pnl(self, c, p=None):
        p = p or self.positions[c]
        v = (self.m.cote.get(c, p["entree"]) / p["entree"] - 1) * p["sens"] - p["cout"]
        return max(-p["mise"], p["mise"] * p["levier"] * v)

    def total(self):
        return self.libre + sum(p["mise"] + self.pnl(c) for c, p in self.positions.items())

    def ouvrir(self, c, z, sens, ctx):
        r, cout = z["recette"], self.m.cout(c)
        # 50 $ au minimum. Une stratégie qui a fait ses preuves sur des prix inédits peut monter à un dixième du solde.
        solidite, moyenne, nb = z["direct"]
        sure = nb >= 10 and moyenne > 0 and solidite >= 1 and self.pertes_de_suite() < 2
        mise = max(MISE, round(self.total() * 0.1)) if sure else MISE
        mise = mise if mise <= self.libre else MISE
        if mise > self.libre or c not in self.m.cote:
            return
        if sum(p["sens"] == sens for p in self.positions.values()) >= MEME_SENS:      # trois fois le même pari = un seul gros pari
            return
        levier, regle = LEVIER, self.conscience.interdit(ctx)
        if regle and c in self.fantomes:
            return
        p = {"sens": sens, "mise": mise, "levier": levier, "entree": self.m.cote[c], "t": self.m.horloge(), "cout": cout, "id": z["id"],
                             "stop": r["stop"] / 100, "objectif": r["objectif"] / 100, "suiveur": r["suiveur"] / 100, "duree": r["duree"], "mieux": 0.0, "sortie": r.get("sortie"), "tendance": ctx["tendance"], "ctx": ctx, "prevu": mise * levier * z["attendu"] / 100}
        if regle:                                          # sa mémoire dit non : il regarde ce que ça aurait donné, sans argent
            self.fantomes[c] = {**p, "regle": regle}
            return
        self.libre -= mise
        self.positions[c] = p

    def fermer(self, c, var, raison):
        p = self.positions.pop(c)
        g = p["mise"] * p["levier"] * (var - p["cout"])
        if g <= -p["mise"]:
            g, raison = -p["mise"], "liquidation"
        self.libre += p["mise"] + g
        x = {"coin": c, "gain": g, "raison": raison, "sens": p["sens"], "levier": p["levier"], "mise": p["mise"], "id": p["id"], "t": self.m.horloge(),
             "tenu": self.m.horloge() - p["t"], "mieux": p["mieux"], "cout": p["cout"], "var": var, "prevu": p["prevu"], "tendance": p["tendance"], "prix": p["entree"] * (1 + var * p["sens"]), "apres": None, "lecon": "", **{k: p["ctx"][k] for k in ("technique", "tendance_nom", "agitation", "volume", "tranche")}}
        self.trades.append(x)
        if raison != "fin de session":                     # une fermeture forcée n'apprend rien
            for y in self.conscience.vivre(x, heure(x["t"])):
                self.noter(y)
        self.nb, self.nb_gagnes, self.cumul = self.nb + 1, self.nb_gagnes + (g > 0), self.cumul + g
        n, s = self.par_raison.get(raison, (0, 0.0))
        self.par_raison[raison] = [n + 1, s + g]
        self.apres[c] = self.m.horloge() + 10
        for z in self.equipe:
            if z["id"] == p["id"]:
                z["n"], z["total"] = z["n"] + 1, z["total"] + g
                z["trades"] = (z["trades"] + [{k: x[k] for k in ("gain", "raison", "mieux", "cout", "prevu", "tendance", "t")}])[-FENETRE:]
        if self.pertes_de_suite() and self.pertes_de_suite() % 3 == 0:
            self.pause = self.m.horloge() + PAUSE_PERTES

    def lecons(self):
        """Cinq minutes après chaque sortie, il regarde ce que le prix a fait et se demande s'il a eu raison."""
        t = self.m.horloge()
        for x in self.trades[-30:]:
            if x.get("apres", 0) is not None or t - x["t"] < 300 or x["coin"] not in self.m.cote:
                continue
            a = x["apres"] = (self.m.cote[x["coin"]] / x["prix"] - 1) * x["sens"]
            fort = 2 * x["cout"]
            if a > fort:
                x["lecon"] = "stop trop serré, le prix est reparti du bon côté" if x["raison"] == "stop" else "sorti trop tôt"
            elif a < -fort:
                x["lecon"] = "bonne sortie, ça a encore baissé contre lui"
            else:
                x["lecon"] = "sortie correcte"
            if x["gain"] <= 0:
                x["lecon"] += " ; " + ("jamais en gain : mauvaise entrée" if x["mieux"] < x["cout"] else "était en gain, gain rendu") + (", à contre-tendance" if x["tendance"] < -0.3 else "")
            self.conscience.completer(x["t"], x["lecon"].split(" ; ")[0])
            for z in self.equipe:
                for y in z["trades"]:
                    if z["id"] == x["id"] and y.get("t") == x["t"]:
                        y["apres"] = a

    def pertes_de_suite(self):
        n = 0
        for x in self.trades[::-1]:
            if x["gain"] > 0:
                break
            n += 1
        return n

    @staticmethod
    def avancer(p, bougies):
        """Rejoue les secondes écoulées avec leur plus haut et leur plus bas, comme au labo. Renvoie (variation, raison) si ça se ferme."""
        for t, o, h, l, f in [(x[0], *map(float, x[1:5])) for x in bougies]:
            if t <= p["t"]:
                continue
            e, s = p["entree"], p["sens"]
            ouv, haut, bas = (o / e - 1) * s, (h / e - 1 if s > 0 else 1 - l / e), (l / e - 1 if s > 0 else 1 - h / e)
            niv, nom = -p["stop"], "stop"
            if p["mieux"] >= p["suiveur"] + p["cout"] + L.ACTIVATION and p["mieux"] - p["suiveur"] > niv:
                niv, nom = p["mieux"] - p["suiveur"], "stop suiveur"
            if bas <= niv:
                return min(ouv, niv) - L.GLISSEMENT, nom
            if haut >= p["objectif"]:
                return p["objectif"], "objectif"
            if t - p["t"] >= p["duree"]:
                return (f / e - 1) * s, "durée"
            p["mieux"] = max(p["mieux"], haut)

    def surveiller(self, neuves):
        for c in list(self.positions):
            x = self.avancer(self.positions[c], neuves.get(c, []))
            if x:
                self.fermer(c, *x)
        for c in list(self.fantomes):
            x = self.avancer(self.fantomes[c], neuves.get(c, []))
            if x:
                self.dissiper(c, x[0])

    def dissiper(self, c, var):
        p = self.fantomes.pop(c)
        m = self.conscience.verifier(p["regle"], var - p["cout"], heure(self.m.horloge()))
        self.apres[c] = max(self.apres.get(c, 0), self.m.horloge() + 10)
        if m:
            self.noter(m)

    def contexte(self, D, c, z, sens):
        """Ce qu'il voit au moment d'entrer : c'est ce dont il se souviendra."""
        s, tend, vol = D.sigma[c], float(D.mesure(c, "elan", 600)[-1]) * sens, float(D.mesure(c, "volume", 60)[-1])
        a = float(s[-1] / np.median(s[L.MEMOIRE:]))
        h = int(heure(self.m.horloge())[:2]) // 4 * 4
        return {"coin": c, "sens": sens, "technique": L.technique(z["recette"]), "tendance": tend,
                "tendance_nom": "contre la tendance" if tend < -0.5 else "avec la tendance" if tend > 0.5 else "sans tendance",
                "agitation": "agité" if a > 1.25 else "calme" if a < 0.8 else "normal", "volume": "fort" if vol > 1.5 else "faible" if vol < 0.6 else "normal",
                "tranche": f"{h} h et {h + 4} h"}

    # --- Décisions
    def merite(self, z):
        """Note du labo, plus la solidité sur prix inédits, qui compte de plus en plus avec le nombre de trades."""
        s, _, n = z["direct"]
        return z["note"] * 0.5 + s * min(1, n / 20)

    @staticmethod
    def admise(z):
        """Une invention doit d'abord gagner sans argent, sur des prix inédits. Seule exception : une note très au-dessus de la chance."""
        return z.get("forte") or not z["recette"]["famille"].startswith("f:") or (z["direct"][2] >= EPREUVE and z["direct"][1] > 0 and z["direct"][0] >= 0.5)

    def recruter(self):
        """Le meilleur du banc d'essai prend la place libre. Rien de rentable sur le banc : la place reste vide."""
        prises = {L.idee(z["recette"]) for z in self.equipe}
        t = self.m.horloge()
        self.bannies = {k: v for k, v in self.bannies.items() if v > t}
        choix = [z for z in self.banc if L.idee(z["recette"]) not in prises and L.idee(z["recette"]) not in self.bannies
                 and z["attendu"] > 0 and z["appris"] > 0 and not (z["direct"][2] >= 5 and z["direct"][1] <= 0) and self.admise(z)]
        if not choix:
            return False
        x = max(choix, key=self.merite)
        self.banc = [z for z in self.banc if z is not x]
        self.num += 1
        z = {**x, "id": f"B{self.num}", "n": 0, "total": 0.0, "ajuste": 0, "trades": [], "bilan": 0.0, "entree": t}
        self.equipe.append(z)
        self.noter(f"{z['id']} entre en jeu : {L.decrire(z['recette'])}. Labo : {z['appris']:+.3f} % puis {z['attendu']:+.3f} % par trade au contrôle, frais déduits. Sur prix inédits : {z['direct'][2]} trades, {z['direct'][1]:+.3f} %.")
        return True

    def sortir(self, z, pourquoi, banc=False):
        self.equipe.remove(z)
        self.bannies[L.idee(z["recette"])] = self.m.horloge() + (1800 if banc else 10800)
        self.cimetiere.append({"id": z["id"], "bilan": z["bilan"] + z["total"], "ajuste": z["ajuste"], "texte": L.decrire(z["recette"])})
        self.noter(f"{z['id']} sort du jeu, {z['bilan'] + z['total']:+.2f} $ au total : {pourquoi}.")

    def occupe(self, z):
        return any(p["id"] == z["id"] for p in self.positions.values())

    def reviser(self):
        """Après chaque mise à jour du labo : on n'attend pas la perte pour remplacer une stratégie dépassée."""
        t = self.m.horloge()
        for z in list(self.equipe):
            if self.occupe(z):
                continue
            autres = [x for x in self.banc if x["attendu"] > 0 and x["appris"] > 0 and x["direct"][2] >= 10 and x["direct"][1] > 0
                      and L.idee(x["recette"]) not in {L.idee(y["recette"]) for y in self.equipe if y is not z}]
            if z["attendu"] <= 0 or z.get("appris", 1) <= 0:
                self.sortir(z, "le labo ne la trouve plus rentable avec les prix récents", True)
            elif z["direct"][2] >= 15 and z["direct"][1] <= 0:
                self.sortir(z, f"perdante sur {z['direct'][2]} trades joués sur prix inédits")
            elif t - z.get("entree", 0) > 5400 and not any(x["id"] == z["id"] and x["t"] > t - 5400 for x in self.trades):
                self.sortir(z, "aucun trade en une heure et demie, elle bloquait une place", True)
            elif z["total"] <= 0 and autres and max(map(self.merite, autres)) > self.merite(z) + 1:
                self.sortir(z, "le banc d'essai a nettement mieux", True)

    def juger(self, z, force=False):
        recent = sum(x["gain"] for x in z["trades"][-FENETRE:])
        if not force and z["n"] < ESSAI or recent >= 0 or self.occupe(z) or not self.labo.D:
            return
        if z["ajuste"] < AJUSTEMENTS and z["trades"]:
            c = self.labo.corriger(z["recette"], z["trades"])
            if c and c[1]["appris"][1] > 0 and c[1]["controle"][1] > 0:
                r, j, cause = c
                self.noter(f"{z['id']} perd {-recent:.2f} $ sur ses {min(len(z['trades']), FENETRE)} derniers trades (il prévoyait {sum(x['prevu'] for x in z['trades']):+.2f} $). Diagnostic : {cause}. Correction {z['ajuste'] + 1} sur {AJUSTEMENTS} : {L.decrire(r)}.")
                z["bilan"] += z["total"]
                z.update(recette=r, n=0, total=0.0, ajuste=z["ajuste"] + 1, trades=[], ne=self.m.horloge(), direct=[0, 0, 0], entree=self.m.horloge())
                self.fiche(z, j)
                return
        self.sortir(z, f"perdante après {z['ajuste']} corrections, aucune version rentable trouvée")

    def ruine(self):
        if self.positions or self.libre >= MISE:
            return
        t = self.m.horloge()
        self.vies.append({"debut": self.debut_vie, "fin": t})
        self.noter(f"Il reste {self.libre:.2f} $, moins que la mise de {MISE} $, après {(t - self.debut_vie) / 60:.0f} minutes. Remise à {self.capital} $ (n° {len(self.vies)}) et correction des stratégies perdantes.")
        self.libre, self.debut_vie = float(self.capital), t
        for z in list(self.equipe):
            self.juger(z, True)

    def tour(self):
        neuves = self.m.suivre()
        self.surveiller(neuves)
        self.ruine()
        if self.a_revoir:
            self.a_revoir = False
            self.reviser()
        for z in list(self.equipe):
            self.juger(z)
        while len(self.equipe) < EQUIPE and self.recruter():
            pass
        t = self.m.horloge()
        fin = min(self.m.t.values())
        self.lecons()
        if not neuves or fin == self.vu or t - fin > 5:       # prix trop vieux : on ne décide rien
            return
        self.vu = fin
        libres = [c for c in COINS if c not in self.positions and self.apres.get(c, 0) <= t] if t >= self.pause and self.libre >= MISE and self.equipe else []
        if not libres and not any(p.get("sortie") for p in [*self.positions.values(), *self.fantomes.values()]):
            return
        D = L.Donnees(self.m.aligner(QUEUE)[0])
        for c, p in list(self.positions.items()):             # à chaque seconde : ce trade a-t-il encore une raison d'être ?
            if self.m.t[c] > p["t"] and L.retourne(p.get("sortie"), D, c, p["sens"]):
                self.fermer(c, (self.m.cote[c] / p["entree"] - 1) * p["sens"], "retournement")
        for c, p in list(self.fantomes.items()):
            if self.m.t[c] > p["t"] and L.retourne(p.get("sortie"), D, c, p["sens"]):
                self.dissiper(c, (self.m.cote[c] / p["entree"] - 1) * p["sens"])
        if libres:
            for z in sorted(self.equipe, key=lambda z: -self.merite(z)):
                for c in list(libres):
                    if z["recette"]["famille"] == "meneur" and c == "BTC":
                        continue
                    s = L.signal(z["recette"], D, c)
                    if s:
                        self.ouvrir(c, z, s, self.contexte(D, c, z, s))
                    if c in self.positions:
                        libres.remove(c)

    def fiche(self, z, j):
        z.update(note=j["note"], appris=j["appris"][1], attendu=j["controle"][1], forte=self.labo.solide(j), champion=self.labo.solide(j) and z["direct"][2] >= 20 and z["direct"][0] >= 2)

    def renoter(self):
        """Données rafraîchies : équipe et banc d'essai sont renotés, y compris sur les prix arrivés depuis leur découverte."""
        self.labo.couts = {c: self.m.cout(c) for c in COINS}
        X, fin = self.m.aligner()
        self.labo.charger(X, fin)
        self.remplir()

    def remplir(self):
        banc = []
        for z in list(self.equipe) + self.banc:
            j = self.labo.essayer(z["recette"])
            z["direct"] = list(self.labo.inedit(z["recette"], z["ne"]))
            if j:
                self.fiche(z, j)
            elif z not in self.equipe:
                continue
            if z not in self.equipe and z["attendu"] > 0 and z["appris"] > 0 and not (z["direct"][2] >= 12 and z["direct"][1] <= 0):
                banc.append(z)
        connues = {L.idee(z["recette"]) for z in banc + self.equipe}
        for r in self.labo.candidates(BANC - len(banc), connues):
            j = self.labo.essayer(r)
            if j:
                z = {"recette": r, "ne": self.labo.fin, "direct": [0, 0, 0]}
                self.fiche(z, j)
                banc.append(z)
        self.banc, self.a_revoir = banc, True

    # --- Affichage
    def lignes(self):
        return [(c, p, self.pnl(c, p)) for c, p in sorted(list(self.positions.items()), key=lambda x: -self.pnl(*x))]

    def ecran(self):
        O = ["", "━" * 30, f"{heure(self.m.horloge(), True)}   SOLDE  {self.total():.2f} $", f"           libre  {self.libre:.2f} $", f"           ✅ {self.nb_gagnes} gagnants   ❌ {self.nb - self.nb_gagnes} perdants",
             f"           🧠 {len(self.conscience.lecons)} échecs expliqués, {len(self.conscience.regles)} règles",
             f"           remis à {self.capital} $ : {len(self.vies)} fois", "━" * 30]
        for c, p, g in self.lignes():
            O += [f"{'🟢' if g >= 0 else '🔴'} {c}  {'LONG' if p['sens'] > 0 else 'SHORT'} x{p['levier']}   PNL {g:+.2f} $ ({g / p['mise'] * 100:+.0f} %)", f"   {prix(p['entree'])} → {prix(self.m.cote.get(c, p['entree']))}   misé {p['mise']:.0f} $"]
        if not self.positions:
            O.append("Pause de 5 min après 3 pertes de suite." if self.m.horloge() < self.pause else "Aucune stratégie n'a réussi l'épreuve : il cherche." if not self.equipe else "Aucun trade ouvert, il guette.")
        if self.trades:
            O += ["", "Derniers fermés :"] + [f"{'🟢' if x['gain'] > 0 else '🔴'} {heure(x['t'])}  {x['coin']} {'LONG' if x['sens'] > 0 else 'SHORT'} x{x['levier']}  {x['gain']:+.2f} $" for x in self.trades[-5:][::-1]]
        print("\n".join(O), flush=True)

    def page(self, en_cours):
        O = [f"# Solde : {self.total():.2f} $", "", f"Argent libre : **{self.libre:.2f} $**. Remis à {self.capital} $ : **{len(self.vies)} fois**. " + (f"Mis à jour à {heure(self.m.horloge())}." if en_cours else "En pause."), "",
             f"✅ Trades gagnants : **{self.nb_gagnes}** &nbsp; ❌ Trades perdants : **{self.nb - self.nb_gagnes}**", "",
             f"Gain ou perte depuis le début, remises comprises : **{self.cumul:+.2f} $**", "",
             *([f"Avec les vrais frais, depuis le {dt.datetime.fromtimestamp(self.repere['t'], ZoneInfo('Europe/Brussels')):%d/%m à %H:%M} : **{self.cumul - self.repere['cumul']:+.2f} $** en {self.nb - self.repere['nb']} trades", ""] if self.repere else []), "## Trades ouverts", ""]
        if self.positions:
            O += ["| Trade | Entrée → actuel | Misé | PNL |", "|---|---|---|---|"]
            O += [f"| **{c}** {'Long' if p['sens'] > 0 else 'Short'} x{p['levier']} | {prix(p['entree'])} → {prix(self.m.cote.get(c, p['entree']))} | {p['mise']:.0f} $ | {'🟢' if g >= 0 else '🔴'} **{g:+.2f} $** ({g / p['mise'] * 100:+.0f} %) |" for c, p, g in self.lignes()]
        else:
            O.append("Aucun trade ouvert." if self.equipe else "Aucun trade ouvert : aucune stratégie n'est rentable après les frais pour l'instant, il cherche.")
        if self.trades:
            O += ["", "## Derniers trades fermés", "", "| Heure | Trade | PNL |", "|---|---|---|"]
            O += [f"| {heure(x['t'])} | **{x['coin']}** {'Long' if x['sens'] > 0 else 'Short'} x{x['levier']} | {'🟢' if x['gain'] > 0 else '🔴'} **{x['gain']:+.2f} $** ({x['gain'] / x['mise'] * 100:+.0f} %) |" for x in self.trades[-10:][::-1]]
        k = self.conscience
        O += ["", f"🧠 [Sa conscience](conscience.md) : {len(k.lecons)} échecs expliqués, {len(k.regles)} règles apprises."]
        return "\n".join(O + ["", "[Détails : historique, stratégies, corrections](details.md)"]) + "\n"

    def details(self):
        b, T = self.labo.barre(), self.trades
        O = ["# Détails", "", f"Résultat cumulé, toutes remises comprises : **{self.cumul:+.2f} $** en {self.nb} trades, dont {self.nb_gagnes} gagnants. {self.secondes / 3600:.1f} h simulées.", "",
             "## Stratégies en jeu", "", f"✨ = stratégie qu'il a inventée, à partir de {len(L.A.DIRECTION) + len(L.A.AMBIANCE)} indicateurs et {len(L.A.CLASSIQUES)} stratégies classiques.", ""]
        for z in self.equipe:
            O.append(f"- **{z['id']}{' 🏆' if z['champion'] else ''}** : {L.decrire(z['recette'])}. Depuis son dernier réglage : {z['n']} trades, {z['total']:+.2f} $. Corrections : {z['ajuste']}. Attendu : {z['attendu']:+.3f} % du prix par trade. Note {z['note']:.2f}. Sur prix inédits : {z['direct'][2]} trades, {z['direct'][1]:+.3f} % en moyenne.")
        O += ["", f"🏆 = meilleure que la chance. Note à atteindre : {max(4, 1.25 * b):.2f}. {self.labo.total} stratégies testées sur 3 jours de vrais prix, seconde par seconde.", "", "## Banc d'essai", "", f"Stratégies suivies sans argent, sur des prix arrivés après leur découverte. Une invention ✨ doit y gagner sur au moins {EPREUVE} trades avant de jouer avec de l'argent.", "", "| Règles | Note | Prix inédits |", "|---|---|---|"]
        O += [f"| {L.decrire(z['recette'])} | {z['note']:.2f} | {z['direct'][2]} trades, {z['direct'][1]:+.3f} % |" for z in sorted(self.banc, key=lambda z: -self.merite(z))[:12]]
        O += ["", "## Meilleures au labo", "", "| Règles | Note | Apprentissage | Contrôle | Trades par jour |", "|---|---|---|---|---|"]
        O += [f"| {L.decrire(r)} | {j['note']:.2f} | {j['appris'][1]:+.3f} % | {j['controle'][1]:+.3f} % | {j['par_jour']:.0f} |" for r, j in self.labo.classement(8)]
        O += ["", "## Pourquoi les trades se ferment", "", "| Sortie | Nombre | Résultat |", "|---|---|---|"] + [f"| {k} | {n} | {s:+.2f} $ |" for k, (n, s) in self.par_raison.items()]
        O += ["", "## Journal", ""] + ["- " + x for x in self.journal[-80:][::-1]]
        O += ["", "## Derniers trades", "", "| Heure | Trade | Tenu | Sortie | Prévu | Résultat | Ce qu'il en retient |", "|---|---|---|---|---|---|---|"]
        O += [f"| {heure(x['t'], True)} | {x['coin']} {'Long' if x['sens'] > 0 else 'Short'} x{x['levier']} ({x['id']}) | {x['tenu']:.0f} s | {x['raison']} | {x['prevu']:+.2f} $ | {'🟢' if x['gain'] > 0 else '🔴'} {x['gain']:+.2f} $ | {x.get('lecon', '')} |" for x in T[-100:][::-1]]
        O += ["", "Coût compté par trade, aller-retour : " + ", ".join(f"{c} {self.m.cout(c) * 100:.4f} %" for c in COINS) + " de la position (vrai spread + 0,05 % à l'ouverture + 0,05 % à la fermeture). Un stop sort en plus 0,01 % moins bien que prévu.", "",
              f"Technique : {self.m.releves} relevés, {self.m.erreurs} erreurs. Labo : {self.labo.tests[0]} essais réels, {self.labo.tests[1]} sur faux marché. {self.labo.erreur}", ""] + ["- " + x for x in TECH[::-1]]
        return "\n".join(O) + "\n"

    def sauver(self, en_cours=True):
        DOSSIER.mkdir(parents=True, exist_ok=True)
        for nom, x in (("etat.json", json.dumps(self.etat(), default=float)), ("README.md", self.page(en_cours)), ("details.md", self.details()), ("conscience.md", self.conscience.page())):
            (DOSSIER / nom).write_text(x, encoding="utf-8")


def publier():
    if os.environ.get("PUBLIER") != "1":
        return
    for cmd in (["add", str(DOSSIER)], ["commit", "-qm", "Résultats barjot"], ["pull", "-q", "--rebase"], ["push", "-q"]):
        r = subprocess.run(["git", *cmd], capture_output=True, text=True)
        if r.returncode:
            fond(f"git {cmd[0]} : {(r.stderr or r.stdout).strip()}")
            if cmd[0] == "pull":
                subprocess.run(["git", "rebase", "--abort"], capture_output=True)
            if cmd[0] in ("commit", "pull"):
                return


def main():
    heures = min(max(float(os.environ.get("HEURES") or 4.8), 0.02), 5.5)
    capital = max(float(os.environ.get("CAPITAL") or 100), 10)
    chemin, etat = DOSSIER / "etat.json", None
    if chemin.exists() and os.environ.get("REMISE_A_ZERO") != "true":
        etat = json.loads(chemin.read_text(encoding="utf-8"))
    m = Marche()
    print("Je charge 3 jours de prix, seconde par seconde...", flush=True)
    m.charger()
    for _ in range(3):
        m.suivre()
    a = Barjot(m, int(capital), etat)
    a.renoter()
    a.labo.demarrer()
    print("Je teste des stratégies pendant 3 minutes avant le premier trade...", flush=True)
    fils, stop, debut = ThreadPoolExecutor(2), [], time.time()
    for s in (signal.SIGINT, signal.SIGTERM):
        signal.signal(s, lambda *_: stop.append(1))
    while time.time() < debut + 180 and not stop:
        time.sleep(1)
    a.remplir()                                          # le banc d'essai profite des 3 minutes de recherche
    m.suivre()
    dernier = affiche = sauve = note = time.time()
    travail = envoi = None
    while time.time() < debut + heures * 3600 and not stop:
        t = time.time()
        a.tour()
        a.secondes += t - dernier
        dernier = t
        if t - affiche >= 10:
            affiche = t
            a.ecran()
        if t - note >= 900 and (travail is None or travail.done()):
            if travail and travail.exception():
                fond(f"labo : {travail.exception()}")
            note, travail = t, fils.submit(a.renoter)
        if t - sauve >= 120 and (envoi is None or envoi.done()):
            sauve = t
            a.sauver()
            envoi = fils.submit(publier)                 # en arrière-plan : les stops sont surveillés pendant l'envoi
        time.sleep(max(0.05, 1 - (time.time() - t)))
    for c in list(a.positions):                          # à ce levier, rien ne reste ouvert sans surveillance
        a.fermer(c, (m.cote[c] / a.positions[c]["entree"] - 1) * a.positions[c]["sens"], "fin de session")
    a.labo.actif = False
    fils.shutdown(wait=True)
    a.sauver(False)
    publier()
    a.ecran()


if __name__ == "__main__":
    main()
