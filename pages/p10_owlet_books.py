"""Page 10: owlet putting books back on a library shelf."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from kit import Art


def book(a, x, bottom, w, h, mark=None):
    """Upright book standing on a shelf board; spine band, optional shape."""
    a.rrect(x, bottom - h, w, h, r=7)
    a.line([(x, bottom - h + 26), (x + w, bottom - h + 26)], smooth=False)
    if mark == "circle":
        a.circ(x + w / 2, bottom - h / 2 + 10, 11)
    elif mark == "band":
        a.line([(x, bottom - 26), (x + w, bottom - 26)], smooth=False)


def draw():
    a = Art()

    # --- floor and rug ---
    a.line([(45, 884), (705, 884)], smooth=False)
    a.ell(236, 896, 180, 24)

    # --- background: framed picture ---
    a.rrect(96, 96, 180, 140, r=14)
    a.rrect(118, 118, 136, 96, r=8)
    a.heart(186, 168, 0.9)

    # --- bookcase ---
    a.rrect(424, 118, 282, 766, r=16)
    for top in (142, 338, 534, 730):
        a.rrect(446, top, 238, 172 if top < 700 else 132, r=8)
    # top shelf (board at 314)
    book(a, 456, 314, 42, 140, "band")
    book(a, 500, 314, 50, 120, "circle")
    book(a, 552, 314, 40, 150)
    book(a, 594, 314, 46, 128, "band")
    a.rrect(630, 172, 40, 142, r=7, rot=14)
    # second shelf (board at 510): gap on the left for the book coming back
    book(a, 520, 510, 46, 132, "circle")
    book(a, 568, 510, 40, 150, "band")
    book(a, 610, 510, 52, 118)
    # third shelf (board at 706): lying books and a ball
    a.rrect(458, 672, 150, 34, r=8)
    a.rrect(470, 638, 126, 34, r=8)
    a.rrect(482, 604, 104, 34, r=8)
    a.circ(644, 668, 36)
    a.line([(612, 662), (644, 650), (676, 662)])
    # bottom shelf (floor of case at 862): storage box
    a.rrect(466, 770, 200, 92, r=12)
    a.star(566, 816, 26)

    # --- step stool ---
    a.rrect(140, 790, 30, 94, r=12)
    a.rrect(302, 790, 30, 94, r=12)
    a.rrect(166, 822, 140, 22, r=11)
    a.rrect(112, 762, 248, 34, r=16)

    # --- owlet ---
    # feet
    a.ell(200, 760, 34, 18)
    a.ell(272, 760, 34, 18)
    # ear tufts
    a.blob([(122, 400), (92, 322), (178, 344)])
    a.blob([(350, 400), (380, 322), (294, 344)])
    # left wing (down)
    a.ell(126, 624, 34, 78, rot=14)
    # body and tummy
    a.ell(236, 636, 112, 122)
    a.ell(236, 660, 68, 80)
    a.raw('<path d="M190,630 q15,18 30,0 M221,630 q15,18 30,0 M252,630 q15,18 30,0 '
          'M205,672 q15,18 30,0 M237,672 q15,18 30,0" fill="none"/>')
    # head
    a.ell(236, 440, 132, 114)
    # eye discs, eyes, beak
    a.circ(184, 432, 52)
    a.circ(288, 432, 52)
    a.eye(186, 436, 19, 24)
    a.eye(286, 436, 19, 24)
    a.blob([(220, 470), (252, 470), (236, 500)])
    a.cheek(160, 504, 18, 11)
    a.cheek(312, 504, 18, 11)

    # --- the book going back, and the wing holding it ---
    a.rrect(398, 388, 46, 132, r=7, rot=-14)
    a.limb([(330, 590), (388, 548), (412, 500)], 50)

    return a


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..")
    draw().save(os.path.join(out, "art", "p10.svg"), os.path.join(out, "preview", "p10.png"))
