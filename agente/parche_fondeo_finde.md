# Parche: las tablas de fondeo se dejaban los cierres de fin de semana
**Dónde:** `agente/herramientas/fondeo.py`, función `diario()` (solo lo puede cambiar Pe).
**Qué pasa:** la serie diaria solo tiene lunes a viernes; una operación que cierra en sábado o domingo (hora de NY) desaparece.
Son 91 operaciones, casi todas pérdidas (−22,8 R). Afecta a las tablas de retos y a la sombra de `fondeo_base.md`.
**Cambio:** justo después de la línea que calcula `t = pd.to_datetime(O.fin_t.values, ...)...tz_localize(None)`, añadir
(con la misma sangría):
```python
        t = t + pd.to_timedelta(np.where(t.dayofweek == 5, 2, np.where(t.dayofweek == 6, 1, 0)), unit="D")
```
y en la línea de arriba cambiar `hasta = hasta or dt.date.today().isoformat()` por
`hasta = hasta or (dt.date.today() + dt.timedelta(days=3)).isoformat()`.
**Comprobación:** en `fondeo_base.md`, The5ers colchón 2016-22 debe pasar a «quema 31» y FTMO 1 % 2016-22 a «quema 48».
