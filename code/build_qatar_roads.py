"""Build two CSVs:
1. data/raw/qatar_road_infrastructure_yearly.csv  - yearly road network metrics
2. data/raw/qatar_major_road_projects.csv        - list of named road projects with sources
"""
import csv

RETRIEVED = "2026-05-12"

# --- Cumulative road network length (km) ---
# PSA Transport & Communication Statistics annual chapters, "Length of Roads" table.
# Each PSA bulletin reports the network as of that year only — there is no consolidated
# historical series. The 2015 vs 2016 jump reflects a reclassification (Local roads
# folded into Third Class roads), not a real reduction.
CUMULATIVE = {
    2014: {'main': 905,  'sec': 759,  'third': 1441, 'local': 4302, 'total': 7407,
           'source_ts': '20200318103345',
           'source_pdf': '2014/9_Transport_and_Communication_AE_2014.pdf',
           'source_table': 'Table 70'},
    2015: {'main': 1060, 'sec': 1337, 'third': 2783, 'local': 4546, 'total': 9726,
           'source_ts': '20200318103407',
           'source_pdf': '2015/9_Transport_and_Communication_AE_2015.pdf',
           'source_table': 'Table 71'},
    2016: {'main': 881,  'sec': 1136, 'third': 4253, 'local': 769,  'total': 7039,
           'source_ts': '20200318100239',
           'source_pdf': '2016/10_Transport_and_Communication_AE_2016.pdf',
           'source_table': 'Table 79'},
}

# --- Roads annually completed (km) — PSA Tables in 2018/2019 chapters ---
# This is "projects completed" — includes new construction + rehabilitation/widening,
# so it's a flow metric of activity, NOT a strict delta of the cumulative network.
ANNUAL = {
    2014: {'main': 18,  'sec': 30,  'third': 368,  'total': 416},
    2015: {'main': 67,  'sec': 56,  'third': 487,  'total': 610},
    2016: {'main': 126, 'sec': 80,  'third': 781,  'total': 987},
    2017: {'main': 309, 'sec': 120, 'third': 919,  'total': 1348},
    2018: {'main': 389, 'sec': 245, 'third': 954,  'total': 1588},
    2019: {'main': 500, 'sec': 274, 'third': 1450, 'total': 2224},
}

ANNUAL_SOURCE_2018 = {
    'ts': '20200318153404',
    'pdf': '2018/10_Transport_and_Communication_AE_2018.pdf',
    'table': 'Table 79 - Length of Roads Annually Completed 2014-2018',
}
ANNUAL_SOURCE_2019 = {
    'ts': '20220308085244',
    'pdf': '2019/10_Transport_and_Communication_AE_2019.pdf',
    'table': 'Table 79 - Length of Roads Annually Completed 2015-2019',
}


def psa_url(ts, pdf):
    return f'https://web.archive.org/web/{ts}/https://www.psa.gov.qa/en/statistics/Statistical%20Releases/Economic/TransportCommunications/{pdf}'


# === CSV 1: yearly road infrastructure ===
FIELDS1 = [
    'year',
    'total_road_km_cumulative',
    'road_km_added_annually_completed',
    'main_roads_added_km',
    'secondary_roads_added_km',
    'third_class_roads_added_km',
    'main_roads_cumulative_km',
    'secondary_roads_cumulative_km',
    'third_class_roads_cumulative_km',
    'local_roads_cumulative_km',
    'cumulative_source_url',
    'cumulative_source_table',
    'annual_added_source_url',
    'annual_added_source_table',
    'retrieved_date',
    'notes',
]

rows = []
for y in range(2010, 2026):
    row = {f: '' for f in FIELDS1}
    row['year'] = y
    row['retrieved_date'] = RETRIEVED
    notes = []

    cum = CUMULATIVE.get(y)
    if cum:
        row['total_road_km_cumulative'] = cum['total']
        row['main_roads_cumulative_km'] = cum['main']
        row['secondary_roads_cumulative_km'] = cum['sec']
        row['third_class_roads_cumulative_km'] = cum['third']
        row['local_roads_cumulative_km'] = cum['local']
        row['cumulative_source_url'] = psa_url(cum['source_ts'], cum['source_pdf'])
        row['cumulative_source_table'] = cum['source_table']

    ann = ANNUAL.get(y)
    if ann:
        row['road_km_added_annually_completed'] = ann['total']
        row['main_roads_added_km'] = ann['main']
        row['secondary_roads_added_km'] = ann['sec']
        row['third_class_roads_added_km'] = ann['third']
        src = ANNUAL_SOURCE_2019 if y == 2019 else ANNUAL_SOURCE_2018
        row['annual_added_source_url'] = psa_url(src['ts'], src['pdf'])
        row['annual_added_source_table'] = src['table']

    if y == 2015 and cum:
        notes.append('Cumulative jump 2014->2015 partly reflects reclassification of road network; jump 2015->2016 (-2,687 km) is a definition change (Local roads partly folded into Third class roads), NOT a real reduction.')
    if y == 2016 and cum:
        notes.append('Cumulative total 7,039 km is the LAST year PSA published cumulative road length. Classifications shifted vs 2015 publication; treat 2015 vs 2016 cumulative comparison with caution.')
    if y in (2017, 2018, 2019) and ann and not cum:
        notes.append('Only "annually completed" published from 2017 onward; PSA did NOT publish cumulative network length in 2017+ chapters.')
    if y in (2010, 2011, 2012, 2013):
        notes.append('No PSA road-network table located on Wayback for this year. PSA Transport chapters 2010-2013 are establishment surveys (industry employment/revenue) without a road-length table.')
    if y in (2020, 2021, 2022, 2023, 2024, 2025):
        notes.append('PSA stopped publishing the road network / annually completed table after 2019. No road km figure available from PSA for this year.')
    notes.append('Reported "annually completed" km includes new construction, rehabilitation, and widening - not a strict delta of total network.')

    row['notes'] = ' | '.join(notes)
    rows.append(row)

with open('data/raw/qatar_road_infrastructure_yearly.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=FIELDS1)
    w.writeheader()
    w.writerows(rows)


# === CSV 2: major road projects ===
# Each project's source_url is a Wayback playback link to an Ashghal news article.
# completion_date is "as reported by Ashghal news" — when the news was archived,
# it's evidence the project had been announced/opened by then.
FIELDS2 = [
    'project_name',
    'type',
    'reported_date',
    'event',
    'source_url',
    'source_name',
    'retrieved_date',
    'notes',
]

PROJECTS = [
    {
        'project_name': 'Rayyan Roundabout',
        'type': 'roundabout/interchange (Doha)',
        'reported_date': '2013-08-26',
        'event': 'Opened for traffic',
        'source_url': 'https://web.archive.org/web/20130826105959/http://www.ashghal.gov.qa/en/mediahub/news/pages/ashghal-opens-rayyan-roundabout-for-traffic.aspx',
        'source_name': 'Ashghal News: "Ashghal opens Rayyan Roundabout for traffic"',
        'notes': 'Source URL is the Wayback snapshot capture of the news page on the date shown.',
    },
    {
        'project_name': 'Lodaihy & Onaiza intersections',
        'type': 'intersection (Doha)',
        'reported_date': '2014-01-04',
        'event': 'Lodaihy fully reopened that night; Onaiza on the Friday following',
        'source_url': 'https://web.archive.org/web/20140104100123/http://www.ashghal.gov.qa/en/MediaHub/News/Pages/Lodaihy-intersections-to-be-completely-open-to-traffic-tonight,-and-Onaiza-on-Friday.aspx',
        'source_name': 'Ashghal News: "Lodaihy intersections to be completely open to traffic..."',
        'notes': '',
    },
    {
        'project_name': 'Expressways package (3 design+build contracts)',
        'type': 'expressway contract award',
        'reported_date': '2014-03-29',
        'event': 'Ashghal signs three design and construction contracts for expressway projects exceeding QR 12.6 billion',
        'source_url': 'https://web.archive.org/web/20140329035413/http://www.ashghal.gov.qa/en/MediaHub/News/Pages/Ashghal-Signs-Three-Design-and-Construction-Contracts-for-Expressways-Projects-exceeding-QR-12-6-billion.aspx',
        'source_name': 'Ashghal News: "Ashghal Signs Three Design and Construction Contracts for Expressways Projects exceeding QR 12.6 billion"',
        'notes': 'Contract value: QR 12.6 billion.',
    },
    {
        'project_name': 'East-West Corridor Expressway',
        'type': 'expressway',
        'reported_date': '2014 (construction commenced)',
        'event': 'Construction commenced',
        'source_url': 'https://web.archive.org/web/20140727233759/http://www.ashghal.gov.qa/en/MediaHub/News/Pages/East-West-Corridor-Expressway-Project.aspx',
        'source_name': 'Ashghal News: "East-West Corridor Expressway Project"',
        'notes': 'Page archived 2014-07; news image timestamped 2014-04 (Apr 2014). No completion-date page found on Wayback under this slug.',
    },
    {
        'project_name': 'C-Ring Road Development',
        'type': 'ring road (Doha)',
        'reported_date': '2014-11-12',
        'event': 'Completion of development works',
        'source_url': 'https://web.archive.org/web/20141112171815/http://www.ashghal.gov.qa/en/MediaHub/News/Pages/Completion-of-C-Ring-Road-Development-Works-.aspx',
        'source_name': 'Ashghal News: "Completion of C-Ring Road Development Works"',
        'notes': '',
    },
    {
        'project_name': 'C-Ring Road (Jabor bin Ahmed Intersection to Al Kinana Intersection)',
        'type': 'ring road segment (Doha)',
        'reported_date': '2015-04-04 (snapshot)',
        'event': 'Opened to traffic',
        'source_url': 'https://web.archive.org/web/20150404141614/http://www.ashghal.gov.qa/en/mediahub/news/pages/ashghal-opens-c-ring-road-from-jabor-bin-ahmed-intersection-to-al-kinana-intersection.aspx',
        'source_name': 'Ashghal News: "Ashghal opens C-Ring Road from Jabor bin Ahmed Intersection to Al Kinana Intersection"',
        'notes': 'Snapshot date 2015-04 is upper bound for opening; actual opening was before this Wayback capture.',
    },
    {
        'project_name': 'East Industrial Street',
        'type': 'arterial street (Industrial Area, Doha)',
        'reported_date': '2015-04-04 (snapshot)',
        'event': 'Opened to traffic',
        'source_url': 'https://web.archive.org/web/20150404085252/http://www.ashghal.gov.qa/en/mediahub/news/pages/ashghal-opens-east-industrial-street-for-traffic-flow.aspx',
        'source_name': 'Ashghal News: "Ashghal opens East Industrial Street for traffic flow"',
        'notes': '',
    },
    {
        'project_name': 'Expressway contracts (QR 7.2 billion)',
        'type': 'expressway contract award',
        'reported_date': '2015-05-14',
        'event': 'Ashghal awards contracts worth QR 7.2 billion for developing expressway projects',
        'source_url': 'https://web.archive.org/web/20150514022153/http://www.ashghal.gov.qa/en/MediaHub/News/Pages/ashghal-awards-contracts-worth-qr-7-2-billion-for-developing-expressway-projects.aspx',
        'source_name': 'Ashghal News: "Ashghal awards contracts worth QR 7.2 billion for developing expressway projects"',
        'notes': 'Contract value: QR 7.2 billion.',
    },
    {
        'project_name': 'Mesaieed Road 1 (two new permanent lanes)',
        'type': 'highway lane addition',
        'reported_date': '2016-05-06',
        'event': 'Ashghal opens two permanent lanes on Mesaieed Road 1 and diverts traffic',
        'source_url': 'https://web.archive.org/web/20160506074009/http://www.ashghal.gov.qa/en/MediaHub/News/Pages/Ashghal-Opens-Two-Permanent-Lanes-on-Mesaieed-Road-1-and-Diverts-Traffic.aspx',
        'source_name': 'Ashghal News: "Ashghal Opens Two Permanent Lanes on Mesaieed Road 1..."',
        'notes': '',
    },
    {
        'project_name': 'Al Huwaila Interchange (Al Shamal Road)',
        'type': 'interchange',
        'reported_date': '2016-11-30 (snapshot)',
        'event': 'Operational milestone reported',
        'source_url': 'https://web.archive.org/web/20161130034145/http://www.ashghal.gov.qa/en/MediaHub/News/Pages/Al-Huwaila-Interchange-on-Al-Shamal-Road.aspx',
        'source_name': 'Ashghal News: "Al Huwaila Interchange on Al Shamal Road"',
        'notes': 'Article body not extracted; URL records that the project page existed by the snapshot date.',
    },
    {
        'project_name': 'New multi-level interchange on Al Shamal Road',
        'type': 'interchange',
        'reported_date': '2017-03-21',
        'event': 'Construction begins',
        'source_url': 'https://web.archive.org/web/20170321221307/http://www.ashghal.gov.qa/en/MediaHub/News/Pages/Ashghal-begins-construction-of-new-multi-level-interchange-on-Shamal-Road.aspx',
        'source_name': 'Ashghal News: "Ashghal begins construction of new multi-level interchange on Shamal Road"',
        'notes': '',
    },
    {
        'project_name': 'Lusail Expressway',
        'type': 'expressway',
        'reported_date': '2018-11-10',
        'event': 'Project announced as ENR Global Best Project 2018 (completion before Nov-2018; per Ashghal news)',
        'source_url': 'https://web.archive.org/web/20181110172319/http://www.ashghal.gov.qa/en/MediaHub/News/Pages/Lusail-Expressway-Wins-the-ENR-2018-Global-Best-Project.aspx',
        'source_name': 'Ashghal News: "Lusail Expressway Wins the ENR 2018 Global Best Project"',
        'notes': 'ENR (Engineering News-Record) 2018 award confirms project was in service by Nov-2018. Earlier news from Feb 2014 / 2015 shows site-visits during construction.',
    },
    {
        'project_name': 'Al Sheehaniya - Leatooriya - Lijmiliya Expressway (final phase)',
        'type': 'expressway',
        'reported_date': '2018-07-27 (snapshot)',
        'event': 'Ashghal commences final phase of 31-km expressway',
        'source_url': 'https://web.archive.org/web/20180727055429/http://www.ashghal.gov.qa/en/MediaHub/News/Pages/Ashghal-commences-final-phase-of-31-km-Al-Sheehaniya-Leatooriya-Lijmiliya-expressway.aspx',
        'source_name': 'Ashghal News: "Ashghal commences final phase of 31 km Al Sheehaniya-Leatooriya-Lijmiliya expressway"',
        'notes': 'Length: 31 km. Snapshot 2018-07; news predates that.',
    },
    {
        'project_name': 'Al Kheesa Interchange',
        'type': 'interchange',
        'reported_date': '2019-09-15 (snapshot)',
        'event': 'Opened to traffic following upgrade',
        'source_url': 'https://web.archive.org/web/20190915173342/http://www.ashghal.gov.qa/en/MediaHub/News/Pages/Ashgal-Opens-Al-Kheesa-Interchange-to-Traffic-Following-Upgrade.aspx',
        'source_name': 'Ashghal News: "Ashghal Opens Al Kheesa Interchange to Traffic Following Upgrade"',
        'notes': '',
    },
    {
        'project_name': 'G-Ring Road southern interchange (Ras Bufontas Free Zone)',
        'type': 'interchange',
        'reported_date': '2020-07-29 (snapshot)',
        'event': 'Ashghal begins works of new interchange at southern entrance of G-Ring Road',
        'source_url': 'https://web.archive.org/web/20200729190214/http://www.ashghal.gov.qa/en/MediaHub/News/Pages/Ashghal-Begins-Works-of-New-Interchange-at-Southern-Entrance-of-G-Ring-Road-near-Ras-Bufontas-Free-Zone.aspx',
        'source_name': 'Ashghal News: "Ashghal Begins Works of New Interchange at Southern Entrance of G-Ring Road near Ras Bufontas Free Zone"',
        'notes': '',
    },
    {
        'project_name': 'Mebaireek Interchange upgrade + Khalid Bin Ahmed Interchange (Salwa Road)',
        'type': 'interchange',
        'reported_date': '2021-11-02',
        'event': 'Ashghal begins works on Mebaireek and Khalid Bin Ahmed interchanges',
        'source_url': 'https://web.archive.org/web/20211102110420/https://www.ashghal.gov.qa/en/MediaHub/News/Pages/Ashghal-begins-works-on-Mebaireek-Interchange-Upgrades-Khalid-Bin-Ahmed-Interchange-Industrial-on-Salwa-Road.aspx',
        'source_name': 'Ashghal News: "Ashghal begins works on Mebaireek Interchange Upgrades..."',
        'notes': '',
    },
    {
        'project_name': 'New interchange on Salwa Road by Mebaireek',
        'type': 'interchange',
        'reported_date': '2024-2026 (live as of retrieval)',
        'event': 'Ashghal opens new interchange on Salwa Road by Mebaireek',
        'source_url': 'https://www.ashghal.gov.qa/en/MediaHub/News/Pages/Ashghal-Opens-New-Interchange-on-Salwa-Road-by-Mebaireek.aspx',
        'source_name': 'Ashghal News (live): "Ashghal Opens New Interchange on Salwa Road by Mebaireek"',
        'notes': 'Live Ashghal page at retrieval time; no Wayback snapshot dated yet.',
    },
    {
        'project_name': 'Logistics City Interchange (G-Ring Road)',
        'type': 'interchange',
        'reported_date': '2025-03-23',
        'event': 'Ashghal completes Logistics City Interchange works',
        'source_url': 'https://web.archive.org/web/20250323211753/https://www.ashghal.gov.qa/en/MediaHub/News/Pages/Ashghal-Completes-Logistics-City-Interchange-Works-on-G-Ring-Road.aspx',
        'source_name': 'Ashghal News: "Ashghal Completes Logistics City Interchange Works on G-Ring Road"',
        'notes': '',
    },
]

for p in PROJECTS:
    p['retrieved_date'] = RETRIEVED

with open('data/raw/qatar_major_road_projects.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=FIELDS2)
    w.writeheader()
    w.writerows(PROJECTS)

# Print both
print('=== qatar_road_infrastructure_yearly.csv ===')
with open('data/raw/qatar_road_infrastructure_yearly.csv', encoding='utf-8') as f:
    print(f.read())
print()
print('=== qatar_major_road_projects.csv ===')
with open('data/raw/qatar_major_road_projects.csv', encoding='utf-8') as f:
    print(f.read())
