# Informe del compañero — 2026-12-18 (viernes, modo SEMANAL)

## En una frase
El S&P sube otro 1,1 % y queda a **−7,0 %** de su máximo (el martes estaba a −11,9 %); **no salta ningún escalón del Plan de rebajas**. Esta semana: la idea I-011 queda descartada (volver al suelo del 20-nov no dice si el suelo aguanta) y he encontrado por qué el robot va a ciegas: **el proveedor externo de las velas de 1 minuto lleva 7 días sin actualizar**; no es tu MT5.

## 1. ¿Funciona todo? (vigilante)
- 🟢 La terminal acabó bien. Sin `log_fallo`. El vigilante no marca nada nuevo (los 16 archivos de seguimiento, al día: 0 sesiones de retraso; solo los datos semanales del CBOE y el histórico `universo` van atrasados, y ya se sabía).
- 🟠 **Nuevo, pequeño:** en `track_record.json` (la cesta semanal) el QQQ de hoy está guardado con el cierre de ayer (667,4 en vez de 677,8). Los demás precios de esa tabla sí son de hoy. No afecta a la cesta (no lleva QQQ y se compara con el SPY, que está bien) ni al plan (el detector usa el QQQ bueno: −11,15 %). Lo comprobé con las barras de 1 hora de Yahoo.
- 🔴 Sigue igual desde el 22-nov: el Plan de rebajas **no sigue al Nasdaq** (`rotacion.py` línea 24900; parche de 1 línea en `agente/parche_nasdaq_plan_rebajas.md`). `plan_rebajas_estado.json` solo trae el S&P.
- 🟠 Sigue igual: el cable guarda solo 60 fechas (línea 3031) y `preparar.py` vuelve roto cada mañana (25.º día seguido; lo he parcheado y re-ejecutado: el marcador de abajo es el bueno).
- 🟠 **Causa encontrada** de las velas de 1 minuto paradas (ver 5b): la fuente externa acaba el **vie 11-dic 21:59 (hora UTC)** en los tres activos del robot (S&P, Nasdaq, EUR/JPY). Es de ellos, no de tu MT5.
- Avisos inocuos de siempre (`^NDX`, `^RUT`, `^DJI` «escala incompatible», VUG rehecho con barras de 1 hora, put/call, IV, pesos del QQQ): los índices que importan (SPY −6,95 %, QQQ −11,15 %) coinciden con las barras de 1 hora de Yahoo. Los datos del CBOE (VIX, etc.) se refrescan una vez por semana: el último es del 15-dic, es normal.

## 2. El Plan de rebajas (una línea por escalón)
- S&P −10 % (703,46): comprado el 20-nov en x3, pasado a normal el 23-nov. Cuenta una vez por caída.
- S&P −15 % (664,38): falta **−8,7 %**. S&P −20 % (625,30): falta −14,0 %.
- Nasdaq (QQQ 677,8, −11,2 % de su máximo): el −20 % tocó el 20-nov. El siguiente, −25 % (572,14), está a **−15,6 %**. **Cálculo mío** (la terminal no lo lleva).
- **Nada que actuar con el cierre de hoy.** Lo que pasó esta semana: el martes 15-dic el S&P cerró en 688,57, un 0,18 % por debajo del cierre del 20-nov (689,81), y se quedó lejos del −15 %. Desde ahí ha subido +5,6 % en tres sesiones.

## 3. Qué dice hoy la terminal
- Respecto a máximos: SPY −6,95 %, QQQ −11,15 %, DIA −8,99 %, IWM −12,0 %, RSP −4,09 %, MAGS −11,2 %. VIX 17,4 (ayer 20,4); VIX/VIX3M 0,857: **sin pánico**. Dinero: «SALE DE TODO» (5 de 8 sectores sacando dinero, 2 entrando). Centinela REENTRADA (ayer LIQUIDEZ). Notas de los índices: SPY 5, QQQ 6, DIA 2, IWM 2, RSP 5 (solo contexto, nunca una orden).
- Bono a 10 años 4,979 % (la línea de Pe, 4,5 %, a 48 puntos básicos; −9 en un mes). MOVE 87 (percentil 73). Dato a vigilar, no una bala.
- «Caída en curso»: suelo 51 % (ciclo 50, miedo 52): algo más de 5 de cada 10, estimación de la propia terminal, no un dato probado. Recesión 32 %, modo VIGILANCIA: **es el mismo artefacto del 17-dic** (la terminal mide ahora la pregunta de Polymarket «recesión antes de fin de 2027»), no ha subido el miedo real. Sigue sin cambiarse.
- **Lo que se le puede pasar a Pe:**
  1. **El rebote llega con el dinero todavía saliendo.** Desde el martes (VIX 25,4) el VIX cae a 17,4 y el S&P sube +5,6 %, pero 5 de 8 sectores siguen sacando dinero. Un día no concluye nada; solo que hoy no hay «dinero entrando» que acompañe la subida.
  2. **La media de las 500 empresas aguanta mejor que las grandes tecnológicas y las pequeñas:** RSP (las 500 a partes iguales) está a −4,1 %, mientras IWM (pequeñas) sigue a −12,0 % y QQQ a −11,2 %. Contexto, sin consecuencia para el plan.
  3. **Dos sitios que no coinciden en el QQQ** (la cesta guarda el de ayer; ver 1). Pequeño y sin efecto, pero lo dejo anotado.

## 4. Marcador (qué señales van funcionando con datos nuevos)
Precios al día (con el arreglo de `preparar.py`). Con menos de 30 casos, solo orientativo; hay unas 15 señales, alguna parecerá buena por azar.
- **GIRO↓**: 55 episodios, 38 medidos a 20 sesiones, acierta 82 % (IC 67–91), t 3,9 frente al SPY. **GIRO↑**: 54 episodios, 40 medidos, acierta 20 %, t −3,4 («va al revés»). **Pero** con el control de azar (restar lo que esos mismos activos hacían sin señal en el mismo periodo): GIRO↓ −0,9 pts (t −0,6) y GIRO↑ +0,3 (t 0,2). Sin señal propia: es el movimiento de los mismos activos (semis, plata, oro, cripto) en este trimestre.
- **SUELO**: neto +1,95 pts (t 2,5 por casos y 1,9 por fechas; 23 casos de 16 fechas). Es lo único que sale algo, pero con ~10 señales mirándose a la vez no llega. Volver a mirar a 30 casos (~4-ene). Hoy han saltado otra vez SUELO, EARLY, 0/3 y GRADUADO en semis y plata (el mismo tipo de «suelo» de rebote).
- EARLY +1,6 (t 1,3), 0/3 +1,6 (t 1,2), CAPITUL +1,5 (t 1,4), FLOW +1,5 (t 1,3), CLÍMAX −0,8, GRADUADO 0,0, NOCTURNO +0,9: nada.
- **Señales del plan del 20-nov** (NIVEL, PÁNICO, BALA 2 y 3): 1-3 casos, a 20 sesiones desde ~22-dic. BALA 1 (9-nov): −3,4 % a 20 sesiones, un solo caso: nada que concluir.
- **Cesta semanal:** la de la semana pasada (XBI, INDA, CIBR, JETS) subió +1,5 % frente al SPY +3,1 %: peor. Acumulado: mejor que el SPY 6 de 16 semanas (IC 19–61 %): sin conclusión. Cesta nueva (W51): XLC, CIBR, XBI, XLY, INDA, XLU, XRT.

## 5. Investigación (viernes): I-011 — DESCARTADA
**Pregunta:** tras un primer suelo del −10 % y un rebote de +6 %, cuando el S&P vuelve a ≤ 3 % de ese suelo, ¿el suelo se pierde? (Es justo lo que pasó el 10-dic.) Reglas fijadas el 11-dic, sin tocarlas. S&P 1927-2022, 45 caídas de −10 %; caja 2023+ sin abrir. Estudio en `agente/estudios/i011.py` y `.md`.
- **29 casos de «suelo, rebote, vuelta».** El suelo se perdió (cierre ≥ 3 % por debajo en 60 sesiones) en **14 de 29 (48 %, margen 31–66)**. En las caídas de −10 % sin ese primer suelo (36 casos): **15 de 36 (42 %, margen 27–58)**. Diferencia +7 puntos, p = 0,62.
- En dos mitades: 1927-74 **+19** puntos, 1975-2022 **−7**: signos distintos. Con rebote de +4 % y +8 % igual (+18 y 0). Tres variantes, ninguna llega al listón (≥ 15 puntos del mismo signo en las dos mitades).
- «Llegar a −20 %» sale a favor (62 % frente a 33 %), pero **no era el criterio** y está inflado: los casos con vuelta nacen más hondos (mediana −15,8 % frente a ≈ −10 %). Con 6 comparaciones, p = 0,026 no aguanta.
- **En palabras de Pe:** tras volver al suelo, el suelo se pierde en unas **5 de cada 10** veces; en caídas parecidas sin ese suelo, **4 de cada 10**. La vuelta no dice si aguanta. **Hoy:** el 15-dic el S&P cerró **0,18 %** bajo el suelo (lejos del −3 %) y está +5,4 % por encima; el resultado «oficial» sigue pendiente hasta ≈ 10-mar-2027. No cambia el Plan de rebajas.
- Contador de ideas probadas: **8** (I-011 incluida). Apuntada para el 25-dic **I-012**: ¿qué dio la historia al escalón «S&P −10 % en x3, a normal al recuperar 1/3» frente a comprar normal ese día? (con el peor bache; solo informa).

## 5b. Fondeo (hoy no toca; solo lo que he visto)
- **La fuente de las velas de 1 minuto se ha parado.** He descargado hoy los ficheros de diciembre del proveedor (un repositorio público de terceros): S&P, Nasdaq y EUR/JPY acaban los tres el **vie 11-dic 21:59 UTC**. Pasaron 7 días sin datos nuevos. Consecuencia: la sombra («saldo −2,07 %, 15 operaciones, nada abierto») es del 11-dic y **no sabe qué habría hecho el robot del 14 al 18-dic**, justo la bajada a mínimos (−11,9 %) y el rebote (+5,6 %). El martes intento reconstruirlo con barras de 1 hora de Yahoo (futuros del S&P y del Nasdaq, y EUR/JPY): será una aproximación, no idéntica a OANDA.
- Lo único que te puede aclarar la verdad es **tu MT5**: qué abrió y cerró el robot del 14 al 18-dic.

## Semana (11 → 18-dic)
- **Mercado:** SPY **+3,1 %** (de −9,8 % a −7,0 % del máximo), QQQ +5,8 %, IWM +1,7 %, RSP +1,5 %, DIA +1,0 %; oro −2,0 %, bonos largos (TLT) −1,7 %; semis (XLK) +7,8 %. VIX 23,3 → 17,4. Bono 10 años 4,88 → 4,98 %.
- **Lo que pasó:** nuevo mínimo de cierre del S&P el martes 15-dic (688,57; 0,18 % bajo el del 20-nov), y rebote de +5,6 % en tres sesiones. **Ningún escalón del Plan de rebajas** (el S&P no llegó ni cerca del −15 %).
- **Marcador:** sin señal propia en GIRO; SUELO a vigilar (23 casos); señales del plan del 20-nov, a medir desde ~22-dic. **Cesta:** la de la semana pasada fue peor que el SPY (+1,5 % frente a +3,1 %).
- **Estudio:** I-011 descartada (arriba). I-008 (el 10 años por debajo del 4,5 %): sin novedades, el 10 años está a 48 puntos básicos de la línea (en I-008, la caja llega al 10.º caso ≈ 2-feb-2027).
- **Propuestas pendientes de decisión (ninguna respondida todavía):**
  1. **Parche del Nasdaq** del Plan de rebajas (1 línea; desde el 22-nov). Sin él, el −25 % del Nasdaq (572,14) no se avisaría.
  2. **Mercado de recesión a ~12 meses** en «Caída en curso» (`_cai_polymarket`, líneas 24300-24341): cada vez que se cumple un plazo, la probabilidad da un salto falso (17-dic).
  3. **Cable de señales a más de 60 fechas** (línea 3031, `[-60:]`): hoy solo guarda 60 y obliga a reconstruir desde git.
  4. **Arreglo de `preparar.py`** (línea 237, `start=str(desde)`): lo parcheo yo cada mañana y la máquina lo deshace.
  5. **Mirar MT5** (14-18 dic) para saber qué hizo el robot.

## 6. Propuestas para Pe
1. **Aplicar el parche del Nasdaq** (`agente/parche_nasdaq_plan_rebajas.md`). Lo desmentiría: que `plan_rebajas_estado.json` siga sin «QQQ» tras aplicarlo.
2. **Cambiar cómo elige la terminal el mercado de Polymarket** (coger el que acabe más cerca de 12 meses, no el primero que pasa los 45 días). Lo desmentiría: que el salto del 17-dic correspondiera a una noticia real (no lo es).

## 7. Lo que necesito de Pe
- **Mirar en MT5 qué hizo el robot entre el 14 y el 18-dic** (aperturas, cierres, saldo de la demo). Ya sé que las velas paradas son del proveedor, así que no tienes que arreglar nada: solo mirar.
- De las cinco propuestas pendientes de arriba, dime cuáles sí (puedes dejarlo escrito en `agente/notas_de_pe.md`).
- Siguiente cita: **martes 22-dic (fondeo)**: reconstruir la sombra del 14-18 dic con Yahoo; **viernes 25-dic**: I-012 (ya apuntada).
