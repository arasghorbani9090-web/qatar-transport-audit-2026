"""Build merged Qatar vehicle imports CSV: Comtrade + PSA cross-check columns."""
import csv, json, requests, time

RETRIEVED = "2026-05-12"
QAR_USD_PEG = 3.64

# --- Comtrade data (same as before) ---
COMTRADE_TPL = 'https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=634&period={y}&partnerCode=0&flowCode=M&cmdCode=8703'

comtrade = {}
for y in range(2010, 2026):
    url = COMTRADE_TPL.format(y=y)
    r = requests.get(url, timeout=60)
    comtrade[y] = {'url': url, 'body': r.text, 'data': None}
    try:
        j = json.loads(r.text)
        if j.get('count', 0) >= 1:
            comtrade[y]['data'] = j['data'][0]
    except Exception:
        pass
    time.sleep(0.3)

# --- PSA data (extracted from PDFs) ---
# These numbers come from running extract_psa_8703.py
PSA_DATA = {
    2019: {
        'period': 'annual',
        'weight_kg': 53_831_021,
        'value_qar': 3_780_295_239,
        'entries': 33,
        'source_url': 'https://web.archive.org/web/20201013235013/https://www.psa.gov.qa/en/statistics/Statistical%20Releases/Economic/ForeignTrade/2019/Foreign_Merchandise_Trade_Statistics_2019.pdf',
        'source_pages': 'pages 266-269 (Table 6 - Imports Classified by Commodity, HS8 codes 87031000 - 87039000)',
        'source_name': 'PSA Annual Bulletin of Foreign Merchandise Trade Statistics 2019',
        'notes': 'Full-year sum of 33 HS8 sub-codes under 8703 from PSA annual yearbook.',
    },
    # Partial 2020 data — only H1 (Q1 + Q2) is available with HS8 detail; Q3/Q4 only published as press releases.
    2020: {
        'period': 'partial (Q1 + Q2 only; Jan-Jun)',
        'weight_kg': 16_606_406 + 8_725_096,
        'value_qar': 983_199_389 + 577_573_272,
        'entries': 24,  # both quarters had 24 sub-codes each
        'source_url': 'https://web.archive.org/web/20201014034835/https://www.psa.gov.qa/en/statistics/Statistical%20Releases/Economic/ForeignTrade/2020/Q1/FT_Q1_2020_AE.pdf + https://web.archive.org/web/20201014045819/https://www.psa.gov.qa/en/statistics/Statistical%20Releases/Economic/ForeignTrade/2020/Q2/FT_Q2_2020_AE.pdf',
        'source_pages': 'Q1 pdf pages ~223-224, Q2 pdf pages ~ similar (Table 6 - Imports Classified by Commodity)',
        'source_name': 'PSA Quarterly Bulletin Q1 2020 + Q2 2020',
        'notes': 'PARTIAL YEAR (Jan-Jun 2020 only). Q3/Q4 2020 published only as press releases without HS8 detail.',
    },
}

FIELDS = [
    'year',
    # Comtrade columns
    'comtrade_vehicles_imported_count',
    'comtrade_value_usd',
    'comtrade_value_qar',
    'comtrade_net_wgt_kg',
    'comtrade_is_reported',
    'comtrade_is_aggregate',
    'comtrade_classification',
    'comtrade_source_url',
    # PSA columns
    'psa_vehicles_imported',
    'psa_value_qar',
    'psa_value_usd',
    'psa_weight_kg',
    'psa_period_covered',
    'psa_source_url',
    'psa_source_pages',
    'psa_source_name',
    # Comparison
    'comtrade_vs_psa_value_pct_diff',
    'retrieved_date',
    'notes',
]

rows = []
for y in range(2010, 2026):
    row = {f: '' for f in FIELDS}
    row['year'] = y
    row['retrieved_date'] = RETRIEVED

    # --- Comtrade fields ---
    ct = comtrade[y]
    row['comtrade_source_url'] = ct['url']
    d = ct.get('data')
    if d is None:
        row['comtrade_value_usd'] = ''
        comtrade_notes = 'Comtrade: no data (count=0 for reporter 634 / partner 0 / flow M / cmd 8703).'
    else:
        qty = d.get('qty', 0)
        if qty and qty > 0:
            row['comtrade_vehicles_imported_count'] = qty
        if d.get('primaryValue') is not None:
            row['comtrade_value_usd'] = d['primaryValue']
            row['comtrade_value_qar'] = round(d['primaryValue'] * QAR_USD_PEG, 2)
        row['comtrade_net_wgt_kg'] = d.get('netWgt', '')
        row['comtrade_is_reported'] = d.get('isReported', '')
        row['comtrade_is_aggregate'] = d.get('isAggregate', '')
        row['comtrade_classification'] = d.get('classificationCode', '')
        comtrade_notes = ''

    # --- PSA fields ---
    psa = PSA_DATA.get(y)
    if psa:
        row['psa_vehicles_imported'] = ''  # PSA HS-level tables do not publish unit counts (only weight + value).
        row['psa_value_qar'] = psa['value_qar']
        row['psa_value_usd'] = round(psa['value_qar'] / QAR_USD_PEG, 2)
        row['psa_weight_kg'] = psa['weight_kg']
        row['psa_period_covered'] = psa['period']
        row['psa_source_url'] = psa['source_url']
        row['psa_source_pages'] = psa['source_pages']
        row['psa_source_name'] = psa['source_name']
        psa_notes = psa['notes']
        # comparison only valid if PSA period is annual
        if psa['period'] == 'annual' and d and d.get('primaryValue'):
            psa_usd = psa['value_qar'] / QAR_USD_PEG
            ct_usd = d['primaryValue']
            pct = (ct_usd - psa_usd) / psa_usd * 100
            row['comtrade_vs_psa_value_pct_diff'] = f'{pct:+.2f}%'
    else:
        row['psa_source_url'] = 'No PSA HS8703-detailed annual data found on Wayback for this year.'
        psa_notes = 'PSA: no archived PDF found with HS8703-level annual detail. PSA published the comprehensive annual yearbook only for 2019; for other years, only quarterly bulletins (subset of months) and SITC-section press releases (too aggregated to isolate 8703) survived on Wayback.'

    parts = [n for n in (comtrade_notes, psa_notes) if n]
    row['notes'] = ' | '.join(parts) if parts else ''
    rows.append(row)

# Write CSV
out_path = 'data/raw/qatar_vehicle_imports_yearly_with_psa.csv'
with open(out_path, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=FIELDS)
    w.writeheader()
    for r in rows:
        w.writerow(r)
print(f'Wrote {out_path}\n')
print('=== CSV CONTENTS ===')
with open(out_path, encoding='utf-8') as f:
    print(f.read())
