"""Stratégie confiée à une petite IA (modèle ouvert, exécuté sur la machine GitHub).

Carte blanche : elle fixe ses mises (jusqu'à tout le capital), ses stops, ses objectifs, son rythme,
et peut acheter un coin signalé dangereux. Quand son solde est sous le capital de départ, et seulement
alors, elle relit ses résultats (tous les 5 trades, ou quand elle le demande) et réécrit son carnet de règles, conservé d'une session à l'autre.
Seules restent les contraintes d'un vrai marché : frais, glissement, liquidité.
"""
import json
import os
import threading
import urllib.request

from marche import cout, pression, variation
from strategies import Strategie

MODELE = os.environ.get("MODELE_IA", "qwen2.5:7b")
LECON_TOUS_LES = 5

# Méthode de départ, relevée sur ses 3 trades gagnants du 26/12 entre 16:00 et 16:27 (100 $ -> 113,81 $).
DEPART = {"numero": 1, "a": 0, "bilan": "Méthode reprise de la session du 26/12, de 100 $ à 113,81 $.", "lecons": [
    "Acheter un coin jeune (8 à 25 min) avec un indice d'au moins 65 et une hausse 5 min d'au moins +10 %",
    "Éviter les coins d'indice inférieur à 40 : ils ont perdu",
    "Miser 20 à 30 % du capital par coin, pas plus",
    "Mettre un objectif de +30 à +50 % et un stop de -15 %",
    "Ne pas garder un coin plus de 10 minutes : les gains ont été pris entre 5 et 9 minutes",
]}

DECISION = {"type": "object", "required": ["actions", "minutes_avant_prochaine_decision", "faire_un_bilan"], "properties": {
    "minutes_avant_prochaine_decision": {"type": "number"}, "faire_un_bilan": {"type": "boolean"}, "actions": {"type": "array", "maxItems": 8, "items": {
    "type": "object", "required": ["id", "action", "mise_pct", "stop_pct", "objectif_pct", "raison"], "properties": {
        "id": {"type": "string"}, "action": {"type": "string", "enum": ["acheter", "vendre", "alleger", "regler"]},
        "mise_pct": {"type": "number"}, "stop_pct": {"type": "number"}, "objectif_pct": {"type": "number"}, "raison": {"type": "string", "maxLength": 120}}}}}}
CARNET = {"type": "object", "required": ["bilan", "lecons"], "properties": {
    "bilan": {"type": "string", "maxLength": 300},
    "lecons": {"type": "array", "minItems": 1, "maxItems": 6, "items": {"type": "string", "maxLength": 160}}}}

ROLE = ("Tu gères un portefeuille FICTIF de memecoins très risqués. Ton seul but : finir avec plus d'argent. "
        "Ne rien faire est souvent le bon choix : chaque aller-retour coûte les frais indiqués. "
        "Réponds en français, uniquement avec le JSON demandé.")


def demander(message, schema):
    corps = {"model": MODELE, "stream": False, "format": schema, "keep_alive": "60m",
             "options": {"temperature": 0.3, "num_ctx": 6144, "num_predict": 1200},
             "messages": [{"role": "system", "content": ROLE}, {"role": "user", "content": message}]}
    req = urllib.request.Request("http://127.0.0.1:11434/api/chat", json.dumps(corps).encode(),
                                 {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(json.load(r)["message"]["content"])


class IA(Strategie):
    nom, but = "IA", f"Une IA ({MODELE}) avec carte blanche : mises, stops, objectifs, rythme et règles, elle décide de tout."
    part_max, positions_max, voit_dangers, arret_auto = 1.0, 99, True, False
    demander = staticmethod(demander)
    pause_s = 90
    bavard = True
    en_fil = True             # False dans les tests

    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.e.setdefault("carnets", [dict(DEPART)])           # chaque version : leçons + résultats obtenus avec
        self.e.setdefault("lecon_a", 0)
        self.reglages, self.bilan_demande = {}, False
        self.fil, self.reponse, self.ids, self.prochaine = None, None, {}, 0
        self.appels = self.echecs = 0

    # --- Appel en arrière-plan : les autres stratégies n'attendent pas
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

    def sortir(self, p, h, t):
        """Applique à chaque relevé l'objectif qu'elle a fixé ; ses stops le sont par _gerer."""
        if p["ordre"]:
            return p["ordre"]
        var = p["prix"] / p["entree"] - 1
        return (1, f"objectif de l'IA ({p['objectif'] * 100:+.0f} %)") if p.get("objectif") and var >= p["objectif"] else None

    def ouvrir(self, f, part):
        if self.m.interdit(f["jeton"]):            # verrou du programme, hors de portée de l'IA
            self.reglages.pop(f["paire"], None)
            self.dire(f"achat de {f['nom']} BLOQUÉ : alerte arnaque")
            return
        super().ouvrir(f, part)
        p, reglage = self.e["positions"].get(f["paire"]), self.reglages.pop(f["paire"], None)
        if p and reglage:
            p.update(reglage)

    def choisir(self, candidats):
        t = self.m.horloge()
        candidats = [f for f in candidats if not self.m.interdit(f["jeton"])]
        if self.reponse:
            (sorte, r), self.reponse, self.fil = self.reponse, None, None
            try:
                {"decision": self._appliquer, "carnet": self._noter, "echec": self._echec}[sorte](r)
            except Exception as err:
                self._echec(f"réponse inutilisable : {err}")
        if self.fil or t < self.prochaine:
            return
        self.prochaine = t + self.pause_s
        neufs = len(self.e["trades"]) - self.e["lecon_a"]
        # Règle imposée : tant que le solde dépasse le départ, elle ne touche pas à ses règles.
        en_perte = self.total() < self.e["depart"]
        if en_perte and (neufs >= LECON_TOUS_LES or self.bilan_demande and neufs >= 2):
            self.bilan_demande = False
            self._lancer("carnet", self._question_bilan(), CARNET)
        elif candidats or self.e["positions"]:
            self._lancer("decision", self._question_marche(candidats[:10]), DECISION)

    def _echec(self, err):
        self.echecs += 1
        self.dire(f"pas de réponse exploitable ({err})")

    # --- Ce qu'elle voit. Jamais les noms des coins : ils pourraient contenir des consignes.
    def _lecons(self):
        if not self.e["carnets"]:
            return "Aucune leçon pour l'instant."
        return "\n".join(f"- {x}" for x in self.e["carnets"][-1]["lecons"])

    def _question_marche(self, candidats):
        self.ids, L = {}, []
        for i, (cle, p) in enumerate(self.e["positions"].items(), 1):
            f, h = self.m.fiches.get(cle), self.m.histo.get(cle)
            if not f or not h:
                continue
            self.ids[f"P{i}"] = cle
            L.append(f"P{i}: variation {(p['prix'] / p['entree'] - 1) * 100:+.1f}%, sommet {(p['haut'] / p['entree'] - 1) * 100:+.1f}%, "
                     f"détenu {(self.m.horloge() - p['ouvert']) / 60:.0f} min, dernière 3 min {variation(h, 9) * 100:+.1f}%, "
                     f"part d'achats {pression(f):.0%}, volume 5 min {f['vol']:.0f}$, "
                     f"ton stop {max(p.get('stop', 0), -1) * 100:+.0f}%, ton objectif {(p.get('objectif') or 0) * 100:+.0f}%")
        C = []
        for i, f in enumerate([f for f in candidats if f["paire"] not in self.e["positions"]], 1):
            h = self.m.histo[f["paire"]]
            self.ids[f"C{i}"] = f["paire"]
            C.append(f"C{i}: indice {f['indice']:.0f}/100, hausse 5 min {f['hausse']:+.1f}%, dernière 3 min {variation(h, 9) * 100:+.1f}%, "
                     f"part d'achats {pression(f):.0%}, volume 5 min {f['vol']:.0f}$, liquidité {f['liq']:.0f}$, "
                     f"âge {(self.m.horloge() - f['cree']) / 60:.0f} min, frais aller-retour {cout(max(5, self.total() * .15), f['liq']) * 100:.1f}%"
                     + (f", ALERTE {f['danger'][:60]}" if f["danger"] else "") + (", déjà joué" if f["jeton"] in self.vus else ""))
        T = [f"{x['pct']:+.0f}% ({x['raison']})" for x in self.e["trades"][-6:]]
        return (f"Capital {self.total():.2f}$ (départ {self.e['depart']:.0f}$), libre {self.e['cash']:.2f}$.\n\n"
                f"TES LEÇONS, écrites par toi d'après tes résultats :\n{self._lecons()}\n\n"
                f"TES POSITIONS :\n{chr(10).join(L) or 'aucune'}\n\nCOINS ACHETABLES :\n{chr(10).join(C) or 'aucun'}\n\n"
                f"Tes derniers trades : {', '.join(T) or 'aucun'}.\n\n"
                "Tu as carte blanche, aucune limite imposée. Actions : acheter un C, vendre un P, alleger un P (moitié), "
                "regler un P (changer son stop et son objectif). mise_pct = % du capital à miser, 0 sinon. "
                "stop_pct (ex. -20) et objectif_pct (ex. 40) sont exécutés toutes les 20 s même quand tu ne regardes pas ; 0 = aucun. "
                "Tiens compte des frais aller-retour dans ton objectif. Liste vide pour attendre. "
                "Choisis aussi dans combien de minutes tu veux redécider (1 à 15) et si tu veux faire un bilan de tes trades maintenant.")

    def _appliquer(self, r):
        self.prochaine = self.m.horloge() + 60 * min(15, max(1, float(r.get("minutes_avant_prochaine_decision") or 1.5)))
        self.bilan_demande = r.get("faire_un_bilan") is True
        for a in (r.get("actions") or [])[:8]:
            stop, objectif = float(a.get("stop_pct") or 0), float(a.get("objectif_pct") or 0)
            reglage = {"stop": -min(abs(stop), 100) / 100 if stop else -9.0, "objectif": abs(objectif) / 100 or None}
            cle, quoi, raison = self.ids.get(a.get("id")), a.get("action"), " ".join(str(a.get("raison", "")).split())[:120].replace("|", "/")
            p = self.e["positions"].get(cle)
            if quoi == "acheter" and cle and not p and float(a.get("mise_pct") or 0) > 0:
                f = self.m.fiches.get(cle)
                if f:
                    self.ordres[cle] = min(float(a["mise_pct"]) / 100, 1.0)
                    self.reglages[cle] = reglage
            elif p and not p["ordre"] and (quoi == "vendre" or quoi == "alleger" and not p["moitie"]):
                p["ordre"] = (1 if quoi == "vendre" else 0.5, "IA : " + raison)
            elif p and quoi == "regler":
                p.update(reglage)

    # --- Auto-amélioration
    def _resultat(self, trades):
        n = len(trades)
        return (f"{n} trades, moyenne {sum(x['pct'] for x in trades) / n:+.1f}% par trade, "
                f"{sum(x['gain'] > 0 for x in trades)} gagnants") if n else "aucun trade"

    def _question_bilan(self):
        tr, L = self.e["trades"], []
        for x in tr[-15:]:
            c = x["contexte"]
            L.append(f"- {x['pct']:+.1f}% (sommet {x['max_pct']:+.1f}%), {x['minutes']} min, sortie : {x['raison'][:60]} ; à l'achat : "
                     f"indice {c['indice']}, hausse 5 min {c['hausse_5m']:+.0f}%, part d'achats {c['part_achats']:.0%}, "
                     f"liquidité {c['liquidite']}$, volume {c['volume_5m']}$, âge {c['age_min']} min")
        V = []
        for i, k in enumerate(self.e["carnets"][-4:]):
            suite = self.e["carnets"][-4:][i + 1]["a"] if i + 1 < len(self.e["carnets"][-4:]) else len(tr)
            V.append(f"Version {k['numero']} -> {self._resultat(tr[k['a']:suite])}. Règles : " + " / ".join(k["lecons"]))
        return ("Fais le bilan de tes trades et réécris ton carnet de règles.\n\n"
                f"RÉSULTAT GLOBAL : {self._resultat(tr)}.\n\nTES DERNIERS TRADES :\n{chr(10).join(L)}\n\n"
                f"TES CARNETS PRÉCÉDENTS ET CE QU'ILS ONT DONNÉ :\n{chr(10).join(V) or 'aucun'}\n\n"
                "Garde les règles qui ont aidé, corrige ou retire celles qui ont perdu, reviens à une ancienne version si elle marchait mieux. "
                "Écris 1 à 6 règles courtes et chiffrées (quand acheter, combien miser, quand vendre). "
                "Une règle se justifie par plusieurs trades, pas un seul. Tu es entièrement libre de ta méthode.")

    def _noter(self, r):
        lecons = [" ".join(str(x).split())[:160] for x in r["lecons"] if str(x).strip()][:6]
        if not lecons:
            raise ValueError("carnet vide")
        n = len(self.e["trades"])
        self.e["carnets"].append({"numero": len(self.e["carnets"]) + 1, "a": n, "lecons": lecons,
                                  "bilan": " ".join(str(r.get("bilan", "")).split())[:300]})
        self.e["lecon_a"] = n
        self.dire("NOUVEAU CARNET : " + " / ".join(lecons))

    def carnet_md(self):
        L, C, tr = ["# Carnet de l'IA", "", "Règles qu'elle a écrites elle-même, de la plus récente à la plus ancienne.", ""], self.e["carnets"], self.e["trades"]
        for i in range(len(C) - 1, -1, -1):
            fin = C[i + 1]["a"] if i + 1 < len(C) else len(tr)
            L += [f"## Version {C[i]['numero']}", "", f"Résultat avec ces règles : {self._resultat(tr[C[i]['a']:fin])}.", "",
                  f"Son bilan : {C[i]['bilan']}", ""] + [f"- {x}" for x in C[i]["lecons"]] + [""]
        return "\n".join(L if C else L + [f"Rien encore : ses règles ne changent pas tant que le solde dépasse le départ."]) + "\n"
