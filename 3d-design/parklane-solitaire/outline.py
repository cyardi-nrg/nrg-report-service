# Parklane Solitaire - roof outline trace on the owner's satellite screenshot (outline.py v1.0, 2026-12-27)
import math
from PIL import Image, ImageDraw, ImageFont
SRC = 'src/site/Parklane - satellite (owner).png'
OUT = 'output/Parklane Solitaire - roof outline v1.0.png'
PX = 29.5                      # px per metre (5 m scale bar = 147 px)
TH = math.radians(4.6)         # building turned 4.6 deg clockwise from the screen's up
O = (352, 1100)                # SW outer corner of the west wing (image px)
eu = (math.cos(TH), math.sin(TH)); ev = (math.sin(TH), -math.cos(TH))
def P(u, v): return (O[0] + PX*(u*eu[0] + v*ev[0]), O[1] + PX*(u*eu[1] + v*ev[1]))
def poly(pts): return [P(*p) for p in pts]

im = Image.open(SRC).convert('RGB')
W, H = im.size
im = Image.blend(im, Image.new('RGB', im.size, (255, 255, 255)), 0.25)
ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
def F(s, b=True):
    try: return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf' % ('-Bold' if b else ''), s)
    except Exception: return ImageFont.load_default()

# main C-shaped roof (best reading of the white roof slabs)
C = [(0,0),(7.2,0),(7.2,26),(12.5,26),(12.5,23.5),(32.4,23.5),(32.4,0),(36.8,0),(36.8,32),(32.2,32),(32.2,34.8),(5.4,34.5),(5.4,29.2),(0,29.2)]
d.polygon(poly(C), fill=(255, 214, 0, 70))
d.line(poly(C + [C[0]]), fill=(255, 200, 0, 255), width=7)
# uncertain strip east of the east wing (lower roofs / balconies?)
E = [(36.8,1.5),(41.0,1.5),(41.0,30.5),(36.8,30.5)]
for a, b in zip(poly(E), poly(E[1:] + E[:1])):
    n = int(math.dist(a, b) // 24)
    for i in range(0, n, 2):
        p = (a[0] + (b[0]-a[0])*i/n, a[1] + (b[1]-a[1])*i/n); q = (a[0] + (b[0]-a[0])*(i+1)/n, a[1] + (b[1]-a[1])*(i+1)/n)
        d.line([p, q], fill=(255, 120, 0, 255), width=5)
# courtyard and the band south of it
d.polygon(poly([(7.2,18),(32.4,18),(32.4,23.5),(12.5,23.5),(12.5,26),(7.2,26)]), fill=(0, 90, 200, 60))
d.polygon(poly([(7.2,11.6),(32.4,11.6),(32.4,18),(7.2,18)]), fill=(120, 120, 120, 70))
# possible staircase / lift cabins (image px boxes)
cab = {'C1': (510,340,615,420), 'C2': (925,160,1075,440), 'C3': (1200,300,1380,425), 'C4': (470,650,580,810),
       'C5': (1350,670,1480,830), 'T?': (460,920,540,1010)}
for k, (x0, y0, x1, y1) in cab.items():
    d.rectangle((x0, y0, x1, y1), outline=(230, 0, 0, 255), width=6)
    d.text((x0 + 6, y0 + 4), k, font=F(34), fill=(230, 0, 0, 255), stroke_width=3, stroke_fill=(255, 255, 255, 255))
im = Image.alpha_composite(im.convert('RGBA'), ov); d = ImageDraw.Draw(im)

def lab(xy, s, size=30, col=(20, 20, 20)):
    d.text(xy, s, font=F(size), fill=col, stroke_width=4, stroke_fill=(255, 255, 255), anchor='mm')
lab(P(3.6, 14), 'West wing', 30); lab(P(3.6, 12), '~7 m wide', 26, (60, 60, 60))
lab(P(20, 30.5), 'North wing  ~11 m deep', 32)
lab(P(34.6, 10), 'East', 28); lab(P(34.6, 8.6), 'wing', 28); lab(P(34.6, 7), '~4.5 m', 24, (60, 60, 60))
lab(P(39, 16), '?', 60, (255, 110, 0))
lab(P(20, 21), 'Open courtyard (not roof)', 30, (0, 60, 160))
lab(P(20, 14.8), 'Grey band: lower roof or paving? (not counted)', 26, (70, 70, 70))
lab(P(20, 6), 'Open ground - the C opens to the south', 30, (110, 70, 20))
# dimensions
def dim(a, b, off, s):
    (x0, y0), (x1, y1) = P(*a), P(*b); dx, dy = x1-x0, y1-y0; L = math.hypot(dx, dy); nx, ny = -dy/L*off, dx/L*off
    d.line([(x0+nx, y0+ny), (x1+nx, y1+ny)], fill=(0, 0, 0), width=4)
    for x, y in ((x0, y0), (x1, y1)): d.line([(x+nx*0.6, y+ny*0.6), (x+nx*1.4, y+ny*1.4)], fill=(0, 0, 0), width=4)
    lab(((x0+x1)/2 + nx*1.9, (y0+y1)/2 + ny*1.9), s, 30)
dim((0, 0), (36.8, 0), 45, '~37 m (~41 m with the ? strip)')
dim((0, 0), (0, 29.2), -40, '~29 m')
dim((36.8, 0), (36.8, 32), 175, '~32 m')
# north arrow and title
nx0, ny0 = 1780, 160
d.polygon([(nx0, ny0-90), (nx0-30, ny0), (nx0+30, ny0)], fill=(0, 0, 0)); lab((nx0, ny0+40), 'N (Google up)', 26)
T0 = 1290
d.rectangle((20, T0, 1180, T0 + 182), fill=(255, 255, 255))
d.text((40, T0 + 12), 'Parklane Solitaire - roof outline v1.0 (for checking)', font=F(40), fill=(11, 31, 75))
d.text((40, T0 + 70), 'Yellow: roof as I read it  ·  dashed orange: not sure  ·  red: possible cabins (15 ft)', font=F(26, False), fill=(40, 40, 40))
d.text((40, T0 + 110), 'Scale from the 5 m bar: 29.5 px = 1 m. Building turned ~4.6° from north.', font=F(26, False), fill=(40, 40, 40))
d.text((40, T0 + 148), 'NRG Technologists · preliminary trace, sizes ±1 m', font=F(24, False), fill=(90, 90, 90))
im.convert('RGB').save(OUT)
print('saved', OUT)
