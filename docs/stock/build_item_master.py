# Version: v1.1 (2026-11-30) — v1.1: app formulas kept unchanged; SPP sheet formulas only where the app has none; drawing column — builds "NRG - Item Master & BOM Rules v1.0.xlsx"
# Sheets: Read me · BOM rules (small items) · Families · Stock items (draft) · Stock-take sheet · Issues found
# Sources: SPP Bill of Material 2025 (TEMPLATE formulas, 43 project sheets), app materials table (30 Nov 2026),
#          Stock & Detailed BOM Concept v1.1.
import os
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

VERSION = 'v1.1'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), f'NRG - Item Master & BOM Rules {VERSION}.xlsx')

HEAD = PatternFill('solid', fgColor='1F4E78'); HFONT = Font(bold=True, color='FFFFFF')
SEC = PatternFill('solid', fgColor='DDEBF7'); FLAG = PatternFill('solid', fgColor='FFF2CC')
thin = Side(style='thin', color='BFBFBF'); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
WRAP = Alignment(wrap_text=True, vertical='top')


def sheet(wb, title, headers, widths, rows, sec_col=None, flag_col=None):
    ws = wb.create_sheet(title)
    ws.append(headers)
    for c in ws[1]:
        c.fill, c.font, c.alignment, c.border = HEAD, HFONT, WRAP, BOX
    for r in rows:
        ws.append(list(r))
        row = ws[ws.max_row]
        for c in row:
            c.alignment, c.border = WRAP, BOX
        if sec_col is not None and r[sec_col] == '__SEC__':
            for c in row:
                c.fill = SEC; c.font = Font(bold=True)
            row[sec_col].value = None
        if flag_col is not None and r[flag_col]:
            row[flag_col].fill = FLAG
    for i, w in enumerate(widths):
        ws.column_dimensions[chr(65 + i)].width = w
    ws.freeze_panes = 'A2'
    return ws


wb = Workbook(); wb.remove(wb.active)

# ---------------------------------------------------------------- Read me
rm = wb.create_sheet('Read me')
lines = [
    f'NRG — Item Master & BOM Rules {VERSION} (30 Nov 2026)',
    '',
    'What this is: step 1 of the approved Stock & Detailed BOM Concept v1.1. Nothing in the app has changed yet.',
    '',
    'Sheets:',
    '1. BOM rules — every item and the rule that sets its quantity. Rule of the owner (30 Nov 2026): formulas the app uses today stay exactly as they are; '
    'the SPP Bill of Material 2025 TEMPLATE formula is used only where the app has none (green). Orange = will later come from the electrical drawing '
    '(DC cable, MC4, cable tray, walkway, etc.); the fittings that follow those metres update automatically.',
    '2. Families — the approved families, which details split stock, kind A/B/C, NRG standard.',
    '3. Stock items (draft) — the proposed list of stock items. Where the app already has the item, the app name is shown and what should happen to it (keep / rename / merge).',
    '4. Stock-take sheet — print this for the one-time opening count. Count, write the quantity, sign.',
    '5. Issues found — problems in the SPP sheets and in the app material list that should be fixed before the opening count.',
    '',
    'Important finding: the "Actual Qty Used" column was never filled for small items in either the 2021 or 2025 workbook. So there is no real '
    'site-consumption data yet — the rules below are your planning formulas. Real usage will build up from Delivery Challans and Return Notes once the new system is live, '
    'and the rules can then be tuned from that.',
    '',
    'Kinds: A = main item, exact stock · B = small fitting, approximate stock (auto in/out, recount when low or twice a year, difference written off) · '
    'C = consumable, no stock (charged on purchase).',
    'NRG standard: Residential 20 mm White LMS/MMS · Commercial & Industrial 25 mm Black MMS.',
]
for l in lines:
    rm.append([l])
rm['A1'].font = Font(bold=True, size=14)
rm.column_dimensions['A'].width = 150
for r in rm.iter_rows():
    r[0].alignment = Alignment(wrap_text=True, vertical='top')

# ---------------------------------------------------------------- BOM rules
S = '__SEC__'
APP = 'App — current, unchanged'
SPP = 'SPP sheet (app has no formula)'
DRW = 'Electrical drawing (later)'
rules = [
    # section, item, unit, kind, rule, source today, later from drawing?, note
    (S, '1–6 · Panels, structure, inverter, ACDB, DCDB (industrial)', '', '', '', '', '', ''),
    ('', 'Panels', 'Nos', 'A', '= panels', APP, '', ''),
    ('', 'GI pipe 60×40', 'pipes', 'A', '(T-frame ft × frames) ÷ 3.3 ÷ 6, rounded up', APP, 'Design Lab structure', 'Design Lab structure already replaces these when a drawing exists.'),
    ('', 'GI pipe 40×40', 'pipes', 'A', 'GI panels × 0.4', APP, 'Design Lab structure', ''),
    ('', 'J clamp', 'Nos', 'B', 'GI panels × 4', APP, 'Design Lab structure', ''),
    ('', 'Base plate', 'Nos', 'A', 'Legs/frame × frames', APP, 'Design Lab structure', ''),
    ('', 'Anchor fastener', 'Nos', 'B', 'Frames × legs × 4', APP, 'Design Lab structure', ''),
    ('', 'Rebarring chemical', 'Lot', 'B', 'Base plates × 0.2', APP, '', ''),
    ('', 'Aluminium C channel', 'Nos', 'A', '2 × (strut panels + rows)', APP, '', ''),
    ('', 'Spring nut', 'Nos', 'B', '= C channels', SPP, '', 'Missing from the app BOM today — added.'),
    ('', 'Roofing screw (strut)', 'Nos', 'B', '2 × C channels', APP, '', ''),
    ('', 'End clamp', 'Nos', 'B', '4 × rows', APP, '', ''),
    ('', 'Mid clamp', 'Nos', 'B', 'C channels − end clamps', APP, '', ''),
    ('', 'Silicon sealant (strut)', 'Tubes', 'B', 'Strut panels ÷ 12', APP, '', ''),
    ('', 'Inverter', 'Nos', 'A', '1 per inverter', APP, '', ''),
    ('', 'ACDB', 'Nos', 'A', 'By inverter kW band', APP, '', ''),
    ('', 'DCDB', 'Nos', 'A', 'Strings + 1 spare port', APP, '', ''),
    (S, '7 · DC cable, connectors, cable tray', '', '', '', '', '', ''),
    ('', 'DC cable red / black 6 sq mm', 'm', 'A', 'Metres entered on Generate BOM', APP, DRW, ''),
    ('', 'MC4 connector', 'Sets', 'B', 'Strings × 2', APP, DRW, ''),
    ('', 'Y connector', 'Sets', 'B', '= strings', SPP, DRW, 'Missing from the app BOM today — added.'),
    ('', 'Cable tray 6" GI with cover', 'm', 'A', 'Metres entered on Generate BOM', APP, DRW, 'Today one bundled line ("Cable Tray + fittings"); split into the 6 lines here.'),
    ('', 'Cable tray clamp', 'Nos', 'B', 'Tray m × 2', SPP, 'follows tray m', ''),
    ('', 'GI patti 40×5', 'Nos', 'B', 'Tray m × 3', SPP, 'follows tray m', ''),
    ('', 'Roofing screw (tray)', 'Nos', 'B', 'GI patti × 2', SPP, 'follows tray m', ''),
    ('', 'Silicon sealant (tray)', 'Tubes', 'B', 'Tray screws × 10 ÷ 200', SPP, 'follows tray m', ''),
    ('', 'Nut bolt M8×65 (tray cover)', 'Nos', 'B', 'Tray m × 3', SPP, 'follows tray m', ''),
    (S, '8 · AC cable', '', '', '', '', '', ''),
    ('', 'AC cable (armoured Al)', 'm', 'A', 'Size by inverter kW; metres entered', APP, DRW, ''),
    ('', 'AC lug — inverter side (fork)', 'Nos', 'B', '4', APP, '', 'Today one line of 36; split into 4 lines, same numbers.'),
    ('', 'AC lug — ACDB side (ring)', 'Nos', 'B', '8', APP, '', ''),
    ('', 'AC lug — meter side (ring)', 'Nos', 'B', '12', APP, '', ''),
    ('', 'AC lug — meter side (fork)', 'Nos', 'B', '12', APP, '', ''),
    ('', 'AC cable GI saddle', 'Nos', 'B', 'AC cable m ÷ 2', SPP, 'follows AC cable m', ''),
    ('', 'GI saddle khilla', 'Nos', 'B', 'GI saddles × 2', SPP, 'follows AC cable m', ''),
    (S, '9 · Earthing cable', '', '', '', '', '', ''),
    ('', 'Structure earthing 2.5 sq mm', 'm', 'A', '= panels', APP, '', ''),
    ('', 'Structure earthing 4 sq mm', 'm', 'A', 'Metres entered', APP, DRW, ''),
    ('', 'Lug 2.5 sq mm fork', 'Nos', 'B', 'Panels ÷ 5', SPP, '', 'Replaces today\'s "Lugs & inverter earthing" guess (34 scaled from one old project).'),
    ('', 'Lug 2.5 sq mm ring', 'Nos', 'B', '= fork lugs', SPP, '', ''),
    ('', 'Nut bolt M4×15', 'Nos', 'B', '= ring lugs', SPP, '', ''),
    ('', 'Inverter lug 4×6 fork', 'Nos', 'B', '4', SPP, '', ''),
    (S, '10 · Earthing pits', '', '', '', '', '', ''),
    ('', 'Earthing rod', 'Nos', 'A', '= pits entered', APP, DRW, ''),
    ('', 'Earthing bag 25 kg', 'Nos', 'B', '= pits', APP, '', 'Today one line "Bags, cover, pit lug" = pits; split into 3 lines, same rule.'),
    ('', 'Earthing pit cover', 'Nos', 'B', '= pits', APP, '', ''),
    ('', 'Earthing pit lug', 'Nos', 'B', '= pits', APP, '', ''),
    (S, '11 · LA', '', '', '', '', '', ''),
    ('', 'LA with spike', 'Nos', 'A', 'LA count by inverter kW band', APP, '', 'Today one line "spike + stand + 8 screws per LA"; split, same rule.'),
    ('', 'LA stand', 'Nos', 'A', '= LA count', APP, '', ''),
    ('', 'Roofing screw (LA)', 'Nos', 'B', '8 per LA', APP, '', ''),
    ('', 'Sealant tube (LA)', 'Tubes', 'B', 'LA screws × 10 ÷ 200', SPP, '', ''),
    ('', 'Insulator (red)', 'Nos', 'B', '8', SPP, '', ''),
    ('', 'Insulator nut bolt top', 'Nos', 'B', '8', SPP, '', ''),
    ('', 'Insulator nut bolt bottom', 'Nos', 'B', '8', SPP, '', ''),
    ('', 'LA nut bolt', 'Nos', 'B', '1', SPP, '', ''),
    ('', 'LA cable 25 sq mm Al', 'm', 'A', 'Metres entered', APP, DRW, ''),
    (S, '12 · Misc — conduit & fittings (C&I: 25 mm Black MMS)', '', '', '', '', '', ''),
    ('', 'Conduit pipe', 'm', 'B', 'Metres entered', APP, DRW, 'Today one line "Conduit + fittings + tape"; split into the lines below.'),
    ('', 'Tee', 'Nos', 'B', 'Rows + 5', SPP, 'follows conduit m', 'Uses the strut "No of rows"; 5 when there is no strut.'),
    ('', 'Elbow', 'Nos', 'B', 'Conduit m ÷ 4', SPP, 'follows conduit m', ''),
    ('', 'Coupling', 'Nos', 'B', 'Conduit m ÷ 10', SPP, 'follows conduit m', ''),
    ('', 'Bend', 'Nos', 'B', 'Conduit m ÷ 15', SPP, 'follows conduit m', ''),
    ('', 'Saddle', 'Nos', 'B', 'Conduit m ÷ 2', SPP, 'follows conduit m', ''),
    ('', 'Grip', 'Nos', 'B', 'Saddles × 2', SPP, 'follows conduit m', ''),
    ('', 'Screw', 'Nos', 'B', '= grips', SPP, 'follows conduit m', ''),
    ('', 'Pika pipe', 'm', 'B', '0 (add per project)', SPP, '', ''),
    ('', 'Cable tie (plastic)', 'Packets', 'B', 'Panels × 4 ÷ 100', SPP, '', ''),
    ('', 'Wire tape', 'Rolls', 'B', '3', SPP, '', ''),
    (S, '13 · Walkway', '', '', '', '', '', ''),
    ('', 'FRP walkway 300×25', 'm', 'A', 'Metres entered', APP, DRW, 'Today one line "FRP walkway + clamps"; split.'),
    ('', 'U clamp', 'Nos', 'B', 'Walkway m ÷ 3 × 2', SPP, 'follows walkway m', ''),
    ('', 'Rivet (walkway)', 'Nos', 'B', 'U clamps × 2', SPP, 'follows walkway m', ''),
    ('', 'Silicon sealant (walkway)', 'Tubes', 'B', 'Rivets × 10 ÷ 200', SPP, 'follows walkway m', ''),
    (S, '14 · Safety system', '', '', '', '', '', ''),
    ('', 'Handrail', 'm', 'A', 'Metres entered', APP, DRW, ''),
    ('', 'End post', 'Nos', 'A', 'Runs × 2', SPP, DRW, 'Today one line "Rope, carbiner, harness" = runs; split.'),
    ('', 'Intermediate post', 'Nos', 'A', 'Rope length ÷ 12', SPP, DRW, 'Needs rope length — a new box on Generate BOM.'),
    ('', 'Rivet (safety)', 'Nos', 'B', '(End + intermediate posts) × 8', SPP, '', ''),
    ('', 'Tensioner', 'Nos', 'B', '= runs', SPP, '', ''),
    ('', 'Cotton safety rope / carabiner / harness', 'Nos', 'A', '1 each', SPP, '', ''),
    (S, 'Residential BOM', '', '', '', '', '', ''),
    ('', 'All residential items (legs, base plates, anchors, chapla, khilla, strings, DC cable, MC4, conduit 15 m, elbow 20, tee 5, coupler 2, bend 7, saddle 50, grip 100, screw 100 …)', '', '', 'Current lookup tables and fixed counts', APP, '', 'No quantity changes. Only the NRG standard size/colour (20 mm White) is attached so dispatch picks the right stock item.'),
]
sheet(wb, 'BOM rules', ['Section', 'Item', 'Unit', 'Kind', 'Rule', 'Where the rule comes from', 'Later from the electrical drawing', 'Note'],
      [26, 40, 9, 6, 34, 28, 24, 60], rules, sec_col=0)
ws = wb['BOM rules']
for row in ws.iter_rows(min_row=2):
    if row[5].value == SPP:
        row[5].fill = PatternFill('solid', fgColor='E2EFDA')
    if row[6].value == DRW:
        row[6].fill = PatternFill('solid', fgColor='FCE4D6')

# ---------------------------------------------------------------- Families
fams = [
    ('Solar panel', 'A', 'Make, wattage, DCR / non-DCR, mono / bifacial', 'Model code (alias), serial nos', 'Nos', '—'),
    ('Inverter', 'A', 'Make, kW, phase', 'Model code (alias), serial nos', 'Nos', '—'),
    ('ACDB', 'A', 'kW band, in/out', 'Brand', 'Nos', '—'),
    ('DCDB', 'A', 'In/out ports', 'Brand', 'Nos', '—'),
    ('DC cable', 'A', 'Size, colour', 'Brand', 'm', '4 sq mm / 6 sq mm per design'),
    ('AC cable — armoured Al', 'A', 'Size, cores', 'Brand', 'm', 'Size per inverter kW'),
    ('AC / earthing cable — copper', 'A', 'Size, colour', 'Brand', 'm', '—'),
    ('LA cable', 'A', 'Size, Al/Cu', 'Brand', 'm', '25 sq mm Al'),
    ('GI pipe', 'A', 'Section, thickness', 'Brand', 'm', '60×40×2, 40×40×2, 72×72 when asked'),
    ('Base plate', 'A', 'Size, thickness', '—', 'Nos', '300×300×5'),
    ('Aluminium strut / rail', 'A', 'Profile', 'Brand', 'Nos', '—'),
    ('Cable tray', 'A', 'Width, with/without cover', 'Brand, length per piece', 'm', '6" GI with cover'),
    ('FRP walkway', 'A', 'Width × height', 'Brand', 'm', '300×25'),
    ('Earthing rod', 'A', 'Dia × length', 'Brand', 'Nos', '48 mm × 2 m'),
    ('LA (spike, stand)', 'A', 'Type', 'Brand', 'Nos', '—'),
    ('Safety system posts / handrail', 'A', 'Type', 'Brand', 'Nos / m', '—'),
    ('Conduit pipe', 'B', 'Size, colour, grade (LMS/MMS/HMS)', 'Brand, piece length', 'm', 'Res: 20 mm White LMS/MMS · C&I: 25 mm Black MMS'),
    ('Conduit fittings (elbow, tee, coupler, bend)', 'B', 'Type, size, colour', 'Grade, brand', 'Nos', 'Same size/colour as conduit'),
    ('Saddle (PVC)', 'B', 'Size', 'Brand', 'Nos', '20 / 25 mm'),
    ('Screw, grip, khilla', 'B', 'Size', 'Brand', 'Nos', '—'),
    ('GI saddle (AC cable)', 'B', 'Size', '—', 'Nos', '—'),
    ('Cable tie', 'B', 'Length', 'Brand', 'Packets', '—'),
    ('Lugs', 'B', 'Type (ring/fork), sq mm, hole', 'Brand', 'Nos', '—'),
    ('Nut bolts', 'B', 'Size (M4×15, M8×65 …)', 'Brand', 'Nos', '—'),
    ('MC4 / Y connector', 'B', 'Type', 'Brand', 'Sets', 'Elmex or equivalent'),
    ('Clamps (J, mid, end, U, tray clamp)', 'B', 'Type, size', 'Brand', 'Nos', '—'),
    ('GI patti', 'B', 'Size', '—', 'Nos', '40×5'),
    ('Fasteners (anchor, roofing screw, rivet, spring nut)', 'B', 'Type, size', 'Brand', 'Nos', '—'),
    ('Silicon sealant, rebarring chemical', 'B', 'Type', 'Brand', 'Tubes', '—'),
    ('Earthing pit items (bag, cover, pit lug)', 'B', 'Type', 'Brand', 'Nos', '—'),
    ('Insulator', 'B', 'Type', 'Brand', 'Nos', '—'),
    ('Wire tape', 'B', '—', 'Brand', 'Rolls', '—'),
    ('Paint, brush, thinner, cotton waste, misc site consumables', 'C', '—', 'Everything', 'as bought', 'No stock — charged on purchase'),
    ('Safety tools (rope, harness, carabiner)', 'C?', '—', '—', 'Nos', 'Decide: company tools or project material (see BOM rules)'),
]
sheet(wb, 'Families', ['Family', 'Kind', 'Details that split stock', 'Only noted (not split)', 'Stock unit', 'NRG standard / note'],
      [44, 7, 38, 30, 12, 46], fams)

# ---------------------------------------------------------------- Stock items (draft)
items = []
def add(fam, name, unit, kind, std='', app='', action='New'):
    items.append((fam, name, unit, kind, std, app, action))

# Conduit & fittings
add('Conduit pipe', 'Conduit pipe 20 mm White LMS', 'm', 'B', 'Standard (Res)', 'White - LMS (make "Conduit pipe")', 'Rename + fix fields')
add('Conduit pipe', 'Conduit pipe 20 mm White MMS', 'm', 'B', 'Standard (Res)', 'White MMS (make "Conduit Pipe - 20mm")', 'Rename + fix fields')
add('Conduit pipe', 'Conduit pipe 25 mm Black MMS', 'm', 'B', 'Standard (C&I)', 'Black MMS (make "Conduit Pipe - 25mm")', 'Rename + fix fields')
add('Conduit pipe', 'Conduit pipe 25 mm Black LMS', 'm', 'B', 'Old stock', '25mm Conduit Pipe, Socketed LMS Black + "Black LMS"', 'Merge the two into this')
add('Conduit pipe', 'Conduit pipe 25 mm Black HMS', 'm', 'B', 'Old stock (if any on shelf)', '', 'Create only if counted')
for f in ('Elbow', 'Tee', 'Coupler', 'Bend'):
    add('Conduit fittings', f'{f} 20 mm White', 'Nos', 'B', 'Standard (Res)')
    app = {'Elbow': '25mm Elbow Black', 'Bend': '25mm Bend Black'}.get(f, '')
    add('Conduit fittings', f'{f} 25 mm Black', 'Nos', 'B', 'Standard (C&I)', app, 'Rename' if app else 'New')
add('Saddle (PVC)', 'Saddle 20 mm', 'Nos', 'B', 'Res')
add('Saddle (PVC)', 'Saddle 25 mm', 'Nos', 'B', 'C&I')
add('Screw, grip, khilla', 'Grip (gitti)', 'Nos', 'B')
add('Screw, grip, khilla', 'Screw for saddle (size to confirm)', 'Nos', 'B')
add('Screw, grip, khilla', 'GI saddle khilla', 'Nos', 'B')
add('GI saddle (AC cable)', 'GI saddle for AC cable', 'Nos', 'B')
add('Conduit pipe', 'Pika pipe 25 mm', 'm', 'B', '', '25mm Pica Pipe', 'Keep (rarely used)')
add('Cable tie', 'Cable tie (length to confirm)', 'Packets', 'B')
add('Wire tape', 'Wire tape', 'Rolls', 'B')
# Tray
add('Cable tray', 'Cable tray 6" GI with cover', 'm', 'A')
add('Clamps', 'Cable tray clamp', 'Nos', 'B')
add('GI patti', 'GI patti 40×5', 'Nos', 'B')
add('Fasteners', 'Roofing screw', 'Nos', 'B', 'One item for tray, strut and LA')
add('Silicon sealant', 'Silicon sealant tube', 'Tubes', 'B', 'One item for tray, strut, walkway, LA')
add('Nut bolts', 'Nut bolt M8×65 (2 nuts)', 'Nos', 'B')
# Walkway
add('FRP walkway', 'FRP walkway 300×25', 'm', 'A')
add('Clamps', 'U clamp (walkway)', 'Nos', 'B')
add('Fasteners', 'Rivet', 'Nos', 'B', 'One item for walkway and safety; strut rivet below is a different type', 'Rivet Multigrip STD (AW)', 'Check: same rivet?')
# Earthing
add('Lugs', 'Lug 2.5 sq mm fork', 'Nos', 'B')
add('Lugs', 'Lug 2.5 sq mm ring', 'Nos', 'B')
add('Nut bolts', 'Nut bolt M4×15', 'Nos', 'B')
add('Lugs', 'Inverter lug 4 sq mm × 6 mm fork', 'Nos', 'B')
add('Earthing rod', 'Earthing rod 48 mm × 2 m', 'Nos', 'A', '', 'Earthing Rods (no category)', 'Rename + set category')
add('Earthing pit items', 'Earthing bag 25 kg', 'Nos', 'B')
add('Earthing pit items', 'Earthing pit cover (dole)', 'Nos', 'B')
add('Earthing pit items', 'Earthing pit lug 8×10', 'Nos', 'B')
# LA
add('LA (spike, stand)', 'LA with spike', 'Nos', 'A')
add('LA (spike, stand)', 'LA stand', 'Nos', 'A')
add('Insulator', 'Insulator (red)', 'Nos', 'B')
add('Nut bolts', 'Insulator nut bolt (top)', 'Nos', 'B')
add('Nut bolts', 'Insulator nut bolt (bottom)', 'Nos', 'B')
add('Nut bolts', 'LA nut bolt', 'Nos', 'B')
add('LA cable', 'LA cable 25 sq mm Al', 'm', 'A')
# AC lugs
for sz in ('35', '50', '70', '95', '120', '150', '185', '240'):
    add('Lugs', f'AC lug {sz} sq mm ring', 'Nos', 'B', 'Only sizes you actually use — delete the rest')
    add('Lugs', f'AC lug {sz} sq mm fork', 'Nos', 'B')
# Connectors
add('MC4 / Y connector', 'MC4 connector (pair)', 'Sets', 'B')
add('MC4 / Y connector', 'Y connector (pair)', 'Sets', 'B')
# GI structure
add('GI pipe', 'GI pipe 60×40×2', 'm', 'A', '', '60x40x2mm GI Pipe + "60x40 GI Frame" (no category)', 'Merge')
add('GI pipe', 'GI pipe 40×40×2', 'm', 'A', '', '40x40x2mm GI Pipe + "40x40 GI Rafter" (no category)', 'Merge')
add('GI pipe', 'GI pipe 72×72 (thickness to confirm)', 'm', 'A', 'Only when a project needs it')
add('Clamps', 'J clamp', 'Nos', 'B', '', 'J-Clamp (no category)', 'Set category')
add('Base plate', 'Base plate 300×300×5', 'Nos', 'A', '', 'Base Plates (no category)', 'Rename + set category')
add('Fasteners', 'Anchor fastener 8 mm × 6"', 'Nos', 'B')
add('Silicon sealant', 'Rebarring chemical', 'Tubes', 'B')
# Strut
add('Aluminium strut / rail', 'Aluminium C channel', 'Nos', 'A')
add('Aluminium strut / rail', 'LR rail 100×100 (AL-6063 T6)', 'Nos', 'A', '', 'LR Rail 100x100 (AL-6063 T6)', 'Keep')
add('Fasteners', 'Spring nut', 'Nos', 'B', '', 'Rail Nut M8 (AL-6063 T6)', 'Check: same as spring nut?')
add('Clamps', 'Mid clamp', 'Nos', 'B', '', 'Mid Clamp STD (AL-6063 T6)', 'Keep')
add('Clamps', 'End clamp 30 mm', 'Nos', 'B', '', 'End Clamp STD 30mm (AL-6063 T6)', 'Keep')
add('Fasteners', 'Allen bolt + SW M8×20 SS304', 'Nos', 'B', '', 'Allen Bolt+SW M8x20 (SS304)', 'Keep')
add('Fasteners', 'EPDM both-side glue 20×80', 'Nos', 'B', '', 'EPDM Both-Side Glue 20x80', 'Keep')
add('Fasteners', 'Rivet multigrip STD', 'Nos', 'B', '', 'Rivet Multigrip STD (AW)', 'Keep')
# Safety
add('Safety system posts / handrail', 'Safety end post', 'Nos', 'A')
add('Safety system posts / handrail', 'Safety intermediate post', 'Nos', 'A')
add('Fasteners', 'Tensioner', 'Nos', 'B')
add('Safety system posts / handrail', 'Handrail', 'm', 'A')
# Consumables (C) — listed so the DC can pick them, never stocked
for c in ('Paint (colour/size on DC)', 'Paint brush', 'Thinner', 'Cotton waste', 'Cement / dry concrete'):
    add('Consumables', c, 'as bought', 'C', 'No stock', 'MINAR DRY CONCRETE M 20' if c.startswith('Cement') else '', 'Set kind C' if c.startswith('Cement') else 'New')
# Main items already in the app — not re-listed one by one
add('Solar panel', '(all panel items already in the app)', 'Nos', 'A', '', '≈ 50 items', 'Keep; merge Waree→Waaree duplicates; rate-card rows stay out of stock')
add('Inverter', '(all inverter items already in the app)', 'Nos', 'A', '', '≈ 55 items', 'Keep; fix "GOODWE / goodwe / Goodwe" spelling; add model codes as aliases')
add('Cable', '(all cable items already in the app)', 'm', 'A', '', '≈ 45 items', 'Keep')
add('ACDB / DCDB', '(all ACDB/DCDB items already in the app)', 'Nos', 'A', '', '15 items', 'Keep')
add('Solar panel', '615 W Waaree NDCR panel', 'Nos', 'A', '', '"615W Waree NDCR Panel" (no category) + "615wp panel - Waaree (NDCR)"', 'Merge into one')
add('Misc', 'Modem Skyline E-90', 'Nos', 'A', '', 'MODEM SKYLINE  E-90', 'Keep (give it a family)')

sheet(wb, 'Stock items (draft)', ['Family', 'Proposed stock item name', 'Unit', 'Kind', 'Standard / note', 'Already in app as', 'Action'],
      [30, 44, 10, 6, 40, 52, 34], items)

# ---------------------------------------------------------------- Stock-take sheet
st = wb.create_sheet('Stock-take sheet')
st.append([f'NRG Warehouse — Opening stock count · item list {VERSION}', '', '', '', '', ''])
st.append(['Count date: ____________', '', 'Counted by: ____________', '', 'Entered by (Mahesh): ____________', ''])
st.append(['Family', 'Stock item', 'Unit', 'Kind', 'Counted qty', 'Remarks (damaged, part pieces, where kept)'])
for c in st[3]:
    c.fill, c.font, c.border, c.alignment = HEAD, HFONT, BOX, WRAP
st['A1'].font = Font(bold=True, size=13)
last = None
for fam, name, unit, kind, *_ in sorted([i for i in items if i[3] in ('A', 'B') and not i[1].startswith('(')], key=lambda x: (x[3], x[0], x[1])):
    if fam != last:
        st.append([fam, '', '', '', '', ''])
        for c in st[st.max_row]:
            c.fill, c.font, c.border = SEC, Font(bold=True), BOX
        last = fam
    st.append(['', name, unit, kind, '', ''])
    for c in st[st.max_row]:
        c.border = BOX
st.append(['Panels, inverters, cables, ACDB/DCDB', 'Print the app\'s current list for these (Stock screen) and count against it', '', 'A', '', ''])
for _ in range(15):
    st.append(['(other — write in)', '', '', '', '', ''])
    for c in st[st.max_row]:
        c.border = BOX
for col, w in zip('ABCDEF', (30, 44, 9, 6, 14, 46)):
    st.column_dimensions[col].width = w
st.print_title_rows = '3:3'
st.page_setup.orientation = 'portrait'
st.page_setup.fitToWidth = 1; st.page_setup.fitToHeight = 0
st.sheet_properties.pageSetUpPr.fitToPage = True

# ---------------------------------------------------------------- Issues
issues = [
    ('SPP sheet', 'All 43 sheets', '"Actual Qty Used" never filled for small items', 'No real consumption data for fittings exists yet.', 'From now on DCs + Return Notes give actual usage per project automatically.'),
    ('App materials', 'Conduit entries', '"Black LMS", "Black MMS", "White MMS", "White - LMS" have the item name in the Make field', 'Name and make swapped when created.', 'Rename to the standard names (Stock items sheet).'),
    ('App materials', 'Panels', '"Waree" and "Waaree" both exist for the same panels (615, 620, 625, 630, 700, 710, 720 W)', 'Spelling duplicates → stock split across two items.', 'Merge into "Waaree".'),
    ('App materials', '7 items', 'No category: 40x40 GI Rafter, 60x40 GI Frame, 615W Waree NDCR Panel, Base Plates, Earthing Rods, J-Clamp, MINAR DRY CONCRETE', 'Created by scan without a family.', 'Give each a family / merge (Stock items sheet).'),
    ('App materials', 'Inverters', '"GOODWE", "goodwe", "Goodwe" spellings', 'Make typed differently.', 'One spelling.'),
    ('App materials', 'Many items', 'Many items have dispatches recorded but no opening stock entered', 'Stock was never counted in at the start.', 'The one-time opening count sets the correct starting figure for every item.'),
]
sheet(wb, 'Issues found', ['Where', 'Which', 'What', 'Why', 'Fix'], [16, 22, 60, 44, 50], issues)

wb.save(OUT)
print(OUT)
