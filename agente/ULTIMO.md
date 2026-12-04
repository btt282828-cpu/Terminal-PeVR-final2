# Informe del compañero — 2026-12-03 (jueves, modo FONDEO; segunda pasada, con el build de la mañana del 4-dic)
## En una frase
Hoy no toca nada del Plan de rebajas: el S&P está a −5,4 % de su máximo y el Nasdaq (QQQ) a −11,9 %, el miedo está tranquilo (VIX 18,5) y no hay pánico. En fondeo, probé la caída en EUR/JPY: **no funciona** (descartada).

## 1. ¿Funciona todo? (vigilante)
Nada en 🔴 en el vigilante. Tres 🟠 nuevos, todos inocuos: el cierre del 3-dic de una serie se rehízo con barras de 1 hora (Yahoo aún no daba la diaria); el volumen de opciones es parcial porque esta ejecución corrió antes de abrir Nueva York (06:07 allí); Yahoo no da la contabilidad y se usa la caché.
- 🔴 **Sigue (12.º informe, desde el 20-nov): el Plan de rebajas no calcula el Nasdaq.** `plan_rebajas_estado.json` solo trae el S&P (compruebo hoy otra vez). Causa: `rotacion.py` ~24898 `d = (daily or {}).get(sym)`: el QQQ no está en `daily` (arreglo: leer `OPER_QQQ["d"]`, como en 20779 y 23052). Consecuencia: el paso a normal del QQQ (tocó con el cierre del 1-dic) no se avisó.
- 🟠 **El cable sigue en 60 fechas** (`rotacion.py` 3031) y no tiene fecha 1-dic (la terminal no corrió con ese cierre).
- `preparar.py`: la máquina volvió a deshacer el arreglo (línea 237); lo he parcheado otra vez. Con precios al día, GIRO↓ queda en 72 % de aciertos (antes, con precios viejos, 82 %).

## 2. El Plan de rebajas
| Escalón | Línea | Estado |
|---|---|---|
| S&P −10 % x3 | 703,46 | comprado el 20-nov; a normal el 23-nov |
| Nasdaq −20 % x3 | 610,29 | tocó el 20-nov; a normal desde el cierre del 1-dic (QQQ 672,16 ≥ 659,92). La terminal no lo muestra |
| S&P −15 % x3 | 664,38 | SPY 739,18: falta −10,1 % |
| Nasdaq −25 % x3 | 572,14 | falta −14,9 % |
| S&P −20 % x2 | 625,30 | falta −15,4 % |
| Nasdaq −30 % x2 | 534,00 | falta −20,5 % |
| Nasdaq −40 % / −50 % | 457,72 / 381,43 | sin tocar (VIX 18,5, lejos del 40) |
Hoy no salta ningún escalón y no hay pasos a normal nuevos.

## 3. Qué dice hoy la terminal
- **Pánico:** VIX 18,5; VIX/VIX3M 0,91. Sin pánico vivo ni agudo (se fue el 27-nov). Sin eventos hoy.
- **Máximos:** SPY −5,4 %, QQQ −11,9 %, IWM −9,1 %, RSP −1,9 %, DIA −6,0 %.
- **Dinero:** SALE DE TODO (1 sector entra, 4 salen), sin EMPUJE ni VENTA EXTREMA. Centinela LIQUIDEZ. Notas (solo contexto): SPY 3, QQQ 1, DIA 4, IWM 4, RSP 6.
- **Bono a 10 años: 5,08 %** (línea de Pe 4,5 %: a 58 pb). MOVE 93. Dato a vigilar, no una bala.
Cosas que se pueden pasar por alto: hoy nada fuera de lo normal, salvo que la bolsa rebota con el bono subiendo (aún sin medir: I-008, el viernes).

## 4. Marcador
Con precios al día: GIRO↓ 39 casos a 20 sesiones, acierta 72 % (IC 56–84); GIRO↑ 41 casos, 24 % (IC 14–39): va al revés, pero ya se vio que no es señal propia (I-001). Con unas 15 señales, alguna sale bien por azar. NIVEL/PÁNICO/BALA: se miden a 20 sesiones desde ~22-dic. Cesta semanal: mejor que el SPY 5 de 13 semanas.

## 5b. Fondeo
**Reto en la sombra (desde 9-nov, plan entero al 1 %, caídas a medio riesgo):** saldo **−0,52 %**, peor momento −1,57 %, objetivo +10 %. 11 operaciones, **ninguna abierta**. Las caídas abiertas el 26-nov cerraron esta noche: Nasdaq +1,34 R, S&P +0,80 R.
**Vigilancia de la caída (F-021):** Nasdaq, últimas 20 operaciones −0,05 R (normal: bajo 0 el 26 % del tiempo); S&P +0,12 R. Desde que empezó la sombra: Nasdaq 2 operaciones +0,16 R de media, S&P 2 operaciones −0,11 R. Sin ⚠️. Nada de 8 pérdidas seguidas ni −6 %.
**Ideas nuevas de hoy (escritas antes de probar):** F-037 EUR/JPY solo en horas de Tokio/Londres · F-038 tope de operaciones abiertas a la vez (ataca el peor día de −3,65 %) · F-039 la caída en el DAX.
**Elegida: F-034 — la caída en EUR/JPY a su escala (paso 1,2 %, stop 1,8 %) — DESCARTADA.** Pierde en la parte de aprender (−0,072 R por operación, 358 operaciones) y en la de comprobar (−0,051 R, 69). Gana al azar, pero el azar pierde más: es el coste de operar ese activo, no una ventaja. Con las reglas de los índices (2,4 %/3,6 %) tampoco (−0,044 R). Añadida al plan, **sube la quema** en The5ers de 24 a 31 % en 2016-22. La caja 2023-hoy salió en +0,007 R (65 operaciones): no la cuento, la idea ya había fallado antes. Contador: 18 ideas probadas.

## 6. Propuestas para Pe
1. **Arreglar el Nasdaq del Plan de rebajas** (`rotacion.py` 24898, como 20779/23052). Lo desmentiría: que «Hoy» muestre filas del Nasdaq y avise.
2. **Ampliar el cable de 60 fechas** (`rotacion.py` 3031). Lo desmentiría: el cable conserva más de 60 fechas tras una ejecución.

## 7. Lo que necesito de Pe
- Subir el arreglo de `agente/preparar.py` (línea 237: `start=str(desde)` → `start=pd.Timestamp(desde).strftime("%Y-%m-%d")`) o decirme que no importa.
- Hoy viernes (según el calendario) toca I-008 (el bono a 4,5 %). Nada más.
