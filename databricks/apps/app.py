import os

import pandas as pd
import streamlit as st
from databricks import sql
from databricks.sdk.core import Config

# --- Configuración (sobreescribible por variables de entorno) ----------------
CATALOG = os.getenv("EV_CATALOG", "demo_albego_dev")
SCHEMA  = os.getenv("EV_SCHEMA",  "gold")
TABLE   = os.getenv("EV_TABLE",   "sessions_by_city_gold")

cfg = Config()  # auth automática: service principal en Apps, perfil en local


# --- Conexión al SQL warehouse -----------------------------------------------
@st.cache_resource
def get_connection():
    warehouse_id = os.getenv("DATABRICKS_WAREHOUSE_ID")
    if not warehouse_id:
        st.error(
            "Falta DATABRICKS_WAREHOUSE_ID. Añade un SQL warehouse como "
            "recurso de la app (clave `sql_warehouse`)."
        )
        st.stop()
    return sql.connect(
        server_hostname=cfg.host,
        http_path=f"/sql/1.0/warehouses/{warehouse_id}",
        credentials_provider=lambda: cfg.authenticate,
    )


@st.cache_data(ttl=600)
def load_gold() -> pd.DataFrame:
    with get_connection().cursor() as cur:
        cur.execute(f"SELECT * FROM {CATALOG}.{SCHEMA}.{TABLE}")
        return cur.fetchall_arrow().to_pandas()


# --- UI ----------------------------------------------------------------------
st.set_page_config(page_title="EV · Sesiones por ciudad", layout="wide")
st.title("⚡ Sesiones de carga EV por ciudad")

df = load_gold()

cities   = sorted(df["city"].unique())
selected = st.multiselect("Ciudad", cities, default=cities)
fdf      = df[df["city"].isin(selected)] if selected else df

# KPIs
total_rev      = fdf["total_revenue_eur"].sum()
total_energy   = fdf["total_energy_kwh"].sum()
total_sessions = int(fdf["n_sessions"].sum())
# Duración media PONDERADA por nº de sesiones (evita la media de medias)
avg_dur = (
    (fdf["avg_duration_min"] * fdf["n_sessions"]).sum() / total_sessions
    if total_sessions else 0
)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Ingresos totales", f"{total_rev:,.0f} €")
c2.metric("Energía total",    f"{total_energy:,.0f} kWh")
c3.metric("Nº sesiones",      f"{total_sessions:,}")
c4.metric("Duración media",   f"{avg_dur:.1f} min")

st.subheader("Ranking de ingresos por ciudad")
ranking = fdf.set_index("city")["total_revenue_eur"].sort_values(ascending=False)
st.bar_chart(ranking)

st.subheader("Detalle")
st.dataframe(
    fdf.sort_values("total_revenue_eur", ascending=False),
    use_container_width=True,
    hide_index=True,
)
