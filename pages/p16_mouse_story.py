"""Page 16: mouse on a cushion hugging a teddy at story time."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from kit import Art


def draw():
    a = Art()

    # --- background: wall shelf with books ---
    a.rrect(60, 196, 630, 20, r=10)
    x = 84
    for w, h in ((44, 96), (38, 78), (50, 104), (40, 86)):
        a.rrect(x, 196 - h, w, h, r=8)
        x += w
    a.rrect(286, 112, 44, 88, r=8, rot=14)          # leaning book
    x = 430
    for w, h in ((46, 90), (40, 104), (52, 80), (42, 96)):
        a.rrect(x, 196 - h, w, h, r=8)
        x += w
    a.heart(375, 160, 0.7)
    a.star(646, 160, 26)

    # --- floor lamp (right) ---
    a.rrect(623, 420, 22, 440, r=10)
    a.ell(634, 866, 52, 16)
    a.poly([(596, 318), (672, 318), (700, 430), (568, 430)])

    # --- stack of books (bottom left) ---
    a.rrect(46, 880, 150, 36, r=10)
    a.rrect(60, 846, 130, 36, r=10)
    a.rrect(52, 812, 140, 36, r=10)

    # --- open storybook on the floor (bottom right) ---
    a.path("M372,864 Q420,840 462,864 Q504,840 552,864 L552,934 Q504,910 462,934 Q420,910 372,934 Z")
    a.line([(462, 864), (462, 934)], smooth=False)
    a.star(508, 890, 18)
    a.heart(416, 890, 0.5)

    # --- cushion ---
    a.ell(350, 770, 220, 62)

    # --- mouse: tail, ears, body ---
    a.limb([(262, 690), (184, 700), (124, 660), (120, 590), (162, 566)], 20)
    for cx in (238, 462):
        a.circ(cx, 318, 82)
        a.circ(cx, 318, 48)
    a.ell(350, 640, 104, 112)

    # feet (soles toward us)
    a.ell(282, 748, 42, 32, rot=-12)
    a.ell(418, 748, 42, 32, rot=12)

    # --- head ---
    a.ell(350, 420, 132, 114)
    a.eye(288, 428, 19, 24)
    a.eye(412, 428, 19, 24)
    a.cheek(264, 474)
    a.cheek(436, 474)
    a.ell(350, 456, 13, 10)                          # nose
    a.w_mouth(332, 470)

    # --- teddy held in front ---
    a.ell(350, 676, 46, 50)                          # teddy body
    a.ell(318, 722, 20, 16)                          # teddy feet
    a.ell(382, 722, 20, 16)
    a.circ(314, 566, 18)                             # teddy ears
    a.circ(386, 566, 18)
    a.circ(350, 600, 46)                             # teddy head
    a.circ(334, 592, 6)
    a.circ(366, 592, 6)
    a.ell(350, 614, 17, 13)                          # teddy muzzle

    # --- arms hugging the teddy ---
    a.limb([(264, 598), (258, 654), (314, 678)], 40)
    a.limb([(436, 598), (442, 654), (386, 678)], 40)

    return a


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..")
    draw().save(os.path.join(out, "art", "p16.svg"), os.path.join(out, "preview", "p16.png"))
