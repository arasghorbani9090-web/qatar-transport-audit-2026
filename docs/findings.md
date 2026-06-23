# Findings

Narrative summary of the audit's findings. Numbers cited here are exactly those in the manuscript; statistical-status caveats from §4.8 are propagated. Manuscript section numbers are kept throughout for cross-reference.

## 1. Demand growth (§4.1, §4.1.b)

- Qatar's resident population rose from **2,437,790 in 2015 to 3,119,589 in 2024**, an increase of 28.0 percent over the nine-year window directly published by PSA. The 2021 mid-year estimate of 2,748,162 is 3.0 percent below the 2020 figure of 2,833,679, reflecting the COVID-19-era expatriate exodus that affected most Gulf labour markets. Growth resumed in 2022 (2,909,134, the per-capita base for §4.3) and the end-2024 figure exceeds the 2020 pre-pandemic peak by 10.1 percent.
- Vehicle fleet stock — defined as the cumulative count of vehicles registered with the Ministry of Interior Traffic Department — rose from **1,092,806 in 2015 to 1,832,773 in 2022**, an increase of 67.7 percent over seven years.
- On the 2015 baseline the vehicle fleet grew approximately 2.4× faster in percentage terms than the population. The pattern rules out the hypothesis that motorisation in Qatar can be explained by population growth alone.
- New-vehicle inflow extracted from 18 PSA QMS bulletins covering Jan 2023 – Jun 2024 sums to **82,638 new vehicles in 2023** and 45,723 in H1 2024 (averaging 7,620 per month).

## 2. Supply slowdown (§4.2, §4.8)

- OSM-measured classified roads in the Doha bounding box (motorway + trunk + primary + secondary, undirected projection) rose from **1,387 km in 2015 to 2,431 km in 2026**, an increase of 75.3 percent over the eleven-year window.
- Decomposed by sub-window: **+33.2 percent over 2018–2021 versus +4.4 percent over 2022–2025**. On the cumulative-growth basis this is approximately a **seven-fold deceleration** (range 5.4–7.6× depending on basis; see §4.8). The slowdown is detected as a regime change at 2022 by Binary Segmentation with n=1 break (mean YoY 134.5 km/year pre-2022 → 25.5 km/year post-2022), but the Chow F-test does not reach the 0.05 significance threshold with n=11 YoY observations (F=2.67, p=0.14). The deceleration is reported descriptively, not as a statistically established break.
- PSA's "annually completed" series (available through 2021 via data.gov.qa) shows annual completion peaked at **2,817 km in 2021** — the largest single-year value in the public PSA series. No public source publishes this series for any year after 2021; the post-2021 supply picture rests entirely on the independent OSM measurement.

## 3. Indicative density (§4.4)

- Vehicles-per-classified-road-km (all-Qatar fleet stock divided by Doha-bbox OSM classified-road length) is an **indicative density measure, not a literal engineering loading metric** — the numerator and denominator are not on the same geographic population. Approximately 85 percent of Qatar's resident population lives within the bbox area, so most registered vehicles do operate predominantly within the bbox road network; nevertheless the ratio is read directionally rather than as a precise loading value.
- Endpoint comparison: **~788 vehicles/km in 2015 and ~787 in 2022** — essentially flat across seven years despite a 67.7 percent increase in fleet stock.
- The maximum value of the series occurs in 2017 at **~1,017 vehicles/km**. Formal change-point detection identifies **2018 as the statistical transition year** (Binary Segmentation between a high-density regime mean 931 vehicles/km, 2015–2017, and a low-density regime mean 810 vehicles/km, 2018–2022). The Chow F-test at 2017 returns p = 0.96 (peak is descriptive, not a statistical break).
- A second caveat: the 2015 OSM road-length measurement is a lower bound on the true network of that year (volunteer-mapping artefact), so the 2015 vehicles-per-km value derived from it is an upper bound. The 2018–2022 portion of the series is unaffected because the OSM volunteer-mapping anomaly resolves by 2018.

## 4. Congestion outcome (§4.5)

- The TomTom Doha metropolitan-polygon congestion percentage rose from **7.0% in 2023 to 14.3% in 2024 to 23.7% in 2025**.
- The corresponding city-polygon (tighter geography covering inner Doha) rose from **9.0% to 18.6% to 39.1%** over the same three years.
- A schema change between the 2023 and 2024 TomTom report versions means that only the **2024-to-2025 transition is fully apples-to-apples comparable**. On this single consistent step, metro congestion rose **+9.4 percentage points** and city congestion rose **+20.5 percentage points**.
- TomTom is used as the primary congestion-outcome series for three reasons (§4.5): internationally-comparable polygon definitions, openly accessible Wayback archive, and the methodological constraint that a single source must serve as the headline measure. QMIC's *Qatar Traffic Report* — the principal local congestion-measurement series — independently reports rising Doha congestion in the post-2021 period through its Masarak congestion / travel-time-index family of metrics, **directionally consistent** with the TomTom-measured rise documented here (the two series use different indices and are not numerically commensurate; see §5.1).

## 5. The post-2021 transition (§4.6)

Three independent measurements converge directionally on the same window:

- **Supply** slowed by approximately seven-fold on the cumulative-growth basis between the 2018–2021 and 2022–2025 OSM windows.
- **Demand** continued at approximately 7,620 new vehicles per month through 2024 H1 (QMS), then PSA Foreign Trade microdata shows imports accelerating to 113,816 HS8703 units in 2025 — a +37.8 percent year-on-year jump.
- **Outcome** TomTom-measured Doha metropolitan congestion rose +9.4 percentage points in the apples-to-apples 2024-to-2025 transition.

**The temporal co-occurrence is what the data establish.** The data do not establish a causal relationship between the supply slowdown and the congestion rise. Alternative accounts in which behavioural shifts, post-event traffic patterns, Doha Metro mode substitution, or measurement-method changes contribute to part of the observed pattern remain compatible with the same evidence. The strength of the present audit is the alignment, not the attribution.

## 6. Vehicle import dynamics (§4.7)

- **Long-term trends.** Annual HS8703 imports rose from 60,519 vehicles in 2010 to a pre-World-Cup peak of 122,889 in 2013, declined steadily through the 2019 low of 36,220 and the COVID-affected 2020 figure of 25,941, then rose monotonically: 31,272 (2021), 43,432 (2022), 49,122 (2023), 82,605 (2024), and **113,816 in 2025** — the highest annual figure since 2015.
- **Pre/post-WC comparison.** Mean annual HS8703 imports over 2014–2021 (Word-Cup-era window) were 53,554 vehicles/year; over 2022–2025, 72,244/year — a 34.9 percent point-estimate increase that does not reach conventional statistical significance (Welch t-test p = 0.37, bootstrap 95% CI on the difference [-12,973, +51,996]). HS8704 (goods vehicles) fell 30.8 percent on the same comparison.
- **2024 → 2025 acceleration.**

| Metric | 2024 | 2025 | Δ absolute | Δ percent |
|---|---|---|---|---|
| HS8703 quantity (vehicles) | 82,605 | 113,816 | +31,211 | +37.8% |
| HS8704 quantity (vehicles) | 7,211 | 10,836 | +3,625 | +50.3% |
| Combined HS8703+8704 (vehicles) | 89,816 | 124,652 | +34,836 | +38.8% |
| HS8703 value (QAR) | 8.09 bn | 12.74 bn | +4.65 bn | +57.5% |
| HS8703 value (USD at peg) | 2.22 bn | 3.50 bn | +1.28 bn | +57.5% |

The 2025 outturn lies above any continuation of the 2022–2024 trend (residual bootstrap P ≤ 0.0001 on n=3 training residuals — supporting descriptive evidence, not a formal hypothesis test given the small training set).

- **Policy implication (conditional).** If HS8703 import flow were to continue near its 2025 rate while OSM-measured classified-road supply remained at the §4.2 plateau, the vehicles-per-classified-kilometre ratio — flat at roughly 787 across 2015–2022 — would resume rising for the first time in the observed series, since the denominator would no longer be keeping pace with the numerator. The audit deliberately stops short of projecting a specific congestion trajectory or a network-saturation threshold: whether a widening supply-demand gap translates into proportionally worse congestion, or is instead absorbed by demand-side adjustment (Doha Metro mode-shift, trip-time redistribution, or eventual demand-management measures such as congestion-pricing or tolling — Qatar's Q-Gates electronic toll-gate system, installed on the Al Shamal / 22 February corridor under the Ministry of Transport but not yet activated as of 2025, is the canonical Qatar-specific example), cannot be determined from the present data and would require intersection-level travel-time modelling flagged in §5.6.

## 7. Structural shift in country-of-origin (§4.7.b)

- **Chinese-origin share of HS8703 imports** rose from a 2010–2018 baseline of 1–5 percent to **44–46 percent in 2025**.
- **Japanese-origin share** fell from a 2010–2017 baseline of 29–46 percent to 30 percent in 2025.
- **Two crossover events.** A narrow first crossover in 2020 (China 24.0%, Japan 23.3% — possibly pandemic-disrupted Japanese supply rather than a structural change), followed by the structural break in 2022 (China 32.4%, Japan 15.0% — a 17.4-percentage-point gap sustained through 2025). Formal change-point detection: Binary Segmentation with n=1 break identifies 2019; Chow F-tests confirm both candidate breaks at p < 0.0001 (F=99.5 at 2020, F=44.6 at 2022). The PELT solution at penalties 5–20 returns breakpoints at 2017, 2019, 2021, 2023.
- **Absolute magnitude.** Chinese-origin HS8703 imports rose from 6,232 vehicles in 2020 to **52,021 in 2025** — an eight-fold increase in five years. Of the +31,211-vehicle HS8703 increase from 2024 to 2025, +21,658 (69 percent) came from Chinese-origin vehicles alone.
- **Why this matters.** Single-supplier dominance of Qatar's HS8703 vehicle imports is not a new condition (Japan held shares between 29 and 46 percent throughout 2010–2017, including 46.32 percent in 2016). What is new is the **speed at which the dominant-supplier identity shifted**, from a long-established Japan-dominant regime supported by three decades of dealer-network and parts-supply maturity to a China-dominant regime whose Gulf-region presence is approximately five years old. The policy-relevant feature is the speed of supplier-identity transition rather than the existence of single-supplier dominance itself; the lead-time mismatch between the import flow and the supporting aftermarket infrastructure warrants supply-shock contingency planning.
- **Electrification proxy.** The Chinese OEMs entering Gulf markets in 2022–2025 (including BYD, Geely, Chery, and Xpeng) include battery-electric and plug-in hybrid models in their international product portfolios, so the rising China-share **may be associated with future fleet electrification trajectories**; the precise BEV/PHEV/ICE composition of Chinese-origin imports into Qatar is not decomposed in the present dataset and would require dealer-registration data to characterise.

## 8. Comparison with prior literature (§5.2)

The most directly comparable prior study is Jaleel et al. (2026) — *Spatiotemporal analysis of road network evolution and urban growth in rapidly developing cities: The case of Doha metropolitan* — who analyse Doha's road network using three temporal snapshots (2004, 2017, 2024) and OpenRouteService isochrone-based accessibility surfaces.

- **Agreement.** Both studies identify the World-Cup-era as the period of greatest construction intensity. Jaleel et al. state that "the majority of road network densification changes occurred between 2004 and 2017, with very few occurring between 2017 and 2024" (page 9), broadly consistent with this audit's post-2017 deceleration framing.
- **Resolution upgrade.** The present audit uses 12 yearly OSM snapshots from 2015–2026, locating the inflection at 2021–2022 specifically (visible only at higher temporal resolution than three-snapshot designs permit).
- **Complementarity.** Jaleel et al. acknowledge that their ORS plugin uses current OpenStreetMap routing profiles, so their accessibility surfaces "reflect present-day accessibility patterns rather than historical travel conditions" (page 5). The present audit avoids this limitation by using temporally-stamped OSM historical snapshots — each year's network is measured from that year's OSM state rather than from a contemporary routing engine applied retrospectively.

## 9. Six policy recommendations (§5.3)

The audit's six transparency opportunities, addressed to the responsible Qatari authorities:

1. **PSA — resume publication of the Transport-chapter "Length of Roads" table beyond the 2019 endpoint.** The data.gov.qa republication of the "annually completed" series extends only through 2021. Reinstating the cumulative or annually-completed series would obviate the need for OSM-based reconstruction.
2. **Ministry of Finance — publish a disaggregated annual transport-sector capital-expenditure series.** Currently only project-by-project Ashghal contract awards are public (18 documented examples). An aggregated annual capex figure comparable to the ITF (2021) inland transport investment series compiled at OECD would enable straightforward investment-outcome analysis.
3. **MoT and Ashghal — publish a quarterly congestion dashboard for major corridors.** TomTom and equivalent telematics providers already produce internal corridor-level data; a public dashboard linking observed congestion to specific corridors and specific intervention dates would close the loop between investment and outcome.
4. **Qatar Open Data Portal — implement a stale-data flagging convention.** The identical 998,987 value for `private_cars` in both 2018 and 2019 in the data.gov.qa registrations record was verified through re-fetch as a source-side artefact. A simple "no-update-this-cycle" flag at the field level would make such artefacts visible to data consumers.
5. **PSA — publish methodological metadata on QMS retired-vehicle category exclusivity.** Summing the Cancel, Export, and Lost-or-Damaged categories implies the fleet shrank by 20,732 units in 2023, contradicting the +54,145 PSA-official combined HS8703+HS8704 import figure for the same year. A short metadata note clarifying overlap would resolve the issue.
6. **PSA Foreign Trade — publish a standing annual indicator at HS12 × partner-country × powertrain resolution.** The §4.7.b finding that Chinese-origin imports rose from 1–5 percent of HS8703 in 2010–2018 to 44–46 percent in 2025 was visible only because the NPC.qa response to Request #318 included country breakdown at the HS12 level. A standing annual indicator at the same resolution would let policymakers track supply-source concentration and electrification rate 12–24 months ahead of the on-road stock impact.
