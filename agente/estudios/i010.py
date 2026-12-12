"""I-010 · La tabla del miedo de «Caída en curso» (rotacion.py 24036 CAI_FH/CAI_FN; _cai_episodios 24093, _cai_estados 24118,
_cai_miedo 24192). Regla escrita el 4-dic-2026 en agente/ideas.md ANTES de calcular. Se calcula el 11-dic-2026.

Uso (desde la raíz del repo):  python agente/estudios/i010.py

Réplica de lo que hace el código de la terminal:
  - Episodios: caídas >= U % bajo el máximo histórico (High más alto) hasta que un High lo iguala o supera; mínimo = Low más bajo (ik).
  - Un registro por día de cada caída YA TERMINADA, desde que la peor caída acumulada llega a U; «suelo hecho» = ik <= día.
  - Estado del miedo de cada día: 0 pánico vivo (VIX/VIX3M >= 1,10 hasta el primer cierre < 1,0) · 1 se fue (desde ese cierre,
    mientras el cierre del SPY no pierda el mínimo de los 15 cierres hasta esa fecha x 0,9995) · 3 tensión (VIX >= 20 o ratio >= 1,0)
    · 4 calma. ALIVIO (2) no se puede reconstruir: _cai_miedo nunca lo devuelve.
  - % de cada estado = media entre caídas (cada caída pesa igual) de la fracción de sus días en ese estado con suelo hecho.
Datos: SPY ajustado con máximos/mínimos (datos.ohlc), VIX y VIX3M de CBOE (historiales/), desde el 18-sep-2009.
Trozos por fecha del PICO de cada caída: aprender <= 2018, comprobar 2019-2022, caja 2023+ (cerrada: solo se enseña si pasa).
"""
import math
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, "agente/herramientas")
import datos  # noqa: E402

HIST = "historico_seguimiento_NO_BORRAR/historiales/"
CODIGO = {"PÁNICO VIVO": (57, 10), "SE FUE": (84, 10), "ALIVIO": (83, 21), "TENSIÓN": (47, 39), "CALMA": (52, 40)}
NOMBRE = {0: "PÁNICO VIVO", 1: "SE FUE", 3: "TENSIÓN", 4: "CALMA"}


def wilson(k, n, z=1.96):
    if not n:
        return (None, None)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    m = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (round(max(0.0, c - m) * 100), round(min(1.0, c + m) * 100))


def episodios(c, h, l, U):
    """Copia de _cai_episodios. h, l = None -> usa solo cierres."""
    c = c.dropna()
    if h is not None:
        Hs = np.maximum(h.reindex(c.index).fillna(c).values, c.values)
        Ls = np.minimum(l.reindex(c.index).fillna(c).values, c.values)
    else:
        Hs, Ls = c.values, c.values
    C = c.values.astype(float)
    E, ia, n = [], 0, len(C)
    for i in range(1, n + 1):
        if i == n or Hs[i] >= Hs[ia]:
            if i - ia > 1:
                k = ia + 1 + int(np.argmin(Ls[ia + 1:i]))
                dd = (1 - Ls[k] / Hs[ia]) * 100
                if dd >= U:
                    E.append({"ia": ia, "ik": k, "ib": i if i < n else -1, "dd": dd})
            if i < n:
                ia = i
    return E, Hs, Ls, C, c.index


def registros(E, Hs, Ls, idx, U):
    """Copia de _cai_estados (solo caídas terminadas): una fila por día con la peor caída acumulada >= U."""
    R = []
    for n, e in enumerate(E):
        if e["ib"] < 0:
            continue
        mn = np.inf
        for d in range(e["ia"] + 1, e["ib"]):
            mn = min(mn, Ls[d])
            y = (1 - mn / Hs[e["ia"]]) * 100
            if y < U:
                continue
            R.append((n, idx[d], e["ik"] <= d, idx[e["ia"]], idx[e["ik"]], e["dd"]))
    return pd.DataFrame(R, columns=["ep", "fecha", "hecho", "pico", "suelo", "fin"])


def leer_cboe(nombre):
    x = pd.read_csv(HIST + nombre)
    f = pd.to_datetime(x.iloc[:, 0], format="%m/%d/%Y")
    return pd.Series(x.iloc[:, -1].astype(float).values, index=f).sort_index()


def estados_miedo(c, vix, v3):
    """Estado del miedo de cada día (réplica de _cai_miedo + detector de pánico vivo / se va el pánico)."""
    f = vix.index.intersection(v3.index)
    f = f[f >= pd.Timestamp("2009-09-18")]
    ratio = (vix.reindex(f) / v3.reindex(f))
    cc = c.dropna()
    vivo, sf, umbral = False, None, None
    out, eventos = {}, []
    for d in f:
        r = float(ratio[d])
        if (not vivo) and r >= 1.10:
            vivo = True
        elif vivo and r < 1.0:
            vivo = False
            sf = d
            antes = cc[cc.index <= d]
            umbral = float(antes.iloc[-15:].min()) * 0.9995
            eventos.append(d)
        if vivo:
            out[d] = 0
            continue
        if sf is not None:
            despues = cc[(cc.index > sf) & (cc.index <= d)]
            if len(despues) and float(despues.min()) < umbral:
                out[d] = 3 if (float(vix[d]) >= 20 or r >= 1.0) else 4
            else:
                out[d] = 1
        else:
            out[d] = 3 if (float(vix[d]) >= 20 or r >= 1.0) else 4
    return pd.Series(out), eventos


def tabla(R, est, titulo, fmt=True):
    X = R.copy()
    X["estado"] = X.fecha.map(est)
    X = X.dropna(subset=["estado"])
    X["estado"] = X.estado.astype(int)
    filas = {}
    for s, nom in NOMBRE.items():
        x = X[X.estado == s]
        if x.empty:
            filas[nom] = (None, 0, (None, None), 0)
            continue
        g = x.groupby("ep").hecho.mean()
        p, n = float(g.mean() * 100), int(len(g))
        filas[nom] = (p, n, wilson(round(p * n / 100), n), int(len(x)))
    if fmt:
        print(f"\n{titulo}")
        print(f"{'estado':<12}{'%':>6}{'N caídas':>10}{'IC 95 %':>12}{'días':>7}   código (N)")
        for nom, (p, n, ic, dias) in filas.items():
            cp, cn = CODIGO[nom]
            pp = "—" if p is None else f"{p:.0f}"
            print(f"{nom:<12}{pp:>6}{n:>10}{str(ic):>12}{dias:>7}   {cp} ({cn})")
    return filas


def veredicto(f):
    """Reproduce (±10 en vivo, se fue, tensión, calma) y margen de SE FUE por encima del de calma (sin solaparse)."""
    ok = True
    det = []
    for nom in ["PÁNICO VIVO", "SE FUE", "TENSIÓN", "CALMA"]:
        p = f[nom][0]
        if p is None:
            ok = False
            det.append(f"{nom}: sin datos")
            continue
        d = p - CODIGO[nom][0]
        det.append(f"{nom} {d:+.0f}")
        if abs(d) > 10:
            ok = False
    lo_sf, hi_sf = f["SE FUE"][2]
    lo_ca, hi_ca = f["CALMA"][2]
    sobre = (lo_sf is not None and hi_ca is not None and lo_sf > hi_ca)
    return ok, sobre, det


if __name__ == "__main__":
    spy = datos.ohlc("SPY")
    c, h, l = spy["c"], spy["h"], spy["l"]
    print("SPY ajustado:", c.index.min().date(), "→", c.index.max().date(), len(c), "días")
    vix, v3 = leer_cboe("cboe_vix.csv"), leer_cboe("cboe_vix3m.csv")
    print("VIX hasta", vix.index.max().date(), "· VIX3M desde", v3.index.min().date(), "hasta", v3.index.max().date())
    est, ev = estados_miedo(c, vix, v3)
    print("días con estado:", len(est), "· «se va el pánico» detectados:", len(ev))
    print("   fechas:", ", ".join(str(d.date()) for d in ev))
    dist = est.value_counts().sort_index()
    print("   días por estado:", {NOMBRE[k]: int(v) for k, v in dist.items()})

    # Código de la terminal, tabla del SPY (para comparar): CAI_FH["SPY"] = [57, 84, 83, 47, 52]; CAI_FN = [10, 10, 21, 39, 40]
    print("\nComparación con la propia tabla del código: SE FUE 84 % con N=10 → IC Wilson", wilson(8, 10),
          "· CALMA 52 % con N=40 →", wilson(21, 40), "(¿se solapan?)")

    resultados = {}
    for nombre_var, U, usa_hl in [("V1 principal (U 2,5 %, mínimos)", 2.5, True),
                                  ("V2 (solo caídas >= 5 %)", 5.0, True),
                                  ("V3 (suelo con cierres)", 2.5, False)]:
        E, Hs, Ls, C, idx = episodios(c, h if usa_hl else None, l if usa_hl else None, U)
        R = registros(E, Hs, Ls, idx, U)
        R = R[R.fecha >= pd.Timestamp("2009-09-18")]
        R["trozo"] = np.where(R.pico <= pd.Timestamp("2018-12-31"), "aprender",
                              np.where(R.pico <= pd.Timestamp("2022-12-31"), "comprobar", "caja"))
        print(f"\n================ {nombre_var}: {len(E)} caídas ({sum(1 for e in E if e['ib'] >= 0)} terminadas); "
              f"caídas con días desde sep-2009: {R.ep.nunique()}")
        for t in ["aprender", "comprobar"]:
            print(f"   {t}: {R[R.trozo == t].ep.nunique()} caídas (picos: "
                  f"{', '.join(sorted(set(str(x.date()) for x in R[R.trozo == t].pico)))})")
        base = R[R.trozo != "caja"]
        f = tabla(base, est, f"{nombre_var} — aprender + comprobar (picos <= 2022; la caja NO se usa)")
        resultados[nombre_var] = f
        ok, sobre, det = veredicto(f)
        print("   ¿reproduce (±10)?", ok, "·", "; ".join(det), "· ¿IC de SE FUE por encima del de CALMA sin solaparse?", sobre)
        if nombre_var.startswith("V1"):
            tabla(R[R.trozo == "aprender"], est, "V1 — solo aprender (picos <= 2018)")
            tabla(R[R.trozo == "comprobar"], est, "V1 — solo comprobar (picos 2019-2022)")
            # descriptivo (no cuenta como variante): sin la caída gigante 2007-2013 (todo con suelo ya hecho)
            gi = R[R.pico < pd.Timestamp("2009-01-01")].ep.unique()
            tabla(base[~base.ep.isin(gi)], est, "V1 descriptivo — sin la caída del pico de 2007 (días de sep-2009 a 2013, todos con el suelo ya hecho)")
            # lista de caídas que aportan al estado SE FUE
            X = base.copy()
            X["estado"] = X.fecha.map(est)
            sfx = X[X.estado == 1].groupby("ep").agg(pico=("pico", "first"), suelo=("suelo", "first"), dias=("fecha", "size"),
                                                      hecho=("hecho", "mean"), caida=("fin", "first"))
            print("\nCaídas con días en SE FUE (V1, picos <= 2022):")
            print(sfx.assign(hecho=(sfx.hecho * 100).round(0), caida=sfx.caida.round(1)).to_string())
            X1 = X[X.estado == 4].groupby("ep").agg(dias=("fecha", "size"), hecho=("hecho", "mean"))
            print("\n(CALMA: %d caídas; días %d; %% medio %.0f)" % (len(X1), int(X1.dias.sum()), X1.hecho.mean() * 100))
