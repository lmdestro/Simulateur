"""Lecture directe de la blockchain Solana : chaque création, achat et vente sur Pump.fun. Gratuit, sans compte ni clé."""
import asyncio, base64, json, struct, time
from collections import deque

PROGRAMME = "6EF8rrecthR5Dkzon8Nwu78hRvfCKubJ14M5uBEwF6P"
NOEUDS = ["wss://api.mainnet-beta.solana.com", "wss://solana-rpc.publicnode.com", "wss://solana.drpc.org"]
TRADE, CREATION = bytes([189, 219, 127, 211, 78, 230, 97, 238]), bytes([27, 114, 169, 77, 222, 235, 99, 118])
P_TRADE, P_CREATION = ("Program data: " + base64.b64encode(x).decode()[:10] for x in (TRADE, CREATION))
ABC = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"


def b58(b):
    n, s = int.from_bytes(b, "big"), ""
    while n:
        n, r = divmod(n, 58)
        s = ABC[r] + s
    return "1" * (len(b) - len(b.lstrip(b"\0"))) + s


def trade(d):
    sol, jet, achat = struct.unpack_from("<QQ?", d, 40)
    t, vs, vj, _, rj = struct.unpack_from("<qQQQQ", d, 89)
    f1, _ = struct.unpack_from("<QQ", d, 161)
    f2 = struct.unpack_from("<Q", d, 209)[0]
    return {"g": "trade", "m": d[8:40], "sol": sol / 1e9, "jet": jet, "achat": achat, "qui": d[57:89], "t": t, "vs": vs / 1e9, "vj": vj, "rj": rj, "frais": (f1 + f2) / 1e4}


def creation(d):
    o, T = 8, []
    for _ in range(3):
        n = struct.unpack_from("<I", d, o)[0]
        T.append(d[o + 4:o + 4 + n].decode("utf8", "replace"))
        o += 4 + n
    m, createur = d[o:o + 32], d[o + 96:o + 128]
    t, vj, vs, rj = struct.unpack_from("<qQQQ", d, o + 128)
    return {"g": "creation", "nom": T[0], "sym": T[1], "m": m, "createur": createur, "t": t, "vs": vs / 1e9, "vj": vj, "rj": rj}


def decoder(L):
    for x in L:
        if x.startswith(P_TRADE) or x.startswith(P_CREATION):
            try:
                d = base64.b64decode(x[14:])
                if d[:8] == TRADE:
                    yield trade(d)
                elif d[:8] == CREATION:
                    yield creation(d)
            except Exception:
                continue


class Flux:
    """Plusieurs nœuds publics à la fois : si l'un coupe, les autres continuent. Chaque transaction ne compte qu'une fois."""
    def __init__(s, recevoir):
        s.recevoir, s.vus, s.ordre, s.etat, s.dernier = recevoir, set(), deque(), {n: 0 for n in NOEUDS}, 0.0

    def message(s, v, slot, now):
        sig = v["signature"]
        if v["err"] or sig in s.vus:
            return
        s.vus.add(sig)
        s.ordre.append(sig)
        if len(s.ordre) > 150000:
            s.vus.discard(s.ordre.popleft())
        for e in decoder(v["logs"]):
            s.dernier = now
            s.recevoir(e, slot, now)

    async def noeud(s, url):
        import websockets
        attente = 1
        while True:
            try:
                async with websockets.connect(url, max_size=None, open_timeout=15, ping_interval=20, ping_timeout=30, max_queue=4096) as w:
                    await w.send(json.dumps({"jsonrpc": "2.0", "id": 1, "method": "logsSubscribe", "params": [{"mentions": [PROGRAMME]}, {"commitment": "processed"}]}))
                    while True:
                        m = await asyncio.wait_for(w.recv(), 25)
                        if "logsNotification" not in m[:80]:
                            continue
                        r = json.loads(m)["params"]["result"]
                        s.etat[url] += 1
                        attente = 1
                        s.message(r["value"], r["context"]["slot"], time.time())
            except asyncio.CancelledError:
                raise
            except Exception as e:
                print(time.strftime("%H:%M:%S"), url, type(e).__name__, str(e)[:100], flush=True)
            await asyncio.sleep(attente)
            attente = min(60, attente * 2)
