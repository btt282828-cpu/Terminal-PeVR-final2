import sys; sys.path.insert(0,"agente/herramientas")
from fondeo import *
import numpy as np, pandas as pd
def tramo(t):
    y=pd.to_datetime(t,unit="s",utc=True).year
    return "aprender<=2018" if y<=2018 else ("comprobar19-22" if y<=2022 else "caja23-hoy")
def tst(r):
    r=np.asarray(r); return (r.mean()/(r.std(ddof=1)/np.sqrt(len(r)))) if len(r)>2 and r.std()>0 else np.nan
for nombre,f in [("A motor1",sistema_actual),("B caida",caida)]:
    O=pd.concat([f(a).assign(act=a) for a in ["spx","nas"]])
    O["h"]=pd.to_datetime(O.t,unit="s",utc=True).dt.hour
    O["ny"]=(O.h>=13)&(O.h<=20); O["tr"]=O.t.map(tramo)
    print("==",nombre,len(O))
    for tr in ["aprender<=2018","comprobar19-22","caja23-hoy"]:
        for ny in [True,False]:
            x=O[(O.tr==tr)&(O.ny==ny)].R
            print(f"{tr:16s} NY={ny!s:5s} N={len(x):4d} R={x.mean():+.3f} t={tst(x):+.2f}")
