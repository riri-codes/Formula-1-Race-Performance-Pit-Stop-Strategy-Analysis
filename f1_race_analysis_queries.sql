
-- =====================================================
-- PROJECT: Formula 1 Race Performance & Pit Stop Strategy
-- GRAND PRIX: 2024 Bahrain Grand Prix
-- DATABASE: f1_race_analysis
-- TABLE: lap_tyre_analysis_sql
-- PURPOSE: SQL Exploratory Data Analysis
-- =====================================================

USE f1_race_analysis;


-- QUERY 1: Lap Performance by Tyre Compound
-- Compare average lap time and tyre age for HARD and SOFT.

SELECT
    compound,
    COUNT(*) AS total_laps,
    ROUND(AVG(lap_duration), 3) AS average_lap_time,
    ROUND(AVG(tyre_age), 2) AS average_tyre_age
FROM lap_tyre_analysis_sql
WHERE analysis_eligible = 'True'
GROUP BY compound
ORDER BY average_lap_time;


-- QUERY 2: Driver Performance
-- Compare average lap time and fastest lap for each driver.

SELECT
    driver_number,
    COUNT(*) AS total_laps,
    ROUND(AVG(lap_duration), 3) AS average_lap_time,
    ROUND(MIN(lap_duration), 3) AS fastest_lap
FROM lap_tyre_analysis_sql
WHERE analysis_eligible = 'True'
GROUP BY driver_number
HAVING COUNT(*) >= 10
ORDER BY average_lap_time;


-- QUERY 3: Tyre Usage by Driver
-- Examine how many laps each driver completed on each compound.

SELECT
    driver_number,
    compound,
    COUNT(*) AS laps_on_compound,
    ROUND(AVG(tyre_age), 2) AS average_tyre_age
FROM lap_tyre_analysis_sql
WHERE analysis_eligible = 'True'
GROUP BY driver_number, compound
ORDER BY driver_number, compound;


-- QUERY 4: Lap Time by Tyre Age
-- Examine average lap times as tyre age increases.

SELECT
    compound,
    tyre_age,
    COUNT(*) AS lap_count,
    ROUND(AVG(lap_duration), 3) AS average_lap_time
FROM lap_tyre_analysis_sql
WHERE analysis_eligible = 'True'
GROUP BY compound, tyre_age
ORDER BY compound, tyre_age;


-- QUERY 5: Average Stint Length by Tyre Compound
-- Calculate stint length and compare average length by compound.

SELECT
    compound,
    COUNT(*) AS total_stints,
    ROUND(AVG(stint_length), 2) AS average_stint_length
FROM (
    SELECT
        driver_number,
        stint_number,
        compound,
        MAX(lap_end) - MIN(lap_start) + 1 AS stint_length
    FROM lap_tyre_analysis_sql
    GROUP BY
        driver_number,
        stint_number,
        compound
) AS stint_summary
GROUP BY compound
ORDER BY average_stint_length DESC;


-- QUERY 6: Pit-in Lap Performance
-- Compare average lap times on pit-in laps and other laps.
-- Pit-in laps include pit-lane entry effects.

SELECT
    is_pit_in_lap,
    COUNT(*) AS total_laps,
    ROUND(AVG(lap_duration), 3) AS average_lap_time
FROM lap_tyre_analysis_sql
WHERE lap_duration IS NOT NULL
GROUP BY is_pit_in_lap;
