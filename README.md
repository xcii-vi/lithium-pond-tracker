# Lithium pond tracker

A student project testing whether free satellite imagery can track lithium
brine operations in South America.

## The question

Lithium from brine is made by pumping salty water into large evaporation
ponds. Can the wet area of those ponds, measured from space, tell you
anything about a project before the company reports it?

## Method

1. Search the public Sentinel-2 archive for cloud-free images of a site.
2. Compute a wetness index per pixel: (green - SWIR) / (green + SWIR).
3. Count pixels that are wet and dark in infrared, which separates brine
   from bright salt crust.
4. Convert the pixel count to square kilometres.
5. Repeat monthly and plot the series.

## Findings

**Cauchari-Olaroz, Argentina (under construction during the period)**

- Brine area grew from about 2 km2 in mid-2019 to 12-13 km2 by 2023-2024.
- The operator's planned pond area was 12 km2, so the measurement lands
  within about 5% of the plan.
- Ponds were roughly 85% filled by late 2021. First production was reported
  in June 2023.

![Cauchari-Olaroz build-out](cauchari_clean.png)

| September 2019 | September 2025 |
|---|---|
| ![2019](south_2019.png) | ![2025](south_2025.png) |

**Salar de Atacama, Chile (mature site)**

- Wet pond area was close to flat from 2019 to 2024, then declined about
  10% through 2025-2026.
- Comparison with reported production volumes is still to be done.

![Atacama ponds](wet_map.png)

## Limits

- Works in the dry season only (July to November). In the wet season,
  floodwater on the salt flat looks the same as pond brine.
- One outlier (July 2020) is probably leftover floodwater.
- Once ponds are full, area stops changing, so this tracks construction,
  not output.
- Thresholds were chosen by eye, not calibrated against ground truth.

## Run it

```bash
python3 -m venv venv
source venv/bin/activate
pip install pystac-client odc-stac matplotlib
python cauchari_series.py
python plot_cauchari.py
```

## Credits

Contains modified Copernicus Sentinel data, 2019-2026, accessed through
Element 84 Earth Search. Production dates and planned pond area are from
Lithium Argentina company releases. Built with AI assistance (Claude) for
code drafting and debugging.

