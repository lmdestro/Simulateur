"""Vrais prix des 50 plus grosses cryptos : liste CoinGecko, prix d'achat et de vente Binance (données publiques, sans clé)."""
import json
import math
import time
import urllib.parse
import urllib.request

BINANCE = "https://data-api.binance.vision/api/v3"
GECKO = "https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&order=market_cap_desc&per_page=150&page=1"
# Stables, or et versions emballées d'un autre coin : rien à trader dessus.
EXCLUS = set("U USDT USDC DAI USDE USDS FDUSD TUSD USD1 PYUSD BUSD USDP RLUSD USDD USDG EURC EURI EUR AEUR XUSD BFUSD USTC "
             "PAXG XAUT WBTC WETH WBETH STETH WSTETH BNSOL CBBTC WEETH".split())
TAILLE = 50


TECHNIQUE = []


def fond(*x, **_):
    """Message d'arrière-plan : visible dans la page Détails, pas dans le direct."""
    TECHNIQUE.append(time.strftime("%H:%M ", time.gmtime()) + " ".join(str(y) for y in x)[:200])
    del TECHNIQUE[:-40]


def lire(url):
    req = urllib.request.Request(url, headers={"User-Agent": "simulateur-papier/1.0", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


class Marche:
    def __init__(self, lire=lire, horloge=time.time, pause=0.1):
        self.lire, self.horloge, self.pause = lire, horloge, pause
        self.coins, self.source = [], ""
        self.cote, self.mesures = {}, {}         # coin -> (achat, vente) ; coin -> indicateurs
        self.releves = self.erreurs = 0

    def essai(self, quoi, url):
        try:
            return self.lire(url)
        except Exception as err:
            self.erreurs += 1
            fond(f"{quoi} indisponible : {err}", flush=True)

    def choisir_top(self, obligatoires=()):
        """Les 50 plus grosses capitalisations négociables ; à défaut, les 50 plus échangées."""
        tout = self.essai("Binance", f"{BINANCE}/ticker/24hr") or []
        volumes = {x["symbol"][:-4]: float(x["quoteVolume"]) for x in tout
                   if x["symbol"].endswith("USDT") and float(x["quoteVolume"]) > 0 and float(x["bidPrice"]) > 0}
        cap = self.essai("CoinGecko", GECKO) or []
        noms = [str(x.get("symbol", "")).upper() for x in cap]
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
    return {"m15": var(3), "h1": var(12), "h4": var(48), "h24": var(288),
            "rsi": 100 * gains / (gains + pertes) if gains + pertes else 50.0,
            "place": (p[-1] - bas) / (haut - bas) * 100 if haut > bas else 50.0,
            "volume": recent / normal if normal else 1.0,
            "agitation": math.sqrt(sum(x * x for x in logs) / len(logs) * 12) * 100}
