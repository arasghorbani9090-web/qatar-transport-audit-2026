"""Aggregate monthly QMS vehicle data to yearly totals and estimate fleet stock."""
import csv

# Read monthly CSV
rows = []
with open('data/raw/qatar_monthly_vehicle_registrations.csv', encoding='utf-8') as f:
    for r in csv.DictReader(f):
        # convert numeric cols
        def n(k):
            v = r.get(k, '')
            return int(v) if v not in ('', None) else 0
        rows.append({
            'year': int(r['year']),
            'month': int(r['month']),
            'new_total':       n('newveh_total'),
            'cancel':          n('clr_cancel'),
            'export':          n('clr_export'),
            'lost_damaged':    n('clr_lost_damaged'),
            'modify':          n('clr_modify'),
            'transfer':        n('clr_transfer_ownership'),
            'renewal':         n('clr_renewal'),
            're_register':     n('clr_re_register'),
        })

# Aggregate
yearly = {}
for r in rows:
    y = r['year']
    if y not in yearly:
        yearly[y] = {'months_observed':0, 'new':0, 'retired':0, 'cancel':0, 'export':0, 'lost_damaged':0,
                     'transfer':0, 'renewal':0, 're_register':0, 'modify':0}
    d = yearly[y]
    d['months_observed'] += 1
    d['new']          += r['new_total']
    d['cancel']       += r['cancel']
    d['export']       += r['export']
    d['lost_damaged'] += r['lost_damaged']
    d['transfer']     += r['transfer']
    d['renewal']      += r['renewal']
    d['re_register']  += r['re_register']
    d['modify']       += r['modify']
    d['retired']      += r['cancel'] + r['export'] + r['lost_damaged']

# Baseline fleet from data.gov.qa: 1,832,773 at end of 2022 (year-end stock)
BASELINE_2022_END = 1_832_773

# Build CSV
FIELDS = [
    'year',
    'months_observed_of_12',
    'new_vehicles_total_yearly_sum',
    'cancelled_total',
    'exported_total',
    'lost_damaged_total',
    'retired_vehicles_yearly_sum',
    'net_change_estimated',
    'estimated_fleet_stock_end_year',
    'source_methodology_note',
    'retrieved_date',
]

stock = BASELINE_2022_END  # start of 2023 = end of 2022
out_rows = []
for y in sorted(yearly.keys()):
    d = yearly[y]
    new = d['new']
    retired = d['retired']
    net = new - retired
    # If full year (12 months) confidence is higher; if partial, label note clearly
    if d['months_observed'] == 12:
        stock_end = stock + net
        method_note = (f'FLOW-based estimate. Baseline {BASELINE_2022_END:,} (end-2022, data.gov.qa). '
                       f'Net change = new ({new:,}) - retired ({retired:,}). '
                       f'12/12 months observed. NOT a measured stock — true value requires census.')
        stock_used = stock_end
        stock = stock_end
    else:
        m = d['months_observed']
        # Don't extrapolate — show as partial-year only
        stock_used = ''
        method_note = (f'PARTIAL YEAR ({m}/12 months observed). '
                       f'New registered = {new:,}, retired = {retired:,} (sum of '
                       f'cancel+export+lost/damaged). '
                       f'No fleet-stock estimate for partial year; would over-/under-state. '
                       f'For 2024 full-year estimate, would need months 7-12.')
    out_rows.append({
        'year': y,
        'months_observed_of_12': d['months_observed'],
        'new_vehicles_total_yearly_sum': new,
        'cancelled_total':   d['cancel'],
        'exported_total':    d['export'],
        'lost_damaged_total': d['lost_damaged'],
        'retired_vehicles_yearly_sum': retired,
        'net_change_estimated': net,
        'estimated_fleet_stock_end_year': stock_used,
        'source_methodology_note': method_note,
        'retrieved_date': '2026-05-12',
    })

# Add the 2022 anchor row for context
anchor = {
    'year': 2022,
    'months_observed_of_12': '(measured stock, not summed flows)',
    'new_vehicles_total_yearly_sum': '',
    'cancelled_total': '',
    'exported_total': '',
    'lost_damaged_total': '',
    'retired_vehicles_yearly_sum': '',
    'net_change_estimated': '',
    'estimated_fleet_stock_end_year': BASELINE_2022_END,
    'source_methodology_note': 'Baseline anchor: total_registered_vehicles end-2022 from data.gov.qa registrations dataset.',
    'retrieved_date': '2026-05-12',
}
out_rows = [anchor] + out_rows

out_path = 'data/raw/qatar_yearly_vehicle_flow_2023_2025.csv'
with open(out_path, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=FIELDS)
    w.writeheader()
    w.writerows(out_rows)
print(f'Wrote {out_path}')
print()
print('=== Yearly summary ===')
for r in out_rows:
    print(f'  {r["year"]} ({r["months_observed_of_12"]}): new={r["new_vehicles_total_yearly_sum"]} retired={r["retired_vehicles_yearly_sum"]} net={r["net_change_estimated"]} stock_est={r["estimated_fleet_stock_end_year"]}')
