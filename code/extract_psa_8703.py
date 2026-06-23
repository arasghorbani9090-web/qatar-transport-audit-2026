"""Extract HS8703 imports from PSA PDFs."""
import sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
from pypdf import PdfReader


def extract_8703_block(pdf_path):
    reader = PdfReader(pdf_path)
    npages = len(reader.pages)
    entries = {}  # dedupe by HS8 code
    for p in range(npages):
        txt = reader.pages[p].extract_text() or ''
        if not re.search(r'8703\d{4}', txt):
            continue
        # Heuristic: only count entries from the IMPORTS section.
        # PSA bilingual tables include both 'Imports Classified by Commodity' and 'Exports & Re-Exports'.
        is_import_page = ('Imports Classified by Commodity' in txt or 'IMPORT CLASSIFIED BY COMMODITY' in txt
                          or 'الواردات مصنفة' in txt)
        if not is_import_page:
            continue
        for m in re.finditer(r'(8703\d{4})[^\d]+?([\d,]+)\s+([\d,]+)', txt):
            code, wgt, val = m.group(1), m.group(2), m.group(3)
            wgt_n = int(wgt.replace(',', ''))
            val_n = int(val.replace(',', ''))
            if code not in entries:
                entries[code] = {'wgt': wgt_n, 'val': val_n, 'page': p+1}
    return entries, npages


pdfs = [
    ('2019 ANNUAL yearbook', 'psa_pdfs/FT_Merch_Trade_2019.pdf'),
    ('2019 Q4 only', 'psa_pdfs/FT_Q4_2019.pdf'),
    ('2020 Q1 only', 'psa_pdfs/FT_Q1_2020.pdf'),
    ('2020 Q2 only', 'psa_pdfs/FT_Q2_2020.pdf'),
    ('2021 Q4 only', 'psa_pdfs/FT_Q4_2021_FULL.pdf'),
    ('2022 Q4 only', 'psa_pdfs/FT_Q4_2022.pdf'),
    ('2016 Q2 only', 'psa_pdfs/Imports_HS_Q2_2016.pdf'),
]

results = {}
for label, path in pdfs:
    entries, npages = extract_8703_block(path)
    total_wgt = sum(e['wgt'] for e in entries.values())
    total_val = sum(e['val'] for e in entries.values())
    results[label] = {'entries': len(entries), 'wgt': total_wgt, 'val': total_val, 'pages': npages}
    print(f'{label:30s}  entries={len(entries):3d}  weight={total_wgt:>15,} kg  value={total_val:>18,} QR  ($={total_val/3.64:>15,.0f})')
