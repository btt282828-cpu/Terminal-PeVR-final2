# Informe del compañero — 2026-12-21

## En una frase
Día tranquilo: el S&P sube un 0,6 % y **no salta ningún escalón del Plan de rebajas** (el siguiente, S&P −15 %, está un 9,2 % por debajo del precio de hoy).

## 1. ¿Funciona todo? (vigilante)
- 🟢 La terminal acabó bien, sin avisos nuevos. Ya no salen los avisos de datos atrasados de `^NDX`, `^RUT` y `^DJI`.
- 🔴 Sigue igual desde el 22-nov: el **Plan de rebajas no sigue al Nasdaq** (`rotacion.py` línea 24900, busca el QQQ donde no está). Hay un arreglo de 1 línea en `agente/parche_nasdaq_plan_rebajas.md`. Mientras no se aplique, el escalón del Nasdaq −25 % **no se avisaría solo**.
- 🟠 Siguen igual: el cable de señales guarda solo 60 fechas, y `preparar.py` (el script del marcador) vuelve roto cada mañana. Lo he arreglado para hoy y los números del punto 4 son los buenos.
- 🟠 Las velas de 1 minuto del fondeo: hoy no las he mirado; toca en la próxima sesión de fondeo.
- Avisos menores: la lista de pesos del Nasdaq es del 12-nov (la web oficial no respondió) y el dato de opciones de 15 fondos se descarta por poco fiable (el 18-dic eran 19). No afectan al plan.

## 2. El Plan de rebajas (se actúa con el cierre del día en que salta)
- **S&P −10 %** (703,46): comprado el 20-nov en x3 y pasado a normal el 23-nov.
- **S&P −15 %** (664,38): no tocado. Falta **−9,2 %**.
- **S&P −20 %** (625,30): no tocado. Falta −14,5 %.
- **Nasdaq −20 %:** tocó el 20-nov (cálculo mío; la terminal no lo lleva, ver punto 1).
- **Nasdaq −25 %** (572,14): no tocado. Falta **−15,6 %** (cálculo mío).
- **Con el cierre de hoy no hay nada que hacer.**

## 3. Qué dice hoy la terminal
- El S&P (SPY) está un 6,1 % por debajo de su máximo, el Nasdaq (QQQ) un 11,0 % y las empresas pequeñas (IWM) un 11,7 %. El miedo sigue bajando (VIX 17,0) y no hay pánico.
- El dinero entre sectores pasa de «sale de todo» a **mixto** (3 sectores con dinero entrando, 3 saliendo). El Centinela (el reloj de «el mercado vuelve o se va») sigue en REENTRADA.
- Las notas de los índices suben (SPY 6, QQQ 7, RSP 7). Son contexto, no una señal.
- Bono a 10 años 5,01 % (tu línea es 4,5 %) y MOVE 86,9 (nervios en los bonos, sin tensión). Dato a vigilar, no una bala.
- «Caída en curso»: suelo en unas 5 de cada 10, según la estimación de la propia terminal. El 30 % de «recesión» sigue inflado por el fallo conocido (mide hasta fin de 2027).

**Lo que se te puede pasar:**
1. **China por internet (KWEB) da señales opuestas el mismo día:** tres al alza (SUELO, 0/3, NOCTURNO) y una de giro a la baja. No la leas en ninguna dirección.
2. **Dos caídas distintas para el S&P:** «Hoy» marca −6,1 % y el plan cuenta desde 781,62, lo que da −6,4 %. Según mi cálculo, la diferencia es el dividendo del 18-dic, que un dato descuenta y el otro no. Es poco (unos 2 dólares en el nivel −15 %). Para el plan mira los niveles en precio (664,38).
3. **Han pasado 20 días de mercado desde el 20-nov** (día del S&P −10 %): desde aquel cierre, el S&P +6,0 % y el Nasdaq +11,4 %. Es **un solo caso**: no demuestra nada.

## 4. Marcador (qué señales van funcionando con datos nuevos)
- **GIRO↓** (avisa de giro a la baja): el marcador la pinta hoy «prometedora» (acierta 77 %, 39 casos medidos) y a **GIRO↑** «al revés» (acierta 20 %, 40 casos). **No te fíes:** el viernes resté lo que hacían esos mismos fondos sin señal y la ventaja desaparecía en las dos.
- **SUELO:** 23 casos medidos; todavía pocos. La miro otra vez cuando llegue a 30.
- Las señales de compra en la caída siguen con 0 o 1 caso: nada que concluir.
- **Cesta semanal:** sin cambios, mejor que el S&P 6 semanas de 16.

## 5. Investigación
Hoy no toca (es repaso). Viernes 25-dic: I-012, qué dio en la historia el escalón «S&P −10 % en x3».

## 6. Propuestas para Pe
1. **Aplicar el arreglo del Nasdaq** (`agente/parche_nasdaq_plan_rebajas.md`). **Por qué:** sin él la terminal no te avisa de los escalones del Nasdaq. **Lo desmentiría:** que tras aplicarlo `plan_rebajas_estado.json` siga sin «QQQ».

## 7. Lo que necesito de Pe
- Mirar en MT5 qué hizo el robot desde el 14-dic (lo que abrió, lo que cerró y el saldo de la demo). El viernes mi proveedor de datos no tenía nada después del 11-dic.
