"""Figure 5 - Japan vs China share of Qatar passenger-vehicle imports (HS8703), 2010-2026.

Embedded title MUST match the manuscript numbering (Figure 5).
"""
import os, sys, io
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

BASE = r"C:\Users\Aras\bybit_hft_engine\.claude\worktrees\dreamy-gould-96f675\data\analysis"

share = pd.read_csv(os.path.join(BASE, "qatar_imports_japan_china_share.csv"))

fig, ax = plt.subplots(figsize=(11, 6), dpi=300)
s = share.sort_values("year").reset_index(drop=True)
ax.plot(s["year"], s["japan_share_pct"], "o-", color="#bc002d", lw=2.2, ms=7,
        label="Japan share of HS8703 imports")
ax.plot(s["year"], s["china_share_pct"], "s-", color="#FFD700", lw=2.2, ms=7,
        markeredgecolor="black", label="China share of HS8703 imports")
ax.axvline(2020, color="gray", ls=":", alpha=0.6)
ax.axvline(2022, color="black", ls="--", alpha=0.8)
ax.text(2020.05, 47, "First crossover\n(2020: narrow)",
        fontsize=9, color="gray", style="italic")
ax.text(2022.05, 47, "Structural break\n(2022: China sustains lead)",
        fontsize=10, color="black", fontweight="bold")
ax.text(2025.6, 31, "2026\n(Jan-Apr)", fontsize=8,
        ha="center", style="italic", color="gray")
ax.axvspan(2014, 2021, alpha=0.10, color="orange",
           label="World-Cup-era expressway programme")
ax.set_xlabel("Year", fontsize=11)
ax.set_ylabel("Share of HS8703 vehicle imports (%)", fontsize=11)
ax.set_title("Figure 5 - Japan vs China share of Qatar passenger-vehicle imports (HS8703), 2010-2026\n"
             "China overtakes Japan in 2020 (narrow), structural break in 2022; reaches 44-46% by 2025",
             fontsize=11.5, loc="left")
ax.legend(loc="upper left", fontsize=9.5)
ax.grid(alpha=0.3)
ax.set_xticks(range(2010, 2027))
ax.tick_params(axis="x", rotation=45)
ax.set_ylim(0, 55)
plt.tight_layout()
out = os.path.join(BASE, "FIGURE_5_japan_china_share.png")
plt.savefig(out, dpi=300, bbox_inches="tight")
plt.close()
print(f"Wrote {out}")
