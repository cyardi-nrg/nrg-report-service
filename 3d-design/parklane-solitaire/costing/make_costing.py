# make_costing.py v1.0 (2026-12-27) — Parklane Solitaire: detailed BOM + costing + margin (OWNER ONLY)
# Quantities come from the approved layout (src/walk v1.2.json = step 3 v1.2 / 3D v1.0): panels, tables, every leg.
# Rates come from the NRG SolarConnect app (Supabase), pulled 27-Dec-2026:
#   purchase bills (last purchase), bom_panel_cost_rates, material_rate_bank, bom_component_rates,
#   quote_panel_rates / quote_kw_band_rates / quote_structure_height_rates (selling side).
# Anything the app does not have is marked ASSUMPTION in the sheet.
# Output: "Parklane Solitaire - BOM and costing v1.0.xlsx" (rates sheet drives every amount by formula).
#   python make_costing.py
import json, math, os
from collections import defaultdict
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

VER = 'v1.0'
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(HERE, f'Parklane Solitaire - BOM and costing {VER}.xlsx')
L = json.load(open(os.path.join(ROOT, 'src', 'walk v1.2.json')))

TILT = math.radians(10)
LOW = L['low']                 # lowest panel edge above terrace, m (3.0)
SLOPE = 2.382                  # panel long side (portrait), m
PURLIN_D, RAFTER_D = 0.040, 0.072
ROOF_H = 45.6                  # terrace height (14 floors) — for cable / earthing down-runs


def geometry(key):
    o = L[key]; pw, pd = o['pw'], o['pd']
    tables = []                                            # each: rows [(v, [u...])]
    for bn, b in o['blocks'].items():
        for t in b['tables']:
            tables.append({'block': bn, 'rows': [(v, sorted(us)) for v, us in t]})
    # purlins: 2 per contiguous run of panels in each row
    purlin_m, runs_n = 0.0, 0
    for t in tables:
        for v, us in t['rows']:
            runs = [[us[0], us[0]]]
            for u in us[1:]:
                if u - runs[-1][1] > pw + 0.05: runs.append([u, u])
                else: runs[-1][1] = u
            for a, b in runs:
                purlin_m += 2 * ((b + pw - a) + 0.10); runs_n += 1
    # legs -> table/row by v (leg sits under the middle of its row)
    legs = o['legs']; frames = defaultdict(list)
    leg_m = 0.0
    for x, y in legs:
        hit = None
        for ti, t in enumerate(tables):
            for ri, (v, us) in enumerate(t['rows']):
                if abs(y - (v + pd / 2)) < 0.3 and min(us) - 0.6 <= x <= max(us) + pw + 0.6:
                    hit = (ti, ri); break
            if hit: break
        assert hit, (key, x, y)
        ti, ri = hit
        v0 = tables[ti]['rows'][0][0]
        z_mid = LOW + (tables[ti]['rows'][ri][0] - v0 + pd / 2) * math.tan(TILT)
        leg_m += z_mid - PURLIN_D - RAFTER_D
        # frame = legs of one table within 0.3 m east-west
        fk = None
        for (tj, fx) in list(frames):
            if tj == ti and abs(fx - x) < 0.3: fk = (tj, fx); break
        frames[fk or (ti, x)].append(ri)
    rafter_m = sum((max(r) - min(r) + 1) * SLOPE + 0.04 for r in frames.values())
    return dict(panels=o['total'], wp=o['wp'] * 1000, legs=len(legs), frames=len(frames), tables=len(tables),
                leg_m=leg_m, rafter_m=rafter_m, purlin_m=purlin_m, runs=runs_n,
                table_run_m=sum(max(max(us) for _, us in t['rows']) + pw - min(min(us) for _, us in t['rows']) for t in tables))


G = {'625': geometry('625_one'), '710': geometry('710_one')}

# ---------------------------------------------------------------- rates (code, item, rate, unit, source, assumption?)
RATES = [
    # panels — ex-GST purchase
    ('P625', 'Panel 625 Wp DCR — Adani (₹/Wp)', 24.80, '₹/Wp', 'App bom_panel_cost_rates: supplier note 23-Nov-2026 (Adani 600-635 Wp DCR)', False),
    ('P710', 'Panel 710 Wp DCR — Waaree (₹/Wp)', 24.00, '₹/Wp', 'App purchase bill 07-Dec-2026: Waaree 710 Wp DCR ₹17,040 each = ₹24.00/Wp', False),
    ('P710A', 'Panel 710-725 Wp DCR — Avaada (₹/Wp), cheaper option', 23.00, '₹/Wp', 'App purchase bill 04-Dec-2026 (Golden Rays): Avaada 725 Wp DCR ₹16,675 = ₹23.00/Wp', False),
    # inverter
    ('INV70', 'Inverter 70 kW 3-ph — Solaryaan', 176000, '₹/nos', 'App material_rate_bank 05-Sep-2026 (no invoice yet for 70 kW)', False),
    ('INVG60', 'Inverter 60 kW 3-ph — GoodWe (alternative)', 178000, '₹/nos', 'App purchase bill 01-Dec-2026 (Accura Trade Link)', False),
    # structure
    ('GI_KG', 'GI pipe (pre-galvanised SHS) — ₹ per kg', 82.0, '₹/kg', 'ASSUMPTION — no GI pipe invoice in the app; rate bank 05-Sep ₹80.60, rates master 07-Jul ₹82-83', True),
    ('KG72', '72×72×2 SHS — kg per metre', 4.396, 'kg/m', 'Section weight (same as Lilleria structure weight v1.0)', False),
    ('KG40', '40×40×2 SHS — kg per metre', 2.386, 'kg/m', 'Section weight', False),
    ('FAB_KG', 'Structure fabrication + erection labour — ₹ per kg', 15.0, '₹/kg', 'ASSUMPTION — site welding at 3-4 m height; confirm with fabricator', True),
    ('BPLATE', 'Base plate 300×300×5 mm', 360, '₹/nos', 'Rates master 07-Jul-2026', False),
    ('ANCHOR', 'Anchor fastener', 15, '₹/nos', 'App bom_component_rates 23-Nov-2026', False),
    ('RESLA', 'Rebar chemical (1 tube per 2 legs)', 500, '₹/tube', 'App bom_component_rates 23-Nov-2026', False),
    ('JCLAMP', 'J clamp (4 per panel)', 14, '₹/nos', 'App bom_component_rates 23-Nov-2026', False),
    ('PAINT', 'Zinc / aluminium paint for weld joints (200 ml)', 110, '₹/nos', 'App purchase bill 14-Dec-2026 (Pradeep Hardware)', False),
    # DC side
    ('DC4', 'DC solar cable 4 sq mm Cu (red + black)', 58, '₹/m', 'Owner rate Oct-2026 (Jain Granite BOM); rates master ₹55', False),
    ('MC4', 'MC4 connector pair', 40, '₹/set', 'Rates master 07-Jul-2026', False),
    ('DCDB6', 'DCDB 6 in 6 out', 12100, '₹/nos', 'App material_rate_bank 05-Sep-2026', False),
    ('DCDB1', 'DCDB 1 in 1 out (7th string)', 2060, '₹/nos', 'App material_rate_bank 05-Sep-2026', False),
    ('TRAY', 'Cable tray 6" GI with cover (terrace)', 350, '₹/m', 'Rates master 07-Jul-2026', False),
    ('COND', 'Conduit 25 mm', 20.41, '₹/m', 'App purchase bill 09-Dec-2026 (Green Electricals)', False),
    # AC side
    ('ACDB70', 'ACDB 61-80 kW', 59340, '₹/nos', 'App material_rate_bank 05-Sep-2026', False),
    ('AC95', 'AC cable 95 sq mm 3.5-core Al armoured', 540, '₹/m', 'ASSUMPTION — app has 50 sq mm ₹326 and 120 sq mm ₹706 (Sep); 95 sq mm interpolated', True),
    ('ACLUG', 'AC lugs + glands set (95 sq mm)', 2500, '₹/set', 'ASSUMPTION', True),
    ('RISER', 'Clamps / saddles for the riser down the building (1 per m)', 25, '₹/nos', 'ASSUMPTION', True),
    # earthing / LA
    ('EKIT', 'Earthing kit — copper bonded 1.5 m', 1400, '₹/nos', 'App purchase bill 18-Dec-2026 (Shyam Trading)', False),
    ('EBAG', 'Bentonite bag 10 kg (3 per pit)', 100, '₹/nos', 'App purchase bill 18-Dec-2026 (Shyam Trading)', False),
    ('ECOVER', 'Earth pit cover', 400, '₹/nos', 'Rates master 07-Jul-2026', False),
    ('E4', 'Structure / panel earthing 4 sq mm Cu', 51, '₹/m', 'Rates master 07-Jul-2026', False),
    ('E16AL', 'Earth down-conductor 16 sq mm Al (roof to pits)', 17.10, '₹/m', 'App purchase bill 15-Dec-2026 (Green Feeds)', False),
    ('E25AL', 'LA down-conductor 25 sq mm Al', 26.98, '₹/m', 'App purchase bill 14-Dec-2026 (Kanbery)', False),
    ('LA', 'Lightning arrestor with spike + stand', 3000, '₹/nos', 'Rates master (₹1,500 + ₹1,500)', False),
    # labour, services
    ('INSTALL', 'Installation labour (panels, cabling, commissioning)', 1500, '₹/kW', 'Rates master 07-Jul-2026', False),
    ('LIFT', 'Lifting material to the 14th-floor terrace', 15000, '₹/job', 'ASSUMPTION — society lift / chain pulley; crane would be more', True),
    ('TRANS', 'Transport (several trips)', 8000, '₹/job', 'ASSUMPTION (rates master ₹1,000 is for small homes)', True),
    ('LIAISON', 'Net-metering / CEI drawing approval and liaison', 15000, '₹/job', 'ASSUMPTION', True),
    ('SUNDRY', 'Consumables (cable ties, tape, glands, screws, saddles)', 12000, '₹/job', 'ASSUMPTION (9-project BOM average)', True),
    ('CMC', 'Provision: 5-year maintenance (PM Surya Ghar asks the vendor for it)', 1000, '₹/kW', 'ASSUMPTION — visits + small spares over 5 years', True),
    ('CONT', 'Contingency on materials', 0.02, 'factor', 'ASSUMPTION 2%', True),
    # selling side (app quote engine, ex-GST)
    ('S_P625', 'List price panel Adani 600-630 W DCR', 27.50, '₹/W', 'App quote_panel_rates 17-Oct-2026', False),
    ('S_P710', 'List price panel 700-720 W DCR (Avaada band)', 24.50, '₹/W', 'App quote_panel_rates 21-Aug-2026 (no Waaree 710 band in the app)', False),
    ('S_ABOVE', '50-100 kW band: "above panel"', 7.00, '₹/W', 'App quote_kw_band_rates 21-Aug-2026', False),
    ('S_MARGIN', '50-100 kW band: margin', 4.00, '₹/W', 'App quote_kw_band_rates', False),
    ('S_DISC', '50-100 kW band: discount allowed', 4.00, '₹/W', 'App quote_kw_band_rates', False),
    ('S_STR3', 'Structure 3 m height — list price', 4500, '₹/kW', 'App quote_structure_height_rates', False),
    ('SUBSIDY', 'PM Surya Ghar subsidy, housing society common use', 18000, '₹/kW', 'As used in the app quotes (Sharnam, Pratham Bluet); verify current scheme', False),
    ('GST', 'GST on the system (70% goods @5% + 30% services @18%)', 0.089, 'factor', 'Rates master', False),
]
R = {r[0]: r for r in RATES}

# ---------------------------------------------------------------- scenarios
SCN = [
    ('A', '70 kW common — 625 Wp Adani', '625', 112, 'P625', 'S_P625'),
    ('B', '70 kW common — 710 Wp Waaree', '710', 99, 'P710', 'S_P710'),
    ('C', 'Roof maximum — 625 Wp (117)', '625', 117, 'P625', 'S_P625'),
    ('D', 'Roof maximum — 710 Wp (102)', '710', 102, 'P710', 'S_P710'),
]


def strings(n): return math.ceil(n / 18)          # ~16-18 panels per string on a 1100 V inverter


def bom_lines(sz, n):
    g = G[sz]; kwp = n * g['wp'] / 1000; s = strings(n)
    knee_m = g['legs'] * 2 * 0.9                      # two 0.9 m knee braces per leg (rafter + purlin side)
    dc_m = math.ceil((s * 2 * 32 + s * 8) / 10) * 10  # + and − home runs (~32 m avg on the C roof) + jumpers
    lines = [
        ('1. Solar panels', [
            (f'Solar panel {g["wp"]:.0f} Wp DCR', n, 'nos', f'=Rates!{{P}}*{g["wp"]:.0f}', 'PANEL'),
        ]),
        ('2. Inverter', [
            ('Inverter 70 kW 3-phase (Solaryaan)', 1, 'nos', '=Rates!{INV70}', None),
        ]),
        ('3. GI structure (3 m, one leg per row, rafters ~2.5-3 m apart)', [
            (f'Legs 72×72×2 SHS — {g["legs"]} legs, {g["leg_m"]:.1f} m', round(g['leg_m'] * R['KG72'][2], 1), 'kg', '=Rates!{GI_KG}', None),
            (f'Rafters 72×72×2 SHS — {g["frames"]} frames, {g["rafter_m"]:.1f} m', round(g['rafter_m'] * R['KG72'][2], 1), 'kg', '=Rates!{GI_KG}', None),
            (f'Purlins 40×40×2 SHS — {g["purlin_m"]:.1f} m (2 per panel row)', round(g['purlin_m'] * R['KG40'][2], 1), 'kg', '=Rates!{GI_KG}', None),
            (f'Knee braces 40×40×2 SHS — {knee_m:.0f} m (no cross bracing)', round(knee_m * R['KG40'][2], 1), 'kg', '=Rates!{GI_KG}', None),
            ('Cleats, bolts, wastage (+5% of steel)', None, 'kg', '=Rates!{GI_KG}', 'STEEL5'),
            ('Fabrication + erection labour', None, 'kg', '=Rates!{FAB_KG}', 'STEELALL'),
            ('Base plate 300×300×5', g['legs'], 'nos', '=Rates!{BPLATE}', None),
            ('Anchor fasteners (4 per leg)', g['legs'] * 4, 'nos', '=Rates!{ANCHOR}', None),
            ('Rebar chemical (1 per 2 legs)', math.ceil(g['legs'] / 2), 'tube', '=Rates!{RESLA}', None),
            ('J clamps (4 per panel)', n * 4, 'nos', '=Rates!{JCLAMP}', None),
            ('Zinc paint for joints', 15, 'nos', '=Rates!{PAINT}', None),
        ]),
        ('4. DC side', [
            (f'DC cable 4 sq mm Cu — {s} strings', dc_m, 'm', '=Rates!{DC4}', None),
            ('MC4 connector pairs', s * 2 + 10, 'set', '=Rates!{MC4}', None),
            ('DCDB 6 in 6 out', 1, 'nos', '=Rates!{DCDB6}', None),
            ('DCDB 1 in 1 out (if 7 strings)', 1 if s > 6 else 0, 'nos', '=Rates!{DCDB1}', None),
            ('Cable tray on terrace (home runs along the C)', 40, 'm', '=Rates!{TRAY}', None),
            ('Conduit 25 mm (table to tray)', 120, 'm', '=Rates!{COND}', None),
        ]),
        ('5. AC side', [
            ('ACDB 61-80 kW', 1, 'nos', '=Rates!{ACDB70}', None),
            ('AC cable 95 sq mm Al armd — terrace to meter room (45.6 m + 35 m)', 80, 'm', '=Rates!{AC95}', None),
            ('Lugs + glands', 1, 'set', '=Rates!{ACLUG}', None),
            ('Riser clamps down the building', 50, 'nos', '=Rates!{RISER}', None),
        ]),
        ('6. Earthing and lightning', [
            ('Earth pits — copper bonded kit (2 DC + 1 AC)', 3, 'nos', '=Rates!{EKIT}', None),
            ('Bentonite bags (3 per pit)', 9, 'nos', '=Rates!{EBAG}', None),
            ('Pit covers', 3, 'nos', '=Rates!{ECOVER}', None),
            ('Structure / panel earthing 4 sq mm Cu (2 m per panel)', n * 2, 'm', '=Rates!{E4}', None),
            ('Earth down-conductors 16 sq mm Al (2 runs × 60 m)', 120, 'm', '=Rates!{E16AL}', None),
            ('Lightning arrestors (C-shaped roof: 2)', 2, 'nos', '=Rates!{LA}', None),
            ('LA down-conductor 25 sq mm Al', 60, 'm', '=Rates!{E25AL}', None),
        ]),
        ('7. Labour, services and provisions', [
            ('Installation labour', round(kwp, 2), 'kW', '=Rates!{INSTALL}', None),
            ('Lifting to the terrace', 1, 'job', '=Rates!{LIFT}', None),
            ('Transport', 1, 'job', '=Rates!{TRANS}', None),
            ('Net-metering / CEI approval, liaison', 1, 'job', '=Rates!{LIAISON}', None),
            ('Consumables', 1, 'job', '=Rates!{SUNDRY}', None),
            ('5-year maintenance provision', round(kwp, 2), 'kW', '=Rates!{CMC}', None),
        ]),
    ]
    return lines, kwp, s


# ---------------------------------------------------------------- workbook
NAVY = '1F3B73'
thin = Side(style='thin', color='B7C0D0'); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
HFILL = PatternFill('solid', fgColor=NAVY); SFILL = PatternFill('solid', fgColor='E8EDF6')
YFILL = PatternFill('solid', fgColor='FFF4C2'); AFILL = PatternFill('solid', fgColor='FCE4D6')
TFILL = PatternFill('solid', fgColor='DDEBF7'); GFILL = PatternFill('solid', fgColor='E2F0D9')
WF = Font(color='FFFFFF', bold=True); B = Font(bold=True)
INR = '#,##0;[Red]-#,##0'; INR2 = '#,##0.00'

wb = Workbook()
# --- Rates
wr = wb.active; wr.title = 'Rates'
wr.append([f'Parklane Solitaire — rates used ({VER}, 27-Dec-2026) · OWNER ONLY · change a yellow cell and every sheet updates'])
wr['A1'].font = Font(bold=True, size=13, color=NAVY)
wr.append(['Orange rows = ASSUMPTION (no invoice / app rate yet). All purchase rates are ex-GST (input GST is set off).'])
wr.append([]); wr.append(['Code', 'Item', 'Rate', 'Unit', 'Source'])
for c in wr[4]: c.font = WF; c.fill = HFILL
REF = {}
for code, item, rate, unit, src, asm in RATES:
    wr.append([code, item, rate, unit, src]); r = wr.max_row
    REF[code] = f'$C${r}'
    wr.cell(r, 3).fill = YFILL
    if asm:
        for col in (1, 2, 4, 5): wr.cell(r, col).fill = AFILL
    wr.cell(r, 3).number_format = '0.000' if rate < 1 else ('#,##0.00' if rate < 100 else '#,##0')
for col, w in zip('ABCDE', (10, 58, 12, 9, 92)): wr.column_dimensions[col].width = w
wr.freeze_panes = 'A5'

SUMMARY = {}
for key, title, sz, n, pcode, scode in SCN:
    ws = wb.create_sheet(f'BOM {key}')
    lines, kwp, s = bom_lines(sz, n)
    g = G[sz]
    ws.append([f'Parklane Solitaire — BOM {key}: {title} · {n} × {g["wp"]:.0f} Wp = {kwp:.2f} kWp · {VER} · OWNER ONLY'])
    ws['A1'].font = Font(bold=True, size=13, color=NAVY)
    ws.append([f'{g["tables"]} tables · {g["frames"]} frames · {g["legs"]} legs · {s} strings · lowest panel edge 3.0 m, 10° south · quantities from walk v1.2.json'])
    ws.append([])
    ws.append(['Item', 'Qty', 'Unit', 'Rate (₹)', 'Amount (₹)'])
    for c in ws[4]: c.font = WF; c.fill = HFILL
    steel_rows, sec_tot, amt_rows = [], [], []
    for sec, items in lines:
        ws.append([sec]); r0 = ws.max_row
        for col in range(1, 6): ws.cell(r0, col).fill = SFILL
        ws.cell(r0, 1).font = B
        first = None
        for item, qty, unit, rate, tag in items:
            ws.append([item, qty, unit, None, None]); r = ws.max_row
            first = first or r
            if tag == 'PANEL':
                ws.cell(r, 4).value = f'=Rates!{REF[pcode]}*{g["wp"]:.0f}'
            else:
                ws.cell(r, 4).value = '=Rates!' + rate.split('!')[1].format(**REF)
            if unit == 'kg' and tag is None: steel_rows.append(r)
            if tag == 'STEEL5':
                ws.cell(r, 2).value = '=ROUND(0.05*(' + '+'.join(f'B{x}' for x in steel_rows) + '),1)'
                steel_rows.append(r)
            if tag == 'STEELALL':
                ws.cell(r, 2).value = '=' + '+'.join(f'B{x}' for x in steel_rows)
            ws.cell(r, 5).value = f'=B{r}*D{r}'
            ws.cell(r, 2).number_format = '#,##0.##'; ws.cell(r, 4).number_format = INR2; ws.cell(r, 5).number_format = INR
            amt_rows.append(r)
        ws.cell(r0, 5).value = f'=SUM(E{first}:E{ws.max_row})'; ws.cell(r0, 5).number_format = INR; ws.cell(r0, 5).font = B
        sec_tot.append(r0)
    ws.append([])
    ws.append(['Materials + labour (sum of sections)', None, None, None, '=' + '+'.join(f'E{x}' for x in sec_tot)]); rS = ws.max_row
    mat = '+'.join(f'E{x}' for x in sec_tot[:6])
    ws.append(['Contingency on materials', None, None, f'=Rates!{REF["CONT"]}', f'=D{rS+1}*({mat})']); rC = ws.max_row
    ws.append(['TOTAL NRG COST (ex-GST)', None, None, None, f'=E{rS}+E{rC}']); rT = ws.max_row
    ws.append(['NRG cost per kWp (ex-GST)', None, None, None, f'=E{rT}/{kwp:.4f}']); rK = ws.max_row
    ws.append(['Structure steel, total kg', None, None, None, '=' + '+'.join(f'B{x}' for x in steel_rows)]); rKG = ws.max_row
    for r in (rS, rC, rT, rK, rKG):
        ws.cell(r, 1).font = B; ws.cell(r, 5).font = B; ws.cell(r, 5).number_format = INR
        for col in range(1, 6): ws.cell(r, col).fill = TFILL
    ws.cell(rC, 4).number_format = '0%'
    for col, w in zip('ABCDE', (66, 11, 7, 13, 15)): ws.column_dimensions[col].width = w
    ws.freeze_panes = 'A5'
    SUMMARY[key] = dict(title=title, sheet=ws.title, kwp=kwp, n=n, wp=g['wp'], total=f"'{ws.title}'!E{rT}",
                        sections=[f"'{ws.title}'!E{x}" for x in sec_tot], cont=f"'{ws.title}'!E{rC}", scode=scode,
                        kg=f"'{ws.title}'!E{rKG}")

# --- Summary + margin
sm = wb.create_sheet('Summary & margin', 0)
sm.append([f'Parklane Solitaire, Vishwamitri Rd — BOM, cost and margin {VER} (27-Dec-2026) · OWNER ONLY — never send to the client'])
sm['A1'].font = Font(bold=True, size=14, color=NAVY)
sm.append(['All figures ex-GST unless the row says incl. GST. Rates: NRG SolarConnect app (purchase bills, rate bank, panel cost rates) — see the Rates sheet; orange there = assumption.'])
sm.append([])
hdr = ['', ] + [f'{k}: {SUMMARY[k]["title"]}' for k in 'ABCD']
sm.append(hdr)
for c in sm[4]: c.font = WF; c.fill = HFILL; c.alignment = Alignment(wrap_text=True, vertical='center')
sm.row_dimensions[4].height = 32
def row(label, fn, fmt=INR, bold=False, fill=None):
    sm.append([label] + [fn(k) for k in 'ABCD']); r = sm.max_row
    for col in range(2, 6): sm.cell(r, col).number_format = fmt
    if bold:
        for col in range(1, 6): sm.cell(r, col).font = B
    if fill:
        for col in range(1, 6): sm.cell(r, col).fill = fill
    return r
row('Panels', lambda k: SUMMARY[k]['n'], '0')
rkw = row('kWp', lambda k: round(SUMMARY[k]['kwp'], 2), '0.00')
row('Units a year (kWp × 1450)', lambda k: f'={get_column_letter("ABCD".index(k)+2)}{rkw}*1450', '#,##0')
sec_names = ['Panels', 'Inverter', 'GI structure (steel, labour, fixings)', 'DC side', 'AC side', 'Earthing + LA', 'Labour, services, provisions']
sm.append(['COST BUILD-UP (₹, ex-GST)']); sm.cell(sm.max_row, 1).font = B
for col in range(1, 6): sm.cell(sm.max_row, col).fill = SFILL
for i, nm in enumerate(sec_names):
    row(nm, lambda k, i=i: '=' + SUMMARY[k]['sections'][i])
row('Contingency', lambda k: '=' + SUMMARY[k]['cont'])
rcost = row('TOTAL NRG COST', lambda k: '=' + SUMMARY[k]['total'], bold=True, fill=TFILL)
rcpk = row('Cost per kWp', lambda k: f'={get_column_letter("ABCD".index(k)+2)}{rcost}/{get_column_letter("ABCD".index(k)+2)}{rkw}', bold=True)
row('Structure steel (kg)', lambda k: '=' + SUMMARY[k]['kg'], '#,##0')

sm.append([]); sm.append(['SELLING — app price list (₹, ex-GST)']); sm.cell(sm.max_row, 1).font = B
for col in range(1, 6): sm.cell(sm.max_row, col).fill = SFILL
C = lambda k: get_column_letter('ABCD'.index(k) + 2)
rlist = row('System list price per W (panel + above-panel + margin + discount)',
            lambda k: f'=Rates!{REF[SUMMARY[k]["scode"]]}+Rates!{REF["S_ABOVE"]}+Rates!{REF["S_MARGIN"]}+Rates!{REF["S_DISC"]}', INR2)
rsys = row('System at list price', lambda k: f'={C(k)}{rlist}*{C(k)}{rkw}*1000')
rstr = row('Structure 3 m at list price', lambda k: f'=Rates!{REF["S_STR3"]}*{C(k)}{rkw}')
rL = row('LIST PRICE (system + structure)', lambda k: f'={C(k)}{rsys}+{C(k)}{rstr}', bold=True, fill=GFILL)
rLm = row('  margin at list price', lambda k: f'={C(k)}{rL}-{C(k)}{rcost}', bold=True)
row('  margin %', lambda k: f'={C(k)}{rLm}/{C(k)}{rL}', '0.0%')
rF = row('FLOOR (full ₹4/W discount given)', lambda k: f'={C(k)}{rL}-Rates!{REF["S_DISC"]}*{C(k)}{rkw}*1000', bold=True, fill=GFILL)
rFm = row('  margin at floor', lambda k: f'={C(k)}{rF}-{C(k)}{rcost}', bold=True)
row('  margin %', lambda k: f'={C(k)}{rFm}/{C(k)}{rF}', '0.0%')
row('List price per kWp (ex-GST)', lambda k: f'={C(k)}{rL}/{C(k)}{rkw}')
row('List price incl. GST (8.9%) — what the society sees', lambda k: f'={C(k)}{rL}*(1+Rates!{REF["GST"]})')
row('  per kWp incl. GST', lambda k: f'={C(k)}{rL}*(1+Rates!{REF["GST"]})/{C(k)}{rkw}')
row('Subsidy to the society (₹18,000/kW)', lambda k: f'=Rates!{REF["SUBSIDY"]}*{C(k)}{rkw}')

sm.append([]); sm.append(['MARGIN AT DIFFERENT QUOTE PRICES (₹ per kWp, ex-GST, structure included)']); sm.cell(sm.max_row, 1).font = B
for col in range(1, 6): sm.cell(sm.max_row, col).fill = SFILL
for p in (36000, 38000, 40000, 42000, 44000, 46000, 48000):
    r = row(f'Quote ₹{p:,}/kWp → margin ₹ (and %)', lambda k, p=p: f'={p}*{C(k)}{rkw}-{C(k)}{rcost}')
    sm.append([f'   margin %'] + [f'=({p}*{C(k)}{rkw}-{C(k)}{rcost})/({p}*{C(k)}{rkw})' for k in 'ABCD'])
    for col in range(2, 6): sm.cell(sm.max_row, col).number_format = '0.0%'
r_be = row('Break-even quote (₹/kWp, ex-GST)', lambda k: f'={C(k)}{rcpk}', bold=True)

sm.append([]); sm.append(['NOT IN THE COST — decide / charge separately']); sm.cell(sm.max_row, 1).font = B
for col in range(1, 6): sm.cell(sm.max_row, col).fill = AFILL
for t in ['MGVCL meter + testing (₹13,410 in past quotes) — charged to the society at cost',
          'Elevated cleaning walkway: panels are 3.0-3.9 m above the terrace. Cleaning needs a raised walkway or long-pole cleaning. '
          f'A FRP walkway along each table at panel level ≈ {G["625"]["table_run_m"]:.0f} m × ~₹1,050/m (₹550 FRP + support steel) ≈ ₹{G["625"]["table_run_m"]*1050:,.0f}',
          'Waterproofing repair under base plates (if the society asks); RCC pedestals (not planned: plates anchored to the slab)',
          'Structural stability certificate for the terrace (if the society asks)',
          'Option 2 (1 panel per flat, 84 meters) is a different system (micro-inverters, 84 net meters) — needs its own costing']:
    sm.append(['• ' + t]); sm.cell(sm.max_row, 1).alignment = Alignment(wrap_text=False)
sm.column_dimensions['A'].width = 62
for col in 'BCDE': sm.column_dimensions[col].width = 26
sm.freeze_panes = 'B5'

# --- Geometry check sheet
gs = wb.create_sheet('Layout check')
gs.append(['Layout quantities (from src/walk v1.2.json)', '625 Wp', '710 Wp']); [setattr(c, 'font', WF) or setattr(c, 'fill', HFILL) for c in gs[1]]
for k, lab in [('panels', 'Panels (roof max)'), ('tables', 'Tables'), ('frames', 'Frames (rafters)'), ('legs', 'Legs'),
               ('leg_m', 'Leg length total, m'), ('rafter_m', 'Rafter length total, m'), ('purlin_m', 'Purlin length total, m'),
               ('table_run_m', 'Table length total (walkway estimate), m')]:
    gs.append([lab, round(G['625'][k], 1), round(G['710'][k], 1)])
gs.column_dimensions['A'].width = 44; gs.column_dimensions['B'].width = 12; gs.column_dimensions['C'].width = 12

wb.save(OUT)
print('saved', OUT)
for k in G: print(k, {a: (round(b, 1) if isinstance(b, float) else b) for a, b in G[k].items()})
