#!/usr/bin/env python3
"""I-008 · ¿El bono a 10 años por debajo del 4,5 % (y el MOVE) anticipa subidas de la bolsa?

Reglas fijadas en agente/ideas.md (I-008 + aclaraciones del 4-dic-2026) ANTES de calcular nada.
Medida principal: S&P a +60 sesiones. Orden: aprender (≤2007) y comprobar (2008-2018); la caja (2019-hoy)
solo se abre para las especificaciones que pasen las dos (n ≥ 10 y exceso ≥ +1,0 punto en las dos).

Uso:  python3 agente/estudios/i008.py
"""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "herramientas"))
import datos  # noqa: E402

TMP = "/tmp/agente/i008"
os.makedirs(TMP, exist_ok=True)
HORIZ = [20, 60, 120]
TRAMOS = {
    "aprender ≤2007": (None, "2007-12-31"),
    "comprobar 2008-18": ("2008-01-01", "2018-12-31"),
    "caja 2019-hoy": ("2019-01-01", None),
}
RNG = np.random.default_rng(8)


def fred(id_):
    """DGS10 de FRED; si FRED no contesta (pasó el 4-dic: timeout), ^TNX de Yahoo (el mismo 10 años que usa la terminal)."""
    f = f"{TMP}/{id_}.csv"
    if not os.path.exists(f):
        try:
            import urllib.request
            req = urllib.request.Request(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={id_}",
                                         headers={"User-Agent": "Mozilla/5.0"})
            open(f, "wb").write(urllib.request.urlopen(req, timeout=25).read())
            print("fuente del 10 años: FRED DGS10")
        except Exception as e:  # noqa: BLE001
            print(f"FRED no contesta ({type(e).__name__}); uso ^TNX de Yahoo (mismo 10 años)")
            import yfinance as yf
            d = yf.download("^TNX", start="1962-01-01", auto_adjust=False, progress=False)
            c = d["Close"]
            c = c.iloc[:, 0] if isinstance(c, pd.DataFrame) else c
            c = c.dropna()
            c = c[c > 0]
            out = pd.DataFrame({"date": c.index, "v": c.values})
            out.to_csv(f, index=False)
    df = pd.read_csv(f)
    df.columns = ["date", "v"]
    df["date"] = pd.to_datetime(df["date"])
    df["v"] = pd.to_numeric(df["v"], errors="coerce")
    return df.dropna().set_index("date")["v"]


def move():
    f = f"{TMP}/move.csv"
    if not os.path.exists(f):
        import yfinance as yf
        d = yf.download("^MOVE", start="2002-01-01", auto_adjust=False, progress=False)
        c = d["Close"]
        c = c.iloc[:, 0] if isinstance(c, pd.DataFrame) else c
        c.dropna().to_csv(f)
    s = pd.read_csv(f, index_col=0, parse_dates=True).iloc[:, 0]
    s.index = pd.to_datetime(s.index)
    return s.dropna()


def serie(x):
    if isinstance(x, pd.DataFrame):
        col = "c" if "c" in x.columns else x.columns[0]
        x = x[col]
    x = x.dropna()
    x.index = pd.to_datetime(x.index)
    return x.sort_index()


# ---------------- eventos ----------------
def ev_A(y, nivel):
    ant = y.shift(1).rolling(60).min()
    return list(y.index[(y < nivel) & (ant >= nivel)])


def ev_B(y, caida=0.40, ventana=21, sep=60):
    cand = np.where((y - y.shift(ventana)) <= -caida)[0]
    out, last = [], -10 ** 9
    for i in cand:
        if i - last >= sep:
            out.append(y.index[i])
            last = i
    return out


def ev_CD(m, sep=60):
    pct = m.rolling(252).apply(lambda a: (a <= a[-1]).mean(), raw=True)
    ok = pct.notna()
    top = (pct >= 0.90) & ok
    valid60 = ok.astype(float).shift(1).rolling(60).min() == 1
    prev60 = top.astype(float).shift(1).rolling(60).max() == 0
    C = list(m.index[top & valid60 & prev60])
    cand = np.where((~top) & ok & top.shift(1, fill_value=False))[0]
    D, last = [], -10 ** 9
    for i in cand:
        if i - last >= sep:
            D.append(m.index[i])
            last = i
    return C, D, m.index[252 + 60]


# ---------------- evaluación ----------------
def fwd(px, h):
    return (px.shift(-h) / px - 1.0) * 100.0


def evaluar(px, fechas, h, tramo, desde):
    lo, hi = TRAMOS[tramo]
    f = fwd(px, h)
    idx = f.index
    m = pd.Series(idx >= max(pd.Timestamp(desde), px.index[0]), index=idx)
    if lo:
        m &= idx >= pd.Timestamp(lo)
    if hi:
        m &= idx <= pd.Timestamp(hi)
    base = f[m].dropna()
    ev = []
    for d in fechas:
        if (lo and d < pd.Timestamp(lo)) or (hi and d > pd.Timestamp(hi)):
            continue
        i = px.index.searchsorted(d)
        if i >= len(px):
            continue
        v = f.iloc[i]
        if pd.notna(v) and px.index[i] >= pd.Timestamp(desde):
            ev.append(v)
    n = len(ev)
    if n == 0 or len(base) < 30:
        return dict(n=0)
    ev = np.array(ev)
    mb = float(base.mean())
    exc = float(ev.mean() - mb)
    sd = float(ev.std(ddof=1)) if n > 1 else float("nan")
    t = exc / (sd / np.sqrt(n)) if n > 1 and sd > 0 else float("nan")
    p = float("nan")
    if n >= 3:
        bv = base.values
        medias = np.array([RNG.choice(bv, size=min(n, len(bv)), replace=False).mean() for _ in range(5000)])
        p = float((np.abs(medias - mb) >= abs(exc)).mean())
    return dict(n=n, media=float(ev.mean()), azar=mb, exceso=exc, t=float(t), p=p, peor=float(ev.min()),
                pos=float((ev > mb).mean()))


def fila(nombre, r):
    if not r or r["n"] == 0:
        return f"   {nombre:<24} n=0"
    return (f"   {nombre:<24} n={r['n']:<3} media {r['media']:+6.2f}  azar {r['azar']:+6.2f}  exceso {r['exceso']:+6.2f}  "
            f"t {r['t']:+5.2f}  p {r['p']:.3f}  >azar {100 * r['pos']:3.0f} %  peor {r['peor']:+7.2f}")


def main():
    y = fred("DGS10")
    m = move()
    sp = serie(datos.sp500())
    sp = sp[sp.index >= "1961-06-01"]
    qq = serie(datos.ohlc("QQQ"))
    saltos = int((y.diff().abs() > 0.6).sum())
    print(f"(comprobación: {saltos} días con salto > 0,6 puntos en el 10 años)")
    print(f"DGS10: {y.index[0].date()} → {y.index[-1].date()} ({len(y)} días; último {y.iloc[-1]:.2f} %)")
    print(f"MOVE:  {m.index[0].date()} → {m.index[-1].date()} ({len(m)} días; último {m.iloc[-1]:.1f})")
    print(f"S&P:   {sp.index[0].date()} → {sp.index[-1].date()} ({len(sp)}) · QQQ {qq.index[0].date()} → {qq.index[-1].date()}")

    C, D, desde_m = ev_CD(m)
    desde_y = y.index[60]
    specs = {
        "A 4,0 %": (ev_A(y, 4.0), desde_y),
        "A 4,5 %": (ev_A(y, 4.5), desde_y),
        "A 5,0 %": (ev_A(y, 5.0), desde_y),
        "B −40 pb/21 ses.": (ev_B(y), y.index[21]),
        "C MOVE entra 10 % alto": (C, desde_m),
        "D MOVE sale 10 % alto": (D, desde_m),
    }
    print("\nEVENTOS (fechas, sin rendimientos):")
    for k, (fe, _) in specs.items():
        por = {t: sum(1 for d in fe if (not TRAMOS[t][0] or d >= pd.Timestamp(TRAMOS[t][0])) and (not TRAMOS[t][1] or d <= pd.Timestamp(TRAMOS[t][1]))) for t in TRAMOS}
        print(f"  {k:<24} total {len(fe):<3} " + " · ".join(f"{t}: {v}" for t, v in por.items()))
        if k.startswith("A "):
            print("     fechas:", ", ".join(str(d.date()) for d in fe))

    resumen = {}
    for k, (fe, desde) in specs.items():
        print(f"\n=== {k} ===")
        pasa = True
        for tr in ["aprender ≤2007", "comprobar 2008-18"]:
            print(f"  [{tr}]  S&P")
            for h in HORIZ:
                r = evaluar(sp, fe, h, tr, desde)
                print(fila(f"+{h} ses.", r))
                if h == 60:
                    ok = bool(r and r.get("n", 0) >= 10 and r["exceso"] >= 1.0)
                    pasa = pasa and ok
                    resumen[(k, tr)] = r
            rq = evaluar(qq, fe, 60, tr, desde)
            print(fila("QQQ +60 ses.", rq))
        if pasa:
            print("  >>> pasa aprender y comprobar: SE ABRE LA CAJA (una sola vez)")
            for h in HORIZ:
                print(fila(f"caja S&P +{h}", evaluar(sp, fe, h, "caja 2019-hoy", desde)))
            print(fila("caja QQQ +60", evaluar(qq, fe, 60, "caja 2019-hoy", desde)))
        else:
            print("  >>> NO pasa (n ≥ 10 y exceso ≥ +1,0 a +60 en las dos mitades): la caja queda CERRADA")
    return resumen


if __name__ == "__main__":
    main()
