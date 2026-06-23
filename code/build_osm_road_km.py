"""Calculate Qatar road network km from OSM historical graphs (Doha bbox).

Output: data/raw/qatar_road_km_osm.csv with one row per year (2015-2026).

Methodology:
- Load each .graphml (Overpass historical snapshot, June 15 of each year)
- Sum 'length' attribute (meters) over all edges
- Filter by 'highway' tag for road class breakdown
- Handle both string and list-of-strings highway values
- Report BOTH directed total (user spec) and undirected total (fair PSA comparison)
"""
import sys, io, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

import csv, json
import osmnx as ox
import networkx as nx

GRAPHS_DIR = "C:/trafic-project/data/historical_library/graphs"
YEARS = list(range(2015, 2027))
RETRIEVED = "2026-05-12"

CLASSES = {
    'motorway':   ['motorway', 'motorway_link'],
    'trunk':      ['trunk', 'trunk_link'],
    'primary':    ['primary', 'primary_link'],
    'secondary':  ['secondary', 'secondary_link'],
    'tertiary':   ['tertiary', 'tertiary_link'],
    'residential': ['residential'],
}


def matches_class(hwy_value, class_list):
    """Return True if edge's highway tag matches any value in class_list.
    Handles both string and list-of-strings."""
    if hwy_value is None:
        return False
    if isinstance(hwy_value, list):
        return any(x in class_list for x in hwy_value)
    return hwy_value in class_list


def analyse(year):
    fp = f"{GRAPHS_DIR}/doha_{year}.graphml"
    meta_fp = f"{GRAPHS_DIR}/doha_{year}.meta.json"
    G = ox.load_graphml(fp)
    with open(meta_fp, encoding='utf-8') as f:
        meta = json.load(f)

    n_nodes = G.number_of_nodes()
    n_edges_directed = G.number_of_edges()

    # Directed sum (each edge as stored)
    total_m_directed = 0.0
    class_m_directed = {c: 0.0 for c in CLASSES}
    for u, v, k, d in G.edges(keys=True, data=True):
        L = d.get('length')
        if L is None:
            continue
        L = float(L)
        total_m_directed += L
        h = d.get('highway')
        for cname, clist in CLASSES.items():
            if matches_class(h, clist):
                class_m_directed[cname] += L

    # Undirected sum (collapse parallel reverse edges — fair PSA comparison)
    Gu = ox.convert.to_undirected(G)
    n_edges_undirected = Gu.number_of_edges()
    total_m_undirected = 0.0
    class_m_undirected = {c: 0.0 for c in CLASSES}
    for u, v, k, d in Gu.edges(keys=True, data=True):
        L = d.get('length')
        if L is None: continue
        L = float(L)
        total_m_undirected += L
        h = d.get('highway')
        for cname, clist in CLASSES.items():
            if matches_class(h, clist):
                class_m_undirected[cname] += L

    return {
        'year': year,
        'snapshot_date': meta.get('snapshot_iso'),
        'bbox_lonlat_wgs84': meta.get('bbox_lonlat_wgs84'),
        'node_count': n_nodes,
        'edge_count_directed': n_edges_directed,
        'edge_count_undirected': n_edges_undirected,
        'total_length_km_all_directed':   round(total_m_directed   / 1000, 1),
        'total_length_km_all_undirected': round(total_m_undirected / 1000, 1),
        'length_km_motorway_directed':   round(class_m_directed['motorway']   / 1000, 1),
        'length_km_motorway_undirected': round(class_m_undirected['motorway'] / 1000, 1),
        'length_km_trunk_directed':      round(class_m_directed['trunk']      / 1000, 1),
        'length_km_trunk_undirected':    round(class_m_undirected['trunk']    / 1000, 1),
        'length_km_primary_directed':    round(class_m_directed['primary']    / 1000, 1),
        'length_km_primary_undirected':  round(class_m_undirected['primary']  / 1000, 1),
        'length_km_secondary_directed':  round(class_m_directed['secondary']  / 1000, 1),
        'length_km_secondary_undirected':round(class_m_undirected['secondary']/ 1000, 1),
        'length_km_tertiary_directed':   round(class_m_directed['tertiary']   / 1000, 1),
        'length_km_tertiary_undirected': round(class_m_undirected['tertiary'] / 1000, 1),
        'length_km_residential_directed':round(class_m_directed['residential']/ 1000, 1),
        'length_km_residential_undirected': round(class_m_undirected['residential']/ 1000, 1),
        'length_km_classified_directed':   round(sum(class_m_directed[c]   for c in ('motorway','trunk','primary','secondary')) / 1000, 1),
        'length_km_classified_undirected': round(sum(class_m_undirected[c] for c in ('motorway','trunk','primary','secondary')) / 1000, 1),
    }


# Collect highway-tag distribution across all years for documentation
all_highway_tags = {}

results = []
for y in YEARS:
    print(f'>> analysing {y} ...', flush=True)
    r = analyse(y)
    results.append(r)
    print(f'   nodes={r["node_count"]:,}  '
          f'directed_edges={r["edge_count_directed"]:,}  '
          f'undirected_edges={r["edge_count_undirected"]:,}  '
          f'total_km_directed={r["total_length_km_all_directed"]:,.1f}  '
          f'total_km_undirected={r["total_length_km_all_undirected"]:,.1f}')

# Confidence assessment based on YoY edge_count delta
edge_counts = [r['edge_count_undirected'] for r in results]
for i, r in enumerate(results):
    if i == 0:
        delta = 0
    else:
        prev = edge_counts[i-1]
        delta = (edge_counts[i] - prev) / prev * 100
    # Confidence: any backwards jump or massive jump = low; modest growth = high
    if delta < -1 or delta > 30:
        conf = 'low'
    elif abs(delta) < 0.5:
        conf = 'medium (suspiciously little change)'
    else:
        conf = 'high'
    r['yoy_edge_count_change_pct'] = round(delta, 2)
    r['confidence'] = conf
    r['retrieved_date'] = RETRIEVED
    r['notes'] = (
        'OSM Doha bbox (51.3/25.1/51.7/25.55, ~40x50 km). '
        'Each .graphml is an Overpass historical snapshot at YYYY-06-15. '
        'Directed = MultiDiGraph as-loaded (two-way roads counted twice); '
        'Undirected = ox.convert.to_undirected (fair PSA comparison). '
        'OSM is volunteer-mapped — 2015-2017 may include roads added retroactively to historical data. '
        'Doha bbox subset of all-Qatar PSA scope.'
    )

# Write CSV
FIELDS = list(results[0].keys())
out_path = 'data/raw/qatar_road_km_osm.csv'
with open(out_path, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=FIELDS)
    w.writeheader()
    for r in results:
        w.writerow(r)

print(f'\nWrote {out_path}')
print('\n=== CSV CONTENTS ===')
with open(out_path, encoding='utf-8') as f:
    print(f.read())
