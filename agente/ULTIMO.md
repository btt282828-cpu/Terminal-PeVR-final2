# Informe del compañero — 2026-12-28 (lunes, repaso corto)

## En una frase
En el Plan de rebajas no hay nada que hacer; **la semana 52 de la cesta semanal no ha quedado grabada**, y el viernes 1 (festivo) puede pasar lo mismo con la siguiente.

## 1. ¿Funciona todo? (vigilante)
- 🟢 La terminal acabó bien y los datos principales son del lunes 28. Las señales de los días ya grabados siguen completas (solo sale el día más antiguo, como siempre).
- 🟠 **Semana 52 (21-24 dic):** el último registro de `track_record.json` es el del 18-dic. No vi ninguna ejecución el domingo 27. Con la terminal tal como está, ya no la va a grabar.
- 🔴 Sigue igual desde el 22-nov: el Plan de rebajas **no sigue al Nasdaq** (`agente/parche_nasdaq_plan_rebajas.md`, 1 línea).
- 🟠 El programa del marcador (`agente/preparar.py`, línea 237) volvió a venir roto; arreglado para hoy.
- Las velas de 1 minuto del fondeo estaban paradas el viernes; mañana lo vuelvo a mirar.

## 2. El Plan de rebajas (se actúa con el cierre del día; cierre del lunes 28)
- **S&P −10 %:** comprado el 20-nov en x3, pasado a normal el 23-nov.
- **S&P −15 %** (664,38): no tocado. Falta −10,0 %.
- **S&P −20 %** (625,30): no tocado. Falta −15,3 %.
- **Nasdaq −20 %:** tocado el 20-nov; paso a normal el 1-dic (la terminal no lo avisó).
- **Nasdaq −25 %** (572,14): falta −15,7 %. **−30 %** (534,00): falta −21,3 %. Cálculo mío; la terminal no lo lleva.
- **Nada que hacer.**

## 3. Qué dice hoy la terminal
El S&P está un 5,2 % bajo su máximo, el Nasdaq un 10,9 % y las empresas pequeñas un 11,9 %. El VIX (el «índice del miedo») está en 15,4: sin pánico. El dinero «sale de todo» (5 de 8 sectores sacando). El bono a 10 años está en 5,04 % (a 0,54 puntos de tu línea de 4,5 %) y el MOVE (el miedo de los bonos) sube de 83 a 89, todavía sin llegar a «tensión».

**Lo que se te puede pasar:**
1. **La cesta:** falta una semana en tu único registro real, y la siguiente está en riesgo (propuesta 1).
2. **La recesión en «Caída en curso» ha pasado de VIGILANCIA a NORMAL** (de 30 % a 28 %). No lo leas como mejora: desde el 17-dic ese número mide otra pregunta (recesión antes de fin de 2027).
3. **Dos termómetros no coinciden:** el Centinela sigue en REENTRADA (favorable) y el dinero sigue saliendo. Ninguno de los dos es una señal de compra.

## 4. Marcador (señales con datos nuevos)
- El resumen de hoy pone GIRO↓ «prometedora» (acierta 7 de cada 10) y GIRO↑ «al revés» (acierta 2 de cada 10). **No te lo creas tal cual:** solo mira los últimos 60 días. Con toda la historia desde agosto y comparando con los mismos fondos sin señal (25-dic), ninguna de las dos tenía señal propia.
- **SUELO**, la única que asomaba el viernes, ha saltado hoy en IBIT, ARKK, ARKF y SIL. Sigue solo en observación.
- La fila «MOVE» es una acción que se llama así, no el índice de los bonos: ignórala.
- Balas y pánico: 1 o 2 casos, no dicen nada. **Cesta semanal:** mejor que el S&P en 6 de 16 semanas.

## 6. Propuestas para Pe
1. **Aplicar el arreglo del viernes festivo antes del viernes 1** (`agente/parche_viernes_festivo.md`), o lanzar la terminal a mano el domingo 3 (GitHub → Actions → «Terminal PeVR» → «Run workflow»). **Por qué:** sin una de las dos, se pierde también la semana 53. **Lo desmentiría:** que `track_record.json` siga sin «2026-W53» después.
2. **Aplicar el arreglo del Nasdaq** (1 línea). **Por qué:** sin él la terminal no te avisará del −25 % ni del paso a normal. **Lo desmentiría:** que `plan_rebajas_estado.json` siga sin «QQQ».

## 7. Lo que necesito de Pe
- El arreglo del viernes festivo, o lanzar la terminal el domingo 3.
- Mirar en MT5 qué tiene abierto el robot y con qué riesgo.
