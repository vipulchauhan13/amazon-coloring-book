"""Page 5: piglet choosing apples with a basket at the fruit stall."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from kit import Art


def apple(a, x, y, r=28):
    a.circ(x, y, r)
    a.line([(x, y - r), (x + 4, y - r - 14)], smooth=False)
    a.ell(x + 18, y - r - 10, 13, 8, rot=-25)


def draw():
    a = Art()

    # --- sky ---
    a.cloud(130, 176, 1.0)
    a.sun(292, 148, 38)

    # --- ground ---
    a.path("M50,872 Q375,850 700,872 L700,928 Q375,946 50,928 Z")

    # --- stall: poles, awning ---
    a.rrect(404, 250, 18, 626, r=9)
    a.rrect(668, 250, 18, 626, r=9)
    awn = "M392,168 L698,168 L708,262 "
    w = 326 / 5
    for i in range(5):
        awn += f"q{-w/2:.1f},40 {-w:.1f},0 "
    awn += "Z"
    a.path(awn)
    for i in range(1, 5):
        x_top = 392 + 306 * i / 5
        x_bot = 382 + 326 * i / 5
        a.line([(x_top, 168), (x_bot, 262)], smooth=False)
    a.rrect(380, 146, 330, 26, r=13)

    # --- hanging sign (blank, one heart) ---
    a.line([(512.4, 264), (512.4, 306)], smooth=False)
    a.line([(577.6, 264), (577.6, 306)], smooth=False)
    a.rrect(478, 304, 134, 92, r=16)
    a.heart(545, 352, 0.85)

    # --- stall table with two crates of fruit ---
    a.rrect(390, 640, 310, 34, r=14)
    # crate 1: apples
    apple(a, 458, 562, 27)
    apple(a, 518, 558, 27)
    a.rrect(426, 572, 124, 70, r=10)
    a.line([(426, 607), (550, 607)], smooth=False)
    # crate 2: oranges
    a.circ(594, 566, 25)
    a.circ(648, 562, 25)
    a.rrect(562, 572, 124, 70, r=10)
    a.line([(562, 607), (686, 607)], smooth=False)

    # --- pumpkin under the table ---
    a.ell(552, 822, 78, 54)
    a.ell(552, 822, 38, 54)
    a.rrect(543, 752, 18, 24, r=7)

    # --- piglet: ears, tail, feet, body ---
    a.blob([(206, 386), (146, 336), (112, 362), (146, 424)])
    a.blob([(274, 386), (334, 336), (368, 362), (334, 424)])
    a.line([(330, 742), (370, 728), (388, 752), (370, 772), (350, 754), (362, 738)])   # curly tail
    a.ell(196, 842, 44, 27)
    a.ell(284, 842, 44, 27)
    a.ell(240, 716, 98, 108)                    # body
    a.ell(240, 742, 54, 56)                     # tummy patch

    # --- basket with two apples (left hand) ---
    a.limb([(66, 772), (72, 716), (113, 694), (154, 716), (160, 772)], 14)   # handle
    a.circ(90, 764, 24)
    a.circ(136, 760, 24)
    a.poly([(54, 772), (172, 772), (160, 842), (66, 842)])
    a.line([(60, 804), (166, 804)], smooth=False)
    a.limb([(164, 672), (124, 702)], 44)        # left arm holding the handle

    # --- right arm holding up an apple ---
    apple(a, 362, 566, 29)
    a.limb([(318, 676), (358, 614)], 44)

    # --- head and face ---
    a.ell(240, 472, 134, 114)
    a.eye(172, 456, 19, 24)
    a.eye(308, 456, 19, 24)
    a.cheek(152, 512)
    a.cheek(328, 512)
    a.ell(240, 506, 46, 32)                     # snout
    a.ell(224, 506, 7, 11)
    a.ell(256, 506, 7, 11)
    a.raw('<path d="M222,548 q18,16 36,0" fill="none"/>')

    return a


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..")
    draw().save(os.path.join(out, "art", "p05.svg"), os.path.join(out, "preview", "p05.png"))
