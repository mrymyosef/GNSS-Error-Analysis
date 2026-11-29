import sys, json
from PIL import Image, ImageDraw
src, me, out, x, y, d = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
base = Image.open(src).convert("RGB"); a = Image.open(me).convert("RGB").resize((d, d), Image.LANCZOS)
S = 4; m = Image.new("L", (d * S, d * S), 0); ImageDraw.Draw(m).ellipse((0, 0, d * S - 1, d * S - 1), fill=255); m = m.resize((d, d), Image.LANCZOS)
base.paste(a, (x, y), m); base.save(out)
