#!/usr/bin/env python3
"""I-008 · control añadido DESPUÉS de ver que B (−40 pb en 21 sesiones) pasaba el listón flojo (azar = cualquier sesión).

Pregunta: las bajadas rápidas del 10 años pasan casi siempre con la bolsa ya caída (crisis), y tras una caída la bolsa
rebota más que en un día cualquiera. ¿Gana B a un azar con LA MISMA CAÍDA de la bolsa?
Azar justo (como I-004/I-005/I-007): sesiones del mismo tramo con el S&P a ±2,5 puntos de la distancia al máximo de 252
sesiones que tenía el evento, a más de 20 sesiones de cualquier evento B. Exceso del evento = su rendimiento − la media
de sus sesiones parecidas (se exigen ≥ 10). Se promedia por EVENTOS.
Este control solo puede quitarle mérito a B (no es una variante nueva ni cambia la regla). Es la MISMA caja: no se mira otra.
"""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import i008 as I  # noqa: E402


def control(sp, fechas, h, tramo, desde, evs_todos):
    lo, hi = I.TRAMOS[tramo]
    f = I.fwd(sp, h)
    dd = (sp / sp.rolling(252, min_periods=120).max() - 1.0) * 100.0
    pos = {d: sp.index.searchsorted(d) for d in evs_todos}
    pe = np.array(sorted(pos.values()))
    idx = sp.index
    en = np.ones(len(idx), bool)
    en &= idx >= max(pd.Timestamp(desde), idx[0])
    if lo:
        en &= idx >= pd.Timestamp(lo)
    if hi:
        en &= idx <= pd.Timestamp(hi)
    cerca = np.zeros(len(idx), bool)
    for p in pe:
        cerca[max(0, p - 20): p + 21] = True
    ok_base = en & ~cerca & f.notna().values & dd.notna().values
    ddv, fv = dd.values, f.values
    exc, rend, usados, sin = [], [], 0, 0
    for d in fechas:
        if (lo and d < pd.Timestamp(lo)) or (hi and d > pd.Timestamp(hi)):
            continue
        i = idx.searchsorted(d)
        if i >= len(idx) or not np.isfinite(fv[i]) or not np.isfinite(ddv[i]) or idx[i] < pd.Timestamp(desde):
            continue
        m = ok_base & (np.abs(ddv - ddv[i]) <= 2.5)
        if m.sum() < 10:
            sin += 1
            continue
        exc.append(fv[i] - fv[m].mean())
        rend.append(fv[i])
        usados += 1
    if usados == 0:
        return None
    exc = np.array(exc)
    sd = exc.std(ddof=1) if usados > 1 else np.nan
    return dict(n=usados, sin=sin, media=float(np.mean(rend)), exceso=float(exc.mean()),
                t=float(exc.mean() / (sd / np.sqrt(usados))) if usados > 1 and sd > 0 else float("nan"),
                pos=float((exc > 0).mean()), peor=float(np.min(rend)))


def main():
    y = I.fred("DGS10")
    sp = I.serie(I.datos.sp500())
    sp = sp[sp.index >= "1961-06-01"]
    B = I.ev_B(y)
    dd = (sp / sp.rolling(252, min_periods=120).max() - 1.0) * 100.0
    # descriptivo: ¿cómo estaba la bolsa en los eventos B frente a una sesión cualquiera?
    for tr in I.TRAMOS:
        lo, hi = I.TRAMOS[tr]
        ev = [d for d in B if (not lo or d >= pd.Timestamp(lo)) and (not hi or d <= pd.Timestamp(hi))]
        dv = np.array([dd.iloc[sp.index.searchsorted(d)] for d in ev if sp.index.searchsorted(d) < len(sp)])
        base = dd[(dd.index >= (pd.Timestamp(lo) if lo else sp.index[0])) & (dd.index <= (pd.Timestamp(hi) if hi else sp.index[-1]))].dropna()
        print(f"[{tr}] caída del S&P en los eventos B: mediana {np.nanmedian(dv):.1f} % (media {np.nanmean(dv):.1f} %), "
              f"con ≥10 % de caída: {100*np.mean(dv <= -10):.0f} % de los eventos; en una sesión cualquiera: mediana {base.median():.1f} %, "
              f"≥10 %: {100*np.mean(base <= -10):.0f} %")
    print()
    for h in I.HORIZ:
        for tr in I.TRAMOS:
            r = control(sp, B, h, tr, y.index[21], B)
            if r is None:
                print(f"  +{h:<3} {tr:<18} sin datos")
            else:
                print(f"  +{h:<3} {tr:<18} n={r['n']:<3} (sin pareja {r['sin']}) media {r['media']:+6.2f}  exceso frente a «caída igual» {r['exceso']:+6.2f}  "
                      f"t {r['t']:+5.2f}  >azar {100*r['pos']:3.0f} %  peor {r['peor']:+7.2f}")
        print()


if __name__ == "__main__":
    main()
