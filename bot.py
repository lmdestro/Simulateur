import subprocess, sys, json, numpy as np, labo as L
z=np.load('prix.npz'); C=[str(c) for c in z['coins']]; X=z['X']; sp=dict(zip(C,z['spread'])); D=L.Donnees(C,z['t'],*X,sp)
o=[np.__version__, sys.version]
for k in ("rsi","bollinger","ma20","ma200","acheteurs"): o.append(k+" "+str(np.round(np.nanquantile(D.m[k][:,D.debut:],[0,.05,.5,.95,1]),3)))
base=[["acheteurs","<",43.9],["fond","<",1.6],["ma200","<",-1.62]]
for e in ([],[["rsi","<",.996]]): o.append(str(L.evaluer(L.propre({"nom":"x","conditions":base+e,"sens":"long","stop":1.28,"objectif":3.22,"duree":87}),D)))
lab=L.Labo(); lab.D=D
import random; random.seed(1)
o.append("tirages rsi "+str([round(c[2],3) for c in (lab.condition() for _ in range(900)) if c[0]=="rsi"][:25]))
r=L.propre({"nom":"x","conditions":[["rsi","<",50.0],["ma200","<",-1.0]],"sens":"long","stop":1,"objectif":2,"duree":20})
for _ in range(400): r=lab.muter(r) or r
o.append("dérive de mutation "+L.decrire(r)); open("rapport.txt","w").write("\n".join(o))
for c in (["config","user.name","simulateur"],["config","user.email","simulateur@users.noreply.github.com"],["add","rapport.txt"],["commit","-qm","Rapport"],["push","-q"]): subprocess.run(["git",*c])
