"""F-034: caída en EUR/JPY a su escala (paso 1,2 %, stop 1,8 %, peso 0,5). Contraste: 2,4 %/3,6 %. Azar justo + azar 'caída igual' no disponible en la herramienta: se usa azar()."""
import sys, pandas as pd
sys.path.insert(0,"agente/herramientas"); from fondeo import *
m=minutos("eurjpy")
for nom,kw in (("escala EUR/JPY 1,2/1,8",dict(paso=0.012,stop=0.018)),("contraste 2,4/3,6",dict())):
    o=caida("eurjpy",**kw); az=azar(m,o)
    print("\n####",nom); print(resumen(o,az))
P=plan_completo(); Q=dict(P); o=caida("eurjpy",paso=0.012,stop=0.018); Q["caida_eurjpy"]=o
print("\nPLAN BASE"); print(tabla_retos(P,"5ers",["colchon"])); print(tabla_retos(P,"ftmo1",[0.01]))
print("\nPLAN + caída EUR/JPY"); print(tabla_retos(Q,"5ers",["colchon"])); print(tabla_retos(Q,"ftmo1",[0.01]))
print("peor día base",round(diario(P,0.01).min()*100,2),"con la nueva",round(diario(Q,0.01).min()*100,2))
