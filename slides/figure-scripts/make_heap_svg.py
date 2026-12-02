# Generate the heap figures, one picture per click (the slides stack them with .r-stack + .fragment).
# Most frames draw a tree above its list; some draw the list alone, as in last year's heap sort deck.
#   media/heap_list/        a heap is a list: arcs from each item to its children, level by level; the list cut into levels
#   media/heap_words/       root, parent, children, leaf, levels, height on one tree
#   media/heap_array/       the tree and the list, levels in colors; the parent and children of a[1]
#   media/heap_why/         why left(i) = 2i + 1: the nodes before a[5] in its level, and their children
#   media/heap_height/      complete trees of 8, 15 and 16 items: the height
#   media/heap_check/       a max-heap, a list that is not one, where the second largest and the smallest can be
#   media/heap_sift_down/   sift_down(a, 0, n) for [3, 14, 12, 10, 8, 9, 7, 2, 6, 5]
#   media/heap_sift_path/   the longest path of sift_down: one swap per level
#   media/heap_build_order/ build_heap: the leaves, and the order of the parents
#   media/heap_build/       build_heap([6, 3, 9, 1, 8, 2, 7, 5, 4, 10])
#   media/heap_build_cost/  how far each item can move down in build_heap (15 items)
#   media/heap_sort_idea/   heap sort on the list alone: the heap shrinks, the sorted part grows
#   media/heap_sort/        the second part of heap sort, from the heap build_heap made
#   media/heap_sift_up/     heap_push(a, 15): sift_up from the new leaf
#   media/heap_pop/         heap_pop(a): swap the root with the last item, pop it, sift_down
#   media/heap_merge/       merge_k([[2, 9, 14], [1, 5, 6, 20], [3, 4, 18]]) with a min-heap
# The steps are computed by running the same loops as code/heap_sort.py and code/priority_queue.py
# (checked against them at the end of each function).
# Run from any folder, e.g. from the repo root:  python slides/figure-scripts/make_heap_svg.py
# It prints the Markdown for the stacks, to paste into the slides.

import heapq
import os
import sys
from pathlib import Path

os.chdir(Path(__file__).resolve().parent.parent)   # the slides folder: the media/... paths below are the deck's paths
sys.path.insert(0, "../code")   # code/heap_sort.py, next to the slides folder
from heap_sort import build_heap, heap_pop, heap_push, heap_sort, is_max_heap, sift_down  # noqa: E402
from priority_queue import merge_k  # noqa: E402

PLAIN, SORTED, CURRENT, NEW, BAD, WHITE = "#dbe6f6", "#eeeeee", "#ffd27f", "#c8ead5", "#f8c8c8", "#ffffff"
INK, TAKE, GREY, RED, HOT = "#1f3a68", "#2e8b57", "#999999", "#c0392b", "#d08a00"
LEVEL_COLORS = ["#dbe6f6", "#c8ead5", "#ffe3b3", "#ead9f2", "#f6d5d5"]
LEVEL_INK = ["#1f3a68", "#2e8b57", "#b86e00", "#7a3e9d", "#a33"]

W, H = 1000, 500
R = 25                       # node radius
TREE_Y0, LEVEL_DY = 46, 76   # y of the root, distance between levels
CW, CH, ARRAY_Y = 60, 52, 374
GAP = 26                     # heap sort: the space between the heap and the sorted part of the list
FONT = 24


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(body, w=W, h=H):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'font-family="Consolas, monospace" font-size="{FONT}">\n<rect width="{w}" height="{h}" fill="#ffffff"/>\n'
            + "\n".join(body) + "\n</svg>\n")


def caption(text, h, y=None):
    y = h - 14 if y is None else y
    return f'<text x="{W / 2}" y="{y}" text-anchor="middle" font-size="22" fill="{INK}">{esc(text)}</text>'


def level(i):
    d = 0
    while i >= 2 ** (d + 1) - 1:
        d += 1
    return d


def node_xy(i, y0=TREE_Y0, dy=LEVEL_DY, x0=0, width=W):
    d = level(i)
    p = i - (2 ** d - 1)
    return x0 + width * (p + 0.5) / 2 ** d, y0 + d * dy


# ---------- the list ----------

def cell_xs(size, n, gap):
    """x of each cell; with gap, the cells a[n:] (the sorted part) are moved right."""
    extra = GAP if gap and n < size else 0
    x0 = (W - size * CW - extra) / 2
    return [x0 + i * CW + (extra if i >= n else 0) for i in range(size)]


def list_body(a, y, n=None, fills=None, strokes=None, gap=False, arcs=(), index=True):
    """The list a as a row of cells at height y. arcs: (i, j, color) or (i, j, color, both) under the list,
    with an arrow head at j (and at i too when both)."""
    n = len(a) if n is None else n
    fills, strokes = fills or {}, strokes or {}
    xs = cell_xs(len(a), n, gap)
    body = []
    for i, v in enumerate(a):
        x = xs[i]
        fill = fills.get(i, SORTED if i >= n else PLAIN)
        stroke = strokes.get(i, GREY if i >= n else INK)
        width = 4 if i in strokes else 1.5
        color = GREY if i >= n and i not in fills else "#000000"
        if index:
            body.append(f'<text x="{x + CW / 2}" y="{y - 10}" text-anchor="middle" font-size="16" fill="{GREY}">{i}</text>')
        body.append(f'<rect x="{x}" y="{y}" width="{CW}" height="{CH}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')
        body.append(f'<text x="{x + CW / 2}" y="{y + CH / 2 + 8}" text-anchor="middle" fill="{color}">{v}</text>')
    for arc in arcs:
        i, j, color = arc[:3]
        both = len(arc) > 3 and arc[3]
        x1, x2 = xs[i] + CW / 2, xs[j] + CW / 2
        ya = y + CH + 4
        depth = min(40, 14 + 7 * abs(j - i))   # long arcs stay flat, above the caption
        body.append(f'<path d="M {x1} {ya + (6 if both else 0)} C {x1} {ya + depth}, {x2} {ya + depth}, {x2} {ya + 6}" '
                    f'fill="none" stroke="{color}" stroke-width="2.5"/>')
        body.append(f'<path d="M {x2} {ya} L {x2 - 6} {ya + 11} L {x2 + 6} {ya + 11} Z" fill="{color}"/>')
        if both:
            body.append(f'<path d="M {x1} {ya} L {x1 - 6} {ya + 11} L {x1 + 6} {ya + 11} Z" fill="{color}"/>')
    return body


def children_arcs(i, n, larger=None):
    """Arcs from a[i] to its children in a[0:n]; the larger child's arc in green."""
    return [(i, k, TAKE if k == larger else INK) for k in (2 * i + 1, 2 * i + 2) if k < n]


# ---------- the tree ----------

def tree_body(a, n=None, fills=None, strokes=None, labels=None, hot=None, badges=None, y0=TREE_Y0, dy=LEVEL_DY):
    """The list a as a tree of circles. labels: {i: text} instead of the index next to a node.
    hot: {child index: text}: the edge to its parent drawn thick, with the text next to it.
    badges: {i: text} written under a node, in orange."""
    n = len(a) if n is None else n
    fills, strokes, labels, hot, badges = fills or {}, strokes or {}, labels or {}, hot or {}, badges or {}
    body = []
    for i in range(1, len(a)):
        (x1, y1), (x2, y2) = node_xy((i - 1) // 2, y0, dy), node_xy(i, y0, dy)
        if i in hot:
            body.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{HOT}" stroke-width="6"/>')
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            dx = -16 if x2 < x1 else 16
            anchor = "end" if x2 < x1 else "start"
            body.append(f'<text x="{mx + dx}" y="{my}" text-anchor="{anchor}" font-size="20" fill="{HOT}">{esc(hot[i])}</text>')
            continue
        style = f'stroke="{GREY}" stroke-dasharray="6 5"' if i >= n else f'stroke="{INK}"'
        body.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" {style} stroke-width="2"/>')
    for i, v in enumerate(a):
        x, y = node_xy(i, y0, dy)
        fill = fills.get(i, SORTED if i >= n else PLAIN)
        stroke = strokes.get(i, GREY if i >= n else INK)
        width = 4 if i in strokes else 1.5
        color = GREY if i >= n and i not in fills else "#000000"
        body.append(f'<circle cx="{x}" cy="{y}" r="{R}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')
        body.append(f'<text x="{x}" y="{y + 8}" text-anchor="middle" fill="{color}">{v}</text>')
        label = labels.get(i, str(i))
        # The index: on the outer side of the node, away from the edge to its parent (left children: on the left)
        if i % 2 == 1:
            body.append(f'<text x="{x - R - 4}" y="{y - R + 6}" text-anchor="end" font-size="16" fill="{GREY}">{esc(label)}</text>')
        else:
            body.append(f'<text x="{x + R + 4}" y="{y - R + 6}" font-size="16" fill="{GREY}">{esc(label)}</text>')
        if i in badges:
            body.append(f'<text x="{x}" y="{y + R + 20}" text-anchor="middle" font-size="18" font-weight="bold" '
                        f'fill="{HOT}">{esc(badges[i])}</text>')
    return body


def box_tree_body(count, texts=None, fills=None, strokes=None, hot_edges=(), y0=40, dy=72, bw=56, bh=40,
                  x0=0, width=W, font=FONT):
    """count items as a tree of boxes: each level is a slice of the list, each box under its parent.
    hot_edges: child indexes whose edge to the parent is drawn thick and green."""
    texts, fills, strokes = texts or {}, fills or {}, strokes or {}
    body = []
    for i in range(1, count):
        (x1, y1), (x2, y2) = node_xy((i - 1) // 2, y0, dy, x0, width), node_xy(i, y0, dy, x0, width)
        style = f'stroke="{TAKE}" stroke-width="4"' if i in hot_edges else f'stroke="{GREY}" stroke-width="1.5"'
        body.append(f'<line x1="{x1}" y1="{y1 + bh / 2}" x2="{x2}" y2="{y2 - bh / 2}" {style}/>')
    for i in range(count):
        x, y = node_xy(i, y0, dy, x0, width)
        fill = fills.get(i, LEVEL_COLORS[level(i)])
        stroke = strokes.get(i, INK)
        line = 4 if i in strokes else 1.5
        body.append(f'<rect x="{x - bw / 2}" y="{y - bh / 2}" width="{bw}" height="{bh}" fill="{fill}" '
                    f'stroke="{stroke}" stroke-width="{line}"/>')
        if i in texts:
            body.append(f'<text x="{x}" y="{y + font / 3}" text-anchor="middle" font-size="{font}">{esc(str(texts[i]))}</text>')
    return body


def frame(a, n=None, fills=None, strokes=None, text="", array=True, arcs=(), labels=None, h=H,
          gap=False, hot=None, badges=None, extra=()):
    """The tree, and under it the list (array=True). a[n:] is drawn grey: no longer in the heap."""
    body = tree_body(a, n, fills, strokes, labels, hot, badges)
    if array:
        body += list_body(a, ARRAY_Y, n, fills, strokes, gap, arcs)
    body += list(extra)
    body.append(caption(text, h))
    return svg(body, W, h)


def list_frame(a, n=None, fills=None, strokes=None, text="", arcs=(), gap=False, y=110, h=260, extra=()):
    """The list alone."""
    body = list_body(a, y, n, fills, strokes, gap, arcs) + list(extra)
    body.append(caption(text, h))
    return svg(body, W, h)


# ---------- the frames ----------

HEAP = [6, 3, 9, 1, 8, 2, 7, 5, 4, 10]
build_heap(HEAP)                              # [10, 8, 9, 5, 6, 2, 7, 1, 4, 3]
BY_LEVEL = {i: LEVEL_COLORS[level(i)] for i in range(len(HEAP))}


def heap_list_frames():
    """As in last year's deck: the list first, then the arcs to the children, level by level."""
    a = HEAP[:]
    y = 50
    yield list_frame(a, text="A heap is a list.", y=y, h=H)
    texts = ["a[0] is the root. Its children: a[1] and a[2].",
             "The next 4 items are the children of a[1] and a[2].",
             "The next 8 are their children: here only 3, the last level may be partial."]
    for d, text in enumerate(texts):
        arcs = []
        for i in range(2 ** d - 1, 2 ** (d + 1) - 1):
            arcs += [(i, k, LEVEL_INK[d + 1]) for k in (2 * i + 1, 2 * i + 2) if k < len(a)]
        fills = {i: LEVEL_COLORS[level(i)] for i in range(min(len(a), 2 ** (d + 2) - 1))}
        yield list_frame(a, fills=fills, arcs=arcs, text=text, y=y, h=H)
    body = list_body(a, y, fills=BY_LEVEL)
    body += box_tree_body(len(a), texts=dict(enumerate(a)), y0=200, dy=74)
    body.append(caption("Cut the list into levels of 1, 2, 4, 8, ... items: a tree.", H))
    yield svg(body)


def heap_words_frames():
    a = HEAP[:]
    h = 400
    extra = []
    # root
    x0, y0 = node_xy(0)
    extra.append(f'<text x="{x0 - 120}" y="{y0 + 8}" text-anchor="end" font-size="22" fill="{HOT}">root</text>')
    extra.append(f'<line x1="{x0 - 114}" y1="{y0}" x2="{x0 - R - 8}" y2="{y0}" stroke="{HOT}" stroke-width="2"/>')
    # parent and children
    x1, y1 = node_xy(1)
    extra.append(f'<text x="{x1 - R - 34}" y="{y1 + 8}" text-anchor="end" font-size="22" fill="{HOT}">parent</text>')
    x3, y3 = node_xy(3)
    x4, _ = node_xy(4)
    extra.append(f'<text x="{(x3 + x4) / 2}" y="{y3 + 6}" text-anchor="middle" font-size="22" fill="{TAKE}">children</text>')
    # leaves
    x7, y7 = node_xy(7)
    x9, _ = node_xy(9)
    x5, y5 = node_xy(5)
    extra.append(f'<text x="{(x7 + x9) / 2}" y="{y7 + R + 30}" text-anchor="middle" font-size="22" fill="{GREY}">leaves</text>')
    extra.append(f'<text x="{x5}" y="{y5 + R + 30}" text-anchor="middle" font-size="22" fill="{GREY}">leaves</text>')
    # levels, on the right
    for d in range(4):
        y = TREE_Y0 + d * LEVEL_DY
        extra.append(f'<text x="{W - 10}" y="{y + 8}" text-anchor="end" font-size="20" fill="{LEVEL_INK[d]}">level {d}</text>')
    fills = {**BY_LEVEL, 1: CURRENT, 3: NEW, 4: NEW}
    strokes = {3: TAKE, 4: TAKE}
    leaves = {i: SORTED for i in range(5, 10)}
    fills.update(leaves)
    fills[1] = CURRENT
    yield frame(a, fills=fills, strokes=strokes, array=False, h=h, extra=extra,
                text="The height: the number of the last level, here 3.")


def heap_array_frames():
    a = HEAP[:]
    yield frame(a, fills=BY_LEVEL, array=False, text="Each level is full, except the last, which is filled from the left.")
    yield frame(a, fills=BY_LEVEL, text="In the list: level 0 is a[0:1], level 1 is a[1:3], level 2 is a[3:7], level 3 is a[7:15].")
    yield frame(a, fills={1: NEW, 0: CURRENT, 3: WHITE, 4: WHITE}, strokes={1: TAKE, 0: INK, 3: INK, 4: INK},
                arcs=[(1, 3, TAKE), (1, 4, TAKE), (1, 0, HOT)],
                text="a[1]: its children are a[3] and a[4], its parent is a[0].")


def heap_why_frames():
    """left(i) = 2i + 1, for i = 5: place p = 2 of level 2."""
    n = 15
    texts = {i: f"a[{i}]" for i in range(n)}
    h = 400
    starts = []
    kw = dict(texts=texts, y0=40, dy=80, bw=72, bh=40, font=20)
    body = box_tree_body(n, **kw) + starts
    body.append(caption("Level d starts at a[2^d - 1]: a[0], a[1], a[3], a[7], ...", h))
    yield svg(body, W, h)
    grey = {i: WHITE for i in range(n)}
    fills = {**grey, 3: PLAIN, 4: PLAIN, 5: CURRENT}
    body = box_tree_body(n, fills=fills, strokes={3: INK, 4: INK}, **kw) + starts
    body.append(caption("a[5] is at place p = 2 of level 2: 2 nodes come before it in its level.", h))
    yield svg(body, W, h)
    fills = {**fills, 7: PLAIN, 8: PLAIN, 9: PLAIN, 10: PLAIN, 11: NEW, 12: NEW}
    body = box_tree_body(n, fills=fills, strokes={3: INK, 4: INK, 11: TAKE, 12: TAKE},
                         hot_edges={7, 8, 9, 10, 11, 12}, **kw) + starts
    body.append(caption("They have 2p = 4 children. Next come the children of a[5]: a[11] and a[12].", h))
    yield svg(body, W, h)


def heap_height_frames():
    h = 450
    kw = dict(y0=36, dy=78, bw=34, bh=34, width=760)
    for n, text in [(8, "n = 8: levels 0-2 are full (1 + 2 + 4 = 7 items), 1 item in level 3. h = 3."),
                    (15, "n = 15 = 2^4 - 1: level 3 is full too. Still h = 3."),
                    (16, "n = 16 = 2^4: one more item starts level 4. h = 4.")]:
        body = box_tree_body(n, **kw)
        for d in range(5):
            y = 36 + d * 78
            full = 2 ** d
            have = max(0, min(full, n - (2 ** d - 1)))
            if have:
                body.append(f'<text x="{W - 10}" y="{y + 7}" text-anchor="end" font-size="18" fill="{LEVEL_INK[d]}">'
                            f'level {d}: {have} of {full}</text>')
        body.append(caption(text, h))
        yield svg(body, W, h)


def heap_check_frames():
    a = HEAP[:]
    yield frame(a, text="A max-heap: every item is >= its children. The largest item is at the root.")
    b = a[:]
    b[4], b[9] = b[9], b[4]                   # [10, 8, 9, 5, 3, 2, 7, 1, 4, 6]
    yield frame(b, fills={4: BAD, 9: BAD}, strokes={4: RED, 9: RED}, arcs=[(4, 9, RED)],
                text=f"Not a max-heap: a[9] = {b[9]} is larger than its parent a[4] = {b[4]}.")
    yield frame(a, fills={1: CURRENT, 2: CURRENT}, strokes={1: INK, 2: INK},
                text="The second largest: a[1] or a[2]. Its parent must be the largest.")
    leaves = {i: NEW for i in range(len(a) // 2, len(a))}
    yield frame(a, fills=leaves, strokes={i: TAKE for i in leaves},
                text="The smallest: in a leaf, somewhere in a[5:10]. It cannot have children.")


def sift_down_frames(a, i, n, base_fills=None, prefix="", gap=False):
    """Yield the frames of sift_down(a, i, n): at each step the item moving down and its larger child,
    with arcs in the list from the item to its children."""
    base_fills = dict(base_fills or {})
    first = True
    while True:
        largest = i
        l, r = 2 * i + 1, 2 * i + 2
        if l < n and a[l] > a[largest]:
            largest = l
        if r < n and a[r] > a[largest]:
            largest = r
        fills = {**base_fills, i: CURRENT}
        kids = [k for k in (l, r) if k < n]
        strokes = {k: INK for k in kids}
        start = prefix if first else ""
        if largest == i:
            why = f"{a[i]} >= its children: done." if kids else f"a[{i}] = {a[i]} has no children: done."
            yield frame(a, n, fills, strokes, text=start + why, arcs=children_arcs(i, n), gap=gap)
            return
        strokes[largest] = TAKE
        children = " and ".join(str(a[k]) for k in kids)
        yield frame(a, n, fills, strokes, arcs=children_arcs(i, n, largest), gap=gap,
                    text=f"{start}{a[i]} < {a[largest]}, the larger of its children ({children}): swap.")
        a[i], a[largest] = a[largest], a[i]
        i = largest
        first = False


SIFT_EXAMPLE = [3, 14, 12, 10, 8, 9, 7, 2, 6, 5]


def sift_down_example():
    a = SIFT_EXAMPLE[:]
    yield frame(a, fills={0: CURRENT}, text="Both subtrees of a[0] are max-heaps, but a[0] = 3 is too small.")
    yield from sift_down_frames(a, 0, len(a))
    check = SIFT_EXAMPLE[:]
    sift_down(check, 0, len(check))
    assert a == check and is_max_heap(a), a


def sift_path_frames():
    a = SIFT_EXAMPLE[:]
    yield frame(a, fills={0: CURRENT, 1: CURRENT, 3: CURRENT, 8: CURRENT}, array=False, h=380,
                hot={1: "swap 1", 3: "swap 2", 8: "swap 3"},
                text="One swap per level, on one path from the root down: at most h = ⌊log₂ n⌋ swaps.")


def build_order_frames():
    a = [6, 3, 9, 1, 8, 2, 7, 5, 4, 10]
    n = len(a)
    leaves = {k: NEW for k in range(n // 2, n)}
    order = {i: ["1st", "2nd", "3rd", "4th", "5th"][n // 2 - 1 - i] for i in range(n // 2)}
    yield frame(a, fills=leaves, badges=order,
                text="The leaves are heaps already. sift_down the parents: a[4] first, back to a[0].")


def build_frames():
    a = [6, 3, 9, 1, 8, 2, 7, 5, 4, 10]
    n = len(a)
    leaves = {k: NEW for k in range(n // 2, n)}
    yield frame(a, fills=leaves, text=f"The leaves a[{n // 2}:{n}] are max-heaps of one item each.")
    for i in range(n // 2 - 1, -1, -1):
        done = {k: NEW for k in range(i + 1, n)}
        yield from sift_down_frames(a, i, n, done, prefix=f"sift_down(a, {i}, {n}): ")
    yield frame(a, fills={k: NEW for k in range(n)}, text="The whole list is a max-heap.")
    check = [6, 3, 9, 1, 8, 2, 7, 5, 4, 10]
    build_heap(check)
    assert a == check == HEAP, (a, check)


def build_cost_frames():
    a = [3 - level(i) for i in range(15)]
    fills = {i: LEVEL_COLORS[level(i)] for i in range(15)}
    yield frame(a, fills=fills, labels={i: "" for i in range(15)}, array=False, h=360,
                text="At most: 8 leaves × 0 + 4 × 1 + 2 × 2 + 1 × 3 = 11 swaps, less than n = 15.")


def heap_sort_idea_frames():
    a = HEAP[:]
    n = len(a)
    yield list_frame(a, fills={0: CURRENT}, text="After build_heap, the largest item is a[0].")
    yield list_frame(a, fills={0: CURRENT, n - 1: CURRENT}, arcs=[(0, n - 1, HOT, True)],
                     text=f"Swap it with the last item of the heap, a[{n - 1}].")
    for rounds, text in [(1, f"{HEAP[0]} is in its final place. sift_down(a, 0, {n - 1}): a[0:{n - 1}] is a heap again."),
                         (4, "Each round: the heap is one item shorter, the sorted part one item longer."),
                         (n - 1, "The heap has one item left: the list is sorted.")]:
        b = HEAP[:]
        for end in range(n - 1, n - 1 - rounds, -1):
            b[0], b[end] = b[end], b[0]
            sift_down(b, 0, end)
        end = n - rounds
        fills = {k: NEW for k in range(end, n)}
        if rounds == n - 1:
            fills = {k: NEW for k in range(n)}
        yield list_frame(b, end, fills=fills, gap=rounds < n - 1, text=text)


def heap_sort_frames():
    a = HEAP[:]
    n = len(a)
    yield frame(a, text="After build_heap: the largest item is a[0].")
    for end in range(n - 1, 0, -1):
        done = {k: NEW for k in range(end + 1, n)}
        yield frame(a, end + 1, {**done, 0: CURRENT, end: CURRENT}, {0: INK, end: INK}, gap=True,
                    arcs=[(0, end, HOT, True)],
                    text=f"Swap a[0] = {a[0]} and a[{end}] = {a[end]}: {a[0]} goes to its final place.")
        a[0], a[end] = a[end], a[0]
        sift_down(a, 0, end)
        if end > 1:
            yield frame(a, end, {k: NEW for k in range(end, n)}, gap=True,
                        text=f"sift_down(a, 0, {end}): a[0:{end}] is a max-heap again.")
        else:
            yield frame(a, n, {k: NEW for k in range(n)}, text="Sorted.")
    check = HEAP[:]
    heap_sort(check)
    assert a == check == sorted(HEAP), (a, check)


PUSH_EXAMPLE = [14, 10, 12, 6, 8, 9, 7, 2, 3, 5]


def sift_up_frames():
    a = PUSH_EXAMPLE[:]
    assert is_max_heap(a)
    yield frame(a, text="A max-heap. Push 15.")
    a.append(15)
    i = len(a) - 1
    while True:
        p = (i - 1) // 2
        if i > 0 and a[i] > a[p]:
            yield frame(a, fills={i: CURRENT}, strokes={p: TAKE}, arcs=[(i, p, TAKE)],
                        text=f"{a[i]} > its parent {a[p]}: swap." if i < len(a) - 1 else
                        f"Append 15 at the end: a[{i}]. 15 > its parent {a[p]}: swap.")
            a[i], a[p] = a[p], a[i]
            i = p
        else:
            yield frame(a, fills={i: NEW}, text=f"{a[i]} is at the root: done." if i == 0 else f"{a[i]} <= its parent: done.")
            break
    check = PUSH_EXAMPLE[:]
    heap_push(check, 15)
    assert a == check, (a, check)


def heap_pop_frames():
    a = PUSH_EXAMPLE[:]
    heap_push(a, 15)                         # [15, 14, 12, 6, 10, 9, 7, 2, 3, 5, 8]
    check = a[:]
    last = len(a) - 1
    yield frame(a, fills={0: CURRENT}, text=f"Pop: the largest item is a[0] = {a[0]}.")
    yield frame(a, fills={0: CURRENT, last: CURRENT}, strokes={0: INK, last: INK}, arcs=[(0, last, HOT, True)],
                text=f"Swap it with the last item, a[{last}] = {a[last]}.")
    a[0], a[last] = a[last], a[0]
    yield frame(a, last, fills={last: CURRENT},
                text=f"a.pop() removes {a[last]} from the end and returns it.")
    largest = a.pop()
    yield from sift_down_frames(a, 0, len(a), prefix="sift_down(a, 0, 10): ")
    assert heap_pop(check) == largest and a == check, (a, check)


def heap_merge_frames():
    """merge_k with a min-heap of (key, list number, index), as in code/priority_queue.py."""
    lists = [[2, 9, 14], [1, 5, 6, 20], [3, 4, 18]]
    h = 470
    total = sum(len(lst) for lst in lists)
    lx, ly, ldy = 150, 60, 66

    def draw(heap, result, popped=None, pushed=None, text=""):
        body = []
        in_heap = {(j, i) for _, j, i in heap}
        for j, lst in enumerate(lists):
            y = ly + j * ldy
            body.append(f'<text x="{lx - 16}" y="{y + 34}" text-anchor="end" font-size="20" fill="{INK}">list {j}</text>')
            for i, v in enumerate(lst):
                x = lx + i * CW
                taken = any(t == (j, i) for t in result_ids)
                if (j, i) == pushed:
                    fill, stroke, width, color = NEW, TAKE, 4, "#000000"
                elif (j, i) in in_heap:
                    fill, stroke, width, color = PLAIN, INK, 3, "#000000"
                elif taken:
                    fill, stroke, width, color = SORTED, GREY, 1.5, GREY
                else:
                    fill, stroke, width, color = WHITE, INK, 1.5, "#000000"
                body.append(f'<rect x="{x}" y="{y}" width="{CW}" height="{CH}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')
                body.append(f'<text x="{x + CW / 2}" y="{y + CH / 2 + 8}" text-anchor="middle" fill="{color}">{v}</text>')
        # The heap, as a small tree of its keys
        hx, hy = 760, 70
        body.append(f'<text x="{hx}" y="{hy - 40}" text-anchor="middle" font-size="20" fill="{INK}">min-heap</text>')
        pos = [(hx, hy), (hx - 70, hy + 80), (hx + 70, hy + 80)]
        for k in range(1, len(heap)):
            (x1, y1), (x2, y2) = pos[0], pos[k]
            body.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="2"/>')
        for k, (key, j, i) in enumerate(heap):
            x, y = pos[k]
            fill = NEW if (j, i) == pushed else (CURRENT if k == 0 else PLAIN)
            body.append(f'<circle cx="{x}" cy="{y}" r="{R}" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>')
            body.append(f'<text x="{x}" y="{y + 8}" text-anchor="middle">{key}</text>')
            body.append(f'<text x="{x}" y="{y + R + 20}" text-anchor="middle" font-size="15" fill="{GREY}">list {j}</text>')
        # The result
        ry = 300
        body.append(f'<text x="{lx - 16}" y="{ry + 34}" text-anchor="end" font-size="20" fill="{INK}">result</text>')
        for k in range(total):
            x = lx + k * CW
            if k < len(result):
                fill = CURRENT if k == len(result) - 1 and popped is not None else NEW
                body.append(f'<rect x="{x}" y="{ry}" width="{CW}" height="{CH}" fill="{fill}" stroke="{TAKE}" stroke-width="1.5"/>')
                body.append(f'<text x="{x + CW / 2}" y="{ry + CH / 2 + 8}" text-anchor="middle">{result[k]}</text>')
            else:
                body.append(f'<rect x="{x}" y="{ry}" width="{CW}" height="{CH}" fill="{WHITE}" stroke="{GREY}" '
                            f'stroke-width="1" stroke-dasharray="4 4"/>')
        body.append(caption(text, h))
        return svg(body, W, h)

    heap, result, result_ids = [], [], []
    for j, lst in enumerate(lists):
        heapq.heappush(heap, (lst[0], j, 0))
    yield draw(heap, result, text="Push the first item of each list. The heap holds at most k = 3 items.")
    while heap:
        key, j, i = heapq.heappop(heap)
        result.append(lists[j][i])
        result_ids.append((j, i))
        pushed = None
        if i + 1 < len(lists[j]):
            heapq.heappush(heap, (lists[j][i + 1], j, i + 1))
            pushed = (j, i + 1)
            text = f"Pop {key} (list {j}), and push {lists[j][i + 1]}, the next item of list {j}."
        else:
            text = f"Pop {key} (list {j}). List {j} is used up: nothing to push."
        if not heap:
            text = f"Pop {key}. The heap is empty: done. Each item was pushed once and popped once."
        yield draw(heap, result, popped=(j, i), pushed=pushed, text=text)
    assert result == merge_k(lists), result


# ---------- output ----------

def write_stack(out_dir, frames, attrs="width=100%"):
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        if name.endswith(".svg"):
            os.remove(os.path.join(out_dir, name))
    lines = ["::: {.r-stack}"]
    prefix = os.path.basename(out_dir).replace("heap_", "")
    for k, text in enumerate(frames):
        path = f"{out_dir}/{prefix}_{k:02d}.svg"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        if k > 0:
            lines.append("")                 # one image per paragraph: each one is a layer of the stack
        fragment = "" if k == 0 else ".fragment "
        lines.append(f"![]({path}){{{fragment}{attrs}}}")
    lines.append(":::")
    print(out_dir)
    print("\n".join(lines))
    print()


def main():
    write_stack("media/heap_list", heap_list_frames())
    write_stack("media/heap_words", heap_words_frames())
    write_stack("media/heap_array", heap_array_frames())
    write_stack("media/heap_why", heap_why_frames())
    write_stack("media/heap_height", heap_height_frames())
    write_stack("media/heap_check", heap_check_frames())
    write_stack("media/heap_sift_down", sift_down_example())
    write_stack("media/heap_sift_path", sift_path_frames())
    write_stack("media/heap_build_order", build_order_frames())
    write_stack("media/heap_build", build_frames())
    write_stack("media/heap_build_cost", build_cost_frames())
    write_stack("media/heap_sort_idea", heap_sort_idea_frames())
    write_stack("media/heap_sort", heap_sort_frames())
    write_stack("media/heap_sift_up", sift_up_frames())
    write_stack("media/heap_pop", heap_pop_frames())
    write_stack("media/heap_merge", heap_merge_frames())


if __name__ == "__main__":
    main()
