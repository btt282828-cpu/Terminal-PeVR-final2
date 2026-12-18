# Informe del compañero — 2026-12-17 (jueves, modo FONDEO)

## En una frase
Gran rebote: el S&P ha subido cerca de un 3 % en un día (de −10,9 % a **−8,0 %** desde su máximo) y **no salta ningún escalón del Plan de rebajas**. Ojo a un dato que asusta pero es falso: «Caída en curso» dice que la recesión pasa del 1 % al 34 %, y es un **cambio de pregunta de Polymarket**, no un cambio en el mundo.

## 1. ¿Funciona todo? (vigilante)
- 🟢 La terminal acabó bien. Sin `log_fallo`.
- 🟠 **Nuevo, pequeño:** tres índices (`^NDX`, `^RUT`, `^DJI`) no se pudieron refrescar («escala incompatible»). La terminal avisa de que su caída desde el máximo «puede ir 1 sesión vieja». Lo he comprobado para lo que importa: las cifras de hoy de SPY y QQQ (−8,0 % y −12,5 %) coinciden con las barras de 1 hora de Yahoo (SPY ≈ 719,1; QQQ ≈ 667,5). Y VUG con el cierre rehecho con barras de 1 hora (inocuo).
- 🔴 Sigue igual desde el 22-nov (19.º informe): el Plan de rebajas **no sigue al Nasdaq** (`rotacion.py` línea 24900; parche de 1 línea en `agente/parche_nasdaq_plan_rebajas.md`). `plan_rebajas_estado.json` solo trae el S&P.
- 🟠 Sigue igual: el cable guarda solo 60 fechas (línea 3031) y `preparar.py` vuelve roto cada mañana (24.º día; lo he parcheado y re-ejecutado: el marcador de abajo es el bueno).
- 🟠 Sigue igual y empeora: **las velas de 1 minuto de OANDA siguen acabando el 11-dic 21:59**. La sombra de fondeo no ve 14, 15, 16 y 17-dic (justo la bajada a mínimos y el rebote). «Nada abierto» puede ser falso.

## 2. El Plan de rebajas (una línea por escalón)
- S&P −10 % (703,46): comprado el 20-nov en x3, pasado a normal el 23-nov. Cuenta una vez por caída.
- S&P −15 % (664,38): falta −7,6 %. S&P −20 % (625,30): falta −13,0 %.
- Nasdaq (QQQ ≈ 667,5, −12,5 %): el −20 % ya tocó el 20-nov. El siguiente, −25 % (572,14), está a −14,3 %. **Cálculo mío** (la terminal no lo lleva).
- **Nada que actuar con el cierre de hoy.** El mínimo cerrado del S&P fue el 15-dic (688,6; −11,9 %), no llegó a −15 %.

## 3. Qué dice hoy la terminal
- Respecto a máximos: SPY −8,0 %, QQQ −12,5 %, DIA −9,9 %, IWM −12,6 %, RSP −5,2 %. VIX 20,4 (ayer 23,8); VIX/VIX3M 0,93: **sin pánico**. Dinero: **«SALE DE TODO»** pero ya no «venta extrema» (5 de 8 sectores sacando dinero, antes 7). Centinela LIQUIDEZ. Notas de índices BAJAS/FLOJAS (solo contexto).
- Bono a 10 años 4,971 % (sube 8 puntos básicos en el día; la línea de Pe, 4,5 %, a 47 puntos básicos; −13 en un mes). MOVE 87,8. Dato a vigilar, no una bala.
- **Lo que se le puede pasar a Pe:**
  1. **«Recesión 34 %» es un cambio de pregunta, no una noticia.** En `caida_estado.json` la probabilidad de recesión pasa de 1 % a 34 % y el modo de «Caída en curso» de NORMAL a VIGILANCIA. Causa (comprobada hoy en Polymarket y en `rotacion.py` 24300-24341, `_cai_polymarket`): la terminal coge el mercado que acaba más tarde de 45 días. Hasta ayer era «recesión de EE. UU. antes de fin de 2026» (acaba el 31-ene-2027; cotiza 1,2 %: quedan dos semanas, por eso era casi 0). Hoy ha pasado el umbral de 45 días y coge «antes de fin de 2027» (33,5 %). Dicho en llano: **no ha subido el miedo a recesión; antes se medía una pregunta que casi no tenía tiempo de cumplirse**. Los «1-3 %» de las últimas semanas infravaloraban la probabilidad a 12 meses. Y la terminal solo usa esa fuente (sin series FRED). No lo he cambiado.
  2. **El rebote llegó con el dinero todavía saliendo (5 de 8 sectores).** Un día no concluye nada, pero la subida de hoy no la acompaña dinero entrando.
  3. El suelo de «Caída en curso» sube de 28 % a 49 % (ciclo 50, miedo 47): son menos de 5 de cada 10, es una estimación de la propia terminal, no un dato probado.

## 4. Marcador (qué señales van funcionando con datos nuevos)
Precios al día. GIRO↓ 40 casos, acierta 78 % (IC 62–88), t 3,2; GIRO↑ 40 casos, acierta 20 %, t −3,4 («va al revés»): el 11-dic comprobé que restando lo que esos activos hacían sin señal no queda señal propia. EARLY 15 casos, t −2,0; SUELO 23 casos, t 0,4; 0/3 y CAPITUL, CLÍMAX: nada. Las del plan (NIVEL, PÁNICO, BALA del 20-nov): 1-3 casos, a 20 sesiones desde ~22-dic. Hoy otra vez GRADUADO/0/3/EARLY/SUELO en semis y plata (mismo tipo de «suelo» del rebote). Cesta semanal: mejor que el SPY 6 de 15 semanas, sin conclusión.

## 5b. Fondeo (jueves)
- **Reto en la sombra (desde 9-nov, plan entero 1 %, FTMO 1 paso):** saldo **−2,07 %**, peor momento −2,57 %, 15 operaciones cerradas, ninguna abierta **según el archivo, que acaba el 11-dic**. No se puede saber qué hizo el robot el 14-17 dic (el S&P bajó a −11,9 % y rebotó +3 %): una caída del S&P o del Nasdaq pudo entrar y salir. Sigue pendiente que Pe mire MT5.
- **Vigilancia de la caída (F-021):** Nasdaq: R medio de las 20 últimas −0,09 (histórico +0,12), 3 nuevas operaciones con −0,05; S&P: +0,01 (histórico +0,09), 3 nuevas con −0,52. Ambas «dentro de lo normal». Sin ⚠️.
- **Tres ideas nuevas (apuntadas antes de probar, `agente/fondeo/ideas.md`):** F-049 cuándo empezar el reto según lo lejos que esté el Nasdaq de su máximo; F-050 la caída en el Russell (US2000, nunca probado); F-051 la caída que entra el viernes por la tarde (hueco del fin de semana).
- **Elegida: F-049.** Es lo único que Pe puede decidir hoy mismo (cuándo pagar la cuota). **Resultado: descartada.** The5ers con riesgo según colchón, plan entero, un intento por mes. Empezando con el Nasdaq ≥ 8 % bajo su máximo, «pasa en ≤ 6 meses» 45 % frente a 41 % en los inicios de 2003-2018 (+4 puntos; el azar da algo igual 7 de cada 10 veces); la quema, 45 % frente a 44 %. En 2019-22 sale +21 puntos, pero son 18 intentos de solo 2-3 crisis (2020, 2022): no vale. En una frase: **empezar el reto en plena caída ni ayuda ni perjudica de forma demostrable**. Ideas probadas: 23, así que hay que exigir más. Estudio en `agente/fondeo/estudios/F-049.py` y `.md`.
- Una cosa honesta: el script imprimió también la «caja» 2023-hoy (N 3-14, de 2-4 años). No la he usado para decidir y es demasiado pequeña.

## 6. Propuestas para Pe
1. **Aplicar el parche del Nasdaq** (`agente/parche_nasdaq_plan_rebajas.md`, 1 línea). Si el QQQ llegara a 572,14, la terminal no lo avisaría. Lo desmentiría: que `plan_rebajas_estado.json` siga sin «QQQ» tras aplicarlo.
2. **Cambiar cómo elige la terminal el mercado de Polymarket** (`_cai_polymarket`, líneas 24300-24341): coger el que acabe más cerca de 12 meses desde hoy, no «el primero que pasa los 45 días». Sin eso, cada vez que se cumple un plazo la «probabilidad de recesión» pega un salto falso. Lo desmentiría: que el salto del 17-dic corresponda a una noticia real (no lo es: el cambio de mercado lo explica entero).

## 7. Lo que necesito de Pe
- **Mirar en MT5 qué hizo el robot desde el 11-dic** (aperturas y cierres de los cinco gráficos) y, si puedes, decirme cómo actualizar los minutos de OANDA: sin eso, la sombra y el reto de fondeo van a ciegas.
- Sigue sin respuesta: parche del Nasdaq, cable de 60 fechas y arreglo de `preparar.py`.
- Mañana (viernes 18-dic) toca la sesión semanal con I-011 (¿aguanta el suelo del S&P tras un rebote?).
