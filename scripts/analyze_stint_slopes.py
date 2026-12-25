
import pandas as pd
import numpy as np

df = pd.read_csv("data/processed/within_stint_detail.csv")

results = []

# Calculate a separate slope for every stint
for (compound, driver, stint), group in df.groupby(
    ["compound", "driver_number", "stint_number"]
):

    group = group.sort_values("tyre_age")

    # Require at least 5 distinct tyre ages
    if group["tyre_age"].nunique() < 5:
        continue

    x = group["tyre_age"].to_numpy()
    y = group["median_change"].to_numpy()

    slope, intercept = np.polyfit(x, y, 1)

    results.append({
        "compound": compound,
        "driver_number": driver,
        "stint_number": stint,
        "degradation_rate": slope,
        "age_points": len(group)
    })

# Convert results into a DataFrame
slopes = pd.DataFrame(results)

# Summarise individual stint slopes
summary = (
    slopes.groupby("compound")
    .agg(
        stint_count=("degradation_rate", "count"),
        median_degradation=("degradation_rate", "median"),
        mean_degradation=("degradation_rate", "mean")
    )
    .reset_index()
)

summary = summary.round(4)

slopes.to_csv(
    "data/processed/individual_stint_slopes.csv",
    index=False
)

summary.to_csv(
    "data/processed/stint_degradation_summary.csv",
    index=False
)

print("PER-STINT DEGRADATION RESULTS")
print("-----------------------------")
print(summary.to_string(index=False))

print("\nSaved individual and summary results.")
