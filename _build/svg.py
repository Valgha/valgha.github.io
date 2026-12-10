"""Tiny helpers for theme-aware architecture diagrams (all colours come from site.css)."""
import math


def _esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def box(x, y, w, h, title, subs=(), cls="d-box", dashed=False):
    if isinstance(subs, str):
        subs = (subs,)
    style = ' stroke-dasharray="5 4"' if dashed else ""
    out = [f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="8"{style}/>']
    lines = 1 + len(subs)
    total = 16 + 15 * (lines - 1)
    ty = y + h / 2 - total / 2 + 12
    cx = x + w / 2
    out.append(f'<text class="d-t" x="{cx}" y="{ty:.1f}" text-anchor="middle">{_esc(title)}</text>')
    for i, s in enumerate(subs):
        out.append(f'<text class="d-s" x="{cx}" y="{ty + 16 + 15 * i:.1f}" text-anchor="middle">{_esc(s)}</text>')
    return "\n".join(out)


def store(x, y, w, h, title, subs=()):
    """A data store: box with a double top rule."""
    return box(x, y, w, h, title, subs, cls="d-store") + f'\n<line class="d-l" x1="{x}" y1="{y + 7}" x2="{x + w}" y2="{y + 7}"/>'


def arrow(points, label=None, at=None, dash=False, acc=False, anchor="middle"):
    cls = "d-l" + (" dash" if dash else "") + (" acc" if acc else "")
    pts = " ".join(f"{px},{py}" for px, py in points)
    (x1, y1), (x2, y2) = points[-2], points[-1]
    L = math.hypot(x2 - x1, y2 - y1) or 1
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    bx, by = x2 - 8 * ux, y2 - 8 * uy
    lx, ly = bx - 4.5 * uy, by + 4.5 * ux
    rx, ry = bx + 4.5 * uy, by - 4.5 * ux
    head_cls = "d-arrow acc" if acc else "d-arrow"
    out = [
        f'<polyline class="{cls}" points="{pts}"/>',
        f'<polygon class="{head_cls}" points="{x2},{y2} {lx:.1f},{ly:.1f} {rx:.1f},{ry:.1f}"/>',
    ]
    if label:
        tx, ty = at
        out.append(f'<text class="d-lbl" x="{tx}" y="{ty}" text-anchor="{anchor}">{_esc(label)}</text>')
    return "\n".join(out)


def text(x, y, s, anchor="start", cls="d-lbl"):
    return f'<text class="{cls}" x="{x}" y="{y}" text-anchor="{anchor}">{_esc(s)}</text>'


def svg(w, h, body, title):
    return (
        f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{_esc(title)}" xmlns="http://www.w3.org/2000/svg">'
        f"<title>{_esc(title)}</title>\n{body}\n</svg>"
    )
