"""Master visualization v2 — adds verified 2023-2024 H1 vehicle inflow evidence.

Changes vs v1:
- Panel A: shaded band 2023 + 2024-H1 + annotation "82,638 new vehicles in 2023 (PSA QMS, verified)"
- Panel B: explicit "DATA UNCERTAIN" annotation in post-2022 region (rather than a fake extrapolation)
- Panel C: inset text box connecting demand+supply+outcome
- Title/subtitle updated to reflect verified demand through 2024 H1
- Sources line updated
"""
import os, csv
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import matplotlib.ticker as mtick
import matplotlib.patches as mpatches

os.makedirs('data/analysis', exist_ok=True)

# -----------------------------------------------------------
# Load inputs
# -----------------------------------------------------------
unified = pd.read_csv('data/analysis/unified_yearly.csv').set_index('year')
osm     = pd.read_csv('data/raw/qatar_road_km_osm.csv').set_index('year')
tt      = pd.read_csv('data/raw/tomtom_doha_yearly.csv').set_index('year')
qms_monthly = pd.read_csv('data/raw/qatar_monthly_vehicle_registrations.csv')

# OSM classified, undirected — the verified comparable metric
osm_classified = osm['length_km_classified_undirected']

df = unified.copy()
df['osm_classified_km'] = osm_classified

# QMS aggregates
qms_2023_total = int(qms_monthly[qms_monthly['year'] == 2023]['newveh_total'].sum())  # 82,638
qms_2024_h1_total = int(qms_monthly[qms_monthly['year'] == 2024]['newveh_total'].sum())  # 45,723
qms_2024_h1_per_month = qms_2024_h1_total / 6.0

# Indexed
def idx_to(s, base):
    s = s.dropna()
    return s / s.loc[base] * 100

pop_idx  = idx_to(df['population'], 2015)
veh_idx  = idx_to(df['vehicle_fleet_total'], 2015)
road_idx = idx_to(df['osm_classified_km'], 2015)

# Vehicles per km classified road
df['veh_per_km'] = df['vehicle_fleet_total'] / df['osm_classified_km']

# TomTom
tt_metro = df['tomtom_congestion_metro_pct'].dropna()
tt_city  = df['tomtom_congestion_city_pct'].dropna()

# -----------------------------------------------------------
# Figure
# -----------------------------------------------------------
plt.rcParams.update({'font.size': 10, 'axes.titlesize': 12, 'axes.labelsize': 10, 'figure.titlesize': 15})
fig = plt.figure(figsize=(14, 10.5), dpi=300)
gs = gridspec.GridSpec(2, 2, height_ratios=[1.4, 1], hspace=0.65, wspace=0.30,
                       left=0.07, right=0.97, top=0.88, bottom=0.10)

DEMAND_POP_C = '#d62728'
DEMAND_VEH_C = '#ff7f0e'
SUPPLY_C     = '#1f77b4'
OUTCOME_C    = '#222222'
INFLOW_BAND_C = '#ff7f0e'   # orange (matches vehicle line)

# =============== PANEL A ============
axA = fig.add_subplot(gs[0, :])
years_all = list(range(2010, 2027))

axA.plot(pop_idx.index,  pop_idx.values,  marker='o', color=DEMAND_POP_C, linewidth=2,
         label=f'Population (PSA)  +{pop_idx.dropna().iloc[-1]-100:.0f}% by 2024')
axA.plot(veh_idx.index,  veh_idx.values,  marker='s', color=DEMAND_VEH_C, linewidth=2,
         label=f'Vehicle fleet stock (PSA/MOI)  +{veh_idx.dropna().iloc[-1]-100:.0f}% by 2022')
axA.plot(road_idx.index, road_idx.values, marker='^', color=SUPPLY_C, linewidth=2,
         label=f'Classified roads (OSM, Doha bbox)  +{road_idx.dropna().iloc[-1]-100:.0f}% by 2026')

# Shaded post-2021 era (supply plateau)
axA.axvspan(2021, 2026.5, alpha=0.06, color=SUPPLY_C)

# NEW: hatched band for verified 2023 + 2024-H1 inflow
axA.axvspan(2023, 2024.5, alpha=0.0,
            facecolor='none', edgecolor=INFLOW_BAND_C,
            hatch='//', linewidth=0)
# Need a workaround for hatching with axvspan — use a Rectangle patch
ylim_top = axA.get_ylim()[1] if axA.get_ylim()[1] > 0 else 250
rect = mpatches.Rectangle((2023, 0), 1.5, 1000,
                          linewidth=0, edgecolor=INFLOW_BAND_C, facecolor=INFLOW_BAND_C,
                          alpha=0.13, hatch='///', zorder=0)
axA.add_patch(rect)

axA.axhline(100, color='gray', alpha=0.4, linewidth=0.6)
axA.set_xlim(2010, 2026.5)
axA.set_xticks(years_all)
axA.set_xticklabels([str(y) for y in years_all], rotation=0, fontsize=8)
axA.set_ylabel('Indexed (2015 = 100)')
axA.set_title('A. Demand vs. supply, indexed to 2015', loc='left', fontweight='bold')
axA.grid(alpha=0.25)
axA.legend(loc='upper left', frameon=False)

# Key events
events = [
    (2017, 'Lusail Expressway\nopens',            145, 'top'),
    (2021, 'PSA stops publishing\nroad km',       180, 'top'),
    (2022, 'FIFA World Cup',                      115, 'bottom'),
]
for x, label, y, va in events:
    axA.axvline(x, linestyle='--', color='gray', alpha=0.5, linewidth=0.8)
    axA.annotate(label, xy=(x, y), xycoords='data', xytext=(3, 0),
                 textcoords='offset points', fontsize=8, color='gray',
                 verticalalignment=va, fontstyle='italic')

# Inflow callouts
axA.annotate(f'{qms_2023_total:,} new vehicles\nregistered in 2023\n(PSA QMS, news-verified)',
             xy=(2023.0, 215), xytext=(2023.0, 215),
             fontsize=9.5, color='#a04500', fontweight='bold',
             ha='left', va='top',
             bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor=INFLOW_BAND_C, linewidth=1, alpha=0.95))
axA.annotate(f'2024 H1 inflow\n~{qms_2024_h1_per_month:,.0f} / month',
             xy=(2024.3, 130), xytext=(2024.3, 130),
             fontsize=8.5, color='#a04500', ha='left', va='top',
             bbox=dict(boxstyle='round,pad=0.25', facecolor='white', edgecolor=INFLOW_BAND_C, linewidth=0.8, alpha=0.95))

# "Verified demand" label inside hatched band
axA.text(2023.75, 70, 'Verified demand\ncontinues\n(flow data, not stock)',
         ha='center', fontsize=8.5, color='#a04500', style='italic',
         bbox=dict(boxstyle='round,pad=0.2', facecolor='white', edgecolor='none', alpha=0.85))

axA.text(2023.5, axA.get_ylim()[1]*0.97, 'Supply curve flattens',
         fontsize=9, color=SUPPLY_C, ha='center', va='top',
         fontweight='bold', alpha=0.7)

# =============== PANEL B ============
axB = fig.add_subplot(gs[1, 0])
ratio = df['veh_per_km'].dropna()
axB.plot(ratio.index, ratio.values, marker='o', color=OUTCOME_C, linewidth=2)
axB.fill_between(ratio.index, ratio.values, alpha=0.10, color=OUTCOME_C)

first_y, first_v = ratio.index[0], ratio.iloc[0]
last_y,  last_v  = ratio.index[-1], ratio.iloc[-1]
axB.annotate(f'{first_v:.1f} veh/km\n({first_y})', xy=(first_y, first_v),
             xytext=(8, -25), textcoords='offset points', fontsize=9, ha='left', color=OUTCOME_C)
axB.annotate(f'{last_v:.1f} veh/km\n({last_y})', xy=(last_y, last_v),
             xytext=(-10, 14), textcoords='offset points', fontsize=9, ha='right',
             color=OUTCOME_C, fontweight='bold')
# Mark the actual peak (2017) with its precise value
peak_y = ratio.idxmax()
peak_v = ratio.loc[peak_y]
axB.annotate(f'peak {peak_v:.1f}\n({peak_y})', xy=(peak_y, peak_v),
             xytext=(0, 12), textcoords='offset points', fontsize=8.5, ha='center',
             color=OUTCOME_C, fontweight='bold')

# Post-2022 "DATA UNCERTAIN" region
axB.axvspan(2022.5, 2026.5, alpha=0.10, color='red')
axB.text(2024.5, axB.get_ylim()[1] * 0.55 if axB.get_ylim()[1] else 700,
         'DATA UNCERTAIN\n2023+: PSA fleet stock\nnot directly verifiable\n(retired-vehicle category\noverlap — see CSV notes)',
         ha='center', va='center', fontsize=8, color='#aa0000', fontweight='bold')

axB.set_title('B. Vehicles per km of classified road', loc='left', fontweight='bold')
axB.set_ylabel('Registered vehicles / km classified road')
axB.set_xlabel('Year')
axB.set_xticks(range(2010, 2027, 2))
axB.set_xlim(2010, 2026.5)
axB.grid(alpha=0.25)

# =============== PANEL C ============
axC = fig.add_subplot(gs[1, 1])

years_c = list(tt_metro.index)
metro_vals = tt_metro.values
city_vals  = tt_city.reindex(years_c).values

width = 0.36
x_pos = list(range(len(years_c)))
bars_metro = axC.bar([p - width/2 for p in x_pos], metro_vals, width,
                     color=OUTCOME_C, label='Metro polygon', edgecolor='white')
bars_city  = axC.bar([p + width/2 for p in x_pos], city_vals, width,
                     color='#999999', label='City polygon', edgecolor='white')

for bars in (bars_metro, bars_city):
    for b in bars:
        h = b.get_height()
        axC.annotate(f'{h:.1f}%', xy=(b.get_x() + b.get_width()/2, h),
                     xytext=(0, 2), textcoords='offset points', ha='center', fontsize=8)

if 2024 in years_c and 2025 in years_c:
    i2024 = years_c.index(2024); i2025 = years_c.index(2025)
    delta = metro_vals[i2025] - metro_vals[i2024]
    xa = i2024 - width/2 + width/4
    xb = i2025 - width/2 + width/4
    yt = max(metro_vals[i2024], metro_vals[i2025]) + 6
    axC.annotate(f'+{delta:.1f}pp\n(same schema)',
                 xy=((xa+xb)/2, yt), ha='center', fontsize=8.5,
                 color='#000000', fontweight='bold')
    axC.plot([xa, xa, xb, xb], [yt-3, yt-1, yt-1, yt-3], color='#000000', linewidth=1)

if 2023 in years_c and 2024 in years_c:
    i2023 = years_c.index(2023)
    axC.axvline(i2023 + 0.5, linestyle=':', color='red', alpha=0.6, linewidth=1)
    axC.text(i2023 + 0.5, axC.get_ylim()[1] * 0.55 if axC.get_ylim()[1] > 0 else 30,
             'schema\nchange', ha='center', fontsize=8, color='red', alpha=0.85)

# Inset text box connecting the story
axC.text(0.5, -0.45,
         f'Demand verified continuing in 2023:\n{qms_2023_total:,} new vehicles registered (PSA QMS).\n'
         f'Supply plateaued. Congestion rising.',
         transform=axC.transAxes, ha='center', fontsize=8.5,
         color='#333333',
         bbox=dict(boxstyle='round,pad=0.4', facecolor='#fff7ee', edgecolor=INFLOW_BAND_C, linewidth=1))

axC.set_xticks(x_pos)
axC.set_xticklabels(years_c)
axC.set_ylabel('Annual congestion %')
axC.set_xlabel('Year')
axC.set_title('C. Doha TomTom Traffic Index — annual congestion', loc='left', fontweight='bold')
axC.legend(loc='upper left', frameon=False, fontsize=9)
axC.grid(alpha=0.25, axis='y')

# =============== Title + subtitle + source line ===========
fig.suptitle('Qatar transportation: demand, supply, and congestion, 2010-2025',
             fontsize=15, fontweight='bold', y=0.97)

fig.text(0.5, 0.935,
         f'Through 2024 H1, vehicle inflow remained ~{qms_2024_h1_per_month:,.0f}/month while road expansion plateaued — '
         f'and TomTom congestion has been rising sharply since 2023.',
         ha='center', fontsize=10.5, color='#333333', style='italic')

fig.text(0.5, 0.025,
         'Sources: PSA (population, fleet stock), MOI Traffic Dept via data.gov.qa (registrations), '
         'UN Comtrade (vehicle imports), OpenStreetMap historical via Overpass (road km, Doha bbox), '
         'TomTom Traffic Index (congestion), PSA QMS bulletins (monthly vehicle data 2023-2024).  Retrieved 2026-05-12.',
         ha='center', fontsize=8, color='#555555')

out_path = 'data/analysis/MASTER_CHART_v3.png'
fig.savefig(out_path, dpi=300, bbox_inches='tight')
plt.close()
print(f'Saved {out_path} ({os.path.getsize(out_path):,} bytes)')
print(f'  qms_2023_total = {qms_2023_total:,}')
print(f'  qms_2024_h1_total = {qms_2024_h1_total:,}  ({qms_2024_h1_per_month:,.0f}/month)')
