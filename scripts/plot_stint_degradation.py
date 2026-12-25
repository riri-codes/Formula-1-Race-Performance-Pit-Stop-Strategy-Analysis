
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

df = pd.read_csv(
    "data/processed/individual_stint_slopes.csv"
)

plt.figure(figsize=(9, 6))

compounds = ["HARD", "SOFT"]

data = [
    df[df["compound"] == compound]["degradation_rate"]
    for compound in compounds
]

plt.boxplot(data, tick_labels=compounds)

plt.title("Tyre Degradation Rate by Compound")
plt.xlabel("Tyre Compound")
plt.ylabel("Estimated Seconds per Tyre-Age Lap")
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

Path("reports").mkdir(exist_ok=True)

plt.savefig(
    "reports/stint_degradation_boxplot.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Saved: reports/stint_degradation_boxplot.png")
