import asyncio, base64, collections, json, time, struct, urllib.request
import websockets
P="6EF8rrecthR5Dkzon8Nwu78hRvfCKubJ14M5uBEwF6P"
T=bytes([189,219,127,211,78,230,97,238]); C=bytes([27,114,169,77,222,235,99,118])
async def sol(url,dur=90):
    n=collections.Counter(); ex={}; retard=[]; t0=time.time()
    try:
        async with websockets.connect(url,max_size=None,ping_interval=20,open_timeout=15) as w:
            await w.send(json.dumps({"jsonrpc":"2.0","id":1,"method":"logsSubscribe","params":[{"mentions":[P]},{"commitment":"processed"}]}))
            while time.time()-t0<dur:
                m=json.loads(await asyncio.wait_for(w.recv(),20)); n["msg"]+=1
                if "params" not in m: print(url,"rep",str(m)[:200]); continue
                v=m["params"]["result"]["value"]; n["err"]+=bool(v["err"]); L=v["logs"]; n["tronq"]+=any("truncated" in x for x in L)
                for x in L:
                    if x.startswith("Program data: "):
                        try: d=base64.b64decode(x[14:])
                        except Exception: n["b64"]+=1; continue
                        k="trade" if d[:8]==T else "create" if d[:8]==C else d[:8].hex()
                        if v["err"]: k+="-err"
                        n[k]+=1; ex.setdefault(k,d.hex())
                        if k=="trade": retard.append(time.time()-struct.unpack_from("<q",d,8+32+16+1+32)[0]); n["taille%d"%len(d)]+=1
    except Exception as e: print(url,"ERREUR",type(e).__name__,str(e)[:200])
    print(url,dict(n),"retard méd",sorted(retard)[len(retard)//2] if retard else None); 
    for k in ("trade","create"): print(k,ex.get(k))
    for k in ex: print("  autre",k,len(ex[k])//2)
async def portal():
    n=0
    try:
        async with websockets.connect("wss://pumpportal.fun/api/data",open_timeout=15) as w:
            await w.send('{"method":"subscribeNewToken"}'); await w.send('{"method":"subscribeMigration"}'); t=time.time(); ex=[]
            while time.time()-t<60: m=await asyncio.wait_for(w.recv(),30); n+=1; ex.append(m)
            print("portal",n,ex[1:4])
    except Exception as e: print("portal ERREUR",n,type(e).__name__,str(e)[:200])
def get(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=15) as r: print(u[:70],r.status,r.read()[:900])
    except Exception as e: print(u[:70],"ERREUR",str(e)[:150])
async def main():
    await sol("wss://api.mainnet-beta.solana.com"); await sol("wss://solana-rpc.publicnode.com"); await portal()
    get("https://frontend-api-v3.pump.fun/coins?offset=0&limit=2&sort=created_timestamp&order=DESC&includeNsfw=true")
    get("https://data-api.binance.vision/api/v3/ticker/price?symbol=SOLUSDT"); get("https://api.dexscreener.com/latest/dex/search?q=pumpswap")
asyncio.run(main())
