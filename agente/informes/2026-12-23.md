# Informe del compañero — 2026-12-23

## En una frase
No salta ningún escalón del Plan de rebajas: la bolsa sube y el miedo baja.

## 1. ¿Funciona todo? (vigilante)
- 🟢 La terminal acabó bien, con los datos al día y sin avisos nuevos.
- 🔴 Sigue igual desde el 22-nov: el **Plan de rebajas no sigue al Nasdaq** (arreglo de 1 línea en `agente/parche_nasdaq_plan_rebajas.md`). La terminal no lo marca; lo vigilo yo.
- 🟠 Sigue igual: `preparar.py` (el programa que calcula el marcador) vuelve roto cada mañana; arreglado para hoy.

## 2. El Plan de rebajas (se actúa con el cierre del día en que salta)
- **S&P −10 %** (703,46): comprado el 20-nov en x3 y pasado a normal el 23-nov.
- **S&P −15 %** (664,38): no tocado. Falta **−9,5 %**.
- **S&P −20 %** (625,30): no tocado. Falta −14,9 %.
- **Nasdaq −25 %** (572,14): no tocado. Falta cerca de −15,5 % (cálculo mío; la terminal no lo lleva).
- **Con este cierre no hay nada que hacer.**

## 3. Qué dice hoy la terminal
El S&P subió un 0,8 % y queda un 6 % bajo su máximo; el Nasdaq subió un 1,2 % y queda un 11 % abajo. El miedo cae (VIX, el «índice del miedo», de 17,4 a 15,7) y no hay pánico. El dinero sigue en «solo tecnología» (2 sectores con dinero entrando, 5 saliendo) y el Centinela en REENTRADA. Bono a 10 años 5,03 % (le faltan 0,53 puntos para bajar a tu línea de 4,5 %) y MOVE 85, sin tensión. Las notas de los índices suben un punto: no son señal.

La pestaña «Caída en curso» no cambia: suelo, 5 de cada 10. Su «recesión 3 de cada 10» sigue sin ser comparable con las cifras anteriores al 17-dic (cambió lo que mide).

**Lo que se te puede pasar:**
- El cable trae hoy **«SMH: REBOTE SCORE, mano fuerte sobre la mesa»** (SMH es el fondo de chips). Suena fuerte, pero **no está demostrado**. Es una puntuación que suma varios ingredientes, y algunos de ellos (entrada de dinero, gráfico de rotación) ya los medimos y no ayudan. No la tomes como señal del plan.
- El **«RÉGIMEN»** de hoy no es una novedad: el Centinela lleva en REENTRADA desde el 18-dic y el cable lo repite cada día mientras siga así.

## 4. Marcador (qué señales van funcionando con datos nuevos)
- Las señales de compra de noviembre ya tienen 20 sesiones de recorrido: la del 9-nov (se fue el pánico) va **−3,4 %** y las del 20-nov (S&P −10 % y Nasdaq −20 %, el mismo día) **+1,2 %**. Son **dos momentos**, no una prueba de nada. Estas cifras cuentan la entrada un día después de la señal.
- **GIRO↓** sale «prometedora» y **GIRO↑** «al revés», igual que ayer. Sigue valiendo lo del 18-dic: al restar lo que hacían esos fondos sin señal, la ventaja desaparecía. No te fíes.
- Cesta semanal: mejor que el S&P en 6 de 16 semanas.

## 5. Investigación
Hoy no toca.

## 5b. Fondeo
Hoy no toca (mañana jueves).

## 6. Propuestas para Pe
1. **Aplicar el arreglo del Nasdaq** (`agente/parche_nasdaq_plan_rebajas.md`). **Por qué:** sin él la terminal no te avisará del escalón del Nasdaq −25 %. **Lo desmentiría:** que tras aplicarlo `plan_rebajas_estado.json` siga sin «QQQ».

## 7. Lo que necesito de Pe
Sigue pendiente de ayer: mirar en MT5 (la demo) si el robot tiene abiertas la caída del S&P del 11-dic y la del Nasdaq del 22-dic, y si cerró ganando la del Nasdaq del 10-dic. Apúntalo en `agente/notas_de_pe.md`.
