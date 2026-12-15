"""Page 13: panda cub icing a big layer cake with a piping bag in the bakery."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from kit import Art


def scallops(x0, y, n, w, depth):
    d = f"M{x0},{y} "
    for _ in range(n):
        d += f"q{w / 2:.1f},{depth} {w:.1f},0 "
    return d


def draw():
    a = Art()

    # --- floor ---
    a.line([(45, 884), (705, 884)], smooth=False)

    # --- background: hanging lamp ---
    a.line([(214, 62), (214, 120)], smooth=False)
    a.path("M176,120 L252,120 L286,196 L142,196 Z")
    a.circ(214, 212, 17)
    a.path("M176,120 L252,120 L286,196 L142,196 Z")

    # --- background: shelf with a loaf and a cupcake ---
    a.rrect(424, 286, 276, 20, r=10)
    a.blob([(446, 286), (440, 238), (476, 212), (530, 210), (566, 236), (562, 286)])    # loaf
    a.line([(470, 232), (482, 262)], smooth=False)
    a.line([(502, 224), (512, 256)], smooth=False)
    a.line([(534, 228), (540, 260)], smooth=False)
    a.poly([(606, 236), (676, 236), (664, 286), (618, 286)])                              # cupcake case
    a.blob([(596, 230), (606, 200), (632, 192), (641, 170), (652, 192), (676, 202), (686, 230), (641, 242)])
    a.circ(641, 164, 13)

    # --- table and cake stand ---
    a.rrect(430, 784, 30, 100, r=12)
    a.rrect(648, 784, 30, 100, r=12)
    a.rrect(404, 756, 302, 32, r=16)
    a.rrect(488, 734, 134, 24, r=12)                       # stand base
    a.poly([(530, 676), (580, 676), (592, 736), (518, 736)])  # stem
    # --- cake ---
    a.rrect(420, 528, 270, 132, r=20)                      # bottom tier
    a.raw(f'<path d="{scallops(420, 566, 6, 45, 30)}" fill="none"/>')
    for x in (466, 555, 644):
        a.circ(x, 626, 15)
    a.rrect(456, 412, 198, 122, r=18)                      # top tier
    a.raw(f'<path d="{scallops(456, 448, 6, 33, 26)}" fill="none"/>')
    a.heart(555, 498, 0.62)
    a.rrect(398, 654, 314, 24, r=12)                       # stand plate
    # piped dollops along the top, strawberry on top
    for x in (504, 538, 572, 606, 640):
        a.circ(x, 400, 17)
    a.line([(555, 350), (568, 326)], smooth=False)                                         # cherry stalk
    a.circ(555, 366, 21)                                                                   # cherry

    # --- panda ---
    # feet
    a.ell(164, 840, 50, 46)
    a.ell(266, 840, 50, 46)
    # ears
    a.circ(120, 332, 38)
    a.circ(310, 332, 38)
    # left arm at the side
    a.limb([(132, 606), (106, 676)], 46)
    # body and tummy
    a.ell(215, 660, 98, 136)
    a.ell(215, 684, 58, 78)
    # head
    a.ell(215, 424, 130, 110)
    # eye patches (outlined, for colouring) and eyes
    a.ell(164, 432, 36, 46, rot=18)
    a.ell(266, 432, 36, 46, rot=-18)
    a.eye(166, 436, 19, 24)
    a.eye(264, 436, 19, 24)
    a.ell(215, 474, 13, 9)
    a.w_mouth(197, 488)
    a.cheek(132, 500, 16, 10)
    a.cheek(298, 500, 16, 10)

    # --- piping bag and the arm squeezing it ---
    a.circ(470, 402, 17)                                     # dollop being piped
    a.ell(366, 478, 16, 28, rot=-32)                         # twisted end of the bag
    a.path("M472,414 L392,424 Q354,478 410,530 Z")           # bag
    a.limb([(292, 616), (344, 574), (394, 516)], 46)

    return a


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..")
    draw().save(os.path.join(out, "art", "p13.svg"), os.path.join(out, "preview", "p13.png"))
