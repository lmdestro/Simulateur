"""Simulateur de trading de memecoins : vrais prix DexScreener, argent 100 % fictif.

Ne contient aucune fonction d'achat réel et ne demande aucun portefeuille ni clé.
Python standard uniquement, rien à installer.
"""
import csv
import json
import os
import signal
import subprocess
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

API = "https://api.dexscreener.com"
DOSSIER = Path(os.environ.get("DOSSIER", "resultats"))

R = {  # Les règles. Les fixer AVANT de lancer, ne pas les ajuster après chaque perte.
    "chaine": "solana",
    "pas_s": 20,                # un relevé de prix toutes les 20 s
    "decouverte_s": 60,         # recherche de nouveaux coins
    "part_max": 0.20,           # max 20 % du capital par coin
    "positions_max": 5,
    "stop": -0.25,              # stop-loss
    "objectif": 0.50,           # +50 % : vend la moitié
    "suiveur": 0.25,            # puis vend le reste à -25 % du plus haut
    "duree_max_s": 3600,        # sort après 1 h quoi qu'il arrive
    "age_min_s": 300, "age_max_s": 86400,
    "liquidite_min": 20_000, "volume_5m_min": 5_000,
    "achats_5m_min": 30, "ventes_5m_min": 5,   # zéro vente = coin peut-être invendable
    "hausse_5m_max": 60,        # n'achète pas un coin déjà parti en flèche
    "valeur_sur_liquidite_max": 30,
    "frais": 0.01,              # hypothèse : 1 % par ordre
    "frais_fixes": 0.30,        # hypothèse : 0,30 $ de réseau par ordre
    "liquidite_morte": 1_000,   # en dessous : arnaque, position comptée à zéro
    "absence_max_s": 300,       # paire disparue 5 min : comptée à zéro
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
    if f["vol"] < R["volume_5m_min"] or f["achats"] < R["achats_5m_min"]:
        return "volume"
    if f["achats"] <= f["ventes"] or not 0 < f["hausse"] <= R["hausse_5m_max"]:
        return "tendance"
    return None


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
        self.ordres = {}                       # paires à acheter au relevé suivant
        self.refus = {}
        self.releves = self.erreurs = 0
        self.e = {"depart": capital, "cash": capital, "positions": {}, "trades": [],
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
                                 "coin": p["nom"], "mise": round(p["mise"], 2), "gain": round(gain, 2),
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
            var = p["prix"] / p["entree"] - 1
            if var <= R["stop"]:
                p["ordre"] = (1, "stop-loss")
            elif p["moitie"] and p["prix"] <= p["haut"] * (1 - R["suiveur"]):
                p["ordre"] = (1, "stop suiveur")
            elif t - p["ouvert"] >= R["duree_max_s"]:
                p["ordre"] = (1, "durée max")
            elif not p["moitie"] and var >= R["objectif"]:
                p["ordre"] = (0.5, "objectif")

    # --- 2/3/4. Filtres, taille, entrées
    def entrer(self, fiches, t):
        for cle in list(self.ordres):
            f = fiches.get(cle)
            del self.ordres[cle]
            if not f or f["prix"] <= 0 or f["liq"] < R["liquidite_min"]:
                continue
            mise = min(self.total() * R["part_max"], self.e["cash"], f["liq"] * 0.01)
            if mise < 5 or len(self.e["positions"]) >= R["positions_max"]:
                continue
            self.vus.add(f["jeton"])
            self.e["cash"] -= mise
            self.e["positions"][cle] = {
                "jeton": f["jeton"], "nom": f["nom"], "mise": mise, "jetons": acheter(mise, f["prix"], f["liq"]),
                "entree": f["prix"], "prix": f["prix"], "liq": f["liq"], "haut": f["prix"],
                "ouvert": t, "vu": t, "recu": 0.0, "moitie": False, "ordre": None}
            print(f"{heure(t)}  ACHAT {f['nom']} {mise:.2f} $  https://dexscreener.com/{R['chaine']}/{cle}", flush=True)
        places = R["positions_max"] - len(self.e["positions"])
        candidats, pris = [], {p["jeton"] for p in self.e["positions"].values()} | self.vus
        for f in fiches.values():
            if f["jeton"] in pris:
                continue
            raison = refus(f, t)
            if raison:
                self.refus[raison] = self.refus.get(raison, 0) + 1
            else:
                candidats.append(f)
        candidats.sort(key=lambda f: -f["vol"])
        choisis = set()
        for f in candidats:
            if len(self.ordres) >= places:
                break
            if f["jeton"] not in choisis:
                choisis.add(f["jeton"])
                self.ordres[f["paire"]] = True

    def releve(self):
        t = self.horloge()
        fiches, ok = self.prix()
        if fiches:
            self.releves += 1
        self.gerer(fiches, ok, t)
        self.entrer(fiches, t)
        v = self.total()
        self.e["haut"] = max(self.e["haut"], v)
        self.e["chute"] = max(self.e["chute"], 1 - v / self.e["haut"])
        return v

    def direct(self, v):
        """Une ligne par minute dans le journal en direct."""
        pos = " | ".join(f"{p['nom']} {(p['prix'] / p['entree'] - 1) * 100:+.0f} %" for p in self.e["positions"].values())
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
            L += ["## Positions ouvertes", "", "| Coin | Mise | Variation |", "|---|---|---|"]
            L += [f"| [{p['nom']}](https://dexscreener.com/{R['chaine']}/{k}) | {p['mise']:.2f} $ | {(p['prix'] / p['entree'] - 1) * 100:+.1f} % |" for k, p in e["positions"].items()]
            L.append("")
        if tr:
            L += ["## 30 derniers trades", "", "| Coin | Gain | % | Sortie | Durée |", "|---|---|---|---|---|"]
            L += [f"| {x['coin']} | {x['gain']:+.2f} $ | {x['pct']:+.1f} | {x['raison']} | {x['minutes']} min |" for x in tr[-30:][::-1]]
            L.append("")
        if self.refus:
            L += ["Refus les plus fréquents : " + ", ".join(k for k, _ in sorted(self.refus.items(), key=lambda kv: -kv[1])[:4]) + ".", ""]
        L += [f"Hypothèses : {R['frais']:.0%} de frais + {R['frais_fixes']:.2f} $ par ordre, glissement selon la liquidité, exécution au relevé suivant."]
        return "\n".join(L) + "\n"

    def sauver(self, en_cours=False):
        DOSSIER.mkdir(parents=True, exist_ok=True)
        (DOSSIER / "etat.json").write_text(json.dumps(self.e), encoding="utf-8")
        (DOSSIER / "README.md").write_text(self.rapport(en_cours), encoding="utf-8")
        with open(DOSSIER / "trades.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, ["date", "coin", "mise", "gain", "pct", "raison", "minutes", "paire"])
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
    s = Simulateur(capital)
    etat = DOSSIER / "etat.json"
    if etat.exists() and os.environ.get("REMISE_A_ZERO") != "true":
        s.e = json.loads(etat.read_text(encoding="utf-8"))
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
