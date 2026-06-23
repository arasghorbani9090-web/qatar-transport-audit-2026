"""Build Qatar population yearly CSV — PSA (primary) + World Bank (cross-check)."""
import csv, json, requests

RETRIEVED = "2026-05-12"

# --- PSA data extracted from Wayback PDFs ---
# 2010-2021: mid-year estimates (from pop_2021_annual.pdf TABLE 5, pages 4-5)
# 2022-2023: end-of-December (from quarterly Q4 bulletins, page 8)
# 2024: end-of-March (only Q1 2024 archived on Wayback)
PSA = {
    2010: {'males': 1_296_110, 'females': 418_988, 'total': 1_715_098,
           'period': 'mid-year estimate (1 July 2010)',
           'note': 'Census 2010 separately reported as 1,699,435 (M=1,284,739, F=414,696).',
           'snap_ts': '20230325143558',
           'src_path': '2021/Population_social_1_2021_AE.pdf'},
    2011: {'males': 1_288_590, 'females': 444_127, 'total': 1_732_717,
           'period': 'mid-year estimate',
           'snap_ts': '20230325143558', 'src_path': '2021/Population_social_1_2021_AE.pdf'},
    2012: {'males': 1_355_199, 'females': 477_704, 'total': 1_832_903,
           'period': 'mid-year estimate',
           'snap_ts': '20230325143558', 'src_path': '2021/Population_social_1_2021_AE.pdf'},
    2013: {'males': 1_477_632, 'females': 526_068, 'total': 2_003_700,
           'period': 'mid-year estimate',
           'snap_ts': '20230325143558', 'src_path': '2021/Population_social_1_2021_AE.pdf'},
    2014: {'males': 1_652_037, 'females': 564_143, 'total': 2_216_180,
           'period': 'mid-year estimate',
           'snap_ts': '20230325143558', 'src_path': '2021/Population_social_1_2021_AE.pdf'},
    2015: {'males': 1_840_643, 'females': 597_147, 'total': 2_437_790,
           'period': 'mid-year estimate',
           'note': 'Simplified Census April 2015 separately reported as 2,404,776 (M=1,816,981, F=587,795).',
           'snap_ts': '20230325143558', 'src_path': '2021/Population_social_1_2021_AE.pdf'},
    2016: {'males': 1_975_536, 'females': 642_098, 'total': 2_617_634,
           'period': 'mid-year estimate',
           'snap_ts': '20230325143558', 'src_path': '2021/Population_social_1_2021_AE.pdf'},
    2017: {'males': 2_046_047, 'females': 678_559, 'total': 2_724_606,
           'period': 'mid-year estimate',
           'snap_ts': '20230325143558', 'src_path': '2021/Population_social_1_2021_AE.pdf'},
    2018: {'males': 2_048_206, 'females': 711_964, 'total': 2_760_170,
           'period': 'mid-year estimate',
           'snap_ts': '20230325143558', 'src_path': '2021/Population_social_1_2021_AE.pdf'},
    2019: {'males': 2_064_276, 'females': 734_926, 'total': 2_799_202,
           'period': 'mid-year estimate',
           'snap_ts': '20230325143558', 'src_path': '2021/Population_social_1_2021_AE.pdf'},
    2020: {'males': 2_025_902, 'females': 807_777, 'total': 2_833_679,
           'period': 'mid-year estimate',
           'note': 'General Census 2020 separately reported as 2,846,118 (M=2,034,485, F=811,633).',
           'snap_ts': '20230325143558', 'src_path': '2021/Population_social_1_2021_AE.pdf'},
    2021: {'males': 1_970_649, 'females': 777_513, 'total': 2_748_162,
           'period': 'mid-year estimate',
           'snap_ts': '20230325143558', 'src_path': '2021/Population_social_1_2021_AE.pdf'},
    2022: {'males': 2_101_283, 'females': 807_851, 'total': 2_909_134,
           'period': 'end-of-December 2022 (de-facto, persons within country at month end)',
           'note': 'PSA discontinued mid-year estimates after 2021. Value is end-of-month, not mid-year - NOT directly comparable to earlier rows.',
           'snap_ts': '20230325143558', 'src_path': '2022/Population_Social_Statistics_Q4_2022_AE.pdf'},
    2023: {'males': 2_165_015, 'females': 800_937, 'total': 2_965_952,
           'period': 'end-of-December 2023 (de-facto, persons within country at month end)',
           'note': 'PSA discontinued mid-year estimates after 2021. Value is end-of-month, not mid-year - NOT directly comparable to earlier rows.',
           'snap_ts': '20240616171054', 'src_path': '2023/Population_Social_Statistics_Q4_2023_AE.pdf'},
    2024: {'males': 2_212_468, 'females': 907_121, 'total': 3_119_589,
           'period': 'end-of-March 2024 (de-facto, persons within country at month end). Q2/Q3/Q4 2024 not archived on Wayback as of retrieval.',
           'note': 'Only Q1 2024 bulletin available on Wayback. Value is end-of-March, not mid-year or end-of-year.',
           'snap_ts': '20240808232341', 'src_path': '2024/Population_Social_Statistics_Q1_2024_AE.pdf'},
    2025: None,  # No PSA data archived for 2025
}

# --- World Bank API (SP.POP.TOTL, SP.POP.TOTL.MA.IN, SP.POP.TOTL.FE.IN) ---
def fetch_wb(indicator):
    url = f'https://api.worldbank.org/v2/country/QAT/indicator/{indicator}?format=json&date=2010:2025&per_page=50'
    r = requests.get(url, timeout=60)
    out = {}
    for row in r.json()[1]:
        out[int(row['date'])] = row['value']
    return out, url

wb_total, wb_total_url = fetch_wb('SP.POP.TOTL')
wb_male,  wb_male_url  = fetch_wb('SP.POP.TOTL.MA.IN')
wb_female, wb_female_url = fetch_wb('SP.POP.TOTL.FE.IN')

FIELDS = [
    'year',
    'total_population',
    'male_population',
    'female_population',
    'qatari_nationals',
    'non_qatari',
    'population_growth_pct_yoy',
    'psa_period_reference',
    'psa_source_url',
    'psa_source_pdf',
    'wb_total_population',
    'wb_male_population',
    'wb_female_population',
    'wb_source_url',
    'psa_vs_wb_total_diff_pct',
    'retrieved_date',
    'notes',
]

rows = []
prev_total = None
for y in range(2010, 2026):
    row = {f: '' for f in FIELDS}
    row['year'] = y
    row['retrieved_date'] = RETRIEVED

    psa = PSA.get(y)
    if psa is not None:
        row['total_population'] = psa['total']
        row['male_population'] = psa['males']
        row['female_population'] = psa['females']
        row['psa_period_reference'] = psa['period']
        wayback = f"https://web.archive.org/web/{psa['snap_ts']}/https://www.psa.gov.qa/en/statistics/Statistical%20Releases/Population/Population/{psa['src_path']}"
        row['psa_source_url'] = wayback
        row['psa_source_pdf'] = psa['src_path']

    # World Bank
    wbt = wb_total.get(y)
    if wbt is not None:
        row['wb_total_population'] = wbt
        row['wb_source_url'] = f'https://api.worldbank.org/v2/country/QAT/indicator/SP.POP.TOTL?format=json&date={y}'
    if wb_male.get(y) is not None:
        row['wb_male_population'] = wb_male[y]
    if wb_female.get(y) is not None:
        row['wb_female_population'] = wb_female[y]

    # PSA vs WB %
    if psa is not None and wbt is not None:
        diff = (psa['total'] - wbt) / wbt * 100
        row['psa_vs_wb_total_diff_pct'] = f'{diff:+.2f}%'

    # YoY growth — only between comparable periods (mid-year vs mid-year, etc.)
    if psa is not None and prev_total is not None:
        growth = (psa['total'] - prev_total) / prev_total * 100
        row['population_growth_pct_yoy'] = f'{growth:+.2f}%'
    if psa is not None:
        prev_total = psa['total']

    # Notes
    bits = []
    if psa is None:
        bits.append('PSA: no quarterly/annual population bulletin for 2025 archived on Wayback at retrieval time.')
    else:
        if psa.get('note'):
            bits.append(psa['note'])
        bits.append('PSA does NOT publish Qatari/non-Qatari breakdown in these public statistical releases (omitted by methodology).')
    if wbt is None:
        bits.append('World Bank: 2025 value is null (not yet released).')
    row['notes'] = ' | '.join(bits)

    rows.append(row)

# Write
out_path = 'data/raw/qatar_population_yearly.csv'
with open(out_path, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=FIELDS)
    w.writeheader()
    for r in rows: w.writerow(r)

print(f'Wrote {out_path}\n')
print('=== CSV CONTENTS ===')
with open(out_path, encoding='utf-8') as f:
    print(f.read())
