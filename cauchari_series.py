import os
os.environ["AWS_NO_SIGN_REQUEST"] = "YES"

import csv
from datetime import date
from pystac_client import Client
from odc.stac import load
import matplotlib.pyplot as plt

ponds = [-66.83, -23.77, -66.67, -23.58]
catalog = Client.open("https://earth-search.aws.element84.com/v1")

rows = []
for year in range(2019, 2025):
    for month in range(1, 13):
        search = catalog.search(
            collections=["sentinel-2-l2a"],
            bbox=ponds,
            datetime=f"{year}-{month:02d}",
            query={"eo:cloud_cover": {"lt": 10}},
        )
        images = list(search.items())
        days = sorted({image.datetime.date() for image in images})

        # Try each clear day until one has full coverage
        for day in days:
            todays = [image for image in images if image.datetime.date() == day]
            data = load(
                todays,
                bands=["green", "swir16"],
                bbox=ponds,
                crs="EPSG:32719",
                resolution=20,
                groupby="solar_day",
            )
            shot = data.isel(time=0)
            green = shot["green"].astype("float32")
            swir = shot["swir16"].astype("float32")

            coverage = float((green > 0).mean()) * 100
            if coverage < 99:
                continue

            brine = ((green - swir) / (green + swir) > 0) & (swir < 2000)
            # Skip the top 150 rows to leave out the fan-shaped ponds
            area = round(int(brine[150:].sum()) * 20 * 20 / 1_000_000, 1)
            rows.append([day, area])
            print(day, area)
            break

with open("cauchari_area.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["date", "brine_km2"])
    writer.writerows(rows)

plt.plot([r[0] for r in rows], [r[1] for r in rows])
plt.axvline(date(2023, 6, 1), color="red", linestyle="--", label="First production")
plt.ylabel("Brine area (km2)")
plt.title("Cauchari-Olaroz pond build-out")
plt.legend()
plt.savefig("cauchari_series.png", dpi=150)
print("Saved cauchari_area.csv and cauchari_series.png")
