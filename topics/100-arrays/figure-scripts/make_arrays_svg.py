# Figures of the arrays deck, in ../media/.  Run from any folder:  python topics/100-arrays/figure-scripts/make_arrays_svg.py
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent))
from svgkit import *

MEDIA = HERE.parent / "media"
W = 960


def fig(name, height, parts):
    save(MEDIA / f"{name}.svg", W, height, parts)


def cells(x, y, values, w=80, h=60, fill=WHITE, fills=None, index=False, size=24):
    out = []
    for i, v in enumerate(values):
        f = fills[i] if fills else fill
        out.append(rect(x + i * w, y, w, h, f, label=v, size=size))
        if index:
            out.append(text(x + i * w + w / 2, y + h + 28, i, 20, GREY))
    return out


# Memory: numbered bytes
p = []
for i in range(12):
    p.append(rect(60 + i * 70, 50, 70, 60))
    p.append(text(95 + i * 70, 140, 1000 + i, 18, GREY))
p.append(text(925, 88, "...", 28, GREY))
fig("memory", 170, p)

# An array: one block of equal slots
p = cells(240, 30, [17, 4, 25, 8, 12, 30], index=True)
fig("array", 130, p)

# Address of a[i]
p = cells(240, 60, [17, 4, 25, 8, 12, 30], fills=[WHITE] * 3 + [YELLOW] + [WHITE] * 2, index=True)
for i in range(6):
    p.append(text(240 + i * 80, 40, 1000 + 8 * i, 18, GREY, "start"))
fig("address", 160, p)

# Array of structs: the data is inside the array
p = []
people = [("Curie", 1898), ("Noether", 1915), ("Franklin", 1952)]
for i, (name, year) in enumerate(people):
    x = 120 + i * 240
    p += [rect(x, 40, 160, 60, BLUE, label=name), rect(x + 160, 40, 80, 60, BLUE, label=year, size=22),
          rect(x, 40, 240, 60, "none", width=5), text(x + 120, 135, i, 20, GREY)]
fig("structs", 160, p)

# Array of references: the data is somewhere else
p = cells(360, 20, ["•"] * 3, index=False)
for i, x in enumerate([90, 360, 650]):
    name, year = people[i]
    p += [arrow(400 + i * 80, 50, x + 120, 180), rect(x, 180, 160, 60, BLUE, label=name),
          rect(x + 160, 180, 80, 60, BLUE, label=year, size=22)]
fig("references", 260, p)

# A Python list holding different types
p = cells(360, 20, ["•"] * 3)
for i, (x, w, label) in enumerate([(120, 200, '"Noether"'), (400, 160, "1915"), (640, 160, "3.5")]):
    p += [arrow(400 + i * 80, 50, x + w / 2, 180), rect(x, 180, w, 60, BLUE, label=label)]
fig("mixed", 260, p)

# Two slots, one object; after appending 3
for name, inner in (("shared_1", [1, 2]), ("shared_2", [1, 2, 3])):
    p = [text(300, 60, "a", 28, anchor="end")] + cells(320, 20, ["•", "•"])
    p += [text(300, 215, "x", 28, anchor="end"), arrow(312, 205, 398, 205)]
    p += cells(400, 180, inner, fills=[BLUE] * 2 + [YELLOW] * (len(inner) - 2))
    p += [arrow(360, 50, 420, 178), arrow(440, 50, 450, 178)]
    fig(name, 260, p)

# Integers in array.array and in a list
p = [text(200, 62, "numbers", 24, anchor="end")] + cells(230, 25, [10, 20, 30], w=120, fill=BLUE)
p += [text(200, 182, "a", 24, anchor="end")] + cells(230, 145, ["•"] * 3, w=120)
for i, v in enumerate([10, 20, 30]):
    p += [arrow(290 + i * 120, 175, 340 + i * 180, 270), rect(290 + i * 180, 270, 100, 55, BLUE, label=v)]
fig("ints", 345, p)

# Appending to a full array, step by step
OTHER = "#e8e8e8"


def grow_frame(n, old, new, mark=None, freed=False):
    p = []
    p += cells(80, 40, old, fill=BLUE if not freed else PALE,
               fills=None if mark is None else [YELLOW if i == mark else BLUE for i in range(4)])
    p.append(rect(400, 40, 240, 60, OTHER, GREY, label="other data", size=20))
    if new is not None:
        p += cells(80, 190, new, fills=[BLUE if v != "" else WHITE for v in new]
                   if mark is None else [YELLOW if i == mark else (BLUE if v != "" else WHITE) for i, v in enumerate(new)],
                   index=True)
    fig(f"grow_{n}", 290, p)


old = [17, 4, 25, 8]
grow_frame(0, old, None)
grow_frame(1, old, [""] * 8)
for k in range(4):
    grow_frame(2 + k, old, old[:k + 1] + [""] * (7 - k), mark=k)
grow_frame(6, old, old + [12] + [""] * 3, mark=4)
grow_frame(7, [""] * 4, old + [12] + [""] * 3, freed=True)

# Doubling: the capacities; yellow = copied into this block, blue = appended
p = []
y = 20
for cap in (1, 2, 4, 8, 16):
    p.append(text(150, y + 30, cap, 24, anchor="end"))
    for i in range(cap):
        p.append(rect(180 + i * 45, y, 45, 44, YELLOW if i < cap // 2 else BLUE))
    y += 62
fig("doubling", 330, p)

# Length and capacity
p = cells(160, 50, [17, 4, 25, 8, 12, "", "", ""])
p += [f'<path d="M160 36 v-10 h400 v10" fill="none" stroke="{INK}" stroke-width="2"/>', text(360, 18, "length = 5", 22),
      f'<path d="M160 124 v10 h640 v-10" fill="none" stroke="{INK}" stroke-width="2"/>', text(480, 162, "capacity = 8", 22)]
fig("capacity", 180, p)

# What a resize copies
p = []
for i in range(3):
    p += [rect(60 + i * 280, 30, 280, 60, BLUE, label="100 bytes", size=22),
          arrow(200 + i * 280, 92, 200 + i * 280, 158),
          rect(60 + i * 280, 160, 280, 60, BLUE, label="100 bytes", size=22)]
fig("copy_structs", 240, p)
p = cells(360, 30, ["•"] * 3) + cells(360, 160, ["•"] * 3)
for i in range(3):
    p += [arrow(385 + i * 80, 92, 385 + i * 80, 158), rect(120 + i * 290, 280, 150, 55, BLUE, label="100 bytes", size=20),
          arrow(415 + i * 80, 205, 195 + i * 290, 278)]
fig("copy_references", 345, p)

# A pointer to an item, after the block has moved
p = cells(200, 30, ["", "", ""], w=160, fill=PALE) + cells(200, 190, ["Curie", "Noether", "Franklin"], w=160, fill=BLUE)
p += [text(60, 140, "p", 30), arrow(80, 125, 355, 92, RED)]
fig("dangling", 270, p)

# Scanning: one read from memory brings a whole block of 64 bytes
p = cells(160, 40, [10, 20, 30, 40, 50, 60, 70, 80], fill=BLUE)
p.append(rect(154, 34, 652, 72, "none", GREEN, width=4))
fig("cache_structs", 130, p)
p = cells(160, 20, ["•"] * 8)
spots = [(520, 200), (60, 250), (760, 190), (300, 280), (650, 280), (170, 190), (420, 250), (830, 270)]
for i, (x, y) in enumerate(spots):
    p += [arrow(200 + i * 80, 55, x + 40, y), rect(x, y, 80, 45, BLUE, label=(i + 1) * 10, size=20)]
fig("cache_references", 340, p)

# Insert at the front of an array: shift everything first
base = [17, 4, 25, 8]
states = [(base + [""], None), ([17, 4, 25, 8, 8], 4), ([17, 4, 25, 25, 8], 3), ([17, 4, 4, 25, 8], 2),
          ([17, 17, 4, 25, 8], 1), ([99, 17, 4, 25, 8], 0)]
for n, (values, mark) in enumerate(states):
    p = cells(280, 20, values, fills=[YELLOW if i == mark else WHITE for i in range(5)], index=True)
    fig(f"insert_front_{n}", 120, p)
print("done")
