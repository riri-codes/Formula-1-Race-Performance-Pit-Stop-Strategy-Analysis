from pathlib import Path
import requests
import json

project = Path(__file__).resolve().parents[1]

datasets = {
    "pit_stops": "https://api.jolpi.ca/ergast/f1/2024/1/pitstops.json",
    "race_results": "https://api.jolpi.ca/ergast/f1/2024/1/results.json",
    "qualifying": "https://api.jolpi.ca/ergast/f1/2024/1/qualifying.json",
}

for folder, url in datasets.items():
    output_folder = project / "data" / "raw" / folder
    output_folder.mkdir(parents=True, exist_ok=True)

    print(f"Downloading {folder}...")

    response = requests.get(url, timeout=30)
    response.raise_for_status()

    output_file = output_folder / f"2024_bahrain_{folder}.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(response.json(), file, indent=4)

    print(f"Saved: {output_file}")

print("All datasets downloaded successfully!")
