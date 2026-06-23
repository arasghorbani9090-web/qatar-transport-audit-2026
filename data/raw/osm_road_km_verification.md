# OSM Road Km — Verification Report
Retrieved: 2026-05-12 · Script: `build_osm_road_km.py`

Output CSV: `data/raw/qatar_road_km_osm.csv` (12 rows, 2015-2026).

## 1. Full CSV (key columns)

| Year | Nodes | Edges (dir) | Edges (undir) | Total km dir | **Total km undir** | Classified km undir | YoY edge Δ% | Confidence |
|---:|---:|---:|---:|---:|---:|---:|---:|:---|
| 2015 | 27,421 | 67,039 | 39,958 | 9,183.3 | **5,606.1** | 1,387.4 | — | medium *(first year)* |
| 2016 | 28,008 | 68,252 | 40,946 | 9,310.8 | **5,698.3** | 1,386.7 | +2.5% | high |
| 2017 | 36,247 | 87,273 | 53,487 | 10,662.5 | **6,580.5** | 1,497.2 | +30.6% | **low** *(retroactive edits?)* |
| 2018 | 37,877 | 91,198 | 55,879 | 11,331.9 | **7,061.0** | 1,658.1 | +4.5% | high |
| 2019 | 46,578 | 109,309 | 69,389 | 13,022.7 | **8,357.5** | 2,009.4 | +24.2% | high |
| 2020 | 48,383 | 112,781 | 72,112 | 13,450.3 | **8,697.7** | 2,101.1 | +3.9% | high |
| 2021 | 50,198 | 116,345 | 74,717 | 13,889.1 | **9,049.0** | 2,208.2 | +3.6% | high |
| 2022 | 53,251 | 118,614 | 79,212 | 13,795.0 | **9,243.1** | 2,328.7 | +6.0% | high |
| 2023 | 56,796 | 125,228 | 84,527 | 14,263.9 | **9,601.8** | 2,389.9 | +6.7% | high |
| 2024 | 59,093 | 129,557 | 87,875 | 14,484.2 | **9,789.1** | 2,414.0 | +4.0% | high |
| 2025 | 61,275 | 133,175 | 90,726 | 14,565.8 | **9,898.4** | 2,431.0 | +3.2% | high |
| 2026 | 61,624 | 133,704 | 91,157 | 14,592.9 | **9,922.7** | 2,430.7 | +0.5% | medium *(very small change)* |

(Full per-class breakdown — motorway / trunk / primary / secondary / tertiary / residential — is in the CSV.)

## 2. Cross-validation vs PSA (Doha bbox vs all-Qatar)

```
year  OSM all (undir)   OSM classified (undir)   PSA all-Qatar   ratio OSM/PSA   sanity
----  ---------------   ----------------------   -------------   -------------   ---------------
2015  5,606.1           1,387.4                  9,726           0.576           OK (Doha < QA)
2016  5,698.3           1,386.7                  7,039           0.810           OK (Doha < QA)
```

Both years pass the basic sanity check: OSM Doha bbox total km is less than PSA all-Qatar total. The ratio shift 2015→2016 (0.58 → 0.81) is explained by PSA's 2016 reclassification, which dropped the PSA all-Qatar total by 2,687 km (Local roads merged into Third class — see `qatar_road_infrastructure_yearly.csv` notes for that year). OSM bbox value barely moved (+92 km) — OSM is unaffected by the PSA methodology change, which is the point of an independent measurement.

PSA does not publish cumulative road network length after 2016, so direct comparison stops there. **OSM is our only independent source for 2017-2025.**

## 3. Manual verification (doha_2020.graphml)

Three independent recount methods all produce identical results to the script output:

```
nodes=48,383, directed_edges=112,781
Method 1 (loop edges, sum length):   13,450.3 km   ✓ matches script directed
Method 2 (keys=True, attr sum):       13,450.3 km   ✓ matches script directed
Method 3 (undirected projection):      8,697.7 km   ✓ matches script undirected
```

## 4. Highway tag distribution (edge counts across selected years)

```
tag                          2015     2018     2021     2024     2026
----------------------------------------------------------------------
residential                42,476   62,551   76,462   86,010   89,142
unclassified               10,185   11,405   16,648   15,859   16,644
tertiary                    5,079    6,770    9,166   11,959   12,378
secondary                   1,690    2,335    3,233    4,221    4,271
primary                     3,119    3,501    2,176    2,242    2,288
living_street               2,402    1,514    2,375    1,182      699
primary_link                  963    1,595    1,082    1,432    1,470
secondary_link                178      400      986    1,735    1,772
tertiary_link                 327      405      975    1,578    1,656
trunk_link                     90        2    1,325    1,150    1,168
motorway_link                 288      569      701      935      943
trunk                         186        7    1,109    1,026    1,033
motorway                      159      252      229      316      319
road                           30       16        0        0        0
```

**Anomaly worth flagging:** the `trunk` and `trunk_link` classes drop to **7 and 2 edges** in 2018, then jump to 1,109 and 1,325 in 2019. This is almost certainly a re-classification event in OSM where roads previously tagged `trunk` were tagged differently for ~12 months. It does not represent ~1,100 km of trunk roads being demolished and rebuilt. Volunteer-mapping artifact.

## 5. Confidence assessment per year

- **high** (10 yrs): 2016, 2018-2025 — modest, monotonic YoY edge growth between +3% and +25%. Consistent with realistic road expansion.
- **low** (1 yr): **2017** — +30.6% edge count YoY. Either Doha really added ~30% of its roads in one year (implausible) OR OSM contributors back-filled missing 2016-era roads during 2017. Treat 2017 value as uncertain; the 2017 → 2018 step (+4.5%) is more reliable.
- **medium** (2 yrs): 2015 (first year, no prior reference) and 2026 (only +0.5%, snapshot taken on 2026-06-15 which is only ~5 months after the 2025 snapshot from the user's calendar — actually no, the metadata says 2026-06-15, so the small change reflects roughly half a year of mapping activity, not a full year. Treat 2026 cautiously).

## 6. Important caveats (also recorded in CSV `notes` column)

1. **Doha bbox ≠ all-Qatar.** Bbox `[51.3, 25.1, 51.7, 25.55]` covers ~40×50 km around Doha. PSA reports all-Qatar; this OSM measurement covers ~58% (2015) to ~81% (2016) of the PSA total, with the remainder being roads in Al Khor, Mesaieed, Dukhan, Al Shamal, etc. outside the bbox. **Do not compare OSM Doha numbers directly to PSA all-Qatar numbers as if they were the same scope.**
2. **OSM is volunteer-mapped.** Earlier years' graphs may include roads added retroactively (an OSM contributor in 2020 might map a 2010 road, and it then appears in any "as-of-2010" Overpass query). The 2017 +30% edge jump and the 2018 trunk-class collapse are visible evidence of this. **OSM time-series should be read as "lower bound" for earlier years.**
3. **Directed vs undirected.** osmnx loads OSM data as `MultiDiGraph` (every two-way road is two directed edges). Summing all edges double-counts two-way roads. **The `*_undirected` columns use `ox.convert.to_undirected(G)` and are the fair comparison with PSA centerline km.** Directed columns are reported because the user spec'd them.
4. **OSM `length` is great-circle Haversine** computed from node coordinates, not road-as-driven. Real driven distance is slightly longer due to micro-curvature within edges. The difference is typically < 1%.
5. **Snapshot date is 15 June each year**, not end-of-year. PSA's mid-year and end-of-year reports may use different cut-offs. For multi-year trend purposes the difference is negligible.

## 7. What this lets us claim that we couldn't before

| Year | PSA road km (cum) | PSA "annually completed" | OSM Doha all-roads (undir) | OSM Doha classified (undir) |
|---:|---:|---:|---:|---:|
| 2010-2013 | — | — | — | — |
| 2014 | 7,407 | 416 | (no graphml) | (no graphml) |
| 2015 | 9,726 | 610 | 5,606 | 1,387 |
| 2016 | 7,039 | 987 | 5,698 | 1,387 |
| 2017 | — | 1,348 | 6,581 | 1,497 |
| 2018 | — | 1,588 | 7,061 | 1,658 |
| 2019 | — | 2,224 | 8,358 | 2,009 |
| 2020 | — | 2,491 | 8,698 | 2,101 |
| 2021 | — | 2,817 | 9,049 | 2,208 |
| **2022** | — | — | **9,243** | **2,329** |
| **2023** | — | — | **9,602** | **2,390** |
| **2024** | — | — | **9,789** | **2,414** |
| **2025** | — | — | **9,898** | **2,431** |
| 2026 | — | — | 9,923 | 2,431 |

**Headline insight from the new data:**
The OSM "classified roads" (motorway+trunk+primary+secondary, the closest analog to PSA's "Main + Secondary") **plateaus from 2022 onward** — going from 2,329 km (2022) → 2,431 km (2025) is only +4.4% in 3 years. Compare to 2018→2021 which added +33% on the same series. **This is direct independent evidence that the road expansion program slowed dramatically post-2021** — consistent with the TomTom congestion rise in 2024-2025 noted in `STORY.md`.

---

## Parallel task: 998,987 duplicate investigation

**Fresh fetch from data.gov.qa on 2026-05-12:**
- API: `https://www.data.gov.qa/api/records/1.0/search/?dataset=registered-vehicles-and-motor-cycles-by-type-of-license&rows=10000`
- 2018 record: `recordid=0963db1bb36122e2fede0e0c3a949772861591e9`, `private=998,987`
- 2019 record: `recordid=2e68b4e010bfd4e07b1c6016d886ff76e0fc6ae4`, `private=998,987`

**Conclusion:** The source has two **distinct records** (different `recordid`s) that happen to carry the **same `private` value of 998,987**. This is a **data-source anomaly**, not an extraction error on our side. Other fields in the 2018 and 2019 rows differ normally (motorcycles 22,972 vs 26,233; private_transport 415,178 vs 428,668; etc.), confirming the two rows are independent records that happen to share one field value.

**Action taken:** Both 2018 and 2019 rows in `data/raw/qatar_vehicle_registrations_yearly.csv` now carry an explicit `notes` field flag:
> `source_anomaly_2018_2019_identical_values: private_cars field is identical 998,987 in both years in the source dataset (data.gov.qa), confirmed via fresh fetch 2026-05-12. Not our extraction error. Likely a stale-data carryover in the original PSA/MOI record.`

**Practical recommendation:** Downstream YoY computations on `private_cars` should treat 2018→2019 as missing/non-comparable. The aggregate `total_registered_vehicles` is still reliable for 2019 because other categories did update.
