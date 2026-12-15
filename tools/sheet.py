"""Contact sheet of page previews for checking. Usage: python3 tools/sheet.py out.png p15 p16 ..."""
import os, sys
from PIL import Image
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
out, keys = sys.argv[1], sys.argv[2:]
ims = [Image.open(os.path.join(ROOT, "preview", k + ".png")).convert("RGB").resize((600, 800)) for k in keys]
cols = 3
rows = (len(ims) + cols - 1) // cols
sheet = Image.new("RGB", (cols * 610 + 10, rows * 810 + 10), (150, 150, 150))
for i, im in enumerate(ims):
    sheet.paste(im, (10 + (i % cols) * 610, 10 + (i // cols) * 810))
sheet.save(out)
