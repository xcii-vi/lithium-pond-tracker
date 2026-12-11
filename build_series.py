import os
os.environ["AWS_NO_SIGN_REQUEST"] = "YES"

import csv
from pystac_client import Client
from odc.stac import load

ponds = [-68.45, -23.70, -68.20, -23.35]
catalog = Client.open("https://earth-search.aws.element84.com/v1")


def area_km2(wet_block):
    return round(int(wet_block.sum()) * 20 * 20 / 1_000_000, 1)


rows = []
for year in range(2019, 2027):
    for month in range(1, 13):
        search = catalog.search(
            collections=["sentinel-2-l2a"],
            bbox=ponds,
            datetime=f"{year}-{month:02d}",
            query={"eo:cloud_cover": {"lt": 10}},
        )
        images = list(search.items())
        if not images:
            continue

        # Keep only the first clear day of the month
        day = min(image.datetime.date() for image in images)
        todays = [image for image in images if image.datetime.date() == day]

        data = load(
            todays,
            bands=["green", "swir16"],
            bbox=ponds,
            crs="EPSG:32719",
            resolution=20,
            groupby="solar_day",
        )
        first = data.isel(time=0)
        green = first["green"].astype("float32")
        swir = first["swir16"].astype("float32")
        wet = (green - swir) / (green + swir) > 0

        north = area_km2(wet[:1350])
        south = area_km2(wet[1350:1850])
        rows.append([day, north, south])
        print(day, north, south)

with open("pond_area.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["date", "north_km2", "south_km2"])
    writer.writerows(rows)

print("Saved pond_area.csv")
