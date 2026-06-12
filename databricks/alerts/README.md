
# Alertas · Pipeline EV

Sustituye `<tu_catalogo>`. Requiere un SQL warehouse encendido y `SELECT` sobre las tablas.

| # | Alerta | Tabla | Columna | Agregación | Operador | X | Salta por |
|---|--------|-------|---------|------------|----------|---|-----------|
| 1 | Ingresos mínimos por ciudad | `gold.sessions_by_city_gold` | `total_revenue_eur` | `MIN` | `<` | 40000 | Murcia (~37.066 €) |
| 2 | Tasa de sesiones fallidas | `silver.sessions` | `pct_fallidas` | `MAX` | `>` | 7 | ~8% no completadas |

## 1 · Ingresos mínimos por ciudad

Vigila que ninguna ciudad genere menos ingresos de los esperados. La query ordena ascendente, así que la primera fila es siempre la ciudad con menos ingresos; la alerta dispara sobre el `MIN`. Es la más sencilla: un suelo de negocio por ciudad.

```sql
SELECT city, total_revenue_eur
FROM <tu_catalogo>.gold.sessions_by_city_gold
ORDER BY total_revenue_eur ASC;
```

## 2 · Tasa de sesiones fallidas

Salud operativa: detecta ciudades donde demasiadas sesiones acaban en `error` o `interrupted` en lugar de `completed`. Usa la Silver porque la Gold ya no conserva el `status`. Calcula el % de no completadas por ciudad y dispara sobre la peor (`MAX`).

```sql
SELECT city,
       ROUND(100.0 * SUM(CASE WHEN status <> 'completed' THEN 1 ELSE 0 END) / COUNT(*), 2) AS pct_fallidas
FROM <tu_catalogo>.silver.sessions
GROUP BY city
ORDER BY pct_fallidas DESC;
```
