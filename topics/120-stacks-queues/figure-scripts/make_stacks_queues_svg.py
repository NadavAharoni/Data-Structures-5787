# Figures of the stacks and queues deck, in ../media/.
# Run from any folder:  python topics/120-stacks-queues/figure-scripts/make_stacks_queues_svg.py
import sys
from math import cos, sin, pi
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent))
from svgkit import *

MEDIA = HERE.parent / "media"
W, CW, H = 960, 90, 60


def fig(name, height, parts):
    save(MEDIA / f"{name}.svg", W, height, parts)


def bar(values, x, y, mark=None, index=False, mark_fill=YELLOW):
    p = []
    for i, v in enumerate(values):
        fill = mark_fill if i == mark else (WHITE if v == "" else BLUE)
        p.append(rect(x + i * CW, y, CW, H, fill, label=v))
        if index:
            p.append(text(x + i * CW + CW / 2, y + H + 28, i, 20, GREY))
    return p


def pointer(label, x, y, up=True):
    """A label under (up) or above a cell whose edge is at y."""
    if up:
        return [arrow(x, y + 45, x, y + 3), text(x, y + 70, label, 24)]
    return [arrow(x, y - 45, x, y - 3), text(x, y - 55, label, 24)]


# Stack: push A, B, C, pop, push D
x0 = 270
for n, (values, mark) in enumerate([([], None), (["A"], 0), (["A", "B"], 1), (["A", "B", "C"], 2),
                                     (["A", "B"], None), (["A", "B", "D"], 2)]):
    p = bar(values + [""] * (5 - len(values)), x0, 30, mark)
    if values:
        p += pointer("top", x0 + (len(values) - 1) * CW + CW / 2, 90)
    fig(f"stack_{n}", 170, p)

# Stack in a linked list: top at the head
def nodes(values, x, y, gap=190):
    p = []
    for i, v in enumerate(values):
        nx = x + i * gap
        p += [rect(nx, y, 70, H, BLUE, label=v), rect(nx + 70, y, 40, H)]
        if i + 1 < len(values):
            p += [arrow(nx + 90, y + H / 2, nx + gap, y + H / 2)]
        else:
            p.append(f'<line x1="{nx + 70}" y1="{y + H}" x2="{nx + 110}" y2="{y}" stroke="{INK}" stroke-width="2"/>')
    return p


fig("linked_stack", 150, nodes(["C", "B", "A"], 240, 80) + pointer("head = top", 275, 80, up=False))
fig("linked_queue", 260, nodes(["A", "B", "C"], 240, 100) + pointer("head", 275, 100, up=False)
    + pointer("tail", 655, 100, up=False)
    + [text(275, 205, "dequeue", 24, RED), arrow(275, 215, 180, 245, RED),
       text(655, 205, "enqueue", 24, GREEN), arrow(770, 245, 700, 175, GREEN)])

# Brackets: the stack while reading ( [ ] ) , one frame per character
text_ = "{([])}"
stacks = [[], ["{"], ["{", "("], ["{", "(", "["], ["{", "("], ["{"], []]
for n, st in enumerate(stacks):
    p = [text(200, 50, "text:", 24, anchor="end")]
    for i, ch in enumerate(text_):
        p.append(rect(230 + i * 60, 20, 60, 46, YELLOW if i == n - 1 else WHITE, label=ch))
    p.append(text(200, 160, "stack:", 24, anchor="end"))
    p += bar(st + [""] * (4 - len(st)), 230, 125)
    fig(f"brackets_{n}", 210, p)

# Queue: enqueue A, B, C, dequeue, enqueue D
for n, values in enumerate([["A", "B", "C"], ["A", "B", "C", "D"], ["B", "C", "D"]]):
    p = bar(values, 280, 70)
    p += [text(120, 108, "out", 26, RED), arrow(265, 100, 160, 100, RED),
          text(280 + 4 * CW + 140, 108, "in", 26, GREEN), arrow(280 + 4 * CW + 110, 100, 280 + len(values) * CW + 8, 100, GREEN)]
    p += pointer("front", 325, 130)
    fig(f"queue_{n}", 210, p)

# pop(0): everything moves
for n, (values, mark) in enumerate([(["A", "B", "C", "D"], None), (["", "B", "C", "D"], None), (["B", "", "C", "D"], 0),
                                    (["B", "C", "", "D"], 1), (["B", "C", "D", ""], 2)]):
    fig(f"pop_front_{n}", 130, bar(values, 300, 20, mark, index=True))


# Circular buffer, capacity 6
def circ(name, values, first, size, mark=None):
    x = 210
    p = bar(values, x, 90, mark, index=True)
    p += pointer("first", x + first * CW + CW / 2, 90, up=False)
    p.append(text(480, 230, f"first = {first}    size = {size}", 24))
    fig(name, 250, p)


e = ""
circ("circ_0", [e, e, e, e, e, e], 0, 0)
circ("circ_1", ["A", "B", "C", "D", e, e], 0, 4)
circ("circ_2", [e, "B", "C", "D", e, e], 1, 3)
circ("circ_3", [e, e, "C", "D", e, e], 2, 2)
circ("circ_4", [e, e, "C", "D", "E", e], 2, 3, 4)
circ("circ_5", [e, e, "C", "D", "E", "F"], 2, 4, 5)
circ("circ_6", ["G", e, "C", "D", "E", "F"], 2, 5, 0)
circ("circ_7", ["G", "H", "C", "D", "E", "F"], 2, 6, 1)
circ("circ_over", ["G", "H", "I", "D", "E", "F"], 3, 6, 2)


# The same array, drawn as a ring
def ring(values):
    p, cx, cy, R, r = [], 480, 200, 175, 95
    for i, v in enumerate(values):
        a0, a1 = -pi / 2 + i * pi / 3, -pi / 2 + (i + 1) * pi / 3
        pt = lambda rad, a: f"{cx + rad * cos(a):.1f} {cy + rad * sin(a):.1f}"
        p.append(f'<path d="M{pt(R, a0)} A{R} {R} 0 0 1 {pt(R, a1)} L{pt(r, a1)} A{r} {r} 0 0 0 {pt(r, a0)} Z" '
                 f'fill="{BLUE if v else WHITE}" stroke="{INK}" stroke-width="2"/>')
        m = (a0 + a1) / 2
        p.append(text(round(cx + 135 * cos(m), 1), round(cy + 135 * sin(m) + 9, 1), v, 26))
        p.append(text(round(cx + 72 * cos(m), 1), round(cy + 72 * sin(m) + 7, 1), i, 20, GREY))
    return p


fig("ring", 390, ring(["G", "H", "C", "D", "E", "F"]))

# Deque: both ends
p = bar(["A", "B", "C", "D"], 300, 60)
p += [arrow(290, 75, 190, 75, RED), arrow(190, 108, 290, 108, GREEN), arrow(670, 75, 770, 75, RED),
      arrow(770, 108, 670, 108, GREEN), text(240, 40, "front", 26), text(720, 40, "back", 26)]
fig("deque", 150, p)
print("done")
