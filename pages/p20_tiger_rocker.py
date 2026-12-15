"""Page 20: tiger cub riding a spring rocker at the playground."""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from kit import Art


def edge_stripe(a, cx, cy, rx, ry, deg, half=8, depth=40):
    """Outlined triangle stripe sitting on the edge of an ellipse, pointing in."""
    def pt(d, k=1.0):
        t = math.radians(d)
        return (cx + rx * k * math.cos(t), cy + ry * k * math.sin(t))
    tip_k = 1 - depth / ((rx + ry) / 2)
    a.poly([pt(deg - half), pt(deg + half), pt(deg, tip_k)])


def draw():
    a = Art()

    # --- sky ---
    a.sun(612, 150, 40)
    a.cloud(140, 160, 0.9)

    # --- ground ---
    a.line([(46, 896), (270, 896)], smooth=False)
    a.line([(480, 896), (704, 896)], smooth=False)

    # --- tree (right) ---
    a.rrect(632, 610, 30, 286, r=10)
    a.circ(646, 556, 62)

    # --- bush and flower ---
    a.bush(132, 896, 0.85)
    a.flower(548, 838, r=14, stem=58)

    # --- spring rocker: base, coil, seat, handle ---
    a.rrect(280, 872, 190, 28, r=14)
    for y in (850, 824, 798, 772):
        a.ell(375, y, 64, 18)
    a.blob([(186, 700), (214, 660), (300, 668), (420, 660), (520, 632), (578, 652),
            (572, 712), (500, 748), (380, 760), (250, 752), (196, 736)])
    a.star(262, 712, 22)
    a.rrect(492, 560, 20, 100, r=10)                 # handle post
    a.rrect(470, 548, 64, 26, r=13)                  # grip

    # --- tiger: tail, ears, body ---
    a.limb([(284, 632), (214, 636), (170, 598), (172, 536)], 30)
    a.line([(214, 624), (214, 648)], smooth=False)   # tail stripes
    a.line([(159, 574), (183, 574)], smooth=False)
    for cx in (254, 446):
        a.circ(cx, 296, 40)
        a.circ(cx, 300, 18)
    a.ell(350, 600, 90, 100)
    edge_stripe(a, 350, 600, 90, 100, 168, half=9, depth=38)     # body stripes
    edge_stripe(a, 350, 600, 90, 100, 196, half=9, depth=38)

    # near leg and foot (in front of the seat)
    a.limb([(352, 668), (380, 730)], 52)
    a.ell(400, 748, 42, 24)

    # near arm reaching the grip
    a.limb([(398, 596), (490, 568)], 42)

    # --- head ---
    a.ell(350, 392, 132, 114)
    edge_stripe(a, 350, 392, 132, 114, -90, half=9, depth=48)
    edge_stripe(a, 350, 392, 132, 114, -112, half=7, depth=38)
    edge_stripe(a, 350, 392, 132, 114, -68, half=7, depth=38)
    edge_stripe(a, 350, 392, 132, 114, 184, half=7, depth=34)
    edge_stripe(a, 350, 392, 132, 114, -4, half=7, depth=34)
    a.eye(288, 404, 19, 24)
    a.eye(412, 404, 19, 24)
    a.cheek(270, 452)
    a.cheek(430, 452)
    a.blob([(335, 426), (365, 426), (350, 442)])     # nose
    a.w_mouth(332, 452)

    return a


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..")
    draw().save(os.path.join(out, "art", "p20.svg"), os.path.join(out, "preview", "p20.png"))
