import time, numpy as np, subprocess, os
import labo as L
from marche import BINANCE, Marche
m = Marche(); m.choisir_top(); m.coter(); h = L.Histoire(m, BINANCE); h.charger()
D, b = h.donnees()
np.savez_compressed("prix.npz", coins=np.array(D.coins), t=D.t, X=np.stack(b[:6]).astype("f8"), spread=np.array([b[6].get(c, .05) for c in D.coins]))
for c in (["config", "user.name", "simulateur"], ["config", "user.email", "simulateur@users.noreply.github.com"], ["add", "prix.npz"], ["commit", "-qm", "Prix pour diagnostic"], ["push", "-q"]): print(subprocess.run(["git", *c], capture_output=True, text=True).stderr[:200])
