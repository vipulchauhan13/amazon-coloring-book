"""Page 12: monkey swinging high on a playground swing."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from kit import Art


def draw():
    a = Art()

    # --- ground, bush, ball, grass ---
    a.line([(45, 900), (705, 900)], smooth=False)
    a.bush(196, 900, 0.9)
    a.circ(566, 860, 40)
    a.line([(532, 842), (566, 856), (600, 842)])
    a.grass(338, 900)
    a.grass(452, 900, 0.9)

    # --- clouds ---
    a.cloud(158, 240, 0.6)
    a.cloud(396, 192, 0.7)

    # --- swing ropes, then the frame over their tops ---
    a.line([(215, 110), (275, 600)], smooth=False)
    a.line([(545, 110), (605, 600)], smooth=False)
    a.rrect(58, 110, 28, 790, r=12)
    a.rrect(680, 110, 28, 790, r=12)
    a.rrect(44, 92, 666, 30, r=15)

    # speed lines
    a.raw('<path d="M196,548 q-22,62 0,124 M150,580 q-14,40 0,80" fill="none"/>')

    # --- monkey ---
    # tail
    a.limb([(384, 590), (334, 656), (284, 708), (232, 702), (216, 664), (240, 652)], 22)
    # seat
    a.rrect(262, 596, 356, 26, r=13)
    # legs kicking forward (tops tucked under the body)
    a.limb([(420, 590), (420, 652), (438, 692)], 40)
    a.ell(458, 706, 32, 21, rot=28)
    a.limb([(468, 590), (500, 640), (542, 660)], 40)
    a.ell(564, 668, 32, 21, rot=20)
    # arms holding the ropes (shoulders tucked under the body)
    a.limb([(400, 506), (318, 502), (262, 474)], 36)
    a.limb([(480, 506), (548, 512), (588, 476)], 36)
    # ears
    a.circ(304, 372, 38)
    a.circ(576, 372, 38)
    a.circ(296, 372, 14)
    a.circ(584, 372, 14)
    # body and tummy
    a.ell(440, 528, 80, 86)
    a.ell(440, 540, 46, 52)
    # head
    a.ell(440, 370, 126, 108)
    # hair tuft
    a.blob([(426, 268), (420, 238), (444, 224), (454, 246), (452, 268)])
    # heart-shaped face patch
    a.path("M440,302 C405,270 343,290 348,352 C351,392 385,420 395,430 "
           "C405,456 475,456 485,430 C495,420 529,392 532,352 C537,290 475,270 440,302 Z")
    a.eye(394, 352, 19, 24)
    a.eye(486, 352, 19, 24)
    a.ell(440, 396, 11, 8)
    a.smile(440, 414, 18, 12)

    return a


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..")
    draw().save(os.path.join(out, "art", "p12.svg"), os.path.join(out, "preview", "p12.png"))
