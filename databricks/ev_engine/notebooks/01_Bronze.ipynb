{
 "cells": [
  {
   "cell_type": "markdown",
   "metadata": {
    "application/vnd.databricks.v1+cell": {
     "cellMetadata": {},
     "inputWidgets": {},
     "nuid": "1674b658-1349-4a1e-9b5c-4803cc89f4b2",
     "showTitle": false,
     "tableResultSettingsMap": {},
     "title": ""
    }
   },
   "source": [
    "# 01 · Bronze\n",
    "\n",
    "Ingesta el CSV de sesiones de carga EV desde el Volume a la capa Bronze, sin transformar.\n",
    "\n",
    "- **Entrada:** CSV en `/Volumes/{catalog}/bronze/raw/sessions_raw.csv`\n",
    "- **Salida:** `{catalog}.bronze.sessions`\n",
    "- **Notas:** todo se carga como `string` (sin inferir tipos) y se añaden dos columnas de auditoría (`_ingested_at`, `_source_file`)."
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {
    "application/vnd.databricks.v1+cell": {
     "cellMetadata": {},
     "inputWidgets": {},
     "nuid": "a13f4f48-7206-4a90-a8ca-73dc6f11f1e1",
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
     "finishTime": 1781040853944,
     "inputWidgets": {},
     "nuid": "14369900-f4d8-46f3-a413-6d74aef6989d",
     "showTitle": false,
     "startTime": 1781040853730,
     "submitTime": 1781040847079,
     "tableResultSettingsMap": {},
     "title": ""
    }
   },
   "outputs": [],
   "source": [
    "# Widgets parametrizables desde un Job\n",
    "dbutils.widgets.text(\"catalog\",         \"demo_albego_dev\",          \"Catálogo\")  \n",
    "dbutils.widgets.text(\"storage_account\", \"stade01albego01\",          \"Storage Account\")\n",
    "\n",
    "catalog         = dbutils.widgets.get(\"catalog\")\n",
    "schema          = \"bronze\"\n",
    "raw_filename    = \"sessions_raw.csv\"\n",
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
     "finishTime": 1781040866951,
     "inputWidgets": {},
     "nuid": "43423209-2a81-43ad-81da-d90e707221f3",
     "showTitle": false,
     "startTime": 1781040866261,
     "submitTime": 1781040866197,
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
    "raw_path = f\"/Volumes/{catalog}/{schema}/raw/{raw_filename}\"\n",
    "print(f\"Ruta: {raw_path}\")\n",
    "print(f\"Base: {base}\")"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {
    "application/vnd.databricks.v1+cell": {
     "cellMetadata": {},
     "inputWidgets": {},
     "nuid": "637e48c5-6a3d-4d3c-9a1d-e4aebcf662ff",
     "showTitle": false,
     "tableResultSettingsMap": {},
     "title": ""
    }
   },
   "source": [
    "# \uD83D\uDCE5 Ingesta a Bronze\n",
    "\n",
    "Leemos el CSV como string (sin inferir tipos) y añadimos dos columnas de auditoría."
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
     "finishTime": 1781040925056,
     "inputWidgets": {},
     "nuid": "3914fb18-5bf7-4d3f-81f6-84a82305d06a",
     "showTitle": false,
     "startTime": 1781040890656,
     "submitTime": 1781040890602,
     "tableResultSettingsMap": {},
     "title": ""
    }
   },
   "outputs": [],
   "source": [
    "from pyspark.sql import functions as F\n",
    "\n",
    "bronze_df = (\n",
    "    spark.read\n",
    "    .format(\"csv\")\n",
    "    .option(\"header\", True)\n",
    "    .option(\"inferSchema\", False)   \n",
    "    .load(raw_path)\n",
    "    .withColumn(\"_ingested_at\", F.current_timestamp())         # Fecha y hora de ingesta en Bronze\n",
    "    .withColumn(\"_source_file\", F.col(\"_metadata.file_path\"))  # Ruta del archivo fuente original\n",
    ")\n",
    "\n",
    "( bronze_df.write\n",
    "    .format(\"delta\")\n",
    "    .mode(\"overwrite\")\n",
    "    .option(\"path\", f\"{base}/bronze/sessions\")\n",
    "    .option(\"mergeSchema\", \"true\")\n",
    "    .saveAsTable(\"sessions\")\n",
    ")\n",
    "\n",
    "display(spark.table(\"sessions\"))"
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
   "notebookName": "01_Bronze",
   "widgets": {
    "catalog": {
     "currentValue": "demo_albego_dev",
     "nuid": "e53589cb-28a5-4663-bdb3-68810f07db06",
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
     "nuid": "e4293532-51ee-438d-9db5-ced97d9e6fcf",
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
    },
    "write_mode": {
     "currentValue": "overwrite",
     "nuid": "46ee7b99-0c31-4b6e-99c2-1aea97cb8136",
     "typedWidgetInfo": {
      "autoCreated": false,
      "defaultValue": "overwrite",
      "label": "Modo Bronze",
      "name": "write_mode",
      "options": {
       "widgetDisplayType": "Dropdown",
       "choices": [
        "append",
        "overwrite"
       ],
       "fixedDomain": true,
       "multiselect": false
      },
      "parameterDataType": "String",
      "dynamic": false
     },
     "widgetInfo": {
      "widgetType": "dropdown",
      "defaultValue": "overwrite",
      "label": "Modo Bronze",
      "name": "write_mode",
      "options": {
       "widgetType": "dropdown",
       "autoCreated": false,
       "choices": [
        "append",
        "overwrite"
       ]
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
