# Guion de clase · Databricks EV 

| Bloque | Contenido |
|--------|-----------|
| 0 | Arranque + provisioning |  
| 1 | Fundamentos (UC + Git) | 
| 2 | Medallion B→S→G | 
| * | ☕ Pausa | 
| 3 | Orquestación (Job + Bundle + triggers) | 
| 4 | Calidad y avisos | 
| 5 | Datos externos (Federación + Ingesta) | 
| * | ☕ Pausa | 
| 6 | Explotación (Dashboard + Genie + App) | 
| 7 | Lakebase | 

> [!WARNING]
> ⚠️ **Importante:** Al finalizar el laboratorio, recuerda **pausar o eliminar** todos los recursos activos (clusters, jobs, apps ...) para evitar costes innecesarios.

## 0 · Arranque 

### Nomenclatura

Patrón `<svc>mde01<alumno>01` (`mde` = máster Data Engineer). El Storage solo admite minúsculas/números, sin guiones, 3–24 caracteres.

| Recurso | Nombre |
|---------|--------|
| Azure Databricks (workspace) | `adbmde01albego01` |
| Azure SQL Server | `sqlmde01albego01` |
| Azure SQL Database | `sqldbmde01albego01` |
| Storage / ADLS Gen2 | `stade01albego01` |
| Contenedor (ADLS) | `datalake` |
| Azure Key Vault | `akvmde01albego01` |

> [!NOTE]
> ⚠️ Importante recordar establecer siempre los tags a todos los recursos.

- Desplegar el grupo de recursos **rg-lab-adb**
- Desplegar el **Databricks workspace** Premium
- Desplegar un **Access Connector for Azure Databricks**
- Desplegar el **Azure SQL Database** + **Server**
    * Use both SQL and Microsoft Entra authentication
    * Public endpoint (Solo para pruebas) and Add current client IP addres.
    * Aplicar oferta: Create a serverless Azure SQL Database with 100,000 vCore seconds, 32GB of data, and 32GB of backup storage free per month for the lifetime of your subscription. Limit is 10 free databases per subscription. **Auto-pause the database until next month**
- Crear un **Storage Account ADLS Gen2** (marcar *Hierarchical namespace*) + un contenedor; se usará para integrar con **Fabric** (OneLake shortcut) más adelante.

## 1 · Fundamentos 
- **Cluster / serverless** (comentar auto-stop y coste) -> Personal Compute DS3_v2
- **Crear credential**: resource ID de Access Connector
- **Crear external location**.
    * Rol Storage Blob Data Contributor a Access Connector for Databricks (Conector creado manualmente)
    * abfss://datalake@stade01albego01.dfs.core.windows.net/
- **Catálogo Standard** `demo_albego_dev` (bronze/silver/gold) + Permisos de escritura en el catálogo.
- **Git + token** (token fine-grained pre-generado, Contents: Read/write).
    * Github -> Settings -> Developer Settings -> Nuevo PAT -> Permissions Contents (Read&Write)
    * Databricks Linked accounts.

## 2 · Medallion 
- **Simulador** → Generador de CSV sintético persistido en el Volume.
- **Bronze → Silver → Gold**: crudo/string → limpio/tipado con calidad → agregado. Mostrar el dato "sucio" y cómo Silver la corrige.
   * Revisar sample data, history, lineage.

## 3 · Orquestación 
- **Job con Bundle**: `bundle deploy -t dev` y ejecutar. Tareas, dependencias, parámetros, dev/prod.
   * Cambiar variables: host del workspace, nombre del storage, nombre del catálogo, identificador del cluster, email.
   * Integracíon con VS Code.
      1. Clonamos el repositorio en nuestro equipo.
      2. Instalamos Databricks CLI (Ver anexo)
      3. Ejecutamos el bundle desde la CLI
      4. Abrimos VSCode instalamos la extensión de databricks y la configuramos (Abriendo el proyecto ya clonado)
- **Triggers**: cron vs file-arrival vs continuous vs table-update.
   * Añadir roles al storage: EventGrid EventSubscription Contributor, Storage Queue Data Contributor y Storage Account Contributor a dbmanagedidentity (importante)
   * Si no queremos tiempo real En Databricks → Catalog → External Data → External Locations → Buscamos la opción File Events y se desactiva.
   * Redesplegar el bundle después de cambiar los triggers.
  
## 4 · Calidad y avisos 
- **Crear warehouse** Custom Wharehouse -> 2XSmall y AutoStop 10 min. Hay problemas con la disponibilidad de las máquinas, de ser así, utlizamos el serverles
- **Dos alertas**: ingresos mínimos, tasa de fallidas -> Revisar para cambiar el nombre del catálogo. 
- **Alertas al final del job** (encadenadas, no cron suelto).

## 5 · Datos externos 
- **Insertar datos en Azure SQL Database** azuresql_01_schema_table.sql
- **Revisar firewall (Networking)** para que se pueda conectar Databricks
- **Catálogo federado**: `CREATE CONNECTION EV_Stations_SQL` + `CREATE FOREIGN CATALOG`;
   * consultar `azuresql.ev.ev_stations` y analizar JOIN con sesiones -> sql_sample.sql en SQL Editor. Demo de insertar un registro más new_ev_stations.sql en Azure SQL Database y ver sincronización.
- **Pipeline de ingesta**: contraste — federación = consultar en origen vs Ingesta = copiar al lakehouse.
   * Utilizar conexión ya creada y Query based capture
   * Demo de insertar una estación en Azure SQL Database y ver que está replicada -> new_ev_stations.sql
   * Listar todos los conectores disponibles.

## 6 · Explotación 
- **Dashboard**: visualización.
   * Crear ejemplos de visualizaciones de prueba con conjuntos de datos seleccionados.
   * Esbozar con IA y afinar a mano; al publicar sale el Genie Space.
   * Mapa de estaciones. Generar Data Add SQL Dataset y Zoom Madrid.
- **Genie Code**: asistente de IA de codificación y datos para desarrolladores dentro de Databricks.
- **Genie Space**: "consultas en lenguaje natural"
   * instructions + sample queries + expresiones; Silver+Gold, no Bronze.
- **App**: aplicación web interactiva que puedes construir y desplegar directamente dentro del workspace de Databricks, sin necesidad de infraestructura externa.
  * ev-stations-monitoring en Streamlit; recurso `sql-warehouse` + `GRANT SELECT` al service principal en unity catalog. (Cambiar nombre del catálogo en la app en los dos ficheros app.py y app.yaml)
  * Ejemplo: Ejercicio de evolucionar la app para mostrar también en un mapa los puntos de carga disponibles.
  * Pausar al terminar.

## 7 · Lakebase 
- **Lakebase**: Postgres gestionado / OLTP; debate OLTP vs lakehouse. Suspend after 5 minutes y Max: 1 CU (~2 GB RAM)
  * Ejecutar para generar datos en el schema: ev_stations_postgres.sql
- **Federar**: Federar el Lakebase de Postgre en UC.

## 8 . Secrets
- **Create scope** #secrets/createScope
  * Leer en notebook** →  secret = dbutils.secrets.get(scope="<scope-name>", key="<key-nam
- **Buenas prácticas** → nunca imprimir el valor, nunca en logs

## ANEXO

### Databricks CLI — Instalación y Configuración en Windows

Guía para instalar y configurar la Databricks CLI en Windows usando **WinGet**.
---
## Requisitos previos

- Windows 10 / 11
- PowerShell o CMD con permisos de administrador
- Acceso a un workspace de Databricks

---

## 1. Instalación

Abre **PowerShell como administrador** y ejecuta:

```powershell
winget install Databricks.DatabricksCLI
```

Reinicia el terminal y verifica que la instalación fue correcta:

```powershell
databricks --version
```

> Deberías ver algo como `Databricks CLI v0.x.x`

---

## 2. Autenticación con OAuth (U2M)

La autenticación **OAuth User-to-Machine (U2M)** es la opción recomendada. No requiere gestionar tokens manualmente — abre el navegador para que inicies sesión con tu cuenta de Databricks.

### Iniciar el flujo OAuth

> Sustituye la URL por la de tu workspace de Azure Databricks.

Se abrirá el navegador automáticamente para que inicies sesión. Una vez autenticado, el token se guarda de forma segura en tu máquina y se renueva solo. Si trabajas con varios workspaces, usa perfiles con nombre:

```powershell
databricks auth login --host https://adb-XXXXXXXXXXXX.azuredatabricks.net --profile mi-workspace
```

Para usar ese perfil en los comandos:

```powershell
databricks clusters list --profile mi-workspace
```

### Ver los perfiles configurados (%/USUARIO/./databrickscfg)

```powershell
databricks auth profiles
```

---

## 3. Verificar la conexión

Comprueba que la autenticación funciona listando los clusters:

```powershell
databricks clusters list
```

---

## 4. Comandos útiles

```powershell
# Listar clusters
databricks clusters list

# Ver jobs
databricks jobs list

# Ejecutar un job
databricks jobs run-now --job-id <ID>
```

---

## 5. Databricks bundle

```powershell
# Validar que el bundle está bien configurado
databricks bundle validate

# Desplegar en el target por defecto (dev)
databricks bundle deploy

# Desplegar en producción
databricks bundle deploy --target prod

# Ejecutar el job tras desplegar
databricks bundle run mi_job

# Destruir el despliegue
databricks bundle destroy
```
