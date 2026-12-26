"""Le marché : vrais prix DexScreener, contrôle anti-arnaque RugCheck, calculs.

Argent 100 % fictif : aucune fonction d'achat réel, aucun portefeuille, aucune clé.
"""
import json
import math
import time
import urllib.request
from collections import deque
from datetime import datetime
from zoneinfo import ZoneInfo

DEX = "https://api.dexscreener.com"
GECKO = "https://api.geckoterminal.com/api/v2/networks/solana"
RUG = "https://api.rugcheck.xyz/v1/tokens"

R = {  # Les règles. Les fixer AVANT de lancer, ne pas les ajuster après chaque perte.
    "chaine": "solana",
    "pas_s": 20,                # un relevé de prix toutes les 20 s
    "decouverte_s": 300,        # recherche de nouveaux coins, toutes les 5 min
    "positions_max": 10,
    # Mises plus grosses qu'avant : sur 8 $, les frais fixes pesaient trop lourd.
    "indice_min": 45, "part_min": 0.15, "part_max": 0.20,
    "marge_frais": 2,           # le coin doit bouger au moins 2 fois ce que coûte l'aller-retour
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


def lire(url):
    req = urllib.request.Request(url, headers={"User-Agent": "simulateur-papier/1.0", "Accept": "application/json"})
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


def cout(mise, liq):
    """Part de la mise perdue en frais et glissement sur un aller-retour, à prix constant."""
    return 1 - vendre(acheter(mise, 1.0, liq), 1.0, liq) / mise


def amplitude(f, h):
    """Ampleur récente des mouvements : ce que le coin peut offrir."""
    return max(max(h) / min(h) - 1, abs(f["hausse"]) / 100)


class Marche:
    """Données partagées par toutes les stratégies : elles voient exactement les mêmes prix."""

    pause_gecko = 3                   # secondes entre deux demandes à GeckoTerminal

    def __init__(self, lire=lire, horloge=time.time):
        self.lire, self.horloge = lire, horloge
        self.suivis, self.histo, self.fiches, self.ok = {}, {}, {}, set()
        self.alertes = {}             # jeton -> liste complète des alertes graves
        self.rug = {}                 # jeton -> (heure, danger ou None si sûr)
        self.refus = {}
        self.releves = self.erreurs = 0

    def _essai(self, quoi, url):
        try:
            return self.lire(url)
        except Exception as err:
            self.erreurs += 1
            if quoi != "GeckoTerminal":          # sans effet sur les prix : compté, pas affiché
                print(f"{quoi} indisponible : {err}", flush=True)

    def decouvrir(self):
        t, jetons = self.horloge(), []
        for ch in ("token-profiles/latest", "token-boosts/latest", "token-boosts/top"):
            for x in self._essai("DexScreener", f"{DEX}/{ch}/v1") or []:
                if x.get("chainId") == R["chaine"]:
                    jetons.append(x.get("tokenAddress"))
        for ch in ("trending_pools?page=1", "trending_pools?page=2", "new_pools?page=1"):
            time.sleep(self.pause_gecko)
            for x in (self._essai("GeckoTerminal", f"{GECKO}/{ch}") or {}).get("data") or []:
                ident = (((x.get("relationships") or {}).get("base_token") or {}).get("data") or {}).get("id", "")
                jetons.append(ident.removeprefix("solana_"))
        for j in jetons:
            if j and j.isalnum():
                self.suivis[j] = t
        self.suivis = dict(sorted(self.suivis.items(), key=lambda kv: -kv[1])[:240])

    def actualiser(self, obligatoires=()):
        jetons = list(dict.fromkeys(list(obligatoires) + list(self.suivis)))
        fiches, ok = {}, set()
        for i in range(0, len(jetons), 30):
            lot = jetons[i:i + 30]
            rep = self._essai("Prix", f"{DEX}/tokens/v1/{R['chaine']}/{','.join(lot)}")
            if rep is None:
                continue
            for p in rep:
                f = fiche(p)
                if f["paire"] and f["jeton"] in lot:
                    fiches[f["paire"]] = f
            ok.update(lot)
        # Réponse entièrement vide : panne probable, pas une arnaque générale.
        self.fiches, self.ok = fiches, (ok if fiches else set())
        self.releves += bool(fiches)
        for k, f in fiches.items():
            if f["prix"] > 0:
                self.histo.setdefault(k, deque(maxlen=45)).append(f["prix"])

    def danger(self, jeton, quota):
        """None si sûr, sinon la raison. Sans réponse de RugCheck, on n'achète pas."""
        t = self.horloge()
        vu = self.rug.get(jeton)
        if vu and t - vu[0] < (120 if vu[1] == "contrôle impossible" else 900):
            return vu[1]
        if quota[0] <= 0:
            return "contrôle en attente"
        quota[0] -= 1
        rep = self._essai("RugCheck", f"{RUG}/{jeton}/report/summary")
        if not isinstance(rep, dict) or "score_normalised" not in rep:
            d = "contrôle impossible"
        else:
            graves = [str(x.get("name"))[:40] for x in rep.get("risks") or [] if x.get("level") == "danger"]
            self.alertes[jeton] = graves
            d = "arnaque probable : " + ", ".join(graves[:2]) if graves else None
        self.rug[jeton] = (t, d)
        return d

    def interdit(self, jeton):
        """Coins comme NEXAi (-56,91 $) : un seul portefeuille détient une trop grosse part.

        Les autres alertes restent permises, les trades gagnants en avaient. Tant que le contrôle
        n'a pas répondu, on attend : impossible de savoir si le coin ressemble à NEXAi.
        """
        graves = self.alertes.get(jeton)
        return graves is None or any("single holder" in g.lower() for g in graves)

    def candidats(self):
        """Une paire par coin (la plus liquide) qui passe les filtres, avec son indice."""
        t, quota, par_jeton = self.horloge(), [6], {}
        for f in self.fiches.values():
            raison = refus(f, t)
            if raison:
                self.refus[raison] = self.refus.get(raison, 0) + 1
            elif f["jeton"] not in par_jeton or f["liq"] > par_jeton[f["jeton"]]["liq"]:
                par_jeton[f["jeton"]] = f
        for f in par_jeton.values():
            f["indice"] = indice(f, self.histo[f["paire"]])
            f["danger"] = self.danger(f["jeton"], quota)
            if f["danger"]:
                cle = f["danger"].split(" :")[0]
                self.refus[cle] = self.refus.get(cle, 0) + 1
        return sorted(par_jeton.values(), key=lambda f: -f["indice"])
