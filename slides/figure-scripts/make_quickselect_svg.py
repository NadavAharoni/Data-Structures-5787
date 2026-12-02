# Generate the quickselect figures, one picture per click (the slides stack them with .r-stack + .fragment):
#   media/quickselect/select_{k}.svg     the median of [5, 6, 1, 8, 3, 7, 2, 4] (k = 4): before and after each partition
#   media/quickselect_20/select_{k}.svg  the same for 20 numbers from 1-100 (k = 10)
#   media/quickselect_idea/idea_{k}.svg  the idea, with the list as a bar (as in "Quicksort: the idea")
# The steps are computed by running partition_lomuto from code/quick_sort.py.
# Run from any folder, e.g. from the repo root:  python slides/figure-scripts/make_quickselect_svg.py
# It prints the Markdown for the stacks, to paste into the slides.

import os
import sys
from pathlib import Path

os.chdir(Path(__file__).resolve().parent.parent)   # the slides folder: the media/... paths below are the deck's paths
sys.path.insert(0, "../code")   # code/quick_sort.py, next to the slides folder
from quick_sort import partition_lomuto  # noqa: E402

ACTIVE, DROPPED, PIVOT, FOUND = "#ffffff", "#eeeeee", "#ffd27f", "#c8ead5"
SMALL, LARGE = "#dbe6f6", "#fde3c8"                 # after partition: <= pivot, > pivot (as in the quicksort slides)
INK, TAKE, GREY = "#1f3a68", "#2e8b57", "#999999"

# Each example: the list, its output folder, and its layout (sizes in pixels, fonts: the values, the indexes,
# the labels "k = ..." and "a[lo:hi]", the caption). The longer list has narrower cells and a wider picture;
# its fonts are larger because the picture is scaled down more to fit the slide.
EXAMPLES = [
    dict(start=[5, 6, 1, 8, 3, 7, 2, 4], out_dir="media/quickselect",
         w=760, h=240, cw=70, ch=56, y0=80, font=26, index_font=16, label_font=18, caption_font=20),
    # random.Random(83).sample(range(1, 101), 20): pivots land left of k, right of k, left of k, then at k
    dict(start=[64, 59, 12, 17, 49, 5, 7, 84, 28, 25, 23, 40, 11, 53, 20, 46, 39, 72, 26, 61],
         out_dir="media/quickselect_20",
         w=1000, h=250, cw=48, ch=56, y0=84, font=26, index_font=17, label_font=20, caption_font=24),
]


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(L, body):
    w, h = L["w"], L["h"]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'font-family="Consolas, monospace" font-size="{L["font"]}">\n<rect width="{w}" height="{h}" fill="#ffffff"/>\n'
            + "\n".join(body) + "\n</svg>\n")


def frame(L, a, lo, hi, placed, pivot_index=None, found=None, split=None, text=""):
    """L: the layout; lo, hi: the range still searched; placed: indexes of pivots already in their final place;
    pivot_index: the pivot about to be used (before partition) or just placed (after);
    split: after partition, the place of the pivot: the items of a[lo:hi] on its left are blue, on its right orange."""
    cw, ch, y0 = L["cw"], L["ch"], L["y0"]
    x0 = (L["w"] - len(a) * cw) // 2
    k_index = len(a) // 2
    body = [f'<text x="{x0 + k * cw + cw / 2}" y="{y0 - 12}" text-anchor="middle" font-size="{L["index_font"]}" '
            f'fill="{GREY}">{k}</text>' for k in range(len(a))]
    for k, v in enumerate(a):
        x = x0 + k * cw
        stroke, width, color = INK, 1.5, "#000000"
        if k == found:
            fill, stroke, width = FOUND, TAKE, 4
        elif k == pivot_index:
            fill, width = PIVOT, 3
        elif k in placed or not lo <= k < hi:
            fill, stroke, color = DROPPED, GREY, GREY
        elif split is not None:
            fill = SMALL if k < split else LARGE
        else:
            fill = ACTIVE
        body.append(f'<rect x="{x}" y="{y0}" width="{cw}" height="{ch}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')
        body.append(f'<text x="{x + cw / 2}" y="{y0 + ch / 2 + 9}" text-anchor="middle" fill="{color}">{v}</text>')
    # The range still searched: a bracket under a[lo:hi]
    if hi - lo > 0 and found is None:
        y = y0 + ch + 10
        x1, x2 = x0 + lo * cw + 4, x0 + hi * cw - 4
        body.append(f'<path d="M {x1} {y} L {x1} {y + 8} L {x2} {y + 8} L {x2} {y}" fill="none" stroke="{INK}" stroke-width="2"/>')
        body.append(f'<text x="{(x1 + x2) / 2}" y="{y + 32}" text-anchor="middle" font-size="{L["label_font"]}" fill="{INK}">'
                    f'a[{lo}:{hi}]</text>')
    # k: an arrow above index k
    x = x0 + k_index * cw + cw / 2
    body.append(f'<text x="{x}" y="{y0 - 52}" text-anchor="middle" font-size="{L["label_font"]}" fill="{TAKE}">k = {k_index}</text>')
    body.append(f'<path d="M {x} {y0 - 30} L {x - 7} {y0 - 44} L {x + 7} {y0 - 44} Z" fill="{TAKE}"/>')
    body.append(f'<text x="{L["w"] / 2}" y="{L["h"] - 16}" text-anchor="middle" font-size="{L["caption_font"]}" '
                f'fill="{INK}">{esc(text)}</text>')
    return svg(L, body)


def frames(L):
    """Each round: the part searched (no pivot yet), the pivot, partition, then the part we continue with
    (which is the part searched in the next round)."""
    a = L["start"][:]
    K = len(a) // 2
    lo, hi = 0, len(a)
    placed = set()
    result = [frame(L, a, lo, hi, placed, text=f"Find the item at index k = {K} of the sorted list. Search a[{lo}:{hi}].")]
    while True:
        result.append(frame(L, a, lo, hi, placed, hi - 1, text=f"The pivot: the last item, a[{hi - 1}] = {a[hi - 1]}."))
        p = partition_lomuto(a, lo, hi)
        if p == K:
            result.append(frame(L, a, lo, hi, placed, found=p, split=p,
                                text=f"partition: pivot {a[p]} goes to a[{p}], and {p} = k: found!"))
            return result
        result.append(frame(L, a, lo, hi, placed, p, split=p, text=f"partition: pivot {a[p]} goes to a[{p}]."))
        placed.add(p)
        if K < p:
            hi = p
            text = f"{p} > k: the answer is on the left. Continue with a[{lo}:{hi}]."
        else:
            lo = p + 1
            text = f"{p} < k: the answer is on the right. Continue with a[{lo}:{hi}]."
        result.append(frame(L, a, lo, hi, placed, split=p, text=text))


def make(L):
    out_dir = L["out_dir"]
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        if name.endswith(".svg"):
            os.remove(os.path.join(out_dir, name))
    lines = ["::: {.r-stack}"]
    for k, text in enumerate(frames(L)):
        path = f"{out_dir}/select_{k:02d}.svg"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        if k > 0:
            lines.append("")             # one image per paragraph: each one is a layer of the stack
        fragment = "" if k == 0 else ".fragment "
        lines.append(f"![]({path}){{{fragment}width=100%}}")
    lines.append(":::")
    print("\n".join(lines))


def idea_frames():
    """The idea, with the list as a bar (as in "Quicksort: the idea"): the list and k; after partition, the pivot at a[p];
    since k > p, quick_select continues only into the part after the pivot, and the part before it is never sorted."""
    w, h = 900, 310
    bx0, bx1, by, bh = 70, 830, 50, 56
    px = 298                     # the pivot cell: px .. px + 56
    kx = 560                     # k, inside the part after the pivot
    defs = (f'<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
            f'<path d="M 0 0 L 10 5 L 0 10 Z" fill="{TAKE}"/></marker></defs>')

    def page(body):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
                f'font-family="Consolas, monospace" font-size="26">\n{defs}\n<rect width="{w}" height="{h}" fill="#ffffff"/>\n'
                + "\n".join(body) + "\n</svg>\n")

    def box(x1, x2, y, fill, label, stroke=INK, color=INK):
        return [f'<rect x="{x1}" y="{y}" width="{x2 - x1}" height="{bh}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>',
                f'<text x="{(x1 + x2) / 2}" y="{y + bh / 2 + 9}" text-anchor="middle" fill="{color}">{esc(label)}</text>']

    def k_mark():
        return [f'<text x="{kx}" y="{by - 26}" text-anchor="middle" font-size="22" fill="{TAKE}">k</text>',
                f'<path d="M {kx} {by - 6} L {kx - 8} {by - 20} L {kx + 8} {by - 20} Z" fill="{TAKE}"/>']

    def caption(s):
        return f'<text x="{w / 2}" y="{h - 16}" text-anchor="middle" font-size="22" fill="{INK}">{esc(s)}</text>'

    def pivot(fill, stroke=INK, color=INK):
        return [f'<rect x="{px}" y="{by}" width="56" height="{bh}" fill="{fill}" stroke="{stroke}" stroke-width="3"/>',
                f'<text x="{px + 28}" y="{by + bh + 26}" text-anchor="middle" font-size="20" fill="{color}">a[p]</text>']

    result = []
    # 1: the list, and the index k we want
    body = box(bx0, bx1, by, ACTIVE, "the list, in any order") + k_mark()
    body.append(caption("Find the item at index k of the sorted list."))
    result.append(page(body))
    # 2: after partition
    body = (box(bx0, px, by, SMALL, "≤ pivot") + box(px + 56, bx1, by, LARGE, "> pivot") + pivot(PIVOT) + k_mark())
    body.append(caption("Partition: the pivot lands at a[p], its place in the sorted list."))
    result.append(page(body))
    # 3: continue only into the part that holds k
    body = (box(bx0, px, by, DROPPED, "never sorted", stroke=GREY, color=GREY) + box(px + 56, bx1, by, LARGE, "> pivot")
            + pivot(DROPPED, stroke=GREY, color=GREY) + k_mark())
    cx = (px + 56 + bx1) / 2
    body.append(f'<path d="M {cx} {by + bh + 6} L {cx + 24} {by + bh + 76}" stroke="{TAKE}" stroke-width="3" marker-end="url(#arrow)"/>')
    body.append(f'<text x="{cx + 26}" y="{by + bh + 46}" font-size="24" fill="{TAKE}">quick_select</text>')
    body += box(px + 56 + 24, bx1 + 24, by + bh + 84, LARGE, "> pivot")
    body.append(caption("Here k > p: the answer is after the pivot. Continue only there."))
    result.append(page(body))
    return result


def make_idea():
    out_dir = "media/quickselect_idea"
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        if name.endswith(".svg"):
            os.remove(os.path.join(out_dir, name))
    for k, text in enumerate(idea_frames()):
        with open(f"{out_dir}/idea_{k:02d}.svg", "w", encoding="utf-8") as f:
            f.write(text)


def main():
    for L in EXAMPLES:
        make(L)
        print()
    make_idea()


if __name__ == "__main__":
    main()
