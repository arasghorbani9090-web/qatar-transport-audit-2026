"""Generate publication-ready manuscript.pdf from FINAL_MANUSCRIPT.md.

Pipeline: Markdown -> HTML (with embedded figure tags + academic CSS) -> PDF via xhtml2pdf.
"""
import os
import re
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

import markdown
from xhtml2pdf import pisa

BASE = r"C:\Users\Aras\bybit_hft_engine\.claude\worktrees\dreamy-gould-96f675\data\analysis"
MD_PATH = os.path.join(BASE, "FINAL_MANUSCRIPT.md")
PDF_PATH = os.path.join(BASE, "manuscript.pdf")

FIGURES = {
    1: ("FIGURE_1_data_architecture.png",
        "Figure 1 — Data architecture for the Qatar 2015–2026 transportation audit. "
        "Six independent public data sources feed a five-node demand-supply-outcome chain."),
    2: ("FIGURE_2_study_area_bbox_map.png",
        "Figure 2 — Study area: State of Qatar (left) and Doha bounding box used for OSM extraction (right). "
        "Bbox covers Doha proper, Al Rayyan, Al Wakrah, Lusail; excludes Al Khor, Mesaieed, and the rest of the State."),
    3: ("MASTER_CHART_v3.png",
        "Figure 3 — Master chart. Panel A: indexed series of population, fleet stock, and OSM-measured classified road km "
        "(2015 = 100). Panel B: vehicles per classified-road kilometre (indicative density measure). "
        "Panel C: TomTom-measured Doha congestion by year (city and metropolitan polygons)."),
    4: ("FIGURE_4_imports_hs8703_hs8704.png",
        "Figure 4 — Annual vehicle imports into Qatar by HS classification, 2010–2026. "
        "Top: HS8703 (passenger cars, primary series). Bottom: HS8704 (goods vehicles, supplementary). "
        "The 2014–2021 World-Cup-era expressway programme window is shaded; the 2024-to-2025 acceleration is annotated."),
    5: ("FIGURE_5_japan_china_share.png",
        "Figure 5 — Japan vs China share of Qatar passenger-vehicle imports (HS8703), 2010–2026. "
        "First crossover (narrow) in 2020; structural break in 2022; Chinese-origin share reaches 44–46% by 2025."),
}

INSERTION_MARKERS = [
    # Figure 1: place BEFORE the Table 1 title so the table stays intact on its own page.
    ("a different source fills the gap.", "before_table_1", 1),
    ("The geographic extent is the rectangular bounding box", "after_bbox_paragraph", 2),
    ("The principal cross-source visualisation, presented in Figure 3 (the master chart)", "after_3_5_intro", 3),
    ("Figure 4 displays the full HS8703 series", "after_4_7_intro", 4),
    ("Figure 5 displays both series with the crossover points annotated.", "after_4_7b_intro", 5),
]


def make_figure_block(num: int) -> str:
    fname, caption = FIGURES[num]
    abspath = os.path.join(BASE, fname).replace("\\", "/")
    return (
        f"\n\n<div class=\"figure\">\n"
        f"<img src=\"{abspath}\" alt=\"Figure {num}\" />\n"
        f"<div class=\"figcaption\">{caption}</div>\n"
        f"</div>\n\n"
    )


def insert_figures(md_text: str) -> str:
    out = md_text
    for marker_text, _tag, num in INSERTION_MARKERS:
        idx = out.find(marker_text)
        if idx < 0:
            print(f"WARN: marker for Figure {num} not found: {marker_text[:60]}")
            continue
        # Insert at end of paragraph containing the marker
        para_end = out.find("\n\n", idx)
        if para_end < 0:
            para_end = len(out)
        block = make_figure_block(num)
        out = out[:para_end] + block + out[para_end:]
        print(f"OK: inserted Figure {num} after marker (position {para_end})")
    return out


CSS = """
@page {
  size: A4;
  margin: 2.2cm 2.0cm 2.4cm 2.0cm;
  @frame footer_frame { -pdf-frame-content: footer; left: 50pt; width: 500pt; top: 770pt; height: 25pt; }
}
body { font-family: Times, "Times New Roman", serif; font-size: 11pt; line-height: 1.45; color: #111; text-align: justify; }
h1 { font-size: 17pt; line-height: 1.25; margin: 0 0 12pt 0; text-align: left; color: #111; }
h1.title { font-size: 16pt; font-weight: bold; margin-bottom: 6pt; }
h2 { font-size: 13pt; margin: 16pt 0 6pt 0; color: #003366; border-bottom: 1px solid #ccc; padding-bottom: 2pt; }
h3 { font-size: 11.5pt; margin: 12pt 0 4pt 0; color: #003366; font-weight: bold; }
h4 { font-size: 11pt; margin: 8pt 0 2pt 0; font-style: italic; color: #444; }
p { margin: 0 0 6pt 0; }
ul, ol { margin: 4pt 0 8pt 0; padding-left: 18pt; }
li { margin-bottom: 2pt; }
table { border-collapse: collapse; margin: 8pt 0; font-size: 8.5pt; width: 100%; table-layout: fixed; page-break-inside: avoid; }
th, td { border: 0.6pt solid #888; padding: 3pt 4pt; text-align: left; vertical-align: top; word-wrap: break-word; overflow-wrap: anywhere; -pdf-word-wrap: CJK; }
th { background-color: #eef0f4; font-weight: bold; font-size: 8.5pt; }
code { font-family: "Courier New", monospace; font-size: 7.5pt; background-color: #f4f4f4; padding: 0 1pt; word-wrap: break-word; }
pre { font-family: "Courier New", monospace; font-size: 9pt; background-color: #f4f4f4; padding: 4pt; border: 0.4pt solid #ccc; }
blockquote { border-left: 2pt solid #999; padding-left: 8pt; margin-left: 0; color: #444; font-style: italic; }
hr { border: none; border-top: 0.5pt solid #ccc; margin: 12pt 0; }
.figure { text-align: center; margin: 14pt 0; page-break-inside: avoid; }
.figure img { max-width: 100%; height: auto; }
.figcaption { font-size: 9.5pt; text-align: justify; margin-top: 4pt; color: #333; }
strong { font-weight: bold; }
em { font-style: italic; }
.subtitle { font-size: 10.5pt; font-style: italic; color: #555; margin-bottom: 14pt; }
"""

PRE_HEADER = """
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8" />
<style>{css}</style>
</head>
<body>
""".strip()
POST_FOOTER = """
<div id="footer"><p style="font-size:9pt;color:#666;text-align:center;">Cambridge Data &amp; Policy — Manuscript</p></div>
</body>
</html>
""".strip()


def main():
    with open(MD_PATH, "r", encoding="utf-8") as h:
        md_text = h.read()

    md_text_with_figs = insert_figures(md_text)

    # Slim banner subtitle (the line "_Manuscript prepared for Cambridge_ Data & Policy.")
    # is preserved.

    html_body = markdown.markdown(
        md_text_with_figs,
        extensions=["tables", "fenced_code", "sane_lists"],
    )

    # markdown.markdown wraps the first H1 fine, but we want a "title" class look
    html_body = html_body.replace("<h1>", "<h1 class=\"title\">", 1)
    # Subtitle line
    html_body = html_body.replace("<p><em>Manuscript prepared for Cambridge</em> Data &amp; Policy.</p>",
                                  "<p class=\"subtitle\">Manuscript prepared for Cambridge <em>Data &amp; Policy</em>.</p>")

    # Force Table 1 onto a fresh page so all six rows stay together (xhtml2pdf
    # does not honour page-break-inside on tables, so we use page-break-before).
    table1_marker = "<p><strong>Table 1 — Six independent public data sources"
    html_body = html_body.replace(
        table1_marker,
        '<div style="page-break-before: always;"></div>\n' + table1_marker,
        1,
    )

    full_html = PRE_HEADER.format(css=CSS) + "\n" + html_body + "\n" + POST_FOOTER

    # Save HTML for debugging
    html_path = os.path.join(BASE, "manuscript_for_pdf.html")
    with open(html_path, "w", encoding="utf-8") as h:
        h.write(full_html)
    print(f"Wrote intermediate HTML to {html_path}")

    with open(PDF_PATH, "wb") as h:
        result = pisa.CreatePDF(src=full_html, dest=h, encoding="utf-8")

    if result.err:
        print(f"PDF generation error: {result.err}")
        sys.exit(1)
    else:
        size = os.path.getsize(PDF_PATH)
        print(f"\nWrote {PDF_PATH} ({size:,} bytes)")


if __name__ == "__main__":
    main()
