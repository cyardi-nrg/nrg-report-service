# Parklane Solitaire - step 3 sheet: walkways + straight panel columns (walksheet.py v1.1, 2026-12-27: real cabin shadows incl. east / west wedges)
# Reads src/walk v1.1.json (walk.py v1.0) and the step 1 / step 2 totals for the summary.
import json, math, sys
from PIL import Image, ImageDraw, ImageFont
OPT = sys.argv[1] if len(sys.argv) > 1 else 'one'          # 'one' = one grid per wing, 'split' = north wing 2 grids
L = json.load(open('src/walk v1.1.json')); MX = json.load(open('src/tile v1.1.json')); S2 = json.load(open('src/retile3m v1.2.json'))
VER = 'v1.1'; FLATS = 84
def F(sz, b=False): return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf' % ('-Bold' if b else ''), sz)
NAVY, GREY = (11,31,75), (90,90,90)
W, H = 2400, 1660
im = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(im, 'RGBA')
logo = Image.open('../../design-lab/worker/viewer/nrg-logo.png').convert('RGBA'); logo.thumbnail((92, 92)); im.paste(logo, (40, 24), logo)
d.text((150, 26), 'Parklane Solitaire - step 3 %s - walkways for cleaning, panel columns in straight lines' % VER, font=F(40, True), fill=NAVY)
d.text((150, 82), 'Structure 3 m high · no panels on the cabins or in their shade (north, east and west, 21 Dec 10 am - 2 pm) · tables 1-2 rows deep, walkway 0.6 m / 1.0 m behind '
       '(no table shades the next) · portrait only, 10° tilt', font=F(21), fill=GREY)
def plan(key, X0, Y0, S, title):
    K = L[key]; pw, pd = K['pw'], K['pd']; T = lambda p: (X0 + (p[0] + 0.5) * S, Y0 + (35.6 - p[1]) * S)
    d.text((X0, Y0 - 52), title, font=F(30, True), fill=NAVY)
    rp = [T(p) for p in L['roof']]; d.polygon(rp, fill=(236,238,243)); d.line(rp + rp[:1], fill=(35,35,35), width=4)
    ip = [T(p) for p in L['inner']]; d.line(ip + ip[:1], fill=(160,160,160), width=1)
    for z in L['shade']: d.polygon([T(p) for p in z], fill=(255,170,90,90), outline=(230,120,30))
    for k, c in L['cabins'].items():
        q = [T(p) for p in c]; d.polygon(q, fill=(110,110,118))
        d.text((sum(x for x, _ in q) / len(q), sum(y for _, y in q) / len(q)), k, font=F(22, True), fill='white', anchor='mm')
    for z, b in K['blocks'].items():
        for t in b['tables']:
            for v, us in t:
                for u in us: d.rectangle([T((u, v + pd)), T((u + pw, v))], fill=(30,58,160,235), outline=(150,170,230))
    for u, v in K['legs']:
        x, y = T((u, v)); d.rectangle([x - 4, y - 4, x + 4, y + 4], fill=(235,120,0))
    (ax, ay), (bx, _) = T((0, 0)), T((39.6, 0)); ay += 40
    d.line([(ax, ay), (bx, ay)], fill=(60,60,60), width=2); d.text(((ax + bx) / 2, ay + 18), '39.6 m', font=F(20), fill=(60,60,60), anchor='mm')
    (cx, cy), (_, ey) = T((0, 0)), T((0, 33.4)); cx -= 30
    d.line([(cx, cy), (cx, ey)], fill=(60,60,60), width=2); d.text((cx - 10, (cy + ey) / 2), '33.4 m', font=F(20), fill=(60,60,60), anchor='rm')
    nx, ny = X0 + 41.5 * S, Y0 + 10; tip = (nx - 3, ny)
    d.line([(nx, ny + 70), tip], fill=NAVY, width=4); d.polygon([tip, (tip[0]-10, tip[1]+22), (tip[0]+10, tip[1]+22)], fill=NAVY)
    d.text((tip[0], tip[1] - 16), 'N', font=F(24, True), fill=NAVY, anchor='mm')
    n = K['total']; wp = K['wp']; yb = Y0 + 38.7 * S
    d.text((X0, yb), '%d panels x %d Wp = %.1f kWp' % (n, wp * 1000, n * wp), font=F(30, True), fill=NAVY)
    parts = ' · '.join('%s %d' % (z, b['n']) for z, b in K['blocks'].items())
    d.text((X0, yb + 44), parts + ' · %d GI columns%s' % (len(K['legs']), ', all inside the parapet' if not K['bad_legs'] else ', %d to check' % len(K['bad_legs'])),
           font=F(19), fill=(60,60,60))
    return n
S = 26
a = plan('625_' + OPT, 120, 200, S, '625 Wp (2382 x 1134 mm)'); b = plan('710_' + OPT, 1280, 200, S, '710 Wp (2384 x 1303 mm)')
Y = 1290; d.text((60, Y), 'Summary (84 flats)', font=F(30, True), fill=NAVY)
cx = [60, 820, 1350]
for i, h in enumerate(['', '625 Wp', '710 Wp']): d.text((cx[i], Y + 48), h, font=F(22, True), fill=(30,30,30))
def pk(n, wp): return '%d panels = %.1f kWp' % (n, n * wp)
def pf(n, wp): k = n // FLATS; return '%d per flat = %.2f kWp per flat, spare %d' % (k, k * wp, n - k * FLATS)
alt = 'split' if OPT == 'one' else 'one'
rows = [('Step 1: whole roof tiled end to end', pk(MX['roof_625']['total'], .625), pk(MX['roof_710']['total'], .710)),
        ('Step 2: minus cabins + their shade (3 m)', pk(S2['roof_625']['total'], .625), pk(S2['roof_710']['total'], .710)),
        ('Step 3: plus walkways, straight columns', pk(a, .625), pk(b, .710)),
        ('   north wing with its own grid each side of C2' if alt == 'split' else '   one grid for the whole north wing',
         pk(L['625_' + alt]['total'], .625), pk(L['710_' + alt]['total'], .710)),
        ('Option 1: common 70 kW', '112 panels = 70.0 kWp' if a >= 112 else 'max %.1f kWp' % (a * .625), '99 panels = 70.3 kWp' if b >= 99 else 'max %.1f kWp' % (b * .710)),
        ('Option 2: panels per flat (step 3)', pf(a, .625), pf(b, .710))]
for r, row in enumerate(rows):
    for i, t in enumerate(row): d.text((cx[i], Y + 84 + r * 32), t, font=F(20, i == 0 and not t.startswith('   ')), fill=(40,40,40))
lg = [((30,58,160), 'Panels'), ((235,120,0), 'GI column (one under each row)'), ((110,110,118), 'Stair / lift cabin, 15 ft'),
      ((255,205,160), 'Cabin shade - kept free'), ((236,238,243), 'Roof (thin line = inside of parapet)')]
x = 60
for col, t in lg:
    d.rectangle([x, 1575, x + 26, 1601], fill=col, outline=(120,120,120)); d.text((x + 36, 1577), t, font=F(20), fill=(40,40,40)); x += 60 + d.textlength(t, font=F(20))
d.text((60, 1618), 'Rafters 2.5-3 m apart, no cross bracing. Panels run to the outer parapet line; legs stay inside. Open flat terraces at the wing ends left out. Sizes ±0.3 m.',
       font=F(19), fill=GREY)
im.save('output/Parklane Solitaire - step 3 walkways %s.png' % VER); print('ok', a, b)
