"""Page 15: penguin chick wrapped in a big towel after a bath."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from kit import Art


def drop(a, x, y, s=1.0):
    a.path(f"M{x},{y - 22 * s} C{x + 16 * s},{y - 2 * s} {x + 15 * s},{y + 18 * s} {x},{y + 18 * s} "
           f"C{x - 15 * s},{y + 18 * s} {x - 16 * s},{y - 2 * s} {x},{y - 22 * s} Z")


def duck(a):
    """Rubber duck, drawn around (0,0) = bottom centre (same as page 2)."""
    a.ell(-48, -40, 14, 24, rot=-40)
    a.ell(0, -26, 54, 28)
    a.raw('<path d="M-26,-30 q20,24 40,0" fill="none"/>')
    a.blob([(52, -80), (88, -70), (54, -58)])
    a.circ(28, -72, 30)
    a.circ(36, -78, 6)


def draw():
    a = Art()

    # --- background: round mirror (top left) ---
    a.ell(118, 200, 70, 90)
    a.ell(118, 200, 50, 70)
    a.line([(98, 170), (120, 150)], smooth=False)
    a.rrect(104, 96, 28, 20, r=8)

    # --- background: shelf with cup, toothbrush and jar (top right) ---
    a.rrect(546, 300, 160, 18, r=9)
    with a.g(rot=14, cx=598, cy=240):
        a.rrect(590, 176, 16, 70, r=8)           # toothbrush handle
        a.rrect(584, 142, 28, 44, r=10)          # toothbrush head
    a.poly([(566, 236), (630, 236), (622, 300), (574, 300)])   # cup
    a.rrect(646, 244, 52, 56, r=14)              # jar
    a.rrect(640, 226, 64, 22, r=9)               # jar lid

    # --- bath mat ---
    a.ell(375, 826, 215, 40)

    # --- stool with folded towels (bottom right) ---
    a.rrect(592, 800, 18, 96, r=9)
    a.rrect(670, 800, 18, 96, r=9)
    a.rrect(572, 776, 130, 28, r=14)
    a.rrect(584, 742, 106, 36, r=14)
    a.rrect(590, 708, 94, 36, r=14)

    # --- rubber duck (bottom left) ---
    with a.g(tx=116, ty=906):
        duck(a)

    # --- penguin: feet, flippers, body ---
    a.ell(318, 806, 54, 24)
    a.ell(432, 806, 54, 24)
    a.ell(206, 628, 30, 70, rot=24)
    a.ell(544, 628, 30, 70, rot=-24)
    a.ell(375, 640, 124, 152)

    # --- towel wrapped round the body ---
    hem = "".join("q27,34 54,0 " for _ in range(5))
    a.path("M262,512 C234,560 220,660 240,758 " + hem + "C530,660 516,560 488,512 Q375,552 262,512 Z")
    a.line([(318, 530), (380, 610), (432, 700), (456, 756)])        # wrap-over edge
    a.line([(234, 712), (300, 728), (375, 734), (450, 728), (516, 712)])   # stripe
    a.heart(296, 640, 0.8)

    # --- head ---
    a.ell(352, 250, 13, 26, rot=-22)
    a.ell(398, 250, 13, 26, rot=22)
    a.ell(375, 242, 13, 28)
    a.ell(375, 372, 134, 116)
    # face patch (two soft lobes at the top)
    a.blob([(375, 322), (338, 296), (296, 312), (276, 358), (286, 412), (324, 446),
            (375, 454), (426, 446), (464, 412), (474, 358), (454, 312), (412, 296)])
    a.eye(322, 374, 19, 24)
    a.eye(428, 374, 19, 24)
    a.cheek(320, 426, 15, 10)
    a.cheek(430, 426, 15, 10)
    a.blob([(354, 396), (396, 396), (375, 424)])                    # beak

    # --- water drops ---
    drop(a, 232, 212)
    drop(a, 520, 196, 0.9)
    drop(a, 196, 420, 0.8)
    drop(a, 560, 430, 0.8)

    return a


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..")
    draw().save(os.path.join(out, "art", "p15.svg"), os.path.join(out, "preview", "p15.png"))
