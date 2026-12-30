# Parklane Solitaire - committee presentation PDF v1.1 (2026-12-30), NRG Technologists
# v1.1 (owner: "show more of the 3D images, that is what impresses people"): clean 3D renders without labels
#   (render_clean.mjs), a full-page 3D view, a 3D gallery page, bigger 3D on the design and NRG pages; 8 pages.
# v1.0: first draft, 6 pages.
# Writes "Parklane Solitaire - committee presentation v1.0.html" and renders it to PDF (A4 landscape) with Playwright.
# Client-facing: no costs, steel or structure calculations (owner rule). Figures:
#   70 kW common = 112 x 625 Wp (70.0 kW) or 99 x 710 Wp (70.3 kW); units = kWp x 1450; savings at Rs 7 a unit (to confirm
#   from the society's bills); RWA subsidy Rs 18,000 per kW (PM Surya Ghar, common facilities of housing societies).
#   Per-flat check: 2 panels x 84 flats = 168 panels; roof max 117 x 625 / 102 x 710 (walk v1.2); cabin tops C1, C2, C3
#   at most about 20 x 625 / 18 x 710 (L1, L2 too small) - before water tanks, access and shade are allowed for.
import os, subprocess, json
VER = 'v1.1'  # draft for owner review
HERE = os.path.dirname(os.path.abspath(__file__))
NAME = f'Parklane Solitaire - committee presentation {VER}'
FLATS = 84
KW = 70
UNITS = KW * 1450                  # 1,01,500
TARIFF = 7.0
SAVE = UNITS * TARIFF              # Rs 7,10,500
SUBSIDY = KW * 18000               # Rs 12,60,000
ROOF = {'625': 117, '710': 102}
CABIN = {'625': 20, '710': 18}
NEED2 = 2 * FLATS                  # 168
BLUE, AMBER, NAVY, INK, MUTED = '#2F5BD8', '#D97E00', '#0B1F4B', '#1F2937', '#5B6473'

def inr(x):
    """Indian digit grouping: 710500 -> 7,10,500"""
    s = str(int(round(x)))
    if len(s) <= 3: return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2: parts.insert(0, head[-2:]); head = head[:-2]
    if head: parts.insert(0, head)
    return ','.join(parts) + ',' + tail

def lakh(x): return f'{x / 1e5:.1f}'.rstrip('0').rstrip('.')

def img(n): return 'img/' + n

# ---------- chart 1: monthly common bill vs monthly solar saving (static horizontal bars) ----------
def bill_chart():
    W, H, L, R = 760, 190, 250, 110
    mx = 100000
    sx = lambda v: L + (W - L - R) * v / mx
    rows = [('Common bill today (low month)', 70000, '#9AA3B2', '₹70,000'),
            ('Common bill today (high month)', 100000, '#9AA3B2', '₹1,00,000'),
            ('Solar saving, average month', SAVE / 12, BLUE, f'₹{inr(SAVE / 12)}')]
    out = [f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Monthly common bill compared with monthly solar saving">']
    for g in (0, 25000, 50000, 75000, 100000):
        x = sx(g); out.append(f'<line x1="{x}" y1="10" x2="{x}" y2="{H - 30}" stroke="#E5E7EB" stroke-width="1"/>')
        out.append(f'<text x="{x}" y="{H - 12}" font-size="12" fill="{MUTED}" text-anchor="middle">₹{inr(g)}</text>')
    for i, (lab, v, col, txt) in enumerate(rows):
        y = 18 + i * 50
        out.append(f'<text x="{L - 12}" y="{y + 20}" font-size="14" fill="{INK}" text-anchor="end">{lab}</text>')
        out.append(f'<rect x="{L}" y="{y}" width="{sx(v) - L}" height="30" rx="4" fill="{col}"/>')
        out.append(f'<text x="{sx(v) + 8}" y="{y + 20}" font-size="14" font-weight="700" fill="{INK}">{txt}</text>')
    out.append('</svg>')
    return ''.join(out)

# ---------- chart 2: panels needed for 2 per flat vs places on the roof (+ cabin tops) ----------
def fit_chart():
    W, H, L, R = 860, 230, 230, 30
    mx = 180
    sx = lambda v: L + (W - L - R) * v / mx
    out = [f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Panels needed for 2 per flat compared with the places available">']
    for g in range(0, 181, 30):
        x = sx(g); out.append(f'<line x1="{x}" y1="8" x2="{x}" y2="{H - 34}" stroke="#E5E7EB" stroke-width="1"/>')
        out.append(f'<text x="{x}" y="{H - 16}" font-size="12" fill="{MUTED}" text-anchor="middle">{g}</text>')
    rows = [('625 Wp panels', '625'), ('710 Wp panels', '710')]
    for i, (lab, k) in enumerate(rows):
        y = 30 + i * 84
        r, c = ROOF[k], CABIN[k]
        out.append(f'<text x="{L - 12}" y="{y + 22}" font-size="15" font-weight="700" fill="{INK}" text-anchor="end">{lab}</text>')
        out.append(f'<text x="{L - 12}" y="{y + 40}" font-size="12" fill="{MUTED}" text-anchor="end">short by {NEED2 - r - c} panels</text>')
        out.append(f'<rect x="{L}" y="{y}" width="{sx(r) - L - 1}" height="36" rx="4" fill="{BLUE}"/>')
        out.append(f'<rect x="{sx(r) + 1}" y="{y}" width="{sx(r + c) - sx(r) - 1}" height="36" rx="4" fill="{AMBER}"/>')
        out.append(f'<text x="{(L + sx(r)) / 2}" y="{y + 23}" font-size="13" fill="#fff" font-weight="700" text-anchor="middle">Roof {r}</text>')
        out.append(f'<text x="{L}" y="{y + 54}" font-size="12.5" fill="{INK}">roof {r} + cabin tops {c} (orange) = <tspan font-weight="700">{r + c} at most</tspan></text>')
    x = sx(NEED2)
    out.append(f'<line x1="{x}" y1="8" x2="{x}" y2="{H - 34}" stroke="{INK}" stroke-width="2" stroke-dasharray="6 4"/>')
    out.append(f'<text x="{x - 6}" y="20" font-size="13" font-weight="700" fill="{INK}" text-anchor="end">Needed: 2 × 84 flats = {NEED2}</text>')
    out.append('</svg>')
    return ''.join(out)

# ---------- illustration: 1 cable vs 84 cables down a 14-floor tower ----------
def cable_pic():
    W, H = 460, 300
    def tower(x0, n, col, label, sub):
        s = [f'<rect x="{x0}" y="40" width="150" height="220" fill="#F3F4F6" stroke="#9AA3B2"/>']
        for f in range(14):
            yy = 40 + f * 220 / 14
            s.append(f'<line x1="{x0}" y1="{yy}" x2="{x0 + 150}" y2="{yy}" stroke="#E5E7EB"/>')
        s.append(f'<rect x="{x0 + 15}" y="26" width="120" height="12" fill="{BLUE}"/>')
        for k in range(n):
            xx = x0 + 75 + (k - (n - 1) / 2) * (110 / max(n - 1, 1)) if n > 1 else x0 + 75
            s.append(f'<line x1="{xx}" y1="38" x2="{xx}" y2="260" stroke="{col}" stroke-width="{3 if n == 1 else 1}"/>')
        s.append(f'<text x="{x0 + 75}" y="284" font-size="15" font-weight="700" fill="{INK}" text-anchor="middle">{label}</text>')
        s.append(f'<text x="{x0 + 75}" y="16" font-size="12" fill="{MUTED}" text-anchor="middle">{sub}</text>')
        return ''.join(s)
    return (f'<svg viewBox="0 0 {W} {H + 10}" width="100%" role="img" aria-label="One cable for a common system, 84 cables for per-flat systems">'
            + tower(20, 1, BLUE, 'Common: 1 cable', 'panels on the terrace') + tower(270, 42, AMBER, 'Per flat: 84 cables', 'panels on the terrace') + '</svg>')

CSS = f"""
@page {{ size: A4 landscape; margin: 0; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; font-family: 'DejaVu Sans', Arial, sans-serif; color: {INK}; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
.page {{ width: 297mm; height: 210mm; position: relative; overflow: hidden; page-break-after: always; padding: 15mm 16mm 14mm; }}
.page:last-child {{ page-break-after: auto; }}
.bar {{ position: absolute; left: 0; top: 0; right: 0; height: 17mm; background: {NAVY}; display: flex; align-items: center; padding: 0 16mm; color: #fff; }}
.bar .logo {{ background: #fff; border-radius: 8px; padding: 3px 6px; height: 12mm; display: flex; align-items: center; margin-right: 10px; }}
.bar .logo img {{ height: 10mm; }}
.bar .t {{ font-size: 13px; letter-spacing: .5px; opacity: .9; }}
.bar .pg {{ margin-left: auto; font-size: 12px; opacity: .8; }}
.body {{ margin-top: 14mm; }}
h1 {{ font-size: 30px; margin: 0 0 4px; color: {NAVY}; }}
h2 {{ font-size: 24px; margin: 0 0 4px; color: {NAVY}; }}
.lead {{ font-size: 15px; color: {MUTED}; margin: 0 0 12px; }}
.tiles {{ display: grid; gap: 10px; }}
.tile {{ background: #F1F5FD; border-radius: 10px; padding: 10px 12px; }}
.tile .v {{ font-size: 26px; font-weight: 700; color: {NAVY}; }}
.tile .l {{ font-size: 12.5px; color: {MUTED}; margin-top: 2px; }}
.grid2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }}
.card {{ border: 1px solid #E5E7EB; border-radius: 10px; padding: 12px 14px; }}
.card h3 {{ margin: 0 0 6px; font-size: 16px; color: {NAVY}; }}
ul {{ margin: 4px 0 0; padding-left: 18px; }} li {{ font-size: 13.5px; margin: 3px 0; line-height: 1.35; }}
.small {{ font-size: 11px; color: {MUTED}; }}
.cap {{ font-size: 12px; color: {MUTED}; margin-top: 4px; }}
table.cmp {{ border-collapse: collapse; width: 100%; font-size: 12px; }}
table.cmp th, table.cmp td {{ padding: 4px 8px; border-bottom: 1px solid #E5E7EB; text-align: left; vertical-align: top; }}
table.cmp th {{ background: {NAVY}; color: #fff; font-weight: 700; }}
table.cmp td.good {{ background: #EEF3FF; }}
.foot {{ position: absolute; left: 16mm; right: 16mm; bottom: 7mm; font-size: 10.5px; color: {MUTED}; display: flex; }}
.foot span:last-child {{ margin-left: auto; }}
.big {{ font-size: 44px; font-weight: 800; color: #fff; line-height: 1.1; }}
"""

def bar(title, n):
    return (f'<div class="bar"><div class="logo"><img src="{img("nrg-logo.png")}"></div>'
            f'<div class="t">NRG TECHNOLOGISTS PVT. LTD. · SOLAR EPC SINCE 1985</div><div class="pg">{title} · {n} / 8</div></div>')

FOOT = (f'<div class="foot"><span>Parklane Solitaire, Vishwamitri Road, Vadodara · 70 kW common rooftop solar · preliminary, for the managing committee</span>'
        f'<span>{VER} · 30 Dec 2026</span></div>')

per_flat_save = SAVE / FLATS
pages = []

# 1 - cover
pages.append(f"""
<div class="page" style="padding:0">
  <img src="{img('c_aerial_se.jpg')}" style="position:absolute;right:0;top:0;width:169mm;height:210mm;object-fit:cover">
  <div style="position:absolute;left:0;top:0;bottom:0;width:128mm;background-color:#0B1F4B;padding:16mm 14mm;color:#fff">
    <div style="background:#fff;border-radius:10px;display:inline-block;padding:6px 10px"><img src="{img('nrg-logo.png')}" style="height:19mm"></div>
    <div style="margin-top:16mm;font-size:14px;letter-spacing:1.5px;opacity:.85">PROPOSAL FOR THE MANAGING COMMITTEE</div>
    <div class="big" style="margin-top:4mm">70 kW common<br>rooftop solar</div>
    <div style="font-size:20px;margin-top:4mm">Parklane Solitaire · 84 flats<br>Vishwamitri Road, Vadodara</div>
    <div style="margin-top:12mm;display:grid;grid-template-columns:1fr 1fr;gap:10px">
      <div style="background-color:rgba(255,255,255,.12);border-radius:10px;padding:10px"><div style="font-size:24px;font-weight:700">{inr(UNITS)}</div><div style="font-size:12px;opacity:.85">units a year</div></div>
      <div style="background-color:rgba(255,255,255,.12);border-radius:10px;padding:10px"><div style="font-size:24px;font-weight:700">₹{lakh(SAVE)} lakh</div><div style="font-size:12px;opacity:.85">saved on the common bill every year</div></div>
      <div style="background-color:rgba(255,255,255,.12);border-radius:10px;padding:10px"><div style="font-size:24px;font-weight:700">₹{inr(per_flat_save)}</div><div style="font-size:12px;opacity:.85">a year for every flat, through lower maintenance</div></div>
      <div style="background-color:rgba(255,255,255,.12);border-radius:10px;padding:10px"><div style="font-size:24px;font-weight:700">₹{lakh(SUBSIDY)} lakh</div><div style="font-size:12px;opacity:.85">central subsidy for housing societies</div></div>
    </div>
    <div style="position:absolute;bottom:12mm;left:14mm;right:14mm;font-size:11px;opacity:.75">3D concept view of your tower · preliminary design {VER}, 30 December 2026 · NRG Technologists Pvt. Ltd., Vadodara</div>
  </div>
</div>""")

# 2 - full-page 3D view
pages.append(f"""
<div class="page" style="padding:0">
  <img src="{img('c_aerial_sw.jpg')}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
  <div style="position:absolute;left:0;top:0;right:0;height:17mm;background-color:#0B1F4B;display:flex;align-items:center;padding:0 16mm;color:#fff">
    <div style="background:#fff;border-radius:8px;padding:3px 6px;height:12mm;display:flex;align-items:center;margin-right:10px"><img src="{img('nrg-logo.png')}" style="height:10mm"></div>
    <div style="font-size:13px;letter-spacing:.5px;opacity:.9">NRG TECHNOLOGISTS PVT. LTD. · SOLAR EPC SINCE 1985</div><div style="margin-left:auto;font-size:12px;opacity:.8">Your tower in 3D · 2 / 8</div></div>
  <div style="position:absolute;left:16mm;bottom:14mm;background-color:rgba(11,31,75,.88);color:#fff;border-radius:12px;padding:8mm 10mm;max-width:150mm">
    <div style="font-size:26px;font-weight:800">Parklane Solitaire with 70 kW of solar</div>
    <div style="font-size:14px;margin-top:6px;opacity:.9">Aerial view from the south-west. Panels on all three wings of the terrace, raised 3 m on GI frames, facing south; the staircase and lift cabins stay clear.</div>
  </div>
  <div style="position:absolute;right:16mm;bottom:8mm;font-size:10px;color:#333;background-color:rgba(255,255,255,.8);padding:2px 6px;border-radius:4px">3D concept view · {VER}</div>
</div>""")

# 2 - the design
pages.append(f"""
<div class="page">{bar('The design', 3)}
 <div class="body">
  <h2>One common system on the terrace, feeding the society's common meter</h2>
  <p class="lead">Lifts, water pumps, corridor and outdoor lights run on the common meter. Solar on the terrace brings that bill down for all 84 flats together.</p>
  <div style="display:grid;grid-template-columns:118mm 1fr;gap:14px">
    <div class="card" style="padding:8px">
      <img src="{img('plan625.jpg')}" style="width:100%">
      <div class="cap">Roof layout, north up. Panels in frames of 2–3 rows with walkways for cleaning; staircase and lift cabins (C1–C3, L1, L2) and their shadow kept free. The roof takes up to 117 panels; 112 are used for 70 kW.</div>
    </div>
    <div>
      <div class="tiles" style="grid-template-columns:1fr 1fr 1fr">
        <div class="tile"><div class="v">70 kW</div><div class="l">112 × 625 Wp panels<br>(or 99 × 710 Wp)</div></div>
        <div class="tile"><div class="v">3 m</div><div class="l">raised GI structure: the terrace stays usable underneath</div></div>
        <div class="tile"><div class="v">10° south</div><div class="l">panel tilt for the best yearly output in Vadodara</div></div>
      </div>
      <div class="grid2" style="margin-top:12px">
        <div><img src="{img('c_top.jpg')}" style="width:100%;height:46mm;object-fit:cover;border-radius:8px"><div class="cap">From above: panels on all three wings, cabins kept free</div></div>
        <div><img src="{img('c_south.jpg')}" style="width:100%;height:46mm;object-fit:cover;border-radius:8px"><div class="cap">From the south: the panels sit low behind the parapet</div></div>
      </div>
      <ul style="margin-top:10px">
        <li>Every column stands inside the parapet; nothing hangs over the edge of a 14-floor building.</li>
        <li>No panel in the shadow of the staircase and lift cabins, so every panel works all day.</li>
        <li>One inverter, one cable down the building, one net meter on the common connection.</li>
      </ul>
    </div>
  </div>
 </div>{FOOT}</div>""")

# 4 - 3D gallery
pages.append(f"""
<div class="page">{bar('3D views', 4)}
 <div class="body" style="margin-top:12mm">
  <h2>A closer look at your terrace</h2>
  <div style="display:grid;grid-template-columns:1.55fr 1fr;grid-template-rows:1fr 1fr;gap:10px;height:150mm;margin-top:6px">
    <div style="grid-row:1 / span 2;position:relative"><img src="{img('c_close.jpg')}" style="width:100%;height:100%;object-fit:cover;border-radius:10px">
      <div style="position:absolute;left:10px;bottom:10px;background-color:rgba(11,31,75,.88);color:#fff;border-radius:8px;padding:6px 10px;font-size:13px"><b>Close-up of the panels</b><br>Frames of 2–3 rows with walkways, so every panel can be cleaned</div></div>
    <div style="position:relative"><img src="{img('c_structure.jpg')}" style="width:100%;height:100%;object-fit:cover;border-radius:10px">
      <div style="position:absolute;left:10px;bottom:10px;background-color:rgba(11,31,75,.88);color:#fff;border-radius:8px;padding:6px 10px;font-size:12.5px"><b>Under the panels</b><br>3 m high: the terrace stays open and usable</div></div>
    <div style="position:relative"><img src="{img('c_roof.jpg')}" style="width:100%;height:100%;object-fit:cover;border-radius:10px">
      <div style="position:absolute;left:10px;bottom:10px;background-color:rgba(11,31,75,.88);color:#fff;border-radius:8px;padding:6px 10px;font-size:12.5px"><b>From the north-east</b><br>Every column inside the parapet</div></div>
  </div>
 </div>{FOOT}</div>""")

# 3 - what the society gets
pages.append(f"""
<div class="page">{bar('What the society gets', 5)}
 <div class="body">
  <h2>₹{lakh(SAVE)} lakh off the common electricity bill, every year</h2>
  <p class="lead">At about ₹{TARIFF:.0f} a unit. We will confirm the figure from the society's last 12 electricity bills.</p>
  <div class="tiles" style="grid-template-columns:repeat(5,1fr)">
    <div class="tile"><div class="v">{inr(UNITS)}</div><div class="l">units a year (70 kW × 1,450)</div></div>
    <div class="tile"><div class="v">₹{inr(SAVE / 12)}</div><div class="l">saved in an average month</div></div>
    <div class="tile"><div class="v">₹{inr(per_flat_save)}</div><div class="l">a year for each flat, through lower maintenance</div></div>
    <div class="tile"><div class="v">₹1.7 Cr+</div><div class="l">saved over 25 years at today's tariff</div></div>
    <div class="tile"><div class="v">83 t</div><div class="l">CO₂ avoided every year</div></div>
  </div>
  <div style="display:grid;grid-template-columns:1.35fr 1fr;gap:16px;margin-top:14px">
    <div class="card">
      <h3>Monthly common bill vs. solar saving</h3>
      {bill_chart()}
      <div class="cap">The common bill is ₹70,000 – ₹1,00,000 a month today. Solar saves about ₹{inr(SAVE / 12)} in an average month: roughly 60–85% of the bill (more in sunny months, less in the monsoon).</div>
    </div>
    <div class="card">
      <h3>Subsidy for housing societies</h3>
      <div style="font-size:30px;font-weight:700;color:{NAVY}">₹{lakh(SUBSIDY)} lakh</div>
      <div class="small" style="margin-bottom:6px">₹18,000 per kW × 70 kW, under PM Surya Ghar (common facilities of housing societies), subject to approval</div>
      <ul>
        <li>Paid to the society for a system on the common meter.</li>
        <li>NRG handles the net-metering approvals with MGVCL.</li>
        <li>Panels carry a 25-year performance warranty from the maker.</li>
      </ul>
    </div>
  </div>
 </div>{FOOT}</div>""")

# 4 - why not per flat
r625, r710 = ROOF['625'] + CABIN['625'], ROOF['710'] + CABIN['710']
pages.append(f"""
<div class="page">{bar('Why common, not per flat', 6)}
 <div class="body">
  <h2>Why panels for each flat do not make sense here</h2>
  <p class="lead">Even if we also use the tops of the staircase cabins, 2 panels for every flat simply do not fit on this roof.</p>
  <div style="display:grid;grid-template-columns:1.45fr 1fr;gap:16px">
    <div class="card">
      <h3>2 panels per flat need {NEED2} panels: the roof and cabin tops hold at most {r625}</h3>
      {fit_chart()}
      <div class="cap">Roof: the most panels that fit with walkways and out of the cabins' shadow. Cabin tops (C1, C2, C3; L1 and L2 are too small): the most that could fit before the water tanks, access to the tanks and the extra shade on the roof panels are allowed for. The real number is lower.</div>
    </div>
    <div class="card">
      <h3>84 small systems instead of one</h3>
      <div style="width:72%;margin:0 auto">{cable_pic()}</div>
      <div class="cap">Each flat's panel needs its own cable down 14 floors to that flat's meter: about 84 × 60 m ≈ 5 km of cable in the shaft.</div>
    </div>
  </div>
  <table class="cmp" style="margin-top:8px">
    <tr><th style="width:24%"></th><th style="width:38%">Common 70 kW (recommended)</th><th>Panels for each flat</th></tr>
    <tr><td>Size</td><td class="good">70 kW, the whole roof working for everyone</td><td>Only 1 panel per flat fits (0.6–0.7 kW): about 900–1,030 units a year per flat</td></tr>
    <tr><td>Benefit per flat</td><td class="good">About ₹{inr(per_flat_save)} a year, every flat the same</td><td>About ₹6,300–7,200 a year; the rest of the roof still needs a separate common system</td></tr>
    <tr><td>Equipment &amp; wiring</td><td class="good">1 inverter, 1 cable, 1 net meter</td><td>84 small inverters, 84 cables down the building, 84 net meters</td></tr>
    <tr><td>Approvals</td><td class="good">1 application with MGVCL, 1 subsidy claim</td><td>84 separate applications, and an NOC from the society for each flat (the terrace is common property)</td></tr>
    <tr><td>Decision &amp; upkeep</td><td class="good">One committee decision; one system to clean, monitor and service</td><td>All 84 owners must agree and pay; 84 systems to monitor; harder to sort out when flats are sold or rented</td></tr>
  </table>
 </div>{FOOT}</div>""")

# 5 - why NRG
pages.append(f"""
<div class="page">{bar('Why NRG', 7)}
 <div class="body">
  <h2>Choose experience. Choose reliability.</h2>
  <p class="lead">Solar is a decision for the next 25 years. The company that builds it should still be there to look after it.</p>
  <div style="display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:10px">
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
        <li><b>Engineered for a 14-floor tower:</b> raised GI structure with every column inside the parapet; no panel in the cabins' shadow; walkways so every panel can be cleaned.</li>
        <li><b>End to end:</b> feasibility, engineering, installation, commissioning and net metering, by one team.</li>
        <li><b>After-sales support:</b> a dedicated team for your system, long after installation.</li>
        <li><b>Local:</b> based in GIDC Makarpura, Vadodara, a short drive from Parklane Solitaire.</li>
      </ul>
    </div>
    <div><img src="{img('c_aerial_se_wide.jpg')}" style="width:100%;height:100mm;object-fit:cover;object-position:50% 0;border-radius:10px"><div class="cap">Your tower from the south-east, 3D concept view.</div></div>
  </div>
 </div>{FOOT}</div>""")

# 6 - next steps
pages.append(f"""
<div class="page">{bar('Next steps', 8)}
 <div class="body">
  <h2>Next steps</h2>
  <p class="lead">Three simple steps to a final design and a detailed proposal.</p>
  <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px">
    <div class="card"><div style="font-size:34px;font-weight:800;color:{BLUE}">1</div><h3>Meet the committee</h3><ul><li>Go through this design together.</li><li>Note anything to change: areas to keep free, access, timing.</li></ul></div>
    <div class="card"><div style="font-size:34px;font-weight:800;color:{BLUE}">2</div><h3>Terrace visit &amp; bills</h3><ul><li>We measure the terrace and check the water tanks and cabins.</li><li>The society shares the last 12 common electricity bills.</li></ul></div>
    <div class="card"><div style="font-size:34px;font-weight:800;color:{BLUE}">3</div><h3>Detailed proposal</h3><ul><li>Final layout, savings from your real bills and the subsidy.</li><li>Price, payment terms and project timeline.</li></ul></div>
  </div>
  <div style="margin-top:16mm;background-color:{NAVY};border-radius:12px;padding:12mm 14mm;color:#fff;display:flex;align-items:center;gap:14mm">
    <div style="background:#fff;border-radius:10px;padding:6px 10px"><img src="{img('nrg-logo.png')}" style="height:20mm"></div>
    <div>
      <div style="font-size:22px;font-weight:700">Chaitanya Yardi · Director (Marketing)</div>
      <div style="font-size:15px;margin-top:4px">NRG Technologists Pvt. Ltd. · 989/6, GIDC Makarpura, Vadodara 390010</div>
      <div style="font-size:15px;margin-top:4px">Mobile +91 98246 52624 · Office +91 (0265) 2642094, 2656167</div>
      <div style="font-size:15px;margin-top:4px">cyardi@nrgtechnologists.com · nrgtechnologists.com</div>
    </div>
  </div>
  <p class="small" style="margin-top:8mm">Preliminary design for discussion. Roof sizes are taken from the building plan and will be confirmed on site. Units are estimated at 1,450 a year per kW; savings at about ₹{TARIFF:.0f} a unit; subsidy as per the PM Surya Ghar scheme for housing societies, subject to approval.</p>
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
