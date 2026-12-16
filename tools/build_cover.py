"""Build the KDP paperback cover PDF: back, spine and front in one file.

Width  = 0.125 + 8.5 + pages * 0.002252 + 8.5 + 0.125 in, height = 11.25 in.
The illustration is drawn here as colour vector art; the title, subtitle and
back-cover text are real typeset text added on top.
Usage: python3 tools/build_cover.py [--draft]
"""
import json, os, sys
import cairosvg, pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Art

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
IN = 72.0
U = 100.0                    # drawing units per inch
BLEED, TRIM_W, TRIM_H = 0.125, 8.5, 11.0
SAFE = 0.375                 # text stays this far inside the trim (rule: at least 0.25)

BOLD = os.path.join(ROOT, "fonts", "Fredoka-700.ttf")
REG = os.path.join(ROOT, "fonts", "Fredoka-500.ttf")
FB, FR = pymupdf.Font(fontfile=BOLD), pymupdf.Font(fontfile=REG)

# palette
INK = "#2B2B3B"
SKY, GRASS, GRASS2 = "#BDE6F6", "#9BD46C", "#86C65A"
SUN, CLOUD = "#FFD84D", "#FFFFFF"
FUR, PINK, CHEEK = "#FFF6EC", "#FFB3C7", "#FF9BAA"
APRON, ELE, ELE_IN = "#FF8A7A", "#B9C6EE", "#F6B8CE"
DUCK, BEAK = "#FFD84D", "#FF9A3C"
WRAP, FROST, CHERRY = "#7FD1C7", "#FF9EC4", "#E94B5A"
TITLE1, TITLE2, NAVY = "#F2623A", "#2E6FD9", "#1F2A5C"


def rgb(h):
    return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))


def eye(a, x, y):
    a.ell(x, y, 19, 24, fill=INK)
    a.raw(f'<circle cx="{x - 6}" cy="{y - 8}" r="7" fill="white" stroke="none"/>')


def cupcake(a, x, y):
    """Bottom centre at (x, y)."""
    a.poly([(x - 42, y - 58), (x + 42, y - 58), (x + 30, y), (x - 30, y)], fill=WRAP)
    a.line([(x - 14, y - 54), (x - 10, y - 4)], smooth=False)
    a.line([(x + 14, y - 54), (x + 10, y - 4)], smooth=False)
    a.blob([(x - 54, y - 66), (x - 42, y - 100), (x - 10, y - 110), (x, y - 136), (x + 24, y - 110),
            (x + 44, y - 98), (x + 54, y - 66), (x, y - 52)], fill=FROST)
    a.circ(x, y - 140, 15, fill=CHERRY)


def bunny(a):
    for cx, rot in ((262, -18), (488, 18)):
        a.ell(cx, 205, 40, 108, rot=rot, fill=FUR)
        a.ell(cx + (3 if rot < 0 else -3), 212, 17, 72, rot=rot, fill=PINK)
    a.ell(326, 694, 48, 27, fill=FUR)
    a.ell(424, 694, 48, 27, fill=FUR)
    a.ell(375, 585, 102, 110, fill=FUR)
    a.path("M322,492 L428,492 L456,640 Q375,700 294,640 Z", fill=APRON)
    a.heart(375, 572, 0.95, fill="#FFFFFF")
    a.ell(375, 372, 138, 116, fill=FUR)
    a.circ(318, 196, 50, fill="#FFFFFF")
    a.circ(432, 196, 50, fill="#FFFFFF")
    a.circ(375, 172, 62, fill="#FFFFFF")
    a.rrect(300, 232, 150, 46, r=16, fill="#FFFFFF")
    eye(a, 314, 384)
    eye(a, 436, 384)
    a.cheek(288, 432)
    a.e[-1] = a.e[-1].replace('fill="white"', f'fill="{CHEEK}"')
    a.cheek(462, 432)
    a.e[-1] = a.e[-1].replace('fill="white"', f'fill="{CHEEK}"')
    a.blob([(360, 408), (390, 408), (375, 424)], fill=PINK)
    a.w_mouth(357, 434)
    cupcake(a, 212, 560)
    a.limb([(296, 548), (240, 566)], 46, fill=FUR)
    a.limb([(456, 546), (512, 500)], 46, fill=FUR)


def elephant(a):
    a.blob([(262, 300), (190, 268), (118, 310), (96, 400), (128, 486), (200, 520), (266, 486)], fill=ELE)
    a.blob([(488, 300), (560, 268), (632, 310), (654, 400), (622, 486), (550, 520), (484, 486)], fill=ELE)
    a.blob([(250, 336), (182, 326), (144, 400), (182, 472), (248, 462)], fill=ELE_IN)
    a.blob([(500, 336), (568, 326), (606, 400), (568, 472), (502, 462)], fill=ELE_IN)
    for x in (316, 434):
        a.ell(x, 700, 52, 32, fill=ELE)
        a.raw(f'<path d="M{x - 30},716 a12,14 0 0 1 24,0 M{x + 6},716 a12,14 0 0 1 24,0" fill="none"/>')
    a.ell(375, 600, 120, 108, fill=ELE)
    a.limb([(268, 566), (256, 626)], 50, fill=ELE)
    a.limb([(482, 566), (494, 626)], 50, fill=ELE)
    a.ell(375, 398, 134, 118, fill=ELE)
    a.line([(375, 282), (373, 246)], smooth=False)
    a.line([(358, 284), (344, 254)], smooth=False)
    a.line([(392, 284), (406, 254)], smooth=False)
    eye(a, 298, 388)
    eye(a, 452, 388)
    for x in (280, 470):
        a.ell(x, 442, 20, 12, fill=CHEEK)
    a.limb([(375, 428), (377, 486), (366, 530), (330, 556), (290, 550)], 56, fill=ELE)
    a.raw('<path d="M357,470 q19,11 38,0 M356,510 q18,12 36,2" fill="none"/>')
    a.raw('<path d="M420,462 q20,20 40,2" fill="none"/>')


def duck(a):
    a.ell(-48, -40, 14, 24, rot=-40, fill=DUCK)
    a.ell(0, -26, 54, 28, fill=DUCK)
    a.raw('<path d="M-26,-30 q20,24 40,0" fill="none"/>')
    a.blob([(52, -80), (88, -70), (54, -58)], fill=BEAK)
    a.circ(28, -72, 30, fill=DUCK)
    a.circ(36, -78, 6, fill=INK)


def bubble(a, x, y, r):
    a.circ(x, y, r, fill="#EAF8FF")
    a.line([(x - r * 0.55, y - r * 0.1), (x - r * 0.4, y - r * 0.5), (x - r * 0.05, y - r * 0.6)])


def group(a, tx, ty, s, fn):
    a.raw(f'<g transform="translate({tx:.1f} {ty:.1f}) scale({s})">')
    fn(a)
    a.raw("</g>")


def cover_svg(spine_in, previews):
    W = (BLEED * 2 + TRIM_W * 2 + spine_in) * U
    H = (BLEED * 2 + TRIM_H) * U
    FX = (BLEED + TRIM_W + spine_in) * U      # left edge of the front cover
    BX = BLEED * U                            # left trim edge of the back cover
    a = Art(sw=8)
    # full-wrap background
    a.raw(f'<rect x="0" y="0" width="{W:.1f}" height="{H:.1f}" fill="{SKY}" stroke="none"/>')
    a.raw(f'<path d="M0,{H - 150:.1f} C{W * 0.2:.1f},{H - 215:.1f} {W * 0.38:.1f},{H - 120:.1f} {FX:.1f},{H - 170:.1f} '
          f'C{FX + 250:.1f},{H - 250:.1f} {FX + 600:.1f},{H - 250:.1f} {W:.1f},{H - 190:.1f} L{W:.1f},{H + 20:.1f} L0,{H + 20:.1f} Z" '
          f'fill="{GRASS}" stroke="none"/>')

    # ---------------- front cover ----------------
    f = lambda x: FX + x
    # title panel (cloud-like card)
    a.rrect(f(55), 66, 740, 366, r=70, fill=CLOUD)
    # sun peeking from the corner and small clouds
    a.sun(f(742), 545, r=42)
    a.e[-1] = a.e[-1].replace('fill="white"', f'fill="{SUN}"')
    # flowers in the grass
    for x, y, col in ((70, 985, "#FF9EC4"), (800, 965, "#FFD84D")):
        a.flower(f(x), y, r=15, stem=70, fill=col, centre="#FFB347", leaf=GRASS2)
    # characters
    group(a, f(215) - 375 * 0.8, 968 - 722 * 0.8, 0.8, bunny)
    group(a, f(592) - 375 * 0.8, 975 - 732 * 0.8, 0.8, elephant)
    a.raw(f'<g transform="translate({f(408):.1f} 1040)">')
    duck(a)
    a.raw("</g>")
    for x, y, r in ((560, 545, 26), (626, 470, 18), (498, 480, 15)):
        bubble(a, f(x), y, r)
    a.heart(f(60), 640, 0.8, fill="#FF8A7A")
    a.heart(f(402), 470, 0.6, fill="#FF8A7A")

    # ---------------- back cover ----------------
    b = lambda x: BX + x
    a.rrect(b(70), 95, 710, 470, r=50, fill=CLOUD)                 # text card
    # two sample pages, tilted
    for (key, cx, rot) in zip(previews, (205, 462), (-6, 5)):
        w, h = 232, 309.3
        a.raw(f'<g transform="rotate({rot} {b(cx):.1f} 752)">')
        a.rrect(b(cx) - w / 2 - 14, 752 - h / 2 - 14, w + 28, h + 28, r=14, fill="#FFFFFF")
        inner = open(os.path.join(ROOT, "art", f"{key}.svg")).read()
        inner = inner[inner.index("<g stroke"):inner.rindex("</svg>")]
        a.raw(f'<g transform="translate({b(cx) - w / 2:.1f} {752 - h / 2:.1f}) scale({w / 750:.4f})">{inner}</g>')
        a.raw("</g>")

    body = "\n".join(a.e)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.1f} {H:.1f}" '
            f'width="{W / U * IN:.2f}pt" height="{H / U * IN:.2f}pt">\n'
            f'<g stroke="{INK}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round">\n{body}\n</g>\n</svg>\n'), W, H, FX, BX


def text_centre(page, text, cx, y, size, bold=True, color=NAVY):
    font, name, path = (FB, "fb", BOLD) if bold else (FR, "fr", REG)
    w = font.text_length(text, size)
    page.insert_text((cx - w / 2, y), text, fontname=name, fontfile=path, fontsize=size, color=rgb(color))
    return pymupdf.Rect(cx - w / 2, y - size, cx + w / 2, y + size * 0.3)


def build(draft=False):
    cfg = json.load(open(os.path.join(ROOT, "book.json")))
    pages = 4 + 2 * len(cfg["pages"])
    spine = pages * 0.002252
    svg, W, H, FX, BX = cover_svg(spine, cfg.get("back_previews", cfg["pages"][:2]))
    os.makedirs(os.path.join(ROOT, "output"), exist_ok=True)
    open(os.path.join(ROOT, "art", "cover.svg"), "w").write(svg)
    doc = pymupdf.open("pdf", cairosvg.svg2pdf(bytestring=svg.encode()))
    page = doc[0]
    k = IN / U
    boxes = []

    # front: title and subtitle (typeset)
    fx = (FX + 425) * k
    y = 182 * k
    for line, col in zip(cfg["title_lines"], (TITLE1, TITLE2)):
        boxes.append(text_centre(page, line, fx, y, 76, color=col))
        y += 78
    y -= 28
    for line in cfg["subtitle_lines"]:
        boxes.append(text_centre(page, line, fx, y, 23, bold=False))
        y += 29

    if cfg.get("author"):
        boxes.append(text_centre(page, cfg["author"], (FX + 610) * k, 1066 * k, 20))

    # back: blurb (typeset)
    bx = (BX + 425) * k
    y = 165 * k
    boxes.append(text_centre(page, "20 big, cheerful pages to color!", bx, y, 27, color=TITLE1))
    y += 36
    for line in ("Bake with Bunny, splash with Elephant and meet",
                 "a whole crew of baby animals having busy, happy days."):
        boxes.append(text_centre(page, line, bx, y, 15.5, bold=False))
        y += 22
    y += 14
    for line in ("Cute scenes: baking, gardening, bath time,",
                 "the library, the market and the playground",
                 "Bold lines and big, simple shapes for little hands",
                 "One picture per sheet, with a blank back",
                 "Large 8.5 x 11 inch pages"):
        boxes.append(text_centre(page, line, bx, y, 15.5, bold=False))
        y += 22 if line.endswith(",") else 30
    boxes.append(text_centre(page, "For ages 3-8", bx, y + 6, 20, color=TITLE2))

    # checks: size, text safe zone, spine and barcode corner clear of text
    exp_w = (BLEED * 2 + TRIM_W * 2 + spine) * IN
    assert abs(page.rect.width - exp_w) < 0.5 and abs(page.rect.height - 11.25 * IN) < 0.5, page.rect
    back = pymupdf.Rect((BLEED + SAFE) * IN, (BLEED + SAFE) * IN, (BLEED + TRIM_W - SAFE) * IN, (BLEED + TRIM_H - SAFE) * IN)
    front = pymupdf.Rect(back.x0 + (TRIM_W + spine) * IN, back.y0, back.x1 + (TRIM_W + spine) * IN, back.y1)
    barcode = pymupdf.Rect((BLEED + TRIM_W - 2.6) * IN, (BLEED + TRIM_H - 1.9) * IN, (BLEED + TRIM_W) * IN, (BLEED + TRIM_H) * IN)
    for r in boxes:
        assert back.contains(r) or front.contains(r), f"text outside the safe zone: {r}"
        assert not r.intersects(barcode), "text in the barcode corner"

    out = os.path.join(ROOT, "output", "cover-DRAFT.pdf" if draft else "cover.pdf")
    doc.set_metadata({"title": cfg["title"], "author": cfg.get("author") or "", "producer": "", "creator": "", "creationDate": "", "modDate": ""})
    doc.del_xml_metadata()
    doc.save(out, garbage=4, deflate=True)
    print(out, f"{page.rect.width / IN:.3f} x {page.rect.height / IN:.3f} in, {pages} pages, spine {spine:.3f} in")
    return out


if __name__ == "__main__":
    build(draft="--draft" in sys.argv)
