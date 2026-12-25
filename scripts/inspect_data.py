from pathlib import Path
import pandas as pd

project = Path(__file__).resolve().parents[1]
data_folder = project / "data/raw"

files = [
    "lap_times/2024_bahrain_lap_times.csv",
    "tyre_stints/2024_bahrain_tyre_stints.csv",
    "pit_stops/2024_bahrain_pit_stops.csv",
    "weather/2024_bahrain_weather.csv",
    "race_control/2024_bahrain_race_control.csv"
]

for filename in files:
    path = data_folder / filename

    print("\n" + "=" * 60)
    print("DATASET:", filename)
    print("=" * 60)

    df = pd.read_csv(path)

    print("Rows and columns:", df.shape)
    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate rows:", df.duplicated().sum())

    print("\nFirst 3 records:")
    print(df.head(3).to_string(index=False))

