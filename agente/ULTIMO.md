# Informe del compañero — 2026-11-30 (lunes, modo DIARIO)
## En una frase
El mercado sigue rebotando (SPY 732,92 = −6,2 % desde el máximo; QQQ 658,15 = −13,7 %) y el pánico no ha vuelto. Hoy no toca ningún escalón del Plan de rebajas, pero el QQQ está a solo **+0,27 %** de la línea donde lo comprado en x3 pasaría a normal (659,92), y la terminal no lo avisará.

## 1. ¿Funciona todo? (vigilante)
🟢 La terminal acabó bien y todos los archivos llegan al 30-nov (el fichero `track_record` va al 27-nov: es semanal, normal).
- 🟠 Aviso nuevo, inocuo: el módulo de opciones se descargó a las 06:00 de Nueva York, con la sesión de EE. UU. sin cerrar. El volumen de opciones de hoy es parcial: fíate del dato de interés abierto (el de ayer).
- 🔴 **Sigue (9.º informe, desde el 20-nov): el Plan de rebajas no calcula el Nasdaq.** `rotacion.py` ~24898 (`d = (daily or {}).get(sym)`: el QQQ no está en `daily` y se salta sin avisar). `plan_rebajas_estado.json` solo trae el SPY. Arreglo: leer `OPER_QQQ["d"]`, como ya hacen las líneas 23052 y 20779.
- 🟠 **Cable de señales: 59 fechas de 60** (`rotacion.py` 3031, `[-60:]`). Mañana martes se llena y el miércoles 2-dic empieza a borrar días maduros. Si no se amplía, reconstruyo desde git antes de cualquier cálculo largo.
- `preparar.py`: la máquina volvió a restaurar el fallo (12.º día). Lo parcheé (línea 237) y repetí; el marcador de abajo lleva precios al día.
- `agente/ideas.md` intacto (I-010 y contador 5).

## 2. El Plan de rebajas
Hoy **no toca ningún escalón**.
| Escalón | Línea | Estado |
|---|---|---|
| S&P −10 % x3 | 703,46 | comprado el 20-nov; pasó a normal el 23-nov |
| Nasdaq −20 % x3 | 610,29 | tocó el 20-nov (*la terminal no lo muestra*). Pasa a normal con cierre ≥ **659,92**; hoy 658,15 → falta +0,27 % |
| S&P −15 % x3 | 664,38 | falta −9,4 % |
| Nasdaq −25 % x3 | 572,14 | falta −13,1 % |
| S&P −20 % x2 | 625,30 | falta −14,7 % |
| Nasdaq −30 % x2 | 534,00 | falta −18,9 % |
| Nasdaq −40 % / −50 % | 457,72 / 381,43 | sin tocar (x3 solo con VIX ≥ 40; hoy VIX 21,96) |
Si el QQQ cierra mañana por encima de 659,92, el paso a normal se actúa con ese cierre. Hay que mirarlo a mano.

## 3. Qué dice hoy la terminal
- **Pánico:** VIX 21,96, VIX/VIX3M 0,97. No hay pánico vivo ni agudo; «se fue» el 27-nov. Sin eventos nuevos hoy.
- **Dinero:** SALE DE TODO (entra 1 sector, salen 5), sin EMPUJE ni VENTA EXTREMA. Centinela LIQUIDEZ. Notas (solo contexto): SPY 3, QQQ 1, DIA 4, IWM 2, RSP 6.
- **Bono 10 años 4,92 %** (línea 4,5 %: a 42 pb; −7 pb en un mes), MOVE 94 (percentil 81). Dato a vigilar, no una bala.
- Máximos: SPY −6,2 %, QQQ −13,7 %, IWM −10,1 %, RSP −2,9 %.
Cosas que se pueden pasar por alto:
1. **Más cerca de la línea de paso a normal que el viernes** (QQQ +0,27 % frente a +1,4 %), y es justo lo que la terminal no calcula (ver el 🔴 de arriba).
2. **La señal de «NOCTURNO» y «GRADUADO» ha saltado en varios ETF a la vez** (EWY, EWZ, EEM, REMX; GRADUADO en EEM, XLC, DRAM, JETS): son mercados emergentes casi iguales, cuentan como una sola apuesta. Además, el «SE VA EL PÁNICO» no tiene escalón propio en el plan único.
3. Nada más fuera de lo normal.

## 4. Marcador (precios al día; n a 20 sesiones)
- GIRO↓ 33 casos, acierta 73 % (IC 56–85), exceso +7,8 pts (t 3,7). GIRO↑ 40 casos, 25 % (IC 14–40), exceso −6,3 (t −3,2). El control de azar del 27-nov dejó claro que es lo que hacían esos activos, no la señal propia. Sigue cerrada (I-001).
- SUELO (18 casos) y EARLY (15): en vigilancia, no son prueba; SUELO se re-mira a los 30 casos. Con ~15 señales alguna sale buena por azar.
- Resto con pocos casos: orientativo. Señales del plan (NIVEL, PÁNICO, BALA…): se miden a 20 sesiones desde ~22-dic.
- Cesta semanal: mejor que el SPY 5 de 13 semanas.

## 5. Investigación
Hoy es modo DIARIO: no he investigado. Cola: I-008 (bono de Pe) el viernes 4-dic.

## 6. Propuestas para Pe
1. **Arreglar el Nasdaq del Plan de rebajas** (`rotacion.py` ~24898). Lo desmentiría: que «Hoy» muestre filas del Nasdaq y avise del paso a normal.
2. **Ampliar el cable de señales** (`rotacion.py` 3031, `[-60:]`) antes del miércoles 2-dic.

## 7. Lo que necesito de Pe
- Subir el arreglo de `agente/preparar.py` (línea 237: `start=str(desde)` → `start=pd.Timestamp(desde).strftime("%Y-%m-%d")`) o decirme que no importa.
- Decidir lo del Nasdaq y lo del cable. No digo compra ni vende: la terminal marca y tú decides.
