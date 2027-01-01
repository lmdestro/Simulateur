"""Lecture directe de la blockchain Solana : chaque échange sur PumpSwap, où vont les jetons sortis de Pump.fun. Gratuit, sans compte ni clé."""
import asyncio, base64, json, struct, time
from collections import deque

PROGRAMME = "pAMMBay6oceH9fJKBRHGP5D4bD4sWpmSwMn52FMfXEA"
NOEUDS = ["wss://api.mainnet-beta.solana.com", "wss://solana-rpc.publicnode.com", "wss://solana.drpc.org"]
ACHAT, VENTE = bytes([103, 244, 82, 31, 44, 245, 119, 119]), bytes([62, 47, 55, 10, 165, 3, 220, 42])
P_ACHAT, P_VENTE = ("Program data: " + base64.b64encode(x).decode()[:10] for x in (ACHAT, VENTE))
ABC = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"


def b58(b):
    n, s = int.from_bytes(b, "big"), ""
    while n:
        n, r = divmod(n, 58)
        s = ABC[r] + s
    return "1" * (len(b) - len(b.lstrip(b"\0"))) + s


def echange(d):
    """Un achat ou une vente. Les réserves annoncées sont celles d'avant l'échange."""
    a = d[:8] == ACHAT
    t, base, _, _, _, pb, pq, qa, lp, lf, pr = struct.unpack_from("<q10Q", d, 8)
    cc = struct.unpack_from("<Q", d, 344)[0]
    if not base or not pb or (a and base >= pb):
        return None
    # Le prix réel tient compte d'une réserve virtuelle absente du message : on la retrouve à partir de l'échange lui-même.
    q = qa * ((pb - base) if a else (pb + base)) / base
    return {"pool": d[120:152], "achat": a, "base": base, "sol": qa / 1e9, "qui": d[152:184], "t": t, "b": pb - base if a else pb + base, "q": (q + qa if a else q - qa) / 1e9, "frais": (lp + pr + cc) / 1e4}


def decoder(L):
    for x in L:
        if x.startswith(P_ACHAT) or x.startswith(P_VENTE):
            try:
                d = base64.b64decode(x[14:])
                if d[:8] in (ACHAT, VENTE):
                    e = echange(d)
                    if e:
                        yield e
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
