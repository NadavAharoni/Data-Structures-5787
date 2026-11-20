# Generate media/insertion_steps/i{i}_{k}.svg: insertion sort of [5, 2, 4, 6, 1, 3],
# one picture per sub-step of step i (take the item out, compare, shift, stop, insert).
# The slides stack the pictures of one step with .r-stack and show them one by one (.fragment).
# Run from any folder, e.g. from the repo root:  python slides/figure-scripts/make_insertion_steps_svg.py
# It prints the Markdown for each step's stack, to paste into slides/data-structures-slides.md.

import os
from pathlib import Path

os.chdir(Path(__file__).resolve().parent.parent)   # the slides folder: the media/... paths below are the deck's paths

STEPS = [1, 2, 3, 5]                 # which values of i get a step-by-step slide
START = [5, 2, 4, 6, 1, 3]
OUT_DIR = "media/insertion_steps"

W, H = 760, 330
CELL_W, CELL_H = 72, 56
X0 = (W - len(START) * CELL_W) // 2
CARD_Y, ROW_Y = 44, 132
SORTED, ITEM, UNSORTED, HOLE = "#dbe6f6", "#ffd27f", "#ffffff", "#f4f4f4"
INK, SHIFT, STOP, GREY = "#1f3a68", "#c0392b", "#2e8b57", "#888888"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def cell_x(k):
    return X0 + k * CELL_W


def frame(values, sorted_len, i, item=None, hole=None, card_at=None, j=None,
          compare=None, arrow=None, inserted=None, message=""):
    """values: the list (None at the hole); compare: (index, color); arrow: (from, to)."""
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
           f'font-family="Consolas, monospace" font-size="24">',
           f'<rect width="{W}" height="{H}" fill="#ffffff"/>']
    # Variables
    variables = f"i = {i}"
    if item is not None:
        variables += f"    item = {item}"
    if j is not None:
        variables += f"    j = {j}"
    out.append(f'<text x="20" y="28" font-size="20" fill="{INK}">{variables}</text>')
    # The item, taken out of the list, floats above the hole
    if card_at is not None:
        x = cell_x(card_at)
        out.append(f'<rect x="{x}" y="{CARD_Y}" width="{CELL_W}" height="{CELL_H}" rx="6" '
                   f'fill="{ITEM}" stroke="{INK}" stroke-width="2"/>')
        out.append(f'<text x="{x + CELL_W / 2}" y="{CARD_Y + 37}" text-anchor="middle">{item}</text>')
        out.append(f'<text x="{x - 8}" y="{CARD_Y + 35}" text-anchor="end" font-size="18" fill="{GREY}">item</text>')
    # Shift arrow from a[j] to the hole on its right
    if arrow is not None:
        x1 = cell_x(arrow[0]) + CELL_W / 2
        x2 = cell_x(arrow[1]) + CELL_W / 2
        y = ROW_Y - 4
        out.append(f'<path d="M {x1} {y} C {x1} {y - 30}, {x2} {y - 30}, {x2} {y - 6}" fill="none" '
                   f'stroke="{SHIFT}" stroke-width="3"/>')
        out.append(f'<path d="M {x2 - 7} {y - 14} L {x2} {y - 2} L {x2 + 7} {y - 14}" fill="none" '
                   f'stroke="{SHIFT}" stroke-width="3"/>')
    # The list
    for k, v in enumerate(values):
        x = cell_x(k)
        if k == hole:
            out.append(f'<rect x="{x}" y="{ROW_Y}" width="{CELL_W}" height="{CELL_H}" fill="{HOLE}" '
                       f'stroke="{GREY}" stroke-width="2" stroke-dasharray="6 4"/>')
            continue
        fill = ITEM if k == inserted else SORTED if k < sorted_len else UNSORTED
        stroke, width = INK, 1.5
        if compare is not None and k == compare[0]:
            stroke, width = compare[1], 4
        out.append(f'<rect x="{x}" y="{ROW_Y}" width="{CELL_W}" height="{CELL_H}" fill="{fill}" '
                   f'stroke="{stroke}" stroke-width="{width}"/>')
        out.append(f'<text x="{x + CELL_W / 2}" y="{ROW_Y + 37}" text-anchor="middle">{v}</text>')
    # Indexes
    for k in range(len(values)):
        out.append(f'<text x="{cell_x(k) + CELL_W / 2}" y="{ROW_Y + CELL_H + 22}" text-anchor="middle" '
                   f'font-size="16" fill="{GREY}">{k}</text>')
    # j pointer (may be -1: left of the list)
    if j is not None:
        x = cell_x(j) + CELL_W / 2
        y = ROW_Y + CELL_H + 32
        out.append(f'<path d="M {x} {y} L {x - 9} {y + 14} L {x + 9} {y + 14} Z" fill="{INK}"/>')
        out.append(f'<text x="{x}" y="{y + 36}" text-anchor="middle" font-size="20" fill="{INK}">j</text>')
    out.append(f'<text x="{W / 2}" y="{H - 16}" text-anchor="middle" font-size="22" fill="{INK}">'
               f'{esc(message)}</text>')
    out.append('</svg>')
    return "\n".join(out) + "\n"


def frames_for_step(a, i):
    """Run step i of insertion sort on a (in place) and return its frames."""
    frames = []
    item = a[i]
    frames.append(frame(a[:], i, i, inserted=i,
                        message=f"a[0:{i}] = {a[:i]} is sorted. Next: insert a[{i}] = {item}."))
    j = i - 1
    shown = a[:]
    shown[i] = None
    frames.append(frame(shown, i + 1, i, item=item, hole=i, card_at=i, j=j,
                        message=f"Take item = {item} out. Start comparing at j = {j}."))
    while j >= 0 and a[j] > item:
        frames.append(frame(shown, i + 1, i, item=item, hole=j + 1, card_at=j + 1, j=j,
                            compare=(j, SHIFT), arrow=(j, j + 1),
                            message=f"a[{j}] = {a[j]} > {item}: shift {a[j]} one place right."))
        a[j + 1] = a[j]
        shown[j + 1] = a[j]
        shown[j] = None
        j -= 1
        frames.append(frame(shown, i + 1, i, item=item, hole=j + 1, card_at=j + 1, j=j,
                            message=f"The hole moved left. j = {j}."))
    if j < 0:
        frames.append(frame(shown, i + 1, i, item=item, hole=0, card_at=0, j=j,
                            message="j = -1: nothing left to compare. Stop."))
    else:
        frames.append(frame(shown, i + 1, i, item=item, hole=j + 1, card_at=j + 1, j=j,
                            compare=(j, STOP),
                            message=f"a[{j}] = {a[j]} ≤ {item}: stop."))
    a[j + 1] = item
    if j + 1 == i:
        message = f"{item} goes back to index {i}: nothing moved. a[0:{i + 1}] is sorted."
    else:
        message = f"a[j + 1] = item: {item} goes to index {j + 1}. a[0:{i + 1}] is sorted."
    frames.append(frame(a[:], i + 1, i, inserted=j + 1, message=message))
    return frames


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    for name in os.listdir(OUT_DIR):
        if name.endswith(".svg"):
            os.remove(os.path.join(OUT_DIR, name))
    a = START[:]
    for i in range(1, len(a)):
        before = a[:]
        frames = frames_for_step(a, i)
        if i not in STEPS:
            continue
        print(f"\n<!-- step i = {i}: {before} -> {a} -->")
        print("::: {.r-stack}")
        for k, svg in enumerate(frames):
            path = f"{OUT_DIR}/i{i}_{k:02d}.svg"
            with open(path, "w", encoding="utf-8") as f:
                f.write(svg)
            fragment = "" if k == 0 else ".fragment "
            if k > 0:
                print()                  # one image per paragraph: each one is a layer of the stack
            print(f"![]({path}){{{fragment}width=100%}}")
        print(":::")


if __name__ == "__main__":
    main()
