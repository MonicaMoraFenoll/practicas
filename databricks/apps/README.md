# EV App · Sesiones de carga por ciudad

App de Streamlit para Databricks Apps que visualiza las sesiones de carga de vehículos eléctricos agregadas por ciudad, leyendo la tabla Gold del pipeline.

## Qué hace

Carga `demo_albego_dev.gold.sessions_by_city_gold` a través de un SQL warehouse y muestra:

- **Filtro de ciudad** (multiselección) en la parte superior; todo lo demás se recalcula al cambiarlo.
- **4 KPIs:** ingresos totales (€), energía total (kWh), nº de sesiones y duración media (min). La duración media va **ponderada por nº de sesiones** (`Σ avg_duration_min · n_sessions / Σ n_sessions`) para no caer en la media de medias.
- **Ranking de ingresos por ciudad** en gráfico de barras, ordenado de mayor a menor.
- **Tabla de detalle** con las filas filtradas.

No guarda credenciales en el código: se autentica con el service principal de la app (OAuth) y consulta vía Databricks SQL.

## Archivos

| Archivo | Función |
|---------|---------|
| `app.py` | La aplicación Streamlit. |
| `app.yaml` | Comando de arranque y variables de entorno. |
| `requirements.txt` | Dependencias de Python. |

## Configuración

### 1. Recurso: SQL warehouse

La app necesita un warehouse para ejecutar las consultas. Al crearla, en **Resources** añade un **SQL warehouse** con la clave `sql_warehouse`. Esa clave es la que rellena la variable `DATABRICKS_WAREHOUSE_ID` (ver `app.yaml`).

### 2. Variables de entorno (`app.yaml`)

| Variable | Origen | Por defecto | Para qué |
|----------|--------|-------------|----------|
| `DATABRICKS_WAREHOUSE_ID` | recurso `sql_warehouse` | — | ID del warehouse de consulta |
| `EV_CATALOG` | valor fijo | `demo_albego_dev` | Catálogo de la tabla |
| `EV_SCHEMA` | valor fijo | `gold` | Esquema de la tabla |
| `EV_TABLE` | valor fijo | `sessions_by_city_gold` | Nombre de la tabla |

Para apuntar a otro entorno (p. ej. `demo_prod`), cambia `EV_CATALOG` en `app.yaml`; no hace falta tocar el código.

### 3. Permiso de lectura (imprescindible)

El service principal de la app necesita `SELECT` sobre la tabla, o no verá datos. 
