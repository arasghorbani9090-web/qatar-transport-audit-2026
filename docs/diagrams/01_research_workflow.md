# Research workflow

End-to-end workflow used to produce this audit, from research-question framing through to the public Zenodo deposit and this GitHub replication package.

```mermaid
flowchart LR
    A[Research questions<br/>§1.4] --> B[Data sourcing<br/>6 independent sources]
    B --> C[Four-tier verification<br/>§3.2]
    C --> D[Reconciliation &<br/>analysis tables]
    D --> E[Statistical analysis<br/>PELT · BinSeg · Chow · Bootstrap]
    D --> F[Figure generation<br/>5 publication figures]
    E --> G[Manuscript<br/>36 pages, 6 sections]
    F --> G
    G --> H[Zenodo deposit<br/>DOI 10.5281/zenodo.20739091]
    G --> I[GitHub replication package<br/>this repository]

    style A fill:#0c2340,stroke:#0c2340,color:#fff
    style B fill:#1a4480,stroke:#1a4480,color:#fff
    style C fill:#2563a8,stroke:#2563a8,color:#fff
    style D fill:#3b82c4,stroke:#3b82c4,color:#fff
    style E fill:#5ba3d9,stroke:#5ba3d9,color:#000
    style F fill:#5ba3d9,stroke:#5ba3d9,color:#000
    style G fill:#7ec0e6,stroke:#7ec0e6,color:#000
    style H fill:#a5d7f0,stroke:#a5d7f0,color:#000
    style I fill:#a5d7f0,stroke:#a5d7f0,color:#000
```

## Stage descriptions

| Stage | Inputs | Outputs | Manuscript reference |
|---|---|---|---|
| Research questions | Literature review (§2), public-record gap analysis | Q1 (supply-demand match), Q2 (OSM credibility), Q3 (post-2021 outcomes) | §1.4 |
| Data sourcing | Six independent public sources | Per-source CSVs in `data/raw/` | §3.1 |
| Four-tier verification | Raw CSVs + Wayback snapshots + news cross-citations | Verified analysis-ready CSVs | §3.2 |
| Reconciliation | PSA microdata × UN Comtrade | `qatar_imports_psa_vs_comtrade_verification.csv` | §3.7 |
| Statistical analysis | Analysis CSVs | PELT, BinSeg, Chow F-tests, bootstrap CIs | §3.8, §4.8 |
| Figure generation | Analysis CSVs | Figures 1–5 (`images/`) | §4.1–§4.7 |
| Manuscript | All of the above | `paper/manuscript.pdf` | — |
| Zenodo deposit | Manuscript + data + scripts | DOI 10.5281/zenodo.20739091 | — |
| GitHub package | Same as Zenodo, plus presentation layer | This repository | — |
