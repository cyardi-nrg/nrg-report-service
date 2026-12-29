# Version: v1.2 (2026-12-29) — owner: stringing is (15 + 15) × 4 — four Y pairs of two 15-module strings
# Version: v1.1 (2026-12-29) — owner: Ankit's panel layout (row groups, walkways, roof shape, pit positions); earthing 16 / 4 sq mm
# Version: v1.0 (2026-12-29) — Express Cranes (Express Eng. Con. Pvt Ltd) 75 kWp: CEIG sheets 01 SLD, 02 equipment
# layout, 03 earthing layout, drawn with the Design Lab worker's own sheet code (design-lab/worker/nrg, v1.16.2).
#   python3 make_ceig.py        → output/Express-Cranes - CEIG v1.0 - 0x ....pdf (+ .png previews)
# Inputs and where each comes from:
#   * panel layout — v1.1: as on Ankit's submitted equipment layout (v1.0 used the 3D v1 groups L1–L4 of 5 rows × 6):
#     120 × Adani 625 Wp landscape on the south shed, gable roof, ridge east–west, 10°
#   * roof size 15,807 × 2 × 15,871 mm, site location, inverter (GoodWe GW60KS-MT) and module values, cable lengths,
#     LA range 85 m, "no DG set" — from the sheets already submitted to CEIG for this site (Nov 2026)
#   * positions of the inverter, LT panel and earth pits are indicative (marked on the sheets) — verify on site
import math, os, sys, types
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'design-lab', 'worker'))
from shapely.geometry import Polygon
from nrg import sld, ceigplan

VERSION = 'v1.2'
OUT = os.path.join(HERE, 'output')
os.makedirs(OUT, exist_ok=True)

# ---- roof and panels (plan, metres; x east, y south; north up) — measured off Ankit's submitted equipment layout:
# the shed is 15,807 mm wide at the north and south ends and about 1 m wider each side at the ridge; each face is
# 15,871 mm; each face carries 10 rows × 6 landscape modules, split by 310 mm walkways into row groups of
# 2 | 4 | 2 | 2 (north face) and 2 | 2 | 4 | 2 (south face); a walkway also runs down the west side
RW, FACE, BULGE = 15.807, 15.8715, 1.0
ML, MW, GAP, WGAP, TILT = 2.279, 1.134, 0.02, 0.62, 10.0
cosA = math.cos(math.radians(TILT))
pw, pd = ML, MW * cosA
gw = 6 * pw + 5 * GAP
u0 = RW - 0.93 - gw


class Mod:
    def __init__(s, x, y):
        s.corners = [(x, y), (x + pw, y), (x + pw, y + pd), (x, y + pd)]


arrays, walk_y = [], []
for facing, y_start, groups in (('N', 0.97, (2, 4, 2, 2)), ('S', FACE + 1.49, (2, 2, 4, 2))):
    y, mods = y_start, []
    for gi, rows in enumerate(groups):
        for r in range(rows):
            mods += [Mod(u0 + c * (pw + GAP), y) for c in range(6)]
            y += pd + GAP
        if gi < len(groups) - 1:
            walk_y.append(y - GAP + WGAP / 2)
            y += WGAP - GAP
    arrays.append({'_mods': mods, 'name': facing, 'face': facing, 'facing': facing, 'tilt': TILT, 'modules': 60,
                   'countLabel': '10 X 6 = 60 MODULES', 'y0': y_start, 'y1': y - GAP})

INV = (RW + 2.1, 2 * FACE - 0.3)                       # under the shed, south-east corner (as on Ankit's sheet)
PIT_Y = 2 * FACE + 3.2
pits = [('EP-3 (LA)', (RW - 13.1, PIT_Y)), ('EP-2 (AC)', (RW - 8.2, PIT_Y)), ('EP-1 (DC)', (RW - 3.7, PIT_Y))]
LA = (RW - 7.8, FACE)
xw = u0 - 0.35
items = {
    'walkways': [((u0, wy), (u0 + gw, wy)) for wy in walk_y] + [((xw, walk_y[0]), (xw, walk_y[-1]))],
    'trays': [[(u0 + gw, arrays[0]['y0']), (RW - 0.45, arrays[0]['y0']), (RW - 0.45, INV[1]), INV]],
    'earth': [[(xw - 0.3, arrays[0]['y0']), (xw - 0.3, 2 * FACE - 0.4), (pits[2][1][0], 2 * FACE - 0.4), pits[2][1]],
              [(INV[0], INV[1] + 0.6), (INV[0], PIT_Y - 1.2), (pits[1][1][0], PIT_Y - 1.2), pits[1][1]]],
    'la_runs': [[LA, (0.3, FACE), (0.3, PIT_Y - 1.6), (pits[0][1][0], PIT_Y - 1.6), pits[0][1]]],
    'la': [LA], 'pits': pits, 'meter': (INV[0] + 4.0, INV[1] - 3.0), 'la_range_m': 85.0,
    'earth_m': 60, 'la_m': 45, 'la_n': 1, 'ac_m': 5, 'total_kw': 60, 'walk_m': 0, 'tray_m': 0,
}
roof = Polygon([(0, 0), (RW, 0), (RW + BULGE, FACE), (RW, 2 * FACE), (0, 2 * FACE), (-BULGE, FACE)])
site = types.SimpleNamespace(roofs=[{'poly': roof, 'dimW': '15,807 MM (NORTH & SOUTH ENDS)', 'dimH': '2 X 15,871 MM (EACH FACE)'}], inverter=INV, obstacles=[])

# ---- electrical (owner, v1.2): (15 + 15) × 4 — four Y pairs, each two strings of 15 modules joined by a Y-connector
# on the roof, one 6 sq mm home run per pair to MPPT 1–4 (4 in / 4 out DCDB); MPPT 5 and 6 spare.
# (v1.0–1.1 drew 6 strings of 20, one per MPPT.)
strings = [{'id': f'Y{i + 1}-{ab}', 'n': 15, 'inverter': 1, 'mppt': i + 1, 'input': 1, 'pair': f'Y{i + 1}', 'vdPct': 1.0, 'sq': 4}
           for i in range(4) for ab in 'AB']
PAIRS = [{'id': f'Y{i + 1}', 'homeSq': 6} for i in range(4)]
inv = {'model': 'GW60KS-MT', 'make': 'GOODWE', 'acKw': 60, 'count': 1, 'vmax': 1100, 'mpptMin': 200, 'mpptMax': 950, 'mppts': 6, 'inputsPerMppt': 2,
       'imaxPerMppt': 30, 'iscMaxPerMppt': 38, 'iacMax': 96}
mod = {'name': 'ADANI 625 Wp', 'voc': 49.73, 'vmp': 41.45, 'isc': 13.70, 'imp': 13.16, 'tcVoc': -0.25}
tc = mod['tcVoc'] / 100
limits = {'vocCold': mod['voc'] * (1 + tc * (5 - 25)), 'vmpHot': mod['vmp'] * (1 + tc * (70 - 25)), 'vmpCold': mod['vmp'] * (1 + tc * (5 - 25))}
info = {'client': 'EXPRESS ENG. CON. PVT LTD', 'epc': 'NRG TECHNOLOGISTS PVT LTD', 'epc_addr': '989/6, GIDC Makarpura, Vadodara',
        'title': '75.00 kWp (DC)_ROOFTOP SOLAR PLANT', 'date': '29-12-26', 'paper': 'A3', 'version': f'1.16.2 · Express Cranes CEIG {VERSION}',
        'generated': '29-12-2026', 'file': 'Express-Cranes'}
system = [('SITE LOCATION', '22.245145, 73.180143'), ('DC CAPACITY', '75.00 kWp'), ('TOTAL PLANT CAPACITY (AC)', '60 kW'), ('DC / AC RATIO', '1.25'),
          ('MODULE CAPACITY', '625 Wp (ADANI)'), ('MODULE DIMENSION (L X W X H)', '2279 X 1133 X 35 mm'), ('TOTAL PV MODULES', '120 Nos.'),
          ('INVERTER CAPACITY', '60 kW (GOODWE GW60KS-MT) 1 No.'), ('AZIMUTH / TILT', 'NORTH & SOUTH FACE, 10° (ROOF SLOPE)')]
d = {'lt': {'gridV': 415}, 'info': info, 'system': system, 'site': site, 'arrays': arrays, 'items': items, 'inverter': inv, 'module': mod, 'rates': {},
     'strings': strings, 'pairs': PAIRS, 'limits': limits, 'kwp': 75.0, 'modules': 120, 'wp': 625, 'acCableM': 5, 'invAcdbM': 10,
     'option': 'Express Cranes', 'sheet': '01 OF 03', 'sheet02': '02 OF 03', 'sheet03': '03 OF 03'}
docs = [('01 SLD', sld.sheet_sld(d)), ('02 Equipment layout', ceigplan.sheet_equipment(d)), ('03 Earthing layout', ceigplan.sheet_earthing(d))]

from playwright.sync_api import sync_playwright
exe = os.environ.get('CHROMIUM') or None
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=exe, args=['--no-sandbox']) if exe else p.chromium.launch()
    for name, doc in docs:
        base = os.path.join(OUT, f'Express-Cranes - CEIG {VERSION} - {name}')
        pg = b.new_page(viewport={'width': 1680, 'height': 1188}, device_scale_factor=1.2)
        pg.set_content(doc, wait_until='load')
        pg.screenshot(path=base + '.png', full_page=True)
        pg.pdf(path=base + '.pdf', width='420mm', height='297mm', print_background=True, margin={'top': '0', 'right': '0', 'bottom': '0', 'left': '0'})
        pg.close()
        print('wrote', base + '.pdf')
    b.close()
z = sld.sizing(d)
print({k: z[k] for k in ('br_inv', 'br_main', 'sq_i', 'sq_m', 'amp_m', 'vd_ac')})
