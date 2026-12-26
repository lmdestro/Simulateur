"""Vrais prix des 50 plus grosses cryptos : liste CoinGecko, prix d'achat et de vente Binance (données publiques, sans clé)."""
import email.utils
import json
import math
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

BINANCE = "https://data-api.binance.vision/api/v3"
GECKO = "https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&order=market_cap_desc&per_page=150&page=1"
# Stables, or et versions emballées d'un autre coin : rien à trader dessus.
EXCLUS = set("U USDT USDC DAI USDE USDS FDUSD TUSD USD1 PYUSD BUSD USDP RLUSD USDD USDG EURC EURI EUR AEUR XUSD BFUSD USTC "
             "PAXG XAUT WBTC WETH WBETH STETH WSTETH BNSOL CBBTC WEETH".split())
TAILLE = 50
JOURNAUX = {"CoinDesk": "https://www.coindesk.com/arc/outboundfeeds/rss/", "Cointelegraph": "https://cointelegraph.com/rss",
            "Decrypt": "https://decrypt.co/feed"}


def lire(url):
    req = urllib.request.Request(url, headers={"User-Agent": "simulateur-papier/1.0", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def lire_texte(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (simulateur-papier)"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read(3_000_000)


class Marche:
    def __init__(self, lire=lire, horloge=time.time, pause=0.1):
        self.lire, self.horloge, self.pause = lire, horloge, pause
        self.coins, self.source = [], ""
        self.cote, self.mesures = {}, {}         # coin -> (achat, vente) ; coin -> indicateurs
        self.releves = self.erreurs = 0
        self.noms, self.actus, self.lire_texte, self.journaux_ok = {}, [], lire_texte, []

    def essai(self, quoi, url):
        try:
            return self.lire(url)
        except Exception as err:
            self.erreurs += 1
            print(f"{quoi} indisponible : {err}", flush=True)

    def choisir_top(self, obligatoires=()):
        """Les 50 plus grosses capitalisations négociables ; à défaut, les 50 plus échangées."""
        tout = self.essai("Binance", f"{BINANCE}/ticker/24hr") or []
        volumes = {x["symbol"][:-4]: float(x["quoteVolume"]) for x in tout
                   if x["symbol"].endswith("USDT") and float(x["quoteVolume"]) > 0 and float(x["bidPrice"]) > 0}
        cap = self.essai("CoinGecko", GECKO) or []
        noms = [str(x.get("symbol", "")).upper() for x in cap]
        for x in reversed(cap):
            self.noms[str(x.get("symbol", "")).upper()] = str(x.get("name", ""))
        self.source = "capitalisation"
        if not noms:
            noms, self.source = sorted(volumes, key=lambda c: -volumes[c]), "volume échangé"
        bons = list(dict.fromkeys(c for c in noms if c in volumes and c not in EXCLUS and c.isalnum() and c.isascii()))
        self.coins = bons[:TAILLE] + [c for c in obligatoires if c in volumes and c not in bons[:TAILLE]]

    def coter(self):
        q = urllib.parse.quote(json.dumps([c + "USDT" for c in self.coins], separators=(",", ":")))
        rep = self.essai("Prix", f"{BINANCE}/ticker/bookTicker?symbols={q}")
        if rep:
            self.releves += 1
            for x in rep:
                achat, vente = float(x["askPrice"]), float(x["bidPrice"])
                if achat > 0 and vente > 0:
                    self.cote[x["symbol"][:-4]] = (achat, vente)
        return bool(rep)

    # --- Actualité
    def lire_actus(self):
        vues, ok = {a["titre"]: a for a in self.actus}, []
        for journal, url in JOURNAUX.items():
            try:
                for x in ET.fromstring(self.lire_texte(url)).iter("item"):
                    titre = " ".join(re.sub(r"[^\w\s$%.,:'&+-]", " ", x.findtext("title") or "").split())[:110]
                    quand = email.utils.parsedate_to_datetime(x.findtext("pubDate")).timestamp()
                    if titre:
                        vues[titre] = {"titre": titre, "t": quand, "journal": journal}
                ok.append(journal)
            except Exception as err:
                self.erreurs += 1
                print(f"Actualité {journal} indisponible : {str(err)[:80]}", flush=True)
        self.journaux_ok = ok
        self.actus = sorted(vues.values(), key=lambda a: -a["t"])[:150]

    def actus_de(self, c, depuis, jusque):
        """Titres qui citent ce coin, puis ceux qui touchent tout le marché, dans la période."""
        nom = self.noms.get(c, "")
        motifs = [rf"\b{re.escape(c)}\b"] if len(c) >= 3 else []
        du_coin = [a for a in self.actus if depuis <= a["t"] <= jusque and
                   (any(re.search(m, a["titre"]) for m in motifs) or len(nom) >= 4 and re.search(rf"\b{re.escape(nom)}\b", a["titre"], re.I))]
        general = [a for a in self.actus if depuis <= a["t"] <= jusque and a not in du_coin and
                   re.search(r"bitcoin|btc|fed\b|sec\b|market|crypto|liquidat|hack|etf|tariff|war", a["titre"], re.I)]
        return du_coin[:3], general[:3]

    # --- Enquête sur un trade perdant, faite par le programme
    def enqueter(self, x):
        t = self.horloge()
        debut, k0 = x["ferme"] - x["minutes"] * 60, x["contexte"] or {}
        pendant = {}
        for c in dict.fromkeys((x["coin"], "BTC")):
            k = self.essai("Enquête " + c, f"{BINANCE}/klines?symbol={c}USDT&interval=1m&startTime={int(debut * 1000) - 60000}&endTime={int(x['ferme'] * 1000)}&limit=1000")
            if k:
                pendant[c] = k
        L, k = [], pendant.get(x["coin"])
        if k:
            v = sum(float(y[7]) for y in k) / len(k)
            normal = k0.get("vol_min") or 0
            if normal:
                L.append(f"volume pendant le trade : x{v / normal:.1f} la normale (x{k0['volume']:.1f} à l'entrée)")
            achats = sum(float(y[10]) for y in k) / max(1e-9, sum(float(y[7]) for y in k))
            L.append(f"part des achats pendant le trade : {achats:.0%}")
        if pendant.get("BTC") and x["coin"] != "BTC":
            b = pendant["BTC"]
            mvt = (float(b[-1][4]) / float(b[0][1]) - 1) * 100
            contre = mvt * x["sens"] < -0.15
            L.append(f"Bitcoin a fait {mvt:+.2f}% pendant le trade" + (" : le marché entier est allé contre toi" if contre else ""))
        obstacle, nom = (k0.get("res"), "résistance") if x["sens"] > 0 else (k0.get("sup"), "support")
        if obstacle is not None:
            L.append(f"{nom} à {obstacle:.2f}% du prix d'entrée" + (" : entrée collée à l'obstacle" if obstacle < 0.5 else "")
                     + (f", avant ton objectif de {x['objectif'] * 100:g}%" if x["objectif"] and obstacle < x["objectif"] * 100 else ""))
        if x["stop"] and k0.get("agitation") and x["stop"] * 100 < k0["agitation"]:
            L.append(f"stop de {x['stop'] * 100:g}% plus petit que l'agitation normale sur 1h ({k0['agitation']:.1f}%)")
        coin, general = self.actus_de(x["coin"], debut - 3 * 3600, x["ferme"] + 600)
        L.append("actualité sur ce coin : " + (" ; ".join(a["titre"] for a in coin) or "aucune trouvée"))
        if general:
            L.append("actualité générale : " + " ; ".join(a["titre"] for a in general[:2]))
        return L

    def mesurer(self):
        """Indicateurs tirés de 25 h de bougies de 5 minutes."""
        for c in self.coins:
            k = self.essai("Historique " + c, f"{BINANCE}/klines?symbol={c}USDT&interval=5m&limit=300")
            time.sleep(self.pause)
            if k and len(k) >= 60:
                self.mesures[c] = indicateurs(k)


def indicateurs(k):
    p, v = [float(x[4]) for x in k], [float(x[7]) for x in k]
    jour = k[-288:]
    haut, bas = max(float(x[2]) for x in jour), min(float(x[3]) for x in jour)
    var = lambda n: (p[-1] / p[-1 - n] - 1) * 100 if len(p) > n else (p[-1] / p[0] - 1) * 100
    d = [b - a for a, b in zip(p[-43:], p[-42:])]
    gains, pertes = sum(x for x in d if x > 0), -sum(x for x in d if x < 0)
    logs = [math.log(b / a) for a, b in zip(p[-73:], p[-72:])]
    recent, normal = sum(v[-7:-1]) / 6, sum(v[-288:]) / len(v[-288:])      # la bougie en cours est incomplète
    # Résistance et support : derniers sommets et creux locaux (1 h autour), sinon l'extrême des 24 h.
    H, B = [float(x[2]) for x in jour], [float(x[3]) for x in jour]
    sommets = [H[i] for i in range(6, len(H) - 6) if H[i] == max(H[i - 6:i + 7]) and H[i] > p[-1] * 1.0005]
    creux = [B[i] for i in range(6, len(B) - 6) if B[i] == min(B[i - 6:i + 7]) and B[i] < p[-1] * 0.9995]
    res, sup = min(sommets) if sommets else haut, max(creux) if creux else bas
    return {"res": max(0.0, (res / p[-1] - 1) * 100), "sup": max(0.0, (1 - sup / p[-1]) * 100), "vol_min": normal / 5,
            "m15": var(3), "h1": var(12), "h4": var(48), "h24": var(288),
            "rsi": 100 * gains / (gains + pertes) if gains + pertes else 50.0,
            "place": (p[-1] - bas) / (haut - bas) * 100 if haut > bas else 50.0,
            "volume": recent / normal if normal else 1.0,
            "agitation": math.sqrt(sum(x * x for x in logs) / len(logs) * 12) * 100}
