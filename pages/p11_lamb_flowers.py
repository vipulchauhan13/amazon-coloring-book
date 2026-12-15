"""Page 11: lamb selling bunches of flowers at a flower stall."""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from kit import Art


def wool(a, cx, cy, rx, ry, n, start=-math.pi / 2, bulge=0.62):
    """Woolly shape: one closed outline of n round bumps around an ellipse."""
    pts = [(cx + rx * math.cos(start + 2 * math.pi * i / n), cy + ry * math.sin(start + 2 * math.pi * i / n))
           for i in range(n)]
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f} "
    for i in range(1, n + 1):
        p, q = pts[i - 1], pts[i % n]
        r = math.hypot(q[0] - p[0], q[1] - p[1]) * bulge
        d += f"A{r:.1f},{r:.1f} 0 0 1 {q[0]:.1f},{q[1]:.1f} "
    a.path(d + "Z")


def bucket(a, x, top, w=80, h=84):
    a.poly([(x, top), (x + w, top), (x + w - 12, top + h), (x + 12, top + h)])
    a.rrect(x - 8, top - 10, w + 16, 22, r=11)


def tulip(a, cx, cy):
    a.path(f"M{cx - 22},{cy - 22} L{cx - 11},{cy - 4} L{cx},{cy - 26} L{cx + 11},{cy - 4} L{cx + 22},{cy - 22} "
           f"C{cx + 30},{cy + 26} {cx - 30},{cy + 26} {cx - 22},{cy - 22} Z")


def draw():
    a = Art()

    # --- ground ---
    a.line([(45, 872), (705, 872)], smooth=False)

    # --- sun ---
    a.sun(128, 170, r=42)

    # --- stall: front panel, posts ---
    a.rrect(417, 600, 272, 272, r=4)
    a.flower(553, 740, r=30, petals=6)
    a.rrect(404, 250, 26, 622, r=10)
    a.rrect(676, 250, 26, 622, r=10)

    # flowers standing in the buckets (drawn before the buckets)
    a.line([(462, 470), (470, 520)], smooth=False)
    a.line([(490, 448), (488, 520)], smooth=False)
    a.line([(520, 474), (508, 520)], smooth=False)
    a.flower(458, 452, r=14)
    a.flower(522, 454, r=14)
    a.flower(490, 414, r=15)
    a.line([(586, 468), (598, 520)], smooth=False)
    a.line([(616, 444), (616, 520)], smooth=False)
    a.line([(646, 470), (634, 520)], smooth=False)
    tulip(a, 584, 450)
    tulip(a, 648, 452)
    tulip(a, 616, 420)
    bucket(a, 450, 496)
    bucket(a, 576, 496)
    a.rrect(396, 574, 314, 36, r=16)                      # counter top

    # awning
    aw = "M380,140 L708,140 L708,236 "
    w = 328 / 5
    for i in range(5):
        aw += f"q{-w / 2:.1f},42 {-w:.1f},0 "
    aw += "Z"
    a.path(aw)
    for i in range(1, 5):
        a.line([(380 + i * w, 140), (380 + i * w, 236)], smooth=False)

    # --- lamb ---
    # legs with hooves
    a.rrect(134, 770, 48, 102, r=18)
    a.rrect(206, 770, 48, 102, r=18)
    a.line([(134, 842), (182, 842)], smooth=False)
    a.line([(206, 842), (254, 842)], smooth=False)
    # ears (droopy)
    a.ell(72, 478, 20, 40, rot=34)
    a.ell(316, 478, 20, 40, rot=-34)
    # woolly body
    wool(a, 194, 682, 94, 90, 11)
    # left arm at the side
    a.limb([(112, 672), (94, 728)], 40)
    # head
    a.ell(194, 466, 126, 108)
    # wool cap on top of the head
    wool(a, 194, 372, 96, 36, 9)
    # face
    a.eye(144, 474, 19, 24)
    a.eye(244, 474, 19, 24)
    a.cheek(110, 518, 18, 11)
    a.cheek(278, 518, 18, 11)
    a.blob([(180, 500), (208, 500), (194, 516)])
    a.w_mouth(176, 524)

    # --- bouquet held out, and the arm holding it ---
    a.flower(314, 606, r=15)
    a.flower(358, 590, r=15)
    a.poly([(292, 642), (370, 634), (336, 714)])          # paper wrap
    a.limb([(256, 688), (326, 696)], 40)

    # --- grass ---
    a.grass(66, 872)
    a.grass(330, 872, 0.9)

    return a


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..")
    draw().save(os.path.join(out, "art", "p11.svg"), os.path.join(out, "preview", "p11.png"))
