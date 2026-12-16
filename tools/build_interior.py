"""Build the KDP interior PDF: 8.5 x 11 in, no bleed, black and white.

Layout: 1 title, 2 copyright, 3 "belongs to", 4 blank, then every drawing
on a right-hand page with a blank page behind it. Artwork stays vector.
Usage: python3 tools/build_interior.py [--draft]
"""
import io, json, os, sys
import cairosvg, pymupdf
from PIL import Image

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
IN = 72.0
PW, PH = 8.5 * IN, 11 * IN
MARGIN = 0.5 * IN            # nothing closer than this to any page edge
BORDER_W = 1.5               # pt, thin black border
PAD = 0.2 * IN               # white gap between border and artwork
CW, CH = 750, 1000           # art canvas units

BOLD = os.path.join(ROOT, "fonts", "Fredoka-700.ttf")
REG = os.path.join(ROOT, "fonts", "Fredoka-500.ttf")
FB, FR = pymupdf.Font(fontfile=BOLD), pymupdf.Font(fontfile=REG)


def centred(page, text, y, size, bold=True, x0=MARGIN, x1=PW - MARGIN):
    font, name, path = (FB, "fb", BOLD) if bold else (FR, "fr", REG)
    w = font.text_length(text, size)
    assert w <= x1 - x0, f"text too wide for the page: {text!r}"
    page.insert_text(((x0 + x1) / 2 - w / 2, y), text, fontname=name, fontfile=path, fontsize=size, color=(0, 0, 0))


def wrap(text, size, width, font):
    lines, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if font.text_length(t, size) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = word
    lines.append(cur)
    return lines


def ink_bbox(svg_bytes):
    """Bounding box of the drawing in canvas units."""
    png = cairosvg.svg2png(bytestring=svg_bytes, output_width=CW)
    im = Image.open(io.BytesIO(png)).convert("L").point(lambda v: 255 if v < 200 else 0)
    return im.getbbox()


def place_art(page, key, scale=None, box=None):
    """Place a drawing as vector art, its ink centred in box (default: inside the border)."""
    svg = open(os.path.join(ROOT, "art", f"{key}.svg"), "rb").read()
    src = pymupdf.open("pdf", cairosvg.svg2pdf(bytestring=svg))
    if box is None:
        box = pymupdf.Rect(MARGIN + BORDER_W + PAD, MARGIN + BORDER_W + PAD,
                           PW - MARGIN - BORDER_W - PAD, PH - MARGIN - BORDER_W - PAD)
    if scale is None:
        scale = min(box.width / CW, box.height / CH)
    x0, y0, x1, y1 = ink_bbox(svg)
    assert (x1 - x0) * scale <= box.width + 0.5 and (y1 - y0) * scale <= box.height + 0.5, f"{key} too big"
    ox = (box.x0 + box.x1) / 2 - (x0 + x1) / 2 * scale
    oy = (box.y0 + box.y1) / 2 - (y0 + y1) / 2 * scale
    page.show_pdf_page(pymupdf.Rect(ox, oy, ox + CW * scale, oy + CH * scale), src, 0)
    return scale


def border(page):
    h = BORDER_W / 2
    r = pymupdf.Rect(MARGIN + h, MARGIN + h, PW - MARGIN - h, PH - MARGIN - h)
    page.draw_rect(r, color=(0, 0, 0), width=BORDER_W)


def build(draft=False):
    cfg = json.load(open(os.path.join(ROOT, "book.json")))
    author = cfg["author"]
    if not author:
        if not draft:
            sys.exit("book.json has no author name yet. Use --draft for a review copy.")
        author = "[PEN NAME]"
    doc = pymupdf.open()
    new = lambda: doc.new_page(width=PW, height=PH)

    # 1 title page
    p = new()
    y = 2.3 * IN
    for line in cfg["title_lines"]:
        centred(p, line, y, 62)
        y += 70
    for line in cfg["subtitle_lines"]:
        centred(p, line, y, 22, bold=False)
        y += 30
    place_art(p, cfg["pages"][0], scale=0.36,
              box=pymupdf.Rect(MARGIN, y + 10, PW - MARGIN, PH - MARGIN - 0.9 * IN))
    centred(p, author, PH - MARGIN - 0.35 * IN, 20, bold=False)

    # 2 copyright page
    p = new()
    y = PH - MARGIN - 1.6 * IN
    for text in (cfg["title"], f"© {cfg['year']} {author}", "All rights reserved.",
                 "No part of this book may be copied or shared",
                 "without written permission from the publisher."):
        centred(p, text, y, 12, bold=False)
        y += 20

    # 3 belongs-to page
    p = new()
    centred(p, "This book belongs to", 4.6 * IN, 40)
    ly = 6.1 * IN
    p.draw_line((1.75 * IN, ly), (PW - 1.75 * IN, ly), color=(0, 0, 0), width=2.2)

    # 4 blank
    new()

    # drawings: right-hand (odd) pages, blank behind each
    scales = set()
    for key in cfg["pages"]:
        p = new()
        assert doc.page_count % 2 == 1
        border(p)
        scales.add(round(place_art(p, key), 5))
        new()
    assert len(scales) == 1, "every drawing must be placed at the same scale"
    assert doc.page_count % 2 == 0 and doc.page_count >= 24

    out = os.path.join(ROOT, "output", "interior-DRAFT.pdf" if draft else "interior.pdf")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    doc.set_metadata({"title": cfg["title"], "author": author if not draft else "", "producer": "", "creator": "", "creationDate": "", "modDate": ""})
    doc.del_xml_metadata()
    doc.save(out, garbage=4, deflate=True)
    print(out, doc.page_count, "pages, art scale", scales, "pt per unit")
    return out


if __name__ == "__main__":
    build(draft="--draft" in sys.argv)
