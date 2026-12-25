
import pandas as pd

# Load analysis-ready data
df = pd.read_csv("data/processed/f1_analysis_ready.csv")

# Keep eligible racing laps and exclude race-start lap
df = df[
    (df["analysis_eligible"] == True)
    & (df["lap_number"] > 1)
].copy()

# Sort laps chronologically within each tyre stint
df = df.sort_values(
    ["driver_number", "stint_number", "lap_number"]
)

# Calculate each stint's first eligible lap time
df["stint_baseline"] = (
    df.groupby(["driver_number", "stint_number"])["lap_duration"]
    .transform("first")
)

# Calculate lap-time change relative to that stint's baseline
df["lap_time_change"] = (
    df["lap_duration"] - df["stint_baseline"]
)

# Summarise each stint at each tyre age
stint_summary = (
    df.groupby(
        ["compound", "driver_number", "stint_number", "tyre_age"]
    )
    .agg(
        median_change=("lap_time_change", "median"),
        lap_count=("lap_duration", "count")
    )
    .reset_index()
)

# Combine stint-level changes by compound and tyre age
summary = (
    stint_summary.groupby(["compound", "tyre_age"])
    .agg(
        stint_count=("median_change", "count"),
        median_lap_change=("median_change", "median"),
        mean_lap_change=("median_change", "mean")
    )
    .reset_index()
)

# Round results
summary["median_lap_change"] = summary["median_lap_change"].round(3)
summary["mean_lap_change"] = summary["mean_lap_change"].round(3)

# Save both detailed and aggregated results
stint_summary.to_csv(
    "data/processed/within_stint_detail.csv",
    index=False
)

summary.to_csv(
    "data/processed/within_stint_summary.csv",
    index=False
)

print("WITHIN-STINT TYRE DEGRADATION")
print("-----------------------------")
print(summary.to_string(index=False))

print("\nTOTAL ELIGIBLE LAPS:", len(df))
print("\nSTINTS ANALYSED:", stint_summary[
    ["driver_number", "stint_number"]
].drop_duplicates().shape[0])

print("\nSaved:")
print("data/processed/within_stint_detail.csv")
print("data/processed/within_stint_summary.csv")
