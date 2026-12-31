# Parche: la cesta semanal se pierde cuando el viernes es festivo (25-dic-2026)

**Qué pasa.** `_semana_cerrada` (`rotacion.py`, línea 1122) solo da la semana por cerrada el domingo si el
viernes no hubo bolsa. Pero la terminal corre de lunes a viernes (`build.yml`): el viernes festivo todavía es
«pronto» y el lunes ya es otra semana. Esa semana no se guarda nunca.

**Cuándo toca:** 25-dic-2026 y 1-ene-2027 (dos seguidas), 26-mar-2027, 18-jun-2027, 24-dic-2027.

**Arreglo** (dos líneas nuevas; usa el calendario de festivos que la terminal ya tiene, `_es_sesion`).

Antes:
```python
        viernes = u + pd.Timedelta(days=(4 - wd)) if wd < 4 else u - pd.Timedelta(days=(wd - 4))
        return pd.Timestamp(dt.date.today()) >= viernes + pd.Timedelta(days=2)
```
Después:
```python
        viernes = u + pd.Timedelta(days=(4 - wd)) if wd < 4 else u - pd.Timedelta(days=(wd - 4))
        if not _es_sesion(viernes):   # viernes festivo en Nueva York: el jueves cerro la semana
            return pd.Timestamp(dt.date.today()) >= viernes
        return pd.Timestamp(dt.date.today()) >= viernes + pd.Timedelta(days=2)
```

**Probado** en una copia en memoria (sin tocar el archivo): el archivo entero compila y 11 casos de 11 salen
como deben (festivos de dic-2026, ene y mar-2027; y viernes normales, que no cambian).

**Sin parche**, el remedio es lanzar la terminal a mano el **domingo** (el sábado no vale: la función todavía no da la semana por cerrada) (GitHub → Actions →
«Terminal PeVR» → «Run workflow»).

**Cómo saber que no ha servido:** tras el viernes festivo, `track_record.json` no tiene esa semana.

Detalle aparte, sin prisa: ese calendario da por festivo el 31-dic-2027 y la Bolsa de Nueva York abre ese día.
