# databricks.yml — Asset Bundle del pipeline EV (arquitectura Medallion)
#
# Estructura de carpetas esperada:
#   ev_pipeline/
#   ├── databricks.yml          <- este archivo
#   └── notebooks/
#       ├── 00_Simulador
#       ├── 01_Bronze
#       ├── 02_Silver
#       └── 03_Gold
#
# Comandos:
#   databricks bundle validate
#   databricks bundle deploy -t dev
#   databricks bundle run EV_Orchestration_Engine -t dev

bundle:
  name: ev_pipeline

# Variables reutilizables, sobreescritas por cada target (dev / prod)
variables:
  catalog:
    description: Catálogo de Unity Catalog destino
    default: demo_albego_dev
  storage:
    description: Nombre de la Storage Account de Azure
    default: stade01albego01

resources:
  jobs:
    EV_Orchestration_Engine:
      name: EV Orchestration Engine
      description: >-
        Orquestador end-to-end de la arquitectura Medallion. Coordina la
        ejecución de las capas Bronze, Silver y Gold (ingesta, transformación,
        validación y publicación) en el orden correcto, gestionando
        dependencias, reintentos, notificaciones y visibilidad centralizada.

      email_notifications:
        on_failure:
          - albego38@ucm.es

      trigger:
        pause_status: UNPAUSED
        file_arrival:
          url: abfss://datalake@stade01albego01.dfs.core.windows.net/lake/bronze/raw/

      # Parámetros a nivel de Job: se propagan a los widgets del mismo nombre
      # en cada notebook, así fijas el catálogo en un único sitio.
      parameters:
        - name: catalog
          default: ${var.catalog}
        - name: storage_account
          default: ${var.storage}
        - name: min_sessions_filter
          default: "0"

      tasks:
        - task_key: raw_bronze
          existing_cluster_id: "0609-205029-esrplwx3"
          notebook_task:
            notebook_path: ./notebooks/01_Bronze.ipynb

        - task_key: silver
          depends_on:
            - task_key: raw_bronze
          existing_cluster_id: "0609-205029-esrplwx3"
          notebook_task:
            notebook_path: ./notebooks/02_Silver.ipynb

        - task_key: gold
          depends_on:
            - task_key: silver
          existing_cluster_id: "0609-205029-esrplwx3"
          notebook_task:
            notebook_path: ./notebooks/03_Gold.ipynb

      queue:
        enabled: true

# ---------------------------------------------------------------------------
# Targets: el mismo job, distinto catálogo y comportamiento por entorno.
#   - dev  : nombres prefijados y schedule pausado automáticamente.
#   - prod : despliegue "limpio" en producción.
# ---------------------------------------------------------------------------
targets:
  dev:
    mode: development
    default: true
    workspace:
      host: https://adb-7405614951462334.14.azuredatabricks.net/
    variables:
      catalog: demo_albego_dev
      storage: stade01albego01

  prod:
    mode: production
    workspace:
      host: https://adb-7405614951462334.14.azuredatabricks.net/
      root_path: /Workspace/Users/albego38@ucm.es/.bundle/${bundle.name}/${bundle.target}
    variables:
      catalog: demo_albego_prod
      storage: stade01albego01
