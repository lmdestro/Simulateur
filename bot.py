"""Arène : cinq stratégies en concurrence sur les mêmes vrais prix, argent 100 % fictif."""
import csv
import json
import os
import signal
import statistics
import subprocess
import time
from pathlib import Path

from ia import IA
from marche import R, Marche, heure, nombre, pression
from strategies import Hasard, Repli, Selective, Strategie

DOSSIER = Path(os.environ.get("DOSSIER", "arene"))
HORIZONS = (5, 15, 30, 60)
COLONNES = ["date", "coin", "jeton", "danger", "indice", "part_achats", "hausse_5m", "volume_5m", "volume_1h",
            "liquidite", "age_min"] + [f"apres_{m}m" for m in HORIZONS]


def prix(x):
    """Prix lisible, même minuscule : 0.00001234 plutôt que 1.23e-05."""
    if x >= 1:
        return f"{x:.2f} $"
    n = f"{x:.12f}"
    k = len(n) - len(n[2:].lstrip("0"))
    return n[:k + 4] + " $"


class Observatoire:
    """Note tous les coins qui passent les filtres, achetés ou non, et ce que devient leur prix."""

    def __init__(self, marche):
        self.m, self.cours, self.finies, self.derniere = marche, [], [], {}

    def jetons(self):
        return [o["jeton"] for o in self.cours]

    def releve(self, candidats):
        t = self.m.horloge()
        for f in candidats:
            if f["danger"] in ("contrôle en attente", "contrôle impossible") or t - self.derniere.get(f["jeton"], 0) < 1800 or len(self.cours) >= 150:
                continue
            self.derniere[f["jeton"]] = t
            self.cours.append({"t": t, "paire": f["paire"], "prix": f["prix"], "date": time.strftime("%Y-%m-%d %H:%M", time.gmtime(t)),
                               "coin": f["nom"], "jeton": f["jeton"], "danger": f["danger"] or "", "indice": round(f["indice"]),
                               "part_achats": round(pression(f), 2), "hausse_5m": f["hausse"], "volume_5m": round(f["vol"]),
                               "volume_1h": round(f["vol_h1"]), "liquidite": round(f["liq"]), "age_min": round((t - f["cree"]) / 60)})
        for o in list(self.cours):
            f = self.m.fiches.get(o["paire"])
            for m in HORIZONS:
                if f"apres_{m}m" not in o and t - o["t"] >= m * 60:
                    if f and f["prix"] > 0:
                        o[f"apres_{m}m"] = -100.0 if f["liq"] < R["liquidite_morte"] else round((f["prix"] / o["prix"] - 1) * 100, 1)
                    elif o["jeton"] in self.m.ok and t - o["t"] >= m * 60 + R["absence_max_s"]:
                        o[f"apres_{m}m"] = -100.0
            if t - o["t"] >= 3600 + 2 * R["absence_max_s"] or f"apres_{HORIZONS[-1]}m" in o:
                self.cours.remove(o)
                self.finies.append(o)

    def sauver(self, tout=False):
        lignes = self.finies + ([o for o in self.cours if "apres_5m" in o] if tout else [])
        self.finies = []
        if lignes:
            chemin = DOSSIER / "observations.csv"
            neuf = not chemin.exists()
            with open(chemin, "a", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, COLONNES, extrasaction="ignore", restval="")
                if neuf:
                    w.writeheader()
                w.writerows(lignes)

    @staticmethod
    def bilan():
        chemin = DOSSIER / "observations.csv"
        if not chemin.exists():
            return []
        with open(chemin, encoding="utf-8") as f:
            obs = [o for o in csv.DictReader(f) if o["apres_30m"]]
        L = ["## Que deviennent les coins notés ?", "", f"{len(obs)} observations suivies au moins 30 minutes, achetées ou non. Avant frais.", ""]
        groupes = [("Indice 45 et plus", [o for o in obs if not o["danger"] and float(o["indice"]) >= 45]),
                   ("Indice sous 45", [o for o in obs if not o["danger"] and float(o["indice"]) < 45]),
                   ("Refusés par l'anti-arnaque", [o for o in obs if o["danger"]])]
        L += ["| Groupe | Coins | Variation médiane à 30 min | En hausse |", "|---|---|---|---|"]
        for nom, g in groupes:
            v = [float(o["apres_30m"]) for o in g]
            L.append(f"| {nom} | {len(v)} | " + (f"{statistics.median(v):+.1f} % | {sum(x > 0 for x in v) / len(v):.0%} |" if v else "- | - |"))
        return L + [""]


class Arene:
    def __init__(self, capital, marche=None, etat=None):
        self.m = marche or Marche()
        etat = etat or {"secondes": 0, "strategies": {}}
        self.secondes = etat["secondes"]
        self.s = [c(self.m, capital, etat["strategies"].get(c.nom)) for c in (Strategie, Selective, Repli, Hasard, IA)]
        self.s[3].modele = self.s[0]
        self.obs = Observatoire(self.m)

    def releve(self, perte_max=0.5):
        tenus = [p["jeton"] for s in self.s for p in s.e["positions"].values()]
        self.m.actualiser(tenus + self.obs.jetons())
        cand = self.m.candidats()
        self.obs.releve(cand)
        for s in self.s:
            s.releve(cand, perte_max)
        self.cand = cand

    def direct(self):
        b = self.s[4].bilan()
        print(f"{heure(self.m.horloge())}  SOLDE {b['total']:.2f} $  (libre {b['libre']:.2f} + coins {b['valeur']:.2f})  "
              f"en cours {b['en_cours']:+.2f} $", flush=True)

    def compte(self, en_cours):
        """La page simple, présentée comme un compte de courtier : celui de l'IA."""
        s = self.s[4]
        e, b, t = s.e, s.bilan(), self.m.horloge()
        diff = b["total"] - e["depart"]
        L = [f"# Solde : {b['total']:.2f} $", "",
             f"**{diff:+.2f} $ ({diff / e['depart'] * 100:+.1f} %)** depuis le départ à {e['depart']:.2f} $ fictifs. "
             f"{'Mis à jour à ' + heure(t)[:5] if en_cours else 'Session terminée'}.", "",
             "| | |", "|---|---|",
             f"| Argent libre | {b['libre']:.2f} $ |",
             f"| Valeur des coins détenus | {b['valeur']:.2f} $ |",
             f"| **Solde total** | **{b['total']:.2f} $** |",
             f"| Gains et pertes encaissés | {b['realise']:+.2f} $ |",
             f"| Gains et pertes en cours | {b['en_cours']:+.2f} $ |", "", "## Trades en cours", ""]
        if e["positions"]:
            L += ["| Coin | Payé | Vaut | Résultat | Gain estimé | Prix d'achat | Prix actuel |", "|---|---|---|---|---|---|---|"]
            for k, p in e["positions"].items():
                g = s.valeur(p) - p["base"]
                L.append(f"| [{p['nom']}](https://dexscreener.com/{R['chaine']}/{k}) | {p['base']:.2f} $ | {s.valeur(p):.2f} $ | "
                         f"{'🟢' if g > 0 else '🔴'} {g:+.2f} $ ({g / p['base'] * 100:+.0f} %) | {p.get('estime', 0):+g} % | {prix(p['entree'])} | {prix(p['prix'])} |")
        else:
            L.append("Aucun.")
        L += ["", "## Achats et ventes", "", "| Heure | | Coin | Montant | Résultat |", "|---|---|---|---|---|"]
        for o in e["operations"][-200:][::-1]:
            g = o["gain"]
            L.append(f"| {o['heure']} | {o['sorte'].capitalize()} | {o['coin']} | {o['montant']:+.2f} $ | "
                     + ("" if g is None else f"{'🟢' if g > 0 else '🔴'} {g:+.2f} $") + " |")
        return "\n".join(L + ["", "Frais et glissement déjà déduits partout.", "",
                              "[Analyse de chaque trade et règles de l'IA](carnet-ia.md)", "", "[Détails et comparaison avec les autres stratégies](details.md)"]) + "\n"

    def cloturer(self):
        for s in self.s:
            s.cloturer()

    def rapport(self, en_cours):
        hasard = self.s[3]
        L = ["# Arène memecoins (argent fictif)", "",
             f"{'Session en cours' if en_cours else 'Session terminée'}, {self.secondes / 3600:.1f} h simulées au total.", "",
             "| Stratégie | Capital | Résultat | Trades | Gagnants | Sans les 3 meilleurs |", "|---|---|---|---|---|---|"]
        for s in sorted(self.s, key=lambda s: -s.total()):
            tr = s.e["trades"]
            g = sorted((x["gain"] for x in tr), reverse=True)
            L.append(f"| **{s.nom}**{' (arrêtée)' if s.e['arret'] else ''} | {s.total():.2f} $ | {(s.total() / s.e['depart'] - 1) * 100:+.1f} % | {len(tr)} | "
                     f"{sum(x > 0 for x in g)} | {f'{sum(g[3:]):+.2f} $' if len(g) > 3 else '-'} |")
        n = min(len(s.e["trades"]) for s in self.s)
        L += ["", f"**{'Trop tôt pour conclure' if n < 200 else 'Assez de trades pour comparer'} : {n} trades pour la stratégie la moins active, 200 minimum.** "
              f"Une stratégie qui ne bat ni 0 % ni « {hasard.nom} » ne vaut rien.", ""]
        if not self.m.releves:
            L += ["⚠️ Aucun prix reçu cette session.", ""]
        L += self.obs.bilan()
        for s in self.s:
            L += [f"## {s.nom}", "", s.but, ""]
            if isinstance(s, IA):
                L += [f"Appels à l'IA cette session : {s.appels}, dont {s.echecs} ratés. [Son carnet de leçons](carnet-ia.md) : {len(s.e['carnets'])} version(s).", ""]
            if s.e["positions"]:
                L += ["| En portefeuille | Mise | Variation |", "|---|---|---|"]
                L += [f"| [{p['nom']}](https://dexscreener.com/{R['chaine']}/{k}) | {p['mise']:.2f} $ | {(p['prix'] / p['entree'] - 1) * 100:+.1f} % |" for k, p in s.e["positions"].items()] + [""]
            if s.e["trades"]:
                L += ["| Vendu | Gain | % | Raison | Durée |", "|---|---|---|---|---|"]
                L += [f"| {x['coin']} | {x['gain']:+.2f} $ | {x['pct']:+.1f} | {x['raison']} | {x['minutes']} min |" for x in s.e["trades"][-10:][::-1]] + [""]
        L += [f"Relevés : {self.m.releves}, erreurs réseau : {self.m.erreurs}. Refus fréquents : "
              + (", ".join(k for k, _ in sorted(self.m.refus.items(), key=lambda kv: -kv[1])[:6]) or "aucun") + ".", "",
              f"Hypothèses : {R['frais']:.0%} de frais + {R['frais_fixes']:.2f} $ par ordre, glissement selon la liquidité, exécution au relevé suivant."]
        return "\n".join(L) + "\n"

    def sauver(self, en_cours=False):
        DOSSIER.mkdir(parents=True, exist_ok=True)
        self.obs.sauver(tout=not en_cours)
        (DOSSIER / "etat.json").write_text(json.dumps({"secondes": self.secondes, "strategies": {s.nom: s.e for s in self.s}}), encoding="utf-8")
        (DOSSIER / "README.md").write_text(self.compte(en_cours), encoding="utf-8")
        (DOSSIER / "details.md").write_text(self.rapport(en_cours), encoding="utf-8")
        (DOSSIER / "carnet-ia.md").write_text(self.s[4].carnet_md(), encoding="utf-8")
        with open(DOSSIER / "trades.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, ["date", "strategie", "coin", "indice", "mise", "gain", "pct", "max_pct", "raison", "minutes", "paire"], extrasaction="ignore")
            w.writeheader()
            w.writerows(sorted((x for s in self.s for x in s.e["trades"]), key=lambda x: x["date"]))


def publier():
    """Enregistre les résultats dans le dépôt (seulement sur GitHub)."""
    if os.environ.get("PUBLIER") != "1":
        return
    for cmd in (["add", str(DOSSIER)], ["commit", "-qm", "Résultats de l'arène"], ["pull", "-q", "--rebase"], ["push", "-q"]):
        r = subprocess.run(["git", *cmd], capture_output=True, text=True)
        if r.returncode:
            print("git", cmd[0], ":", (r.stderr or r.stdout).strip()[:200], flush=True)
            if cmd[0] == "pull":
                subprocess.run(["git", "rebase", "--abort"], capture_output=True)
            if cmd[0] in ("commit", "pull"):
                return


def main():
    heures = min(max(nombre(os.environ.get("HEURES", "3")), 0.02), 5.5)
    capital = max(nombre(os.environ.get("CAPITAL", "100")), 25)
    perte_max = min(max(nombre(os.environ.get("PERTE_MAX", "50")), 5), 100) / 100
    chemin, etat = DOSSIER / "etat.json", None
    if os.environ.get("REMISE_A_ZERO") == "true":
        (DOSSIER / "observations.csv").unlink(missing_ok=True)
    elif chemin.exists():
        etat = json.loads(chemin.read_text(encoding="utf-8"))
    a, stop = Arene(capital, etat=etat), []
    for sig in (signal.SIGINT, signal.SIGTERM):
        signal.signal(sig, lambda *_: stop.append(1))
    debut = dernier = sauvegarde = time.time()
    decouverte, n = 0, 0
    while time.time() < debut + heures * 3600 and not stop:
        t = time.time()
        if t - decouverte >= R["decouverte_s"]:
            decouverte = t
            a.m.decouvrir()
        a.releve(perte_max)
        if n % 3 == 0:
            a.direct()
        n += 1
        a.secondes += t - dernier
        dernier = t
        if t - sauvegarde >= 120:
            sauvegarde = t
            a.sauver(en_cours=True)
            publier()
        if all(s.e["arret"] for s in a.s):
            print("Toutes les stratégies sont arrêtées.", flush=True)
            break
        time.sleep(max(1, R["pas_s"] - (time.time() - t)))
    a.cloturer()
    a.sauver()
    publier()
    rapport = a.compte(False)
    print(rapport)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(rapport)
    if not a.m.releves:
        raise SystemExit("Aucun prix reçu.")


if __name__ == "__main__":
    main()
