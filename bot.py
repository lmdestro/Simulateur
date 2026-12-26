"""Simulateur de trading de memecoins : vrais prix DexScreener, argent 100 % fictif.

Ne contient aucune fonction d'achat réel et ne demande aucun portefeuille ni clé.
Python standard uniquement, rien à installer.
"""
import csv
import json
import math
import os
import signal
import subprocess
import time
import urllib.request
from collections import deque
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

API = "https://api.dexscreener.com"
DOSSIER = Path(os.environ.get("DOSSIER", "resultats"))

VERSION = 2  # change quand la stratégie change : l'ancien historique est alors archivé

R = {  # Les règles. Les fixer AVANT de lancer, ne pas les ajuster après chaque perte.
    "chaine": "solana",
    "pas_s": 20,                # un relevé de prix toutes les 20 s
    "decouverte_s": 60,         # recherche de nouveaux coins
    "positions_max": 10,
    # Mise : de part_min (indice tout juste suffisant) à part_max (indice 100)
    "indice_min": 60, "part_min": 0.08, "part_max": 0.20,
    # Sorties : le robot décide, sauf ce filet de sécurité
    "stop": -0.25,
    "recul_min": 0.05, "recul_max": 0.30,   # bornes du recul toléré depuis le plus haut
    "sante_vente": 25, "sante_allege": 40,  # indice de santé : tout vendre / vendre la moitié
    "observation_s": 180,       # laisse 3 min au coin avant de juger sa santé
    # Sécurité, non négociable quel que soit l'indice
    "age_min_s": 300, "age_max_s": 86400,
    "liquidite_min": 20_000, "volume_5m_min": 2_000,
    "ventes_5m_min": 5,         # zéro vente = coin peut-être invendable
    "valeur_sur_liquidite_max": 30,
    "frais": 0.01,              # hypothèse : 1 % par ordre
    "frais_fixes": 0.30,        # hypothèse : 0,30 $ de réseau par ordre
    "liquidite_morte": 1_000,   # en dessous : arnaque, position comptée à zéro
    "absence_max_s": 300,       # paire disparue 5 min : comptée à zéro
}

POIDS = {  # Critères de l'indice de satisfaction, total 100
    "pression": 25,       # part des achats dans les échanges
    "volume": 20,         # volume 5 min rapporté à la liquidité
    "acceleration": 15,   # volume 5 min par rapport au rythme de l'heure
    "liquidite": 15,      # facilité à revendre
    "elan": 15,           # hausse 5 min, idéale vers +15 %, nulle à +60 % (trop tard)
    "confirmation": 10,   # hausse observée par le robot lui-même
}


def heure(t):
    return datetime.fromtimestamp(t, ZoneInfo("Europe/Brussels")).strftime("%H:%M:%S")


def lire(chemin):
    req = urllib.request.Request(API + chemin, headers={"User-Agent": "simulateur-papier/1.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.load(r)


def nombre(x):
    try:
        return float(x or 0)
    except (TypeError, ValueError):
        return 0.0


def fiche(p):
    """Réduit une paire DexScreener aux champs utiles."""
    m5 = (p.get("txns") or {}).get("m5") or {}
    return {
        "paire": p.get("pairAddress"),
        "jeton": (p.get("baseToken") or {}).get("address"),
        "nom": "".join(c for c in str((p.get("baseToken") or {}).get("symbol", "?")) if c.isalnum())[:12] or "?",
        "prix": nombre(p.get("priceUsd")),
        "liq": nombre((p.get("liquidity") or {}).get("usd")),
        "vol": nombre((p.get("volume") or {}).get("m5")),
        "achats": nombre(m5.get("buys")), "ventes": nombre(m5.get("sells")),
        "vol_h1": nombre((p.get("volume") or {}).get("h1")),
        "hausse": nombre((p.get("priceChange") or {}).get("m5")),
        "valeur": nombre(p.get("marketCap") or p.get("fdv")),
        "cree": nombre(p.get("pairCreatedAt")) / 1000,
    }


def refus(f, t):
    """Raison de ne pas acheter, ou None."""
    age = t - f["cree"]
    if f["prix"] <= 0 or not f["cree"]:
        return "données manquantes"
    if not R["age_min_s"] <= age <= R["age_max_s"]:
        return "âge"
    if f["liq"] < R["liquidite_min"]:
        return "liquidité"
    if f["valeur"] > R["valeur_sur_liquidite_max"] * f["liq"]:
        return "liquidité trop mince pour sa valeur"
    if f["ventes"] < R["ventes_5m_min"]:
        return "presque personne ne vend"
    if f["vol"] < R["volume_5m_min"]:
        return "volume"
    return None


def note(x, bas, haut):
    """Ramène x entre 0 (à bas) et 1 (à haut)."""
    return min(1.0, max(0.0, (x - bas) / (haut - bas)))


def variation(h, n):
    """Variation du prix sur les n derniers relevés, ou 0 si trop peu de recul."""
    return h[-1] / h[-1 - n] - 1 if len(h) > n else 0.0


def pression(f):
    return f["achats"] / max(1, f["achats"] + f["ventes"])


def indice(f, h):
    """Indice de satisfaction de 0 à 100 : faut-il acheter, et combien ?"""
    e = f["hausse"]
    n = {
        "pression": note(pression(f), 0.45, 0.70),
        "volume": note(f["vol"] / max(1, f["liq"]), 0, 0.5),
        "acceleration": note(f["vol"] * 12 / max(1, f["vol_h1"]), 0.8, 2.5),
        "liquidite": note(math.log(max(1, f["liq"])), math.log(20_000), math.log(150_000)),
        "elan": note(e, 0, 15) if e <= 15 else 1 - note(e, 15, 60),
        "confirmation": note(variation(h, 6), 0, 0.05),
    }
    return sum(POIDS[k] * v for k, v in n.items())


def sante(f, h, vol_entree):
    """Indice de santé de 0 à 100 d'un coin détenu : faut-il le garder ?"""
    return (40 * note(pression(f), 0.35, 0.60)
            + 35 * note(variation(h, 9), -0.08, 0.05)
            + 25 * note(f["vol"] / max(1, vol_entree), 0.15, 0.8))


def recul_tolere(h, s):
    """Recul accepté depuis le plus haut : large si le coin bouge beaucoup et reste sain."""
    d = [math.log(b / a) for a, b in zip(h, list(h)[1:])]
    agitation = math.sqrt(sum(x * x for x in d) / len(d)) * 3 if d else 0.05
    return min(R["recul_max"], max(R["recul_min"], 2 * agitation * (0.5 + s / 100)))


def acheter(montant, prix, liq):
    """Jetons obtenus, après frais et glissement (pool à produit constant)."""
    net = max(0, montant * (1 - R["frais"]) - R["frais_fixes"])
    return net / prix / (1 + net / (liq / 2))


def vendre(jetons, prix, liq):
    """Dollars obtenus, après frais et glissement."""
    if liq < R["liquidite_morte"]:
        return 0.0
    brut = jetons * prix
    return max(0, brut / (1 + brut / (liq / 2)) * (1 - R["frais"]) - R["frais_fixes"])


class Simulateur:
    def __init__(self, capital, lire=lire, horloge=time.time):
        self.lire, self.horloge = lire, horloge
        self.suivis, self.vus = {}, set()      # jetons candidats, paires déjà jouées
        self.ordres = {}                       # paire -> indice, à acheter au relevé suivant
        self.histo = {}                        # derniers prix observés, par paire
        self.refus = {}
        self.meilleurs = {}                    # meilleur indice vu, par coin
        self.releves = self.erreurs = 0
        self.e = {"version": VERSION, "depart": capital, "cash": capital, "positions": {}, "trades": [],
                  "courbe": [capital], "haut": capital, "chute": 0.0, "secondes": 0}

    # --- 1. Scanner
    def decouvrir(self):
        for chemin in ("/token-profiles/latest/v1", "/token-boosts/latest/v1"):
            for x in self.lire(chemin) or []:
                if x.get("chainId") == R["chaine"] and x.get("tokenAddress"):
                    self.suivis[x["tokenAddress"]] = self.horloge()
        self.suivis = dict(sorted(self.suivis.items(), key=lambda kv: -kv[1])[:90])

    def prix(self):
        """Fiches par paire + jetons dont la requête a réussi."""
        jetons = list(dict.fromkeys([p["jeton"] for p in self.e["positions"].values()] + list(self.suivis)))
        fiches, ok = {}, set()
        for i in range(0, len(jetons), 30):
            lot = jetons[i:i + 30]
            try:
                for p in self.lire(f"/tokens/v1/{R['chaine']}/{','.join(lot)}") or []:
                    f = fiche(p)
                    fiches[f["paire"]] = f
                ok.update(lot)
            except Exception as err:
                self.erreurs += 1
                print("Prix indisponibles :", err, flush=True)
        # Réponse entièrement vide : panne probable, pas une arnaque générale.
        return fiches, (ok if fiches else set())

    def total(self):
        return self.e["cash"] + sum(vendre(p["jetons"], p["prix"], p["liq"])
                                    for p in self.e["positions"].values())

    # --- 5/6/7. Sorties
    def encaisser(self, cle, part, raison, zero=False):
        p = self.e["positions"][cle]
        q = p["jetons"] * part
        recu = 0.0 if zero else vendre(q, p["prix"], p["liq"])
        p["jetons"] -= q
        p["recu"] += recu
        self.e["cash"] += recu
        if part < 1:
            p["moitie"] = True
            print(f"{heure(self.horloge())}  {p['nom']} : moitié vendue ({raison})", flush=True)
            return
        gain = p["recu"] - p["mise"]
        self.e["trades"].append({"date": datetime.fromtimestamp(self.horloge(), timezone.utc).strftime("%Y-%m-%d %H:%M"),
                                 "coin": p["nom"], "indice": round(p["indice"]), "mise": round(p["mise"], 2), "gain": round(gain, 2),
                                 "pct": round(gain / p["mise"] * 100, 1), "raison": raison,
                                 "minutes": round((self.horloge() - p["ouvert"]) / 60), "paire": cle})
        del self.e["positions"][cle]
        print(f"{heure(self.horloge())}  VENTE {p['nom']} {gain:+.2f} $ ({raison})", flush=True)

    def gerer(self, fiches, ok, t):
        for cle, p in list(self.e["positions"].items()):
            f = fiches.get(cle)
            if f and f["prix"] > 0:
                p.update(prix=f["prix"], liq=f["liq"], vu=t)
            elif p["jeton"] in ok:
                if t - p["vu"] >= R["absence_max_s"]:
                    self.encaisser(cle, 1, "paire disparue", zero=True)
                continue
            else:
                p["vu"] = t       # panne de l'API : on n'en conclut rien
                continue
            if p["liq"] < R["liquidite_morte"]:
                self.encaisser(cle, 1, "liquidité retirée", zero=True)
                continue
            # L'ordre décidé au relevé précédent part au prix d'aujourd'hui, bon ou mauvais.
            if p["ordre"]:
                part, raison = p["ordre"]
                p["ordre"] = None
                self.encaisser(cle, part, raison)
                if part == 1:
                    continue
            p["haut"] = max(p["haut"], p["prix"])
            h = self.histo.get(cle) or [p["prix"]]
            p["sante"] = 0.7 * p["sante"] + 0.3 * sante(f, h, p["vol_entree"])   # lissé
            var, recul = p["prix"] / p["entree"] - 1, 1 - p["prix"] / p["haut"]
            tolere, juge = recul_tolere(h, p["sante"]), t - p["ouvert"] >= R["observation_s"]
            if var <= R["stop"]:
                p["ordre"] = (1, "stop-loss")
            elif juge and p["sante"] < R["sante_vente"]:
                p["ordre"] = (1, f"essoufflement (santé {p['sante']:.0f})")
            elif juge and recul >= tolere:
                p["ordre"] = (1, f"recul de {recul * 100:.0f} % depuis le plus haut")
            elif juge and not p["moitie"] and var > 0.05 and p["sante"] < R["sante_allege"]:
                p["ordre"] = (0.5, f"allège à {var * 100:+.0f} %, santé {p['sante']:.0f}")

    # --- 2/3/4. Filtres, taille, entrées
    def entrer(self, fiches, t):
        for cle in list(self.ordres):
            f, note_achat = fiches.get(cle), self.ordres.pop(cle)
            if not f or f["prix"] <= 0 or f["liq"] < R["liquidite_min"]:
                continue
            force = note(note_achat, R["indice_min"], 100)
            part = R["part_min"] + (R["part_max"] - R["part_min"]) * force
            mise = min(self.total() * part, self.e["cash"], f["liq"] * 0.01)
            if mise < 5 or len(self.e["positions"]) >= R["positions_max"]:
                continue
            self.vus.add(f["jeton"])
            self.e["cash"] -= mise
            self.e["positions"][cle] = {
                "jeton": f["jeton"], "nom": f["nom"], "mise": mise, "jetons": acheter(mise, f["prix"], f["liq"]),
                "entree": f["prix"], "prix": f["prix"], "liq": f["liq"], "haut": f["prix"],
                "ouvert": t, "vu": t, "recu": 0.0, "indice": note_achat, "sante": 60.0,
                "vol_entree": f["vol"], "moitie": False, "ordre": None}
            print(f"{heure(t)}  ACHAT {f['nom']} {mise:.2f} $ (indice {note_achat:.0f}/100)  https://dexscreener.com/{R['chaine']}/{cle}", flush=True)
        places = R["positions_max"] - len(self.e["positions"])
        candidats, pris = [], {p["jeton"] for p in self.e["positions"].values()} | self.vus
        for f in fiches.values():
            if f["jeton"] in pris:
                continue
            raison = refus(f, t)
            if raison:
                self.refus[raison] = self.refus.get(raison, 0) + 1
                continue
            f["indice"] = indice(f, self.histo[f["paire"]])
            self.meilleurs[f["nom"]] = max(self.meilleurs.get(f["nom"], 0), round(f["indice"]))
            if f["indice"] >= R["indice_min"]:
                candidats.append(f)
            else:
                self.refus["indice trop bas"] = self.refus.get("indice trop bas", 0) + 1
        candidats.sort(key=lambda f: -f["indice"])
        choisis = set()
        for f in candidats:
            if len(self.ordres) >= places:
                break
            if f["jeton"] not in choisis:
                choisis.add(f["jeton"])
                self.ordres[f["paire"]] = f["indice"]

    def releve(self):
        t = self.horloge()
        fiches, ok = self.prix()
        if fiches:
            self.releves += 1
        for cle, f in fiches.items():
            if f["prix"] > 0:
                self.histo.setdefault(cle, deque(maxlen=45)).append(f["prix"])
        self.gerer(fiches, ok, t)
        self.entrer(fiches, t)
        v = self.total()
        self.e["haut"] = max(self.e["haut"], v)
        self.e["chute"] = max(self.e["chute"], 1 - v / self.e["haut"])
        return v

    def direct(self, v):
        """Une ligne par minute dans le journal en direct."""
        pos = " | ".join(f"{p['nom']} {(p['prix'] / p['entree'] - 1) * 100:+.0f} % santé {p['sante']:.0f}" for p in self.e["positions"].values())
        print(f"{heure(self.horloge())}  Total {v:.2f} $  Libre {self.e['cash']:.2f} $  [{pos or 'aucune position'}]", flush=True)

    def cloturer(self):
        for cle in list(self.e["positions"]):
            self.encaisser(cle, 1, "fin de session")

    # --- 8. Journal
    def rapport(self, en_cours=False):
        e, tr = self.e, self.e["trades"]
        v, n = self.total(), len(tr)
        gagnes = [x for x in tr if x["gain"] > 0]
        gains = sorted((x["gain"] for x in tr), reverse=True)
        c = e["courbe"][-400:] + [v]
        c = c[::max(1, len(c) // 40)]
        bas, haut = min(c), max(c)
        trace = "".join("▁▂▃▄▅▆▇█"[int((x - bas) / (haut - bas) * 7)] if haut > bas else "▄" for x in c)
        pnl = v - e["depart"]
        if self.releves == 0:
            verdict = "⚠️ Aucun prix reçu : session sans valeur, l'API n'a pas répondu."
        elif not e["positions"] and v * R["part_max"] < 5:
            verdict = "Capital presque épuisé : le robot ne peut plus acheter. En réel, tu aurais quasi tout perdu."
        elif n < 200:
            verdict = f"Trop tôt pour conclure : {n} trades sur 200 minimum."
        elif pnl <= 0:
            verdict = "La stratégie perd de l'argent. En réel, tu aurais perdu aussi."
        elif pnl - sum(gains[:3]) <= 0:
            verdict = "Gain dû à 3 coups de chance ou moins : pas une stratégie fiable."
        else:
            verdict = "Positif même sans les 3 meilleurs trades. Encourageant, mais pas une garantie."
        L = ["# Simulateur memecoins (argent fictif)", "",
             f"**{v:.2f} $** pour {e['depart']:.0f} $ de départ, soit **{pnl:+.2f} $ ({pnl / e['depart'] * 100:+.1f} %)**", "",
             f"`{trace}`", "", f"**{verdict}**", "",
             "| | |", "|---|---|",
             f"| État | {'en cours' if en_cours else 'terminé'} |",
             f"| Durée totale simulée | {e['secondes'] / 3600:.1f} h |",
             f"| Trades clôturés | {n} |",
             f"| Gagnants / perdants | {len(gagnes)} / {n - len(gagnes)} |",
             f"| Pire chute | -{e['chute'] * 100:.1f} % |",
             f"| Résultat sans les 3 meilleurs trades | {sum(gains[3:]):+.2f} $ |",
             f"| Coins tombés à zéro | {sum(x['raison'] in ('paire disparue', 'liquidité retirée') for x in tr)} |",
             f"| Relevés reçus / erreurs (cette session) | {self.releves} / {self.erreurs} |", ""]
        if e["positions"]:
            L += ["## Positions ouvertes", "", "| Coin | Indice d'achat | Mise | Variation | Santé |", "|---|---|---|---|---|"]
            L += [f"| [{p['nom']}](https://dexscreener.com/{R['chaine']}/{k}) | {p['indice']:.0f} | {p['mise']:.2f} $ | {(p['prix'] / p['entree'] - 1) * 100:+.1f} % | {p['sante']:.0f} |" for k, p in e["positions"].items()]
            L.append("")
        if tr:
            L += ["## 30 derniers trades", "", "| Coin | Indice | Mise | Gain | % | Sortie | Durée |", "|---|---|---|---|---|---|---|"]
            L += [f"| {x['coin']} | {x['indice']} | {x['mise']:.2f} $ | {x['gain']:+.2f} $ | {x['pct']:+.1f} | {x['raison']} | {x['minutes']} min |" for x in tr[-30:][::-1]]
            L.append("")
        if self.refus:
            L += ["Refus les plus fréquents : " + ", ".join(k for k, _ in sorted(self.refus.items(), key=lambda kv: -kv[1])[:4]) + ".", ""]
        if self.meilleurs:
            top = sorted(self.meilleurs.items(), key=lambda kv: -kv[1])[:10]
            L += [f"Coins notés cette session : {len(self.meilleurs)}. Meilleurs indices : " + ", ".join(f"{k} {n}" for k, n in top) + ".", ""]
        L += [f"Hypothèses : {R['frais']:.0%} de frais + {R['frais_fixes']:.2f} $ par ordre, glissement selon la liquidité, exécution au relevé suivant. Indice minimum : {R['indice_min']:.0f}."]
        return "\n".join(L) + "\n"

    def sauver(self, en_cours=False):
        DOSSIER.mkdir(parents=True, exist_ok=True)
        (DOSSIER / "etat.json").write_text(json.dumps(self.e), encoding="utf-8")
        (DOSSIER / "README.md").write_text(self.rapport(en_cours), encoding="utf-8")
        with open(DOSSIER / "trades.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, ["date", "coin", "indice", "mise", "gain", "pct", "raison", "minutes", "paire"])
            w.writeheader()
            w.writerows(self.e["trades"])


def publier():
    """Enregistre les résultats dans le dépôt (seulement sur GitHub)."""
    if os.environ.get("PUBLIER") != "1":
        return
    for cmd in (["add", str(DOSSIER)], ["commit", "-qm", "Résultats du simulateur"],
                ["pull", "-q", "--rebase"], ["push", "-q"]):
        r = subprocess.run(["git", *cmd], capture_output=True, text=True)
        if r.returncode:
            print("git", cmd[0], ":", (r.stderr or r.stdout).strip()[:200], flush=True)
            if cmd[0] == "commit":
                return


def main():
    heures = min(max(nombre(os.environ.get("HEURES", "5")), 0.02), 5.5)
    capital = max(nombre(os.environ.get("CAPITAL", "100")), 10)
    R["indice_min"] = min(max(nombre(os.environ.get("INDICE_MIN", "60")), 30), 95)
    perte_max = min(max(nombre(os.environ.get("PERTE_MAX", "50")), 5), 100) / 100
    s = Simulateur(capital)
    etat = DOSSIER / "etat.json"
    if etat.exists() and os.environ.get("REMISE_A_ZERO") != "true":
        ancien = json.loads(etat.read_text(encoding="utf-8"))
        v = ancien.get("version", 1)
        if v == VERSION:
            s.e = ancien
        else:
            print(f"Nouvelle stratégie : historique v{v} archivé, départ à {capital:.0f} $", flush=True)
            (DOSSIER / f"v{v}").mkdir(exist_ok=True)
            for nom in ("etat.json", "README.md", "trades.csv"):
                if (DOSSIER / nom).exists():
                    (DOSSIER / nom).replace(DOSSIER / f"v{v}" / nom)
        s.vus = {p["jeton"] for p in s.e["positions"].values()}
    stop = []
    for sig in (signal.SIGINT, signal.SIGTERM):
        signal.signal(sig, lambda *_: stop.append(1))
    debut = dernier = time.time()
    fin, decouverte, sauvegarde = debut + heures * 3600, 0, debut
    while time.time() < fin and not stop:
        t = time.time()
        try:
            if t - decouverte >= R["decouverte_s"]:
                decouverte = t
                s.decouvrir()
        except Exception as err:
            s.erreurs += 1
            print("Découverte indisponible :", err, flush=True)
        v = s.releve()
        if s.releves % 3 == 1:
            s.direct(v)
        s.e["secondes"] += t - dernier
        dernier = t
        if t - sauvegarde >= 300:
            sauvegarde = t
            s.e["courbe"].append(round(v, 2))
            s.sauver(en_cours=True)
            publier()
        if v <= s.e["depart"] * (1 - perte_max):
            print(f"ARRÊT : perte maximale de {perte_max:.0%} atteinte.", flush=True)
            break
        time.sleep(max(1, R["pas_s"] - (time.time() - t)))
    s.cloturer()
    s.e["courbe"].append(round(s.total(), 2))
    s.sauver()
    publier()
    rapport = s.rapport()
    print(rapport)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(rapport)
    if s.releves == 0:
        raise SystemExit("Aucun prix reçu.")


if __name__ == "__main__":
    main()
