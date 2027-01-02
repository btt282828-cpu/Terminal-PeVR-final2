"""I-013, extra NO apuntado (solo describe, no decide): (a) con el tipo de interés de cada época para la financiación
del x3/x2; (b) cuánto llegó a valer todo el dinero puesto en los escalones del Nasdaq en cada caída (apalancado hasta
el paso a normal y después índice; −40/−50 % comprados en normal si VIX < 40 o sin dato).
Uso (desde la raíz):  python agente/estudios/i013_extra.py
"""
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, "agente/herramientas")
sys.path.insert(0, "agente/estudios")
import datos  # noqa: E402
import i013  # noqa: E402

largo = pd.read_csv(datos.DIR / "sp500_1885.csv", parse_dates=["Date"]).set_index("Date").sort_index()
tipo = largo["Swap Rate"].ffill() / 100


def apal_real(c, L, coste=0.0095):
    r = c.pct_change().fillna(0)
    t = tipo.reindex(c.index, method="ffill").fillna(0.02)
    return (1 + L * r - (L - 1) * t / 252 - coste / 252).cumprod().values


for nombre, titulo in (("ndx", "Nasdaq-100"), ("ixic", "Nasdaq Compuesto")):
    d = i013.cargar(nombre)
    C = d.Close.values
    S = {1: C, 2: apal_real(d.Close, 2), 3: apal_real(d.Close, 3)}
    junta = []
    for e in i013.caidas_plan(d, i013.ESCALONES):
        med = [(w, i013.medir(d, r, S)) for niv, L, w, f in i013.ESCALONES for k, r in e["compras"].items() if k == niv]
        junta.append(sum(w / m["px"] * m["ventaja"] for w, m in med) / sum(w / m["px"] for w, m in med))
    v = np.array(junta)
    print(f"{titulo} con tipos de cada época, los tres juntos: N {len(v)} · gana {int((v > 0).sum())}/{len(v)} · "
          f"media {100 * v.mean():+.1f} · peor {100 * v.min():+.1f} · mediana {100 * np.median(v):+.1f}")

    # todo el dinero del Nasdaq en cada caída (x3/x2 hasta pasar y luego índice; hondos en normal si VIX < 40)
    X = {1: C, 2: datos.apalancado(d.Close, 2).values, 3: datos.apalancado(d.Close, 3).values}
    for e in i013.caidas_plan(d, i013.ESCALONES + i013.HONDOS):
        fin = e["fin"]
        dinero, puesto, normal = np.zeros(len(C)), np.zeros(len(C)), np.zeros(len(C))
        for r in e["compras"].values():
            b, s, x, w = r["compra"], r["paso"], r["x"] or 1, r["w"]
            s = fin if s is None else min(s, fin)
            A = X[x]
            camino = np.concatenate([A[b:s + 1] / A[b], A[s] / A[b] * C[s + 1:fin + 1] / C[s]])
            dinero[b:fin + 1] += w * camino
            normal[b:fin + 1] += w * C[b:fin + 1] / C[b]
            puesto[b:fin + 1] += w
        ok = puesto > 0
        q, qn = dinero[ok] / puesto[ok], normal[ok] / puesto[ok]
        k = int(np.argmin(q))
        f0 = d.index[min(r["compra"] for r in e["compras"].values())]
        if e["prof"] <= -35:
            print(f"   {f0.date()} (caída {e['prof']:.0f} %): {len(e['compras'])} escalones, {puesto[ok].max() * 100:.0f} % "
                  f"del plan metido · lo metido llegó a valer {100 * q.min():.0f} de 100 (todo en normal: {100 * qn.min():.0f}) "
                  f"el {d.index[ok][k].date()} · {'recuperó el máximo el ' + str(d.index[fin].date()) if e['recuperada'] else 'sin recuperar a fin de 2022'}")
