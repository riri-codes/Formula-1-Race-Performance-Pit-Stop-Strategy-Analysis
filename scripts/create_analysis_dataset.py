
import pandas as pd
from pathlib import Path

# Load the merged dataset and pit-stop records
data_path = Path("data/processed/f1_lap_tyre_analysis.csv")
pit_path = Path("data/processed/cleaned_pit_stops.csv")

df = pd.read_csv(data_path)
pit_stops = pd.read_csv(pit_path)

# Identify pit-in laps using driver number and lap number
pit_stop_pairs = set(
    zip(pit_stops["driver_number"], pit_stops["lap_number"])
)

df["is_pit_in_lap"] = [
    (driver, lap) in pit_stop_pairs
    for driver, lap in zip(df["driver_number"], df["lap_number"])
]

# Identify laps affected by the documented opening-lap collision
incident_pairs = {(18, 1), (27, 1)}

df["is_incident_affected"] = [
    (driver, lap) in incident_pairs
    for driver, lap in zip(df["driver_number"], df["lap_number"])
]

# Explain why a lap is excluded
df["exclusion_reason"] = "Included"

df.loc[~df["is_analysis_lap"], "exclusion_reason"] = (
    "Invalid lap or pit-out lap"
)

df.loc[df["is_pit_in_lap"], "exclusion_reason"] = (
    "Pit-in lap"
)

df.loc[df["is_incident_affected"], "exclusion_reason"] = (
    "Race incident"
)

# Final eligibility flag
df["analysis_eligible"] = (
    df["is_analysis_lap"]
    & ~df["is_pit_in_lap"]
    & ~df["is_incident_affected"]
)

# Save a separate dataset; preserve the original
output_path = Path("data/processed/f1_analysis_ready.csv")
df.to_csv(output_path, index=False)

# Print validation summary
print("ANALYSIS DATASET CREATED")
print("------------------------")
print("Total laps:", len(df))
print("Eligible laps:", df["analysis_eligible"].sum())
print("Excluded laps:", (~df["analysis_eligible"]).sum())

print("\nEXCLUSION REASONS:")
print(df["exclusion_reason"].value_counts())

print("\nSAVED TO:", output_path)
