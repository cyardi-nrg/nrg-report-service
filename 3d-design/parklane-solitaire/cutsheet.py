# Parklane Solitaire - sheet: MAX tiling minus cabins + cabin shade (cutsheet.py v1.1, 2026-12-27: real cabin shadows incl. east / west wedges) - reads src/retile3m v1.2.json (retile.py v1.1)
import json, math
from PIL import Image, ImageDraw, ImageFont
L = json.load(open('src/retile3m v1.2.json')); MX = json.load(open('src/tile v1.1.json')); VER = 'v1.1'; FLATS = 84
def F(sz, b=False): return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf' % ('-Bold' if b else ''), sz)
NAVY, GREY = (11,31,75), (90,90,90)
W, H = 2400, 1600
im = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(im, 'RGBA')
logo = Image.open('../../design-lab/worker/viewer/nrg-logo.png').convert('RGBA'); logo.thumbnail((92, 92)); im.paste(logo, (40, 24), logo)
d.text((150, 26), 'Parklane Solitaire - step 2 %s - full tiling, minus cabins and cabin shade (structure 3 m)' % VER, font=F(40, True), fill=NAVY)
d.text((150, 82), 'Lowest panel edge 3.0 m · 15 ft cabins shade up to 1.9 m north, 1.1 m west (10 am) and 1.3 m east (2 pm) on 21 Dec · no panels on the cabins · '
       'portrait only, 10° tilt · walkways not taken out yet', font=F(21), fill=GREY)
def dashed(pts, T, col, w=3):
    for a, b in zip(pts, pts[1:] + pts[:1]):
        (x0, y0), (x1, y1) = T(a), T(b); n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 10))
        for i in range(0, n, 2):
            d.line([(x0 + (x1-x0)*i/n, y0 + (y1-y0)*i/n), (x0 + (x1-x0)*(i+1)/n, y0 + (y1-y0)*(i+1)/n)], fill=col, width=w)
def plan(key, X0, Y0, S, title):
    K = L[key]; T = lambda p: (X0 + (p[0] + 0.5) * S, Y0 + (35.6 - p[1]) * S)
    d.text((X0, Y0 - 52), title, font=F(30, True), fill=NAVY)
    rp = [T(p) for p in L['roof']]; d.polygon(rp, fill=(236,238,243)); d.line(rp + rp[:1], fill=(35,35,35), width=4)
    for z in L['shade']: d.polygon([T(p) for p in z], fill=(255,170,90,110), outline=(230,120,30))
    for k, c in L['cabins'].items(): d.polygon([T(p) for p in c], fill=(110,110,118))
    for z, r in K['wings'].items():
        for v, cols in r['rows']:
            for st, n in cols:
                for i in range(n):
                    x = st + i * (r['pw'] + 0.02)
                    d.rectangle([T((x, v + r['pd'])), T((x + r['pw'], v))], fill=(30,58,160,225), outline=(150,170,230))
    for k, c in L['cabins'].items():
        q = [T(p) for p in c]
        d.text((sum(x for x, _ in q) / len(q), sum(y for _, y in q) / len(q)), k, font=F(22, True), fill='white', anchor='mm')
    (ax, ay), (bx, _) = T((0, 0)), T((39.6, 0)); ay += 40
    d.line([(ax, ay), (bx, ay)], fill=(60,60,60), width=2); d.text(((ax + bx) / 2, ay + 18), '39.6 m', font=F(20), fill=(60,60,60), anchor='mm')
    (cx, cy), (_, ey) = T((0, 0)), T((0, 33.4)); cx -= 30
    d.line([(cx, cy), (cx, ey)], fill=(60,60,60), width=2); d.text((cx - 10, (cy + ey) / 2), '33.4 m', font=F(20), fill=(60,60,60), anchor='rm')
    nx, ny = X0 + 41.5 * S, Y0 + 10; tip = (nx - 3, ny)
    d.line([(nx, ny + 70), tip], fill=NAVY, width=4); d.polygon([tip, (tip[0]-10, tip[1]+22), (tip[0]+10, tip[1]+22)], fill=NAVY)
    d.text((tip[0], tip[1] - 16), 'N', font=F(24, True), fill=NAVY, anchor='mm')
    wp = K['wp']; n = K['total']; yb = Y0 + 38.7 * S
    d.text((X0, yb), '%d panels x %d Wp = %.1f kWp' % (n, wp * 1000, n * wp), font=F(30, True), fill=NAVY)
    w = K['wings']
    d.text((X0, yb + 44), 'West wing %d · North wing %d · East wing %d · all portrait' % (
        w['West wing']['n'], w['North wing']['n'], w['East wing']['n']), font=F(20), fill=(60,60,60))
S = 26
plan('roof_625', 120, 200, S, '625 Wp (2382 x 1134 mm)'); plan('roof_710', 1280, 200, S, '710 Wp (2384 x 1303 mm)')
Y = 1290; d.text((60, Y), 'Summary (84 flats)', font=F(30, True), fill=NAVY)
cx = [60, 820, 1350]
for i, h in enumerate(['', '625 Wp', '710 Wp']): d.text((cx[i], Y + 48), h, font=F(22, True), fill=(30,30,30))
a, b = L['roof_625'], L['roof_710']; ma, mb = MX['roof_625'], MX['roof_710']
def pf(n, wp): k = n // FLATS; return '%d per flat = %.2f kWp per flat, spare %d' % (k, k * wp, n - k * FLATS)
rows = [('Step 1: whole roof tiled end to end', '%d panels = %.1f kWp' % (ma['total'], ma['total'] * .625), '%d panels = %.1f kWp' % (mb['total'], mb['total'] * .710)),
        ('Step 2: minus cabins + cabin shade (3 m)', '%d panels = %.1f kWp' % (a['total'], a['total'] * .625), '%d panels = %.1f kWp' % (b['total'], b['total'] * .710)),
        ('Units a year (kWp x 1450)', format(int(a['total'] * .625 * 1450), ','), format(int(b['total'] * .710 * 1450), ',')),
        ('Panels per flat', pf(a['total'], .625), pf(b['total'], .710))]
for r, row in enumerate(rows):
    for i, t in enumerate(row): d.text((cx[i], Y + 84 + r * 34), t, font=F(21, i == 0), fill=(40,40,40))
lg = [((30,58,160), 'Panels'), ((110,110,118), 'Stair / lift cabin, 15 ft (no panels)'), ((255,205,160), 'Cabin shade on the panels - kept free'), ((236,238,243), 'Roof')]
x = 60
for col, t in lg:
    d.rectangle([x, 1510, x + 26, 1536], fill=col, outline=(120,120,120)); d.text((x + 36, 1512), t, font=F(20), fill=(40,40,40)); x += 60 + d.textlength(t, font=F(20))
d.text((60, 1555), 'Next step: walkways for cleaning and leg positions. Rows can still slide to fit; open flat terraces at the wing ends left out. Sizes ±0.3 m.',
       font=F(19), fill=GREY)
im.save('output/Parklane Solitaire - step 2 no cabin shade %s.png' % VER); print('ok')
