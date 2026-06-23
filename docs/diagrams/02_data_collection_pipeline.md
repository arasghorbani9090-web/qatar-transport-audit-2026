# Data collection pipeline

Six independent public sources feed an extraction layer that emits standardised CSVs. Every row carries `source_url` and `retrieved_date` columns; PDF-derived rows additionally carry `source_pdf_sha1`.

```mermaid
flowchart TB
    subgraph SRC["Six independent public sources"]
        PSA["PSA Wayback<br/>(psa.gov.qa)"]
        DGQ["data.gov.qa<br/>(OpenDataSoft API)"]
        NPC["PSA Foreign Trade microdata<br/>(NPC Request #318)"]
        UN["UN Comtrade<br/>(public-preview API)"]
        OSM["OpenStreetMap<br/>(Overpass historical)"]
        TT["TomTom Traffic Index<br/>(Wayback ranking pages)"]
    end

    subgraph EXT["Extraction layer (code/)"]
        E1["build_qatar_population.py"]
        E2["build_qatar_roads.py"]
        E3["extract_qms_vehicles.py<br/>(pdfplumber spatial tables)"]
        E4["extract_psa_8703.py"]
        E5["build_qatar_imports.py<br/>+ build_qatar_imports_with_psa.py"]
        E6["build_osm_road_km.py<br/>(osmnx + networkx)"]
        E7["build_csv.py<br/>(TomTom records)"]
    end

    subgraph RAW["data/raw/ (analysis-ready CSVs)"]
        R1["qatar_population_yearly.csv"]
        R2["qatar_road_infrastructure_yearly.csv<br/>qatar_roads_annual_completed_extended.csv"]
        R3["qatar_monthly_vehicle_registrations.csv<br/>qatar_yearly_vehicle_flow_2023_2025.csv"]
        R4["qatar_imports_8703_psa_official.csv<br/>qatar_imports_8704_psa_official.csv<br/>psa_foreign_trade_microdata_npc_request_318.xlsx"]
        R5["qatar_vehicle_imports_yearly.csv<br/>qatar_vehicle_imports_yearly_with_psa.csv"]
        R6["qatar_road_km_osm.csv<br/>(+ .graphml snapshots in Zenodo deposit)"]
        R7["tomtom_doha_yearly.csv"]
    end

    PSA --> E1 --> R1
    PSA --> E2 --> R2
    DGQ --> E2
    PSA --> E3 --> R3
    NPC --> E4 --> R4
    UN --> E5 --> R5
    NPC --> E5
    OSM --> E6 --> R6
    TT --> E7 --> R7

    style PSA fill:#0c2340,stroke:#0c2340,color:#fff
    style DGQ fill:#0c2340,stroke:#0c2340,color:#fff
    style NPC fill:#1a4480,stroke:#1a4480,color:#fff
    style UN fill:#0c2340,stroke:#0c2340,color:#fff
    style OSM fill:#0c2340,stroke:#0c2340,color:#fff
    style TT fill:#0c2340,stroke:#0c2340,color:#fff
```

NPC Request #318 (highlighted) is the primary import-side source — the audit's defining contribution to the public record.

## Provenance columns on every CSV

| Column | Purpose |
|---|---|
| `source_url` | Exact URL the value was retrieved from (Wayback Machine permalink where applicable) |
| `retrieved_date` | ISO calendar date of retrieval |
| `source_pdf_sha1` | SHA1 of the cached PDF (PDF-derived rows only) |
| `source_pdf_pages` | Page range containing the figure (PDF-derived rows only) |
| `notes` | Source-side anomalies (e.g., `source_anomaly_2018_2019_identical_values`) |
