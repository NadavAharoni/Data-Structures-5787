# Small helpers for the SVG figures of the topic decks. Explanations belong on the slide, not in the figure.
INK, GREY, RED, GREEN = "#1f3a68", "#888888", "#c0392b", "#2e8b57"
BLUE, YELLOW, PALE, WHITE = "#dbe6f6", "#ffd27f", "#f4f4f4", "#ffffff"


def text(x, y, s, size=24, fill=INK, anchor="middle"):
    s = str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{fill}">{s}</text>'


def rect(x, y, w, h, fill=WHITE, stroke=INK, label=None, size=24, dash=False, width=2):
    d = ' stroke-dasharray="6 5"' if dash else ""
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"{d}/>'
    if label is not None:
        out += text(x + w / 2, y + h / 2 + size * 0.35, label, size)
    return out


def arrow(x1, y1, x2, y2, color=INK, dash=False):
    """A straight arrow from (x1, y1) to (x2, y2)."""
    dx, dy = x2 - x1, y2 - y1
    n = (dx * dx + dy * dy) ** 0.5
    ux, uy = dx / n, dy / n
    bx, by = x2 - 12 * ux, y2 - 12 * uy
    d = ' stroke-dasharray="6 5"' if dash else ""
    return (f'<line x1="{x1}" y1="{y1}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{color}" stroke-width="2.5"{d}/>'
            f'<polygon points="{x2},{y2} {bx - 6 * uy:.1f},{by + 6 * ux:.1f} {bx + 6 * uy:.1f},{by - 6 * ux:.1f}" fill="{color}"/>')


def save(path, width, height, parts):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
                    f'viewBox="0 0 {width} {height}" font-family="Consolas, monospace">'
                    f'<rect width="{width}" height="{height}" fill="#ffffff"/>' + "".join(parts) + "</svg>\n",
                    encoding="utf-8")
