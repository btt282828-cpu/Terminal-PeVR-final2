"""F-049: ¿empezar el reto con el Nasdaq lejos de su máximo? (The5ers colchón, plan entero). Reglas fijadas en ideas.md antes de mirar."""
import sys, numpy as np, pandas as pd
sys.path.insert(0, "agente/herramientas")
from fondeo import *
plan = plan_completo()
R = retos(diario(plan, 1.0), "5ers", COLCHON)
m = minutos("nas"); h = velas(m, "1h")
idx = h.index.tz_convert("America/New_York") if h.index.tz is not None else h.index.tz_localize("UTC").tz_convert("America/New_York")
c = pd.Series(h["close"].values, index=idx.tz_localize(None).normalize()).groupby(level=0).last()
dd = c / c.rolling(252, min_periods=120).max() - 1
def dd_ini(t):
    x = dd[dd.index < t]
    return x.iloc[-1] if len(x) else np.nan
R["dd"] = [dd_ini(t) for t in R.inicio]
R = R.dropna(subset=["dd"]).copy()
R["pasa"] = (R.res == "pasa"); R["quema"] = (R.res == "quema")
R["p6"] = R.pasa & (R.meses <= 6); R["p3"] = R.pasa & (R.meses <= 3)
R["anio"] = R.inicio.dt.year
trozos = {"aprender ≤2018": (2003, 2018), "comprobar 2019-22": (2019, 2022), "caja 2023-hoy": (2023, 2100)}
rng = np.random.default_rng(11)
filas = []
for nom, thr in (("A ≥5 %", -0.05), ("B ≥8 % [principal]", -0.08), ("C ≥12 %", -0.12)):
    for tn, (a, b) in trozos.items():
        x = R[(R.anio >= a) & (R.anio <= b) & (R.datos >= 6)]
        d = x[x.dd <= thr]; o = x[x.dd > thr]
        if len(d) == 0 or len(o) == 0: filas.append((nom, tn, len(d), len(o))); continue
        dif = d.p6.mean() - o.p6.mean()
        # azar: mismo número de meses de inicio al azar
        sim = np.array([x.p6.values[rng.permutation(len(x))[:len(d)]].mean() - 0 for _ in range(1000)])
        sim = sim - x.p6.mean()
        p = (np.abs(sim) >= abs(d.p6.mean() - x.p6.mean())).mean()
        filas.append((nom, tn, len(d), len(o), round(d.p6.mean()*100), round(o.p6.mean()*100), round(d.p3.mean()*100), round(o.p3.mean()*100),
                      round(d.quema.mean()*100), round(o.quema.mean()*100), round(d.meses[d.pasa].median(), 1) if d.pasa.any() else None,
                      round(o.meses[o.pasa].median(), 1) if o.pasa.any() else None, round(p, 3), d.anio.nunique()))
cols = ["variante", "tramo", "N_caída", "N_resto", "≤6m caída", "≤6m resto", "≤3m caída", "≤3m resto", "quema caída", "quema resto", "med caída", "med resto", "p_azar", "años_caída"]
out = pd.DataFrame(filas, columns=cols[:len(max(filas, key=len))] if False else None)
print(pd.DataFrame(filas).to_string(index=False, header=False))
print(cols)
print("dd al inicio ahora:", dd.iloc[-1], dd.index[-1])
print("meses con dd<=-8% por año:", R[R.dd <= -0.08].groupby("anio").size().to_dict())
