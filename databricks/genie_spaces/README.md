# Genie Space · EV Charging Station Sessions

## Tablas del space

Usa **`demo_albego_dev.silver.sessions`** (detalle limpio) y **`demo_albego_dev.gold.sessions_by_city_gold`** (agregado por ciudad).

> No uses `bronze.sessions`: está cruda (todo string, nulos, duraciones negativas, duplicados y ciudades sin estandarizar). Genie daría respuestas erróneas al agregar.

## Instructions (pegar en el campo de texto del space)

```
Contexto: sesiones de carga de vehículos eléctricos (EV) en estaciones de España, ~enero–abril 2026.

Tablas:
- silver.sessions: una fila por sesión de carga (grano = sesión). Datos limpios y tipados. Úsala para detalle, análisis temporal, por conector o por estado.
- gold.sessions_by_city_gold: métricas ya agregadas por ciudad (grano = ciudad). Úsala para rankings rápidos por ciudad.

Columnas clave (silver.sessions):
- start_ts: fecha y hora de inicio (úsala para cualquier análisis temporal; la Gold NO tiene fecha).
- city, station_id, connector_type (CCS/Type2/CHAdeMO).
- energy_kwh: energía entregada en kWh.
- duration_min: duración en minutos.
- cost_eur: ingreso de la sesión en euros.
- status: completed / interrupted / error.

Reglas de negocio:
- "Ingresos" = SUM(cost_eur) en Silver, o total_revenue_eur en Gold.
- "Sesión fallida" = status <> 'completed'.
- Moneda: euros. Energía: kWh. Duración: minutos.
- Para duración media correcta usa AVG(duration_min) en Silver, NO el promedio de avg_duration_min de Gold (sería media de medias).
```

## Consultas de ejemplo (SQL de ejemplo / trusted queries del space)

```sql
-- Ingresos por ciudad
SELECT city, total_revenue_eur
FROM demo_dev.gold.sessions_by_city_gold
ORDER BY total_revenue_eur DESC;

-- Sesiones por semana
SELECT DATE_TRUNC('WEEK', start_ts) AS semana, COUNT(*) AS sesiones
FROM demo_dev.silver.sessions
GROUP BY 1 ORDER BY 1;

-- Tasa de fallidas por ciudad
SELECT city,
       ROUND(100.0 * SUM(CASE WHEN status <> 'completed' THEN 1 ELSE 0 END)/COUNT(*), 2) AS pct_fallidas
FROM demo_dev.silver.sessions
GROUP BY city ORDER BY pct_fallidas DESC;
```

## Common SQL Expressions (expresiones de negocio)

Fragmentos reutilizables: defines la fórmula una vez y Genie la usa cuando aparece el concepto. El nombre de la tabla va dentro de la expresión para que Genie sepa de cuál tirar.

| Nombre | Tipo | Expresión |
|--------|------|-----------|
| Ingresos totales | measure | `SUM(silver.sessions.cost_eur)` |
| Energía total (kWh) | measure | `SUM(silver.sessions.energy_kwh)` |
| Número de sesiones | measure | `COUNT(silver.sessions.session_id)` |
| Duración media (min) | measure | `AVG(silver.sessions.duration_min)` |
| Tasa de sesiones fallidas (%) | measure | `100.0 * SUM(CASE WHEN silver.sessions.status <> 'completed' THEN 1 ELSE 0 END) / COUNT(silver.sessions.session_id)` |
| Sesiones fallidas (conteo) | measure | `SUM(CASE WHEN silver.sessions.status <> 'completed' THEN 1 ELSE 0 END)` |
| Sesiones completadas (conteo) | measure | `SUM(CASE WHEN silver.sessions.status = 'completed' THEN 1 ELSE 0 END)` |
| Precio medio por kWh (€) | measure | `SUM(silver.sessions.cost_eur) / NULLIF(SUM(silver.sessions.energy_kwh), 0)` |
| Energía media por sesión (kWh) | measure | `AVG(silver.sessions.energy_kwh)` |
| Semana | field | `DATE_TRUNC('WEEK', silver.sessions.start_ts)` |
| Hora del día | field | `HOUR(silver.sessions.start_ts)` |
| Sesión fallida | filter | `silver.sessions.status <> 'completed'` |
| Sesión completada | filter | `silver.sessions.status = 'completed'` |

## Preguntas para probarlo

- ¿Qué ciudad genera más ingresos?
- ¿Cuántas sesiones hubo por semana?
- ¿Qué conector se usa más?
- ¿Qué porcentaje de sesiones falló en Madrid?

## Tip

Los comentarios de columna que hay puestos en el 03_Gold ayudan a Genie, pero la tabla en Silver no los tiene. Replicar esos `COMMENT` (`ALTER TABLE ... COMMENT`) en `silver.sessions` mejorará siempre las respuestas.
