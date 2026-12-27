"""Simulateur agressif top 50 : un laboratoire invente et teste des stratégies, les meilleures tradent en direct. Argent 100 % fictif.

Aucune fonction d'ordre réel, aucun portefeuille, aucune clé.
Vie d'une stratégie : testée au labo -> en direct -> après 8 trades, si elle perd, ajustée (3 fois au plus) -> sinon remplacée.
Si elle gagne, elle devient championne et passe au levier 20. Mise fixe de 50 $ par trade.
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

import numpy as np

import ia
import labo as L
from marche import TECHNIQUE, BINANCE, Marche, graphique, indicateurs, fond

DOSSIER = Path(os.environ.get("DOSSIER", "arene"))
FRAIS = 0.0005                # 0,05 % de la position (mise x levier) par ordre ; l'écart achat/vente réel s'ajoute
FINANCEMENT = 0.0001 / 8 / 3600   # hypothèse : 0,01 % de la position toutes les 8 h, toujours payé
MAINTENANCE = 0.005           # liquidation quand il reste 0,5 % de la position
LEVIERS = (10, 20)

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


EQUIPE = 8                     # stratégies en direct en même temps
ESSAI = 8                      # trades fermés avant de juger
AJUSTEMENTS = 3                # essais de réparation avant remplacement
PAR_STRATEGIE = 6              # trades ouverts au plus par stratégie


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
        self.jumeaux, self.secondes, self.courbe = etat.get("jumeaux", {}), etat.get("secondes", 0), etat.get("courbe", [])
        self.equipe, self.cimetiere, self.journal = etat.get("equipe", []), etat.get("cimetiere", []), etat.get("journal", [])
        if etat.get("labo_version") != 6:                      # avant, les mesures étaient fausses sur la machine GitHub : on repart propre
            self.equipe, self.cimetiere, etat = [], [], {**etat, "labo": None, "idees_ia": [0, 0]}
        if etat.get("labo_version") == 6 and "suiveur" not in (self.equipe[0]["recette"] if self.equipe else {"suiveur": 0}):
            for z in self.equipe:                              # stratégies d'avant le stop suiveur : distance réglée au premier recrutement
                z["recette"] = {**z["recette"], "suiveur": 0}
        self.vus, self.compteur = etat.get("vus", len(self.ia.e["trades"])), etat.get("compteur", 0)
        self.debut_labo = etat.get("debut_labo") or {"t": marche.horloge(), "solde": None, "a": len(self.ia.e["trades"])}
        self.labo = L.Labo(etat.get("labo"))
        self.labo.interdites = {L.signature(x["recette"]) for x in self.cimetiere}
        self.fil = self.reponse = None
        self.prochaine, self.appels, self.echecs, self.idees_ia, self.derniere = 0, 0, 0, etat.get("idees_ia", [0, 0]), ""
        self.bougie, self.histoire = 0, None

    def etat(self):
        return {"ia": self.ia.e, "hasard": self.hasard.e, "btc": self.btc.e, "jumeaux": self.jumeaux, "secondes": self.secondes, "courbe": self.courbe[-200:],
                "equipe": self.equipe, "cimetiere": self.cimetiere[-150:], "journal": self.journal[-150:], "vus": self.vus, "compteur": self.compteur,
                "labo_version": 6, "debut_labo": self.debut_labo, "labo": self.labo.etat(), "idees_ia": self.idees_ia}

    def noter(self, texte):
        self.journal.append(f"{jour(self.m.horloge())} : {texte}")
        fond(f"{heure(self.m.horloge())}  {texte}", flush=True)

    # --- Prix et labo
    def preparer(self):
        self.histoire = L.Histoire(self.m, BINANCE)
        self.histoire.charger()
        self._nouvelles_donnees(tout=True)

    def _nouvelles_donnees(self, tout=False):
        x = self.histoire.donnees()
        if not x:
            return False
        D, brut = x
        self.labo.rafraichir(D, tout)
        if tout:
            if self.labo.temoin is None:                       # un seul faux marché par session : sa barre ne fait que monter
                self.labo.temoin = L.Labo()
                self.labo.temoin.D = L.faux_marche(D, brut, 7)
        return True

    def nouvelle_bougie(self):
        """Toutes les 5 minutes : on complète les prix, puis chaque stratégie cherche ses entrées."""
        self.histoire.completer()
        tout = self.m.horloge() - getattr(self, "t_tout", 0) >= 3600
        if tout:
            self.t_tout = self.m.horloge()
        if not self._nouvelles_donnees(tout) or self.m.horloge() * 1000 - self.labo.D.t[-1] > 2 * L.PAS + 60_000:
            return                                             # prix trop vieux : on n'entre pas
        self.m.coter()
        self.recruter()
        self.entrer()

    # --- L'équipe en direct
    def recruter(self):
        for z in self.equipe:
            if not z["recette"].get("suiveur"):
                essais = [(j["note"], r) for r in ({**z["recette"], "suiveur": d} for d in (0.4, 0.6, 0.9, 1.3, 2, 3)) for j in [L.evaluer(r, self.labo.D)] if j]
                z["recette"] = max(essais, key=lambda x: x[0])[1] if essais else {**z["recette"], "suiveur": 1.3}
                self.noter(f"{z['id']} reçoit un stop suiveur à {z['recette']['suiveur']:g} %")
        while len(self.equipe) < EQUIPE and self.labo.testees >= 300:
            x = self.labo.choisir([z["recette"] for z in self.equipe])
            if not x:
                break
            self.compteur += 1
            r, j = x
            self.equipe.append({"id": f"S{self.compteur}", "recette": r, "essai": 0, "gains": [], "n": 0, "total": 0.0, "champion": False,
                                "solide": self.labo.solide(j), "attendu": j["appris"]["moyenne"], "depuis": self.m.horloge()})
            self.noter(f"S{self.compteur} entre en direct{' (solide)' if self.labo.solide(j) else ' (à l essai)'} : {L.decrire(r)}".replace(" l essai", " l'essai"))

    def entrer(self):
        D = self.labo.D
        for z in sorted(self.equipe, key=lambda z: (not z["champion"], not z["solide"])):
            r, ouverts = z["recette"], sum(p.get("approche") == z["id"] for p in self.ia.e["positions"].values())
            for sens in ((1, -1) if r["sens"] == "deux" else (1,) if r["sens"] == "long" else (-1,)):
                for i in np.flatnonzero(D.signal(r, sens)[:, -1]):
                    c = D.coins[i]
                    if ouverts >= PAR_STRATEGIE or c in self.ia.e["positions"]:
                        continue
                    levier = LEVIERS[1] if z["champion"] else LEVIERS[0]
                    self.ia.approche = z["id"]
                    if self.ia.ouvrir(c, MISE, sens, levier, r["stop"] / 100, r["objectif"] / 100, L.decrire(r)):
                        k = self.histoire.brutes.get(c) or []
                        self.ia.e["positions"][c].update(duree_s=r["duree"] * 300, suiveur=r["suiveur"] / 100, contexte={**indicateurs(k), **graphique(k, [])} if len(k) >= 60 else {})
                        ouverts += 1
                        libres = [x for x in self.m.coins if x in self.m.cote and x not in self.hasard.e["positions"]]
                        j = random.choice(libres) if libres else c
                        if self.hasard.ouvrir(j, MISE, random.choice((1, -1)), levier):
                            self.jumeaux[c] = j

    def juger(self):
        """Range chaque trade fermé dans sa stratégie, puis décide : garder, ajuster ou remplacer."""
        T = self.ia.e["trades"]
        for x in T[self.vus:]:
            z = next((z for z in self.equipe if z["id"] == x.get("approche")), None)
            if z:
                z["gains"].append(x["gain"])
                z["n"] += 1
                z["total"] += x["gain"]
        self.vus = len(T)
        for z in list(self.equipe):
            if len(z["gains"]) < ESSAI:
                continue
            total, z["gains"] = sum(z["gains"]), []
            if total > 0:
                if not z["champion"]:
                    self.noter(f"{z['id']} gagne {total:+.2f} $ sur {ESSAI} trades : championne, levier x{LEVIERS[1]}")
                z["champion"] = True
                continue
            z["champion"] = False
            z["essai"] += 1
            mieux = self.labo.ajuster(z["recette"]) if z["essai"] <= AJUSTEMENTS else None
            if mieux:
                self.labo.interdites.add(L.signature(z["recette"]))
                z.update(recette={**mieux[0], "nom": z["recette"]["nom"], "origine": z["recette"]["origine"]}, solide=self.labo.solide(mieux[1]), attendu=mieux[1]["appris"]["moyenne"])
                self.noter(f"{z['id']} perd {total:.2f} $ : ajustement {z['essai']}/{AJUSTEMENTS} -> {L.decrire(z['recette'])}")
            else:
                self.equipe.remove(z)
                self.labo.interdites.add(L.signature(z["recette"]))
                self.cimetiere.append({k: z[k] for k in ("id", "recette", "n", "total", "essai")})
                self.noter(f"{z['id']} abandonnée après {z['n']} trades ({z['total']:+.2f} $), place à une autre")

    # --- Un relevé, toutes les 20 s
    def releve(self):
        if not self.m.coter():
            return
        t = self.m.horloge()
        if self.debut_labo["solde"] is None:
            self.debut_labo["solde"] = self.ia.total()
        if not self.btc.e["operations"]:
            self.btc.ouvrir("BTC", self.btc.e["libre"])
        if not self.courbe or t - self.courbe[-1][0] >= 3600:
            self.courbe.append([t, self.ia.total()])
        self.ia.surveiller()
        for c, p in list(self.ia.e["positions"].items()):
            if p.get("duree_s") and t - p["ouvert"] >= p["duree_s"]:
                self.ia.fermer(c, "durée maximale")
        self.ia.suivre_apres()
        self.hasard.surveiller(liquidation_seule=True)
        for c in list(self.jumeaux):
            if c not in self.ia.e["positions"]:
                j = self.jumeaux.pop(c)
                if j in self.hasard.e["positions"]:
                    self.hasard.fermer(j, "en même temps que l'IA")
        self.juger()
        self._penser()

    def enquetes(self):
        for x in self.ia.e["trades"][-40:]:
            if x["gain"] < 0 and "enquete" not in x:
                try:
                    x["enquete"] = self.m.enqueter(x)
                except Exception as err:           # une donnée manquante ne doit jamais arrêter le robot
                    x["enquete"] = [f"enquête impossible ({str(err)[:60]})"]

    # --- L'IA propose, le labo teste
    def _penser(self):
        t = self.m.horloge()
        if self.reponse:
            (ok, r), self.reponse, self.fil = self.reponse, None, None
            try:
                if not ok:
                    raise ValueError(r)
                self._recevoir(r)
            except Exception as err:
                self.echecs += 1
                fond(f"{heure(t)}  IA sans réponse exploitable ({str(err)[:120]})", flush=True)
        if self.fil or t < self.prochaine or self.labo.D is None:
            return
        self.prochaine = t + 600

        def travail(q=self.question()):
            try:
                self.reponse = (True, self.demander(q, ia.IDEES))
            except Exception as err:
                self.reponse = (False, str(err)[:150])
        self.appels += 1
        self.fil = threading.Thread(target=travail, daemon=True)
        self.fil.start()
        if not self.en_fil:
            self.fil.join()

    def _recevoir(self, r):
        self.derniere = " ".join(str(r.get("analyse", "")).split())[:400]
        for x in (r.get("recettes") or [])[:4]:
            n = L.propre({"nom": x.get("nom"), "conditions": [[c.get("mesure"), c.get("op"), c.get("valeur")] for c in x.get("conditions") or []], "sens": x.get("sens"),
                          "stop": x.get("stop"), "objectif": x.get("objectif"), "duree": float(x.get("duree_min") or 60) / 5, "origine": "IA"})
            if not n:
                continue
            j, mieux = self.labo.essayer(n), None
            self.idees_ia[0] += 1
            if not (j and j["valide"]):
                mieux = self.labo.ajuster(n, 15)               # l'idée est bonne, les réglages peut-être pas
                j = mieux[1] if mieux else j
            self.idees_ia[1] += bool(j and j["valide"])
            self.noter(f"Idée de l'IA « {n['nom']} » : " + (f"retenue par le labo ({j['appris']['moyenne']:+.2f} % par trade)" if j and j["valide"] else "rejetée par le labo")
                       + f". {L.decrire(mieux[0] if mieux else n)}")

    def question(self):
        ligne = lambda r, x: f"- {L.decrire(r)} -> {x}"
        labo = [ligne(r, f"{j['appris']['moyenne']:+.2f}% par trade, {j['appris']['reussite']:.0f}% gagnants, contrôle {j['verifie']['moyenne']:+.2f}%") for r, j in self.labo.classement(6) if j]
        direct = [ligne(z["recette"], f"en direct {z['n']} trades, {z['total']:+.2f}$") for z in self.equipe]
        morts = [ligne(z["recette"], f"abandonnée, {z['total']:+.2f}$ en {z['n']} trades") for z in self.cimetiere[-5:]]
        pertes = [f"- {x['coin']} {'long' if x['sens'] > 0 else 'short'} : " + " ; ".join(x["enquete"][:6]) for x in self.ia.e["trades"][-30:] if x.get("enquete")][-4:]
        rien = lambda x: "\n".join(x) or "aucune"
        return ("Invente 3 stratégies NOUVELLES et originales, différentes entre elles et de celles ci-dessous. Croise des mesures que personne ne croise : "
                "comportement de la foule, force relative à Bitcoin, compression avant explosion, mèches de rejet, épuisement du volume...\n\n"
                f"MESURES DISPONIBLES :\n{rien([f'- {n} : {d}' for n, (d, _) in L.MESURES.items()])}\n\n"
                f"MEILLEURES AU LABO :\n{rien(labo)}\n\nEN DIRECT :\n{rien(direct)}\n\nABANDONNÉES, ne les refais pas :\n{rien(morts)}\n\n"
                f"ENQUÊTES SUR LES DERNIÈRES PERTES :\n{rien(pertes)}\n\nDERNIERS TITRES :\n{rien(['- ' + a['titre'] for a in self.m.actus[:4]])}\n\n"
                "Pour chaque stratégie : 2 à 4 conditions écrites pour un LONG (le miroir est fait tout seul pour un short si sens = deux), stop et objectif en % du prix "
                "(0,3 à 8), duree_min de 15 à 480. Il faut assez de signaux : évite les conditions trop rares. analyse : ce que les pertes et les abandons t'apprennent.")

    # --- Pages
    def regularite(self):
        v, T = [x[1] for x in self.courbe[-6:]] + [self.ia.total()], self.ia.e["trades"]
        hausses = sum(b > a for a, b in zip(v, v[1:]))
        return len(self.courbe) >= 6 and hausses >= 5 and v[-1] > v[0], f"{hausses} heure(s) en hausse sur les {len(v) - 1} dernières"

    def page(self, en_cours):
        s, e, t = self.ia, self.ia.e, self.m.horloge()
        total, diff = s.total(), s.total() - e["depart"]
        valeur, k, T = total - e["libre"], s.couts_totaux(), e["trades"]
        ligne = lambda *x: "| " + " | ".join(str(y) for y in x) + " |"
        feu = lambda g: f"{'🟢' if g > 0 else '🔴'} {g:+.2f} $"
        O = [f"# Labo de stratégies, solde : {total:.2f} $", "",
             f"**{diff:+.2f} $ ({diff / e['depart'] * 100:+.2f} %)** depuis le départ à {e['depart']:.2f} $ fictifs. " + (f"Mis à jour à {heure(t)}." if en_cours else "Session terminée."), "",
             f"Depuis le passage au labo ({jour(self.debut_labo['t'])}) : **{total - (self.debut_labo['solde'] or total):+.2f} $**, {len(T) - self.debut_labo['a']} trades fermés.", "",
             "| | |", "|---|---|", ligne("Argent libre", f"{e['libre']:.2f} $"), ligne("Valeur des coins détenus", f"{valeur:.2f} $"), ligne("**Solde total**", f"**{total:.2f} $**"),
             ligne("Gains et pertes encaissés", f"{sum(x['gain'] for x in T):+.2f} $"), ligne("Frais, spread et financement (déjà déduits)", f"-{sum(k.values()):.2f} $"), "",
             "| Comparaison | Solde |", "|---|---|"] + [ligne(c.nom, f"{c.total():.2f} $") for c in sorted((self.ia, self.hasard, self.btc), key=lambda c: -c.total())]
        regle, detail = self.regularite()
        O += ["", f"Progression régulière : **{'oui' if regle else 'pas encore'}** ({detail}).", "", "## Stratégies en direct", ""]
        if self.equipe:
            O += ["| | Origine | Trades | Résultat | Ajustée | Solide au labo |", "|---|---|---|---|---|---|"]
            O += [ligne(("🏆 " if z["champion"] else "") + z["id"], z["recette"]["origine"], z["n"], feu(z["total"]) if z["n"] else "-", f"{z['essai']}/{AJUSTEMENTS}", "oui" if z["solide"] else "à l'essai")
                  for z in sorted(self.equipe, key=lambda z: -z["total"])]
        else:
            O.append("Aucune pour l'instant : le labo cherche.")
        O += ["", f"[Leurs règles et le journal du labo](carnet-ia.md). {self.labo.testees} stratégies testées, {len(self.cimetiere)} abandonnées en direct.", "", "## Trades en cours", ""]
        if e["positions"]:
            O += ["| Coin | Stratégie | Sens | Résultat | Prix d'entrée | Prix actuel | Stop / objectif |", "|---|---|---|---|---|---|---|"]
            for c, p in e["positions"].items():
                g = s.valeur(c) - p["mise"]
                O.append(ligne(c, p.get("approche") if p.get("duree_s") else "ancienne", f"{'Long' if p['sens'] > 0 else 'Short'} x{p['levier']:g}", f"{feu(g)} ({g / p['mise'] * 100:+.1f} %)",
                               prix(p["entree"]), prix(s.sortie(c, p)), f"-{p['stop'] * 100:g} % / +{p['objectif'] * 100:g} %"))
        else:
            O.append("Aucun.")
        O += ["", f"{len(e['positions'])} trades ouverts, {len(T)} fermés dont {sum(x['gain'] > 0 for x in T)} gagnants. Mise fixe : {MISE} $ par trade, avant levier.", "",
              "## Achats et ventes", "", "| Quand | | Coin | Montant | Résultat |", "|---|---|---|---|---|"]
        O += [ligne(o["quand"], o["sorte"].capitalize(), o["coin"], f"{o['montant']:+.2f} $", "" if o["gain"] is None else feu(o["gain"])) for o in e["operations"][-150:][::-1]]
        return "\n".join(O + ["", f"Labo : {len(self.labo.D.coins) if self.labo.D else 0} cryptos. Écartées, prix douteux ou figés : {', '.join(getattr(self.histoire, 'ecartes', None) or []) or 'aucune'}.", "", f"Technique : {self.appels} appels à l'IA, {self.echecs} ratés ; {self.m.releves} relevés, {self.m.erreurs} erreurs ; {self.secondes / 3600:.1f} h simulées au total. "
                               f"Actualité : {', '.join(self.m.journaux_ok) or 'aucun journal joignable'}."]) + "\n"

    def carnet_md(self):
        barre, haut = self.labo.barre(), []
        familles = set()
        for z in self.labo.classement(400):                    # une par famille, pour ne pas lister dix fois la même idée
            f = frozenset(L.famille(z[0]))
            if z[1] and z[1]["valide"] and f not in familles:
                familles.add(f)
                haut.append(z)
        O = ["# Journal du labo", "", f"{self.labo.testees} stratégies testées sur environ 9 jours de vrais prix. Idées de l'IA : {self.idees_ia[0]}, dont {self.idees_ia[1]} retenues.", "",
             f"Note à battre : **{barre:.2f}**. C'est la meilleure note obtenue par pure chance sur un faux marché. Au-dessus, une stratégie est dite solide ; en dessous, elle peut n'être qu'un coup de chance.", "",
             "Contrôle des mesures, valeur médiane : " + (", ".join(f"{n} {np.nanmedian(self.labo.D.m[n][:, -300:]):.1f}" for n in ("rsi", "bollinger", "acheteurs", "place24")) + " (attendu : vers 50)" if self.labo.D else "-") + ".", "",
             "## Stratégies en direct", ""]
        for z in self.equipe:
            O += [f"- **{z['id']}{' 🏆' if z['champion'] else ''}** ({z['recette']['origine']}, « {z['recette']['nom']} ») : {L.decrire(z['recette'])}. En direct : {z['n']} trades, {z['total']:+.2f} $. Attendu au labo : {z['attendu']:+.2f} % du prix par trade."]
        O += ["", "## Meilleures au labo", "", "| Règles | Note | Gain moyen | Réussite | Contrôle récent |", "|---|---|---|---|---|"]
        O += [f"| {L.decrire(r)} | {j['note']:.2f}{' ✅' if j['note'] > barre else ''} | {j['appris']['moyenne']:+.2f} % | {j['appris']['reussite']:.0f} % | {j['verifie']['moyenne']:+.2f} % |" for r, j in haut[:10]]
        if self.derniere:
            O += ["", "## Ce que l'IA retient", "", self.derniere]
        O += ["", "## Journal", ""] + ["- " + x for x in self.journal[-100:][::-1]]
        if self.cimetiere:
            O += ["", "## Abandonnées", ""] + [f"- {z['id']} : {z['total']:+.2f} $ en {z['n']} trades. {L.decrire(z['recette'])}" for z in self.cimetiere[-30:][::-1]]
        pertes = [x for x in self.ia.e["trades"] if x.get("enquete")][-15:]
        if pertes:
            O += ["", "## Enquêtes sur les dernières pertes", ""] + [f"- {x['coin']} ({x.get('approche', '')}, {x['gain']:+.2f} $) : {' ; '.join(x['enquete'])}" for x in pertes[::-1]]
        return "\n".join(O) + "\n"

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
    capital = max(float(os.environ.get("CAPITAL") or 10000), 100)
    chemin, etat = DOSSIER / "etat.json", None
    if chemin.exists() and os.environ.get("REMISE_A_ZERO") != "true":
        etat = json.loads(chemin.read_text(encoding="utf-8"))
    L.verifier_calcul()
    m = Marche()
    a = Arene(capital, m, etat)
    m.choisir_top([c for x in (a.ia, a.hasard, a.btc) for c in x.e["positions"]])
    if not m.coins:
        raise SystemExit("Aucune crypto trouvée : Binance n'a pas répondu.")
    fond(f"{len(m.coins)} cryptos par {m.source} : {' '.join(m.coins)}", flush=True)
    m.coter()
    a.releve()                                 # stops et objectifs d'abord : les anciens trades n'attendent pas le labo
    fond("Chargement de 17 jours de bougies...", flush=True)
    a.preparer()
    a.t_tout = time.time()
    a.labo.demarrer()
    stop = []
    for sig in (signal.SIGINT, signal.SIGTERM):
        signal.signal(sig, lambda *_: stop.append(1))
    debut = dernier = sauvegarde = time.time()
    mesure, n, actus = (time.time() - 8) // 300, 0, 0
    while time.time() < debut + heures * 3600 and not stop:
        t = time.time()
        if (t - 8) // 300 != mesure:               # juste après chaque bougie de 5 minutes
            mesure = (t - 8) // 300
            a.nouvelle_bougie()
        if t - actus >= 600:
            actus = t
            m.lire_actus()
        a.enquetes()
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
    a.labo.actif = False
    a.sauver(False)          # les positions restent ouvertes pour la session suivante
    publier()
    ecran(a)
    if not m.releves:
        raise SystemExit("Aucun prix reçu.")


if __name__ == "__main__":
    main()
