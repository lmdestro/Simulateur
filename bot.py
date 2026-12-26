"""Simulateur top 50 crypto : une IA qui s'améliore, argent 100 % fictif, vrais prix.

Aucune fonction d'achat réel, aucun portefeuille, aucune clé.
Règles imposées : elle vend toujours une position en entier, et ne réécrit ses règles que si le solde est sous le départ.
"""
import json
import os
import random
import signal
import subprocess
import threading
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import ia
from marche import Marche

DOSSIER = Path(os.environ.get("DOSSIER", "arene"))
FRAIS = 0.001                 # 0,1 % par ordre ; l'écart achat/vente réel s'ajoute
BILAN_TOUS_LES = 5
MISE_MIN = 5


def heure(t):
    return datetime.fromtimestamp(t, ZoneInfo("Europe/Brussels")).strftime("%H:%M")


def jour(t):
    return datetime.fromtimestamp(t, ZoneInfo("Europe/Brussels")).strftime("%d/%m %H:%M")


def prix(x):
    return f"{x:,.2f} $".replace(",", " ") if x >= 100 else f"{x:.4g} $" if x >= 0.001 else f"{x:.8f} $"


class Compte:
    def __init__(self, nom, marche, capital, etat=None, bavard=False):
        self.nom, self.m, self.bavard = nom, marche, bavard
        self.e = etat or {"depart": capital, "libre": capital, "positions": {}, "operations": [], "trades": []}

    def valeur(self, c):
        p = self.e["positions"][c]
        return p["quantite"] * self.m.cote.get(c, (0, p["entree"]))[1] * (1 - FRAIS)

    def total(self):
        return self.e["libre"] + sum(self.valeur(c) for c in self.e["positions"])

    def _noter(self, sorte, c, montant, gain=None):
        libre = self.e["libre"] + montant
        if libre < -0.005:
            raise RuntimeError(f"dépense de {-montant:.2f} $ pour {self.e['libre']:.2f} $ libres")
        self.e["libre"] = max(0.0, libre)
        t = self.m.horloge()
        self.e["operations"].append({"quand": jour(t), "sorte": sorte, "coin": c, "montant": montant, "gain": gain})
        if self.bavard:
            print(f"{heure(t)}  {sorte:<5}  {c:<8} {montant:+9.2f} $" + ("" if gain is None else f"   résultat {gain:+.2f} $"), flush=True)

    def acheter(self, c, part, stop=0.0, objectif=0.0, raison=""):
        mise = min(self.total() * min(max(part, 0), 1), self.e["libre"])
        if c in self.e["positions"] or c not in self.m.cote or mise < MISE_MIN:
            return False
        achat = self.m.cote[c][0]
        self._noter("ACHAT", c, -mise)
        self.e["positions"][c] = {"mise": mise, "quantite": mise * (1 - FRAIS) / achat, "entree": achat, "haut": achat,
                                  "ouvert": self.m.horloge(), "stop": stop, "objectif": objectif, "raison": raison,
                                  "contexte": self.m.mesures.get(c, {})}
        return True

    def vendre(self, c, raison):
        """Toujours la position entière."""
        recu = self.valeur(c)
        p = self.e["positions"].pop(c)
        gain = recu - p["mise"]
        self._noter("VENTE", c, recu, gain)
        self.e["trades"].append({"coin": c, "pct": gain / p["mise"] * 100, "gain": gain, "mise": p["mise"], "raison": raison,
                                 "minutes": round((self.m.horloge() - p["ouvert"]) / 60), "haut_pct": (p["haut"] / p["entree"] - 1) * 100,
                                 "contexte": p["contexte"], "pourquoi_achat": p["raison"]})

    def surveiller(self):
        for c, p in list(self.e["positions"].items()):
            v = self.m.cote.get(c, (0, p["entree"]))[1]
            p["haut"] = max(p["haut"], v)
            var = v / p["entree"] - 1
            if p["stop"] and var <= -p["stop"]:
                self.vendre(c, f"stop à -{p['stop'] * 100:g} %")
            elif p["objectif"] and var >= p["objectif"]:
                self.vendre(c, f"objectif à +{p['objectif'] * 100:g} %")


class Arene:
    def __init__(self, capital, marche, etat=None, demander=ia.demander, en_fil=True):
        etat = etat or {}
        self.m, self.demander, self.en_fil = marche, demander, en_fil
        self.ia = Compte("IA", marche, capital, etat.get("ia"), bavard=True)
        self.hasard = Compte("Hasard", marche, capital, etat.get("hasard"))
        self.btc = Compte("Garder du Bitcoin", marche, capital, etat.get("btc"))
        self.jumeaux = etat.get("jumeaux", {})            # coin de l'IA -> coin tiré au sort
        self.carnets = etat.get("carnets", [])
        self.secondes, self.bilan_a = etat.get("secondes", 0), etat.get("bilan_a", 0)
        self.fil = self.reponse = None
        self.prochaine, self.dernier_achat = 0, marche.horloge()
        self.appels = self.echecs = 0

    def etat(self):
        return {"ia": self.ia.e, "hasard": self.hasard.e, "btc": self.btc.e, "jumeaux": self.jumeaux,
                "carnets": self.carnets, "secondes": self.secondes, "bilan_a": self.bilan_a}

    # --- Un relevé, toutes les 20 s
    def releve(self):
        if not self.m.coter():
            return
        if not self.btc.e["operations"]:
            self.btc.acheter("BTC", 1)
        self.ia.surveiller()
        self._penser()
        for c, j in list(self.jumeaux.items()):           # le hasard vend en même temps que l'IA
            if c not in self.ia.e["positions"]:
                if j in self.hasard.e["positions"]:
                    self.hasard.vendre(j, "en même temps que l'IA")
                del self.jumeaux[c]

    def _penser(self):
        t = self.m.horloge()
        if self.reponse:
            (sorte, r), self.reponse, self.fil = self.reponse, None, None
            try:
                {"decision": self._appliquer, "carnet": self._carnet, "echec": self._echec}[sorte](r)
            except Exception as err:
                self._echec(f"réponse inutilisable : {err}")
        if self.fil or t < self.prochaine or not self.m.mesures:
            return
        self.prochaine = t + 120
        neufs = len(self.ia.e["trades"]) - self.bilan_a
        bloquee = neufs >= 1 and not self.ia.e["positions"] and t - self.dernier_achat > 3600
        if self.ia.total() < self.ia.e["depart"] and (neufs >= BILAN_TOUS_LES or bloquee):
            self._lancer("carnet", self.question_bilan(), ia.CARNET)
        else:
            self._lancer("decision", self.question_marche(), ia.DECISION)

    def _lancer(self, sorte, message, schema):
        def travail():
            try:
                self.reponse = (sorte, self.demander(message, schema))
            except Exception as err:
                self.reponse = ("echec", str(err)[:150])
        self.appels += 1
        self.fil = threading.Thread(target=travail, daemon=True)
        self.fil.start()
        if not self.en_fil:
            self.fil.join()

    def _echec(self, err):
        self.echecs += 1
        print(f"{heure(self.m.horloge())}  IA sans réponse exploitable ({err})", flush=True)

    # --- Décider
    def question_marche(self):
        L = ["coin | 15min | 1h | 4h | 24h | RSI | place dans les 24h (0=bas,100=haut) | volume/normal | agitation 1h"]
        for c in self.m.coins:
            x = self.m.mesures.get(c)
            if x and c in self.m.cote:
                L.append(f"{c} | {x['m15']:+.1f} | {x['h1']:+.1f} | {x['h4']:+.1f} | {x['h24']:+.1f} | {x['rsi']:.0f} | {x['place']:.0f} | {x['volume']:.1f} | {x['agitation']:.1f}")
        P = []
        for c, p in self.ia.e["positions"].items():
            var = (self.m.cote[c][1] / p["entree"] - 1) * 100 if c in self.m.cote else 0
            P.append(f"{c}: {var:+.2f}% (sommet {(p['haut'] / p['entree'] - 1) * 100:+.2f}%), depuis {(self.m.horloge() - p['ouvert']) / 60:.0f} min, "
                     f"misé {p['mise']:.0f}$, stop -{p['stop'] * 100:g}%, objectif +{p['objectif'] * 100:g}%")
        T = [f"{x['coin']} {x['pct']:+.1f}%" for x in self.ia.e["trades"][-8:]]
        regles = "\n".join("- " + r for r in self.carnets[-1]["regles"]) if self.carnets else "Aucune pour l'instant."
        return (f"MARCHÉ (variations en %) :\n{chr(10).join(L)}\n\nTES RÈGLES, écrites par toi d'après tes résultats :\n{regles}\n\n"
                f"Capital {self.ia.total():.2f}$ (départ {self.ia.e['depart']:.0f}$), libre {self.ia.e['libre']:.2f}$.\n"
                f"TES POSITIONS :\n{chr(10).join(P) or 'aucune'}\nDerniers trades : {', '.join(T) or 'aucun'}.\n\n"
                "Tu as carte blanche. acheter un coin du tableau (mise_pct = % du capital), vendre une position (toujours en entier), "
                "ou regler son stop et son objectif. stop_pct et objectif_pct sont en % du prix d'achat, exécutés automatiquement, 0 = aucun ; "
                "adapte-les à l'agitation du coin. Liste vide pour attendre. Dis dans combien de minutes tu veux redécider (2 à 20).")

    def _appliquer(self, r):
        self.prochaine = self.m.horloge() + 60 * min(20, max(2, float(r.get("minutes_avant_prochaine_decision") or 5)))
        for a in (r.get("actions") or [])[:6]:
            c, quoi = str(a.get("coin", "")).upper().strip(), a.get("action")
            raison = " ".join(str(a.get("raison", "")).split())[:120].replace("|", "/")
            stop, objectif = min(abs(float(a.get("stop_pct") or 0)), 99) / 100, abs(float(a.get("objectif_pct") or 0)) / 100
            if quoi == "acheter" and c in self.m.coins:
                part = min(abs(float(a.get("mise_pct") or 0)), 100) / 100
                if self.ia.acheter(c, part, stop, objectif, raison):
                    self.dernier_achat = self.m.horloge()
                    libres = [x for x in self.m.coins if x in self.m.cote and x not in self.hasard.e["positions"]]
                    j = random.choice(libres)
                    if self.hasard.acheter(j, part):
                        self.jumeaux[c] = j
            elif c in self.ia.e["positions"]:
                if quoi == "vendre":
                    self.ia.vendre(c, "IA : " + raison)
                elif quoi == "regler":
                    self.ia.e["positions"][c].update(stop=stop, objectif=objectif)

    # --- S'améliorer
    @staticmethod
    def resume(tr):
        return (f"{len(tr)} trades, {sum(x['gain'] > 0 for x in tr)} gagnants, moyenne {sum(x['pct'] for x in tr) / len(tr):+.2f}% par trade, "
                f"total {sum(x['gain'] for x in tr):+.2f}$") if tr else "aucun trade"

    def _versions(self):
        tr = self.ia.e["trades"]
        for i, k in enumerate(self.carnets):
            yield k, tr[k["a"]:self.carnets[i + 1]["a"] if i + 1 < len(self.carnets) else len(tr)]

    def question_bilan(self):
        L = []
        for x in self.ia.e["trades"][-15:]:
            k = x["contexte"]
            L.append(f"- {x['coin']} {x['pct']:+.2f}% (sommet {x['haut_pct']:+.2f}%), {x['minutes']} min, sortie : {x['raison'][:70]}"
                     + (f" ; à l'achat : 1h {k['h1']:+.1f}%, 4h {k['h4']:+.1f}%, 24h {k['h24']:+.1f}%, RSI {k['rsi']:.0f}, place {k['place']:.0f}, volume x{k['volume']:.1f}" if k else ""))
        V = [f"Version {k['numero']} -> {self.resume(tr)}. Règles : {' / '.join(k['regles'])}" for k, tr in list(self._versions())[-4:]]
        return (f"Ton solde est sous le capital de départ. Fais ton bilan et réécris tes règles.\n\nGLOBAL : {self.resume(self.ia.e['trades'])}.\n"
                f"DERNIERS TRADES :\n{chr(10).join(L)}\n\nTES RÈGLES PRÉCÉDENTES ET LEUR RÉSULTAT :\n{chr(10).join(V) or 'aucune'}\n\n"
                "Garde ce qui a aidé, corrige ce qui a perdu, reviens à une ancienne version si elle marchait mieux. Écris 1 à 6 règles courtes et "
                "chiffrées : quand acheter, combien miser, quel stop, quel objectif. Une règle se justifie par plusieurs trades, pas un seul. "
                "Si tu n'achètes plus rien, assouplis tes règles.")

    def _carnet(self, r):
        regles = [" ".join(str(x).split())[:160] for x in r["regles"] if str(x).strip()][:6]
        if not regles:
            raise ValueError("carnet vide")
        self.bilan_a, self.dernier_achat = len(self.ia.e["trades"]), self.m.horloge()
        self.carnets.append({"numero": len(self.carnets) + 1, "a": self.bilan_a, "quand": jour(self.m.horloge()), "regles": regles,
                             "bilan": " ".join(str(r.get("bilan", "")).split())[:300]})
        print(f"{heure(self.m.horloge())}  NOUVELLES RÈGLES : " + " / ".join(regles), flush=True)

    # --- Pages
    def page(self, en_cours):
        s, e, t = self.ia, self.ia.e, self.m.horloge()
        total, diff = s.total(), s.total() - e["depart"]
        valeur = total - e["libre"]
        en_attente = valeur - sum(p["mise"] for p in e["positions"].values())
        L = [f"# Top 50 crypto, solde : {total:.2f} $", "",
             f"**{diff:+.2f} $ ({diff / e['depart'] * 100:+.2f} %)** depuis le départ à {e['depart']:.2f} $ fictifs. "
             + (f"Mis à jour à {heure(t)}." if en_cours else "Session terminée."), "", "| | |", "|---|---|",
             f"| Argent libre | {e['libre']:.2f} $ |", f"| Valeur des coins détenus | {valeur:.2f} $ |", f"| **Solde total** | **{total:.2f} $** |",
             f"| Gains et pertes encaissés | {sum(x['gain'] for x in e['trades']):+.2f} $ |", f"| Gains et pertes en cours | {en_attente:+.2f} $ |", "",
             "## L'IA fait-elle mieux ?", "", "| | Solde |", "|---|---|"]
        L += [f"| {c.nom} | {c.total():.2f} $ |" for c in sorted((self.ia, self.hasard, self.btc), key=lambda c: -c.total())]
        L += ["", "« Hasard » achète en même temps que l'IA, avec la même mise, mais un coin tiré au sort.", "", "## Trades en cours", ""]
        if e["positions"]:
            L += ["| Coin | Payé | Vaut | Résultat | Prix d'achat | Prix actuel | Stop / objectif |", "|---|---|---|---|---|---|---|"]
            for c, p in e["positions"].items():
                g = s.valeur(c) - p["mise"]
                L.append(f"| {c} | {p['mise']:.2f} $ | {s.valeur(c):.2f} $ | {'🟢' if g > 0 else '🔴'} {g:+.2f} $ ({g / p['mise'] * 100:+.1f} %) | {prix(p['entree'])} | "
                         f"{prix(self.m.cote.get(c, (0, p['entree']))[1])} | {f'-{p['stop'] * 100:g} %' if p['stop'] else 'aucun'} / {f'+{p['objectif'] * 100:g} %' if p['objectif'] else 'aucun'} |")
        else:
            L.append("Aucun.")
        L += ["", "## Achats et ventes", "", "| Quand | | Coin | Montant | Résultat |", "|---|---|---|---|---|"]
        for o in e["operations"][-200:][::-1]:
            g = o["gain"]
            L.append(f"| {o['quand']} | {o['sorte'].capitalize()} | {o['coin']} | {o['montant']:+.2f} $ | " + ("" if g is None else f"{'🟢' if g > 0 else '🔴'} {g:+.2f} $") + " |")
        return "\n".join(L + ["", f"Frais de {FRAIS:.1%} par ordre et écart achat/vente déjà déduits. [Ce que l'IA apprend](carnet-ia.md)", "",
                              f"{len(self.m.coins)} cryptos suivies, choisies par {self.m.source} : {', '.join(self.m.coins)}.", "",
                              f"Technique : {self.appels} appels à l'IA, {self.echecs} ratés ; {self.m.releves} relevés, {self.m.erreurs} erreurs ; {self.secondes / 3600:.1f} h simulées au total."]) + "\n"

    def carnet_md(self):
        L = ["# Ce que l'IA apprend", "", "Elle réécrit ses règles après 5 trades, seulement si son solde est sous le départ.", ""]
        for k, tr in reversed(list(self._versions())):
            L += [f"## Version {k['numero']} ({k['quand']})", "", f"Résultat avec ces règles : {self.resume(tr)}.", "", f"Son bilan : {k['bilan']}", ""] + ["- " + x for x in k["regles"]] + [""]
        return "\n".join(L if self.carnets else L + ["Pas encore de règles écrites."]) + "\n"

    def sauver(self, en_cours):
        DOSSIER.mkdir(parents=True, exist_ok=True)
        for nom, texte in (("etat.json", json.dumps(self.etat())), ("README.md", self.page(en_cours)), ("carnet-ia.md", self.carnet_md())):
            (DOSSIER / nom).write_text(texte, encoding="utf-8")


def publier():
    if os.environ.get("PUBLIER") != "1":
        return
    for cmd in (["add", str(DOSSIER)], ["commit", "-qm", "Résultats top 50"], ["pull", "-q", "--rebase"], ["push", "-q"]):
        r = subprocess.run(["git", *cmd], capture_output=True, text=True)
        if r.returncode:
            print("git", cmd[0], ":", (r.stderr or r.stdout).strip()[:200], flush=True)
            if cmd[0] == "pull":
                subprocess.run(["git", "rebase", "--abort"], capture_output=True)
            if cmd[0] in ("commit", "pull"):
                return


def main():
    heures = min(max(float(os.environ.get("HEURES") or 5), 0.02), 5.5)
    capital = max(float(os.environ.get("CAPITAL") or 100), 25)
    chemin, etat = DOSSIER / "etat.json", None
    if chemin.exists() and os.environ.get("REMISE_A_ZERO") != "true":
        etat = json.loads(chemin.read_text(encoding="utf-8"))
    m = Marche()
    a = Arene(capital, m, etat)
    m.choisir_top([c for x in (a.ia, a.hasard, a.btc) for c in x.e["positions"]])
    if not m.coins:
        raise SystemExit("Aucune crypto trouvée : Binance n'a pas répondu.")
    print(f"{len(m.coins)} cryptos par {m.source} : {' '.join(m.coins)}", flush=True)
    stop = []
    for sig in (signal.SIGINT, signal.SIGTERM):
        signal.signal(sig, lambda *_: stop.append(1))
    debut = dernier = sauvegarde = time.time()
    mesure, n = 0, 0
    while time.time() < debut + heures * 3600 and not stop:
        t = time.time()
        if t - mesure >= 300:
            mesure = t
            m.mesurer()
        a.releve()
        if n % 3 == 0:
            print(f"{heure(t)}  SOLDE {a.ia.total():.2f} $  (libre {a.ia.e['libre']:.2f})  hasard {a.hasard.total():.2f}  bitcoin {a.btc.total():.2f}", flush=True)
        n += 1
        a.secondes += t - dernier
        dernier = t
        if t - sauvegarde >= 120:
            sauvegarde = t
            a.sauver(True)
            publier()
        time.sleep(max(1, 20 - (time.time() - t)))
    a.sauver(False)          # les positions restent ouvertes pour la session suivante
    publier()
    print(a.page(False))
    if not m.releves:
        raise SystemExit("Aucun prix reçu.")


if __name__ == "__main__":
    main()
