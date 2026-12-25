
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load the degradation summary
df = pd.read_csv(
    "data/processed/tyre_degradation_summary.csv"
)

# Keep groups with at least 5 observations
df = df[df["reliable_for_trend"] == True].copy()

# Sort by compound and tyre age
df = df.sort_values(["compound", "tyre_age"])

# Calculate change from each compound's age-1 baseline
baseline = df.groupby("compound")["median_lap_time"].transform("first")

df["lap_time_change"] = df["median_lap_time"] - baseline

# Create chart
plt.figure(figsize=(11, 6))

for compound in df["compound"].unique():
    subset = df[df["compound"] == compound]

    plt.plot(
        subset["tyre_age"],
        subset["lap_time_change"],
        marker="o",
        label=compound
    )

plt.axhline(y=0, linestyle="--", linewidth=1)

plt.title("Tyre Degradation — 2024 Bahrain Grand Prix")
plt.xlabel("Tyre Age (Laps)")
plt.ylabel("Change in Median Lap Time (Seconds)")
plt.legend(title="Tyre Compound")
plt.grid(True, alpha=0.3)
plt.tight_layout()

# Save chart
Path("reports").mkdir(exist_ok=True)

plt.savefig(
    "reports/tyre_degradation.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Chart saved to reports/tyre_degradation.png")
