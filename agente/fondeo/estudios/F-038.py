"""F-038: si ya hay 2 operaciones del plan abiertas al entrar la tercera, esta entra a peso 0,5 (A) o 0 (B). Variantes fijadas el 4-dic. Azar: mismas recortadas al azar."""
import sys, numpy as np, pandas as pd
sys.path.insert(0,"agente/herramientas"); from fondeo import *
P=plan_completo()
filas=[]
for k,o in P.items():
    for i,(t,f,r) in enumerate(zip(o.t.values,o.fin_t.values,o.R.values)): filas.append((k,i,t,f,r))
A=pd.DataFrame(filas,columns=["k","i","t","f","R"])
t=A.t.values; f=A.f.values
# abiertas al entrar = otras operaciones con entrada anterior (o igual, desempate por orden) y salida posterior
ab=np.zeros(len(A),int)
for j in range(len(A)):
    ab[j]=int(((t<t[j])|((t==t[j])&(np.arange(len(A))<j)))[ :].__and__(f>t[j]).sum())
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
mk=ab>=2
print("abiertas al entrar: 0:",(ab==0).sum()," 1:",(ab==1).sum()," 2+:",mk.sum()," de",len(A))
y=pd.to_datetime(A.t,unit="s").dt.year
for tr,(a,b) in {"2003-15":(2003,2015),"2016-22":(2016,2022),"2023-26":(2023,2026)}.items():
    s=(y>=a)&(y<=b); print(tr,"N con 2+ abiertas",int((mk&s).sum()),"R",round(A.R[mk&s].mean(),3),"R resto",round(A.R[~mk&s].mean(),3))
for nom,fac in (("A peso 0,5",0.5),("B peso 0",0.0)):
    rep(nom,con(mk,fac))
    if fac==0.5:
        rng=np.random.default_rng(1)
        for sem in range(3):
            idx=rng.choice(len(A),mk.sum(),replace=False); mm=np.zeros(len(A),bool); mm[idx]=True
            rep(f"AZAR semilla {sem}",con(mm,fac))
