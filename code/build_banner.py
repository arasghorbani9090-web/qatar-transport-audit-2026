"""Build a wide GitHub repo banner from Figure 3 (master chart) + Figure 1 (data architecture).

Output: 1920 x 640 px PNG with the two figures side by side, a title bar, and a
publication-quality colour band on the left.
"""
import os, sys, io
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import image as mpimg

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

BASE = r"C:\Users\Aras\bybit_hft_engine\.claude\worktrees\dreamy-gould-96f675\data\analysis"
FIG_CHART = os.path.join(BASE, "MASTER_CHART_v3.png")
FIG_ARCH = os.path.join(BASE, "FIGURE_1_data_architecture.png")
OUT = "/tmp/qatar-transport-audit-2026/images/banner.png"

fig = plt.figure(figsize=(19.2, 6.4), dpi=100)
fig.patch.set_facecolor("#0c2340")  # deep navy

# Title bar (top, 0 to 0.16 vertical)
ax_title = fig.add_axes([0.0, 0.84, 1.0, 0.16])
ax_title.set_facecolor("#0c2340")
ax_title.set_xticks([]); ax_title.set_yticks([])
for s in ax_title.spines.values():
    s.set_visible(False)

ax_title.text(0.025, 0.62,
              "Qatar Transportation Audit, 2015–2026",
              transform=ax_title.transAxes,
              fontsize=26, fontweight="bold", color="white",
              va="center", ha="left")
ax_title.text(0.025, 0.20,
              "Closing a data gap with an official-channel data request  ·  six-source reproducible audit",
              transform=ax_title.transAxes,
              fontsize=13, color="#b8d4ff", style="italic",
              va="center", ha="left")
ax_title.text(0.978, 0.50,
              "Aras Ghorbani  ·  Doha  ·  2026",
              transform=ax_title.transAxes,
              fontsize=12, color="#d0e0ff",
              va="center", ha="right")

# Two image panels below the title bar
# Left: master chart at ~58% width
ax1 = fig.add_axes([0.020, 0.04, 0.56, 0.74])
ax1.imshow(mpimg.imread(FIG_CHART))
ax1.axis("off")

# Right: data architecture at ~38% width
ax2 = fig.add_axes([0.605, 0.04, 0.38, 0.74])
ax2.imshow(mpimg.imread(FIG_ARCH))
ax2.axis("off")

# Save
os.makedirs(os.path.dirname(OUT), exist_ok=True)
plt.savefig(OUT, dpi=120, bbox_inches=None,
            facecolor=fig.get_facecolor(), edgecolor="none")
plt.close()
print(f"Wrote {OUT}: {os.path.getsize(OUT):,} bytes")
