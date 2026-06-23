"""Figure 4 - Annual vehicle imports HS8703 (primary) + HS8704 (supplementary), 2010-2026.

Embedded title MUST match the manuscript numbering (Figure 4).
"""
import os, sys, io
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

BASE = r"C:\Users\Aras\bybit_hft_engine\.claude\worktrees\dreamy-gould-96f675\data\analysis"

yearly = pd.read_csv(os.path.join(BASE, "qatar_imports_psa_official_yearly.csv"))
hs8703 = yearly[yearly["hs4"] == 8703].sort_values("year").reset_index(drop=True)
hs8704 = yearly[yearly["hs4"] == 8704].sort_values("year").reset_index(drop=True)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 8), sharex=True, dpi=300)

ax1.bar(hs8703["year"], hs8703["qty_vehicles"], color="steelblue", edgecolor="navy",
        label="HS8703 (passenger cars, primary)")
ax1.axvspan(2014, 2021, alpha=0.10, color="orange",
            label="World-Cup-era expressway programme (2014-2021)")
v2024 = int(hs8703[hs8703["year"] == 2024]["qty_vehicles"].iloc[0])
v2025 = int(hs8703[hs8703["year"] == 2025]["qty_vehicles"].iloc[0])
v2026 = int(hs8703[hs8703["year"] == 2026]["qty_vehicles"].iloc[0])
pct = (v2025 - v2024) / v2024 * 100
# Annotation moved to a clear empty region (around 2017-2018, mid-height) with
# a longer arrow reaching the 2025 bar. This avoids overlap with the upper-right
# legend and with the World-Cup shading legend handle.
ax1.annotate(f"+{v2025-v2024:,} vehicles\n(+{pct:.1f}% YoY)",
             xy=(2025, v2025), xytext=(2017.5, 115000),
             arrowprops=dict(arrowstyle="->", color="red", lw=1.5,
                             connectionstyle="arc3,rad=-0.20"),
             fontsize=10, color="darkred", fontweight="bold", ha="center",
             bbox=dict(boxstyle="round,pad=0.3", fc="white",
                       ec="darkred", lw=0.6, alpha=0.95))
ax1.text(2026, v2026 + 5000, "2026\n(Jan-Apr only)", fontsize=8,
         ha="center", style="italic", color="gray")
ax1.set_ylabel("HS8703 imports (vehicles/year)", fontsize=11)
ax1.set_title("Figure 4 - Annual vehicle imports into Qatar by HS classification, 2010-2026\n"
              "PSA Foreign Trade microdata (NPC Request #318) - 2026 partial (Jan-Apr only)",
              fontsize=12, loc="left")
# Legend moved to upper-left to vacate the upper-right area where the 2025 bar sits.
ax1.legend(loc="upper left", fontsize=9, framealpha=0.95)
ax1.grid(axis="y", alpha=0.3)
ax1.set_ylim(0, 150000)

ax2.bar(hs8704["year"], hs8704["qty_vehicles"], color="indianred", edgecolor="darkred",
        label="HS8704 (goods vehicles, supplementary)")
ax2.axvspan(2014, 2021, alpha=0.10, color="orange")
ax2.set_xlabel("Year", fontsize=11)
ax2.set_ylabel("HS8704 imports (vehicles/year)", fontsize=11)
ax2.legend(loc="upper right", fontsize=9)
ax2.grid(axis="y", alpha=0.3)
ax2.set_xticks(range(2010, 2027))
ax2.tick_params(axis="x", rotation=45)

plt.tight_layout()
out = os.path.join(BASE, "FIGURE_4_imports_hs8703_hs8704.png")
plt.savefig(out, dpi=300, bbox_inches="tight")
plt.close()
print(f"Wrote {out}")
