# Registro de ideas del investigador

Cada idea se apunta ANTES de probarla y no se cambia después de ver resultados.
Estados: EN COLA · EN CURSO · DESCARTADA · CANDIDATA PARA OBSERVAR · SOLO OBSERVAR (en el marcador).

_(22-nov-2026: este registro se restauró desde git, versión del 20-nov; la subida de `ideas.md` de la mañana del 22-nov traía una versión anterior, sin I-005 ni I-006 y con el contador a 0.)_

---

## I-001 · GIRO hacia abajo funciona y GIRO hacia arriba va al revés
- De dónde sale: marcador del 6-nov-2026 (GIRO↓ 14 casos a 20 sesiones, 79 % de aciertos; GIRO↑ 10 casos, 30 %), en plena caída del mercado.
- Estado: CERRADA el 20-nov-2026 — SIN SEÑAL PROPIA (ver nota 20-nov). (Antes: SOLO OBSERVAR; con pocos casos y el mercado cayendo era lo esperable aunque la señal no valgase nada.)
- Se revisa cuando GIRO↑ y GIRO↓ tengan 30 episodios cada uno a 20 sesiones.
- Nota 13-nov-2026: las cifras de arriba (14 y 10 casos) estaban medidas con precios congelados en el 2-nov (fallo mío, arreglado). Con precios al día: GIRO↑ n 30 (30 % de aciertos, exceso −5,1 pts, t −2,2) y GIRO↓ n 26 (73 %, +7,4, t 3,2). Control de azar (mismo activo, mismas fechas; estudios/control_azar_marcador.py): neto −0,4 (t −0,2) y +1,0 (t 0,4): es el comportamiento de los activos (semis, plata, temáticos), no de la señal. Se cierra cuando GIRO↓ llegue a 30.
- Nota 20-nov-2026 (cierre): con precios al día GIRO↓ n 31 (74 %, IC 57–86, exceso +8,5, t 3,9) y GIRO↑ n 34 (26 %, IC 15–43, exceso −5,4, t −2,5). Control de azar (mismo activo, mismas fechas): GIRO↑ +0,1 (t 0,1) y GIRO↓ +0,9 (t 0,4); agrupado por fechas (18 y 17 fechas): t 0,4 y −0,3. Lo que se ve es lo que hacían esos activos (semis, plata, temáticos), no la señal. No se reabre salvo con 3-6 meses más de datos nuevos.

## I-002 · VIX ≥ 20 y precio bajo su media de 200 sesiones mejoran las compras tras caídas
- De dónde sale: pista del estudio de suelos (23-oct-2026), sin probar limpiamente.
- Regla exacta: en SPY, QQQ, DIA, IWM y RSP, el primer día que el ETF cae −5 % (SPY/RSP/DIA) o −10 % (QQQ/IWM) desde su máximo de 52 semanas; grupo A = ese día VIX ≥ 20 y cierre bajo la media de 200 sesiones; grupo B = el resto. Rendimiento a 60 y 120 sesiones desde la apertura siguiente.
- La confirma: A gana a B en aprender (≤2018) y en comprobar (2019-2022), con t > 2 contando episodios.
- La tumba: diferencia < 1 punto o de signo distinto en los dos trozos.
- Variantes máximas: 3 (VIX ≥ 20, ≥ 25, ≥ 30).
- Estado: DESCARTADA (6-nov-2026). Ver estudios/i002.md: en aprender dif −0,9 pts, en comprobar −5,6 pts; caja sin abrir.

## I-003 · Detector de semis (especificación pendiente de Pe)
- De dónde sale: idea de Pe para la mesa de SEMIS.
- Regla exacta: SOXX cayendo (cierre bajo el de hace 5 sesiones) y CMF y OBV de SMH negativos N sesiones seguidas (N = 3, 5, 8). Tabla de lo que pasó a T+1, T+5, T+10, T+21 y T+30 con IC de Wilson y N, rotulada "frecuencia histórica, no predicción".
- Nota: no hay datos del flujo de órdenes minoristas; CMF/OBV de SMH es solo una aproximación.
- La confirma / la tumba: es contexto, no señal; se informa la tabla y si difiere de cualquier día con caída parecida de SOXX.
- Variantes máximas: 3 (los tres N).
- Estado: EN COLA.

## I-004 · «Se va el pánico» (VIX/VIX3M vuelve bajo 1,0) ¿es mejor entrada que un viernes cualquiera de una caída parecida?
- Apuntada el 13-nov-2026, ANTES de calcular ningún rendimiento (solo conté episodios por umbral).
- De dónde sale: es la bala 1 del plan de Pe (saltó el 9-nov) y está en «pistas vivas» («se va el pánico, mejor momento»). El marcador no la mide.
- Regla exacta: pánico = VIX/VIX3M (cierres CBOE, historiales/, VIX3M desde 18-sep-2009) ≥ umbral de arranque; «se va» = primer cierre posterior con VIX/VIX3M < 1,0, y SPY al menos −3 % bajo su máximo de 52 semanas ese día. Episodios separados ≥ 20 sesiones (cuenta el primero). Entrada = cierre del primer viernes ≥ ese día (Pe actúa los viernes). Rendimiento del SPY ajustado (con dividendos) a 20, 60 y 120 sesiones.
- Azar justo: viernes de la misma etapa, con el SPY a ±2,5 puntos de la caída que tenía el episodio, con VIX/VIX3M < 1,0 ese viernes y a más de 20 sesiones de cualquier episodio. Exceso del episodio = su rendimiento − la media de sus viernes parecidos. Se promedia por episodios (no por días).
- Trozos: aprender = episodios hasta 2018; comprobar = 2019-2022; caja cerrada 2023 en adelante NO se abre salvo que pase los dos primeros.
- Variantes (5, no más): C-60 (arranque ≥ 1,00; PRINCIPAL; 36 episodios hasta 2022), B-60 (arranque ≥ 1,05; 16), A-60 (arranque ≥ 1,10 = regla exacta del detector; solo 9, descriptiva), C-20 y C-120 (otros plazos del principal).
- La confirma: exceso medio ≥ +1,0 punto a 60 sesiones en aprender Y en comprobar, t > 2 con todos los episodios y ≥ 60 % de episodios con exceso positivo.
- La tumba: exceso < +1 punto en cualquiera de los dos trozos, o signo distinto entre ellos.
- Aviso previo: con la regla exacta (A) solo hay 9 episodios hasta 2022: no puede pasar de «orientativo». Las variantes B y C NO son la regla congelada del detector; sirven para ver si el concepto («el pánico se va → mejor entrada») tiene algo.
- Estado: DESCARTADA (13-nov-2026). Ver estudios/i004.md. Principal C-60 (36 episodios): exceso −1,5 pts (t −1,2); en aprender −2,7 (t −2,4) y en comprobar +1,2 (t 0,35); 15 de 36 por encima del azar justo. Regla exacta (9 episodios): inconcluyente. Caja 2023+ sin abrir.

## I-005 · «Se va el pánico» frente a comprar con el pánico TODAVÍA vivo (pregunta que dejó abierta I-004)
- Apuntada el 13-nov-2026, sin calcular nada todavía.
- De dónde sale: I-004 compara con viernes SIN pánico; la pista original decía que «se va el pánico» es mejor que comprar dentro del pánico.
- Regla exacta: mismos episodios y la misma entrada (primer viernes tras «se va») que I-004 variante C-60; comparar con viernes de la misma mitad de la historia, caída del SPY a ±2,5 puntos, con VIX/VIX3M ≥ 1,0 ese viernes (pánico vivo) y a más de 20 sesiones de cualquier episodio. Medir a 60 sesiones el rendimiento del SPY y la peor caída posterior.
- La confirma: «se va» gana al pánico vivo ≥ +1 punto a 60 sesiones en aprender (≤2018) y en comprobar (2019-2022), t > 2, o reduce la peor caída posterior en ≥ 2 puntos en las dos mitades.
- La tumba: diferencia < 1 punto o signo distinto entre las dos mitades.
- Variantes máximas: 3 (rendimiento a 20, 60 y 120 sesiones; el principal es 60).
- Estado: DESCARTADA (20-nov-2026). Ver estudios/i005.md. Principal (60 ses.): 28 episodios con viernes comparables (de 36); aprender −2,46 pts (N 22, t −1,92), comprobar +10,80 (N 6, t 2,90), todos +0,38 (t 0,24): signo distinto entre mitades → tumbada. En 2019-22 el «azar» son solo 3 viernes (covid, 2020): esa mitad no sirve para juzgar. A 20 y 120 sesiones tampoco. Caja 2023+ sin abrir.

## I-006 · ¿Importa lo rápido que la caída del S&P va del −5 % al −10 %? (¿llega después al −20 %?)
- Apuntada el 20-nov-2026, SIN calcular nada todavía (ni siquiera contar episodios por grupo).
- De dónde sale: hoy el SPY tocó su −10 % 11 sesiones después de su −5 % (5-nov → 20-nov) y se pregunta qué dice la historia de caídas así de rápidas. Lo ya medido (7-nov) es que la velocidad hasta el −5 % no separa y que lo que separa es que se alargue; la velocidad ENTRE el −5 % y el −10 % no se ha mirado.
- Regla exacta: S&P 500 diario 1927-2026 (`datos.sp500()`, cierres). Episodios = caídas que tocan −10 % bajo el máximo de 252 sesiones (`datos.caidas(sp, 0.10)`), cada una con su primer día en −5 % desde el MISMO pico (`datos.caidas(sp, 0.05)` emparejada por fecha de pico). Velocidad v = sesiones entre el toque del −5 % y el del −10 %. «Rápida» = v ≤ V; «lenta» = v > V. Resultado = la caída llega a −20 % bajo ese pico (`datos.caidas(sp, 0.20)`, mismo pico) antes de recuperar el máximo. Se compara el % que llega a −20 % en rápidas y en lentas, con N e intervalo de Wilson.
- Trozos: 1927-1974 y 1975-2022 (el S&P de 1950-2022 es lo que se parece a hoy; solo hay ~4 episodios en 2019-22, así que no se usa 2019-22 como «comprobar»). La caja 2023+ queda cerrada.
- La confirma: la diferencia de % que llega a −20 % entre rápidas y lentas es ≥ 15 puntos y del mismo signo en las dos mitades, con N ≥ 8 en cada celda y p < 0,05 (Fisher) con todos los episodios.
- La tumba: diferencia < 15 puntos en cualquiera de las dos mitades, signo distinto, o alguna celda con N < 8 (entonces «no concluyente»).
- Variantes máximas: 3 (V = 10, 15 y 20 sesiones; la principal es V = 15).
- Aviso previo: es una pregunta sobre el S&P (SPY), no sobre el QQQ ni los apalancados; es frecuencia histórica, no predicción.
- Estado: DESCARTADA (27-nov-2026). Ver estudios/i006.md. Principal V = 15 (45 episodios usables; caja sin abrir): rápidas 6 de 23 (26 %) llegan a −20 %, lentas 12 de 22 (55 %); diferencia −28 pts, misma dirección en las dos mitades (−28 y −23) pero Fisher p = 0,07 (listón < 0,05). Dirección contraria a la intuición. V = 10 no concluyente (N < 8); V = 20 idéntica a 15. Frágil: depende de 3 casos lentos. La caída de 2026 tiene v = 11 (rápida).

## I-007 · Volumen en dólares de los ETF apalancados «de compra»: ¿añade algo al pánico agudo y a la rendición total?
- Apuntada el 22-nov-2026 (sesión semanal del domingo), ANTES de calcular nada (ni siquiera he mirado los volúmenes).
- De dónde sale: nota de Pe del 9-nov (Topdown Charts: el volumen en dólares de TQQQ, UPRO, SPXL, SSO, QLD, SOXL, TECL y TNA se dispara en las caídas; 2022, abril de 2025 y ahora). Pregunta de Pe: ¿añade algo a lo que ya mide la terminal, o es lo mismo con otro nombre? ¿Separa las V (2020, abril 2025) de las caídas que siguieron (2022)?
- Datos: Yahoo (yfinance, SIN ajustar) de esos 8 ETF: dólares del día = cierre × volumen; SPY con dividendos y máximos de vela (`datos.ohlc`); VIX y VIX3M de CBOE (`historiales/`, VIX3M desde 18-sep-2009). 2010 → 2026; cada ETF entra cuando tiene 252 días de historia.
- Pico (regla fijada): S_t = suma de los dólares negociados ese día por los ETF con ≥ 252 días de historia. z_t = (ln S_t − media de ln S en los 252 días anteriores) / desviación típica de ln S en esos mismos 252 días (en logaritmos para que el crecimiento de estos ETF no fabrique falsos picos). **Pico = z_t ≥ 2.**
- Estado de caída: SPY ≥ 8 % por debajo de su máximo de vela de 252 sesiones (la zona de los escalones del plan).
- Episodio de pico = el primer día de cada grupo de días con pico separados por menos de 10 sesiones, dentro de una caída.
- Resultado: rendimiento del SPY (con dividendos) desde el cierre del día del pico a +20 y +60 sesiones, y peor caída posterior en 60 sesiones.
- Azar justo: días SIN pico (z < 1) del mismo trozo de historia, también en caída, con el SPY a ±2,5 puntos de la caída del episodio y con el mismo estado de miedo (VIX/VIX3M ≥ 1,0 o < 1,0). Exceso del episodio = su rendimiento − la media de sus días parecidos; se promedia por EPISODIOS, no por días.
- Trozos: aprender 2010-2018; comprobar 2019-2022; caja cerrada 2023-hoy (solo se abre si pasa los dos).
- La confirma: exceso medio ≥ +1 punto a 60 sesiones (o peor caída posterior ≥ 2 puntos más suave) con el mismo signo en aprender y comprobar, con ≥ 8 episodios en cada trozo.
- La tumba: diferencia < 1 punto, signo distinto entre trozos, o menos de 8 episodios en algún trozo (entonces «no concluyente»).
- Variantes máximas: 5. V1 principal (z ≥ 2, caída ≥ 8 %); V2 (z ≥ 3); V3 (pico en cualquiera de los 3 últimos días); V4 (caída ≥ 5 %); V5 (solo días con VIX/VIX3M ≥ 1,0: pico frente a sin pico dentro del pánico).
- Además, descriptivo (no cuenta como variante): tabla de las caídas del SPY ≥ 10 % desde 2010 con su z máximo, y el valor de hoy (20-nov).
- Aviso previo: desde 2010 solo hay ~10-12 caídas del SPY de ≥ 8 %: los episodios de pico serán pocos (probablemente < 30). Como mucho «orientativo». Es frecuencia histórica, no predicción.
- Estado: DESCARTADA (22-nov-2026). Ver estudios/i007.md. Principal V1 (13 episodios; 8 evaluables): aprender −0,7 pts a 60 ses. (N 6, t −0,4), comprobar −0,1 (N 2): ni +1 pt ni ≥ 8 episodios por trozo. V2-V5 tampoco; V4 (caída ≥ 5 %, 21 episodios) −2,4 pts (t −1,7). Hoy z = 2,4 (hay pico). Caja sin abrir para decidir (el script imprime la columna; no se usó).

## I-008 · ¿El bono a 10 años por debajo del 4,5 % (y el MOVE) anticipa subidas de la bolsa?
- De dónde sale: Pe (13-nov-2026). Cree que un cierre del 10 años de EE. UU. por debajo del 4,5 % sería muy alcista. El 10 años
  llegó al 5,0-5,3 % en sep-oct de 2026 y estaba hacia el 4,85 % a primeros de noviembre.
- Datos: FRED DGS10 (diario desde 1962) y ^MOVE de Yahoo (desde 2002 o lo que haya); SPY y QQQ.
- Reglas exactas (escritas antes de mirar):
  1. Evento A = primer cierre del DGS10 por debajo de un nivel redondo (4,0 / 4,5 / 5,0 %) tras ≥ 60 sesiones por encima.
  2. Evento B = el DGS10 baja ≥ 40 pb en 21 sesiones (sin mirar el nivel), con al menos 60 sesiones entre episodios.
  3. Evento C = el MOVE entra en su 10 % más alto del año (tensión) y Evento D = sale de él.
- Medida: SPY y QQQ a +20, +60 y +120 sesiones tras cada evento, frente al azar (los mismos días del año en otros años, o 1.000
  fechas al azar del mismo tramo). Tramos: aprender ≤ 2007, comprobar 2008-2018, caja 2019-hoy.
- La confirma: el evento gana al azar en los tres tramos con la misma dirección y n ≥ 10 en cada uno.
- La tumba: diferencia < 1 punto o de signo distinto entre tramos. Ojo: el 4,5 % concreto puede no significar nada; lo que
  suele importar es la velocidad de la bajada y POR QUÉ baja (si baja por miedo a recesión, la bolsa puede caer a la vez).
- Variantes máximas: 3 niveles en A, 1 en B, 2 en C/D.
- **Aclaraciones del viernes 4-dic-2026, escritas ANTES de calcular nada (no cambian las reglas de arriba, solo las concretan):**
  - Datos: FRED DGS10 (diario, sin festivos); ^MOVE de Yahoo; «SPY» = `datos.sp500()` (índice del S&P 500 de precio, empalmado con el SPY), para tener datos desde 1962; QQQ = `datos.ohlc("QQQ")` ajustado (desde 1999). Rendimiento = desde el cierre del día del evento a +20, +60 y +120 sesiones.
  - A: día t con DGS10 < nivel y los 60 cierres anteriores todos ≥ nivel. B: DGS10(t) − DGS10(t−21) ≤ −0,40; se cuenta el evento si han pasado ≥ 60 sesiones desde el anterior evento contado. C: percentil del MOVE entre sus últimas 252 sesiones ≥ 90, primer día tras ≥ 60 sesiones por debajo. D: primer día con percentil < 90 tras haber estado en C; episodios separados ≥ 60 sesiones.
  - Azar: todas las sesiones del mismo tramo (con +H sesiones por delante). Exceso del evento = su rendimiento − la media del tramo. t = exceso medio / (desv. de los rendimientos de los eventos / √N). Además p de permutación: 5.000 conjuntos de N fechas al azar del tramo.
  - **Medida principal: S&P a +60 sesiones.** El resto (+20, +120, QQQ) es secundario. «Gana al azar» en un tramo = exceso ≥ +1,0 punto con n ≥ 10.
  - Orden: primero aprender (≤ 2007) y comprobar (2008-2018); la caja (2019-hoy) solo se abre para las especificaciones que pasen las dos. Las que no tengan n ≥ 10 en algún tramo: «no concluyente».
- Estado: **PISTA DÉBIL (B); A no concluyente; C y D descartadas** (4-dic-2026). Ver estudios/i008.md. A 4,5 %: solo 6 casos desde 1962, ninguno desde 2007 (no se puede probar la línea de Pe; 4,0 y 5,0 % dan signo contrario). B (el 10 años baja ≥ 40 pb en 21 sesiones): pasa el listón flojo en aprender (n 72, +2,2 pts a +60, t 2,3) y comprobar (n 14, +1,9, t 0,7), la caja se abrió con n = 9 (+3,1; no llega a los 10 exigidos); con el azar «misma caída del S&P» sale +2,6/+3,3/+1,1; positivo en las 7 décadas; pero fuera de muestra t < 2. No es regla ni candidata: SOLO OBSERVAR. El caso del 5-nov-2026 será el 10.º de la caja (cumple 60 sesiones ≈ 2-feb-2027). FRED no contestó (timeout): se usó ^TNX de Yahoo. Control «caída igual» añadido después de ver B (solo podía quitarle mérito).

## I-009 · Calibrar las 3 alarmas de recesión de la terminal v8.7 (Sahm, paro semanal, crédito basura)
- Apuntada el 21-nov-2026 (Claude, con Pe), sin calcular nada.
- De dónde sale: la pestaña «🌪️ Caída en curso» enciende ámbar/rojo con umbrales de referencia (Sahm 0,30/0,50; peticiones
  de paro +10/+20 % sobre su mínimo del año; high yield 4 % / 5 % o +0,75 en un mes) que NO se han medido. La terminal guarda
  las series de FRED en `historico_seguimiento_NO_BORRAR/historiales/fred_*.csv`.
- Pregunta: con esas series (desde 1970 Sahm, 1990 paro, 1997 crédito) y las fechas NBER, ¿cuántas veces cada alarma en rojo
  llegó antes/después del inicio de la recesión y cuántas falsas alarmas dio? ¿Los umbrales son razonables?
- La confirma: cada alarma roja coincide con ≥ 2 de cada 3 recesiones y da ≤ 1 falsa alarma por década. La tumba: lo contrario.
- Estado: EN COLA (para un viernes, cuando haya series guardadas).

## I-010 · La tabla del miedo de «Caída en curso»: ¿«se fue el pánico» = 8 de cada 10 caídas ya con el suelo hecho?
- Apuntada el 27-nov-2026, sin calcular nada.
- De dónde sale: `rotacion.py` línea 24036 (`CAI_FH`/`CAI_FN`, tabla del Radar de TradingView, S&P 2009-2026): suelo ya hecho en el 84 % de las caídas con el miedo en «SE FUE», pero con **N = 10** (PÁNICO VIVO 57 % N 10; ALIVIO 83 % N 21; tensión 47 % N 39; calma 52 % N 40). Hoy ese 84 % subió el «suelo» de la terminal de 58 % a 72 %.
- Pregunta: con VIX/VIX3M de CBOE (`historiales/`) y el S&P ajustado, ¿se reproduce esa tabla? ¿qué es «suelo hecho» y cómo define el código cada estado (`_cai_miedo`)?
- Regla exacta: SE ESCRIBE EL VIERNES, leyendo `_cai_miedo` y la definición de «suelo hecho», ANTES de calcular. Mismos trozos (aprender ≤2018, comprobar 2019-22, caja 2023+ cerrada) y azar justo. Variantes máximas: 3.
- La confirma: la tabla se reproduce con N ≥ 30 en «SE FUE» (episodios separados) y el margen de Wilson deja el suelo hecho por encima del estado «calma». La tumba: lo contrario, o que la definición de «suelo hecho» no se pueda reconstruir.
- **Regla exacta (escrita el vie 4-dic-2026 tras leer `rotacion.py` 24036-24240; SIN calcular nada):**
  - Datos: SPY con máximos y mínimos (`datos.ohlc("SPY")`; la terminal usa OANDA, habrá pequeñas diferencias), VIX y VIX3M de CBOE (`historiales/`), desde el 18-sep-2009.
  - Episodios (como `_cai_episodios`, U = 2,5 %): caída ≥ 2,5 % bajo el máximo histórico (el High más alto), hasta que un High lo iguala o supera; el mínimo de la caída = el Low más bajo (`ik`). **«Suelo hecho» el día d = d ≥ ik** (ya pasó el mínimo definitivo de esa caída). Solo caídas terminadas.
  - Estado del miedo de cada día (como `_cai_miedo`): PÁNICO VIVO = VIX/VIX3M ≥ 1,10 hasta el primer cierre < 1,0; SE FUE = desde ese cierre, mientras el cierre del SPY no pierda el mínimo de los 15 cierres anteriores a esa fecha × 0,9995 (si lo pierde, se anula y pasa a tensión/calma); tensión = VIX ≥ 20 o VIX/VIX3M ≥ 1,0; calma = el resto. **ALIVIO (el estado 3.º de la tabla) no se puede reconstruir: `_cai_miedo` nunca lo devuelve** (el 83 % de ALIVIO no se usa nunca; apuntar como hallazgo).
  - Medida: por estado y por caída con ≥ 1 día en ese estado: fracción de sus días con suelo hecho; % del estado = media entre caídas (cada caída pesa igual); N = nº de caídas; Wilson con k = round(% · N).
  - Se compara con la tabla del código para el SPY (57, 84, 83, 47, 52; N 10, 10, 21, 39, 40).
  - La confirma: se reproduce (±10 puntos en PÁNICO VIVO, SE FUE, tensión y calma) y el margen de Wilson de SE FUE queda por encima del de «calma». La tumba: no se reproduce, o los márgenes se solapan (entonces el 84 % no es un dato y no debería mover el «suelo» de la pestaña).
  - Variantes (3): (1) U = 2,5 % [principal]; (2) solo caídas ≥ 5 %; (3) suelo con cierres en vez de mínimos. Trozos: aprender ≤ 2018 / comprobar 2019-22 / caja 2023+ (cerrada). Aviso: desde 2009 no cabe N ≥ 30 en SE FUE: como mucho «orientativo».
- Estado: **DESCARTADA como dato** (11-dic-2026). Ver estudios/i010.md. Principal (picos ≤ 2022, caja sin abrir): SE FUE 74 % (27 caídas; IC 55–87) frente al 84 % (N 10) del código; CALMA 63 % (19; 41–81); tensión 47 % (16); pánico vivo 68 % (7). Se reproduce a medias (+11/−10/0/+11) y los márgenes de SE FUE y CALMA se solapan (también en V2 y V3, y con los 10 casos del propio código: 49–94 frente a 37–67): el 84 % no es un dato y no debería mover el «suelo» de la pestaña. Hallazgo: el estado «SE FUE» del código no caduca y cubre el 55 % de los días desde 2009 (toda la caída de 2022). ALIVIO no se puede reconstruir.

## I-011 · Tras el primer suelo del −10 % y un rebote, ¿qué pasa cuando el S&P vuelve a acercarse a ese suelo?
- Apuntada el 11-dic-2026, SIN calcular nada (ni siquiera he contado episodios).
- De dónde sale: la caída de 2026. Primer suelo cerrado el 20-nov (SPY 689,81, −11,8 %), rebote de +7,2 % hasta el 3-dic (739,18) y vuelta el 10-dic a 703,50 (+2,0 % sobre aquel suelo; el 11-dic, +2,2 %). Pregunta: en las caídas del S&P que tuvieron «primer suelo, rebote y vuelta al suelo», ¿el suelo aguantó o se perdió (y la caída siguió hacia −15 %/−20 %)? Es la pieza que dejan sin medir I-006 (velocidad −5 → −10 %) y el estudio del 7-nov (ciclos).
- Datos: S&P 500 diario desde 1927 (`datos.sp500()`, cierres de precio). `datos.caidas(sp, 0.10)` da las caídas que tocan −10 % bajo el máximo de 252 sesiones; el pico es el de esa misma caída.
- Regla exacta: (1) L1 = el cierre mínimo de la caída, hasta el primer cierre que está +6 % o más sobre ese mínimo acumulado («rebote»); la caída debe haber llegado a −10 % antes del rebote. (2) «Vuelta al suelo» = el primer cierre posterior al rebote con cierre ≤ 1,03 × L1; el día de la vuelta es el día 0 del episodio. Si el cierre del día 0 ya está bajo L1, el episodio cuenta como «perdió» el mismo día. (3) Resultado A = el cierre mínimo de los 60 días de mercado siguientes queda ≥ 3 % por debajo de L1 («suelo perdido»); resultado B = la caída acaba por llegar a −20 % bajo ese mismo pico. Episodios separados: un solo episodio por caída (la primera vuelta).
- Azar justo: días de otras caídas que tocaron −10 % y estaban entre 0 y 3 % sobre su mínimo acumulado, SIN rebote previo de +6 % (es decir, una caída que baja directamente, sin primer suelo) y a más de 20 sesiones del episodio; cada caída aporta su primer día así. Se compara el % de «suelo perdido» (A) y el % que llega a −20 % (B) con intervalos de Wilson y N.
- Trozos: 1927-1974 y 1975-2022; la caja 2023+ queda cerrada. Se cuenta por episodios (una caída = un caso).
- La confirma: diferencia en A ≥ 15 puntos entre «con rebote y vuelta» y el azar justo, con el mismo signo en las dos mitades, N ≥ 8 en cada celda y p < 0,05 (Fisher) con todos los episodios.
- La tumba: diferencia < 15 puntos en cualquiera de las dos mitades, signo distinto, o alguna celda con N < 8 (entonces «no concluyente»).
- Variantes máximas: 3 (rebote de +4 %, +6 % [principal] y +8 %).
- Aviso previo: es frecuencia histórica del S&P (no del Nasdaq ni de los apalancados), no una predicción, y no cambia el Plan de rebajas. Hoy el SPY está a +2,2 % de L1.
- Estado: **DESCARTADA** (18-dic-2026). Ver estudios/i011.md. Principal (rebote +6 %, 29 episodios frente a 36 días de azar): suelo perdido (A) 48 % (IC 31–66) frente a 42 % (IC 27–58), +7 pts, Fisher p = 0,62; mitades +19 y −7 (signo distinto). Variantes +4 % (+18, p 0,20) y +8 % (0, p 1,0) tampoco. B (llega a −20 %) sale +29 pts (p 0,026) pero no era el criterio y está inflado: el episodio nace más hondo que el azar. Caso 2026 (solo descrito): día 0 el 10-dic, mínimo posterior −0,18 % bajo el suelo el 15-dic, A pendiente hasta ≈ 10-mar-2027. Caja 2023+ sin abrir.

## I-012 · Plan de rebajas: ¿qué dio la historia al escalón «S&P −10 % en x3, a normal al recuperar 1/3 de la caída» frente a comprar normal ese día?
- Apuntada el 18-dic-2026, SIN calcular nada. Para el vie 25-dic (o el viernes siguiente si no cabe).
- De dónde sale: es el primer escalón del plan único de Pe (S&P −10 % ×3; −15 % ×3; −20 % ×2; paso a normal al recuperar 1/3 de toda la caída; nunca apalancado en máximos). No está medido en la historia larga: solo se sabe (7-nov) que los x3 no recuperan como el índice en caídas largas (QQQ 2000, SPY 2008) y que las escaleras en x2 no superan a mantener.
- Datos: `datos.sp500()` 1927-2022 (la caja 2023+ NO se abre); x3 y x2 simulados con `datos.apalancado(sp, L)` (con costes); caídas = `datos.caidas(sp, u)`. Se compra al cierre del toque (el plan se actúa con el cierre del día).
- Regla exacta: compra a ×3 (×2 en el −20 %) al cierre del toque del escalón (u = 0,10 principal; 0,15 y 0,20 = las otras dos variantes, que son los otros dos escalones del S&P). Cada día: Lmin = mínimo de los cierres desde el toque; si cierre ≥ Lmin + (P − Lmin)/3 (P = pico de esa caída), ese día se pasa a normal al mismo cierre (se vende el apalancado y se compra el índice). Se mantiene el normal hasta recuperar P (o 750 sesiones desde el toque). Comparación: el mismo dinero en el índice normal desde el toque hasta el mismo día final. Una caída = un caso.
- Se mide, por trozo (1927-1974 y 1975-2022): (a) en cuántas caídas el apalancado llegó a pasar a normal; (b) en cuántas el plan acaba por encima del normal (multiplicador final); (c) mediana de la diferencia (en puntos de multiplicador); (d) peor bache del valor del plan (mínimo intermedio frente a lo comprado) y del normal. Con N y Wilson. Rotulado «frecuencia histórica, no predicción».
- La confirma («el escalón en apalancado añadió valor, con riesgo asumible»): en las dos mitades el plan gana al normal en ≥ 6 de cada 10 caídas, la mediana de la diferencia es > 0 y el peor bache del plan no pasa de −60 % en más de 1 de cada 5 caídas.
- La tumba: gana en < 5 de cada 10 en alguna mitad, o el bache peor de −60 % ocurre en ≥ 1 de cada 4 caídas, o signo distinto entre mitades; con una celda de N < 8, «no concluyente».
- Variantes máximas: 3 (los tres escalones del S&P). No se cambia el Plan de rebajas por este resultado (solo informa); cualquier cambio sería «candidata para probar» con datos fuera de muestra.
- Estado: **MEDIDA (25-dic-2026): cumple lo apuntado en −10 % y −15 %, pero FLOJO; −20 % no concluyente. Solo informa.** Ver estudios/i012.md. −10 % x3: gana 32 de 45 (media +8 al ganar, −11 al perder; total +2,7 pts, t 1,5; peor −57 en 1987); −15 % x3: 17 de 24 (total +2,4, t 0,7); −20 % x2: 13 de 18 (total +0,3; solo 7 casos desde 1975). Aviso: el criterio no pedía que la media se distinguiera de cero (error mío al apuntarlo). Caja 2023+ sin abrir.

## I-013 · Los escalones del Nasdaq del Plan de rebajas: ¿qué dio la historia frente a comprar normal ese día?
- Apuntada el vie 1-ene-2027 (sesión semanal, la noche del 2), SIN calcular nada del Nasdaq.
- De dónde sale: los escalones del Nasdaq suman el 70 % del plan único de Pe y no están medidos (I-012 midió solo los del S&P). El 7-nov solo se miró comprar x3 en 2000/2008 y MANTENERLO, sin la regla de paso a normal.
- Datos: `^NDX` (Nasdaq-100, el índice del QQQ) de Yahoo desde 1985; `^IXIC` (Nasdaq Compuesto) desde 1971 como segunda muestra. Hasta el 31-dic-2022 (la caja 2023+ NO se abre). x3/x2 simulados con `datos.apalancado(cierre, L)` (coste 0,95 % y financiación 2 % al año, como I-012).
- Regla exacta (copiada de `compute_plan_rebajas`, `rotacion.py`): pico = máximo (High) de 252 sesiones, fijo hasta que un cierre lo iguala; cada escalón se compra una vez por caída al primer cierre ≤ pico×(1−nivel); mínimo = cierre más bajo desde el pico; se pasa a normal al primer cierre posterior a ese mínimo ≥ mínimo + (pico − mínimo)/3, o al recuperar el pico. Se compara con el mismo dinero en el índice normal comprado al mismo cierre.
- Medidas por escalón y caída: (a) ventaja = valor del plan / valor normal − 1 en el momento del paso (desde ahí ya no cambia; si no llega a pasar, al recuperar el pico o a las 750 sesiones); (b) lo mínimo que llegó a valer la parte apalancada (de cada 100) y la normal en esa fase.
- Variantes (5): V1 −20 % x3 (`^NDX`); V2 −25 % x3; V3 −30 % x2; **V4 [PRINCIPAL] los tres juntos con sus pesos (10/15/15) por caída** (`^NDX`); V5 los tres juntos en `^IXIC` 1971-2022. Los de −40/−50 % (x3 solo con VIX ≥ 40) son muy pocos: solo se describen.
- La confirma («el apalancado añadió valor con riesgo asumible»): en V4 gana al normal en ≥ 6 de cada 10 caídas, ventaja media > 0 con t ≥ 2, la parte apalancada llega a valer menos de 40 de cada 100 en como mucho 1 de cada 5 caídas, y V5 sale del mismo signo.
- La tumba: gana en < 5 de cada 10, o ventaja media ≤ 0, o vale menos de 40 en ≥ 1 de cada 4 caídas, o signo distinto entre V4 y V5.
- Entre medias o con menos de 8 caídas: «no concluyente». Con menos de 30 casos, como mucho «orientativo». Solo informa: no cambia el Plan de rebajas.
- Estado: **MEDIDA (1-ene-2027): NO CONCLUYENTE** (7 caídas en `^NDX`, pedí 8). A favor pero pocas: junta 6 de 7 (+8,1, t 2,1, peor −8,5); `^IXIC` 11 de 12 (8 de 12 con los tipos de cada época). Aviso aparte: en 2000 lo metido llegó a valer 27 de 100. Ver estudios/i013.md. Caja 2023+ sin abrir.

---

Contador de ideas probadas (cuantas más, más exigente hay que ser): **10** (I-002, I-004, I-005, I-006, I-007, I-008, I-010, I-011, I-012 e I-013; I-002, I-004, I-005, I-006, I-007, I-010 e I-011 descartadas; I-008: pista débil en B, sin concluir; I-012: medida del plan, cumple flojo; I-013: medida del plan, no concluyente). I-001 se cerró sin probarla como idea propia (control de azar del marcador).
