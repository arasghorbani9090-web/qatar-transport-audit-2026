import requests, json, csv, time

RETRIEVED = "2026-05-12"
BASE = 'https://comtradeapi.un.org/public/v1/preview/C/A/HS'
QUERY_TPL = '{base}?reporterCode=634&period={y}&partnerCode=0&flowCode=M&cmdCode=8703'

raw = {}
for y in range(2010, 2026):
    url = QUERY_TPL.format(base=BASE, y=y)
    r = requests.get(url, timeout=60)
    raw[y] = {'url': url, 'status': r.status_code, 'body': r.text}
    print(f'{y}: HTTP {r.status_code}, len={len(r.text)}')
    time.sleep(0.4)

FIELDS = [
    'year',
    'vehicles_imported_count',
    'vehicles_imported_value_usd',
    'vehicles_imported_value_qar',
    'source_url',
    'source_name',
    'retrieved_date',
    'notes',
]

QAR_USD_PEG = 3.64  # Qatar Riyal pegged to USD at 3.64 since 2001 (Qatar Central Bank).

rows = []
for y in range(2010, 2026):
    body = raw[y]['body']
    url = raw[y]['url']
    try:
        data = json.loads(body)
    except Exception:
        data = {'count': 0, 'data': []}
    row = {f: '' for f in FIELDS}
    row['year'] = y
    row['source_url'] = url
    row['retrieved_date'] = RETRIEVED
    if data.get('count', 0) == 0:
        row['source_name'] = 'UN Comtrade (no data)'
        row['notes'] = 'not_available_from_comtrade - count=0 in HS/H4-H6 for reporter=634 (Qatar), partner=0 (World), flow=M, cmd=8703.'
    else:
        d = data['data'][0]
        row['source_name'] = 'UN Comtrade'
        qty = d.get('qty', 0)
        val = d.get('primaryValue')
        cls = d.get('classificationCode')
        is_reported = d.get('isReported')
        is_aggregate = d.get('isAggregate')
        is_qty_est = d.get('isQtyEstimated')
        net_wgt = d.get('netWgt')
        # Quantity: only fill if non-zero
        if qty and qty > 0:
            row['vehicles_imported_count'] = qty
        if val is not None:
            row['vehicles_imported_value_usd'] = val
            row['vehicles_imported_value_qar'] = round(val * QAR_USD_PEG, 2)
        note_bits = []
        note_bits.append(f'HS classification: {cls}')
        note_bits.append(f'isReported={is_reported}')
        note_bits.append(f'isAggregate={is_aggregate} (True = UN aggregated from partner exports, not Qatar customs)')
        note_bits.append(f'isQtyEstimated={is_qty_est}')
        note_bits.append(f'netWgt={net_wgt} kg')
        if not qty or qty == 0:
            note_bits.append('qty=0; vehicle count not reported, only value/weight.')
        note_bits.append('QAR computed from USD using the QCB peg 1 USD = 3.64 QAR (in place since 2001).')
        row['notes'] = '; '.join(note_bits)
    rows.append(row)

out_path = 'data/raw/qatar_vehicle_imports_yearly.csv'
with open(out_path, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=FIELDS)
    w.writeheader()
    for row in rows:
        w.writerow(row)
print(f'\nWrote {out_path}')
print('\n=== CSV CONTENTS ===')
with open(out_path, encoding='utf-8') as f:
    print(f.read())
