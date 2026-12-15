"""Page 7: duckling rolling out cookie dough at the kitchen counter."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from kit import Art


def webbed_foot(a, x, y):
    a.ell(x, y, 40, 20)
    a.line([(x - 13, y + 2), (x - 13, y + 18)], smooth=False)
    a.line([(x + 13, y + 2), (x + 13, y + 18)], smooth=False)


def draw():
    a = Art()

    # --- floor ---
    a.rrect(50, 884, 650, 44, r=22)

    # --- wall clock (no numbers) ---
    a.circ(140, 160, 56)
    a.line([(140, 160), (140, 124)], smooth=False)
    a.line([(140, 160), (166, 174)], smooth=False)

    # --- window with curtains (top right) ---
    a.rrect(452, 120, 236, 216, r=18)
    a.line([(570, 120), (570, 336)], smooth=False)
    a.line([(452, 228), (688, 228)], smooth=False)
    a.rrect(436, 100, 268, 24, r=12)             # curtain rail
    a.path("M452,124 L520,124 Q512,230 452,292 Z")
    a.path("M688,124 L620,124 Q628,230 688,292 Z")

    # --- oven under the counter ---
    a.rrect(418, 640, 280, 244, r=18)
    a.rrect(452, 724, 212, 128, r=18)            # oven door window
    a.rrect(470, 694, 176, 16, r=8)              # door handle
    for kx in (470, 558, 646):
        a.circ(kx, 668, 13)
    a.star(498, 790, 26)                         # cookies baking
    a.heart(560, 790, 0.7)
    a.circ(620, 790, 24)
    a.rrect(396, 604, 314, 38, r=16)             # counter top

    # --- dough, cut cookies and rolling pin ---
    a.ell(566, 594, 112, 24)                     # rolled dough
    a.star(666, 572, 24)                         # cut-out cookie
    with a.g(rot=-10, cx=540, cy=548):
        a.rrect(430, 538, 220, 20, r=10)         # handles
        a.rrect(466, 524, 148, 48, r=24)         # pin

    with a.g(tx=24):
        # --- step stool ---
        a.rrect(150, 772, 22, 112, r=9)
        a.rrect(288, 772, 22, 112, r=9)
        a.rrect(150, 818, 160, 18, r=9)
        a.rrect(126, 746, 208, 30, r=13)

        # --- duckling: tuft, legs, feet, body ---
        a.ell(212, 290, 11, 26, rot=-24)
        a.ell(232, 284, 11, 28)
        a.ell(252, 290, 11, 26, rot=24)
        a.limb([(194, 690), (194, 724)], 20)
        a.limb([(266, 690), (266, 724)], 20)
        webbed_foot(a, 190, 732)
        webbed_foot(a, 270, 732)
        a.blob([(150, 584), (118, 640), (128, 690), (160, 660)])   # left wing at the side
        a.ell(230, 616, 92, 96)                      # body
        a.ell(230, 640, 50, 54)                      # tummy patch

        # --- head and face ---
        a.ell(230, 412, 130, 112)
        a.eye(166, 400, 19, 24)
        a.eye(294, 400, 19, 24)
        a.cheek(146, 452)
        a.cheek(314, 452)
        a.ell(230, 452, 44, 21)                      # beak
        a.raw('<path d="M194,452 q36,14 72,0" fill="none"/>')
    a.limb([(330, 596), (424, 568)], 42)         # right wing on the rolling pin handle

    return a


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..")
    draw().save(os.path.join(out, "art", "p07.svg"), os.path.join(out, "preview", "p07.png"))
