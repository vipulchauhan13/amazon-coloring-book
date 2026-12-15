"""Shared drawing kit for the colouring pages.

Every page is drawn on the same 750 x 1000 canvas (3:4) with one stroke
weight, round joins and white-filled closed shapes painted back to front,
so all pages share one look. Output is vector SVG: pure black lines on white.
"""
import math
from contextlib import contextmanager

W, H = 750, 1000
SW = 5.5  # the single line weight used for every outline


def _f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def spline(pts, closed=True, samples=None):
    """Catmull-Rom spline through pts as an SVG path (cubic beziers)."""
    n = len(pts)
    d = [f"M{_f(pts[0][0])},{_f(pts[0][1])}"]
    segs = n if closed else n - 1
    for i in range(segs):
        if closed:
            p0, p1, p2, p3 = pts[(i - 1) % n], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        else:
            p0 = pts[max(i - 1, 0)]
            p1, p2 = pts[i], pts[i + 1]
            p3 = pts[min(i + 2, n - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d.append(f"C{_f(c1[0])},{_f(c1[1])} {_f(c2[0])},{_f(c2[1])} {_f(p2[0])},{_f(p2[1])}")
    if closed:
        d.append("Z")
    return "".join(d)


def sample_spline(pts, per=14):
    """Points along an open Catmull-Rom spline."""
    out = []
    n = len(pts)
    for i in range(n - 1):
        p0 = pts[max(i - 1, 0)]
        p1, p2 = pts[i], pts[i + 1]
        p3 = pts[min(i + 2, n - 1)]
        for s in range(per):
            t = s / per
            t2, t3 = t * t, t * t * t
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)
            out.append((x, y))
    out.append(pts[-1])
    return out


class Art:
    def __init__(self, sw=SW):
        self.sw = sw
        self.e = []

    # ---- low level -------------------------------------------------
    def raw(self, s):
        self.e.append(s)

    def path(self, d, fill="white"):
        self.raw(f'<path d="{d}" fill="{fill}"/>')

    def line(self, pts, smooth=True):
        """Open stroke with no fill (use sparingly: detail lines)."""
        if smooth and len(pts) > 2:
            d = spline(pts, closed=False)
        else:
            d = "M" + " L".join(f"{_f(x)},{_f(y)}" for x, y in pts)
        self.raw(f'<path d="{d}" fill="none"/>')

    def blob(self, pts, fill="white"):
        self.path(spline(pts, closed=True), fill)

    def poly(self, pts, fill="white"):
        d = "M" + " L".join(f"{_f(x)},{_f(y)}" for x, y in pts) + "Z"
        self.path(d, fill)

    def ell(self, cx, cy, rx, ry, rot=0, fill="white"):
        t = f' transform="rotate({_f(rot)} {_f(cx)} {_f(cy)})"' if rot else ""
        self.raw(f'<ellipse cx="{_f(cx)}" cy="{_f(cy)}" rx="{_f(rx)}" ry="{_f(ry)}" fill="{fill}"{t}/>')

    def circ(self, cx, cy, r, fill="white"):
        self.ell(cx, cy, r, r, 0, fill)

    def rrect(self, x, y, w, h, r=12, rot=0, fill="white"):
        t = f' transform="rotate({_f(rot)} {_f(x + w / 2)} {_f(y + h / 2)})"' if rot else ""
        self.raw(f'<rect x="{_f(x)}" y="{_f(y)}" width="{_f(w)}" height="{_f(h)}" rx="{_f(r)}" fill="{fill}"{t}/>')

    def tube(self, centre, widths, fill="white", per=14):
        """A limb / tail / trunk: a rounded tube along a centre line.

        widths: list the same length as centre, interpolated along it.
        """
        pts = sample_spline(centre, per)
        m = len(pts)
        left, right = [], []
        for i, (x, y) in enumerate(pts):
            a = pts[max(i - 1, 0)]
            b = pts[min(i + 1, m - 1)]
            dx, dy = b[0] - a[0], b[1] - a[1]
            L = math.hypot(dx, dy) or 1
            nx, ny = -dy / L, dx / L
            u = i / (m - 1) * (len(widths) - 1)
            k = min(int(u), len(widths) - 2)
            w = widths[k] + (widths[k + 1] - widths[k]) * (u - k)
            left.append((x + nx * w / 2, y + ny * w / 2))
            right.append((x - nx * w / 2, y - ny * w / 2))
        # rounded caps: half circles computed point by point
        def cap(p_from, p_to):
            cx, cy = (p_from[0] + p_to[0]) / 2, (p_from[1] + p_to[1]) / 2
            r = math.hypot(p_from[0] - p_to[0], p_from[1] - p_to[1]) / 2
            a0 = math.atan2(p_from[1] - cy, p_from[0] - cx)
            return [(cx + r * math.cos(a0 - math.pi * k / 10), cy + r * math.sin(a0 - math.pi * k / 10)) for k in range(1, 10)]
        ring = left + cap(left[-1], right[-1]) + list(reversed(right)) + cap(right[0], left[0])
        d = "M" + " L".join(f"{_f(x)},{_f(y)}" for x, y in ring) + "Z"
        self.path(d, fill)

    def limb(self, centre, width):
        """A constant-width rounded limb: a fat white stroke with a black
        edge. Never folds on tight bends."""
        d = spline(centre, closed=False) if len(centre) > 2 else (
            "M" + " L".join(f"{_f(x)},{_f(y)}" for x, y in centre))
        self.raw(f'<path d="{d}" fill="none" stroke-width="{_f(width + self.sw)}"/>')
        self.raw(f'<path d="{d}" fill="none" stroke="white" stroke-width="{_f(width - self.sw)}"/>')

    @contextmanager
    def g(self, tx=0, ty=0, rot=0, flip=False, cx=0, cy=0):
        """Group with translate / rotate / mirror (never scaled, so the
        line weight stays identical everywhere)."""
        t = f"translate({_f(tx)} {_f(ty)})"
        if rot:
            t += f" rotate({_f(rot)} {_f(cx)} {_f(cy)})"
        if flip:
            t += f" translate({_f(2 * cx)} 0) scale(-1 1)"
        self.raw(f'<g transform="{t}">')
        yield
        self.raw("</g>")

    # ---- shared face parts (the house style) -----------------------
    def eye(self, cx, cy, rx=17, ry=21):
        self.ell(cx, cy, rx, ry)
        self.circ(cx - rx * 0.28, cy - ry * 0.3, rx * 0.36)

    def happy_eye(self, cx, cy, w=20):
        self.line([(cx - w, cy + 4), (cx, cy - 12), (cx + w, cy + 4)])

    def cheek(self, cx, cy, rx=20, ry=12):
        self.ell(cx, cy, rx, ry)

    def smile(self, cx, cy, w=22, depth=14):
        self.line([(cx - w, cy), (cx, cy + depth), (cx + w, cy)])

    def w_mouth(self, cx, cy, w=18, depth=13):
        self.raw(
            f'<path d="M{_f(cx - w)},{_f(cy)} q{_f(w / 2)},{_f(depth)} {_f(w)},0 '
            f'q{_f(w / 2)},{_f(depth)} {_f(w)},0" fill="none"/>'
        )

    # ---- output ----------------------------------------------------
    def svg(self):
        body = "\n".join(self.e)
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">\n'
            f'<rect width="{W}" height="{H}" fill="white"/>\n'
            f'<g stroke="black" stroke-width="{self.sw}" stroke-linejoin="round" stroke-linecap="round">\n'
            f"{body}\n</g>\n</svg>\n"
        )

    def save(self, svg_path, png_path=None, png_width=1200):
        with open(svg_path, "w") as fh:
            fh.write(self.svg())
        if png_path:
            import cairosvg
            cairosvg.svg2png(bytestring=self.svg().encode(), write_to=png_path, output_width=png_width)
