# Parklane Solitaire - combined drawings JPG for the client email (make_drawings.py v1.0, 2026-12-27)
# One tall image (owner rule: logo + ONE drawings image inline): approved 2D layout (step 3 v1.2, both panel sizes) and
# four 3D views. Output: "Parklane Solitaire - drawings v1.0.jpg" (1160 px wide, shown at 580 px in the email).
from PIL import Image, ImageDraw, ImageFont
O = '../output/'; S = O + 'stills/Parklane Solitaire - 3D v1.0 - '
W = 1160
F = lambda s, b=False: ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-' + ('Bold' if b else 'Regular') + '.ttf', s)
parts = []
def head(t, s):
    im = Image.new('RGB', (W, 96), 'white'); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 8, 96], fill='#f5a623'); d.text((26, 14), t, font=F(34, True), fill='#0b1f4b'); d.text((26, 58), s, font=F(22), fill='#5a6b85')
    return im
# 1. 2D layout: plans + panel counts from the approved sheet (no internal summary rows)
lay = Image.open(O + 'Parklane Solitaire - step 3 walkways v1.2.png').convert('RGB').crop((0, 130, 2400, 1290))
lay = lay.resize((W, int(lay.height * W / lay.width)), Image.LANCZOS)
parts += [head('Roof layout (2D) — 625 Wp and 710 Wp panels', 'Panels in 2- and 3-row frames with walkways for cleaning · stair cabins and their shade kept free · north up'), lay]
for f, t, s in [('625 Wp - 01 aerial from the south-east.png', '3D view — aerial from the south-east', '625 Wp option: 117 panels = 73.1 kWp'),
                ('710 Wp - 06 roof from the north-east.png', '3D view — the roof from the north-east', '710 Wp option: 102 panels = 72.4 kWp'),
                ('625 Wp - 05 close-up of the panels.png', '3D view — close-up of the panels', 'Panels 10° facing south, lowest edge 3 m above the terrace'),
                ('710 Wp - 07 structure under the panels.png', '3D view — structure under the panels', 'GI frames, one column under each panel row · people walk freely under the panels')]:
    im = Image.open(S + f).convert('RGB'); im = im.resize((W, int(im.height * W / im.width)), Image.LANCZOS)
    parts += [head(t, s), im]
H = sum(p.height for p in parts) + 18 * (len(parts) // 2)
out = Image.new('RGB', (W, H), 'white'); y = 0
for i, p in enumerate(parts):
    out.paste(p, (0, y)); y += p.height + (18 if i % 2 else 0)
out.save('Parklane Solitaire - drawings v1.0.jpg', quality=80, optimize=True, progressive=True)
import os; print(out.size, os.path.getsize('Parklane Solitaire - drawings v1.0.jpg') // 1024, 'KB')
