
import pandas as pd
import numpy as np

# Load within-stint summary
df = pd.read_csv(
    "data/processed/within_stint_summary.csv"
)

# Keep age groups supported by at least 5 stints
df = df[df["stint_count"] >= 5].copy()

print("ESTIMATED TYRE DEGRADATION RATE")
print("--------------------------------")

results = []

for compound in df["compound"].unique():

    subset = df[df["compound"] == compound]

    x = subset["tyre_age"].to_numpy()
    y = subset["median_lap_change"].to_numpy()

    # Fit a straight line
    slope, intercept = np.polyfit(x, y, 1)

    # Calculate R-squared
    predicted = slope * x + intercept
    ss_res = np.sum((y - predicted) ** 2)
    ss_total = np.sum((y - np.mean(y)) ** 2)
    r_squared = 1 - (ss_res / ss_total)

    results.append({
        "compound": compound,
        "degradation_seconds_per_lap": slope,
        "r_squared": r_squared,
        "age_groups": len(subset)
    })

    print(f"\n{compound} TYRES")
    print(f"Estimated change per tyre-age lap: {slope:.4f} seconds")
    print(f"R-squared: {r_squared:.4f}")
    print(f"Age groups included: {len(subset)}")

# Save results
results_df = pd.DataFrame(results)
results_df.to_csv(
    "data/processed/degradation_rate_summary.csv",
    index=False
)

print("\nSaved to data/processed/degradation_rate_summary.csv")
