# Parklane Solitaire - roof outline trace on the owner's satellite screenshot (outline.py v1.1, 2026-12-27)
# v1.1: west wing traced step by step (it is not one width); cabins drawn square to the building (turned ~3 deg),
#       top of the screenshot = north (owner).
import math
from PIL import Image, ImageDraw, ImageFont
SRC = 'src/site/Parklane - satellite (owner).png'
OUT = 'output/Parklane Solitaire - roof outline v1.1.png'
PX = 29.5                      # px per metre (5 m scale bar = 147 px)
TH = math.radians(3.0)         # building turned ~3 deg clockwise from north
eu = (math.cos(TH), math.sin(TH)); ev = (math.sin(TH), -math.cos(TH))
def F(s, b=True):
    return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf' % ('-Bold' if b else ''), s)

# roof (image px), traced along the white slab edges, clockwise from the NW corner of the west wing
ROOF = [(420,245),(567,245),(567,345),(590,345),(590,122),(915,128),(925,155),(1380,150),(1385,245),(1495,250),
        (1465,1168),(1335,1165),(1362,410),(1075,405),(1075,440),(925,440),(925,392),(780,392),(780,358),(615,355),
        (615,430),(567,430),(580,810),(548,812),(548,925),(535,925),(535,1010),(505,1010),(505,1100),(355,1100),
        (380,850),(395,680),(400,515),(414,505)]
# strip east of the east wing: purple grid (solar water heaters?) + white blocks - roof, but not sure
EAST = [(1497,280),(1595,282),(1600,850),(1548,852),(1545,1160),(1466,1165)]
# cabins: centre (px), size across x along (m)
CAB = {'C1': ((562,386), 3.5, 2.8), 'C2': ((1000,300), 5.0, 9.4), 'C3?': ((1292,358), 6.0, 3.9),
       'C4': ((487,738), 6.2, 4.6), 'C5': ((1402,760), 3.8, 4.6), 'C6?': ((1540,770), 3.9, 5.2),
       'C7?': ((487,868), 3.6, 3.8), 'T': ((500,968), 2.3, 2.8)}
def rect(c, w, h):
    pts = []
    for su, sv in ((-1,-1),(1,-1),(1,1),(-1,1)):
        u, v = su*w/2*PX, sv*h/2*PX
        pts.append((c[0] + u*eu[0] + v*ev[0], c[1] + u*eu[1] + v*ev[1]))
    return pts
def area(p): return abs(sum(x1*y2 - x2*y1 for (x1,y1),(x2,y2) in zip(p, p[1:] + p[:1]))) / 2 / PX**2

im = Image.open(SRC).convert('RGB')
im = Image.blend(im, Image.new('RGB', im.size, (255,255,255)), 0.25)
ov = Image.new('RGBA', im.size, (0,0,0,0)); d = ImageDraw.Draw(ov)
d.polygon(ROOF, fill=(255,214,0,75)); d.line(ROOF + ROOF[:1], fill=(255,195,0,255), width=6)
d.polygon(EAST, fill=(255,140,0,45))
def dashed(pts, col, w=5, seg=22):
    for a, b in zip(pts, pts[1:] + pts[:1]):
        n = max(2, int(math.dist(a, b) // seg))
        for i in range(0, n, 2):
            d.line([(a[0]+(b[0]-a[0])*i/n, a[1]+(b[1]-a[1])*i/n), (a[0]+(b[0]-a[0])*(i+1)/n, a[1]+(b[1]-a[1])*(i+1)/n)], fill=col, width=w)
dashed(EAST, (255,110,0,255))
for k, (c, w, h) in CAB.items():
    r = rect(c, w, h)
    if k.endswith('?'): dashed(r, (230,0,0,255), 5, 14)
    else: d.polygon(r, fill=(230,0,0,55), outline=(230,0,0,255), width=6)
im = Image.alpha_composite(im.convert('RGBA'), ov); d = ImageDraw.Draw(im)
def lab(xy, s, size=28, col=(20,20,20), anchor='mm'):
    d.text(xy, s, font=F(size), fill=col, stroke_width=4, stroke_fill=(255,255,255), anchor=anchor)
for k, (c, w, h) in CAB.items(): lab(c, k, 28, (200,0,0))
# west wing widths, step by step (across the wing, px / 29.5)
for y, x0, x1 in ((300,420,567),(600,399,578),(870,383,548),(1055,360,505)):
    d.line([(x0, y), (x1, y)], fill=(0,0,0), width=3)
    for x in (x0, x1): d.line([(x, y-10), (x, y+10)], fill=(0,0,0), width=3)
for y, s in ((300,'5.0 m'),(600,'6.1 m'),(870,'5.6 m'),(1055,'4.9 m')):
    lab((300, y), s, 30, (0,0,0))
lab((250, 250), 'West wing widths', 24, (60,60,60))
lab((250, 1140), 'Striped band west of the wing =', 22, (90,90,90)); lab((250, 1168), "the wall (satellite lean), not roof", 22, (90,90,90))
lab((1420, 205), 'East wing ~4 m', 26); lab((1650, 600), 'grid = solar', 22, (200,90,0)); lab((1650, 626), 'water heaters?', 22, (200,90,0))
lab((1000, 520), 'Open courtyard (not roof)', 30, (0,60,160))
lab((960, 700), 'Grey band: lower level (not counted)', 26, (70,70,70))
lab((960, 960), 'Open ground - the C opens to the south', 28, (110,70,20))
lab((760, 260), 'North wing ~9 m deep', 26); lab((1220, 255), '~8.5 m', 26)
# overall dimensions
d.line([(355,1135),(1600,1200)], fill=(0,0,0), width=3); lab((980, 1190), '~37 m to the east wing edge  (~42 m with the orange strip)', 26)
d.line([(1700,250),(1680,1168)], fill=(0,0,0), width=3); lab((1745, 880), '~31 m', 28)
d.line([(330,245),(305,1100)], fill=(0,0,0), width=3); lab((255, 760), '~29 m', 28)
# north arrow, title
nx0, ny0 = 1800, 150
d.polygon([(nx0, ny0-90), (nx0-30, ny0), (nx0+30, ny0)], fill=(0,0,0)); lab((nx0, ny0+38), 'N', 32)
T0 = 1290
d.rectangle((20, T0, 1180, T0+182), fill=(255,255,255))
d.text((40, T0+12), 'Parklane Solitaire - roof outline v1.1 (for checking)', font=F(40), fill=(11,31,75))
d.text((40, T0+70), 'Yellow: roof · orange dashed: roof?  · red: cabins 15 ft (dashed = not sure) · T: tank', font=F(26, False), fill=(40,40,40))
d.text((40, T0+110), 'Scale 29.5 px = 1 m (5 m bar). Top = north. Building turned ~3° from north.', font=F(26, False), fill=(40,40,40))
d.text((40, T0+148), 'NRG Technologists · preliminary trace, sizes ±0.5 m', font=F(24, False), fill=(90,90,90))
im.convert('RGB').save(OUT)
cab = sum(w*h for k, (c, w, h) in CAB.items() if not k.endswith('?'))
print('roof %.0f m2, east strip %.0f m2, firm cabins+tank %.0f m2' % (area(ROOF), area(EAST), cab))
