# Methodology

Full methodology behind the *Closing a Data Gap with an Official-Channel Data Request* manuscript. This page expands on the README's methodology overview and the §3 of the manuscript itself; references back to manuscript section numbers (§3.1, §3.2, etc.) are kept throughout so the reader can cross-locate.

## 1. The six-source data architecture (§3.1)

The supply-demand-outcome chain is reconstructed from six independent public data sources, visualised as Figure 1 of the manuscript:

1. **Planning and Statistics Authority (PSA)** — Wayback-archived `psa.gov.qa`. Yields the annual population time series (2010–2024), Transport-chapter road-network figures (2014–2019), and 18 monthly QMS bulletins (Jan 2023 – Jun 2024).
2. **data.gov.qa Open Data Portal (OpenDataSoft API)** — registered-vehicles fleet stock 2011–2022 and road-km annually completed series extended through 2021.
3. **PSA Foreign Trade microdata (NPC Request #318)** — primary import-side source. Supplied directly by the National Planning Council in response to data Request #318 (received 2026-05-13). Reports Qatar's vehicle imports at the HS12 sub-category level by partner country for 2010 through April 2026, with quantity (units), net weight (kg), and value (Qatari Riyal) columns per year. Classified C0 Public by the Council.
4. **UN Comtrade public-preview API** — external cross-validation source for HS8703 imports 2010–2024. The PSA-vs-Comtrade value match within 0.1 percent in every overlapping year (see Verification methodology below) anchors the verification chain.
5. **OpenStreetMap historical via Overpass** — 12 yearly historical Overpass-API queries producing `.graphml` files for the Doha bounding box. Used as the primary post-2021 supply-side measurement.
6. **TomTom Traffic Index** (Wayback-archived ranking pages) — annual congestion percentages for Doha 2022–2025. Used as the primary outcome metric.

The series is referred to as "PSA Foreign Trade" throughout this paper even though the data was supplied through the NPC. Amiri Decision No. 13 of 2024 abolished the PSA as a standalone body and transferred its functions, including custody of the Foreign Trade series, to the National Planning Council. The dataset itself is therefore the historical PSA series, now published through the NPC.

## 2. Four-tier verification methodology (§3.2)

Every numerical value reported traces to a source URL, and each CSV carries `source_url` and `retrieved_date` columns. Four verification techniques are applied:

1. **SHA1 bit-level identity.** For PDF-derived values, the cached PDF used for extraction is shown bit-identical to a fresh Wayback Machine fetch. Documented example: `transport_2016.pdf` SHA1 `6a7e15e58eeabe92792a8c723c7e9737854fe7a4` matches the re-fetch on the day of analysis.
2. **Two-source exact match.** Where two independent sources cover the same year, exact match is required: the PSA-PDF-derived road km values for 2014–2019 match the data.gov.qa republication of the same series row-for-row, and the 2014–2019 sub-totals also match.
3. **News cross-citation.** For the QMS monthly bulletins published only in PSA PDFs, four independent news outlets (PSA press releases for March and September 2023, Gulf Times for May and November 2023) quote total registered new vehicles for the same months. All four cited values match the `pdfplumber` extraction to the unit.
4. **Bilateral vs multilateral filing match.** PSA Foreign Trade microdata received via NPC Request #318 compared row-for-row with UN Comtrade public-preview API for every overlapping year (2010–2024). The import-value column (Qatari Riyal) matches to within 0.1 percent every year. The quantity column diverges substantially in earlier years (Comtrade higher than PSA by up to 308 percent in 2010, declining to +0.6 percent by 2024), reconciled in the next section.

## 3. PSA–Comtrade quantity reconciliation (§3.7)

The same observation that triggers convergence on values triggers divergence on quantities. This is an **aggregation-rule artefact, not a measurement disagreement.** The two reporting channels differ in three respects:

- **HS12 itemisation.** PSA Foreign Trade compiles the import series from Customs-system HS12 sub-codes, of which the microdata extract contains 146 distinct codes (122 for HS8703, 24 for HS8704). The HS12 itemisation is stable across the period 2010–2026 because it is set by Qatar Customs rather than by the WCO international harmonisation process.
- **HS6 aggregation.** UN Comtrade's `reporterCode=634, partnerCode=0` preview-API response is aggregated by HS classification vintage: H2 (HS 2002) for 2010, H4 (HS 2012) for 2012–2018, H5 (HS 2017) for 2020–2021, and H6 (HS 2022) for 2022–2024. Each vintage redefines which HS6 sub-codes fall under the 8703 4-digit chapter.
- **Aggregate estimates.** The Comtrade preview API frequently marks records as aggregate estimates (`is_aggregate=True`), in which case the COUNT column is back-derived from value and unit-value averages rather than directly reported, while the VALUE column is the bilateral filing value.

The empirical pattern is consistent with the aggregation hypothesis: under H6 (2022–2024) Comtrade quantity is 1.01–1.30× PSA quantity (close agreement); under H5 the ratio rises to 1.59–1.73×; under H4 it rises further to a typical 1.6–2.0×; under H2 (2010) the ratio is 4.08×. The monotonic narrowing as classification vintage advances is suggestive but not statistically established (Spearman ρ = −0.297 between calendar year and ratio, p = 0.32, n = 13 paired observations). The simultaneous near-zero divergence on values rules out exchange-rate or currency-conversion explanations.

The PSA HS12-based quantity series is treated as authoritative throughout the paper. Comtrade values (not quantities) are cited where multi-source verification is invoked.

## 4. OSM road km extraction (§3.3)

The Doha road network is measured from 12 yearly OSM historical snapshots covering 2015 through 2026.

- **Bounding box.** `[51.30, 25.10, 51.70, 25.55]` in WGS-84 longitude/latitude — approximately 40 by 50 kilometres, covering Doha proper and inner suburbs (see Figure 2 of the manuscript).
- **Snapshot date.** 15 June of each target year, set via Overpass-API historical query.
- **Tooling.** `osmnx` 2.1 + `networkx` 3.6. Each snapshot is written to a `.graphml` file.
- **Two length forms.** Directed (sum of `length` over all edges in the raw `MultiDiGraph`, counts two-way roads twice) and undirected (after `ox.convert.to_undirected(G)`, the comparable analogue of PSA's centreline kilometre measure).
- **Classified-roads metric.** Union motorway + trunk + primary + secondary and their `_link` variants. Most closely matches the PSA category "main roads plus secondary roads".
- **Recount validation.** For 2020, the directed total is 13,450.3 km across 112,781 edges, the undirected total is 8,697.7 km across 72,112 edges; three independent recount methods reproduce these figures exactly.
- **Known volunteer-mapping artefacts.** The 2017 snapshot shows a +30.6 percent year-on-year edge-count rise versus +4.5 percent on either side, consistent with retroactive contributor activity rather than real construction. The 2018 trunk-class collapse (trunk and trunk-link edges drop to 7 and 2 before rebounding to 1,109 and 1,325 in 2019) is consistent with a re-classification event. The 2015–2017 OSM series is therefore treated as a lower bound on the true networks of those years.

## 5. QMS monthly extraction (§3.4)

- **Source.** 18 PSA Qatar Monthly Statistics bulletins (issues 109–127, excluding the duplicate 123), spanning Jan 2023 – Jun 2024. All retrieved from the Wayback Machine.
- **Format.** Bilingual Arabic-English PDF documents typically 70–90 pages in length, published with a one-month lag (issue dated December 2023 reports November 2023 data).
- **Initial failure: `pypdf` text-flow extraction.** The bilingual table layout concatenates adjacent numeric cells into a single token. The row containing values 9,435, 8,893 and 8,123 was extracted as `9,4358,8938,123`, making positional separation ambiguous when thousands-comma counts vary across cells.
- **Resolution: `pdfplumber` spatial-table extraction.** Preserves spatial layout and returns each table cell separately. Every one of the 18 issues parses into clean seven-column tables for both Clearing Vehicles and Registered New Vehicles tables.
- **Wayback truncation.** Two of the 18 issues had truncated 1 MB Wayback snapshots; a later Wayback capture provided the full multi-megabyte PDF in both cases. The `source_url` column records which snapshot was used per row.

## 6. Statistical analysis (§3.8 and §4.8)

- **Change-point detection.** PELT (Pruned Exact Linear Time) and Binary Segmentation from the Python `ruptures` library (v1.1.9) applied to three series: China-share of HS8703 imports (2010–2025, n=16), OSM classified-road YoY growth (2016–2026, n=11), and vehicles-per-classified-road-km (2015–2022, n=8).
- **Chow F-tests** at a-priori candidate break years, with the conventional 0.05 significance threshold. Test statistic and p-value reported verbatim.
- **Bootstrap CIs.** Residual or percentile bootstrap with 10,000–20,000 resamples used to quantify uncertainty around the seven-fold deceleration ratio, the pre/post-WC mean comparison, and the 2025 acceleration.
- **Welch t-tests** for small-sample mean comparisons.
- **Honest-reporting policy.** Where a structural change is detected by an algorithm but the Chow F-test does not reach the 0.05 threshold (typically because of the small annual-observation count), both results are stated and the non-significant one is not suppressed. Where bootstrap CIs are wide, the full interval is reported rather than the point estimate alone.

## 7. Limitations (§5.5)

The manuscript enumerates eleven specific limitations. The most consequential for replication are:

- The OSM bbox covers Doha proper and inner suburbs but not the rest of Qatar; OSM-measured totals are 19–42 percent smaller than all-country PSA figures depending on year.
- The 2015–2017 OSM series is a lower bound on the real networks of those years.
- Vehicle fleet stock for 2023 and later is not directly verifiable from public sources; we report inflow rather than reconstructed stock for the post-2022 period and explicitly decline to extrapolate the vehicles-per-kilometre ratio into this region.
- The OSM-supply slowdown is detected as a regime change but the Chow F-test does not reach the 0.05 significance threshold with n=11 YoY observations.
- The Doha Metro entered phased revenue service between 2019 and 2024 and may have a non-trivial effect on mode choice; the present audit does not explicitly model Metro substitution effects.
- The PSA Foreign Trade microdata coverage ends April 2026; post-April 2026 import trajectory is not measured here.
- The 2025 PSA reading may be subject to revision (12–18 month customs-data revision lag is standard). The acceleration finding is qualitatively robust; the exact +37.8 percent figure may shift modestly.

A full eleven-item limitations list is in §5.5 of the manuscript.

## 8. No causal claims

The audit reports **co-occurrence, not causation.** Three signals — supply slowdown, demand acceleration, congestion rise — align directionally within a single window. Alternative accounts (behavioural shifts, post-event traffic normalisation, Doha Metro mode substitution, measurement-method changes) remain compatible with the same evidence. Attribution between supply, demand, behavioural, and network-design contributions requires intersection-level travel-time analysis that is beyond the scope of this audit and is flagged as future work in §5.6.
