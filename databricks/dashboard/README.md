# Dashboard EV · Especificación

Sustituye `<tu_catalogo>`. Fuentes: `gold.sessions_by_city_gold` y `silver.sessions`.

**Filtro global:** selector de **ciudad** arriba que afecte a todos los gráficos.

## De Gold (`sessions_by_city_gold`)

- **KPIs (tarjetas) arriba:** ingresos totales (`SUM(total_revenue_eur)`), energía total (`SUM(total_energy_kwh)`), nº de sesiones (`SUM(n_sessions)`) y duración media (`AVG(avg_duration_min)`).
- **Ranking de ingresos por ciudad** — barras: `city` vs `total_revenue_eur`, orden descendente.
- **Sesiones por ciudad** — barras: `city` vs `n_sessions`.
