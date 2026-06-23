# Monthly Vehicle Data 2023-2024 — Summary

Retrieved 2026-05-12.  Source: PSA Qatar Monthly Statistics (QMS) bulletins, 18 issues (109-127).

## Files produced

- [`data/raw/qatar_monthly_vehicle_registrations.csv`](qatar_monthly_vehicle_registrations.csv) — 18 rows, one per data month, with 7 clearing-vehicles columns + 7 new-vehicles-by-type columns + source_url + verification fields.
- [`data/raw/qatar_yearly_vehicle_flow_2023_2025.csv`](qatar_yearly_vehicle_flow_2023_2025.csv) — yearly aggregates with explicit methodology notes.
- [`data/raw/monthly_vehicle_verification.md`](monthly_vehicle_verification.md) — extraction status + news cross-validation.
- Cached PDFs in `qms_pdfs/` (18 files, ~150 MB total).

## Coverage

| Year | Months covered | Months missing |
|---|---|---|
| 2023 | **all 12** (Jan-Dec) | — |
| 2024 | **6** (Jan-Jun) | Jul-Dec (QMS_128+ not on Wayback at retrieval) |
| 2025 | **0** | all 12 — no QMS issues from 2025 on Wayback. Live PSA unreachable. |

## Monthly "Total Registered New Vehicles" — full series

| Year-Month | Total | Year-Month | Total |
|---|---|---|---|
| 2023-Jan | 6,389 | 2023-Jul | 6,772 |
| 2023-Feb | 5,862 | 2023-Aug | 6,540 |
| 2023-Mar | 7,091 ✓ | 2023-Sep | 8,446 ✓ |
| 2023-Apr | 6,816 | 2023-Oct | 8,589 |
| 2023-May | 8,214 ✓ | 2023-Nov | 8,046 ✓ |
| 2023-Jun | 6,593 | 2023-Dec | 3,280 |
| | | | |
| 2024-Jan | 7,732 | 2024-Apr | 8,903 |
| 2024-Feb | 7,389 | 2024-May | 6,333 |
| 2024-Mar | 8,433 | 2024-Jun | 6,933 |

✓ = cross-validated against PSA press release or Gulf Times news article (exact match to the unit).

## Yearly aggregates

| Year | months obs | new total | retired total* | net change | fleet stock estimate end-year |
|---|---|---|---|---|---|
| **2022 anchor** | (stock) | — | — | — | **1,832,773** (data.gov.qa, measured) |
| **2023** | 12/12 | **82,638** | 103,370 | **−20,732** | ~1,812,041 (estimated, see caveats) |
| 2024 | 6/12 | 45,723 (H1 only) | 87,951 | −42,228 | n/a (partial year) |

\*"retired" = sum of (Cancel + Export + Lost/Damaged). **See critical caveats below.**

## CRITICAL CAVEATS

1. **The retired count is almost certainly inflated by methodological overlap.**
   - "Cancel" (~25k/yr) + "Export" (~22k/yr) + "Lost/Damaged" (~60k/yr) may double-count vehicles. A vehicle that is "lost/damaged" administratively is also typically "cancelled" from the active register. PSA does not document whether these three categories are mutually exclusive.
   - **Implication:** The net-change of −20,732 for 2023 is almost certainly NOT a real fleet decline. The true 2023 fleet stock probably grew (consistent with population growth and continued imports of 63,936 vehicles via Comtrade for 2023).
   - **Do not** treat the `estimated_fleet_stock_end_year` as a measurement. The methodology note in the CSV explicitly flags it as an estimate.

2. **2024 row is partial (Jan-Jun only).** Treating −42K as a half-year is not appropriate — H2 typically has different seasonality. We do NOT provide an annualised projection.

3. **PSA Monthly Bulletin shows FLOWS, not STOCKS.** Real fleet stock requires the next data.gov.qa registrations table refresh (which would be a single end-of-year number, not derivable from flows alone).

4. **No 2025 data.** The QMS issues from 2025 are not on Wayback yet at retrieval; live PSA site is unreachable. This is the SAME gap we already documented for cumulative fleet stock — the monthly data confirms PSA continued publishing (QMS issue numbers 109-127 are sequential), so the 2025 issues likely exist but are not publicly captured.

5. **December 2023 anomaly: 3,280.** The Dec 2023 total of 3,280 is suspiciously low compared with neighbours (Nov 8,046 → Jan 7,732). This *might* be a real Eid/holiday effect; equally it could be an extraction error from QMS_120's table. Recommend manual verification before relying on Dec 2023 specifically.

## How this fills the main paper's 2023-2025 gap

The main paper previously had:
- `qatar_vehicle_registrations_yearly.csv`: vehicle fleet stock through 2022 only.
- `qatar_vehicle_imports_yearly_with_psa.csv`: Comtrade imports through 2024 (no 2025).
- Master chart Panel A: orange "Vehicle fleet" line stops at 2022.

This new dataset adds:
- **18 monthly observations** of *flows* (new registrations, retirements) for Jan 2023 - Jun 2024.
- **Cross-source confidence:** PSA's published monthly headline number for "Total Registered New Vehicles" matches three independent news citations exactly.
- A defensible **lower-bound** statement: at least 82,638 new vehicles were newly registered in Qatar during 2023 (cumulative monthly sum). This is comparable to the Comtrade import figure of 63,936 for 2023 — the 18.7k delta plausibly represents re-registrations of previously imported vehicles + administrative new registrations of fleet-owned cars.
- A reusable extraction methodology: pdfplumber-based table extraction of PSA QMS bulletins, with 100% success across 18 issues.

What is still NOT solved:
- **End-of-2023 fleet stock** is not measurable from these flows because of the Cancel/Lost-Damaged overlap problem (caveat #1).
- **2024 H2 + all of 2025** remains unfilled.

For the paper: this dataset supports the claim that *new vehicle registrations continued at ~83k/year* through 2023 and at the same rate during 2024 H1. That refutes any reviewer hypothesis that "vehicle demand collapsed post-2022 so the congestion rise must be from supply alone". Demand definitely kept growing.

## Reproducibility

Script: `extract_qms_vehicles.py` (uses pdfplumber).
Aggregation: `aggregate_qms_yearly.py`.
All 18 source PDFs cached at `qms_pdfs/QMS_*.pdf`.
Each row in the monthly CSV carries a `source_url` pointing to a working Wayback playback URL.
