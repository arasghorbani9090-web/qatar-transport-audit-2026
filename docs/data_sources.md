# Data sources

Six independent public data sources back the audit. This page lists each source, the CSV files that carry the extracted observations, the substantive columns in each CSV, and the retrieval-date conventions. A condensed data dictionary follows the source-by-source breakdown.

Every CSV in `data/` carries two provenance columns:

- `source_url` — exact URL the value was retrieved from (Wayback Machine snapshot URL where applicable)
- `retrieved_date` — ISO calendar date of retrieval

Wherever an extraction step depended on a cached PDF, the cache filename and its SHA1 are recorded inside the file's documentation block in [data/raw/osm_road_km_verification.md](../data/raw/osm_road_km_verification.md) or the related verification note.

---

## 1. Planning and Statistics Authority (PSA)

Wayback-archived `psa.gov.qa` content. Three series are extracted from this source:

- **Annual resident population, 2010–2024** — mid-year totals plus the male/female split.
  - File: [data/raw/qatar_population_yearly.csv](../data/raw/qatar_population_yearly.csv)
- **Road network length, 2014–2019** — cumulative total road length plus annually-completed kilometres, extracted from the PSA Transport-chapter "Length of Roads" table.
  - File: [data/raw/qatar_road_infrastructure_yearly.csv](../data/raw/qatar_road_infrastructure_yearly.csv)
- **Qatar Monthly Statistics (QMS) bulletins, January 2023 – June 2024** — 18 issues (numbers 109–127, excluding duplicate 123) extracted with `pdfplumber` from bilingual Arabic/English PDFs.
  - File: [data/raw/qatar_monthly_vehicle_registrations.csv](../data/raw/qatar_monthly_vehicle_registrations.csv)
  - Verification note: [data/raw/monthly_vehicle_verification.md](../data/raw/monthly_vehicle_verification.md)

## 2. data.gov.qa Open Data Portal

OpenDataSoft API, queried at `data.gov.qa`. Two series:

- **Registered-vehicle fleet stock, 2011–2022** — Ministry of Interior Traffic Department republication.
  - File: [data/raw/qatar_vehicle_registrations_yearly.csv](../data/raw/qatar_vehicle_registrations_yearly.csv)
  - Known artefact: identical `private_cars` value of 998,987 in both 2018 and 2019. The duplicate is a source-side artefact verified through re-fetch; the `total_vehicles` column is unaffected and is the analytical column used in the manuscript.
- **Road km annually completed, extended through 2021** — data.gov.qa republication of the PSA "Length of Roads" series.
  - File: [data/raw/qatar_roads_annual_completed_extended.csv](../data/raw/qatar_roads_annual_completed_extended.csv)

## 3. PSA Foreign Trade microdata (NPC Request #318)

Primary import-side source. Supplied directly by Qatar's National Planning Council in response to data Request #318 (received 2026-05-13). Reports Qatar's vehicle imports at HS12 sub-category × partner-country resolution, for 2010 through April 2026, with quantity (units), net weight (kg), and value (Qatari Riyal) columns per year. Classified C0 Public by the Council.

- Raw microdata: [data/raw/psa_foreign_trade_microdata_npc_request_318.xlsx](../data/raw/psa_foreign_trade_microdata_npc_request_318.xlsx)
- Per-chapter aggregates: [data/raw/qatar_imports_8703_psa_official.csv](../data/raw/qatar_imports_8703_psa_official.csv), [data/raw/qatar_imports_8704_psa_official.csv](../data/raw/qatar_imports_8704_psa_official.csv)
- Analysis-ready: [data/analysis/qatar_imports_psa_official_yearly.csv](../data/analysis/qatar_imports_psa_official_yearly.csv)
- Top-12 origins: [data/analysis/qatar_imports_psa_top_origins.csv](../data/analysis/qatar_imports_psa_top_origins.csv)
- Japan/China share: [data/analysis/qatar_imports_japan_china_share.csv](../data/analysis/qatar_imports_japan_china_share.csv)

The series is referred to as "PSA Foreign Trade" throughout the paper even though the data was supplied through the NPC, because Amiri Decision No. 13 of 2024 abolished the PSA as a standalone body and transferred custody of the Foreign Trade series to the National Planning Council. The dataset itself is the historical PSA series, now published through the NPC.

## 4. UN Comtrade public-preview API

External cross-validation source for HS8703 imports 2010–2024. Endpoint: `comtradeplus.un.org/PublicQuery/PreviewData?reporterCode=634&partnerCode=0&period=ALL&typeCode=C&freqCode=A`.

- File: [data/raw/qatar_vehicle_imports_yearly_with_psa.csv](../data/raw/qatar_vehicle_imports_yearly_with_psa.csv)
- Reconciliation table: [data/analysis/qatar_imports_psa_vs_comtrade_verification.csv](../data/analysis/qatar_imports_psa_vs_comtrade_verification.csv)

The PSA-vs-Comtrade value column matches to within 0.1 percent every overlapping year. The quantity column diverges in earlier years, consistent with HS-classification-vintage aggregation rules; see [methodology.md](methodology.md) §3 for the reconciliation.

## 5. OpenStreetMap historical via Overpass-API

12 yearly snapshots of the Doha bounding box `[51.30, 25.10, 51.70, 25.55]` (WGS-84 longitude/latitude — approximately 40 by 50 km), snapshot date 15 June of each target year. Tooling: `osmnx` 2.1 + `networkx` 3.6.

- Extracted-length CSV: [data/raw/qatar_road_km_osm.csv](../data/raw/qatar_road_km_osm.csv)
- Verification note: [data/raw/osm_road_km_verification.md](../data/raw/osm_road_km_verification.md)
- `.graphml` snapshots are not redistributed in this GitHub repository because of their combined size; they are included in the Zenodo deposit at `data/historical_library/graphs/`.

## 6. TomTom Traffic Index

Wayback-archived TomTom ranking pages for Doha 2022–2025 (years prior to 2022 are recorded as `not_tracked_by_tomtom`).

- File: [data/raw/tomtom_doha_yearly.csv](../data/raw/tomtom_doha_yearly.csv)
- Documentation: [data/raw/tomtom_doha_yearly_README.md](../data/raw/tomtom_doha_yearly_README.md)

The TomTom report schema changed between 2023 and 2024, so only the 2024-to-2025 transition is fully apples-to-apples comparable in the published manuscript (see [findings.md](findings.md) §4).

---

## Condensed column dictionary

Substantive analytical columns only — every CSV also carries `source_url` and `retrieved_date`.

### Population (`qatar_population_yearly.csv`)

| Column | Type | Description |
|---|---|---|
| year | integer | Calendar year |
| total_population | integer | PSA mid-year resident population (males + females) |
| males | integer | Male population |
| females | integer | Female population |

### Vehicle stock (`qatar_vehicle_registrations_yearly.csv`)

| Column | Type | Description |
|---|---|---|
| year | integer | Calendar year |
| total_vehicles | integer | Total registered vehicles (all categories) |
| private_cars | integer | Private cars (998,987 duplicate in 2018/2019 — source-side artefact, `total_vehicles` unaffected) |
| trucks | integer | Trucks and lorries |
| buses | integer | Buses |
| taxis | integer | Taxis |
| motorcycles | integer | Two-wheeled motorcycles |

### Vehicle inflow (`qatar_monthly_vehicle_registrations.csv`)

| Column | Type | Description |
|---|---|---|
| year, month, month_name | integer/string | Data month |
| qms_issue | string | QMS issue identifier (e.g., QMS_109_Feb_2023) |
| clr_new, clr_re_register, clr_renewal, clr_transfer_ownership, clr_cancel, clr_export, clr_modify, clr_lost_damaged | integer | Clearance-transaction categories |
| clr_total | integer | Total clearance transactions |
| newveh_private, newveh_private_motorcycles, newveh_private_transport, newveh_trailer, newveh_heavy_equipment, newveh_others | integer | New-vehicle registration categories |
| newveh_total | integer | Total new-vehicle registrations |
| extraction_status | string | `full`, `partial`, or `failed` |

### Vehicle imports — PSA microdata (`qatar_imports_psa_official_yearly.csv`)

| Column | Type | Description |
|---|---|---|
| year | integer | Calendar year |
| hs4 | integer | HS 4-digit chapter (8703 or 8704) |
| qty_vehicles | integer | Number of vehicles imported |
| value_qar | float | Import value in Qatari Riyals |
| value_usd_at_3p64_peg | float | Import value in USD at QAR/USD = 3.64 peg |
| is_partial_year | boolean | True only for 2026 (Jan–Apr) |
| period_covered | string | `full year` or `Jan-Apr only` |

### Origins and Japan/China share

`qatar_imports_psa_top_origins.csv` — top-12 partner countries per year, columns `year`, `hs4`, `country`, `qty_vehicles`.

`qatar_imports_japan_china_share.csv` — `year`, `total_qty_8703`, `japan_qty`, `china_qty`, `japan_share_pct`, `china_share_pct`, `is_partial_year`.

### UN Comtrade (`qatar_vehicle_imports_yearly_with_psa.csv`)

| Column | Type | Description |
|---|---|---|
| year | integer | Calendar year |
| comtrade_vehicles_imported_count | integer | Comtrade COUNT column |
| comtrade_value_usd, comtrade_value_qar | float | Import value |
| comtrade_net_wgt_kg | float | Net weight |
| comtrade_is_reported | boolean | True if directly reported, false if aggregate |
| comtrade_is_aggregate | boolean | True if Comtrade aggregated from sub-codes |
| comtrade_classification | string | HS classification vintage (H2/H4/H5/H6) |
| psa_vehicles_imported, psa_value_qar | integer/float | PSA-side comparison column |

### PSA × Comtrade reconciliation (`qatar_imports_psa_vs_comtrade_verification.csv`)

| Column | Type | Description |
|---|---|---|
| year | integer | Calendar year |
| hs_classification_vintage | string | H2, H4, H5, or H6 |
| comtrade_is_aggregate | boolean | Aggregate flag |
| comtrade_value_qar, psa_value_qar | float | Side-by-side values |
| value_diff_pct | float | (Comtrade − PSA) / PSA × 100 |
| comtrade_qty, psa_qty | integer | Side-by-side quantities |
| qty_ratio_comtrade_over_psa | float | Comtrade qty / PSA qty |

### Road infrastructure — PSA (`qatar_road_infrastructure_yearly.csv`)

| Column | Type | Description |
|---|---|---|
| year | integer | Calendar year |
| total_road_km_cumulative | integer | Cumulative road length (km) |
| road_km_annually_completed | integer | Newly completed road length in the year (km) |
| metric | string | `cumulative` or `annual_completion` |
| source_pdf_sha1 | string | SHA1 of the cached source PDF |
| source_pages | string | PDF page range containing the figure |

### Road infrastructure — OSM (`qatar_road_km_osm.csv`)

| Column | Type | Description |
|---|---|---|
| year | integer | Snapshot year |
| snapshot_date | ISO date | 15 June of the year |
| bbox_lonlat_wgs84 | string | `[51.30, 25.10, 51.70, 25.55]` |
| node_count, edge_count_directed, edge_count_undirected | integer | Graph topology counts |
| total_length_km_all_directed, total_length_km_all_undirected | float | Sum of all highway classes |
| length_km_motorway_*, length_km_trunk_*, length_km_primary_*, length_km_secondary_*, length_km_tertiary_*, length_km_residential_* | float | Per-class lengths (directed and undirected) |
| length_km_classified_directed | float | motorway + trunk + primary + secondary (directed) |
| length_km_classified_undirected | float | motorway + trunk + primary + secondary (undirected) — **primary supply metric** |
| yoy_edge_count_change_pct | float | Year-on-year edge-count change percent |
| confidence | string | `high`, `medium`, `low` (medium/low flag volunteer-mapping artefacts in 2017, 2018) |

### Congestion (`tomtom_doha_yearly.csv`)

| Column | Type | Description |
|---|---|---|
| year | integer | Data year |
| data_status | string | `covered` or `not_tracked_by_tomtom` |
| schema_version | string | TomTom Traffic Index schema version (`2022_v1`, `2023_v1`, `2024_v2`, `2025_v3`) |
| city_congestion_pct, metro_congestion_pct | float | Percent congestion for the two polygons |
| city_avg_speed_kmh, metro_avg_speed_kmh | float | Mean speeds |
| city_rank, metro_rank | integer | TomTom city/metro rankings |

### Unified analysis tables

`unified_yearly.csv` — joined annual table integrating population, fleet stock, OSM classified roads, and the indexed 2015 = 100 series.

`vehicles_per_km_computed.csv` — indicative density measure (all-Qatar fleet ÷ Doha-bbox classified road km), 2015–2022. See [findings.md](findings.md) §3 for interpretation caveats.

`vehicle_density_comparison.csv` — Doha alongside Singapore, Tokyo, and other international peers (retained for completeness; not used in the headline manuscript figures).

---

## Retrieval dates and snapshot identifiers

| Source | Retrieval date(s) | Snapshot identifier |
|---|---|---|
| PSA population | 2026-04 to 2026-05 | Wayback Machine timestamps recorded in `source_url` |
| PSA QMS bulletins | 2026-04 | Wayback Machine timestamps |
| PSA road infrastructure | 2026-04 | Cached PDF SHA1s recorded in `source_pdf_sha1` |
| data.gov.qa | 2026-04 to 2026-05 | OpenDataSoft API responses |
| PSA Foreign Trade microdata (NPC) | 2026-05-13 | NPC Request #318 |
| UN Comtrade | 2026-05 | API endpoint, parameters fully recorded in `source_url` |
| OpenStreetMap | 2026-05 | Overpass-API historical query, snapshot date = 15 June of each target year |
| TomTom Traffic Index | 2026-04 to 2026-05 | Wayback Machine timestamps |

A change to any retrieval date that re-runs the build pipeline should preserve every value in this dataset, by construction of the four-tier verification methodology (see [methodology.md](methodology.md) §2).
