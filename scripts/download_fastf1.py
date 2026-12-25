from pathlib import Path
import fastf1

# Identify project folder
project = Path(__file__).resolve().parents[1]

# Create cache folder
cache = project / "data/raw/fastf1_cache"
cache.mkdir(parents=True, exist_ok=True)

# Enable FastF1 cache
fastf1.Cache.enable_cache(str(cache))

print("Loading 2024 Bahrain Grand Prix data...")

# Load race session
session = fastf1.get_session(2024, 1, "R")
session.load(laps=True, telemetry=False, weather=True)

# Download lap data
laps = session.laps.copy()

for column in ["LapTime", "Sector1Time", "Sector2Time", "Sector3Time"]:
    if column in laps.columns:
        laps[column] = laps[column].dt.total_seconds()

lap_file = project / "data/raw/lap_times/2024_bahrain_laps.csv"
laps.to_csv(lap_file, index=False)

print(f"Lap data saved: {lap_file}")
print(f"Total lap records: {len(laps)}")

# Download weather data
weather = session.weather_data.copy()

weather_file = project / "data/raw/2024_bahrain_weather.csv"
weather.to_csv(weather_file, index=False)

print(f"Weather data saved: {weather_file}")
print(f"Weather records: {len(weather)}")

print("FastF1 download completed successfully!")
