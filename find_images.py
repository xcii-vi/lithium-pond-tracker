from pystac_client import Client

# A box around the lithium ponds: west, south, east, north
ponds = [-68.45, -23.70, -68.20, -23.35]

catalog = Client.open("https://earth-search.aws.element84.com/v1")

search = catalog.search(
    collections=["sentinel-2-l2a"],
    bbox=ponds,
    datetime="2019-01-01/2019-12-31",
    query={"eo:cloud_cover": {"lt": 10}},
)

images = list(search.items())
print(f"Found {len(images)} images")
for image in images[:5]:
    print(image.datetime.date(), image.properties["eo:cloud_cover"])


