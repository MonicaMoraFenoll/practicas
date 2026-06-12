-- ============================================================
-- 01 · Maestro de estaciones EV · Azure SQL Database (T-SQL)
-- Ejecutar CONECTADO a la base: sqldemodevneu01
-- Crea el esquema [ev] y la tabla [ev].[ev_stations] con datos.
-- station_id sigue el patrón del simulador: ST<idx ciudad 2díg><1..6>
-- ============================================================

-- Crear el esquema [ev] si no existe
-- (CREATE SCHEMA debe ir aislado; lo envolvemos en EXEC para evitar GO)
IF NOT EXISTS (SELECT 1 FROM sys.schemas WHERE name = N'ev')
    EXEC('CREATE SCHEMA ev');

-- Recrear la tabla
DROP TABLE IF EXISTS ev.ev_stations;

CREATE TABLE ev.ev_stations (
    station_id   VARCHAR(8)   NOT NULL PRIMARY KEY,  -- coincide con silver.sessions.station_id
    city         VARCHAR(40)  NOT NULL,
    operator     VARCHAR(40)  NOT NULL,              -- operador de la red de carga
    power_kw     NUMERIC(5,1) NOT NULL,              -- potencia máxima del punto (kW)
    is_public    BIT          NOT NULL DEFAULT 1,    -- BIT en lugar de BOOLEAN (1/0)
    install_date DATE,
    latitude     NUMERIC(9,6),                       -- para el mapa de la app
    longitude    NUMERIC(9,6)
);

-- 6 estaciones por ciudad (idx ciudad = orden del simulador)
INSERT INTO ev.ev_stations
    (station_id, city, operator, power_kw, is_public, install_date, latitude, longitude) VALUES
('ST011','Madrid','Iberdrola',  150.0, 1,  '2023-03-12', 40.4168, -3.7038),
('ST012','Madrid','Endesa X',   50.0,  1,  '2022-11-05', 40.4250, -3.6900),
('ST013','Madrid','Repsol',     22.0,  1,  '2024-01-20', 40.4100, -3.7100),
('ST014','Madrid','Iberdrola',  350.0, 1,  '2024-06-01', 40.4300, -3.6800),
('ST015','Madrid','Wenea',      50.0,  0, '2023-09-15', 40.4050, -3.7200),
('ST016','Madrid','Endesa X',   150.0, 1,  '2023-05-30', 40.4200, -3.7050),
('ST021','Barcelona','Endesa X',150.0, 1,  '2022-07-18', 41.3851,  2.1734),
('ST022','Barcelona','Iberdrola',50.0, 1,  '2023-02-10', 41.3900,  2.1650),
('ST023','Barcelona','Wenea',   22.0,  0, '2024-03-22', 41.3800,  2.1800),
('ST024','Barcelona','Repsol',  350.0, 1,  '2024-05-14', 41.4000,  2.1900),
('ST025','Barcelona','Iberdrola',150.0,1,  '2023-08-09', 41.3750,  2.1600),
('ST026','Barcelona','Endesa X',50.0,  1,  '2022-12-01', 41.3950,  2.1700),
('ST031','Valencia','Iberdrola',150.0, 1,  '2023-04-25', 39.4699, -0.3763),
('ST032','Valencia','Wenea',    50.0,  1,  '2024-02-11', 39.4750, -0.3700),
('ST033','Valencia','Endesa X', 22.0,  0, '2023-10-30', 39.4650, -0.3850),
('ST034','Valencia','Repsol',   150.0, 1,  '2024-07-03', 39.4800, -0.3650),
('ST035','Valencia','Iberdrola',350.0, 1,  '2024-04-19', 39.4600, -0.3900),
('ST036','Valencia','Endesa X', 50.0,  1,  '2023-06-22', 39.4720, -0.3720),
('ST041','Sevilla','Endesa X',  150.0, 1,  '2023-01-15', 37.3891, -5.9845),
('ST042','Sevilla','Iberdrola', 50.0,  1,  '2022-10-08', 37.3950, -5.9750),
('ST043','Sevilla','Wenea',     22.0,  0, '2024-01-29', 37.3850, -5.9900),
('ST044','Sevilla','Repsol',    150.0, 1,  '2024-06-12', 37.4000, -5.9700),
('ST045','Sevilla','Iberdrola', 50.0,  1,  '2023-07-04', 37.3800, -5.9950),
('ST046','Sevilla','Endesa X',  350.0, 1,  '2024-03-17', 37.3920, -5.9800),
('ST051','Bilbao','Iberdrola',  150.0, 1,  '2023-02-20', 43.2630, -2.9350),
('ST052','Bilbao','Endesa X',   50.0,  1,  '2022-09-11', 43.2700, -2.9250),
('ST053','Bilbao','Wenea',      22.0,  0, '2024-04-05', 43.2580, -2.9450),
('ST054','Bilbao','Repsol',     150.0, 1,  '2024-05-28', 43.2750, -2.9200),
('ST055','Bilbao','Iberdrola',  350.0, 1,  '2023-11-16', 43.2550, -2.9500),
('ST056','Bilbao','Endesa X',   50.0,  1,  '2023-03-08', 43.2660, -2.9300),
('ST061','Zaragoza','Endesa X', 150.0, 1,  '2023-05-19', 41.6488, -0.8891),
('ST062','Zaragoza','Iberdrola',50.0,  1,  '2022-08-23', 41.6550, -0.8800),
('ST063','Zaragoza','Wenea',    22.0,  0, '2024-02-27', 41.6420, -0.8950),
('ST064','Zaragoza','Repsol',   150.0, 1,  '2024-07-10', 41.6600, -0.8750),
('ST065','Zaragoza','Iberdrola',50.0,  1,  '2023-09-02', 41.6400, -0.9000),
('ST066','Zaragoza','Endesa X', 350.0, 1,  '2024-04-14', 41.6500, -0.8850),
('ST071','Malaga','Iberdrola',  150.0, 1,  '2023-06-30', 36.7213, -4.4214),
('ST072','Malaga','Endesa X',   50.0,  1,  '2022-11-22', 36.7280, -4.4150),
('ST073','Malaga','Wenea',      22.0,  0, '2024-03-09', 36.7150, -4.4300),
('ST074','Malaga','Repsol',     150.0, 1,  '2024-06-25', 36.7350, -4.4100),
('ST075','Malaga','Iberdrola',  350.0, 1,  '2023-12-13', 36.7100, -4.4350),
('ST076','Malaga','Endesa X',   50.0,  1,  '2023-04-07', 36.7230, -4.4200),
('ST081','Murcia','Endesa X',   150.0, 1,  '2023-07-21', 37.9922, -1.1307),
('ST082','Murcia','Iberdrola',  50.0,  1,  '2022-10-15', 37.9980, -1.1250),
('ST083','Murcia','Wenea',      22.0,  0, '2024-01-08', 37.9850, -1.1400),
('ST084','Murcia','Repsol',     150.0, 1,  '2024-05-19', 38.0050, -1.1200),
('ST085','Murcia','Iberdrola',  50.0,  1,  '2023-08-28', 37.9800, -1.1450),
('ST086','Murcia','Endesa X',   350.0, 1,  '2024-03-30', 37.9930, -1.1350);

-- Comprobaciones rápidas
-- SELECT COUNT(*) FROM ev.ev_stations;                          -- 48
-- SELECT operator, COUNT(*) FROM ev.ev_stations GROUP BY operator;
-- SELECT city, ROUND(AVG(power_kw),1) FROM ev.ev_stations GROUP BY city;
