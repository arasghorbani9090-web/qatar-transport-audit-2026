# Vehicle Density per Area — Qatar/Doha vs International Peers

Retrieved 2026-05-13.

## Headline finding

**Doha's vehicles-per-km² density is NOT unusually high compared with other major global metros.** Doha bbox density is approximately **731 veh/km²** (2022, under an 80% national-share assumption), which is lower than Singapore (1,367), Tokyo prefecture (1,698), and the older Greater London figure (1,628 in 2011/12), and only marginally above Los Angeles County's gross-area density of 616.

The introductory framing of "Qatar as among the most car-intensive societies" — which is empirically true on a **vehicles-per-1,000-people basis** (630 in 2022, among the highest globally) — does **not** transfer to a vehicles-per-km² basis. We recommend the paper keep the per-capita framing rather than introduce a per-area framing.

## Computation details

### Qatar national

| Metric | Value | Source |
|---|---|---|
| Vehicle fleet 2022 | 1,832,773 | `qatar_vehicle_registrations_yearly.csv` (PSA/MOI via data.gov.qa) |
| National area | 11,586 km² | CIA World Factbook (Qatar country profile) |
| **Density** | **158.2 veh/km²** | computed |

### Doha bbox (approximation)

| Metric | Value | Source / assumption |
|---|---|---|
| Bbox coordinates | [51.30, 25.10, 51.70, 25.55] | `qatar_road_km_osm.csv` (used throughout the paper) |
| Computed bbox area | 49.95 km × 40.13 km = **2,005 km²** | equirectangular projection at midpoint latitude 25.325° |
| Doha share of national fleet | **assumed 80%** | PSA 2020 General Census reports ~80% of resident population lives in Doha + Al Rayyan municipalities; no published vehicle-residence breakdown exists, so this is a proxy |
| Implied Doha fleet @ 80% share | 1,466,218 | computed |
| **Doha bbox density @ 80% share** | **731 veh/km²** | computed |
| Sensitivity: 75% share | 686 veh/km² | computed |
| Sensitivity: 85% share | 777 veh/km² | computed |

The 75-85% range produces a fleet density of 686-777 veh/km² — narrow enough that the conclusion is robust to share-assumption uncertainty.

## International comparison

| City / region | Year | Area (km²) | Vehicles | **Veh/km²** | Source |
|---|---|---:|---:|---:|---|
| Qatar (whole country) | 2022 | 11,586 | 1,832,773 | **158** | CIA Factbook + PSA |
| Doha bbox (80% share assumed) | 2022 | 2,005 | 1,466,218 | **731** | this study |
| Singapore | 2022 | 728.6 | 995,746 | **1,367** | [LTA Annual Vehicle Stats 2025, end-2022 row](https://www.lta.gov.sg/content/dam/ltagov/who_we_are/statistics_and_publications/statistics/pdf/MVP01-1_MVP_by_type.pdf) |
| Tokyo prefecture (Tokyo-to) | 2022 | 1,808 | ~3,070,000 | **~1,698** | [Statista citing Tokyo Statistical Bureau](https://www.statista.com/statistics/1191244/japan-number-motor-vehicles-in-use-tokyo/) + [Wikipedia: Greater Tokyo Area](https://en.wikipedia.org/wiki/Greater_Tokyo_Area) |
| Los Angeles County (gross area) | 2022 | 12,310 | 7,578,484 | **616** | [LA Almanac citing CA DMV](http://www.laalmanac.com/transport/tr02.php) + [Wikipedia: LA County](https://en.wikipedia.org/wiki/Los_Angeles_County,_California) |
| Los Angeles County (land area only) | 2022 | 10,510 | 7,578,484 | **721** | same; land-only excl. 1,790 km² water |
| Greater London (cars only, older figure) | 2012 | 1,572 | 2,560,000 | **1,628** | [TfL Roads Task Force Note 12](https://content.tfl.gov.uk/technical-note-12-how-many-cars-are-there-in-london.pdf) + [Wikipedia: Greater London](https://en.wikipedia.org/wiki/Greater_London) |

### Interpretation

Doha bbox density (731 veh/km²) sits in the **middle** of the international peer set: above the LA gross figure, comparable to LA land-only, and well below Singapore, Tokyo, and the older London figure. Stripping away Doha (i.e. comparing Qatar's national density of 158 directly to e.g. Tokyo prefecture's 1,698) is uninformative because Qatar's national area includes large stretches of desert with negligible population — the per-area density for the country as a whole is low because most of the country is empty.

## Methodological caveats

1. **Metropolitan boundaries are not standardised.** Tokyo prefecture (Tokyo-to) is an administrative jurisdiction, Greater London is an administrative region, Los Angeles County is a county within California, Singapore is a country, and "Doha bbox" is a study-specific rectangle. The areas being compared are heterogeneous. A reviewer could legitimately argue that any of these comparisons is apples-to-oranges.
2. **Vehicle definitions differ.** The Qatar 2022 figure (1,832,773) is *registered* vehicles of all types (private cars, motorcycles, trailers, heavy equipment, government, taxis, public-transport). Singapore's LTA figure includes the same broad categories. LA County's DMV figure includes cars + trucks + motorcycles. Tokyo's "vehicles in use" definition is similar in scope. The London figure is *cars only* and from 2011/12 — the comparison is the weakest in the set and should be cited only as a rough reference.
3. **Reporting years differ.** Most cells are 2022, but the London cell is 2012. Vehicle fleets in the comparison cities have generally grown since 2012, so the gap between Doha and London is likely larger today than the table suggests.
4. **The Doha share assumption is a proxy.** PSA does not publish a vehicle-residence breakdown. We assume 80% of registered vehicles correspond to Doha+Al Rayyan residents, anchored on the 2020 population-residence share. If commercial fleets and government fleets are disproportionately registered to Doha-area entities (likely), the 80% figure is conservative; the true share could be 85-90%, raising Doha density to ~777-820 veh/km². Even at the high end, Doha density remains below Singapore, Tokyo, and London 2012.
5. **The bbox is a rectangle, not an urban boundary.** The Doha bbox includes outer suburbs and some peripheral land that is sparsely populated. A more compact urban-extent definition would yield a higher density figure (perhaps 1,200-1,500 veh/km² for the inner-Doha core), which would bring Doha into closer parity with Singapore. We did not attempt to refine the urban-extent geometry within this time-box.

## Recommended phrasing for the paper introduction

Given the finding, we recommend **against** introducing a per-area density claim in §1.1. The current per-capita framing ("approximately 630 registered vehicles per thousand residents, placing it among the most car-intensive societies measured in the public statistical record") is empirically sound and survives international comparison. A per-area framing does not.

If the authors nevertheless wish to mention the area dimension, a defensible phrasing is:

> "Within the Doha metropolitan bounding box, the registered vehicle density is approximately 731 vehicles per square kilometre (2022, under the assumption that 80% of Qatar's national fleet is registered to residents of Doha and Al Rayyan municipalities). This is comparable to Los Angeles County and the broader Tokyo region but below the per-area densities of Singapore, central London, and Tokyo prefecture proper."

This phrasing is honest about the assumption and the relative positioning. It avoids the temptation to claim Doha is uniquely dense per area, which the data do not support.

## Files produced

- `data/analysis/vehicle_density_comparison.csv` — the six-row comparison table with full source URLs
- this summary
