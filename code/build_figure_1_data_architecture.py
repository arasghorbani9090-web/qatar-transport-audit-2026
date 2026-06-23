"""Figure 1 - Data architecture for the Qatar 2015-2026 transportation audit.

Layout:
- Top row: six SOURCES boxes (PSA, data.gov.qa, PSA Foreign Trade, UN Comtrade, OSM, TomTom).
- Middle: TWO PARALLEL LEGS that converge into CONGESTION OUTCOME.
    Demand leg (top track):   DEMAND -> IMPORTS -> VEHICLE STOCK \
                                                                  -> CONGESTION OUTCOME
    Supply leg (bottom track): ROAD CAPACITY ------------------ /
- Bottom row: OUTPUTS (cross-referenced to Figure 3, Figure 4, Figure 5, Table 3).

Output-node labels match the post-renumbering manuscript:
master chart = Figure 3, imports = Figure 4, China-Japan share = Figure 5,
acceleration table = Table 3.
"""
import os, sys, io
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

BASE = r"C:\Users\Aras\bybit_hft_engine\.claude\worktrees\dreamy-gould-96f675\data\analysis"
OUT = os.path.join(BASE, "FIGURE_1_data_architecture.png")

fig, ax = plt.subplots(figsize=(13, 8.5), dpi=300)
ax.set_xlim(0, 13)
ax.set_ylim(0, 10)
ax.axis("off")

# =================== TITLE + SUBTITLE (clear empty band, no overlap) ============
ax.text(6.5, 9.70,
        "Figure 1 - Data architecture for the Qatar 2015-2026 transportation audit",
        ha="center", va="center", fontsize=12, fontweight="bold")
ax.text(6.5, 9.30,
        "Six independent public data sources feed a five-node demand-supply-outcome chain",
        ha="center", va="center", fontsize=9.5, style="italic", color="#444")

# =================== SOURCES ROW (lowered slightly so no overlap with subtitle) =
sources_y = 7.65
sources = [
    (0.5, sources_y, 1.8, 1.0, "PSA\nPopulation +\nRoad-km", "#fed9a6"),
    (2.7, sources_y, 1.8, 1.0, "data.gov.qa\nMOI\nRegistrations", "#fed9a6"),
    (4.9, sources_y, 1.8, 1.0, "PSA Foreign\nTrade microdata\n(Req. #318)", "#a6cee3"),
    (7.1, sources_y, 1.8, 1.0, "UN Comtrade\nimports\n(cross-check)", "#fdbf6f"),
    (9.3, sources_y, 1.8, 1.0, "OpenStreetMap\nhistorical\nsnapshots", "#b2df8a"),
    (11.5, sources_y, 1.4, 1.0, "TomTom\nTraffic\nIndex", "#cab2d6"),
]
for x, y, w, h, label, color in sources:
    box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04",
                          fc=color, ec="black", lw=1.0)
    ax.add_patch(box)
    ax.text(x + w / 2, y + h / 2, label, ha="center", va="center",
            fontsize=8.5, fontweight="bold")

ax.text(0.3, 7.05, "SOURCES", ha="left", fontsize=9, fontweight="bold", color="#444")

# =================== CONCEPTUAL CHAIN: PARALLEL LEGS ===========================
# Demand leg (upper track, y=5.25): DEMAND -> IMPORTS -> VEHICLE STOCK
# Supply leg (lower track, y=3.30): ROAD CAPACITY
# Both converge into CONGESTION OUTCOME on the right (y=4.30)
demand_y = 5.20
supply_y = 3.40
converge_y = 4.30

demand_nodes = [
    (0.7, demand_y, 1.9, 1.0, "DEMAND\n(population +\nfleet stock)", "#ffeb99"),
    (3.3, demand_y, 1.9, 1.0, "IMPORTS\n(HS8703 + HS8704\nby country)", "#cce5ff"),
    (5.9, demand_y, 1.9, 1.0, "VEHICLE\nSTOCK\n(QMS flows)", "#ffeb99"),
]
for x, y, w, h, label, color in demand_nodes:
    box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05",
                          fc=color, ec="black", lw=1.4)
    ax.add_patch(box)
    ax.text(x + w / 2, y + h / 2, label, ha="center", va="center",
            fontsize=9, fontweight="bold")

# Supply leg (single node on its own track)
supply_box = (3.3, supply_y, 1.9, 1.0, "ROAD\nCAPACITY\n(classified km)", "#d5f5d5")
x, y, w, h, label, color = supply_box
box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05",
                      fc=color, ec="black", lw=1.4)
ax.add_patch(box)
ax.text(x + w / 2, y + h / 2, label, ha="center", va="center",
        fontsize=9, fontweight="bold")

# CONGESTION OUTCOME at converge_y on the right
cong_box = (9.4, converge_y - 0.5, 2.0, 1.0,
            "CONGESTION\nOUTCOME\n(Doha metro)", "#e6d4ff")
x, y, w, h, label, color = cong_box
box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05",
                      fc=color, ec="black", lw=1.6)
ax.add_patch(box)
ax.text(x + w / 2, y + h / 2, label, ha="center", va="center",
        fontsize=9.5, fontweight="bold")

# Track labels — placed at right-end of each track to avoid the left-side "CONCEPTUAL CHAIN" label
ax.text(2.6, demand_y + 1.18, "DEMAND PATH",
        ha="center", fontsize=8.5, fontweight="bold", color="#aa5500")
ax.text(4.25, supply_y - 0.30, "SUPPLY PATH",
        ha="center", fontsize=8.5, fontweight="bold", color="#006633")

# Demand-leg horizontal arrows (left -> right along the demand track)
for i in range(2):
    x_start = demand_nodes[i][0] + demand_nodes[i][2]
    x_end = demand_nodes[i + 1][0]
    y_mid = demand_y + 0.5
    a = FancyArrowPatch((x_start, y_mid), (x_end, y_mid),
                        arrowstyle="->", mutation_scale=18,
                        color="#aa5500", lw=2.2)
    ax.add_patch(a)

# Demand-leg converging arrow into CONGESTION (from VEHICLE STOCK rightside)
x_stock_right = demand_nodes[2][0] + demand_nodes[2][2]
y_stock_mid = demand_y + 0.5
a_demand_to_cong = FancyArrowPatch(
    (x_stock_right, y_stock_mid),
    (cong_box[0], converge_y + 0.15),
    arrowstyle="->", mutation_scale=20,
    color="#aa5500", lw=2.4,
    connectionstyle="arc3,rad=-0.10",
)
ax.add_patch(a_demand_to_cong)

# Supply-leg converging arrow into CONGESTION (from ROAD CAPACITY rightside)
x_supply_right = supply_box[0] + supply_box[2]
y_supply_mid = supply_y + 0.5
a_supply_to_cong = FancyArrowPatch(
    (x_supply_right, y_supply_mid),
    (cong_box[0], converge_y - 0.15),
    arrowstyle="->", mutation_scale=20,
    color="#006633", lw=2.4,
    connectionstyle="arc3,rad=0.15",
)
ax.add_patch(a_supply_to_cong)

# Parallel-paths annotation between the two legs (clear empty band)
ax.text(6.55, 4.30, "demand path + supply path\nconverge into congestion",
        ha="center", va="center", fontsize=8, style="italic", color="#555",
        bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#bbb", lw=0.6, alpha=0.95))

# Conceptual chain section label
ax.text(0.3, 6.40, "CONCEPTUAL CHAIN",
        ha="left", fontsize=9, fontweight="bold", color="#444")


# Source -> chain arrows
def arrow(x1, y1, x2, y2, color="black", style="-"):
    a = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="->", mutation_scale=11,
                        color=color, lw=1.0, alpha=0.7, ls=style)
    ax.add_patch(a)


# PSA Pop/Road-km (col 1) -> DEMAND (top track) AND ROAD CAPACITY (bottom track)
arrow(1.4, sources_y, 1.6, demand_y + 1.0, "#cc6600")
arrow(1.4, sources_y, 4.2, supply_y + 1.0, "#cc6600")
# data.gov.qa MOI (col 2) -> VEHICLE STOCK
arrow(3.6, sources_y, 6.8, demand_y + 1.0, "#cc6600")
# PSA Foreign Trade (col 3) -> IMPORTS
arrow(5.8, sources_y, 4.2, demand_y + 1.0, "#0066cc")
# UN Comtrade (col 4) -> IMPORTS (dashed cross-check)
arrow(8.0, sources_y, 4.5, demand_y + 1.0, "#996600", style="--")
# OSM (col 5) -> ROAD CAPACITY
arrow(10.2, sources_y, 5.0, supply_y + 1.0, "#006633")
# TomTom (col 6) -> CONGESTION OUTCOME
arrow(12.2, sources_y, cong_box[0] + cong_box[2] / 2, cong_box[1] + cong_box[3],
      "#663399")

# Cross-check legend annotation — placed in clear space above demand leg
ax.text(7.65, 6.65,
        "(dashed: cross-check\nbilateral vs multilateral)",
        ha="center", fontsize=7.5, style="italic", color="#996600",
        bbox=dict(boxstyle="round,pad=0.20", fc="#fffbe6",
                  ec="#996600", lw=0.4, alpha=0.95))

# =================== OUTPUTS ROW ================================================
out_y = 0.60
outputs = [
    (0.6, out_y, 4.0, 1.3,
     "Figure 3 - Master chart\n(indexed pop/fleet/road)\n+ Figure 4 (imports series)",
     "#f0f0f0"),
    (5.0, out_y, 3.8, 1.3,
     "Figure 5 (China-Japan share)\n+ Table 3 (acceleration)",
     "#f0f0f0"),
    (9.2, out_y, 2.6, 1.3,
     "TomTom step\n(2024-2025)",
     "#f0f0f0"),
]
for x, y, w, h, label, color in outputs:
    box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05",
                          fc=color, ec="gray", lw=1.0, alpha=0.85)
    ax.add_patch(box)
    ax.text(x + w / 2, y + h / 2, label, ha="center", va="center",
            fontsize=8.5, style="italic")

ax.text(0.3, 2.10, "OUTPUTS", ha="left", fontsize=9, fontweight="bold", color="#444")

# Demand-side and supply-side feeds into outputs
def gray_arrow(x1, y1, x2, y2):
    a = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="->", mutation_scale=11,
                        color="gray", lw=1.0, alpha=0.6)
    ax.add_patch(a)


gray_arrow(1.6, demand_y, 2.6, out_y + 1.3)   # DEMAND -> Fig 3 box
gray_arrow(4.2, demand_y, 6.9, out_y + 1.3)   # IMPORTS -> Fig 5 + Table 3 box
gray_arrow(6.8, demand_y, 6.9, out_y + 1.3)   # STOCK   -> Fig 5 + Table 3 box
gray_arrow(4.2, supply_y, 2.6, out_y + 1.3)   # ROAD CAPACITY -> Fig 3 box
gray_arrow(cong_box[0] + cong_box[2] / 2, cong_box[1],
           10.5, out_y + 1.3)                  # CONGESTION -> TomTom box

plt.tight_layout()
plt.savefig(OUT, dpi=300, bbox_inches="tight")
plt.close()
print(f"Wrote {OUT}")
