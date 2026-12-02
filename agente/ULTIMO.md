# Informe del compañero — 2026-12-01 (martes, modo FONDEO)
## En una frase
El 1-dic el QQQ cerró en **670,01**, por encima de la línea de **659,92** donde el plan pasa a normal lo comprado en x3 del Nasdaq (se actúa con el cierre del 1-dic), y la terminal no lo avisa porque sigue sin calcular el Nasdaq. Además, la terminal **no corrió con el cierre del 1-dic**: la última ejecución es del 2-dic a las 12:48 de Nueva York, con la sesión abierta (datos de ese día a medias).

## 1. ¿Funciona todo? (vigilante)
🟠 Hay tres cosas, ninguna rompe el sistema:
- 🟠 **Falta la ejecución del cierre del 1-dic.** Las ejecuciones guardadas son del 1-dic a las 11:13 UTC (cierre del 30-nov) y del 2-dic a las 17:48 UTC (a media sesión). El bono, el cable y el resto no tienen fila del 1-dic. Consecuencias: las señales del 1-dic no se grabaron, y las del 2-dic son provisionales (ejemplo: VIX 18,69 en la terminal, el cierre del 1-dic fue 19,26).
- 🟠 **Cable de señales: ya con 60 fechas** (`rotacion.py` 3031, `[-60:]`). La próxima ejecución borra la más antigua (13-ago). Para cálculos largos, reconstruyo desde git.
- 🔴 **Sigue (10.º informe, desde el 20-nov): el Plan de rebajas no calcula el Nasdaq** (`rotacion.py` 24898 `d = (daily or {}).get(sym)`: el QQQ no está en `daily`; el arreglo es el de las líneas 20779 y 23052, que leen `OPER_QQQ["d"]`). Hoy se nota de verdad: ver apartado 2.
- 🟠 Pequeñas (PSCF, PSCD, PSCU) sin el cierre del 2-dic: normal por ser media sesión.
- `preparar.py`: la máquina volvió a restaurar el fallo (13.º día); parcheado (línea 237) y repetido; el marcador lleva precios al día.

## 2. El Plan de rebajas
| Escalón | Línea | Estado |
|---|---|---|
| S&P −10 % x3 | 703,46 | comprado el 20-nov; pasó a normal el 23-nov |
| Nasdaq −20 % x3 | 610,29 | tocó el 20-nov. **Pasa a normal con cierre ≥ 659,92: el QQQ cerró el 1-dic en 670,01 → toca** (ayer 30-nov estaba a +0,27 %). Hoy, a media sesión, 668,5 |
| S&P −15 % x3 | 664,38 | SPY 740,6 a media sesión: falta −10,2 % |
| Nasdaq −25 % x3 | 572,14 | falta −14 % |
| S&P −20 % x2 | 625,30 | falta −15,5 % |
| Nasdaq −30 % x2 | 534,00 | falta −20 % |
| Nasdaq −40 % / −50 % | 457,72 / 381,43 | sin tocar (x3 solo con VIX ≥ 40; hoy ~19) |
Hoy no salta ningún escalón nuevo. Lo único pendiente es el paso a normal del QQQ (ya tocaba con el cierre del 1-dic), y hay que mirarlo a mano.

## 3. Qué dice hoy la terminal (datos a media sesión del 2-dic)
- **Pánico:** VIX 18,7, VIX/VIX3M 0,91. Sin pánico vivo ni agudo; «se fue» el 27-nov. Sin eventos.
- **Máximos:** SPY −5,3 %, QQQ −12,5 %, IWM −9,0 %, RSP −1,9 %. El rebote sigue: desde el mínimo del 20-nov, QQQ +10 %.
- **Dinero:** SALE DE TODO (1 sector entra, 4 salen), sin EMPUJE ni VENTA EXTREMA. Centinela LIQUIDEZ. Notas (solo contexto): SPY 3, QQQ 1, DIA 5, IWM 4, RSP 7.
- **Bono a 10 años: 5,07 %** (línea de Pe 4,5 %: a 57 pb, y **sube 17 pb en un mes**: se aleja de la línea). MOVE 91 (percentil 79). Dato a vigilar, no una bala.
Cosas que se pueden pasar por alto:
1. El paso a normal del QQQ (arriba): es la única cosa del plan que hoy requiere mirar a mano.
2. La ejecución del 1-dic falta: el cable no tiene esa fecha y el marcador no medirá nada de ese día.
3. El bono sube mientras la bolsa rebota: el rebote ocurre sin el alivio que Pe esperaba (bono bajo 4,5 %). Aún no está medido (I-008, viernes).

## 4. Marcador (precios al día; n a 20 sesiones)
- GIRO↓ 37 casos, acierta 76 % (IC 60–87), exceso +7,4 pts (t 3,8). GIRO↑ 41 casos, 24 % (IC 14–39), exceso −6,3 (t −3,2). El control de azar del 27-nov mostró que no es señal propia (I-001 cerrada).
- FLOW 18 casos, 78 %; SUELO 20 casos (50 %, exceso +2,7, t 1,5); EARLY 16 casos (25 %): todo «orientativo», con ~15 señales alguna sale bien por azar.
- Señales del plan (NIVEL, PÁNICO, BALA…): se miden a 20 sesiones desde ~22-dic. Cesta semanal: mejor que el SPY 5 de 13 semanas.

## 5b. Fondeo (reto en la sombra + idea del día)
**Reto en la sombra (desde 9-nov, plan entero al 1 %, caídas a medio riesgo):** saldo **−0,6 %**, peor momento −1,57 %, objetivo +10 %. 11 operaciones, ninguna abierta ahora.
- Nuevas desde el jueves: EUR/JPY 30-nov → 1-dic: **−1,11 R** (stop); las dos caídas abiertas el 26-nov cerraron ganando: Nasdaq **+1,18 R**, S&P **+0,80 R** (a medio riesgo).
- **Vigilancia de la caída (F-021):** Nasdaq, últimas 20 operaciones −0,05 R (normal en la historia: bajo 0 el 26 % del tiempo); S&P +0,12 R. Sin ⚠️.
**Ideas nuevas (escritas antes de probar):** F-030 hora de entrada (sesión NY frente a resto) · F-031 peso en el cambio de mes · F-032 overnight (apunto de antemano que los costes se lo comerán). Y pendiente de la lista de partida: F-024, F-028, F-025 (EUR/JPY al revés: se descarta con una frase, porque desde 2023 gana +0,27 R y darle la vuelta perdería justo ahí).
**Elegida: F-029 — segunda caída a peso reducido, DESCARTADA.** 225 de 424 caídas del Nasdaq y 269 de 348 del S&P entran con la otra abierta, y esas **no rinden peor** (S&P +0,14 R frente a −0,04 R de las primeras; Nasdaq +0,12 frente a +0,13). En los retos de The5ers, bajarlas a 0,25 no baja la quema (52→53 % en 2003-15, 24→25 % en 2016-22) y frena (≤12 m: 46→43 y 69→63). Peor día 3,65→3,37 %. No se adopta. Contador: 16 ideas probadas. Variantes miradas: 2.

## 6. Propuestas para Pe
1. **Arreglar el Nasdaq del Plan de rebajas** (`rotacion.py` 24898, como 20779/23052). Hoy ya hizo que el paso a normal del QQQ pasara sin aviso. Lo desmentiría: que «Hoy» muestre filas del Nasdaq y avise.
2. **Mirar por qué no corrió la terminal con el cierre del 1-dic** y ampliar el cable de 60 fechas (`rotacion.py` 3031). Lo desmentiría: una ejecución con fecha 1-dic en `salud_build.json`.

## 7. Lo que necesito de Pe
- Comprobar a mano el QQQ del plan (si tienes x3 del escalón −20 %): la regla marca paso a normal desde el cierre del 1-dic. Tú decides.
- Subir el arreglo de `agente/preparar.py` (línea 237: `start=str(desde)` → `start=pd.Timestamp(desde).strftime("%Y-%m-%d")`) o decirme que no importa.
