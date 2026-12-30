# Breeze O, Kalali - client presentation PDF v1.0 (2026-12-30), NRG Technologists
# Writes "Breeze O - solar presentation v1.0.html" and renders it to PDF (A4 landscape) with Playwright.
# Same look as the Parklane Solitaire committee presentation v1.1 (lots of 3D, NRG branding).
# Client-facing: no costs, steel or structure calculations (owner rule).
# Figures (team email "Breeze O, Kalali", 25 Nov 2026, and 2D layout 710 vs 625 v1.1):
#   26 flats; 625 Wp: 182 panels = 113.75 kWp = 7 per flat (4.375 kWp); 710 Wp: 156 = 110.76 kWp = 6 per flat (4.26 kWp), 6 spare.
#   East-west raised GI tables at 10 deg, 0.5 m walkway, staircase cabin (4 m, full width) kept free, 0.5 m overhang at both ends.
#   Units = kWp x 1450; savings at about Rs 7 a unit (to confirm from bills).
#   Subsidy: PM Surya Ghar residential, Rs 30,000/kW for the first 2 kW + Rs 18,000 for the 3rd kW = Rs 78,000 for 3 kW and
#   above, per flat with its own connection, subject to approval (flats on a shared terrace: to confirm with MGVCL).
# Images: 3D v1.1 photos from Drive ("3D views (photos)"), with the logo / info box / caption trimmed off.
import os, subprocess, json
VER = 'v1.0'  # draft for owner review
HERE = os.path.dirname(os.path.abspath(__file__))
NAME = f'Breeze O - solar presentation {VER}'
FLATS = 26
PANELS, WP = 182, 625
KWP = PANELS * WP / 1000            # 113.75
PER = PANELS // FLATS               # 7
KW_FLAT = PER * WP / 1000           # 4.375
U_FLAT = KW_FLAT * 1450             # 6,343.75
TARIFF = 7.0
S_FLAT = U_FLAT * TARIFF            # Rs 44,406
SUB_FLAT = 78000
BLUE, AMBER, NAVY, INK, MUTED = '#2F5BD8', '#D97E00', '#0B1F4B', '#1F2937', '#5B6473'
PAGES = 8

def inr(x):
    s = str(int(round(x)))
    if len(s) <= 3: return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2: parts.insert(0, head[-2:]); head = head[:-2]
    if head: parts.insert(0, head)
    return ','.join(parts) + ',' + tail

def lakh(x): return f'{x / 1e5:.1f}'.rstrip('0').rstrip('.')
def img(n): return 'img/' + n

# ---------- chart: 625 vs 710 per flat (static horizontal bars) ----------
def per_flat_chart():
    W, H, L, R = 760, 170, 200, 170
    mx = 5.0
    sx = lambda v: L + (W - L - R) * v / mx
    rows = [('625 Wp panels', 4.375, BLUE, '7 panels = 4.38 kW per flat'), ('710 Wp panels', 4.26, '#9AA3B2', '6 panels = 4.26 kW per flat')]
    out = [f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="kW per flat with 625 Wp and 710 Wp panels">']
    for g in (0, 1, 2, 3, 4, 5):
        x = sx(g); out.append(f'<line x1="{x}" y1="8" x2="{x}" y2="{H - 30}" stroke="#E5E7EB"/>')
        out.append(f'<text x="{x}" y="{H - 12}" font-size="12" fill="{MUTED}" text-anchor="middle">{g} kW</text>')
    for i, (lab, v, col, txt) in enumerate(rows):
        y = 22 + i * 56
        out.append(f'<text x="{L - 12}" y="{y + 22}" font-size="15" font-weight="700" fill="{INK}" text-anchor="end">{lab}</text>')
        out.append(f'<rect x="{L}" y="{y}" width="{sx(v) - L}" height="34" rx="4" fill="{col}"/>')
        out.append(f'<text x="{sx(v) + 8}" y="{y + 22}" font-size="13.5" font-weight="700" fill="{INK}">{txt}</text>')
    out.append('</svg>')
    return ''.join(out)

CSS = f"""
@page {{ size: A4 landscape; margin: 0; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; font-family: 'DejaVu Sans', Arial, sans-serif; color: {INK}; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
.page {{ width: 297mm; height: 210mm; position: relative; overflow: hidden; page-break-after: always; padding: 15mm 16mm 14mm; }}
.page:last-child {{ page-break-after: auto; }}
.bar {{ position: absolute; left: 0; top: 0; right: 0; height: 17mm; background-color: {NAVY}; display: flex; align-items: center; padding: 0 16mm; color: #fff; z-index: 2; }}
.bar .logo {{ background: #fff; border-radius: 8px; padding: 3px 6px; height: 12mm; display: flex; align-items: center; margin-right: 10px; }}
.bar .logo img {{ height: 10mm; }}
.bar .t {{ font-size: 13px; letter-spacing: .5px; opacity: .9; }}
.bar .pg {{ margin-left: auto; font-size: 12px; opacity: .8; }}
.body {{ margin-top: 14mm; }}
h2 {{ font-size: 24px; margin: 0 0 4px; color: {NAVY}; }}
.lead {{ font-size: 15px; color: {MUTED}; margin: 0 0 12px; }}
.tiles {{ display: grid; gap: 10px; }}
.tile {{ background-color: #F1F5FD; border-radius: 10px; padding: 10px 12px; }}
.tile .v {{ font-size: 26px; font-weight: 700; color: {NAVY}; }}
.tile .l {{ font-size: 12.5px; color: {MUTED}; margin-top: 2px; }}
.grid2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }}
.card {{ border: 1px solid #E5E7EB; border-radius: 10px; padding: 12px 14px; }}
.card h3 {{ margin: 0 0 6px; font-size: 16px; color: {NAVY}; }}
ul {{ margin: 4px 0 0; padding-left: 18px; }} li {{ font-size: 13.5px; margin: 3px 0; line-height: 1.35; }}
.small {{ font-size: 11px; color: {MUTED}; }}
.cap {{ font-size: 12px; color: {MUTED}; margin-top: 4px; }}
.ph {{ position: relative; }}
.ph img {{ width: 100%; height: 100%; object-fit: cover; border-radius: 10px; display: block; }}
.ph .tag {{ position: absolute; left: 10px; bottom: 10px; background-color: rgba(11,31,75,.88); color: #fff; border-radius: 8px; padding: 6px 10px; font-size: 12.5px; }}
table.cmp {{ border-collapse: collapse; width: 100%; font-size: 13px; }}
table.cmp th, table.cmp td {{ padding: 6px 8px; border-bottom: 1px solid #E5E7EB; text-align: left; }}
table.cmp th {{ background-color: {NAVY}; color: #fff; }}
table.cmp td.good {{ background-color: #EEF3FF; font-weight: 700; }}
.foot {{ position: absolute; left: 16mm; right: 16mm; bottom: 7mm; font-size: 10.5px; color: {MUTED}; display: flex; }}
.foot span:last-child {{ margin-left: auto; }}
"""

def bar(title, n):
    return (f'<div class="bar"><div class="logo"><img src="{img("nrg-logo.png")}"></div>'
            f'<div class="t">NRG TECHNOLOGISTS PVT. LTD. · SOLAR EPC SINCE 1985</div><div class="pg">{title} · {n} / {PAGES}</div></div>')

FOOT = (f'<div class="foot"><span>Breeze O, Kalali, Vadodara · {KWP:.2f} kWp rooftop solar · {PER} panels for every flat · preliminary design</span>'
        f'<span>{VER} · 30 Dec 2026</span></div>')

def ph(name, title, sub, style=''):
    return f'<div class="ph" style="{style}"><img src="{img(name)}"><div class="tag"><b>{title}</b><br>{sub}</div></div>'

pages = []

# 1 - cover
tile = lambda v, l: f'<div style="background-color:rgba(255,255,255,.12);border-radius:10px;padding:10px"><div style="font-size:24px;font-weight:700">{v}</div><div style="font-size:12px;opacity:.85">{l}</div></div>'
pages.append(f"""
<div class="page" style="padding:0">
  <img src="{img('cover_top.jpg')}" style="position:absolute;right:0;top:0;width:169mm;height:210mm;object-fit:cover">
  <div style="position:absolute;left:0;top:0;bottom:0;width:128mm;background-color:{NAVY};padding:16mm 14mm;color:#fff">
    <div style="background:#fff;border-radius:10px;display:inline-block;padding:6px 10px"><img src="{img('nrg-logo.png')}" style="height:19mm"></div>
    <div style="margin-top:14mm;font-size:14px;letter-spacing:1.5px;opacity:.85">ROOFTOP SOLAR FOR EVERY FLAT</div>
    <div style="margin-top:4mm;font-size:44px;font-weight:800;line-height:1.1">{PER} solar panels<br>for every flat</div>
    <div style="font-size:20px;margin-top:4mm">Breeze O · {FLATS} flats<br>Kalali, Vadodara</div>
    <div style="margin-top:11mm;display:grid;grid-template-columns:1fr 1fr;gap:10px">
      {tile(f'{KW_FLAT:.3f} kW', 'solar for each flat')}
      {tile(f'{inr(U_FLAT)}', 'units a year for each flat')}
      {tile(f'₹{inr(S_FLAT)}', 'saved a year by each flat')}
      {tile(f'{KWP:.2f} kWp', f'on the terrace · {PANELS} panels')}
    </div>
    <div style="position:absolute;bottom:12mm;left:14mm;right:14mm;font-size:11px;opacity:.75">3D concept view of your terrace from above · preliminary design {VER}, 30 December 2026 · NRG Technologists Pvt. Ltd., Vadodara</div>
  </div>
</div>""")

# 2 - full-page 3D
pages.append(f"""
<div class="page" style="padding:0">
  <img src="{img('aerial_sw.jpg')}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
  {bar('Your building in 3D', 2)}
  <div style="position:absolute;left:16mm;bottom:14mm;background-color:rgba(11,31,75,.88);color:#fff;border-radius:12px;padding:8mm 10mm;max-width:160mm">
    <div style="font-size:26px;font-weight:800">Breeze O with {KWP:.2f} kWp of solar</div>
    <div style="font-size:14px;margin-top:6px;opacity:.9">Aerial view from the south-west. {PANELS} panels on raised tables on both sides of the staircase cabin; the cabin stays clear.</div>
  </div>
  <div style="position:absolute;right:16mm;bottom:8mm;font-size:10px;color:#333;background-color:rgba(255,255,255,.8);padding:2px 6px;border-radius:4px">3D concept view · {VER}</div>
</div>""")

# 3 - the design
pages.append(f"""
<div class="page">{bar('The design', 3)}
 <div class="body">
  <h2>The whole terrace working for the flats, the same share for everyone</h2>
  <p class="lead">{PANELS} panels on the terrace, divided equally: every one of the {FLATS} flats gets {PER} panels on its own meter.</p>
  <div style="display:grid;grid-template-columns:80mm 1fr;gap:14px">
    <div class="card" style="padding:8px"><img src="{img('plan625.png')}" style="width:100%"><div class="cap">Roof layout, north up: north block 93 and south block 89 panels; staircase cabin (4 m) kept free.</div></div>
    <div>
      <div class="tiles" style="grid-template-columns:repeat(4,1fr)">
        <div class="tile"><div class="v">{PANELS}</div><div class="l">panels of 625 Wp = {KWP:.2f} kWp</div></div>
        <div class="tile"><div class="v">{PER} × {FLATS}</div><div class="l">{PER} panels for each of the {FLATS} flats, none left over</div></div>
        <div class="tile"><div class="v">10°</div><div class="l">east–west raised GI tables</div></div>
        <div class="tile"><div class="v">0.5 m</div><div class="l">walkway between the tables for cleaning</div></div>
      </div>
      <div class="grid2" style="margin-top:12px">
        {ph('structure_e.jpg', 'Under the east table', 'Two panel rows, one column under each row', 'height:58mm')}
        {ph('south_blk.jpg', 'South block', '89 panels', 'height:58mm')}
      </div>
      <ul style="margin-top:10px">
        <li>East–west tables use the full width of the terrace: more panels on the same roof than south-facing rows.</li>
        <li>Raised GI tables with one column under each panel row; the terrace stays usable underneath.</li>
        <li>The staircase cabin and the area around it are kept free.</li>
      </ul>
    </div>
  </div>
 </div>{FOOT}</div>""")

# 4 - 3D gallery 1
pages.append(f"""
<div class="page">{bar('3D views', 4)}
 <div class="body" style="margin-top:12mm">
  <h2>A closer look at your terrace</h2>
  <div style="display:grid;grid-template-columns:1.55fr 1fr;grid-template-rows:1fr 1fr;gap:10px;height:150mm;margin-top:6px">
    {ph('close.jpg', 'Close-up, north block', 'West table (3 rows) · walkway · east table (2 rows)', 'grid-row:1 / span 2')}
    {ph('walkway.jpg', 'Walkway between the tables', '0.5 m along the high edges, for cleaning')}
    {ph('structure.jpg', 'Under the panels', 'One column under each panel row')}
  </div>
 </div>{FOOT}</div>""")

# 5 - 3D gallery 2
pages.append(f"""
<div class="page">{bar('3D views', 5)}
 <div class="body" style="margin-top:12mm">
  <h2>From every side</h2>
  <div style="display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:10px;height:150mm;margin-top:6px">
    {ph('street.jpg', 'From the street', 'Panels sit low behind the parapet')}
    {ph('aerial_ne.jpg', 'Aerial view from the north-east', 'Tables on both blocks')}
    {ph('cabin.jpg', 'Around the staircase cabin', 'Cabin kept free')}
    {ph('aerial_nw.jpg', 'Aerial view from the north-west', f'{PANELS} × 625 Wp · {PER} panels for every flat')}
  </div>
 </div>{FOOT}</div>""")

# 6 - what each flat gets
pages.append(f"""
<div class="page">{bar('What each flat gets', 6)}
 <div class="body">
  <h2>About ₹{inr(S_FLAT)} a year off every flat's electricity bill</h2>
  <p class="lead">{KW_FLAT:.3f} kW of solar on each flat's own meter, at about ₹{TARIFF:.0f} a unit. We will confirm the figure from a few flats' bills.</p>
  <div class="tiles" style="grid-template-columns:repeat(5,1fr)">
    <div class="tile"><div class="v">{inr(U_FLAT)}</div><div class="l">units a year per flat ({KW_FLAT:.3f} kW × 1,450)</div></div>
    <div class="tile"><div class="v">₹{inr(S_FLAT / 12)}</div><div class="l">saved per flat in an average month</div></div>
    <div class="tile"><div class="v">₹{lakh(S_FLAT * 25)} lakh</div><div class="l">saved per flat over 25 years at today's tariff</div></div>
    <div class="tile"><div class="v">{inr(KWP * 1450)}</div><div class="l">units a year for the whole building</div></div>
    <div class="tile"><div class="v">{KWP * 1450 * 0.82 / 1000:.0f} t</div><div class="l">CO₂ avoided every year</div></div>
  </div>
  <div style="display:grid;grid-template-columns:1.3fr 1fr;gap:16px;margin-top:14px">
    <div class="card">
      <h3>Why 625 Wp panels: one more panel for every flat</h3>
      {per_flat_chart()}
      <table class="cmp" style="margin-top:4px">
        <tr><th></th><th>625 Wp (recommended)</th><th>710 Wp</th></tr>
        <tr><td>Panels on the roof</td><td class="good">182 = 113.75 kWp</td><td>156 = 110.76 kWp (+6 spare places)</td></tr>
        <tr><td>Per flat</td><td class="good">7 panels = 4.375 kW</td><td>6 panels = 4.26 kW</td></tr>
        <tr><td>Units a year per flat</td><td class="good">about {inr(U_FLAT)}</td><td>about {inr(4.26 * 1450)}</td></tr>
      </table>
    </div>
    <div class="card">
      <h3>Subsidy for each flat</h3>
      <div style="font-size:30px;font-weight:700;color:{NAVY}">up to ₹{inr(SUB_FLAT)}</div>
      <div class="small" style="margin-bottom:6px">per flat under PM Surya Ghar (₹30,000/kW for the first 2 kW + ₹18,000 for the 3rd kW), subject to approval</div>
      <ul>
        <li>Each flat's panels feed its own meter, so each flat sees the saving on its own bill.</li>
        <li>NRG handles the net-metering approvals with MGVCL.</li>
        <li>Panels carry a 25-year performance warranty from the maker.</li>
      </ul>
    </div>
  </div>
 </div>{FOOT}</div>""")

# 7 - why NRG
pages.append(f"""
<div class="page">{bar('Why NRG', 7)}
 <div class="body">
  <h2>Choose experience. Choose reliability.</h2>
  <p class="lead">Solar is a decision for the next 25 years. The company that builds it should still be there to look after it.</p>
  <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:10px">
    <div class="tile"><div class="v">Since 1985</div><div class="l">41+ years in the energy sector, with a team of qualified engineers</div></div>
    <div class="tile"><div class="v">IIT Bombay</div><div class="l">Founded by Dr. Narendra Yardi (PhD, IIT Bombay), an early pioneer of solar energy systems in India</div></div>
    <div class="tile"><div class="v">Texas A&amp;M</div><div class="l">Led today by Chaitanya Yardi (M.S. Mechanical Engineering, Texas A&amp;M University, USA)</div></div>
    <div class="tile"><div class="v">Trusted</div><div class="l">by L&amp;T, ONGC, Schneider Electric, ABB and Ultratech</div></div>
  </div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:14px">
    <div class="card">
      <h3>What makes NRG different</h3>
      <ul>
        <li><b>Designed for your building first.</b> You have seen your own terrace in 3D before any quotation.</li>
        <li><b>The most panels for every flat:</b> we work out the layout from scratch so every flat gets the same, largest share.</li>
        <li><b>End to end:</b> feasibility, engineering, installation, commissioning and net metering, by one team.</li>
        <li><b>After-sales support:</b> a dedicated team for your system, long after installation.</li>
        <li><b>Local:</b> based in GIDC Makarpura, Vadodara.</li>
      </ul>
    </div>
    {ph('south.jpg', 'From the south', 'Panels on raised tables, terrace open underneath', 'height:100mm')}
  </div>
 </div>{FOOT}</div>""")

# 8 - next steps
pages.append(f"""
<div class="page">{bar('Next steps', 8)}
 <div class="body">
  <h2>Next steps</h2>
  <p class="lead">Three simple steps to a final design and a detailed proposal.</p>
  <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px">
    <div class="card"><div style="font-size:34px;font-weight:800;color:{BLUE}">1</div><h3>Meet the society</h3><ul><li>Go through this design together.</li><li>Note anything to change: areas to keep free, access, timing.</li></ul></div>
    <div class="card"><div style="font-size:34px;font-weight:800;color:{BLUE}">2</div><h3>Terrace visit &amp; bills</h3><ul><li>We measure the terrace with a tape and confirm every table.</li><li>A few flats share their recent electricity bills.</li></ul></div>
    <div class="card"><div style="font-size:34px;font-weight:800;color:{BLUE}">3</div><h3>Detailed proposal</h3><ul><li>Final layout, savings from real bills and the subsidy.</li><li>Price, payment terms and project timeline.</li></ul></div>
  </div>
  <div style="margin-top:14mm;background-color:{NAVY};border-radius:12px;padding:12mm 14mm;color:#fff;display:flex;align-items:center;gap:14mm">
    <div style="background:#fff;border-radius:10px;padding:6px 10px"><img src="{img('nrg-logo.png')}" style="height:20mm"></div>
    <div>
      <div style="font-size:22px;font-weight:700">Chaitanya Yardi · Director (Marketing)</div>
      <div style="font-size:15px;margin-top:4px">NRG Technologists Pvt. Ltd. · 989/6, GIDC Makarpura, Vadodara 390010</div>
      <div style="font-size:15px;margin-top:4px">Mobile +91 98246 52624 · Office +91 (0265) 2642094, 2656167</div>
      <div style="font-size:15px;margin-top:4px">cyardi@nrgtechnologists.com · nrgtechnologists.com</div>
    </div>
  </div>
  <p class="small" style="margin-top:8mm">Preliminary design for discussion. Roof sizes are taken from the Google image and will be confirmed on site; the final panel count is subject to site measurement. Units are estimated at 1,450 a year per kW; savings at about ₹{TARIFF:.0f} a unit; subsidy as per the PM Surya Ghar scheme, subject to approval.</p>
 </div>{FOOT}</div>""")

html = f'<!doctype html><html><head><meta charset="utf-8"><!-- {NAME} --><title>{NAME}</title><style>{CSS}</style></head><body>{"".join(pages)}</body></html>'
hp = os.path.join(HERE, NAME + '.html')
open(hp, 'w').write(html)
js = f"""const {{ chromium }} = require('playwright');
(async () => {{ const b = await chromium.launch(); const p = await b.newPage();
await p.goto('file://' + {json.dumps(hp)}); await p.waitForTimeout(500);
await p.pdf({{ path: {json.dumps(os.path.join(HERE, NAME + '.pdf'))}, width: '297mm', height: '210mm', printBackground: true }});
await b.close(); }})();"""
jp = os.path.join(HERE, '_render.js'); open(jp, 'w').write(js)
subprocess.run(['node', jp], check=True); os.remove(jp)
print(NAME)
