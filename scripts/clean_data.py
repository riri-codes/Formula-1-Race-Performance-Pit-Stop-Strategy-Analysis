from pathlib import Path
import pandas as pd

PROJECT = Path(__file__).resolve().parents[1]
RAW = PROJECT / "data" / "raw"
PROCESSED = PROJECT / "data" / "processed"

PROCESSED.mkdir(parents=True, exist_ok=True)


def load_csv(relative_path):
    return pd.read_csv(RAW / relative_path)


def save_csv(df, filename):
    df.to_csv(PROCESSED / filename, index=False)
    print(f"Saved: {filename} | Rows: {len(df)}")


# ------------------------------------------------
# 1. LAP TIMES
# ------------------------------------------------

print("\nCleaning lap times...")

laps = load_csv("lap_times/2024_bahrain_lap_times.csv")

laps["date_start"] = pd.to_datetime(
    laps["date_start"], utc=True, errors="coerce"
)

numeric_columns = [
    "driver_number", "lap_number", "lap_duration",
    "duration_sector_1", "duration_sector_2",
    "duration_sector_3", "i1_speed", "i2_speed", "st_speed"
]

for col in numeric_columns:
    laps[col] = pd.to_numeric(laps[col], errors="coerce")

# Identify invalid lap times; do not silently delete them
laps["valid_lap_time"] = (
    laps["lap_duration"].notna() &
    (laps["lap_duration"] > 0)
)

# Identify pit-out laps for later analysis
laps["is_analysis_lap"] = (
    laps["valid_lap_time"] &
    (~laps["is_pit_out_lap"].fillna(False))
)

print("Invalid lap times:", (~laps["valid_lap_time"]).sum())
print("Pit-out laps:", laps["is_pit_out_lap"].sum())

print(
    "Duplicate driver/lap combinations:",
    laps.duplicated(
        subset=["driver_number", "lap_number"]
    ).sum()
)

save_csv(laps, "cleaned_lap_times.csv")


# ------------------------------------------------
# 2. TYRE STINTS
# ------------------------------------------------

print("\nCleaning tyre stints...")

stints = load_csv("tyre_stints/2024_bahrain_tyre_stints.csv")

for col in [
    "driver_number", "stint_number",
    "lap_start", "lap_end", "tyre_age_at_start"
]:
    stints[col] = pd.to_numeric(stints[col], errors="coerce")

stints["compound"] = stints["compound"].str.upper().str.strip()

stints["valid_stint"] = (
    stints["lap_start"].notna() &
    stints["lap_end"].notna() &
    (stints["lap_end"] >= stints["lap_start"])
)

print("Invalid stints:", (~stints["valid_stint"]).sum())

save_csv(stints, "cleaned_tyre_stints.csv")


# ------------------------------------------------
# 3. PIT STOPS
# ------------------------------------------------

print("\nCleaning pit stops...")

pits = load_csv("pit_stops/2024_bahrain_pit_stops.csv")

pits["date"] = pd.to_datetime(
    pits["date"], utc=True, errors="coerce"
)

for col in [
    "driver_number", "lap_number",
    "lane_duration", "stop_duration", "pit_duration"
]:
    pits[col] = pd.to_numeric(pits[col], errors="coerce")

# Stop duration is unavailable in this dataset.
# Keep missing values; do not replace them with pit duration.

save_csv(pits, "cleaned_pit_stops.csv")


# ------------------------------------------------
# 4. WEATHER
# ------------------------------------------------

print("\nCleaning weather...")

weather = load_csv("weather/2024_bahrain_weather.csv")

weather["date"] = pd.to_datetime(
    weather["date"], utc=True, errors="coerce"
)

weather_columns = [
    "air_temperature", "pressure", "humidity",
    "wind_direction", "rainfall", "wind_speed",
    "track_temperature"
]

for col in weather_columns:
    weather[col] = pd.to_numeric(weather[col], errors="coerce")

save_csv(weather, "cleaned_weather.csv")


# ------------------------------------------------
# 5. RACE CONTROL
# ------------------------------------------------

print("\nCleaning race control...")

control = load_csv("race_control/2024_bahrain_race_control.csv")

control["date"] = pd.to_datetime(
    control["date"], utc=True, errors="coerce"
)

control["driver_number"] = pd.to_numeric(
    control["driver_number"], errors="coerce"
)

control["lap_number"] = pd.to_numeric(
    control["lap_number"], errors="coerce"
)

for col in ["category", "flag", "scope", "message"]:
    control[col] = control[col].astype("string").str.strip()

save_csv(control, "cleaned_race_control.csv")


# ------------------------------------------------
# FINAL SUMMARY
# ------------------------------------------------

print("\n" + "=" * 50)
print("DATA CLEANING COMPLETED")
print("=" * 50)

for file in PROCESSED.glob("*.csv"):
    df = pd.read_csv(file)
    print(
        f"{file.name}: {df.shape[0]} rows, "
        f"{df.shape[1]} columns"
    )

print("\nRaw files have not been modified.")
print("Cleaned files saved in data/processed/")
