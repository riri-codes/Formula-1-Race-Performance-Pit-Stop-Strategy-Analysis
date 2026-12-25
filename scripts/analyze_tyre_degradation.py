
import pandas as pd

# Load analysis-ready data
df = pd.read_csv("data/processed/f1_analysis_ready.csv")

# Keep eligible laps and exclude the race-start lap
df = df[
    (df["analysis_eligible"] == True)
    & (df["lap_number"] > 1)
].copy()

# Summarise lap times by compound and tyre age
degradation = (
    df.groupby(["compound", "tyre_age"])
    .agg(
        lap_count=("lap_duration", "count"),
        mean_lap_time=("lap_duration", "mean"),
        median_lap_time=("lap_duration", "median")
    )
    .reset_index()
)

# Flag groups with enough observations for the main chart
degradation["reliable_for_trend"] = (
    degradation["lap_count"] >= 5
)

# Round lap times
degradation["mean_lap_time"] = degradation["mean_lap_time"].round(3)
degradation["median_lap_time"] = degradation["median_lap_time"].round(3)

# Save refined summary
output = "data/processed/tyre_degradation_summary.csv"
degradation.to_csv(output, index=False)

print("REFINED TYRE DEGRADATION SUMMARY")
print("--------------------------------")
print(degradation.to_string(index=False))

print("\nOBSERVATIONS AFTER FILTERING:")
print("Total eligible laps:", len(df))

print("\nRELIABLE AGE GROUPS:")
print(
    degradation[degradation["reliable_for_trend"]]
    .groupby("compound")["tyre_age"]
    .agg(["min", "max", "count"])
)

print("\nSaved to:", output)
