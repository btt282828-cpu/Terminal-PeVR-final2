# Informe del compañero — 2027-01-01 (viernes festivo, modo SEMANAL)

## En una frase
Año Nuevo, bolsa cerrada: en el Plan de rebajas **no hay nada que hacer**. Urgente: **el domingo 3 lanza la terminal a mano** (hoy sábado no vale) o se pierde la semana 53 de la cesta. He medido por primera vez los escalones del Nasdaq: salen a favor, pero con pocas caídas.

## 1. ¿Funciona todo? (vigilante)
- 🟢 La terminal acabó bien. Los cinco avisos «no tiene el día 1-ene» son falsa alarma: no hubo bolsa.
- 🟠 **Cesta semanal:** la semana 52 se perdió y la 53 se perderá si no lanzas la terminal el domingo. Arreglo de 2 líneas: `agente/parche_viernes_festivo.md` (`rotacion.py`, línea 1122).
- 🔴 **Sigue igual desde el 22-nov:** el Plan de rebajas **no sigue al Nasdaq** (1 línea: `agente/parche_nasdaq_plan_rebajas.md`; `rotacion.py`, línea 24900).
- 🟠 He vuelto a arreglar para hoy el programa del marcador (`agente/preparar.py`, línea 237).

## 2. El Plan de rebajas (cierre del jueves 31; se actúa con el cierre del día)
- **S&P −10 %:** comprado el 20-nov en x3, pasado a normal el 23-nov.
- **S&P −15 %** (664,38): no tocado. Falta −8,2 %.
- **S&P −20 %** (625,30): no tocado. Falta −13,6 %.
- **Nasdaq −20 %:** tocado el 20-nov; paso a normal el 1-dic.
- **Nasdaq −25 %** (572,14): falta −13,6 %. **−30 %** (534,00): falta −19,4 %. Cálculo mío; la terminal no lo lleva.
- **Nasdaq −40 % y −50 %:** muy lejos.

## 3. Qué dice hoy la terminal
Los datos son los del jueves. El S&P está un 7,2 % bajo su máximo, el Nasdaq un 13,0 % y las pequeñas un 14,3 %. El VIX (el «índice del miedo») está en 17,7: **sin pánico**. El dinero «sale de todo» (6 de 8 sectores sacando). El Centinela (el vigía de contexto) está en «acecho». «Caída en curso»: suelo ya hecho, 5 de cada 10 (solo informa).

**Lo que se te puede pasar:**
1. **Esta semana no hubo refugio.** Del 24 al 31: S&P −2,3 %, bonos largos −2,4 %, oro −1,7 %. El bono a 10 años subió a **5,20 %** (le faltan 0,70 puntos para tu línea de 4,5 %) y el MOVE, el miedo de los bonos, pasó de 83 a 100.
2. **Rectifico sobre la recesión.** Del 17 al 28 de diciembre te dije que el 30 % estaba inflado. No lo está: el salto de golpe sí fue porque cambió la apuesta que mira la pestaña, pero la buena es la de ahora (recesión antes de fin de 2027, unos 12 meses). La engañosa era el 1-3 % de antes, que solo miraba unas semanas. Hoy marca 26 % (2-3 de cada 10) y «NORMAL».
3. **Ese número roza el 30 % y cambia el consejo.** Al llegar al 30 %, «Caída en curso» pasa a «VIGILANCIA» y aconseja x2 en los escalones de −20 % o más; tu plan dice x3 en el Nasdaq −25 %. Además sale de una sola de sus dos fuentes. La otra (curva de tipos, cálculo mío aproximado) daría 16 %, y la media, 21 %.

## 4. Marcador (señales con datos nuevos)
Reconstruido desde el 13-ago, a 20 días de mercado:

| Señal | Casos medidos | Acierta | Ventaja que queda al compararla con los mismos fondos sin señal |
|---|---|---|---|
| GIRO↓ | 61 | 7 de cada 10 | ninguna (−0,8 puntos) |
| GIRO↑ | 52 | 2 de cada 10 | ninguna (−0,7) |
| CLÍMAX | 48 | 7 de cada 10 | ninguna (−0,8) |
| CAPITUL | 43 | 4 de cada 10 | poca (+1,8), puede ser azar |
| GRADUADO | 30 | 5 de cada 10 | poca (+1,6), puede ser azar |
| SUELO | 27 | 4 de cada 10 | **+3,3 puntos** |
| EARLY | 22 | 3 de cada 10 | +3,1, puede ser azar |

- **SUELO** sigue siendo la que mejor aguanta (con un segundo control más duro, +3,8). Quedan 3 casos para llegar a 30; no te fíes todavía: una sola temporada y muchas señales miradas a la vez.
- Acertar 3 o 4 de cada 10 y tener «ventaja» significa que ese fondo lo hace **menos mal** que en otros momentos, no que suba.
- **Cesta semanal:** mejor que el S&P en 6 de 16 semanas.

## 5. Investigación (viernes): I-013, los escalones del Nasdaq
**Pregunta:** son el 70 % de tu plan y no estaban medidos. ¿Comprar en x3/x2 y pasar a normal ha salido mejor que comprar normal ese mismo día? Reglas apuntadas antes de calcular; datos hasta 2022.

| Muestra | Caídas | x3/x2 acabó mejor | Media | Lo peor frente a normal |
|---|---|---|---|---|
| Nasdaq-100 (el de tu plan), 1985-2022 | 7 | 6 de 7 | +8 | −8,5 (1987) |
| Nasdaq Compuesto (más amplio), 1971-2022 | 12 | 11 de 12 | +10 | 0 |
| El mismo, con los intereses de cada época | 12 | 8 de 12 | +8 | −5 |

(«+8» = por cada 100 puestos, 8 más que comprando normal.)

- **Veredicto: no concluyente.** Sale a favor, pero pedí 8 caídas y la muestra principal tiene 7. Puede ser suerte. No cambia el plan.
- **Por qué sale así:** en cuanto rebota un tercio de la caída pasas a normal y sales pronto del x3. Se pierde cuando cae mucho más sin rebotar (en 1987, lo puesto en x3 llegó a valer 49 de cada 100).
- **Lo importante: pasar a normal no te protege de una caída larga.** En 2000, los cinco escalones del Nasdaq se habrían comprado antes de acabar ese año. Ese dinero llegó a valer **27 de cada 100** en 2002 (igual que comprando normal) y el Nasdaq no recuperó su máximo hasta 2016. Como el máximo queda fijo, en 2008 no te habría quedado ningún escalón del Nasdaq (los del S&P sí). Es lo que habría pasado con tu plan, no una predicción.

## 5b. Fondeo
Hoy no toca. El martes 5 repaso la sombra.

## 6. Propuestas para Pe
1. **Lanzar la terminal el domingo 3** (GitHub → Actions → «Terminal PeVR» → «Run workflow»). **Por qué:** sin eso se pierde otra semana de tu único registro real de la cesta. **Lo desmentiría:** que `track_record.json` siga sin «2026-W53» después.
2. **Aplicar el arreglo del Nasdaq** (1 línea). **Por qué:** sin él la terminal no te avisará del −25 % ni de los pasos a normal. **Lo desmentiría:** que `plan_rebajas_estado.json` siga sin «QQQ».

## 7. Lo que necesito de Pe
- Lanzar la terminal el domingo 3.
- Mirar en MT5 qué tiene abierto el robot y con qué riesgo.
- Antes de que llegue el Nasdaq −25 %: decidir qué manda si la pestaña dice «VIGILANCIA», el plan (x3) o la pestaña (x2).

## Semana (28 → 31-dic)
- **Mercado** (del jueves 24 al jueves 31): S&P −2,3 %, Nasdaq −2,7 %, Dow −2,0 %, S&P a partes iguales −2,1 %, pequeñas −3,0 %, chips −3,9 %. VIX 14,8 → 17,7. Ningún escalón del plan.
- **Marcador:** misma conclusión que la semana pasada.
- **Investigación:** escalones del Nasdaq medidos (punto 5).
- **Pendiente de que decidas** (escríbelo en `agente/notas_de_pe.md`):
  1. Arreglo del Nasdaq (desde el 22-nov).
  2. Arreglo del viernes festivo.
  3. Arreglo de las tablas de fondeo (`agente/parche_fondeo_finde.md`): rehacer cuentas antes de pagar ninguna cuota.
  4. Que el robot cierre todo al llegar a +10 % (probar en demo).
  5. Plan (x3) o «VIGILANCIA» (x2) en los escalones hondos.
  6. Que la terminal guarde más de 60 días de señales, y arreglar `preparar.py` (línea 237).
