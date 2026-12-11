import csv
from datetime import date
import matplotlib.pyplot as plt

dates, areas = [], []
with open("cauchari_area.csv") as f:
    for row in csv.DictReader(f):
        day = date.fromisoformat(row["date"])
        # Keep July to November only: the dry season
        if 7 <= day.month <= 11:
            dates.append(day)
            areas.append(float(row["brine_km2"]))

plt.plot(dates, areas, marker="o")
plt.axvline(date(2023, 6, 1), color="red", linestyle="--", label="First production")
plt.axhline(12, color="grey", linestyle=":", label="Planned pond area (12 km2)")
plt.ylabel("Brine area (km2)")
plt.title("Cauchari-Olaroz pond build-out, dry season only")
plt.legend()
plt.savefig("cauchari_clean.png", dpi=150)
print(len(dates), "dry-season readings plotted")
