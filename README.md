<p align="center">
  <img src="images/banner.png" alt="Qatar Transportation Audit, 2015–2026" width="100%">
</p>

# Qatar Transportation Audit, 2015–2026

[![DOI](https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.20739091-blue)](https://doi.org/10.5281/zenodo.20739091)
[![License: CC BY 4.0](https://img.shields.io/badge/Data-CC--BY--4.0-lightgrey)](LICENSE)
[![License: MIT](https://img.shields.io/badge/Code-MIT-lightgrey)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.11%2B-blue)](#reproducibility)
[![Reproducible](https://img.shields.io/badge/Reproducible-yes-success)](#reproducibility)

**A six-source reproducible audit of Doha's road infrastructure, vehicle imports, and congestion outcomes, integrating PSA Foreign Trade microdata received via an official-channel data request to Qatar's National Planning Council (NPC Request #318).** Prepared as a manuscript for Cambridge *Data & Policy*; this repository is the full open replication package.

---

## Executive summary

Qatar invested heavily in road infrastructure during the 2014–2021 World-Cup-era expressway programme, yet the official "Length of Roads" series published by the Planning and Statistics Authority lapses after 2019, leaving the post-2021 outcome period unmeasured in the public record. This audit reconstructs a **2015–2026 demand-supply-outcome chain for Doha** from six independent public sources, with every numerical claim traceable to a CSV carrying `source_url` and `retrieved_date` columns, every PDF-derived figure SHA1-cached and news-cross-validated, and bilateral-vs-multilateral filings of the same trade flow reconciled to within 0.1 percent on value.

Beyond closing the road-km gap, the audit surfaces two findings that no single public-record source could have produced: a 2025 passenger-vehicle import acceleration to **113,816 units (+37.8 percent year-on-year, the highest annual reading since 2015)**, and a **structural shift in supplier composition from a Japan-dominant to a China-dominant regime** (Chinese-origin share of HS8703 imports: under 5 percent in 2018 → 44–46 percent in 2025).

---

## Research questions

| | Question | Where addressed |
|---|---|---|
| **Q1** | To what extent did Qatar's road network expansion track motorisation between 2015 and 2025, and where in this period can a transition be identified? | §4.1–§4.4, §4.6 |
| **Q2** | Can OpenStreetMap historical snapshots provide a credible independent measurement of road network growth in a rapidly developing city? | §3.3, §3.6 |
| **Q3** | How does the post-2021 supply trajectory co-occur with observed congestion outcomes? | §4.5, §4.6, §4.7, §4.7.b |

---

## Key findings

- **Supply slowdown.** OSM-measured classified-road growth in the Doha bounding box decelerated by **approximately seven-fold** on the cumulative-growth basis between the 2018–2021 window (+33.2 percent) and the 2022–2025 window (+4.4 percent). The deceleration is detected as a regime change at 2022 but does not reach conventional statistical significance with the small annual-observation count (Chow F-test p = 0.14); range across alternative bases is 5.4×–7.6×.
- **Demand acceleration.** Annual passenger-vehicle (HS8703) imports rose from 82,605 in 2024 to **113,816 in 2025 (+37.8 percent year-on-year)** — the highest reading since 2015. The 2025 outturn sits materially above any continuation of the 2022–2024 trend (residual bootstrap P ≤ 0.0001).
- **Indicative density.** Vehicles-per-classified-road-km (all-Qatar fleet over Doha-bbox roads, an indicative density measure) reverted from a 2017 maximum of ~1,017 to ~787 by 2022, essentially the 2015 baseline of ~788.
- **China–Japan supplier crossover.** Chinese-origin HS8703 share rose from under 5 percent in 2018 to **44–46 percent in 2025**, overtaking Japan in 2020 (narrow margin) and decisively in 2022 (Chow F = 99.5 at 2020 and F = 44.6 at 2022, both p < 0.0001).
- **Verification chain.** PSA Foreign Trade microdata and UN Comtrade value filings agree within 0.1 percent in every overlapping year (2010–2024); quantity divergence reconciled in §3.7 as HS-classification-vintage aggregation, not measurement disagreement.
- **Congestion outcome.** TomTom Doha metropolitan-polygon congestion rose +9.4 percentage points on the single apples-to-apples 2024-to-2025 step; QMIC's *Qatar Traffic Report* independently reports rising post-2021 congestion (directional corroboration only, different index family).

The audit reports **co-occurrence, not causation.** Three signals — supply slowdown, demand acceleration, congestion rise — align directionally in a single window; alternative accounts (behavioural shifts, post-event traffic patterns, Doha Metro substitution) remain compatible with the same evidence.

---

## Data sources

Six independent public data sources feed a five-node demand-supply-outcome chain. Full provenance per dataset is in [`docs/data_sources.md`](docs/data_sources.md).

| # | Source | Role | Coverage | CSVs |
|---|---|---|---|---|
| 1 | Planning and Statistics Authority (PSA), Wayback-archived | Population, road km (to 2019), QMS bulletins | 2010–2024 (population); 2014–2019 (road km); Jan 2023 – Jun 2024 (QMS) | `data/raw/qatar_population_yearly.csv`, `data/raw/qatar_road_infrastructure_yearly.csv`, `data/raw/qatar_monthly_vehicle_registrations.csv` |
| 2 | data.gov.qa Open Data Portal (OpenDataSoft API) | Fleet stock, annually completed road km | 2011–2022 (stock); 2014–2021 (road completed) | `data/raw/qatar_vehicle_registrations_yearly.csv`, `data/raw/qatar_roads_annual_completed_extended.csv` |
| 3 | **PSA Foreign Trade microdata (NPC Request #318)** | Vehicle imports HS8703 + HS8704, HS12 × partner-country resolution | 2010 – April 2026 | `data/raw/psa_foreign_trade_microdata_npc_request_318.xlsx`, `data/analysis/qatar_imports_psa_official_yearly.csv`, `data/analysis/qatar_imports_psa_top_origins.csv` |
| 4 | UN Comtrade public-preview API | Import cross-validation (bilateral vs multilateral) | 2010–2024 (HS8703) | `data/raw/qatar_vehicle_imports_yearly_with_psa.csv`, `data/analysis/qatar_imports_psa_vs_comtrade_verification.csv` |
| 5 | OpenStreetMap historical via Overpass | Classified-road km (supply) | 12 yearly snapshots 2015–2026, Doha bbox | `data/raw/qatar_road_km_osm.csv` |
| 6 | TomTom Traffic Index (Wayback-archived) | Congestion outcome | 2022–2025 (Doha) | `data/raw/tomtom_doha_yearly.csv` |

The PSA Foreign Trade microdata was supplied by Qatar's National Planning Council in response to data Request #318 (received 2026-05-13) and is classified C0 Public; it is included in this repository with the agreement of the Council. The series is referred to as "PSA Foreign Trade" because the originating producer is the Planning and Statistics Authority; Amiri Decision No. 13 of 2024 abolished the PSA as a standalone body and transferred its functions, including custody of the Foreign Trade series, to the National Planning Council.

---

## Methodology overview

Full methodology is in [`docs/methodology.md`](docs/methodology.md). Briefly:

- **Bit-level provenance.** Every CSV carries `source_url` and `retrieved_date`. PDF-derived values are SHA1-cached and shown bit-identical to fresh Wayback Machine fetches.
- **Multi-source verification (four tiers).** PDF re-fetch SHA1, two-source row-for-row matching (PSA Wayback ↔ data.gov.qa), independent news-citation cross-checks for QMS bulletins, and bilateral-vs-multilateral PSA ↔ Comtrade value match within 0.1 percent.
- **OSM road km from `.graphml`.** Twelve yearly Overpass-API historical snapshots (15 June of each year), processed with `osmnx` 2.1 + `networkx` 3.6; directed and undirected projections both reported; classified-roads metric = motorway + trunk + primary + secondary (and `_link` variants).
- **QMS monthly extraction.** Eighteen PSA Qatar Monthly Statistics bulletins (Jan 2023 – Jun 2024) extracted via `pdfplumber` spatial-table reader; 100 percent extraction success; four month-level news cross-checks match to the unit.
- **Statistical methods.** PELT and Binary Segmentation from `ruptures`, Chow F-tests for break-year candidates, residual / percentile bootstrap for ratio uncertainty, Welch t-tests for small-sample mean comparisons. Honest-reporting policy: non-significant results stated verbatim alongside descriptive findings.
- **PSA–Comtrade reconciliation.** Value columns agree within 0.1 percent in every overlapping year; quantity divergence (up to 4.08× for the H2 vintage at 2010, declining to 1.01× under H6 in 2024) reconciled as HS-classification-vintage aggregation rather than measurement disagreement.

---

## Figures

### Figure 1 — Data architecture

![Figure 1](images/figure_1_data_architecture.png)

Six independent public data sources feed a five-node demand-supply-outcome chain. The demand path (DEMAND → IMPORTS → VEHICLE STOCK) and the supply path (ROAD CAPACITY) run on parallel tracks and converge into the CONGESTION OUTCOME node.

### Figure 2 — Study area

![Figure 2](images/figure_2_study_area_bbox_map.png)

State of Qatar (left) and the Doha bounding box used for OSM extraction (right). Bbox covers Doha proper, Al Rayyan, Al Wakrah, and Lusail; excludes Al Khor, Mesaieed, and the rest of the State.

### Figure 3 — Master chart

![Figure 3](images/figure_3_master_chart.png)

Panel A: population, vehicle fleet, and OSM-measured classified roads indexed to 2015 = 100. Panel B: indicative vehicles-per-classified-road-km density measure with 2023+ flagged DATA UNCERTAIN. Panel C: TomTom Doha annual congestion (city and metropolitan polygons) with the +9.4 percentage-point 2024-to-2025 step on a consistent schema explicitly bracketed.

### Figure 4 — Annual vehicle imports HS8703 + HS8704

![Figure 4](images/figure_4_imports_hs8703_hs8704.png)

Top: HS8703 passenger cars 2010–2026 (2026 partial Jan–Apr only); the 2014–2021 World-Cup-era expressway programme window is shaded; the 2024-to-2025 acceleration of +31,211 vehicles (+37.8 percent YoY) is annotated. Bottom: HS8704 goods vehicles, supplementary series.

### Figure 5 — Japan vs China share of HS8703 imports

![Figure 5](images/figure_5_japan_china_share.png)

Japan share collapsed from a 29–46 percent range over 2010–2017 to 30 percent in 2025. Chinese-origin share rose from under 5 percent (2018) to 44–46 percent (2025); first crossover (narrow) in 2020, structural break in 2022.

---

## Repository structure

```
qatar-transport-audit-2026/
├── README.md                       (this file)
├── LICENSE                         CC-BY-4.0 (data) + MIT (code)
├── CITATION.cff                    machine-readable citation metadata
├── CHANGELOG.md                    audit trail of editorial revisions
├── paper/
│   ├── manuscript.pdf              the 36-page Cambridge Data & Policy submission
│   ├── manuscript.md               the merged manuscript markdown
│   └── references.md               APA-7 reference list
├── code/                           17 Python scripts: extraction → analysis → figures → manuscript
├── data/
│   ├── raw/                        16 raw CSVs + 5 verification MDs + the PSA Foreign Trade XLSX
│   └── analysis/                   7 derived analysis CSVs + 1 summary MD
├── docs/
│   ├── methodology.md              extended methodology
│   ├── findings.md                 narrative summary of findings
│   └── data_sources.md             column-level data dictionary
└── images/                         banner + Figures 1–5 at 300 DPI
```

---

## Reproducibility

The replication package is designed for end-to-end reproduction. All scripts are runnable in a standard scientific-Python 3.11+ environment.

### Software requirements

```
pip install pandas>=2.0 numpy>=1.26 matplotlib>=3.8 openpyxl>=3.1 \
            pdfplumber>=0.10 osmnx==2.1 networkx>=3.6 ruptures>=1.1.9 \
            scipy>=1.11 requests>=2.31 xhtml2pdf>=0.2 markdown>=3.5 \
            pypdf>=4.0 pymupdf>=1.24
```

### Reproduction steps

1. **Import series:** `python code/extract_psa_8703.py` regenerates `data/analysis/qatar_imports_psa_official_yearly.csv` from the PSA microdata Excel source.
2. **OSM supply series:** `python code/build_osm_road_km.py` regenerates `data/raw/qatar_road_km_osm.csv` from the twelve `.graphml` snapshots (see Notes).
3. **QMS demand series:** `python code/extract_qms_vehicles.py` regenerates `data/raw/qatar_monthly_vehicle_registrations.csv` from the eighteen QMS PDFs (Wayback-cached).
4. **Statistical analysis (§4.8):** PELT, Binary Segmentation, Chow F-tests, and bootstrap CIs reproduce from the relevant build scripts.
5. **Figures:** `python code/build_master_chart_v3.py`, `python code/build_figure_2_bbox_map.py`, `python code/build_figure_1_data_architecture.py`, `python code/build_figure_4_imports.py`, `python code/build_figure_5_japan_china_share.py`.
6. **Manuscript PDF:** `python code/build_manuscript_pdf.py` rebuilds the 36-page paper from `paper/manuscript.md`.

### Notes

- The 12 OpenStreetMap `.graphml` snapshots (~681 MB) are not stored in this repo. Re-run `build_osm_road_km.py` against the documented Overpass-API historical-query dates (15 June each year, 2015–2026) to regenerate them, or contact the author for a separate Zenodo deposit.
- Source PDFs (PSA QMS bulletins, PSA Transport-chapter PDFs, Ashghal news, PSA Foreign Trade PDFs — ~325 MB combined) are not stored in this repo either; every CSV carries the Wayback `source_url` so the source can be re-fetched bit-for-bit.

---

## Zenodo DOI

This repository is mirrored on Zenodo with a reserved DOI:

> **DOI:** [10.5281/zenodo.20739091](https://doi.org/10.5281/zenodo.20739091)

The Zenodo deposit contains the same files as this repository plus the manuscript PDF and machine-readable citation metadata. The DOI activates at journal acceptance; a private reviewer link is provided to the *Data & Policy* editor at submission.

---

## Citation

If you use this repository, please cite both the published article and the Zenodo deposit:

```bibtex
@article{ghorbani2026qatar,
  author    = {Ghorbani, Aras},
  title     = {Closing a Data Gap with an Official-Channel Data Request:
               A Six-Source Audit of Qatar's Road Infrastructure,
               Vehicle Imports, and Congestion Outcomes, 2015--2026},
  journal   = {Data \& Policy},
  year      = {2026},
  publisher = {Cambridge University Press},
  note      = {Manuscript under review}
}

@dataset{ghorbani2026qatar_zenodo,
  author    = {Ghorbani, Aras},
  title     = {Closing a Data Gap with an Official-Channel Data Request:
               A Six-Source Audit of Qatar's Road Infrastructure,
               Vehicle Imports, and Congestion Outcomes, 2015--2026 ---
               Replication Package},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.20739091}
}
```

A machine-readable [`CITATION.cff`](CITATION.cff) is also provided.

---

## Author

**Aras Ghorbani**
Independent Researcher, Doha, Qatar
[arasghorbani9090@gmail.com](mailto:arasghorbani9090@gmail.com)

All CRediT roles for this work: Conceptualization, Data curation, Formal analysis, Investigation, Methodology, Software, Visualization, Writing — original draft, Writing — review and editing.

---

## Licence

- **Data** (everything in `data/`, `paper/`, `images/`, and the manuscript text in `paper/manuscript.md` / `paper/manuscript.pdf`): [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) (CC-BY-4.0).
- **Code** (everything in `code/`): MIT Licence.

Full licence text in [LICENSE](LICENSE).

The PSA Foreign Trade microdata in `data/raw/psa_foreign_trade_microdata_npc_request_318.xlsx` is included under its C0 Public classification by the National Planning Council, who supplied it in response to data Request #318 (received 2026-05-13). Attribution to the National Planning Council of the State of Qatar must be preserved on any further redistribution.

---

## Acknowledgements

The author thanks the Public Relations and Communications office of Qatar's National Planning Council for fulfilling data Request #318 and authorising the use of the PSA Foreign Trade microdata under the C0 Public classification.

---

## Project status

| Item | Status |
|---|---|
| Manuscript | Complete, 36 pages, prepared for submission to Cambridge *Data & Policy* |
| Replication package | Complete (this repository + [Zenodo deposit](https://doi.org/10.5281/zenodo.20739091)) |
| Statistical analysis | Complete (PELT, Binary Segmentation, Chow F-tests, bootstrap CIs in `code/build_master_chart_v3.py` and supplementary) |
| Journal review | Pending |

Pull requests and issues welcome for reproducibility questions, methodological discussion, or extension to other Gulf-region cities.
