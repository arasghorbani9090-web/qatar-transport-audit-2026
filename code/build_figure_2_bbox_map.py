import sys, io
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.lines import Line2D
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

qatar = [
    (50.80, 24.55), (50.85, 24.50), (51.05, 24.49), (51.30, 24.65),
    (51.45, 24.80), (51.60, 24.91), (51.62, 24.95), (51.65, 25.10),
    (51.62, 25.25), (51.55, 25.30), (51.53, 25.40), (51.55, 25.50),
    (51.55, 25.65), (51.55, 25.80), (51.58, 25.95), (51.60, 26.05),
    (51.55, 26.13), (51.40, 26.16), (51.30, 26.15), (51.20, 26.10),
    (51.10, 26.05), (51.05, 25.95), (51.00, 25.80), (50.95, 25.60),
    (50.90, 25.40), (50.85, 25.20), (50.78, 25.00), (50.78, 24.85),
    (50.78, 24.70), (50.80, 24.55),
]
qx, qy = zip(*qatar)

bbox = [51.30, 25.10, 51.70, 25.55]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 7.5),
                                gridspec_kw={'width_ratios': [1, 1.2]})

ax1.set_facecolor('#e6f2ff')
ax1.fill(qx, qy, color='#f5e8c8', ec='#8b6f47', lw=1.5, zorder=2)
ax1.fill([50.70, 51.30, 51.30, 50.70],
         [24.49, 24.49, 24.40, 24.40],
         color='#e8d5a0', ec='#8b6f47', lw=1.0, zorder=1)
ax1.text(51.00, 24.43, 'SAUDI ARABIA', ha='center', va='center',
         fontsize=8, color='#666', style='italic')
ax1.text(50.65, 26.05, 'BAHRAIN\n(off-map NW)', ha='center', va='center',
         fontsize=7, color='#666', style='italic',
         bbox=dict(boxstyle='round,pad=0.2', fc='#e8d5a0', ec='none', alpha=0.7))

rect = Rectangle((bbox[0], bbox[1]), bbox[2] - bbox[0], bbox[3] - bbox[1],
                 fill=False, ec='red', lw=2.5, zorder=5)
ax1.add_patch(rect)
ax1.fill([bbox[0], bbox[2], bbox[2], bbox[0]],
         [bbox[1], bbox[1], bbox[3], bbox[3]],
         color='red', alpha=0.10, zorder=4)

munis_left = [
    (51.53, 25.29, 'Doha', 9, 'black'),
    (51.42, 25.30, 'Al Rayyan', 8, '#444'),
    (51.50, 25.55, 'Lusail', 7, '#444'),
    (51.60, 25.17, 'Al Wakrah', 7, '#444'),
    (51.50, 25.69, 'Umm Salal', 7, '#444'),
    (51.50, 25.93, 'Al Khor', 8, '#444'),
    (51.10, 25.42, 'Al Shahaniya', 7, '#444'),
    (51.20, 26.10, 'Madinat ash Shamal', 7, '#444'),
    (51.58, 24.96, 'Mesaieed', 7, '#444'),
]
for lon, lat, name, fs, color in munis_left:
    ax1.plot(lon, lat, 'o', color=color, ms=4, zorder=6)
    ax1.text(lon + 0.02, lat + 0.02, name, fontsize=fs, color=color, zorder=7)

ax1.text(50.85, 26.10, 'N', ha='center', fontsize=14,
         fontweight='bold', color='#444')
ax1.plot([50.83, 50.83 + 50 / 111], [24.55, 24.55], 'k-', lw=2)
ax1.text(50.83 + 25 / 111, 24.50, '50 km', fontsize=8, ha='center', color='#444')

ax1.set_xlim(50.65, 51.78)
ax1.set_ylim(24.38, 26.22)
ax1.set_xlabel('Longitude (deg E)', fontsize=10)
ax1.set_ylabel('Latitude (deg N)', fontsize=10)
ax1.set_title('Left - State of Qatar with Doha bbox overlay\n'
              'bbox: [51.30, 25.10, 51.70, 25.55] (about 40 x 50 km)',
              fontsize=10.5, loc='left')
ax1.grid(alpha=0.25)
ax1.set_aspect(1 / 0.91)

ax2.set_facecolor('#e6f2ff')
ax2.fill(qx, qy, color='#f5e8c8', ec='#8b6f47', lw=1.2, zorder=2)
rect2 = Rectangle((bbox[0], bbox[1]), bbox[2] - bbox[0], bbox[3] - bbox[1],
                  fill=False, ec='red', lw=3, zorder=10)
ax2.add_patch(rect2)

roads = [
    ([(51.53, 25.30), (51.52, 25.40), (51.50, 25.50), (51.50, 25.55)], 'orange'),
    ([(51.50, 25.27), (51.48, 25.30), (51.50, 25.33), (51.55, 25.32),
      (51.55, 25.28), (51.50, 25.27)], 'orange'),
    ([(51.55, 25.25), (51.45, 25.27), (51.35, 25.30)], 'darkorange'),
    ([(51.65, 25.20), (51.42, 25.15), (51.35, 25.30), (51.42, 25.45),
      (51.60, 25.43), (51.65, 25.30), (51.65, 25.20)], 'darkorange'),
    ([(51.65, 25.30), (51.55, 25.30), (51.43, 25.32)], 'orange'),
    ([(51.50, 25.45), (51.50, 25.55), (51.50, 25.80)], 'orange'),
    ([(51.55, 25.25), (51.60, 25.18), (51.62, 25.10)], 'darkorange'),
]
for path, color in roads:
    xs, ys = zip(*path)
    ax2.plot(xs, ys, color=color, lw=2, alpha=0.85, zorder=5)

# Marker (lon, lat), Label (offset, position), font size, colour, bold
munis_bbox = [
    (51.53, 25.29, (0.013, -0.020), 'DOHA (city centre)', 10, 'black', True),
    (51.42, 25.30, (-0.090, 0.000), 'Al Rayyan', 9, 'black', False),
    (51.50, 25.55, (0.013, 0.012), 'Lusail', 9, 'black', True),
    (51.60, 25.17, (0.013, 0.012), 'Al Wakrah', 9, 'black', False),
    (51.50, 25.43, (0.013, 0.012), 'Education City\n/ West Bay', 8, '#222', False),
    (51.62, 25.27, (0.013, -0.010), "Hamad Int'l\nAirport", 7, '#222', False),
    (51.40, 25.20, (0.013, 0.012), 'Industrial Area', 7, '#444', False),
]
for lon, lat, (dx, dy), name, fs, color, bold in munis_bbox:
    ax2.plot(lon, lat, 'o', color=color, ms=5, zorder=8)
    if bold:
        ax2.text(lon + dx, lat + dy, name, fontsize=fs, color=color,
                 fontweight='bold', zorder=9,
                 bbox=dict(boxstyle='round,pad=0.2', fc='white', ec=color,
                           alpha=0.90, lw=0.5))
    else:
        ax2.text(lon + dx, lat + dy, name, fontsize=fs, color=color, zorder=9)

# Doha Bay polygon repositioned NE of city centre so it does not overlap the
# Lusail Expressway corridor; label placed inside the bay polygon.
ax2.fill([51.555, 51.585, 51.580, 51.550],
         [25.305, 25.320, 25.355, 25.345],
         color='#cce5ff', alpha=0.85, zorder=3)
ax2.text(51.570, 25.328, 'Doha\nBay', fontsize=7, ha='center', va='center',
         color='#1a3a66', style='italic', fontweight='bold', zorder=4)

ax2.text(51.32, 25.535, 'N', ha='center', fontsize=13,
         fontweight='bold', color='#444')
ax2.plot([51.31, 51.31 + 10 / 111], [25.13, 25.13], 'k-', lw=2)
ax2.text(51.31 + 5 / 111, 25.115, '10 km', fontsize=8, ha='center', color='#444')

legend_lines = [
    Line2D([0], [0], color='orange', lw=2, label='Expressway corridor'),
    Line2D([0], [0], color='darkorange', lw=2, label='Arterial / ring road'),
]
ax2.legend(handles=legend_lines, loc='lower right', fontsize=8, framealpha=0.9)

ax2.set_xlim(51.29, 51.71)
ax2.set_ylim(25.09, 25.56)
ax2.set_xlabel('Longitude (deg E)', fontsize=10)
ax2.set_ylabel('Latitude (deg N)', fontsize=10)
ax2.set_title('Right - Detail of Doha bbox\n'
              'Major municipalities + schematic road corridors '
              '(OSM-extracted segments are quantified in section 3.3)',
              fontsize=10.5, loc='left')
ax2.grid(alpha=0.25)
ax2.set_aspect(1 / 0.91)

fig.suptitle('Figure 2 - Study area: State of Qatar (left) and Doha bounding box (right)\n'
             'bbox covers Doha proper, Al Rayyan, Al Wakrah, Lusail; '
             'excludes Al Khor, Mesaieed, and the rest of the State',
             fontsize=12, fontweight='bold', y=1.02)

plt.tight_layout()
plt.subplots_adjust(left=0.05, right=0.97, top=0.88, bottom=0.10, wspace=0.18)
out = r'C:\Users\Aras\bybit_hft_engine\.claude\worktrees\dreamy-gould-96f675\data\analysis\FIGURE_2_study_area_bbox_map.png'
plt.savefig(out, dpi=300, bbox_inches='tight', pad_inches=0.10)
plt.close()
print('Wrote', out)
