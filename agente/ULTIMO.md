# Informe del compañero — 2026-12-30 (miércoles, repaso corto)

## En una frase
La bolsa ha bajado, pero en el Plan de rebajas **hoy no toca nada**; lo urgente es la cesta semanal: hay que **lanzar la terminal a mano el domingo 3**.

## 1. ¿Funciona todo? (vigilante)
- 🟢 La terminal acabó bien y los datos principales son del miércoles 30.
- 🟠 **Aviso nuevo:** no llegó el futuro del S&P (el precio que se mueve casi las 24 horas). Solo falta esa referencia en la web de hoy. Es la primera vez en las últimas 48 ejecuciones.
- 🔴 **Sigue igual desde el 22-nov:** el Plan de rebajas **no sigue al Nasdaq** (arreglo de 1 línea en `agente/parche_nasdaq_plan_rebajas.md`; el fallo está en `rotacion.py`, línea 24900).
- 🟠 **Ayer (martes) mi sesión no llegó a trabajar:** no hubo informe ni mensaje mío. En el registro de uso consta con 0 de gasto; no sé la causa.
- 🟠 El programa del marcador (`agente/preparar.py`, línea 237) volvió a venir roto; arreglado para hoy.

## 2. El Plan de rebajas (se actúa con el cierre del día; cierre del 30-dic)
- **S&P −10 %:** comprado el 20-nov en x3, pasado a normal el 23-nov.
- **S&P −15 %** (664,38): no tocado. Falta −8,9 % (el lunes faltaba −10,0 %).
- **S&P −20 %** (625,30): no tocado. Falta −14,3 %.
- **Nasdaq −20 %:** tocado el 20-nov; paso a normal el 1-dic.
- **Nasdaq −25 %** (572,14): falta −14,6 %. **−30 %** (534,00): falta −20,3 %. Cálculo mío; la terminal no lo lleva.
- **Nasdaq −40 % y −50 %:** muy lejos.
- **Nada que hacer.**

## 3. Qué dice hoy la terminal
El S&P está un 6,4 % bajo su máximo, el Nasdaq un 12,1 % y las empresas pequeñas un 13,4 %. El VIX (el «índice del miedo») ha subido a 16,8 y sigue sin haber pánico. El dinero «sale de todo»: 6 de 8 sectores sacando y ninguno metiendo. El bono a 10 años está en 5,06 % (a 0,56 puntos de tu línea de 4,5 %) y el MOVE (el miedo de los bonos) en 89, sin llegar a «tensión».

**Lo que se te puede pasar:**
1. **Falta un sector para la «venta extrema»** (7 u 8 de 8 sacando). Es solo una pista en observación, no una regla ni un escalón.
2. **El bitcoin (IBIT) tiene señales opuestas el mismo día:** «GIRO» a la baja y «SUELO» y «0/3» al alza. No hagas caso al GIRO: con toda la historia no acierta más que el azar.
3. **La tabla de señales del día engaña** (ver punto 4).

## 4. Marcador (señales con datos nuevos)
- El resumen automático dice que GIRO↓ acierta 7 de cada 10 y que GIRO↑ va «al revés». **No te lo creas:** solo mira los últimos 60 días. Lo he rehecho con toda la historia desde agosto y comparando con los mismos fondos sin señal: ninguna de las dos tiene señal propia.
- **SUELO** sigue siendo la única que asoma: 27 casos, unos 3 puntos mejor que el azar a 20 días. Son menos de 30 casos, de una sola temporada: **solo orientativo**.
- Las balas y el pánico tienen 1 o 2 casos: no dicen nada. La fila «MOVE» es una acción con ese nombre, no el índice.
- **Cesta semanal:** mejor que el S&P en 6 de 16 semanas.

## 5b. Fondeo (recuperado de ayer)
- Reto en la sombra: **−2,1 %** (peor momento −2,6 %). Ojo: las velas solo llegaban al 11-dic y esa tabla tiene un fallo conocido con los fines de semana, así que es orientativo.
- Las dos caídas (Nasdaq y S&P) salen «dentro de lo normal» con esos mismos datos. Mañana jueves lo reviso.

## 6. Propuestas para Pe
1. **Lanzar la terminal a mano el domingo 3** (GitHub → Actions → «Terminal PeVR» → «Run workflow»). **El sábado no vale** si no has aplicado antes el arreglo (`agente/parche_viernes_festivo.md`). **Por qué:** el viernes 1 es festivo y, sin esto, se pierde otra semana de tu único registro real (la 52 ya se perdió). **Lo desmentiría:** que `track_record.json` siga sin «2026-W53» después.
2. **Aplicar el arreglo del Nasdaq** (1 línea). **Por qué:** sin él la terminal no te avisará del −25 % ni del paso a normal. **Lo desmentiría:** que `plan_rebajas_estado.json` siga sin «QQQ».

## 7. Lo que necesito de Pe
- Lanzar la terminal el domingo 3.
- Mirar en MT5 qué tiene abierto el robot y con qué riesgo.
