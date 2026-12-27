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

API = "https://data-api.binance.vision/api/v3"
COINS = ("BTC", "ETH", "SOL", "XRP", "BNB")      # les plus liquides : les seuls où ce levier existe
DOSSIER = Path(os.environ.get("DOSSIER", "arene"))
MISE, LEVIER_MIN, LEVIER_MAX = 10, 100, 300
MARGE_COURTIER = 0.00015       # 0,015 % de la position, aller-retour, en plus du vrai écart achat/vente
EQUIPE, ESSAI, AJUSTEMENTS = 3, 6, 3
HISTOIRE, QUEUE = 86400, 2400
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

    def aligner(self):
        """Mêmes secondes pour toutes les cryptos."""
        fin, n = min(self.t.values()), min(x.shape[1] for x in self.X.values())
        n -= max(self.t.values()) - fin
        return {c: np.ascontiguousarray(self.X[c][:, self.X[c].shape[1] - (self.t[c] - fin) - n:self.X[c].shape[1] - (self.t[c] - fin)]) for c in COINS}, fin

    def cout(self, c):
        return self.ecart[c] + MARGE_COURTIER


class Barjot:
    def __init__(self, marche, capital=100, etat=None):
        e = etat or {}
        self.m, self.capital = marche, capital
        self.libre, self.positions = e.get("libre", float(capital)), {}
        self.trades, self.equipe, self.journal = e.get("trades", []), e.get("equipe", []), e.get("journal", [])
        self.cimetiere, self.vies, self.num = e.get("cimetiere", []), e.get("vies", []), e.get("num", 0)
        self.bannies = e.get("bannies", {})
        self.debut_vie, self.secondes = e.get("debut_vie") or marche.horloge(), e.get("secondes", 0)
        self.nb, self.nb_gagnes, self.cumul = e.get("nb", 0), e.get("nb_gagnes", 0), e.get("cumul", 0.0)
        self.par_raison = e.get("par_raison", {})
        self.pause, self.apres, self.vu = 0, {}, 0
        self.labo = L.Labo({c: marche.cout(c) for c in COINS}, e.get("recettes", []), e.get("barre", 0))
        self.labo.total = e.get("testees", 0)

    def etat(self):
        return {"libre": self.libre, "trades": self.trades[-400:], "equipe": self.equipe, "journal": self.journal[-200:], "cimetiere": self.cimetiere[-60:],
                "vies": self.vies, "num": self.num, "bannies": self.bannies, "debut_vie": self.debut_vie, "secondes": self.secondes, "nb": self.nb,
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

    def ouvrir(self, c, z, sens):
        r, cout = z["recette"], self.m.cout(c)
        mise = min(MISE, self.libre)
        if mise < 1 or c not in self.m.cote:
            return
        # Le stop doit passer avant la liquidation ; en série de pertes, levier minimum, comme un pro qui réduit son risque.
        plafond = min(LEVIER_MAX, 0.85 / (r["stop"] / 100 + cout))
        confiance = 1.0 if z["champion"] else 0.7 if z["n"] >= 3 and z["total"] > 0 else 0.35
        if self.pertes_de_suite() >= 2:
            confiance = 0
        levier = int(max(LEVIER_MIN, LEVIER_MIN + (plafond - LEVIER_MIN) * confiance) // 10 * 10)
        self.libre -= mise
        self.positions[c] = {"sens": sens, "mise": mise, "levier": levier, "entree": self.m.cote[c], "t": self.m.horloge(), "cout": cout, "id": z["id"],
                             "stop": r["stop"] / 100, "objectif": r["objectif"] / 100, "suiveur": r["suiveur"] / 100, "duree": r["duree"], "mieux": 0.0, "prevu": mise * levier * z["attendu"] / 100}

    def fermer(self, c, var, raison):
        p = self.positions.pop(c)
        g = p["mise"] * p["levier"] * (var - p["cout"])
        if g <= -p["mise"]:
            g, raison = -p["mise"], "liquidation"
        self.libre += p["mise"] + g
        x = {"coin": c, "gain": g, "raison": raison, "sens": p["sens"], "levier": p["levier"], "mise": p["mise"], "id": p["id"], "t": self.m.horloge(),
             "tenu": self.m.horloge() - p["t"], "mieux": p["mieux"], "cout": p["cout"], "var": var, "prevu": p["prevu"]}
        self.trades.append(x)
        self.nb, self.nb_gagnes, self.cumul = self.nb + 1, self.nb_gagnes + (g > 0), self.cumul + g
        n, s = self.par_raison.get(raison, (0, 0.0))
        self.par_raison[raison] = [n + 1, s + g]
        self.apres[c] = self.m.horloge() + 10
        for z in self.equipe:
            if z["id"] == p["id"]:
                z["n"], z["total"] = z["n"] + 1, z["total"] + g
                z["trades"] = (z["trades"] + [{k: x[k] for k in ("gain", "raison", "mieux", "cout", "prevu")}])[-12:]
        if self.pertes_de_suite() and self.pertes_de_suite() % 3 == 0:
            self.pause = self.m.horloge() + PAUSE_PERTES

    def pertes_de_suite(self):
        n = 0
        for x in self.trades[::-1]:
            if x["gain"] > 0:
                break
            n += 1
        return n

    def surveiller(self, neuves):
        """Chaque seconde écoulée est relue avec son plus haut et son plus bas, dans les mêmes règles que le labo."""
        for c in list(self.positions):
            p = self.positions[c]
            for t, o, h, l, f in [(x[0], *map(float, x[1:5])) for x in neuves.get(c, [])]:
                if t <= p["t"]:
                    continue
                e, s = p["entree"], p["sens"]
                ouv, haut, bas = (o / e - 1) * s, (h / e - 1 if s > 0 else 1 - l / e), (l / e - 1 if s > 0 else 1 - h / e)
                niv, nom = -p["stop"], "stop"
                if p["mieux"] >= p["suiveur"] + p["cout"] + L.ACTIVATION and p["mieux"] - p["suiveur"] > niv:
                    niv, nom = p["mieux"] - p["suiveur"], "stop suiveur"
                if bas <= niv:
                    self.fermer(c, min(ouv, niv), nom)
                elif haut >= p["objectif"]:
                    self.fermer(c, p["objectif"], "objectif")
                elif t - p["t"] >= p["duree"]:
                    self.fermer(c, (f / e - 1) * s, "durée")
                else:
                    p["mieux"] = max(p["mieux"], haut)
                    continue
                break

    # --- Décisions
    def recruter(self, remplace=None):
        prises = {(z["recette"]["famille"], z["recette"]["sens"]) for z in self.equipe}
        t = self.m.horloge()
        self.bannies = {k: v for k, v in self.bannies.items() if v > t}
        bannies = set()
        for k in self.bannies:
            f, w, s = k.split("|")
            bannies.add((f, int(w), int(s)))
        x = self.labo.choisir(prises, bannies)
        if not x:
            return False
        self.num += 1
        r, j = x
        z = {"id": f"B{self.num}", "recette": r, "n": 0, "total": 0.0, "ajuste": 0, "trades": [], "note": j["note"], "attendu": j["controle"][1], "champion": self.labo.solide(j), "bilan": 0.0}
        self.equipe.append(z)
        self.noter(f"{z['id']} entre en jeu : {L.decrire(r)}. Labo : {j['appris'][1]:+.3f} % puis {j['controle'][1]:+.3f} % par trade au contrôle, frais déduits.")
        return True

    def juger(self, z, force=False):
        if not force and z["n"] < ESSAI or z["total"] >= 0 or any(p["id"] == z["id"] for p in self.positions.values()):
            return
        z["bilan"] += z["total"]
        if z["ajuste"] < AJUSTEMENTS and z["trades"]:
            c = self.labo.corriger(z["recette"], z["trades"])
            if c:
                r, j, cause = c
                self.noter(f"{z['id']} perd {-z['total']:.2f} $ en {z['n']} trades (il prévoyait {sum(x['prevu'] for x in z['trades']):+.2f} $). Diagnostic : {cause}. Correction {z['ajuste'] + 1} sur {AJUSTEMENTS} : {L.decrire(r)}.")
                z.update(recette=r, n=0, total=0.0, ajuste=z["ajuste"] + 1, trades=[], note=j["note"], attendu=j["controle"][1], champion=self.labo.solide(j))
                return
        self.equipe.remove(z)
        r = z["recette"]
        self.bannies[f"{r['famille']}|{r['w']}|{r['sens']}"] = self.m.horloge() + 7200
        self.cimetiere.append({"id": z["id"], "bilan": z["bilan"], "ajuste": z["ajuste"], "texte": L.decrire(r)})
        self.noter(f"{z['id']} abandonnée après {z['ajuste']} corrections, {z['bilan']:+.2f} $ au total. Une autre technique prend sa place.")

    def ruine(self):
        if self.positions or self.libre >= 1:
            return
        t = self.m.horloge()
        self.vies.append({"debut": self.debut_vie, "fin": t})
        self.noter(f"Compte à zéro après {(t - self.debut_vie) / 60:.0f} minutes. Remise à {self.capital} $ (n° {len(self.vies)}) et correction des stratégies perdantes.")
        self.libre, self.debut_vie = float(self.capital), t
        for z in list(self.equipe):
            self.juger(z, True)

    def tour(self):
        neuves = self.m.suivre()
        self.surveiller(neuves)
        self.ruine()
        for z in list(self.equipe):
            self.juger(z)
        while len(self.equipe) < EQUIPE and self.recruter():
            pass
        t = self.m.horloge()
        fin = min(self.m.t.values())
        if not neuves or fin == self.vu or t - fin > 5 or t < self.pause:       # prix trop vieux : on ne décide rien
            return
        self.vu = fin
        libres = [c for c in COINS if c not in self.positions and self.apres.get(c, 0) <= t]
        if libres and self.libre >= 1:
            X, _ = self.m.aligner()
            D = L.Donnees({c: np.ascontiguousarray(x[:, -QUEUE:]) for c, x in X.items()})
            for z in sorted(self.equipe, key=lambda z: (-z["champion"], -z["note"])):
                for c in list(libres):
                    if z["recette"]["famille"] == "meneur" and c == "BTC":
                        continue
                    s = L.signal(z["recette"], D, c)
                    if s:
                        self.ouvrir(c, z, s)
                        libres.remove(c)

    def renoter(self):
        """Données rafraîchies : les stratégies en jeu sont renotées avec les autres."""
        self.labo.couts = {c: self.m.cout(c) for c in COINS}
        self.labo.charger(self.m.aligner()[0])
        for z in list(self.equipe):
            j = self.labo.essayer(z["recette"])
            if j:
                z.update(note=j["note"], attendu=j["controle"][1], champion=self.labo.solide(j))

    # --- Affichage
    def lignes(self):
        return [(c, p, self.pnl(c, p)) for c, p in sorted(list(self.positions.items()), key=lambda x: -self.pnl(*x))]

    def ecran(self):
        O = ["", "━" * 30, f"{heure(self.m.horloge(), True)}   SOLDE  {self.total():.2f} $", f"           libre  {self.libre:.2f} $", f"           ✅ {self.nb_gagnes} gagnants   ❌ {self.nb - self.nb_gagnes} perdants",
             f"           remis à {self.capital} $ : {len(self.vies)} fois", "━" * 30]
        for c, p, g in self.lignes():
            O += [f"{'🟢' if g >= 0 else '🔴'} {c}  {'LONG' if p['sens'] > 0 else 'SHORT'} x{p['levier']}   PNL {g:+.2f} $ ({g / p['mise'] * 100:+.0f} %)", f"   {prix(p['entree'])} → {prix(self.m.cote.get(c, p['entree']))}   misé {p['mise']:.0f} $"]
        if not self.positions:
            O.append("Pause de 5 min après 3 pertes de suite." if self.m.horloge() < self.pause else "Aucun trade ouvert, il guette.")
        if self.trades:
            O += ["", "Derniers fermés :"] + [f"{'🟢' if x['gain'] > 0 else '🔴'} {heure(x['t'])}  {x['coin']} {'LONG' if x['sens'] > 0 else 'SHORT'} x{x['levier']}  {x['gain']:+.2f} $" for x in self.trades[-5:][::-1]]
        print("\n".join(O), flush=True)

    def page(self, en_cours):
        O = [f"# Solde : {self.total():.2f} $", "", f"Argent libre : **{self.libre:.2f} $**. Remis à {self.capital} $ : **{len(self.vies)} fois**. " + (f"Mis à jour à {heure(self.m.horloge())}." if en_cours else "En pause."), "",
             f"✅ Trades gagnants : **{self.nb_gagnes}** &nbsp; ❌ Trades perdants : **{self.nb - self.nb_gagnes}**", "", "## Trades ouverts", ""]
        if self.positions:
            O += ["| Trade | Entrée → actuel | Misé | PNL |", "|---|---|---|---|"]
            O += [f"| **{c}** {'Long' if p['sens'] > 0 else 'Short'} x{p['levier']} | {prix(p['entree'])} → {prix(self.m.cote.get(c, p['entree']))} | {p['mise']:.0f} $ | {'🟢' if g >= 0 else '🔴'} **{g:+.2f} $** ({g / p['mise'] * 100:+.0f} %) |" for c, p, g in self.lignes()]
        else:
            O.append("Aucun trade ouvert.")
        if self.trades:
            O += ["", "## Derniers trades fermés", "", "| Heure | Trade | PNL |", "|---|---|---|"]
            O += [f"| {heure(x['t'])} | **{x['coin']}** {'Long' if x['sens'] > 0 else 'Short'} x{x['levier']} | {'🟢' if x['gain'] > 0 else '🔴'} **{x['gain']:+.2f} $** ({x['gain'] / x['mise'] * 100:+.0f} %) |" for x in self.trades[-10:][::-1]]
        return "\n".join(O + ["", "[Détails : historique, stratégies, corrections](details.md)"]) + "\n"

    def details(self):
        b, T = self.labo.barre(), self.trades
        O = ["# Détails", "", f"Résultat cumulé, toutes remises comprises : **{self.cumul:+.2f} $** en {self.nb} trades, dont {self.nb_gagnes} gagnants. {self.secondes / 3600:.1f} h simulées.", "",
             "## Stratégies en jeu", ""]
        for z in self.equipe:
            O.append(f"- **{z['id']}{' 🏆' if z['champion'] else ''}** : {L.decrire(z['recette'])}. Depuis son dernier réglage : {z['n']} trades, {z['total']:+.2f} $. Corrections : {z['ajuste']}. Attendu : {z['attendu']:+.3f} % du prix par trade. Note {z['note']:.2f}.")
        O += ["", f"🏆 = meilleure que la chance. Note à atteindre : {max(4, 1.25 * b):.2f}. {self.labo.total} stratégies testées sur 24 h de vrais prix, seconde par seconde.", "", "## Meilleures au labo", "", "| Règles | Note | Apprentissage | Contrôle | Trades par jour |", "|---|---|---|---|---|"]
        O += [f"| {L.decrire(r)} | {j['note']:.2f} | {j['appris'][1]:+.3f} % | {j['controle'][1]:+.3f} % | {j['par_jour']:.0f} |" for r, j in self.labo.classement(8)]
        O += ["", "## Pourquoi les trades se ferment", "", "| Sortie | Nombre | Résultat |", "|---|---|---|"] + [f"| {k} | {n} | {s:+.2f} $ |" for k, (n, s) in self.par_raison.items()]
        O += ["", "## Journal", ""] + ["- " + x for x in self.journal[-80:][::-1]]
        O += ["", "## Derniers trades", "", "| Heure | Trade | Tenu | Sortie | Prévu | Résultat |", "|---|---|---|---|---|---|"]
        O += [f"| {heure(x['t'], True)} | {x['coin']} {'Long' if x['sens'] > 0 else 'Short'} x{x['levier']} ({x['id']}) | {x['tenu']:.0f} s | {x['raison']} | {x['prevu']:+.2f} $ | {'🟢' if x['gain'] > 0 else '🔴'} {x['gain']:+.2f} $ |" for x in T[-100:][::-1]]
        O += ["", "Coût compté par trade, aller-retour : " + ", ".join(f"{c} {self.m.cout(c) * 100:.4f} %" for c in COINS) + " de la position (vrai écart achat/vente + 0,015 % de marge du courtier).", "",
              f"Technique : {self.m.releves} relevés, {self.m.erreurs} erreurs. Labo : {self.labo.tests[0]} essais réels, {self.labo.tests[1]} sur faux marché. {self.labo.erreur}", ""] + ["- " + x for x in TECH[::-1]]
        return "\n".join(O) + "\n"

    def sauver(self, en_cours=True):
        DOSSIER.mkdir(parents=True, exist_ok=True)
        for nom, x in (("etat.json", json.dumps(self.etat(), default=float)), ("README.md", self.page(en_cours)), ("details.md", self.details())):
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
    print("Je charge 24 h de prix, seconde par seconde...", flush=True)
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
