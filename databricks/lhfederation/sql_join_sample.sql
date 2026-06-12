SELECT s.*, es.*
FROM demo_albego_dev.silver.sessions s
JOIN ev_stations_sql_catalog.ev.ev_stations es
  ON s.station_id = es.station_id
