from pathlib import Path
import pandas as pd

PROJECT = Path(__file__).resolve().parents[1]
PROCESSED = PROJECT / "data" / "processed"

# Load cleaned datasets
laps = pd.read_csv(PROCESSED / "cleaned_lap_times.csv")
stints = pd.read_csv(PROCESSED / "cleaned_tyre_stints.csv")

# Ensure matching data types
laps["driver_number"] = pd.to_numeric(laps["driver_number"])
stints["driver_number"] = pd.to_numeric(stints["driver_number"])

laps["lap_number"] = pd.to_numeric(laps["lap_number"])
stints["lap_start"] = pd.to_numeric(stints["lap_start"])
stints["lap_end"] = pd.to_numeric(stints["lap_end"])

# Match each lap to the latest tyre stint
merged = pd.merge_asof(
    laps.sort_values("lap_number"),
    stints.sort_values("lap_start"),
    left_on="lap_number",
    right_on="lap_start",
    by="driver_number",
    direction="backward"
)

# Keep only laps that fall within the matched stint
merged = merged[
    merged["lap_end"].notna() &
    (merged["lap_number"] <= merged["lap_end"])
].copy()

# Calculate tyre age for each lap
merged["tyre_age"] = (
    merged["tyre_age_at_start"] +
    merged["lap_number"] -
    merged["lap_start"]
)

# Save analytical dataset
output = PROCESSED / "f1_lap_tyre_analysis.csv"
merged.to_csv(output, index=False)

print("\nMERGING COMPLETED")
print("Total merged records:", len(merged))
print("\nCompound distribution:")
print(merged["compound"].value_counts())
print("\nAverage lap time by compound:")
print(merged.groupby("compound")["lap_duration"].mean())
print("\nSaved to:", output)
