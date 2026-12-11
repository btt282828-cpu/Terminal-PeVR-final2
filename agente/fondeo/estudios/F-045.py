"""F-045: dos retos a la vez con el mismo robot. Variantes fijadas el 10-dic: A 5ers colchón + FTMO1 1 %; B 5ers colchón + 5ers 2 %; C 5ers colchón + FTMO1 1,25 %."""
import sys, numpy as np, pandas as pd
sys.path.insert(0,"agente/herramientas"); from fondeo import *
P=plan_completo()
R1=diario(P,1.0)
def ret(firma,riesgo):
    return retos(R1,firma,COLCHON) if riesgo=="colchon" else retos(diario(P,riesgo),firma)
base=ret("5ers","colchon")
cuentas={"A":ret("ftmo1",0.01),"B":ret("5ers",0.02),"C":ret("ftmo1",0.0125)}
def stats(x,nom,otro=None):
    out=[]
    for tr,a,b in TRAMOS:
        s=(x.inicio.dt.year>=a)&(x.inicio.dt.year<=b); y=x[s]
        f=dict(var=nom,tramo=tr,n=len(y))
        for mm in (3,6,12):
            z=y[y.datos>=mm]; f[f"≤{mm}m"]=round(((z.pasa_cualquiera)&(z.meses_min<=mm)).mean()*100) if len(z) else None
        f["pasa"]=round(y.pasa_cualquiera.mean()*100); f["queman_ambas"]=round(y.ambas_queman.mean()*100)
        f["cuotas_por_pase"]=round(y.cuotas.sum()/max(y.pasa_cualquiera.sum(),1),2)
        out.append(f)
    return pd.DataFrame(out)
def unir(a,b):
    x=a[["inicio","res","meses","datos"]].merge(b[["inicio","res","meses"]],on="inicio",suffixes=("1","2"))
    ps1=x.res1=="pasa"; ps2=x.res2=="pasa"
    x["pasa_cualquiera"]=ps1|ps2
    m1=np.where(ps1,x.meses1,np.inf); m2=np.where(ps2,x.meses2,np.inf); x["meses_min"]=np.minimum(m1,m2)
    x["ambas_queman"]=(x.res1=="quema")&(x.res2=="quema")
    # cuotas: 2 cuentas, +1 por cada quema (se repone la cuenta quemada una vez, aproximado)
    x["cuotas"]=2+(x.res1=="quema").astype(int)+(x.res2=="quema").astype(int)
    return x
# línea base sola
bs=base.rename(columns={}).copy(); bs["pasa_cualquiera"]=bs.res=="pasa"; bs["meses_min"]=np.where(bs.pasa_cualquiera,bs.meses,np.inf)
bs["ambas_queman"]=bs.res=="quema"; bs["cuotas"]=1+(bs.res=="quema").astype(int)
pd.set_option("display.width",200)
print(stats(bs,"BASE 5ers colchón"))
for k,v in cuentas.items():
    print(stats(unir(base,v),k))
