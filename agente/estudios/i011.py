"""I-011 · Tras el primer suelo del −10 % y un rebote, ¿qué pasa cuando el S&P vuelve a acercarse a ese suelo?
Reglas fijadas el 11-dic-2026 en agente/ideas.md (no se tocan después de ver resultados).
Uso (desde la raíz del repo):  python agente/estudios/i011.py

Detalles de implementación que NO dependen del resultado (fijados el 18-dic ANTES de calcular nada):
- Caídas = filas de datos.caidas(sp, 0.10) (toque del −10 % bajo el máximo de 252 sesiones; el pico es el de esa caída).
  P = cierre del pico. i = posición del toque. j = primera posición > i con cierre ≥ P (se busca hasta i+750, como la función);
  si no hay recuperación, j = min(n, i+750).
- Rebote: m = mínimo acumulado de los cierres desde el toque (incluido). El rebote es el primer t en (i, j) con cierre ≥ (1+rb)·m.
  L1 = m en ese momento (el cierre mínimo de la caída hasta el rebote). rb = 6 % es la principal; 4 % y 8 % son las otras dos variantes
  (las únicas permitidas). Como se parte del toque del −10 %, el rebote siempre llega con la caída ya en −10 %.
- Vuelta al suelo: día 0 = primer t en (rebote, j) con cierre ≤ 1,03·L1. Si no hay, la caída no da episodio (una sola vuelta por caída).
- A («suelo perdido»): cierre del día 0 < L1 (cuenta como perdido el mismo día), o mínimo de los 60 cierres siguientes ≤ 0,97·L1.
  Con la ventana de 60 incompleta y A falso: pendiente (se excluye; es el caso de 2026).
- B («llega a −20 %»): el mínimo de los cierres desde el día 0 (incluido) hasta j queda ≤ 0,8·P. En el azar, desde el día de control.
  Se cuenta aparte cuántos episodios ya traían L1 ≤ −20 % (la caída ya era un −20 % antes del rebote).
- Azar justo: el primer día de cada caída que cumple «0-3 % sobre su mínimo acumulado, sin rebote previo de +6 %» es SIEMPRE el día del
  toque del −10 % (en ese día el cierre es su propio mínimo). Control = ese día de TODAS las caídas, salvo si la misma caída da episodio
  y el día 0 está a ≤ 20 sesiones del toque (regla «a más de 20 sesiones del episodio»). A_azar = el mínimo de los 60 cierres siguientes
  ≤ 0,97 × cierre del toque.
- Trozos por fecha del día 0 (episodios) o del toque (azar): A = 1927-1974, B = 1975-2022. La caja (2023 en adelante) NO se abre:
  el caso de 2026 solo se describe aparte, sin entrar en ninguna cuenta.
- Veredicto (el de ideas.md): CONFIRMA si la diferencia A(episodios) − A(azar) es ≥ 15 pts en valor absoluto, con el mismo signo en A y B,
  las 4 casillas tienen N ≥ 8 y Fisher (todos) p < 0,05; NO CONCLUYENTE si alguna casilla tiene N < 8; si no, TUMBADA.
"""
import math
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, "agente/herramientas")
import datos  # noqa: E402

RB_LISTA = (0.04, 0.06, 0.08)  # la principal es 0,06
FIN_A, FIN_B = pd.Timestamp("1974-12-31"), pd.Timestamp("2022-12-31")


def fisher_dos_colas(a, b, c, d):
    """Fisher exacto de dos colas para [[a,b],[c,d]]."""
    n1, n2, k = a + b, c + d, a + c
    tot = n1 + n2

    def p(x):
        return math.comb(n1, x) * math.comb(n2, k - x) / math.comb(tot, k)

    lo, hi = max(0, k - n2), min(n1, k)
    p0 = p(a)
    return min(1.0, sum(p(x) for x in range(lo, hi + 1) if p(x) <= p0 * (1 + 1e-9)))


def episodios(sp, E, rb):
    """Una fila por caída que da «primer suelo, rebote y vuelta» con la regla de arriba."""
    c = sp.values
    idx = sp.index
    n = len(c)
    pos = {d: k for k, d in enumerate(idx)}
    filas = []
    for _, r in E.iterrows():
        ip, i = pos[r.pico], pos[r.toca]
        P = c[ip]
        j = i
        fin = min(n, i + 750)
        while j < fin and c[j] < P:
            j += 1
        recup = bool(j < n and c[min(j, n - 1)] >= P)
        # rebote
        m, kr = c[i], None
        for t in range(i + 1, j):
            m = min(m, c[t])
            if c[t] >= (1 + rb) * m:
                kr = t
                break
        fila = dict(pico=r.pico, toca=r.toca, i=i, j=j, P=P, recup=recup, d0=None)
        if kr is None:
            fila["motivo"] = "sin rebote"
            filas.append(fila)
            continue
        L1 = m
        k1 = i + int(np.argmin(c[i:kr + 1]))
        d0 = None
        for t in range(kr + 1, j):
            if c[t] <= 1.03 * L1:
                d0 = t
                break
        fila.update(L1=L1, k1=k1, kr=kr)
        if d0 is None:
            fila["motivo"] = "sin vuelta"
            filas.append(fila)
            continue
        vent = c[d0 + 1:d0 + 61]
        completa = len(vent) == 60
        perdido_ya = c[d0] < L1 or (len(vent) > 0 and vent.min() <= 0.97 * L1)
        A = True if perdido_ya else (False if completa else None)
        minv = vent.min() / L1 - 1 if len(vent) else np.nan
        resuelta = recup or (j - i) >= 750
        hasta = c[d0:j] if j > d0 else c[d0:d0 + 1]
        B = True if hasta.min() <= 0.8 * P else (False if resuelta else None)
        fila.update(d0=d0, c0=c[d0], motivo="episodio", A=A, B=B, min60=minv, ventana=len(vent),
                    L1_prof=L1 / P - 1, d0_prof=c[d0] / P - 1, ya20=bool(L1 <= 0.8 * P),
                    dias_rebote=kr - k1, dias_vuelta=d0 - kr, dia0_bajo_L1=bool(c[d0] < L1))
        filas.append(fila)
    return pd.DataFrame(filas)


def controles(sp, E, ep):
    c = sp.values
    pos = {d: k for k, d in enumerate(sp.index)}
    n = len(c)
    filas = []
    for _, r in E.iterrows():
        i = pos[r.toca]
        e = ep[(ep.toca == r.toca) & (ep.motivo == "episodio")]
        if len(e) and (e.iloc[0].d0 - i) <= 20:
            continue
        P = c[pos[r.pico]]
        j = i
        fin = min(n, i + 750)
        while j < fin and c[j] < P:
            j += 1
        recup = bool(j < n and c[min(j, n - 1)] >= P)
        vent = c[i + 1:i + 61]
        completa = len(vent) == 60
        perdido = len(vent) > 0 and vent.min() <= 0.97 * c[i]
        A = True if perdido else (False if completa else None)
        resuelta = recup or (j - i) >= 750
        B = True if c[i:j].min() <= 0.8 * P else (False if resuelta else None)
        filas.append(dict(toca=r.toca, A=A, B=B))
    return pd.DataFrame(filas)


def tasa(s):
    s = s.dropna()
    k, n = int(s.sum()), len(s)
    if n == 0:
        return "—"
    lo, hi = datos.wilson(k, n)
    return f"{k}/{n} = {100 * k / n:.0f} % (IC {lo:.0f}–{hi:.0f})"


def comparar(ep, ct, col, etiqueta):
    e = ep[ep.motivo == "episodio"].copy()
    e["fecha"] = e["d0_fecha"]
    c = ct.copy()
    c["fecha"] = c["toca"]
    out = {}
    print(f"\n  ── {etiqueta} ──")
    for nombre, (a, b) in {"1927-1974": (pd.Timestamp("1900-01-01"), FIN_A),
                           "1975-2022": (FIN_A, FIN_B)}.items():
        se = e[(e.fecha > a) & (e.fecha <= b)][col].dropna().astype(bool)
        sc = c[(c.fecha > a) & (c.fecha <= b)][col].dropna().astype(bool)
        pe = 100 * se.mean() if len(se) else np.nan
        pc = 100 * sc.mean() if len(sc) else np.nan
        out[nombre] = (len(se), len(sc), pe - pc)
        print(f"  {nombre}: episodios {tasa(se)} · azar {tasa(sc)} · dif {pe - pc:+.0f} pts")
    se = e[e.fecha <= FIN_B][col].dropna().astype(bool)
    sc = c[c.fecha <= FIN_B][col].dropna().astype(bool)
    a_, b_ = int(se.sum()), int((~se).sum())
    c_, d_ = int(sc.sum()), int((~sc).sum())
    p = fisher_dos_colas(a_, b_, c_, d_)
    dif = 100 * se.mean() - 100 * sc.mean()
    print(f"  TODOS: episodios {tasa(se)} · azar {tasa(sc)} · dif {dif:+.0f} pts · Fisher p = {p:.3f}")
    n_ok = all(v >= 8 for t in out.values() for v in t[:2])
    signo = all(t[2] >= 15 for t in out.values()) or all(t[2] <= -15 for t in out.values())
    if not n_ok:
        v = "NO CONCLUYENTE (alguna casilla con N < 8)"
    elif signo and p < 0.05:
        v = "CONFIRMA"
    else:
        v = "TUMBADA"
    print(f"  → {v}")
    return v


def main():
    sp = datos.sp500().dropna()
    n = len(sp)
    print(f"S&P 500: {n} cierres, {sp.index[0].date()} → {sp.index[-1].date()}")
    E = datos.caidas(sp, 0.10)
    print(f"caídas que tocan −10 %: {len(E)} (hasta 2022: {(E.toca <= FIN_B).sum()}; caja 2023+: {(E.toca > FIN_B).sum()})")
    idx = sp.index
    for rb in RB_LISTA:
        print("\n" + "=" * 100)
        print(f"REBOTE {rb:.0%}" + ("  (PRINCIPAL)" if rb == 0.06 else "  (variante)"))
        ep = episodios(sp, E, rb)
        ep["d0_fecha"] = [idx[int(k)] if pd.notna(k) else pd.NaT for k in ep["d0"]]
        print("motivos:", ep.motivo.value_counts().to_dict())
        e = ep[ep.motivo == "episodio"]
        hist = e[e.d0_fecha <= FIN_B]
        caja = e[e.d0_fecha > FIN_B]
        print(f"episodios hasta 2022: {len(hist)} (pendientes de A: {int(hist.A.isna().sum())}, de B: {int(hist.B.isna().sum())}); "
              f"día 0 en la caja 2023+: {len(caja)} (no se cuentan)")
        print(f"episodios con L1 ya ≤ −20 % (caída ya hecha antes del rebote): {int(hist.ya20.sum())}")
        print(f"episodios cuyo día 0 ya cerró bajo L1: {int(hist.dia0_bajo_L1.sum())}")
        ct = controles(sp, E[E.toca <= FIN_B], ep)
        print(f"azar: {len(ct)} días de control (caídas hasta 2022; A pendiente: {int(ct.A.isna().sum())})")
        comparar(ep, ct, "A", "A · suelo perdido (cierre ≥ 3 % bajo L1 en 60 ses., o día 0 ya bajo L1)")
        comparar(ep, ct, "B", "B · la caída llega a −20 % bajo el mismo pico")
        if rb == 0.06:
            print("\n  Lista (principal, hasta 2022):")
            cols = ["pico", "d0_fecha", "L1_prof", "d0_prof", "dias_rebote", "dias_vuelta", "min60", "A", "B"]
            t = hist[cols].copy()
            t["pico"] = t["pico"].dt.date
            t["d0_fecha"] = t["d0_fecha"].dt.date
            for c_ in ("L1_prof", "d0_prof", "min60"):
                t[c_] = (100 * t[c_]).round(1)
            print(t.to_string(index=False))
            print("\n  Caídas sin episodio (principal, hasta 2022):")
            s = ep[(ep.motivo != "episodio") & (ep.toca <= FIN_B)]
            print(s.groupby("motivo").size().to_dict())
            # el caso de 2026, solo descrito (la caja no se abre para decidir)
            principal = ep
    return principal


if __name__ == "__main__":
    main()
