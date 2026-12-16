# Informe del compañero — 2026-12-15 (martes, modo FONDEO)

## En una frase
El S&P cerró ayer y hoy por debajo del mínimo del 20-nov: **nuevo mínimo cerrado de esta caída, −11,9 % desde su máximo** (unos 688,5). **No salta ningún escalón del Plan de rebajas hoy** (el siguiente, S&P −15 %, está en 664,38, a −3,5 %). En fondeo, la idea de hoy (F-046, hora de entrada) queda descartada.

## 1. ¿Funciona todo? (vigilante)
- 🟢 La terminal acabó bien y todos los archivos clave llevan fecha 15-dic (el del bono, 14-dic, es normal).
- 🟠 Aviso nuevo e inocuo: el cierre del 15-dic de VUG se rehízo con barras de 1 hora porque Yahoo aún no daba la barra diaria. Es el mismo tipo de aviso de siempre; no cambia nada.
- 🔴 Sigue igual desde el 22-nov: el Plan de rebajas **no sigue al Nasdaq** (`rotacion.py` línea 24900; parche de 1 línea listo en `agente/parche_nasdaq_plan_rebajas.md`). Hoy importa un poco más: el QQQ está a −2,6 % del escalón de −20 % (610,29), que ya tocó el 20-nov y por tanto **no cuenta otra vez**; el siguiente (−25 %, 572,14) está a −8,6 %. La terminal no avisaría sola.
- 🟠 Sigue igual: el cable guarda solo 60 fechas (línea 3031) y `preparar.py` vuelve roto cada mañana (22.º día; lo parcheé y re-ejecuté).
- 🟠 Nuevo (comprobado hoy): las velas de 1 minuto de OANDA acaban el **11-dic a las 22:59 (Madrid)**. El «reto en la sombra» de abajo **no ve el lunes 14 ni el martes 15**; si el robot abrió algo, no sale. El estado que ves es el del viernes.

## 2. El Plan de rebajas (una línea por escalón)
- S&P −10 % (703,46): comprado el 20-nov en x3 y pasado a normal el 23-nov. Cada escalón cuenta una vez por caída: no hay nada nuevo aunque el S&P esté ahora más abajo.
- S&P −15 % (664,38): falta −3,5 %. S&P −20 % (625,30): falta −9,2 %.
- Nasdaq (QQQ ≈ 626, −17,9 %): −20 % ya tocó (20-nov). −25 % a −8,6 %. **Cálculo mío** (la terminal no lo lleva).
- **Nada que actuar con el cierre de hoy.**

## 3. Qué dice hoy la terminal
- Respecto a máximos: SPY −11,9 %, QQQ −17,9 %, DIA −12,3 %, IWM −15,7 %, RSP −7,5 %. VIX 25,4, VIX/VIX3M 0,98: **sin pánico** (ni agudo ni vivo). Dinero: **VENTA EXTREMA** (8 de 8 sectores sacando dinero; es una pista, no una regla). Centinela LIQUIDEZ. Notas de los índices BAJAS (0-2), solo contexto.
- «Caída en curso»: suelo **46 %** (el 11-dic, 67 %): el «ciclo» ha caído de 50 a 9 y el «miedo» sigue en 84. Recesión 1 %.
- Bono a 10 años 4,859 % (14-dic; −24 pb en un mes; la línea de Pe, 4,5 %, a 36 pb), MOVE 92,4 (más alto que el 77 % de los días del año). Dato a vigilar, no una bala.
- **Lo que se le puede pasar a Pe:**
  1. **Rompió el suelo.** El 11-dic anoté que, si el SPY cerraba por debajo de ≈ 689,5, el «se fue el pánico» se anulaba y el «miedo» bajaba a 47-52 %. Ha cerrado por debajo y el «miedo» **sigue en 84 %**: mi lectura del código no se cumplió, no sé aún por qué (no lo he investigado hoy). El suelo del 46 % baja solo por el ciclo.
  2. **Se resuelve I-011** (¿qué pasa cuando el S&P vuelve al primer suelo?): esta vez **no aguantó**, lo perforó (−1,3 % bajo el mínimo del 20-nov). Es un solo caso; no concluye nada, lo uso para la I-011 del viernes.
  3. **La caída se ha ensanchado más:** RSP −7,5 % (el 4-dic estaba en −2,0 %) y IWM −15,7 %. Ya no es una caída solo de grandes tecnológicas.

## 4. Marcador (qué señales van funcionando con datos nuevos)
Precios al día. Con menos de 30 casos, orientativo. GIRO↓ 41 casos (acierta 76 %) y GIRO↑ 42 (21 %) parecen buenas y malas, pero el viernes 11-dic comprobé que restando lo que esos mismos activos hacían sin señal **no queda señal propia**. SUELO/EARLY/0/3 han vuelto a enfriarse (SUELO ahora t 0,4, 23 casos; 35 % de acierto): era un solo rebote. CAPITUL, CLÍMAX: nada. Señales del plan (20-nov): se miden a 20 sesiones ~22-dic. Cesta semanal: mejor que el SPY 6 de 15 semanas, sin conclusión.

## 5b. Fondeo
**Reto en la sombra (desde el 9-nov, plan entero, 1 %; datos hasta el 11-dic, ver aviso del punto 1):** saldo −2,07 %, peor momento −2,57 %, objetivo +10 %. 15 operaciones cerradas, ninguna abierta *en lo que veo*. Dos pérdidas gordas seguidas fueron el 17-nov (SPX y NAS caída) y el 9-dic (SPX). EUR/JPY: 2 ganadas, 1 perdida.
**Vigilancia de la caída (F-021):** Nasdaq: R medio de las 20 últimas −0,09 (histórico +0,12), 3 nuevas, R −0,05; S&P: +0,01 en las 20 últimas, 3 nuevas con R −0,52. **Dentro de lo normal, sin ⚠️.**
**Tres ideas nuevas mías (escritas antes de probar):** F-046 hora de entrada (dentro o fuera de la sesión de Nueva York); F-047 cerrar si a las 48 h no ha tocado +0,3 R; F-048 pausar el día al −2 % en vez del −3 %.
**Elegida y resultado: F-046 → DESCARTADA.** Motor 1 (S&P+Nasdaq): aprender, dentro de NY +0,065 R (N 291) frente a fuera +0,022 (N 170); comprobar, dentro +0,016 (N 78) frente a fuera +0,093 (N 44): **cambia de signo**. Caída: aprender 0,088 frente a 0,077 (igual); comprobar dentro +0,009 (N 97) frente a fuera +0,281 (N 76); en 2023-hoy dentro +0,207 frente a fuera +0,140. No hay diferencia estable: la hora no importa. Caja no abierta. 2 variantes. Ideas de fondeo probadas: 22. Script y resumen en `agente/fondeo/estudios/F-046.*`.

## 6. Propuestas para Pe
1. **Aplicar el parche del Nasdaq** del plan de rebajas (`agente/parche_nasdaq_plan_rebajas.md`, 1 línea): con la caída ensanchándose, el −25 % del QQQ (572,14) sería el siguiente escalón y la terminal no lo avisaría. Lo desmentiría: que `plan_rebajas_estado.json` siga sin «QQQ» tras aplicarlo.
2. (Fondeo) **Comprobar en su gráfico de MT5** si el robot abrió algo el lunes 14 o hoy martes: mis datos de minutos acaban el 11-dic.

## 7. Lo que necesito de Pe
- Si el robot tiene algo abierto o cerró algo el 14 o 15-dic (saldo aproximado).
- Sigue sin respuesta: parche del Nasdaq, cable de 60 fechas y arreglo de `preparar.py`.
