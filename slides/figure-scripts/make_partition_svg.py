# Generate the partition figures, one picture per click (the slides stack them with .r-stack + .fragment):
#   media/partition_lomuto/lomuto_{k}.svg  Lomuto partition of [5, 6, 1, 8, 3, 7, 2, 4], pivot = last item
#   media/partition_hoare/hoare_{k}.svg    Hoare partition of the same list, pivot = first item
#   media/partition_lomuto_idea/idea_{k}.svg  the idea of Lomuto: the sections, and the two cases for a[j]
#   media/quicksort_idea/qs_idea_{k}.svg   the idea of quicksort: the list after partition, and the two recursive calls
#   media/partition_example/example_{k}.svg  what partition does: 12 numbers from 1 to 100, before and after
#   media/quicksort_calls/calls_{k}.svg    the recursion of quicksort: one row per depth, with lo and hi of each call
#   media/quicksort_stack/stack_{k}.svg    the same, with the calls as boxes (a, lo, hi) on the left and the list on the right
#   media/quicksort_best/best_{k}.svg      quicksort's best case level by level: n partition steps per level, log2(n) levels
#   media/quicksort_worst/worst_{k}.svg    the worst case: n, n - 1, n - 2, ... (a staircase)
#   media/quicksort_split/split_{k}.svg    the average case: a 9-to-1 split every time (the textbook's recursion tree)
#   media/quicksort_good/good_00.svg       good and bad pivots: the middle half of the sorted order
#   media/quicksort_recurrence/rec_{k}.svg  the parts of the average-case recurrence: partition, the two calls, the average
#   media/quicksort_twice/twice_{k}.svg  why each C(k) appears twice in the sum (n = 5): the left parts and the right parts
#   media/quicksort_bigger/bigger_{k}.svg  the average size of the bigger part (n = 8): about 3n/4
#   media/quicksort_quarter/quarter_{k}.svg  the pivot always at a quarter, level by level
#   media/quicksort_run/run_{k}.svg        a real run on 64 items in random order: one row per depth, good and bad pivots
#   media/quickselect_worst/worst_{k}.svg  quickselect level by level (one call per depth): the worst case, a staircase
#   media/quickselect_best/best_{k}.svg    the best case: the pivot in the middle, n, n/2, n/4, ...
#   media/quickselect_average/average_{k}.svg  an intuition for the average case: always the bigger part, 3/4 of the items
# The steps are computed by running the same code as code/quick_sort.py.
# Run from any folder, e.g. from the repo root:  python slides/figure-scripts/make_partition_svg.py
# It prints the Markdown for both stacks, to paste into slides/data-structures-slides.md.

import os
from pathlib import Path

os.chdir(Path(__file__).resolve().parent.parent)   # the slides folder: the media/... paths below are the deck's paths

START = [5, 6, 1, 8, 3, 7, 2, 4]

SMALL, LARGE, UNSEEN, PIVOT = "#dbe6f6", "#fde3c8", "#ffffff", "#ffd27f"
INK, TAKE, GREY = "#1f3a68", "#2e8b57", "#999999"

W, H = 760, 300
CW, CH = 70, 56
X0 = (W - len(START) * CW) // 2
Y0 = 70


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
            f'font-family="Consolas, monospace" font-size="26">\n<rect width="{W}" height="{H}" fill="#ffffff"/>\n'
            + "\n".join(body) + "\n</svg>\n")


def cell(k, value, fill, thick=False):
    x = X0 + k * CW
    stroke, width = (TAKE, 4) if thick else (INK, 1.5)
    return (f'<rect x="{x}" y="{Y0}" width="{CW}" height="{CH}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>\n'
            f'<text x="{x + CW / 2}" y="{Y0 + CH / 2 + 9}" text-anchor="middle">{value}</text>')


def index_row():
    return [f'<text x="{X0 + k * CW + CW / 2}" y="{Y0 - 12}" text-anchor="middle" font-size="16" fill="{GREY}">{k}</text>'
            for k in range(len(START))]


def pointer(k, label, row=0):
    x = X0 + k * CW + CW / 2
    y = Y0 + CH + 8 + row * 50
    return (f'<path d="M {x} {y} L {x - 9} {y + 14} L {x + 9} {y + 14} Z" fill="{INK}"/>\n'
            f'<text x="{x}" y="{y + 36}" text-anchor="middle" font-size="22" fill="{INK}">{label}</text>')


def legend(entries):
    body, x = [], 30
    for text, fill in entries:
        body.append(f'<rect x="{x}" y="{H - 62}" width="22" height="22" fill="{fill}" stroke="{INK}" stroke-width="1"/>')
        body.append(f'<text x="{x + 30}" y="{H - 44}" font-size="18" fill="{INK}">{esc(text)}</text>')
        x += 40 + 11 * len(text)
    return body


def message(text):
    return f'<text x="{W / 2}" y="{H - 10}" text-anchor="middle" font-size="20" fill="{INK}">{esc(text)}</text>'


# ---------- Quicksort: the idea, a "low resolution" picture: the list after partition, and the two recursive calls ----------

def quicksort_idea_frame(calls):
    """The list after partition (items <= pivot on the left, >= pivot on the right), and under it,
    as in the merge sort tree, the parts quick_sort is called on (0, 1 or 2 of them)."""
    w, h = 900, 210
    bw, bh, y, y_call = 760, 56, 10, 144             # bar width and height, top of the list, top of the calls
    gap = 24                                         # the parts below move apart by this much on each side
    x0 = (w - bw) / 2
    small = bw * 0.3                                 # the width of the left part: it depends on the pivot
    parts = [(x0, small, SMALL, "≤ pivot", -gap), (x0 + small, bw - small, LARGE, "≥ pivot", gap)]

    def bar(x, width, fill, label, top):
        return (f'<rect x="{x}" y="{top}" width="{width}" height="{bh}" fill="{fill}" stroke="{INK}" stroke-width="2"/>\n'
                f'<text x="{x + width / 2}" y="{top + bh / 2 + 9}" text-anchor="middle" font-size="26" fill="{INK}">{label}</text>')

    body = [bar(x, width, fill, label, y) for x, width, fill, label, _ in parts]
    for x, width, fill, label, shift in parts[:calls]:
        x1, y1 = x + width / 2, y + bh + 6
        x2, y2 = x1 + shift, y_call - 6
        body.append(f'<path d="M {x1} {y1} L {x2} {y2}" stroke="{TAKE}" stroke-width="3" marker-end="url(#arrow)"/>')
        body.append(f'<text x="{(x1 + x2) / 2 + 14}" y="{(y1 + y2) / 2 + 8}" font-size="24" fill="{TAKE}">quick_sort</text>')
        body.append(bar(x + shift, width, fill, label, y_call))
    defs = (f'<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
            f'<path d="M 0 0 L 10 5 L 0 10 Z" fill="{TAKE}"/></marker></defs>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'font-family="Consolas, monospace" font-size="26">\n{defs}\n<rect width="{w}" height="{h}" fill="#ffffff"/>\n'
            + "\n".join(body) + "\n</svg>\n")


def quicksort_idea_frames():
    return [quicksort_idea_frame(k) for k in range(3)]


# ---------- Partition: what it does, an example with numbers from 1 to 100: before, then after ----------

EXAMPLE = [83, 21, 64, 9, 47, 92, 35, 71, 14, 58, 26, 41]   # pivot: the last item, 41


def partition_example_frame(before, after=None, p=None):
    """The list before partition (the pivot, the last item, marked); after: the list after partition,
    the items < pivot, the pivot at index p, and the items > pivot."""
    n = len(before)
    cw, ch = 60, 52
    x0, w, h = 120, 120 + n * 60 + 20, 300
    y_before, y_after = 46, 170
    pivot = before[-1]

    def row(a, y, fills, label):
        body = [f'<text x="{x0 - 16}" y="{y + ch / 2 + 8}" text-anchor="end" font-size="22" fill="{INK}">{label}</text>']
        for k, v in enumerate(a):
            body.append(f'<rect x="{x0 + k * cw}" y="{y}" width="{cw}" height="{ch}" fill="{fills[k]}" stroke="{INK}" stroke-width="1.5"/>')
            body.append(f'<text x="{x0 + k * cw + cw / 2}" y="{y + ch / 2 + 9}" text-anchor="middle" font-size="24">{v}</text>')
        return body

    def bracket(k1, k2, y, label):
        """A bracket under the cells k1 .. k2 - 1, with a label below it."""
        x1, x2 = x0 + k1 * cw + 4, x0 + k2 * cw - 4
        return (f'<path d="M {x1} {y} L {x1} {y + 8} L {x2} {y + 8} L {x2} {y}" fill="none" stroke="{INK}" stroke-width="2"/>\n'
                f'<text x="{(x1 + x2) / 2}" y="{y + 32}" text-anchor="middle" font-size="22" fill="{INK}">{esc(label)}</text>')

    body = row(before, y_before, [UNSEEN] * (n - 1) + [PIVOT], "before")
    xp = x0 + (n - 1) * cw + cw / 2                  # "pivot" above the last item
    body.append(f'<text x="{xp}" y="{y_before - 12}" text-anchor="middle" font-size="22" fill="{INK}">pivot</text>')
    if after is not None:
        fills = [SMALL] * p + [PIVOT] + [LARGE] * (n - p - 1)
        body += row(after, y_after, fills, "after")
        y = y_after + ch + 8
        body.append(bracket(0, p, y, f"< {pivot}"))
        body.append(bracket(p, p + 1, y, "pivot"))
        body.append(bracket(p + 1, n, y, f"> {pivot}"))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'font-family="Consolas, monospace" font-size="26">\n<rect width="{w}" height="{h}" fill="#ffffff"/>\n'
            + "\n".join(body) + "\n</svg>\n")


def partition_example_frames():
    a = EXAMPLE[:]
    pivot = a[-1]
    i = 0                                            # Lomuto, as in code/quick_sort.py
    for j in range(len(a) - 1):
        if a[j] <= pivot:
            a[i], a[j] = a[j], a[i]
            i += 1
    a[i], a[-1] = a[-1], a[i]
    return [partition_example_frame(EXAMPLE), partition_example_frame(EXAMPLE, a, i)]


# ---------- Lomuto: pivot = last item; a[lo:i] <= pivot, a[i:j] > pivot, a[j:hi - 1] not seen yet ----------

def lomuto_frame(a, i, j, swapped=(), text="", done=False):
    hi = len(a)
    pivot_index = i if done else hi - 1
    body = index_row()
    for k, v in enumerate(a):
        if k == pivot_index:
            fill = PIVOT
        elif k < i:
            fill = SMALL
        elif k < j or done:
            fill = LARGE
        else:
            fill = UNSEEN
        body.append(cell(k, v, fill, k in swapped))
    if not done:
        body.append(pointer(i, "i"))
        if j < hi - 1:
            body.append(pointer(j, "j", 1 if j == i else 0))
    body += legend([(f"≤ {START[-1]}", SMALL), (f"> {START[-1]}", LARGE), ("not seen yet", UNSEEN), ("pivot", PIVOT)])
    body.append(message(text))
    return svg(body)


def lomuto_frames():
    a = START[:]
    hi = len(a)
    pivot = a[hi - 1]
    i = 0
    frames = [lomuto_frame(a, 0, 0, text=f"pivot = a[{hi - 1}] = {pivot}. i = j = 0")]
    for j in range(0, hi - 1):
        if a[j] <= pivot:
            text = f"a[{j}] = {a[j]} ≤ {pivot}: swap a[{i}] and a[{j}], i += 1"
            a[i], a[j] = a[j], a[i]
            swapped = (i, j)
            i += 1
        else:
            text = f"a[{j}] = {a[j]} > {pivot}: nothing to do"
            swapped = ()
        frames.append(lomuto_frame(a, i, j + 1, swapped, text))
    a[i], a[hi - 1] = a[hi - 1], a[i]
    frames.append(lomuto_frame(a, i, hi, (i, hi - 1), f"swap the pivot into a[{i}]: return {i}", done=True))
    return frames


# ---------- Lomuto: the idea, in the middle of the scan: the sections, and the two cases for a[j] ----------

IDEA_START = [3, 1, 4, 8, 7, 9, 2, 10, 0, 6, 5]  # in the middle of a scan: i = 3, j = 5, pivot 5


def lomuto_idea_frame(a, i, j, swap=False, swapped=(), text="", small_end=None, large_end=None):
    """The sections a[:small_end] <= pivot, a[small_end:large_end] > pivot, the rest not seen yet, the pivot a[-1]
    (by default small_end = i, large_end = j; right after a swap the sections are one item ahead of i and j);
    swap: a double arrow between a[i] and a[j]; swapped: cells with a thick outline."""
    n = len(a)
    small_end = i if small_end is None else small_end
    large_end = j if large_end is None else large_end
    w, h, cw, ch = 760, 300, 64, 56
    x0, y0 = (w - n * cw) // 2, 70

    def cx(k):                                       # the middle of cell k
        return x0 + k * cw + cw / 2

    def bracket(k1, k2, label):
        """A bracket over the cells k1 .. k2 - 1, with a label above it."""
        x1, x2, y = x0 + k1 * cw + 4, x0 + k2 * cw - 4, y0 - 6
        return (f'<path d="M {x1} {y} L {x1} {y - 8} L {x2} {y - 8} L {x2} {y}" fill="none" stroke="{INK}" stroke-width="2"/>\n'
                f'<text x="{(x1 + x2) / 2}" y="{y - 16}" text-anchor="middle" font-size="20" fill="{INK}">{esc(label)}</text>')

    body = []
    for k, v in enumerate(a):
        if k == n - 1:
            fill = PIVOT
        elif k < small_end:
            fill = SMALL
        elif k < large_end:
            fill = LARGE
        else:
            fill = UNSEEN
        x = x0 + k * cw
        stroke, width = (TAKE, 4) if k in swapped else (INK, 1.5)
        body.append(f'<rect x="{x}" y="{y0}" width="{cw}" height="{ch}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')
        body.append(f'<text x="{x + cw / 2}" y="{y0 + ch / 2 + 9}" text-anchor="middle">{v}</text>')
    for k1, k2, label in [(0, small_end, "≤ pivot"), (small_end, large_end, "> pivot"), (large_end, n - 1, "not seen yet"),
                           (n - 1, n, "pivot")]:
        if k2 > k1:
            body.append(bracket(k1, k2, label))
    for k, label in [(i, "i"), (j, "j")]:
        y = y0 + ch + 8
        body.append(f'<path d="M {cx(k)} {y} L {cx(k) - 9} {y + 14} L {cx(k) + 9} {y + 14} Z" fill="{INK}"/>')
        body.append(f'<text x="{cx(k)}" y="{y + 40}" text-anchor="middle" font-size="24" fill="{INK}">{label}</text>')
    if swap:                                         # a double arrow under the indexes, from a[i] to a[j]
        y = y0 + ch + 64
        body.append(f'<defs><marker id="head" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" '
                    f'orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 Z" fill="{TAKE}"/></marker></defs>')
        body.append(f'<path d="M {cx(i)} {y} Q {(cx(i) + cx(j)) / 2} {y + 60} {cx(j)} {y}" fill="none" stroke="{TAKE}" '
                    f'stroke-width="3" marker-start="url(#head)" marker-end="url(#head)"/>')
        body.append(f'<text x="{(cx(i) + cx(j)) / 2}" y="{y + 56}" text-anchor="middle" font-size="22" fill="{TAKE}">swap</text>')
    body.append(message_at(w, h, text))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'font-family="Consolas, monospace" font-size="26">\n<rect width="{w}" height="{h}" fill="#ffffff"/>\n'
            + "\n".join(body) + "\n</svg>\n")


def message_at(w, h, text):
    return f'<text x="{w / 2}" y="{h - 12}" text-anchor="middle" font-size="22" fill="{INK}">{esc(text)}</text>'


def lomuto_idea_frames():
    a = IDEA_START[:]
    pivot = a[-1]
    i, j = 3, 5
    frames = [lomuto_idea_frame(a, i, j, text="i: where the > section starts. j: the first item not seen yet.")]
    # a[j] > pivot: increment j, a[j] joins the > section
    frames.append(lomuto_idea_frame(a, i, j + 1, text=f"a[j] = {a[j]} > {pivot}: increment j. {a[j]} joins the > section."))
    j += 1
    # a[j] <= pivot: swap a[i] and a[j]; then increment i and j
    frames.append(lomuto_idea_frame(a, i, j, swap=True, swapped=(i, j), text=f"a[j] = {a[j]} ≤ {pivot}: swap a[i] and a[j]."))
    a[i], a[j] = a[j], a[i]
    frames.append(lomuto_idea_frame(a, i, j, swapped=(i, j), small_end=i + 1, large_end=j + 1,
                                    text=f"After the swap: {a[i]} is in the ≤ section, {a[j]} in the > section."))
    frames.append(lomuto_idea_frame(a, i + 1, j + 1, swapped=(i, j),
                                    text="Increment i and j: i is again where the > section starts."))
    return frames


# ---------- Hoare: pivot = first item; i from the left, j from the right; they move towards each other ----------
# One picture per step: each move of i or j (with its comparison), each swap, and the end.

def hoare_frame(a, pivot_at, small_end, large_start, i, j, swapped=(), compared=None, text=""):
    """a[:small_end] <= pivot and a[large_start:] >= pivot are known; i and j may be just outside the list.
    compared: the cell just compared with the pivot (thick outline)."""
    body = index_row()
    for k, v in enumerate(a):
        if k < small_end:
            fill = SMALL
        elif k >= large_start:
            fill = LARGE
        else:
            fill = UNSEEN
        body.append(cell(k, v, fill, k in swapped))
    if compared is not None:
        x = X0 + compared * CW
        body.append(f'<rect x="{x}" y="{Y0}" width="{CW}" height="{CH}" fill="none" stroke="{INK}" stroke-width="4"/>')
    x = X0 + pivot_at * CW
    body.append(f'<rect x="{x + 4}" y="{Y0 + 4}" width="{CW - 8}" height="{CH - 8}" fill="none" stroke="{PIVOT}" '
                f'stroke-width="5"/>')
    body.append(pointer(i, "i"))
    body.append(pointer(j, "j", 1 if j == i else 0))
    body += legend([(f"≤ {START[0]}", SMALL), (f"≥ {START[0]}", LARGE), ("not seen yet", UNSEEN), ("pivot (outline)", PIVOT)])
    body.append(message(text))
    return svg(body)


def hoare_frames():
    """Run partition_hoare step by step. a[:small_end] <= pivot and a[large_start:] >= pivot are known:
    the items i or j passed, and the items just swapped. They only grow, so a known cell keeps its color."""
    a = START[:]
    n = len(a)
    pivot = a[0]
    pivot_at = 0
    i, j = -1, n
    small_end, large_start = 0, n

    def frame(text, **kw):
        return hoare_frame(a, pivot_at, small_end, large_start, i, j, text=text, **kw)

    frames = [frame(f"pivot = a[0] = {pivot}. i starts left of a, j right of a")]
    while True:
        i += 1
        while True:                                  # i moves right while a[i] < pivot
            if a[i] < pivot:
                small_end = i + 1
                frames.append(frame(f"i = {i}: a[{i}] = {a[i]} < {pivot}. i moves on", compared=i))
                i += 1
            else:
                frames.append(frame(f"i = {i}: a[{i}] = {a[i]} ≥ {pivot}. i stops", compared=i))
                break
        j -= 1
        while True:                                  # j moves left while a[j] > pivot
            if a[j] > pivot:
                large_start = j
                frames.append(frame(f"j = {j}: a[{j}] = {a[j]} > {pivot}. j moves on", compared=j))
                j -= 1
            else:
                frames.append(frame(f"j = {j}: a[{j}] = {a[j]} ≤ {pivot}. j stops", compared=j))
                break
        if i >= j:
            small_end = large_start = j + 1
            frames.append(frame(f"i = {i} ≥ j = {j}: the indexes met. return {j}"))
            return frames
        a[i], a[j] = a[j], a[i]
        if pivot_at in (i, j):
            pivot_at = j if pivot_at == i else i
        small_end, large_start = i + 1, j
        frames.append(frame(f"i = {i} < j = {j}: swap a[{i}] and a[{j}]", swapped=(i, j)))


# ---------- Quicksort: the recursion, an example with numbers from 1 to 100 ----------
# One list, sorted in place; under it one row per depth of the recursion, with lo and hi of each call.
# Two pictures per call that partitions (the call, then its partition), one per call with 1 item
# (calls with 0 items are not shown; the text says when a part is empty).

CALLS_START = [67, 1, 59, 62, 40, 95, 61, 13, 10, 32]   # the first pivot, 32, goes to a[3]
DONE, OUTSIDE = "#c8ead5", "#eeeeee"


def calls_cell_colors(k, done, active, pivot_at, partitioned):
    """The fill and text color of a[k]: the pivot, the two parts after partition, the items in their final place,
    the items of the current call, and the items outside it (grey)."""
    inside = active is not None and active[0] <= k < active[1]
    if inside and k == pivot_at:
        return PIVOT, "#000000"
    if inside and partitioned:
        return (SMALL if k < pivot_at else LARGE), "#000000"
    if k in done:
        return DONE, "#000000"
    if inside:
        return UNSEEN, "#000000"
    return OUTSIDE, GREY


def calls_frame(a, done, active, bars, pivot_at=None, partitioned=None, text=""):
    """a: the list now; done: indexes in their final place; active: (lo, hi) of the current call, or None;
    bars: (lo, hi, depth, state) of the calls so far, state "active", "waiting" or "finished";
    pivot_at: the pivot of the active call; partitioned: True after its partition (small / pivot / large colors)."""
    n = len(a)
    cw, ch, x0 = 64, 52, 140
    y_index, y0 = 30, 40
    y_rows, row_h, bar_h = 118, 54, 42
    depths = 4
    w = x0 + n * cw + 30
    h = y_rows + depths * row_h + 70
    body = []
    for k in range(n):
        x = x0 + k * cw
        body.append(f'<text x="{x + cw / 2}" y="{y_index - 8}" text-anchor="middle" font-size="16" fill="{GREY}">{k}</text>')
    for k, v in enumerate(a):
        x = x0 + k * cw
        fill, color = calls_cell_colors(k, done, active, pivot_at, partitioned)
        body.append(f'<rect x="{x}" y="{y0}" width="{cw}" height="{ch}" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>')
        body.append(f'<text x="{x + cw / 2}" y="{y0 + ch / 2 + 9}" text-anchor="middle" font-size="24" fill="{color}">{v}</text>')
    if active is not None:                           # a thick outline around the range of the current call
        x1, x2 = x0 + active[0] * cw, x0 + active[1] * cw
        body.append(f'<rect x="{x1}" y="{y0}" width="{x2 - x1}" height="{ch}" fill="none" stroke="{TAKE}" stroke-width="4"/>')
    for d in range(depths):
        y = y_rows + d * row_h
        body.append(f'<text x="{x0 - 16}" y="{y + bar_h / 2 + 7}" text-anchor="end" font-size="20" fill="{INK}">depth {d}</text>')
    for lo, hi, d, state in bars:
        x1, x2 = x0 + lo * cw + 3, x0 + hi * cw - 3
        y = y_rows + d * row_h
        stroke, width, color = {"active": (TAKE, 4, INK), "waiting": (INK, 1.5, INK), "finished": (GREY, 1.5, GREY)}[state]
        body.append(f'<rect x="{x1}" y="{y}" width="{x2 - x1}" height="{bar_h}" rx="6" fill="#ffffff" stroke="{stroke}" '
                    f'stroke-width="{width}"/>')
        body.append(f'<text x="{(x1 + x2) / 2}" y="{y + 18}" text-anchor="middle" font-size="16" fill="{color}">lo={lo}</text>')
        body.append(f'<text x="{(x1 + x2) / 2}" y="{y + 36}" text-anchor="middle" font-size="16" fill="{color}">hi={hi}</text>')
    body.append(f'<text x="{w / 2}" y="{h - 14}" text-anchor="middle" font-size="22" fill="{INK}">{esc(text)}</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'font-family="Consolas, monospace" font-size="26">\n<rect width="{w}" height="{h}" fill="#ffffff"/>\n'
            + "\n".join(body) + "\n</svg>\n")


def calls_stack_frame(a, done, active, bars, pivot_at=None, partitioned=None, text=""):
    """The same steps as calls_frame, drawn the other way: on the left the calls, one fixed-size box per call
    (a, lo, hi), one below the other: the call stack, only the calls that have not returned yet (a call that returns
    disappears), the newest at the bottom; on the right the one list. The parameter a of every call is an arrow to
    that list; lo and hi of the current call are marked under it."""
    bars = [b for b in bars if b[3] != "finished"]
    n = len(a)
    w, h = 1000, 530
    bx, by, step = 20, 56, 42                        # the first box, the row step
    aw, low, hiw, bh = 50, 66, 72, 32                # the widths of the a, lo and hi parts, the box height
    cw, ch = 50, 50
    x0, y0 = w - 50 - n * cw, 200                    # the list (room on the right for the label hi=10)
    gutter = bx + aw + low + hiw + 16                # right of the boxes
    defs = []
    body = [f'<text x="{bx}" y="{by - 18}" font-size="20" fill="{INK}">the call stack: quick_sort(a, lo, hi)</text>']
    for k in range(n):
        x = x0 + k * cw
        body.append(f'<text x="{x + cw / 2}" y="{y0 - 10}" text-anchor="middle" font-size="16" fill="{GREY}">{k}</text>')
    for k, v in enumerate(a):
        x = x0 + k * cw
        fill, color = calls_cell_colors(k, done, active, pivot_at, partitioned)
        body.append(f'<rect x="{x}" y="{y0}" width="{cw}" height="{ch}" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>')
        body.append(f'<text x="{x + cw / 2}" y="{y0 + ch / 2 + 8}" text-anchor="middle" font-size="22" fill="{color}">{v}</text>')
    body.append(f'<text x="{x0 + n * cw / 2}" y="{y0 - 40}" text-anchor="middle" font-size="20" fill="{INK}">the list (only one)</text>')
    if active is not None:
        lo, hi = active
        x1, x2 = x0 + lo * cw, x0 + hi * cw
        body.append(f'<rect x="{x1}" y="{y0}" width="{x2 - x1}" height="{ch}" fill="none" stroke="{TAKE}" stroke-width="4"/>')
        for x, label in [(x1, f"lo={lo}"), (x2, f"hi={hi}")]:   # lo and hi are borders: a[lo:hi]
            y = y0 + ch + 6
            body.append(f'<path d="M {x} {y} L {x - 8} {y + 14} L {x + 8} {y + 14} Z" fill="{TAKE}"/>')
            body.append(f'<text x="{x}" y="{y + 36}" text-anchor="middle" font-size="18" fill="{TAKE}">{label}</text>')
    for color in (TAKE, INK):
        defs.append(f'<marker id="arrow{color[1:]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
                    f'orient="auto"><path d="M 0 0 L 10 5 L 0 10 Z" fill="{color}"/></marker>')
    for row, (lo, hi, d, state) in enumerate(bars):
        x, y = bx, by + row * step
        stroke, width, color = {"active": (TAKE, 4, INK), "waiting": (INK, 1.5, INK), "finished": (GREY, 1.5, GREY)}[state]
        body.append(f'<rect x="{x}" y="{y}" width="{aw + low + hiw}" height="{bh}" rx="4" fill="#ffffff" stroke="{stroke}" '
                    f'stroke-width="{width}"/>')
        for dx in (low, low + hiw):                  # the parts: lo, hi, then a (on the right, so its arrow goes right)
            body.append(f'<path d="M {x + dx} {y} L {x + dx} {y + bh}" stroke="{color}" stroke-width="1"/>')
        body.append(f'<text x="{x + low / 2}" y="{y + bh / 2 + 6}" text-anchor="middle" font-size="18" fill="{color}">lo={lo}</text>')
        body.append(f'<text x="{x + low + hiw / 2}" y="{y + bh / 2 + 6}" text-anchor="middle" font-size="18" fill="{color}">hi={hi}</text>')
        body.append(f'<text x="{x + low + hiw + 12}" y="{y + bh / 2 + 6}" font-size="18" fill="{color}">a</text>')
        dot = x + low + hiw + 34
        body.append(f'<circle cx="{dot}" cy="{y + bh / 2}" r="5" fill="{color}"/>')
        if state != "finished":                      # a refers to the list: an arrow from the dot to the list,
            y1 = y + bh / 2                          # first right, past all the boxes, then to the list
            x2, y2 = x0 - 4, y0 + ch / 2
            arrow = TAKE if state == "active" else INK
            body.append(f'<path d="M {dot} {y1} L {gutter} {y1} C {gutter + 70} {y1}, {x2 - 70} {y2}, {x2} {y2}" fill="none" '
                        f'stroke="{arrow}" stroke-width="{2.5 if state == "active" else 1.5}" marker-end="url(#arrow{arrow[1:]})"/>')
    body.append(f'<text x="{w / 2}" y="{h - 14}" text-anchor="middle" font-size="22" fill="{INK}">{esc(text)}</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'font-family="Consolas, monospace" font-size="26">\n<defs>{"".join(defs)}</defs>\n'
            f'<rect width="{w}" height="{h}" fill="#ffffff"/>\n' + "\n".join(body) + "\n</svg>\n")


def quicksort_calls_frames(render=None, three_steps=False):
    """two steps per call that partitions (the call with its pivot, then the partition), or, with three_steps,
    three: the call (its range only, no pivot yet), the pivot that partition_lomuto chooses, the partition."""
    render = render or calls_frame
    a = CALLS_START[:]
    done = set()
    bars = []                                        # [lo, hi, depth, state]
    frames = []

    def snapshot(active, pivot_at=None, partitioned=None, text=""):
        frames.append(render(a, set(done), active, [tuple(b) for b in bars], pivot_at, partitioned, text))

    def partition(lo, hi):                           # Lomuto, as in code/quick_sort.py
        pivot = a[hi - 1]
        i = lo
        for j in range(lo, hi - 1):
            if a[j] <= pivot:
                a[i], a[j] = a[j], a[i]
                i += 1
        a[i], a[hi - 1] = a[hi - 1], a[i]
        return i

    def quick_sort(lo, hi, depth):
        if hi - lo == 0:
            return
        for b in bars:
            if b[3] == "active":
                b[3] = "waiting"
        bar = [lo, hi, depth, "active"]
        bars.append(bar)
        call = f"quick_sort(a, {lo}, {hi})"
        if hi - lo == 1:
            done.add(lo)
            snapshot((lo, hi), text=f"{call}: 1 item, nothing to do" + (", it returns" if three_steps else ""))
        else:
            pivot = a[hi - 1]
            empty = []
            if three_steps:                          # the call, the pivot, the partition
                snapshot((lo, hi), text=f"{call}: {hi - lo} items")
                name = f"partition_lomuto(a, {lo}, {hi})"
                snapshot((lo, hi), pivot_at=hi - 1, partitioned=False, text=f"{name}: pivot = a[{hi - 1}] = {pivot}")
            else:                                    # the call with its pivot, then its partition
                name = call
                snapshot((lo, hi), pivot_at=hi - 1, partitioned=False, text=f"{call}: pivot = a[{hi - 1}] = {pivot}")
            p = partition(lo, hi)
            if p == lo:
                empty.append("the left part is empty")
            if p == hi - 1:
                empty.append("the right part is empty")
            more = f" ({', '.join(empty)})" if empty else ""
            snapshot((lo, hi), pivot_at=p, partitioned=True, text=f"{name}: pivot {pivot} goes to a[{p}]{more}")
            done.add(p)
            quick_sort(lo, p, depth + 1)
            quick_sort(p + 1, hi, depth + 1)
            if three_steps:                          # back in this call, its calls have returned: one step per return
                snapshot((lo, hi), text=f"{call}: both parts are sorted, it returns")
        bar[3] = "finished"
        for b in reversed(bars):                     # the caller is active again
            if b[3] == "waiting":
                b[3] = "active"
                break

    quick_sort(0, len(a), 0)
    depth = max(b[2] for b in bars)
    snapshot(None, text=f"Sorted. The depth of the recursion: {depth}")
    return frames


# ---------- Quicksort: running time, level by level (an illustration, not a proof) ----------
# One row per depth of the recursion, one bar per call (its size as a formula), and on the right the partition steps
# of the whole level. One row per click, then the total. Best case: every partition halves; worst case: the pivot
# at the end, so the next call has one item less (a staircase).

LV_LX, LV_BX, LV_BW = 24, 270, 560                  # the depth labels, the bars: left edge and full width
LV_RX = LV_BX + LV_BW + 36                          # the column of partition steps
LV_W = LV_RX + 300
LV_TOP, LV_ROW, LV_BH = 64, 64, 44                  # the first row, the row step, the bar height
LV_GAP = 6                                          # between the bars of one row
LV_DOTS = "⋮"


def levels_frame(rows, shown, total, room=96):
    """rows: (depth label, bars, steps label); bars: (x, width, label, fill, pivot_width) relative to LV_BX,
    or None for a row of dots; a bar may have a 6th item, the pivot's offset in the bar (default: at its end;
    the label is then centered left of the pivot). The first `shown` rows are drawn, the last of them outlined
    in green; total: lines of text under the rows, or None; room: the height left under the rows for them."""
    h = LV_TOP + len(rows) * LV_ROW + room
    body = [f'<text x="{LV_LX}" y="{LV_TOP - 24}" font-size="22" fill="{INK}" font-weight="bold">depth</text>',
            f'<text x="{LV_BX}" y="{LV_TOP - 24}" font-size="22" fill="{INK}" font-weight="bold">the calls (their sizes)</text>',
            f'<text x="{LV_RX}" y="{LV_TOP - 24}" font-size="22" fill="{INK}" font-weight="bold">partition steps</text>']
    for r, (depth, bars, steps) in enumerate(rows[:shown]):
        y = LV_TOP + r * LV_ROW
        mid = y + LV_BH / 2 + 8
        newest = r == shown - 1 and total is None
        body.append(f'<text x="{LV_LX}" y="{mid}" font-size="24" fill="{INK}">{esc(depth)}</text>')
        if bars is None:
            body.append(f'<text x="{LV_BX + LV_BW / 2}" y="{mid}" text-anchor="middle" font-size="26" fill="{INK}">{LV_DOTS}</text>')
        else:
            for x, w, label, fill, pivot_w, *pivot_at in bars:
                x += LV_BX
                px = pivot_at[0] if pivot_at else w - pivot_w
                stroke, sw = (TAKE, 3) if newest else (INK, 1.5)
                body.append(f'<rect x="{x}" y="{y}" width="{w}" height="{LV_BH}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
                if pivot_w:                          # the pivot, in its final place after partition
                    body.append(f'<rect x="{x + px}" y="{y}" width="{pivot_w}" height="{LV_BH}" fill="{PIVOT}" '
                                f'stroke="{stroke}" stroke-width="{sw}"/>')
                body.append(f'<text x="{x + px / 2 if pivot_w else x + w / 2}" y="{mid}" text-anchor="middle" font-size="24" '
                            f'fill="#000000">{esc(label)}</text>')
        color = TAKE if bars is not None else INK
        body.append(f'<text x="{LV_RX}" y="{mid}" font-size="24" fill="{color}">{esc(steps)}</text>')
    for k, text in enumerate(total or []):
        body.append(f'<text x="{LV_W / 2}" y="{h - 56 + 34 * k}" text-anchor="middle" font-size="26" fill="{INK}" '
                    f'font-weight="bold">{esc(text)}</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{LV_W}" height="{h}" viewBox="0 0 {LV_W} {h}" '
            f'font-family="Consolas, monospace" font-size="24">\n<rect width="{LV_W}" height="{h}" fill="#ffffff"/>\n'
            + "\n".join(body) + "\n</svg>\n")


def levels_frames(rows, total, room=96):
    """One frame per row, then a frame with the total; total None: no total frame (the formulas are on the slide)."""
    frames = [levels_frame(rows, 1, None, room)]
    r = 1
    while r < len(rows):
        r += 2 if rows[r][1] is None else 1         # the dots come with the row after them
        frames.append(levels_frame(rows, r, None, room))
    if total is not None:
        frames.append(levels_frame(rows, len(rows), total, room))
    return frames


def best_case_frames():
    def split(count, label, fill=UNSEEN):            # count calls of equal size side by side
        w = (LV_BW - (count - 1) * LV_GAP) / count
        return [(k * (w + LV_GAP), w, label, fill, 0) for k in range(count)]
    rows = [("depth 0", split(1, "n"), "1 × n = n"),
            ("depth 1", split(2, "n/2"), "2 × n/2 = n"),
            ("depth 2", split(4, "n/4"), "4 × n/4 = n"),
            (LV_DOTS, None, LV_DOTS),
            ("depth log₂ n − 1", split(8, "2"), "n/2 × 2 = n"),
            ("depth log₂ n", split(16, "1", DONE), "1 item: nothing to do")]
    total = ["log₂ n levels, about n steps each: about n log₂ n",
             "(n − 1 steps at depth 0; the parts are a little smaller than n/2)"]
    return levels_frames(rows, total)


def worst_case_rows():
    cw = LV_BW / 16                                  # the staircase: one item less in every row
    def bar(size, label):
        return [(0, size * cw, label, DONE if size == 1 else UNSEEN, cw if size > 1 else 0)]
    return [("depth 0", bar(16, "n"), "n − 1"),
            ("depth 1", bar(15, "n − 1"), "n − 2"),
            ("depth 2", bar(14, "n − 2"), "n − 3"),
            (LV_DOTS, None, LV_DOTS),
            ("depth n − 2", bar(2, "2"), "1"),
            ("depth n − 1", bar(1, "1"), "1 item: nothing to do")]


def worst_case_frames():
    rows = worst_case_rows()
    total = ["(n − 1) + (n − 2) + ... + 1 = n(n − 1)/2 ≈ n²/2",
             "(the pivot, orange, is the last item; the right part is always empty)"]
    return levels_frames(rows, total)


# ---------- Quickselect: running time, level by level (one call per depth) ----------
# No total under the rows: the sums are on the next slide, in LaTeX.

QS_ROOM = 12                                        # the height under the last row


def quickselect_worst_frames():
    """The same staircase as quicksort's worst case: quickselect continues into the only part there is."""
    return levels_frames(worst_case_rows(), None, QS_ROOM)


def shrinking_bars(fraction, count, pw=28):
    """count bars, one per depth: each one is the part after the pivot of the bar above it.
    fraction: where the pivot lands in each bar (1/2: the middle; 1/4: a quarter)."""
    bars, x, w = [], 0.0, float(LV_BW)
    for _ in range(count):
        px = w * fraction - pw / 2
        bars.append((x, w, px))
        x, w = x + px + pw, w - px - pw
    return bars


def quickselect_best_frames():
    """The pivot in the middle every time: n, n/2, n/4, ..."""
    b = shrinking_bars(1 / 2, 3)
    labels = ["n", "n/2", "n/4"]
    rows = [(f"depth {d}", [(x, w, labels[d] if d < 2 else "", UNSEEN, 28, px)], labels[d])
            for d, (x, w, px) in enumerate(b)]
    x, w, px = b[-1]
    rows += [(LV_DOTS, None, LV_DOTS),
             ("depth log₂ n", [(x + px + 28, 20, "", DONE, 0)], "1 item: nothing to do")]
    return levels_frames(rows, None, QS_ROOM)


def quickselect_average_frames():
    """An intuition: the answer always in the bigger part, 3/4 of the items: n, 3n/4, (3/4)²n, ..."""
    b = shrinking_bars(1 / 4, 4)
    labels = ["n", "3n/4", "(3/4)²·n", "(3/4)³·n"]
    rows = [(f"depth {d}", [(x, w, labels[d] if d < 2 else "", UNSEEN, 28, px)], labels[d])
            for d, (x, w, px) in enumerate(b)]
    rows += [(LV_DOTS, None, LV_DOTS),
             ("depth log₄/₃ n", [(LV_BW - 20, 20, "", DONE, 0)], "1 item: nothing to do")]
    return levels_frames(rows, None, QS_ROOM)


# ---------- Quicksort: the average case, why n log n ----------

def svg_page(w, h, body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'font-family="Consolas, monospace" font-size="24">\n<defs>{defs}</defs>\n'
            f'<rect width="{w}" height="{h}" fill="#ffffff"/>\n' + "\n".join(body) + "\n</svg>\n")


def log_label(x, y, base, anchor="middle", color=INK, size=24):
    """log with a subscript base, e.g. log_{10/9} n."""
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{color}">log'
            f'<tspan font-size="{size * 0.65:.0f}" dy="7">{esc(base)}</tspan><tspan dy="-7"> n</tspan></text>')


def arrow_marker(color):
    return (f'<marker id="arr{color[1:]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
            f'orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 Z" fill="{color}"/></marker>')


# A 9-to-1 split every time (the textbook's picture): each call gets 1/10 and 9/10 of the items.
# Every row costs n steps until the shortest path (always 1/10) ends, at depth log_10 n; after that at most n.
# The longest path (always 9/10) ends at depth log_{10/9} n.

def split_tree_frame(shown):
    """shown: how many steps are drawn: 1-4 rows of the tree, 5 the deep rows and the depths, 6 the total."""
    w, h = 1100, 560
    xs0, top, row = 140, 60, 74                      # the tree's left edge, the first row, the row step
    rx = 880                                         # the column of partition steps
    nodes = {                                        # name: (row, x, label)
        "r": (0, 470, "n"),
        "a": (1, 290, "n/10"), "b": (1, 650, "9n/10"),
        "aa": (2, 210, "n/100"), "ab": (2, 370, "9n/100"), "ba": (2, 570, "9n/100"), "bb": (2, 730, "81n/100"),
        "bba": (3, 650, "81n/1000"), "bbb": (3, 800, "729n/1000"),
    }
    edges = [("r", "a"), ("r", "b"), ("a", "aa"), ("a", "ab"), ("b", "ba"), ("b", "bb"), ("bb", "bba"), ("bb", "bbb")]
    rows_shown = min(shown, 4)
    y = lambda r: top + r * row
    defs = arrow_marker(INK) + arrow_marker(TAKE)
    body = [f'<text x="{rx}" y="{top - 30}" font-size="22" fill="{INK}" font-weight="bold">partition steps</text>']
    for a, b in edges:
        (ra, xa, _), (rb, xb, _) = nodes[a], nodes[b]
        if rb < rows_shown:
            body.append(f'<line x1="{xa}" y1="{y(ra) + 10}" x2="{xb}" y2="{y(rb) - 24}" stroke="{INK}" stroke-width="1.5"/>')
    for name, (r, x, label) in nodes.items():
        if r < rows_shown:
            body.append(f'<text x="{x}" y="{y(r)}" text-anchor="middle" font-size="24" fill="#000000">{label}</text>')
    if rows_shown >= 3:                              # stubs: the other calls go on, not drawn
        for name in ["aa", "ab", "ba"] + (["bba"] if rows_shown >= 4 else []):
            r, x, _ = nodes[name]
            for dx in (-22, 22):
                body.append(f'<line x1="{x}" y1="{y(r) + 12}" x2="{x + dx}" y2="{y(r) + 40}" stroke="{GREY}" '
                            f'stroke-width="1.5" stroke-dasharray="4 4"/>')
    for r in range(rows_shown):
        body.append(f'<text x="{rx}" y="{y(r)}" font-size="24" fill="{TAKE}">n</text>')
    if shown >= 4:                                   # the shortest path ends: 1 item, at depth log_10 n
        x, yl = nodes["aa"][1] - 60, y(3) + 30
        body.append(f'<line x1="{nodes["aa"][1] - 22}" y1="{y(2) + 40}" x2="{x}" y2="{yl - 24}" stroke="{GREY}" '
                    f'stroke-width="1.5" stroke-dasharray="4 4"/>')
        body.append(f'<text x="{x}" y="{yl}" text-anchor="middle" font-size="24" fill="#000000">1</text>')
        body.append(f'<line x1="70" y1="{y(0) - 8}" x2="70" y2="{yl - 8}" stroke="{TAKE}" stroke-width="2" '
                    f'marker-start="url(#arr{TAKE[1:]})" marker-end="url(#arr{TAKE[1:]})"/>')
        body.append(log_label(82, (y(0) + yl) / 2, "10", "start", TAKE, 22))
    if shown >= 5:                                   # the longest path: at depth log_{10/9} n
        x, yl = nodes["bbb"][1] + 40, y(6)
        body.append(f'<line x1="{nodes["bbb"][1] + 10}" y1="{y(3) + 12}" x2="{x}" y2="{yl - 24}" stroke="{GREY}" '
                    f'stroke-width="1.5" stroke-dasharray="4 4"/>')
        body.append(f'<text x="{x}" y="{yl}" text-anchor="middle" font-size="24" fill="#000000">1</text>')
        body.append(f'<line x1="30" y1="{y(0) - 8}" x2="30" y2="{yl - 8}" stroke="{INK}" stroke-width="2" '
                    f'marker-start="url(#arr{INK[1:]})" marker-end="url(#arr{INK[1:]})"/>')
        body.append(f'<g transform="translate(16, {(y(0) + yl) / 2 + 60}) rotate(-90)">{log_label(0, 0, "10/9", "start", INK, 22)}</g>')
        body.append(f'<text x="470" y="{y(4) + 6}" text-anchor="middle" font-size="26" fill="{GREY}">⋮</text>')
        for r in (4, 5, 6):
            body.append(f'<text x="{rx}" y="{y(r)}" font-size="24" fill="{TAKE}">≤ n</text>')
    if shown >= 6:
        yt = y(6) + 30
        body.append(f'<line x1="{rx - 10}" y1="{yt - 18}" x2="{rx + 150}" y2="{yt - 18}" stroke="{INK}" stroke-width="1.5"/>')
        body.append(f'<text x="{rx}" y="{yt + 12}" font-size="24" fill="{INK}" font-weight="bold">≤ n · log'
                    f'<tspan font-size="16" dy="7">10/9</tspan><tspan dy="-7"> n</tspan></text>')
    return svg_page(w, h, body, defs)


def split_tree_frames():
    return [split_tree_frame(k) for k in range(1, 7)]


# Good and bad pivots: where the pivot lands in the sorted order of the items of the call.

def good_pivot_figure():
    n, cw, x0 = 16, 50, 250
    w, h = x0 + n * cw + 20, 390
    body = []
    def row(y, label, parts):
        """parts: (first, count, fill, text) cells of a row of n cells."""
        body.append(f'<text x="{x0 - 16}" y="{y + 37}" text-anchor="end" font-size="28" fill="{INK}">{esc(label)}</text>')
        for first, count, fill, text in parts:
            x = x0 + first * cw
            body.append(f'<rect x="{x}" y="{y}" width="{count * cw}" height="56" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>')
            body.append(f'<text x="{x + count * cw / 2}" y="{y + 37}" text-anchor="middle" font-size="28" fill="#000000">{esc(text)}</text>')
    good, bad = DONE, LARGE
    y = 40
    for k in range(n):
        body.append(f'<text x="{x0 + k * cw + cw / 2}" y="{y - 10}" text-anchor="middle" font-size="20" fill="{GREY}">{k}</text>')
    row(y, "pivot lands at", [(0, 4, bad, "bad"), (4, 8, good, "good: the middle half"), (12, 4, bad, "bad")])
    for k, label in [(4, "n/4"), (12, "3n/4")]:
        x = x0 + k * cw
        body.append(f'<path d="M {x} {y + 62} L {x - 8} {y + 76} L {x + 8} {y + 76} Z" fill="{INK}"/>')
        body.append(f'<text x="{x}" y="{y + 102}" text-anchor="middle" font-size="26" fill="{INK}">{label}</text>')
    row(160, "a good pivot", [(0, 4, UNSEEN, "n/4"), (4, 1, PIVOT, ""), (5, 11, UNSEEN, "3n/4 at most")])
    row(228, "a good pivot", [(0, 8, UNSEEN, "n/2"), (8, 1, PIVOT, ""), (9, 7, UNSEEN, "n/2")])
    row(296, "a bad pivot", [(0, 1, UNSEEN, ""), (1, 1, PIVOT, ""), (2, 14, UNSEEN, "more than 3n/4")])
    body.append(f'<text x="{x0}" y="{h - 12}" font-size="26" fill="{INK}">orange: the pivot, in its final place</text>')
    return svg_page(w, h, body)


# The parts of the average-case recurrence, one figure per highlighted part of the formula (same colors as the slide):
# partition (yellow), the two recursive calls when the pivot lands at a[k] (blue), the average over k (green).

HL_PARTITION, HL_CALLS, HL_AVERAGE = "#fff2a8", SMALL, DONE
REC_N, REC_CW, REC_X0 = 16, 50, 30                  # an abstract list of n cells


def rec_bar(y, parts, h=56, size=26, cw=REC_CW, x0=REC_X0):
    """parts: (first cell, count, fill, text)."""
    body = []
    for first, count, fill, text in parts:
        x = x0 + first * cw
        body.append(f'<rect x="{x}" y="{y}" width="{count * cw}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>')
        body.append(f'<text x="{x + count * cw / 2}" y="{y + h / 2 + size * 0.35}" text-anchor="middle" font-size="{size}" '
                    f'fill="#000000">{esc(text)}</text>')
    return body


def rec_index(y, k, text, cw=REC_CW, x0=REC_X0):
    return f'<text x="{x0 + k * cw + cw / 2}" y="{y}" text-anchor="middle" font-size="22" fill="{GREY}">{esc(text)}</text>'


def rec_partition_figure():
    w, h = REC_X0 * 2 + REC_N * REC_CW, 120
    body = [rec_index(30, 0, "a[0]"), rec_index(30, REC_N - 1, "a[n − 1]")]
    body += rec_bar(44, [(0, REC_N - 1, HL_PARTITION, "the other n − 1 items"), (REC_N - 1, 1, PIVOT, "p")])
    return svg_page(w, h, body)


def rec_calls_figure():
    k, n = 6, REC_N
    w, h = REC_X0 * 2 + n * REC_CW, 190
    body = [rec_index(30, 0, "a[0]"), rec_index(30, k, "a[k]"), rec_index(30, n - 1, "a[n − 1]")]
    body += rec_bar(44, [(0, k, HL_CALLS, "k items"), (k, 1, PIVOT, "p"), (k + 1, n - k - 1, HL_CALLS, "n − 1 − k items")])
    for first, count, text in [(0, k, "quick_sort: C(k)"), (k + 1, n - k - 1, "quick_sort: C(n − 1 − k)")]:
        x1, x2 = REC_X0 + first * REC_CW + 4, REC_X0 + (first + count) * REC_CW - 4
        body.append(f'<path d="M {x1} 110 L {x1} 122 L {x2} 122 L {x2} 110" fill="none" stroke="{INK}" stroke-width="2"/>')
        body.append(f'<text x="{(x1 + x2) / 2}" y="160" text-anchor="middle" font-size="26" fill="{INK}">{esc(text)}</text>')
    return svg_page(w, h, body)


def rec_average_figure():
    n, cw, x0, row, bh = REC_N, 32, 190, 44, 34
    w, h = x0 + n * cw + 300, 40 + 5 * row
    body = []
    for r, (label, k) in enumerate([("k = 0", 0), ("k = 1", 1), ("k = 2", 2), (LV_DOTS, None), ("k = n − 1", n - 1)]):
        y = 20 + r * row
        mid = y + bh / 2 + 10
        body.append(f'<text x="{x0 - 16}" y="{mid}" text-anchor="end" font-size="28" fill="{INK}">{esc(label)}</text>')
        if k is None:
            body.append(f'<text x="{x0 + n * cw / 2}" y="{mid}" text-anchor="middle" font-size="30" fill="{INK}">{LV_DOTS}</text>')
            continue
        parts = [(first, count, HL_CALLS, "") for first, count in [(0, k), (k + 1, n - k - 1)] if count > 0]
        body += rec_bar(y, parts + [(k, 1, PIVOT, "")], h=bh, cw=cw, x0=x0)
        body.append(f'<text x="{x0 + n * cw + 24}" y="{mid}" font-size="28" fill="{INK}">probability 1/n</text>')
    return svg_page(w, h, body)


# Why the sum of C(k) + C(n - 1 - k) is 2 (C(0) + ... + C(n - 1)), for n = 5: one row per place of the pivot,
# each part colored by its size; the left parts are C(0), ..., C(4), the right parts the same terms in reverse order.

TWICE_N = 5
SIZE_FILLS = ["#eeeeee", "#dbe6f6", "#c8ead5", "#fde3c8", "#e6d8f2"]      # the color of a part of size 0, 1, ..., 4


def twice_frame(step):
    """step 0: the rows; 1: the left column; 2: the right column; 3: the total."""
    n, cw, x0, row, bh = TWICE_N, 56, 110, 46, 38
    lx, rx, tw = x0 + n * cw + 60, x0 + n * cw + 230, 120    # the columns of the left and the right terms
    top = 44
    w, h = 840, top + n * row + 126
    body = [f'<text x="{x0 + n * cw / 2}" y="{top - 14}" text-anchor="middle" font-size="24" fill="{INK}" font-weight="bold">the pivot at a[k]</text>',
            f'<text x="{lx + tw / 2}" y="{top - 14}" text-anchor="middle" font-size="24" fill="{INK}" font-weight="bold">left</text>',
            f'<text x="{rx + tw / 2}" y="{top - 14}" text-anchor="middle" font-size="24" fill="{INK}" font-weight="bold">right</text>']
    for k in range(n):
        y = top + k * row
        mid = y + bh / 2 + 10
        body.append(f'<text x="{x0 - 16}" y="{mid}" text-anchor="end" font-size="28" fill="{INK}">k = {k}</text>')
        parts = [(first, count, SIZE_FILLS[count], "") for first, count in [(0, k), (k + 1, n - 1 - k)] if count > 0]
        body += rec_bar(y, parts + [(k, 1, PIVOT, "")], h=bh, cw=cw, x0=x0)
        for x, size in [(lx, k), (rx, n - 1 - k)]:
            body.append(f'<rect x="{x}" y="{y}" width="{tw}" height="{bh}" rx="6" fill="{SIZE_FILLS[size]}" stroke="{INK}" stroke-width="1"/>')
            body.append(f'<text x="{x + tw / 2}" y="{mid}" text-anchor="middle" font-size="28" fill="#000000">C({size})</text>')
        body.append(f'<text x="{(lx + tw + rx) / 2}" y="{mid}" text-anchor="middle" font-size="28" fill="{INK}">+</text>')
    if step in (1, 2):
        x = lx if step == 1 else rx
        body.append(f'<rect x="{x - 8}" y="{top - 8}" width="{tw + 16}" height="{n * row + 6}" rx="10" fill="none" '
                    f'stroke="{TAKE}" stroke-width="4"/>')
    lines = ["left:  C(0) + C(1) + C(2) + C(3) + C(4)",
             "right: C(4) + C(3) + C(2) + C(1) + C(0)",
             "the same terms: the sum is 2 · (C(0) + ... + C(4))"]
    for r, text in enumerate(lines[:step]):
        color = TAKE if r == step - 1 and step < 3 else INK
        weight = ' font-weight="bold"' if r == 2 else ""
        body.append(f'<text x="40" y="{top + n * row + 40 + 38 * r}" font-size="28" fill="{color}"{weight} '
                    f'xml:space="preserve">{esc(text)}</text>')
    return svg_page(w, h, body)


def twice_frames():
    return [twice_frame(step) for step in range(4)]


# The average size of the bigger part, n = 8: one row per place of the pivot, the bigger part green.
# Three examples, then all the rows, then the bigger parts lined up on the left, against their average (about 3n/4).

BIG_N = 8


def bigger_frame(rows, lined_up=False):
    n, cw, x0, row, bh, top = BIG_N, 60, 150, 50, 38, 20
    w, h = 900, top + n * row + 90
    body = []
    for k in rows:
        y = top + k * row
        mid = y + bh / 2 + 10
        big = max(k, n - 1 - k)
        body.append(f'<text x="{x0 - 16}" y="{mid}" text-anchor="end" font-size="28" fill="{INK}">k = {k}</text>')
        if lined_up:
            body += rec_bar(y, [(0, big, DONE, "")], h=bh, cw=cw, x0=x0)
        else:
            left, right = (DONE, UNSEEN) if k > n - 1 - k else (UNSEEN, DONE)
            parts = [(first, count, fill, "") for first, count, fill in [(0, k, left), (k + 1, n - 1 - k, right)] if count > 0]
            body += rec_bar(y, parts + [(k, 1, PIVOT, "")], h=bh, cw=cw, x0=x0)
        body.append(f'<text x="{x0 + n * cw + 30}" y="{mid}" font-size="28" fill="{TAKE}">{big}</text>')
    if lined_up:
        bottom = top + n * row
        for size, label in [(n / 2, "n/2"), (n, "n")]:
            x = x0 + size * cw
            body.append(f'<line x1="{x}" y1="{top - 6}" x2="{x}" y2="{bottom}" stroke="{GREY}" stroke-width="1.5"/>')
            body.append(f'<text x="{x}" y="{bottom + 30}" text-anchor="middle" font-size="26" fill="{GREY}">{label}</text>')
        avg = sum(max(k, n - 1 - k) for k in range(n)) / n
        x = x0 + avg * cw
        body.append(f'<line x1="{x}" y1="{top - 10}" x2="{x}" y2="{bottom + 6}" stroke="{INK}" stroke-width="3" stroke-dasharray="8 6"/>')
        body.append(f'<text x="{x}" y="{bottom + 70}" text-anchor="middle" font-size="28" fill="{INK}" font-weight="bold">'
                    f'average: {avg:g}, about 3/4 of {n}</text>')
    return svg_page(w, h, body)


def bigger_frames():
    return [bigger_frame([1]), bigger_frame([1, 3]), bigger_frame([1, 3, 6]),
            bigger_frame(range(BIG_N)), bigger_frame(range(BIG_N), lined_up=True)]


# The pivot always at a quarter: every call splits into 1/4 and 3/4, level by level (as the best and worst case).
# The longest path, always the bigger part (orange), has about 2.4 log2 n levels.

def quarter_frames():
    def split(parts):                                # parts: (start, size) as fractions of n -> the next level
        return [q for s, z in parts for q in [(s, z / 4), (s + z / 4, 3 * z / 4)]]
    levels = [[(0, 1)]]
    for _ in range(3):
        levels.append(split(levels[-1]))
    def bars(parts):
        out = []
        for s, z in parts:
            label = {1: "n", 1 / 4: "n/4", 3 / 4: "3n/4", 9 / 16: "9n/16", 3 / 16: "3n/16", 27 / 64: "27n/64"}.get(z, "")
            fill = LARGE if s + z == 1 else UNSEEN       # the rightmost call: always the bigger part
            out.append((s * LV_BW, max(z * LV_BW - LV_GAP, 3), label, fill, 0))
        return out
    rows = [(f"depth {d}", bars(p), "n") for d, p in enumerate(levels)]
    rows += [(LV_DOTS, None, LV_DOTS),
             ("≈ 2.4 log₂ n", [(LV_BW - 14, 14, "", DONE, 0)], "≤ n")]
    total = ["the longest path: n, 3n/4, 9n/16, 27n/64, ..., 1",
             "≈ 2.4 log₂ n levels, ≤ n steps each: ≈ 2.4 n log₂ n"]
    return levels_frames(rows, total)


# A real run: 64 items in random order; one row per depth, each call a bar over its range a[lo:hi];
# green: a good pivot (both parts at most 3/4 of the call's items), orange: a bad one; the pivot is the dark cell.

RUN_N, RUN_SEED = 64, 3


def random_run_calls():
    import random
    rng = random.Random(RUN_SEED)
    a = rng.sample(range(RUN_N), RUN_N)
    calls = []                                       # (lo, hi, depth, p or None)

    def partition(lo, hi):                           # Lomuto, as in code/quick_sort.py
        pivot = a[hi - 1]
        i = lo
        for j in range(lo, hi - 1):
            if a[j] <= pivot:
                a[i], a[j] = a[j], a[i]
                i += 1
        a[i], a[hi - 1] = a[hi - 1], a[i]
        return i

    def quick_sort(lo, hi, depth):
        if hi - lo == 0:
            return
        if hi - lo == 1:
            calls.append((lo, hi, depth, None))
            return
        p = partition(lo, hi)
        calls.append((lo, hi, depth, p))
        quick_sort(lo, p, depth + 1)
        quick_sort(p + 1, hi, depth + 1)

    quick_sort(0, RUN_N, 0)
    return calls


def is_good(lo, hi, p):
    m = hi - lo
    return max(p - lo, hi - p - 1) <= 3 * m / 4


def random_run_frame(calls, rows_shown, final):
    cw, x0, top, row, bh = 14, 150, 50, 32, 24
    depth = max(c[2] for c in calls)
    rx = x0 + RUN_N * cw + 20
    w = rx + 70
    h = top + (depth + 1) * row + 90
    body = [f'<text x="{x0}" y="{top - 20}" font-size="24" fill="{INK}" font-weight="bold">the calls, at their place in the list (n = {RUN_N})</text>',
            f'<text x="{rx}" y="{top - 20}" font-size="24" fill="{INK}" font-weight="bold">items</text>']
    for d in range(min(rows_shown, depth + 1)):
        y = top + d * row
        body.append(f'<text x="{x0 - 12}" y="{y + bh / 2 + 7}" text-anchor="end" font-size="22" fill="{INK}">depth {d}</text>')
        items = 0
        for lo, hi, cd, p in calls:
            if cd != d:
                continue
            items += hi - lo
            fill = GREY_FILL if p is None else (DONE if is_good(lo, hi, p) else LARGE)
            body.append(f'<rect x="{x0 + lo * cw}" y="{y}" width="{(hi - lo) * cw}" height="{bh}" fill="{fill}" stroke="{INK}" stroke-width="1"/>')
            if p is not None:
                body.append(f'<rect x="{x0 + p * cw}" y="{y}" width="{cw}" height="{bh}" fill="{INK}"/>')
        body.append(f'<text x="{rx}" y="{y + bh / 2 + 7}" font-size="22" fill="{TAKE}">{items}</text>')
    yl = top + (depth + 1) * row + 24
    x = x0
    for text, fill in [("good pivot", DONE), ("bad pivot", LARGE), ("the pivot", INK), ("1 item", GREY_FILL)]:
        body.append(f'<rect x="{x}" y="{yl - 16}" width="22" height="22" fill="{fill}" stroke="{INK}" stroke-width="1"/>')
        body.append(f'<text x="{x + 28}" y="{yl}" font-size="22" fill="{INK}">{text}</text>')
        x += 70 + 13 * len(text)
    if final:
        good = sum(1 for lo, hi, d, p in calls if p is not None and is_good(lo, hi, p))
        bad = sum(1 for lo, hi, d, p in calls if p is not None) - good
        body.append(f'<text x="{w / 2}" y="{yl + 46}" text-anchor="middle" font-size="24" fill="{INK}" font-weight="bold">'
                    f'{esc(f"{good} good pivots, {bad} bad. Depth {depth}, log₂ {RUN_N} = 6. Every row: at most {RUN_N} items.")}</text>')
    return svg_page(w, h, body)


GREY_FILL = "#e4e4e4"


def random_run_frames():
    calls = random_run_calls()
    depth = max(c[2] for c in calls)
    return [random_run_frame(calls, r, False) for r in range(1, depth + 2)] + [random_run_frame(calls, depth + 1, True)]


# ---------- output ----------

def write(out_dir, prefix, frames, attrs):
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        if name.endswith(".svg"):
            os.remove(os.path.join(out_dir, name))
    lines = ["::: {.r-stack}"]
    for k, text in enumerate(frames):
        path = f"{out_dir}/{prefix}_{k:02d}.svg"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        if k > 0:
            lines.append("")             # one image per paragraph: each one is a layer of the stack
        fragment = "" if k == 0 else ".fragment "
        lines.append(f"![]({path}){{{fragment}{attrs}}}")
    lines.append(":::")
    print("\n".join(lines) + "\n")


def main():
    write("media/partition_lomuto", "lomuto", lomuto_frames(), "width=100%")
    write("media/partition_hoare", "hoare", hoare_frames(), "width=100%")
    write("media/partition_lomuto_idea", "idea", lomuto_idea_frames(), "width=100%")
    write("media/quicksort_idea", "qs_idea", quicksort_idea_frames(), "width=100%")
    write("media/partition_example", "example", partition_example_frames(), "height=360px")
    write("media/quicksort_calls", "calls", quicksort_calls_frames(), "height=500px")
    write("media/quicksort_stack", "stack", quicksort_calls_frames(calls_stack_frame, three_steps=True), "width=100%")
    write("media/quicksort_best", "best", best_case_frames(), "width=100%")
    write("media/quicksort_worst", "worst", worst_case_frames(), "width=100%")
    write("media/quicksort_split", "split", split_tree_frames(), "width=100%")
    write("media/quicksort_good", "good", [good_pivot_figure()], "width=100%")
    write("media/quicksort_run", "run", random_run_frames(), "width=100%")
    write("media/quicksort_recurrence", "rec", [rec_partition_figure(), rec_calls_figure(), rec_average_figure()], "")
    write("media/quicksort_twice", "twice", twice_frames(), "height=370px")
    write("media/quicksort_bigger", "bigger", bigger_frames(), "height=480px")
    write("media/quicksort_quarter", "quarter", quarter_frames(), "width=100%")
    write("media/quickselect_worst", "worst", quickselect_worst_frames(), "width=100%")
    write("media/quickselect_best", "best", quickselect_best_frames(), "width=100%")
    write("media/quickselect_average", "average", quickselect_average_frames(), "width=100%")


if __name__ == "__main__":
    main()
