# Generate the figures for the asymptotic notation slides:
#   media/asymptotic/big_o.svg      f(n) = 2n^2 + 3n + 10 and 3n^2: f(n) <= 3n^2 for all n >= n0 = 5
#   media/asymptotic/big_theta.svg  the same f between 2n^2 and 3n^2 for all n >= n0 = 5
# Run from any folder, e.g. from the repo root:  python slides/figure-scripts/make_asymptotic_svg.py

import os
from pathlib import Path

os.chdir(Path(__file__).resolve().parent.parent)   # the slides folder: the media/... paths below are the deck's paths

INK, UPPER, LOWER, GREY, SHADE = "#1f3a68", "#2e8b57", "#c25a00", "#999999", "#eef3fb"
W, H = 760, 420
LEFT, RIGHT, TOP, BOTTOM = 70, 40, 20, 50       # margins of the plot area
N_MAX, Y_MAX = 10, 320
N0 = 5


def f(n):
    return 2 * n * n + 3 * n + 10


def x(n):
    return LEFT + n / N_MAX * (W - LEFT - RIGHT)


def y(v):
    return H - BOTTOM - v / Y_MAX * (H - TOP - BOTTOM)


def curve(func, color, dash=""):
    points = " ".join(f"{x(k / 10):.1f},{y(func(k / 10)):.1f}" for k in range(0, N_MAX * 10 + 1))
    dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="3"{dash_attr}/>'


def legend(entries):
    """entries: [(text, color, dash)], drawn in the empty top-left corner of the plot."""
    body = []
    for k, (text, color, dash) in enumerate(entries):
        ly = TOP + 30 + k * 34
        dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
        body.append(f'<line x1="{x(0.3)}" y1="{ly - 7}" x2="{x(1.1)}" y2="{ly - 7}" stroke="{color}" '
                    f'stroke-width="3"{dash_attr}/>')
        body.append(f'<text x="{x(1.3)}" y="{ly}" font-size="21" fill="{color}">{text}</text>')
    return body


def frame():
    body = [f'<rect x="{x(N0)}" y="{TOP}" width="{x(N_MAX) - x(N0)}" height="{y(0) - TOP}" fill="{SHADE}"/>',
            f'<line x1="{x(0)}" y1="{y(0)}" x2="{x(N_MAX)}" y2="{y(0)}" stroke="{INK}" stroke-width="1.5"/>',
            f'<line x1="{x(0)}" y1="{y(0)}" x2="{x(0)}" y2="{TOP}" stroke="{INK}" stroke-width="1.5"/>',
            f'<text x="{x(N_MAX)}" y="{y(0) + 40}" font-size="20" fill="{INK}" text-anchor="end">n</text>',
            f'<line x1="{x(N0)}" y1="{y(0)}" x2="{x(N0)}" y2="{TOP}" stroke="{GREY}" stroke-width="1.5" '
            f'stroke-dasharray="6 4"/>',
            f'<text x="{x(N0)}" y="{y(0) + 26}" font-size="20" fill="{INK}" text-anchor="middle">n₀ = {N0}</text>',
            f'<text x="{(x(N0) + x(N_MAX)) / 2}" y="{TOP + 26}" font-size="18" fill="{GREY}" '
            f'text-anchor="middle">for all n ≥ n₀</text>']
    for n in range(0, N_MAX + 1, 1):
        if n != N0:
            body.append(f'<text x="{x(n)}" y="{y(0) + 22}" font-size="16" fill="{GREY}" text-anchor="middle">{n}</text>')
    return body


def svg(body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
            f'font-family="Consolas, monospace">\n<rect width="{W}" height="{H}" fill="#ffffff"/>\n'
            + "\n".join(body) + "\n</svg>\n")


def big_o():
    body = frame()
    body += [curve(lambda n: 3 * n * n, UPPER, "10 6"), curve(f, INK)]
    body += legend([("f(n) = 2n² + 3n + 10", INK, ""), ("3n²", UPPER, "10 6")])
    return svg(body)


def big_theta():
    body = frame()
    body += [curve(lambda n: 3 * n * n, UPPER, "10 6"), curve(lambda n: 2 * n * n, LOWER, "4 4"), curve(f, INK)]
    body += legend([("3n²", UPPER, "10 6"), ("f(n) = 2n² + 3n + 10", INK, ""),
                    ("2n²", LOWER, "4 4")])
    return svg(body)


def main():
    out = "media/asymptotic"
    os.makedirs(out, exist_ok=True)
    for name, text in [("big_o", big_o()), ("big_theta", big_theta())]:
        with open(f"{out}/{name}.svg", "w", encoding="utf-8") as file:
            file.write(text)


if __name__ == "__main__":
    main()
