# Informe del compañero — 2026-12-09 (miércoles, modo DIARIO)
## En una frase
Otro día tranquilo y de rebote suave: el S&P está a −7,3 % de su máximo y el Nasdaq a −14,3 %. No salta nada del Plan de rebajas (lo más cercano, S&P −15 % en 664,38, queda a −8,3 %). El bono a 10 años baja a 4,94 %.

## 1. ¿Funciona todo? (vigilante)
- 🟢 La terminal terminó con éxito y todo está grabado y al día; el vigilante no marca nada nuevo.
- 🔴 **Sigue (16.º informe, desde el 20-nov): el Plan de rebajas no calcula el Nasdaq.** `plan_rebajas_estado.json` solo trae el S&P. Causa: `rotacion.py` línea 24900, `d = (daily or {}).get(sym)` (el QQQ no está en `daily`; arreglo: usar `OPER_QQQ["d"]`, como en 20779 y 23052). La terminal no enseña los escalones del Nasdaq ni avisará del −25 % (572,14).
- 🟠 **Cable de señales:** sigue con solo 60 fechas (`rotacion.py` 3031, `[-60:]`); hoy empieza el 20-ago y sigue sin la fecha del 1-dic.
- 🟠 **`preparar.py`:** la máquina volvió a deshacer mi arreglo (línea 237, 19.º día). Lo parcheé y re-ejecuté, así que el marcador de abajo lleva precios al día.
- Pequeño: la fila «MOVE» del marcador mide una acción de 3 $ (Movano), no el índice de bonos: ignórala.

## 2. El Plan de rebajas
| Escalón | Línea | Estado |
|---|---|---|
| S&P −10 % x3 | 703,46 | comprado el 20-nov; a normal el 23-nov |
| Nasdaq −20 % x3 | 610,29 | tocó el 20-nov; a normal con el cierre del 1-dic (informado entonces) |
| S&P −15 % x3 | 664,38 | falta −8,3 % |
| Nasdaq −25 % x3 | 572,14 | QQQ a −14,3 % del máximo: falta ≈ −11 % (cálculo a mano) |
| S&P −20 % x2 | 625,30 | falta −13,7 % |
| Nasdaq −30 % x2 | 534,00 | falta ≈ −17 % |
| Nasdaq −40 % / −50 % | 457,72 / 381,43 | sin tocar (VIX 20,7, lejos de 40) |
Hoy no toca nada: ni compra, ni paso a normal, ni máximo.

## 3. Qué dice hoy la terminal
- **Pánico:** VIX 20,7; VIX/VIX3M 0,939 (el pánico empieza en 1,10). Sin pánico vivo ni agudo, sin eventos. Último «se va el pánico»: 27-nov.
- **Máximos:** SPY −7,3 %, QQQ −14,3 %, IWM −10,5 %, DIA −6,8 %, RSP −2,7 %, MAGS −14,3 %. Ayer: −7,3 / −14,8: poco cambio.
- **Dinero:** SALE DE TODO (0 sectores entran, 4 salen); sin EMPUJE ni VENTA EXTREMA. Centinela LIQUIDEZ. Notas (solo contexto): SPY 2, QQQ 4, DIA 5, IWM 3, RSP 5.
- **Bono a 10 años: 4,94 %** (a 44 pb de tu línea de 4,5 %; +7 pb en un mes; ayer 5,00 %). MOVE 88,7 (percentil 75, baja desde 93,5). Dato a vigilar, no una bala. La pista I-008 pide una bajada de 40 pb en 21 sesiones: hoy +7, lejos.
- **Lo que se puede pasar por alto:**
  1. **Las tres señales «de suelo» se están apagando.** Hoy salieron SUELO, EARLY y 0/3 sobre los mismos chips (SOXX, SMH, XLK): cuentan como un solo rebote. Y con precios al día, su ventaja frente al SPY ha pasado de t ≈ 2,6 / 2,3 / 2,2 (4-dic) a t ≈ 0,7 / −1,3 / 0,1. Era justo lo previsto: venían de un único rebote (el del 20-nov). No les des peso.
  2. **Hoy sale otro bloque de GIRO↑ (ASML, SNDK, LRCX).** GIRO↑ va al revés de lo que dice (acierta 2 de cada 10 a 20 sesiones). Es un dato de contexto, no una señal.
  3. El «suelo 72 %» de «Caída en curso» sigue apoyado en solo 10 caídas (I-010; se calcula el viernes 11-dic).

## 4. Marcador (precios al día; sin investigar)
- GIRO↓: 42 casos a 20 sesiones, acierta 7 de cada 10 (IC 59–85). GIRO↑: 41 casos, 2 de cada 10 (IC 14–39): va al revés. Con el control de azar del 4-dic las dos quedaban en cero (I-001, cerrada): no es señal propia.
- CLÍMAX 36 y CAPITUL 31 casos: sin ventaja frente al SPY. SUELO 21 casos (se mira a 30, ~4-ene), EARLY 15, 0/3 24: solo orientativo, y hoy con el exceso casi en cero.
- FLOW 17 casos, 76 % de acierto (IC 53–90): orientativo.
- NIVEL / PÁNICO / BALA / SE VA EL PÁNICO: 0-3 casos medidos; no dicen nada hasta ~22-dic.
- Cesta semanal: mejor que el SPY 5 de 14 semanas.

## 5. Investigación
No toca (modo DIARIO).

## 6. Propuestas para Pe
1. **Arreglar el Nasdaq del Plan de rebajas** (`rotacion.py` 24900). Lo desmentiría: que «Hoy» enseñe filas del Nasdaq y avise al tocar un escalón.
2. **Ampliar el cable de 60 fechas** (`rotacion.py` 3031). Lo desmentiría: el cable conserva más de 60 fechas tras una ejecución.

## 7. Lo que necesito de Pe
- Subir el arreglo de `agente/preparar.py` (línea 237: `start=str(desde)` → `start=pd.Timestamp(desde).strftime("%Y-%m-%d")`) o decirme que no importa.
