# Informe del compañero — 2026-12-25 (viernes festivo, modo SEMANAL)

## En una frase
Navidad, bolsa cerrada: en el Plan de rebajas no hay nada que hacer. **Una cosa urgente: mañana domingo 27 lanza la terminal a mano, o se pierde la semana 52 de la cesta semanal.**

## 1. ¿Funciona todo? (vigilante)
- 🟢 La terminal acabó bien. Los cinco avisos «no tiene el día 25» son falsas alarmas: no hubo bolsa.
- 🟠 **Nuevo:** si el viernes es festivo, la cesta de esa semana no se guarda nunca. La terminal espera al domingo para darla por cerrada, pero los fines de semana no corre, y el lunes ya es otra semana. Volvería a pasar el 1-ene (lanzarla el domingo 3). Arreglo de 2 líneas, probado en una copia: `agente/parche_viernes_festivo.md` (`rotacion.py`, línea 1122).
- 🔴 Sigue igual desde el 22-nov: el Plan de rebajas **no sigue al Nasdaq** (`agente/parche_nasdaq_plan_rebajas.md`, 1 línea).
- 🟠 Siguen igual: las velas de 1 minuto paradas desde el 11-dic (lo comprobé hoy: el proveedor no sube nada desde el 12) y el programa del marcador (`preparar.py`) vuelve roto cada mañana (arreglado para hoy).

## 2. El Plan de rebajas (se actúa con el cierre del día; último cierre: jueves 24)
- **S&P −10 %** (703,46): comprado el 20-nov en x3, pasado a normal el 23-nov.
- **S&P −15 %** (664,38): no tocado. Falta −10,2 %.
- **S&P −20 %** (625,30): no tocado. Falta −15,5 %.
- **Nasdaq −20 %** (610,29): tocado el 20-nov; paso a normal el 1-dic (la terminal no lo avisó).
- **Nasdaq −25 %** (572,14): falta −16 %. **−30 %** (534,00): falta −22 %. Cálculo mío; la terminal no lo lleva.
- **Nada que hacer.**

## 3. Qué dice hoy la terminal
El S&P está un 5,0 % bajo su máximo y el Nasdaq un 10,6 %. El VIX (el «índice del miedo») está en 14,8: no hay pánico. El dinero «sale de todo» (5 de 8 sectores sacando). El Centinela sigue en REENTRADA. El bono a 10 años está en 5,03 % (le faltan 0,53 puntos para tu línea de 4,5 %) y el MOVE, el miedo de los bonos, en 83. La pestaña «Caída en curso» da el suelo ya hecho en 5 de cada 10 (estimación de la terminal, no probada).

**Lo que se te puede pasar:**
1. **La semana 52 de la cesta** (arriba). Tiene hora: antes de que abra Nueva York el lunes.
2. **Los semiconductores (chips) van al revés que el mercado:** esta semana −4,4 % (SMH) con el S&P +1,8 %. El jueves el cable marcó señales alcistas en ellos (EARLY, GRADUADO); no han demostrado nada.
3. **El marcador olvida:** la terminal solo guarda 60 días de señales y los casos viejos desaparecen. Hoy lo he reconstruido entero (punto 4).

## 4. Marcador (señales con datos nuevos)
Reconstruido desde el 13-ago juntando las copias antiguas del archivo. Tiene más casos que el diario. A 20 días de mercado:

| Señal | Casos medidos | Acierta | Ventaja que queda al compararla con los mismos fondos sin señal |
|---|---|---|---|
| GIRO↓ | 58 | 7 de cada 10 | ninguna (−1,2 puntos) |
| GIRO↑ | 51 | 2 de cada 10 | ninguna (−0,6 puntos) |
| CAPITUL | 43 | 4 de cada 10 | poca (+1,8), puede ser azar |
| CLÍMAX | 44 | 6 de cada 10 | ninguna (−1,0) |
| SUELO | 27 | 4 de cada 10 | **+3,3 puntos** |

- **SUELO** es la única que asoma. Aguanta un segundo control más duro (el mismo fondo tras una subida o bajada parecida: +3,7) y sale a favor en 3 de 4 meses. La señal «0/3» sale parecida, pero 2 de cada 3 veces salta junto a SUELO en el mismo fondo: cuenta como una.
- **No te fíes todavía:** son menos de 30 casos, todos de una sola temporada (se pisan entre sí) y miro unas 10 señales a la vez, así que alguna saldrá bien por suerte. Acierta solo 4 de cada 10: su ventaja sería «lo hace menos mal que ese fondo en otros momentos», no «sube».
- Señales del plan (balas, pánico): 1 o 2 casos. No dicen nada.
- **Cesta semanal:** mejor que el S&P en 6 de 16 semanas. La de esta semana va +1,0 % frente a +1,8 % del S&P.

## 5. Investigación (viernes): I-012, el primer escalón en x3
**Pregunta:** comprar en x3 al tocar el −10 % y pasar a normal al recuperar un tercio, ¿ha salido mejor que comprar normal ese día? S&P 1927-2022, reglas apuntadas el 18-dic.

| Escalón | x3 o x2 acabó mejor | Cuando gana / cuando pierde | Media | Peor caso |
|---|---|---|---|---|
| −10 % en x3 | 7 de cada 10 (32 de 45) | +8 / −11 puntos | +2,7 | −57 (1987) |
| −15 % en x3 | 7 de cada 10 (17 de 24) | +10 / −17 | +2,4 | −53 (1987) |
| −20 % en x2 | 7 de cada 10 (13 de 18) | +8 / −19 | +0,3 | −40 |

(«Puntos» = de cada 100 puestos en ese escalón.)

- Los dos primeros cumplen lo que apunté; el de x2 no se puede juzgar (7 casos desde 1975).
- **Pero por poco:** la ventaja media es pequeña y puede ser azar. Al apuntarlo no exigí que no lo fuera; fue un fallo mío.
- **La forma:** se gana a menudo y poco, se pierde pocas veces y más. En el −10 %, cuando la caída no pasó de −15 % antes del cambio, el x3 ganó 32 de 33 veces; cuando pasó, perdió las 12 (esto lo miré después, es solo descriptivo).
- **1987:** el x3 comprado al −10 % llegó a perder un 71 %; lo normal, un 25 %.
- En esta caída el escalón salió bien. No cambia el plan. Es lo que pasó antes, no una predicción.

## 6. Propuestas para Pe
1. **Lanzar la terminal a mano mañana domingo** (GitHub → Actions → «Terminal PeVR» → «Run workflow») y aplicar el arreglo del viernes festivo. **Por qué:** sin eso faltan semanas en el único registro real de la cesta. **Lo desmentiría:** que tras lanzarla `track_record.json` siga sin «2026-W52».
2. **Aplicar el arreglo del Nasdaq** (1 línea). **Por qué:** sin él no te avisará del −25 % ni del paso a normal. **Lo desmentiría:** que `plan_rebajas_estado.json` siga sin «QQQ».

## 7. Lo que necesito de Pe
- Lanzar la terminal mañana (y el domingo 3 de enero).
- Mirar en MT5 qué tiene abierto el robot y con qué riesgo (las velas siguen paradas y sigo a ciegas).

## Semana (18 → 24-dic)
- **Mercado:** S&P +1,8 %, Dow +1,9 %, S&P a partes iguales +1,7 %, Nasdaq +0,6 %, pequeñas +0,5 %, chips −4,4 %. VIX 17,4 → 14,8. Bono 10 años 4,98 → 5,03 %. Oro −0,5 %. Ningún escalón del plan.
- **Marcador:** misma conclusión con más historia: GIRO no tiene señal propia; SUELO, a seguir mirando.
- **Pendiente de que decidas** (dilo en `agente/notas_de_pe.md`):
  1. Arreglo del Nasdaq (desde el 22-nov).
  2. Arreglo del viernes festivo (nuevo).
  3. Arreglo de las tablas de fondeo (`agente/parche_fondeo_finde.md`): rehacer cuentas antes de pagar ninguna cuota.
  4. Que el robot cierre todo al llegar a +10 % (probar en demo).
  5. «Caída en curso»: que la probabilidad de recesión mire a unos 12 meses (desde el 17-dic mide otra pregunta).
  6. Que la terminal guarde más de 60 días de señales, y arreglar `preparar.py` (línea 237).
