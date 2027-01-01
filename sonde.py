import json, time, urllib.request, collections, sys
W="6WxiAPEuDrKncBDfm87zA1DiSbtCksSrM5oGgdN3HBug"; SOL="So11111111111111111111111111111111111111112"; US={"EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v","Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB"}
U=["https://api.mainnet-beta.solana.com","https://solana-rpc.publicnode.com"]
def rpc(m,p):
    for k in range(8):
        try:
            r=urllib.request.Request(U[k%2] if k>1 else U[0],json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode(),{"Content-Type":"application/json"})
            x=json.load(urllib.request.urlopen(r,timeout=20))
            if "result" in x: return x["result"]
        except Exception as e: pass
        time.sleep(1.5+k)
S=[]; b=None
while len(S)<4000:
    q=rpc("getSignaturesForAddress",[W,{"limit":1000,**({"before":b} if b else {})}])
    if not q: break
    S+=q; b=q[-1]["signature"]
    if len(q)<1000: break
print("transactions",len(S),"de",time.strftime("%d/%m/%y",time.gmtime(S[-1]["blockTime"])),"à",time.strftime("%d/%m %H:%M",time.gmtime(S[0]["blockTime"]+3600)))
px=float(json.load(urllib.request.urlopen("https://data-api.binance.vision/api/v3/ticker/price?symbol=SOLUSDT"))["price"])
M=collections.defaultdict(lambda:[0,0,0,0,None,None,0]); lu=0; t0=time.time(); depots=0
for s in [s for s in S if not s["err"]]:
    if time.time()-t0>1000 or lu>=1500: break
    x=rpc("getTransaction",[s["signature"],{"encoding":"jsonParsed","maxSupportedTransactionVersion":1,"commitment":"confirmed"}])
    if not x: continue
    lu+=1; m=x["meta"]; K=[a["pubkey"] for a in x["transaction"]["message"]["accountKeys"]]
    d=collections.Counter(); i=K.index(W) if W in K else None
    if i is not None: d["$"]+=(m["postBalances"][i]-m["preBalances"][i])/1e9*px
    for sg,L in ((-1,m["preTokenBalances"]),(1,m["postTokenBalances"])):
        for a in L:
            if a.get("owner")==W:
                v=sg*float(a["uiTokenAmount"]["uiAmountString"] or 0)
                if a["mint"]==SOL: d["$"]+=v*px
                elif a["mint"] in US: d["$"]+=v
                else: d[a["mint"]]+=v
    J=[k for k,v in d.items() if k!="$" and abs(v)>1e-9]; t=s["blockTime"]
    if len(J)==1:
        z=M[J[0]]; v=d[J[0]]; usd=d["$"]
        if abs(usd)<.02 : z[6]+=1; continue
        if v>0: z[0]+=-usd; z[2]+=1; z[4]=min(z[4] or t,t)
        else: z[1]+=usd; z[3]+=1; z[5]=max(z[5] or t,t)
    elif not J: depots+=d["$"]
    time.sleep(.12)
last=t; print("lues",lu,"jusqu'au",time.strftime("%d/%m/%y %H:%M",time.gmtime(last)),"dépôts/retraits nets",round(depots,1),"prix SOL",px)
C=[(k,*v) for k,v in M.items() if v[2] and v[3]]; O=[(k,*v) for k,v in M.items() if v[2] and not v[3]]; V=[k for k,v in M.items() if v[3] and not v[2]]
g=[c[2]-c[1] for c in C]; print("jetons achetés et vendus",len(C),"gagnants",sum(x>0 for x in g),"misé",round(sum(c[1] for c in C)),"gain",round(sum(g)),"| jamais revendus",len(O),"coût",round(sum(c[1] for c in O)),"| vendus sans achat vu",len(V))
T=[(c[6]-c[5])/60 for c in C if c[5] and c[6]]; T.sort(); M1=sorted(c[1] for c in C)
if C: print("durée médiane min",round(T[len(T)//2],1),"mise médiane",round(M1[len(M1)//2],1),"sans les 3 meilleurs",round(sum(sorted(g)[:-3])))
j=collections.defaultdict(lambda:[0,0,0])
for c,x in zip(C,g): q=j[time.strftime("%y-%m",time.gmtime(c[6]))]; q[0]+=1; q[1]+=x>0; q[2]+=x
print({k:[a,b,round(x)] for k,(a,b,x) in sorted(j.items())})
for c,x in sorted(zip(C,g),key=lambda y:-abs(y[1]))[:12]: print(c[0][:8],round(c[1]),round(c[2]),round(x),c[3],c[4])
