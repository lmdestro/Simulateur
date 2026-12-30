"""Les trades que le bot n'a pas pris : il les suit jusqu'au bout, sans argent, pour savoir s'il a eu raison de dire non."""
import math

import labo as L

NOMS = {"!prévision": "gain prévu trop faible", "!entraînement": "il s'entraînait sans argent", "!journée": "trop de pertes dans la journée", "!nora": "Nora s'y opposait",
        "sens": "déjà trop de trades dans le même sens", "risque": "budget de risque plein", "solde": "pas assez d'argent libre", "pause": "pause après des pertes",
        "occupé": "déjà un trade sur cette crypto", "servi": "ordre placé, jamais servi", "règle": "règle de sa conscience", "examen": "stratégie pas encore admise", "ailleurs": "stratégie non validée sur cette crypto",
        "tendance": "filtre de tendance", "volume": "filtre de volume", "confirme": "confirmation absente", "faible": "signal un peu trop faible"}
FILTRES = ("tendance", "volume", "confirme", "faible")
OUVERTS, MINI = 150, 12           # refus suivis en même temps ; moments différents avant de conclure


def presque(r, D, c):
    """Le signal était là, ou presque : renvoie (sens, ce qui a manqué)."""
    x = float(D.mesure(c, r["famille"], r["w"])[-1])
    if abs(x) < 0.85 * r["seuil"]:
        return 0, None
    s, manque = (1 if x > 0 else -1) * r["sens"], ["faible"] if abs(x) < r["seuil"] else []
    if r["tendance"] and not D.mesure(c, "elan", r["tendance"][0])[-1] * s >= r["tendance"][1]:
        manque.append("tendance")
    if r["volume"] and not D.mesure(c, "volume", r["volume"][0])[-1] >= r["volume"][1]:
        manque.append("volume")
    if r.get("confirme") and not D.mesure(c, *r["confirme"][:2])[-1] * s >= r["confirme"][2]:
        manque.append("confirme")
    return (s, manque[0]) if len(manque) == 1 else (0, None)      # deux raisons de refuser : ce n'était pas « presque »


def variante(r, motif):
    """La même stratégie sans ce qui l'a retenue. Le labo dira si c'est vraiment mieux."""
    return {**r, "seuil": r["seuil"] * 0.85} if motif == "faible" else {**r, motif: None}


def courbe(v):
    """Petit graphique en caractères."""
    if len(v) < 2:
        return "·"
    pas = max(1, len(v) / 16)
    w = [v[min(len(v) - 1, int(i * pas))] for i in range(min(16, len(v)))][:-1] + [v[-1]]
    bas, haut = min(w), max(w)
    return "".join("▁▂▃▄▅▆▇█"[int((x - bas) / (haut - bas + 1e-12) * 7.99)] for x in w)


def lire_courbe(v, net, cout, stop, ctx):
    """Ce que montre le graphique, en mots. v : gain en % minute par minute."""
    v = v or [0.0]
    haut, bas = max(v), min(v)
    ih, ib = v.index(haut), v.index(bas)
    if net > 0:
        if bas < -0.4 * stop and ib < ih:
            t = f"il a d'abord reculé de {-bas:.2f} % avant de repartir du bon côté"
        elif haut > net + cout * 2:
            t = f"il est monté à {haut:+.2f} %, puis en a rendu une partie"
        else:
            t = "il est parti du bon côté et a tenu"
    elif haut > 2 * cout and ih < ib:
        t = f"il a d'abord donné {haut:+.2f} %, puis s'est retourné"
    elif haut < cout:
        t = "il est parti tout de suite du mauvais côté"
    else:
        t = "il a hésité sans jamais payer ses frais"
    return t + f" ; {ctx['tendance_nom']}, marché {ctx['agitation']}, volume {ctx['volume']}"


class Refus:
    def __init__(self, etat=None):
        e = etat or {}
        self.ouverts, self.finis = e.get("ouverts", {}), e.get("finis", [])
        self.bilan, self.par_strategie, self.pistes, self.testees = e.get("bilan", {}), e.get("par_strategie", {}), e.get("pistes", []), e.get("testees", 0)

    def etat(self):
        garde = dict(sorted(self.par_strategie.items(), key=lambda x: -x[1]["der"])[:200])
        return {"ouverts": self.ouverts, "finis": self.finis[-250:], "bilan": self.bilan, "par_strategie": garde, "pistes": self.pistes[-20:], "testees": self.testees}

    def suivre(self, c, z, motif, p):
        cle = f"{c}|{L.idee(z['recette'])}"
        if cle in self.ouverts or len(self.ouverts) >= OUVERTS:
            return
        self.ouverts[cle] = {**p, "motif": motif, "recette": z["recette"]}

    def oublier(self, c, r):
        """L'ordre a finalement été servi : ce n'est plus un refus."""
        cle = f"{c}|{L.idee(r)}"
        if self.ouverts.get(cle, {}).get("motif") == "servi":
            del self.ouverts[cle]

    @staticmethod
    def _ajouter(b, net, t):
        b["n"], b["gagnants"], b["somme"], b["carres"] = b["n"] + 1, b["gagnants"] + (net > 0), b["somme"] + net, b["carres"] + net * net
        if t - b["der"] > 3600:                               # plusieurs refus au même moment = une seule expérience
            b["moments"], b["der"] = b["moments"] + 1, t

    @staticmethod
    def solidite(b):
        m = b["somme"] / b["n"]
        return m / math.sqrt(max(b["carres"] / b["n"] - m * m, 0) + 0.05 ** 2) * math.sqrt(b["moments"])

    def terminer(self, cle, net, raison, chemin, quand, t):
        p, c = self.ouverts.pop(cle), cle.split("|")[0]
        vide = lambda: {"n": 0, "gagnants": 0, "somme": 0.0, "carres": 0.0, "moments": 0, "der": 0}
        b = self.bilan.setdefault(p["motif"], vide())
        self._ajouter(b, net, t)
        self.finis.append({"quand": quand, "coin": c, "sens": p["sens"], "id": p["id"], "motif": p["motif"], "net": round(net, 3), "gain": round(max(-p["mise"], p["mise"] * p["levier"] * net / 100), 2),
                           "raison": raison, "courbe": courbe(chemin), "lecture": lire_courbe(chemin, net, p["cout"] * 100, p["stop"] * 100, p["ctx"])})
        if p["motif"] not in FILTRES:
            return None
        s = self.par_strategie.setdefault(f"{L.idee(p['recette'])}|{p['motif']}", vide())
        self._ajouter(s, net, t)
        if s["moments"] >= 8 and s["somme"] > 0 and self.solidite(s) >= 1 and not s.get("envoyee"):
            s["envoyee"] = True
            self.pistes.append({"recette": variante(p["recette"], p["motif"]), "motif": p["motif"]})
            return f"Ses refus lui donnent tort : {s['n']} trades écartés par « {NOMS[p['motif']]} » auraient gagné {s['somme'] / s['n']:+.2f} % en moyenne. Il fait tester cette stratégie sans cet obstacle."
        return None

    def verdict(self, b):
        if b["moments"] < MINI:
            return f"⏳ trop tôt ({b['moments']}/{MINI} moments)"
        s = self.solidite(b)
        return "✅ il a raison de refuser" if s <= -1 else "⚠️ il rate des occasions" if s >= 1 else "➖ ça ne change presque rien"

    def resume(self):
        """Pour la discussion de Barjot et Nora."""
        return [f"Trades refusés pour « {NOMS[m]} » : {b['n']}, dont {b['gagnants']} auraient gagné, {b['somme'] / b['n']:+.2f} % en moyenne." for m, b in sorted(self.bilan.items(), key=lambda x: -x[1]["n"])[:5]]

    def page(self):
        n, g = sum(b["n"] for b in self.bilan.values()), sum(b["gagnants"] for b in self.bilan.values())
        O = ["# Les trades qu'il n'a pas pris", "", f"{n} refus suivis jusqu'au bout : {g} auraient gagné, {n - g} auraient perdu. {len(self.ouverts)} encore suivis.", "",
             "Chaque refus est rejoué sans argent sur les vrais prix, frais compris.", "", "## A-t-il raison de refuser ?", "", "| Pourquoi il a dit non | Refus | Auraient gagné | Moyenne | Verdict |", "|---|---|---|---|---|"]
        O += [f"| {NOMS[m]} | {b['n']} | {b['gagnants']} | {b['somme'] / b['n']:+.2f} % | {self.verdict(b)} |" for m, b in sorted(self.bilan.items(), key=lambda x: -x[1]["n"])]
        O += ["", f"Quand un filtre écarte trop de bons trades, il fait tester la stratégie sans ce filtre : {self.testees} fois jusqu'ici.", "", "## Derniers refus", "", "| Quand | Trade | Pourquoi non | Courbe | Aurait donné | Ce que montre le graphique |", "|---|---|---|---|---|---|"]
        O += [f"| {x['quand']} | {x['coin']} {'Long' if x['sens'] > 0 else 'Short'} ({x['id']}) | {NOMS[x['motif']]} | {x['courbe']} | {'🟢' if x['net'] > 0 else '🔴'} {x['gain']:+.2f} $ | {x['lecture']} |" for x in self.finis[-80:][::-1]]
        return "\n".join(O) + "\n"
