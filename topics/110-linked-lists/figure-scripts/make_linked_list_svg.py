# Figures of the linked lists deck, in ../media/.
# Run from any folder:  python topics/110-linked-lists/figure-scripts/make_linked_list_svg.py
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent))
from svgkit import *

MEDIA = HERE.parent / "media"
W = 960
VW, PW, H = 70, 40, 56          # value box, reference box, height
NW = VW + PW
XS = [120, 310, 500, 690]       # the usual places of nodes in a row
Y = 90


def draw(name, nodes, nexts, labels=(), height=220, prevs=None, gone=()):
    """nodes: {key: (x, y, value)}; nexts / prevs: {key: target key or None};
    labels: (text, x, y, target key); gone: keys drawn pale. Yellow: the node called "new"."""
    double = prevs is not None
    width = NW + (PW if double else 0)
    p = []
    for k, (x, y, v) in nodes.items():
        vx = x + PW if double else x
        fill = PALE if k in gone else YELLOW if k == "new" else BLUE
        p.append(rect(vx, y, VW, H, fill, label=v))
        p.append(rect(vx + VW, y, PW, H))
        if double:
            p.append(rect(x, y, PW, H))

    def link(k, target, forward):
        x, y, _ = nodes[k]
        sx = x + width - PW / 2 if forward else x + PW / 2
        sy = y + (H * 0.35 if double and forward else H * 0.65 if double else H / 2)
        if target is None:
            # a slash in the box: None
            bx = x + width - PW if forward else x
            p.append(f'<line x1="{bx}" y1="{y + H}" x2="{bx + PW}" y2="{y}" stroke="{INK}" stroke-width="2"/>')
            return
        tx, ty, _ = nodes[target]
        p.append(f'<circle cx="{sx}" cy="{sy}" r="4" fill="{INK}"/>')
        color = INK
        if abs(ty - y) < 1:
            if forward and 0 < tx - x < width + 100:
                p.append(arrow(sx, sy, tx, sy, color))
            elif not forward and 0 < x - tx < width + 100:
                p.append(arrow(sx, sy, tx + width, sy, color))
            else:                   # jumps over a node, or goes back: a curve above (next) or below (prev)
                ex = tx + 30 if forward else tx + width - 30
                edge = y if forward else y + H
                bend = -70 if forward else 70
                p.append(f'<path d="M{sx} {sy} C{sx} {edge + bend} {ex} {edge + bend} {ex} {edge + bend * 0.25}" '
                         f'fill="none" stroke="{color}" stroke-width="2.5"/>')
                p.append(arrow(ex, edge + bend * 0.3, ex, edge - 1 if forward else edge + 1, color))
        else:
            p.append(arrow(sx, sy, tx + (PW if double else 0) + VW / 2, ty + H if ty < y else ty, color))

    for k, t in nexts.items():
        link(k, t, True)
    for k, t in (prevs or {}).items():
        link(k, t, False)
    for label, x, y, target in labels:
        p.append(text(x, y, label, 26))
        tx, ty, _ = nodes[target]
        cx = tx + (PW if double else 0) + VW / 2
        below = y > ty
        p.append(arrow(x, y - 26 if below else y + 8, cx + (x - cx) * 0.3, ty + H if below else ty))
    save(MEDIA / f"{name}.svg", W, height, p)


def row(values, y=Y, keys=None):
    keys = keys or [f"n{i}" for i in range(len(values))]
    return {k: (XS[i], y, v) for i, (k, v) in enumerate(zip(keys, values))}


def chain(nodes):
    keys = list(nodes)
    return {k: (keys[i + 1] if i + 1 < len(keys) else None) for i, k in enumerate(keys)}


def back(nodes):
    keys = list(nodes)
    return {k: (keys[i - 1] if i else None) for i, k in enumerate(keys)}


def head_tail(nodes, y=Y, double=False):
    keys = list(nodes)
    dx = VW / 2 + (PW if double else 0)
    return [("head", nodes[keys[0]][0] + dx, y - 45, keys[0]), ("tail", nodes[keys[-1]][0] + dx, y - 45, keys[-1])]


four = row([17, 4, 25, 8])
draw("node", {"a": (420, 60, 17)}, {"a": None}, height=140)
draw("chain", four, chain(four), head_tail(four))

# Nodes anywhere in memory
scattered = {"n0": (90, 90, 17), "n1": (560, 220, 4), "n2": (300, 220, 25), "n3": (760, 80, 8)}
p_next = {"n0": "n1", "n1": "n2", "n2": "n3", "n3": None}
draw("scattered", scattered, p_next, [("head", 130, 40, "n0")], height=300)

# Building by hand
a = {"a": (XS[0], Y, 17)}
b = {**a, "b": (XS[1], Y, 4)}
c = {**b, "c": (XS[2], Y, 25)}
for n, nodes in enumerate((a, b, c)):
    first = list(nodes)[0]
    draw(f"build_{n}", nodes, chain(nodes), [("first", XS[0] + VW / 2, 45, first)])

# Walking over the list
for i in range(5):
    labels = [("head", XS[0] + VW / 2, 45, "n0")]
    if i < 4:
        labels.append(("current", XS[i] + VW / 2, 205, f"n{i}"))
    draw(f"walk_{i}", four, chain(four), labels, height=220)

# Insert at the front
old = row([4, 25, 8])
old = {k: (XS[i + 1], Y, v) for i, (k, (_, _, v)) in enumerate(old.items())}
new = {"new": (XS[0], Y, 17), **old}
H0 = ("head", XS[1] + VW / 2, 45, "n0")
draw("add_first_0", old, chain(old), [H0])
draw("add_first_1", new, {**chain(old), "new": None}, [H0])
draw("add_first_2", new, chain(new), [H0])
draw("add_first_3", new, chain(new), [("head", XS[0] + VW / 2, 45, "new")])
draw("lost", new, {**chain(old), "new": None}, [("head", XS[0] + VW / 2, 45, "new")])

# Insert at the end
old = row([17, 4, 25])
new = row([17, 4, 25, 8], keys=["n0", "n1", "n2", "new"])
H0 = ("head", XS[0] + VW / 2, 45, "n0")
T2 = ("tail", XS[2] + VW / 2, 45, "n2")
draw("add_last_0", old, chain(old), [H0, T2])
draw("add_last_1", new, {**chain(old), "new": None}, [H0, T2])
draw("add_last_2", new, chain(new), [H0, T2])
draw("add_last_3", new, chain(new), [H0, ("tail", XS[3] + VW / 2, 45, "new")])

# Insert 9 after the node of 4: the new node is below, between its neighbors
base = {"n0": (XS[0], Y, 17), "n1": (XS[1], Y, 4), "n2": (XS[3], Y, 25)}
withnew = {**base, "new": (XS[2], 210, 9)}
L = [("head", XS[0] + VW / 2, 45, "n0"), ("node", XS[1] + VW / 2, 45, "n1")]
links = {"n0": "n1", "n1": "n2", "n2": None}
draw("insert_0", base, links, L, height=290)
draw("insert_1", withnew, {**links, "new": None}, L, height=290)
draw("insert_2", withnew, {**links, "new": "n2"}, L, height=290)
draw("insert_3", withnew, {**links, "new": "n2", "n1": "new"}, L, height=290)

# Delete the first
d = row([17, 4, 25, 8])
rest = {k: v for k, v in d.items() if k != "n0"}
draw("delete_first_0", d, chain(d), [("head", XS[0] + VW / 2, 45, "n0")])
draw("delete_first_1", d, chain(d), [("head", XS[1] + VW / 2, 45, "n1")], gone=("n0",))
draw("delete_first_2", rest, chain(rest), [("head", XS[1] + VW / 2, 45, "n1")])

# Delete the node after "node"
L = [("head", XS[0] + VW / 2, 45, "n0"), ("node", XS[1] + VW / 2, 205, "n1")]
draw("delete_after_0", d, chain(d), L)
draw("delete_after_1", d, {**chain(d), "n1": "n3"}, L, gone=("n2",))
rest = {k: v for k, v in d.items() if k != "n2"}
draw("delete_after_2", rest, {"n0": "n1", "n1": "n3", "n3": None}, L)

# Deleting the last of a singly linked list
draw("delete_last", d, chain(d), [("head", XS[0] + VW / 2, 45, "n0"), ("tail", XS[3] + VW / 2, 45, "n3"),
                                  ("?", XS[2] + VW / 2, 205, "n2")])

# Doubly linked list
DX = [60, 290, 520, 750]
dd = {f"n{i}": (DX[i], Y, v) for i, v in enumerate([17, 4, 25, 8])}
ht = head_tail(dd, double=True)
draw("double", dd, chain(dd), ht, prevs=back(dd))
L = ht + [("node", DX[2] + PW + VW / 2, 250, "n2")]
draw("double_delete_0", dd, chain(dd), L, prevs=back(dd), height=270)
draw("double_delete_1", dd, {**chain(dd), "n1": "n3"}, L, prevs=back(dd), height=270)
draw("double_delete_2", dd, {**chain(dd), "n1": "n3"}, L, prevs={**back(dd), "n3": "n1"}, height=270)
rest = {k: v for k, v in dd.items() if k != "n2"}
draw("double_delete_3", rest, {"n0": "n1", "n1": "n3", "n3": None}, ht, prevs={"n0": None, "n1": "n0", "n3": "n1"}, height=270)
print("done")
