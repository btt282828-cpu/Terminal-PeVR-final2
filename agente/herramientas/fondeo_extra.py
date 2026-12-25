"""Relleno de emergencia del fondeo cuando las velas de 1 minuto de OANDA (bunqii) dejan de publicarse.

USO (desde la raíz del repositorio):
    import sys; sys.path.insert(0, "agente/herramientas"); import fondeo, fondeo_extra
    fondeo_extra.extender(("spx", "nas", "eurjpy"))       # añade barras de 1 h de Yahoo detrás del último minuto de OANDA
    plan = fondeo.plan_completo()                          # ya usa los datos alargados
    fondeo_extra.quitar()                                  # vuelve a los datos de OANDA

ES UNA APROXIMACIÓN, no sirve para probar ideas (solo para la sombra y la vigilancia):
  · S&P y Nasdaq salen de los futuros ES=F / NQ=F, puestos al nivel de OANDA (con ^GSPC / ^NDX para quitar el salto de
    cambio de contrato); el volumen del futuro no es el de OANDA, así que el Flujo (CMF) puede dar otra cosa.
  · EUR/JPY no trae volumen en Yahoo: se pone volumen igual en todas las horas (el Flujo sale sin ponderar).
  · Cada barra de 1 h se reparte en minutos con el camino apertura → mínimo → máximo → cierre (el peor para una compra).
"""
import numpy as np, pandas as pd
import yfinance as yf
import fondeo

FUTURO = {"spx": ("ES=F", "^GSPC"), "nas": ("NQ=F", "^NDX"), "eurjpy": ("EURJPY=X", None)}
_CRUDO = {}

def _baja(simbolo):
    d = yf.download(simbolo, period="6mo", interval="1h", progress=False, auto_adjust=False)
    d.columns = [c[0].lower() for c in d.columns]; d.index = d.index.tz_convert("UTC")
    return d.dropna(subset=["close"])

def _segundos(idx): return idx.values.astype("datetime64[s]").astype(np.int64)

def _escala(m, activo, fut, hasta):
    """Factor Yahoo -> OANDA medido en la última semana antes del empalme."""
    ref = pd.Series(m["close"], index=pd.to_datetime(m["t"], unit="s", utc=True))
    ref = ref[(ref.index < hasta) & (ref.index >= hasta - pd.Timedelta(days=7))]
    contado = FUTURO[activo][1]
    if contado is None:
        o = ref.resample("1h").last().dropna(); j = pd.concat([o, fut.close], axis=1, join="inner").dropna()
        return float((j.iloc[:, 0] / j.iloc[:, 1]).median())
    # OANDA / contado antes del empalme, por contado / futuro después: así no importa el cambio de contrato
    c = _baja(contado); ny = lambda i: i.tz_convert("America/New_York")
    cierre = lambda s: s[ny(s.index).hour == 15].groupby(ny(s.index[ny(s.index).hour == 15]).date).last()
    antes = cierre(ref.resample("1h").last().dropna()); cc = c.close.groupby(ny(c.index).date).last()
    k1 = (antes / cc).dropna().median()
    base = (cc / cierre(fut.close)).dropna()
    despues = base[base.index >= ny(pd.DatetimeIndex([hasta]))[0].date()]
    return float(k1 * despues.median())

def extender(activos=("spx", "nas", "eurjpy"), desde=None):
    """desde=None: añade solo lo que falta. desde="AAAA-MM-DD": tira OANDA a partir de ahí y pone Yahoo (para comprobar
    cuánto se parece el relleno a los datos buenos). Devuelve {activo: (último minuto OANDA usado, última barra, factor)}."""
    info = {}
    for a in activos:
        fondeo._CACHE.pop(a, None); m = fondeo.minutos(a); _CRUDO[a] = m
        fut = _baja(FUTURO[a][0])
        corte = pd.Timestamp(desde, tz="UTC") if desde else pd.to_datetime(m["t"][-1] + 60, unit="s", utc=True)
        k = _escala(m, a, fut, corte)
        n = np.searchsorted(m["t"], int(corte.timestamp()))
        f = fut[fut.index >= corte]
        if a == "eurjpy": f = f[~((f.index.dayofweek == 5) | ((f.index.dayofweek == 6) & (f.index.hour < 22)))]
        t = _segundos(f.index); largo = np.clip(np.diff(np.r_[t, t[-1] + 3600]) // 60, 1, 60)
        vol_ref = np.median(m["volume"][max(0, n - 20000):n]) * 60
        v = f.volume.values.astype(float)
        v = v / np.median(v[v > 0]) * vol_ref if (v > 0).any() else np.full(len(f), vol_ref)
        cols = {c: [] for c in ("t", "open", "high", "low", "close", "volume")}
        for ti, o, h, l, c, vi, nm in zip(t, f.open.values * k, f.high.values * k, f.low.values * k, f.close.values * k, v, largo):
            nm = int(nm); x = np.linspace(0, 1, nm + 1)
            p = np.interp(x, [0, 1 / 3, 2 / 3, 1], [o, l, h, c])
            if nm < 3: p = np.linspace(o, c, nm + 1)
            op, cl = p[:-1], p[1:]; hi, lo = np.maximum(op, cl), np.minimum(op, cl)
            # los extremos de la barra tienen que estar (la rejilla puede no caer justo en 1/3 y 2/3)
            hi[min(nm - 1, int(nm * 2 / 3))] = max(h, hi[min(nm - 1, int(nm * 2 / 3))])
            lo[min(nm - 1, int(nm / 3))] = min(l, lo[min(nm - 1, int(nm / 3))])
            cols["t"].append(ti + 60 * np.arange(nm)); cols["open"].append(op); cols["close"].append(cl)
            cols["high"].append(hi); cols["low"].append(lo); cols["volume"].append(np.full(nm, vi / nm))
        new = {c: np.concatenate([m[c][:n], np.concatenate(cols[c])]) for c in cols}
        new["t"] = new["t"].astype(np.int64); fondeo._CACHE[a] = new
        info[a] = (str(pd.to_datetime(m["t"][n - 1], unit="s")), str(f.index[-1]), round(k, 5))
    return info

def quitar():
    for a, m in _CRUDO.items(): fondeo._CACHE[a] = m


# ── Arreglo (24-dic-2026): fondeo.diario() tira las operaciones que cierran en sábado o domingo (hora de NY) ──
def diario_ok(ops_por_activo, riesgo, desde="2003-06-01", hasta=None):
    """Como fondeo.diario, pero un cierre en fin de semana (p. ej. el stop del domingo por la noche) cuenta el lunes."""
    import datetime as dt
    hasta = hasta or (dt.date.today() + dt.timedelta(days=3)).isoformat(); dias = pd.bdate_range(desde, hasta)
    r = pd.Series(0.0, index=dias)
    for O in ops_por_activo.values():
        if len(O) == 0: continue
        t = pd.to_datetime(O.fin_t.values, unit="s", utc=True).tz_convert("America/New_York").normalize().tz_localize(None)
        t = t + pd.to_timedelta(np.where(t.dayofweek == 5, 2, np.where(t.dayofweek == 6, 1, 0)), unit="D")
        peso = O.peso.values if "peso" in O else 1.0
        r = r.add(pd.Series(O.R.values * riesgo * peso, index=t).groupby(level=0).sum(), fill_value=0)
    return r.reindex(dias, fill_value=0.0)

def arreglar():
    """Desde aquí, tabla_retos() y sombra() de fondeo usan diario_ok."""
    fondeo.diario = diario_ok
