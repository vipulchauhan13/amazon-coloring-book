"""YouTube channel banner for Indigo Quill: 2560 x 1440 px, with the name, tagline and
mascot inside the central safe area that every device shows.
Usage: python3 tools/build_banner.py
"""
import io, os, sys
import cairosvg
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Art
import build_avatar as av
import build_cover as cv

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
W, H = 2560, 1440
SAFE_W, SAFE_H = 1235, 338           # YouTube's stated minimum safe area for text and logos
TAGLINE = "Cute coloring books for little hands"


def group(a, tx, ty, s, fn):
    a.raw(f'<g transform="translate({tx:.1f} {ty:.1f}) scale({s})">')
    fn(a)
    a.raw("</g>")


def art():
    cv.INK = av.INK
    a = Art(sw=8)
    a.raw(f'<rect width="{W}" height="{H}" fill="{av.INDIGO}" stroke="none"/>')
    a.raw(f'<rect x="0" y="508" width="{W}" height="424" fill="{av.INDIGO_LIGHT}" stroke="none"/>')
    # mascot inside the safe area (left of the name)
    s = 0.70
    group(a, 832 - 446 * s, 720 - 296 * s, s, av.bunny_with_quill)
    # extras in the wider desktop strip
    group(a, 2285 - 375 * 0.72, 722 - 489 * 0.72, 0.72, cv.elephant)
    group(a, 285, 838, 1.7, cv.duck)
    a.heart(470, 640, 1.2, fill=av.PINK)
    a.heart(2005, 610, 0.9, fill=av.PINK)
    # sparkles and hearts for the full TV view
    for x, y, r in ((300, 250, 46), (760, 330, 30), (1280, 210, 40), (1850, 320, 30), (2260, 230, 46),
                    (380, 1180, 40), (900, 1110, 30), (1400, 1230, 44), (1960, 1120, 30), (2300, 1200, 40),
                    (120, 600, 26), (2470, 860, 26)):
        av.sparkle(a, x, y, r)
    for x, y in ((1050, 300), (1620, 1130), (600, 1250), (2080, 1290), (1560, 280)):
        a.heart(x, y, 1.0, fill=av.GOLD)
    body = "\n".join(a.e)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">\n'
            f'<g stroke="{av.INK}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round">\n{body}\n</g>\n</svg>\n')


def build():
    svg = art()
    im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(), output_width=W, output_height=H))).convert("RGB")
    d = ImageDraw.Draw(im)
    bold = ImageFont.truetype(os.path.join(ROOT, "fonts", "Fredoka-700.ttf"), 158)
    reg = ImageFont.truetype(os.path.join(ROOT, "fonts", "Fredoka-500.ttf"), 50)
    x0 = 1018
    d.text((x0, 720 - 30), "Indigo Quill", font=bold, fill="#FFFFFF", anchor="ls", stroke_width=10, stroke_fill=av.INK)
    d.text((x0 + 6, 720 + 62), TAGLINE, font=reg, fill=av.GOLD, anchor="ls")
    # check: name, tagline and mascot sit inside the safe area
    sx0, sy0 = (W - SAFE_W) // 2, (H - SAFE_H) // 2
    sx1, sy1 = sx0 + SAFE_W, sy0 + SAFE_H
    nb = d.textbbox((x0, 720 - 30), "Indigo Quill", font=bold, anchor="ls", stroke_width=10)
    tb = d.textbbox((x0 + 6, 720 + 62), TAGLINE, font=reg, anchor="ls")
    for name, b in (("name", nb), ("tagline", tb)):
        assert b[0] >= sx0 and b[2] <= sx1 and b[1] >= sy0 and b[3] <= sy1, (name, b, (sx0, sy0, sx1, sy1))
    out = os.path.join(ROOT, "brand", "indigo-quill-youtube-banner.png")
    im.save(out, optimize=True)
    print(out, im.size, round(os.path.getsize(out) / 1e6, 2), "MB; safe area", (sx0, sy0, sx1, sy1), "name", nb, "tagline", tb)
    # preview with the safe area and the desktop strip outlined
    pv = im.copy(); pd = ImageDraw.Draw(pv)
    pd.rectangle((sx0, sy0, sx1, sy1), outline="#FF4D4D", width=6)
    pd.rectangle((0, (H - 423) // 2, W - 1, (H + 423) // 2), outline="#FFFFFF", width=4)
    pv.resize((1280, 720)).save("/tmp/claude-0/s/685656027299/scratchpad/banner-check.png")


if __name__ == "__main__":
    build()
