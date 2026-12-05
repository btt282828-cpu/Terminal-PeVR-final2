#!/usr/bin/env python3
"""I-008 · descriptivo: los eventos B (el 10 años baja ≥ 40 pb en 21 sesiones) por décadas, a +60 sesiones (S&P).
Sirve para ver si el efecto vive en una sola época (p. ej. los 70-80, cuando 40 pb en un mes era normal). No es una variante nueva."""
import os, sys
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import i008 as I
import i008_control as K

y = I.fred("DGS10")
sp = I.serie(I.datos.sp500()); sp = sp[sp.index >= "1961-06-01"]
B = I.ev_B(y)
f = I.fwd(sp, 60)
dd = (sp / sp.rolling(252, min_periods=120).max() - 1.0) * 100.0
print("década      n   media+60  azar+60  >azar  <0   peor    caída media S&P en el evento")
for a, b in [(1962, 1969), (1970, 1979), (1980, 1989), (1990, 1999), (2000, 2009), (2010, 2019), (2020, 2026)]:
    ev = [d for d in B if a <= d.year <= b]
    r, dds = [], []
    for d in ev:
        i = sp.index.searchsorted(d)
        if i < len(sp) and np.isfinite(f.iloc[i]):
            r.append(f.iloc[i]); dds.append(dd.iloc[i])
    base = f[(f.index.year >= a) & (f.index.year <= b)].dropna()
    if not r:
        print(f"{a}-{b}   0"); continue
    r = np.array(r)
    print(f"{a}-{b}  {len(r):3d}   {r.mean():+7.2f}  {base.mean():+7.2f}  {100*np.mean(r>base.mean()):4.0f} % {100*np.mean(r<0):3.0f} % {r.min():+7.2f}   {np.nanmean(dds):6.1f} %")
# total
r = np.array([f.iloc[sp.index.searchsorted(d)] for d in B if sp.index.searchsorted(d) < len(sp) and np.isfinite(f.iloc[sp.index.searchsorted(d)])])
print(f"TOTAL n={len(r)} media {r.mean():+.2f} mediana {np.median(r):+.2f}; con rendimiento negativo a 60 ses.: {100*np.mean(r<0):.0f} %; azar (todas las sesiones 1962+): {f[f.index>='1962-01-01'].mean():+.2f}")
# últimos eventos B (para ver el contexto reciente)
print("Últimos eventos B:", ", ".join(str(d.date()) for d in B[-12:]))
