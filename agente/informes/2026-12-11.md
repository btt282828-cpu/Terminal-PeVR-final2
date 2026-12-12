# Informe del compañero — 2026-12-11 (viernes, modo SEMANAL)

## En una frase
El S&P cierra la semana en 705,3, un 9,8 % por debajo de su máximo (−3,1 % en la semana): hoy ha rebotado un poco (+0,25 %) y el VIX baja de 26,2 a 23,2. **Hoy no salta ningún escalón del Plan de rebajas.** La investigación de hoy (I-010) tumba el «84 %» que hincha el «suelo» de la pestaña «Caída en curso».

## 1. ¿Funciona todo? (vigilante)
- 🟢 Todo grabado, la terminal acabó bien y todos los archivos clave llevan fecha 11-dic. Sin avisos nuevos.
- 🔴 Sigue igual desde el 22-nov (18.º informe): el Plan de rebajas **no sigue al Nasdaq** (`rotacion.py` línea 24900, `daily.get(sym)` no trae el QQQ; `plan_rebajas_estado.json` solo trae el S&P). Hoy no cambia nada, pero la terminal no avisará sola del −25 % del QQQ (572,14). **Nuevo hoy: tengo el parche de 1 línea probado en una copia aislada** (con él, el Nasdaq sale con sus escalones y coincide con mis cálculos a mano): `agente/parche_nasdaq_plan_rebajas.md`.
- 🟠 Sigue igual: el cable de señales solo guarda 60 fechas (`rotacion.py` 3031). Y `preparar.py` (mi script de datos) vuelve cada mañana a la versión rota que deja el marcador con precios congelados: hoy, 21.º día seguido, lo he parcheado y re-ejecutado (el marcador de abajo ya es con precios al día).
- Los archivos de CBOE (VIX, VIX3M…) en `historiales/` solo se refrescan una vez por semana (último dato 7-dic): es normal, no es un fallo. El VIX de hoy que enseña la terminal (23,25) coincide con Yahoo.

## 2. El Plan de rebajas (una línea por escalón)
- S&P −10 % (línea 703,46): comprado el 20-nov en x3 y pasado a normal el 23-nov. Ayer el SPY cerró en 703,50 y hoy en 705,3: roza la línea, pero **cada escalón cuenta una vez por caída**; no hay escalón nuevo.
- S&P −15 % (664,38): falta −5,8 %. S&P −20 % (625,30): falta −11,3 %.
- Nasdaq (QQQ 640,6; −16,0 % de su máximo): el −20 % (610,29) tocó el 20-nov y el paso a normal el 1-dic. El −25 % (572,14) está a −10,7 %; el −30 % (534,00) a −16,6 %. **Cálculo mío**: la terminal no lleva el Nasdaq (punto 1).
- Nada que actuar con el cierre de hoy.

## 3. Qué dice hoy la terminal
- SPY −9,8 %, QQQ −16,0 %, DIA −9,9 %, IWM −13,5 %, RSP −5,5 % de sus máximos. VIX 23,25 (ayer 26,23); VIX/VIX3M 0,96. **Sin pánico:** ni agudo ni vivo; el último «se va el pánico» fue el 27-nov.
- Dinero: **VENTA EXTREMA** (7 de 8 sectores sacando dinero, 0 entrando). Es una pista, no una regla. Centinela LIQUIDEZ. Notas de los índices: BAJA/FLOJA (SPY 1, QQQ 2, DIA 3, IWM 1, RSP 4); solo contexto.
- «Caída en curso»: suelo 67 % (ciclo 50 + miedo 84; ayer 67, el 9-dic 72), recesión 1 %, «0 alarmas» (ojo: sin series de FRED guardadas, «0 alarmas» es «sin datos», no «todo bien»).
- Bono a 10 años 4,883 % (−11,5 pb en un mes; la línea de Pe, 4,5 %, a 38 pb), MOVE 87,6. Dato a vigilar, no una bala.
- **Lo que se le puede pasar a Pe (3 cosas):**
  1. **La caída se ha ensanchado.** El 4-dic el RSP (el S&P con todas las empresas por igual) estaba a −2,0 % de su máximo; hoy a −5,5 %. Esta semana el RSP cayó −3,6 %, casi como el SPY (−3,1 %); la semana anterior aguantaba (+0,6 % frente a −0,03 %).
  2. **El «se fue el pánico» del detector se anula si el SPY cierra por debajo de ≈ 689,5** (el mínimo del 20-nov, 689,81, menos un 0,05 %); hoy está a +2,3 % de ese nivel. Si se anula, el «miedo» de «Caída en curso» pasa de 84 % a 47-52 % (tensión o calma) y el suelo bajaría de 67 % a ≈ 50 %. Lo he sacado leyendo el código (`_cai_miedo`, 24192, y 24523); la terminal no lo enseña.
  3. **El «miedo extremo» del índice de miedo y codicia (señal SENT) lleva dos meses encendido.** Ha saltado 18 veces desde el 16-oct (también ayer y hoy; el cable lo lee como señal contraria, alcista) y el mercado ha seguido cayendo. El marcador lo cuenta como un solo episodio largo (SPY −3,5 % a 20 sesiones desde el 16-oct). Un episodio no demuestra nada, pero en esta caída no ha marcado ningún suelo: no lo leas como «ya está».

## 4. Marcador (qué señales van funcionando con datos nuevos)
Precios al día (parche de `preparar.py`). Control de azar repetido hoy (`estudios/control_azar_marcador.py` y `_agrupado.py`): a cada señal se le resta lo que ese mismo activo hacía en esas fechas sin señal.
- **GIRO↓** (41 casos a 20 sesiones; acierta 76 %, IC 61–86; exceso frente al SPY +6,4, t 3,2) y **GIRO↑** (41; 24 %, IC 14–39; −5,5, t −2,8): a primera vista, «una funciona y la otra va al revés». Pero restando el azar del activo: GIRO↓ **−2,5** (t −1,4) y GIRO↑ **+1,2** (t 0,8). **No hay señal propia**: es lo que hacían esos activos (plata, semis, memorias). I-001 sigue cerrada, ahora con 41 casos en cada una.
- **CAPITUL** (30 casos): acierta 33 %, exceso −0,3; neto +1,0 (t 0,7 por fechas): nada. **CLÍMAX** (36): acierta 64 %, exceso −1,6; neto −1,1: nada.
- **SUELO** (23 casos, 16 fechas) es la única que destaca: neto +2,3 (t 3,0 por episodios, **2,3 por fechas**); EARLY (15) +2,6 (t por fechas 2,0); 0/3 (22) +2,0 (t 1,3). Son tres versiones del mismo rebote. Con unas 10 señales mirándose, que una llegue a t 2,3 por fechas pasa por puro azar 2-3 de cada 10 veces. **Solo observar.** Hoy las tres saltan otra vez en los semis (SOXX, SMH): caso nuevo, se mide a 20 sesiones (~12-ene).
- Señales del plan: BALA 1 (9-nov) → SPY −3,4 % a 20 sesiones; BALA 2/3 y PÁNICO del 20-nov: +2,3 % a 5 sesiones y +0,3 % a 10; a 20 se miden ~22-dic. Con 1-3 casos no se concluye nada.
- Fila «MOVE» del marcador: ignorarla (mide la acción Movano, no el índice de bonos).
- **Cesta semanal:** la de la semana pasada (XLY, INDA, XLU, XLRE, FIW, XRT, XLP) hizo −2,8 % frente a −3,1 % del SPY. Va 6 de 15 semanas mejor que el SPY (IC 20–64 %): sin conclusión. Cesta nueva: XBI, INDA, CIBR, JETS.

## Semana (4-dic → 11-dic)
- **Mercado:** SPY −3,1 %, QQQ −2,1 %, IWM −4,6 %, DIA −3,4 %, RSP −3,6 %, semis (SMH) −3,1 %, oro −1,8 % (la semana anterior +3,7 %), bonos largos +1,6 %, dólar +0,5 %; VIX 21,7 → 23,2; bono a 10 años 5,02 → 4,88 %.
- El mercado recuperó hasta el 3-dic (SPY 739, −5,4 %) y devolvió ese rebote en 5 sesiones (jueves 10-dic: SPY −2,9 %, el peor día de la semana). El mínimo cerrado de la caída sigue siendo el del 20-nov (689,81): hoy estamos a +2,2 %.
- **Plan de rebajas:** ningún escalón nuevo esta semana. El único dado en esta caída es el −10 % del S&P (20-nov).
- **Marcador:** GIRO sin señal propia (41 casos); SUELO/EARLY/0/3 en observación (un rebote); señales del plan sin casos suficientes.
- **Investigación:** I-010 descartada (punto 5). Ideas probadas: 7.
- **Próximas fechas:** ~22-dic medir a 20 sesiones las señales del 20-nov; ~4-ene SUELO llega a 30 casos; ~12-ene se mide el caso nuevo de los semis; ~2-feb cierra el 10.º caso de I-008 (bono −40 pb en un mes).
- **Propuestas pendientes de Pe:** ver puntos 6 y 7.

## 5. Investigación (viernes): I-010 — ¿«se fue el pánico» = 8 de cada 10 caídas con el suelo ya hecho?
**Por qué importa:** la pestaña «Caída en curso» calcula su «suelo» como la media de dos cosas: el ciclo (50 %) y el miedo (84 %). Ese 84 % sale de una tabla fija copiada del Radar de TradingView con solo **10** caídas del S&P en el estado «SE FUE». La regla la escribí el 4-dic antes de calcular nada.

**Qué he hecho:** he rehecho la tabla con las propias reglas del código, sobre el SPY y el miedo (VIX/VIX3M de CBOE) desde sep-2009. Caídas con el pico hasta 2022 (42 caídas; la caja de 2023 en adelante sin abrir: no pasó). Tres variantes: principal, solo caídas de 5 % o más, y suelo con cierres.

**Resultado (de cada 100 caídas, cuántas ya tenían el suelo hecho con el miedo en cada estado):**

| Estado | Tabla del código (N) | Mis datos (N caídas; margen 95 %) |
|---|---|---|
| Pánico vivo | 57 (10) | 68 (7; 36–92) |
| **«SE FUE»** | **84 (10)** | **74 (27; 55–87)** |
| Tensión | 47 (39) | 47 (16; 23–67) |
| Calma | 52 (40) | 63 (19; 41–81) |

En palabras: con el miedo en «SE FUE», de cada 10 caídas **unas 7 u 8** ya habían hecho el suelo (el margen va de 5 a 9); con el miedo en calma, **unas 6** (de 4 a 8). La dirección es la misma en las tres variantes («SE FUE» saca 9-11 puntos a calma), pero **los márgenes se solapan**, también con los 10 casos del propio código (49–94 frente a 37–67). Según la regla escrita: **DESCARTADA como dato; el 84 % no debería mover el «suelo» de la pestaña.** La tabla se reproduce a medias (3 de 4 estados a ±11 puntos). El estado «ALIVIO» (83 %) no se puede reconstruir: el código nunca lo usa.

**Lo que no se ve a simple vista:** el estado «SE FUE» del código **no caduca**: cubre el 55 % de todos los días desde 2009 y toda la caída de 2022 (486 días, porque ese año no hubo un pánico nuevo). No es una señal rara, es casi el estado «por defecto». Parece que la tabla de TradingView (10 caídas) y el estado que calcula la terminal (27 caídas en mis datos) no son la misma cosa. Con mis 74 % en vez de 84 %, el suelo de hoy sería ≈ 62 % en vez de 67 %.

**Límites:** uso el SPY ajustado (la terminal usa OANDA); el «suelo hecho» se conoce mirando atrás y solo en caídas ya terminadas; desde 2009 no cabe N ≥ 30 en casi ningún estado: como mucho «orientativo». Estudio en `agente/estudios/i010.py` y `i010.md`. Nada de esto toca el Plan de rebajas: «Caída en curso» solo informa.

## 6. Propuestas para Pe (como mucho 2)
1. **Arreglar el Nasdaq del Plan de rebajas con un cambio de 1 línea** (`rotacion.py` 24900: usar `OPER_QQQ["d"]` para el QQQ, como ya hacen las líneas 23052 y 23504). Está escrito y probado aparte en `agente/parche_nasdaq_plan_rebajas.md` (probado solo la función, no el build entero). Con el QQQ a −10,7 % de su línea de −25 %, sin el cambio la terminal no avisará. Qué lo desmentiría: que ya sigas el Nasdaq a mano con las líneas del punto 2, o que no quieras el QQQ en el plan.
2. **En «Caída en curso», no dejar que el 84 % mueva el «suelo»** (quitar el «miedo» de la media, o poner mi 74 % con sus 27 caídas, o enseñar «sin diferencia frente a calma»). Qué lo desmentiría: que con 30 o más caídas en «SE FUE» su margen se separe del de calma (con datos desde 2009 es difícil que llegue a haberlas).

## 7. Lo que necesito de Pe
- Decir si arreglo (o dejas arreglar) el Nasdaq del plan y el cable de 60 fechas; sin respuesta desde el 22-nov y el 13-nov.
- Subir el parche de `preparar.py` (línea 237: `start=pd.Timestamp(desde).strftime("%Y-%m-%d")`): 21 días con el marcador roto cada mañana sin él.
- Confirmar que los importes del plan de rebajas siguen en el código (`PLAN_REB_EUR`, `rotacion.py` ~24842) en un repositorio público; mi manual me prohíbe copiarlos, pero conviene sacarlos del código.
- Fondeo (de ayer): si miraste el cierre del jueves en tu gráfico, dime si el stop del Nasdaq saltó (mi estimación decía que sí; la sombra no ve la tarde, por eso).
