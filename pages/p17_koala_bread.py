"""Page 17: koala joey carrying a baguette and a shopping bag at the bread stall."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from kit import Art


def draw():
    a = Art()

    a.sun(596, 140, 34)

    a.cloud(130, 170, 0.9)

    with a.g(ty=60):

        # --- ground ---
        a.line([(46, 800), (704, 800)], smooth=False)

        with a.g(tx=-12):
            # --- bread stall (right) ---
            a.rrect(456, 280, 20, 300, r=10)                 # posts
            a.rrect(674, 280, 20, 300, r=10)
            a.rrect(452, 610, 246, 190, r=12)                # counter front
            a.heart(575, 705, 1.1)
            # goods on the counter
            a.circ(606, 548, 22)
            a.circ(668, 550, 22)
            a.circ(638, 530, 24)
            a.poly([(580, 548), (696, 548), (684, 590), (592, 590)])     # basket
            a.ell(520, 558, 50, 30)                          # round loaf
            a.line([(498, 546), (508, 566)], smooth=False)
            a.line([(518, 542), (528, 564)], smooth=False)
            a.line([(538, 544), (546, 562)], smooth=False)
            a.rrect(436, 584, 278, 36, r=16)                 # counter top
            # awning
            aw = "M440,196 L440,268 " + "".join("q27,34 54,0 " for _ in range(5)) + "L710,196 Z"
            a.path(aw)
            for i in range(1, 5):
                a.line([(440 + 54 * i, 200), (440 + 54 * i, 268)], smooth=False)
            a.rrect(430, 176, 290, 26, r=13)

        # --- flower (left) ---
        a.flower(88, 690, r=16, stem=110)

        with a.g(tx=24):
            # --- koala: ears, feet, body ---
            for cx in (168, 412):
                a.circ(cx, 330, 66)
                a.circ(cx, 334, 36)
            a.ell(246, 782, 46, 26)
            a.ell(340, 790, 46, 26)
            a.ell(290, 640, 98, 118)

            # shopping bag in the left hand
            a.ell(160, 650, 26, 34)                          # handle loop
            a.circ(140, 676, 22)                             # apples peeking out
            a.circ(182, 674, 22)
            a.poly([(108, 686), (212, 686), (202, 790), (118, 790)])
            a.star(160, 738, 24)
            a.limb([(214, 580), (176, 620), (166, 652)], 42)

            # --- head ---
            a.ell(290, 410, 132, 114)
            a.eye(226, 404, 19, 24)
            a.eye(354, 404, 19, 24)
            a.cheek(212, 456)
            a.cheek(368, 456)
            a.ell(290, 428, 25, 34)                          # big koala nose (outline only)
            a.smile(290, 476, 16, 9)

            # --- baguette hugged in the right arm ---
            with a.g(rot=24, cx=400, cy=600):
                a.rrect(376, 470, 48, 260, r=24)
                for y in (512, 562, 700):
                    a.line([(388, y + 10), (412, y - 10)], smooth=False)
            a.limb([(362, 596), (400, 654)], 42)

    return a


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..")
    draw().save(os.path.join(out, "art", "p17.svg"), os.path.join(out, "preview", "p17.png"))
