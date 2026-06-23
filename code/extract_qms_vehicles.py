"""Extract monthly vehicle data from PSA QMS bulletins using pdfplumber spatial tables."""
import sys, io, re, os, csv
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
import pdfplumber


PDFS = [
    (2023, 1,  'QMS_109_Feb_2023'),
    (2023, 2,  'QMS_110_Mar_2023'),
    (2023, 3,  'QMS_111_Apr_2023'),
    (2023, 4,  'QMS_112_May_2023'),
    (2023, 5,  'QMS_113_Jun_2023'),
    (2023, 6,  'QMS_114_Jul_2023'),
    (2023, 7,  'QMS_115_Aug_2023'),
    (2023, 8,  'QMS_116_Sep_2023'),
    (2023, 9,  'QMS_117_Oct_2023'),
    (2023, 10, 'QMS_118_Nov_2023'),
    (2023, 11, 'QMS_119_Dec_2023'),
    (2023, 12, 'QMS_120_Jan_2024'),
    (2024, 1,  'QMS_121_Feb_2024'),
    (2024, 2,  'QMS_122_Mar_2024'),
    (2024, 3,  'QMS_124_Apr_2024'),
    (2024, 4,  'QMS_125_May_2024'),
    (2024, 5,  'QMS_126_Jun_2024'),
    (2024, 6,  'QMS_127_Jul_2024'),
]
WAYBACK_TS = {
    'QMS_109_Feb_2023':'20230308154938','QMS_110_Mar_2023':'20230405072733',
    'QMS_111_Apr_2023':'20230504233707','QMS_112_May_2023':'20230611125537',
    'QMS_113_Jun_2023':'20230705142900','QMS_114_Jul_2023':'20230810134610',
    'QMS_115_Aug_2023':'20231003220257','QMS_116_Sep_2023':'20231011014601',
    'QMS_117_Oct_2023':'20231107190825','QMS_118_Nov_2023':'20231210235103',
    'QMS_119_Dec_2023':'20240109133119','QMS_120_Jan_2024':'20240309082549',
    'QMS_121_Feb_2024':'20240809234257','QMS_122_Mar_2024':'20240418000437',
    'QMS_124_Apr_2024':'20240610000501','QMS_125_May_2024':'20240811123814',
    'QMS_126_Jun_2024':'20240818230042','QMS_127_Jul_2024':'20241002072243',
}
WAYBACK_PATH = {
    'QMS_109_Feb_2023':'QMS_PSA_109_Feb_2023.pdf','QMS_110_Mar_2023':'QMS_PSA_110_Mar_2023.pdf',
    'QMS_111_Apr_2023':'QMS_PSA_111_Apr_2023.pdf','QMS_112_May_2023':'QMS_PSA_112_May_2023.pdf',
    'QMS_113_Jun_2023':'QMS_PSA_113_June_2023.pdf','QMS_114_Jul_2023':'QMS_PSA_114_July_2023.pdf',
    'QMS_115_Aug_2023':'QMS_PSA_115_August_2023.pdf','QMS_116_Sep_2023':'QMS_PSA_116_Sep_2023.pdf',
    'QMS_117_Oct_2023':'QMS_PSA_117_Oct_2023.pdf','QMS_118_Nov_2023':'QMS_PSA_118_NOV_2023.pdf',
    'QMS_119_Dec_2023':'QMS_PSA_119_DEC_2023.pdf','QMS_120_Jan_2024':'QMS_PSA_120_JAN_2024.pdf',
    'QMS_121_Feb_2024':'QMS_PSA_121_FEB_2024.pdf','QMS_122_Mar_2024':'QMS_PSA_122_Mar_2024.pdf',
    'QMS_124_Apr_2024':'QMS_PSA_124_Apr_2024.pdf','QMS_125_May_2024':'QMS_PSA_125_May_2024.pdf',
    'QMS_126_Jun_2024':'QMS_PSA_126_June_2024.pdf','QMS_127_Jul_2024':'QMS_PSA_127_July_2024.pdf',
}
MONTH_TOKEN = {1:'Jan',2:'Feb',3:'Mar',4:'Apr',5:'May',6:'Jun',
               7:'Jul',8:'Aug',9:'Sep',10:'Oct',11:'Nov',12:'Dec'}


def parse_int(s):
    if s is None: return None
    s = s.strip().replace(',', '')
    if not s or s == '-': return None
    try: return int(float(s))
    except: return None


def find_table_with_label(pdf, label):
    """Search every page for a table containing the given English label in any cell."""
    for page_idx, page in enumerate(pdf.pages):
        try:
            tables = page.extract_tables()
        except Exception:
            continue
        for t in tables:
            for row in t:
                for cell in row:
                    if cell and label in cell:
                        return page_idx, t
    return None, None


def parse_table_by_labels(table, labels):
    """Given an extracted table and a list of English labels, return dict label -> int (data-month value).
    Data-month value is the 3rd numeric column (index 2 in raw rows where columns are: YoY, MoM, current, prev_month, prev_year, label_en, label_ar)."""
    out = {}
    for row in table:
        if not row: continue
        # Identify which cell holds the English label
        cells = [c if c else '' for c in row]
        # Iterate possible label column positions
        for col_idx, cell in enumerate(cells):
            if not cell: continue
            cell_strip = cell.strip()
            for lbl in labels:
                if cell_strip == lbl or cell_strip.startswith(lbl + ' ') or cell_strip.endswith(' ' + lbl) or lbl in cell_strip.split('\n'):
                    # Try to find data value: the third number column from the right of the label
                    # In observed format, label is at index 5 or 6; data value is at index 2
                    # Pull all numeric cells from this row in order
                    numeric_cells = []
                    for c in cells:
                        if c:
                            v = parse_int(c)
                            if v is not None:
                                numeric_cells.append(v)
                    # Heuristic: skip the last two (MoM, YoY are decimals not extracted as int correctly anyway)
                    # The numeric ints should be: prev_year, prev_month, current
                    if len(numeric_cells) >= 3:
                        # data-month value is the largest-position one (3rd from "the integers", i.e. current month)
                        # but YoY/MoM might also parse as ints if no decimal. Filter by value range:
                        # Assume integer values in the three "count" columns are positive integers and
                        # decimal % values are removed (we have parse_int which fails on '15.2').
                        # parse_int returns int(float('15.2'))=15 so % values DO parse. Hmm.
                        # Better: parse all the cells and take only positions corresponding to count columns.
                        # In our table format, columns are (left to right in extract):
                        #   col0=YoY, col1=MoM, col2=current_month, col3=prev_month, col4=prev_year, col5=label_en, col6=label_ar
                        # So data_month is col2
                        if len(cells) >= 6:
                            v = parse_int(cells[2])
                            if v is not None:
                                out[lbl] = v
                                break
                            v = parse_int(cells[3])
                            if v is not None:
                                out[lbl] = v
                                break
                    break
            if lbl in out and out[lbl] is not None:
                break
    return out


CLEARING_LABELS = ['New', 'Re-Register', 'Renewal', 'Transfer Ownership',
                   'Cancel', 'Export', 'Modify', 'Lost / Damaged', 'Total']
REG_NEW_LABELS = ['Private', 'Private Motorcycles', 'Private Transport',
                  'Trailer', 'Heavy Equipment', 'Others', 'Total']


rows = []
for year, month, label in PDFS:
    fp = f'qms_pdfs/{label}.pdf'
    if not os.path.exists(fp):
        print(f'!! {label}: missing'); continue
    try:
        pdf = pdfplumber.open(fp)
    except Exception as e:
        print(f'{label}: open ERR {e}')
        continue

    # Find Clearing Vehicles table
    clr_page, clr_table = find_table_with_label(pdf, 'Transfer Ownership')
    # Find Registered New Vehicles table - has 'Heavy Equipment' which is more unique than 'Private'
    reg_page, reg_table = find_table_with_label(pdf, 'Heavy Equipment')

    clr = parse_table_by_labels(clr_table, CLEARING_LABELS) if clr_table else {}
    reg = parse_table_by_labels(reg_table, REG_NEW_LABELS) if reg_table else {}

    pdf.close()

    src_url = f'https://web.archive.org/web/{WAYBACK_TS[label]}/https://www.psa.gov.qa/en/statistics/Statistical%20Releases/General/QMS/{WAYBACK_PATH[label]}'
    status = 'full' if (len(clr) >= 6 and len(reg) >= 5) else ('partial' if (clr or reg) else 'failed')
    row = {
        'year': year, 'month': month, 'month_name': MONTH_TOKEN[month],
        'qms_issue': label,
        'clr_new':              clr.get('New', ''),
        'clr_re_register':      clr.get('Re-Register', ''),
        'clr_renewal':          clr.get('Renewal', ''),
        'clr_transfer_ownership': clr.get('Transfer Ownership', ''),
        'clr_cancel':           clr.get('Cancel', ''),
        'clr_export':           clr.get('Export', ''),
        'clr_modify':           clr.get('Modify', ''),
        'clr_lost_damaged':     clr.get('Lost / Damaged', ''),
        'clr_total':            clr.get('Total', ''),
        'newveh_private':            reg.get('Private', ''),
        'newveh_private_motorcycles': reg.get('Private Motorcycles', ''),
        'newveh_private_transport':   reg.get('Private Transport', ''),
        'newveh_trailer':             reg.get('Trailer', ''),
        'newveh_heavy_equipment':     reg.get('Heavy Equipment', ''),
        'newveh_others':              reg.get('Others', ''),
        'newveh_total':               reg.get('Total', ''),
        'source_url': src_url,
        'source_name': f'PSA Qatar Monthly Statistics bulletin ({label})',
        'extraction_status': status,
        'retrieved_date': '2026-05-12',
    }
    rows.append(row)
    print(f'{label}: data={year}-{month:02d}  clr={len(clr)}/9  reg={len(reg)}/7  {status}')

out_path = 'data/raw/qatar_monthly_vehicle_registrations.csv'
with open(out_path, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys())
    w.writeheader()
    w.writerows(rows)
print(f'\nWrote {out_path}  ({len(rows)} rows)')
print('\n=== Sample (first 3 + last 3) ===')
for r in rows[:3] + rows[-3:]:
    print(f'  {r["year"]}-{r["month"]:02d}: new_veh_total={r["newveh_total"]} | clr_new={r["clr_new"]} clr_cancel={r["clr_cancel"]} clr_export={r["clr_export"]}')
