"""MARCADOR COMPLETO (25-dic-2026). El cable `senales_wire.json` solo guarda 60 fechas, así que el marcador diario
olvida las señales antiguas. Aquí se junta lo que hubo en TODAS las versiones del archivo guardadas en git, se vuelve a
pasar el marcador de preparar.py (mismas reglas de episodios, entrada y plazos) y se le hace el control de azar.

Uso (desde la raíz del repo; si el clon es corto: git fetch --deepen=400 origin main):
    python agente/herramientas/cable_completo.py
Salida: tabla por pantalla y /tmp/agente/marcador_completo.json
"""
import importlib.util
import json
import math
import subprocess
from pathlib import Path

import numpy as np
import pandas as pd

spec = importlib.util.spec_from_file_location("preparar", "agente/preparar.py")
P = importlib.util.module_from_spec(spec)
spec.loader.exec_module(P)

RUTA = "historico_seguimiento_NO_BORRAR/senales_wire.json"
H = 20


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout


def cable_union():
    commits = git("log", "--format=%H", "--", RUTA).split()[::-1]   # del más antiguo al más nuevo
    todo, versiones = {}, []
    for c in commits:
        try:
            w = json.loads(git("show", f"{c}:{RUTA}"))
        except ValueError:
            continue
        versiones.append(w)
    versiones.append(json.load(open(RUTA, encoding="utf-8")))
    for w in versiones:
        for x in w:
            if x.get("date") and x.get("tag"):
                todo[(x["date"], x["tag"], x.get("sym"), x.get("dir"))] = x
    return sorted(todo.values(), key=lambda x: x["date"]), len(versiones)


def marcador_de(w):
    leer = P.leer
    P.leer = lambda p: w if Path(p).name == "senales_wire.json" else leer(p)
    try:
        return P.marcador()
    finally:
        P.leer = leer


def t_de(v):
    v = np.asarray(v, float)
    return v.mean() / (v.std(ddof=1) / math.sqrt(len(v))) if len(v) > 2 and v.std(ddof=1) > 0 else float("nan")


def control_azar(m):
    """neto = exceso del episodio - media del exceso del MISMO activo en todas las fechas del periodo (control del 13-nov)."""
    E = pd.DataFrame(m["episodios"])
    E["d"] = pd.to_datetime(E.date)
    px, _ = P.precios(list(E.sym.unique()) + ["SPY"], E.d.min() - pd.Timedelta(days=10))
    spy = px["SPY"].dropna()
    ok = E[(E[f"e{H}"] == "ok") & E[f"x{H}"].notna()].copy()
    f0, f1 = E.d.min() + pd.Timedelta(days=1), ok.d.max() + pd.Timedelta(days=1)
    filas = []
    for _, r in ok.iterrows():
        s = px[r.sym].dropna()
        x = ((s.shift(-H) / s - 1) - (spy.shift(-H) / spy - 1).reindex(s.index)).dropna()
        x = x[(x.index >= f0) & (x.index <= f1)]
        if len(x) < 10:
            continue
        base = r.dir * x.mean() * 100
        filas.append(dict(senal=r.senal, d=r.d, sym=r.sym, x=r[f"x{H}"], base=base, y=r[f"x{H}"] - base))
    return pd.DataFrame(filas)


if __name__ == "__main__":
    w, nv = cable_union()
    fechas = sorted({x["date"] for x in w})
    print(f"versiones leídas: {nv} · señales distintas: {len(w)} · fechas: {len(fechas)} ({fechas[0]} → {fechas[-1]})")
    m = marcador_de(w)
    print(f"precios: {m['fuente_precios']}\n")
    print(f"{'señal':<16}{'ep.':>5}{'n20':>5}{'acierto':>9}{'IC 95 %':>14}{'media':>8}{'exc. SPY':>10}{'t':>7}")
    for f in m["tabla"]:
        if not f.get("n20"):
            continue
        ic = f["ic20"]
        print(f"{f['senal']:<16}{f['episodios']:>5}{f['n20']:>5}{f['acierto20']:>8.0f}%{str(ic[0]) + '–' + str(ic[1]):>14}"
              f"{f['media20']:>8}{str(f['exceso_spy20']):>10}{str(f['t_exceso20']):>7}")
    Y = control_azar(m)
    print(f"\nCONTROL DE AZAR (mismo activo, mismas fechas)\n{'señal':<16}{'N':>5}{'fechas':>8}{'exceso':>9}{'del activo':>12}{'NETO':>8}{'t ep.':>7}{'t fechas':>10}")
    control = {}
    for s, g in Y.groupby("senal"):
        if len(g) < 8:
            continue
        pf = g.groupby("d").y.mean()
        control[s] = dict(n=len(g), fechas=len(pf), exceso=round(g.x.mean(), 2), activo=round(g.base.mean(), 2),
                          neto=round(g.y.mean(), 2), t_ep=round(float(t_de(g.y)), 2), t_fechas=round(float(t_de(pf)), 2))
        c = control[s]
        print(f"{s:<16}{c['n']:>5}{c['fechas']:>8}{c['exceso']:>9}{c['activo']:>12}{c['neto']:>8}{c['t_ep']:>7}{c['t_fechas']:>10}")
    m["control"] = control
    m["fechas_cable"] = [fechas[0], fechas[-1], len(fechas)]
    Path("/tmp/agente").mkdir(parents=True, exist_ok=True)
    Path("/tmp/agente/marcador_completo.json").write_text(json.dumps(m, ensure_ascii=False, default=str), encoding="utf-8")
