"""I-012 · Escalón del Plan de rebajas en apalancado frente a comprar normal ese mismo día (25-dic-2026).
Regla y criterios escritos en agente/ideas.md el 18-dic, antes de calcular. S&P 500 diario 1927-2022 (la caja 2023+ no
se toca). Compra al cierre del toque (−10 % x3 [principal], −15 % x3, −20 % x2); pasa a normal al cierre del día en que
el índice recupera 1/3 de toda la caída; se compara con el mismo dinero en el índice desde el toque hasta recuperar el
máximo (o 750 sesiones). Una caída = un caso.
Extra NO apuntado (solo informa, no decide): la misma cuenta con dividendos y tipos de interés históricos.
Uso (desde la raíz del repo):  python agente/estudios/i012.py
"""
import math
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, "agente/herramientas")
import datos  # noqa: E402

FIN = "2022-12-31"
sp = datos.sp500()[:FIN]
largo = pd.read_csv(datos.DIR / "sp500_1885.csv", parse_dates=["Date"]).set_index("Date").sort_index()
largo = largo.loc["1927-01-01":FIN]


def realista(L, coste=0.0095):
    """Rendimiento total (con dividendos) y financiación al tipo de cada época."""
    r = largo["Adjusted Close"].pct_change().fillna(0)
    tipo = largo["Swap Rate"].ffill() / 100
    return (1 + L * r - (L - 1) * tipo / 252 - (coste / 252 if L > 1 else 0)).cumprod()


def casos(u, L, modo):
    E = datos.caidas(sp, u)
    if modo == "apuntado":
        apal, normal = datos.apalancado(sp, L), sp
    else:
        apal, normal = realista(L).reindex(sp.index).ffill(), largo["Adjusted Close"].reindex(sp.index).ffill()
    c = sp.values
    filas = []
    for _, e in E.iterrows():
        i = sp.index.get_loc(e.toca)
        P = sp.loc[e.pico]
        lmin, s, j = c[i], None, i
        while j + 1 < len(c) and j - i < datos_max:
            j += 1
            lmin = min(lmin, c[j])
            if s is None and c[j] >= lmin + (P - lmin) / 3:
                s = j
            if c[j] >= P:
                break
        a = apal.values[i:j + 1] / apal.values[i]
        n = normal.values[i:j + 1] / normal.values[i]
        plan = a.copy()
        if s is not None:
            k = s - i
            plan[k:] = a[k] * normal.values[s:j + 1] / normal.values[s]
        filas.append(dict(toca=e.toca, pico=e.pico, prof=e.prof, pasa=s is not None, dias_apal=(s or j) - i,
                          plan=plan[-1], normal=n[-1], dif=plan[-1] - n[-1],
                          bache=plan.min() - 1, bache_n=n.min() - 1,
                          sin_acabar=(j == len(c) - 1 and c[j] < P and j - i < datos_max)))
    return pd.DataFrame(filas)


datos_max = 750


def resumen(F, nombre):
    n = len(F)
    if n == 0:
        print(f"  {nombre}: sin casos")
        return None
    gana = int((F.dif > 0).sum())
    lo, hi = datos.wilson(gana, n)
    malos = int((F.bache <= -0.60).sum())
    t = F.dif.mean() / (F.dif.std(ddof=1) / math.sqrt(n)) if n > 2 else float("nan")
    print(f"  {nombre}: N {n} · pasó a normal {int(F.pasa.sum())} · gana al normal {gana}/{n} = {100 * gana / n:.0f} % "
          f"(IC {lo:.0f}-{hi:.0f}) · dif. mediana {100 * F.dif.median():+.1f} pts, media {100 * F.dif.mean():+.1f} (t {t:.1f}) · "
          f"bache ≤ -60 %: {malos}/{n} · peor bache plan {100 * F.bache.min():.0f} % (normal {100 * F.bache_n.min():.0f} %) · "
          f"bache mediano {100 * F.bache.median():.0f} % (normal {100 * F.bache_n.median():.0f} %) · peor dif. {100 * F.dif.min():+.0f} pts"
          + (f" · sin acabar en 2022: {int(F.sin_acabar.sum())}" if F.sin_acabar.any() else ""))
    return dict(n=n, gana=gana / n, med=F.dif.median(), malos=malos / n)


for modo in ("apuntado", "realista"):
    print(f"\n=== {modo.upper()} ({'precio, financiación fija 2 %' if modo == 'apuntado' else 'con dividendos y tipos de cada época (extra, no decide)'}) ===")
    for u, L in ((0.10, 3), (0.15, 3), (0.20, 2)):
        F = casos(u, L, modo)
        print(f"Escalón −{int(u * 100)} % en x{L}:")
        res = [resumen(F[F.toca < "1975-01-01"], "1927-1974"), resumen(F[F.toca >= "1975-01-01"], "1975-2022")]
        resumen(F, "todo     ")
        r1, r2 = res
        if min(r1["n"], r2["n"]) < 8:
            v = "NO CONCLUYENTE (menos de 8 casos en una mitad)"
        elif any(r["gana"] < 0.5 or r["malos"] >= 0.25 for r in res) or np.sign(r1["med"]) != np.sign(r2["med"]):
            v = "TUMBADA"
        elif all(r["gana"] >= 0.6 and r["med"] > 0 and r["malos"] <= 0.2 for r in res):
            v = "CONFIRMADA"
        else:
            v = "NI CONFIRMA NI TUMBA"
        print(f"  → veredicto según lo apuntado: {v}")
        if modo == "apuntado" and u == 0.10:
            print("  cinco peores para el plan (dif.):")
            for _, x in F.nsmallest(5, "dif").iterrows():
                print(f"    toca {x.toca.date()} (pico {x.pico.date()}): caída {x.prof:.0f} %, dif {100 * x.dif:+.0f} pts, "
                      f"bache {100 * x.bache:.0f} % (normal {100 * x.bache_n:.0f} %)")
