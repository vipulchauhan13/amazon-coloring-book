"""Page 9: hippo calf brushing teeth on a step stool at the bathroom sink."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from kit import Art


def bubble(a, x, y, r):
    a.circ(x, y, r)
    a.line([(x - r * 0.55, y - r * 0.1), (x - r * 0.4, y - r * 0.5), (x - r * 0.05, y - r * 0.6)])


def draw():
    a = Art()

    # --- floor line and bath mat ---
    a.line([(45, 872), (705, 872)], smooth=False)
    a.ell(290, 884, 190, 26)

    # --- background: mirror above the sink ---
    a.rrect(478, 150, 216, 270, r=50)
    a.rrect(500, 172, 172, 226, r=36)
    a.line([(528, 250), (568, 206)], smooth=False)
    a.line([(540, 290), (600, 224)], smooth=False)

    # --- background: towel on a hook (left) ---
    a.circ(84, 470, 14)
    a.path("M46,484 L46,650 q19,18 38,0 q19,18 38,0 L122,484 Z")
    a.line([(46, 612), (122, 612)], smooth=False)

    # --- sink ---
    a.poly([(548, 690), (624, 690), (640, 872), (532, 872)])           # pedestal
    a.path("M474,600 C480,676 536,700 586,700 C636,700 692,676 698,600 Z")  # basin
    a.rrect(556, 510, 26, 64, r=10)                                    # tap
    a.rrect(556, 504, 66, 24, r=12)
    a.rrect(634, 508, 52, 62, r=10)                                    # cup
    a.rrect(652, 468, 14, 60, r=7, rot=14)                             # spare brush in the cup
    a.rrect(634, 508, 52, 62, r=10)
    a.rrect(462, 566, 244, 36, r=18)                                   # rim

    # --- step stool ---
    a.rrect(196, 760, 30, 112, r=12)
    a.rrect(354, 760, 30, 112, r=12)
    a.rrect(222, 800, 136, 22, r=11)
    a.rrect(170, 734, 240, 34, r=16)

    # --- hippo: ears, legs, body ---
    a.circ(196, 238, 30)
    a.circ(384, 238, 30)
    a.rrect(212, 650, 70, 92, r=22)                                    # legs
    a.rrect(298, 650, 70, 92, r=22)
    a.limb([(214, 528), (170, 582), (172, 640)], 46)                   # left arm
    a.ell(290, 580, 102, 108)                                          # body
    a.ell(290, 606, 58, 64)                                            # tummy
    # toes
    a.raw('<path d="M224,740 a10,13 0 0 1 20,0 M250,740 a10,13 0 0 1 20,0" fill="none"/>')
    a.raw('<path d="M310,740 a10,13 0 0 1 20,0 M336,740 a10,13 0 0 1 20,0" fill="none"/>')

    # --- head and muzzle ---
    a.ell(290, 320, 122, 104)
    a.ell(290, 404, 136, 76)
    a.eye(238, 300, 19, 24)
    a.eye(342, 300, 19, 24)
    a.ell(258, 366, 10, 13)                                            # nostrils
    a.ell(322, 366, 10, 13)
    a.cheek(194, 398)
    a.cheek(386, 398)
    # big smile with two square teeth
    a.raw('<path d="M236,412 q54,44 108,0" fill="none"/>')
    a.rrect(262, 430, 26, 28, r=6)
    a.rrect(292, 430, 26, 28, r=6)

    # --- toothbrush and the arm holding it ---
    a.rrect(322, 432, 58, 26, r=10)                                    # brush head
    a.rrect(368, 436, 96, 18, r=9)                                     # handle
    a.limb([(372, 540), (434, 524), (448, 462)], 46)                   # right arm
    # foam
    a.circ(236, 452, 15)
    a.circ(210, 436, 12)

    # --- floating bubbles ---
    bubble(a, 90, 180, 30)
    bubble(a, 150, 110, 20)
    bubble(a, 430, 130, 24)
    bubble(a, 96, 320, 20)

    return a


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..")
    draw().save(os.path.join(out, "art", "p09.svg"), os.path.join(out, "preview", "p09.png"))
