"""Control «misma caída» del marcador (25-dic-2026). Comprobación del notario, no una idea nueva. Una sola definición.
SUELO, EARLY, 0/3, CAPITUL y GRADUADO saltan después de bajadas: parte de su ventaja puede ser que ese fondo, caído,
rebota solo. Aquí cada episodio se compara con los días del MISMO activo, dentro del periodo del cable, en los que
estaba a una distancia parecida (±2,5 puntos) de su máximo de 20 sesiones. neto = dirección × (exceso frente al SPY a
20 sesiones del episodio − media de esos días). Hacen falta ≥ 5 días parecidos.
Uso (desde la raíz, después de cable_completo.py):  python agente/estudios/control_suelo_caida.py
"""
import importlib.util
import json
import math

import numpy as np
import pandas as pd

spec = importlib.util.spec_from_file_location("preparar", "agente/preparar.py")
P = importlib.util.module_from_spec(spec)
spec.loader.exec_module(P)

H, TOL = 20, 0.025
m = json.load(open("/tmp/agente/marcador_completo.json"))
E = pd.DataFrame(m["episodios"])
E["d"] = pd.to_datetime(E.date)
px, _ = P.precios(list(E.sym.unique()) + ["SPY"], E.d.min() - pd.Timedelta(days=60))
spy = px["SPY"].dropna()


def t_de(v):
    v = np.asarray(v, float)
    return v.mean() / (v.std(ddof=1) / math.sqrt(len(v))) if len(v) > 2 and v.std(ddof=1) > 0 else float("nan")


ok = E[(E[f"e{H}"] == "ok") & E[f"x{H}"].notna()].copy()
f0, f1 = E.d.min(), ok.d.max() + pd.Timedelta(days=1)
filas = []
for _, r in ok.iterrows():
    s = px[r.sym].dropna()
    dd = s / s.rolling(20, min_periods=5).max() - 1
    x = ((s.shift(-H) / s - 1) - (spy.shift(-H) / spy - 1).reindex(s.index)).dropna()
    pos = s.index.searchsorted(r.d, side="right") - 1          # cierre del día de la señal
    if pos < 0:
        continue
    mio = dd.iloc[pos]
    par = x[(x.index >= f0) & (x.index <= f1) & ((dd.reindex(x.index) - mio).abs() <= TOL)]
    if len(par) < 5:
        continue
    filas.append(dict(senal=r.senal, d=r.d, dd=100 * mio, x=r[f"x{H}"], base=r.dir * par.mean() * 100,
                      y=r[f"x{H}"] - r.dir * par.mean() * 100, dias=len(par)))
Y = pd.DataFrame(filas)
print(f"{'señal':<9}{'N':>4}{'fechas':>7}{'caída previa':>14}{'exceso':>8}{'misma caída':>13}{'NETO':>7}{'t ep.':>7}{'t fechas':>10}{'  días parecidos (mediana)':>26}")
for s, g in Y.groupby("senal"):
    if len(g) < 8 or s.startswith(("BALA", "PÁNICO", "SE VA", "NIVEL")):
        continue
    pf = g.groupby("d").y.mean()
    print(f"{s:<9}{len(g):>4}{len(pf):>7}{g.dd.median():>13.1f}%{g.x.mean():>8.2f}{g.base.mean():>13.2f}{g.y.mean():>7.2f}"
          f"{t_de(g.y):>7.2f}{t_de(pf):>10.2f}{g.dias.median():>26.0f}")

# las ventanas de 20 sesiones se solapan: casos de la misma temporada no son independientes. Neto por mes de la señal:
Y["mes"] = Y.d.dt.strftime("%Y-%m")
print("\nNeto medio por mes de la señal (nº de casos):")
for s in ("SUELO", "0/3", "EARLY"):
    g = Y[Y.senal == s].groupby("mes").y.agg(["mean", "size"])
    print(f"{s:<6}", " · ".join(f"{k}: {v['mean']:+.1f} ({int(v['size'])})" for k, v in g.iterrows()))
