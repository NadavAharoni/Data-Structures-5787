# Generate the quickselect figures, one picture per click (the slides stack them with .r-stack + .fragment):
#   media/quickselect/select_{k}.svg  the median of [5, 6, 1, 8, 3, 7, 2, 4] (k = 4): before and after each partition
# The steps are computed by running partition_lomuto from code/quick_sort.py.
# Run from any folder, e.g. from the repo root:  python slides/figure-scripts/make_quickselect_svg.py
# It prints the Markdown for the stack, to paste into slides/data-structures-slides.md.

import os
import sys
from pathlib import Path

os.chdir(Path(__file__).resolve().parent.parent)   # the slides folder: the media/... paths below are the deck's paths
sys.path.insert(0, "../code")   # code/quick_sort.py, next to the slides folder
from quick_sort import partition_lomuto  # noqa: E402

START = [5, 6, 1, 8, 3, 7, 2, 4]
K = len(START) // 2
OUT_DIR = "media/quickselect"

ACTIVE, DROPPED, PIVOT, FOUND = "#dbe6f6", "#eeeeee", "#ffd27f", "#c8ead5"
INK, TAKE, GREY = "#1f3a68", "#2e8b57", "#999999"

W, H = 760, 240
CW, CH = 70, 56
X0 = (W - len(START) * CW) // 2
Y0 = 80


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
            f'font-family="Consolas, monospace" font-size="26">\n<rect width="{W}" height="{H}" fill="#ffffff"/>\n'
            + "\n".join(body) + "\n</svg>\n")


def frame(a, lo, hi, placed, pivot_index=None, found=None, text=""):
    """lo, hi: the range still searched; placed: indexes of pivots already in their final place;
    pivot_index: the pivot about to be used (before partition) or just placed (after)."""
    body = [f'<text x="{X0 + k * CW + CW / 2}" y="{Y0 - 12}" text-anchor="middle" font-size="16" fill="{GREY}">{k}</text>'
            for k in range(len(a))]
    for k, v in enumerate(a):
        x = X0 + k * CW
        stroke, width, color = INK, 1.5, "#000000"
        if k == found:
            fill, stroke, width = FOUND, TAKE, 4
        elif k == pivot_index:
            fill, width = PIVOT, 3
        elif k in placed or not lo <= k < hi:
            fill, stroke, color = DROPPED, GREY, GREY
        else:
            fill = ACTIVE
        body.append(f'<rect x="{x}" y="{Y0}" width="{CW}" height="{CH}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')
        body.append(f'<text x="{x + CW / 2}" y="{Y0 + CH / 2 + 9}" text-anchor="middle" fill="{color}">{v}</text>')
    # The range still searched: a bracket under a[lo:hi]
    if hi - lo > 0 and found is None:
        y = Y0 + CH + 10
        x1, x2 = X0 + lo * CW + 4, X0 + hi * CW - 4
        body.append(f'<path d="M {x1} {y} L {x1} {y + 8} L {x2} {y + 8} L {x2} {y}" fill="none" stroke="{INK}" stroke-width="2"/>')
        body.append(f'<text x="{(x1 + x2) / 2}" y="{y + 32}" text-anchor="middle" font-size="18" fill="{INK}">'
                    f'a[{lo}:{hi}]</text>')
    # k: an arrow above index k
    x = X0 + K * CW + CW / 2
    body.append(f'<text x="{x}" y="{Y0 - 52}" text-anchor="middle" font-size="18" fill="{TAKE}">k = {K}</text>')
    body.append(f'<path d="M {x} {Y0 - 30} L {x - 7} {Y0 - 44} L {x + 7} {Y0 - 44} Z" fill="{TAKE}"/>')
    body.append(f'<text x="{W / 2}" y="{H - 16}" text-anchor="middle" font-size="20" fill="{INK}">{esc(text)}</text>')
    return svg(body)


def frames():
    a = START[:]
    lo, hi = 0, len(a)
    placed = set()
    result = [frame(a, lo, hi, placed, hi - 1,
                    text=f"Find the item at index k = {K} of the sorted list. Pivot: {a[hi - 1]}.")]
    while True:
        p = partition_lomuto(a, lo, hi)
        if p == K:
            result.append(frame(a, lo, hi, placed, found=p,
                                text=f"Pivot {a[p]} lands at index {p} = k: found. The median is {a[p]}."))
            return result
        placed.add(p)
        if K < p:
            text = f"Pivot {a[p]} lands at index {p} > k: the answer is on the left."
            hi = p
        else:
            text = f"Pivot {a[p]} lands at index {p} < k: the answer is on the right."
            lo = p + 1
        result.append(frame(a, lo, hi, placed, p, text=text))
        result.append(frame(a, lo, hi, placed, hi - 1, text=f"Search only a[{lo}:{hi}]. Pivot: {a[hi - 1]}."))


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    for name in os.listdir(OUT_DIR):
        if name.endswith(".svg"):
            os.remove(os.path.join(OUT_DIR, name))
    lines = ["::: {.r-stack}"]
    for k, text in enumerate(frames()):
        path = f"{OUT_DIR}/select_{k:02d}.svg"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        if k > 0:
            lines.append("")             # one image per paragraph: each one is a layer of the stack
        fragment = "" if k == 0 else ".fragment "
        lines.append(f"![]({path}){{{fragment}width=100%}}")
    lines.append(":::")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
