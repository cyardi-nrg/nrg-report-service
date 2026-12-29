# Version: v1.0 (2026-12-29) — Express Cranes (Express Eng. Con. Pvt Ltd) 75 kWp: CEIG sheets 01 SLD, 02 equipment
# layout, 03 earthing layout, drawn with the Design Lab worker's own sheet code (design-lab/worker/nrg, v1.16.1).
#   python3 make_ceig.py        → output/Express-Cranes - CEIG v1.0 - 0x ....pdf (+ .png previews)
# Inputs and where each comes from:
#   * panel layout — owner-approved 3D v1 (../README.md): 120 × Adani 625 Wp landscape on the south shed, gable roof,
#     ridge east–west, 10°; four groups L1–L4 of 5 rows × 6, 0.6 m walkway gap between the groups of a face
#   * roof size 15,807 × 2 × 15,871 mm, site location, inverter (GoodWe GW60KS-MT) and module values, cable lengths,
#     LA range 85 m, "no DG set" — from the sheets already submitted to CEIG for this site (Nov 2026)
#   * positions of the inverter, LT panel and earth pits are indicative (marked on the sheets) — verify on site
import math, os, sys, types
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'design-lab', 'worker'))
from shapely.geometry import Polygon
from nrg import sld, ceigplan

VERSION = 'v1.0'
OUT = os.path.join(HERE, 'output')
os.makedirs(OUT, exist_ok=True)

# ---- roof (plan, metres; x east, y south; north up)
RW, FACE = 15.807, 15.8715
ML, MW, GAP, WALK, TILT = 2.279, 1.134, 0.02, 0.6, 10.0
cosA = math.cos(math.radians(TILT))
pw, pd = ML, MW * cosA
gw, gd = 6 * pw + 5 * GAP, 5 * pd + 4 * GAP
u0 = (RW - gw) / 2


class Mod:
    def __init__(s, x, y):
        s.corners = [(x, y), (x + pw, y), (x + pw, y + pd), (x, y + pd)]


arrays = []
for f, (h0, facing) in enumerate(((0.0, 'N'), (FACE, 'S'))):
    s0 = h0 + (FACE - (2 * gd + WALK * cosA)) / 2
    for g, y0 in enumerate((s0, s0 + gd + WALK * cosA)):
        mods = [Mod(u0 + c * (pw + GAP), y0 + r * (pd + GAP)) for r in range(5) for c in range(6)]
        arrays.append({'_mods': mods, 'name': f'L{2 * f + g + 1}', 'face': facing, 'facing': facing, 'tilt': TILT, 'modules': 30, 'y0': y0})

INV = (RW + 1.6, 2 * FACE - 1.0)                       # under the shed, south-east corner (indicative)
PIT_Y = 2 * FACE + 3.0
pits = [('EP-3 (LA)', (INV[0] - 6.0, PIT_Y)), ('EP-1 (DC)', (INV[0] - 3.0, PIT_Y)), ('EP-2 (AC)', (INV[0], PIT_Y))]
LA = (RW / 2, FACE)
xw = u0 - 0.5
items = {
    'walkways': [((u0, a['y0'] + gd + WALK * cosA / 2), (u0 + gw, a['y0'] + gd + WALK * cosA / 2)) for a in arrays[::2]]
                + [((u0, FACE), (u0 + gw, FACE)), ((xw, arrays[0]['y0']), (xw, arrays[3]['y0'] + gd))],
    'trays': [[(u0 + gw, arrays[0]['y0']), (RW - 0.4, arrays[0]['y0']), (RW - 0.4, INV[1]), INV]],
    'earth': [[(xw, arrays[0]['y0']), (xw, 2 * FACE - 0.4), (pits[1][1][0], 2 * FACE - 0.4), pits[1][1]]],
    'la_runs': [[LA, (0.4, FACE), (0.4, PIT_Y), pits[0][1]]],
    'la': [LA], 'pits': pits, 'meter': (INV[0] + 4.0, INV[1] - 3.0), 'la_range_m': 85.0,
    'earth_m': 55, 'la_m': 45, 'la_n': 1, 'ac_m': 5, 'total_kw': 60, 'walk_m': 0, 'tray_m': 0,
}
site = types.SimpleNamespace(roofs=[{'poly': Polygon([(0, 0), (RW, 0), (RW, 2 * FACE), (0, 2 * FACE)])}], inverter=INV, obstacles=[])

# ---- electrical: 6 strings of 20, one per MPPT
strings = [{'id': f'S{i + 1}', 'n': 20, 'inverter': 1, 'mppt': i + 1, 'input': 1, 'pair': None, 'vdPct': 1.0, 'sq': 6} for i in range(6)]
inv = {'model': 'GW60KS-MT', 'make': 'GOODWE', 'acKw': 60, 'count': 1, 'vmax': 1100, 'mpptMin': 200, 'mpptMax': 950, 'mppts': 6, 'inputsPerMppt': 2,
       'imaxPerMppt': 30, 'iscMaxPerMppt': 38, 'iacMax': 96}
mod = {'name': 'ADANI 625 Wp', 'voc': 49.73, 'vmp': 41.45, 'isc': 13.70, 'imp': 13.16, 'tcVoc': -0.25}
tc = mod['tcVoc'] / 100
limits = {'vocCold': mod['voc'] * (1 + tc * (5 - 25)), 'vmpHot': mod['vmp'] * (1 + tc * (70 - 25)), 'vmpCold': mod['vmp'] * (1 + tc * (5 - 25))}
info = {'client': 'EXPRESS ENG. CON. PVT LTD', 'epc': 'NRG TECHNOLOGISTS PVT LTD', 'epc_addr': '989/6, GIDC Makarpura, Vadodara',
        'title': '75.00 kWp (DC)_ROOFTOP SOLAR PLANT', 'date': '29-12-26', 'paper': 'A3', 'version': f'1.16.1 · Express Cranes CEIG {VERSION}',
        'generated': '29-12-2026', 'file': 'Express-Cranes'}
system = [('SITE LOCATION', '22.245145, 73.180143'), ('DC CAPACITY', '75.00 kWp'), ('TOTAL PLANT CAPACITY (AC)', '60 kW'), ('DC / AC RATIO', '1.25'),
          ('MODULE CAPACITY', '625 Wp (ADANI)'), ('MODULE DIMENSION (L X W X H)', '2279 X 1133 X 35 mm'), ('TOTAL PV MODULES', '120 Nos.'),
          ('INVERTER CAPACITY', '60 kW (GOODWE GW60KS-MT) 1 No.'), ('AZIMUTH / TILT', 'NORTH & SOUTH FACE, 10° (ROOF SLOPE)')]
d = {'lt': {'gridV': 415}, 'info': info, 'system': system, 'site': site, 'arrays': arrays, 'items': items, 'inverter': inv, 'module': mod, 'rates': {},
     'strings': strings, 'pairs': [], 'limits': limits, 'kwp': 75.0, 'modules': 120, 'wp': 625, 'acCableM': 5, 'invAcdbM': 10,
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
