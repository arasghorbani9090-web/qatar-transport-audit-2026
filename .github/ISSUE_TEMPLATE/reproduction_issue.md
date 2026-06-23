---
name: Reproduction issue
about: A published value or figure does not regenerate from the scripts in this repository
title: "[REPRO] "
labels: reproduction
---

**Which value or figure?**
Example: Figure 3 master chart, OSM classified-road series 2022 value.

**What did you observe?**
Example: I ran `python code/build_osm_road_km.py` and the 2022 row in `data/raw/qatar_road_km_osm.csv` came out as 2,394 km instead of the published 2,431 km.

**What did you expect?**
The value shown in `paper/manuscript.pdf` or in the relevant CSV at commit `main`.

**Steps to reproduce**
1. Clone at commit hash …
2. Run …
3. Compare against `paper/manuscript.pdf` page …

**Environment**
- Python version:
- `osmnx` version:
- `networkx` version:
- OS:

**Logs / output**
```
paste relevant terminal output here
```
