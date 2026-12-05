# Informe del compañero — 2026-12-04 (viernes, modo SEMANAL)
## En una frase
El viernes cayó la tecnología (Nasdaq −2,6 %, S&P −1,5 % en el día) y devolvió todo lo subido en la semana: el S&P cierra igual que el viernes pasado (−0,03 %). No salta nada del Plan de rebajas; lo más cercano es S&P −15 % en 664,38 (falta −8,7 %). Hoy toca estudio: tu línea del bono a 10 años (4,5 %) **no se puede probar** (solo 6 casos en 64 años), pero cuando el bono baja rápido la bolsa suele ir algo mejor después. Es una pista débil: solo vigilar.

## 1. ¿Funciona todo? (vigilante)
- 🟢 El vigilante no marca nada: todo grabado hasta el 4-dic, sin avisos nuevos (la terminal corrió con el cierre).
- 🔴 **Sigue (13.º informe, desde el 20-nov): el Plan de rebajas no calcula el Nasdaq.** `plan_rebajas_estado.json` solo trae el S&P (lo he vuelto a mirar hoy). Causa: `rotacion.py` línea 24900, `d = (daily or {}).get(sym)`: el QQQ no está en `daily`. Arreglo: leer `OPER_QQQ["d"]`, como ya hacen las líneas 20779 y 23052. Consecuencia: la pestaña «Hoy» no enseña los escalones del Nasdaq ni avisará si el QQQ toca el −25 % (572,14).
- 🟠 **Cable de señales:** sigue con 60 fechas (`rotacion.py` 3031, `[-60:]`) y sin la fecha 1-dic. La próxima ejecución borra el 17-ago. Para cálculos largos lo reconstruyo desde git.
- 🟠 **Fila «MOVE» del marcador falsa:** la señal MOVE del 20-nov se mide contra el ticker «MOVE» de Yahoo, que es una acción de 3 dólares, no el índice de volatilidad de bonos. El «8,5 %» de esa fila no significa nada: ignórala.
- `preparar.py`: la máquina volvió a deshacer mi arreglo (línea 237); lo he parcheado otra vez y el marcador lleva precios al día.
- FRED (datos oficiales del bono) no contestó hoy (se quedó sin responder 90 s). No afecta a la terminal; para el estudio usé el mismo 10 años de Yahoo que usa tu terminal.

## 2. El Plan de rebajas
| Escalón | Línea | Estado |
|---|---|---|
| S&P −10 % x3 | 703,46 | comprado el 20-nov; a normal el 23-nov |
| Nasdaq −20 % x3 | 610,29 | tocó el 20-nov; a normal con el cierre del 1-dic (QQQ 670,01 ≥ 659,92). La terminal no lo muestra |
| S&P −15 % x3 | 664,38 | SPY 728,08: falta −8,7 % |
| Nasdaq −25 % x3 | 572,14 | QQQ 654,41: falta −12,6 % |
| S&P −20 % x2 | 625,30 | falta −14,1 % |
| Nasdaq −30 % x2 | 534,00 | falta −18,4 % |
| Nasdaq −40 % / −50 % | 457,72 / 381,43 | sin tocar (VIX 21,7, lejos del 40) |
Hoy no salta ningún escalón y no hay pasos a normal nuevos. (El QQQ ya pasó a normal el 1-dic; que haya vuelto a 654 no deshace eso.)

## 3. Qué dice hoy la terminal
- **Pánico:** VIX 21,7 (ayer 18,5); VIX/VIX3M 0,96 (ayer 0,91). Sin pánico vivo ni agudo (el pánico empieza en 1,10). Sin eventos hoy.
- **Máximos:** SPY −6,8 %, QQQ −14,2 %, IWM −9,4 %, DIA −6,8 %, RSP −2,0 %, MAGS −12,5 %.
- **Dinero:** MIXTO (3 sectores entran, 4 salen), sin EMPUJE ni VENTA EXTREMA. Centinela LIQUIDEZ. Notas (solo contexto, no son orden): SPY 2, QQQ 3, DIA 5, IWM 4, RSP 8.
- **Bono a 10 años: 5,02 %** (línea de Pe 4,5 %: a 52 pb; +13 pb en un mes; lleva 107 sesiones seguidas por encima de 4,5 %). MOVE 90 (percentil 77). Dato a vigilar, no una bala.
Cosas que se pueden pasar por alto:
1. **La caída del viernes fue de pocas empresas grandes.** QQQ −2,64 %, SPY −1,50 %, pero RSP (las 500 con el mismo peso) −0,07 % e IWM (pequeñas) −0,33 %. El oro subió +1,2 % (+3,7 % en la semana). Es contexto: el aviso de rotación ya se descartó como señal.
2. **El miedo sube, pero está lejos de pánico.** VIX/VIX3M pasó de 0,91 a 0,96; «pánico vivo» exige 1,10. Si llega, la terminal lo marcará sola.
3. **El «suelo 72 %» de la pestaña «Caída en curso» descansa en 10 caídas.** Es la media de «ciclo 60 %» y «miedo 84 %»; ese 84 % sale de una tabla fija del Radar con solo 10 casos (el margen real es 49-94 %). Lo reviso el viernes 11-dic (I-010; la regla exacta ya está escrita). No cambia el plan.

## 4. Marcador (precios al día; control de azar repetido hoy)
GIRO↓: 40 casos a 20 sesiones, acierta 70 % (IC 55–82). GIRO↑: 41 casos, 24 % (IC 14–39): va al revés. **Con el control de azar (lo que ya hacían esos mismos activos esas semanas) las dos quedan en cero:** neto −1,7 y −0,1 puntos (t −1,0 y −0,1). Es decir, GIRO no tiene señal propia (I-001, cerrada); era el comportamiento de los chips, la plata y los temáticos. CLÍMAX 34 casos, 62 %, neto −1,0 (sin ventaja).
**Lo único que destaca:** SUELO, EARLY y 0/3 (las señales de «ya tocó suelo») salen por encima de lo que hacían esos activos: neto +3,7 (19 casos, 13 fechas, t por fechas 3,2), +4,6 (16 casos, 12 fechas, t 2,0) y +3,4 (23 casos, 15 fechas, t 1,9). Pero las tres vienen del mismo rebote (el del 20-nov) y entre unas 15 señales alguna sale bien por azar: **solo vigilar**; SUELO se vuelve a mirar a 30 casos (~4-ene). NIVEL / PÁNICO / BALA / SE VA EL PÁNICO: se miden a 20 sesiones desde ~22-dic. **Cesta semanal:** esta semana −0,10 % frente al SPY −0,03 %; mejor que el SPY 5 de 14 semanas.

## 5. Investigación — I-008: el bono a 10 años (tu línea del 4,5 %) y el MOVE
**Pregunta:** ¿cerrar el 10 años por debajo de 4,5 % (o bajar rápido) anticipa subidas de la bolsa? Datos de 1962 a hoy (S&P) y 1999 (Nasdaq). Reglas escritas antes en `ideas.md`. Miré 6 variantes; es la 6.ª idea que pruebo (las 5 primeras, descartadas).
- **La línea del 4,5 % no se puede probar.** Solo hay 6 veces desde 1962 que el bono cerrara por debajo de 4,5 % tras 60 sesiones por encima, y ninguna desde 2007. En 4 de las 6 la bolsa subió entre +5 % y +21 % en tres meses y en 2 quedó igual; un solo caso (oct-1998) pesa mucho. Con 6 casos no se concluye nada. Además, las líneas de 4,0 y 5,0 % dan resultados contrarios entre sí: **no hay un número mágico**.
- **Lo que sí asoma: la velocidad.** Cuando el 10 años baja **40 pb o más en 21 sesiones** (95 veces desde 1962), el S&P ganó de media **+4,2 % en los 3 meses siguientes frente a +2,0 % en un día cualquiera**; subió **74 de cada 100 veces frente a 66**. Mejor que el azar en las 3 partes: antes de 2008 (72 casos, +2,2 puntos, t 2,3), 2008-2018 (14 casos, +1,9, t 0,7) y 2019-hoy (9 casos, +3,1, t 1,5), y en las 7 décadas. Contra un azar más duro (días con la misma caída del S&P) sigue positivo: +2,6 / +3,3 / +1,1.
- **Por qué no es una regla:** fuera de muestra las diferencias no son significativas (t < 2); la caja tiene 9 casos y se exigían 10; con 6 ideas probadas y varias variantes, un resultado así puede ser suerte. Riesgo real: el 26 % de las veces la bolsa estaba más baja a 3 meses, y el peor caso fue −19 % (2008, cuando el bono bajaba por miedo a una recesión). Hoy el 10 años va a +13 pb en un mes: está lejos de ese tipo de bajada.
- **El último caso fue el 5-nov-2026** (el día del susto): 20 sesiones después (hoy) el S&P va −0,7 %. A los 60 días (≈ 2-feb-2027) será el décimo de la caja.
- **MOVE** (volatilidad de bonos entrando o saliendo de su 10 % más alto): nada (sin casos antes de 2008 y +0,7 / −1,4 / +1,1 puntos, sin patrón).
- **Qué hago con ello:** nada que construir. Lo dejo como «solo observar»: si el bono baja ≥ 40 pb en un mes, te lo diré como «dato a vigilar», no como bala. Scripts y resumen en `agente/estudios/i008*.py` y `i008.md`. Contador de ideas probadas: 6.
- **Preparado para el viernes 11-dic (I-010, la tabla del miedo):** ya leí el código y escribí la regla exacta antes de calcular nada. Hallazgo de paso: `_cai_miedo` nunca devuelve el estado «ALIVIO» de la tabla, y «SE FUE» no caduca mientras el S&P no pierda su mínimo previo.

## Semana (27-nov → 4-dic)
- **Mercado:** SPY −0,03 %, QQQ +0,5 %, IWM +0,7 %, RSP +0,6 %, oro +3,7 %. Lunes a jueves subió (SPY hasta 739,18) y el viernes lo devolvió. VIX 23,8 → 21,7. Bono 10 años 4,94 → 5,02 % (+8 pb).
- **Plan de rebajas:** nada saltó. El QQQ pasó a normal con el cierre del 1-dic (se dijo ese día).
- **Marcador:** sin cambios de fondo; GIRO↓/GIRO↑ siguen sin ser señal propia. Cesta semanal: 5 semanas de 14 mejor que el SPY.
- **Propuestas pendientes para que Pe decida** (siguen igual desde hace semanas): (1) arreglar el Nasdaq del plan; (2) ampliar el cable de 60 fechas.

## 6. Propuestas para Pe
1. **Arreglar el Nasdaq del Plan de rebajas** (`rotacion.py` 24900, igual que 20779/23052). Lo desmentiría: que «Hoy» muestre filas del Nasdaq y avise al tocar un escalón.
2. **Ampliar el cable de 60 fechas** (`rotacion.py` 3031). Lo desmentiría: el cable conserva más de 60 fechas tras una ejecución.

## 7. Lo que necesito de Pe
- Subir el arreglo de `agente/preparar.py` (línea 237: `start=str(desde)` → `start=pd.Timestamp(desde).strftime("%Y-%m-%d")`) o decirme que no importa.
- Decidir las dos propuestas de arriba (o decirme que las deje).
