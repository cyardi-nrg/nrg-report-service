# Parklane Solitaire - roof outline (outline.py v1.2, 2026-12-27)
# v1.2: outline taken from the brochure typical floor plan (scaled from the flat sizes: flat 101 = 44 ft wide,
#       4.7 px/ft = 15.4 px/m), turned so plan-right = north (key-plan arrow), laid on the owner's satellite
#       (29.5 px/m, building ~3 deg off north). Open terraces (122 + 122 + 285 sq ft) are not roof.
#       Cabins = the three stair + lift cores of the plan, 15 ft high (owner).
import math
from PIL import Image, ImageDraw, ImageFont
SAT = 'src/site/Parklane - satellite (owner).png'
OUT = 'output/Parklane Solitaire - roof outline v1.2.png'
PPM = 15.4                                   # plan px per metre
K, ANG, OX, OY = 1.916, 3.0, 330, 80         # plan -> satellite fit (checked by overlay)
CROP = (55, 30, 610, 660)
W0, H0 = CROP[2] - CROP[0], CROP[3] - CROP[1]
w1, h1 = H0 * K, W0 * K                      # after rotate(90) + scale
t = math.radians(ANG); c, s = math.cos(t), math.sin(t)
w2, h2 = w1 * c + h1 * s, w1 * s + h1 * c    # after rotate(-ANG, expand)
def S(p):                                    # plan px -> satellite px
    x, y = p[0] - CROP[0], p[1] - CROP[1]
    x1, y1 = K * y, K * (W0 - x)
    dx, dy = x1 - w1 / 2, y1 - h1 / 2
    return (OX + w2 / 2 + dx * c - dy * s, OY + h2 / 2 + dx * s + dy * c)
def M(p): return ((p[1] - 40) / PPM, (p[0] - 63) / PPM)   # plan px -> metres (east, north) from the SW corner

# roof outline in plan px (clockwise on the plan), from the brochure plan lines
ROOF = [(65,40),(512,40),(512,128),(580,128),(580,527),(552,527),(552,650),(63,650),(63,545),(150,545),(150,532),
        (270,532),(270,525),(345,525),(345,532),(460,532),(460,137),(115,137),(115,125),(65,125)]
TERR = {'Terrace 122 sq ft x2 (open)': [(512,40),(578,40),(578,128),(512,128)],
        'Terrace 285 sq ft (open)': [(552,527),(600,527),(600,650),(552,650)]}
CAB = {'Stair + lifts (west wing)': [(248,40),(330,40),(330,137),(248,137)],
       'Lift room W1': [(185,40),(222,40),(222,72),(185,72)], 'Lift room W2': [(352,40),(390,40),(390,72),(352,72)],
       'Stair + lifts (north wing)': [(458,300),(585,300),(585,377),(458,377)],
       'Stair + lifts (east wing)': [(268,525),(345,525),(345,650),(268,650)]}
def area(pts):
    q = [M(p) for p in pts]
    return abs(sum(x1*y2 - x2*y1 for (x1,y1),(x2,y2) in zip(q, q[1:] + q[:1]))) / 2
def F(sz, b=True): return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf' % ('-Bold' if b else ''), sz)

im = Image.open(SAT).convert('RGB')
im = Image.blend(im, Image.new('RGB', im.size, (255,255,255)), 0.25).convert('RGBA')
ov = Image.new('RGBA', im.size, (0,0,0,0)); d = ImageDraw.Draw(ov)
R = [S(p) for p in ROOF]
d.polygon(R, fill=(255,214,0,80)); d.line(R + R[:1], fill=(255,190,0,255), width=6)
for k, pts in TERR.items():
    q = [S(p) for p in pts]; d.polygon(q, fill=(60,170,60,70)); d.line(q + q[:1], fill=(40,140,40,255), width=3)
for k, pts in CAB.items():
    q = [S(p) for p in pts]; d.polygon(q, fill=(230,0,0,70)); d.line(q + q[:1], fill=(220,0,0,255), width=5)
im = Image.alpha_composite(im, ov); d = ImageDraw.Draw(im)
def lab(xy, txt, sz=26, col=(20,20,20)):
    d.text(xy, txt, font=F(sz), fill=col, stroke_width=4, stroke_fill=(255,255,255), anchor='mm')
def mid(pts):
    q = [S(p) for p in pts]; return (sum(x for x, _ in q) / len(q), sum(y for _, y in q) / len(q))
lab(mid(CAB['Stair + lifts (west wing)']), 'C1', 30, (200,0,0))
lab(mid(CAB['Stair + lifts (north wing)']), 'C2', 30, (200,0,0))
lab(mid(CAB['Stair + lifts (east wing)']), 'C3', 30, (200,0,0))
lab(S((545,84)), 'Terrace', 20, (30,110,30)); lab(S((576,588)), 'Terrace', 20, (30,110,30))
lab(mid(CAB['Lift room W1']), 'L', 22, (200,0,0)); lab(mid(CAB['Lift room W2']), 'L', 22, (200,0,0))
# wing labels + depths (metres from the plan)
lab(S((420,88)), 'West wing', 26); lab(S((400,88)), '(flats 105/106)', 20, (70,70,70))
lab(S((85,82)), '6.3 m', 24, (0,0,0))
lab((740,240), 'North wing (103/104)', 26); lab((740,330), '7.8 m deep', 24, (0,0,0))
lab(S((420,590)), 'East wing', 26); lab(S((400,590)), '(flats 101/102)', 20, (70,70,70)); lab(S((85,598)), '7.7 m', 24, (0,0,0))
lab(S((300,300)), 'Courtyard / garden (not roof)', 28, (0,70,160))
lab(S((150,300)), 'Low amenity block + drive way (not counted)', 22, (80,80,80))
# overall dimensions
def dim(a, b, off, txt):
    (x0,y0),(x1,y1) = S(a), S(b); L = math.hypot(x1-x0, y1-y0); nx, ny = -(y1-y0)/L*off, (x1-x0)/L*off
    d.line([(x0+nx,y0+ny),(x1+nx,y1+ny)], fill=(0,0,0), width=3)
    for x, y in ((x0,y0),(x1,y1)): d.line([(x+nx*0.7,y+ny*0.7),(x+nx*1.3,y+ny*1.3)], fill=(0,0,0), width=3)
    lab(((x0+x1)/2+nx*1.6, (y0+y1)/2+ny*1.6), txt, 28)
dim((63,650),(63,40), -45, '%.1f m' % ((650-40)/PPM))                    # south end, E-W
dim((65,40),(580,40), -45, '%.1f m' % ((580-65)/PPM))                    # west side, N-S
dim((580,128),(580,527), -45, '%.1f m' % ((527-128)/PPM))                # north side (to terraces)
# north arrow + title
d.polygon([(1800,60),(1770,150),(1830,150)], fill=(0,0,0)); lab((1800,185), 'N', 32)
roof, cab, terr = area(ROOF), sum(area(v) for v in CAB.values()), sum(area(v) for v in TERR.values())
T0 = 1290
d.rectangle((20, T0, 1320, T0+182), fill=(255,255,255))
d.text((40, T0+12), 'Parklane Solitaire - roof outline v1.2 (from the brochure plan)', font=F(36), fill=(11,31,75))
d.text((40, T0+64), 'Yellow: roof %.0f m²  ·  red: stair + lift cabins 15 ft (%.0f m²), L = lift room  ·  green: open terraces' % (roof, cab), font=F(24, False), fill=(40,40,40))
d.text((40, T0+104), 'Plan scaled from the flat sizes (flat 101 = 44 ft), laid on the satellite. Top = north.', font=F(24, False), fill=(40,40,40))
d.text((40, T0+144), 'NRG Technologists · roof left for panels before walkways: about %.0f m²' % (roof - cab), font=F(24, False), fill=(90,90,90))
im.convert('RGB').save(OUT)
print('roof %.0f m2, cabins %.0f m2, terraces %.0f m2, net %.0f m2' % (roof, cab, terr, roof - cab))
for k, v in CAB.items():
    q = [M(p) for p in v]; print(k, 'E-W %.1f x N-S %.1f m' % (max(a for a, _ in q) - min(a for a, _ in q), max(b for _, b in q) - min(b for _, b in q)))
