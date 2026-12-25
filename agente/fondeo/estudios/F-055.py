"""F-055 / F-053: cuenta de fondeo hora a hora (riesgo fijado al entrar, lo flotante cuenta) y tope de riesgo abierto.
Uso: python3 agente/fondeo/estudios/F-055.py   (desde la raíz; necesita los minutos en /tmp/agente/fondeo)."""
import sys, numpy as np, pandas as pd
sys.path.insert(0, "agente/herramientas"); from fondeo import *
from fondeo import _buscar

P = plan_completo()
ACT = {k: k.split()[-1] for k in P}

# ── rejilla horaria común: peor precio y cierre de cada hora por activo ──
H = {}
for a in ("spx", "nas", "eurjpy"):
    m = minutos(a); hh = m["t"] // 3600
    d = pd.DataFrame(dict(h=hh, l=m["low"], c=m["close"])).groupby("h").agg(l=("l", "min"), c=("c", "last"))
    H[a] = d
grid = np.unique(np.concatenate([d.index.values for d in H.values()]))
G = {a: (d.reindex(grid).l.values, d.reindex(grid).c.ffill().values) for a, d in H.items()}
G = {a: (np.where(np.isnan(l), c, l), c) for a, (l, c) in G.items()}
ny = pd.to_datetime(grid * 3600, unit="s", utc=True).tz_convert("America/New_York")
DIA = pd.factorize((ny + pd.Timedelta(hours=7)).normalize())[0]

# ── operaciones: hora de entrada, hora de salida de cada mitad, R de cada mitad y coste ──
T = []
for k, o in P.items():
    a = ACT[k]; m = minutos(a); tm = m["t"]; Hi = m["high"]
    for q in o.itertuples():
        j0 = int(np.searchsorted(tm, q.t)); r = q.e * q.riesgo / 100; t1 = q.e + q.tp1R * r
        fin = int(np.searchsorted(tm, q.fin_t))
        if q.RA > 0 and q.RA >= q.tp1R - 0.3:
            kA = _buscar(lambda x, z: Hi[x:z] >= t1, j0, fin + 1); tA = tm[kA] if kA is not None else q.fin_t
        else: tA = q.fin_t
        coste = 0.5 * (q.RA + q.RB) - q.R
        T.append(dict(k=k, a=a, i0=int(np.searchsorted(grid, q.t // 3600)), iA=int(np.searchsorted(grid, tA // 3600)),
                      iB=int(np.searchsorted(grid, q.fin_t // 3600)), e=q.e, r=r, RA=q.RA, RB=q.RB, coste=coste,
                      peso=float(getattr(q, "peso", 1.0)), t=q.t))
T.sort(key=lambda z: z["t"])
ENT = {}
for n, z in enumerate(T): ENT.setdefault(z["i0"], []).append(n)
ENTH = np.array(sorted(ENT))

def cuenta(i_ini, firma, tope=None, cerrar_objetivo=False, marca="peor", fijo=None, detalle=None):
    """Un intento desde la hora i_ini. Devuelve (resultado, hora final)."""
    bal = 1.0; top = 1.0; ab = []; dia = -1; ref = 1.0; parado = False; pos_dias = {}
    i = i_ini; N = len(grid)
    while i < N:
        if not ab:                                   # sin posiciones: saltar a la siguiente entrada
            k = np.searchsorted(ENTH, i)
            if k >= len(ENTH): break
            i = int(ENTH[k])
        if DIA[i] != dia:
            dia = DIA[i]; parado = False
            flot = sum(p["usd"] * p["ult"] for p in ab)
            ref = max(bal, bal + flot); top = max(top, bal)
        for n in ENT.get(i, ()):                     # entradas
            if parado: break
            z = T[n]
            base = fijo or (COLCHON(bal - 1) if firma == "5ers" else 0.01)
            usd = bal * base * z["peso"]
            if tope:
                vivo = sum(p["usd"] * (1.0 if not p["mitad"] else 0.0) for p in ab)
                lim = {"A": bal - 0.94, "B": (bal - 0.94) / 2, "C": 0.03 * bal}[tope]
                usd = min(usd, max(0.0, lim - vivo))
            if usd <= 0: continue
            ab.append(dict(z=z, usd=usd, mitad=False, ult=0.0))
        # 1) peor momento de la hora, ANTES de dar por cerrado nada (la pausa salta antes que un stop más lejano)
        lo, _ = None, None; peor = 0.0
        for p in ab:
            z = p["z"]
            if i >= z["iB"]:
                res = 0.5 * (0 if p["mitad"] else z["RA"]) + 0.5 * z["RB"] - z["coste"]
                p["peor"] = min(res, 0.0)
            else:
                l = G[z["a"]][0 if marca != "cierre" else 1][i]
                rl = max((l - z["e"]) / z["r"], 0.0 if p["mitad"] else -1.0)
                p["peor"] = 0.0 if marca == "nada" else (0.5 if p["mitad"] else 1.0) * min(rl, 0.0)
            peor += p["usd"] * p["peor"]
        eq_peor = bal + peor
        # reglas (el precio pasa antes por el nivel que esté más arriba: la pausa o el suelo)
        if firma == "5ers":
            lim = ref * 0.97
            if eq_peor <= lim and lim > 0.94:        # pausa: cierra todo en el límite (sin contar huecos)
                bal = min(bal, lim); ab = []; parado = True
            elif eq_peor <= 0.94: return "quema", i
        else:
            if ref - eq_peor >= 0.03 or eq_peor <= max(top, 1.0) - 0.10: return "quema", i
        # 2) cierres de la hora y marca al cierre
        cier = 0.0; quedan = []
        for p in ab:
            z = p["z"]
            if i >= z["iB"]:
                res = (0.5 * (0 if p["mitad"] else z["RA"]) + 0.5 * z["RB"] - z["coste"]) * p["usd"]
                bal += res; pos_dias[dia] = pos_dias.get(dia, 0) + res; continue
            if not p["mitad"] and i >= z["iA"]:
                res = 0.5 * z["RA"] * p["usd"]; bal += res; pos_dias[dia] = pos_dias.get(dia, 0) + res; p["mitad"] = True
            rc = max((G[z["a"]][1][i] - z["e"]) / z["r"], 0.0 if p["mitad"] else -1.0)
            p["ult"] = 0.0 if marca == "nada" else (0.5 if p["mitad"] else 1.0) * rc
            cier += p["usd"] * p["ult"]; quedan.append(p)
        ab = quedan
        if bal <= 0.94 and firma == "5ers": return "quema", i
        if bal >= 1.10 or (cerrar_objetivo and bal + cier >= 1.10):
            if firma == "5ers": return "pasa", i
            pos = [v for v in pos_dias.values() if v > 0]
            if pos and max(pos) <= 0.5 * sum(pos): return "pasa", i
        i += 1
    if detalle is not None: detalle.append(bal)
    return "sigue", N - 1

fechas = pd.to_datetime(grid * 3600, unit="s")
ini = pd.Series(np.arange(len(grid)), index=fechas)[fechas >= "2003-06-01"]
ini = ini.groupby([ini.index.year, ini.index.month]).first().values
FIN_D = fechas[-1]

def tabla(firma, **kw):
    R = []
    for i0 in ini:
        res, i = cuenta(int(i0), firma, **kw)
        R.append(dict(inicio=fechas[i0], res=res, meses=(fechas[i] - fechas[i0]).days / 30.4, datos=(FIN_D - fechas[i0]).days / 30.4))
    R = pd.DataFrame(R); filas = []
    for nombre, a, b in TRAMOS:
        x = R[(R.inicio.dt.year >= a) & (R.inicio.dt.year <= b)]
        f = dict(tramo=nombre, intentos=len(x), pasa=round((x.res == "pasa").mean() * 100), quema=round((x.res == "quema").mean() * 100))
        for mm in (3, 6, 12):
            y = x[x.datos >= mm]; f[f"≤{mm}m"] = round(((y.res == "pasa") & (y.meses <= mm)).mean() * 100)
        med = x.meses[x.res == "pasa"].median(); f["mediana_m"] = round(float(med), 1); filas.append(f)
    return pd.DataFrame(filas).to_string(index=False)

if __name__ == "__main__":
    print("operaciones:", len(T))
    # comprobación: la suma de R de las mitades cuadra con R
    for nom, kw in (("5ers base (peor de la hora)", {}), ("5ers base (cierre de hora)", dict(marca="cierre")), ("5ers SIN contar lo flotante", dict(marca="nada")),
                    ("5ers tope A", dict(tope="A")), ("5ers tope B", dict(tope="B")), ("5ers tope C", dict(tope="C")),
                    ("5ers F-053 cerrar al objetivo", dict(cerrar_objetivo=True))):
        print("\n##", nom); print(tabla("5ers", **kw), flush=True)
    for nom, kw in (("FTMO 1 % base", {}), ("FTMO 1 % F-053", dict(cerrar_objetivo=True)), ("FTMO 1 % SIN flotante", dict(marca="nada"))):
        print("\n##", nom); print(tabla("ftmo1", **kw), flush=True)
