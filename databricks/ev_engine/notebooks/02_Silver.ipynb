{
 "cells": [
  {
   "cell_type": "markdown",
   "metadata": {
    "application/vnd.databricks.v1+cell": {
     "cellMetadata": {},
     "inputWidgets": {},
     "nuid": "5dd1c02f-f7f4-4626-ae09-253bce609af7",
     "showTitle": false,
     "tableResultSettingsMap": {},
     "title": ""
    }
   },
   "source": [
    "# 02 · Silver\n",
    "\n",
    "Limpia y tipa la tabla Bronze.\n",
    "\n",
    "- **Entrada:** `{catalog}.bronze.sessions`\n",
    "- **Salida:** `{catalog}.silver.sessions`\n",
    "- **Reglas aplicadas:**\n",
    "    - Tipado de `start_ts`, `energy_kwh`, `cost_eur`, `duration_min`.\n",
    "    - `city` estandarizada (trim + initcap).\n",
    "    - Se descartan filas sin `station_id`, con `duration_min <= 0` o `energy_kwh` nulo.\n",
    "    - Deduplicación por `(session_id, start_ts)`."
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {
    "application/vnd.databricks.v1+cell": {
     "cellMetadata": {},
     "inputWidgets": {},
     "nuid": "b9fe58b5-cdf8-40e1-9f58-bdbf7f8dc7ca",
     "showTitle": false,
     "tableResultSettingsMap": {},
     "title": ""
    }
   },
   "source": [
    "# \uD83D\uDD27 Configuración"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 0,
   "metadata": {
    "application/vnd.databricks.v1+cell": {
     "cellMetadata": {
      "byteLimit": 2048000,
      "rowLimit": 10000
     },
     "finishTime": 1781041097642,
     "inputWidgets": {},
     "nuid": "67646274-9054-4320-a99b-86f868823db8",
     "showTitle": false,
     "startTime": 1781041097451,
     "submitTime": 1781041083894,
     "tableResultSettingsMap": {},
     "title": ""
    }
   },
   "outputs": [],
   "source": [
    "# Widgets parametrizables desde un Job\n",
    "dbutils.widgets.text(\"catalog\",         \"demo_albego_dev\",     \"Catálogo\")\n",
    "dbutils.widgets.text(\"storage_account\", \"stade01albego01\",     \"Storage Account\")\n",
    "\n",
    "catalog         = dbutils.widgets.get(\"catalog\")\n",
    "schema          = \"silver\"\n",
    "storage_account = dbutils.widgets.get(\"storage_account\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 0,
   "metadata": {
    "application/vnd.databricks.v1+cell": {
     "cellMetadata": {
      "byteLimit": 2048000,
      "rowLimit": 10000
     },
     "finishTime": 1781041099270,
     "inputWidgets": {},
     "nuid": "9b1bb4dc-23d1-45ad-9b0e-050efebb472a",
     "showTitle": false,
     "startTime": 1781041097704,
     "submitTime": 1781041085920,
     "tableResultSettingsMap": {},
     "title": ""
    }
   },
   "outputs": [],
   "source": [
    "base = f\"abfss://datalake@{storage_account}.dfs.core.windows.net/lake\"\n",
    "\n",
    "# Crear el esquema y posicionarse en él\n",
    "spark.sql(f\"CREATE SCHEMA IF NOT EXISTS {catalog}.{schema}\")\n",
    "spark.sql(f\"USE {catalog}.{schema}\")\n",
    "\n",
    "print(f\"Base: {base}\")"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {
    "application/vnd.databricks.v1+cell": {
     "cellMetadata": {},
     "inputWidgets": {},
     "nuid": "25c9ef4a-ff94-44e6-b055-ff3dd0f13ae0",
     "showTitle": false,
     "tableResultSettingsMap": {},
     "title": ""
    }
   },
   "source": [
    "# \uD83E\uDDF9 Limpieza y tipado\n",
    "\n",
    "Tipamos columnas, estandarizamos `city`, aplicamos reglas de calidad y deduplicamos."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 0,
   "metadata": {
    "application/vnd.databricks.v1+cell": {
     "cellMetadata": {
      "byteLimit": 2048000,
      "rowLimit": 10000
     },
     "finishTime": 1781041139749,
     "inputWidgets": {},
     "nuid": "19953363-375d-4603-9404-4a5a7a23989d",
     "showTitle": false,
     "startTime": 1781041126512,
     "submitTime": 1781041126465,
     "tableResultSettingsMap": {},
     "title": ""
    }
   },
   "outputs": [],
   "source": [
    "from pyspark.sql import functions as F\n",
    "\n",
    "silver_df = (\n",
    "    spark.table(\"bronze.sessions\")\n",
    "    # Tipado\n",
    "    .withColumn(\"start_ts\",     F.to_timestamp(\"start_ts\"))\n",
    "    .withColumn(\"energy_kwh\",   F.col(\"energy_kwh\").cast(\"double\"))\n",
    "    .withColumn(\"cost_eur\",     F.col(\"cost_eur\").cast(\"double\"))\n",
    "    .withColumn(\"duration_min\", F.col(\"duration_min\").cast(\"int\"))\n",
    "    # Estandarizar ciudad\n",
    "    .withColumn(\"city\", F.initcap(F.trim(F.col(\"city\"))))\n",
    "    # Calidad\n",
    "    .filter(\n",
    "        F.col(\"station_id\").isNotNull() &\n",
    "        (F.col(\"duration_min\") > 0) &\n",
    "        F.col(\"energy_kwh\").isNotNull()\n",
    "    )\n",
    "    .dropDuplicates([\"session_id\", \"start_ts\"])\n",
    "    .select(\n",
    "        \"session_id\", \"start_ts\", \"station_id\", \"city\",\n",
    "        \"connector_type\", \"energy_kwh\", \"duration_min\", \"cost_eur\", \"status\",\n",
    "    )\n",
    ")\n",
    "\n",
    "( silver_df.write\n",
    "    .format(\"delta\")\n",
    "    .mode(\"overwrite\")\n",
    "    .option(\"path\", f\"{base}/silver/sessions\")\n",
    "    .option(\"overwriteSchema\", \"true\")\n",
    "    .saveAsTable(\"sessions\")\n",
    ")\n",
    "\n",
    "display(spark.table(\"sessions\"))"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {
    "application/vnd.databricks.v1+cell": {
     "cellMetadata": {},
     "inputWidgets": {},
     "nuid": "88224218-00a1-47af-b8af-60fabfb0a2b1",
     "showTitle": false,
     "tableResultSettingsMap": {},
     "title": ""
    }
   },
   "source": [
    "# \uD83D\uDCAC Comentarios en columnas\n",
    "\n",
    "Mejoran las respuestas de Genie y la documentación en el catálogo."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 0,
   "metadata": {
    "application/vnd.databricks.v1+cell": {
     "cellMetadata": {
      "byteLimit": 2048000,
      "rowLimit": 10000
     },
     "finishTime": 1781041334493,
     "inputWidgets": {},
     "nuid": "a11b382b-6f57-4b74-aab6-77dcfe6a43bf",
     "showTitle": false,
     "startTime": 1781041323747,
     "submitTime": 1781041323695,
     "tableResultSettingsMap": {},
     "title": ""
    }
   },
   "outputs": [],
   "source": [
    "# Agrega comentarios a la tabla y columnas principales\n",
    "spark.sql(f\"COMMENT ON TABLE {catalog}.silver.sessions IS 'Sesiones limpias y tipadas, deduplicadas y con calidad aplicada desde bronze.sessions'\")\n",
    "spark.sql(f\"ALTER TABLE {catalog}.silver.sessions ALTER COLUMN session_id      COMMENT 'Identificador único de la sesión'\")\n",
    "spark.sql(f\"ALTER TABLE {catalog}.silver.sessions ALTER COLUMN start_ts        COMMENT 'Timestamp de inicio de la sesión'\")\n",
    "spark.sql(f\"ALTER TABLE {catalog}.silver.sessions ALTER COLUMN station_id      COMMENT 'Identificador de la estación de carga'\")\n",
    "spark.sql(f\"ALTER TABLE {catalog}.silver.sessions ALTER COLUMN city            COMMENT 'Ciudad estandarizada (trim + initcap)'\")\n",
    "spark.sql(f\"ALTER TABLE {catalog}.silver.sessions ALTER COLUMN connector_type  COMMENT 'Tipo de conector utilizado'\")\n",
    "spark.sql(f\"ALTER TABLE {catalog}.silver.sessions ALTER COLUMN energy_kwh      COMMENT 'Energía consumida en kWh'\")\n",
    "spark.sql(f\"ALTER TABLE {catalog}.silver.sessions ALTER COLUMN duration_min    COMMENT 'Duración de la sesión en minutos'\")\n",
    "spark.sql(f\"ALTER TABLE {catalog}.silver.sessions ALTER COLUMN cost_eur        COMMENT 'Costo de la sesión en euros'\")\n",
    "spark.sql(f\"ALTER TABLE {catalog}.silver.sessions ALTER COLUMN status          COMMENT 'Estado de la sesión'\")"
   ]
  }
 ],
 "metadata": {
  "application/vnd.databricks.v1+notebook": {
   "computePreferences": null,
   "dashboards": [],
   "environmentMetadata": {
    "base_environment": "",
    "environment_version": "5"
   },
   "inputWidgetPreferences": null,
   "language": "python",
   "notebookMetadata": {
    "pythonIndentUnit": 4
   },
   "notebookName": "02_Silver",
   "widgets": {
    "catalog": {
     "currentValue": "demo_albego_dev",
     "nuid": "67aa3158-c757-4c67-bbb5-2fac0d2d54e4",
     "typedWidgetInfo": {
      "autoCreated": false,
      "defaultValue": "demo_albego_dev",
      "label": "Catálogo",
      "name": "catalog",
      "options": {
       "widgetDisplayType": "Text",
       "validationRegex": null
      },
      "parameterDataType": "String",
      "dynamic": false
     },
     "widgetInfo": {
      "widgetType": "text",
      "defaultValue": "demo_albego_dev",
      "label": "Catálogo",
      "name": "catalog",
      "options": {
       "widgetType": "text",
       "autoCreated": null,
       "validationRegex": null
      }
     }
    },
    "storage_account": {
     "currentValue": "stade01albego01",
     "nuid": "650edb0f-0d71-456d-be4f-c55862654725",
     "typedWidgetInfo": {
      "autoCreated": false,
      "defaultValue": "stade01albego01",
      "label": "Storage Account",
      "name": "storage_account",
      "options": {
       "widgetDisplayType": "Text",
       "validationRegex": null
      },
      "parameterDataType": "String",
      "dynamic": false
     },
     "widgetInfo": {
      "widgetType": "text",
      "defaultValue": "stade01albego01",
      "label": "Storage Account",
      "name": "storage_account",
      "options": {
       "widgetType": "text",
       "autoCreated": null,
       "validationRegex": null
      }
     }
    }
   }
  },
  "language_info": {
   "name": "python"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 0
}
