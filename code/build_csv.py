import requests, re, json, csv, html

SNAPSHOTS = {
    2022: ('20230403200453', 'https://www.tomtom.com/traffic-index/ranking/', '2022_v1'),
    2023: ('20240301122434', 'https://www.tomtom.com/traffic-index/ranking/', '2023_v1'),
    2024: ('20250108112406', 'https://www.tomtom.com/traffic-index/ranking/', '2024_v2'),
    2025: ('20260201000149', 'https://www.tomtom.com/traffic-index/ranking/', '2025_v3'),
}
NOT_TRACKED_SOURCE = "Verified absent from TomTom data.json snapshots 2017-2019 and ranking pages 2019-2023"
RETRIEVED = "2026-05-12"


def fetch_blocks(ts, url):
    full = f'https://web.archive.org/web/{ts}id_/{url}'
    r = requests.get(full, timeout=120)
    t = html.unescape(r.text)
    blocks = []
    for m in re.finditer(r'"name":(?:\[0,)?"Doha"', t):
        s = m.start()
        i = s
        while i > 0 and t[i] != '{':
            i -= 1
        start = i
        depth = 0
        j = start
        while j < len(t):
            if t[j] == '{':
                depth += 1
            elif t[j] == '}':
                depth -= 1
                if depth == 0:
                    break
            j += 1
        blk = t[start:j+1]
        if any(k in blk for k in ('"rank"', '"cRank"', '"timePerKmS"', '"c":')):
            blocks.append(blk)
    return blocks


def parse(blk):
    cleaned = re.sub(r'\[0,([^\]]+)\]', r'\1', blk)
    is_astro = ('[0,' in blk)
    candidates = (cleaned, blk) if is_astro else (blk, cleaned)
    for cand in candidates:
        try:
            return json.loads(cand)
        except Exception:
            pass
    out = {}
    for m in re.finditer(r'"([a-zA-Z][a-zA-Z0-9_]*)":\[0,([^\]]+?)\]', blk):
        k = m.group(1)
        v = m.group(2).strip()
        if v.startswith('"') and v.endswith('"'):
            out[k] = v[1:-1]
        else:
            try:
                out[k] = float(v) if '.' in v else int(v)
            except Exception:
                out[k] = v
    return out


def get_speed(entry):
    if 'allDays' in entry and isinstance(entry['allDays'], dict):
        return entry['allDays'].get('avgSpeedKmh') or entry['allDays'].get('v')
    return entry.get('v')


year_data = {}
for year, (ts, url, schema) in SNAPSHOTS.items():
    blocks = fetch_blocks(ts, url)
    parsed = [parse(b) for b in blocks]
    parsed = [p for p in parsed if p]
    uniq = []
    seen = set()
    for p in parsed:
        key = (p.get('rank'), p.get('cRank'), get_speed(p), p.get('timePerKmS') or p.get('t'))
        if key not in seen:
            seen.add(key)
            uniq.append(p)
    uniq.sort(key=lambda x: (get_speed(x) or 0))
    city = uniq[0] if len(uniq) >= 1 else None
    metro = uniq[1] if len(uniq) >= 2 else None
    year_data[year] = {'ts': ts, 'url': url, 'schema': schema, 'city': city, 'metro': metro}
    print(f'\n=== Year {year} (snapshot {ts}, schema {schema}) ===')
    print(f'  CITY entry  : {json.dumps(city)}')
    print(f'  METRO entry : {json.dumps(metro)}')


def get(entry, *paths):
    if entry is None:
        return ''
    for path in paths:
        cur = entry
        ok = True
        for key in path.split('.'):
            if isinstance(cur, dict) and key in cur:
                cur = cur[key]
            else:
                ok = False
                break
        if ok and cur not in (None, ''):
            return cur
    return ''


FIELDS = [
    'year', 'data_status', 'schema_version', 'traffic_year_in_data',
    'snapshot_date', 'source_url', 'retrieved_date',
    'city_rank', 'metro_rank',
    'city_rank_congestion', 'metro_rank_congestion',
    'city_congestion_pct', 'metro_congestion_pct',
    'city_avg_speed_kmh', 'metro_avg_speed_kmh',
    'city_time_per_km_s', 'metro_time_per_km_s',
    'city_am_peak_speed_kmh', 'metro_am_peak_speed_kmh',
    'city_pm_peak_speed_kmh', 'metro_pm_peak_speed_kmh',
    'city_am_peak_congestion_pct', 'metro_am_peak_congestion_pct',
    'city_pm_peak_congestion_pct', 'metro_pm_peak_congestion_pct',
    'city_time_in_rush_hour_per_year_h', 'metro_time_in_rush_hour_per_year_h',
    'city_time_lost_rush_h', 'metro_time_lost_rush_h',
    'city_highway_km_ratio', 'metro_highway_km_ratio',
    'notes',
]

NOTES = {
    2022: 'congestion % missing in schema 2022_v1; only speeds and timePerKmS reported.',
    2023: 'congestionLevel uses pre-2024 scale; NOT directly comparable to c in 2024_v2/2025_v3.',
    2024: 'c uses new scale; rankCongestion is a separate global ranking from rank (time-based). time_lost_rush from peakSummary.timeLost (hours/year).',
    2025: 'd15 = delay seconds per 15 km; no per-peak speed/congestion breakdown in schema 2025_v3. time_lost_rush from tLostRush (hours/year).',
}

rows = []
for y in range(2015, 2022):
    row = {f: '' for f in FIELDS}
    row['year'] = y
    row['data_status'] = 'not_tracked_by_tomtom'
    row['schema_version'] = 'none'
    row['source_url'] = NOT_TRACKED_SOURCE
    row['retrieved_date'] = RETRIEVED
    row['notes'] = 'Doha not present in TomTom Traffic Index for this year.'
    rows.append(row)

for y in (2022, 2023, 2024, 2025):
    d = year_data[y]
    c, m = d['city'], d['metro']
    ts = d['ts']
    src = f"https://web.archive.org/web/{ts}/{d['url']}"
    snap_date = f"{ts[0:4]}-{ts[4:6]}-{ts[6:8]}"
    row = {f: '' for f in FIELDS}
    row['year'] = y
    row['data_status'] = 'covered'
    row['schema_version'] = d['schema']
    row['traffic_year_in_data'] = get(c, 'year') or get(m, 'year') or y
    row['snapshot_date'] = snap_date
    row['source_url'] = src
    row['retrieved_date'] = RETRIEVED
    row['city_rank'] = get(c, 'rank', 'cRank')
    row['metro_rank'] = get(m, 'rank', 'cRank')
    row['city_rank_congestion'] = get(c, 'rankCongestion')
    row['metro_rank_congestion'] = get(m, 'rankCongestion')
    row['city_congestion_pct'] = get(c, 'allDays.c', 'c', 'allDays.congestionLevel')
    row['metro_congestion_pct'] = get(m, 'allDays.c', 'c', 'allDays.congestionLevel')
    row['city_avg_speed_kmh'] = get(c, 'allDays.avgSpeedKmh', 'allDays.v', 'v')
    row['metro_avg_speed_kmh'] = get(m, 'allDays.avgSpeedKmh', 'allDays.v', 'v')
    row['city_time_per_km_s'] = get(c, 'allDays.timePerKmS', 'timePerKmS', 'allDays.t')
    row['metro_time_per_km_s'] = get(m, 'allDays.timePerKmS', 'timePerKmS', 'allDays.t')
    row['city_am_peak_speed_kmh'] = get(c, 'amPeak.avgSpeedKmh')
    row['metro_am_peak_speed_kmh'] = get(m, 'amPeak.avgSpeedKmh')
    row['city_pm_peak_speed_kmh'] = get(c, 'pmPeak.avgSpeedKmh')
    row['metro_pm_peak_speed_kmh'] = get(m, 'pmPeak.avgSpeedKmh')
    row['city_am_peak_congestion_pct'] = get(c, 'amPeak.congestionLevel')
    row['metro_am_peak_congestion_pct'] = get(m, 'amPeak.congestionLevel')
    row['city_pm_peak_congestion_pct'] = get(c, 'pmPeak.congestionLevel')
    row['metro_pm_peak_congestion_pct'] = get(m, 'pmPeak.congestionLevel')
    row['city_time_in_rush_hour_per_year_h'] = get(c, 'Time_in_rush_hour_per_year')
    row['metro_time_in_rush_hour_per_year_h'] = get(m, 'Time_in_rush_hour_per_year')
    row['city_time_lost_rush_h'] = get(c, 'tLostRush', 'peakSummary.timeLost')
    row['metro_time_lost_rush_h'] = get(m, 'tLostRush', 'peakSummary.timeLost')
    row['city_highway_km_ratio'] = get(c, 'highwayKmRatio')
    row['metro_highway_km_ratio'] = get(m, 'highwayKmRatio')
    row['notes'] = NOTES[y]
    rows.append(row)

out_path = 'data/raw/tomtom_doha_yearly.csv'
with open(out_path, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=FIELDS)
    w.writeheader()
    for row in rows:
        w.writerow(row)
print(f'\nWrote {out_path}')
print('\n=== CSV CONTENTS ===')
with open(out_path, encoding='utf-8') as f:
    print(f.read())
