"""Page 19: squirrel planting a seedling in a pot in the greenhouse."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from kit import Art


def sprout(a, x, y, h=50):
    a.line([(x, y), (x, y - h)], smooth=False)
    a.ell(x - 20, y - h - 4, 22, 12, rot=28)
    a.ell(x + 20, y - h - 4, 22, 12, rot=-28)


def acorn(a, x, y, rot=0):
    with a.g(rot=rot, cx=x, cy=y):
        a.ell(x, y + 8, 20, 26)                                      # nut
        a.path(f"M{x - 26},{y - 4} a26,22 0 0 1 52,0 Z")             # cap
        a.rrect(x - 6, y - 40, 12, 18, r=5)                          # stalk


def draw():
    a = Art()

    # --- greenhouse (back wall and roof) ---
    a.poly([(56, 806), (56, 330), (375, 96), (694, 330), (694, 806)])
    a.line([(56, 330), (694, 330)], smooth=False)
    a.line([(100, 330), (100, 806)], smooth=False)
    a.line([(650, 330), (650, 806)], smooth=False)
    a.line([(375, 96), (375, 330)], smooth=False)

    # --- hanging basket (top left) ---
    with a.g(tx=28):
        a.line([(112, 330), (104, 396)], smooth=False)
        a.line([(188, 330), (196, 396)], smooth=False)
        a.ell(124, 380, 24, 13, rot=-35)
        a.ell(176, 380, 24, 13, rot=35)
        a.ell(150, 366, 15, 28)
        a.path("M96,396 L204,396 Q198,452 150,452 Q102,452 96,396 Z")

    # --- shelf with two little pots (top right) ---
    a.rrect(492, 424, 124, 18, r=9)
    for x in (524, 584):
        sprout(a, x, 384, 22)
        a.poly([(x - 24, 384), (x + 24, 384), (x + 18, 424), (x - 18, 424)])

    # --- squirrel: big curled tail first ---
    a.limb([(440, 768), (540, 776), (612, 722), (634, 628), (616, 540), (566, 508)], 116)
    a.line([(548, 548), (584, 536), (590, 504), (566, 492)])      # curl in the tail tip

    # ears (small upright ovals)
    a.path("M246,404 Q240,328 262,296 Q298,336 310,390 Z")      # pointed, tufted ears
    a.path("M454,404 Q460,328 438,296 Q402,336 390,390 Z")

    # feet and body
    a.ell(298, 800, 46, 24)
    a.ell(404, 800, 46, 24)
    a.ell(350, 680, 98, 114)
    a.ell(350, 700, 58, 76)                          # belly patch

    # --- big pot with the seedling (front left) ---
    sprout(a, 250, 716, 30)
    a.poly([(124, 746), (268, 746), (250, 868), (142, 868)])
    a.rrect(108, 714, 176, 36, r=14)
    a.heart(196, 808, 0.8)

    # --- arms: left hand holding a trowel, right arm at the side ---
    a.rrect(180, 574, 20, 48, r=10)                                  # trowel handle
    a.blob([(190, 506), (216, 540), (212, 582), (168, 582), (164, 540)])   # trowel blade
    a.limb([(276, 636), (198, 612)], 40)
    a.limb([(426, 640), (442, 704)], 40)

    # --- head ---
    a.ell(350, 470, 132, 112)
    a.eye(288, 474, 19, 24)
    a.eye(412, 474, 19, 24)
    a.cheek(266, 522, 22, 14)
    a.cheek(434, 522, 22, 14)
    a.ell(350, 498, 13, 10)                          # nose
    a.w_mouth(332, 512)
    a.rrect(335, 536, 30, 22, r=7)                   # buck teeth
    a.line([(350, 538), (350, 556)], smooth=False)

    # --- acorns on the floor ---
    acorn(a, 420, 896, rot=-20)
    acorn(a, 482, 904, rot=24)

    # --- watering can (front right) ---
    with a.g(ty=30):
        a.limb([(604, 866), (578, 846), (568, 826)], 20)             # spout
        a.ell(564, 818, 20, 11, rot=-25)                             # rose
        a.path("M676,820 a30,34 0 0 1 0,68", fill="none")            # handle
        a.rrect(596, 806, 86, 94, r=16)
        a.circ(639, 852, 18)

    return a


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..")
    draw().save(os.path.join(out, "art", "p19.svg"), os.path.join(out, "preview", "p19.png"))
