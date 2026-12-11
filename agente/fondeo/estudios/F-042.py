"""F-042: caída (NAS/SPX) con peso x1,5 si VIX/VIX3M del cierre previo >= 1,0 (A) ; x0,5 si < 0,9 (B = A + recorte). Fijado el 8-dic (una partición).
Cierre previo = el último día NY anterior al día de la entrada. Azar justo: mismo nº de operaciones re-ponderadas al azar (20 semillas)."""
import sys, numpy as np, pandas as pd
sys.path.insert(0,"agente/herramientas"); from fondeo import *
P=plan_completo()
d="historico_seguimiento_NO_BORRAR/historiales/"
def ld(f):
    x=pd.read_csv(d+f); x.columns=[c.lower() for c in x.columns]
    dc=[c for c in x.columns if "date" in c or c=="fecha"][0]; cc=[c for c in x.columns if "close" in c][0]
    return pd.Series(x[cc].values,index=pd.to_datetime(x[dc]).dt.normalize())
vix=ld("cboe_vix.csv"); v3=ld("cboe_vix3m.csv"); rat=(vix/v3).dropna()
def ratio_prev(t):
    dia=pd.to_datetime(t,unit="s",utc=True).tz_convert("America/New_York").normalize().tz_localize(None)
    s=rat[rat.index<dia]; return s.iloc[-1] if len(s) else np.nan
G={}
for k in ("caída nas","caída spx"):
    o=P[k]; o=o.copy(); o["rat"]=[ratio_prev(t) for t in o.t.values]; G[k]=o
y=lambda o: pd.to_datetime(o.t,unit="s").dt.year
print("N con ratio:",{k:int(v.rat.notna().sum()) for k,v in G.items()})
for k,o in G.items():
    print("\n##",k)
    for tr,a,b in TRAMOS+TROZOS:
        s=(y(o)>=a)&(y(o)<=b)
        hi=o[s&(o.rat>=1.0)]; lo=o[s&(o.rat<0.9)]; me=o[s&(o.rat>=0.9)&(o.rat<1.0)]
        f=lambda z:f"N{len(z):3d} R{z.R.mean():+.3f}" if len(z) else "N  0"
        print(f"{tr:18s} ratio>=1: {f(hi)} | 0.9-1: {f(me)} | <0.9: {f(lo)}")
def con(fh,fl,mask_az=None):
    Q={k:v.copy() for k,v in P.items()}
    for k in G:
        o=G[k]; w=Q[k].peso.values.copy()
        if mask_az is None:
            w=np.where(o.rat.values>=1.0,w*fh,w); w=np.where(o.rat.values<0.9,w*fl,w)
        Q[k]["peso"]=w
    return Q
def rep(n,Q):
    print("\n######",n); print(tabla_retos(Q,"5ers",["colchon"])); print(tabla_retos(Q,"ftmo1",[0.01]))
rep("BASE",P)
rep("A x1,5 si ratio>=1",con(1.5,1.0))
rep("B A + x0,5 si ratio<0,9",con(1.5,0.5))
# azar: mismas cantidades de ops re-ponderadas x1,5 al azar
rng=np.random.default_rng(3)
for s in range(3):
    Q={k:v.copy() for k,v in P.items()}
    for k in G:
        n=int((G[k].rat>=1.0).sum()); idx=rng.choice(len(Q[k]),n,replace=False); w=Q[k].peso.values.copy(); w[idx]*=1.5; Q[k]["peso"]=w
    rep(f"AZAR semilla {s}",Q)
