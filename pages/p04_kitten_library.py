"""Page 4: kitten reading a picture book on a beanbag in the library."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from kit import Art


def draw():
    a = Art()

    # --- rug ---
    a.ell(375, 872, 322, 44)

    # --- bookshelf (left, behind) ---
    a.rrect(48, 120, 210, 520, r=16)
    for sy in (270, 430):
        a.line([(48, sy), (258, sy)], smooth=False)
    # top shelf books
    a.rrect(70, 160, 36, 108, r=6)
    a.rrect(108, 178, 40, 90, r=6)
    a.rrect(150, 150, 34, 118, r=6)
    a.rrect(196, 172, 38, 100, r=6, rot=14)
    # middle shelf: books and a round pot plant
    a.rrect(68, 326, 40, 102, r=6)
    a.rrect(110, 308, 34, 120, r=6)
    a.rrect(146, 338, 44, 90, r=6)
    a.rrect(202, 318, 36, 110, r=6)
    # bottom shelf: lying stack
    a.rrect(70, 572, 150, 30, r=6)
    a.rrect(84, 542, 130, 30, r=6)

    # --- floor lamp (right) ---
    a.limb([(652, 300), (652, 842)], 14)
    a.ell(652, 848, 50, 16)
    a.poly([(614, 160), (690, 160), (706, 300), (598, 300)])

    # --- beanbag ---
    a.blob([(150, 772), (172, 650), (256, 568), (375, 546), (494, 568), (578, 650),
            (600, 772), (524, 850), (375, 866), (226, 850)])

    # --- book stack on the rug (front left) ---
    a.rrect(62, 846, 150, 34, r=8)
    a.rrect(76, 812, 122, 34, r=8)

    # --- kitten: tail, ears, body ---
    a.limb([(450, 700), (536, 706), (566, 650), (548, 604)], 34)
    a.blob([(262, 366), (252, 262), (350, 312)])
    a.blob([(488, 366), (498, 262), (400, 312)])
    a.blob([(280, 346), (276, 294), (324, 318)])
    a.blob([(470, 346), (474, 294), (426, 318)])
    a.ell(375, 650, 100, 104)                   # body
    # feet (toward us) with two toe lines each
    for fx in (308, 442):
        a.ell(fx, 756, 44, 38)
        a.line([(fx - 13, 724), (fx - 13, 742)], smooth=False)
        a.line([(fx + 13, 724), (fx + 13, 742)], smooth=False)

    # --- head and face ---
    a.ell(375, 420, 134, 114)
    a.eye(312, 420, 19, 24)
    a.eye(438, 420, 19, 24)
    a.cheek(290, 470)
    a.cheek(460, 470)
    a.blob([(362, 448), (388, 448), (375, 462)])  # nose
    a.w_mouth(357, 470, w=18, depth=12)
    # whiskers: two bold strokes per side
    a.line([(250, 446), (196, 436)], smooth=False)
    a.line([(250, 468), (198, 480)], smooth=False)
    a.line([(500, 446), (554, 436)], smooth=False)
    a.line([(500, 468), (552, 480)], smooth=False)

    # --- open picture book and paws ---
    a.poly([(266, 546), (375, 572), (484, 546), (484, 660), (375, 686), (266, 660)])
    a.line([(375, 572), (375, 686)], smooth=False)
    a.star(322, 614, 26)
    a.heart(428, 614, 0.72)
    a.circ(262, 612, 27)
    a.circ(488, 612, 27)

    return a


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..")
    draw().save(os.path.join(out, "art", "p04.svg"), os.path.join(out, "preview", "p04.png"))
