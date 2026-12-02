"""F-029: segunda caída (NAS/SPX) con la otra abierta a peso 0,25 (A) o 0 (B). Variantes fijadas en ideas.md (1-dic-2026)."""
import sys, numpy as np, pandas as pd
sys.path.insert(0,"agente/herramientas"); from fondeo import *
P=plan_completo()
cn,cs=P["caída nas"],P["caída spx"]
def segunda(a,b,empate_a_primero):
    """marca las operaciones de a que entran con una de b abierta (b entró antes)."""
    m=[]
    for t in a.t.values:
        x=b[(b.t<t if empate_a_primero else b.t<=t)&(b.fin_t>t)]
        m.append(len(x)>0)
    return np.array(m)
sn=segunda(cn,cs,True)    # nas: segunda si spx entró estrictamente antes
ss=segunda(cs,cn,False)   # spx: segunda si nas entró antes o a la vez
print("segundas: NAS",sn.sum(),"de",len(cn)," SPX",ss.sum(),"de",len(cs))
def anio(o): return pd.to_datetime(o.t,unit="s").dt.year
for nom,o,s in (("NAS",cn,sn),("SPX",cs,ss)):
    o=o.copy(); o["seg"]=s; o["y"]=anio(o)
    for tr,(a,b) in {"2003-15":(2003,2015),"2016-22":(2016,2022),"2023-26":(2023,2026),"todo":(2003,2026)}.items():
        x=o[(o.y>=a)&(o.y<=b)]
        g=x.groupby("seg").R.agg(["count","mean"]).round(3)
        print(nom,tr,g.to_dict("index"))
def con(w):
    Q={k:v.copy() for k,v in P.items()}
    for k,o,s in (("caída nas",cn,sn),("caída spx",cs,ss)):
        q=o.copy(); q.loc[s,"peso"]=w; Q[k]=q
    return Q
for nom,w in (("BASE (0,5)",0.5),("A: 0,25",0.25),("B: 0",0.0)):
    print("\n######",nom)
    print(tabla_retos(con(w),"5ers",["colchon"]))
    print(tabla_retos(con(w),"ftmo1",[0.01]))
    d=diario(con(w),0.01); print("peor día al 1 %:",round(d.min()*100,2))
