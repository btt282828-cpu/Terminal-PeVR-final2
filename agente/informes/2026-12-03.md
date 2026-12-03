# Informe del compañero — 2026-12-03 (jueves, modo FONDEO)
## En una frase
Hoy no toca nada del Plan de rebajas: el S&P está a −5,4 % de su máximo y el Nasdaq (QQQ) a −11,9 %, el miedo está tranquilo (VIX 18,5) y la caída de noviembre lleva una semana de rebote. En fondeo, probé frenar el riesgo tras rachas de pérdidas: **empeora el reto** (descartada).

## 1. ¿Funciona todo? (vigilante)
Nada en 🔴 en el vigilante. Pero sigo con avisos míos:
- 🟠 **DIX sin el día de hoy** (última 2-dic): retraso del dato, sin consecuencia para el plan.
- 🔴 **Sigue (11.º informe, desde el 20-nov): el Plan de rebajas no calcula el Nasdaq.** `plan_rebajas_estado.json` solo trae el S&P. Causa: `rotacion.py` ~24898 `d = (daily or {}).get(sym)`: el QQQ no está en `daily` (arreglo: leer `OPER_QQQ["d"]`, como en 20779 y 23052). Consecuencia: el paso a normal del QQQ (tocó con el cierre del 1-dic) no se avisó.
- 🟠 **Falta la ejecución del cierre del 1-dic**: el cable de señales no tiene fecha 1-dic (pasa del 30-nov al 2-dic). La de hoy sí corrió con el cierre (21:51 UTC). El cable sigue en 60 fechas (se cae la más vieja cada día; hoy empieza el 14-ago).
- `preparar.py`: la máquina volvió a deshacer el arreglo (línea 237); lo he parcheado otra vez y el marcador lleva precios al día.

## 2. El Plan de rebajas
| Escalón | Línea | Estado |
|---|---|---|
| S&P −10 % x3 | 703,46 | comprado el 20-nov; a normal el 23-nov |
| Nasdaq −20 % x3 | 610,29 | tocó el 20-nov; a normal desde el cierre del 1-dic (QQQ hoy 672,16 ≥ 659,92). La terminal no lo muestra |
| S&P −15 % x3 | 664,38 | SPY 739,18: falta −10,1 % |
| Nasdaq −25 % x3 | 572,14 | falta −14,9 % |
| S&P −20 % x2 | 625,30 | falta −15,4 % |
| Nasdaq −30 % x2 | 534,00 | falta −20,5 % |
| Nasdaq −40 % / −50 % | 457,72 / 381,43 | sin tocar (VIX 18,5, lejos del 40) |
Hoy no salta ningún escalón y no hay pasos a normal nuevos.

## 3. Qué dice hoy la terminal
- **Pánico:** VIX 18,5; VIX/VIX3M 0,91. Sin pánico vivo ni agudo (se fue el 27-nov). Sin eventos hoy.
- **Máximos:** SPY −5,4 %, QQQ −11,9 %, IWM −9,1 %, RSP −1,9 %, DIA −6,0 %.
- **Dinero:** SALE DE TODO (1 sector entra, 4 salen), sin EMPUJE ni VENTA EXTREMA. Centinela LIQUIDEZ. Notas (solo contexto): SPY 3, QQQ 1, DIA 4, IWM 4, RSP 6.
- **Bono a 10 años: 5,08 %** (línea de Pe 4,5 %: a 58 pb; sube 12 pb en un mes). MOVE 93 (percentil 79). Dato a vigilar, no una bala.
Cosas que se pueden pasar por alto: hoy nada fuera de lo normal, salvo que la bolsa rebota con el bono subiendo, y eso aún no está medido (I-008, el viernes).

## 4. Marcador
GIRO↓ 28 casos con 20 sesiones, acierta 82 % (IC 64–92); GIRO↑ 30 casos, 23 % (IC 12–41): va al revés, pero ya se vio que no es señal propia (I-001). Con unas 15 señales, alguna sale bien por azar. NIVEL/PÁNICO/BALA: se miden a 20 sesiones desde ~22-dic. Cesta semanal: mejor que el SPY 5 de 13 semanas.

## 5b. Fondeo
**Reto en la sombra (desde 9-nov, plan entero al 1 %, caídas a medio riesgo):** saldo **−0,59 %**, peor momento −1,57 %, objetivo +10 %. 11 operaciones, **ninguna abierta**. Desde el martes no hay operaciones nuevas.
**Vigilancia de la caída (F-021):** Nasdaq, últimas 20 operaciones −0,05 R (normal: bajo 0 el 26 % del tiempo en la historia); S&P +0,12 R. Desde que empezó la sombra: Nasdaq 2 operaciones +0,09 R de media, S&P 2 operaciones −0,11 R. Sin ⚠️. Nada de 8 pérdidas seguidas ni −6 %.
**Ideas nuevas (escritas antes de probar):** F-033 frenar el riesgo tras una racha de pérdidas · F-034 la caída en EUR/JPY a su escala · F-035 riesgo que no se pasa del objetivo.
**Elegida: F-033 — DESCARTADA.** Regla: si las 3 últimas operaciones cerradas del plan fueron pérdidas, la siguiente entra a mitad de riesgo (variantes: 2 pérdidas; o parar del todo). Resultado en The5ers: frenar **sube la quema** (24 → 32 % en 2016-22 con el freno de 3) y baja «≤ 12 meses» (69 → 63 %). Recortar el mismo número de operaciones al azar da lo mismo: solo es menos riesgo, no una señal. Motivo curioso: **las operaciones que entran tras 3 pérdidas rinden más** (+0,21 R frente a +0,06; 213 operaciones, 109 episodios, t 2,1), con el mismo signo en los tres tramos y los cinco gráficos. Lo vi mirando todos los tramos, así que es solo una **pista (F-036)**, no una regla: probable explicación, tres stops seguidos = día de caída fuerte, y luego rebota. Se vigila con datos nuevos. Contador: 17 ideas probadas (variantes miradas: 3 + 3 de azar).

## 6. Propuestas para Pe
1. **Arreglar el Nasdaq del Plan de rebajas** (`rotacion.py` 24898, como 20779/23052). Lo desmentiría: que «Hoy» muestre filas del Nasdaq y avise.
2. **Ampliar el cable de 60 fechas** (`rotacion.py` 3031) y mirar por qué no corrió la terminal con el cierre del 1-dic. Lo desmentiría: una ejecución con fecha 1-dic en `salud_build.json`.

## 7. Lo que necesito de Pe
- Subir el arreglo de `agente/preparar.py` (línea 237: `start=str(desde)` → `start=pd.Timestamp(desde).strftime("%Y-%m-%d")`) o decirme que no importa.
- Mañana viernes toca I-008 (el bono a 4,5 %). Nada más.
