# Analysis pipeline

From verified raw data to publication figures and manuscript-grade statistics.

```mermaid
flowchart TB
    subgraph IN["data/raw/ (verified, source-stamped CSVs)"]
        I1["qatar_population_yearly.csv"]
        I2["qatar_vehicle_registrations_yearly.csv"]
        I3["qatar_road_km_osm.csv"]
        I4["qatar_imports_8703_psa_official.csv"]
        I5["qatar_imports_8704_psa_official.csv"]
        I6["qatar_monthly_vehicle_registrations.csv"]
        I7["tomtom_doha_yearly.csv"]
    end

    subgraph DERIVE["Derivation (code/)"]
        D1["aggregate_qms_yearly.py"]
        D2["build_qatar_imports_with_psa.py<br/>(PSA × Comtrade reconciliation)"]
        D3["eda_story.py<br/>(unified yearly + indexed series)"]
    end

    subgraph ANALYSIS["data/analysis/"]
        A1["unified_yearly.csv"]
        A2["vehicles_per_km_computed.csv"]
        A3["qatar_imports_psa_official_yearly.csv"]
        A4["qatar_imports_psa_top_origins.csv"]
        A5["qatar_imports_japan_china_share.csv"]
        A6["qatar_imports_psa_vs_comtrade_verification.csv"]
    end

    subgraph STATS["Statistical analysis (§4.8)"]
        S1["PELT change-point detection"]
        S2["Binary Segmentation"]
        S3["Chow F-tests"]
        S4["Residual/percentile bootstrap"]
    end

    subgraph FIGS["Figures"]
        F1["Figure 1<br/>data architecture"]
        F2["Figure 2<br/>study-area bbox map"]
        F3["Figure 3<br/>master chart"]
        F4["Figure 4<br/>HS8703 + HS8704 imports"]
        F5["Figure 5<br/>Japan–China share"]
    end

    I1 --> D3 --> A1
    I2 --> D3
    I3 --> D3
    I3 --> A2
    I2 --> A2
    I4 --> D2 --> A3
    I5 --> D2
    I4 --> A4
    I4 --> A5
    D2 --> A6
    I6 --> D1

    A1 --> S1
    A5 --> S1
    A1 --> S2
    A5 --> S2
    A1 --> S3
    A5 --> S3
    A3 --> S4

    A1 --> F3
    I3 --> F3
    A3 --> F4
    A5 --> F5

    F1 --> M["paper/manuscript.pdf"]
    F2 --> M
    F3 --> M
    F4 --> M
    F5 --> M
    S1 --> M
    S2 --> M
    S3 --> M
    S4 --> M

    style M fill:#0c2340,stroke:#0c2340,color:#fff
```

## Reproduction commands

```bash
# 1. Imports (PSA × Comtrade reconciliation)
python code/extract_psa_8703.py
python code/build_qatar_imports_with_psa.py

# 2. Supply (OSM .graphml → road km)
python code/build_osm_road_km.py

# 3. Demand (QMS bulletin extractions)
python code/extract_qms_vehicles.py
python code/aggregate_qms_yearly.py

# 4. Unified yearly table
python code/eda_story.py

# 5. Figures (1, 2, 3, 4, 5)
python code/build_figure_1_data_architecture.py
python code/build_figure_2_bbox_map.py
python code/build_master_chart_v3.py
python code/build_figure_4_imports.py
python code/build_figure_5_japan_china_share.py

# 6. Manuscript PDF (with embedded figures)
python code/build_manuscript_pdf.py
```

The published numbers are reproducible from this sequence.
