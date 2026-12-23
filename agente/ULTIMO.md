# Informe del compañero — 2026-12-22

## En una frase
No salta ningún escalón del Plan de rebajas; en la sombra del fondeo hay **dos caídas abiertas** (una nueva, del Nasdaq), reconstruidas con datos de recambio porque los de siempre siguen parados.

## 1. ¿Funciona todo? (vigilante)
- 🟢 La terminal acabó bien. Los avisos «nuevos» de `^NDX`, `^RUT`, `^DJI` y VUG son los de costumbre y no afectan al plan.
- 🔴 Sigue igual desde el 22-nov: el **Plan de rebajas no sigue al Nasdaq** (arreglo de 1 línea en `agente/parche_nasdaq_plan_rebajas.md`).
- 🟠 El proveedor gratuito de velas de 1 minuto para el fondeo **no publica desde el 12-dic** (último dato: 11-dic). Es cosa suya, no de tu MT5. Ver punto 5b.
- 🟠 Sigue igual: `preparar.py` vuelve roto cada mañana; arreglado para hoy.

## 2. El Plan de rebajas (se actúa con el cierre del día en que salta)
- **S&P −10 %** (703,46): comprado el 20-nov en x3 y pasado a normal el 23-nov.
- **S&P −15 %** (664,38): no tocado. Falta **−8,8 %**.
- **S&P −20 %** (625,30): no tocado. Falta −14,2 %.
- **Nasdaq −25 %** (572,14): no tocado. Falta cerca de −15 % (cálculo mío; la terminal no lo lleva).
- **Con el cierre de hoy no hay nada que hacer.**

## 3. Qué dice hoy la terminal
El S&P está un 6,5 % bajo su máximo y el Nasdaq un 12,1 % (ayer 11,0 %), con el miedo bajo (VIX 17,4) y sin pánico. El dinero entre sectores pasa de «mixto» a **«solo tecnología»** (2 sectores con dinero entrando, 5 saliendo): el mercado se apoya en menos patas. El Centinela sigue en REENTRADA; bono a 10 años 5,01 % (tu línea, 4,5 %) y MOVE 86,9.

## 4. Marcador
Sin cambios de fondo. **GIRO↓** sale «prometedora» (acierta 77 %) y **GIRO↑** «al revés», pero al restar lo que hacían esos fondos sin señal la ventaja desaparecía (comprobado el 18-dic). No te fíes de ninguna de las dos.

## 5. Investigación
Hoy no toca (viernes).

## 5b. Fondeo

### Cómo he reconstruido la sombra
Como faltan los datos del 14 al 22-dic, los he rellenado con precios por horas de Yahoo (futuros del S&P y Nasdaq). **Es una aproximación.** Los cierres cuadran con los índices reales (diferencia máxima 0,1 %). Probé el mismo método en noviembre, donde sí tengo datos buenos:
- **Caídas:** repite 5 de las 6 entradas. Fiable.
- **Mínimo + Flujo verde:** repite 7 de 9, pero se inventa 3. Poco fiable, sobre todo en EUR/JPY (Yahoo no da volumen).

### Reto en la sombra (desde el 9-nov, 1 % por operación)
- Saldo aproximado: **−1,2 %** contando lo abierto a precio actual (el peor momento sigue siendo −2,6 %). El −2,1 % que da el archivo base está anticuado.
- **Caída del Nasdaq del 10-dic:** cerrada en el objetivo completo (+1,5 veces el riesgo), entre el 18 y el 21-dic.
- **Caída del S&P del 11-dic:** abierta. Ya cobró la primera mitad; la otra está protegida al precio de entrada. Por el límite de 10 días se cerraría hacia el 25-28 dic.
- **Caída del Nasdaq del 22-dic (nueva, sobre las 17:11 de Madrid):** abierta, casi en el precio de entrada.
- Mínimo + Flujo verde: no veo señales nuevas del 14 al 22-dic (dato poco fiable, ver arriba).

### Vigilancia de las caídas
Las dos **dentro de lo normal** (media de las 20 últimas: Nasdaq −0,06, S&P +0,05; la alarma saltaría con −0,14 y −0,20). Las nuevas desde el 9-nov son solo 4 y 3: no dicen nada todavía.

### La idea del día
Tres nuevas:
- **F-052:** ¿la señal rinde más si solo un índice rompe su suelo y el otro aguanta?
- **F-053:** que el robot cierre todo en cuanto el saldo, contando lo abierto, llegue al +10 %. Pendiente.
- **F-054:** la caída aplicada al oro. Pendiente.

Probada **F-052: descartada.** El resultado cambia de signo según los años en el Nasdaq, y en 2019-22 hay solo 10-14 casos (con menos de 30 no hay conclusión). El sistema se queda como está. Van 24 ideas probadas.

## 6. Propuestas para Pe
1. **Aplicar el arreglo del Nasdaq** (`agente/parche_nasdaq_plan_rebajas.md`). **Por qué:** sin él la terminal no avisa de los escalones del Nasdaq. **Lo desmentiría:** que tras aplicarlo `plan_rebajas_estado.json` siga sin «QQQ».

## 7. Lo que necesito de Pe
Mirar en MT5 (la demo) si el robot tiene abiertas **la caída del S&P del 11-dic y la del Nasdaq del 22-dic**, y si cerró con ganancia la del Nasdaq del 10-dic. Dímelo en `agente/notas_de_pe.md` con un «sí» o «no»: es la mejor forma de saber si mi reconstrucción vale.
