"""Page 14: hedgehog pushing a wheelbarrow of pumpkins along a garden path."""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from kit import Art


def pumpkin(a, cx, cy, s=1.0):
    """Pumpkin centred on (cx, cy): two side lobes, a middle lobe and a stalk."""
    a.rrect(cx - 9 * s, cy - 66 * s, 18 * s, 26 * s, r=6)
    a.ell(cx - 30 * s, cy, 34 * s, 46 * s)
    a.ell(cx + 30 * s, cy, 34 * s, 46 * s)
    a.ell(cx, cy, 30 * s, 50 * s)


def draw():
    a = Art()

    # --- sky ---
    a.sun(618, 176, r=44)
    a.cloud(410, 168, 0.85)

    # --- garden path (two edges) and foreground ---
    a.line([(45, 778), (705, 778)], smooth=False)
    a.line([(45, 846), (705, 846)], smooth=False)
    for x in (130, 300, 470, 640):
        a.ell(x, 812, 44, 14)                           # stepping stones
    a.flower(96, 904, r=15)
    a.flower(372, 912, r=15)
    a.flower(654, 904, r=15)
    a.grass(226, 936)
    a.grass(516, 936)

    # --- hedgehog spikes (one big zigzag shape behind head and body) ---
    cx, cy, n = 236, 512, 10
    pts = []
    for i in range(n):
        th = math.radians(58 + (232 - 58) * i / (n - 1))
        pts.append((cx + 192 * math.cos(th), cy - 250 * math.sin(th)))
        if i < n - 1:
            tm = math.radians(58 + (232 - 58) * (i + 0.5) / (n - 1))
            pts.append((cx + 150 * math.cos(tm), cy - 204 * math.sin(tm)))
    pts = [(350, 388)] + pts + [(190, 742), (252, 650), (280, 450)]
    a.poly(pts)

    # --- feet, body ---
    a.ell(216, 756, 42, 24)
    a.ell(306, 756, 42, 24)
    a.ell(252, 640, 96, 102)
    a.ell(248, 660, 48, 54)                             # tummy

    # --- ears, head with pointed snout ---
    a.circ(196, 350, 26)
    a.circ(318, 346, 26)
    a.blob([(262, 338), (340, 356), (380, 412), (432, 462), (388, 506), (330, 536),
            (262, 544), (190, 528), (150, 474), (148, 412), (188, 360)])
    a.circ(424, 462, 17)                                # nose
    a.eye(246, 430, 19, 24)
    a.eye(334, 426, 19, 24)
    a.cheek(208, 486)
    a.raw('<path d="M342,496 q22,18 44,2" fill="none"/>')   # smile

    # --- wheelbarrow: wheel, leg, pumpkins, tray, handle ---
    a.circ(606, 724, 52)
    a.circ(606, 724, 18)
    a.rrect(462, 680, 20, 98, r=9)
    pumpkin(a, 478, 548, 0.95)
    pumpkin(a, 632, 552, 0.95)
    pumpkin(a, 556, 524, 1.0)
    a.poly([(404, 582), (698, 582), (654, 696), (448, 696)])
    a.limb([(446, 650), (372, 640)], 18)                # handle

    # --- near arm on the handle ---
    a.limb([(324, 608), (380, 638)], 40)

    return a


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..")
    draw().save(os.path.join(out, "art", "p14.svg"), os.path.join(out, "preview", "p14.png"))
