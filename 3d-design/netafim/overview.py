# Version: v1.0 (2026-12-27) — builds "Netafim - 3D v1.0 - overview.png": all 9 stills on one sheet (3 x 3).
# Framework copied from ../satyen-gandhi (overview.py v1.1).
#   <venv with Pillow>/bin/python overview.py
import glob, os
from PIL import Image, ImageDraw, ImageFont
V = 'v1.0'
P = 'Netafim - 3D ' + V
here = os.path.dirname(os.path.abspath(__file__))
files = sorted(glob.glob(os.path.join(here, 'output', 'stills', f'{P} - *.png')))
assert len(files) == 9, files
F = lambda s, b=False: ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-' + ('Bold' if b else 'Regular') + '.ttf', s)
tw, th, gap, m, head, cap = 800, 450, 24, 40, 150, 46
W = m * 2 + tw * 3 + gap * 2
H = head + 3 * (th + cap + gap) + 50
sheet = Image.new('RGB', (W, H), '#f4f6f9')
d = ImageDraw.Draw(sheet)
d.rectangle([0, 0, W, head - 20], fill='#0f2a5c')
logo = Image.open(os.path.join(here, '../jain-granite/src/assets/nrg-logo.png')).convert('RGBA')
logo.thumbnail((200, 90))
tile = Image.new('RGB', (logo.width + 24, logo.height + 16), 'white'); tile.paste(logo, (12, 8), logo)
sheet.paste(tile, (m, (head - 20 - tile.height) // 2))
x0 = m + tile.width + 30
d.text((x0, 26), 'Netafim Irrigation India Pvt Ltd — rooftop solar 3D views ' + V, font=F(40, True), fill='white')
d.text((x0, 80), '65 × 710 Wp = 46.15 kWp · ≈ 66,900 units a year · HO building 37 · Utilities building 28 · 2-row tables · 10° south · lowest edge 3 ft',
       font=F(24), fill='#dbe4f3')
for i, f in enumerate(files):
    r, c = divmod(i, 3)
    x, y = m + c * (tw + gap), head + r * (th + cap + gap)
    im = Image.open(f).convert('RGB').resize((tw, th), Image.LANCZOS)
    sheet.paste(im, (x, y))
    d.rectangle([x, y, x + tw - 1, y + th - 1], outline='#cbd5e1')
    d.text((x, y + th + 10), os.path.basename(f)[len(f'{P} - '):-4], font=F(22, True), fill='#0f172a')
d.text((m, H - 38), "Concept visualisation · terrace sizes from Google Maps; building facades and heights representative — verify on site · " + V,
       font=F(20), fill='#475569')
out = os.path.join(here, f'{P} - overview.png')
sheet.save(out, optimize=True)
print(out, sheet.size)
