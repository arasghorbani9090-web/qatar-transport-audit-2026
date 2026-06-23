"""Quick-and-dirty EDA: unified yearly dataframe 2010-2025, growth rates,
5 plots, and STORY.md output. Reproducible: just `python eda_story.py`.
"""
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import os

os.makedirs('data/analysis', exist_ok=True)

# ------------------------------------------------------------
# 1. Build unified yearly dataframe 2010-2025
# ------------------------------------------------------------
df = pd.DataFrame({'year': range(2010, 2026)}).set_index('year')

# Population (PSA preferred)
pop = pd.read_csv('data/raw/qatar_population_yearly.csv')
df['population'] = pop.set_index('year')['total_population']

# Vehicle fleet stock (PSA/MOI registrations)
reg = pd.read_csv('data/raw/qatar_vehicle_registrations_yearly.csv')
df['vehicle_fleet_total'] = reg.set_index('year')['total_registered_vehicles']
df['vehicle_fleet_private_cars'] = reg.set_index('year')['private_cars']

# Vehicle imports (Comtrade)
imp = pd.read_csv('data/raw/qatar_vehicle_imports_yearly_with_psa.csv')
df['vehicle_imports_year'] = imp.set_index('year')['comtrade_vehicles_imported_count']

# Road km added yearly (extended series — has 2014-2021)
roads = pd.read_csv('data/raw/qatar_roads_annual_completed_extended.csv')
df['road_km_added_yearly'] = roads.set_index('year')['total_added_km']

# TomTom congestion (metro figure preferred — has 2022-2025)
tt = pd.read_csv('data/raw/tomtom_doha_yearly.csv')
df['tomtom_congestion_metro_pct'] = tt.set_index('year')['metro_congestion_pct']
df['tomtom_congestion_city_pct']  = tt.set_index('year')['city_congestion_pct']

# Public transit (monthly — aggregate to annual for the unified frame)
pt = pd.read_csv('data/raw/qatar_public_transport_monthly.csv')
pt_annual = pt.groupby('year')['total_riders'].sum()
# Note: 2024 has 7 months, 2025 has 9 months, 2026 has 1 month — annualize for completeness check
pt_months = pt.groupby('year').size()
df['public_transit_users_annual'] = pt_annual
df['public_transit_months_observed'] = pt_months

# ------------------------------------------------------------
# 2. Calculated ratios + YoY growth
# ------------------------------------------------------------
df['vehicles_per_1000_people'] = df['vehicle_fleet_total'] / df['population'] * 1000
df['road_km_per_1000_vehicles'] = df['road_km_added_yearly'] / df['vehicle_fleet_total'] * 1000

yoy = df.pct_change() * 100
yoy.columns = [f'{c}_yoy_pct' for c in yoy.columns]

# ------------------------------------------------------------
# 3. Cumulative growth 2010 -> 2024
# ------------------------------------------------------------
def cum_growth(col, start=2010, end=2024):
    s = df[col].dropna()
    if start not in s.index or end not in s.index:
        # fall back to first/last available
        idx = s.index
        start = idx.min(); end = idx.max()
    a, b = s.loc[start], s.loc[end]
    return start, end, a, b, (b - a) / a * 100

cum = {}
for col in ['population', 'vehicle_fleet_total', 'vehicle_fleet_private_cars']:
    cum[col] = cum_growth(col)

# Roads: only 2014-2021, so use those endpoints; treat as a cumulative-of-flow check
roads_total_added_2014_to_2021 = df.loc[2014:2021, 'road_km_added_yearly'].sum()

# ------------------------------------------------------------
# Save unified dataframe + YoY + cumulative summary
# ------------------------------------------------------------
df.to_csv('data/analysis/unified_yearly.csv')
yoy.to_csv('data/analysis/yoy_growth_pct.csv')

with open('data/analysis/cumulative_growth.txt', 'w', encoding='utf-8') as f:
    f.write('Cumulative growth (first available year -> 2024, or last available year):\n\n')
    for k, (s, e, a, b, pct) in cum.items():
        f.write(f'  {k:32s} {s}->{e}: {a:>12,.0f}  ->  {b:>12,.0f}  ({pct:+.1f}%)\n')
    f.write(f'\n  road_km_added (flow, 2014-2021 sum, NOT cumulative network): {roads_total_added_2014_to_2021:,.0f} km\n')

print('=== Unified yearly dataframe ===')
print(df.to_string())
print()
print('=== Cumulative growth ===')
for k, (s, e, a, b, pct) in cum.items():
    print(f'  {k}: {s}->{e}  {a:,.0f} -> {b:,.0f}  ({pct:+.1f}%)')
print(f'  road_km_added (sum 2014-2021): {roads_total_added_2014_to_2021:,.0f} km')

# ------------------------------------------------------------
# 4. Plots
# ------------------------------------------------------------
plt.rcParams.update({'font.size': 10, 'figure.dpi': 120, 'savefig.dpi': 130, 'savefig.bbox': 'tight'})

# Plot A: normalized population + vehicle fleet + road network (cumulative-of-flow proxy)
fig, ax = plt.subplots(figsize=(9, 5))
years = df.index
pop_norm  = df['population']         / df['population'].loc[2010] * 100
veh_norm  = df['vehicle_fleet_total']/ df['vehicle_fleet_total'].loc[2011] * 100  # fleet starts 2011
# Cumulative of "annually completed" — flow proxy, indexed to 2014 (start of series)
road_cum  = df['road_km_added_yearly'].fillna(0).cumsum()
road_norm = road_cum / road_cum.loc[2014] * 100
road_norm[df['road_km_added_yearly'].isna()] = float('nan')

ax.plot(years, pop_norm, marker='o', label=f'Population (PSA), 2010=100')
ax.plot(years, veh_norm, marker='s', label=f'Vehicle fleet (PSA/MOI), 2011=100')
ax.plot(years, road_norm, marker='^', label=f'Cumulative road km added (PSA), 2014=100')
ax.set_title('Qatar: demand growth vs. road supply (indexed)')
ax.set_xlabel('Year'); ax.set_ylabel('Indexed (start year = 100)')
ax.grid(alpha=0.3); ax.legend(loc='best')
ax.set_xticks(list(years))
plt.xticks(rotation=45)
plt.savefig('data/analysis/plot_A_indexed_growth.png')
plt.close()

# Plot B: vehicles per 1000 people
fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(df.index, df['vehicles_per_1000_people'], marker='o', color='C1')
ax.set_title('Qatar: total registered vehicles per 1,000 people')
ax.set_xlabel('Year'); ax.set_ylabel('Vehicles per 1,000 people')
ax.grid(alpha=0.3)
ax.set_xticks(list(df.index)); plt.xticks(rotation=45)
plt.savefig('data/analysis/plot_B_vehicles_per_1000.png')
plt.close()

# Plot C: road km added per 1000 vehicles (capacity-flow proxy)
fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(df.index, df['road_km_per_1000_vehicles'], marker='o', color='C2')
ax.set_title('Qatar: road km added per year / 1,000 registered vehicles')
ax.set_xlabel('Year'); ax.set_ylabel('Road km added / 1,000 vehicles')
ax.grid(alpha=0.3)
ax.set_xticks(list(df.index)); plt.xticks(rotation=45)
plt.savefig('data/analysis/plot_C_capacity_per_vehicle.png')
plt.close()

# Plot D: TomTom congestion 2022-2025
fig, ax = plt.subplots(figsize=(9, 5))
sub = df[['tomtom_congestion_metro_pct', 'tomtom_congestion_city_pct']].dropna(how='all')
ax.plot(sub.index, sub['tomtom_congestion_metro_pct'], marker='o', label='Metro polygon')
ax.plot(sub.index, sub['tomtom_congestion_city_pct'],  marker='s', label='City polygon')
ax.set_title('Doha TomTom Traffic Index — annual congestion %')
ax.set_xlabel('Year'); ax.set_ylabel('Congestion %')
ax.legend(); ax.grid(alpha=0.3)
ax.set_xticks(list(sub.index))
plt.savefig('data/analysis/plot_D_tomtom_congestion.png')
plt.close()

# Plot E: public transit ridership monthly
pt2 = pt.copy()
pt2['year_month'] = pt2['year'].astype(str) + '-' + pt2['month'].apply(lambda m: {'January':'01','February':'02','March':'03','April':'04','May':'05','June':'06','July':'07','August':'08','September':'09','October':'10','November':'11','December':'12'}[m])
pt2 = pt2.sort_values('year_month')
fig, ax = plt.subplots(figsize=(11, 5))
ax.plot(pt2['year_month'], pt2['doha_metro_riders'],          marker='o', label='Doha Metro')
ax.plot(pt2['year_month'], pt2['public_transport_buses_riders'], marker='s', label='Public Transport Buses')
ax.plot(pt2['year_month'], pt2['lusail_tram_riders'],         marker='^', label='Lusail Tram')
ax.set_title('Doha public transit monthly ridership (data.gov.qa, 2024-06 to 2026-01)')
ax.set_xlabel('Year-Month'); ax.set_ylabel('Riders / month')
ax.legend(); ax.grid(alpha=0.3)
ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f'{int(x/1e6)}M' if x >= 1e6 else f'{int(x/1e3)}K'))
plt.xticks(rotation=70)
plt.savefig('data/analysis/plot_E_public_transit.png')
plt.close()

print('\nPlots saved to data/analysis/')
for p in sorted(os.listdir('data/analysis')):
    if p.endswith('.png'):
        print(f'  data/analysis/{p}  ({os.path.getsize(f"data/analysis/{p}"):,} bytes)')
