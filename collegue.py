"""Nora, la collègue de Barjot. Ils discutent entre eux avec une petite IA locale ; leurs idées passent par le labo et l'examen, comme les autres.
Chaque séance est enregistrée mot pour mot dans arene/conversations."""
import json
import os
import threading
import time
import urllib.request
import datetime as dt
from pathlib import Path
from zoneinfo import ZoneInfo

import atelier as A

MODELE = os.environ.get("MODELE_IA", "qwen2.5:7b")
ATTENTE_DEPART = 60
PAUSE = 2400                    # secondes entre deux discussions
# Programme de recherche : un sujet par discussion, avec ce que le métier sait déjà.
PROGRAMME = {
    "les frais et l'exécution": "Un ordre placé coûte moins cher, mais il est surtout servi quand le prix part contre soi. L'avantage doit dépasser nettement les frais.",
    "suivre la tendance": "Les tendances gagnent rarement mais gros ; elles perdent souvent dans un marché sans direction. Couper vite et laisser courir est leur logique.",
    "le retour après un excès": "Après un mouvement brutal causé par un manque de liquidité, le prix revient parfois. S'il est causé par une vraie nouvelle, il continue.",
    "le volume et le flux d'ordres": "Un déséquilibre entre acheteurs et vendeurs agressifs pousse le prix à très court terme, puis l'effet s'efface vite.",
    "la volatilité": "La volatilité vient par vagues : un marché calme reste souvent calme, un marché agité reste agité. Les sorties de calme peuvent être violentes ou fausses.",
    "le Bitcoin et les autres cryptos": "Les cryptos bougent ensemble et le Bitcoin mène souvent. Un retard d'une autre crypto peut se rattraper, ou révéler une vraie faiblesse.",
    "les heures de la journée": "L'activité change selon les séances d'Asie, d'Europe et des États-Unis. Une même idée peut marcher à une heure et perdre à une autre.",
    "les niveaux de prix": "Supports, résistances et chiffres ronds attirent les ordres. On y voit des rebonds, mais aussi des fausses cassures qui piègent les traders.",
    "les sorties": "La même entrée peut gagner ou perdre selon la sortie. Un objectif trop proche paie surtout les frais ; un stop trop serré sort sur du bruit.",
    "les erreurs de jugement": "Tester beaucoup d'idées fait apparaître de faux gagnants par hasard. Peu de trades ne prouvent rien. Une règle simple survit mieux qu'une règle compliquée."}
ETAPES = (("Barjot", "Commente le dernier verdict du labo s'il y en a un, puis propose une hypothèse précise sur le sujet du jour et la raison de marché derrière."),
          ("Nora", "Cherche la faille : pourquoi cette hypothèse serait fausse, trop chère en frais, ou un coup de chance ? Dis quel résultat la réfuterait."),
          ("Barjot", "Réponds franchement à ses objections, corrige ton hypothèse ou change d'idée."),
          ("Nora", "Dis ce que vous retenez, propose une variante qui te paraît plus solide, et décide de ce que le labo doit tester."))
LIENS = {"confirmé par": "et", "additionné à": "+", "opposé à": "-", "le plus fort avec": "ou", "amplifié par": "x"}
CADRE = ("Le portefeuille est FICTIF, sur dix grandes cryptos, levier x50, trades de 5 minutes à 8 heures. Les frais coûtent 0,04 à 0,12 % du prix par trade : "
         "une bonne idée doit viser des mouvements bien plus grands. Parle comme une personne à un collègue proche : naturel, direct, en français, 80 mots au plus. "
         "Appuie-toi sur les faits donnés, n'invente aucun chiffre, contredis l'autre quand tu n'es pas d'accord.")
ROLES = {"Barjot": "Tu es Barjot, trader inventif et audacieux. Tu cherches de nouvelles idées, tu reconnais tes erreurs et tu demandes conseil à Nora. " + CADRE,
         "Nora": "Tu es Nora, sa collègue, spécialiste du risque, calme et sceptique. Tu cherches ce qui cloche, tu te méfies de la chance, puis tu aides à trouver mieux. " + CADRE}
TEXTE = {"type": "string", "maxLength": 220}
ACCORD = {"type": "object", "required": ["idees", "avis", "lecon_barjot", "lecon_nora"], "properties": {
    "idees": {"type": "array", "minItems": 2, "maxItems": 4, "items": {"type": "object", "required": ["hypothese", "premier", "minutes_premier", "lien", "second", "minutes_second", "sens"], "properties": {"hypothese": {"type": "string", "maxLength": 180},
        "premier": {"type": "string", "enum": list(A.DIRECTION)}, "minutes_premier": {"type": "integer", "enum": list(A.FEN)}, "lien": {"type": "string", "enum": list(LIENS)},
        "second": {"type": "string", "enum": list(A.DIRECTION)}, "minutes_second": {"type": "integer", "enum": list(A.FEN)}, "sens": {"type": "string", "enum": ["suivre", "contre"]}}}},
    "avis": {"type": "array", "maxItems": 9, "items": {"type": "object", "required": ["strategie", "confiance"], "properties": {"strategie": {"type": "string", "maxLength": 6}, "confiance": {"type": "integer", "minimum": 0, "maximum": 100}}}},
    "lecon_barjot": TEXTE, "lecon_nora": TEXTE}}


def demander(messages, schema=None, longueur=450):
    corps = {"model": MODELE, "stream": False, "keep_alive": "90m", "messages": messages, "options": {"temperature": 0.8, "num_ctx": 6144, "num_predict": longueur, "num_thread": 2}}
    if schema:
        corps["format"] = schema
    req = urllib.request.Request("http://127.0.0.1:11434/api/chat", json.dumps(corps).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=900) as r:
        return json.load(r)["message"]["content"]


class Duo:
    def __init__(self, etat=None, demander=demander):
        e = etat or {}
        self.dossier, self.seances = Path(os.environ.get("DOSSIER", "arene")) / "conversations", e.get("seances", [])
        self.demander = demander
        self.lecons = e.get("lecons", {"Barjot": [], "Nora": []})
        self.avis, self.bilan = e.get("avis", {}), e.get("bilan", [])          # bilan : [confiance de Nora, résultat obtenu en %]
        self.discussions, self.testees = e.get("discussions", 0), e.get("testees", 0)
        self.signatures, self.admises = e.get("signatures", []), e.get("admises", 0)
        self.carnet, self.etudes = e.get("carnet", []), e.get("etudes", {})      # hypothèses jugées ; nombre de discussions par sujet
        self.idees, self.erreurs, self.actif, self.derniere = [], 0, False, ""

    def etat(self):
        return {"lecons": self.lecons, "avis": self.avis, "bilan": self.bilan[-200:], "discussions": self.discussions, "testees": self.testees,
                "signatures": self.signatures[-300:], "carnet": self.carnet[-150:], "etudes": self.etudes, "seances": self.seances, "admises": self.admises}

    # --- Nora mérite-t-elle qu'on l'écoute ?
    def constater(self, confiance, obtenu):
        if confiance is not None:
            self.bilan.append([confiance, obtenu])

    def fiable(self):
        """Vrai si les stratégies dont elle se méfiait ont vraiment fait moins bien, et ont perdu."""
        contre, pour = [o for c, o in self.bilan if c < 50], [o for c, o in self.bilan if c >= 50]
        return len(contre) >= 8 and len(pour) >= 8 and sum(contre) < 0 and sum(contre) / len(contre) < sum(pour) / len(pour)

    def veto(self, ident):
        return self.fiable() and self.avis.get(ident, 100) < 50

    # --- Archives lisibles
    def archiver(self, sujet, fil, idees):
        """Une page par séance, dans l'ordre des dates."""
        t = dt.datetime.now(ZoneInfo("Europe/Brussels"))
        nom = f"{t:%Y-%m-%d_%Hh%M}.md"
        O = [f"# {sujet[0].upper() + sujet[1:]}", "", f"Séance du {t:%d/%m/%Y à %H:%M}", ""]
        for qui, texte in fil:
            O += [f"### {'🎲' if qui == 'Barjot' else '🔎'} {qui}", "", texte, ""]
        O += ["## Ce qu'ils demandent au labo", ""] + ([f"- {i['hypothese']} → {'suivre' if i['sens'] > 0 else 'jouer contre'} {A.lire(i['arbre'])}" for i in idees] or ["Rien de nouveau cette fois."])
        O += ["", "## Leurs leçons", ""] + [f"- **{q}** : {self.lecons[q][-1]}" for q in ("Barjot", "Nora") if self.lecons[q]] + ["", "[Toutes les conversations](README.md)"]
        self.dossier.mkdir(parents=True, exist_ok=True)
        (self.dossier / nom).write_text("\n".join(O) + "\n", encoding="utf-8")
        self.seances.append({"fichier": nom, "quand": f"{t:%d/%m à %H:%M}", "sujet": sujet})

    def sommaire(self):
        """La page d'accueil du dossier : les séances, puis les verdicts du labo."""
        signe = {"soutenue": "✅ soutenue", "réfutée": "❌ réfutée", "incertaine": "❔ incertaine"}
        O = ["# Conversations de Barjot et Nora", "", "Barjot cherche des idées, Nora cherche la faille, le labo tranche. Une séance environ toutes les 45 minutes.", "", "## Séances", ""]
        O += [f"- [{x['quand']} : {x['sujet']}]({x['fichier']})" for x in self.seances[::-1]] or ["La première séance arrive."]
        O += ["", "## Verdicts du labo", ""]
        if self.carnet:
            O += ["| Verdict | Hypothèse | Test | Réglages rentables | Au hasard |", "|---|---|---|---|---|"]
            O += [f"| {signe[x['verdict']]} | {x['hypothese'].replace('|', '/')} | {'suivre' if x['sens'] > 0 else 'jouer contre'} {x['formule']} | {x['vrai'] * 100:.0f} % | {x['faux'] * 100:.0f} % |" for x in self.carnet[-60:][::-1]]
        else:
            O.append("Aucune hypothèse jugée pour l'instant.")
        self.dossier.mkdir(parents=True, exist_ok=True)
        (self.dossier / "README.md").write_text("\n".join(O) + "\n", encoding="utf-8")

    # --- Discussion
    def sujet(self):
        """Le sujet le moins étudié ; à égalité, dans l'ordre du programme. Un sujet qui donne des résultats revient plus vite."""
        bons = {s: sum(x["sujet"] == s and x["verdict"] == "soutenue" for x in self.carnet) for s in PROGRAMME}
        return min(PROGRAMME, key=lambda s: self.etudes.get(s, 0) - min(3, bons[s]) * 0.5)

    def verdict(self, idee, part_vrai, part_faux, moyenne):
        """Jugement du labo : part des réglages rentables sur deux périodes, comparée au faux marché."""
        v = "incertaine" if moyenne is None else "soutenue" if part_vrai >= 0.25 and part_vrai >= part_faux + 0.2 and moyenne > 0 else "réfutée" if moyenne <= 0 and part_vrai <= part_faux + 0.05 else "incertaine"
        self.carnet.append({"sujet": idee["sujet"], "hypothese": idee["hypothese"], "formule": A.lire(idee["arbre"]), "sens": idee["sens"], "verdict": v,
                            "vrai": round(part_vrai, 2), "faux": round(part_faux, 2), "moyenne": None if moyenne is None else round(moyenne, 3)})

    def memoire_labo(self, sujet):
        choix = [x for x in self.carnet if x["sujet"] == sujet][-4:] + [x for x in self.carnet if x["sujet"] != sujet][-4:]
        return "\n".join(f"- [{x['verdict']}] {x['hypothese']} ({'suivre' if x['sens'] > 0 else 'jouer contre'} {x['formule']}) : rentable avec {x['vrai'] * 100:.0f} % des réglages, "
                         f"contre {x['faux'] * 100:.0f} % sur un marché au hasard ; " + ("trop peu de trades pour juger." if x["moyenne"] is None else f"{x['moyenne']:+.3f} % par trade.") for x in choix) or "Aucune hypothèse jugée pour l'instant."

    def discuter(self, faits, connus):
        fil, sujet = [], self.sujet()
        contexte = (f"Sujet du jour : {sujet}. Ce que le métier en sait : {PROGRAMME[sujet]}\n\nVerdicts du labo :\n{self.memoire_labo(sujet)}\n\nFaits du moment :\n{faits}")
        for qui, consigne in ETAPES:
            memoire = " ".join(self.lecons[qui][-6:]) or "Aucune pour l'instant."
            m = [{"role": "system", "content": ROLES[qui] + "\nTes leçons passées : " + memoire}, {"role": "user", "content": contexte}]
            m += [{"role": "assistant" if q == qui else "user", "content": t} for q, t in fil]
            m.append({"role": "user", "content": "(Consigne pour ta réponse : " + consigne + ")"})
            fil.append((qui, self.demander(m).strip()[:2500]))
        dialogue = "\n".join(f"{q} : {t}" for q, t in fil)
        m = [{"role": "system", "content": "Tu résumes fidèlement la décision commune de Barjot et Nora. Réponds uniquement avec le JSON demandé, en français."},
             {"role": "user", "content": f"{contexte}\n\nDiscussion :\n{dialogue}\n\nIndicateurs disponibles : " + ", ".join(f"{k} ({v})" for k, v in A.DIRECTION.items())
              + "\n\nDonne : de 2 à 4 expériences variées sur ce sujet, chacune avec son hypothèse en une phrase, sans refaire une expérience déjà réfutée ; l'avis de Nora sur chaque stratégie citée (0 = elle va perdre, 100 = elle va gagner) ; une leçon courte et concrète pour chacun."}]
        x, neuves = json.loads(self.demander(m, ACCORD, 900)), []
        for i in x["idees"]:
            if i["premier"] in A.DIRECTION and i["second"] in A.DIRECTION and i["minutes_premier"] in A.FEN and i["minutes_second"] in A.FEN and i["lien"] in LIENS:
                arbre = [LIENS[i["lien"]], [i["premier"], i["minutes_premier"]], [i["second"], i["minutes_second"]]]
                sens = 1 if i["sens"] == "suivre" else -1
                if not any(y["formule"] == A.lire(arbre) and y["sens"] == sens for y in self.carnet):
                    neuves.append({"sujet": sujet, "hypothese": " ".join(i["hypothese"].split())[:180], "arbre": arbre, "sens": sens})
        self.avis = {**{k: v for k, v in self.avis.items() if k in connus}, **{a["strategie"]: max(0, min(100, int(a["confiance"]))) for a in x["avis"] if a["strategie"] in connus}}
        for qui, k in (("Barjot", "lecon_barjot"), ("Nora", "lecon_nora")):
            t = " ".join(str(x[k]).split())[:220]
            if t and t not in self.lecons[qui]:
                self.lecons[qui] = (self.lecons[qui] + [t])[-20:]
        self.idees += neuves
        self.archiver(sujet, fil, neuves)
        self.discussions += 1
        self.etudes[sujet] = self.etudes.get(sujet, 0) + 1

    def demarrer(self, faits, connus):
        """faits() et connus() sont relus à chaque discussion."""
        def boucle():
            time.sleep(ATTENTE_DEPART)
            while self.actif:
                try:
                    self.discuter(faits(), connus())
                except Exception as err:
                    self.erreurs += 1
                    self.derniere = type(err).__name__
                fin = time.time() + PAUSE
                while self.actif and time.time() < fin:
                    time.sleep(2)
        self.actif = True
        threading.Thread(target=boucle, daemon=True).start()
