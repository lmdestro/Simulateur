"""Les survivants de Pump.fun : il ne joue que des jetons sortis du lancement et encore bien échangés. Argent fictif, vrais échanges.
Plusieurs idées sont en concurrence. Chacune est testée sans argent en permanence ; l'argent va à celles qui gagnent et quitte celles qui perdent."""
import asyncio, base64, datetime as dt, json, math, os, random, signal, statistics, subprocess, time, unicodedata, urllib.parse, urllib.request
from collections import deque
from difflib import SequenceMatcher
from pathlib import Path
from zoneinfo import ZoneInfo
import numpy as np
from flux import ABC, NOEUDS, Flux, b58

DOSSIER = Path(__file__).parent / "arene"
DEPART, OUVERTS, PLANCHER = 109.0, 8, 20.0
MISE = {"essai": .06, "prometteuse": .08, "confirmée": .15}       # part du solde selon ce que l'idée a prouvé
TX, DELAI, GLISSE, ESSAI = .0003, 1.5, .05, 20.0                  # SOL de réseau par ordre ; secondes d'envoi ; hausse maximale acceptée ; taille des essais sans argent ($)
RESERVE, AGE, PAS = 100.0, 1800, 10                               # SOL dans la réserve ; âge minimal en secondes ; une mesure toutes les 10 s
# sorties : stop, objectif, part vendue à l'objectif, recul toléré ensuite, durée maximale
SORTIES = {"rapide": (.08, .12, 1, 0, 600), "moyenne": (.15, .25, .5, .12, 1800), "longue": (.25, .50, .5, .20, 7200), "coureur": (.20, .20, 0, .25, 7200)}
IDEES = {"elan": "Suivre une hausse régulière avec beaucoup d'acheteurs", "rebond": "Acheter le rebond après une chute brutale", "baleines": "Suivre plusieurs gros achats rapprochés", "malins": "Copier les portefeuilles qui gagnent souvent",
         "volume": "Entrer quand le volume explose avant le prix", "cassure": "Suivre un nouveau plus haut d'une heure", "trader": "Copier le trader repéré dans l'application, achat et vente", "modele": "Ce que son modèle a appris de tous les essais", "original": "Acheter le premier coin d'un nom que d'autres copient", "hasard": "Acheter au hasard (repère, jamais joué)"}
OBSERVEES = ("trader", "original")                                 # jamais d'argent avant 30 essais
JEUNE, COPIES, MARGE = 3 * 86400, 2, 900                          # âge maximal d'un original ; copies exigées ; avance en secondes pour dire qu'un autre était là avant
MESURES = ["r1", "r5", "r15", "r60", "secousses", "sous_haut", "sur_bas", "achats1", "achats5", "vol5", "acceleration", "acheteurs", "reserve", "valeur", "frais", "gros", "malins", "echanges", "age"]
TRADER = (lambda a: __import__("functools").reduce(lambda n, c: n * 58 + ABC.index(c), a, 0).to_bytes(32, "big"))("6WxiAPEuDrKncBDfm87zA1DiSbtCksSrM5oGgdN3HBug")      # adresse publique
WSOL = "So11111111111111111111111111111111111111112"
BXL = ZoneInfo("Europe/Brussels")


def quand(t, f="%d/%m %H:%M"):
    return dt.datetime.fromtimestamp(t, BXL).strftime(f)


class Jeton:
    """Un jeton survivant et sa réserve d'échange : b jetons contre q SOL."""
    def __init__(s, p, now):
        s.pool, s.b, s.q, s.slot, s.frais = p, 0, 0.0, 0, .0125
        s.L, s.B, s.qui = deque(maxlen=3000), deque(maxlen=725), {}
        s.t, s.vol, s.achats, s.nb, s.mint, s.sym, s.ne, s.ok = now, 0.0, 0.0, 0, None, "", None, None
        s.sortie_trader = 0.0
        s.nom, s.orig, s.vu_orig = "", None, 0.0                 # orig : [est le premier de son nom, nombre de copies]
        s.dernier, s.prochain = {}, now + random.uniform(0, 600)

    @property
    def prix(s):
        return s.q / s.b if s.b else 0.0

    def echange(s, e, slot, now):
        if slot >= s.slot:
            s.b, s.q, s.slot, s.frais = e["b"], e["q"], slot, e["frais"] or s.frais
        s.t = now
        s.vol += e["sol"]
        s.achats += e["sol"] * e["achat"]
        s.nb += 1
        s.L.append((now, e["sol"], e["achat"], e["qui"]))

    def acheter(s, sol):
        net = (sol - TX) * (1 - s.frais)
        return s.b * net / (s.q + net) if net > 0 else 0

    def vendre(s, n):
        return s.q * n / (s.b + n) * (1 - s.frais)

    def avant(s, sec):
        """Mesure d'il y a sec secondes, ou None si on ne le connaissait pas encore."""
        k = sec // PAS
        return s.B[-1 - k] if len(s.B) > k else None


class Place:
    __slots__ = "j idee regle sol n recu t prix haut moitie ordre x mode".split()

    def __init__(s, j, idee, regle, sol, now, x=None, mode=""):
        s.j, s.idee, s.regle, s.sol, s.t, s.x, s.mode = j, idee, regle, sol, now, x, mode
        s.n, s.recu, s.moitie, s.ordre = j.acheter(sol), 0.0, False, None
        s.prix = s.haut = sol / s.n

    def valeur(s):
        return s.recu + (max(0, s.j.vendre(s.n) - TX) if s.n else 0)

    def decider(s, now):
        stop, but, part, recul, duree = SORTIES[s.regle]
        p = s.j.prix
        s.haut = max(s.haut, p)
        if s.idee == "trader" and s.j.sortie_trader > s.t:
            return 1, "le trader a vendu"
        if p <= s.prix * (1 - stop):
            return 1, "stop"
        if not s.moitie and p >= s.prix * (1 + but):
            if part:
                return part, "objectif"
            s.moitie = True
        if s.moitie and p <= s.haut * (1 - recul):
            return 1, "recul du sommet"
        if now - s.t > duree:
            return 1, "durée"
        return None


class Bot:
    def __init__(s, e=None, now=None):
        e, s.now = e or {}, now or time.time()
        s.ancien = e.get("ancien") or ({"fin": s.now, "lignes": [[k, c["nb"], c["gagnants"], c["cumul"]] for k, c in e["comptes"].items()]} if "comptes" in e else None)
        e = e if e.get("version") == 2 else {}                  # la première version comptait de faux signaux de volume : on repart de zéro
        s.solde, s.trades, s.debut, s.solusd = e.get("solde", DEPART), e.get("trades", []), e.get("debut", s.now), e.get("solusd", 60.0)
        s.R = {k: {r: e.get("R", {}).get(k, {}).get(r, []) for r in SORTIES} for k in IDEES}      # résultats de chaque idée avec chaque sortie, sans argent
        s.porte = {bytes.fromhex(k): v for k, v in e.get("porte", {}).items()}                     # portefeuilles : [ventes, gagnantes, gain]
        s.etats, s.journal, s.rates = e.get("etats", {}), e.get("journal", []), e.get("rates", 0)
        s.X, s.modele, s.jetons, s.echos, s.places, s.ordres = [], {}, {}, {}, {}, []
        s.fin, s.trou, s.trous, s.retards, s.pas = 1e18, 0.0, 0, deque(maxlen=500), 0

    def noter(s, x):
        s.journal = (s.journal + [f"{quand(s.now)} : {x}"])[-80:]
        print(s.journal[-1], flush=True)

    # --- Ce qui arrive de la blockchain
    def recevoir(s, e, slot, now):
        s.now = now
        s.retards.append(now - e["t"])
        j = s.jetons.get(e["pool"])
        if j is None:
            j = s.jetons[e["pool"]] = Jeton(e["pool"], now)
        if j.ok is False:
            j.t = now
            return
        j.echange(e, slot, now)
        s.portefeuille(j, e)
        if e["qui"] == TRADER:
            if not e["achat"]:
                j.sortie_trader = now
            elif j.ok and j.ne and j.q >= RESERVE * .5 and len(j.B):
                s.signaler(j, "trader", s.mesures(j, now), now)
        if e["pool"] in s.places:
            s.regarder(s.places[e["pool"]], now)
        for p in list(s.echos.get(e["pool"], ())):
            s.regarder(p, now)

    def portefeuille(s, j, e):
        """Chaque achat puis revente complète vus en direct donnent une note au portefeuille."""
        if e["achat"]:
            w = j.qui.setdefault(e["qui"], [0.0, 0.0, 0])
            w[0] += e["sol"]; w[2] += e["base"]
        elif w := j.qui.get(e["qui"]):
            w[1] += e["sol"]; w[2] -= e["base"]
            if w[2] <= 0 or e["base"] > 30 * w[2]:
                del j.qui[e["qui"]]
                if w[2] >= -e["base"] * .05 and w[0] >= .1:          # il n'a pas vendu plus que ce qu'on l'a vu acheter
                    g = w[1] * (1 - j.frais) - w[0] * (1 + j.frais)
                    v = s.porte.setdefault(e["qui"], [0, 0, 0.0])
                    v[0] += 1; v[1] += g > 0; v[2] = round(v[2] + g, 3)

    def malin(s, w):
        v = s.porte.get(w)
        return bool(v) and v[0] >= 5 and v[1] >= .6 * v[0] and v[2] > 0

    def retard(s):
        return max(0.0, statistics.median(s.retards)) if s.retards else 3.0

    def regarder(s, p, now):
        if p.ordre is None:
            r = p.decider(now)
            if r:
                p.ordre = (now + DELAI + s.retard(), *r)
        elif p.ordre[0] <= now:
            s.executer(p, now)

    def executer(s, p, now):
        _, part, raison = p.ordre
        p.ordre = None
        n = p.n * part
        p.recu += max(0.0, p.j.vendre(n) - TX)
        p.n -= n
        if part < 1:
            p.moitie = True
            return
        g = p.recu / p.sol - 1
        if p.mode == "echo":
            s.echos[p.j.pool].remove(p)
            if s.trou <= p.t:                                      # si le flux a été coupé longtemps, le résultat n'est pas fiable
                s.R[p.idee][p.regle] = (s.R[p.idee][p.regle] + [[round(p.t), round(g, 4), p.j.pool.hex()[:8]]])[-1500:]
                if p.idee == "hasard":
                    s.X.append([*p.x, list(SORTIES).index(p.regle), p.t, g])
            return
        del s.places[p.j.pool]
        s.solde += p.recu * s.solusd
        s.trades = (s.trades + [{"sym": p.j.sym, "m": p.j.mint, "idee": p.idee, "sortie": p.regle, "mode": p.mode, "t": now, "tenu": now - p.t, "mise": p.sol * s.solusd, "gain": (p.recu - p.sol) * s.solusd, "raison": raison}])[-1000:]

    # --- Mesures et signaux, toutes les 10 secondes
    def mesures(s, j, now):
        b = j.B[-1]
        r = lambda sec: (b[1] / a[1] - 1) if (a := j.avant(sec)) else math.nan
        v = lambda sec, c: (b[c] - a[c]) if (a := j.avant(sec)) else math.nan
        H = [x[1] for x in list(j.B)[-361:]]
        d = np.diff(np.log(H[-91:])) if len(H) > 30 else None
        R5 = [x for x in j.L if now - x[0] <= 300]
        A = [x for x in R5 if x[2]]
        v5, v60 = v(300, 2), v(3600, 2)
        return {"r1": r(60), "r5": r(300), "r15": r(900), "r60": r(3600), "secousses": float(d.std()) if d is not None else math.nan, "sous_haut": b[1] / max(H) - 1, "sur_bas": b[1] / min(H) - 1,
                "achats1": v(60, 3) / max(1e-9, v(60, 2)), "achats5": v(300, 3) / max(1e-9, v5), "vol5": math.log1p(sum(x[1] for x in R5)), "acceleration": v5 / max(1e-9, (v60 - v5) / 11) if v60 == v60 else math.nan      # sans une heure de recul, on ne sait pas
                , "acheteurs": len({x[3] for x in A}),
                "reserve": math.log(j.q), "valeur": math.log(max(1e-9, j.prix * 1e15)), "frais": j.frais, "gros": len({x[3] for x in A if x[1] >= 5}), "malins": len({x[3] for x in A if s.malin(x[3])}), "echanges": len(R5), "age": math.log(max(60, now - j.ne))}

    @staticmethod
    def signaux(m):
        if m["acheteurs"] < 8:
            return []
        t = []
        if m["r15"] > .08 and m["r5"] > 0 and m["achats5"] > .55 and m["sous_haut"] > -.05 and m["acheteurs"] >= 20:
            t.append("elan")
        if m["r5"] < -.20 and m["r1"] > .02 and m["achats1"] > .6:
            t.append("rebond")
        if m["gros"] >= 3 and m["achats5"] > .55:
            t.append("baleines")
        if m["malins"] >= 3 and m["achats5"] > .5:
            t.append("malins")
        if m["acceleration"] > 4 and -.03 < m["r5"] < .15 and m["achats5"] > .55:
            t.append("volume")
        if m["sous_haut"] > -.001 and .02 < m["r60"] < 1.5 and m["acceleration"] > 1.5:
            t.append("cassure")
        return t

    @staticmethod
    def original(j, m, now):
        """Le premier coin de son nom, récent, déjà copié, et encore acheté."""
        return bool(j.orig and j.orig[0] and j.orig[1] >= COPIES and now - j.ne < JEUNE and m["acheteurs"] >= 8 and m["achats5"] > .55 and m["r15"] > 0)

    def vivant(s, j, now):
        return j.ok and j.q >= RESERVE and j.ne and now - j.ne >= AGE and now - j.t < 60 and len(j.B) > 30

    def tic(s, now):
        s.now = now
        for o in [o for o in s.ordres if o[0] <= now]:
            s.ordres.remove(o)
            s.ouvrir(*o[1:], now)
        for p in list(s.places.values()):
            s.regarder(p, now)
        for P in list(s.echos.values()):
            for p in list(P):
                s.regarder(p, now)
        if now - s.pas < PAS:
            return
        s.pas = now if now - s.pas > 3 * PAS else s.pas + PAS
        for k, j in list(s.jetons.items()):
            if now - j.t > 1800 and k not in s.places and not s.echos.get(k):
                del s.jetons[k]
                s.echos.pop(k, None)
                continue
            if j.ok is False or not j.b:
                continue
            j.B.append((now, j.prix, j.vol, j.achats, j.nb))
            if not s.vivant(j, now):
                continue
            m = None
            if now >= j.prochain:                                  # tous les 10 minutes environ : un essai au hasard, qui sert de repère et d'école
                j.prochain = now + random.uniform(480, 720)
                m = s.mesures(j, now)
                if m["acheteurs"] >= 5:
                    s.signaler(j, "hasard", m, now)
                    if (g := s.predire(m)) and g[1] > .02:
                        s.signaler(j, "modele", m, now, g[0])
            if (a := j.avant(60)) and j.nb - a[4] >= 3:
                m = m or s.mesures(j, now)
                if s.original(j, m, now):
                    s.signaler(j, "original", m, now)
                for idee in s.signaux(m):
                    s.signaler(j, idee, m, now)

    def signaler(s, j, idee, m, now, regle=None):
        if now - j.dernier.get(idee, 0) < 900:
            return
        j.dernier[idee] = now
        s.ordres.append((now + DELAI + s.retard(), j, idee, regle, [m[k] for k in MESURES], j.prix))

    # --- Argent
    def total(s):
        return s.solde + sum(p.valeur() for p in s.places.values()) * s.solusd

    def bilan(s, idee, r):
        x = np.array([y[1] for y in s.R[idee][r]])
        n = len(x)
        if not n:
            return {"n": 0, "moy": 0.0, "gagnants": 0.0, "sur": 0.0, "note": 0.0, "sans": 0.0, "jetons": 0}
        return {"n": n, "moy": float(x.mean()), "gagnants": float((x > 0).mean()), "sur": float(x.mean() / (x.std() + .03) * math.sqrt(n)), "note": float(x.sum() / (n + 20)), "sans": float(np.sort(x)[:-2].mean()) if n > 2 else -1.0, "jetons": len({y[2] for y in s.R[idee][r]})}

    def juger(s):
        """Chaque idée reçoit un statut et sa meilleure sortie."""
        for k in IDEES:
            B = {r: s.bilan(k, r) for r in SORTIES}
            n = max(b["n"] for b in B.values())
            r = max((r for r in B if B[r]["n"] >= n / 2), key=lambda r: B[r]["note"]) if n >= 10 else "moyenne"
            b = B[r]
            st = "repère" if k == "hasard" else "observée" if k in OBSERVEES and b["n"] < 30 else "essai" if b["n"] < 30 else "confirmée" if b["n"] >= 60 and b["sur"] >= 2.5 and b["sans"] > 0 and b["jetons"] >= 15 else "prometteuse" if b["moy"] > 0 and b["sans"] > 0 else "écartée"
            a = s.etats.get(k, {}).get("statut", st if b["n"] < 30 else "essai")
            if st != a and k != "hasard":
                s.noter(f"« {IDEES[k]} » est maintenant {st} : {b['moy'] * 100:+.1f} % par trade sur {b['n']} essais.")
            s.etats[k] = {"statut": st, "sortie": r, **b}

    def ouvrir(s, j, idee, regle, x, vu, now):
        if not j.b or j.prix > vu * (1 + GLISSE):
            s.rates += 1
            return
        for r, v in SORTIES.items():
            if now + v[4] < s.fin - 60 and (regle is None or r == regle):
                s.echos.setdefault(j.pool, []).append(Place(j, idee, r, ESSAI / s.solusd, now, x, "echo"))
        e = s.etats.get(idee, {"statut": "observée" if idee in OBSERVEES else "essai", "sortie": "moyenne"})
        r, t = regle or e["sortie"], s.total()
        if e["statut"] not in MISE or j.pool in s.places or any(p.j.mint == j.mint for p in s.places.values()) or len(s.places) >= OUVERTS or t < PLANCHER or s.fin - now < 1800 or (e["statut"] == "essai" and t < .8 * DEPART):
            return
        if any(q["m"] == j.mint and now - q["t"] < 1800 for q in s.trades[-60:]):
            return
        mise = min(s.solde, t * MISE[e["statut"]], j.q * s.solusd * .01)
        if mise >= 4:
            s.solde -= mise
            s.places[j.pool] = Place(j, idee, r, mise / s.solusd, now, x, e["statut"])

    def tout_vendre(s, raison):
        for p in list(s.places.values()):
            p.ordre = (0, 1, raison)
            s.executer(p, s.now)

    # --- Le modèle
    def entrainer(s):
        """Il apprend des essais au hasard. Ses choix sont ensuite jugés en direct, comme les autres idées."""
        if len(s.X) < 1200:
            return
        try:
            from sklearn.ensemble import HistGradientBoostingRegressor as H
        except ImportError:
            return
        E, n, M = np.array(s.X[-30000:], float), len(MESURES), {}
        for k, r in enumerate(SORTIES):
            Z = E[E[:, n] == k]
            if len(Z) >= 300:
                M[r] = H(max_iter=100, learning_rate=.04, max_leaf_nodes=6, min_samples_leaf=40, l2_regularization=10).fit(Z[:, :n], np.clip(Z[:, -1], -.5, .6))
        s.modele = M

    def predire(s, m):
        if not s.modele:
            return None
        x = np.array([[m[k] for k in MESURES]], float)
        return max(((r, float(M.predict(x)[0])) for r, M in s.modele.items()), key=lambda y: y[1])

    def entretien(s):
        if len(s.porte) > 80000:
            s.porte = dict(sorted(s.porte.items(), key=lambda x: -x[1][0])[:40000])
        for j in s.jetons.values():
            if len(j.qui) > 4000:
                j.qui = dict(list(j.qui.items())[-2000:])

    # --- Pages
    def etat(s):
        return {"version": 2, "solde": s.total() if s.places else s.solde, "trades": s.trades, "debut": s.debut, "solusd": s.solusd, "R": s.R, "etats": s.etats, "journal": s.journal, "rates": s.rates, "ancien": s.ancien,
                "porte": {k.hex(): v for k, v in sorted(s.porte.items(), key=lambda x: -x[1][0])[:15000] if v[0] >= 3}}

    def memoire(s):
        """Les prix récents, pour que la session suivante reparte sans attendre une heure."""
        return {"t": s.now, "jetons": {k.hex(): {"mint": j.mint, "sym": j.sym, "nom": j.nom, "orig": j.orig, "vu_orig": j.vu_orig, "ne": j.ne, "b": j.b, "q": j.q, "frais": j.frais, "vol": j.vol, "achats": j.achats, "nb": j.nb, "B": [[round(x[0]), float(f"{x[1]:.6g}"), round(x[2], 2), round(x[3], 2), x[4]] for x in j.B]}
                                         for k, j in s.jetons.items() if s.vivant(j, s.now)}}

    def reprendre(s, M):
        if not s.now - 900 < M["t"] <= s.now:
            return
        for k, v in M["jetons"].items():
            j = s.jetons[bytes.fromhex(k)] = Jeton(bytes.fromhex(k), s.now)
            j.ok, j.mint, j.sym, j.ne, j.b, j.q, j.frais, j.vol, j.achats, j.nb = True, v["mint"], v["sym"], v["ne"], v["b"], v["q"], v["frais"], v["vol"], v["achats"], v["nb"]
            j.nom, j.orig, j.vu_orig = v.get("nom", ""), v.get("orig"), v.get("vu_orig", 0.0)
            j.B.extend(tuple(x) for x in v["B"])
            for _ in range(min(90, int((s.now - M["t"]) / PAS))):
                j.B.append(j.B[-1])

    @staticmethod
    def propre(x):
        return "".join(c for c in x if c.isalnum() or c in " -")[:12] or "?"

    def page(s):
        d = lambda x: f"{'🟢' if x > 0 else '🔴' if x < 0 else '⚪'} **{x:+.2f} $**"
        g = sum(t["gain"] > 0 for t in s.trades)
        O = [f"# Solde : {s.total():.2f} $", "", f"Départ : {DEPART:.0f} $ fictifs, le {quand(s.debut)}. Mis à jour à {quand(s.now, '%H:%M')}.", "", f"✅ Trades gagnants : **{g}** &nbsp; ❌ Trades perdants : **{len(s.trades) - g}**", ""]
        if s.total() < PLANCHER:
            O += ["🛑 Il reste trop peu d'argent, il n'achète plus.", ""]
        O += ["## Trades ouverts", ""]
        O += ["| Jeton | Misé | PNL | Depuis | Idée |", "|---|---|---|---|---|"] + [f"| **{s.propre(p.j.sym)}** | {p.sol * s.solusd:.0f} $ | {d((p.valeur() - p.sol) * s.solusd)} | {(s.now - p.t) / 60:.0f} min | {IDEES[p.idee]} |" for p in s.places.values()] if s.places else ["Aucun."]
        if s.trades:
            O += ["", "## Derniers trades fermés", "", "| Heure | Jeton | PNL | Tenu | Pourquoi |", "|---|---|---|---|---|"]
            O += [f"| {quand(t['t'], '%H:%M')} | {s.propre(t['sym'])} | {d(t['gain'])} ({t['gain'] / t['mise'] * 100:+.0f} %) | {t['tenu'] / 60:.0f} min | {t['raison']} |" for t in s.trades[-12:][::-1]]
        ic = {"essai": "🧪 à l'essai", "prometteuse": "🌱 prometteuse", "confirmée": "🏆 confirmée", "écartée": "⛔ écartée", "repère": "🎲 repère", "observée": "👀 observée"}
        O += ["", "## Ses idées", "", "Chaque idée est testée sans argent en continu. Il mise un peu sur celles à l'essai, plus sur celles qui gagnent, et rien sur celles qui perdent.", "", "| Idée | Statut | Essais | Gagnants | Par trade |", "|---|---|---|---|---|"]
        for k in sorted(IDEES, key=lambda k: -s.etats.get(k, {}).get("note", 0)):
            e = s.etats.get(k, {"statut": "observée" if k in OBSERVEES else "essai", "n": 0, "gagnants": 0, "moy": 0})
            O.append(f"| {IDEES[k]} | {ic[e['statut'] if k != 'hasard' else 'repère']} | {e['n']} | {e['gagnants'] * 100:.0f} % | {e['moy'] * 100:+.1f} % |")
        O += ["", f"{sum(1 for j in s.jetons.values() if s.vivant(j, s.now))} jetons suivis en ce moment. [Détails](details.md)"]
        return "\n".join(O) + "\n"

    def details(s, flux=None):
        O = ["# Détails", "", "## Comment c'est compté", "", f"- Seulement des jetons sortis de Pump.fun depuis plus de {AGE // 60} minutes, avec au moins {RESERVE:.0f} SOL en réserve et des acheteurs actifs.", f"- Vrais échanges lus sur la blockchain, avec environ {s.retard():.1f} s de retard. Chaque ordre part {DELAI} s après la décision, plus ce retard.",
             f"- Frais réels de chaque jeton (0,3 à 1,25 % par ordre), plus {TX} SOL de réseau. L'effet de notre achat sur le prix est compté.", f"- Si le prix prend plus de {GLISSE * 100:.0f} % avant l'achat, il renonce : {s.rates} fois.", "- Mises : 6 % du solde à l'essai, 8 % si l'idée est prometteuse, 15 % si elle est confirmée.",
             "- Confirmée : au moins 60 essais sur 15 jetons différents, un gain trop régulier pour être de la chance, et toujours positif sans ses 2 meilleurs trades.", "- Tout est revendu à chaque changement de session, environ toutes les 5 heures.", "", "## Chaque idée avec chaque façon de vendre", "", "| Idée | Vente | Essais | Gagnants | Par trade |", "|---|---|---|---|---|"]
        for k in IDEES:
            for r in SORTIES:
                b = s.bilan(k, r)
                if b["n"]:
                    O.append(f"| {IDEES[k]} | {r} | {b['n']} | {b['gagnants'] * 100:.0f} % | {b['moy'] * 100:+.1f} % |")
        T = {}
        for t in s.trades:
            a = T.setdefault(t["idee"], [0, 0, 0.0]); a[0] += 1; a[1] += t["gain"] > 0; a[2] += t["gain"]
        if T:
            O += ["", "## Résultat avec argent, par idée", "", "| Idée | Trades | Gagnants | Résultat |", "|---|---|---|---|"] + [f"| {IDEES[k]} | {a} | {b} | {c:+.2f} $ |" for k, (a, b, c) in T.items()]
        if s.ancien:
            N = {"regle": "Règle 50 → 100 détenteurs", "regle_stop": "Règle 50 → 100 + stop", "copie": "Copie du post", "nous": "Ancien bot", "hasard": "Hasard"}
            O += ["", "## Ancienne version, sur les jetons neufs", "", f"Arrêtée le {quand(s.ancien['fin'])}.", "", "| Joueur | Trades | Gagnants | Résultat |", "|---|---|---|---|"] + [f"| {N.get(k, k)} | {n} | {g} | {c:+.2f} $ |" for k, n, g, c in s.ancien["lignes"]]
        O += ["", "## Coins originaux", "", f"Parmi les jetons suivis de moins de {JEUNE // 86400} jours : {sum(1 for j in s.jetons.values() if j.orig and j.orig[0])} premiers de leur nom, dont {sum(1 for j in s.jetons.values() if j.orig and j.orig[0] and j.orig[1] >= COPIES)} déjà copiés au moins {COPIES} fois, et {sum(1 for j in s.jetons.values() if j.orig and not j.orig[0])} copies. La recherche par nom vient de DexScreener : elle peut rater un coin très petit, et elle ne compare pas les images."]
        O += ["", "## Journal", ""] + ["- " + x for x in s.journal[::-1]] + ["", f"Technique : {s.trous} longues coupures, {len(s.porte)} portefeuilles notés dont {sum(map(s.malin, s.porte))} bons, {len(s.X)} essais pour le modèle{' (actif)' if s.modele else ''}. " + (", ".join(f"{k.split('/')[2]} {v}" for k, v in flux.etat.items()) if flux else "")]
        return "\n".join(O) + "\n"


# --- Renseignements sur les jetons
def rpc(cles):
    q = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "getMultipleAccounts", "params": [cles, {"encoding": "base64"}]}).encode()
    for url in ("https://api.mainnet-beta.solana.com", "https://solana-rpc.publicnode.com"):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, q, {"Content-Type": "application/json"}), timeout=15) as r:
                return json.load(r)["result"]["value"]
        except Exception as e:
            err = e
    raise err


def fiches(mints):
    with urllib.request.urlopen(urllib.request.Request("https://api.dexscreener.com/tokens/v1/solana/" + ",".join(mints), headers={"User-Agent": "Mozilla/5.0"}), timeout=15) as r:
        return json.load(r)


async def identifier(b):
    """Garde les réserves payées en SOL, et cherche le nom et l'âge des jetons actifs."""
    while True:
        try:
            J = [j for j in b.jetons.values() if j.ok is None and j.nb >= 8 and j.q >= RESERVE * .5][:100]
            if J:
                for j, a in zip(J, await asyncio.to_thread(rpc, [b58(j.pool) for j in J])):
                    d = base64.b64decode(a["data"][0]) if a else b""
                    j.ok = len(d) >= 107 and b58(d[75:107]) == WSOL
                    j.mint = b58(d[43:75]) if j.ok else None
            J = [j for j in b.jetons.values() if j.ok and not j.ne and j.q >= RESERVE * .5 and time.time() - j.dernier.get("fiche", 0) > 300][:30]
            if J:
                for j in J:
                    j.dernier["fiche"] = time.time()
                P = {y["pairAddress"]: y for y in await asyncio.to_thread(fiches, list({j.mint for j in J}))}
                for j in J:
                    if (y := P.get(b58(j.pool))) and y.get("pairCreatedAt"):
                        j.ne, j.sym = y["pairCreatedAt"] / 1000, str(y.get("baseToken", {}).get("symbol", ""))[:20]
                        j.nom = str(y.get("baseToken", {}).get("name", ""))[:40]
        except Exception as e:
            print("identifier", type(e).__name__, str(e)[:120], flush=True)
        await asyncio.sleep(5)


def simple(x):
    """« $Moo-Dèng » et « moodeng » deviennent le même nom."""
    return "".join(c for c in unicodedata.normalize("NFKD", x or "").casefold() if c.isalnum())


def pareil(a, b):
    """Même nom, ou une lettre changée quand le nom est assez long."""
    a, b = simple(a), simple(b)
    return bool(a) and (a == b or min(len(a), len(b)) >= 6 and SequenceMatcher(None, a, b).ratio() >= .85)


def chercher(texte):
    with urllib.request.urlopen(urllib.request.Request("https://api.dexscreener.com/latest/dex/search?" + urllib.parse.urlencode({"q": texte}), headers={"User-Agent": "Mozilla/5.0"}), timeout=15) as r:
        return json.load(r).get("pairs") or []


def classer(mint, sym, nom, ne, paires):
    """Compare les dates des coins du même nom sur Solana. Rend [est le premier, nombre de copies venues après]."""
    T = {mint: ne}
    for y in paires:
        k = y.get("baseToken") or {}
        if y.get("chainId") == "solana" and y.get("pairCreatedAt") and k.get("address") and (k["address"] == mint or pareil(sym, k.get("symbol")) or pareil(nom, k.get("name"))):
            T[k["address"]] = min(T.get(k["address"], 1e18), y["pairCreatedAt"] / 1000)
    autres = [t for a, t in T.items() if a != mint]
    avant = sum(t < T[mint] - MARGE for t in autres)
    return [avant == 0, len(autres) - avant]


async def originaux(b):
    """Cherche si chaque jeton récent est le premier de son nom. Revu toutes les 30 minutes, car les copies arrivent après."""
    while True:
        try:
            now = time.time()
            J = [j for j in b.jetons.values() if j.sym and b.vivant(j, now) and now - j.ne < JEUNE and now - j.vu_orig > 1800 and not (j.orig and not j.orig[0])]
            if J:
                j = min(J, key=lambda j: j.vu_orig)
                j.vu_orig = now
                P = []
                for q in {simple(x): x for x in (j.nom, j.sym) if simple(x)}.values():
                    P += await asyncio.to_thread(chercher, q)
                j.orig = classer(j.mint, j.sym, j.nom, j.ne, P)
        except Exception as e:
            print("originaux", type(e).__name__, str(e)[:120], flush=True)
        await asyncio.sleep(2)


def lire_sol():
    with urllib.request.urlopen("https://data-api.binance.vision/api/v3/ticker/price?symbol=SOLUSDT", timeout=10) as r:
        return float(json.load(r)["price"])


def sauver(b, flux, tout, fin=False):
    DOSSIER.mkdir(exist_ok=True)
    (DOSSIER / "README.md").write_text(b.page(), encoding="utf-8")
    (DOSSIER / "details.md").write_text(b.details(flux), encoding="utf-8")
    if tout:
        (DOSSIER / "etat.json").write_text(json.dumps(b.etat(), default=float), encoding="utf-8")
        np.savez_compressed(DOSSIER / "essais.npz", X=np.array(b.X[-30000:], dtype=np.float32))
    if fin:
        (DOSSIER / "memoire.json").write_text(json.dumps(b.memoire(), default=float), encoding="utf-8")


def publier():
    if os.environ.get("PUBLIER") != "1":
        return
    for cmd in (["add", str(DOSSIER)], ["commit", "-qm", "Résultats pump"], ["pull", "-q", "--rebase"], ["push", "-q"]):
        r = subprocess.run(["git", *cmd], capture_output=True, text=True, timeout=90)
        if r.returncode:
            print("git", cmd[0], r.stderr.strip()[:200], flush=True)
            if cmd[0] == "pull":
                subprocess.run(["git", "rebase", "--abort"], capture_output=True)
            if cmd[0] in ("commit", "pull"):
                return


async def main():
    lire = lambda n: json.loads((DOSSIER / n).read_text(encoding="utf-8")) if (DOSSIER / n).exists() else None
    b = Bot(lire("etat.json"))
    if (DOSSIER / "essais.npz").exists():
        z = np.load(DOSSIER / "essais.npz")
        b.X = z["X"].astype(float).tolist() if "X" in z and b.trades else []
    if M := lire("memoire.json"):
        b.reprendre(M)
    b.fin = fin = time.time() + min(float(os.environ.get("HEURES") or 4.8), 5) * 3600
    stop = asyncio.Event()
    for x in (signal.SIGINT, signal.SIGTERM):
        asyncio.get_running_loop().add_signal_handler(x, stop.set)
    flux = Flux(b.recevoir)
    taches = [asyncio.create_task(flux.noeud(n)) for n in NOEUDS] + [asyncio.create_task(identifier(b)), asyncio.create_task(originaux(b))]
    page, gros, prix, appr, envoi = time.time() - 420, time.time(), 0, 0, None
    while time.time() < fin and not stop.is_set():
        now = time.time()
        try:
            if flux.dernier and now - flux.dernier > 60:
                b.trous += b.trou < flux.dernier
                b.trou = now
            b.tic(now)
            if now - prix > 300:
                prix = now
                b.solusd = await asyncio.to_thread(lire_sol)
                b.entretien()
                b.juger()
            if now - appr > 1200:
                appr = now
                await asyncio.to_thread(b.entrainer)
            if now - page > 600 and (envoi is None or envoi.done()):
                page = now
                tout = now - gros > 1800
                gros = now if tout else gros
                sauver(b, flux, tout)
                envoi = asyncio.create_task(asyncio.to_thread(publier))
        except Exception as e:
            import traceback
            b.noter(f"erreur technique {type(e).__name__} {str(e)[:80]}")
            traceback.print_exc()
        await asyncio.sleep(max(.05, 1 - (time.time() - now)))
    for t in taches:
        t.cancel()
    b.tout_vendre("changement de session")
    if envoi:
        await envoi
    b.juger()
    sauver(b, flux, True, True)
    publier()


if __name__ == "__main__":
    asyncio.run(main())
