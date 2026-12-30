# Parklane Solitaire - 2D layout sheet (sheet2d.py v1.1, 2026-12-27: spacing of labels)
# Reads src/layout <tag>.json from layout.py v1.1 and draws the 625 Wp vs 710 Wp plans with columns, plus the summary.
import json, math, sys
from PIL import Image, ImageDraw, ImageFont
from shapely.geometry import Polygon, Point, box
from shapely.ops import unary_union
TAG, VER = sys.argv[1], sys.argv[2]
L = json.load(open('src/layout %s.json' % TAG))
ALL = {t: json.load(open('src/layout %s.json' % t)) for t in ('base', 'ovh06', 'base_h3', 'ovh06_h3')}
FLATS = 84
def F(sz, b=False): return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf' % ('-Bold' if b else ''), sz)
NAVY, GREY = (11,31,75), (90,90,90)
W, H = 2400, 1750
im = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(im)
logo = Image.open('../../design-lab/worker/viewer/nrg-logo.png').convert('RGBA'); logo.thumbnail((92, 92))
im.paste(logo, (40, 24), logo)
d.text((150, 26), 'Parklane Solitaire, Vishwamitri Rd - rooftop solar 2D layout %s - 625 Wp vs 710 Wp' % VER, font=F(40, True), fill=NAVY)
ovh, low = L['ovh'], L['low']
d.text((150, 82), 'C-shaped tower, 14 floors, 84 flats · roof from the brochure plan · panels face south at 10° (tables square to the building, 3° off) · '
       'lowest panel edge %.1f m · %s' % (low, ('panels overhang the parapet by up to %.1f m' % ovh) if ovh else 'no overhang'), font=F(21), fill=GREY)
inner = Polygon(L['inner']); roofp = Polygon(L['roof'])
cabs = {k: Polygon(v) for k, v in L['cabins'].items()}
legok = inner.buffer(-0.1, join_style=2).difference(unary_union([c.buffer(0.15, join_style=2) for c in cabs.values()]))

def legs_for(table, pw, pd):
    """one column under each row on rafters 2.5-3 m apart; moved inward so every leg stands inside the parapet"""
    out, bad = [], 0
    by_u = {}
    for vb, cols in table:
        for st, n in cols:
            by_u.setdefault(round(st, 2), []).append((vb, st, n))
    for key, rows in by_u.items():
        st, n = rows[0][1], rows[0][2]
        Lt = n * pw + (n - 1) * 0.02
        nr = 2 if Lt < 5.0 else max(2, math.ceil((Lt - 0.6) / 3.0) + 1)
        us = [st + 0.3 + i * (Lt - 0.6) / (nr - 1) for i in range(nr)]
        for u in us:
            for vb, _, _ in rows:
                best = None
                for du in [0] + [s * k * 0.1 for k in range(1, 12) for s in (1, -1)]:
                    for dv in [0] + [s * k * 0.1 for k in range(1, 9) for s in (1, -1)]:
                        uu, vv = u + du, vb + pd / 2 + dv
                        if not (st + 0.1 <= uu <= st + Lt - 0.1 and vb + 0.15 <= vv <= vb + pd - 0.15): continue
                        if legok.contains(Point(uu, vv)):
                            c = abs(du) + abs(dv)
                            if best is None or c < best[0]: best = (c, uu, vv)
                if best: out.append((best[1], best[2]))
                else: bad += 1
    return out, bad

def plan(kind, X0, Y0, S, title):
    K = L[kind]; pw, pd = K['pw'], K['pd']
    T = lambda p: (X0 + (p[0] + 1.2) * S, Y0 + (36.8 - p[1]) * S)
    d.text((X0, Y0 - 50), title, font=F(30, True), fill=NAVY)
    d.polygon([T(p) for p in L['roof']], fill=(236,238,243))
    for k in L['keep']: d.polygon([T(p) for p in k], fill=(252,232,214))
    d.polygon([T(p) for p in L['inner']], fill=None, outline=(170,170,170))
    rp = [T(p) for p in L['roof']]
    d.line(rp + rp[:1], fill=(35,35,35), width=4)
    # open terraces (plan) - not roof
    for name, pts in (('terrace', [(30.23,-0.13),(34.5,-0.13),(34.5,5.6),(30.23,5.6)]),
                      ('terrace', [(31.17,31.17),(34.3,31.17),(34.3,39.2),(31.17,39.2)])):
        pass
    for k, c in L['cabins'].items():
        q = [T(p) for p in c]; d.polygon(q, fill=(110,110,118), outline=(40,40,40))
        cx = sum(x for x, _ in q) / len(q); cy = sum(y for _, y in q) / len(q)
        d.text((cx, cy), k, font=F(20 if len(k) == 2 and k[0] == 'L' else 24, True), fill='white', anchor='mm')
    nlegs = bad = 0
    for w, ts in K['wings'].items():
        for t in ts:
            for vb, cols in t:
                for st, n in cols:
                    for i in range(n):
                        x = st + i * (pw + 0.02)
                        d.rectangle([T((x, vb + pd)), T((x + pw, vb))], fill=(30,58,160), outline=(150,170,230))
            lg, b = legs_for(t, pw, pd); nlegs += len(lg); bad += b
            for u, v in lg:
                x, y = T((u, v)); d.rectangle([x - 4, y - 4, x + 4, y + 4], fill=(235,120,0))
    # building edge dotted (panels overhang it)
    for a, b in zip(L['roof'], L['roof'][1:] + L['roof'][:1]):
        (x0, y0), (x1, y1) = T(a), T(b); n = int(math.hypot(x1 - x0, y1 - y0) / 12)
        for i in range(0, n, 2):
            d.line([(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n), (x0 + (x1 - x0) * (i + 1) / n, y0 + (y1 - y0) * (i + 1) / n)], fill=(20,20,20), width=3)
    # dimensions
    (ax, ay), (bx, by) = T((0, -0.9)), T((39.6, -0.9))
    ay += 34; d.line([(ax, ay), (bx, ay)], fill=(60,60,60), width=2); d.text(((ax + bx) / 2, ay + 18), '39.6 m', font=F(20), fill=(60,60,60), anchor='mm')
    (cx, cy), (ex, ey) = T((-0.9, 0)), T((-0.9, 33.4))
    cx -= 20; d.line([(cx, cy), (cx, ey)], fill=(60,60,60), width=2)
    d.text((cx - 16, (cy + ey) / 2), '33.4 m', font=F(20), fill=(60,60,60), anchor='mm')
    for w, lbl in (('West wing', (2.9, 13.0)), ('North wing', (17.0, 37.6)), ('East wing', (36.0, 13.0))):
        pass
    # north arrow: true north is 3 deg anti-clockwise from the top of the drawing
    nx, ny = X0 + 41 * S, Y0 - 10; a = math.radians(-3)
    tip = (nx + 60 * math.sin(a), ny - 60 * math.cos(a) + 60)
    d.line([(nx, ny + 70), tip], fill=NAVY, width=4)
    d.polygon([tip, (tip[0] - 10, tip[1] + 22), (tip[0] + 10, tip[1] + 22)], fill=NAVY)
    d.text((tip[0], tip[1] - 16), 'N', font=F(24, True), fill=NAVY, anchor='mm')
    cnt = sum(K['count'].values()); kw = cnt * K['wp']
    yb = Y0 + 40.7 * S
    d.text((X0, yb), '%d panel places x %d Wp = %.2f kWp' % (cnt, K['wp'] * 1000, kw), font=F(28, True), fill=NAVY)
    d.text((X0, yb + 40), 'West wing %d · North wing %d · East wing %d  ·  %d GI columns (all inside the parapet%s)' % (
        K['count']['West wing'], K['count']['North wing'], K['count']['East wing'], nlegs, '' if not bad else '; %d to check' % bad),
        font=F(20), fill=(60,60,60))
    return cnt, bad

S = 26
c625, b1 = plan('625', 110, 190, S, '625 Wp (2382 x 1134 mm)')
c710, b2 = plan('710', 1270, 190, S, '710 Wp (2384 x 1303 mm)')
# summary table
Y = 1355
d.text((60, Y), 'Summary', font=F(30, True), fill=NAVY)
hdr = ['', '625 Wp', '710 Wp']
rows = [
 ('Panel places on the roof (this layout)', '%d = %.1f kWp' % (c625, c625 * .625), '%d = %.1f kWp' % (c710, c710 * .710)),
 ('Option 1 - common 70 kW system', '112 panels = 70.0 kWp' if c625 >= 112 else 'max %.1f kWp' % (c625 * .625),
                                     '99 panels = 70.3 kWp' if c710 >= 99 else 'max %.1f kWp' % (c710 * .710)),
 ('   units a year (kWp x 1450)', '%s' % format(int(70.0 * 1450), ','), '%s' % format(int(70.29 * 1450), ',')),
 ('Option 2 - panels per flat (84 flats)', '%d per flat = %.3f kWp, spare %d' % (c625 // FLATS, c625 // FLATS * .625, c625 - c625 // FLATS * FLATS),
                                           '%d per flat = %.3f kWp, spare %d' % (c710 // FLATS, c710 // FLATS * .710, c710 - c710 // FLATS * FLATS)),
 ('   2 per flat would need 168 places', 'short by %d' % (168 - c625), 'short by %d' % (168 - c710)),
]
cx = [60, 700, 1100]
for i, h in enumerate(hdr): d.text((cx[i], Y + 48), h, font=F(22, True), fill=(30,30,30))
for r, row in enumerate(rows):
    for i, t in enumerate(row): d.text((cx[i], Y + 84 + r * 34), t, font=F(21, i == 0 and not t.startswith('   ')), fill=(40,40,40))
# variants
X2 = 1560
d.text((X2, Y), 'Panel places by structure choice', font=F(26, True), fill=NAVY)
vh = ['', '625 Wp', '710 Wp']; vx = [X2, X2 + 470, X2 + 640]
for i, h in enumerate(vh): d.text((vx[i], Y + 48), h, font=F(21, True), fill=(30,30,30))
vr = [('2.1 m high, no overhang', 'base'), ('2.1 m high, 0.6 m overhang', 'ovh06'),
      ('3.0 m high, no overhang', 'base_h3'), ('3.0 m high, 0.6 m overhang', 'ovh06_h3')]
for r, (lbl, t) in enumerate(vr):
    a, b = sum(ALL[t]['625']['count'].values()), sum(ALL[t]['710']['count'].values())
    bold = t == TAG
    d.text((vx[0], Y + 84 + r * 34), lbl + ('  (drawn)' if bold else ''), font=F(21, bold), fill=(40,40,40))
    d.text((vx[1], Y + 84 + r * 34), '%d (%.1f kW)' % (a, a * .625), font=F(21, bold), fill=(40,40,40))
    d.text((vx[2], Y + 84 + r * 34), '%d (%.1f kW)' % (b, b * .710), font=F(21, bold), fill=(40,40,40))
# legend + notes
Y3 = 1625
lg = [((30,58,160), 'Panels'), ((235,120,0), 'GI column (one under each row)'), ((110,110,118), 'Stair / lift cabin, 15 ft'),
      ((252,232,214), 'Kept free: cabin access + winter shade'), ((236,238,243), 'Roof (dotted line = building edge)')]
x = 60
for col, t in lg:
    d.rectangle([x, Y3, x + 26, Y3 + 26], fill=col, outline=(120,120,120)); d.text((x + 36, Y3 + 2), t, font=F(20), fill=(40,40,40))
    x += 52 + d.textlength(t, font=F(20))
notes = ['Tables 1-2 rows deep (cleaning) with 0.6 m / 1.0 m walkways, so no table shades the one behind it (December 10 am - 2 pm). Rafters 2.5-3 m apart, '
         'one leg under each row, no cross bracing.',
         'Open terraces at the wing ends, the courtyard and the low amenity block are kept free. Sizes from the brochure plan fitted on Google satellite (about ±0.3 m) - to be checked on site.']
for i, t in enumerate(notes): d.text((60, Y3 + 44 + i * 30), t, font=F(19), fill=GREY)
out = 'output/Parklane Solitaire - 2D layout %s.png' % VER
im.save(out); print(out, c625, c710, 'legs to check:', b1, b2)
