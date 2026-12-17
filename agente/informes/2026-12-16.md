# Informe del compañero — 2026-12-16 (miércoles, modo DIARIO)

## En una frase
Hoy el mercado ha rebotado un poco (S&P −10,9 % desde su máximo, ayer −11,9 %) y **no salta ningún escalón del Plan de rebajas**. Lo nuevo: la pestaña «Caída en curso» ha bajado la probabilidad de suelo del 46 % al 28 %, porque el «miedo» ha pasado de 84 a 47.

## 1. ¿Funciona todo? (vigilante)
- 🟢 La terminal acabó bien y todos los archivos clave llevan fecha 16-dic (el de la cesta semanal, 11-dic, es normal: se actualiza los viernes). Sin avisos nuevos.
- 🔴 Sigue igual desde el 22-nov: el Plan de rebajas **no sigue al Nasdaq** (`rotacion.py` línea 24900; parche de 1 línea en `agente/parche_nasdaq_plan_rebajas.md`). `plan_rebajas_estado.json` sigue trayendo solo el S&P.
- 🟠 Sigue igual: el cable guarda solo 60 fechas (línea 3031) y `preparar.py` vuelve roto cada mañana (23.º día; lo he parcheado y re-ejecutado, el marcador de abajo ya es el bueno).
- 🟠 Sigue igual: las velas de 1 minuto de OANDA acaban el 11-dic (afecta a la sombra de fondeo, no se mira hoy).

## 2. El Plan de rebajas (una línea por escalón)
- S&P −10 % (703,46): comprado el 20-nov en x3, pasado a normal el 23-nov. Cuenta una vez por caída.
- S&P −15 % (664,38): falta −4,6 %. S&P −20 % (625,30): falta −10,2 %.
- Nasdaq (QQQ ≈ 639, −16,2 %): −20 % ya tocó el 20-nov. El siguiente, −25 % (572,14), está a −10,5 %. **Cálculo mío** (la terminal no lo lleva).
- **Nada que actuar con el cierre de hoy.**

## 3. Qué dice hoy la terminal
- Respecto a máximos: SPY −10,9 %, QQQ −16,2 %, DIA −11,9 %, IWM −14,7 %, RSP −6,8 %. VIX 23,8; VIX/VIX3M 0,97: **sin pánico**. Dinero: **VENTA EXTREMA** (7 de 8 sectores sacando dinero; pista, no regla). Centinela LIQUIDEZ. Notas de índices BAJAS (0-2), solo contexto.
- Bono a 10 años 4,895 % (la línea de Pe, 4,5 %, a 39 puntos básicos; −23 en un mes). MOVE 86,6 (más alto que el 74 % de los días del año). Dato a vigilar, no una bala.
- **Lo que se le puede pasar a Pe:**
  1. **El «miedo» de «Caída en curso» se ha hundido de 84 a 47** y el suelo de 46 % a 28 % (ciclo 9). Es lo que anoté el 11-dic que pasaría si el S&P cerraba bajo el mínimo del 20-nov, pero llegó un día tarde (el 15-dic ya había cerrado bajo él y seguía en 84). No sé por qué el retraso; no lo he investigado. Dicho en llano: la terminal ahora da **menos de 3 de cada 10** a que el suelo ya esté hecho. Es una estimación del propio sistema, no un dato probado (I-010 mostró que el 84 % no era fiable).
  2. **La caída es ancha, pero hoy aguantó:** el rebote fue general (IWM +1,0 pts, RSP +0,7, SPY +1,0). Con un solo día no se concluye nada.
  3. **Los semis vuelven a encender señales** (GRADUADO en SMH, SOXX, QTUM, BOTZ; 0/3 en SOXX; EARLY en SMH y SOXX), junto con GIRO en oro, plata e IBIT. Es el mismo tipo de «suelo» que se apagó el 9-dic: caso nuevo para el marcador, nada más.

## 4. Marcador (qué señales van funcionando con datos nuevos)
Precios al día (con el arreglo de `preparar.py`). GIRO↓ 40 casos, acierta 78 % (IC 62–88), exceso frente al SPY t 3,2; GIRO↑ 43 casos, acierta 21 %, t −3,1: parecen buenas, pero el 11-dic comprobé que restando lo que esos activos hacían sin señal **no queda señal propia**. EARLY 15 casos, t −2,0 (va al revés, orientativo). SUELO 23 casos, t 0,4; 0/3 y CAPITUL, CLÍMAX: nada. Señales del plan (20-nov): a 20 sesiones desde ~22-dic. Cesta semanal: mejor que el SPY 6 de 15 semanas, sin conclusión.

## 6. Propuestas para Pe
1. **Aplicar el parche del Nasdaq** del plan de rebajas (`agente/parche_nasdaq_plan_rebajas.md`, 1 línea). Si el QQQ llegara a 572,14, la terminal no lo avisaría. Lo desmentiría: que `plan_rebajas_estado.json` siga sin «QQQ» tras aplicarlo.
2. (Ya dicha) Subir el arreglo de `preparar.py` (línea 237) para que el marcador no salga congelado.

## 7. Lo que necesito de Pe
- Sigue sin respuesta: parche del Nasdaq, cable de 60 fechas, arreglo de `preparar.py`, y si el robot de MT5 abrió o cerró algo desde el 11-dic (mis minutos acaban ahí).
- El viernes 18-dic toca I-011 (¿aguanta el suelo del S&P tras un rebote?); el S&P ya lo perforó una vez.
