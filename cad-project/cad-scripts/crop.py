import sys
from PIL import Image, ImageDraw
from config import FIELD
Image.MAX_IMAGE_PIXELS = None
page, x0, y0, x1, y1 = sys.argv[1], *map(float, sys.argv[2:6])
out = sys.argv[6]
im = Image.open(str(FIELD / f'hi-{page}.png')).convert('RGB')
s = im.size[0] / 2000.0
c = im.crop((int(x0*s), int(y0*s), int(x1*s), int(y1*s)))
d = ImageDraw.Draw(c)
step = 25
import math
gx = math.ceil(x0/step)*step
while gx < x1:
    X = (gx-x0)*s
    d.line([(X,0),(X,c.size[1])], fill=(0,170,255) if gx%50==0 else (170,220,255), width=1)
    if gx % 50 == 0:
        d.text((X+2, 2), str(int(gx)), fill=(0,0,255))
    gx += step
gy = math.ceil(y0/step)*step
while gy < y1:
    Y = (gy-y0)*s
    d.line([(0,Y),(c.size[0],Y)], fill=(0,170,255) if gy%50==0 else (170,220,255), width=1)
    if gy % 50 == 0:
        d.text((2, Y+2), str(int(gy)), fill=(0,0,255))
    gy += step
c.save(out)
print(c.size)
