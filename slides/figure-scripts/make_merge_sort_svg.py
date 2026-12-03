# Generate the merge sort figures, one picture per click (the slides stack them with .r-stack + .fragment):
#   media/merge_steps/merge_{k}.svg  merging [1, 3, 5, 6] and [2, 4, 7, 8], one item per picture
#   media/merge_sort_tree/tree_{k}.svg  merge sort of [6, 5, 3, 1, 8, 7, 2, 4], one level per picture (used in slides/private/leftover-slides.md)
#   media/merge_sort_calls/calls_{k}.svg  the same, one call / merge / return per picture, in the order they run;
#       on return the two halves disappear and the sorted result replaces the call above them
#   media/merge_sort_cost/cost_{k}.svg  the copies of each merge level (n per level), merging the tree upwards level by level
# Run from any folder, e.g. from the repo root:  python slides/figure-scripts/make_merge_sort_svg.py
# It prints the Markdown for both stacks, to paste into slides/data-structures-slides.md.

import os
from pathlib import Path

os.chdir(Path(__file__).resolve().parent.parent)   # the slides folder: the media/... paths below are the deck's paths

A, B = [1, 3, 5, 6], [2, 4, 7, 8]
START = [6, 5, 3, 1, 8, 7, 2, 4]

SORTED, NEW, UNSORTED, USED = "#dbe6f6", "#ffd27f", "#ffffff", "#eeeeee"
INK, TAKE, GREY = "#1f3a68", "#2e8b57", "#999999"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(width, height, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" font-family="Consolas, monospace" font-size="24">\n'
            f'<rect width="{width}" height="{height}" fill="#ffffff"/>\n' + "\n".join(body) + "\n</svg>\n")


def cell(x, y, w, h, value, fill, stroke=INK, stroke_width=1.5, color="#000000"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="{stroke_width}"/>\n'
            f'<text x="{x + w / 2}" y="{y + h / 2 + 8}" text-anchor="middle" fill="{color}">{value}</text>')


def pointer(x, y, label):
    return (f'<path d="M {x} {y} L {x - 9} {y + 14} L {x + 9} {y + 14} Z" fill="{INK}"/>\n'
            f'<text x="{x}" y="{y + 36}" text-anchor="middle" font-size="20" fill="{INK}">{label}</text>')


def arrow(x1, y1, x2, y2):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2 - 4}" stroke="{TAKE}" stroke-width="2.5"/>\n'
            f'<path d="M {x2 - 6} {y2 - 12} L {x2} {y2 - 2} L {x2 + 6} {y2 - 12}" fill="none" '
            f'stroke="{TAKE}" stroke-width="2.5"/>')


# ---------- merging two sorted lists ----------

MW, MH = 760, 330
CW, CH = 60, 50
AX = 110                                  # left edge of a
BX = MW - 110 - len(B) * CW               # left edge of b
TOP_Y, RES_Y = 58, 200
RX = (MW - (len(A) + len(B)) * CW) // 2   # left edge of result


def merge_frame(i, j, result, taken_a=(), taken_b=(), new=(), compared=None, message="", show_pointers=True):
    """taken_a/taken_b: indexes moved to the result in this picture; new: (x of the source, position in result);
    compared: ("a" or "b", index) of the item that lost the comparison."""
    body = [f'<text x="{AX - 14}" y="{TOP_Y + 33}" text-anchor="end" font-size="22" fill="{INK}">a</text>',
            f'<text x="{BX - 14}" y="{TOP_Y + 33}" text-anchor="end" font-size="22" fill="{INK}">b</text>',
            f'<text x="{RX - 14}" y="{RES_Y + 33}" text-anchor="end" font-size="20" fill="{INK}">result</text>']
    if show_pointers:
        body.append(f'<text x="20" y="28" font-size="20" fill="{INK}">i = {i}    j = {j}</text>')
    for name, xs, values, used_up_to, taken in [("a", AX, A, i, taken_a), ("b", BX, B, j, taken_b)]:
        for k, v in enumerate(values):
            x = xs + k * CW
            if compared == (name, k):
                body.append(cell(x, TOP_Y, CW, CH, v, SORTED, INK, 3.5))
            elif k in taken:
                body.append(cell(x, TOP_Y, CW, CH, v, SORTED, TAKE, 4))
            elif k < used_up_to:
                body.append(cell(x, TOP_Y, CW, CH, v, USED, GREY, 1.5, GREY))
            else:
                body.append(cell(x, TOP_Y, CW, CH, v, SORTED))
    if show_pointers:
        if i < len(A):
            body.append(pointer(AX + i * CW + CW / 2, TOP_Y + CH + 6, "i"))
        if j < len(B):
            body.append(pointer(BX + j * CW + CW / 2, TOP_Y + CH + 6, "j"))
    for k in range(len(A) + len(B)):
        x = RX + k * CW
        if k < len(result):
            body.append(cell(x, RES_Y, CW, CH, result[k], NEW if k in new else SORTED))
        else:
            body.append(f'<rect x="{x}" y="{RES_Y}" width="{CW}" height="{CH}" fill="{UNSORTED}" '
                        f'stroke="{GREY}" stroke-dasharray="6 4"/>')
    for src_x, k in new:
        body.append(arrow(src_x, TOP_Y + CH + 46, RX + k * CW + CW / 2, RES_Y))
    body.append(f'<text x="{MW / 2}" y="{MH - 16}" text-anchor="middle" font-size="22" fill="{INK}">'
                f'{esc(message)}</text>')
    return svg(MW, MH, body)


def merge_frames():
    frames = [merge_frame(0, 0, [], message="a and b are sorted. Compare the first items.")]
    result = []
    i = j = 0
    comparisons = 0
    while i < len(A) and j < len(B):
        comparisons += 1
        if A[i] <= B[j]:
            message = f"a[{i}] = {A[i]} ≤ b[{j}] = {B[j]}: take {A[i]} from a."
            result.append(A[i])
            frames.append(merge_frame(i, j, result, taken_a=(i,), compared=("b", j),
                                      new=((AX + i * CW + CW / 2, len(result) - 1),), message=message))
            i += 1
        else:
            message = f"b[{j}] = {B[j]} < a[{i}] = {A[i]}: take {B[j]} from b."
            result.append(B[j])
            frames.append(merge_frame(i, j, result, taken_b=(j,), compared=("a", i),
                                      new=((BX + j * CW + CW / 2, len(result) - 1),), message=message))
            j += 1
    if i < len(A):
        rest, name, xs, start, taken = A[i:], "a", AX, i, "a"
    else:
        rest, name, xs, start, taken = B[j:], "b", BX, j, "b"
    other = "b" if name == "a" else "a"
    new = tuple((xs + k * CW + CW / 2, len(result) + n) for n, k in enumerate(range(start, start + len(rest))))
    result += rest
    indexes = tuple(range(start, start + len(rest)))
    frames.append(merge_frame(i, j, result, taken_a=indexes if taken == "a" else (),
                              taken_b=indexes if taken == "b" else (), new=new,
                              message=f"{other} is used up: copy the rest of {name}."))
    frames.append(merge_frame(len(A), len(B), result, show_pointers=False,
                              message=f"Done: {len(result)} items, {comparisons} comparisons."))
    return frames


# ---------- merge sort, level by level ----------

TW = 640
TCW, TCH, GAP, ROW = 46, 40, 20, 62
TX = 130
TY = 16


def tree_rows():
    """[(label, group size, values)]: the split levels, then the merge levels."""
    rows = []
    size = len(START)
    while size >= 1:
        rows.append(("split" if size < len(START) else "start", size, START[:]))
        size //= 2
    size = 2
    while size <= len(START):
        values = []
        for g in range(0, len(START), size):
            values += sorted(START[g:g + size])
        rows.append(("merge", size, values))
        size *= 2
    return rows


def tree_x(k, size):
    """x of item k in a row split into groups of the given size; rows are centered."""
    gaps = len(START) // size - 1
    max_gaps = len(START) - 1
    return TX + (max_gaps - gaps) * GAP / 2 + k * TCW + (k // size) * GAP


def group_center(g, size):
    first = g * size
    return (tree_x(first, size) + tree_x(first + size - 1, size) + TCW) / 2


def tree_frame(rows, shown):
    width = TX + len(START) * TCW + (len(START) - 1) * GAP + 30
    height = TY + len(rows) * ROW + 4
    body = []
    for r, (label, size, values) in enumerate(rows[:shown]):
        y = TY + r * ROW
        body.append(f'<text x="20" y="{y + 28}" font-size="20" fill="{INK}">{label}</text>')
        # Lines from the groups of the previous row
        if r > 0:
            prev_size = rows[r - 1][1]
            for g in range(len(START) // max(size, prev_size)):
                if size < prev_size:                     # splitting: one group into two
                    for child in (2 * g, 2 * g + 1):
                        body.append(f'<line x1="{group_center(g, prev_size)}" y1="{y - ROW + TCH}" '
                                    f'x2="{group_center(child, size)}" y2="{y}" stroke="{GREY}" stroke-width="1.5"/>')
                elif size > prev_size:                   # merging: two groups into one
                    for child in (2 * g, 2 * g + 1):
                        body.append(f'<line x1="{group_center(child, prev_size)}" y1="{y - ROW + TCH}" '
                                    f'x2="{group_center(g, size)}" y2="{y}" stroke="{TAKE}" stroke-width="1.5"/>')
        is_sorted = label == "merge" or size == 1
        newest = r == shown - 1 and r > 0
        for k, v in enumerate(values):
            fill = (NEW if newest else SORTED) if is_sorted else UNSORTED
            body.append(cell(tree_x(k, size), y, TCW, TCH, v, fill))
    return svg(width, height, body)


def tree_frames():
    rows = tree_rows()
    return [tree_frame(rows, shown) for shown in range(1, len(rows) + 1)]


# ---------- merge sort, in the order of the recursive calls, folding back on return ----------

DEPTHS = START.__len__().bit_length()        # rows 0..3 for the calls on 8, 4, 2, 1 items, row 4 for a merge


def size_at(depth):
    return len(START) >> depth


def calls_frame(nodes, merge, current, text):
    """nodes: {(depth, group): (values, sorted?)} for the calls that are open or have returned;
    merge: (depth, group, values) for a merge result shown below its two halves, or None;
    current: the (depth, group) added or changed in this picture."""
    width = TX + len(START) * TCW + (len(START) - 1) * GAP + 30
    height = TY + (DEPTHS + 1) * ROW + 44
    body = []
    for depth in range(DEPTHS):
        if any(d == depth for d, _ in nodes):
            body.append(f'<text x="20" y="{TY + depth * ROW + 28}" font-size="20" fill="{INK}">depth {depth}</text>')
    for (depth, g), (values, is_sorted) in nodes.items():
        size, y = size_at(depth), TY + depth * ROW
        if depth > 0:
            body.append(f'<line x1="{group_center(g // 2, size * 2)}" y1="{y - ROW + TCH}" '
                        f'x2="{group_center(g, size)}" y2="{y}" stroke="{GREY}" stroke-width="1.5"/>')
        is_current = (depth, g) == current
        for k, v in enumerate(values):
            fill = (NEW if is_current else SORTED) if is_sorted else UNSORTED
            body.append(cell(tree_x(g * size + k, size), y, TCW, TCH, v, fill, INK, 3.5 if is_current else 1.5))
    if merge:
        depth, g, values = merge                 # the merge of the two calls at depth + 1, shown at depth + 2
        size, y = size_at(depth), TY + (depth + 2) * ROW
        body.append(f'<text x="20" y="{y + 28}" font-size="20" fill="{INK}">merge</text>')
        for child in (2 * g, 2 * g + 1):
            body.append(f'<line x1="{group_center(child, size // 2)}" y1="{y - ROW + TCH}" '
                        f'x2="{group_center(g, size)}" y2="{y}" stroke="{TAKE}" stroke-width="1.5"/>')
        for k, v in enumerate(values):
            body.append(cell(tree_x(g * size + k, size), y, TCW, TCH, v, NEW, INK, 3.5))
    body.append(f'<text x="{width / 2}" y="{height - 14}" text-anchor="middle" font-size="18" fill="{INK}">'
                f'{esc(text)}</text>')
    return svg(width, height, body)


def calls_frames():
    """One picture per call, per merge, and per return, in the order merge_sort runs.
    On return, the two halves disappear and the sorted result replaces the call above them."""
    nodes = {}
    frames = []

    def visit(depth, g):
        size = size_at(depth)
        values = START[g * size:(g + 1) * size]
        nodes[(depth, g)] = (values, size == 1)
        frames.append(calls_frame(nodes, None, (depth, g), f"merge_sort({values})"))
        if size == 1:
            return values
        left = visit(depth + 1, 2 * g)
        right = visit(depth + 1, 2 * g + 1)
        result = sorted(left + right)
        frames.append(calls_frame(nodes, (depth, g, result), None, f"merge({left}, {right}) = {result}"))
        del nodes[(depth + 1, 2 * g)], nodes[(depth + 1, 2 * g + 1)]
        nodes[(depth, g)] = (result, True)
        frames.append(calls_frame(nodes, None, (depth, g), f"return {result}"))
        return result

    visit(0, 0)
    return frames


# ---------- merge sort, counting the copies level by level ----------

CX = TX + len(START) * TCW + (len(START) - 1) * GAP + 40      # left edge of the "copies" column


def cost_frame(levels, totals, final):
    """levels: {depth: (values, sorted?, newest?)} for the rows on screen; the newest row was just merged
    (orange, green lines to the two halves it merged). totals: {depth: text} for the levels already counted."""
    top = 34                                  # room for the column heading
    width = CX + 250
    height = top + TY + DEPTHS * ROW + 26 + 74
    body = [f'<g transform="translate(0, {top})">',
            f'<text x="{CX}" y="{TY - 14}" font-size="20" fill="{INK}" font-weight="bold">copies</text>']
    for depth in range(DEPTHS):
        body.append(f'<text x="20" y="{TY + depth * ROW + 28}" font-size="20" fill="{INK}">depth {depth}</text>')
    for depth, (values, is_sorted, newest) in levels.items():
        size, y = size_at(depth), TY + depth * ROW
        if depth > 0:
            parent_newest = levels.get(depth - 1, (None, False, False))[2]
            color, line_width = (TAKE, 2.5) if parent_newest else (GREY, 1.5)
            for g in range(len(START) // size):
                body.append(f'<line x1="{group_center(g // 2, size * 2)}" y1="{y - ROW + TCH}" '
                            f'x2="{group_center(g, size)}" y2="{y}" stroke="{color}" stroke-width="{line_width}"/>')
        for k, v in enumerate(values):
            fill = (NEW if newest else SORTED) if is_sorted else UNSORTED
            body.append(cell(tree_x(k, size), y, TCW, TCH, v, fill))
    for depth, text in totals.items():
        body.append(f'<text x="{CX}" y="{TY + depth * ROW + 28}" font-size="20" fill="{TAKE}">{esc(text)}</text>')
    if final:
        n, levels_count = len(START), DEPTHS - 1
        lines = [f"total: {' + '.join([str(n)] * levels_count)} = {n * levels_count} = {n} · {levels_count}",
                 "= n · (depth of the recursion) = n · log₂ n"]
        for k, text in enumerate(lines):
            body.append(f'<text x="{width / 2}" y="{height - top - 44 + 30 * k}" text-anchor="middle" '
                        f'font-size="22" fill="{INK}" font-weight="bold">{esc(text)}</text>')
    body.append('</g>')
    return svg(width, height, body)


def cost_frames():
    """Start with the whole split tree. Each click merges one level upwards: the row above becomes the merged
    lists (orange), with their copies (n per level); the rows below stay. Last: the total, n · log2(n)."""
    levels = {d: (START, d == DEPTHS - 1, False) for d in range(DEPTHS)}
    totals = {}
    frames = [cost_frame(levels, totals, False)]
    for depth in range(DEPTHS - 2, -1, -1):
        size = size_at(depth)
        count = len(START) // size
        totals[depth] = f"{count} merge{'s' if count > 1 else ''} × {size} = {len(START)}"
        below = levels[depth + 1]
        levels[depth + 1] = (below[0], True, False)       # the merged level stays, no longer the newest
        values = []
        for g in range(count):
            values += sorted(START[g * size:(g + 1) * size])
        levels[depth] = (values, True, True)
        frames.append(cost_frame(levels, totals, False))
    levels[0] = (levels[0][0], True, False)
    frames.append(cost_frame(levels, totals, True))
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
    write("media/merge_steps", "merge", merge_frames(), "width=100%")
    write("media/merge_sort_tree", "tree", tree_frames(), "height=540px")
    write("media/merge_sort_calls", "calls", calls_frames(), "height=470px")
    write("media/merge_sort_cost", "cost", cost_frames(), "height=480px")


if __name__ == "__main__":
    main()
