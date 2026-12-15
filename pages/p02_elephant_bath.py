"""Page 2: baby elephant in a bubble bath with a rubber duck."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from kit import Art


def bubble(a, x, y, r):
    a.circ(x, y, r)
    a.line([(x - r * 0.55, y - r * 0.1), (x - r * 0.4, y - r * 0.5), (x - r * 0.05, y - r * 0.6)])


def duck(a):
    """Rubber duck, drawn around (0,0) = bottom centre."""
    a.blob([(-40, -36), (-70, -60), (-48, -22)])                                                      # tail
    a.ell(0, -26, 54, 28)                                                                             # body
    a.raw('<path d="M-26,-30 q20,24 40,0" fill="none"/>')                                                    # wing
    a.blob([(52, -80), (88, -70), (54, -58)])                                                         # beak
    a.circ(28, -72, 30)                                                                               # head
    a.circ(36, -78, 6)                                                                                # eye


def draw():
    a = Art()

    # --- background: shelf with bottle and soap (top left) ---
    a.rrect(40, 236, 190, 18, r=9)
    a.rrect(62, 150, 58, 86, r=16)           # bottle
    a.rrect(78, 118, 26, 34, r=8)            # cap
    a.ell(91, 196, 16, 20)                   # blank label
    a.rrect(140, 196, 72, 40, r=16)          # soap bar
    # --- background: towel on a rail (top right) ---
    a.rrect(520, 96, 190, 16, r=8)
    a.path("M548,104 L548,236 q16,16 32,0 q16,16 32,0 q16,16 32,0 q16,16 32,0 L676,104 Z")
    a.line([(548, 196), (676, 196)], smooth=False)

    # --- bath mat and tub feet ---
    a.rrect(120, 884, 510, 52, r=26)
    a.circ(212, 868, 32)
    a.circ(538, 868, 32)

    # --- elephant: ears, body, head ---
    a.blob([(262, 300), (190, 268), (118, 310), (96, 400), (128, 486), (200, 520), (266, 486)])
    a.blob([(488, 300), (560, 268), (632, 310), (654, 400), (622, 486), (550, 520), (484, 486)])
    a.line([(238, 332), (176, 322), (140, 400), (176, 474), (236, 468)])
    a.line([(512, 332), (574, 322), (610, 400), (574, 474), (514, 468)])
    a.ell(375, 600, 118, 110)                # body
    a.ell(375, 398, 134, 118)                # head
    # hair tuft
    a.line([(375, 282), (373, 246)], smooth=False)
    a.line([(358, 284), (344, 254)], smooth=False)
    a.line([(392, 284), (406, 254)], smooth=False)
    # face
    a.eye(298, 388, 19, 24)
    a.eye(452, 388, 19, 24)
    a.cheek(280, 442)
    a.cheek(470, 442)

    # --- tub ---
    a.path("M120,650 C124,780 160,862 240,862 L510,862 C590,862 626,780 630,650 Z")

    # --- foam along the tub ---
    for x, y, r in ((160, 628, 34), (214, 612, 40), (540, 612, 40), (594, 628, 34),
                    (268, 626, 34), (484, 626, 34), (322, 634, 30), (430, 634, 30), (376, 640, 30)):
        a.circ(x, y, r)
    a.rrect(92, 640, 566, 48, r=24)          # tub rim

    # --- trunk (over the body, curling up to the left) ---
    a.limb([(375, 428), (377, 486), (366, 530), (330, 556), (290, 550)], 56)
    a.raw('<path d="M357,470 q19,11 38,0 M356,510 q18,12 36,2" fill="none"/>')
    a.raw('<path d="M420,462 q20,20 40,2" fill="none"/>')     # smile

    # --- front feet on the rim ---
    for x in (236, 500):
        a.blob([(x - 34, 668), (x - 36, 612), (x, 590), (x + 36, 612), (x + 34, 668), (x, 678)])
        a.raw(f'<path d="M{x - 26},672 a11,13 0 0 1 22,0 M{x + 4},672 a11,13 0 0 1 22,0" fill="none"/>')

    # --- rubber duck on the foam ---
    with a.g(tx=598, ty=626):
        duck(a)

    # --- floating bubbles ---
    bubble(a, 300, 170, 34)
    bubble(a, 400, 110, 24)
    bubble(a, 462, 200, 28)
    bubble(a, 78, 560, 30)
    bubble(a, 690, 300, 24)
    bubble(a, 62, 356, 22)

    return a


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..")
    draw().save(os.path.join(out, "art", "p02.svg"), os.path.join(out, "preview", "p02.png"))
