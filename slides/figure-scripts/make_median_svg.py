# Generate the median figures, one picture per click (the slides stack them with .r-stack + .fragment):
#   media/median/median_{k}.svg          20 numbers, the same numbers sorted, the median at index n // 2
#   media/median_average/average_{k}.svg the median and the average on a number line; one number changes (a typo),
#                                        the average jumps, the median stays
#   media/kth/kth_{k}.svg                the item at index k of the sorted list: the median,
#                                        the first quartile and the 90th percentile
# Run from any folder, e.g. from the repo root:  python slides/figure-scripts/make_median_svg.py
# It prints the Markdown for the stacks, to paste into the slides.

import os
from pathlib import Path

os.chdir(Path(__file__).resolve().parent.parent)   # the slides folder: the media/... paths below are the deck's paths

# random.Random(22479).sample(range(10, 1000), 20): sum 9900 (average 495), sorted index 10 is 564,
# the largest is 920; with 9200 instead the sum is 18180, the average 909: more than all the other 19 numbers.
A = [322, 730, 172, 376, 729, 470, 404, 330, 920, 564, 644, 164, 49, 865, 776, 594, 811, 56, 676, 248]
TYPO = (920, 9200)

CELL, FOUND, CHANGED = "#ffffff", "#c8ead5", "#f6c6c6"
INK, TAKE, AVG, BAD, GREY = "#1f3a68", "#2e8b57", "#d9822b", "#c0392b", "#999999"

W = 1000
CW, CH = 48, 52
X0 = (W - len(A) * CW) // 2


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" '
            f'font-family="Consolas, monospace" font-size="24">\n<rect width="{W}" height="{h}" fill="#ffffff"/>\n'
            + "\n".join(body) + "\n</svg>\n")


def text(x, y, s, size=20, fill=INK, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{fill}">{esc(str(s))}</text>'


def row(a, y, label, green=None, changed=None):
    """The list a as a row of cells at height y, with its indexes and a label above it.
    green: the index of the median cell; changed: the index of a cell that changed."""
    body = [text(X0, y - 34, label, size=20, anchor="start")]
    for k, v in enumerate(a):
        x = X0 + k * CW
        fill, stroke, width, size = CELL, INK, 1.5, 24
        if k == green:
            fill, stroke, width = FOUND, TAKE, 4
        if k == changed:
            fill, stroke, width = CHANGED, BAD, 3
        if len(str(v)) > 3:
            size = 19
        body.append(text(x + CW / 2, y - 10, k, size=15, fill=GREY))
        body.append(f'<rect x="{x}" y="{y}" width="{CW}" height="{CH}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')
        body.append(text(x + CW / 2, y + CH / 2 + 8, v, size=size, fill="#000000"))
    return body


def bracket(lo, hi, y, label):
    """A bracket under the cells lo..hi - 1, with a label under it."""
    x1, x2 = X0 + lo * CW + 4, X0 + hi * CW - 4
    return [f'<path d="M {x1} {y} L {x1} {y + 8} L {x2} {y + 8} L {x2} {y}" fill="none" stroke="{INK}" stroke-width="2"/>',
            text((x1 + x2) / 2, y + 30, label)]


def median_frames():
    n = len(A)
    s = sorted(A)
    m = n // 2
    h = 380
    ya, yb = 60, 175
    result = []
    # 1: the numbers
    body = row(A, ya, "a") + [text(W / 2, h - 30, "20 numbers. Which one is in the middle?", size=24)]
    result.append(svg(h, body))
    # 2: sorted
    body = row(A, ya, "a") + row(s, yb, "sorted(a)") + [text(W / 2, h - 30, "The same numbers, sorted.", size=24)]
    result.append(svg(h, body))
    # 3: the median, in both rows; 10 items before it, 9 after it
    body = (row(A, ya, "a", green=A.index(s[m])) + row(s, yb, "sorted(a)", green=m)
            + bracket(0, m, yb + CH + 10, f"{m} items") + bracket(m + 1, n, yb + CH + 10, f"{n - m - 1} items")
            + [text(W / 2, h - 50, f"The median: index n // 2 = {m} of the sorted list, {s[m]}.", size=24),
               text(W / 2, h - 18, f"n = {n} is even: two middle items, {s[m - 1]} and {s[m]}. We take the upper one.", size=20)])
    result.append(svg(h, body))
    return result


KTH = "#dbe6f6"


def kth_frames():
    """The sorted numbers with the median, then the first quartile and the 90th percentile:
    each one is the item at some index k of the sorted list.
    (The minimum and the maximum, k = 0 and k = n - 1, were left out: not usually thought of as percentiles.)"""
    n = len(A)
    s = sorted(A)
    h = 270
    y = 110
    # (k, name, formula, above the row?, text-anchor of the label)
    marks = [(n // 2, "median", f"k = n // 2 = {n // 2}", True, "middle"),
             (n // 4, "first quartile", f"k = n // 4 = {n // 4}", True, "middle"),
             (9 * n // 10, "90th percentile", f"k = 9 * n // 10 = {9 * n // 10}", True, "end")]
    captions = [[f"The median: the item at index n // 2 of the sorted list, {s[n // 2]}."],
                [f"The first quartile: a quarter of the items come before it ({n // 4} of {n}).",
                 f"The 90th percentile: 90% of the items come before it ({9 * n // 10} of {n})."]]
    shown = [1, 3]   # how many marks each frame shows
    result = []
    for count, caption in zip(shown, captions):
        body = row(s, y, "sorted(a)", green=n // 2)
        for k, name, formula, above, anchor in marks[:count]:
            x = X0 + k * CW
            if k != n // 2:
                body.append(f'<rect x="{x}" y="{y}" width="{CW}" height="{CH}" fill="{KTH}" stroke="{INK}" stroke-width="3"/>')
                body.append(text(x + CW / 2, y + CH / 2 + 8, s[k], size=24, fill="#000000"))
            color = TAKE if k == n // 2 else INK
            tx = {"start": x, "middle": x + CW / 2, "end": x + CW}[anchor]
            if above:
                body.append(f'<path d="M {x + CW / 2} {y - 24} L {x + CW / 2 - 7} {y - 36} L {x + CW / 2 + 7} {y - 36} Z" fill="{color}"/>')
                body.append(text(tx, y - 72, name, size=20, fill=color, anchor=anchor))
                body.append(text(tx, y - 48, formula, size=18, fill=color, anchor=anchor))
            else:
                body.append(text(tx, y + CH + 28, name, size=20, fill=color, anchor=anchor))
                body.append(text(tx, y + CH + 52, formula, size=18, fill=color, anchor=anchor))
        for i, line in enumerate(caption):
            body.append(text(W / 2, h - 50 + 32 * i if len(caption) > 1 else h - 30, line, size=22))
        result.append(svg(h, body))
    return result


# The number line: 0..1000, and a broken piece on the right for a number beyond it
AX0, AX1 = 40, 860
BEYOND_X = 950


def ax(v):
    return AX0 + (AX1 - AX0) * v / 1000 if v <= 1000 else BEYOND_X


def number_line(values, y):
    """A dot for each value above an axis at height y; dots that would overlap are stacked."""
    body = [f'<line x1="{AX0}" y1="{y}" x2="{AX1 + 20}" y2="{y}" stroke="{INK}" stroke-width="2"/>']
    for t in range(0, 1001, 100):
        x = ax(t)
        body.append(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y + 7}" stroke="{INK}" stroke-width="1.5"/>')
        body.append(text(x, y + 26, t, size=17, fill=GREY))
    if max(values) > 1000:   # the axis is broken: //, then a short piece for the number beyond 1000
        xb = AX1 + 35
        body.append(f'<path d="M {xb - 10} {y + 8} L {xb - 2} {y - 8} M {xb - 2} {y + 8} L {xb + 6} {y - 8}" '
                    f'stroke="{INK}" stroke-width="2" fill="none"/>')
        body.append(f'<line x1="{xb + 15}" y1="{y}" x2="{BEYOND_X + 20}" y2="{y}" stroke="{INK}" stroke-width="2"/>')
        body.append(text(BEYOND_X, y + 26, max(values), size=17, fill=GREY))
    levels = []   # (x, level) of the dots drawn so far
    for v in sorted(values):
        x = ax(v)
        level = 0
        while any(abs(x - px) < 15 and pl == level for px, pl in levels):
            level += 1
        levels.append((x, level))
        color = BAD if v > 1000 else INK
        body.append(f'<circle cx="{x}" cy="{y - 11 - 16 * level}" r="7" fill="{color}"/>')
    return body


def marker(v, y_axis, y_label, label, color, side):
    """A dashed line at value v from the height of its label (above the dots) down to the axis.
    side: "start" puts the label right of the line, "end" left of it, so no line crosses another marker's label."""
    x = ax(v)
    dx = 8 if side == "start" else -8
    return [f'<line x1="{x}" y1="{y_label - 18}" x2="{x}" y2="{y_axis}" stroke="{color}" stroke-width="3" stroke-dasharray="6 4"/>',
            text(x + dx, y_label, label, size=22, fill=color, anchor=side)]


def average_frames():
    n = len(A)
    h = 400
    yc, y_axis = 50, 300
    m = n // 2
    result = []
    for step in range(3):
        a = A if step < 2 else [TYPO[1] if v == TYPO[0] else v for v in A]
        s = sorted(a)
        changed = s.index(TYPO[1]) if step == 2 else None
        avg = sum(a) / n
        body = row(s, yc, "sorted", green=m, changed=changed) + number_line(a, y_axis)
        body += marker(s[m], y_axis, y_axis - 100, f"median {s[m]}", TAKE, "start")
        if step >= 1:
            body += marker(avg, y_axis, y_axis - 130, f"average {avg:g}", AVG, "end")
        if step == 0:
            caption = f"The median: {m} numbers below it, {n - m - 1} above it."
        elif step == 1:
            caption = f"The average: {sum(a)} / {n} = {avg:g}."
        else:
            caption = f"A typo: {TYPO[0]} → {TYPO[1]}. The average: {sum(a)} / {n} = {avg:g}. The median stays."
        body.append(text(W / 2, h - 16, caption, size=24))
        result.append(svg(h, body))
    return result


def make(out_dir, name, frames):
    os.makedirs(out_dir, exist_ok=True)
    for f in os.listdir(out_dir):
        if f.endswith(".svg"):
            os.remove(os.path.join(out_dir, f))
    lines = ["::: {.r-stack}"]
    for k, content in enumerate(frames):
        path = f"{out_dir}/{name}_{k:02d}.svg"
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        if k > 0:
            lines.append("")             # one image per paragraph: each one is a layer of the stack
        fragment = "" if k == 0 else ".fragment "
        lines.append(f"![]({path}){{{fragment}width=100%}}")
    lines.append(":::")
    print("\n".join(lines))
    print()


def main():
    make("media/median", "median", median_frames())
    make("media/median_average", "average", average_frames())
    make("media/kth", "kth", kth_frames())


if __name__ == "__main__":
    main()
