import asyncio, base64, collections, json, struct, time, urllib.request, statistics as st
import websockets
P="pAMMBay6oceH9fJKBRHGP5D4bD4sWpmSwMn52FMfXEA"; B=bytes([103,244,82,31,44,245,119,119]); S=bytes([62,47,55,10,165,3,220,42])
from flux import b58
L={}; n=collections.Counter(); ret=[]; vu=set(); oct_=0
def ev(d,t):
    a=d[:8]==B; u=struct.unpack_from("<q14Q"[:0]+"<qQQQQQQQQQQQQQ",d,8)
    pool=d[120:152]; cc=struct.unpack_from("<Q",d,344)[0]
    ret.append(t-u[0]); L.setdefault(pool,[]).append((t,a,u[1],u[5],u[6],u[7],u[8],u[10],cc,u[13],d[152:184],len(d)))
async def go(url,dur):
    global oct_
    t0=time.time()
    while time.time()-t0<dur:
        try:
            async with websockets.connect(url,max_size=None,open_timeout=15,max_queue=4096) as w:
                await w.send(json.dumps({"jsonrpc":"2.0","id":1,"method":"logsSubscribe","params":[{"mentions":[P]},{"commitment":"processed"}]}))
                while time.time()-t0<dur:
                    m=await asyncio.wait_for(w.recv(),20); oct_+=len(m); n[url]+=1
                    if "logsNotification" not in m[:80]: continue
                    v=json.loads(m)["params"]["result"]["value"]
                    if v["err"]: n["err"]+=1; continue
                    if v["signature"] in vu: continue
                    vu.add(v["signature"]); n["tronq"]+=any("truncated" in x for x in v["logs"])
                    for x in v["logs"]:
                        if x.startswith("Program data: "):
                            try: d=base64.b64decode(x[14:])
                            except Exception: continue
                            if d[:8] in (B,S): n["ev"]+=1; ev(d,time.time())
        except Exception as e: print(url,type(e).__name__,str(e)[:120]); await asyncio.sleep(2)
def rpc(q):
    r=urllib.request.Request("https://api.mainnet-beta.solana.com",json.dumps(q).encode(),{"Content-Type":"application/json"}); return json.load(urllib.request.urlopen(r,timeout=20))
async def main():
    c=time.process_time(); await asyncio.gather(go("wss://api.mainnet-beta.solana.com",150),go("wss://solana-rpc.publicnode.com",150))
    print(dict(n),"Mo",oct_/1e6,"cpu",time.process_time()-c,"retard",st.median(ret),st.quantiles(ret,n=20)[-1],"pools",len(L))
    top=sorted(L,key=lambda p:-len(L[p])); act=[p for p in top if len(L[p])>=10]; print("actifs",len(act),[len(L[p]) for p in top[:30]])
    for p in top[:3]:
        print(b58(p))
        for a,b in zip(L[p][:8],L[p][1:9]):
            t,ac,base,pb,pq,qa,lb,pr,cc,uq,_,ln=a; k=(pb-base,pq+qa) if ac else (pb+base,pq-qa)
            print(ac,ln,"exec/prix",qa/base/(pq/pb),"suite si avant",b[3]/k[0],b[4]/k[1],"si après",b[3]/pb,b[4]/pq,"frais",lb,pr,cc)
    K=[b58(p) for p in act[:100]]; r=rpc({"jsonrpc":"2.0","id":1,"method":"getMultipleAccounts","params":[K,{"encoding":"base64"}]})
    Q=collections.Counter(); mint=[]
    for p,a in zip(act,r["result"]["value"]):
        if a: d=base64.b64decode(a["data"][0]); q=b58(d[75:107]); Q[q]+=1; mint.append(b58(d[43:75])) if q.startswith("So111") else 0
        if a and len(mint)<4: print(len(d),b58(d[43:75]),q,L[p][-1][4]/1e9)
    print(Q.most_common(6)); print("réserve SOL",sorted(round(L[p][-1][4]/1e9) for p in act[:100]))
    x=json.load(urllib.request.urlopen(urllib.request.Request("https://api.dexscreener.com/tokens/v1/solana/"+",".join(mint[:30]),headers={"User-Agent":"Mozilla/5.0"}),timeout=20))
    for y in x[:40]:
        if y["dexId"]=="pumpswap": print(y["baseToken"]["symbol"],y["pairAddress"][:6],y.get("liquidity",{}).get("usd"),y.get("marketCap"),round((time.time()*1000-y.get("pairCreatedAt",0))/36e5,1),"h",y["priceChange"])
    await go2()
async def go2():
    try: import sklearn; print("sklearn",sklearn.__version__)
    except Exception as e: print(e)
asyncio.run(main())
