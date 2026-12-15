"""Page 1: baby bunny stirring cake batter in the kitchen."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from kit import Art


def draw():
    a = Art()

    # --- background: utensil rail (left) ---
    a.rrect(40, 318, 170, 18, r=9)
    # whisk
    a.rrect(78, 336, 16, 70, r=8)
    a.ell(86, 452, 30, 50)
    a.ell(86, 452, 11, 50)
    # spatula
    a.rrect(158, 336, 16, 80, r=8)
    a.rrect(140, 410, 52, 78, r=16)

    # --- background: shelf (right) with jar and plant ---
    a.rrect(540, 330, 175, 18, r=9)
    a.rrect(560, 252, 62, 78, r=14)          # jar
    a.rrect(553, 232, 76, 24, r=10)          # lid
    a.ell(591, 292, 17, 17)                  # jar label (blank)
    # plant
    a.ell(672, 232, 17, 34, rot=0)
    a.ell(648, 250, 16, 32, rot=-38)
    a.ell(696, 250, 16, 32, rot=38)
    a.poly([(642, 272), (702, 272), (694, 330), (650, 330)])
    a.rrect(636, 262, 72, 18, r=8)

    # --- rug and table legs ---
    a.ell(375, 925, 300, 28)
    a.rrect(140, 800, 44, 128, r=18)
    a.rrect(566, 800, 44, 128, r=18)

    # --- bunny: ears, body, head, hat ---
    for cx, rot in ((262, -18), (488, 18)):
        a.ell(cx, 205, 40, 108, rot=rot)
        a.ell(cx + (3 if rot < 0 else -3), 212, 17, 72, rot=rot)
    a.ell(375, 590, 112, 118)                # body
    # apron: straps and bib with a heart pocket
    a.poly([(338, 470), (412, 470), (432, 640), (318, 640)])
    a.path("M375,582 C336,556 330,520 356,517 C368,516 375,526 375,534 C375,526 382,516 394,517 C420,520 414,556 375,582 Z")
    a.ell(375, 372, 138, 116)                # head
    # chef hat: three puffs and a band
    a.circ(318, 196, 50)
    a.circ(432, 196, 50)
    a.circ(375, 172, 62)
    a.rrect(300, 232, 150, 46, r=16)
    # face
    a.eye(314, 384, 19, 24)
    a.eye(436, 384, 19, 24)
    a.cheek(288, 432)
    a.cheek(462, 432)
    a.blob([(360, 408), (390, 408), (375, 424)])      # nose
    a.w_mouth(357, 434)

    # --- table ---
    cloth = "M100,735 L100,818 "
    w = 550 / 8
    for i in range(8):
        cloth += f"q{w/2:.1f},42 {w:.1f},0 "
    cloth += "L650,735 Z"
    a.path(cloth)
    a.rrect(70, 700, 610, 42, r=20)

    # --- things on the table ---
    # cupcake (left)
    a.poly([(118, 648), (202, 648), (190, 706), (130, 706)])
    a.line([(146, 652), (150, 702)], smooth=False)
    a.line([(174, 652), (170, 702)], smooth=False)
    a.blob([(106, 640), (118, 606), (150, 596), (160, 570), (184, 596), (204, 608), (214, 640), (160, 654)])
    a.circ(160, 566, 15)
    # flour sack (right)
    with a.g(tx=30):
        a.blob([(548, 706), (536, 640), (552, 590), (590, 580), (628, 590), (644, 640), (632, 706), (590, 712)])
        a.blob([(558, 590), (548, 562), (590, 572), (632, 562), (622, 590), (590, 596)])
        a.ell(590, 652, 28, 28)              # blank label
    # eggs
    a.ell(540, 680, 21, 27, rot=12)
    a.ell(500, 678, 21, 28, rot=-8)

    # --- bowl, spoon, arms ---
    a.rrect(452, 462, 20, 160, r=10, rot=24)  # spoon handle
    a.path("M278,622 C284,690 330,714 375,714 C420,714 466,690 472,622 Z")
    a.ell(375, 622, 97, 24)
    a.line([(304, 626), (340, 634), (375, 628), (410, 636), (446, 626)])   # batter
    a.limb([(292, 545), (268, 590), (282, 640)], 46)   # left arm hugging the bowl
    a.limb([(450, 536), (484, 566)], 46)   # right arm holding the spoon

    return a


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..")
    draw().save(os.path.join(out, "art", "p01.svg"), os.path.join(out, "preview", "p01.png"))
