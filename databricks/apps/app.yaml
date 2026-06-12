command: ["streamlit", "run", "app.py"]

env:
  # Inyecta el ID del SQL warehouse que añadas como recurso (clave: sql-warehouse)
  - name: "DATABRICKS_WAREHOUSE_ID"
    valueFrom: "sql-warehouse"
  # Opcionales: cambia catálogo/esquema/tabla sin tocar el código
  - name: "EV_CATALOG"
    value: "demo_albego_dev"
  - name: "EV_SCHEMA"
    value: "gold"
  - name: "EV_TABLE"
    value: "sessions_by_city_gold"
