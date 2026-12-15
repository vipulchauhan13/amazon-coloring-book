"""Page 3: bear cub watering sunflowers in the garden."""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from kit import Art


def sunflower(a, cx, cy, r, base_y, leaves=()):
    """Tall sunflower: stalk to the ground, leaves, ring of petals.
    leaves: (side, y, half_length) with side -1 = left, +1 = right."""
    a.limb([(cx, cy), (cx, base_y)], 16)
    for side, ly, hl in leaves:
        a.ell(cx + side * (hl + 6), ly, hl, 16, rot=-25 * side)
    n = 10
    for i in range(n):
        ang = i * 2 * math.pi / n
        a.ell(cx + (r + 14) * math.cos(ang), cy + (r + 14) * math.sin(ang), 17, 26,
              rot=math.degrees(ang) + 90)
    a.circ(cx, cy, r)


def drop(a, x, y, s=1.0):
    a.path(f"M{x},{y - 24 * s} C{x + 20 * s},{y} {x + 16 * s},{y + 20 * s} {x},{y + 20 * s} "
           f"C{x - 16 * s},{y + 20 * s} {x - 20 * s},{y} {x},{y - 24 * s} Z")


def draw():
    a = Art()

    # --- sky ---
    a.sun(132, 168, 44)
    a.cloud(388, 138, 1.0)

    # --- ground ---
    a.path("M50,856 Q375,806 700,856 L700,922 Q375,946 50,922 Z")

    # --- sunflowers (right) ---
    sunflower(a, 560, 262, 36, 836, leaves=((-1, 480, 34), (-1, 770, 30)))
    sunflower(a, 640, 452, 24, 842, leaves=((1, 600, 26), (1, 740, 26)))

    # --- little flower and grass (left) ---
    a.flower(92, 778, r=16, stem=62)
    a.grass(440, 834)

    # --- butterfly ---
    a.ell(418, 318, 22, 28, rot=-25)
    a.ell(468, 318, 22, 28, rot=25)
    a.ell(424, 356, 16, 19, rot=20)
    a.ell(462, 356, 16, 19, rot=-20)
    a.ell(443, 338, 9, 30)

    # --- bear: ears, feet, body ---
    for ex in (150, 330):
        a.circ(ex, 338, 46)
        a.circ(ex, 338, 22)
    a.ell(196, 808, 50, 30)
    a.ell(290, 808, 50, 30)
    a.limb([(162, 612), (104, 556)], 46)            # left arm waving
    a.ell(240, 672, 100, 112)                       # body
    a.ell(240, 694, 58, 62)                         # tummy patch

    # --- watering can (tilted to pour) ---
    with a.g(rot=35, cx=445, cy=640):
        a.ell(394, 642, 32, 40)                     # handle loop
        a.limb([(486, 672), (528, 636)], 24)        # spout
        a.ell(534, 630, 14, 34, rot=-41)            # rose
        a.rrect(392, 590, 108, 102, r=22)           # can body
        a.heart(446, 642, 0.7)
    a.limb([(318, 634), (384, 618)], 46)            # right arm holding the can

    # --- water drops ---
    drop(a, 596, 738, 1.15)
    drop(a, 610, 800, 1.15)

    # --- head and face ---
    a.ell(240, 438, 136, 116)
    a.eye(176, 430, 19, 24)
    a.eye(304, 430, 19, 24)
    a.cheek(150, 482)
    a.cheek(330, 482)
    a.ell(240, 478, 50, 37)                         # muzzle
    a.ell(240, 462, 16, 11)                         # nose
    a.w_mouth(222, 484, w=18, depth=11)

    return a


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..")
    draw().save(os.path.join(out, "art", "p03.svg"), os.path.join(out, "preview", "p03.png"))
