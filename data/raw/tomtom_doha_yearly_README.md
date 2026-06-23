# TomTom Traffic Index — Doha, Qatar (yearly)

File: `tomtom_doha_yearly.csv`
Retrieved: 2026-05-12
Source: Wayback Machine snapshots of https://www.tomtom.com/traffic-index/ranking/

## Why 2015-2021 is empty

TomTom did not track Doha in its Traffic Index until the **2023 report** (released early 2023, covering traffic year 2022). Verification:

- The old (Angular) site's `data.json` (snapshots from 2017-07, 2018-04, 2018-07, 2019-03, 2019-03) ships 390 cities across 48 countries — **none of them Qatar**.
  - Sample snapshot: https://web.archive.org/web/20180417094756/https://www.tomtom.com/en_gb/trafficindex/data.json
- Wayback snapshots of the new (Astro) site's `/traffic-index/ranking/` for 2019-08, 2020-01, 2021-01, 2022-01, 2022-09, 2023-01 all contain Moscow, Istanbul, Mexico City etc. but **no Doha**. Doha first appears in the 2023-04-03 snapshot.

Rows for 2015-2021 carry `data_status=not_tracked_by_tomtom` and all metric columns are blank by design — they have **not** been estimated or imputed.

## Schema changes across years

TomTom changed both their geometry definitions and metric fields three times in the period covered. The `schema_version` column flags which generation each row belongs to.

| schema_version | Years     | Key fields                                                                 |
|----------------|-----------|----------------------------------------------------------------------------|
| `none`         | 2015-2021 | n/a (city not tracked)                                                     |
| `2022_v1`      | 2022      | `rank`, `timePerKmS`, `allDays.avgSpeedKmh`, `amPeak`/`pmPeak`. **No congestion %.** |
| `2023_v1`      | 2023      | Adds `congestionLevel` (%) to `allDays`/`amPeak`/`pmPeak`, plus `Time_in_rush_hour_per_year` (hours). |
| `2024_v2`      | 2024      | New `c` (congestion %, **new scale**), `v` (km/h), `t` (s/km) inside `allDays`. Adds `rankCongestion` separate from `rank` (which is now time-based). `peakSummary.timeLost` replaces `Time_in_rush_hour_per_year`. No per-peak speed breakdown. |
| `2025_v3`      | 2025      | Renames `rank` -> `cRank`. Adds `d15` (seconds delay per 15 km), `tLostRush` (hours lost in rush per year), `highwayKmRatio`. **No per-peak breakdown, no `timePerKmS`/`t`.** |

## City vs Metro

Every covered year has two Doha entries with different geometries:

- **city** = tighter inner-city polygon. Slower speeds, higher congestion, smaller `s` (vehicle-km sample).
- **metro** = broader metropolitan polygon. Faster speeds, lower congestion. This is the "headline" figure on the city overview page.

I classified the two entries per year by `avgSpeedKmh`/`v`: the lower-speed entry is the city polygon, the higher-speed is metro. This convention is stable across all four covered years.

## Column reference

| Column | Meaning |
|---|---|
| `year` | Traffic year the data covers (not the report-release year). |
| `data_status` | `covered` if Doha is in the TomTom data for that year, else `not_tracked_by_tomtom`. |
| `schema_version` | See table above. |
| `traffic_year_in_data` | The `year` field as stored inside the snapshot JSON — should match `year`. |
| `snapshot_date` | Wayback snapshot date (YYYY-MM-DD) for the row's source. |
| `source_url` | Direct Wayback playback URL of the ranking page used. |
| `retrieved_date` | When the CSV was generated. |
| `city_rank` / `metro_rank` | TomTom's published rank for the city polygon / metro polygon. From `rank` (2022-2024) or `cRank` (2025). |
| `city_rank_congestion` / `metro_rank_congestion` | Separate congestion-based rank introduced in `2024_v2`. Blank elsewhere. |
| `city_congestion_pct` / `metro_congestion_pct` | All-day congestion %. From `allDays.congestionLevel` (2023) or `allDays.c` (2024) or top-level `c` (2025). **Scales are NOT comparable across schemas — see caveats.** |
| `city_avg_speed_kmh` / `metro_avg_speed_kmh` | All-day average speed (km/h). From `allDays.avgSpeedKmh` or `allDays.v` or `v`. |
| `city_time_per_km_s` / `metro_time_per_km_s` | Seconds per km, all-day average. Not in `2025_v3`. |
| `city_am_peak_speed_kmh` / `metro_am_peak_speed_kmh` | Average speed during morning peak hour (hour:7). Not in `2024_v2`/`2025_v3`. |
| `city_pm_peak_speed_kmh` / `metro_pm_peak_speed_kmh` | Same for evening peak (typically hour:17-18). Not in `2024_v2`/`2025_v3`. |
| `city_am_peak_congestion_pct` / `metro_am_peak_congestion_pct` | Morning-peak congestion %, only in `2023_v1`. |
| `city_pm_peak_congestion_pct` / `metro_pm_peak_congestion_pct` | Evening-peak congestion %, only in `2023_v1`. |
| `city_time_in_rush_hour_per_year_h` / `metro_time_in_rush_hour_per_year_h` | Hours per year lost in rush (`Time_in_rush_hour_per_year`), only in `2023_v1`. |
| `city_time_lost_rush_h` / `metro_time_lost_rush_h` | Equivalent measure in newer schemas: `peakSummary.timeLost` (2024) or `tLostRush` (2025). Hours per year. |
| `city_highway_km_ratio` / `metro_highway_km_ratio` | Share of road network that is highway. Only in `2025_v3`. |
| `notes` | Year-specific caveats. |

## Caveats for cross-year comparison

1. **Congestion % is not comparable across schemas.** The 2023 `congestionLevel` (e.g. metro 7) and the 2024+ `c` (e.g. metro 14.3) are computed differently. TomTom did not publish a conversion formula. Treat 2023 as an isolated point; treat 2024 and 2025 as comparable to each other.
2. **Rank is not comparable across schemas.** In 2022/2023 the unified `rank` was time-based against ~387 cities. In 2024, `rank` is still time-based but the pool grew (~500 cities) and a new `rankCongestion` was published alongside. In 2025, `cRank` is congestion-based by default. The pool size changed every year, so a higher rank number doesn't necessarily mean worse traffic.
3. **City polygon vs metro polygon was redefined between schemas.** In 2022 the two ranks for Doha were 267 (city) / 276 (metro). In 2025 they are 246 (city) / 410 (metro). The big change in the metro figure between 2024 and 2025 is at least partly a polygon redefinition, not a real traffic shift.
4. **Snapshot dates are NOT the data dates.** For each row, the data covers calendar year `year`; the `snapshot_date` is when Wayback captured the page that published that year's data, usually a few months after the calendar year ended.
5. **The "highway speed" metric the original task asked for does not exist in any TomTom schema** for Doha — TomTom publishes road-mix breakdown (`highwayKmRatio` in 2025) but not separate highway-only speed figures on the public page. Dropped per request.
6. **2024 row uses snapshot 2025-01-08**, which is when the 2025 report (covering 2024 data) had just been released. **2025 row uses snapshot 2026-02-01**, the first capture after the 2026 report dropped (the 2026-01-11 capture still showed 2024 data). The 2026-02 figures match the current live page exactly as of retrieval.
