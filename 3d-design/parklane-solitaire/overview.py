# Parklane Solitaire - 3D overview sheets (overview.py v1.0, 2026-12-27): all 7 stills of one option on one sheet.
#   <venv>/bin/python overview.py   -> output/"Parklane Solitaire - 3D v1.0 - <kind> Wp - overview.png" for 625 and 710
import glob, os, json
from PIL import Image, ImageDraw, ImageFont
V = 'v1.0'; here = os.path.dirname(os.path.abspath(__file__))
L = json.load(open(os.path.join(here, 'src/walk v1.2.json')))
F = lambda s, b=False: ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-' + ('Bold' if b else 'Regular') + '.ttf', s)
for kind in ('625', '710'):
    P = 'Parklane Solitaire - 3D %s - %s Wp' % (V, kind)
    files = sorted(glob.glob(os.path.join(here, 'output', 'stills', P + ' - *.png'))); assert len(files) == 7, files
    K = L[kind + '_one']; n = K['total']; kwp = n * K['wp']
    tw, th, gap, m, head, cap = 800, 450, 24, 40, 150, 46
    W = m * 2 + tw * 3 + gap * 2; H = head + 3 * (th + cap + gap) + 50
    sheet = Image.new('RGB', (W, H), '#f4f6f9'); d = ImageDraw.Draw(sheet)
    d.rectangle([0, 0, W, head - 20], fill='#0f2a5c')
    logo = Image.open(os.path.join(here, '../../design-lab/worker/viewer/nrg-logo.png')).convert('RGBA'); logo.thumbnail((200, 90))
    tile = Image.new('RGB', (logo.width + 24, logo.height + 16), 'white'); tile.paste(logo, (12, 8), logo)
    sheet.paste(tile, (m, (head - 20 - tile.height) // 2)); x0 = m + tile.width + 30
    d.text((x0, 26), 'Parklane Solitaire, Vishwamitri Rd — rooftop solar 3D views %s — %s Wp' % (V, kind), font=F(40, True), fill='white')
    d.text((x0, 80), '%d × %s Wp = %.2f kWp · ≈ %s units a year · 70 kW common uses %d panels · 1 panel per flat (84 flats) · structure 3 m · cabins 15 ft'
           % (n, kind, kwp, format(int(round(kwp * 1450, -2)), ','), 112 if kind == '625' else 99), font=F(24), fill='#dbe4f3')
    # 7 stills: first row 3, second row 3, third row 1 (structure) + a key box
    for i, f in enumerate(files):
        r, c = divmod(i, 3); x, y = m + c * (tw + gap), head + r * (th + cap + gap)
        sheet.paste(Image.open(f).convert('RGB').resize((tw, th), Image.LANCZOS), (x, y))
        d.rectangle([x, y, x + tw - 1, y + th - 1], outline='#cbd5e1')
        d.text((x, y + th + 10), os.path.basename(f)[len(P + ' - '):-4], font=F(22, True), fill='#0f172a')
    x, y = m + (tw + gap), head + 2 * (th + cap + gap)
    d.rectangle([x, y, x + 2 * tw + gap - 1, y + th - 1], fill='white', outline='#cbd5e1')
    lines = ['%d panels: West wing %d · North wing %d · East wing %d' % (n, K['blocks']['West wing']['n'], K['blocks']['North wing']['n'], K['blocks']['East wing']['n']),
             'Panels portrait, 10° facing south, lowest edge 3 m above the terrace',
             'Frames 2 or 3 rows deep, walkways 1.0 m / 1.5 m for cleaning, no table shades another',
             'No panels on the 15 ft stair + lift cabins or in their winter shade (10 am – 2 pm)',
             'One GI column under each panel row · rafters about every 2.5 panels · no cross bracing',
             'Option 1: common 70 kW system · Option 2: 1 panel for each of the 84 flats']
    for k, t in enumerate(lines): d.text((x + 30, y + 40 + k * 58), t, font=F(26, k == 0), fill='#0f172a')
    d.text((m, H - 38), 'Concept visualisation · roof from the brochure plan fitted on Google satellite; 14 floors, facade and heights representative — verify on site · ' + V,
           font=F(20), fill='#475569')
    out = os.path.join(here, 'output', P + ' - overview.png'); sheet.save(out, optimize=True); print(out)
