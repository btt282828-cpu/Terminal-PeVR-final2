"""I-013 · Escalones del Nasdaq del Plan de rebajas frente a comprar normal ese mismo día (1-ene-2027).
Regla y criterios escritos en agente/ideas.md ANTES de calcular. ^NDX 1985-2022 (principal) e ^IXIC 1971-2022
(segunda muestra); la caja 2023+ NO se abre. Repite la lógica de compute_plan_rebajas (rotacion.py): pico = máximo
(High) de 252 sesiones fijo hasta que un cierre lo iguala; cada escalón una vez por caída al cierre; pasa a normal al
recuperar 1/3 de toda la caída (o al volver al pico). ventaja = valor del plan / valor normal − 1 al pasar a normal.

Datos (antes de ejecutar, desde la raíz del repo):
  python -c "import yfinance as yf; [yf.download(t,start='1970-01-01',end='2023-01-01',auto_adjust=False,progress=False)
             .droplevel(1,axis=1)[['High','Close']].dropna().to_csv(f'/tmp/agente/datos/{n}_hasta2022.csv')
             for t,n in (('^NDX','ndx'),('^IXIC','ixic'))]"
Uso:  python agente/estudios/i013.py
"""
import math
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, "agente/herramientas")
import datos  # noqa: E402

FIN = "2022-12-31"
TOPE = 750                                   # sesiones como mucho (igual que I-012)
ESCALONES = [(20, 3, 0.10, 1 / 3), (25, 3, 0.15, 1 / 3), (30, 2, 0.15, 1 / 3)]   # nivel %, x, peso, fracción
HONDOS = [(40, 3, 0.15, 0.5), (50, 3, 0.15, 0.5)]                                 # x3 solo si VIX ≥ 40

vix = pd.read_csv("historico_seguimiento_NO_BORRAR/historiales/cboe_vix.csv")
vix.columns = [c.upper() for c in vix.columns]
vix = pd.Series(pd.to_numeric(vix.CLOSE, errors="coerce").values,
                index=pd.to_datetime(vix.DATE, format="mixed")).dropna().sort_index()


def cargar(nombre):
    d = pd.read_csv(datos.DIR / f"{nombre}_hasta2022.csv", index_col=0, parse_dates=True)
    return d.loc[:FIN]


def caidas_plan(d, escalones):
    """Devuelve una lista de caídas; cada una con sus compras (solo caídas que tocaron algún escalón)."""
    H, C, F = d.High.values, d.Close.values, d.index
    n = len(C)
    salida, pico, lo, lo_t, compras = [], None, np.inf, None, {}

    def cerrar(t, recuperada):
        if compras:
            salida.append(dict(compras=dict(compras), pico=pico, prof=(lo / pico - 1) * 100,
                               fin=t, recuperada=recuperada))

    for t in range(251, n):
        if pico is None:
            pico, lo, lo_t, compras = H[t - 251:t + 1].max(), np.inf, None, {}
        if C[t] >= pico:                              # vuelve al máximo: se cierra la caída
            for r in compras.values():
                if r["paso"] is None:
                    r["paso"] = t
            cerrar(t, True)
            pico, lo, lo_t, compras = H[t - 251:t + 1].max(), np.inf, None, {}
            continue
        if C[t] < lo:
            lo, lo_t = C[t], t
        for niv, L, w, frac in escalones:
            if niv not in compras and C[t] <= pico * (1 - niv / 100):
                x = L
                if niv >= 40:
                    v = vix.asof(F[t]) if F[t] >= vix.index[0] else np.nan
                    x = None if pd.isna(v) else (3 if v >= 40 else 1)
                compras[niv] = dict(compra=t, x=x, w=w, frac=frac, paso=None)
        for r in compras.values():
            if r["paso"] is None and lo_t is not None and lo_t < t and C[t] >= lo + (pico - lo) * r["frac"]:
                r["paso"] = t
    cerrar(n - 1, False)
    return salida


def medir(d, r, series):
    """Una compra: ventaja al pasar a normal y lo mínimo que llegó a valer (de cada 100)."""
    C = d.Close.values
    b = r["compra"]
    s = r["paso"] if r["paso"] is not None else len(C) - 1
    cortado = s > b + TOPE
    s = min(s, b + TOPE)
    x = r["x"] if r["x"] else 1
    A = series[x]
    ventaja = (A[s] / A[b]) / (C[s] / C[b]) - 1
    return dict(ventaja=ventaja, min_apal=100 * (A[b:s + 1] / A[b]).min(), min_normal=100 * (C[b:s + 1] / C[b]).min(),
                dias=s - b, paso=r["paso"] is not None and not cortado, x=x, px=C[b], fecha=d.index[b],
                fecha_paso=d.index[s])


def resumen(vals, peores, nombre):
    v = np.asarray(vals, float)
    n = len(v)
    if n == 0:
        print(f"  {nombre}: sin casos")
        return None
    gana = int((v > 0).sum())
    lo, hi = datos.wilson(gana, n)
    malos = int(sum(p < 40 for p in peores))
    t = v.mean() / (v.std(ddof=1) / math.sqrt(n)) if n > 2 and v.std(ddof=1) > 0 else float("nan")
    print(f"  {nombre}: N {n} · gana {gana}/{n} (IC {lo:.0f}-{hi:.0f} %) · ventaja media {100 * v.mean():+.1f} "
          f"(t {t:.1f}) · mediana {100 * np.median(v):+.1f} · peor {100 * v.min():+.1f} · mejor {100 * v.max():+.1f} · "
          f"vale < 40 de 100: {malos}/{n} · peor momento {min(peores):.0f} (mediana {np.median(peores):.0f})")
    return dict(n=n, gana=gana / n, media=v.mean(), t=t, malos=malos / n)


def estudiar(nombre, titulo):
    d = cargar(nombre)
    series = {1: d.Close.values, 2: datos.apalancado(d.Close, 2).values, 3: datos.apalancado(d.Close, 3).values}
    E = caidas_plan(d, ESCALONES + HONDOS)
    print(f"\n=== {titulo}: {d.index[0].date()} → {d.index[-1].date()} · caídas con algún escalón: "
          f"{sum(any(k <= 30 for k in e['compras']) for e in E)}")
    por = {niv: ([], []) for niv, *_ in ESCALONES}
    junta = ([], [])
    print("  caída (1.ª compra)  fondo    " + "  ".join(f"−{n_}%: vent/mín" for n_, *_ in ESCALONES) + "   junta")
    for e in E:
        med = {k: medir(d, r, series) for k, r in e["compras"].items()}
        celdas, num, den, peor = [], 0.0, 0.0, []
        for niv, L, w, frac in ESCALONES:
            if niv in med:
                m = med[niv]
                por[niv][0].append(m["ventaja"])
                por[niv][1].append(m["min_apal"])
                num += w / m["px"] * m["ventaja"]
                den += w / m["px"]
                peor.append(m["min_apal"])
                celdas.append(f"{100 * m['ventaja']:+6.1f}/{m['min_apal']:3.0f}{'' if m['paso'] else '*'}")
            else:
                celdas.append("     —    ")
        if den:
            junta[0].append(num / den)
            junta[1].append(min(peor))
            f0 = min(m["fecha"] for m in med.values())
            print(f"  {f0.date()}        {e['prof']:6.1f}%   " + "   ".join(celdas)
                  + f"   {100 * num / den:+6.1f}" + ("" if e["recuperada"] else "  (sin recuperar en 2022)"))
        for niv, *_ in HONDOS:
            if niv in med:
                m, r = med[niv], e["compras"][niv]
                prod = "sin VIX (antes de 1990)" if r["x"] is None else ("x3" if r["x"] == 3 else "normal (VIX < 40)")
                extra = "" if r["x"] != 3 else f" · ventaja {100 * m['ventaja']:+.1f}, mínimo {m['min_apal']:.0f}"
                print(f"      −{niv} % el {m['fecha'].date()}: {prod}{extra}")
    print("  (* no llegó a pasar a normal en 750 sesiones)")
    res = {}
    for niv, L, *_ in ESCALONES:
        res[niv] = resumen(*por[niv], f"−{niv} % x{L}")
    res["junta"] = resumen(*junta, "LOS TRES JUNTOS (10/15/15)")
    return res, E, d, series


if __name__ == "__main__":
    ndx = estudiar("ndx", "V1-V4 · Nasdaq-100 (^NDX)")[0]
    ixic = estudiar("ixic", "V5 · Nasdaq Compuesto (^IXIC)")[0]
    j, k = ndx["junta"], ixic["junta"]
    confirma = (j["n"] >= 8 and j["gana"] >= 0.6 and j["media"] > 0 and j["t"] >= 2 and j["malos"] <= 0.2
                and k["media"] > 0)
    tumba = (j["gana"] < 0.5 or j["media"] <= 0 or j["malos"] >= 0.25 or (j["media"] > 0) != (k["media"] > 0))
    print("\nVEREDICTO según lo apuntado:",
          "CONFIRMA" if confirma else "TUMBA" if tumba else "NO CONCLUYENTE",
          "(orientativo: menos de 30 casos)" if j["n"] < 30 else "")
