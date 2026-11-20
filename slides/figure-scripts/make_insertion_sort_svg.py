# Generate media/insertion_sort.svg: insertion sort of [5, 2, 4, 6, 1, 3], one row per step.
# Run from any folder, e.g. from the repo root:  python slides/figure-scripts/make_insertion_sort_svg.py

import os
from pathlib import Path

os.chdir(Path(__file__).resolve().parent.parent)   # the slides folder: the media/... paths below are the deck's paths

CELL_W, CELL_H, ROW_GAP = 52, 44, 14
X0, Y0 = 130, 20
SORTED, INSERTED, UNSORTED = "#dbe6f6", "#ffd27f", "#ffffff"

a = [5, 2, 4, 6, 1, 3]
rows = [("start", a[:], 1, None)]           # (label, list, length of sorted prefix, index of inserted item)
for i in range(1, len(a)):
    item = a[i]
    j = i - 1
    while j >= 0 and a[j] > item:
        a[j + 1] = a[j]
        j -= 1
    a[j + 1] = item
    rows.append((f"i = {i}", a[:], i + 1, j + 1))

height = Y0 + len(rows) * (CELL_H + ROW_GAP) + 30
width = X0 + len(a) * CELL_W + 20
out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
       f'viewBox="0 0 {width} {height}" font-family="Consolas, monospace" font-size="20">']
for r, (label, values, prefix, inserted) in enumerate(rows):
    y = Y0 + r * (CELL_H + ROW_GAP)
    out.append(f'<text x="10" y="{y + 29}" font-size="18" fill="#1f3a68">{label}</text>')
    for k, v in enumerate(values):
        x = X0 + k * CELL_W
        fill = INSERTED if k == inserted else SORTED if k < prefix else UNSORTED
        out.append(f'<rect x="{x}" y="{y}" width="{CELL_W}" height="{CELL_H}" fill="{fill}" stroke="#1f3a68"/>')
        out.append(f'<text x="{x + CELL_W / 2}" y="{y + 29}" text-anchor="middle" fill="#000">{v}</text>')
y = Y0 + len(rows) * (CELL_H + ROW_GAP) + 12
out.append(f'<rect x="{X0}" y="{y - 13}" width="16" height="16" fill="{SORTED}" stroke="#1f3a68"/>')
out.append(f'<text x="{X0 + 24}" y="{y}" font-size="15" fill="#555">sorted part</text>')
out.append(f'<rect x="{X0 + 140}" y="{y - 13}" width="16" height="16" fill="{INSERTED}" stroke="#1f3a68"/>')
out.append(f'<text x="{X0 + 164}" y="{y}" font-size="15" fill="#555">just inserted</text>')
out.append('</svg>')

with open("media/insertion_sort.svg", "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")
