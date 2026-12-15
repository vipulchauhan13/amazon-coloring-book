"""Page 6: puppy whooshing down a slide at the playground."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from kit import Art, sample_spline
import math


def chute(a, centre, width, top_left, top_right):
    """Slide chute: a band along the centre line with flat ends. The first
    two corners are pinned under the platform."""
    pts = sample_spline(centre, 14)
    m = len(pts)
    left, right = [], []
    for i, (x, y) in enumerate(pts):
        p, q = pts[max(i - 1, 0)], pts[min(i + 1, m - 1)]
        dx, dy = q[0] - p[0], q[1] - p[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        left.append((x + nx * width / 2, y + ny * width / 2))
        right.append((x - nx * width / 2, y - ny * width / 2))
    left[0], right[0] = top_left, top_right
    ring = left + list(reversed(right))
    a.path("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in ring) + "Z")


def draw():
    a = Art()

    # --- sky ---
    a.sun(130, 152, 40)
    a.cloud(330, 128, 0.95)

    # --- ground ---
    a.path("M50,880 Q375,860 700,880 L700,930 Q375,946 50,930 Z")

    # --- slide chute ---
    chute(a, [(586, 262), (486, 420), (350, 650), (250, 770), (140, 800)], 140,
          top_left=(528, 250), top_right=(650, 250))

    # --- ladder (right) ---
    a.rrect(590, 250, 18, 634, r=9)
    a.rrect(684, 250, 18, 634, r=9)
    for ry in (372, 490, 608, 726):
        a.rrect(590, ry, 112, 18, r=9)
    # handrail arch above the platform
    a.raw('<path d="M560,232 L560,150 Q560,96 628,96 Q696,96 696,150 L696,232" fill="none"/>')
    a.rrect(520, 222, 190, 32, r=14)             # platform

    # --- ball on the grass ---
    a.circ(468, 846, 38)
    a.raw('<path d="M440,820 Q470,846 446,876" fill="none"/>')
    a.raw('<path d="M496,820 Q466,846 490,876" fill="none"/>')

    # --- puppy: ears, tail, body, feet ---
    a.ell(196, 432, 36, 74, rot=58)              # ears flying out
    a.ell(482, 432, 36, 74, rot=-58)
    a.limb([(428, 706), (472, 692), (494, 656)], 30)   # tail
    a.ell(346, 660, 92, 94)                      # body
    a.ell(346, 680, 52, 52)                      # tummy patch
    a.ell(262, 772, 44, 30, rot=-32)             # feet pointing down the slide
    a.ell(352, 800, 44, 30, rot=-32)
    # arms up in the air
    a.limb([(268, 620), (200, 556)], 44)
    a.limb([(424, 620), (490, 556)], 44)

    # --- head and face ---
    a.ell(340, 482, 130, 112)
    a.circ(404, 470, 40)                         # eye patch
    a.eye(276, 470, 19, 24)
    a.eye(404, 470, 19, 24)
    a.cheek(252, 522)
    a.cheek(428, 522)
    a.ell(340, 522, 46, 34)                      # muzzle
    a.ell(340, 504, 15, 10)                      # nose
    a.w_mouth(322, 522, w=18, depth=11)

    # --- whoosh lines ---
    a.line([(508, 372), (536, 326)], smooth=False)
    a.line([(548, 366), (574, 322)], smooth=False)

    return a


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..")
    draw().save(os.path.join(out, "art", "p06.svg"), os.path.join(out, "preview", "p06.png"))
