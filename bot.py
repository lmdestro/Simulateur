"""Trois joueurs sur les vrais lancements de Pump.fun, avec 109 $ fictifs chacun.
Copie : les quatre portes du post Facebook. Notre bot : il apprend de ce qu'il observe. Hasard : il achète n'importe quoi au même moment que la copie.
Règle de Jerome : acheter à 50 détenteurs, revendre à 100 ; jouée telle quelle, puis avec un stop."""
import asyncio, datetime as dt, json, math, os, random, signal, statistics, subprocess, time, urllib.request
from collections import deque
from pathlib import Path
from zoneinfo import ZoneInfo
import numpy as np
from flux import Flux, b58

DOSSIER = Path(__file__).parent / "arene"
DEPART, PART, PLAFOND, OUVERTS = 109.0, 0.10, 50.0, 5
TX = 0.001                   # SOL par ordre : frais de réseau et pourboire pour passer vite
DELAI, GLISSE = 1.5, 0.15    # secondes pour envoyer un ordre (le retard des données s'ajoute) ; au-delà de 15 % de hausse, l'achat échoue
AGES = (30, 60, 120, 300)
SUPPLY, VENDABLE = 1e15, 793.1e12
# sorties : stop, palier où il vend la moitié, recul depuis le sommet, durée maximale
SORTIES = {"post": (.09, .50, .20, 1800), "court": (.25, .40, .20, 300), "large": (.45, 1.0, .35, 1800)}
AGE_MAX = 180                                 # et le jeton doit avoir été lancé il y a 3 minutes au maximum
ENTREE, SORTIE, STOP = 50, 100, .30          # règle de Jerome : nombre de détenteurs à l'achat, à la vente, et stop de la seconde version
PLACES = {"regle": 10, "regle_stop": 10}
JOUEURS = {"regle": "Ta règle 50 → 100", "regle_stop": "Ta règle + stop 30 %", "copie": "Copie du post", "nous": "Notre bot", "hasard": "Hasard"}
NOMS = ["acheteurs", "achats 30 s", "part de ventes", "argent entré", "remplissage", "hausse 30 s", "recul du sommet", "part du créateur", "créateur a vendu", "achats groupés", "part des 10 plus gros", "bons portefeuilles",
        "lancements du créateur", "accélération", "taille des achats", "âge", "prix"]
BXL = ZoneInfo("Europe/Brussels")


def quand(t, f="%d/%m %H:%M"):
    return dt.datetime.fromtimestamp(t, BXL).strftime(f)


class Jeton:
    __slots__ = "m sym createur t0 t vs vj rj slot frais qui L sommet pas bundle nb det".split()

    def __init__(s, e, now):
        s.m, s.sym, s.createur, s.t0, s.t = e["m"], e["sym"][:14], e["createur"], now, now
        s.vs, s.vj, s.rj, s.slot, s.frais = e["vs"], e["vj"], e["rj"], 0, .0125
        s.qui, s.L, s.sommet, s.pas, s.bundle, s.nb, s.det = {}, deque(maxlen=3000), s.prix, 0, 0.0, 0, 0

    @property
    def prix(s):
        return s.vs / s.vj

    def trade(s, e, slot, now):
        w = s.qui.setdefault(e["qui"], [0.0, 0.0, 0])            # SOL dépensés, SOL reçus, jetons détenus
        avant = w[2] > 1e6                                       # détenteur : au moins un jeton entier
        if e["achat"]:
            w[0] += e["sol"] * (1 + e["frais"]); w[2] += e["jet"]
            if now - s.t0 < 1.5 and e["qui"] != s.createur:
                s.bundle += e["jet"] / SUPPLY
        else:
            w[1] += e["sol"] * (1 - e["frais"]); w[2] -= e["jet"]
        s.det += (w[2] > 1e6) - avant
        s.L.append((now, e["sol"], e["achat"], e["qui"]))
        s.nb += 1
        s.t = now
        if slot >= s.slot and e["vs"] > 0 and e["vj"] > 0:
            s.vs, s.vj, s.rj, s.slot = e["vs"], e["vj"], e["rj"], slot
            s.frais = e["frais"] or s.frais
            s.sommet = max(s.sommet, s.prix)

    def rempli(s):
        return 1 - s.rj / VENDABLE

    def acheter(s, sol):
        """Jetons reçus pour ce montant, frais compris, avec l'effet de notre achat sur le prix."""
        net = (sol - TX) / (1 + s.frais)
        return s.vj * net / (s.vs + net) if net > 0 else 0

    def vendre(s, jet):
        return s.vs * jet / (s.vj + jet) * (1 - s.frais)


class Place:
    """Une position, avec sa règle de sortie. La même pour l'argent fictif et pour les essais qui servent à apprendre."""
    __slots__ = "j qui regle sol jet recu t prix haut moitie ordre x raison".split()

    def __init__(s, j, qui, regle, sol, now, x=None):
        s.j, s.qui, s.regle, s.sol, s.jet, s.recu, s.t = j, qui, regle, sol, j.acheter(sol), 0.0, now
        s.prix = s.haut = (sol - TX) / max(1, s.jet)
        s.moitie, s.ordre, s.x, s.raison = False, None, x, ""

    def decider(s, now):
        """(part à vendre, raison) ou None."""
        p, j = s.j.prix, s.j
        if s.qui in PLACES:
            return ((1, "100 détenteurs") if j.det >= SORTIE else (1, "courbe remplie") if j.rempli() >= .97 else (1, "stop") if s.qui == "regle_stop" and p <= s.prix * (1 - STOP)
                    else (1, "jeton mort") if now - j.t > 420 else (1, "durée") if now - s.t > 2700 else None)
        stop, palier, recul, duree = SORTIES[s.regle]
        s.haut = max(s.haut, p)
        if j.rempli() >= .97:
            return 1, "courbe remplie"
        if p <= s.prix * (1 - stop):
            return 1, "stop"
        if s.regle != "post" and j.qui.get(j.createur, (0, 0, 1))[1] > 0 and j.qui[j.createur][2] < .001 * SUPPLY and s.x is not None and not s.x[8]:
            return 1, "le créateur a tout vendu"
        if not s.moitie and p >= s.prix * (1 + palier):
            return .5, "palier"
        if s.moitie and p <= s.haut * (1 - recul):
            return 1, "recul du sommet"
        if now - s.t > duree:
            return 1, "durée"
        return None


class Bot:
    def __init__(s, e=None, now=None):
        e, s.now = e or {}, now or time.time()
        s.comptes = {k: {"solde": DEPART, "nb": 0, "gagnants": 0, "ruines": 0, "cumul": 0.0, "rates": 0, "trades": [], **e.get("comptes", {}).get(k, {})} for k in JOUEURS}
        s.places = {k: {} for k in JOUEURS}
        s.echos, s.ordres, s.jetons = {}, [], {}                  # essais d'apprentissage ; ordres en route ; jetons suivis
        s.porte = {bytes.fromhex(k): v for k, v in e.get("porte", {}).items()}      # portefeuilles : [jetons joués, gagnants, gain]
        s.crea = {bytes.fromhex(k): v for k, v in e.get("crea", {}).items()}
        s.ex, s.modele, s.journal = [], e.get("modele"), e.get("journal", [])
        s.vus, s.morts, s.monte, s.portes = (e.get(k, v) for k, v in (("vus", 0), ("morts", 0), ("monte", 0), ("portes", [0, 0, 0, 0, 0])))
        s.debut, s.solusd, s.retards, s.trous, s.fini, s.recent = e.get("debut", s.now), e.get("solusd", 60.0), deque(maxlen=500), 0, False, deque(maxlen=400)
        s.trou = 0.0                                              # dernier moment où le flux a été coupé

    def noter(s, x):
        s.journal = (s.journal + [f"{quand(s.now)} : {x}"])[-60:]
        print(s.journal[-1], flush=True)

    # --- Ce qui arrive de la blockchain
    def recevoir(s, e, slot, now):
        s.now = now
        if e["g"] == "creation":
            if abs(e["vs"] - 30) > .01 or e["m"] in s.jetons or now - e["t"] > 60:        # seulement les jetons classiques, payés en SOL
                return
            s.jetons[e["m"]] = Jeton(e, now)
            s.vus += 1
            s.crea[e["createur"]] = s.crea.get(e["createur"], 0) + 1
            return
        s.retards.append(now - e["t"])
        j = s.jetons.get(e["m"])
        if j is None or not e["vs"]:
            return
        avant = j.det
        j.trade(e, slot, now)
        if avant < ENTREE <= j.det and now - j.t0 <= AGE_MAX and j.rempli() < .9:
            for k in PLACES:
                s.demander(k, j, "detenteurs", None, now)
        for P in (*s.places.values(), s.echos.get(j.m, {})):
            for k, p in list(P.items()):
                if p.j is j:
                    s.regarder(p, now)

    def retard(s):
        return statistics.median(s.retards) if s.retards else 3.0

    def regarder(s, p, now):
        if p.ordre is None:
            r = p.decider(now)
            if r:
                p.ordre = (now + DELAI + max(0.0, s.retard()), *r)
        elif p.ordre[0] <= now:
            s.executer(p, now)

    def executer(s, p, now):
        _, part, raison = p.ordre
        p.ordre = None
        n = p.jet * part
        p.recu += max(0.0, p.j.vendre(n) - TX)
        p.jet -= n
        if part < 1:
            p.moitie = True
            return
        p.raison = raison
        if p.qui == "echo":
            del s.echos[p.j.m][p.x[-1], p.regle]
            s.apprendre(p, now)
            return
        c, g = s.comptes[p.qui], (p.recu - p.sol) * s.solusd
        del s.places[p.qui][p.j.m]
        c["solde"] += p.recu * s.solusd
        c["cumul"] += g; c["nb"] += 1; c["gagnants"] += g > 0
        c["trades"] = (c["trades"] + [{"sym": p.j.sym, "m": b58(p.j.m), "t": now, "tenu": now - p.t, "gain": g, "mise": p.sol * s.solusd, "raison": raison}])[-300:]
        if s.total(p.qui) < 5 and not s.places[p.qui]:
            c["ruines"] += 1; c["solde"] = DEPART
            s.noter(f"{JOUEURS[p.qui]} est ruiné. Il repart avec {DEPART:.0f} $ (fois n° {c['ruines']}).")

    # --- Mesures
    def malins(s, j):
        return sum(1 for w in {x[3] for x in j.L if x[2]} if (v := s.porte.get(w)) and v[0] >= 4 and v[1] >= .6 * v[0] and v[2] > 0)

    def mesures(s, j, now):
        R = [x for x in j.L if now - x[0] <= 30]
        av = [x for x in j.L if 30 < now - x[0] <= 60]
        A = [x for x in R if x[2]]
        va, vv = sum(x[1] for x in A), sum(x[1] for x in R if not x[2])
        d = j.qui.get(j.createur, [0, 0, 0])
        gros = sorted((w[2] for w in j.qui.values()), reverse=True)[:10]
        p = j.prix
        hausse = p / s.prix_avant(j, now - 30) - 1
        return [math.log1p(len(j.qui)), math.log1p(len(A)), vv / max(1e-9, va + vv), math.log1p(max(0, j.vs - 30)), j.rempli(), max(-1, min(3, hausse)), 1 - p / j.sommet, d[2] / SUPPLY, float(d[1] > 0), j.bundle,
                sum(gros) / SUPPLY, math.log1p(s.malins(j)), math.log1p(s.crea.get(j.createur, 1) - 1), math.log1p(va) - math.log1p(sum(x[1] for x in av if x[2])), math.log1p(va / max(1, len(A))), math.log(max(1, now - j.t0)), math.log(p * 1e6)]

    @staticmethod
    def prix_avant(j, t):
        """Prix d'il y a 30 secondes, reconstruit en annulant les échanges récents."""
        vs, k = j.vs, j.vs * j.vj
        for x in reversed(j.L):
            if x[0] <= t:
                break
            vs += -x[1] if x[2] else x[1]
        vs = max(28.0, vs)
        return vs * vs / k

    def quatre_portes(s, j, x):
        """Les quatre portes du post. Renvoie combien sont passées."""
        if x[7] > .05 or x[8]:
            return 0                                              # 1 : le créateur garde trop ou a déjà vendu
        if x[9] > .20:
            return 1                                              # 2 : achats groupés au lancement
        mur = sum(1 for w in s.porte.values() if w[0] >= 4 and w[1] >= .6 * w[0] and w[2] > 0) if not s.recent else s.recent[-1]
        gros = len({y[3] for y in j.L if y[2] and y[1] >= .5}) if mur < 100 else s.malins(j)
        if gros < 3:
            return 2                                              # 3 : au moins trois gros ou bons portefeuilles
        R = [y for y in j.L if s.now - y[0] <= 30]
        av = [y for y in j.L if 30 < s.now - y[0] <= 120]
        v, a = sum(y[1] for y in R), sum(y[1] for y in av) / 3
        return 4 if v >= 5 and v >= 3 * a else 3                  # 4 : volume multiplié par trois

    # --- Argent
    def total(s, k):
        return s.comptes[k]["solde"] + sum((p.recu + p.j.vendre(p.jet)) * s.solusd for p in s.places[k].values())

    def demander(s, k, j, regle, x, now):
        if s.fini or j.m in s.places[k] or any(o[1] == k and o[2] is j for o in s.ordres) or len(s.places[k]) + sum(o[1] == k for o in s.ordres) >= PLACES.get(k, OUVERTS) or any(t["m"] == b58(j.m) for t in s.comptes[k]["trades"][-50:]):
            return False
        s.ordres.append((now + DELAI + max(0.0, s.retard()), k, j, regle, x, j.prix))
        return True

    def acheter(s, k, j, regle, x, vu, now):
        c = s.comptes[k]
        if j.prix > vu * (1 + GLISSE) or j.rempli() >= .95:
            c["rates"] += 1; c["solde"] -= TX * s.solusd; c["cumul"] -= TX * s.solusd
            return
        mise = min(c["solde"], PLAFOND, max(5.0, s.total(k) * PART))
        if mise < 3:
            return
        s.places[k][j.m] = Place(j, k, regle, mise / s.solusd, now, x)
        c["solde"] -= mise

    # --- Chaque seconde
    def tic(s, now):
        s.now = now
        for o in [o for o in s.ordres if o[0] <= now]:
            s.ordres.remove(o)
            if o[1] == "echo":
                for r in SORTIES:
                    if o[2].prix <= o[5] * (1 + GLISSE) and o[2].rempli() < .95:
                        s.echos.setdefault(o[2].m, {})[o[4][-1], r] = Place(o[2], "echo", r, 10 / s.solusd, now, o[4])
            else:
                s.acheter(*o[1:], now)
        for P in (*s.places.values(), *list(s.echos.values())):
            for p in list(P.values()):
                s.regarder(p, now)
        for m, j in list(s.jetons.items()):
            age = now - j.t0
            if j.pas < len(AGES) and age >= AGES[j.pas]:
                j.pas += 1
                if len(j.qui) >= 10 and now - j.t < 20 and j.rempli() < .9:
                    x = s.mesures(j, now)
                    s.observer(j, x, now)
            if (now - j.t > 420 or age > 3000) and not any(m in P for P in s.places.values()) and not s.echos.get(m) and not any(o[2] is j for o in s.ordres):
                s.enterrer(j)
            elif 20 <= age <= 600 and now - j.t < 5 and len(j.qui) >= 10 and int(now) % 3 == 0:
                s.copier(j, now)

    def copier(s, j, now):
        if j.m in s.places["copie"] or j.rempli() >= .9:
            return
        x = s.mesures(j, now)
        n = s.quatre_portes(j, x)
        if n == 4 and s.demander("copie", j, "post", x, now):
            s.portes[4] += 1
            H = [h for h in s.jetons.values() if h is not j and 20 <= now - h.t0 <= 600 and len(h.qui) >= 10 and now - h.t < 20 and h.rempli() < .9]
            if H:
                s.demander("hasard", h := random.choice(H), "post", s.mesures(h, now), now)

    def observer(s, j, x, now):
        """À 30 s, 1, 2 et 5 minutes : il note ce qu'il voit, essaie sans argent, et achète si son modèle a fait ses preuves."""
        if j.pas == 1:
            s.portes[min(3, s.quatre_portes(j, x))] += 1
        s.ordres.append((now + DELAI + max(0.0, s.retard()), "echo", j, "", x + [now], j.prix))
        M = s.modele
        if M and M["ok"]:
            y = float(np.dot((np.clip((np.array(x) - M["mu"]) / M["sd"], -4, 4)), M["w"]) + M["b"])
            if y >= M["seuil"]:
                s.demander("nous", j, M["regle"], x, now)

    def enterrer(s, j):
        """Le jeton est fini : chaque portefeuille reçoit sa note, et c'est ainsi qu'il repère les bons."""
        del s.jetons[j.m]
        s.echos.pop(j.m, None)
        s.morts += 1
        s.monte += j.rempli() >= .97
        for w, (a, r, n) in j.qui.items():
            if a < .02 or w == j.createur:
                continue
            g = r + (j.vendre(n) if n > 0 else 0) - a
            v = s.porte.setdefault(w, [0, 0, 0.0])
            v[0] += 1; v[1] += g > 0; v[2] = round(v[2] + g, 4)

    # --- Apprentissage
    def apprendre(s, p, now):
        if s.trou > p.t:                                          # le flux a été coupé pendant l'essai : résultat douteux
            return
        s.ex.append([*p.x, list(SORTIES).index(p.regle), max(-1.0, min(5.0, p.recu / p.sol - 1))])

    def entrainer(s):
        """Il apprend sur les 70 % les plus anciens et se vérifie sur les 30 % les plus récents, qu'il n'a pas utilisés."""
        n = len(NOMS)
        E = np.array(s.ex[-24000:], float)
        if len(E) < 900:
            return
        best = None
        for k, r in enumerate(SORTIES):
            Z = E[E[:, -2] == k]
            Z = Z[np.argsort(Z[:, n])]
            if len(Z) < 300:
                continue
            c = np.quantile(Z[:, n], .7)
            A, V = Z[Z[:, n] < c - 1800 * (c - Z[0, n] > 9000)], Z[Z[:, n] >= c]
            mu, sd = A[:, :n].mean(0), A[:, :n].std(0) + 1e-6
            f = lambda Q: np.clip((Q[:, :n] - mu) / sd, -4, 4)
            X, y = f(A), np.minimum(A[:, -1], 2)
            w = np.linalg.solve(X.T @ X + 30 * np.eye(n), X.T @ (y - y.mean()))
            s1 = X @ w + y.mean()
            seuil = max((np.quantile(s1, q) for q in (.5, .7, .8, .9, .95)), key=lambda q: (lambda z: z.mean() / (z.std() + .1) * math.sqrt(len(z)))(y[s1 >= q]))
            g = V[f(V) @ w + y.mean() >= seuil][:, -1]
            tout = V[:, -1]
            sol = float(g.mean() / (g.std() + .05) * math.sqrt(len(g))) if len(g) > 1 else -9
            m = {"regle": r, "mu": mu.tolist(), "sd": sd.tolist(), "w": w.tolist(), "b": float(y.mean()), "seuil": float(seuil), "n": len(g), "gain": float(g.mean()) if len(g) else 0.0, "gagnants": float((g > 0).mean()) if len(g) else 0.0,
                 "tous": float(tout.mean()), "appris": len(A), "verif": len(V), "sur": sol, "ok": len(g) >= 30 and sol >= 2, "t": s.now}
            if best is None or m["sur"] > best["sur"]:
                best = m
        if best:
            av = bool(s.modele and s.modele["ok"])
            s.modele = best
            if best["ok"] != av:
                s.noter(f"Notre bot {'commence à acheter' if best['ok'] else 'arrête d’acheter'} : sur les jetons qu'il n'avait pas étudiés, son choix donne {best['gain'] * 100:+.1f} % par trade en {best['n']} essais.")

    def entretien(s):
        if len(s.porte) > 60000:
            s.porte = dict(sorted(s.porte.items(), key=lambda x: -(x[1][0] + 5 * (x[1][1] >= .6 * x[1][0]) * (x[1][0] >= 3)))[:30000])
        s.crea = dict(sorted(s.crea.items(), key=lambda x: -x[1])[:20000])
        s.recent.append(sum(1 for w in s.porte.values() if w[0] >= 4 and w[1] >= .6 * w[0] and w[2] > 0))

    def tout_vendre(s, raison):
        s.fini = True
        for P in s.places.values():
            for p in list(P.values()):
                p.ordre = (0, 1, raison)
                s.executer(p, s.now)

    # --- Pages
    def etat(s):
        bons = {k.hex(): v for k, v in sorted(s.porte.items(), key=lambda x: -(x[1][0]))[:15000] if v[0] >= 2}
        return {"comptes": s.comptes, "porte": bons, "crea": {k.hex(): v for k, v in s.crea.items() if v > 1}, "modele": s.modele, "journal": s.journal, "vus": s.vus, "morts": s.morts, "monte": s.monte, "portes": s.portes, "debut": s.debut, "solusd": s.solusd}

    def page(s):
        d = lambda x: f"{'🟢' if x > 0 else '🔴' if x < 0 else '⚪'} **{x:+.2f} $**"
        O = ["# Pump.fun, argent fictif", "", f"Départ : {DEPART:.0f} $ chacun, le {quand(s.debut)}. Mis à jour à {quand(s.now, '%H:%M')}.", "", "| Joueur | Solde | Gain total | ✅ Gagnants | ❌ Perdants | Ruiné |", "|---|---|---|---|---|---|"]
        for k, n in JOUEURS.items():
            c = s.comptes[k]
            g = c["cumul"] + sum((p.recu + p.j.vendre(p.jet) - p.sol) * s.solusd for p in s.places[k].values())
            O.append(f"| **{n}** | **{s.total(k):.2f} $** | {d(g)} | {c['gagnants']} | {c['nb'] - c['gagnants']} | {c['ruines']} fois |")
        M, e = s.modele, len(s.ex) // len(SORTIES)
        O += ["", "## Où en est notre bot", ""]
        if not M:
            O.append(f"Il observe sans acheter : {e} essais notés, il en faut 300 pour commencer à juger.")
        elif M["ok"]:
            O.append(f"**Il achète.** Sur les jetons récents qu'il n'avait pas étudiés, son choix donne **{M['gain'] * 100:+.1f} % par trade** en {M['n']} essais, {M['gagnants'] * 100:.0f} % gagnants. Acheter tout donnerait {M['tous'] * 100:+.1f} %.")
        else:
            O.append(f"**Il n'achète pas encore.** Sur les jetons récents qu'il n'avait pas étudiés, son meilleur choix donne {M['gain'] * 100:+.1f} % par trade en {M['n']} essais : pas assez solide. Acheter tout donnerait {M['tous'] * 100:+.1f} %. {e} essais notés.")
        V = [(k, p) for k in JOUEURS for p in s.places[k].values()]
        O += ["", "## Trades ouverts", ""]
        O += ["| Joueur | Jeton | Misé | PNL |", "|---|---|---|---|"] + [f"| {JOUEURS[k]} | {s.propre(p.j.sym)}{f" ({p.j.det} détenteurs)" if k in PLACES else ""} | {p.sol * s.solusd:.0f} $ | {d((p.recu + p.j.vendre(p.jet) - p.sol) * s.solusd)} |" for k, p in V] if V else ["Aucun."]
        T = sorted((({**t, "k": k}) for k in JOUEURS for t in s.comptes[k]["trades"]), key=lambda t: -t["t"])[:20]
        if T:
            O += ["", "## Derniers trades fermés", "", "| Heure | Joueur | Jeton | PNL | Tenu | Pourquoi |", "|---|---|---|---|---|---|"]
            O += [f"| {quand(t['t'], '%H:%M')} | {JOUEURS[t['k']]} | {s.propre(t['sym'])} | {d(t['gain'])} ({t['gain'] / t['mise'] * 100:+.0f} %) | {t['tenu'] / 60:.1f} min | {t['raison']} |" for t in T]
        O += ["", f"{s.vus} lancements vus. {s.monte} jetons sur {s.morts} terminés ont rempli leur courbe ({s.monte / max(1, s.morts) * 100:.1f} %).", "", "[Détails](details.md)"]
        return "\n".join(O) + "\n"

    @staticmethod
    def propre(x):
        """Les noms viennent d'inconnus : on n'affiche que des lettres et des chiffres."""
        return "".join(c for c in x if c.isalnum() or c in " -")[:12] or "?"

    def details(s, flux=None):
        O = ["# Détails", "", "## Comment c'est compté", "", f"- Vrais échanges de Pump.fun, lus sur la blockchain avec environ {s.retard():.1f} s de retard.", f"- Chaque ordre part {DELAI} s après la décision, plus ce retard. Si le prix a pris plus de {GLISSE * 100:.0f} % entre-temps, l'achat échoue.",
             f"- Frais de Pump.fun : environ 1,25 % à l'achat et à la vente, plus {TX} SOL de réseau par ordre.", "- Mise : 10 % du solde, 50 $ au maximum pour ne pas bouger le prix, 5 trades ouverts au maximum (10 pour ta règle).", f"- Ta règle : achat quand un jeton lancé depuis {AGE_MAX // 60} minutes au plus atteint {ENTREE} détenteurs, vente à {SORTIE}. S'il n'y arrive jamais, vente après 7 minutes sans aucun échange, après 45 minutes, ou juste avant qu'il quitte Pump.fun.", "- Un jeton est revendu avant de quitter Pump.fun pour PumpSwap : les très gros gains d'après ne sont pas comptés.", "- Tout est revendu à chaque changement de session, environ toutes les 5 heures.", ""]
        a, b, c, e, f = s.portes
        O += ["## Les quatre portes du post", "", "Jetons avec au moins 10 acheteurs après 30 secondes, et la porte qui les arrête.", "", "| Porte | Éliminés |", "|---|---|", f"| 1. Créateur qui garde trop ou qui a vendu | {a} |", f"| 2. Achats groupés au lancement | {b} |", f"| 3. Pas assez de gros ou de bons portefeuilles | {c} |", f"| 4. Volume qui n'accélère pas | {e} |", f"| **Achats demandés** | {f} |", "",
              f"{s.recent[-1] if s.recent else 0} bons portefeuilles repérés sur {len(s.porte)} suivis.", "", "## Pourquoi les trades se ferment", "", "| Joueur | Raison | Nombre | Résultat |", "|---|---|---|---|"]
        for k in JOUEURS:
            R = {}
            for t in s.comptes[k]["trades"]:
                r = R.setdefault(t["raison"], [0, 0.0]); r[0] += 1; r[1] += t["gain"]
            O += [f"| {JOUEURS[k]} | {r} | {n} | {g:+.2f} $ |" for r, (n, g) in sorted(R.items(), key=lambda x: x[1][1])]
            O.append(f"| {JOUEURS[k]} | achat raté, prix parti trop vite | {s.comptes[k]['rates']} | -{s.comptes[k]['rates'] * TX * s.solusd:.2f} $ |")
        if s.modele:
            M = s.modele
            O += ["", "## Ce que notre bot a appris", "", f"Appris sur {M['appris']} essais, vérifié sur {M['verif']} plus récents. Sortie choisie : {M['regle']}.", "", "| Mesure | Effet |", "|---|---|"] + [f"| {n} | {'📈' if w > 0 else '📉'} {w * 100:+.1f} |" for n, w in sorted(zip(NOMS, M["w"]), key=lambda x: -abs(x[1]))[:10]]
        if s.ex:
            E = np.array(s.ex[-24000:])
            O += ["", "## Et si on achetait tout ?", "", "| Sortie | Essais | Gagnants | Moyenne |", "|---|---|---|---|"] + [f"| {r} | {len(q)} | {(q > 0).mean() * 100:.0f} % | {q.mean() * 100:+.1f} % |" for i, r in enumerate(SORTIES) if len(q := E[E[:, -2] == i][:, -1])]
        O += ["", "## Journal", ""] + ["- " + x for x in s.journal[::-1]] + ["", f"Technique : {s.trous} coupures du flux. " + (", ".join(f"{k.split('/')[2]} {v}" for k, v in flux.etat.items()) if flux else "")]
        return "\n".join(O) + "\n"


def lire_sol():
    with urllib.request.urlopen("https://data-api.binance.vision/api/v3/ticker/price?symbol=SOLUSDT", timeout=10) as r:
        return float(json.load(r)["price"])


def sauver(b, flux, tout):
    DOSSIER.mkdir(exist_ok=True)
    (DOSSIER / "README.md").write_text(b.page(), encoding="utf-8")
    (DOSSIER / "details.md").write_text(b.details(flux), encoding="utf-8")
    if tout:
        (DOSSIER / "etat.json").write_text(json.dumps(b.etat(), default=float), encoding="utf-8")
        np.savez_compressed(DOSSIER / "essais.npz", ex=np.array(b.ex[-24000:], dtype=np.float64))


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
    f = DOSSIER / "etat.json"
    b = Bot(json.loads(f.read_text(encoding="utf-8")) if f.exists() else None)
    if (DOSSIER / "essais.npz").exists():
        b.ex = np.load(DOSSIER / "essais.npz")["ex"].tolist()
    fin = time.time() + min(float(os.environ.get("HEURES") or 4.8), 5) * 3600
    stop = asyncio.Event()
    for x in (signal.SIGINT, signal.SIGTERM):
        asyncio.get_running_loop().add_signal_handler(x, stop.set)
    flux = Flux(b.recevoir)
    taches = [asyncio.create_task(flux.noeud(n)) for n in __import__("flux").NOEUDS]
    page = time.time() - 480                       # première page après 2 minutes
    gros, prix, appr, envoi = time.time(), 0, time.time(), None
    while time.time() < fin and not stop.is_set():
        now = time.time()
        try:
            if flux.dernier and now - flux.dernier > 8:
                if b.trou < flux.dernier:
                    b.trous += 1
                b.trou = now
            b.tic(now)
            if fin - now < 900:
                b.fini = True                      # plus d'achat avant le relais
            if now - prix > 300:
                prix = now
                b.solusd = await asyncio.to_thread(lire_sol)
                b.entretien()
            if now - appr > 600:
                appr = now
                b.entrainer()
            if now - page > 600 and (envoi is None or envoi.done()):
                page = now
                tout = now - gros > 2400
                gros = now if tout else gros
                sauver(b, flux, tout)
                envoi = asyncio.create_task(asyncio.to_thread(publier))
        except Exception as e:
            import traceback
            b.noter(f"erreur technique {type(e).__name__} {str(e)[:80]}")
            traceback.print_exc()
        await asyncio.sleep(max(.05, 1 - (time.time() - now)))
    b.tout_vendre("changement de session")
    for t in taches:
        t.cancel()
    if envoi:
        await envoi
    b.entrainer()
    sauver(b, flux, True)
    publier()


if __name__ == "__main__":
    asyncio.run(main())
