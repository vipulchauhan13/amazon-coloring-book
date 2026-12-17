"""Profile pictures for the Indigo Quill channel (square PNG, safe for a round crop).
Usage: python3 tools/build_avatar.py
"""
import math, os, sys
import cairosvg

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Art, spline

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
INK = "#23224F"
INDIGO, INDIGO_LIGHT = "#3F3CB4", "#5D5AE0"
FUR, PINK, CHEEK, GOLD, WHITE = "#FFF6EC", "#FFB3C7", "#FF9BAA", "#FFD23F", "#FFFFFF"


def feather(a, ax, ay, bx, by, width=1.0, fill=GOLD):
    """Quill from the nib (ax, ay) to the feather tip (bx, by)."""
    L = math.hypot(bx - ax, by - ay)
    ux, uy = (bx - ax) / L, (by - ay) / L
    nx, ny = -uy, ux
    P = lambda t, w: (ax + ux * L * t + nx * w * width, ay + uy * L * t + ny * w * width)
    q = lambda t, w: "%.1f,%.1f" % P(t, w)
    a.limb([P(0.07, 0), P(0.40, 0)], 15, fill=WHITE)                      # shaft
    a.poly([P(0.0, 0), P(0.075, 8), P(0.075, -8)], fill=INK)              # nib
    a.path(f"M{q(.30, 0)} Q{q(.33, 26)} {q(.42, 39)} Q{q(.50, 48)} {q(.555, 48)} L{q(.535, 20)} L{q(.60, 48)} "
           f"Q{q(.68, 49)} {q(.745, 44)} L{q(.725, 18)} L{q(.79, 40)} Q{q(.91, 30)} {q(1, 0)} "
           f"Q{q(.92, -24)} {q(.78, -36)} Q{q(.60, -44)} {q(.42, -32)} Q{q(.33, -22)} {q(.30, 0)} Z", fill)
    a.line([P(0.33, 0), P(0.94, 0)], smooth=False)                        # centre line
    for t, w in ((0.56, -40), (0.72, -37)):                               # barbs on the narrow side
        a.line([P(t, w), P(t - 0.06, -7)], smooth=False)


def bunny_with_quill(a):
    for cx, rot in ((262, -18), (488, 18)):
        a.ell(cx, 205, 40, 108, rot=rot, fill=FUR)
        a.ell(cx + (3 if rot < 0 else -3), 212, 17, 72, rot=rot, fill=PINK)
    a.ell(375, 372, 138, 116, fill=FUR)
    for x in (314, 436):
        a.ell(x, 384, 19, 24, fill=INK)
        a.raw(f'<circle cx="{x - 6}" cy="376" r="7" fill="white" stroke="none"/>')
    a.ell(288, 432, 20, 12, fill=CHEEK)
    a.ell(462, 432, 20, 12, fill=CHEEK)
    a.blob([(360, 408), (390, 408), (375, 424)], fill=PINK)
    a.w_mouth(357, 434)
    feather(a, 512, 492, 664, 176)
    a.circ(542, 432, 27, fill=FUR)                                        # paw holding the quill


def wrap(body, sw):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="1000" height="1000">\n'
            f'<rect width="1000" height="1000" fill="{INDIGO}"/>\n'
            f'<circle cx="500" cy="500" r="405" fill="{INDIGO_LIGHT}"/>\n'
            f'<g stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round">\n{body}\n</g>\n</svg>\n')


def sparkle(a, x, y, r):
    a.path(f"M{x},{y - r} Q{x},{y} {x + r},{y} Q{x},{y} {x},{y + r} Q{x},{y} {x - r},{y} Q{x},{y} {x},{y - r} Z", WHITE)


def mascot():
    a = Art(sw=8)
    s = 1.58
    a.raw(f'<g transform="translate({500 - 446 * s:.1f} {505 - 296 * s:.1f}) scale({s})">')
    bunny_with_quill(a)
    a.raw("</g>")
    sparkle(a, 215, 805, 30)
    sparkle(a, 770, 760, 26)
    sparkle(a, 250, 250, 20)
    return wrap("\n".join(a.e), 8)


def emblem():
    a = Art(sw=13)
    a.limb([(300, 765), (380, 800), (470, 760), (560, 800), (650, 775)], 30, fill=WHITE)   # ink flourish
    feather(a, 300, 765, 715, 190, width=2.3)
    sparkle(a, 285, 330, 46)
    sparkle(a, 740, 610, 34)
    a.heart(300, 520, 0.9, fill=PINK)
    return wrap("\n".join(a.e), 13)


if __name__ == "__main__":
    for name, svg in (("indigo-quill-mascot", mascot()), ("indigo-quill-emblem", emblem())):
        open(os.path.join(ROOT, "brand", name + ".svg"), "w").write(svg)
        cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(ROOT, "brand", name + ".png"),
                         output_width=1024, output_height=1024)
        print("wrote", name)
