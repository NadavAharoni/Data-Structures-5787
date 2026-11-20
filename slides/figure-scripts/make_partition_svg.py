# Generate the partition figures, one picture per click (the slides stack them with .r-stack + .fragment):
#   media/partition_lomuto/lomuto_{k}.svg  Lomuto partition of [5, 6, 1, 8, 3, 7, 2, 4], pivot = last item
#   media/partition_hoare/hoare_{k}.svg    Hoare partition of the same list, pivot = first item
#   media/partition_lomuto_idea/idea_{k}.svg  the idea of Lomuto: the sections, and the two cases for a[j]
#   media/quicksort_idea/qs_idea_{k}.svg   the idea of quicksort: the list after partition, and the two recursive calls
#   media/partition_example/example_{k}.svg  what partition does: 12 numbers from 1 to 100, before and after
#   media/quicksort_calls/calls_{k}.svg    the recursion of quicksort: one row per depth, with lo and hi of each call
#   media/quicksort_stack/stack_{k}.svg    the same, with the calls as boxes (a, lo, hi) on the left and the list on the right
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
    (a, lo, hi), indented by depth, in the order they are made; on the right the one list. The parameter a of every
    call that has not returned yet is an arrow to that list; lo and hi of the current call are marked under it."""
    n = len(a)
    w, h = 1000, 530
    bx, by, indent, step = 20, 56, 40, 42            # the first box, the indent per depth, the row step
    aw, low, hiw, bh = 50, 66, 72, 32                # the widths of the a, lo and hi parts, the box height
    cw, ch = 50, 50
    x0, y0 = w - 50 - n * cw, 200                    # the list (room on the right for the label hi=10)
    gutter = bx + 3 * indent + aw + low + hiw + 16   # right of the widest box (depth 3)
    defs = []
    body = [f'<text x="{bx}" y="{by - 18}" font-size="20" fill="{INK}">quick_sort(a, lo, hi), indented by depth</text>']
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
        x, y = bx + d * indent, by + row * step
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


def quicksort_calls_frames(render=None):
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
            snapshot((lo, hi), text=f"{call}: 1 item, nothing to do")
        else:
            pivot = a[hi - 1]
            # two steps per call: the call (its range, before partition), then its partition
            snapshot((lo, hi), pivot_at=hi - 1, partitioned=False, text=f"{call}: pivot = a[{hi - 1}] = {pivot}")
            p = partition(lo, hi)
            empty = []
            if p == lo:
                empty.append("the left part is empty")
            if p == hi - 1:
                empty.append("the right part is empty")
            more = f" ({', '.join(empty)})" if empty else ""
            snapshot((lo, hi), pivot_at=p, partitioned=True, text=f"{call}: pivot {pivot} goes to a[{p}]{more}")
            done.add(p)
            quick_sort(lo, p, depth + 1)
            quick_sort(p + 1, hi, depth + 1)
        bar[3] = "finished"
        for b in reversed(bars):                     # the caller is active again
            if b[3] == "waiting":
                b[3] = "active"
                break

    quick_sort(0, len(a), 0)
    depth = max(b[2] for b in bars)
    snapshot(None, text=f"Sorted. The depth of the recursion: {depth}")
    return frames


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
    write("media/quicksort_stack", "stack", quicksort_calls_frames(calls_stack_frame), "width=100%")


if __name__ == "__main__":
    main()
