import sys, io, json, glob, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

for fname in sorted(glob.glob('datagov_dumps/*.json')):
    with open(fname, encoding='utf-8') as f:
        data = json.load(f)
    recs = data.get('records', [])
    if not recs:
        continue
    name = os.path.basename(fname).replace('.json', '')
    fields0 = recs[0]['fields']
    # find year-like field
    year_key = None
    for k in fields0:
        if 'year' in k.lower():
            year_key = k
            break
    years = set()
    if year_key:
        for r in recs:
            v = r['fields'].get(year_key)
            if v is not None:
                try:
                    years.add(int(str(v)[:4]))
                except Exception:
                    pass
    print(f'>> {name}')
    print(f'   records={len(recs)}  fields={list(fields0.keys())[:12]}')
    if years:
        print(f'   years={sorted(years)}')
    print(f'   sample: {recs[0]["fields"]}')
    print()
