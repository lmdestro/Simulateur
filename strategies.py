"""Les stratégies en concurrence. Même capital, mêmes prix, mêmes frais."""
import random
from datetime import datetime, timezone

from marche import (R, acheter, amplitude, cout, heure, note, pression, recul_tolere, sante, variation, vendre)

ZERO = ("paire disparue", "liquidité retirée")


class Strategie:
    part_max, positions_max = R["part_max"], R["positions_max"]
    voit_dangers = arret_auto = None
    part_liquidite = 0.01
    nom, but = "Indice", "Achète les coins les mieux notés (la version d'avant, avec de plus grosses mises)."

    def __init__(self, marche, capital, etat=None):
        self.m = marche
        self.ordres = {}      # paire -> part du capital, exécuté au relevé suivant
        self.vus = set()
        self.e = etat or {"depart": capital, "cash": capital, "positions": {}, "trades": [],
                          "courbe": [capital], "haut": capital, "chute": 0.0, "arret": False}

        self.e.setdefault("operations", [])

    # --- Argent
    bavard = False            # seule l'IA s'affiche dans le journal en direct

    def operation(self, sorte, coin, montant, gain=None):
        """Seul endroit où le solde change. Refuse toute dépense supérieure au solde."""
        nouveau = self.e["cash"] + montant
        if nouveau < -0.005:
            raise RuntimeError(f"{self.nom} : dépense de {-montant:.2f} $ pour un solde de {self.e['cash']:.2f} $")
        self.e["cash"] = max(0.0, nouveau)
        h = heure(self.m.horloge())
        self.e["operations"].append({"heure": h[:5], "sorte": sorte, "coin": coin, "montant": round(montant, 2),
                                     "libre": round(self.e["cash"], 2), "gain": None if gain is None else round(gain, 2)})
        if self.bavard:
            print(f"{h}  {sorte:<5}  {coin:<12}  {montant:+8.2f} $" + ("" if gain is None else f"   résultat {gain:+.2f} $"), flush=True)

    def total(self):
        return self.e["cash"] + sum(vendre(p["jetons"], p["prix"], p["liq"]) for p in self.e["positions"].values())

    def valeur(self, p):
        """Ce que rapporterait la vente maintenant, frais et glissement déduits."""
        return vendre(p["jetons"], p["prix"], p["liq"])

    def bilan(self):
        """Comme chez un courtier. total = départ + gains réalisés + gains en cours."""
        pos = self.e["positions"].values()
        investi, valeur = sum(p["base"] for p in pos), sum(self.valeur(p) for p in pos)
        realise = sum(o["gain"] for o in self.e["operations"] if o["gain"] is not None)
        return {"libre": self.e["cash"], "investi": investi, "valeur": valeur, "realise": realise,
                "en_cours": valeur - investi, "total": self.e["cash"] + valeur}

    def dire(self, texte):
        if self.bavard:
            print(f"{heure(self.m.horloge())}  {texte}", flush=True)

    def ouvrir(self, f, part):
        mise = min(self.total() * min(part, self.part_max), self.e["cash"], f["liq"] * self.part_liquidite)
        if mise < 5 or len(self.e["positions"]) >= self.positions_max or f["paire"] in self.e["positions"]:
            return
        t = self.m.horloge()
        self.vus.add(f["jeton"])
        self.operation("ACHAT", f["nom"], -mise)
        self.e["positions"][f["paire"]] = {
            "jeton": f["jeton"], "nom": f["nom"], "mise": mise, "base": mise, "jetons": acheter(mise, f["prix"], f["liq"]),
            "entree": f["prix"], "prix": f["prix"], "liq": f["liq"], "haut": f["prix"], "ouvert": t, "vu": t,
            "recu": 0.0, "indice": f.get("indice", 0), "sante": 60.0, "vol_entree": f["vol"],
            "moitie": False, "ordre": None, "contexte": self.contexte(f)}

    def contexte(self, f):
        """Ce qu'on savait à l'achat, pour en tirer des leçons ensuite."""
        return {"indice": round(f.get("indice", 0)), "part_achats": round(pression(f), 2),
                "hausse_5m": round(f["hausse"], 1), "liquidite": round(f["liq"]),
                "volume_5m": round(f["vol"]), "age_min": round((self.m.horloge() - f["cree"]) / 60)}

    def encaisser(self, cle, part, raison, zero=False):
        p = self.e["positions"][cle]
        q = p["jetons"] * part
        recu = 0.0 if zero else vendre(q, p["prix"], p["liq"])
        p["jetons"] -= q
        p["recu"] += recu
        achat = p["base"] * part                   # prix payé pour la part vendue
        p["base"] -= achat
        self.operation("VENTE", p["nom"], recu, recu - achat)
        if part < 1:
            p["moitie"] = True
            return
        t, gain = self.m.horloge(), p["recu"] - p["mise"]
        self.e["trades"].append({
            "date": datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%d %H:%M"), "strategie": self.nom,
            "coin": p["nom"], "indice": round(p["indice"]), "mise": round(p["mise"], 2), "gain": round(gain, 2),
            "pct": round(gain / p["mise"] * 100, 1), "max_pct": round((p["haut"] / p["entree"] - 1) * 100, 1),
            "raison": raison, "minutes": round((t - p["ouvert"]) / 60), "paire": cle, "contexte": p["contexte"]})
        del self.e["positions"][cle]

    # --- Un relevé
    def releve(self, candidats, perte_max):
        t = self.m.horloge()
        self._gerer(t)
        ordres, self.ordres = self.ordres, {}
        if not self.e["arret"]:
            for cle, part in ordres.items():       # prix du relevé suivant, bon ou mauvais
                f = self.m.fiches.get(cle)
                if f and f["prix"] > 0 and f["liq"] >= R["liquidite_min"]:
                    self.ouvrir(f, part)
            self.choisir([f for f in candidats if self.voit_dangers or not f["danger"]])
        v = self.total()
        self.e["haut"] = max(self.e["haut"], v)
        self.e["chute"] = max(self.e["chute"], 1 - v / self.e["haut"])
        if self.arret_auto is not False and not self.e["arret"] and v <= self.e["depart"] * (1 - perte_max):
            self.e["arret"] = True
            self.dire(f"ARRÊT : perte maximale de {perte_max:.0%} atteinte")
            self.cloturer("perte maximale")
        return v

    def _gerer(self, t):
        for cle, p in list(self.e["positions"].items()):
            f = self.m.fiches.get(cle)
            if f and f["prix"] > 0:
                p.update(prix=f["prix"], liq=f["liq"], vu=t)
            elif p["jeton"] in self.m.ok:
                if t - p["vu"] >= R["absence_max_s"]:
                    self.encaisser(cle, 1, ZERO[0], zero=True)
                continue
            else:
                p["vu"] = t                        # panne de l'API : on n'en conclut rien
                continue
            if p["liq"] < R["liquidite_morte"]:
                self.encaisser(cle, 1, ZERO[1], zero=True)
                continue
            if p["ordre"]:
                part, raison = p["ordre"]
                p["ordre"] = None
                self.encaisser(cle, part, raison)
                if part == 1:
                    continue
            p["haut"] = max(p["haut"], p["prix"])
            h = self.m.histo[cle]
            p["sante"] = 0.7 * p["sante"] + 0.3 * sante(f, h, p["vol_entree"])
            if p["prix"] / p["entree"] - 1 <= p.get("stop", R["stop"]):
                p["ordre"] = (1, "stop-loss")
            else:
                p["ordre"] = self.sortir(p, h, t)

    def cloturer(self, raison="fin de session"):
        for cle in list(self.e["positions"]):
            self.encaisser(cle, 1, raison)

    # --- Les décisions, propres à chaque stratégie
    def sortir(self, p, h, t):
        if t - p["ouvert"] < R["observation_s"]:
            return None
        var, recul = p["prix"] / p["entree"] - 1, 1 - p["prix"] / p["haut"]
        if p["sante"] < R["sante_vente"]:
            return 1, f"essoufflement (santé {p['sante']:.0f})"
        if recul >= recul_tolere(h, p["sante"]):
            return 1, f"recul de {recul * 100:.0f} % depuis le plus haut"
        if not p["moitie"] and var > 0.05 and p["sante"] < R["sante_allege"]:
            return 0.5, f"allège à {var * 100:+.0f} %"
        return None

    def rentable(self, f):
        mise = max(5, self.total() * R["part_min"])
        return amplitude(f, self.m.histo[f["paire"]]) >= R["marge_frais"] * cout(mise, f["liq"])

    def libres(self, candidats):
        return [f for f in candidats if f["jeton"] not in self.vus]

    def choisir(self, candidats):
        for f in self.libres(candidats):
            if f["indice"] >= R["indice_min"] and self.rentable(f):
                force = note(f["indice"], R["indice_min"], 100)
                self.ordres[f["paire"]] = R["part_min"] + (R["part_max"] - R["part_min"]) * force


class Selective(Strategie):
    nom, but = "Sélective", "Exige un indice de 60 tenu pendant 3 relevés d'affilée, puis mise le maximum."

    def choisir(self, candidats):
        self.serie = {f["paire"]: getattr(self, "serie", {}).get(f["paire"], 0) + 1
                      for f in candidats if f["indice"] >= 60}
        for f in self.libres(candidats):
            if self.serie.get(f["paire"], 0) >= 3 and self.rentable(f):
                self.ordres[f["paire"]] = R["part_max"]


class Repli(Strategie):
    nom, but = "Repli", "Attend une baisse de 8 à 25 % après un sommet, puis achète au rebond."

    def choisir(self, candidats):
        for f in self.libres(candidats):
            h = self.m.histo[f["paire"]]
            if len(h) >= 12 and self.rentable(f):
                creux = 1 - min(list(h)[-9:]) / max(h)
                if 0.08 <= creux <= 0.25 and variation(h, 3) > 0.01 and pression(f) > 0.52:
                    self.ordres[f["paire"]] = 0.18


class Hasard(Strategie):
    nom, but = "Hasard", "Témoin : quand « Indice » achète, tire au sort un coin sûr et mise autant."
    modele = None                                  # la stratégie « Indice »

    def choisir(self, candidats):
        for part in self.modele.ordres.values():
            choix = [f for f in self.libres(candidats) if f["paire"] not in self.ordres]
            if choix:
                self.ordres[random.choice(choix)["paire"]] = part
