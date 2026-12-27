"""Simulateur top 50 crypto avec levier : une IA qui s'améliore, argent 100 % fictif, vrais prix.

Aucune fonction d'ordre réel, aucun portefeuille, aucune clé.
Mise fixe de 50 $ par trade. L'IA juge seule son levier (de 3 à 10), ses stops, ses objectifs et le nombre de positions.
Elle fait son bilan et réécrit ses règles après chaque trade, ou après 20 minutes sans position.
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
from marche import TECHNIQUE, Marche, fond

DOSSIER = Path(os.environ.get("DOSSIER", "arene"))
FRAIS = 0.0005                # 0,05 % de la position (mise x levier) par ordre ; l'écart achat/vente réel s'ajoute
FINANCEMENT = 0.0001 / 8 / 3600   # hypothèse : 0,01 % de la position toutes les 8 h, toujours payé
MAINTENANCE = 0.005           # liquidation quand il reste 0,5 % de la position
LEVIER_MIN, LEVIER_MAX = 3, 10

ESSAI_MIN = 8                 # trades perdants au total sur cette approche : changement obligatoire
PATIENCE = 1800               # pas de fermeture ni de retournement par l'IA avant 30 min
DEPART = {"approche": "suivi d'élan", "levier": 5, "numero": 1, "a": 0, "quand": "au départ", "causes": [], "bilan": "Bases de trader professionnel agressif données au départ. Mise fixe de 50 $. Levier, stop et objectif : à elle de juger.", "regles": [
    "Suivre l'élan : long si 1h et 4h montent, short si 1h et 4h baissent, avec un volume supérieur à la normale",
    "Prendre aussi les excès : short après une forte hausse si RSI au-dessus de 75, long après une forte chute si RSI sous 25",
    "Garder plusieurs positions ouvertes sur des coins différents, et pas toutes dans le même sens",
    "Fermer vite un trade dont l'élan 15min et 1h se retourne, et réutiliser les 50$ sur une meilleure occasion",
]}
BILAN_TOUS_LES = 1            # une leçon après chaque trade
MISE = 50                     # mise fixe par trade, avant levier (demandé par le propriétaire)


def heure(t):
    return datetime.fromtimestamp(t, ZoneInfo("Europe/Brussels")).strftime("%H:%M")


def jour(t):
    return datetime.fromtimestamp(t, ZoneInfo("Europe/Brussels")).strftime("%d/%m %H:%M")


def prix(x):
    return f"{x:,.2f} $".replace(",", " ") if x >= 100 else f"{x:.4g} $" if x >= 0.001 else f"{x:.8f} $"


ACTIVATION = 0.002            # le suiveur ne s'active que s'il protège au moins +0,2 % du prix : frais couverts


def suiveur(p):
    """Recul accepté depuis le sommet. Fixé par la stratégie, sinon la moitié de l'objectif (0,6 % au moins)."""
    return p.get("suiveur") or max(0.006, (p["objectif"] or 0.03) / 2)


class Compte:
    def __init__(self, nom, marche, capital, etat=None, bavard=False):
        self.nom, self.m, self.bavard, self.approche = nom, marche, bavard, ""
        self.e = etat or {"depart": capital, "libre": capital, "positions": {}, "operations": [], "trades": []}

    def valeur(self, c):
        """Ce qui revient si on ferme maintenant : mise + gain ou perte x levier - frais. Jamais négatif."""
        p = self.e["positions"][c]
        return max(0.0, self._reste(c, p))

    def sortie(self, c, p):
        achat, vente = self.m.cote.get(c, (p["entree"], p["entree"]))
        return vente if p["sens"] > 0 else achat

    def variation(self, c):
        """Variation du prix dans le sens de la position, sans levier."""
        p = self.e["positions"][c]
        return (self.sortie(c, p) / p["entree"] - 1) * p["sens"]

    def _reste(self, c, p):
        taille = p["mise"] * p["levier"]
        financement = taille * FINANCEMENT * (self.m.horloge() - p["ouvert"]) if p["levier"] > 1 else 0
        # L'entrée se fait au prix vendeur et la sortie au prix acheteur (ou l'inverse en short) : le spread réel est donc payé.
        return p["mise"] + taille * (self.sortie(c, p) / p["entree"] - 1) * p["sens"] - 2 * taille * FRAIS - financement

    def total(self):
        return self.e["libre"] + sum(self.valeur(c) for c in self.e["positions"])

    def couts(self, c, p):
        """Ce que la position coûte, en dollars : frais, financement, spread."""
        taille, (achat, vente) = p["mise"] * p["levier"], self.m.cote.get(c, (1, 1))
        return {"frais": 2 * taille * FRAIS, "financement": taille * FINANCEMENT * (self.m.horloge() - p["ouvert"]) if p["levier"] > 1 else 0,
                "spread": taille * (achat - vente) / achat}

    def couts_totaux(self):
        L = [x["couts"] for x in self.e["trades"]] + [self.couts(c, p) for c, p in self.e["positions"].items()]
        return {k: sum(x[k] for x in L) for k in ("frais", "financement", "spread")}

    def _noter(self, sorte, c, montant, gain=None):
        libre = self.e["libre"] + montant
        if libre < -0.005:
            raise RuntimeError(f"dépense de {-montant:.2f} $ pour {self.e['libre']:.2f} $ libres")
        self.e["libre"] = max(0.0, libre)
        t = self.m.horloge()
        self.e["operations"].append({"quand": jour(t), "sorte": sorte, "coin": c, "montant": montant, "gain": gain})
        if self.bavard:
            fond(f"{heure(t)}  {sorte:<5}  {c:<8} {montant:+9.2f} $" + ("" if gain is None else f"   résultat {gain:+.2f} $"), flush=True)

    def ouvrir(self, c, mise, sens=1, levier=1, stop=0.0, objectif=0.0, raison=""):
        if c in self.e["positions"] or c not in self.m.cote or mise > self.e["libre"] + 0.005:
            return False
        self._noter(("LONG" if sens > 0 else "SHORT") + f" x{levier:g}" if levier > 1 else "ACHAT", c, -mise)
        self.e["positions"][c] = {"mise": mise, "sens": sens, "levier": levier, "entree": self.m.cote[c][0 if sens > 0 else 1], "mieux": 0.0,
                                  "ouvert": self.m.horloge(), "stop": stop, "objectif": objectif, "raison": raison, "approche": self.approche,
                                  "contexte": self.m.mesures.get(c, {})}
        return True

    def fermer(self, c, raison):
        """Toujours la position entière."""
        recu, var = self.valeur(c), self.variation(c)
        p = self.e["positions"].pop(c)
        couts = self.couts(c, p)
        gain, t = recu - p["mise"], self.m.horloge()
        self._noter("FERMÉ", c, recu, gain)
        self.e["trades"].append({"coin": c, "sens": p["sens"], "levier": p["levier"], "pct": gain / p["mise"] * 100, "prix_pct": var * 100,
                                 "gain": gain, "mise": p["mise"], "raison": raison, "minutes": round((t - p["ouvert"]) / 60), "estime": p.get("estime", 0), "pourquoi": p["raison"], "approche": p.get("approche", ""),
                                 "mieux_pct": p["mieux"] * 100, "stop": p["stop"], "objectif": p["objectif"], "contexte": p["contexte"],
                                 "couts": couts, "ferme": t, "prix_sortie": self.sortie(c, p), "apres_pct": None})

    def surveiller(self, liquidation_seule=False):
        for c, p in list(self.e["positions"].items()):
            var = self.variation(c)
            p["mieux"] = max(p["mieux"], var)
            if p["levier"] > 1 and self._reste(c, p) <= MAINTENANCE * p["mise"] * p["levier"]:
                self._liquider(c)
            elif liquidation_seule:
                continue
            elif p["stop"] and var <= -p["stop"]:
                self.fermer(c, f"stop à -{p['stop'] * 100:g} %")
            elif p["mieux"] >= suiveur(p) + ACTIVATION and var <= p["mieux"] - suiveur(p):
                self.fermer(c, f"suiveur : sorti à {var * 100:+.2f} % après un sommet à {p['mieux'] * 100:+.2f} %")
            elif p["objectif"] and var >= p["objectif"]:
                self.fermer(c, f"objectif à +{p['objectif'] * 100:g} %")

    def _liquider(self, c):
        """Toute la mise est perdue, comme sur une vraie plateforme."""
        ancienne, self.valeur = self.valeur, lambda _: 0.0
        try:
            self.fermer(c, "LIQUIDÉ : mise entière perdue")
        finally:
            self.valeur = ancienne

    def suivre_apres(self):
        """30 min après chaque sortie : le prix serait-il allé dans le bon sens ? Sert à juger les stops."""
        t = self.m.horloge()
        for x in self.e["trades"][-30:]:
            if x["apres_pct"] is None and t - x["ferme"] >= 1800 and x["coin"] in self.m.cote:
                x["apres_pct"] = (self.m.cote[x["coin"]][1] / x["prix_sortie"] - 1) * 100 * x["sens"]


def pnl(compte, c):
    p = compte.e["positions"][c]
    g = compte.valeur(c) - p["mise"]
    return g, g / p["mise"] * 100


def ecran(a):
    """Le direct : le solde, puis les trades ouverts. Rien d'autre."""
    s, P = a.ia, a.ia.e["positions"]
    L = ["", "━" * 30, f"{heure(a.m.horloge())}   SOLDE  {s.total():.2f} $", f"        libre  {s.e['libre']:.2f} $", "━" * 30]
    for c in sorted(P, key=lambda c: -pnl(s, c)[0]):
        p, (g, pc) = P[c], pnl(s, c)
        verrou = "  🔒" if p["mieux"] >= suiveur(p) + ACTIVATION else ""
        L += [f"{'🟢' if g >= 0 else '🔴'} {c}  {'LONG' if p['sens'] > 0 else 'SHORT'} x{p['levier']:g}   PNL {g:+.2f} $ ({pc:+.0f} %){verrou}",
              f"   {prix(p['entree'])} → {prix(s.sortie(c, p))}   misé {p['mise']:.0f} $"]
    print("\n".join(L if P else L + ["Aucun trade ouvert."]), flush=True)


def page_simple(a, en_cours):
    s, P = a.ia, a.ia.e["positions"]
    gain = sum(pnl(s, c)[0] for c in P)
    L = [f"# Solde : {s.total():.2f} $", "", f"Argent libre : **{s.e['libre']:.2f} $**. PNL des trades ouverts : **{gain:+.2f} $**. "
         + (f"Mis à jour à {heure(a.m.horloge())}." if en_cours else "En pause."), ""]
    if P:
        L += ["| Trade | Entrée → actuel | Misé | PNL |", "|---|---|---|---|"]
        for c in sorted(P, key=lambda c: -pnl(s, c)[0]):
            p, (g, pc) = P[c], pnl(s, c)
            verrou = " 🔒" if p["mieux"] >= suiveur(p) + ACTIVATION else ""
            L.append(f"| **{c}** {'Long' if p['sens'] > 0 else 'Short'} x{p['levier']:g} | {prix(p['entree'])} → {prix(s.sortie(c, p))} | {p['mise']:.0f} $ | "
                     f"{'🟢' if g >= 0 else '🔴'} **{g:+.2f} $** ({pc:+.1f} %){verrou} |")
        L += ["", "🔒 = stop suiveur actif : une partie du gain est protégée."]
    else:
        L.append("Aucun trade ouvert.")
    return "\n".join(L + ["", "[Détails : historique, stratégies, frais, comparaisons](details.md)"]) + "\n"


class Arene:
    def __init__(self, capital, marche, etat=None, demander=ia.demander, en_fil=True):
        etat = etat or {}
        self.m, self.demander, self.en_fil = marche, demander, en_fil
        self.ia = Compte("IA", marche, capital, etat.get("ia"), bavard=True)
        self.hasard = Compte("Hasard", marche, capital, etat.get("hasard"))
        self.btc = Compte("Garder du Bitcoin", marche, capital, etat.get("btc"))
        self.jumeaux = etat.get("jumeaux", {})            # coin de l'IA -> coin tiré au sort
        self.carnets, self.analyses = etat.get("carnets") or [dict(DEPART)], etat.get("analyses", [])
        for k in self.carnets:
            k.setdefault("approche", "suivi d'élan")
            k.setdefault("levier", 4)                        # « levier à 3 ou 4 », écrit par l'IA dans ses règles du 27/12
        self.ia.approche = self.carnets[-1]["approche"]
        self.menage = etat.get("menage", not etat)          # fermer une fois les trades d'avant les règles du 27/12
        self.secondes, self.bilan_a = etat.get("secondes", 0), etat.get("bilan_a", 0)
        self.fil = self.reponse = None
        self.prochaine, self.dernier_achat = 0, marche.horloge()
        self.appels = self.echecs = 0
        self.derniere = "pas encore de décision"

    def etat(self):
        return {"ia": self.ia.e, "hasard": self.hasard.e, "btc": self.btc.e, "jumeaux": self.jumeaux,
                "carnets": self.carnets, "analyses": self.analyses[-200:], "menage": self.menage, "secondes": self.secondes, "bilan_a": self.bilan_a}

    # --- Un relevé, toutes les 20 s
    def releve(self):
        if not self.m.coter():
            return
        if not self.btc.e["operations"]:
            self.btc.ouvrir("BTC", self.btc.e["libre"])
        self.ia.surveiller()
        if not self.menage:
            self.menage = True
            for c in [c for c, p in self.ia.e["positions"].items() if not p.get("approche") and c in self.m.cote]:
                self.ia.fermer(c, "ménage : trade d'avant les nouvelles règles")
            self.bilan_a = len(self.ia.e["trades"])            # pas une leçon : ce n'est pas l'IA qui a fermé
        self.ia.suivre_apres()
        self.hasard.surveiller(liquidation_seule=True)
        self._penser()
        for c in list(self.jumeaux):           # le hasard vend en même temps que l'IA
            if c not in self.ia.e["positions"]:
                self._fermer_jumeau(c)

    def _fermer_jumeau(self, c):
        j = self.jumeaux.pop(c, None)
        if j in self.hasard.e["positions"]:
            self.hasard.fermer(j, "en même temps que l'IA")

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
        bloquee = not self.ia.e["positions"] and t - self.dernier_achat > 1200
        if neufs >= BILAN_TOUS_LES or bloquee:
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
        fond(f"{heure(self.m.horloge())}  IA sans réponse exploitable ({err})", flush=True)

    # --- Décider
    def question_marche(self):
        L = ["coin | 15min | 1h | 4h | 24h | RSI | place dans les 24h (0=bas,100=haut) | volume/normal | agitation 1h"]
        # Les 25 qui bougent le plus maintenant, parmi les 50 : réponse plus rapide, donc plus de décisions.
        actifs = sorted((c for c in self.m.coins if c in self.m.mesures and c in self.m.cote),
                        key=lambda c: -(abs(self.m.mesures[c]["h1"]) + abs(self.m.mesures[c]["m15"])) * min(3, max(0.5, self.m.mesures[c]["volume"])))[:25]
        for c in actifs + [c for c in self.ia.e["positions"] if c not in actifs]:
            x = self.m.mesures.get(c)
            if x and c in self.m.cote:
                L.append(f"{c} | {x['m15']:+.1f} | {x['h1']:+.1f} | {x['h4']:+.1f} | {x['h24']:+.1f} | {x['rsi']:.0f} | {x['place']:.0f} | {x['volume']:.1f} | {x['agitation']:.1f}")
        P = []
        for c, p in self.ia.e["positions"].items():
            x = self.m.mesures.get(c, {"h1": 0, "h4": 0})
            P.append(f"{c} {'long' if p['sens'] > 0 else 'short'} x{p['levier']:g}: prix {self.ia.variation(c) * 100:+.2f}% dans ton sens (au mieux {p['mieux'] * 100:+.2f}%), "
                     f"résultat {(self.ia.valeur(c) / p['mise'] - 1) * 100:+.1f}% de la mise, depuis {(self.m.horloge() - p['ouvert']) / 60:.0f} min, misé {p['mise']:.0f}$, "
                     f"stop -{p['stop'] * 100:g}%, objectif +{p['objectif'] * 100:g}%, marché 1h {x['h1']:+.1f}% 4h {x['h4']:+.1f}%")
        T = [f"{x['coin']} {x['pct']:+.1f}%" for x in self.ia.e["trades"][-8:]]
        regles = "\n".join("- " + r for r in self.carnets[-1]["regles"]) if self.carnets else "Aucune pour l'instant."
        return (f"MARCHÉ (variations en %) :\n{chr(10).join(L)}\n\nTES RÈGLES, écrites par toi d'après tes résultats :\n{regles}\n\n"
                f"TON APPROCHE DU MOMENT : {self.ia.approche}, {ia.APPROCHES[self.ia.approche]}.\n\n"
                f"Capital {self.ia.total():.2f}$ (départ {self.ia.e['depart']:.0f}$), libre {self.ia.e['libre']:.2f}$.\n"
                f"TES POSITIONS :\n{chr(10).join(P) or 'aucune'}\nDerniers trades : {', '.join(T) or 'aucun'}.\n\n"
                "Actions : long ou short sur un coin du tableau, fermer une position (toujours en entier), ou regler son stop et son objectif. "
                f"Le levier est celui de tes règles : {self.carnets[-1]['levier']}. Tu ne peux ni fermer ni retourner un trade de moins de 30 minutes. La mise est fixe : {MISE}$ par trade, avant levier. "
                f"Tu peux ouvrir {int((self.ia.e['libre'] + 0.005) // MISE)} position(s) de plus maintenant ; pour en ouvrir d'autres, ferme d'abord. "
                "stop_pct et objectif_pct = mouvement du PRIX en %, "
                "avant levier, exécutés automatiquement. 0 = aucun. Sans stop, un mouvement d'environ 100 / levier % contre toi efface toute la mise. "
                "Tu juges seul du levier, du stop et de l'objectif. Liste vide pour attendre. Dis dans combien de minutes tu veux redécider (1 à 5). "
                "Avant chaque entrée, estime ton résultat final dans gain_estime_pct (en % de la mise, frais déduits) : il sera comparé au vrai résultat.")

    def _appliquer(self, r):
        self.prochaine = self.m.horloge() + 60 * min(5, max(1, float(r.get("minutes_avant_prochaine_decision") or 2)))
        faits = [f"{a.get('action')} {str(a.get('coin', ''))[:12]}" for a in (r.get("actions") or [])[:6]]
        self.derniere = f"{heure(self.m.horloge())}, {', '.join(faits) or 'attendre'} ; prochaine décision vers {heure(self.prochaine)}".replace("|", "/")
        fond(f"{heure(self.m.horloge())}  IA : {self.derniere}", flush=True)
        for a in (r.get("actions") or [])[:6]:
            c, quoi = str(a.get("coin", "")).upper().strip(), a.get("action")
            raison = " ".join(str(a.get("raison", "")).split())[:120].replace("|", "/")
            stop, objectif = min(abs(float(a.get("stop_pct") or 0)), 99) / 100, abs(float(a.get("objectif_pct") or 0)) / 100
            if quoi in ("long", "short") and c in self.m.coins:
                sens, levier = (1 if quoi == "long" else -1), self.carnets[-1]["levier"]     # le levier de ses règles, pas celui du moment
                p = self.ia.e["positions"].get(c)
                if p and p["sens"] != sens and self.m.horloge() - p["ouvert"] < PATIENCE:
                    continue
                if p and p["sens"] != sens:            # ordre inverse : on ferme d'abord, comme sur une vraie plateforme
                    self.ia.fermer(c, f"IA, ordre inverse : {raison}")
                    self._fermer_jumeau(c)
                if self.ia.ouvrir(c, MISE, sens, levier, stop, objectif, raison):
                    self.ia.e["positions"][c]["estime"] = round(float(a.get("gain_estime_pct") or 0), 1)
                    self.dernier_achat = self.m.horloge()
                    j = random.choice([x for x in self.m.coins if x in self.m.cote and x not in self.hasard.e["positions"]])
                    if self.hasard.ouvrir(j, MISE, random.choice((1, -1)), levier):
                        self.jumeaux[c] = j
            elif c in self.ia.e["positions"]:
                if quoi == "fermer" and self.m.horloge() - self.ia.e["positions"][c]["ouvert"] >= PATIENCE:
                    self.ia.fermer(c, "IA : " + raison)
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

    def statistiques(self):
        """Faits calculés par le programme : l'IA apprend sur des chiffres, pas sur des impressions."""
        def ligne(nom, tr):
            return f"{nom} : {self.resume(tr)}" if tr else ""
        T = self.ia.e["trades"]
        suit = lambda x: x["contexte"] and x["contexte"]["h1"] * x["sens"] > 0 and x["contexte"]["h4"] * x["sens"] > 0
        L = [ligne("long", [x for x in T if x["sens"] > 0]), ligne("short", [x for x in T if x["sens"] < 0]),
             ligne("dans le sens de 1h et 4h", [x for x in T if suit(x)]), ligne("contre 1h ou 4h", [x for x in T if x["contexte"] and not suit(x)]),
             ligne("levier 3 à 5", [x for x in T if x["levier"] <= 5]), ligne("levier 6 à 10", [x for x in T if x["levier"] > 5]),
             ligne("moins de 15 min", [x for x in T if x["minutes"] < 15]), ligne("15 min et plus", [x for x in T if x["minutes"] >= 15]),
             ligne("sortie au stop suiveur", [x for x in T if x["raison"].startswith("suiveur")]), ligne("sortie au stop", [x for x in T if x["raison"].startswith("stop")]), ligne("sortie à l'objectif", [x for x in T if x["raison"].startswith("objectif")]),
             ligne("sortie décidée par toi", [x for x in T if x["raison"].startswith("IA")])]
        return "\n".join("- " + x for x in L if x) or "- aucun trade"

    def approches(self):
        G = {a: [x for x in self.ia.e["trades"] if x.get("approche") == a] for a in ia.APPROCHES}
        return sorted(((a, t) for a, t in G.items() if t), key=lambda z: -sum(x["pct"] for x in z[1]) / len(z[1]))

    def doit_changer(self):
        """L'approche en cours perd après assez de trades : le programme impose d'en essayer une autre."""
        tr = [x for x in self.ia.e["trades"][self.carnets_debut():] if x.get("approche") == self.ia.approche]
        return len(tr) >= ESSAI_MIN and sum(x["gain"] for x in tr) <= 0

    def carnets_debut(self):
        """Premier trade depuis le dernier changement d'approche."""
        a = self.carnets[-1]["a"]
        for k in reversed(self.carnets):
            if k["approche"] != self.ia.approche:
                break
            a = k["a"]
        return a

    def prochaine_approche(self):
        G = dict(self.approches())
        jamais = [a for a in ia.APPROCHES if a not in G and a != self.ia.approche]
        return jamais[0] if jamais else next(a for a, _ in self.approches() if a != self.ia.approche)

    def question_bilan(self):
        L = []
        for x in self.ia.e["trades"][-15:]:
            k = x["contexte"]
            suite = "" if x["apres_pct"] is None else f" ; 30 min après la sortie, le prix a fait {x['apres_pct']:+.2f}% dans ton sens"
            L.append(f"- {'GAGNÉ' if x['gain'] > 0 else 'PERDU'} {x['coin']} {'long' if x['sens'] > 0 else 'short'} x{x['levier']:g} : estimé {x.get('estime', 0):+g}%, obtenu {x['pct']:+.1f}% de la mise ({x['gain']:+.2f}$), "
                     f"prix {x['prix_pct']:+.2f}% (au mieux {x['mieux_pct']:+.2f}%), frais et spread {sum(x['couts'].values()) / x['mise'] * 100:.1f}% de la mise, {x['minutes']} min, sortie : {x['raison'][:70]}, stop -{x['stop'] * 100:g}% objectif +{x['objectif'] * 100:g}%{suite}"
                     + (f" ; à l'entrée : 1h {k['h1']:+.1f}%, 4h {k['h4']:+.1f}%, 24h {k['h24']:+.1f}%, RSI {k['rsi']:.0f}, volume x{k['volume']:.1f}, agitation {k['agitation']:.1f}%" if k else ""))
        V = [f"Version {k['numero']} -> {self.resume(tr)}. Règles : {' / '.join(k['regles'])}" for k, tr in list(self._versions())[-4:]]
        return (f"Fais le bilan de tes trades. Cherche ce qui a marché, ce qui a raté et pourquoi, puis améliore ta façon de faire.\n\nGLOBAL : {self.resume(self.ia.e['trades'])}.\n"
                f"CE QUI GAGNE ET CE QUI PERD, calculé sur tous tes trades :\n{self.statistiques()}\n\n"
                f"APPROCHES ESSAYÉES, de la meilleure à la pire :\n{chr(10).join('- ' + a + ' : ' + self.resume(t) for a, t in self.approches()) or 'aucune'}\n"
                f"APPROCHES POSSIBLES : {' ; '.join(a + ' = ' + d for a, d in ia.APPROCHES.items())}.\n"
                + (f"CONSIGNE : {self.ia.approche} perd, change d'approche maintenant.\n\n" if self.doit_changer() else f"CONSIGNE : garde {self.ia.approche}, ajuste ses règles.\n\n") +
                f"DERNIERS TRADES, le plus récent en bas ({len(self.ia.e['trades']) - self.bilan_a} nouveau(x)) :\n{chr(10).join(L)}\n\nTES RÈGLES PRÉCÉDENTES ET LEUR RÉSULTAT :\n{chr(10).join(V) or 'aucune'}\n\n"
                "D'abord causes_des_pertes : compare les trades perdus aux gagnés. Mauvais sens par rapport à la tendance ? Entrée trop tardive ? "
                "Stop trop serré (le prix est reparti dans ton sens après la sortie) ? Gain laissé filer (au mieux positif, fini perdant) ? Levier trop gros ? Trop de trades ? "
                "Ensuite regles : 1 à 6 règles courtes et chiffrées qui corrigent ces causes (sens, entrée, levier 3 à 10, stop, objectif ; la mise est fixe à 50$). "
                "Explique aussi l'écart entre estimé et obtenu. ce_qui_marche : ce qu'il faut refaire plus souvent. corriger : true si une correction est utile pour le trade suivant, "
                "false si rien n'est à changer (redonne alors les mêmes règles). Garde ce qui a aidé, reviens à une ancienne version si elle marchait mieux. Ne change pas tout pour un seul trade. Si tu ne trades pas, assouplis. Tu es libre de ta méthode.")

    def _carnet(self, r):
        regles = [" ".join(str(x).split())[:160] for x in r["regles"] if str(x).strip()][:6]
        if not regles:
            raise ValueError("carnet vide")
        neufs = self.ia.e["trades"][self.bilan_a:]
        approche, levier = self.ia.approche, self.carnets[-1]["levier"]
        if self.doit_changer():                            # obligatoire : si l'IA n'en choisit pas une autre, le programme le fait
            approche = r["approche"] if r.get("approche") in ia.APPROCHES and r["approche"] != approche else self.prochaine_approche()
        try:
            voulu = round(min(LEVIER_MAX, max(LEVIER_MIN, float(r.get("levier") or levier))))
        except (TypeError, ValueError):
            voulu = levier
        nouvelle = approche != self.ia.approche
        change = nouvelle or (r.get("corriger") is True and (regles != self.carnets[-1]["regles"] or voulu != levier))
        propre = lambda x, m: " ".join(str(x).split())[:m]
        self.analyses.append({"quand": jour(self.m.horloge()), "change": change, "bilan": propre(r.get("bilan", ""), 300), "marche": propre(r.get("ce_qui_marche", ""), 200),
                              "causes": [propre(x, 160) for x in r.get("causes_des_pertes") or []][:4],
                              "trades": [f"{x['coin']} : estimé {x.get('estime', 0):+g} %, obtenu {x['pct']:+.1f} % ({x['gain']:+.2f} $)" for x in neufs]})
        if not change:
            self.bilan_a, self.dernier_achat = len(self.ia.e["trades"]), self.m.horloge()
            fond(f"{heure(self.m.horloge())}  Bilan fait, règles gardées", flush=True)
            return
        self.bilan_a, self.dernier_achat = len(self.ia.e["trades"]), self.m.horloge()
        if nouvelle:
            regles = [f"Approche {approche} : {ia.APPROCHES[approche]}"] + regles[:5]
        self.ia.approche = approche
        self.carnets.append({"approche": approche, "levier": voulu, "numero": len(self.carnets) + 1, "a": self.bilan_a, "quand": jour(self.m.horloge()), "regles": regles,
                             "causes": [" ".join(str(x).split())[:160] for x in r.get("causes_des_pertes") or []][:4],
                             "bilan": " ".join(str(r.get("bilan", "")).split())[:300]})
        fond(f"{heure(self.m.horloge())}  NOUVELLES RÈGLES : " + " / ".join(regles), flush=True)

    # --- Pages
    def page(self, en_cours):
        s, e, t = self.ia, self.ia.e, self.m.horloge()
        total, diff = s.total(), s.total() - e["depart"]
        valeur = total - e["libre"]
        k = s.couts_totaux()
        en_attente = valeur - sum(p["mise"] for p in e["positions"].values())
        L = [f"# Top 50 crypto avec levier, solde : {total:.2f} $", "",
             f"**{diff:+.2f} $ ({diff / e['depart'] * 100:+.2f} %)** depuis le départ à {e['depart']:.2f} $ fictifs. "
             + (f"Mis à jour à {heure(t)}." if en_cours else "Session terminée."), "", "| | |", "|---|---|",
             f"| Argent libre | {e['libre']:.2f} $ |", f"| Valeur des coins détenus | {valeur:.2f} $ |", f"| **Solde total** | **{total:.2f} $** |",
             f"| Gains et pertes encaissés | {sum(x['gain'] for x in e['trades']):+.2f} $ |", f"| Gains et pertes en cours | {en_attente:+.2f} $ |", "",
             "## Ce que coûtent les trades", "", "Déjà déduit du solde.", "", "| | |", "|---|---|",
             f"| Frais d'ordres | -{k['frais']:.2f} $ |", f"| Spread (écart achat/vente) | -{k['spread']:.2f} $ |",
             f"| Financement du levier | -{k['financement']:.2f} $ |", f"| **Total** | **-{sum(k.values()):.2f} $** |", "",
             "## L'IA fait-elle mieux ?", "", "| | Solde |", "|---|---|"]
        L += [f"| {c.nom} | {c.total():.2f} $ |" for c in sorted((self.ia, self.hasard, self.btc), key=lambda c: -c.total())]
        L += ["", "« Hasard » ouvre et ferme en même temps que l'IA, même mise et même levier, mais coin et sens tirés au sort. « Garder du Bitcoin » est sans levier.", "", f"Approche en cours : **{self.ia.approche}**, levier x{self.carnets[-1]['levier']:g}. Dernière décision de l'IA : {self.derniere}.", "", "## Trades en cours", ""]
        if e["positions"]:
            L += ["| Coin | Sens | Misé | Vaut | Résultat | Estimé | Prix d'entrée | Prix actuel | Stop / objectif |", "|---|---|---|---|---|---|---|---|---|"]
            for c, p in e["positions"].items():
                g = s.valeur(c) - p["mise"]
                L.append(f"| {c} | {'Long' if p['sens'] > 0 else 'Short'} x{p['levier']:g} | {p['mise']:.2f} $ | {s.valeur(c):.2f} $ | {'🟢' if g > 0 else '🔴'} {g:+.2f} $ ({g / p['mise'] * 100:+.1f} %) | {p.get('estime', 0):+g} % | {prix(p['entree'])} | "
                         f"{prix(s.sortie(c, p))} | {f'-{p['stop'] * 100:g} %' if p['stop'] else 'aucun'} / {f'+{p['objectif'] * 100:g} %' if p['objectif'] else 'aucun'} |")
        else:
            L.append("Aucun.")
        L += ["", f"Mise fixe : {MISE} $ par trade, avant levier. Il faut {MISE} $ libres pour en ouvrir un.", "", "## Achats et ventes", "", "| Quand | | Coin | Montant | Résultat |", "|---|---|---|---|---|"]
        for o in e["operations"][-200:][::-1]:
            g = o["gain"]
            L.append(f"| {o['quand']} | {o['sorte'].capitalize()} | {o['coin']} | {o['montant']:+.2f} $ | " + ("" if g is None else f"{'🟢' if g > 0 else '🔴'} {g:+.2f} $") + " |")
        return "\n".join(L + ["", f"Long = pari sur la hausse, short = pari sur la baisse. Frais ({FRAIS:.2%} de la position par ordre), financement et écart achat/vente déjà déduits. [Ce que l'IA apprend](carnet-ia.md)", "",
                              f"{len(self.m.coins)} cryptos suivies, choisies par {self.m.source} : {', '.join(self.m.coins)}.", "",
                              f"Technique : {self.appels} appels à l'IA, {self.echecs} ratés ; {self.m.releves} relevés, {self.m.erreurs} erreurs ; {self.secondes / 3600:.1f} h simulées au total."]) + "\n"

    def carnet_md(self):
        L = ["# Ce que l'IA apprend", "", "Après chaque trade (ou 20 minutes sans position), elle cherche ce qui a marché ou raté et réécrit ses règles.", ""]
        for k, tr in reversed(list(self._versions())):
            L += [f"## Version {k['numero']} ({k['quand']}), {k['approche']}, levier x{k['levier']:g}", "", f"Résultat avec ces règles : {self.resume(tr)}.", "", f"Son bilan : {k['bilan']}", ""] + (["Causes des pertes, selon elle :", ""] + ["- " + x for x in k["causes"]] + ["", "Ses nouvelles règles :", ""] if k["causes"] else []) + ["- " + x for x in k["regles"]] + [""]
        L += ["## Approches essayées", ""] + ([f"- {a} : {self.resume(t)}" for a, t in self.approches()] or ["Pas encore de trade fermé."]) + [""]
        L += ["## Ce qui gagne et ce qui perd", "", self.statistiques(), "", "## Analyse de chaque trade", ""]
        for a in self.analyses[-60:][::-1]:
            L += [f"**{a['quand']}, {' ; '.join(a['trades']) or 'aucun trade'}**", "", f"- Bilan : {a['bilan']}", f"- Ce qui marche : {a['marche']}"]
            L += [f"- Problème : {x}" for x in a["causes"]] + [f"- Décision : {'règles corrigées' if a['change'] else 'règles gardées'}", ""]
        return "\n".join(L) + "\n"

    def sauver(self, en_cours):
        DOSSIER.mkdir(parents=True, exist_ok=True)
        for nom, texte in (("etat.json", json.dumps(self.etat())), ("README.md", page_simple(self, en_cours)), ("details.md", self.page(en_cours) + "\n## Messages techniques (heure UTC)\n\n" + "\n".join("- " + x for x in TECHNIQUE[::-1]) + "\n"), ("carnet-ia.md", self.carnet_md())):
            (DOSSIER / nom).write_text(texte, encoding="utf-8")


def publier():
    if os.environ.get("PUBLIER") != "1":
        return
    for cmd in (["add", str(DOSSIER)], ["commit", "-qm", "Résultats top 50"], ["pull", "-q", "--rebase"], ["push", "-q"]):
        r = subprocess.run(["git", *cmd], capture_output=True, text=True)
        if r.returncode:
            fond("git", cmd[0], ":", (r.stderr or r.stdout).strip()[:200], flush=True)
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
    fond(f"{len(m.coins)} cryptos par {m.source} : {' '.join(m.coins)}", flush=True)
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
            ecran(a)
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
    ecran(a)
    if not m.releves:
        raise SystemExit("Aucun prix reçu.")


if __name__ == "__main__":
    main()
