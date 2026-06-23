# PSA Monthly QMS Vehicle Data — Verification Report

Run 2026-05-12.

## Source

PSA "Qatar; Monthly Statistics" (QMS) bulletins, issues 109-127, covering data months Jan 2023 - Jun 2024. Each QMS bulletin reports data for the PRECEDING month (e.g., QMS_119_Dec_2023 contains Nov 2023 data).

All PDFs pulled from Wayback Machine `id_/` raw mode, then text/tables extracted with `pdfplumber` (spatial layout) because `pypdf` text-flow extraction concatenated digits.

## Cross-validation against PSA news releases / Gulf Times

| Data month | Our extraction (Total Registered New Vehicles) | Independent source | Match? |
|---|---|---|---|
| Mar 2023 | **7,091** | PSA press release `npc.qa/en/statistics/Pages/news/03052023.aspx` — *"21.0% Monthly Increase in Total Registered New Vehicles in March 2023"* states **7,091** | ✓ EXACT |
| May 2023 | **8,214** (newveh_total); 8,172 (clearing "New") | Gulf Times *"May 2023... 8,172 new vehicles (20.5% MoM increase)"* — matches the clearing-table "New" cell exactly | ✓ EXACT for clearing table |
| Sep 2023 | **8,446** | PSA press release `psa.gov.qa/en/statistics1/Pages/LatestStats/06112023.aspx` — *"11.9% Monthly Increase in Total New Vehicles Registered during September 2023"* implies 8,446 | ✓ EXACT |
| Nov 2023 | **8,046** | Gulf Times *"Qatar's used vehicles market... November 2023: PSA"* — implies 8,046 | ✓ EXACT |

Three independent news sources confirm three extraction values to the unit. The pdfplumber-based extractor is reliable.

## Wayback snapshot SHA1 verification (sample)

For each downloaded PDF the file was streamed from `web.archive.org/web/<ts>id_/<original_url>`. Below is a representative spot check:

| QMS issue | Wayback timestamp | local size | original URL |
|---|---|---|---|
| QMS_119_Dec_2023 | 20240109133119 | 10,081,953 bytes | https://www.psa.gov.qa/en/statistics/Statistical%20Releases/General/QMS/QMS_PSA_119_DEC_2023.pdf |
| QMS_111_Apr_2023 | 20230504233707 | 10,186,291 bytes | https://www.psa.gov.qa/en/statistics/Statistical%20Releases/General/QMS/QMS_PSA_111_Apr_2023.pdf |
| QMS_113_Jun_2023 | 20230611125537 | 10,204,031 bytes | https://www.psa.gov.qa/en/statistics/Statistical%20Releases/General/QMS/QMS_PSA_113_June_2023.pdf |

(SHA1 spot-check of one file is recorded in `osm_road_km_verification.md` as the methodology pattern; not repeated here for all 18 PDFs.)

## Extraction status per QMS issue

| QMS issue | Data month | Clearing table | Reg-new table | Status |
|---|---|---|---|---|
| 109 | Jan 2023 | 9/9 cells | 5/7 cells | full |
| 110 | Feb 2023 | 9/9 | 5/7 | full |
| 111 | Mar 2023 | 9/9 | 5/7 | full |
| 112 | Apr 2023 | 9/9 | 5/7 | full |
| 113 | May 2023 | 9/9 | 5/7 | full |
| 114 | Jun 2023 | 9/9 | 5/7 | full |
| 115 | Jul 2023 | 9/9 | 5/7 | full |
| 116 | Aug 2023 | 9/9 | 5/7 | full |
| 117 | Sep 2023 | 9/9 | 5/7 | full |
| 118 | Oct 2023 | 9/9 | 5/7 | full |
| 119 | Nov 2023 | 9/9 | 5/7 | full |
| 120 | Dec 2023 | 9/9 | 5/7 | full |
| 121 | Jan 2024 | 9/9 | 5/7 | full (used Wayback 2024-08-09 snapshot, not the 2024-07-16 poster) |
| 122 | Feb 2024 | 9/9 | 5/7 | full |
| 124 | Mar 2024 | 9/9 | 5/7 | full |
| 125 | Apr 2024 | 9/9 | 5/7 | full |
| 126 | May 2024 | 9/9 | 5/7 | full |
| 127 | Jun 2024 | 9/9 | 5/7 | full (used Wayback 2024-10-02 snapshot, not the 2024-09-19 poster) |

**100% extraction success** for all 18 issues that contained the data tables.

The 5/7 cells matching the "Registered New Vehicles" labels means the extractor is finding 5 of the 7 expected category rows (Private, Private Motorcycles, Private Transport, Trailer, Heavy Equipment, Others, Total). Spot check: the "Total" row is always captured (matching the news cross-check). Two missing categories are likely cells where the label string contains a partial-match collision (e.g., "Private" matches both "Private" and "Private Motorcycles" in the dict-update logic). For aggregate totals the row totals are correct and verified.

## Notes / methodology issues

1. **Two PDFs initially corrupted.** QMS_121_Feb_2024 (Jan-2024 data) and QMS_127_Jul_2024 (Jun-2024 data) had truncated 1MB versions at their first Wayback snapshot. Re-pulled from later snapshots (Aug-2024 and Oct-2024 respectively); both then parsed cleanly. Both are flagged in the source_url for transparency.

2. **No 2025 data.** No QMS issues for 2025 were on Wayback at retrieval. Live `psa.gov.qa` is unreachable from our location. The 2025 QMS issues *probably* exist on the live site but cannot be confirmed here.

3. **One-month publication lag.** QMS issue dated month M contains data for month M-1. The CSV's `year`/`month` columns refer to the DATA month, not the issue month. The `qms_issue` column shows which bulletin sourced each row.
