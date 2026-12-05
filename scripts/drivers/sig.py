import sys
from PIL import Image, ImageOps
src, dst = sys.argv[1], sys.argv[2]
g = ImageOps.grayscale(Image.open(src))
a = g.point(lambda v: max(0, min(255, int((235 - v) * 255 / 200))))  # dark ink -> opaque
bbox = a.point(lambda v: 255 if v > 40 else 0).getbbox()
a = a.crop((bbox[0]-4, bbox[1]-4, bbox[2]+4, bbox[3]+4))
out = Image.new('RGBA', a.size, (29, 29, 31, 0)); out.putalpha(a)
out.save(dst, optimize=True); print(dst, out.size)
