# Informe del compañero — 2026-12-10 (jueves, modo FONDEO)

## En una frase
Día duro: el S&P cayó un 2,9 % y cierra justo en su −10 % (703,50; el escalón de −10 % ya se compró el 20-nov, no repite); el Nasdaq cae un 3,2 % y queda en −17,1 %. Nada nuevo que actuar hoy. Aviso de fondeo: la sombra no ve la caída de la tarde y probablemente hay una operación perdida y dos abiertas que enseña como «cerradas».

## 1. ¿Funciona todo? (vigilante)
- 🟢 Todo grabado y sin avisos nuevos (la terminal acabó bien, todos los archivos con fecha 10-dic).
- Sigue igual desde el 22-nov, 🔴 conocido: el Plan de rebajas no sigue al Nasdaq (`rotacion.py` línea 24900: `daily.get(sym)` no trae el QQQ), 17.º informe. Hoy importa más porque el QQQ está a −3,5 % de su línea de −20 % (610,29) y a −9,6 % de la de −25 % (572,14): si llega, la terminal no avisará sola.
- El marcador salía congelado otra vez (`preparar.py` línea 237, 20.º día): lo he parcheado y re-ejecutado. Ya sale con precios al día.

## 2. El Plan de rebajas (una línea por escalón)
- S&P −10 % (703,46): comprado el 20-nov en x3, pasado a normal el 23-nov. Hoy el SPY cierra en 703,50 (−9,99 %): roza la línea pero **cada escalón cuenta una vez por caída**, no hay compra nueva.
- S&P −15 % (664,38): falta −5,6 %. S&P −20 % (625,30): falta −11,1 %.
- Nasdaq (QQQ 632,60, −17,1 %): −20 % tocó el 20-nov (QQQ 608,45) y el paso a normal el 1-dic; −25 % (572,14) falta −9,6 %; −30 % (534,00) falta −15,6 %. Datos míos, porque la terminal no los lleva (ver punto 1).
- Nada que actuar con el cierre de hoy.

## 3. Qué dice hoy la terminal
- SPY −10,0 %, QQQ −17,1 %, IWM −13,2 %, DIA −9,7 %, RSP −5,3 % (las pequeñas aguantan mejor). VIX 26,23 (ayer 20,73; +27 %), VIX/VIX3M 1,015.
- **Sin pánico:** ni agudo ni vivo (el vivo empieza con VIX/VIX3M ≥ 1,10). Que no haya pánico no significa que la caída esté acabada.
- Dinero SALE DE TODO (6 sectores sacando; la VENTA EXTREMA pide 7-8). Centinela LIQUIDEZ. Notas de los índices: BAJA en todos (solo contexto; la nota va al revés de lo que se creía).
- Bono a 10 años 4,929 % (−5,4 pb en un mes; la línea de Pe, 4,5 %, queda a 43 pb). MOVE 86,1. Dato a vigilar, no una bala.
- Cosas que se le pueden pasar: (1) hoy es el primer día desde el 20-nov con el SPY otra vez en −10 %; el mínimo de la caída (689,81) está solo a −1,9 %. (2) La caída se aceleró en un día sin que el miedo explotara (ratio 1,015, no 1,16 como el 20-nov). (3) Mañana viernes toca I-010 (tabla del miedo de «Caída en curso»).

## 4. Marcador (qué señales van funcionando con datos nuevos)
- Con ≥ 30 casos: GIRO↓ acierta 73 % (IC 58-84), GIRO↑ 24 % (IC 14-39), CLÍMAX 67 %. Pero ya se vio (I-001) que el exceso sobre el azar no es propio de la señal. SUELO/EARLY/0/3: un solo rebote, siguen en observación. El resto, orientativo.
- Cesta semanal: mejor que el SPY 5 de 14 semanas.

## 5b. Fondeo
**Reto en la sombra (desde 9-nov, plan entero 1 %, caídas a medio riesgo):** el archivo dice saldo −2,22 % (peor −2,57 %), «nada abierto». **Eso no es cierto**: los minutos de OANDA acaban el 10-dic a las 14:03-14:30 UTC (antes de la caída de la tarde) y el simulador corta ahí las operaciones y las da por cerradas. Lo que hay de verdad:
- Nasdaq, mínimo + Flujo (entró 10-dic 04:00 Madrid a 26.576, stop ≈ 26.192): al cierre el Nasdaq estaba ≈ 26.090 (estimado con el QQQ) → casi seguro **parada, ≈ −1 R**.
- Caída Nasdaq (entró 26-nov 00:01 Madrid a 25.978): ya cobró la mitad a +1 R; la otra mitad está a breakeven en ≈ 25.967; con el cierre estimado ≈ 26.090 **sigue viva por muy poco**. Cumple sus 10 días hoy.
- Caída S&P (entró 26-nov a 7.178): no llegó al +1 R (máximo 7.429 de 7.437); al cierre estimado ≈ 7.060 (−1,6 %), **abierta, ≈ −0,45 R**; cumple sus 10 días hoy.
- Mi estimación del saldo real: ≈ −3,5 % (el archivo dice −2,2 %). Lejos del aviso de −6 %. No tres stops el mismo día. Cálculo aproximado, no un dato.
- Vigilancia de la caída (F-021): Nasdaq R de las 20 últimas −0,08, S&P +0,08: dentro de lo normal, sin ⚠️. Con el cierre real saldrá algo peor.
- Aviso técnico: el mismo fallo (operaciones cortadas por el final de los datos y dadas por cerradas) probablemente afectó a mis informes del 8-dic («las dos caídas cerraron por 10 días»). `agente/herramientas/fondeo.py`, función `sombra` (~línea 362): `abierta = fin_t > ahora − 1 h` debería compararse con el último minuto descargado. No puedo cambiarlo yo.

**Tres ideas nuevas (apuntadas antes de probar):** F-043 cerrar el día al ganar +1,5 % (gestión, FTMO); F-044 volumen de la vela de señal (¿capitulación?); F-045 dos retos a la vez.
**Probadas hoy:**
- **F-045 (elegida) DESCARTADA.** Dos cuentas (The5ers colchón + FTMO al 1 % / 1,25 % o The5ers al 2 %): «pasa en ≤ 3 meses» sube 0 a 3 puntos (31→32 y 64→67 con The5ers al 2 %). Solo funciona como seguro (en 2016-22 las dos queman 5-12 % frente a 24 %) pagando 2 cuotas. No acelera.
- **F-042 DESCARTADA como mejora del reto.** La caída rinde más cuando VIX/VIX3M ≥ 1 (Nasdaq +0,66 / +0,26 / +0,52 R; S&P +0,22 / +0,28 / +0,44 en aprender / comprobar / caja; solo 5-21 operaciones por trozo → orientativo), pero darle más peso no mueve la tabla de retos más que el azar. Hoy el ratio es 1,015.
Contador de fondeo: 21 ideas probadas; una que salga bien por los pelos no significa nada.

## 6. Propuestas para Pe
1. Arreglar el Nasdaq del Plan de rebajas (`rotacion.py` 24900, usar `OPER_QQQ["d"]`): con el QQQ a −3,5 % del −20 % y a −9,6 % del −25 %, lo necesitas ya. Qué lo desmentiría: que ya lleves el Nasdaq a mano con las líneas de arriba.
2. En el robot real/sombra, mirar el cierre de hoy en el gráfico antes de dar por buena la cifra de la sombra (punto 5b). Lo desmentiría: ver en tu gráfico que el stop del Nasdaq no saltó.

## 7. Lo que necesito de Pe
- Decir si arreglo (o dejas arreglar) el Nasdaq del plan y el cable de 60 fechas; sin respuesta desde el 22-nov y el 13-nov.
- Subir el parche de `preparar.py` (20 días ya).
