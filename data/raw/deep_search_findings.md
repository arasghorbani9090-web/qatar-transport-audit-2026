# Deep Search Findings — Qatar Transportation & Infrastructure Gap-Fill
Retrieved: 2026-05-12

## Section 1: New Data Sources Discovered

### 1.1 **Qatar Open Data Portal (data.gov.qa)** — primary breakthrough

The portal uses an OpenDataSoft v1 REST API at `https://www.data.gov.qa/api/records/1.0/search/`. The portal hosts **1,197 datasets** (PSA, MOI, Ashghal, Qatar Rail, etc. all consolidated). Searching it surfaced the data we previously thought was lost.

| Dataset ID | Title | Records | Year span | Filed CSV |
|---|---|---|---|---|
| `length-of-roads-annually-completed-by-road-type-and-year` | Road km completed by type | 8 | **2014-2021** | `qatar_roads_annual_completed_extended.csv` |
| `registered-vehicles-and-motor-cycles-by-type-of-license` | Vehicle fleet stock by license type | 12 | **2011-2022** | `qatar_vehicle_registrations_yearly.csv` |
| `registered-new-vehicles-and-motor-cycles-by-type-of-license` | New registrations by type | 108 | 2011-2022 | (not extracted; subset/long form of above) |
| `vehicle-registration-transactions-by-plate-type-and-year` | Vehicle reg transactions | 756 | 2018-2022 | (not extracted; transaction-level, very granular) |
| `road-infrastructure-components-constructed` | Monthly snapshots of road assets | 47 | **2021-2025** | `qatar_road_pavement_monthly.csv` |
| `public-transport-users` | Doha Metro / Lusail Tram / Bus monthly ridership | 26 | **2024-2026** | `qatar_public_transport_monthly.csv` |
| `completed-infrastructure-projects-by-work-category-type-and-year` | Annual project counts | 90 | 2019-2024 | (not extracted) |
| `public-infrastructure-and-buildings-construction-projects` | Project-level records | 61 | 2012-2024 | (not extracted) |
| `number-of-road-traffic-accidents-by-gender` | Annual accident counts | 20 | 2014-2023 | (not extracted) |
| `number-of-deaths-and-injuries-from-traffic-accidents` | Accident outcomes | 30 | 2014-2023 | (not extracted) |
| `new-driving-licenses-issued-by-year-vehicle-type-and-gender` | New licenses | 480 | 2018-2022 | (not extracted) |
| `driving-licenses-renewed-by-year-vehicle-type-and-gender` | License renewals | 480 | 2018-2022 | (not extracted) |
| `area-of-greenspaces-and-road-medians-by-municipality-in-qatar` | Green areas + road medians by municipality | 72 | 2012-2023 | (not extracted) |
| `buildings-by-buildings-status-and-municipality-in-census-2010-20200` | Buildings status — census-only | 24 | 2010 & 2020 censuses | (not extracted; not a yearly series) |
| `manufacture-of-motor-vehicles-trailers-and-semi-trailers` | Manufacturing output | 14 | 2019-2025 | (not extracted; not relevant for imports/registrations) |
| `trade-data-for-vehicles-and-parts-non-rail` | Trade aggregates | 5 | 2019-2023 | (not extracted) |

**API access pattern** (verified working):
```
https://www.data.gov.qa/api/records/1.0/search/?dataset=<dataset-id>&rows=<n>
```
Raw JSON dumps cached in `datagov_dumps/` (18 files, ~3 MB total). License: not declared in API response; portal homepage is unrestricted public.

**Sample 2018 record (registered-vehicles)**:
```json
{
  "year": "2018",
  "private": 998987,
  "private_transport": 415178,
  "taxis_and_limousines": 13714,
  "public_transport": 2828,
  "motorcycles": 22972,
  "trailer": 45656,
  "heavy_equipment_and_machinery": 67555,
  "government": 13608,
  "other": 7317
}
```

### 1.2 **World Bank API** — supplementary indicators

Direct road-network and vehicle indicators (`IS.ROD.*`, `IS.VEH.*`) **all return empty** for Qatar. But these annual indicators DO have data:

| Indicator | Description | Years |
|---|---|---|
| `NV.IND.TOTL.ZS` | Industry (incl construction) value added (% of GDP) | 2010-2023 (14 yr) |
| `IS.AIR.PSGR` | Air transport, passengers carried | 2010-2023 |
| `IT.CEL.SETS.P2` | Mobile cellular subscriptions per 100 people | 2010-2024 |
| `EG.ELC.ACCS.ZS` | Access to electricity (% pop) | 2010-2023 |
| `BX.KLT.DINV.WD.GD.ZS` | FDI net inflows (% GDP) | 2010-2024 |

Saved to `worldbank_qatar_supplementary.csv` (5 indicators × ~14 years = 72 rows).

### 1.3 Portals that turned out to be **not useful** for this task

- **PSA direct** (`psa.gov.qa`): all timeouts — only reachable via Wayback. Same situation as earlier rounds.
- **MOT publications** (`mot.gov.qa/en/media-center/publications`): 8 PDFs, all license/form templates (Citizens Band Radio licenses, vessel radio licenses, etc.) — no transport statistics or annual report.
- **QCB** (`qcb.gov.qa`): all stat-bulletin URLs redirect to a 404 error page. Statistical bulletins live elsewhere or behind a JS-rendered UI not crawlable.
- **MOI portal** (`portal.moi.gov.qa`): root returns 245-byte JS shell, no crawlable content.
- **Ashghal** annual reports: 0 PDF links matching "annual"/"report"/"strategy" on the homepage; CDX search timed out for `mimetype:application/pdf` filter. (But Ashghal **news** is well-indexed — already used in earlier round.)
- **GCC Statistical Centre** (`gccstat.org`): returns HTTP 406 (Not Acceptable) without browser-style headers; not easily scrapable.
- **Qatar Rail** (`qr.com.qa`): homepage is a 10KB JS shell, no static content. Ridership data flows via the Qatar Open Data Portal entry above instead.

## Section 2: Gaps That Can Now Be Filled

| Existing CSV | Gap | New source | Status |
|---|---|---|---|
| `qatar_road_infrastructure_yearly.csv` | 2020, 2021 (annually completed) | data.gov.qa `length-of-roads-annually-completed-by-road-type-and-year` | **FILLED** → see `qatar_roads_annual_completed_extended.csv`: 2020 total = 2,491 km (Main 539 / Sec 308 / Third 1,644); 2021 total = 2,817 km (Main 562 / Sec 358 / Third 1,897) |
| `qatar_road_infrastructure_yearly.csv` | 2022, 2023, 2024, 2025 (annually completed) | none | **NOT filled** — series stops at 2021 in the open-data portal |
| `qatar_road_infrastructure_yearly.csv` | 2010-2013 (all metrics) | none | **NOT filled** — pre-2014 the road table didn't exist in PSA's chapter |
| `qatar_road_infrastructure_yearly.csv` | Cumulative km after 2016 | partial — data.gov.qa `road-infrastructure-components-constructed.pavement_length_linear_km` (2021-2025 monthly) | **PARTIAL** — but the "pavement length" metric is defined differently from PSA "road network length"; **DO NOT** silently stitch the two series. Recorded separately in `qatar_road_pavement_monthly.csv`. |
| `qatar_vehicle_imports_yearly_with_psa.csv` | 2011 vehicle figure | data.gov.qa `registered-vehicles-and-motor-cycles-by-type-of-license` (2011 row = 817,083 vehicles total) | **PARTIAL** — fills the 2011 fleet-stock gap but **NOT** the 2011 import gap (registrations ≠ imports). Comtrade 2011 imports remains unfillable from this source. |
| `qatar_vehicle_imports_yearly_with_psa.csv` | 2025 | none | **NOT filled** — too early; no source has 2025 yet. |
| (no existing CSV) | Vehicle fleet stock 2011-2022 | data.gov.qa | **NEW** — `qatar_vehicle_registrations_yearly.csv`. Private cars went from 515,559 (2011) to 1,189,390 (2022) — +131%. |
| (no existing CSV) | Public transit ridership | data.gov.qa `public-transport-users` | **NEW** — `qatar_public_transport_monthly.csv` (Doha Metro + Lusail Tram + Buses, monthly Jun 2024 – Jan 2026). Latest single month: Doha Metro 7,375,367 (Dec 2025). |
| (no existing CSV) | Construction sector % of GDP | World Bank `NV.IND.TOTL.ZS` | **NEW (proxy only)** — Industry incl construction, not isolated. In `worldbank_qatar_supplementary.csv`. |
| (no existing CSV) | Building permits / annual completion counts | only census-level (2010, 2020) | **NOT filled** — Qatar does not publish an annual building-permit time series in open data. |

## Section 3: Contradictions Detected

### 3.1 None against existing CSVs (but a definitional gotcha)

The road km values for 2014-2019 in `qatar_roads_annual_completed_extended.csv` (from data.gov.qa) match our existing `qatar_road_infrastructure_yearly.csv` row-for-row:

| Year | Existing CSV (PSA PDF) | data.gov.qa | Match? |
|---|---|---|---|
| 2014 | 416 | 18+30+368 = 416 | ✓ |
| 2015 | 610 | 67+56+487 = 610 | ✓ |
| 2016 | 987 | 126+80+781 = 987 | ✓ |
| 2017 | 1348 | 309+120+919 = 1348 | ✓ |
| 2018 | 1588 | 389+245+954 = 1588 | ✓ |
| 2019 | 2224 | 500+274+1450 = 2224 | ✓ |

Two independent extractions agree. The 2020-2021 values were **new** (not previously in any CSV).

### 3.2 Cross-metric warning (NOT a contradiction)

- **PSA "road network length" 2016 = 7,039 km** (cumulative, from our existing CSV)
- **Ashghal "pavement length linear km" 2021-Jul = 11,782 km** (from `road-infrastructure-components-constructed`)
- **Ashghal "pavement length linear km" 2025-Jan = 12,983 km**

These two metrics differ by definition. PSA counts the road network (centerlines, by classification); Ashghal counts pavement linear-km (which includes shoulders/medians/multi-lane double-counts). The 5 km/yr growth implied by Ashghal's monthly snapshots (≈12,919 km in 2024-Mar → 12,983 km in 2025-Jan) is real but is NOT comparable to PSA's "annually completed" flow figure (~2,500 km/yr).

### 3.3 Registrations vs Imports — a real demand-side check

For 2018:
- Comtrade **passenger-car imports (HS8703)**: 62,014 units (annual flow, mirror estimate)
- data.gov.qa **registered private cars total**: 998,987 units (cumulative stock)
- Year-over-year change in registered private cars 2017→2018: 998,987 − 955,328 = **+43,659** new private cars

The Δ-registrations 43,659 < imports 62,014 because imports include re-export, replacement-of-scrapped, and fleet additions for commercial categories. Both numbers are internally consistent.

## Section 4: Inaccessible Resources

| Portal | Issue | Workaround tried |
|---|---|---|
| `psa.gov.qa` direct | Connection timeout (Doha-blocked or geo-firewalled at our location) | Use Wayback snapshots (working — already exhausted in prior rounds) |
| `qcb.gov.qa` Statistical Bulletins | All Pages/...aspx redirect to error page | None — bulletins live behind JS-rendered UI |
| `mot.gov.qa/en/media-center/publications` | Only 8 license/form PDFs published; no statistics | None |
| `portal.moi.gov.qa` | 245-byte JS shell, no crawlable content | None — MOI Traffic Dept data is already on data.gov.qa |
| `qr.com.qa` | 10KB JS shell, no static content | Qatar Rail data is on data.gov.qa (better) |
| `gccstat.org` | HTTP 406 Not Acceptable | Would need browser headers / requires non-API access |
| Ashghal annual reports | 0 indexed PDFs matching "annual" / "report" / "strategy" | Press releases / news (already collected) are the only public artifact |
| `mot.gov.qa` Transport Master Plan 2050 | Not visible on the publications page | Would require browser navigation |

## Section 5: Recommended Next Actions

### 5.1 Update existing CSVs

1. **`qatar_road_infrastructure_yearly.csv`** — add 2020 and 2021 rows from `qatar_roads_annual_completed_extended.csv` (already extracted; uses identical column structure for the `*_added_km` fields). Mark `total_road_km_cumulative` blank for both years (no cumulative figure published).
2. **`qatar_vehicle_imports_yearly_with_psa.csv`** — add a new column `vehicle_fleet_stock_psa` populated from `qatar_vehicle_registrations_yearly.csv` for 2011-2022. This both (a) closes the 2011 row that previously had no data at all, and (b) gives a sanity check column for every other year. Do NOT overwrite the existing Comtrade `*_count` columns.

### 5.2 Gaps that remain truly unfillable from public sources

- **Road km annually completed for 2022, 2023, 2024, 2025**: not in any open-data source. Both PSA chapters and the data.gov.qa series stop at 2021. The Ashghal pavement-length monthly series exists but measures something different.
- **Road km annually completed for 2010, 2011, 2012, 2013**: not in any open-data source. PSA's road table didn't start until 2014.
- **Annual road infrastructure budget (QAR)** as a tidy yearly figure: still no source. Only project-by-project contract awards (already in `qatar_major_road_projects.csv`).
- **Qatari-vs-non-Qatari population breakdown**: still not in any post-2008 public PSA release (already flagged in population CSV).
- **2011 vehicle IMPORTS specifically**: Comtrade has no record; PSA has no 2011 HS8703 PDF on Wayback. The fleet-stock figure for 2011 is now known, but the flow (imports) is not.
- **Annual building permits time series**: only census-level snapshots (2010, 2015, 2020) exist in open data.

### 5.3 Sources that warrant a formal request

The user already mentioned **PSA Request #318**. The remaining items that would need a similar direct request:

1. **PSA Transport chapter for traffic years 2020-2024** (road km annually completed + cumulative).
2. **MOI Traffic Department Statistics** for 2023-2025 (vehicle fleet, new registrations) — the open-data portal stops at 2022.
3. **Ashghal Annual Report** for any year 2014-2024 — the agency clearly produces these internally (referenced in budget speeches), but none are on the public site or Wayback.
4. **QCB Quarterly Statistical Bulletin** archive — likely contains construction-sector indicators, but the portal is JS-locked.

### 5.4 Supplementary CSVs delivered this round

| File | Rows | Span | Purpose |
|---|---|---|---|
| `data/raw/qatar_vehicle_registrations_yearly.csv` | 12 | 2011-2022 | Fleet stock (cars on the road, not flow) |
| `data/raw/qatar_public_transport_monthly.csv` | 25 | Jun 2024 – Jan 2026 | Doha Metro / Lusail Tram / Bus monthly ridership |
| `data/raw/qatar_road_pavement_monthly.csv` | 46 | 2021-2025 monthly snapshots | Ashghal cumulative pavement km + traffic-sign / signal counts (NOTE: different metric than PSA road km) |
| `data/raw/worldbank_qatar_supplementary.csv` | 71 | 2010-2024 (varies) | Industry-VA-%-GDP, air passengers, mobile subs, electricity access, FDI |
| `data/raw/qatar_roads_annual_completed_extended.csv` | 8 | 2014-2021 | data.gov.qa version of PSA series (now includes 2020 and 2021) |

All five CSVs follow the same `source_url` / `source_name` / `retrieved_date` discipline as our earlier output. Raw JSON dumps from data.gov.qa are cached in `datagov_dumps/` for reproducibility.
