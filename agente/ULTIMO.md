# Informe del compañero — 2026-12-08 (martes, modo FONDEO)
## En una frase
Martes de rebote suave: el S&P queda a −7,3 % de su máximo y el Nasdaq a −14,8 %. No salta nada del Plan de rebajas (lo más cercano, S&P −15 % en 664,38, está a −8,3 %). En fondeo, la sombra está en −1,09 % y sin nada abierto; hoy he probado el «tope de operaciones abiertas» y **no sirve** para ir más rápido.

## 1. ¿Funciona todo? (vigilante)
- 🟢 Todo grabado y al día; la terminal terminó con éxito.
- 🔴 **Sigue (15.º informe, desde el 20-nov): el Plan de rebajas no calcula el Nasdaq.** `plan_rebajas_estado.json` solo trae el S&P. Causa: `rotacion.py` línea 24900, `d = (daily or {}).get(sym)` (el QQQ no está en `daily`; arreglo: usar `OPER_QQQ["d"]`, como en 20779 y 23052). La terminal no enseña los escalones del Nasdaq ni avisará del −25 % (572,14).
- 🟠 **Cable de señales:** sigue con 60 fechas (`rotacion.py` 3031, `[-60:]`), empieza el 19-ago y sigue sin la fecha del 1-dic.
- 🟠 **`preparar.py`:** la máquina volvió a deshacer mi arreglo (línea 237, 18.º día); lo parcheé y re-ejecuté, así que el marcador de abajo lleva precios al día (el que traía el resumen venía congelado).
- Pequeño: la fila «MOVE» del marcador mide una acción de 3 $ (Movano), no el índice de bonos: ignórala.

## 2. El Plan de rebajas
| Escalón | Línea | Estado |
|---|---|---|
| S&P −10 % x3 | 703,46 | comprado el 20-nov; a normal el 23-nov |
| Nasdaq −20 % x3 | 610,29 | tocó el 20-nov; a normal con el cierre del 1-dic (informado entonces) |
| S&P −15 % x3 | 664,38 | falta −8,3 % |
| Nasdaq −25 % x3 | 572,14 | QQQ ≈ 650: falta ≈ −12 % (calculado a mano) |
| S&P −20 % x2 | 625,30 | falta −13,7 % |
| Nasdaq −30 % x2 | 534,00 | falta ≈ −18 % |
| Nasdaq −40 % / −50 % | 457,72 / 381,43 | sin tocar (VIX 21,8, lejos de 40) |
Hoy no toca nada: ni compra, ni paso a normal, ni máximo.

## 3. Qué dice hoy la terminal
- **Pánico:** VIX 21,8; VIX/VIX3M 0,957 (el pánico empieza en 1,10). Sin pánico vivo ni agudo, sin eventos. Último «se va el pánico»: 27-nov.
- **Máximos:** SPY −7,3 %, QQQ −14,8 %, IWM −11,1 %, DIA −6,8 %, RSP −2,9 %, MAGS −13,0 %. Ayer eran −7,7 / −15,6: rebote de un día.
- **Dinero:** SALE DE TODO (0 sectores entran, 4 salen); sin EMPUJE ni VENTA EXTREMA. Centinela LIQUIDEZ. Notas (solo contexto): SPY 2, QQQ 3, DIA 5, IWM 2, RSP 6.
- **Bono a 10 años: 5,00 %** (a 50 pb de tu línea de 4,5 %; +14,5 pb en un mes). MOVE 93,5 (percentil 79). Dato a vigilar, no una bala.
- **Lo que se puede pasar por alto:** (1) la caída de fondeo del Nasdaq y del S&P cerró ayer sus dos operaciones y **puede reabrir esta semana** (ver apartado 5b). (2) El «suelo 72 %» de «Caída en curso» sigue apoyado en solo 10 caídas (I-010, se mira el viernes 11-dic). Nada más fuera de lo normal.

## 4. Marcador (precios al día; sin investigar)
- GIRO↓: 43 casos a 20 sesiones, acierta 7 de cada 10 (IC 57–83). GIRO↑: 41 casos, 2 de cada 10 (IC 14–39): va al revés. Con el control de azar del 4-dic las dos quedaban en cero (I-001, cerrada): no es señal propia.
- CLÍMAX 36 y CAPITUL 31 casos: sin ventaja frente al SPY. SUELO 22 casos (se mira a 30, ~4-ene), EARLY 15, 0/3 25: solo orientativo.
- NIVEL / PÁNICO / BALA / SE VA EL PÁNICO: 0-3 casos medidos; no dicen nada hasta ~22-dic.
- Cesta semanal: mejor que el SPY 5 de 14 semanas.

## 5. Investigación
No toca (modo FONDEO).

## 5b. Fondeo
**Reto en la sombra (desde 9-nov, plan entero, 1 %, caídas a medio riesgo):** saldo −1,09 %, peor momento −1,57 %, objetivo +10 %. **Nada abierto.** Operaciones nuevas: 11 en total. Ayer cerraron las dos caídas que llevaban abiertas desde el 26-nov (por tiempo, 10 días): Nasdaq +0,78 R y S&P +0,20 R (a medio peso). La última pérdida entera fue EUR/JPY el 1-dic (−1,11 R).
**Vigilancia de la caída (F-021):** Nasdaq, R medio de las 20 últimas −0,07 (histórico +0,12); S&P +0,09 (histórico +0,10). **Sin ⚠️:** dentro de lo normal. Desde que empezó la sombra: Nasdaq 2 operaciones −0,12 R, S&P 2 operaciones −0,41 R (muy pocas para concluir).
**Ojo a la reentrada:** al cierre de los datos de ayer, el Nasdaq estaba −7,1 % y el S&P −5,4 % de su máximo de 20 días. La caída solo recompra cuando ese máximo cambia; el máximo de mediados de noviembre sale de la ventana en los próximos días, así que puede entrar en cualquier momento. Si el robot abre algo, es lo esperado, no un fallo.

**Ideas nuevas de hoy (apuntadas antes de probar):**
- F-040 (gestión): subir el peso tras 3 pérdidas seguidas (lo contrario de F-033, desde la pista F-036).
- F-041 (señal): la vela de señal que cierra «fea» (en el 30 % bajo) pesa más.
- F-042 (caída): peso de la caída según el miedo (VIX/VIX3M ≥ 1,0 → ×1,5; pista F-026).

**Elegida y probada: F-038, tope de operaciones abiertas a la vez** (ya apuntada el 4-dic). **DESCARTADA.** Con 2+ abiertas a la vez entran 550 de 1.800 operaciones, y esas **no rinden peor** (R −0,04 / +0,11 / +0,25 por tramos, frente a +0,04 / +0,09 / +0,22). Recortarlas a medio peso: en The5ers (riesgo colchón) el «≤ 3 meses» baja de 26/31/64 % a 21/26/58 % y la quema no baja (52→48, 24→26, 0→0); recortar las mismas operaciones **al azar** da casi igual, así que no es señal. Lo único que mejora es el peor día (−3,65 % → −2,60 %) y la quema en FTMO (2016-22: 23 → 0 %), pero con mediana de 10 a 14 meses. Es menos riesgo, no un reto más rápido. Contador de ideas probadas: 19. Detalle: `agente/fondeo/estudios/F-038.md`.

## 6. Propuestas para Pe
1. **Arreglar el Nasdaq del Plan de rebajas** (`rotacion.py` 24900). Lo desmentiría: que «Hoy» enseñe filas del Nasdaq y avise al tocar un escalón.
2. **Ampliar el cable de 60 fechas** (`rotacion.py` 3031). Lo desmentiría: el cable conserva más de 60 fechas tras una ejecución.

## 7. Lo que necesito de Pe
- Subir el arreglo de `agente/preparar.py` (línea 237: `start=str(desde)` → `start=pd.Timestamp(desde).strftime("%Y-%m-%d")`) o decirme que no importa.
- Si algún día eliges FTMO (quema al −3 % en el día), dímelo: el tope de abiertas bajaría el peor día, pero con The5ers no merece la pena.
