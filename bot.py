"""Barjot : scalping à très fort levier, argent FICTIF, vrais prix. Aucun ordre réel, aucune clé."""
import json
import os
import signal
import subprocess
import threading
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from zoneinfo import ZoneInfo
import datetime as dt

import numpy as np

import labo as L
from collegue import Duo
from conscience import Conscience
import refus as R

API = "https://data-api.binance.vision/api/v3"
COINS = ("BTC", "ETH", "SOL", "XRP", "BNB", "DOGE", "ADA", "LINK", "AVAX", "LTC")      # les dix cryptos de référence, sur lesquelles le labo cherche
GECKO = "https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&order=market_cap_desc&per_page=250&page=1"
EXCLUS = set("U USDT USDC DAI USDE USDS FDUSD TUSD USD1 PYUSD BUSD USDP RLUSD USDD USDG EURC EURI EUR AEUR XUSD BFUSD USTC PAXG XAUT WBTC WETH WBETH STETH WSTETH BNSOL CBBTC WEETH NVDAB SPCXB CRCLB TSLAB AAPLB MSTRB COINB HOODB GOOGLB METAB AMZNB MSFTB SPYB QQQB".split())
TAILLE, HISTOIRE_LARGE = 100, 20 * 1440        # cryptos surveillées ; minutes de prix gardées pour les 90 autres
COUT_MAX = 0.0016                              # au-delà, le spread mange tout : crypto trop chère à trader
DOSSIER = Path(os.environ.get("DOSSIER", "arene"))
MISE, LEVIER = 50, 50            # mise minimum en dollars ; même levier pour tous les trades
PLACE, IMMEDIAT = 0.0002, 0.00055      # frais par ordre : placé à l'avance, ou immédiat (tarif de base Bybit)
FRAIS = PLACE + IMMEDIAT       # entrée placée, sortie immédiate ; un objectif atteint sort par un ordre placé : 0,04 % en tout
EQUIPE, ESSAI, FENETRE, AJUSTEMENTS = 5, 10, 20, 3
APPRENTIES = 4                 # stratégies pas encore prouvées, qui jouent en direct sans argent pour apprendre
RISQUE, PERTE_JOUR = 0.10, 0.08       # part du solde perdue si tous les stops sautent ; perte sur 24 h qui l'arrête
BANC, MEME_SENS, EPREUVE = 40, 3, 15        # stratégies suivies sans argent ; positions maximum dans le même sens
HISTOIRE, QUEUE = 90 * 1440, 2500          # en minutes
PAUSE_PERTES = 1800            # comme un pro : une demi-heure d'arrêt après trois pertes de suite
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
    """Prix publics Binance : bougies d'une minute pour décider, d'une seconde pour surveiller les trades ouverts."""
    def __init__(self, lire=lire, horloge=time.time):
        self.lire, self.horloge, self.fils = lire, horloge, ThreadPoolExecutor(24)
        self.univers, self.minutes, self.suivies, self.verrou, self.prochain, self.vus, self.gardees = list(COINS), {}, set(), threading.Lock(), 0.0, set(), []
        self.t, self.X, self.cote, self.ecart, self.ts = {}, {}, {}, {c: 0.00002 for c in COINS}, {}
        self.erreurs = self.releves = 0

    def essai(self, url):
        try:
            return self.lire(url)
        except Exception as err:
            self.erreurs += 1
            fond(f"Binance : {err}")

    def bougies(self, c, debut, nb, pas="1m"):
        with self.verrou:                                  # 30 demandes par seconde au plus : la limite de Binance est respectée
            attente = self.prochain - time.time()
            self.prochain = max(self.prochain, time.time()) + 1 / 30
        if attente > 0:
            time.sleep(attente)
        r = self.essai(f"{API}/klines?symbol={c}USDT&interval={pas}&limit={nb}&startTime={int(debut) * 1000}")
        return None if r is None else [(x[0] // 1000, *(float(x[i]) for i in (1, 2, 3, 4, 5, 9))) for x in r]

    def choisir(self, gardees=()):
        """Les 100 plus grosses cryptos échangées sur Binance, sans stables ni copies d'une autre crypto."""
        self.gardees = list(gardees)
        cap = self.essai(GECKO) or []
        info = self.essai(f"{API}/ticker/24hr?type=MINI") or []
        volumes = {x["symbol"][:-4]: float(x["quoteVolume"]) for x in info if x["symbol"].endswith("USDT") and float(x["quoteVolume"]) > 0}
        action = lambda x: any(m in str(x.get("name", "")).lower() for m in ("stock", "tokenized", "ondo tokenized", "etf"))      # une action emballée n'est pas une crypto
        noms = [str(x.get("symbol", "")).upper() for x in cap if not action(x)] or sorted(volumes, key=lambda c: -volumes[c])
        bons = [c for c in dict.fromkeys([*COINS, *noms]) if c in volumes and c not in EXCLUS and c.isalnum() and c.isascii()]
        self.univers = list(dict.fromkeys([*COINS, *bons[:TAILLE + 20], *gardees]))      # 20 de réserve : certaines sont trop récentes

    def charger(self):
        fin = int(self.horloge()) // 60 * 60                 # la minute en cours n'est pas terminée
        def un(a):
            for essai in range(4):
                r = self.bougies(*a, 1000)
                if r:
                    return a[0], r
                time.sleep(1 + essai)
            return a[0], []
        duree = {c: HISTOIRE if c in COINS else HISTOIRE_LARGE for c in self.univers}
        lots = {c: {} for c in self.univers}
        for c, r in self.fils.map(un, [(c, d) for c in self.univers for d in range(fin - duree[c] * 60, fin, 60000)]):
            lots[c].update({x[0]: x for x in r if x[0] < fin})
        gardees, places = set(self.gardees), TAILLE
        for c in list(self.univers):
            if places <= 0 and c not in gardees:
                self.univers.remove(c)
                continue
            actives = sum(x[5] > 0 for x in lots[c].values())
            if c in COINS and len(lots[c]) < HISTOIRE * 0.8:
                raise SystemExit(f"Historique {c} incomplet : {len(lots[c])} minutes.")
            if c not in COINS and (len(lots[c]) < duree[c] * 0.95 or actives < duree[c] * 0.5):      # trop récente, ou presque jamais échangée
                self.univers.remove(c)
                continue
            places -= 1
            t0, t1 = fin - duree[c] * 60, max(lots[c])
            self.X[c], self.t[c] = np.array([x[1:] for x in self.remplir(lots[c], t0, t1, lots[c][min(lots[c])][4])]).T.copy(), t1

    @staticmethod
    def remplir(lot, t0, t1, prix_avant, pas=60):
        """Bougie manquante : prix inchangé, volume nul."""
        lignes = []
        for t in range(t0, t1 + 1, pas):
            x = lot.get(t) or (t, prix_avant, prix_avant, prix_avant, prix_avant, 0.0, 0.0)
            prix_avant = x[4]
            lignes.append(x)
        return lignes

    def suivre(self):
        """Renvoie {coin: secondes nouvelles} et ajoute les minutes terminées à l'historique."""
        maintenant = int(self.horloge())
        livre = self.fils.submit(self.essai, f"{API}/ticker/bookTicker?symbols=" + urllib.parse.quote(json.dumps([c + "USDT" for c in self.univers], separators=(",", ":"))))
        minutes = {c: self.fils.submit(self.bougies, c, self.t[c] + 60, 1000 if maintenant > self.t[c] + 5400 else 100) for c in self.univers if maintenant >= self.t[c] + 121}
        secondes = [c for c in self.univers if c in self.suivies]      # la seconde près, seulement là où de l'argent est engagé
        rep = list(self.fils.map(lambda c: self.bougies(c, self.ts.get(c, maintenant - 10) + 1, 1000, "1s"), secondes))
        neuves = {}
        for c, r in zip(secondes, rep):
            if r == [] and maintenant - self.ts.get(c, maintenant) > 1100:      # aucun prix sur cette tranche : on passe à la suivante
                self.ts[c] += 1000
            r = {x[0]: x for x in r or [] if self.ts.get(c, 0) < x[0] < maintenant}
            if r:
                neuves[c] = [r[t] for t in sorted(r)]
                self.ts[c] = max(r)
        self.minutes = {}
        for c, f in minutes.items():
            r = {x[0]: x for x in f.result() or [] if self.t[c] < x[0] <= maintenant - 60}
            if r:
                lignes = self.remplir(r, self.t[c] + 60, max(r), self.X[c][3, -1])
                self.X[c] = np.concatenate([self.X[c], np.array([x[1:] for x in lignes]).T], axis=1)[:, -(HISTOIRE if c in COINS else HISTOIRE_LARGE):]
                self.t[c] = lignes[-1][0]
                self.minutes[c] = [(x[0] + 59, *x[1:]) for x in lignes]
        for x in livre.result() or []:
            a, v = float(x["askPrice"]), float(x["bidPrice"])
            if a >= v > 0:
                c = x["symbol"][:-4]
                self.cote[c] = (a + v) / 2
                e = (a - v) / a
                self.ecart[c] = self.ecart[c] + 0.05 * (e - self.ecart[c]) if c in self.vus else e
                self.vus.add(c)
        self.releves += bool(livre.result())
        return neuves

    def aligner(self, queue=0, coins=None):
        """Mêmes minutes pour toutes les cryptos demandées. Une crypto en retard est laissée de côté."""
        fin = min(self.t[c] for c in COINS)
        L_ = [c for c in (coins or COINS) if c in self.X and self.t[c] >= fin]
        n = min(self.X[c].shape[1] - (self.t[c] - fin) // 60 for c in L_)
        n = min(n, queue) if queue else n
        coupe = lambda x, retard: np.ascontiguousarray(x[:, x.shape[1] - retard - n:x.shape[1] - retard])
        return {c: coupe(self.X[c], (self.t[c] - fin) // 60) for c in L_}, fin

    def jouables(self):
        return [c for c in self.univers if c in self.cote and (c in COINS or self.cout(c) + self.ecart[c] / 2 <= COUT_MAX)]

    def depuis(self, vues):
        """Les minutes passées depuis la dernière session, pour les trades suivis sans argent."""
        self.minutes = {}
        for c, t0 in vues.items():
            if c in self.X:
                n = min(self.X[c].shape[1], max(0, int(self.t[c] - t0) // 60))
                if n:
                    self.minutes[c] = [(self.t[c] - (n - 1 - i) * 60 + 59, *map(float, self.X[c][:, -n + i])) for i in range(n)]

    def cout(self, c):
        return self.ecart[c] / 2 + FRAIS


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
            e["repere"] = e.get("repere") or {"t": marche.horloge(), "cumul": e["cumul"], "nb": e["nb"], "gagnes": e["nb_gagnes"]}
            for v in e.get("conscience", {}).get("vecu", {}).values():      # ses souvenirs sont recalculés au nouveau tarif
                v[1], v[2] = v[1] - d * v[0], v[2] - 2 * d * v[1] + d * d * v[0]
            e["journal"] = e.get("journal", []) + [f"{heure(marche.horloge())} : Il place maintenant ses ordres à l'avance : 0,04 à 0,08 % de frais par trade au lieu de 0,10 %, mais certains ordres ne sont jamais servis."]
        if e and e.get("rythme") != "duo":
            for x in ("equipe", "banc", "recettes", "bannies", "recales", "examens", "reussis", "apprenties", "chance"):
                e.pop(x, None)
            e["barre"] = e["testees"] = 0
            e.get("conscience", {}).update(vecu={}, regles={})
            e["journal"] = e.get("journal", []) + [f"{heure(marche.horloge())} : Barjot a maintenant une collègue, Nora. Ils discutent en privé, et leurs idées passent le même examen que les autres."]
        self.repere = e.get("repere")
        self.m, self.capital = marche, capital
        self.conscience, self.fantomes = Conscience(e.get("conscience")), e.get("fantomes", {})
        for c in {x.split("|")[0] for x in [*e.get("positions", {}), *e.get("fantomes", {}), *(e.get("refus") or {}).get("ouverts", {})]}:      # reprise : chaque seconde de la coupure sera relue
            marche.ts[c] = e["ts"].get(c, int(marche.horloge()))
        self.libre, self.positions = e.get("libre", float(capital)), e.get("positions", {})
        self.trades, self.equipe, self.journal = e.get("trades", []), e.get("equipe", []), e.get("journal", [])
        self.cimetiere, self.vies, self.num = e.get("cimetiere", []), e.get("vies", []), e.get("num", 0)
        self.bannies = e.get("bannies", {})
        self.banc = e.get("banc", [])
        self.refus = R.Refus(e.get("refus"))
        self.annules, self.duo = e.get("annules", 0), Duo(e.get("duo"))
        self.recales, self.examens, self.reussis = e.get("recales", {}), e.get("examens", 0), e.get("reussis", 0)
        self.apprenties, self.essais, self.num_a = e.get("apprenties", []), e.get("essais", []), e.get("num_a", 0)
        self.nb_essais = e.get("nb_essais", [0, 0, 0.0])        # gagnés, perdus, résultat fictif
        self.chance = e.get("chance", [0, 0])                  # le même examen sur le faux marché : ce que donne la chance seule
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
        return {"capital": self.capital, "frais": FRAIS, "repere": self.repere, "conscience": self.conscience.etat(), "libre": self.libre, "positions": self.positions, "fantomes": self.fantomes, "ts": self.m.ts, "tm": self.m.t, "rythme": "duo", "duo": self.duo.etat(), "refus": self.refus.etat(), "trades": self.trades[-400:], "equipe": self.equipe, "journal": self.journal[-200:], "cimetiere": self.cimetiere[-60:],
                "vies": self.vies, "num": self.num, "banc": self.banc, "recales": self.recales, "examens": self.examens, "reussis": self.reussis, "chance": self.chance, "annules": self.annules, "apprenties": self.apprenties, "essais": self.essais[-60:], "num_a": self.num_a, "nb_essais": self.nb_essais, "bannies": self.bannies, "debut_vie": self.debut_vie, "secondes": self.secondes, "nb": self.nb,
                "nb_gagnes": self.nb_gagnes, "cumul": self.cumul, "par_raison": self.par_raison, "testees": self.labo.total,
                "recettes": [r for r, _ in self.labo.classement(60)] or self.labo.garder, "barre": self.labo.barre()}

    def noter(self, x):
        self.journal.append(f"{heure(self.m.horloge())} : {x}")

    # --- Compte
    def pnl(self, c, p=None):
        p = p or self.positions[c]
        if p.get("attente"):
            return 0.0
        v = (self.m.cote.get(c, p["entree"]) / p["entree"] - 1) * p["sens"] - p["cout"] - self.financement(p)
        return max(-p["mise"], p["mise"] * p["levier"] * v)

    def total(self):
        return self.libre + sum(p["mise"] + self.pnl(c) for c, p in self.positions.items())

    def preparer(self, c, z, sens, ctx, mise, lucide, immediat=False):
        """Fiche complète d'un trade, qu'il soit pris, essayé ou refusé."""
        r, cout, t = z["recette"], self.m.cout(c), self.m.horloge()
        immediat = immediat or r["recul"] < 0
        # Ordre placé, jamais au-delà du prix du moment : sinon il serait exécuté tout de suite, au tarif fort.
        limite = min(self.m.X[c][3, -1] * (1 - r["recul"] / 100), self.m.cote[c]) if sens > 0 else max(self.m.X[c][3, -1] * (1 + r["recul"] / 100), self.m.cote[c])
        surcout = cout - 0.0004 if immediat else 0.0
        return {"sens": sens, "mise": mise, "levier": LEVIER, "entree": self.m.cote[c] if immediat else limite, "attente": None if immediat else t + L.ATTENTE * 60, "surcout": surcout,
                "t": t, "cout": cout + surcout, "id": z.get("id", "banc"), "stop": r["stop"] / 100, "objectif": r["objectif"] / 100, "suiveur": r["suiveur"] / 100, "duree": r["duree"] * 60,
                "pic": 0.0, "mieux": 0.0, "sortie": r.get("sortie"), "tendance": ctx["tendance"], "ctx": ctx, "prevu": mise * LEVIER * ctx["prevision"] * lucide / 100,
                "promesse": ctx["prevision"], "avis": self.duo.avis.get(z.get("id"))}

    def refuser(self, c, z, sens, ctx, motif):
        """Il dit non, mais il suit le trade jusqu'au bout pour savoir s'il a eu raison."""
        if c in self.m.cote:
            self.refus.suivre(c, z, motif, self.preparer(c, z, sens, ctx, MISE, self.conscience.lucidite(), motif == "servi"))

    def ouvrir(self, c, z, sens, ctx):
        r, apprentie = z["recette"], z.get("apprentie")
        # 50 $ au minimum. Jusqu'à un dixième du solde pour une stratégie qui a aussi gagné en direct, si lui-même est fiable.
        solidite, moyenne, nb = z["direct"]
        lucide = self.conscience.lucidite()
        sure = z["n"] >= 10 and z["total"] > 0 and moyenne > 0 and solidite >= 1 and lucide >= 0.5 and self.pertes_de_suite() < 2
        mise = max(MISE, round(self.total() * 0.1)) if sure else MISE
        mise = mise if mise <= self.libre else MISE
        if c not in self.m.cote:
            return
        cle = f"{c}|{z['id']}"
        if apprentie:                                      # une apprentie joue toujours sans argent : aucune limite ne la concerne
            if cle not in self.fantomes:
                self.fantomes[cle] = {**self.preparer(c, z, sens, ctx, MISE, lucide), "regle": "!apprentie"}
            return
        if mise > self.libre:
            return self.refuser(c, z, sens, ctx, "solde")
        if sum(p["sens"] == sens for p in self.positions.values()) >= MEME_SENS:      # plusieurs fois le même pari = un seul gros pari
            return self.refuser(c, z, sens, ctx, "sens")
        perte = lambda m, stop: m * LEVIER * (stop + 0.0012)
        if perte(mise, r["stop"] / 100) + sum(perte(p["mise"], p["stop"]) for p in self.positions.values()) > RISQUE * self.total():
            mise = MISE
            if perte(mise, r["stop"] / 100) + sum(perte(p["mise"], p["stop"]) for p in self.positions.values()) > RISQUE * self.total():
                return self.refuser(c, z, sens, ctx, "risque")
        regle = self.conscience.interdit(ctx)
        if not regle:                                      # il s'écoute : pas d'argent s'il n'y croit pas, s'il se trompe trop, ou après une mauvaise journée
            jour = sum(x["gain"] for x in self.trades if x["t"] > self.m.horloge() - 86400)
            regle = ("!prévision" if ctx["prevision"] * lucide <= 0.01 else "!entraînement" if self.conscience.entrainement else "!journée" if jour < -PERTE_JOUR * self.total() else None)
        if not regle and self.duo.veto(z["id"]):
            regle = "!nora"
        p = self.preparer(c, z, sens, ctx, mise, lucide)
        if regle:                                          # sa mémoire dit non : il regarde ce que ça aurait donné, sans argent
            self.refuser(c, z, sens, ctx, regle if regle in R.NOMS else "règle")
            if cle not in self.fantomes:
                self.fantomes[cle] = {**p, "regle": regle}
            return
        self.libre -= mise
        self.positions[c] = p
        self.m.suivies = set(self.positions)
        self.m.ts[c] = int(p["t"])
        if p["attente"]:                                   # et si l'ordre n'est jamais servi, qu'aurait donné une entrée immédiate ?
            self.refuser(c, z, sens, ctx, "servi")
            p["recette"] = r

    def financement(self, p):
        return max(0, p.get("fin", self.m.horloge()) - p["t"]) / 28800 * 0.0001       # 0,01 % de la position toutes les 8 heures

    def fermer(self, c, var, raison):
        p = self.positions.pop(c)
        p["cout"] = (L.COUT_PLACE + p["surcout"] if raison == "objectif" and "surcout" in p else p["cout"]) + self.financement(p)
        quand = p.get("fin", self.m.horloge())
        g = p["mise"] * p["levier"] * (var - p["cout"])
        if g <= -p["mise"]:
            g, raison = -p["mise"], "liquidation"
        self.libre += p["mise"] + g
        x = {"coin": c, "gain": g, "raison": raison, "sens": p["sens"], "levier": p["levier"], "mise": p["mise"], "id": p["id"], "t": quand,
             "tenu": quand - p["t"], "mieux": max(p["mieux"], p["pic"]), "cout": p["cout"], "var": var, "prevu": p["prevu"], "tendance": p["tendance"], "prix": p["entree"] * (1 + var * p["sens"]), "apres": None, "lecon": "", **{k: p["ctx"][k] for k in ("technique", "tendance_nom", "agitation", "volume", "tranche")}}
        self.trades.append(x)
        self.constater(p, (var - p["cout"]) * 100, True)
        self.duo.constater(p.get("avis"), (var - p["cout"]) * 100)
        if raison != "fin de session":                     # une fermeture forcée n'apprend rien
            for y in self.conscience.vivre(x, heure(x["t"])):
                self.noter(y)
        self.nb, self.nb_gagnes, self.cumul = self.nb + 1, self.nb_gagnes + (g > 0), self.cumul + g
        n, s = self.par_raison.get(raison, (0, 0.0))
        self.par_raison[raison] = [n + 1, s + g]
        self.apres[c] = self.m.horloge() + 30
        for z in self.equipe:
            if z["id"] == p["id"]:
                z["n"], z["total"] = z["n"] + 1, z["total"] + g
                z["trades"] = (z["trades"] + [{k: x[k] for k in ("gain", "raison", "mieux", "cout", "prevu", "tendance", "t")}])[-FENETRE:]
        if self.pertes_de_suite() and self.pertes_de_suite() % 3 == 0:
            self.pause = self.m.horloge() + PAUSE_PERTES

    def lecons(self):
        """Une demi-heure après chaque sortie, il regarde ce que le prix a fait et se demande s'il a eu raison."""
        t = self.m.horloge()
        for x in self.trades[-30:]:
            if x.get("apres", 0) is not None or t - x["t"] < 1800 or x["coin"] not in self.m.cote:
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
        """Relit chaque seconde écoulée. Renvoie (variation, raison) si ça se ferme, (None, "annulé") si l'ordre n'a jamais été servi."""
        e, s, T = p["entree"], p["sens"], 0.0001
        for t, o, h, l, f in [(x[0], *map(float, x[1:5])) for x in bougies]:
            if t <= p["t"]:
                continue
            haut, bas = (h / e - 1 if s > 0 else 1 - l / e), (l / e - 1 if s > 0 else 1 - h / e)
            entre = False
            if p.get("attente"):
                if t > p["attente"]:
                    return None, "annulé"
                if not (l < e * (1 - T) if s > 0 else h > e * (1 + T)):
                    continue
                p["attente"], p["t"], entre = None, t, True
            ouv = 0.0 if entre else (o / e - 1) * s
            niv, nom = -p["stop"], "stop"
            if p["mieux"] >= p["suiveur"] + p["cout"] - p.get("surcout", 0) + L.ACTIVATION and p["mieux"] - p["suiveur"] > niv:
                niv, nom = p["mieux"] - p["suiveur"], "stop suiveur"
            p["fin"] = t
            if bas <= niv:
                return min(ouv, niv) - L.GLISSEMENT, nom
            if entre:
                continue
            if haut >= p["objectif"] + T:
                return p["objectif"], "objectif"
            if t - p["t"] >= p["duree"]:
                return (f / e - 1) * s, "durée"
            p.pop("fin")
            p["pic"] = max(p["pic"], haut)
            if t % 60 == 59:                                # comme au labo : le stop suiveur avance une fois par minute
                p["mieux"] = p["pic"]
        p.pop("fin", None)

    def surveiller(self, neuves):
        self.m.suivies = set(self.positions)
        for c in list(self.positions):
            p = self.positions[c]
            x = self.avancer(p, neuves.get(c, []))
            if "recette" in p and not p["attente"]:
                self.refus.oublier(c, p.pop("recette"))
            if x and x[0] is None:
                self.libre += self.positions.pop(c)["mise"]
                self.annules += 1
            elif x:
                self.fermer(c, *x)
        lentes = self.m.minutes or {}
        for q in list(self.fantomes):
            x = self.avancer(self.fantomes[q], lentes.get(q.split("|")[0], []))
            if x and x[0] is None:
                self.fantomes.pop(q)
            elif x:
                self.dissiper(q, *x)

        for q in list(self.refus.ouverts):
            x = self.avancer(self.refus.ouverts[q], lentes.get(q.split("|")[0], []))
            if x and x[0] is None:
                self.refus.ouverts.pop(q)                  # même refusé, cet ordre n'aurait pas été servi
            elif x:
                self.conclure(q, *x)

    def conclure(self, q, var, raison):
        p, c = self.refus.ouverts[q], q.split("|")[0]
        cout = (L.COUT_PLACE + p["surcout"] if raison == "objectif" else p["cout"]) + self.financement(p)
        fin = p.get("fin", self.m.horloge())
        i, j = int((p["t"] - self.m.t[c]) // 60) - 1, int((fin - self.m.t[c]) // 60)
        prix_ = self.m.X[c][3][max(0, len(self.m.X[c][3]) + i):len(self.m.X[c][3]) + min(j, 0)]
        chemin = [0.0] + [float((x / p["entree"] - 1) * p["sens"] * 100) for x in prix_] + [var * 100]
        m = self.refus.terminer(q, (var - cout) * 100, raison, chemin, dt.datetime.fromtimestamp(fin, ZoneInfo("Europe/Brussels")).strftime("%d/%m %H:%M"), fin)
        if m:
            self.noter(m)

    def constater(self, p, obtenu, reel):
        m = self.conscience.constater(p.get("promesse", 0), obtenu, reel, heure(self.m.horloge()))
        if m:
            self.noter(m)

    def dissiper(self, q, var, raison):
        """Fin d'un trade joué sans argent : il en tire les mêmes leçons."""
        p, c, t = self.fantomes.pop(q), q.split("|")[0], self.m.horloge()
        cout = (L.COUT_PLACE + p.get("surcout", 0) if raison == "objectif" else p["cout"]) + self.financement(p)
        g = max(-p["mise"], p["mise"] * p["levier"] * (var - cout))
        x = {"coin": c, "gain": g, "raison": raison, "sens": p["sens"], "id": p["id"], "t": t, "mieux": max(p["mieux"], p["pic"]), "cout": cout, "var": var,
             **{y: p["ctx"][y] for y in ("technique", "tendance_nom", "agitation", "volume", "tranche")}}
        self.essais.append({y: x[y] for y in ("coin", "gain", "raison", "sens", "id", "t")})
        self.duo.constater(p.get("avis"), (var - cout) * 100)
        self.nb_essais = [self.nb_essais[0] + (g > 0), self.nb_essais[1] + (g <= 0), self.nb_essais[2] + g]
        if p["regle"] == "!apprentie":
            for y in self.conscience.vivre(x, heure(t), False):
                self.noter(y)
        else:                                              # une stratégie de l'équipe : ça compte dans sa connaissance de lui-même
            self.constater(p, (var - cout) * 100, False)
            m = self.conscience.verifier(p["regle"], var - cout, heure(t))
            if m:
                self.noter(m)

    def contexte(self, D, c, z, sens):
        """Ce qu'il voit au moment d'entrer : c'est ce dont il se souviendra."""
        tend, a, vol = float(D.mesure(c, "elan", 60)[-1]) * sens, float(D.mesure(c, "agit24", 60)[-1]), float(D.mesure(c, "volume", 60)[-1])
        T, G, V = L.situations(np.array([tend]), np.array([a]), np.array([vol]))[0]
        h = int(heure(self.m.horloge())[:2]) // 4 * 4
        s = z.get("souvenirs") or {"base": 0.0}
        prevision = s["base"] + sum(s.get(x, 0.0) for x in (T, G, V))      # en % du prix, frais déduits
        return {"coin": c, "sens": sens, "technique": L.technique(z["recette"]), "tendance": tend, "tendance_nom": T, "agitation": G[7:], "volume": V[7:],
                "tranche": f"{h} h et {h + 4} h", "prevision": prevision}

    # --- Décisions
    def merite(self, z):
        """L'examen d'abord, la note du labo ensuite."""
        s, _, n = z["direct"]
        return s * min(1, n / 30) + 0.25 * min(z["note"], 4)

    @staticmethod
    def admise(z):
        """Aucune exception : il faut réussir l'examen, sur des prix que la recherche n'a jamais vus."""
        return z["direct"][2] >= EPREUVE and z["direct"][1] > 0 and z["direct"][0] >= 1 and z["attendu"] > 0 and z["appris"] > 0

    def differente(self, x, sauf=None):
        return not any(self.labo.clones(set(map(tuple, x["empreinte"])), set(map(tuple, y["empreinte"]))) for y in self.equipe if y is not sauf)

    def recruter(self):
        """La meilleure du banc d'essai prend la place libre, si elle ne joue pas aux mêmes moments qu'une autre."""
        t = self.m.horloge()
        self.bannies = {k: v for k, v in self.bannies.items() if v > t}
        for x in sorted((z for z in self.banc if L.idee(z["recette"]) not in self.bannies and self.admise(z)), key=lambda z: -self.merite(z)):
            if self.differente(x):
                break
        else:
            return False
        self.banc = [z for z in self.banc if z is not x]
        self.num += 1
        z = {**x, "id": f"B{self.num}", "n": 0, "total": 0.0, "ajuste": 0, "trades": [], "bilan": 0.0, "entree": t}
        self.equipe.append(z)
        self.duo.admises += L.idee(z["recette"]) in self.duo.signatures
        self.noter(f"{z['id']} entre en jeu : {L.decrire(z['recette'])}. Labo : {z['appris']:+.3f} % puis {z['attendu']:+.3f} % par trade, frais déduits. Examen : {z['direct'][2]} trades, {z['direct'][1]:+.3f} %.")
        return True

    def sortir(self, z, pourquoi, banc=False):
        self.equipe.remove(z)
        self.bannies[L.idee(z["recette"])] = self.m.horloge() + (6 * 3600 if banc else 24 * 3600)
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
            age = t - z.get("entree", 0)
            autres = [x for x in self.banc if self.admise(x) and self.differente(x, z)] if age > 86400 and z["total"] <= 0 else []
            if z["attendu"] <= 0 or z["appris"] <= 0:
                self.sortir(z, "le labo ne la trouve plus rentable avec les prix récents", True)
            elif z["direct"][2] >= EPREUVE and z["direct"][0] < 0.5:
                self.sortir(z, f"elle ne passe plus l'examen ({z['direct'][2]} trades, {z['direct'][1]:+.3f} %)")
            elif age > 2 * 86400 and not any(x["id"] == z["id"] and x["t"] > t - 2 * 86400 for x in self.trades):
                self.sortir(z, "aucun trade en 48 heures, elle bloquait une place", True)
            elif autres and max(map(self.merite, autres)) > self.merite(z) + 1:      # au moins 24 h pour montrer ce qu'elle vaut
                self.sortir(z, "le banc d'essai a nettement mieux", True)

    def juger(self, z, force=False):
        recent = sum(x["gain"] for x in z["trades"][-FENETRE:])
        if not force and z["n"] < ESSAI or recent >= 0 or self.occupe(z) or not self.labo.D:
            return
        if z["ajuste"] < AJUSTEMENTS and z["trades"]:
            c = self.labo.corriger(z["recette"], z["trades"])
            if c and c[1]["appris"][1] > 0 and c[1]["controle"][1] > 0 and self.labo.inedit(c[0], self.labo.debut_examen())[0] >= 0.5:
                r, j, cause = c
                self.noter(f"{z['id']} perd {-recent:.2f} $ sur ses {min(len(z['trades']), FENETRE)} derniers trades (il prévoyait {sum(x['prevu'] for x in z['trades']):+.2f} $). Diagnostic : {cause}. Correction {z['ajuste'] + 1} sur {AJUSTEMENTS} : {L.decrire(r)}.")
                z["bilan"] += z["total"]
                z.update(recette=r, n=0, total=0.0, ajuste=z["ajuste"] + 1, trades=[], ne=self.labo.debut_examen(), direct=[0, 0, 0], entree=self.m.horloge())
                z["direct"] = list(self.labo.inedit(r, z["ne"]))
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
        fin = min(self.m.t[c] for c in COINS)
        self.lecons()
        if fin == self.vu or t - fin > 90:       # prix trop vieux : on ne décide rien
            return
        self.vu = fin
        libres = [c for c in self.m.jouables() if c not in self.positions and self.apres.get(c, 0) <= t] if t >= self.pause and self.libre >= MISE and self.equipe else []
        if (fin // 60 + 1) % L.ANALYSE:                       # hors des heures d'analyse, il surveille sans chercher d'ouverture
            libres = []
        analyse = (fin // 60 + 1) % L.ANALYSE == 0
        eleves = self.apprenties if analyse else []
        if not analyse and not any(p.get("sortie") for p in [*self.positions.values(), *self.fantomes.values(), *self.refus.ouverts.values()]):
            return
        if analyse:
            coins = list(dict.fromkeys([*COINS, *self.m.jouables(), *self.positions]))
        else:                                              # entre deux analyses, seulement les cryptos des trades suivis
            coins = list(dict.fromkeys([*COINS, *self.positions, *(q.split("|")[0] for q in [*self.fantomes, *self.refus.ouverts])]))
        D = L.Donnees(*self.m.aligner(QUEUE, coins), reference=COINS)
        for c, p in list(self.positions.items()):             # à chaque minute : ce trade a-t-il encore une raison d'être ?
            if not p.get("attente") and c in D.X and self.m.t[c] > p["t"] and L.retourne(p.get("sortie"), D, c, p["sens"]):
                self.fermer(c, (self.m.cote[c] / p["entree"] - 1) * p["sens"], "retournement")
        for q, p in list(self.fantomes.items()):
            c = q.split("|")[0]
            if not p.get("attente") and c in D.X and self.m.t[c] > p["t"] and L.retourne(p.get("sortie"), D, c, p["sens"]):
                self.dissiper(q, (self.m.cote[c] / p["entree"] - 1) * p["sens"], "retournement")
        for q, p in list(self.refus.ouverts.items()):
            c = q.split("|")[0]
            if not p.get("attente") and c in D.X and self.m.t[c] > p["t"] and L.retourne(p.get("sortie"), D, c, p["sens"]):
                self.conclure(q, (self.m.cote[c] / p["entree"] - 1) * p["sens"], "retournement")
        for z in eleves:
            for c in self.terrain(z, D):
                s = 0 if z["recette"]["famille"] == "meneur" and c == "BTC" else L.signal(z["recette"], D, c)
                if s:
                    self.ouvrir(c, z, s, self.contexte(D, c, z, s))
        if libres:
            for z in sorted(self.equipe, key=lambda z: -self.merite(z)):
                for c in [c for c in self.terrain(z, D) if c in libres]:
                    if z["recette"]["famille"] == "meneur" and c == "BTC":
                        continue
                    s = L.signal(z["recette"], D, c)
                    if s:
                        self.ouvrir(c, z, s, self.contexte(D, c, z, s))
                    if c in self.positions:
                        libres.remove(c)
        if analyse:
            self.relever_refus(D, t)

    def terrain(self, z, D):
        """Où la stratégie a le droit de jouer : partout si elle a aussi gagné sur les cryptos inconnues, sinon sur les dix de référence."""
        partout = z.get("ailleurs") and z["ailleurs"][2] >= 30 and z["ailleurs"][1] > 0 and z["ailleurs"][0] >= 1
        return [c for c in D.coins if c in COINS or partout]

    def relever_refus(self, D, t):
        """Tout ce qu'il aurait pu prendre à cette heure d'analyse et qu'il n'a pas pris."""
        for genre, Z in (("equipe", self.equipe), ("apprentie", self.apprenties), ("banc", self.banc[:8])):
            for z in list(Z):
                pris = {}
                for c in [c for c in D.coins if c in self.m.cote]:
                    if z["recette"]["famille"] == "meneur" and c == "BTC":
                        continue
                    s = L.signal(z["recette"], D, c)
                    if s and c not in self.terrain(z, D):
                        if pris.get("ailleurs", 0) < 3:
                            pris["ailleurs"] = pris.get("ailleurs", 0) + 1
                            self.refuser(c, z, s, self.contexte(D, c, z, s), "ailleurs")
                        continue
                    if s and genre == "equipe" and self.positions.get(c, {}).get("t") != t:
                        motif = "pause" if t < self.pause else "occupé" if c in self.positions else None
                    elif s:
                        motif = "examen" if genre == "banc" else None
                    else:
                        s, motif = R.presque(z["recette"], D, c)
                    if s and motif and pris.get(motif, 0) < 3:      # trois exemples par raison suffisent à chaque analyse
                        pris[motif] = pris.get(motif, 0) + 1
                        self.refuser(c, z, s, self.contexte(D, c, z, s), motif)

    def fiche(self, z, j):
        z["ailleurs"] = self.labo.ailleurs(z["recette"])
        z["souvenirs"], z["empreinte"] = self.labo.souvenirs(z["recette"]), [list(x) for x in sorted(self.labo.empreinte(z["recette"]))]
        z.update(note=j["note"], appris=j["appris"][1], attendu=j["controle"][1], forte=self.labo.solide(j), champion=self.labo.solide(j) and z["direct"][2] >= 20 and z["direct"][0] >= 2)

    def renoter(self):
        """Données rafraîchies : équipe et banc d'essai sont renotés, y compris sur les prix arrivés depuis leur découverte."""
        self.labo.couts = {c: self.m.cout(c) for c in COINS}
        X, fin = self.m.aligner()
        if len(self.m.univers) > len(COINS):
            autres = [c for c in self.m.jouables() if c not in COINS]
            self.labo.couts_larges = {c: self.m.cout(c) for c in autres}
            G, fg = self.m.aligner(HISTOIRE_LARGE, [*COINS, *autres])
            self.labo.G = L.Donnees(G, fg, reference=COINS)
        self.labo.charger(X, fin)
        self.remplir()

    def faits(self):
        """Ce que Barjot et Nora ont sous les yeux. Jamais les résultats de l'examen : ils finiraient par l'apprendre par cœur."""
        k, T = self.conscience, self.trades[-12:]
        O = [f"Solde {self.total():.0f} $ pour {self.capital} $ au départ. {self.nb} trades, {self.nb_gagnes} gagnants.",
             f"Part de ses promesses que Barjot tient en direct : {k.lucidite() * 100:.0f} %. Essais sans argent : {self.nb_essais[0]} gagnants, {self.nb_essais[1]} perdants."]
        for nom, Z in (("En jeu", self.equipe), ("Apprentie", self.apprenties)):
            O += [f"{nom} {z['id']} : {L.decrire(z['recette'])[:260]}. Labo : {z['appris']:+.3f} % puis {z['attendu']:+.3f} % par trade. En direct : {z['n']} trades, {z['total']:+.2f} $." for z in list(Z)]
        O += self.refus.resume()
        O += [f"Trade récent {x['id']} {x['coin']} : {x['raison']}, {x['gain']:+.2f} $." for x in T[-5:]]
        O += [f"Échec : {y['trade']}, {y['pourquoi']}." for y in k.lecons[-4:]]
        O += [f"Idée du labo : {L.decrire(r)[:200]} ({j['appris'][1]:+.3f} % puis {j['controle'][1]:+.3f} %)." for r, j in L.divers(self.labo.classement(400), 4, 1)]
        return "\n".join(O)

    def tester_duo(self):
        """Leurs idées sont essayées avec beaucoup de réglages, et le faux marché reçoit autant d'essais."""
        while self.duo.idees:
            idee, n = self.duo.idees.pop(0), 40
            bons, gains = [0, 0], []
            for i in range(n):
                x = L.inventer(max(self.labo.couts.values()))
                L.ecrire(x, idee["arbre"])
                x.update(sens=idee["sens"], confirme=None)      # l'hypothèse telle quelle, avec 40 réglages différents
                x["seuil"] = 0.8 + i % 8 * 0.3
                x = L.borner(x, max(self.labo.couts.values()))
                for v, vrai in enumerate((True, False)):
                    j = self.labo.essayer(x, vrai)
                    if j:
                        bons[v] += j["appris"][1] > 0 and j["controle"][1] > 0
                        if vrai:
                            gains.append((j["appris"][1] + j["controle"][1]) / 2)
            self.duo.verdict(idee, bons[0] / n, bons[1] / n, float(np.median(gains)) if len(gains) >= 5 else None)
            self.duo.testees += 1
            self.duo.signatures += [s for s in [L.idee(x)] if s not in self.duo.signatures]

    def former(self, banc):
        """Choisit les apprenties : les plus prometteuses du moment, toutes différentes. Elles jouent sans argent."""
        gardees = []
        for z in self.apprenties:
            j = self.labo.essayer(z["recette"])
            if j and j["note"] > -0.5 and self.m.horloge() - z["entree"] < 2 * 86400 and not any(L.idee(z["recette"]) == L.idee(y["recette"]) for y in self.equipe):
                z["direct"] = list(self.labo.inedit(z["recette"], z["ne"]))
                self.fiche(z, j)
                gardees.append(z)
        vues = [set(map(tuple, z["empreinte"])) for z in gardees + self.equipe]
        for r, _ in L.divers(self.labo.classement(1200), 40, 1):
            if len(gardees) >= APPRENTIES:
                break
            e = self.labo.empreinte(r)
            if any(self.labo.clones(e, v) for v in vues):
                continue
            j = self.labo.essayer(r)
            if j:
                self.num_a += 1
                z = {"id": f"A{self.num_a}", "recette": dict(r), "apprentie": True, "ne": self.labo.debut_examen(), "entree": self.m.horloge(), "n": 0, "total": 0.0}
                z["direct"] = list(self.labo.inedit(r, z["ne"]))
                self.fiche(z, j)
                gardees.append(z)
                vues.append(e)
        self.apprenties = gardees

    def tester_pistes(self):
        """Quand ses refus lui donnent tort, la version sans obstacle repasse par le labo, puis par l'examen."""
        while self.refus.pistes:
            x = L.borner(self.refus.pistes.pop(0)["recette"], max(self.labo.couts.values()))
            for y in [x] + [L.muter(x, max(self.labo.couts.values())) for _ in range(15)]:
                for vrai in (True, False):
                    self.labo.essayer(y, vrai)
            self.refus.testees += 1

    def remplir(self):
        self.tester_duo()
        self.tester_pistes()
        banc = []
        for z in list(self.equipe) + self.banc:
            j = self.labo.essayer(z["recette"])
            z["direct"] = list(self.labo.inedit(z["recette"], z["ne"]))
            if j:
                self.fiche(z, j)
            elif z not in self.equipe:
                continue
            if z not in self.equipe and z["attendu"] > 0 and z["appris"] > 0 and not (z["direct"][2] >= EPREUVE and z["direct"][0] < 0.5):
                banc.append(z)
        t = self.m.horloge()
        self.recales = {k: v for k, v in self.recales.items() if v > t}
        connues = {L.idee(z["recette"]) for z in banc + self.equipe} | set(self.recales)
        for r in self.labo.candidates(12, (), False):          # la chance passe le même examen
            x = self.labo.inedit(r, self.labo.debut_examen(), False)
            if x[2] >= EPREUVE:
                self.chance = [self.chance[0] + 1, self.chance[1] + (x[0] >= 1 and x[1] > 0)]
        for r in self.labo.candidates(min(12, BANC - len(banc)), connues):
            j = self.labo.essayer(r)
            if j:
                ne = self.labo.debut_examen()
                z = {"recette": r, "ne": ne, "direct": list(self.labo.inedit(r, ne))}
                self.fiche(z, j)
                self.examens += z["direct"][2] >= EPREUVE
                if z["direct"][0] < 0.5:      # recalée : pas de nouvel essai avant 24 h, sinon la chance finit par passer
                    self.recales[L.idee(r)] = t + 3 * 86400
                else:
                    self.reussis += z["direct"][0] >= 1 and z["direct"][2] >= EPREUVE
                    banc.append(z)
        self.former(banc)
        self.banc, self.a_revoir = banc, True

    # --- Affichage
    def lignes(self):
        return [(c, p, self.pnl(c, p)) for c, p in sorted(list(self.positions.items()), key=lambda x: -self.pnl(*x))]

    def ecran(self):
        O = ["", "━" * 30, f"{heure(self.m.horloge(), True)}   SOLDE  {self.total():.2f} $", f"           libre  {self.libre:.2f} $", f"           ✅ {self.nb_gagnes} gagnants   ❌ {self.nb - self.nb_gagnes} perdants",
             f"           🧠 {len(self.conscience.lecons)} échecs expliqués, {len(self.conscience.regles)} règles, confiance {self.conscience.lucidite() * 100:.0f} %",
             f"           remis à {self.capital} $ : {len(self.vies)} fois", "━" * 30]
        for c, p, g in self.lignes():
            O += [f"{'🟢' if g >= 0 else '🔴'} {c}  {'LONG' if p['sens'] > 0 else 'SHORT'} x{p['levier']}   PNL {g:+.2f} $ ({g / p['mise'] * 100:+.0f} %)", f"   {prix(p['entree'])} → {prix(self.m.cote.get(c, p['entree']))}   misé {p['mise']:.0f} $"]
        if not self.positions:
            O.append("Pause de 30 min après 3 pertes de suite." if self.m.horloge() < self.pause else "Aucune stratégie n'a réussi l'épreuve : il cherche." if not self.equipe else "Aucun trade ouvert, il guette.")
        if self.trades:
            O += ["", "Derniers fermés :"] + [f"{'🟢' if x['gain'] > 0 else '🔴'} {heure(x['t'])}  {x['coin']} {'LONG' if x['sens'] > 0 else 'SHORT'} x{x['levier']}  {x['gain']:+.2f} $" for x in self.trades[-5:][::-1]]
        print("\n".join(O), flush=True)

    def page(self, en_cours):
        O = [f"# Solde : {self.total():.2f} $", "", f"Argent libre : **{self.libre:.2f} $**. Remis à {self.capital} $ : **{len(self.vies)} fois**. " + (f"Mis à jour à {heure(self.m.horloge())}." if en_cours else "Relais entre deux sessions : les trades ouverts sont gardés."), "",
             f"✅ Trades gagnants : **{self.nb_gagnes}** &nbsp; ❌ Trades perdants : **{self.nb - self.nb_gagnes}**", "",
             f"Gain ou perte depuis le début, remises comprises : **{self.cumul:+.2f} $**", "",
             *([f"Avec les vrais frais, depuis le {dt.datetime.fromtimestamp(self.repere['t'], ZoneInfo('Europe/Brussels')):%d/%m à %H:%M} : **{self.cumul - self.repere['cumul']:+.2f} $** en {self.nb - self.repere['nb']} trades", ""] if self.repere else []), "## Trades ouverts", ""]
        if self.positions:
            O += ["| Trade | Entrée → actuel | Misé | PNL |", "|---|---|---|---|"]
            attend = [(c, p) for c, p, _ in self.lignes() if p.get("attente")]
            O += [f"| **{c}** {'Long' if p['sens'] > 0 else 'Short'} x{p['levier']} | {prix(p['entree'])} → {prix(self.m.cote.get(c, p['entree']))} | {p['mise']:.0f} $ | {'🟢' if g >= 0 else '🔴'} **{g:+.2f} $** ({g / p['mise'] * 100:+.0f} %) |" for c, p, g in self.lignes() if not p.get("attente")]
            O += [f"| **{c}** {'Long' if p['sens'] > 0 else 'Short'} x{p['levier']} | ordre placé à {prix(p['entree'])} | {p['mise']:.0f} $ | ⏳ en attente |" for c, p in attend]
        else:
            O.append(f"Aucun trade ouvert. {len(self.equipe)} stratégies guettent, {len(self.m.univers)} cryptos surveillées." if self.equipe else "Aucun trade ouvert : aucune stratégie n'a encore réussi l'examen, il cherche.")
        if self.trades:
            O += ["", "## Derniers trades fermés", "", "| Heure | Trade | PNL |", "|---|---|---|"]
            O += [f"| {heure(x['t'])} | **{x['coin']}** {'Long' if x['sens'] > 0 else 'Short'} x{x['levier']} | {'🟢' if x['gain'] > 0 else '🔴'} **{x['gain']:+.2f} $** ({x['gain'] / x['mise'] * 100:+.0f} %) |" for x in self.trades[-10:][::-1]]
        if self.apprenties or self.essais:
            g, d, s = self.nb_essais
            O += ["", "## Entraînement sans argent", "", f"{len(self.apprenties)} apprenties, {len(self.fantomes)} trades d'essai ouverts. Terminés : {g} gagnants, {d} perdants, résultat s'ils avaient été joués : {s:+.2f} $.", ""]
            if self.essais:
                O += ["| Heure | Essai | Résultat fictif |", "|---|---|---|"]
                O += [f"| {heure(x['t'])} | {x['coin']} {'Long' if x['sens'] > 0 else 'Short'} ({x['id']}) | {'🟢' if x['gain'] > 0 else '🔴'} {x['gain']:+.2f} $ |" for x in self.essais[-6:][::-1]]
        k = self.conscience
        O += ["", f"🧠 [Sa conscience](conscience.md) : {len(k.lecons)} échecs expliqués, {len(k.regles)} règles apprises, confiance en lui {k.lucidite() * 100:.0f} %." + (" Il s'entraîne sans argent." if k.entrainement else "")]
        n, g = sum(x["n"] for x in self.refus.bilan.values()), sum(x["gagnants"] for x in self.refus.bilan.values())
        O += ["", f"🚫 [Les trades qu'il n'a pas pris](refus.md) : {n} suivis jusqu'au bout, {g} auraient gagné, {n - g} auraient perdu. {len(self.refus.ouverts)} en cours."]
        O += ["", f"💬 [Conversations de Barjot et Nora](conversations/README.md) : {len(self.duo.seances)} séances enregistrées."]
        return "\n".join(O + ["", "[Détails : historique, stratégies, corrections](details.md)"]) + "\n"

    @staticmethod
    def dire_terrain(z):
        a = z.get("ailleurs")
        if not a:
            return ""
        return f"Sur les cryptos jamais étudiées : {a[2]} trades, {a[1]:+.3f} %, donc elle joue " + ("partout." if a[2] >= 30 and a[1] > 0 and a[0] >= 1 else "seulement sur les dix de référence.")

    def details(self):
        b, T = self.labo.barre(), self.trades
        O = ["# Détails", "", f"Résultat cumulé, toutes remises comprises : **{self.cumul:+.2f} $** en {self.nb} trades, dont {self.nb_gagnes} gagnants. {self.secondes / 3600:.1f} h simulées.", "",
             "## Stratégies en jeu", "", f"Il cherche une ouverture toutes les {L.ANALYSE} minutes. Les trades ouverts sont surveillés chaque seconde.", "", f"✨ = stratégie qu'il a inventée, à partir de {len(L.A.DIRECTION) + len(L.A.AMBIANCE)} indicateurs et {len(L.A.CLASSIQUES)} stratégies classiques.", ""]
        for z in self.equipe:
            O.append(f"- **{z['id']}{' 🏆' if z['champion'] else ''}** : {L.decrire(z['recette'])}. Depuis son dernier réglage : {z['n']} trades, {z['total']:+.2f} $. Corrections : {z['ajuste']}. Attendu : {z['attendu']:+.3f} % du prix par trade. Note {z['note']:.2f}. {self.dire_terrain(z)} Sur prix inédits : {z['direct'][2]} trades, {z['direct'][1]:+.3f} % en moyenne.")
        O += ["", f"🏆 = meilleure que la chance. Note à atteindre : {max(4, 1.25 * b):.2f}. {self.labo.total} stratégies testées sur 90 jours de vrais prix, minute par minute. Examens passés : {self.examens}, réussis : {self.reussis} ({self.reussis / max(1, self.examens) * 100:.0f} %). Sur un faux marché, où tout est dû à la chance : {self.chance[1]} sur {self.chance[0]} ({self.chance[1] / max(1, self.chance[0]) * 100:.0f} %).", "", "## Banc d'essai", "", f"Stratégies suivies sans argent, jugées sur 18 jours de prix cachés à la recherche, puis sur les nouveaux prix. Il faut y gagner nettement, sur au moins {EPREUVE} trades, pour jouer avec de l'argent.", "", "| Règles | Note | Prix inédits |", "|---|---|---|"]
        O += [f"| {L.decrire(z['recette'])} | {z['note']:.2f} | {z['direct'][2]} trades, {z['direct'][1]:+.3f} % |" for z in sorted(self.banc, key=lambda z: -self.merite(z))[:12]]
        O += ["", "## Apprenties (sans argent)", ""] + [f"- **{z['id']}** : {L.decrire(z['recette'])}. Examen : {z['direct'][2]} trades, {z['direct'][1]:+.3f} %. {self.dire_terrain(z)}" for z in self.apprenties]
        d = self.duo
        V = [x["verdict"] for x in d.carnet]
        O += ["", "## Barjot et Nora", "", f"{d.discussions} séances de recherche, [à lire ici](conversations/README.md). Hypothèses jugées par le labo : {len(V)}, dont {V.count('soutenue')} soutenues, {V.count('incertaine')} incertaines et {V.count('réfutée')} réfutées. Stratégies issues de leur travail arrivées en jeu : {d.admises}. "
              + (f"Nora a vu juste assez souvent : elle peut bloquer un trade." if d.fiable() else f"Nora donne son avis, mais ne peut pas encore bloquer un trade : ses prévisions doivent d'abord se vérifier ({len(d.bilan)} jugées).") + (f" {d.erreurs} discussions ratées ({d.derniere})." if d.erreurs else "")]
        O += ["", "## Meilleures au labo", "", "| Règles | Note | Apprentissage | Contrôle | Trades par jour |", "|---|---|---|---|---|"]
        O += [f"| {L.decrire(r)} | {j['note']:.2f} | {j['appris'][1]:+.3f} % | {j['controle'][1]:+.3f} % | {j['par_jour']:.0f} |" for r, j in self.labo.classement(8)]
        O += ["", "## Pourquoi les trades se ferment", "", "| Sortie | Nombre | Résultat |", "|---|---|---|"] + [f"| {k} | {n} | {s:+.2f} $ |" for k, (n, s) in self.par_raison.items()]
        O += ["", "## Journal", ""] + ["- " + x for x in self.journal[-80:][::-1]]
        O += ["", "## Derniers trades", "", "| Heure | Trade | Tenu | Sortie | Prévu | Résultat | Ce qu'il en retient |", "|---|---|---|---|---|---|---|"]
        O += [f"| {heure(x['t'], True)} | {x['coin']} {'Long' if x['sens'] > 0 else 'Short'} x{x['levier']} ({x['id']}) | {x['tenu'] / 60:.0f} min | {x['raison']} | {x['prevu']:+.2f} $ | {'🟢' if x['gain'] > 0 else '🔴'} {x['gain']:+.2f} $ | {x.get('lecon', '')} |" for x in T[-100:][::-1]]
        jouables = self.m.jouables()
        O += ["", f"Cryptos surveillées : {len(self.m.univers)}, dont {len(jouables)} assez peu chères à trader : " + ", ".join(jouables) + "."]
        O += ["", "Coût compté par trade, aller-retour : " + ", ".join(f"{c} {self.m.cout(c) * 100:.4f} %" for c in COINS) + f" de la position (entrée placée 0,02 % ou immédiate 0,055 % plus un demi-spread, sortie immédiate 0,055 % et moitié du spread ; objectif atteint : 0,04 % en tout). {self.annules} ordres jamais servis. Un stop sort en plus 0,01 % moins bien que prévu.", "",
              f"Technique : {self.m.releves} relevés, {self.m.erreurs} erreurs. Labo : {self.labo.tests[0]} essais réels, {self.labo.tests[1]} sur faux marché. {self.labo.erreur}", ""] + ["- " + x for x in TECH[::-1]]
        return "\n".join(O) + "\n"

    def sauver(self, en_cours=True):
        DOSSIER.mkdir(parents=True, exist_ok=True)
        self.duo.sommaire()
        for nom, x in (("etat.json", json.dumps(self.etat(), default=float)), ("README.md", self.page(en_cours)), ("details.md", self.details()), ("conscience.md", self.conscience.page()), ("refus.md", self.refus.page())):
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
    m.choisir([c for c in (etat or {}).get("positions", {})])
    print(f"Je charge les prix de {len(m.univers)} cryptos, minute par minute...", flush=True)
    m.charger()
    vues = {c: (etat or {}).get("tm", {}).get(c, m.t[c]) for c in m.t}
    a = Barjot(m, int(capital), etat)
    m.suivies = set(a.positions)
    m.depuis(vues)
    a.surveiller({})
    while True:                                          # rattrape la coupure : les stops et objectifs touchés entre-temps sont appliqués
        neuves = m.suivre()
        a.surveiller(neuves)
        if not any(len(x) > 30 for x in neuves.values()):
            break
    a.renoter()
    a.labo.demarrer()
    a.duo.demarrer(a.faits, lambda: {z["id"] for z in a.equipe + a.apprenties})
    print("Je teste des stratégies pendant 3 minutes avant le premier trade...", flush=True)
    fils, stop, debut = ThreadPoolExecutor(2), [], time.time()
    for s in (signal.SIGINT, signal.SIGTERM):
        signal.signal(s, lambda *_: stop.append(1))
    while time.time() < debut + 180 and not stop:
        a.surveiller(m.suivre())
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
    a.labo.actif = a.duo.actif = False
    fils.shutdown(wait=True)
    a.sauver(False)
    publier()
    a.ecran()


if __name__ == "__main__":
    main()
