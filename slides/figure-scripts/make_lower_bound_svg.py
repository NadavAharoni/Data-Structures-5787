# Generate the figures of "Sorting: a lower bound":
#   media/lower_bound_guess/   guessing a number from 1 to 8 with yes/no questions: 2 questions are not enough, 3 are (leftover slides)
#   media/lower_bound_orders/  the 3! = 6 possible inputs [a, b, c], as bars, each with its sorted order
#   media/lower_bound_halving/ each comparison splits the permutations still possible in two; the larger group is at least half
#   media/decision_tree/       a decision tree for 3 items, with the permutations still possible at each node, level by level
#   media/lower_bound_leaves/  a binary tree of height h has at most 2^h leaves
#   media/lower_bound_factors/ the factors of 16!: the larger half are each >= 8
# Run from any folder, e.g. from the repo root:  python slides/figure-scripts/make_lower_bound_svg.py

import os
from itertools import permutations
from pathlib import Path

os.chdir(Path(__file__).resolve().parent.parent)   # the slides folder: the media/... paths below are the deck's paths

PLAIN, NEW, BAD, CURRENT, SORTED = "#dbe6f6", "#c8ead5", "#f8c8c8", "#ffd27f", "#eeeeee"
INK, TAKE, GREY, RED, HOT = "#1f3a68", "#2e8b57", "#999999", "#c0392b", "#d08a00"
W = 1000


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(body, w, h):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'font-family="Consolas, monospace" font-size="24">\n<rect width="{w}" height="{h}" fill="#ffffff"/>\n'
            + "\n".join(body) + "\n</svg>\n")


def caption(text, h):
    return f'<text x="{W / 2}" y="{h - 14}" text-anchor="middle" font-size="22" fill="{INK}">{esc(text)}</text>'


def box(x, y, text, fill, stroke, bw=110, bh=44):
    return [f'<rect x="{x - bw / 2}" y="{y - bh / 2}" width="{bw}" height="{bh}" rx="10" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="2"/>',
            f'<text x="{x}" y="{y + 8}" text-anchor="middle">{esc(text)}</text>']


def edge(x1, y1, x2, y2, label=None):
    body = [f'<line x1="{x1}" y1="{y1 + 22}" x2="{x2}" y2="{y2 - 22}" stroke="{INK}" stroke-width="2"/>']
    if label:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        dx = -30 if x2 < x1 else 30
        body.append(f'<text x="{mx + dx}" y="{my + 6}" text-anchor="middle" font-size="18" fill="{GREY}">{label}</text>')
    return body


def guess_frames():
    """Numbers 1..8. Question at node (d, p): 'is it <= m?' where m splits the range of the node in half."""
    h = 420
    ys = [50, 150, 250, 350]
    for depth in (2, 3):
        body = []

        def node(d, p, lo, hi):          # the numbers lo..hi are still possible
            x = W * (p + 0.5) / 2 ** d
            if d == depth:
                if lo == hi:
                    body.extend(box(x, ys[d], str(lo), NEW, TAKE, bw=70))
                else:
                    body.extend(box(x, ys[d], f"{lo} or {hi}", BAD, RED, bw=120))
                return
            mid = (lo + hi) // 2
            body.extend(box(x, ys[d], f"≤ {mid} ?", PLAIN, INK, bw=100))
            for side, (a, b) in enumerate([(lo, mid), (mid + 1, hi)]):
                x2 = W * (2 * p + side + 0.5) / 2 ** (d + 1)
                body.extend(edge(x, ys[d], x2, ys[d + 1], ["yes", "no"][side] if d == 0 else None))
                node(d + 1, 2 * p + side, a, b)

        node(0, 0, 1, 8)
        text = ("2 questions: only 4 different answers for 8 numbers. We cannot tell 1 from 2."
                if depth == 2 else "3 questions: 8 answers, one for each number. log₂ 8 = 3.")
        body.append(caption(text, h))
        yield svg(body, W, h)


ORDERS = ["".join(p) for p in permutations("abc")]      # "bca": the sorted order is b, c, a


def orders_frames():
    """The 6 possible inputs [a, b, c]: the bars in the order of the array, and under them the sorted order."""
    h = 260
    body = []
    gw = W / 6
    base = 150
    for k, order in enumerate(ORDERS):
        x0 = k * gw + gw / 2 - (3 * 34 - 6) / 2
        for i, item in enumerate("abc"):
            bh = 40 * (order.index(item) + 1)
            x = x0 + i * 34
            body.append(f'<rect x="{x}" y="{base - bh}" width="28" height="{bh}" fill="{PLAIN}" stroke="{INK}" stroke-width="1.5"/>')
            body.append(f'<text x="{x + 14}" y="{base + 26}" text-anchor="middle" font-size="22">{item}</text>')
        body.extend(box(k * gw + gw / 2, base + 70, " < ".join(order), NEW, TAKE, bw=140, bh=40))
    yield svg(body, W, h)


def halving_frames():
    """A bar of n! permutations; each comparison splits what is left into "yes" and "no", and we stay with the larger group."""
    rows = 4
    x0, width, bh, dy = 20, 600, 46, 84
    h = 20 + (rows - 1) * dy + bh + 14
    labels = ["n! permutations", "1 comparison: at least n!/2", "2 comparisons: at least n!/4", "3 comparisons: at least n!/8"]
    shares = [(0.55, True), (0.42, False), (0.58, True)]        # the share of "yes", and whether "yes" is the larger group
    body = [f'<rect x="{x0}" y="20" width="{width}" height="{bh}" fill="{CURRENT}" stroke="{INK}" stroke-width="1.5"/>',
            f'<text x="{x0 + width + 24}" y="{20 + bh / 2 + 7}" font-size="21" fill="{INK}">{labels[0]}</text>']
    yield svg(body, W, h)
    lo, hi = x0, x0 + width
    for k, (share, yes_larger) in enumerate(shares, start=1):
        y = 20 + k * dy
        cut = lo + share * (hi - lo)
        body.append(f'<path d="M {lo} {y - dy + bh} L {lo} {y} M {hi} {y - dy + bh} L {hi} {y}" stroke="{GREY}" '
                    f'stroke-width="1.5" stroke-dasharray="5 5"/>')
        for x1, x2, word, larger in [(lo, cut, "yes", yes_larger), (cut, hi, "no", not yes_larger)]:
            fill, color = (CURRENT, "#000000") if larger else (SORTED, GREY)
            body.append(f'<rect x="{x1:.1f}" y="{y}" width="{x2 - x1:.1f}" height="{bh}" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>')
            body.append(f'<text x="{(x1 + x2) / 2:.1f}" y="{y + bh / 2 + 8}" text-anchor="middle" font-size="22" fill="{color}">{word}</text>')
        body.append(f'<text x="{x0 + width + 24}" y="{y + bh / 2 + 7}" font-size="21" fill="{INK}">{labels[k]}</text>')
        lo, hi = (lo, cut) if yes_larger else (cut, hi)
        assert (hi - lo) >= width / 2 ** k                      # the larger group: at least half each time
        yield svg(body, W, h)


def decision_tree_frames():
    """A decision tree for [a, b, c] (the comparisons of insertion sort), one more level in each frame.
    Every node shows the permutations that are still possible there; a leaf has only one."""
    ys = [48, 168, 288, 396]
    h = 430
    xs = {"": 500, "y": 250, "n": 750, "yy": 90, "yn": 375, "ny": 625, "nn": 870,
          "yny": 305, "ynn": 445, "nny": 803, "nnn": 937}        # the path of answers: x
    questions = {"": "ab", "y": "bc", "n": "ac", "yn": "ac", "nn": "bc"}
    edges, boxes = [[] for _ in ys], [[] for _ in ys]

    def node(path, left):
        d, x = len(path), xs[path]
        y = ys[d]
        if path not in questions:
            assert len(left) == 1, (path, left)
            boxes[d].extend(box(x, y, " ".join(left[0]), NEW, TAKE, bw=110))
            return
        p, q = questions[path]
        bw, bh = max(140, 56 * len(left) + 24), 72
        boxes[d].append(f'<rect x="{x - bw / 2}" y="{y - bh / 2}" width="{bw}" height="{bh}" rx="10" fill="{PLAIN}" '
                        f'stroke="{INK}" stroke-width="2"/>')
        boxes[d].append(f'<text x="{x}" y="{y - 6}" text-anchor="middle">{p} ≤ {q} ?</text>')
        boxes[d].append(f'<text x="{x}" y="{y + 24}" text-anchor="middle" font-size="20" fill="{TAKE}">{"  ".join(left)}</text>')
        yes = [o for o in left if o.index(p) < o.index(q)]
        for answer, group in [("y", yes), ("n", [o for o in left if o not in yes])]:
            child = path + answer
            x2, top = xs[child], ys[d + 1] - (36 if child in questions else 22)
            edges[d + 1].append(f'<line x1="{x}" y1="{y + bh / 2}" x2="{x2}" y2="{top}" stroke="{INK}" stroke-width="2"/>')
            mx, my = (x + x2) / 2, (y + bh / 2 + top) / 2
            side = -1 if x2 < x else 1
            edges[d + 1].append(f'<text x="{mx + side * 14}" y="{my - 4}" text-anchor="{"end" if side < 0 else "start"}" '
                                f'font-size="18" fill="{GREY}">{"yes" if answer == "y" else "no"}</text>')
            node(child, group)

    node("", ORDERS)
    for d in range(len(ys)):
        yield svg(sum(edges[:d + 1], []) + sum(boxes[:d + 1], []), W, h)


def leaves_frames():
    h = 380
    r = 18
    TW = 780                        # the width of the tree; the labels go on its right
    ys = [40, 120, 200, 280]
    body = []
    for d in range(4):
        for p in range(2 ** d):
            x = TW * (p + 0.5) / 2 ** d
            if d < 3:
                for side in range(2):
                    x2 = TW * (2 * p + side + 0.5) / 2 ** (d + 1)
                    body.append(f'<line x1="{x}" y1="{ys[d]}" x2="{x2}" y2="{ys[d + 1]}" stroke="{INK}" stroke-width="2"/>')
        for p in range(2 ** d):
            x = TW * (p + 0.5) / 2 ** d
            fill, stroke = (NEW, TAKE) if d == 3 else (PLAIN, INK)
            body.append(f'<circle cx="{x}" cy="{ys[d]}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
    for d, label in enumerate(["1 node", "2 nodes", "4 nodes", "8 = 2³ leaves"]):
        body.append(f'<text x="{TW + 20}" y="{ys[d] + 7}" font-size="20" fill="{INK}">{label}</text>')
    body.append(caption("Each level has at most twice the nodes of the level above: at most 2^h leaves.", h))
    yield svg(body, W, h)


def factors_frames():
    n = 16
    h = 400
    unit = 18
    bw = 46
    base = 330
    x0 = (W - n * bw) / 2
    body = []
    for k in range(1, n + 1):
        x = x0 + (k - 1) * bw
        fill, stroke = (CURRENT, HOT) if k > n // 2 else (PLAIN, INK)
        body.append(f'<rect x="{x + 4}" y="{base - unit * k}" width="{bw - 8}" height="{unit * k}" fill="{fill}" '
                    f'stroke="{stroke}" stroke-width="1.5"/>')
        body.append(f'<text x="{x + bw / 2}" y="{base + 24}" text-anchor="middle" font-size="18">{k}</text>')
    y8 = base - unit * (n // 2)
    body.append(f'<line x1="{x0}" y1="{y8}" x2="{x0 + n * bw}" y2="{y8}" stroke="{RED}" stroke-width="2" stroke-dasharray="8 6"/>')
    body.append(f'<text x="{x0 - 8}" y="{y8 + 6}" text-anchor="end" font-size="20" fill="{RED}">8</text>')
    body.append(caption("16! = 1 · 2 ⋯ 16 ≥ 9 · 10 ⋯ 16 ≥ 8⁸: the 8 larger factors are each ≥ 8.", h))
    yield svg(body, W, h)


def write(out_dir, name, frames):
    os.makedirs(out_dir, exist_ok=True)
    for name_old in os.listdir(out_dir):
        if name_old.endswith(".svg"):
            os.remove(os.path.join(out_dir, name_old))
    lines = ["::: {.r-stack}"]
    for k, text in enumerate(frames):
        path = f"{out_dir}/{name}_{k:02d}.svg"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        if k > 0:
            lines.append("")
        lines.append(f"![]({path}){{{'' if k == 0 else '.fragment '}width=100%}}")
    lines.append(":::")
    print("\n".join(lines))
    print()


def main():
    write("media/lower_bound_guess", "guess", guess_frames())
    write("media/lower_bound_orders", "orders", orders_frames())
    write("media/lower_bound_halving", "halving", halving_frames())
    write("media/decision_tree", "tree_3", decision_tree_frames())
    write("media/lower_bound_leaves", "leaves", leaves_frames())
    write("media/lower_bound_factors", "factors", factors_frames())


if __name__ == "__main__":
    main()
