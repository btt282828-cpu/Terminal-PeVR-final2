"""F-033: frenar tras racha de pérdidas. Variantes fijadas en ideas.md (3-dic-2026): A N3 x0.5, B N2 x0.5, C N3 x0. Azar: mismas recortadas al azar."""
import sys, numpy as np, pandas as pd
sys.path.insert(0,"agente/herramientas"); from fondeo import *
P=plan_completo()
filas=[]
for k,o in P.items():
    for i,(t,f,r) in enumerate(zip(o.t.values,o.fin_t.values,o.R.values)): filas.append((k,i,t,f,r))
A=pd.DataFrame(filas,columns=["k","i","t","f","R"])
cerr=A.sort_values("f").reset_index(drop=True); fs=cerr.f.values; loss=(cerr.R.values<=0).astype(int)
cs=np.concatenate([[0],np.cumsum(loss)])
def racha(N):
    """True si las N últimas operaciones cerradas (fin < entrada) fueron todas pérdidas."""
    n=np.searchsorted(fs,A.t.values,side="left")   # nº cerradas antes de entrar
    ok=n>=N
    s=np.where(ok,cs[n]-cs[np.maximum(n-N,0)],0)
    return ok&(s==N)
def con(mask,fac):
    Q={k:v.copy() for k,v in P.items()}
    for k in Q:
        m=mask[(A.k==k).values]; q=Q[k]; q.loc[m,"peso"]=q.peso.values[m]*fac
    return Q
def rep(nom,Q):
    print("\n######",nom)
    print(tabla_retos(Q,"5ers",["colchon"]))
    print(tabla_retos(Q,"ftmo1",[0.01]))
    d=diario(Q,0.01); print("peor día al 1 %:",round(d.min()*100,2))
rep("BASE",P)
for nom,N,fac in (("A N3 x0,5",3,0.5),("B N2 x0,5",2,0.5),("C N3 x0",3,0.0)):
    m=racha(N); print(f"\n{nom}: recortadas {m.sum()} de {len(A)} ({m.mean()*100:.0f} %); R medio de las recortadas {A.R[m].mean():.3f} frente a {A.R[~m].mean():.3f} de las demás")
    for tr,(a,b) in {"2003-15":(2003,2015),"2016-22":(2016,2022),"2023-26":(2023,2026)}.items():
        y=pd.to_datetime(A.t,unit="s").dt.year; s=(y>=a)&(y<=b)
        print("  ",tr,"N recortadas",int((m&s).sum()),"R recortadas",round(A.R[m&s].mean(),3),"R resto",round(A.R[~m&s].mean(),3))
    rep(nom,con(m,fac))
    if nom.startswith("A"):
        rng=np.random.default_rng(1)
        for sem in range(3):
            idx=rng.choice(len(A),m.sum(),replace=False); mm=np.zeros(len(A),bool); mm[idx]=True
            rep(f"AZAR semilla {sem} (mismo nº recortadas que A)",con(mm,fac))
