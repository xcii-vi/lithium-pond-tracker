import os
os.environ["AWS_NO_SIGN_REQUEST"] = "YES"

from pystac_client import Client
from odc.stac import load
import matplotlib.pyplot as plt

year = 2025
ponds = [-66.83, -23.77, -66.67, -23.58]

catalog = Client.open("https://earth-search.aws.element84.com/v1")
search = catalog.search(
    collections=["sentinel-2-l2a"],
    bbox=ponds,
    datetime=f"{year}-09-01/{year}-09-30",
    query={"eo:cloud_cover": {"lt": 10}},
)
images = list(search.items())

data = load(
    images,
    bands=["green", "swir16"],
    bbox=ponds,
    crs="EPSG:32719",
    resolution=20,
    groupby="solar_day",
)

# Pick the day with the most complete coverage
filled = (data["green"] > 0).sum(dim=["y", "x"])
best = int(filled.argmax())
day = data.isel(time=best)
coverage = float(filled[best]) / day["green"].size * 100

green = day["green"].astype("float32")
swir = day["swir16"].astype("float32")

# Wet AND dark in infrared, so bright salt is excluded
wetness = (green - swir) / (green + swir)
brine = (wetness > 0) & (swir < 2000)

area_km2 = int(brine.sum()) * 20 * 20 / 1_000_000

print("Date:", str(day.time.values)[:10])
print("Coverage:", round(coverage), "%")
print("Brine area:", round(area_km2, 1), "km2")

plt.imshow(brine, cmap="Blues")
plt.title(f"Brine pixels, {str(day.time.values)[:10]}")
plt.savefig(f"south_{year}.png", dpi=150)
print(f"Saved south_{year}.png")
