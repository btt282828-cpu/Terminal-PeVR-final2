"""F-058: riesgo del reto The5ers reintentando hasta aprobar, con la cuenta hora a hora de F-055.py.
Uso (desde la raíz, minutos en /tmp/agente/fondeo): python3 agente/fondeo/estudios/F-058.py [--caja A,D]"""
import sys, importlib.util, numpy as np, pandas as pd
spec = importlib.util.spec_from_file_location("f055", "agente/fondeo/estudios/F-055.py")
F = importlib.util.module_from_spec(spec); spec.loader.exec_module(F)

REGLAS = {"A colchón actual": None, "B 1 % fijo": 0.01, "C 2 % fijo": 0.02, "D 3 % fijo": 0.03,
          "E colchón prudente": lambda e: min(0.03, max(0.005, (e + 0.06) / 4))}
TR = (("aprender ≤2018", 2003, 2018), ("comprobar 2019-22", 2019, 2022), ("caja 2023-hoy", 2023, 2100))
ORIG = F.COLCHON

def cadena(i0, regla, marca):
    """Intentos seguidos desde la hora i0. Devuelve (meses hasta aprobar o None, cuotas en los primeros 12 meses, cuotas hasta aprobar)."""
    kw = dict(marca=marca)
    if callable(regla): F.COLCHON = regla
    else: F.COLCHON = ORIG; kw["fijo"] = regla
    i = i0; n = 0; n12 = 0
    while True:
        n += 1
        if (F.fechas[i] - F.fechas[i0]).days / 30.4 <= 12: n12 += 1
        res, j = F.cuenta(i, "5ers", **kw)
        if res == "pasa": return (F.fechas[j] - F.fechas[i0]).days / 30.4, n12, n
        if res != "quema": return None, n12, n
        k = int(np.searchsorted(F.DIA, F.DIA[j], side="right"))
        if k >= len(F.grid): return None, n12, n
        i = k

def tabla(regla, tramos, marca):
    filas = []
    for nom, a, b in tramos:
        x = []
        for i0 in F.ini:
            if not a <= F.fechas[i0].year <= b: continue
            m, n12, n = cadena(int(i0), regla, marca)
            x.append((m, n12, n, (F.FIN_D - F.fechas[i0]).days / 30.4))
        f = dict(tramo=nom, inicios=len(x))
        for mm in (3, 6, 12):
            y = [z for z in x if z[3] >= mm]
            f[f"≤{mm}m"] = round(100 * np.mean([z[0] is not None and z[0] <= mm for z in y]))
        y = [z for z in x if z[3] >= 12]
        f["cuotas_1er_año"] = round(float(np.mean([z[1] for z in y])), 2)
        f["cuotas_por_fondeo"] = round(float(np.mean([z[1] for z in y]) / max(f["≤12m"] / 100, 0.01)), 2)
        med = [z[0] if z[0] is not None else 999 for z in y]
        f["mediana_m"] = round(float(np.median(med)), 1)
        filas.append(f)
    return pd.DataFrame(filas).to_string(index=False)

if __name__ == "__main__":
    caja = sys.argv[2].split(",") if len(sys.argv) > 2 and sys.argv[1] == "--caja" else None
    for marca in ("cierre", "peor"):
        print(f"\n######## lo flotante marcado con: {marca} de la hora")
        for nom, r in REGLAS.items():
            if caja is None: tr = TR if nom.startswith("A") else TR[:2]
            elif nom[0] in caja: tr = TR[2:]
            else: continue
            print("##", nom); print(tabla(r, tr, marca), flush=True)
