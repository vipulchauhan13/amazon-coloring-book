"""Page 18: giraffe calf building a sandcastle in the sandpit."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from kit import Art


def battlement(x0, x1, top, bottom, teeth=3, depth=22):
    """Wall outline with square teeth along the top."""
    n = teeth * 2 - 1
    w = (x1 - x0) / n
    pts = [(x0, bottom), (x0, top)]
    for i in range(n):
        xa, xb = x0 + i * w, x0 + (i + 1) * w
        if i % 2 == 0:
            pts += [(xa, top), (xb, top)]
        else:
            pts += [(xa, top + depth), (xb, top + depth)]
    pts += [(x1, top), (x1, bottom)]
    return pts


def spot(a, x, y, s=1.0):
    a.blob([(x - 20 * s, y - 4 * s), (x - 6 * s, y - 18 * s), (x + 16 * s, y - 12 * s),
            (x + 20 * s, y + 8 * s), (x + 2 * s, y + 18 * s), (x - 16 * s, y + 12 * s)])


def draw():
    a = Art()

    # --- sky ---
    a.sun(612, 150, 40)
    a.cloud(520, 330, 0.8)

    # --- sandpit ---
    a.ell(375, 858, 332, 84)

    # --- sandcastle (right) ---
    with a.g(tx=22):
        a.line([(556, 560), (556, 452)], smooth=False)                   # flag pole
        a.poly([(556, 452), (622, 474), (556, 498)])                     # flag
        a.poly(battlement(506, 606, 556, 720, teeth=3))                  # top tower
        a.circ(556, 620, 16)
        a.poly(battlement(452, 660, 664, 836, teeth=4))                  # main wall
        a.path("M528,836 L528,776 a28,28 0 0 1 56,0 L584,836 Z")         # door
        a.circ(488, 742, 14)
        a.circ(624, 742, 14)

    # --- bucket and star mould (front) ---
    a.path("M400,840 a34,40 0 0 1 68,0", fill="none")                # bucket handle
    a.poly([(394, 840), (474, 840), (464, 916), (404, 916)])
    a.rrect(386, 828, 96, 22, r=10)
    a.star(434, 884, 19)
    a.star(596, 886, 22)

    # --- giraffe: tail, legs, neck, body ---
    a.limb([(176, 706), (126, 716), (104, 746)], 18)
    a.ell(98, 760, 20, 16)
    a.limb([(214, 730), (190, 830)], 52)
    a.limb([(322, 730), (346, 830)], 52)
    a.line([(168, 826), (212, 834)], smooth=False)                   # hoof bands
    a.line([(324, 834), (368, 826)], smooth=False)
    a.rrect(226, 360, 84, 230, r=30)                                 # neck
    spot(a, 256, 490, 0.9)
    spot(a, 284, 436, 0.7)
    a.ell(268, 640, 108, 124)
    spot(a, 218, 620)
    spot(a, 310, 650, 1.1)
    spot(a, 252, 712, 0.9)

    # --- spade in the left hand ---
    a.rrect(92, 520, 20, 150, r=10)
    a.blob([(66, 452), (102, 440), (138, 452), (136, 512), (102, 536), (68, 512)])
    a.limb([(182, 590), (112, 610)], 44)

    # --- right arm patting the castle ---
    a.limb([(352, 596), (440, 640)], 44)

    with a.g(ty=40):
        # --- head ---
        for x, tip in ((232, 222), (304, 314)):
            a.limb([(x, 170), (tip, 112)], 18)
            a.circ(tip, 100, 17)
        a.ell(142, 214, 44, 22, rot=-22)                                 # ears
        a.ell(394, 214, 44, 22, rot=22)
        a.ell(268, 250, 122, 104)
        a.eye(206, 236, 19, 24)
        a.eye(330, 236, 19, 24)
        a.cheek(180, 276, 18, 11)
        a.cheek(356, 276, 18, 11)
        a.ell(268, 304, 58, 38)                                          # muzzle
        a.circ(246, 292, 6)
        a.circ(290, 292, 6)
        a.raw('<path d="M248,314 q20,16 40,0" fill="none"/>')

    return a


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..")
    draw().save(os.path.join(out, "art", "p18.svg"), os.path.join(out, "preview", "p18.png"))
