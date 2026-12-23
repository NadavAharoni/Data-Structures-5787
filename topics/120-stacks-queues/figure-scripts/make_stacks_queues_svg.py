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


# Stack: push A, B, C, pop, push D, drawn upright
for n, (values, mark) in enumerate([([], None), (["A"], 0), (["A", "B"], 1), (["A", "B", "C"], 2),
                                     (["A", "B"], None), (["A", "B", "D"], 2)]):
    q = [f'<path d="M380 40 V364 H580 V40" fill="none" stroke="{INK}" stroke-width="4"/>']
    for i, v in enumerate(values):
        q.append(rect(390, 290 - i * 70, 180, 64, YELLOW if i == mark else BLUE, label=v, size=28))
    if values:
        y = 322 - (len(values) - 1) * 70
        q += [arrow(670, y, 590, y), text(705, y + 9, "top", 26)]
    fig(f"stack_{n}", 380, q)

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
    p.append(text(260, 350, "stack:", 24, anchor="end"))
    p.append(f'<path d="M290 110 V366 H520 V110" fill="none" stroke="{INK}" stroke-width="4"/>')
    for i, v in enumerate(st):
        p.append(rect(300, 302 - i * 60, 210, 54, BLUE, label=v, size=28))
    if st:
        y = 329 - (len(st) - 1) * 60
        p += [arrow(610, y, 530, y), text(645, y + 9, "top", 26)]
    fig(f"brackets_{n}", 380, p)

# A text that is not balanced, ([)] : at ")" the top of the stack is "["
BAD = "#f5b7b1"
for n, (read, st, bad) in enumerate([(None, [], False), (0, ["("], False), (1, ["(", "["], False),
                                     (2, ["(", "["], False), (2, ["(", "["], True)]):
    p = [text(260, 50, "text:", 24, anchor="end")]
    for i, ch in enumerate("([)]"):
        p.append(rect(290 + i * 60, 20, 60, 46, (BAD if bad else YELLOW) if i == read else WHITE, label=ch))
    p.append(text(260, 350, "stack:", 24, anchor="end"))
    p.append(f'<path d="M290 110 V366 H520 V110" fill="none" stroke="{INK}" stroke-width="4"/>')
    for i, v in enumerate(st):
        fill = BAD if bad and i == len(st) - 1 else BLUE
        p.append(rect(300, 302 - i * 60, 210, 54, fill, label=v, size=28))
    if st:
        y = 329 - (len(st) - 1) * 60
        p += [arrow(610, y, 530, y), text(645, y + 9, "top", 26)]
    fig(f"mismatch_{n}", 380, p)

# Queue: enqueue A, B, C, D, then dequeue. Items stay in place; A leaves and front moves to B.
RED_FILL = "#f5b7b1"
for n, (call, first, end, new) in enumerate([("", 0, 0, None), ('enqueue("A")', 0, 1, 0), ('enqueue("B")', 0, 2, 1),
                                             ('enqueue("C")', 0, 3, 2), ('enqueue("D")', 0, 4, 3),
                                             ('dequeue()  returns "A"', 1, 4, None)]):
    p = []
    for i in range(first, end):
        p.append(rect(280 + i * CW, 70, CW, H, YELLOW if i == new else BLUE, label="ABCD"[i]))
    p += [text(280 + 4 * CW + 140, 108, "in", 26, GREEN), arrow(280 + 4 * CW + 110, 100, 280 + end * CW + 8, 100, GREEN)]
    if first:  # A is on its way out
        p += [rect(120, 70, CW, H, RED_FILL, label="A"), arrow(265, 100, 130 + CW, 100, RED),
              text(120 + CW / 2, 50, "out", 26, RED)]
    else:
        p += [text(120, 108, "out", 26, RED), arrow(265, 100, 160, 100, RED)]
    if end:
        p += pointer("front", 280 + first * CW + CW / 2, 130)
    if call:
        p.append(text(280 + 2 * CW, 250, call, 30))
    fig(f"queue_{n}", 270, p)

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


# A full buffer grows: copy in queue order, starting from first
def grow(name, copied, new=True, old=True, extra=""):
    x, S = 60, 70
    p = []

    def array(values, y, first, marked):
        for i, v in enumerate(values):
            p.append(rect(x + i * S, y, S, H, YELLOW if i in marked else (BLUE if v else WHITE), label=v))
            p.append(text(x + i * S + S / 2, y + H + 28, i, 20, GREY))
        p.extend(pointer("first", x + first * S + S / 2, y, up=False))

    order = "CDEFGH"  # the queue: indexes 2, 3, 4, 5, 0, 1 of the old array
    just = {0: 0, 4: 4, 6: 2}[copied]  # how many were copied in this step
    if old:
        array(["G", "H", "C", "D", "E", "F"], 90, 2,
              [(2 + i) % 6 for i in range(copied - just, copied)])
    if new:
        values = list(order[:copied]) + [""] * (12 - copied)
        if extra:
            values[6] = extra
        array(values, 280, 0, [6] if extra else range(copied - just, copied))
    fig(name, 390, p)


grow("grow_0", 0, new=False)
grow("grow_1", 0)
grow("grow_2", 4)
grow("grow_3", 6)
grow("grow_4", 6, old=False, extra="I")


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
# A stack drawn upright: the newest item on top
p = []
for i, v in enumerate(["A", "B", "C"]):
    p.append(rect(90, 290 - i * 70, 180, 64, YELLOW if v == "C" else BLUE, label=v, size=28))
p += [f'<path d="M80 130 V364 H280 V130" fill="none" stroke="{INK}" stroke-width="4"/>',
      arrow(60, 40, 140, 138, GREEN), text(55, 30, "push", 26, GREEN),
      arrow(220, 138, 300, 40, RED), text(305, 30, "pop", 26, RED),
      arrow(370, 182, 290, 182), text(405, 191, "top", 26)]
save(MEDIA / "stack_vertical.svg", 450, 380, p)
print("done")
