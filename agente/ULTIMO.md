# Informe del compañero — 2026-12-24

## En una frase
⚠️ Las tablas de fondeo que te venía dando eran **demasiado optimistas**: había un fallo en la herramienta, y con la cuenta bien hecha se quema bastante más.

## 1. ¿Funciona todo? (vigilante)
- 🟢 La terminal acabó bien, con datos al día y sin avisos nuevos.
- 🔴 Sigue igual desde el 22-nov: el **Plan de rebajas no sigue al Nasdaq** (arreglo de 1 línea en `agente/parche_nasdaq_plan_rebajas.md`).
- 🔴 **Nuevo:** las tablas de fondeo se dejaban operaciones (punto 5b).
- 🟠 Sigue igual: las velas de 1 minuto están paradas desde el 11-dic (uso un relleno aproximado) y `preparar.py` (el que calcula el marcador) vuelve roto cada mañana; arreglado para hoy.

## 2. El Plan de rebajas (se actúa con el cierre del día en que salta)
- **S&P −10 %** (703,46): comprado el 20-nov en x3 y pasado a normal el 23-nov.
- **S&P −15 %** (664,38): no tocado. Falta **−10,2 %**.
- **S&P −20 %** (625,30): no tocado. Falta −15,5 %.
- **Nasdaq −25 %** (572,14): no tocado. Falta cerca de −16 % (cálculo mío; la terminal no lo lleva).
- **Con este cierre no hay nada que hacer.**

## 3. Qué dice hoy la terminal
El S&P está un 5 % bajo su máximo y el Nasdaq un 11 %. El miedo sigue bajando (VIX, el «índice del miedo», en 14,8) y no hay pánico. El dinero vuelve a «sale de todo» (ayer «solo tecnología»): 2 sectores con dinero entrando y 5 saliendo. El Centinela sigue en REENTRADA. Bono a 10 años 5,03 % (le faltan 0,53 puntos para tu línea de 4,5 %) y MOVE 83, sin tensión.

**Lo que se te puede pasar:** hoy nada fuera de lo normal.

## 4. Marcador
Sin conclusiones nuevas. **GIRO↓** acierta 7 de cada 10 (38 casos) y **GIRO↑** solo 2 de cada 10 (41 casos). Ya lo medimos: al restar lo que hacían esos fondos sin señal, la ventaja desaparecía. Cesta semanal: mejor que el S&P en 6 de 16 semanas.

## 5. Investigación
Toca en la sesión semanal (tengo pendiente la idea I-012).

## 5b. Fondeo

### Reto en la sombra (desde el 9-nov, 1 % por operación)
- Saldo aproximado **−0,8 %** y peor momento −2,6 % (contando las abiertas al precio de ayer).
- Desde el 11-dic son datos de relleno, no las velas buenas.
- Cerradas nuevas: la caída del Nasdaq del 10-dic (ganó, +1,5 veces lo arriesgado).
- Abiertas: caída del S&P (11-dic) y caída del Nasdaq (22-dic), las dos en ganancia.
- Vigilancia de las caídas: dentro de lo normal (no se apaga nada).

### El fallo que he encontrado
La herramienta **borraba las operaciones que cierran en sábado o domingo** (casi siempre un stop al abrir el domingo). Eran 91, casi todas pérdidas. Además la tabla no contaba las pérdidas que todavía no están cerradas.

He montado una cuenta simulada hora a hora, como la vería la firma. The5ers con riesgo «según el colchón»:

| | Antes te dije | Ahora |
|---|---|---|
| Época mala (como 2016-22): se quema | 2 de cada 10 | **5 de cada 10** |
| Época mala: aprueba en 3 meses o menos | 3 de cada 10 | **2 de cada 10** |
| Época buena (como 2023-26): se quema | 0 | **0 o 1 de cada 10** |
| Época buena: aprueba en 3 meses o menos | 6 de cada 10 | **4 de cada 10** |
| Época buena: aprueba en 12 meses o menos | 10 de cada 10 | **7 a 9 de cada 10** |

- En FTMO, en época mala, se quema 5 de cada 10 (antes 2).
- Con 1 % fijo en The5ers se quema menos (de 3 a 4 de cada 10 en época mala), pero es lento: la mediana (la mitad tarda menos, la mitad más) es de 9 meses.
- En 2003-15, sin ventaja, se quema 7 de cada 10.
- El sistema es el mismo. Lo que estaba mal era la cuenta de los retos.

### Ideas de hoy
- **F-055 (mía):** limitar el riesgo abierto a la vez.
- **F-056 (mía):** ver si rinden peor las entradas con el stop lejos. Pendiente.
- **F-057:** un efecto de calendario japonés en el dólar/yen. Pendiente.

**Probadas:**
- **Limitar el riesgo abierto: descartada.** La versión más dura casi no quema, pero es trampa: deja la cuenta atascada cerca del suelo sin aprobar nunca.
- **Cerrar todo al llegar a +10 % (F-053): sirve.** Contando también lo que está abierto. En The5ers, aprobar en 3 meses o menos sube de 4 a 5 de cada 10 en época buena y de 2 a casi 3 en la mala. La mediana baja cerca de 1 mes. No sube la quema. En FTMO casi no cambia nada. **Candidata para demo.**

**Ojo:** son simulaciones con intentos que se solapan mucho, así que las cifras son aproximadas. La regla exacta de la pausa diaria de The5ers no la he podido confirmar en su web oficial ([fuente no oficial](https://proptradingvibes.com/blog/the5ers-drawdown-rules)).

## 6. Propuestas para Pe
1. **Que el robot cierre todo al llegar a +10 %** (ganancia cerrada más abierta). **Por qué:** se aprueba algo antes y no tiene números que ajustar. **Lo desmentiría:** que en demo el cierre de golpe salga bastante por debajo del +10 % (precios peores al cerrar).
2. **Aplicar el arreglo de las tablas** (`agente/parche_fondeo_finde.md`, 2 líneas) y **rehacer tus cuentas antes de pagar ninguna cuota.** **Lo desmentiría:** que tras aplicarlo `fondeo_base.md` no muestre quema 31 en The5ers 2016-22.

## 7. Lo que necesito de Pe
- ¿Tu robot ya cierra todo al llegar al objetivo? ¿Qué riesgo tiene puesto?
- Mira en MT5 si tiene abiertas la caída del S&P del 11-dic y la del Nasdaq del 22-dic.
- Apúntalo en `agente/notas_de_pe.md`.
