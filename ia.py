"""Stratégie confiée à une petite IA (modèle ouvert, exécuté sur la machine GitHub).

Carte blanche : elle fixe ses mises (jusqu'à tout le capital), ses stops, ses objectifs, son rythme,
et peut acheter un coin signalé dangereux. Avant chaque achat elle estime son gain ; après
chaque trade elle analyse l'écart et corrige ses règles si besoin. Seul interdit, demandé par le propriétaire : les coins « un seul détenteur ».
Seules restent les contraintes d'un vrai marché : frais, glissement, liquidité.
"""
import json
import os
import threading
import urllib.request

from marche import cout, heure, pression, variation
from strategies import Strategie

MODELE = os.environ.get("MODELE_IA", "qwen2.5:7b")
# Règles de la session n° 12, celles qui l'ont fait passer d'environ 100 $ à 171,78 $ le 26/12 entre 18:45 et 19:15.
DEPART = {"numero": 1, "a": 0, "bilan": "Règles reprises de la session n° 12, de 100 $ à 171,78 $.", "lecons": [
    "Acheter des coins jeunes (8 à 25 min) avec un indice d'au moins 70 et une hausse 5 min d'au moins +20 %",
    "Miser 60 à 80 % du capital par coin",
    "Objectif de +40 à +60 % et stop de -10 %",
    "Vendre entre 5 et 10 minutes après l'achat si l'objectif n'est pas atteint",
    "Éviter les coins d'indice inférieur à 50 : ils ont tendance à perdre",
    "Garder un coin 15 minutes au maximum",
]}

DECISION = {"type": "object", "required": ["actions", "minutes_avant_prochaine_decision", "faire_un_bilan"], "properties": {
    "minutes_avant_prochaine_decision": {"type": "number"}, "faire_un_bilan": {"type": "boolean"}, "actions": {"type": "array", "maxItems": 8, "items": {
    "type": "object", "required": ["id", "action", "gain_estime_pct", "mise_pct", "stop_pct", "objectif_pct", "raison"], "properties": {
        "id": {"type": "string"}, "action": {"type": "string", "enum": ["acheter", "vendre", "alleger", "regler"]},
        "gain_estime_pct": {"type": "number"}, "mise_pct": {"type": "number"}, "stop_pct": {"type": "number"}, "objectif_pct": {"type": "number"}, "raison": {"type": "string", "maxLength": 120}}}}}}
CARNET = {"type": "object", "required": ["analyse", "ce_qui_marche", "ce_qui_rate", "corriger", "lecons"], "properties": {
    "analyse": {"type": "string", "maxLength": 400}, "ce_qui_marche": {"type": "string", "maxLength": 200},
    "ce_qui_rate": {"type": "string", "maxLength": 200}, "corriger": {"type": "boolean"},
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
    part_liquidite = 1.0      # aucune limite : une grosse mise paie simplement plus de glissement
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
            self.dire(f"  estimation pour {f['nom']} : {p.get('estime', 0):+g} %")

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
        if neufs >= 1:                             # un bilan après chaque trade, gagnant ou perdant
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
                "Avant chaque achat, estime honnêtement ton résultat final dans gain_estime_pct (en % de la mise, frais déduits, tous risques compris) : "
                "il sera comparé au vrai résultat. Liste vide pour attendre. "
                "Choisis aussi dans combien de minutes tu veux redécider (1 à 15) et si tu veux faire un bilan de tes trades maintenant.")

    def _appliquer(self, r):
        self.prochaine = self.m.horloge() + 60 * min(15, max(1, float(r.get("minutes_avant_prochaine_decision") or 1.5)))
        self.bilan_demande = r.get("faire_un_bilan") is True
        for a in (r.get("actions") or [])[:8]:
            stop, objectif = float(a.get("stop_pct") or 0), float(a.get("objectif_pct") or 0)
            reglage = {"stop": -min(abs(stop), 100) / 100 if stop else -9.0, "objectif": abs(objectif) / 100 or None}
            estime = round(float(a.get("gain_estime_pct") or 0), 1)
            cle, quoi, raison = self.ids.get(a.get("id")), a.get("action"), " ".join(str(a.get("raison", "")).split())[:120].replace("|", "/")
            p = self.e["positions"].get(cle)
            if quoi == "acheter" and cle and not p and float(a.get("mise_pct") or 0) > 0:
                f = self.m.fiches.get(cle)
                if f:
                    self.ordres[cle] = min(float(a["mise_pct"]) / 100, 1.0)
                    self.reglages[cle] = {**reglage, "estime": estime, "pourquoi": raison}
            elif p and not p["ordre"] and (quoi == "vendre" or quoi == "alleger" and not p["moitie"]):
                p["ordre"] = (1 if quoi == "vendre" else 0.5, "IA : " + raison)
            elif p and quoi == "regler":
                p.update(reglage)

    # --- Auto-amélioration
    def _resultat(self, trades):
        n = len(trades)
        return (f"{n} trades, moyenne {sum(x['pct'] for x in trades) / n:+.1f}% par trade, "
                f"{sum(x['gain'] > 0 for x in trades)} gagnants") if n else "aucun trade"

    def encaisser(self, cle, part, raison, zero=False):
        p, n = self.e["positions"][cle], len(self.e["trades"])
        super().encaisser(cle, part, raison, zero)
        if len(self.e["trades"]) > n:
            self.e["trades"][-1].update(estime=p.get("estime", 0), pourquoi=p.get("pourquoi", ""))

    @staticmethod
    def _ligne(x):
        c = x["contexte"]
        return (f"- estimé {x.get('estime', 0):+g}%, obtenu {x['pct']:+.1f}% (écart {x['pct'] - x.get('estime', 0):+.1f}), au mieux {x['max_pct']:+.1f}%, "
                f"mise {x['mise']:.0f}$, résultat {x['gain']:+.2f}$, {x['minutes']} min, sortie : {x['raison'][:70]} ; à l'achat : indice {c['indice']}, "
                f"hausse 5 min {c['hausse_5m']:+.0f}%, part d'achats {c['part_achats']:.0%}, liquidité {c['liquidite']}$, volume {c['volume_5m']}$, âge {c['age_min']} min")

    def _question_bilan(self):
        tr, C = self.e["trades"], self.e["carnets"]
        neufs, avant = tr[self.e["lecon_a"]:], tr[:self.e["lecon_a"]][-12:]
        V = [f"Version {k['numero']} -> {self._resultat(tr[k['a']:C[i + 1]['a'] if i + 1 < len(C) else len(tr)])}. Règles : " + " / ".join(k["lecons"])
             for i, k in list(enumerate(C))[-4:]]
        nouveaux = "\n".join(self._ligne(x) + f". Ta raison à l'achat : {x.get('pourquoi', '')}" for x in neufs[-5:])
        anciens = "\n".join(self._ligne(x) for x in avant)
        return ("Un trade vient de se terminer. Compare ton estimation au vrai résultat et trouve pourquoi il y a un écart.\n\n"
                f"TRADE(S) À ANALYSER :\n{nouveaux}\n\nTRADES PRÉCÉDENTS :\n{anciens or 'aucun'}\n\n"
                f"Solde {self.total():.2f}$, départ {self.e['depart']:.0f}$. Global : {self._resultat(tr)}.\n\n"
                f"TES RÈGLES ACTUELLES (la dernière) ET LES PRÉCÉDENTES, AVEC LEUR RÉSULTAT :\n{chr(10).join(V)}\n\n"
                "analyse : pourquoi ce résultat, et pourquoi l'écart avec l'estimation (entrée trop tardive, mise, stop, objectif, coin dangereux, sortie trop tôt ou trop tard, malchance). "
                "ce_qui_marche et ce_qui_rate : d'après l'ensemble de tes trades. corriger : true seulement si une correction est utile pour le trade suivant, "
                "false si tes règles fonctionnent et que rien n'est à changer. lecons : tes règles complètes pour la suite (1 à 6, courtes, chiffrées, mise comprise), "
                "identiques si corriger vaut false. Tu es entièrement libre de ta méthode.")

    def _noter(self, r):
        n = len(self.e["trades"])
        texte = lambda k, m: " ".join(str(r.get(k, "")).split())[:m]
        neufs = self.e["trades"][self.e["lecon_a"]:]
        lecons = [" ".join(str(x).split())[:160] for x in r["lecons"] if str(x).strip()][:6]
        change = r.get("corriger") is True and bool(lecons) and lecons != self.e["carnets"][-1]["lecons"]
        self.e.setdefault("analyses", []).append({
            "heure": heure(self.m.horloge())[:5], "change": change, "analyse": texte("analyse", 400), "marche": texte("ce_qui_marche", 200), "rate": texte("ce_qui_rate", 200),
            "trades": [f"{x['coin']} : estimé {x.get('estime', 0):+g} %, obtenu {x['pct']:+.1f} % ({x['gain']:+.2f} $)" for x in neufs]})
        self.e["lecon_a"] = n
        if change:
            self.e["carnets"].append({"numero": len(self.e["carnets"]) + 1, "a": n, "lecons": lecons, "bilan": texte("analyse", 300)})
            self.dire("RÈGLES CORRIGÉES : " + " / ".join(lecons))
        else:
            self.dire("Bilan fait, règles gardées")

    def carnet_md(self):
        L, C, tr = ["# Carnet de l'IA", "", "Après chaque trade, elle compare son estimation au résultat, puis corrige ses règles si besoin.", ""], self.e["carnets"], self.e["trades"]
        for i in range(len(C) - 1, -1, -1):
            fin = C[i + 1]["a"] if i + 1 < len(C) else len(tr)
            L += [f"## Version {C[i]['numero']}", "", f"Résultat avec ces règles : {self._resultat(tr[C[i]['a']:fin])}.", "",
                  f"Son bilan : {C[i]['bilan']}", ""] + [f"- {x}" for x in C[i]["lecons"]] + [""]
        A = ["## Analyse de chaque trade", ""]
        for a in self.e.get("analyses", [])[-60:][::-1]:
            A += [f"**{a['heure']}, {' ; '.join(a['trades'])}**", "", f"- Pourquoi : {a['analyse']}", f"- Ce qui marche : {a['marche']}", f"- Ce qui rate : {a['rate']}",
                  f"- Décision : {'règles corrigées' if a['change'] else 'règles gardées'}", ""]
        return "\n".join(L + A) + "\n"
