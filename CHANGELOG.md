# CHANGELOG — Editorial pass for NPC + international-journal submission

Date: 2026-05-13 (initial pass) — 2026-05-13 (follow-up FIX1-4) — 2026-05-13 (author info + abstract hedge + minor pass)
Scope: items A1–F3 from the editorial brief plus follow-up FIX1–FIX4 plus author-info/abstract-hedge/minor pass below. Every numeric change reconciled against the underlying CSV named in the relevant section.

---

## Final placeholder + citation pass (most recent)

### Item 1 — Jaleel et al. (2026) full citation inserted
- Replaced `[TITLE NEEDED — author to retrieve from DOI]` in REFERENCES.md with the complete citation supplied by the author:
  > Jaleel, S. A., Alrababaa, A., Ibrahim, H., Shaheen, E., & Ibrahim, H. S. (2026). *Spatiotemporal analysis of road network evolution and urban growth in rapidly developing cities: The case of Doha metropolitan.* Journal of Engineering Research. https://doi.org/10.1016/j.jer.2026.01.026
- Also added Shaheen's first initial (E.) to the reference entry.

### Item 2 — §5.2 co-author full names + linking phrase
- §5.2 author-attribution sentence:
  - was: "The co-authors of Jaleel et al. (2026) are Alrababaa, Ibrahim, Shaheen, and Hossam Samir Ibrahim."
  - now: "For citation accuracy, the co-authors of Jaleel et al. (2026) are Alaa Alrababaa, Hatem Ibrahim, Eslam Shaheen, and Hossam Samir Ibrahim."
- The linking phrase removes the abrupt transition from the previous paragraph.

### Item 3 — Singular author wording (single-author paper)
- §6 Data Use & Ethics:
  - was: "The authors use the microdata in accordance with that classification and have not reproduced personal contact details…"
  - now: "The author uses the microdata in accordance with that classification and has not reproduced personal contact details…"
- §6 Acknowledgements:
  - was: "The authors thank the Public Relations and Communications office of Qatar's National Planning Council…"
  - now: "The author thanks the Public Relations and Communications office of Qatar's National Planning Council…"

### Item 4 — Remaining placeholders resolved
- Abstract author block — `[AFFILIATION PLACEHOLDER — author to insert, e.g., "Independent Researcher, Doha, Qatar"]` replaced with the explicit `Independent Researcher, Doha, Qatar` (the value the author previously suggested as the example).
- Acknowledgements — bracketed editorial note `[AUTHOR TO ADD: any further acknowledgements, including individuals, institutions, or peer-review groups consulted during manuscript preparation.]` removed; the Acknowledgements section is now a single complete sentence.
- `[ZENODO_DOI — AUTHOR TO INSERT]` placeholder retained as-is per author instruction (activates at acceptance).

### Recompile
- `FINAL_MANUSCRIPT.md` rebuilt: 110,155 bytes.
- `manuscript.pdf` recompiled: 35 pages, 2,844,582 bytes.
- 18/18 verification checks pass.

---

## Author-info + abstract-hedge + minor-fixes pass

### Item 1 — Author information added (single-author Aras Ghorbani)
- Added author block at the top of the abstract section:
  > **Aras Ghorbani**
  > [AFFILIATION PLACEHOLDER — author to insert, e.g., "Independent Researcher, Doha, Qatar"]
  > Corresponding author: arasghorbani9090@gmail.com
- Affiliation deliberately kept as a placeholder per author's request; raised in TODO_AUTHOR.md.
- Filled in §6 standard sections that were previously placeholders:
  - **Funding:** "No external funding was received for this work."
  - **Conflict of Interest:** "The author declares no conflict of interest."
  - **Author Contributions:** "Aras Ghorbani: Conceptualization, Data curation, Formal analysis, Investigation, Methodology, Software, Visualization, Writing — original draft, Writing — review and editing."
- Confirmed no QID number, phone number, or nationality field anywhere in the manuscript.

### Item 2 — Draft-artifact removal in §5.2
- Deleted the sentence "an earlier draft of the present paper attributed the work incorrectly to Jaleel and Furlan, and the present version corrects that error."
- Surrounding sentences rewritten so the §5.2 author-attribution paragraph reads cleanly without the self-corrective remark.

### Item 2b — Jaleel et al. (2026) title placeholder updated
- The bracketed placeholder in REFERENCES.md is now explicitly tagged **[TITLE NEEDED — author to retrieve from DOI]** (replacing the old descriptive placeholder).
- Author did not supply the real title in this pass; raised prominently in TODO_AUTHOR.md.

### Item 3 — Abstract statistical hedge (consistent with §4.8)
- Added a single qualifier sentence to the abstract, after the seven-fold and +37.8% claims:
  > "Both the seven-fold deceleration and the +37.8 percent year-on-year jump are reported as descriptive findings; formal tests do not reach conventional statistical significance at the 0.05 level given small-sample sizes (Chow F-test p = 0.14 on the OSM YoY break and Welch t-test p = 0.37 on the pre/post-WC mean comparison; see Section 4.8)."
- Matches the §4.8 honest-reporting tone; preserves the descriptive findings; no causal language strengthened.

### Item 4a — §3.5 indexed-comparison sentence corrected (2021 → 2022)
- §3.5 previously read "classified roads outpace vehicles through 2021". Under the 2015 = 100 indexing, the vehicle-fleet line remains above the OSM classified-roads line in 2021 and crosses in 2022.
- Corrected to "classified roads outpace vehicles through 2022". The subsequent clause "all three diverge after 2021" left unchanged because that refers to the broader divergence onset of the supply slowdown.

### Item 4b — Date discrepancy unified
- §6 Data Use & Ethics previously read "email dated 12 May 2026" while §3.1 used "received 2026-05-13".
- §6 updated to: "received 13 May 2026 from the NPC International Cooperation office (corresponding to ISO date 2026-05-13 used in the dataset `retrieved_date` columns)".
- Both dates now match.

### Item 4c — PSA→NPC transition explained (§3.1)
- Added a single sentence to §3.1 explaining why the dataset is still called "PSA Foreign Trade" although the National Planning Council replaced the PSA in 2024:
  > "The series is referred to throughout this paper as 'PSA Foreign Trade' because the originating producer is the Planning and Statistics Authority; Amiri Decision No. 13 of 2024 abolished the PSA as a standalone body and transferred its functions, including custody of the Foreign Trade series, to the National Planning Council. The dataset itself is therefore the historical PSA series, now published through the NPC."

### Item 4d — Markdown structure repair
- Discovered that §3.1's narrative paragraph had been accidentally concatenated into the last cell of Table 1 in the markdown (single-line). Split the line so Table 1 closes cleanly and the §3.1 prose appears as a separate paragraph below the table.
- Fix is layout-only; no scientific text was changed.

### Recompile
- `FINAL_MANUSCRIPT.md` rebuilt: 110,235 bytes.
- `manuscript.pdf` recompiled: 35 pages, 2,844,633 bytes.

---

## Follow-up pass (FIX1–FIX4)

### FIX 1 — Figure 1 OUTPUTS row labels (regenerated)
- Figure 1 (`FIGURE_1_data_architecture.png`) previously carried STALE output-node labels referring to the old figure/table numbering: "Figure 2 - Master chart", "Figure 3 (imports series)", "Figure 4 (China-Japan share)", and "Table 2 (acceleration)".
- Created `build_figure_1_data_architecture.py` so the diagram is now reproducible from source.
- Updated the three OUTPUTS box labels to match the post-renumbering manuscript:
  - Left output: "Figure 3 - Master chart (indexed pop/fleet/road) + Figure 4 (imports series)"
  - Middle output: "Figure 5 (China-Japan share) + Table 3 (acceleration)"
  - Right output: "TomTom step (2024-2025)"
- Regenerated the PNG at 300 DPI and visually confirmed labels resolve correctly post-PDF recompile.

### FIX 2 — Data Availability Statement contradiction resolved
- Final sentence of the DAS previously read: "Data release is not deferred to the proofs stage: the Zenodo DOI is provided at submission." This contradicted the earlier sentences about reviewer-link-at-submission and DOI-activated-at-acceptance.
- Replaced final sentence with: "Data is available to reviewers at submission via the private link; the public DOI is activated at acceptance."
- DAS paragraph now internally consistent.

### FIX 3 — Table 1 CSV column regression repaired
- During the page-layout pass, CSV filenames in Table 1 had lost their `.csv` extensions and comma separators, leaving cells like `qatar_population_yearlyqatar_road_infrastructure_yearly…`.
- Restored every cell to a comma-separated list of fully-qualified `.csv` filenames, with `<br/>` line breaks for column wrapping:
  - Row 1: `qatar_population_yearly.csv`, `qatar_road_infrastructure_yearly.csv`, `qatar_monthly_vehicle_registrations.csv`
  - Row 2: `qatar_vehicle_registrations_yearly.csv`, `qatar_roads_annual_completed_extended.csv`
  - Row 3: `qatar_imports_psa_official_yearly.csv`, `qatar_imports_psa_top_origins.csv`
  - Row 4: `qatar_vehicle_imports_yearly_with_psa.csv`
  - Row 5: `qatar_road_km_osm.csv`
  - Row 6: `tomtom_doha_yearly.csv`
- Verified visually post-PDF recompile: all six cells render correctly inside the single-page Table 1.

### FIX 4 — Value-step percentage standardised (+57.5%)
- The 2024→2025 HS8703 import-value increase appeared as three different figures across the manuscript: 57% (§4.7 prose), 57.5% (Table 3), and +58% nominal (§4.7 policy implications).
- Verified against `qatar_imports_psa_official_yearly.csv`: (12,740,842,707 − 8,092,337,024) / 8,092,337,024 × 100 = 57.44% → rounds to +57.5% [reconciled to qatar_imports_psa_official_yearly.csv].
- Standardised all three instances to **+57.5%**:
  - §4.7 prose: "+57.5% above the 2024 value of QAR 8.09 billion" (was "57% above")
  - §4.7 policy implication: "the value-side step (+57.5% nominal)" (was "+58% nominal")
  - Table 3: already read "+57.5%" — no change
- No occurrence of the rounded "approximately 58%" introduced; precise figure used everywhere.

### Recompile
- `FINAL_MANUSCRIPT.md` rebuilt: 109,622 bytes.
- `manuscript.pdf` recompiled: 2,841,752 bytes, 34 pages.
- Figure 1 page (page 8): output-node labels visually verified.
- Table 1 page (page 9): all six rows, CSV column properly formatted with `.csv` extensions and commas.
- All five Figure cross-references resolve.
- Table 1, Table 2 (Summary of findings), Table 3 (acceleration) all cross-referenced and present.
- No remaining stale text from prior passes.

---

## Original pass (A1–F3)

---

## A. Internal consistency fixes

### A1 — Figure numbering, embedded titles, source filenames
- Created `build_figure_4_imports.py` (formerly inline) with embedded title `"Figure 4 - Annual vehicle imports into Qatar by HS classification, 2010-2026"` matching the manuscript's Figure 4.
- Created `build_figure_5_japan_china_share.py` with embedded title `"Figure 5 - Japan vs China share of Qatar passenger-vehicle imports (HS8703), 2010-2026"` matching the manuscript's Figure 5.
- Output PNG files renamed to align with manuscript numbering:
  - old `FIGURE_3_imports_hs8703_hs8704.png` → new `FIGURE_4_imports_hs8703_hs8704.png`
  - old `FIGURE_4_japan_china_share.png` → new `FIGURE_5_japan_china_share.png`
  - `FIGURE_1_data_architecture.png` (already correct, embedded title "Figure 1 - …")
  - `FIGURE_2_study_area_bbox_map.png` (already correct, embedded title "Figure 2 - …")
  - `MASTER_CHART_v3.png` → Figure 3 in manuscript (master chart; embedded suptitle revised, see D3)
- Updated `build_manuscript_pdf.py` `FIGURES` dict to reference the new filenames.
- Verified every in-text reference to "Figure 1" through "Figure 5" resolves to the correct artifact post-rebuild.

### A2 — Limitations count reconciliation
- §3.6 previously read "Section 5.5 enumerates the eight limitations of this analysis in full". Counted actual paragraphs in §5.5: 1 opener + 11 limitation paragraphs.
- §5.5 opener already correctly stated "eleven specific limitations".
- §3.6 updated to "Section 5.5 enumerates the eleven limitations of this analysis in full" [reconciled to in-paper count].

### A3 — Per-capita population base (2022)
- §4.3 computes 1,832,773 ÷ 2,909,134 × 1000 ≈ 630.0, but the 2022 population value 2,909,134 was not previously stated in §4.1.
- Verified against `qatar_population_yearly.csv` (year=2022, total_population=2,909,134). Recomputed: 1,832,773 ÷ 2,909,134 × 1000 = 630.006 ≈ 630.0 ✓.
- §4.1 paragraph 1 expanded to "Population growth resumed in 2022 (2,909,134 — the reference base for the §4.3 per-capita motorisation computation) and the end-2024 figure of 3,119,589 exceeds the 2020 pre-pandemic peak by 10.1%" [reconciled to qatar_population_yearly.csv].

### A4 — HS8704 2024 value (7,211 vs 7,212)
- Verified against `qatar_imports_psa_official_yearly.csv`: HS8704 2024 quantity = **7,211**.
- §4.7 prose previously read "10,424 to 7,212 per year"; corrected to "7,211 per year".
- Table 3 (formerly Table 2) already reads 7,211; no change required there.
- Both occurrences now identical [reconciled to qatar_imports_psa_official_yearly.csv].

### A5 — Deceleration factor phrasing
- Eliminated the "factor of approximately six" reading in §4.2 and the "one seventh" reading in §4.2.
- Canonical phrase now used in **abstract, §4.2 (×2), §4.6, §5.1, §6.1**:
  > "approximately seven-fold on the cumulative-growth basis (range 5.4–7.6× depending on basis; see §4.8)"
- §4.8 (Statistical support) retains the full disaggregation (cumulative 7.55×, CAGR 6.94×, annualised-km/yr 5.38× with bootstrap 95% CI [1.98, 13.94]).
- "factor of approximately six" — removed. "one seventh" — removed.

### A6 — "public-source-only" reframed
- §1.5 and §6.2 previously claimed "first public-source-only" series. Reframed both occurrences to:
  > "constructed entirely from publicly-classified sources — five open-data/public sources plus one C0-Public-classified microdata response obtained via official channel (NPC Request #318)"
- Reflects the NPC email's C0 Public classification of the Foreign Trade microdata.
- Abstract retains the substantive contribution claim without the "public-source-only" wording; no abstract edit needed for A6.

### A7 — Rounding (38% vs +37.8%)
- All headline mentions of the 2024→2025 HS8703 acceleration now use **+37.8%** as the precise figure:
  - §4.1.b: "+37.8% above the 2024 level" (was "38% above")
  - §4.6: "a +37.8% jump over 2024" (was "a 38% jump")
  - §4.7 policy implication: "accelerates by +37.8% year-on-year" (was "by 38%")
  - §6.1, §4.7 table, §4.7 acceleration narrative already used 37.8% — no change.
- Verified against CSV: (113,816 − 82,605)/82,605 × 100 = 37.78% → "+37.8%" with one-decimal rounding.

### A8 — Flyvbjerg redundancy
- §1.3 previously contained a near-verbatim Flyvbjerg paragraph also in §2.4. Condensed §1.3 to a single sentence:
  > "Flyvbjerg et al. (2003) argued that ex-post comparison of investment to outcome is an essential accountability mechanism for megaproject programmes (the fuller treatment of this argument is in §2.4)."
- §2.4 retained verbatim as the fuller treatment.

---

## B. Reference / citation fixes

### B1 — Jaleel et al. (2026) placeholder title
- **[AUTHOR ACTION REQUIRED: insert real Jaleel et al. 2026 title]**
- Current reference entry: *"Jaleel, S. A., Alrababaa, A., Ibrahim, H., Shaheen, & Ibrahim, H. S. (2026). [Article on Doha road-network evolution and accessibility analysis]. Journal of Engineering Research. https://doi.org/10.1016/j.jer.2026.01.026"*
- The bracketed placeholder must be replaced with the actual article title from the source. Not fabricated by the editor. Listed in TODO_AUTHOR.md.

### B2 — Citation–reference matching audit
- All ten personal-author in-text citation forms have matching reference list entries:
  | In-text | Reference list |
  |---|---|
  | Barrington-Leigh and Millard-Ball (2017) | ✓ |
  | Boeing (2017) | ✓ |
  | Flyvbjerg et al. (2003) | ✓ |
  | Furlan and Sipe (2017) | ✓ |
  | Furlan et al. (2021) | ✓ (Furlan, Zaina & Patel) |
  | Furlan et al. (2023) | ✓ (Furlan, Sinclair & Awwaad) |
  | Jaleel et al. (2026) | ✓ (title placeholder — see B1) |
  | Shaaban and Hamad (2020) | ✓ |
  | Shaaban and Kim (2016) | ✓ |
  | Shaaban and Maher (2020) | ✓ |
- All organisational/document references (GSDP 2008, ITF 2021, OICA, Open Data Watch, NPC 2024, MoT 2025, QCB, PSA 2020/2026, TomTom, UN Comtrade, Wikipedia) are present in both the prose and the reference list.
- No orphan references. No missing references.

### B3 — Jaleel quote verification
- Two direct quotes from Jaleel et al. (2026) appear in §5.2:
  > "the majority of road network densification changes occurred between 2004 and 2017, with very few occurring between 2017 and 2024" (page 9)
  > "reflect present-day accessibility patterns rather than historical travel conditions" (page 5)
- Quotes left verbatim with page numbers. **Author must confirm exact wording and page numbers against the source before submission.** Listed in TODO_AUTHOR.md.

---

## C. Structural additions

### C1 — Statistical approach (new §3.8)
- Added a "Statistical approach" subsection at the end of §3, before §4. Summarises:
  - PELT and Binary Segmentation from `ruptures` v1.1.9
  - Chow F-tests at the 0.05 significance threshold
  - Residual / percentile bootstrap (10,000–20,000 resamples)
  - Welch two-sample t-tests for small-sample mean comparisons
  - Honest-reporting policy: non-significant results stated verbatim alongside the descriptive finding
- Forward-references §4.8 for the actual test results. No data was moved.

### C2 — Summary of findings table (new Table 2)
- Added at the start of §4 (immediately after the §4 heading). Eight-row table with columns: Research question | Quantitative finding | Primary source/CSV | Statistical status.
- All values populated from existing in-paper numbers; no new data introduced.
- Existing "Table 2 — Qatar vehicle imports 2024 vs 2025" inside §4.7 renumbered to **Table 3** to make room.
- In-text reference to that table updated from "Table 2" to "Table 3" in §4.7.

### C3 — Data Availability DOI handling
- Replaced `[ZENODO_DOI_TO_BE_INSERTED]` with:
  > "A private reviewer link is provided to the editor at submission; the public Zenodo DOI [ZENODO_DOI — AUTHOR TO INSERT] will be activated at acceptance."
- The placeholder is now explicit about author action. Listed in TODO_AUTHOR.md.

### C4 — Standard sections added after §6 conclusion narrative, before References
- **Funding** — placeholder for author to insert (no funding info available in repo).
- **Conflict of Interest** — placeholder "[AUTHOR TO CONFIRM] The authors declare no conflict of interest."
- **Author Contributions** — CRediT-taxonomy template placeholder for author.
- **Data Use & Ethics** — fully written using only repo-confirmed information:
  > PSA Foreign Trade microdata supplied by Qatar's National Planning Council in response to data Request #318, by email dated 12 May 2026 from the NPC International Cooperation office; classified C0 Public; used in accordance with that classification; acknowledgement letter as confidential supplementary material; no personal-identifying information in any data source; no ethics-board approval required.
- **Acknowledgements** — pre-written thank-you to NPC Public Relations & Communications for fulfilling Request #318; author to add any further names.

---

## D. NPC tone pass

### D1 — Soften §1.3 accountability framing
- Replaced "this presupposition is partially unmet" with "this presupposition presents an opportunity to extend the published series".
- Removed the "stopping there" wording. Substantive observation that the series lapses after 2019/2021 is preserved.
- §5.3 already uses "transparency opportunities" framing. No change required.

### D2 — Shorten OICA paragraph (§2.3)
- Reduced the OICA-related discussion to a single sentence noting OICA production statistics as a future-extension reference for regional-scale comparators.
- Eliminates the appearance of padding.

### D3 — Master chart embedded title
- `build_master_chart_v3.py` `fig.suptitle(...)` changed from
  > "Qatar Transportation Reality: Demand, Supply, and Congestion (2010-2025)"
  to
  > "Qatar transportation: demand, supply, and congestion, 2010-2025"
- Master chart regenerated; embedded title in `MASTER_CHART_v3.png` now neutral-academic.

---

## E. Title

### E1 — Title options for author
The current full title runs three lines. Three short-form options for the author to choose from:

**Option 1 — short main + descriptive subtitle**
> *Auditing a four-year data gap: PSA Foreign Trade microdata and a six-source reconstruction of Qatar's road infrastructure, vehicle imports, and congestion outcomes, 2015–2026*

**Option 2 — short main + framing subtitle**
> *Closing a data gap with an official-channel data request: a six-source audit of Qatar transportation, 2015–2026*
> *(Variant of the current title, removing the comma list)*

**Option 3 — concise main + minimal subtitle**
> *Qatar transportation, 2015–2026: a six-source data-architecture audit incorporating official-channel PSA microdata*

The author should pick one. Listed in TODO_AUTHOR.md.

---

## F. Final pass

### F1 — Figure rebuilds
- `build_figure_2_bbox_map.py` re-run at 300 DPI.
- `build_figure_4_imports.py` created and run at 300 DPI; embedded title "Figure 4 - …".
- `build_figure_5_japan_china_share.py` created and run at 300 DPI; embedded title "Figure 5 - …".
- `build_master_chart_v3.py` re-run with neutral suptitle.
- `FIGURE_1_data_architecture.png` retained from prior pass (embedded title already correct).

### F2 — PDF recompile
- `build_manuscript_pdf.py` updated to point at renamed files and regenerated.
- Output: `data/analysis/manuscript.pdf` — 34 pages, 2,577,376 bytes.
- Cross-reference check: Figure 1 through Figure 5 resolve correctly; Table 1, 2, 3 references intact.
- §4.8 cross-references from §4.2/§4.6/§5.1/§6.1 verified present.
- DAS placeholder `[ZENODO_DOI — AUTHOR TO INSERT]` flagged in PDF text.

### F3 — Deliverables
- `CHANGELOG.md` — this file.
- `TODO_AUTHOR.md` — author action list.
- All work tracked. Nothing silently skipped.
