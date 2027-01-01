# Informe del compañero — 2026-12-31 (jueves, fondeo)

## En una frase
La bolsa bajó y los bonos se movieron fuerte, pero en el Plan de rebajas **no toca nada**; y en el reto de fondeo, **ir al 1 % es con diferencia lo más lento**.

## 1. ¿Funciona todo? (vigilante)
- 🟢 La terminal acabó bien, sin avisos nuevos.
- 🔴 **Sigue igual desde el 22-nov:** el Plan de rebajas **no sigue al Nasdaq** (arreglo de 1 línea en `agente/parche_nasdaq_plan_rebajas.md`; `rotacion.py`, línea 24900).
- 🟠 **Cesta semanal:** la semana 52 se perdió. Para no perder la 53 hay que lanzar la terminal a mano el **domingo 3**.
- 🟠 Las velas de 1 minuto que uso para el fondeo **siguen paradas desde el 11-dic**. La sombra la relleno con otras velas: es aproximada.
- 🟠 He vuelto a arreglar para hoy el programa del marcador (`agente/preparar.py`, línea 237).

## 2. El Plan de rebajas (se actúa con el cierre del día; cierre del 31-dic)
- **S&P −10 %:** comprado el 20-nov en x3, pasado a normal el 23-nov.
- **S&P −15 %** (664,38): no tocado. Falta −8,2 %.
- **S&P −20 %** (625,30): no tocado. Falta −13,6 %.
- **Nasdaq −20 %:** tocado el 20-nov; paso a normal el 1-dic.
- **Nasdaq −25 %** (572,14): falta −13,6 %. **−30 %** (534,00): falta −19,4 %. Cálculo mío; la terminal no lo lleva.
- **Nasdaq −40 % y −50 %:** muy lejos.

## 3. Qué dice hoy la terminal
El S&P está un 7,2 % bajo su máximo, el Nasdaq un 13,0 % y las empresas pequeñas un 14,3 %. El VIX (el «índice del miedo») está en 17,7: **sin pánico**. El dinero «sale de todo» (6 de 8 sectores sacando). «Caída en curso»: suelo ya hecho, 5 de cada 10 (solo informa).

**Lo que se te puede pasar:**
1. **Los bonos dieron un salto.** El bono a 10 años pasó de 5,06 % a **5,20 %** en un día y se aleja de tu línea de 4,5 % (le faltan 0,70 puntos). El MOVE (el miedo de los bonos) pasó de 89 a **100**. Lo he comprobado en Yahoo. Está a un paso del aviso de «tensión» (10 % más alto del año), que aún no ha saltado. Es un dato a vigilar, no una señal.
2. **Sigue faltando un sector para la «venta extrema»** (7 de 8). Es solo una pista en observación.
3. El centinela (el vigía de contexto) pasó de «reentrada» a «acecho». No frena ni autoriza nada.

## 4. Marcador (señales con datos nuevos)
- Con el programa arreglado, el resumen marca GIRO↓ como «prometedora» y GIRO↑ como «al revés». **No me fío:** cuando lo comparé con los mismos fondos sin señal (25-dic), ninguna tenía señal propia, y el mercado viene de una caída.
- **SUELO:** 21 casos cerrados en este marcador. Pocos; solo orientativo.
- Nada más ha cambiado. **Cesta semanal:** mejor que el S&P en 6 de 16 semanas.

## 5b. Fondeo

### Reto en la sombra (desde el 9-nov, al 1 %)
- Saldo **−2,2 %**, peor momento −2,6 %. Objetivo +10 %, suelo de The5ers −6 %.
- Cerradas desde el 11-dic (aprox.): dos caídas buenas (Nasdaq +1,46 R y S&P +1,23 R) y un stop en EUR/JPY (−1,12 R). «R» = lo que se arriesga en una operación.
- ⚠️ **Tres operaciones abiertas a la vez** según mi relleno: Nasdaq (mínimo + verde), caída Nasdaq y caída S&P. Si saltan las tres, se pierde cerca de un 2 %. **Míralo en MT5:** mi relleno puede equivocarse.
- **Las dos caídas, dentro de lo normal:** las 20 últimas dan −0,07 R en el Nasdaq (alarma por debajo de −0,14) y +0,08 R en el S&P (alarma por debajo de −0,20).

### Ideas nuevas de hoy
- **F-058** (elegida): qué riesgo poner en el reto si, al quemar, pagas otra cuota y repites.
- **F-059:** ¿las compras de caída al abrir el domingo salen peor? Pendiente.
- **F-060:** motor aparte en el Nasdaq, comprar cuando el día cierra en lo más bajo. Pendiente.

### Resultado de F-058 (The5ers, cuenta simulada hora a hora, 2003-2022)
| Riesgo por operación | Fondeado en 3 meses | Fondeado en 1 año | Cuotas pagadas el primer año |
|---|---|---|---|
| 1 % fijo | casi nunca | 3-4 de cada 10 | 1,3-1,6 |
| 2 % fijo | 1-2 de cada 10 | 6-8 de cada 10 | 1,9-2,4 |
| **Según el colchón** (el actual) | 2 de cada 10 | 4-6 de cada 10 | 1,6-1,8 |
| 3 % fijo | 3 de cada 10 | 8 de cada 10 | 2,1-2,8 |

(«Según el colchón» = arriesgas más cuanto más lejos estás del suelo. Los rangos salen de dos épocas y dos formas de contar las pérdidas abiertas.)

- Con el riesgo según el colchón, en **2023-26** (época buena): 4 de cada 10 en 3 meses, 8-9 de cada 10 en un año, 1,1 cuotas.
- **El 3 % es más rápido, pero no pasa mi listón.** Pedí no pagar más de 0,3 cuotas extra por cuenta conseguida, y en 2003-18, contando las pérdidas de la forma más dura, paga 0,47 más. Por eso **no lo propongo** y no he mirado su resultado en 2023-26.
- Con 3 %, **dos fallos seguidos desde el inicio queman la cuenta**. En 2003-15 el sistema no tenía ventaja: ahí aprobar antes es sobre todo suerte, pagada con cuotas.
- **Lo que sí queda claro:** al 1 % en el reto se tarda muchísimo (la mitad de los intentos, más de 13 meses).
- Límites: la regla exacta de la pausa diaria de The5ers no está confirmada, y los intentos se solapan (son muchos menos casos de los que parecen). La web oficial da apalancamiento 1:30 y dice que la pausa diaria no cierra la cuenta ([The5ers, Hyper Growth](https://the5ers.com/faqs/how-does-the-hyper-growth-program-work/)). No dice cómo se calcula el 3 %; webs de terceros no se ponen de acuerdo ([fxempire](https://www.fxempire.com/prop-firms/the5ers/rules), [proptradingvibes](https://proptradingvibes.com/blog/the5ers-daily-loss-limit)).

## 6. Propuestas para Pe
1. **Lanzar la terminal a mano el domingo 3** (GitHub → Actions → «Terminal PeVR» → «Run workflow»). El sábado no vale sin el arreglo (`agente/parche_viernes_festivo.md`). **Por qué:** sin esto se pierde la semana 53 de tu único registro real. **Lo desmentiría:** que `track_record.json` siga sin «2026-W53» después.
2. **Antes de pagar ninguna cuota:** mirar que el robot tenga puesto «Riesgo según el colchón» y no 1 % fijo, y preguntar a The5ers cómo calculan la pausa del 3 %. **Por qué:** al 1 % el reto se eterniza. **Lo desmentiría:** que la regla real de la pausa sea más dura (entonces rehago las cuentas).

## 7. Lo que necesito de Pe
- Lanzar la terminal el domingo 3.
- Mirar en MT5 qué tiene abierto el robot y con qué riesgo.
