from pathlib import Path
import requests
import pandas as pd

project = Path(__file__).resolve().parents[1]
base_url = "https://api.openf1.org/v1"

# Find the 2024 Bahrain Grand Prix race session
response = requests.get(
    f"{base_url}/sessions",
    params={
        "year": 2024,
        "country_name": "Bahrain",
        "session_name": "Race"
    },
    timeout=30
)
response.raise_for_status()

sessions = response.json()

if not sessions:
    raise RuntimeError("Bahrain 2024 race session not found.")

session = sessions[0]
session_key = session["session_key"]

print("Found session:", session["session_name"])
print("Session key:", session_key)

# Download historical race datasets
datasets = {
    "lap_times": "laps",
    "tyre_stints": "stints",
    "pit_stops": "pit",
    "weather": "weather",
    "race_control": "race_control"
}

for folder, endpoint in datasets.items():
    print(f"Downloading {folder}...")

    result = requests.get(
        f"{base_url}/{endpoint}",
        params={"session_key": session_key},
        timeout=60
    )
    result.raise_for_status()

    df = pd.DataFrame(result.json())

    output_folder = project / "data/raw" / folder
    output_folder.mkdir(parents=True, exist_ok=True)

    output_file = output_folder / f"2024_bahrain_{folder}.csv"
    df.to_csv(output_file, index=False)

    print(f"Saved {len(df)} records to {output_file}")

print("OpenF1 download completed!")
