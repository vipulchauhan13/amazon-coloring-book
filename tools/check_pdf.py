"""Check the built PDFs against the KDP rules in brief.md.
Usage: python3 tools/check_pdf.py [--draft]
"""
import json, os, sys
import pymupdf
from PIL import Image
import io

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
IN = 72.0


def ink_margin_in(page, dpi=100):
    """Smallest distance (inches) from any non-white pixel to a page edge, or None if blank."""
    pm = page.get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY)
    im = Image.frombytes("L", (pm.width, pm.height), pm.samples).point(lambda v: 255 if v < 250 else 0)
    bb = im.getbbox()
    if not bb:
        return None
    return min(bb[0], bb[1], pm.width - bb[2], pm.height - bb[3]) / dpi


def main(draft):
    sfx = "-DRAFT" if draft else ""
    cfg = json.load(open(os.path.join(ROOT, "book.json")))
    ok = True

    def check(cond, msg):
        nonlocal ok
        ok &= bool(cond)
        print(("PASS  " if cond else "FAIL  ") + msg)

    d = pymupdf.open(os.path.join(ROOT, "output", f"interior{sfx}.pdf"))
    n = d.page_count
    check(n % 2 == 0 and n >= 24, f"interior page count {n} is even and at least 24")
    check(n == 4 + 2 * len(cfg["pages"]), f"page count matches 4 front pages + {len(cfg['pages'])} drawings with blank backs")
    check(all(abs(p.rect.width - 8.5 * IN) < 0.01 and abs(p.rect.height - 11 * IN) < 0.01 for p in d), "every page is 8.5 x 11 in")
    margins = [ink_margin_in(p) for p in d]
    worst = min(m for m in margins if m is not None)
    check(worst >= 0.5 - 0.011, f"nothing closer than 0.5 in to a page edge (smallest margin {worst:.3f} in)")
    blanks = [i + 1 for i, m in enumerate(margins) if m is None]
    check(blanks == [4] + list(range(6, n + 1, 2)), f"blank pages are page 4 and the back of every drawing ({len(blanks)} blank)")
    check(all(margins[i] is not None for i in range(4, n, 2)), "every drawing is on a right-hand (odd) page")
    borders = set()
    for i in range(4, n, 2):
        for dr in d[i].get_drawings():
            r = dr["rect"]
            if r.width > 7 * IN and r.height > 9.5 * IN and dr.get("fill") is None:
                borders.add((round(r.x0, 2), round(r.y0, 2), round(r.x1, 2), round(r.y1, 2), dr["width"]))
    check(len(borders) == 1, f"identical border on every drawing page: {borders}")
    check(sum(len(p.get_images()) for p in d) == 0, "interior holds no raster images (all vector, so no DPI limit)")
    fonts = {f[3]: f[1] for p in d for f in p.get_fonts()}
    check(fonts and all(ext != "n/a" for ext in fonts.values()), f"fonts embedded: {sorted(fonts)}")
    colours = set()
    for p in d:
        for dr in p.get_drawings():
            for key in ("color", "fill"):
                c = dr.get(key)
                if c is not None:
                    colours.add(tuple(round(v, 3) for v in c))
    check(colours <= {(0, 0, 0), (1, 1, 1)}, f"interior artwork uses only pure black and pure white: {colours}")

    c = pymupdf.open(os.path.join(ROOT, "output", f"cover{sfx}.pdf"))
    w_exp = 0.125 + 8.5 + n * 0.002252 + 8.5 + 0.125
    r = c[0].rect
    check(c.page_count == 1 and abs(r.width / IN - w_exp) < 0.005 and abs(r.height / IN - 11.25) < 0.005,
          f"cover is {r.width / IN:.3f} x {r.height / IN:.3f} in (formula gives {w_exp:.3f} x 11.250)")
    spine0, spine1 = (0.125 + 8.5) * IN, (0.125 + 8.5 + n * 0.002252) * IN
    safe = 0.25 * IN
    bad = []
    for b in c[0].get_text("blocks"):
        x0, y0, x1, y1 = b[:4]
        on_back = x1 <= spine0 - safe and x0 >= 0.125 * IN + safe
        on_front = x0 >= spine1 + safe and x1 <= r.width - 0.125 * IN - safe
        if not ((on_back or on_front) and y0 >= 0.125 * IN + safe and y1 <= r.height - 0.125 * IN - safe):
            bad.append(b[4].strip())
        if on_back and x1 > spine0 - 2.5 * IN and y1 > r.height - 2.0 * IN:
            bad.append("barcode corner: " + b[4].strip())
    check(not bad, f"cover text is 0.25 in or more inside the trim, off the spine and out of the barcode corner {bad or ''}")
    cf = {f[3]: f[1] for f in c[0].get_fonts()}
    check(cf and all(ext != "n/a" for ext in cf.values()), f"cover fonts embedded: {sorted(cf)}")
    print("ALL CHECKS PASSED" if ok else "SOME CHECKS FAILED")
    return ok


if __name__ == "__main__":
    sys.exit(0 if main("--draft" in sys.argv) else 1)
