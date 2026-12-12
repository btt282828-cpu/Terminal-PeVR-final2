# Parche propuesto: que el Plan de rebajas vigile también el Nasdaq (QQQ)
Escrito por el compañero el 11-dic-2026. **No está aplicado**: yo no puedo tocar `rotacion.py`. Lo he probado en una copia aislada (ver abajo).

## El problema
Desde el 22-nov la terminal calcula los escalones del S&P pero **no los del Nasdaq**: `plan_rebajas_estado.json` solo trae el SPY. El QQQ no es una de las «bolitas» del gráfico de rotación (`daily`), así que `daily.get("QQQ")` no devuelve nada y la función lo salta sin avisar. El resto de la terminal ya resuelve esto con `OPER_QQQ["d"]` (el QQQ que baja `componer_indices`).

## El cambio (1 línea, `rotacion.py` línea 24900, dentro de `compute_plan_rebajas`)
Antes:
```python
            d = (daily or {}).get(sym)
```
Después:
```python
            d = (OPER_QQQ.get("d") if sym == "QQQ" else (daily or {}).get(sym))
```
Es la misma fórmula que el propio código ya usa en las líneas 23052 y 23504.

**Cambio opcional** (línea 24498, en `compute_caida_curso`; solo para que «Caída en curso» enseñe el cambio del día del Nasdaq; no afecta al plan). Antes:
```python
                _cc = (daily or {}).get(fr["sym"])["Close"].dropna()
```
Después:
```python
                _cc = (OPER_QQQ.get("d") if fr["sym"] == "QQQ" else (daily or {}).get(fr["sym"]))["Close"].dropna()
```

## Cómo lo he probado (copia aislada en /tmp, sin tocar nada del repositorio)
Saqué la función `compute_plan_rebajas` (líneas 24841-25014) y la corrí con los precios reales de Yahoo hasta el 11-dic, con y sin el cambio:
- **Sin el cambio:** solo sale el S&P (igual que la terminal real hoy).
- **Con el cambio:** sale también el Nasdaq 100: máximo 762,86 (6-oct), hoy 640,57 (−16,03 %); el −20 % (610,29) «comprado el 20-nov en x3, paso a normal el 1-dic»; el −25 % (572,14) falta −10,7 %; el −30 % (534,00) falta −16,6 %; los escalones de −40 % y −50 % solo en x3 con VIX ≥ 40. Coincide con la bala 3 del 20-nov (`balas_estado.json`) y con mis cálculos a mano. «Hoy toca» sale vacío: no inventa avisos.
- `OPER_QQQ` se rellena en `componer_indices` (línea 27890), antes de `compute_plan_rebajas` (línea 28182) en el mismo recorrido. Si el QQQ falla, `OPER_QQQ.get("d")` es `None` y la función lo salta como hoy: no rompe el build.
- Aviso de la prueba: lo probado es la función sola; el resultado completo (HTML, avisos, archivo de estado) solo se ve en una ejecución real.

## Qué mirar tras la siguiente ejecución
- `historico_seguimiento_NO_BORRAR/plan_rebajas_estado.json` debe traer `"QQQ"` en `episodios` y líneas del Nasdaq en `agente`.
- La pestaña «Hoy» (bloque ②) debe enseñar los escalones del Nasdaq. Si algo sale raro, se deshace volviendo a la línea de antes.
- Lo que **no** hace: no cambia ningún escalón ni importe; solo hace que se vea el Nasdaq.

## Qué lo desmentiría
Que el QQQ no deba estar en el plan (decisión de Pe) o que la terminal ya enseñe el Nasdaq de otra forma que yo no he visto.
