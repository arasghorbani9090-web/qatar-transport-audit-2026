<p align="center">
  <img src="images/banner.png" alt="Qatar Transportation Audit, 2015–2026" width="100%">
</p>

<h1 align="center">Qatar Transportation Audit, 2015–2026</h1>

<p align="center">
  <i>A six-source reproducible audit of Doha's road infrastructure, vehicle imports, and congestion outcomes — integrating PSA Foreign Trade microdata supplied by Qatar's National Planning Council in response to an official data request (NPC #318).</i>
</p>

<p align="center">
  <a href="https://doi.org/10.5281/zenodo.20739091"><img src="https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.20739091-1a4480?logo=zenodo&logoColor=white" alt="Zenodo DOI"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/Data-CC--BY--4.0-2ea043" alt="Data Licence"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/Code-MIT-2ea043" alt="Code Licence"></a>
  <a href="#reproducibility"><img src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white" alt="Python"></a>
  <a href="#reproducibility"><img src="https://img.shields.io/badge/Reproducible-yes-1f7a4d" alt="Reproducible"></a>
  <a href="#repository-status"><img src="https://img.shields.io/badge/Status-Manuscript%20under%20submission-orange" alt="Status"></a>
  <a href="https://github.com/arasghorbani9090-web/qatar-transport-audit-2026/stargazers"><img src="https://img.shields.io/github/stars/arasghorbani9090-web/qatar-transport-audit-2026?style=flat&color=lightgrey" alt="Stars"></a>
</p>

<p align="center">
  <a href="#executive-summary">Summary</a> ·
  <a href="#research-motivation">Motivation</a> ·
  <a href="#key-findings">Findings</a> ·
  <a href="#methodology">Methodology</a> ·
  <a href="#data-sources">Data sources</a> ·
  <a href="#reproducibility">Reproducibility</a> ·
  <a href="#documentation">Docs</a> ·
  <a href="#citation">Citation</a>
</p>

---

## Executive summary

Qatar invested heavily in road infrastructure during the 2014–2021 World-Cup-era expressway programme, yet the official "Length of Roads" series published by the Planning and Statistics Authority lapses after 2019 — leaving the post-2021 outcome period unmeasured in the public record. **This audit reconstructs a 2015–2026 demand-supply-outcome chain for Doha from six independent public sources**, with every numerical claim traceable to a CSV carrying `source_url` and `retrieved_date` columns, every PDF-derived figure SHA1-cached and news-cross-validated, and bilateral-vs-multilateral filings of the same trade flow reconciled to within 0.1 percent on value.

Beyond closing the road-km gap, the audit surfaces two findings that no single public-record source could have produced:

- A **2025 passenger-vehicle import acceleration to 113,816 units (+37.8% YoY)** — the highest annual reading since 2015.
- A **structural shift in supplier composition from a Japan-dominant to a China-dominant regime** (Chinese-origin share of HS8703: under 5% in 2018 → 44–46% in 2025).

> **DOI:** [10.5281/zenodo.20739091](https://doi.org/10.5281/zenodo.20739091)  ·  **Manuscript:** [`paper/manuscript.pdf`](paper/manuscript.pdf)  ·  **Replication package:** this repository

---

## Research motivation

Three independent gaps in the public record motivated the audit:

1. **A measurement gap.** The PSA Transport-chapter "Length of Roads" series ends in 2019; the data.gov.qa republication of the "annually completed" series ends in 2021. Anyone asking "did Qatar keep building roads after the World Cup?" has no public answer.
2. **A reconciliation gap.** Qatar's vehicle imports are filed by Qatar's PSA in QAR and by partner countries with UN Comtrade in USD. Whether the two filings agree at all, and how their HS-classification vintages reconcile, was not documented in the open literature.
3. **An outcome-attribution gap.** TomTom, INRIX, and QMIC publish post-2022 congestion figures for Doha. None of these series is publicly linked back to a supply-side measurement, so the question "is the post-2021 congestion rise consistent with a slowdown in road provision?" cannot be answered from any single source.

This audit closes all three gaps in a single integrated dataset, and frames the audit's contribution as **closing a public-record gap with an official-channel data request** — rather than scraping, leaking, or synthesising.

---

## Research questions

| | Question | Where addressed |
|---|---|---|
| **Q1** | To what extent did Qatar's road network expansion track motorisation between 2015 and 2025, and where in this period can a transition be identified? | §4.1–§4.4, §4.6 |
| **Q2** | Can OpenStreetMap historical snapshots provide a credible independent measurement of road network growth in a rapidly developing city? | §3.3, §3.6 |
| **Q3** | How does the post-2021 supply trajectory co-occur with observed congestion outcomes? | §4.5, §4.6, §4.7, §4.7.b |

---

## Key findings

- **Supply slowdown.** OSM-measured classified-road growth in the Doha bounding box decelerated by **approximately seven-fold** on the cumulative-growth basis between the 2018–2021 window (+33.2%) and the 2022–2025 window (+4.4%). Detected as a regime change at 2022 by Binary Segmentation; Chow F-test does not reach 0.05 significance with n = 11 YoY observations (p = 0.14). Range across alternative bases: 5.4×–7.6×.
- **Demand acceleration.** Annual passenger-vehicle (HS8703) imports rose from 82,605 in 2024 to **113,816 in 2025 (+37.8% YoY)** — the highest reading since 2015. The 2025 outturn sits materially above any continuation of the 2022–2024 trend (residual bootstrap P ≤ 0.0001).
- **Indicative density.** Vehicles-per-classified-road-km (all-Qatar fleet over Doha-bbox roads — an indicative density measure, not a literal loading metric) reverted from a 2017 maximum of ~1,017 to ~787 by 2022, essentially the 2015 baseline of ~788.
- **China–Japan supplier crossover.** Chinese-origin HS8703 share rose from under 5% in 2018 to **44–46% in 2025**, overtaking Japan in 2020 (narrow margin) and decisively in 2022 (Chow F = 99.5 at 2020 and F = 44.6 at 2022, both p < 0.0001).
- **Verification chain.** PSA Foreign Trade microdata and UN Comtrade value filings agree within 0.1 percent in every overlapping year (2010–2024); quantity divergence reconciled in §3.7 as HS-classification-vintage aggregation, not measurement disagreement.
- **Congestion outcome.** TomTom Doha metropolitan-polygon congestion rose +9.4 percentage points on the single apples-to-apples 2024-to-2025 step; QMIC's *Qatar Traffic Report* independently reports rising post-2021 congestion (directional corroboration only, different index family).

The audit reports **co-occurrence, not causation**. Three signals — supply slowdown, demand acceleration, congestion rise — align directionally in a single window; alternative accounts (behavioural shifts, post-event traffic patterns, Doha Metro substitution, measurement-method changes) remain compatible with the same evidence. Full narrative in [`docs/findings.md`](docs/findings.md).

---

## Methodology

End-to-end research workflow:

```mermaid
flowchart LR
    A[Research questions<br/>§1.4] --> B[Data sourcing<br/>6 independent sources]
    B --> C[Four-tier verification<br/>§3.2]
    C --> D[Reconciliation &<br/>analysis tables]
    D --> E[Statistical analysis<br/>PELT · BinSeg · Chow · Bootstrap]
    D --> F[Figure generation<br/>5 publication figures]
    E --> G[Manuscript]
    F --> G
    G --> H[Zenodo deposit<br/>DOI 10.5281/zenodo.20739091]
    G --> I[GitHub replication package]
```

### Four-tier verification

Every numerical value passes through at least one tier of independent verification:

```mermaid
flowchart LR
    T1["Tier 1<br/>SHA1 bit-identity<br/>cached PDF vs Wayback"] --> OUT["Published value"]
    T2["Tier 2<br/>Two-source exact match<br/>PSA PDF vs data.gov.qa"] --> OUT
    T3["Tier 3<br/>News cross-citation<br/>QMS extraction vs press"] --> OUT
    T4["Tier 4<br/>Bilateral vs multilateral<br/>PSA vs Comtrade within 0.1%"] --> OUT

    style OUT fill:#0c2340,stroke:#0c2340,color:#fff
```

Full diagrams and the analysis pipeline live under [`docs/diagrams/`](docs/diagrams/). Full methodology is in [`docs/methodology.md`](docs/methodology.md).

---

## Data sources

Six independent public data sources feed a five-node demand-supply-outcome chain. Per-dataset provenance and column-level dictionary in [`docs/data_sources.md`](docs/data_sources.md).

| # | Source | Role | Coverage | Primary files |
|---|---|---|---|---|
| 1 | Planning and Statistics Authority (PSA), Wayback-archived | Population, road km (to 2019), QMS bulletins | 2010–2024 (population); 2014–2019 (road km); Jan 2023 – Jun 2024 (QMS) | `data/raw/qatar_population_yearly.csv`, `data/raw/qatar_road_infrastructure_yearly.csv`, `data/raw/qatar_monthly_vehicle_registrations.csv` |
| 2 | data.gov.qa Open Data Portal (OpenDataSoft API) | Fleet stock, annually-completed road km | 2011–2022 (stock); 2014–2021 (road completed) | `data/raw/qatar_vehicle_registrations_yearly.csv`, `data/raw/qatar_roads_annual_completed_extended.csv` |
| 3 | **PSA Foreign Trade microdata (NPC Request #318)** | Vehicle imports HS8703 + HS8704, HS12 × partner-country resolution | 2010 – April 2026 | `data/raw/psa_foreign_trade_microdata_npc_request_318.xlsx`, `data/analysis/qatar_imports_psa_official_yearly.csv`, `data/analysis/qatar_imports_psa_top_origins.csv` |
| 4 | UN Comtrade public-preview API | Import cross-validation (bilateral vs multilateral) | 2010–2024 (HS8703) | `data/raw/qatar_vehicle_imports_yearly_with_psa.csv`, `data/analysis/qatar_imports_psa_vs_comtrade_verification.csv` |
| 5 | OpenStreetMap historical via Overpass-API | Classified-road km (supply) | 12 yearly snapshots 2015–2026, Doha bbox | `data/raw/qatar_road_km_osm.csv` |
| 6 | TomTom Traffic Index (Wayback-archived) | Congestion outcome | 2022–2025 (Doha) | `data/raw/tomtom_doha_yearly.csv` |

> Source #3 — the PSA Foreign Trade microdata received via NPC Request #318 — is the audit's defining contribution. The microdata Excel is included verbatim in this repository at the discretion of the National Planning Council; aggregates are released under CC-BY-4.0 with attribution to the NPC.

---

## Results

<p align="center">
  <img src="images/figure_3_master_chart.png" alt="Figure 3 — Master chart" width="84%">
  <br><sub><b>Figure 3.</b> Population, fleet stock, OSM classified-road km, and 2015 = 100 indexed series, 2015–2026.</sub>
</p>

<p align="center">
  <img src="images/figure_4_imports_hs8703_hs8704.png" alt="Figure 4 — Imports" width="84%">
  <br><sub><b>Figure 4.</b> HS8703 (passenger cars) and HS8704 (goods vehicles) annual imports, 2010–2026 (April).</sub>
</p>

<p align="center">
  <img src="images/figure_5_japan_china_share.png" alt="Figure 5 — Japan/China share" width="84%">
  <br><sub><b>Figure 5.</b> Japan and China shares of HS8703 imports, 2010–2026 — two crossover events (2020, 2022).</sub>
</p>

<p align="center">
  <img src="images/figure_1_data_architecture.png" alt="Figure 1 — Data architecture" width="56%">
  &nbsp;
  <img src="images/figure_2_study_area_bbox_map.png" alt="Figure 2 — Study-area bbox" width="38%">
  <br><sub><b>Figures 1 &amp; 2.</b> Six-source data architecture and Doha bounding box <code>[51.30, 25.10, 51.70, 25.55]</code>.</sub>
</p>

Standalone PNGs of every figure plus manuscript previews are in [`docs/screenshots/`](docs/screenshots/).

---

## Repository structure

```
qatar-transport-audit-2026/
├── README.md                     ← this file
├── LICENSE                       ← CC-BY-4.0 (data) + MIT (code)
├── CITATION.cff                  ← machine-readable citation metadata
├── CHANGELOG.md
├── CONTRIBUTING.md
├── .gitignore
├── .github/
│   ├── social-preview.png        ← GitHub social card (1280×640)
│   └── ISSUE_TEMPLATE/
│       ├── reproduction_issue.md
│       └── data_question.md
├── paper/
│   ├── manuscript.pdf            ← v2 with DOI substituted (36 pp)
│   ├── manuscript.md
│   └── references.md
├── images/                       ← publication figures + repo banner
├── docs/
│   ├── README.md                 ← documentation index
│   ├── methodology.md            ← full methodology, 8 sections
│   ├── findings.md               ← narrative findings, 9 sections
│   ├── data_sources.md           ← per-source provenance + data dictionary
│   ├── diagrams/                 ← 4 Mermaid diagrams (research workflow, pipelines)
│   └── screenshots/              ← standalone PNGs of figures + manuscript previews
├── code/                         ← 18 Python scripts (extraction → analysis → figures)
└── data/
    ├── raw/                      ← 16 CSVs + 5 verification MDs + NPC microdata XLSX
    └── analysis/                 ← 7 derived CSVs + summary MD
```

`.graphml` OSM snapshots (12 yearly snapshots, ~120 MB) are not bundled in this repository to keep clones small; they are part of the Zenodo deposit at `data/historical_library/graphs/`.

---

## Reproducibility

### Software requirements

- Python 3.11 or later
- `pandas` 2.x, `numpy` 1.26+, `matplotlib` 3.8+
- `pdfplumber` 0.10+, `openpyxl` 3.1+
- `osmnx` 2.1, `networkx` 3.6 (OSM-supply leg only)
- `ruptures` 1.1.9, `scipy` 1.11+ (statistical analysis)
- `requests` 2.31+

```bash
pip install pandas numpy matplotlib openpyxl pdfplumber osmnx networkx ruptures scipy requests
```

### Reproduce in six steps

```bash
git clone https://github.com/arasghorbani9090-web/qatar-transport-audit-2026.git
cd qatar-transport-audit-2026

# 1. Imports (PSA × Comtrade reconciliation)
python code/extract_psa_8703.py
python code/build_qatar_imports_with_psa.py

# 2. Supply (OSM .graphml -> road km; .graphml snapshots from Zenodo)
python code/build_osm_road_km.py

# 3. Demand (QMS bulletin extractions)
python code/extract_qms_vehicles.py
python code/aggregate_qms_yearly.py

# 4. Unified yearly table
python code/eda_story.py

# 5. Figures
python code/build_figure_1_data_architecture.py
python code/build_figure_2_bbox_map.py
python code/build_master_chart_v3.py
python code/build_figure_4_imports.py
python code/build_figure_5_japan_china_share.py

# 6. Manuscript PDF (with embedded figures)
python code/build_manuscript_pdf.py
```

Every numerical claim in the article maps to a CSV in `data/`; source URLs and retrieval dates are recorded as columns. See [`docs/diagrams/04_analysis_pipeline.md`](docs/diagrams/04_analysis_pipeline.md) for the dependency graph.

---

## Documentation

| Doc | Purpose |
|---|---|
| [`docs/methodology.md`](docs/methodology.md) | Full methodology: 8 sections, manuscript cross-references |
| [`docs/findings.md`](docs/findings.md) | Narrative findings: 9 sections, §4.1–§5.3 |
| [`docs/data_sources.md`](docs/data_sources.md) | Per-source provenance + column-level data dictionary |
| [`docs/diagrams/01_research_workflow.md`](docs/diagrams/01_research_workflow.md) | End-to-end research workflow (Mermaid) |
| [`docs/diagrams/02_data_collection_pipeline.md`](docs/diagrams/02_data_collection_pipeline.md) | Sources → extraction → raw CSVs (Mermaid) |
| [`docs/diagrams/03_validation_process.md`](docs/diagrams/03_validation_process.md) | Four-tier verification process (Mermaid) |
| [`docs/diagrams/04_analysis_pipeline.md`](docs/diagrams/04_analysis_pipeline.md) | Raw → analysis → statistics → manuscript (Mermaid) |
| [`docs/screenshots/`](docs/screenshots/) | Standalone PNGs of figures and manuscript previews |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | What contributions are in/out of scope, issue & PR conventions |
| [`CHANGELOG.md`](CHANGELOG.md) | Per-version change ledger |

---

## About the author

**Aras Ghorbani** is an independent researcher based in Doha, Qatar. This project demonstrates an end-to-end research capability spanning:

- **Research design** — gap identification in the public record, framing of three falsifiable research questions, scoping of a six-source verification architecture.
- **Data acquisition** — Wayback Machine archaeology across 18 PSA Qatar Monthly Statistics bulletins, OpenStreetMap historical Overpass queries against 12 yearly snapshots, formal data request to Qatar's National Planning Council (Request #318, received 2026-05-13), and UN Comtrade public-preview API extraction.
- **Data validation** — four-tier verification (SHA1 bit-identity, two-source exact match, news cross-citation, bilateral-vs-multilateral filing reconciliation) with the divergence cases (PSA × Comtrade quantity ratio under different HS classification vintages) reconciled in writing, not hidden.
- **Geospatial analysis** — `osmnx`/`networkx` 12-year longitudinal road-network reconstruction with documented volunteer-mapping artefact handling and recount-validated kilometre measurements.
- **Statistical analysis** — PELT and Binary Segmentation change-point detection (`ruptures`), Chow F-tests, Welch t-tests, and residual/percentile bootstrap CIs (10,000–20,000 resamples), with non-significant results reported alongside significant ones (honest-reporting policy).
- **Scientific writing** — 36-page manuscript prepared for submission to Cambridge *Data & Policy*, full APA-7 reference list, six policy recommendations addressed to named Qatari authorities.
- **Software engineering for reproducibility** — single-command reproduction pipeline, every numeric value traceable to a CSV with `source_url` and `retrieved_date` columns, GitHub repository structured around CC-BY-4.0 (data) + MIT (code) licensing.
- **Open-research practice** — Zenodo deposition with reserved DOI, complete replication package, public GitHub release, machine-readable `CITATION.cff` metadata.

This repository serves as both the manuscript's replication package and a portfolio artefact for the methodology.

---

## Citation

Please cite the Zenodo deposit:

> Ghorbani, A. (2026). *Closing a data gap with an official-channel data request: a six-source audit of Qatar's road infrastructure, vehicle imports, and congestion outcomes, 2015–2026* (Version 1.0) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.20739091

BibTeX:

```bibtex
@dataset{ghorbani_2026_qatar_transport_audit,
  author    = {Ghorbani, Aras},
  title     = {Closing a data gap with an official-channel data request:
               a six-source audit of Qatar's road infrastructure,
               vehicle imports, and congestion outcomes, 2015--2026},
  year      = {2026},
  publisher = {Zenodo},
  version   = {1.0},
  doi       = {10.5281/zenodo.20739091},
  url       = {https://doi.org/10.5281/zenodo.20739091}
}
```

Machine-readable metadata: [`CITATION.cff`](CITATION.cff).

---

## Licence

- **Data** — Creative Commons Attribution 4.0 International ([CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/)). Applies to all files in `data/`, all figures in `images/`, and the manuscript PDF.
- **Code** — MIT Licence. Applies to all scripts in `code/`.

Full text in [`LICENSE`](LICENSE). The PSA Foreign Trade microdata aggregates are released with the agreement of the National Planning Council; any further redistribution of the raw microdata Excel file should preserve attribution to the National Planning Council of the State of Qatar as the original source.

---

## Acknowledgements

- The **National Planning Council of the State of Qatar** for fulfilling data Request #318 (received 2026-05-13).
- The **Planning and Statistics Authority** for the underlying historical Foreign Trade series, now under NPC custody following Amiri Decision No. 13 of 2024.
- The **OpenStreetMap contributor community** for the historical road-network data underlying the supply-side measurement.
- The **Internet Archive's Wayback Machine** for preserving public-record sources that have since been removed or relocated.

---

## Repository status

| Item | Status |
|---|---|
| Manuscript (`paper/manuscript.pdf`) | v2 — DOI substituted, prepared for submission to Cambridge *Data & Policy* |
| Zenodo deposit | Draft created, DOI reserved (`10.5281/zenodo.20739091`), not yet published |
| Replication scripts | Released (version 1.0) |
| Public GitHub repository | Released (this repository) |
| Peer-review acceptance | *Not yet submitted at the time of release; this repository does not claim acceptance.* |
| OSM `.graphml` snapshots | Available in the Zenodo deposit only (excluded from GitHub to keep clones small) |

For substantive research questions, please use the corresponding author contact in `paper/manuscript.pdf`. For repository-level issues, GitHub issues are preferred — see [`CONTRIBUTING.md`](CONTRIBUTING.md).
