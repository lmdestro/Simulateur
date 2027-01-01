"""Le bot : il suit les idées qui ont réussi toutes les épreuves. Argent fictif, vrais prix, sans levier, frais d'OKX."""
import datetime as dt, json, os, signal, statistics, subprocess, time
from pathlib import Path
from zoneinfo import ZoneInfo
import numpy as np
import donnees, examen, idees, mur
from examen import FRAIS, GLISSE, FINANCEMENT

ICI = Path(__file__).parent
DOSSIER, CAPITAL, RETARD = ICI / "arene", 1000.0, 600
IDEES = idees.IDEES
DIRECT = 2000
BXL = ZoneInfo("Europe/Brussels")


def quand(t, jour=True):
    return dt.datetime.fromtimestamp(t, BXL).strftime("%d/%m %H:%M" if jour else "%H:%M")


def dollars(x):
    return f"{'🟢' if x > 0 else '🔴' if x < 0 else '⚪'} **{x:+.2f} $**"


def prix(p):
    return f"{p:,.2f}".replace(",", " ") if p >= 10 else f"{p:.5f}"


class Bot:
    def __init__(s, etat=None, horloge=time.time):
        e = etat or {}
        s.horloge = horloge
        s.libre = e.get("solde", CAPITAL)                     # solde réalisé : les positions ouvertes n'y touchent pas
        s.epreuves, s.trades, s.faux = e.get("epreuves", {}), e.get("trades", []), e.get("faux", {})
        s.positions, s.suivis = e.get("positions", {}), e.get("suivis", {})
        s.pauses, s.ecarts, s.refus = e.get("pauses", {}), e.get("ecarts", {}), e.get("refus", [])
        s.sommet, s.base, s.stop = e.get("sommet", CAPITAL), e.get("base", {}), e.get("stop", False)
        s.heure, s.vu, s.journal = e.get("heure", 0), e.get("vu", 0), e.get("journal", [])
        s.debut, s.cote, s.erreurs, s.pannes = e.get("debut", int(horloge())), e.get("cote", {}), 0, []
        s.D = None

    def etat(s):
        return {"solde": s.libre, "epreuves": s.epreuves, "trades": s.trades, "faux": s.faux, "positions": s.positions, "suivis": s.suivis, "pauses": s.pauses,
                "ecarts": s.ecarts, "refus": s.refus[-60:], "sommet": s.sommet, "base": s.base, "stop": s.stop, "heure": s.heure, "vu": s.vu, "journal": s.journal[-80:], "debut": s.debut, "cote": s.cote}

    def noter(s, x):
        s.journal.append(f"{quand(s.horloge())} : {x}")
        print(s.journal[-1], flush=True)

    # --- Épreuves
    def charger(s):
        """Huit ans s'il reste une idée à juger, sinon les derniers mois suffisent pour les signaux."""
        X, t = donnees.histoire(None if set(IDEES) - set(s.epreuves) else DIRECT)
        s.D = idees.Prix(X, t, donnees.COINS)

    def examiner(s):
        """Chaque idée passe une seule fois. L'examen caché n'est jamais rejoué, même si l'idée l'a raté de peu."""
        for nom, i in IDEES.items():
            if nom in s.epreuves:
                continue
            z = examen.recherche(s.D, i)
            e = {"recherche": z, "cache": None, "statut": "enterrée", "raison": z["refus"], "t": int(s.horloge())}
            if not z["refus"]:
                e["cache"] = examen.cache(s.D, i)
                e["raison"] = e["cache"]["refus"]
                e["statut"] = "en attente" if e["cache"].get("attente") else "enterrée" if e["raison"] else "admise"
            s.epreuves[nom] = e
            s.noter(f"{nom} : {e['statut']}" + (f", {e['raison']}." if e["raison"] else ", elle a réussi toutes les épreuves."))

    def admises(s):
        return [n for n, e in s.epreuves.items() if e["statut"] in ("admise", "en attente") and n in IDEES]

    # --- Argent
    def pnl(s, p, px):
        paie = int(s.horloge() // 28800 - p["t"] // 28800)
        return p["montant"] * ((px / p["entree"] - 1) * p["sens"] - 2 * FRAIS - GLISSE - FINANCEMENT * max(0, paie))

    def total(s):
        return s.libre + sum(s.pnl(p, s.cote.get(p["coin"], p["entree"])) for p in s.positions.values())

    def bases(s):
        d = dt.datetime.fromtimestamp(s.horloge(), dt.timezone.utc)
        for k, v in (("jour", d.strftime("%Y-%m-%d")), ("semaine", d.strftime("%G-%V"))):
            if s.base.get(k, [None])[0] != v:
                s.base[k] = [v, s.total()]

    def fermer(s, table, nom, px, t, raison):
        p = table.pop(nom)
        paie = max(0, int(t // 28800 - p["t"] // 28800))
        g = p["montant"] * ((px / p["entree"] - 1) * p["sens"] - 2 * FRAIS - GLISSE - FINANCEMENT * paie)
        if table is s.suivis:
            f = s.faux.setdefault(nom, {"n": 0, "gagnants": 0, "gain": 0.0})
            f["n"] += 1; f["gagnants"] += g > 0; f["gain"] += g
            return
        s.libre += g
        s.trades.append({"idee": nom, "coin": p["coin"], "sens": p["sens"], "entree": p["entree"], "sortie": px, "montant": p["montant"], "gain": g, "t0": p["t"], "t": t, "raison": raison})
        s.sommet = max(s.sommet, s.libre)
        s.noter(f"{p['coin']} fermé ({raison}), {g:+.2f} $. Idée : {nom}.")
        m = [x for x in s.trades if x["idee"] == nom]
        if len(m) % 20 == 0 and sum(x["gain"] > 0 for x in m[-20:]) < 10 and sum(x["gain"] for x in m[-20:]) < 0:
            s.pauses[nom] = t
            s.noter(f"{nom} mise en pause : ses 20 derniers trades déçoivent.")
        if s.libre <= s.sommet * (1 - mur.CHUTE) and not s.stop:
            s.stop = True
            s.noter("Arrêt d'urgence : 5 % perdus depuis le sommet. Plus aucun nouveau trade.")

    def surveiller(s):
        """Stops et fins de trade, minute par minute, y compris celles passées pendant une coupure."""
        t = s.horloge()
        fin = int(t) // 60 * 60
        ouverts = [*s.positions.values(), *s.suivis.values()]
        if fin <= s.vu:
            return
        for c in {p["coin"] for p in ouverts}:
            deb = max(s.vu, min(int(p["t"]) // 60 * 60 + 60 for p in ouverts if p["coin"] == c))
            if deb >= fin:
                continue
            for m in donnees.bougies(c, deb, fin, "1m", 60):
                tm, o, h, b, k = m[0] / 1000, *m[1:5]
                s.cote[c] = k
                for table in (s.positions, s.suivis):
                    for nom, p in list(table.items()):
                        if p["coin"] != c or tm < p["t"]:
                            continue
                        if tm >= p["fin"]:
                            s.fermer(table, nom, o, tm, "durée prévue atteinte")
                        elif (b <= p["stop"]) if p["sens"] > 0 else (h >= p["stop"]):
                            s.fermer(table, nom, (min if p["sens"] > 0 else max)(p["stop"], o), tm, "stop")
        s.vu = fin

    # --- Décisions
    def analyser(s):
        """Une fois par heure, à la clôture des bougies."""
        h = int(s.horloge()) // 3600 * 3600
        if h <= s.heure or s.horloge() - h < 4:
            return
        D = s.D
        manque = int(D.t[-1]) + 3600
        if manque < h:
            X, t = donnees.grille([donnees.bougies(c, manque, h) for c in D.coins], manque, h)
            if np.isnan(X).any():                            # la bougie n'est pas encore publiée : on réessaie au prochain tour
                if s.horloge() - h < 120:
                    return
                X = np.where(np.isnan(X), np.r_["1", D.X[:, 3, -1:].repeat(4, 1), np.zeros((len(D.coins), 1))][:, :, None], X)
            X, t = np.concatenate([D.X, X], axis=2)[:, :, -DIRECT:], np.r_[D.t, t][-DIRECT:]
            s.D = D = idees.Prix(X, t, D.coins)
        s.heure = h
        Q = {c: (float(q["bidPrice"]), float(q["askPrice"])) for c in D.coins for q in [donnees.lire(f"ticker/bookTicker?symbol={c}USDT")]}
        for c, (b, a) in Q.items():
            s.cote[c] = (a + b) / 2
            s.ecarts.setdefault(c, []).append((a - b) / b)
            s.ecarts[c] = s.ecarts[c][-168:]
        s.bases()
        tard = s.horloge() - h > RETARD
        for nom, i in IDEES.items():
            S, F = i["signal"](D)
            L = sorted((c for c in range(len(D.coins)) if S[c, -1]), key=lambda c: -F[c, -1])
            if not L:
                continue
            c, admise = L[0], nom in s.admises()
            s.proposer(nom, i, D.coins[c], int(S[c, -1]), float(D.atr[c, -1]), Q[D.coins[c]], admise, tard)

    def proposer(s, nom, i, coin, sens, atr, q, admise, tard):
        if nom in s.positions or nom in s.suivis:
            return
        t = s.horloge()
        e, d = q[1] if sens > 0 else q[0], min(i["stop"] * atr, .25)
        cout = examen.cout(0, 1)
        essai = s.epreuves[nom]["statut"] == "en attente"
        m = mur.taille(s.total(), d, cout) * (.5 if essai else 1)      # à l'essai : moitié moins de risque
        p = {"coin": coin, "sens": sens, "entree": e, "stop": e * (1 - sens * d), "t": t, "fin": s.heure + i["duree"] * 3600, "montant": m, "risque": m * (d + cout), "famille": i["famille"]}
        if tard:
            return
        r = "pas admise" if not admise else None
        if not r:
            E = s.ecarts[coin]
            r = ("idée en pause" if nom in s.pauses else "arrêt d'urgence : 5 % sous le sommet" if s.stop or (ICI / "STOP.flag").exists() else
                 mur.refuse(s.total(), s.sommet, s.total() - s.base["jour"][1], s.total() - s.base["semaine"][1], [(x["famille"], x["montant"], x["risque"]) for x in s.positions.values()],
                            i["famille"], m, p["risque"], (q[1] - q[0]) / q[0], max(statistics.median(E), 1e-4)))
        if r:
            s.suivis[nom] = p                                # suivi sans argent, pour savoir ce qu'il aurait donné
            if admise:
                s.refus.append({"t": t, "idee": nom, "coin": coin, "sens": sens, "raison": r})
            return
        s.positions[nom] = p
        s.noter(f"{coin} {'acheté' if sens > 0 else 'vendu'} à {prix(e)} $, position {m:.0f} $, perte maximale prévue {p['risque']:.2f} $. Idée : {nom}.")

    # --- Pages
    def page(s):
        A, T = s.admises(), s.trades
        g = sum(x["gain"] > 0 for x in T)
        O = [f"# Solde : {s.total():.2f} $", "", f"Départ : {CAPITAL:.0f} $ fictifs, le {quand(s.debut)}. Mis à jour à {quand(s.horloge(), False)}.", "", f"✅ Trades gagnants : **{g}** &nbsp; ❌ Trades perdants : **{len(T) - g}**", ""]
        if s.stop:
            O += ["🛑 **Arrêt d'urgence** : 5 % perdus depuis le sommet, il n'ouvre plus rien.", ""]
        O += ["## Trades ouverts", ""]
        if s.positions:
            O += ["| Trade | Entrée → actuel | Position | PNL | Se ferme au plus tard |", "|---|---|---|---|---|"]
            O += [f"| **{p['coin']}** {'Long' if p['sens'] > 0 else 'Short'} | {prix(p['entree'])} → {prix(s.cote.get(p['coin'], p['entree']))} | {p['montant']:.0f} $ | {dollars(s.pnl(p, s.cote.get(p['coin'], p['entree'])))} | {quand(p['fin'])} |" for p in s.positions.values()]
        else:
            O.append(f"Aucun. {len(A)} idée{'s guettent' if len(A) > 1 else ' guette'} sur {len(donnees.COINS)} cryptos." if A else "Aucun : pas encore d'idée assez solide pour jouer de l'argent, même fictif.")
        if T:
            O += ["", "## Derniers trades fermés", "", "| Quand | Trade | PNL | Pourquoi fermé |", "|---|---|---|---|"]
            O += [f"| {quand(x['t'])} | **{x['coin']}** {'Long' if x['sens'] > 0 else 'Short'} | {dollars(x['gain'])} | {x['raison']} |" for x in T[-10:][::-1]]
        O += ["", "## Idées qui jouent", ""]
        for n in A:
            z = s.epreuves[n]["cache"] or s.epreuves[n]["recherche"]
            O += [f"- {'⏸️' if n in s.pauses else '⏳' if s.epreuves[n]['statut'] == 'en attente' else '🏆'} **{IDEES[n]['quoi']}** {IDEES[n]['pourquoi']} " + (f"À l'essai, avec moitié moins de risque : bonne sur 7 ans ({s.epreuves[n]['recherche']['n']} trades), mais trop peu de cas récents pour l'examen caché." if s.epreuves[n]['statut'] == 'en attente' else f"Sur l'année cachée : {z['n']} trades, {z['gagnants'] * 100:.0f} % gagnants.")]
        O += ([] if A else ["Aucune pour l'instant."]) + ["", f"🪦 [Les {len(s.epreuves) - len(A)} idées refusées, et pourquoi](idees.md)"]
        return "\n".join(O) + "\n"

    def page_idees(s):
        O = ["# Les idées testées", "", "Chaque idée est jugée sur 8 ans de vrais prix, avec les frais d'OKX. La dernière année est cachée et ne s'ouvre qu'une fois. Une idée enterrée ne revient pas.", "", "« Suivi sans argent » : ce que donnent depuis le lancement les signaux qu'il n'a pas joués.", "", "| Idée | Verdict | Trades testés | Gagnants | Suivi sans argent |", "|---|---|---|---|---|"]
        for n, e in s.epreuves.items():
            i, z, f = IDEES.get(n), e["recherche"], s.faux.get(n)
            O.append(f"| {i['quoi'] if i else n} | {'🏆 admise' if e['statut'] == 'admise' else ('⏳ ' if e['statut'] == 'en attente' else '🪦 ') + str(e['raison'])} | {z['n']} | {z['gagnants'] * 100:.0f} % | " + (f"{f['n']} trades, {f['gain']:+.2f} $" if f else "rien encore") + " |")
        O += ["", "## Règles de sécurité", "", "- 0,5 % du solde risqué par trade, sans levier, 4 trades ouverts au maximum.", "- Deux idées de la même famille partagent la même limite.", "- Plus de nouveau trade après 1 % perdu dans la journée ou 2,5 % dans la semaine.", "- Arrêt complet à 5 % sous le sommet.", "- Une idée est mise en pause si ses 20 derniers trades déçoivent."]
        if s.refus:
            O += ["", "## Signaux refusés", "", "| Quand | Trade | Pourquoi |", "|---|---|---|"] + [f"| {quand(x['t'])} | {x['coin']} {'Long' if x['sens'] > 0 else 'Short'} ({x['idee']}) | {x['raison']} |" for x in s.refus[-20:][::-1]]
        return "\n".join(O + ["", "## Journal", ""] + ["- " + x for x in s.journal[-60:][::-1]] + ["", f"Technique : {s.erreurs} erreurs cette session. " + " ; ".join(s.pannes[-3:])]) + "\n"

    def sauver(s):
        DOSSIER.mkdir(exist_ok=True)
        for n, x in (("etat.json", json.dumps(s.etat(), default=float)), ("README.md", s.page()), ("idees.md", s.page_idees())):
            (DOSSIER / n).write_text(x, encoding="utf-8")


def publier():
    if os.environ.get("PUBLIER") != "1":
        return
    for cmd in (["add", str(DOSSIER)], ["commit", "-qm", "Résultats méthode"], ["pull", "-q", "--rebase"], ["push", "-q"]):
        r = subprocess.run(["git", *cmd], capture_output=True, text=True, timeout=90)
        if r.returncode:
            if cmd[0] == "pull":
                subprocess.run(["git", "rebase", "--abort"], capture_output=True)
            if cmd[0] in ("commit", "pull"):
                return


def veiller(absent, branche="barjot"):
    """Barjot tourne sur une autre machine. S'il n'a plus aucune session deux contrôles de suite, on le relance là où il en était."""
    if os.environ.get("PUBLIER") != "1":
        return 0
    depot = os.environ.get("GITHUB_REPOSITORY", "")
    g = lambda *a: subprocess.run(["gh", *a], capture_output=True, text=True, timeout=60)
    subprocess.run(["git", "fetch", "-q", "--depth=1", "origin", branche], capture_output=True, timeout=60)
    fin = subprocess.run(["git", "show", "FETCH_HEAD:fin.txt"], capture_output=True, text=True).stdout.strip()
    if not fin.isdigit() or time.time() >= int(fin):
        return 0
    r = g("api", f"repos/{depot}/actions/runs?branch={branche}&per_page=10", "--jq", '[.workflow_runs[]|select(.status!="completed")]|length')
    if r.returncode or r.stdout.strip() != "0":
        return 0
    if absent:
        g("workflow", "run", "simulateur.yml", "--repo", depot, "--ref", branche, "-f", "heures=4.8", "-f", "capital=1000", "-f", "relances=1", "-f", "remise_a_zero=false")
        print("Barjot relancé", flush=True)
        return 0
    return 1


def main():
    f = DOSSIER / "etat.json"
    b = Bot(json.loads(f.read_text(encoding="utf-8")) if f.exists() else None)
    fin = time.time() + min(float(os.environ.get("HEURES") or 4.8), 5) * 3600
    b.charger()
    b.examiner()
    b.bases()
    stop, sauve, garde, absent = [], 0, 0, 0
    for x in (signal.SIGINT, signal.SIGTERM):
        signal.signal(x, lambda *_: stop.append(1))
    while time.time() < fin and not stop:
        try:
            b.surveiller()
            b.analyser()
        except Exception as e:
            b.erreurs += 1
            b.pannes.append(f"{quand(time.time())} {type(e).__name__} {e}"[:160])
            print("erreur", b.pannes[-1], flush=True)
        try:
            if time.time() - sauve > 600:
                sauve = time.time()
                b.sauver()
                publier()
            if time.time() - garde > 1200:
                garde = time.time()
                absent = veiller(absent)
        except Exception as e:
            print("publication", type(e).__name__, e, flush=True)
        time.sleep(10)
    b.sauver()
    publier()


if __name__ == "__main__":
    main()
