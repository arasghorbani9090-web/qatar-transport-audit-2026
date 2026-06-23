# Four-tier validation process

Every numerical value in the manuscript passes through at least one tier of independent verification before publication. The four tiers are summarised below.

```mermaid
flowchart LR
    subgraph T1["Tier 1 · SHA1 bit-identity"]
        T1A["Cached PDF SHA1"]
        T1B["Fresh Wayback re-fetch SHA1"]
        T1A -->|"must match"| T1V["✓ identical bytes"]
        T1B --> T1V
    end

    subgraph T2["Tier 2 · Two-source exact match"]
        T2A["PSA PDF row"]
        T2B["data.gov.qa row"]
        T2A -->|"must equal"| T2V["✓ matches"]
        T2B --> T2V
    end

    subgraph T3["Tier 3 · News cross-citation"]
        T3A["pdfplumber extraction<br/>(QMS bulletin)"]
        T3B["PSA press release<br/>Gulf Times quote"]
        T3A -->|"must equal"| T3V["✓ news confirms"]
        T3B --> T3V
    end

    subgraph T4["Tier 4 · Bilateral vs multilateral"]
        T4A["PSA microdata<br/>(NPC #318, QAR)"]
        T4B["UN Comtrade preview<br/>(USD → QAR @ 3.64)"]
        T4A -->|"value matches<br/>within 0.1%"| T4V["✓ values converge<br/>every overlapping year"]
        T4B --> T4V
    end

    T1V --> OUT["Published value"]
    T2V --> OUT
    T3V --> OUT
    T4V --> OUT

    style T1V fill:#1f7a4d,stroke:#1f7a4d,color:#fff
    style T2V fill:#1f7a4d,stroke:#1f7a4d,color:#fff
    style T3V fill:#1f7a4d,stroke:#1f7a4d,color:#fff
    style T4V fill:#1f7a4d,stroke:#1f7a4d,color:#fff
    style OUT fill:#0c2340,stroke:#0c2340,color:#fff
```

## Documented examples

| Tier | Example | Result |
|---|---|---|
| 1 | `transport_2016.pdf` SHA1 `6a7e15e58eeabe92792a8c723c7e9737854fe7a4` | Matches re-fetch from Wayback Machine on the day of analysis |
| 2 | PSA Transport-chapter "Length of Roads" 2014–2019 | Matches data.gov.qa republication row-for-row, including sub-totals |
| 3 | QMS March 2023 new-vehicle total | Matches PSA press release and Gulf Times reporting to the unit |
| 4 | HS8703 value 2010–2024 (PSA vs Comtrade) | Match within 0.1% in every overlapping year |

## Honest-reporting rule

Where the four tiers reveal divergence — most notably the PSA × Comtrade *quantity* divergence — both readings are stated, and the resolution is documented in §3.7. Divergence is not hidden; it is reconciled in writing.
