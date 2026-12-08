# Informe del compañero — 2026-12-07 (lunes, modo DIARIO)
## En una frase
Lunes de bajada moderada (S&P −1,0 %, Nasdaq −1,6 %): el S&P está a −7,7 % de su máximo y el Nasdaq a −15,6 %. No salta nada del Plan de rebajas; lo más cercano sigue siendo S&P −15 % en 664,38 (falta −7,9 %). El bono a 10 años sube a 5,00 %, muy lejos de tu línea del 4,5 %.

## 1. ¿Funciona todo? (vigilante)
- 🟢 Todos los archivos están al día (último dato 7-dic, 0 sesiones de retraso). La terminal terminó con éxito.
- 🟠 Aviso nuevo e inocuo: el build de opciones corrió a las 02:47 de Nueva York con el volumen de opciones parcial. El put/call de volumen de hoy es provisional; vale más el de posiciones abiertas (PCR-OI). Es un dato de contexto, no afecta al plan.
- 🔴 **Sigue (14.º informe, desde el 20-nov): el Plan de rebajas no calcula el Nasdaq.** `plan_rebajas_estado.json` solo trae el S&P. Causa: `rotacion.py` línea 24900, `d = (daily or {}).get(sym)` (el QQQ no está en `daily`; arreglo: usar `OPER_QQQ["d"]`, como las líneas 20779 y 23052). Consecuencia: la terminal no enseña los escalones del Nasdaq ni avisará del −25 % (572,14). Calculado a mano hoy: QQQ ≈ 644, le faltan −11,2 % para ese escalón.
- 🟠 **Cable de señales:** sigue con 60 fechas (`rotacion.py` 3031, `[-60:]`) y sin la fecha 1-dic. Mañana la ejecución borra el 18-ago.
- 🟠 **`preparar.py`:** la máquina volvió a deshacer mi arreglo (línea 237, 17.º día); lo parcheé otra vez y el marcador de abajo ya lleva precios al día (el que traía el resumen venía congelado).
- Pequeño: la fila «MOVE» del marcador mide contra una acción de 3 $ (Movano), no el índice de bonos: ignórala.

## 2. El Plan de rebajas
| Escalón | Línea | Estado |
|---|---|---|
| S&P −10 % x3 | 703,46 | comprado el 20-nov; a normal el 23-nov |
| Nasdaq −20 % x3 | 610,29 | tocó el 20-nov; a normal con el cierre del 1-dic (informado entonces) |
| S&P −15 % x3 | 664,38 | SPY ≈ 721,1: falta −7,9 % |
| Nasdaq −25 % x3 | 572,14 | QQQ ≈ 644,2: falta −11,2 % |
| S&P −20 % x2 | 625,30 | falta −13,3 % |
| Nasdaq −30 % x2 | 534,00 | falta −17,1 % |
| Nasdaq −40 % / −50 % | 457,72 / 381,43 | sin tocar (VIX 23,3, lejos de 40) |
Hoy no toca nada: ni compra, ni paso a normal, ni máximo.

## 3. Qué dice hoy la terminal
- **Pánico:** VIX 23,3 (el viernes 21,7). VIX/VIX3M 0,977 (el viernes 0,961); el pánico empieza en 1,10. Sin pánico vivo ni agudo, sin eventos. Último «se va el pánico»: 27-nov.
- **Máximos:** SPY −7,7 %, QQQ −15,6 %, IWM −10,8 %, DIA −7,3 %, RSP −2,9 %, MAGS −13,7 %.
- **Dinero:** SALE DE TODO (1 sector entra, 4 salen); sin EMPUJE ni VENTA EXTREMA (esa pide 7-8 de 8). Centinela LIQUIDEZ. Notas (solo contexto): SPY 3, QQQ 4, DIA 4, IWM 3, RSP 7.
- **Bono a 10 años: 5,00 %** (a 50 pb de tu línea de 4,5 %; +16,7 pb en un mes). MOVE 94 (percentil 80, algo más tenso que el viernes). Dato a vigilar, no una bala. La pista de I-008 (bajada ≥ 40 pb en 21 sesiones) no está activa.

Cosas que se pueden pasar por alto:
1. **Es el segundo día seguido de bajada y el máximo se aleja:** del −6,8 % del jueves-viernes al −7,7 % de hoy. El rebote del 3-dic (SPY 739, −5,4 %) ya se ha devuelto entero. Aún faltan 7,9 puntos para la siguiente compra del plan.
2. **El miedo sube poco a poco, sin explotar:** VIX/VIX3M 0,91 → 0,96 → 0,98 en tres sesiones. Si cruza 1,10, el detector lo marcará solo; lo de hoy no es pánico.
3. **«Suelo 72 %» de «Caída en curso»** sigue descansando en 10 caídas (I-010, el viernes 11-dic). Con el S&P cayendo otra vez, no lo leas como «el suelo ya está».

## 4. Marcador (precios al día; sin investigar)
- GIRO↓: 41 casos a 20 sesiones, acierta 7 de cada 10 (IC 56–82). GIRO↑: 41 casos, 2 de cada 10 (IC 14–39): va al revés. Con el control de azar del 4-dic las dos quedaban en cero (I-001, cerrada): no es señal propia.
- CLÍMAX 35 casos, sin ventaja. CAPITUL 31, sin ventaja. SUELO 21 casos (se mira a 30, ~4-ene), EARLY 16 y 0/3 25: solo orientativo.
- NIVEL / PÁNICO / BALA / SE VA EL PÁNICO: 0-3 casos medidos; no dicen nada hasta ~22-dic.
- Cesta semanal: mejor que el SPY 5 de 14 semanas (−0,68 % de media frente a −0,42 % del SPY).

## 5. Investigación
No toca (modo DIARIO).

## 6. Propuestas para Pe
1. **Arreglar el Nasdaq del Plan de rebajas** (`rotacion.py` 24900, igual que 20779/23052). Lo desmentiría: que «Hoy» enseñe filas del Nasdaq y avise al tocar un escalón.
2. **Ampliar el cable de 60 fechas** (`rotacion.py` 3031). Lo desmentiría: el cable conserva más de 60 fechas tras una ejecución.

## 7. Lo que necesito de Pe
- Subir el arreglo de `agente/preparar.py` (línea 237: `start=str(desde)` → `start=pd.Timestamp(desde).strftime("%Y-%m-%d")`) o decirme que no importa.
- Mañana martes toca fondeo: revisaré si la caída reabre (el máximo de 20 días del QQQ sale de la ventana en torno al 10-dic).
