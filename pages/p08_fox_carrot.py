"""Page 8: fox cub pulling up a giant carrot in the vegetable patch."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from kit import Art


def sprout(a, x, y):
    """Small carrot top poking out of the soil at ground point (x, y)."""
    a.ell(x - 20, y - 30, 13, 30, rot=-28)
    a.ell(x + 20, y - 30, 13, 30, rot=28)
    a.ell(x, y - 38, 13, 34)
    a.path(f"M{x - 44},{y + 4} Q{x},{y - 26} {x + 44},{y + 4} Z")


def draw():
    a = Art()

    # --- sky ---
    a.sun(604, 150, 42)
    a.cloud(330, 128, 0.95)

    # --- ground ---
    a.path("M50,846 Q375,820 700,846 L700,926 Q375,946 50,926 Z")

    # --- spade stuck in the soil (far right) ---
    a.limb([(672, 560), (672, 760)], 16)
    a.rrect(646, 528, 52, 36, r=14)
    a.blob([(640, 752), (704, 752), (700, 822), (672, 850), (644, 822)])

    # --- giant carrot with leafy top ---
    a.ell(462, 500, 26, 76, rot=-8)              # leaves
    a.ell(536, 506, 26, 76, rot=36)
    a.ell(498, 478, 28, 86, rot=12)
    a.blob([(418, 612), (475, 592), (532, 612), (526, 720), (504, 820), (475, 846), (446, 820), (424, 720)])
    a.line([(452, 708), (484, 716)])
    a.line([(516, 752), (488, 760)])
    a.path("M372,848 Q475,792 578,848 Z")        # soil mound

    # --- small sprout ---
    sprout(a, 96, 846)

    # --- fox (whole figure sits 30 lower than drawn) ---
    with a.g(ty=30):
        # tail
        a.blob([(196, 690), (150, 722), (86, 714), (48, 660), (60, 586), (104, 540), (140, 566),
                (132, 630), (170, 650)])
        a.line([(54, 612), (96, 628), (136, 600)])   # tail tip
        # legs and feet, braced forward
        a.limb([(226, 722), (278, 782)], 50)         # far leg
        a.ell(288, 800, 46, 26)                      # far foot
        a.limb([(270, 716), (338, 776)], 50)         # near leg
        a.ell(364, 794, 46, 26)
        # arms reaching to the carrot (behind the body at the shoulder)
        a.limb([(284, 600), (430, 566)], 40)
        a.limb([(284, 660), (436, 650)], 40)
        a.ell(240, 646, 92, 100, rot=-14)            # body leaning back
        a.ell(250, 662, 50, 56, rot=-14)             # tummy patch

        # effort drop
        a.path("M440,296 C456,316 453,332 440,332 C427,332 424,316 440,296 Z")

        # head: ears then face
        a.blob([(150, 380), (120, 252), (232, 318)])
        a.blob([(350, 380), (380, 252), (268, 318)])
        a.blob([(166, 356), (150, 290), (208, 322)])
        a.blob([(334, 356), (350, 290), (292, 322)])
        a.blob([(250, 318), (338, 340), (378, 404), (410, 470), (344, 514), (250, 536),
                (156, 514), (90, 470), (122, 404), (162, 340)])
        a.line([(112, 474), (184, 452), (250, 492), (316, 452), (388, 474)])   # face mask
        a.eye(186, 420, 19, 24)
        a.eye(314, 420, 19, 24)
        a.blob([(236, 466), (264, 466), (250, 482)])  # nose
        a.w_mouth(232, 496, w=18, depth=11)

    return a


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..")
    draw().save(os.path.join(out, "art", "p08.svg"), os.path.join(out, "preview", "p08.png"))
