
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load within-stint summary
df = pd.read_csv(
    "data/processed/within_stint_summary.csv"
)

# Keep age groups represented by at least 5 stints
df = df[df["stint_count"] >= 5].copy()

plt.figure(figsize=(11, 6))

for compound in df["compound"].unique():
    subset = df[df["compound"] == compound]

    plt.plot(
        subset["tyre_age"],
        subset["median_lap_change"],
        marker="o",
        linewidth=2,
        label=compound
    )

plt.axhline(0, linestyle="--", linewidth=1)

plt.title("Within-Stint Tyre Degradation — Bahrain 2024")
plt.xlabel("Tyre Age (Laps)")
plt.ylabel("Median Lap-Time Change (Seconds)")
plt.legend(title="Tyre Compound")
plt.grid(True, alpha=0.3)
plt.tight_layout()

Path("reports").mkdir(exist_ok=True)

plt.savefig(
    "reports/within_stint_tyre_degradation.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Chart saved successfully:")
print("reports/within_stint_tyre_degradation.png")
