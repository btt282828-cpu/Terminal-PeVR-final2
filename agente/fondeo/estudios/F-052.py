# F-052: señal del motor 1 con el otro índice roto o no (datos OANDA hasta el 11-dic-2026). Ejecutar desde la raíz.
import sys; sys.path.insert(0, "agente/herramientas"); from fondeo import *

def rotura(h, ind, D=3):
    """True en cada vela cuyo mínimo está por debajo del suelo de D días (mismo suelo que senales_base)."""
    L = h.low.values; ses = ind["ses"]; bpd = ind["bpd"]; n = len(L)
    ini = pd.Series(np.arange(n)).groupby(ses).first().reindex(range(ses.max() + 1)).ffill().astype(int).values
    out = np.zeros(n, bool)
    for t in range(max(200, bpd * D + 1), n):
        a = ini[max(0, ses[t] - D)]; b = t - bpd
        if b > a: out[t] = L[t] < L[a:b].min()
    return pd.Series(out, index=h.index)

H = {a: velas(minutos(a), "1h") for a in ("spx", "nas")}; I = {a: indicadores(H[a]) for a in H}
R = {a: rotura(H[a], I[a]) for a in H}; base = {a: sistema_actual(a) for a in H}
TZ = (("aprender ≤2018", 2003, 2018), ("comprobar 2019-22", 2019, 2022))   # la caja 2023-hoy NO se mira
for W in (23, 3):
    print(f"--- W = {W} velas")
    for a, otro in (("spx", "nas"), ("nas", "spx")):
        h, ind, O = H[a], I[a], base[a]; bpd = ind["bpd"]; sig = senales_base(h, ind); solo = []
        for q in O.itertuples():
            s = max(x for x in sig if x < q.i); t = h.index[s]
            v = R[otro][R[otro].index <= t].iloc[-W:]
            solo.append(not v.any())
        O = O.assign(solo=solo); y = pd.to_datetime(O.t, unit="s").dt.year
        for nombre, d, f in TZ:
            for val, et in ((True, "solo  "), (False, "juntos")):
                r = O.R[(y >= d) & (y <= f) & (O.solo == val)]
                t = r.mean() / (r.std() / len(r) ** .5) if len(r) > 2 else np.nan
                print(f"{a} {nombre:18s} {et} N {len(r):3d}  R {r.mean():+.3f}  t {t:+.1f}")
