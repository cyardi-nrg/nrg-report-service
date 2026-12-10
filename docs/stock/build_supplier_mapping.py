# Version: v1.0 (2026-12-10) — builds "NRG - Supplier wording to our items v1.0.xlsx"
# From the 30 practice invoices (Oct–Dec 2026) the owner shared. After owner/Mahesh approval
# each row is loaded into supplier_item_memory (status confirmed) so real scans map straight away.
import os
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

VERSION = 'v1.0'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), f'NRG - Supplier wording to our items {VERSION}.xlsx')
HEAD = PatternFill('solid', fgColor='1F4E78'); HF = Font(bold=True, color='FFFFFF')
NEW = PatternFill('solid', fgColor='E2EFDA'); CHK = PatternFill('solid', fgColor='FFF2CC'); IGN = PatternFill('solid', fgColor='EDEDED')
thin = Side(style='thin', color='BFBFBF'); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
W = Alignment(wrap_text=True, vertical='top')

S = {
 'kelvin': ('Kelvin Composites', '24GOXPP4390M1ZU'), 'green': ('Green Electricals Pvt Ltd', '24AACCG4053A1ZB'),
 'touch': ('Touchcore Consultancy', '24DRSPS2608G1ZH'), 'neec': ('NEEC Reinfra Pvt Ltd', '24AAGCN5638N1Z0'),
 'shilpa': ('Shilpa Enterprises', '24AGAPS7485D1ZA'), 'lyl': ('LYL Power LLP', '24AAJFE8651J1Z5'),
 'accura': ('Accura Trade Link Pvt Ltd', '24AAACB7763Q2Z5'), 'lobel': ('Lobel Green Energy Pvt Ltd', '24AAFCL7560C1ZP'),
 'hav24': ('Havells India Ltd (Gujarat)', '24AAACH0351E1ZB'), 'hav23': ('Havells India Ltd (Madhya Pradesh)', '23AAACH0351E1ZD'),
 'shyam': ('Shyam Trading Corporation', '24AAYFS6227P1Z8'), 'aris': ('Aris Solar Pvt Ltd', '24ABBCA8273A1Z2'),
 'pradeep': ('Pradeep Hardware', '24CHNPR2215J1Z7'), 'abm': ('ABM Structures', '24ACNFA0911F1ZV'),
 '2p': ('2P Sales', '24ABWPS4480M1ZG (check)'), 'pv': ('Photovoltaic Solar', '24AATFP3501G1ZC'),
 'zaral': ('Zaral Electricals', '24ACEPM6740R1Z3'), 'shreeji': ('Shreeji Electro Power Pvt Ltd', '24ABFCS6162A1ZO'),
 'solaryaan': ('Solaryaan Pvt Ltd', '24AAFCH0931H1ZY'),
}
# supplier, invoice, supplier wording, code/model, our item, status(EXISTING/NEW/IGNORE), family, inv unit, factor, stock unit, note
R = [
 ('kelvin','KC/26-27/213 · 3 Dec','FRP GRATINGS (310mmX3660/4040mmX25mm) — mesh 38×38, yellow','', 'FRP walkway grating 310×25 (yellow)','NEW','FRP walkway','mtr',1,'Meter',''),
 ('kelvin','KC/26-27/213','M Clips (SS304) INCLUDING RIVETS','', 'M clip SS304 with rivets (walkway)','NEW','Clamps','sets',1,'Sets',''),
 ('kelvin','KC/26-27/213','Freight Charges','', '—','IGNORE','','',None,'','Not a material'),
 ('green','CSQBV006793 · 4 Dec','INDUSTRIAL CABLE 50 SQ.MM X 3.5 CORE ALUMINIUM CONDUCTOR GI ARMOURED 1100V POLYCAB MAKE','', '50sqmm 3.5-core cable - Aluminium Armoured','EXISTING','AC cable — armoured Al','MTR',1,'Meter',''),
 ('green','CSQBV006793','INDUSTRIAL CABLE 35 SQ.MM X 4 CORE COPPER FLEXIBLE 1100V POLYCAB MAKE','', '35sqmm 4-core cable - Copper Flexible','NEW','AC / earthing cable — copper','MTR',1,'Meter','4-core — not the single-core copper items'),
 ('green','CSQBV005830 · 5 Nov','INDUSTRIAL CABLE 95 SQ.MM X 3.5 CORE ALUMINIUM CONDUCTOR GI ARMOURED 1100V POLYCAB MAKE','', '95sqmm 3.5-core cable - Aluminium Armoured','EXISTING','AC cable — armoured Al','MTR',1,'Meter',''),
 ('green','CSQBV005830','INDUSTRIAL CABLE 70 SQ.MM X 4 CORE COPPER FLEXIBLE 1100V POLYCAB MAKE','', '70sqmm 4-core cable - Copper Flexible','NEW','AC / earthing cable — copper','MTR',1,'Meter','4-core'),
 ('green','CSQBV006560 · 30 Nov / CSQBV006355 · 25 Nov','6 SQ.MM BLACK FLXBL TINNED CU. CONDUCTOR/ CROSS LINKABLE (E BEAM) LSZH INSUTLN.','G1-PL-6BKENSL / 6ENSLBK', '6sqmm DC cable - Copper (Black)','EXISTING','DC cable','MTR',1,'Meter',''),
 ('green','CSQBV006560 / CSQBV006355','6 SQ.MM BLACK/RED FLXBL TINNED CU. CONDUCTOR/ CROSS LINKABLE (E BEAM) LSZH INSUTLN.','G1-PL-6RBENSL / 6ENSLRB', '6sqmm DC cable - Copper (Red)','EXISTING','DC cable','MTR',1,'Meter','"BLACK/RED" is the red cable — the code RB = red'),
 ('green','CSQBV006355','POLYCAB RPVC CONDUIT SOCKETED PIPE 25 MM LMS-BLACK','G1-PL-25LMSBK', 'Conduit pipe 25 mm Black LMS','EXISTING','Conduit pipe','MTR',1,'Meter','LMS (not the MMS standard)'),
 ('green','CSQBV006355','POLYCAB SLIP TYPE BEND 25MM-BLACK','G1-PL-25BENDBK', 'Bend 25 mm Black','EXISTING','Conduit fittings','NOS',1,'Nos',''),
 ('green','CSQBV006355','POLYCAB ROUND ELBOW 25MM-BLACK','', 'Elbow 25 mm Black','EXISTING','Conduit fittings','NOS',1,'Nos',''),
 ('green','CSQBV006355','PP 25MM FLEXIBLE CONDUIT PIPE - BLACK (PPC0250001)','G1-PL-25PICABK', 'Pika pipe 25 mm','EXISTING','Conduit fittings','MTR',1,'Meter',''),
 ('touch','TCC/445/2026-27 · 4 Dec','RAYZON 545WP DCR BIFACIAL MONO PERK PV MODULE','', '545wp panel - Rayzon (DCR)','EXISTING','Solar panel','NOS',1,'Nos',''),
 ('neec','GST-907 · 27 Nov','MCCB + CONTACTOR (250A) 250A NVR+MFM+CT+RYB 808030','', 'LT panel: MCCB 250A + contactor (NVR, MFM, CT)','NEW','ACDB','PCS',1,'Nos','CHECK: an LT panel — keep under ACDB family?'),
 ('neec','GST-907','SOLAR DCDB 7 IN 7 OUT 7 SPD 606025','', 'DCDB 7 in 7 out','NEW','DCDB','PCS',1,'Nos',''),
 ('neec','GST-907','SOLAR ACDB 51-60 KW (WITH NVR) 605021 MFM','', 'ACDB 1-in-1-out 51-60kW','EXISTING','ACDB','PCS',1,'Nos',''),
 ('neec','GST-907','SOLAR DCDB 4 IN 4 OUT 4 SPD','', 'DCDB 4 in 4 out','EXISTING','DCDB','PCS',1,'Nos',''),
 ('neec','GST-907','SOLAR ACDB 31-40 KW (WITH NVR) CT+MFM 604021','', 'ACDB 1-in-1-out 31-40kW','EXISTING','ACDB','PCS',1,'Nos',''),
 ('neec','GST-907','SOLAR ACDB 21-30 KW (WITH NVR) 25KW','', 'ACDB 1-in-1-out 21-25kW','EXISTING','ACDB','PCS',1,'Nos','CHECK: NEEC sells a 21–30 kW band; you have 21–25 and 26–30. Remembering this maps EVERY future NEEC 21–30 to 21–25.'),
 ('neec','GST-907','SOLAR ACDB 16-20 KW (WITH NVR) 20KW','', 'ACDB 1-in-1-out 16-20kW','EXISTING','ACDB','PCS',1,'Nos',''),
 ('neec','GST-907 / GST-903','SOLAR DCDB 2 IN 2 OUT (1000V)(M+S)','', 'DCDB 2 in 2 out','EXISTING','DCDB','PCS',1,'Nos',''),
 ('neec','GST-907','SOLAR DCDB 3 IN 3 OUT 3 SPD','', 'DCDB 3 in 3 out','EXISTING','DCDB','PCS',1,'Nos',''),
 ('neec','GST-903 · 25 Nov','SOLAR DCDB 5 IN 5 OUT(1000V)(M+S) 5 SPD','', 'DCDB 5 in 5 out','EXISTING','DCDB','PCS',1,'Nos',''),
 ('neec','GST-885 · 7 Nov','SOLAR DCDB 5 IN 5 OUT MCB ONLY L&T 40A DC MCB','', 'DCDB 5 in 5 out (MCB only, no SPD)','NEW','DCDB','PCS',1,'Nos','CHECK: ₹10,720 vs ₹16,380 for the SPD version — keep as a separate item?'),
 ('neec','GST-885','SOLAR ACDB 71-80 KW (WITH NVR) WITH MFM','', 'ACDB 1-in-1-out 61-80kW','EXISTING','ACDB','PCS',1,'Nos','NEEC band 71–80 → your 61–80'),
 ('neec','GST-901 · 25 Nov','L&T MCX 03 (32A,4P CONTACTOR)','L&T MCX 03', 'Contactor L&T MCX 03 32A 4P','NEW','ACDB','NOS',1,'Nos','Spare part for an ACDB'),
 ('shilpa','Bill 523 · 27 Nov','G.I Pipes: 40x40 → 25 NOS (362 kg)','', '40x40x2mm GI Pipe','EXISTING','GI pipe','Kg',0.4144,'Meter','CHECK: 25 pipes × 6 m = 150 m from 362 kg (0.414 m/kg). The app assumes 14 kg/pipe (0.429 m/kg → 155 m).'),
 ('shilpa','Bill 523','G.I Pipes: 60x40 → 25 NOS (458 kg)','', '60x40x2mm GI Pipe','EXISTING','GI pipe','Kg',0.3275,'Meter','CHECK: 150 m from 458 kg (0.328 m/kg). The app assumes 19 kg/pipe (0.316 m/kg → 145 m).'),
 ('shilpa','Bill 523','G.I Pipes: 72x72 → 2 NOS (48.5 kg)','', 'GI pipe 72×72 (thickness to confirm)','NEW','GI pipe','Kg',0.2474,'Meter','2 pipes × 6 m = 12 m'),
 ('shilpa','Bill 523','Freight','', '—','IGNORE','','',None,'','Not a material'),
 ('lyl','LYL/26-27/1483 · 27 Nov','Sungrow Solar String Inverter SG33CX-P2','SG33CX-P2', '33kw inverter - Sungrow','EXISTING','Inverter','Nos',1,'Nos','Serial 1269010066'),
 ('lyl','LYL/26-27/1483','WIFI-P2','', '—','IGNORE','','',None,'','Comes with the inverter, no charge'),
 ('accura','GST/26-27/198 · 27 Nov','GoodWe (GW-40K-SDT-C30) 40kW 3ph','GW-40K-SDT-C30', '40kw inverter - Goodwe','EXISTING','Inverter','Nos',1,'Nos','Serial 5040KDTY267L0022'),
 ('accura','GST/26-27/172 · 8 Oct','GoodWe (GW-30K-SDT-C30) 30kW 3Ph','GW-30K-SDT-C30', '30kw inverter - Goodwe','EXISTING','Inverter','Nos',1,'Nos','Already in the app (Oct scan)'),
 ('accura','GST/26-27/172','GoodWe Inverter (GW50KS-MT)','GW50KS-MT', '50kw inverter - Goodwe','EXISTING','Inverter','Nos',1,'Nos','Already in the app (Oct scan)'),
 ('accura','GST/26-27/172','GoodWe (GW-60K-SMT-G2) 60kW 3ph','GW-60K-SMT-G2', '60kw inverter - Goodwe','EXISTING','Inverter','Nos',1,'Nos','Corrected on 1 Dec (was saved as 12 kW)'),
 ('lobel','771 · 27 Nov','SOLAR GTI INVERTER-5% SELEC GTI002XX1PN341-X (2KW)','GTI002XX1PN341-X', '2kw inverter - Selec','EXISTING','Inverter','Nos',1,'Nos','10 serials printed on the invoice'),
 ('lobel','706 · 14 Nov','SOLAR GTI INVERTER-5% KSOLARE INVERTER 5G PRO (12kw)','5G PRO', '12kw inverter - Ksolare','EXISTING','Inverter','Nos',1,'Nos','Serial 2608I30101440-8 — the Akshar inverter'),
 ('lobel','706','SOLAR GTI INVERTER-5% KSOLAR INVETER 5GPRO 10KW (1 STRING)','5G PRO', '10kw inverter - Ksolare','NEW','Inverter','Nos',1,'Nos','Serials KSY0726HT00589, KSY0726HT00590'),
 ('hav24','6017096891 · 26 Nov','AHP30 HEAT PUMP# 300LTR WH#WHITE','GHHVHPUWKW30', 'Havells heat pump AHP30 300 L','EXISTING','Havells heat pumps','Nos',1,'Nos',''),
 ('hav23','6010618386 · 31 Oct','HP20 HEAT PUMP 200LTR WH# WHITE SILVER','GHWAPHSWS200', 'Havells heat pump HP20 200 L','EXISTING','Havells heat pumps','Nos',1,'Nos','Different Havells GSTIN (MP depot)'),
 ('shyam','42/1253 · 26 Nov','COPPER BONDED KIT FOR SOLAR 48X2MTR ERTHING','', 'Earthing rod 48 mm × 2 m','EXISTING','Earthing rod','SET',1,'Nos','Rod only (owner, 10 Dec)'),
 ('shyam','42/1253','COPPER BONDED ROD LA BLACK INS. MT SPICKE','', 'LA spike copper bonded (black insulated)','NEW','LA (spike, stand)','PCS',1,'Nos',''),
 ('shyam','42/1253','CHEMICAL BENTONITE BAG 10 KG','', 'Earthing bag bentonite 10 kg','NEW','Earthing pit items','PCS',1,'Nos','Your standard is 25 kg — this is a separate item'),
 ('shyam','42/1253','HARDWARE','', '? (what is it)','NEW','','PCS',1,'Nos','CHECK: 30 pcs @ ₹340 — what is "Hardware"?'),
 ('shyam','42/1253','DELIVERY CHARGES','', '—','IGNORE','','',None,'','Not a material'),
 ('aris','ASPL/26-27/3357 · 26 Nov','620 WP WAAREE TOPCON NON DCR','', '620wp panel - Waaree (NDCR)','EXISTING','Solar panel','NOS',1,'Nos',''),
 ('pradeep','GST-741 · 20 Nov','Baron Aluminium Paint - 1 Ltr.','', 'Aluminium paint 1 L (Baron)','NEW','Consumables','Pcs',1,'Nos','Consumable — no stock'),
 ('pradeep','GST-741','Painting Brush - 25 mm','', 'Paint brush 25 mm','NEW','Consumables','Pcs',1,'Nos','Consumable'),
 ('pradeep','GST-590 · 23 Oct','Jasti Khilla (Kgs.)','', 'Jasti khilla','NEW','Screw, grip, khilla','Kgs',1,'Kg','Stocked by weight'),
 ('pradeep','GST-590','Cut Off Wheel - 14"','', 'Cut-off wheel 14"','NEW','Consumables','Pcs',1,'Nos','Consumable'),
 ('pradeep','GST-590','Carpetch - 150 Gm','', 'Carpetch 150 g','NEW','Consumables','Tin',1,'Nos','Consumable'),
 ('pradeep','GST-590','SDS Bolt (Taching)','', 'SDS bolt (tacking)','NEW','Fasteners','Pcs',1,'Nos',''),
 ('pradeep','GST-590','Baron - Aluminium Paint 100 Ml.','', 'Aluminium paint 100 ml (Baron)','NEW','Consumables','Tin',1,'Nos','Consumable'),
 ('pradeep','GST-590','Pop Rivet 1/4" X 3/4"','', 'Pop rivet 1/4" × 3/4"','EXISTING','Fasteners','Pcs',1,'Nos','Created 10 Dec'),
 ('abm','INV-000367 · 19 Nov / INV-000318 · 28 Oct','MONO RAIL 100X100','', 'Mono rail 100×100 (trapezoidal, Al)','EXISTING','Aluminium strut / rail','Sets',1,'Nos','CHECK: 1 "set" = 1 rail?'),
 ('abm','INV-000367','END CLAMP 30mm','', 'End Clamp STD 30mm (AL-6063 T6)','EXISTING','Clamps','pcs',1,'Nos',''),
 ('abm','INV-000367','MID CLAMP','', 'Mid Clamp STD (AL-6063 T6)','EXISTING','Clamps','pcs',1,'Nos',''),
 ('abm','INV-000367','RAIL NUT','', 'Rail Nut M8 (AL-6063 T6)','EXISTING','Fasteners','pcs',1,'Nos',''),
 ('abm','INV-000367','ALLEN BOLT M8X20','', 'Allen Bolt+SW M8x20 (SS304)','EXISTING','Fasteners','pcs',1,'Nos',''),
 ('abm','INV-000367','RIVET','', 'Rivet Multigrip STD (AW)','EXISTING','Fasteners','pcs',1,'Nos',''),
 ('abm','INV-000367 / INV-000318','EPDM RUBBER WITH BOTH SIDE GLUE','', 'EPDM Both-Side Glue 20x80','EXISTING','Fasteners','pcs',1,'Nos',''),
 ('2p','27-5687 · 5 Nov','Elmex-EWHY6-0.02F-0.03MM','EWHY6-0.02F-0.03MM', 'Y connector pair Elmex 6 sq mm','EXISTING','MC4 / Y connector','NOS',0.5,'Sets','Half of a pair'),
 ('2p','27-5687','Elmex-EWHY6-0.02M-0.03FF','EWHY6-0.02M-0.03FF', 'Y connector pair Elmex 6 sq mm','EXISTING','MC4 / Y connector','NOS',0.5,'Sets','Other half'),
 ('pv','PVS/26-27/0578 · 5 Nov','Goodwe GW80K-SMT 80 KW 3 Phase Inverter','GW80K-SMT', '80kw inverter - Goodwe','EXISTING','Inverter','pcs',1,'Nos','Serial: from the inverter'),
 ('zaral','7297/26-27 · 30 Oct','Cable Tray 100x50 1.6 Gi Perforated With Cover 1.2 mm (Gi)','', 'Cable tray 100×50 GI perforated 1.6 mm + 1.2 mm cover','NEW','Cable tray','mtr',1,'Meter','Scan the e-invoice only, not the handwritten bill'),
 ('zaral','7297/26-27','Freight Income-GST @18%','', '—','IGNORE','','',None,'','Not a material'),
 ('shreeji','IN/26-27/07343 · 29 Oct','POLYCAB 4CX16SQ.MM FRLSH CU FLEXIBLE CABLE','PMFRLS4X16', '16sqmm 4-core cable - Copper Flexible (FRLSH)','NEW','AC / earthing cable — copper','MTR',1,'Meter','NOT the single-core 16sqmm Black'),
 ('solaryaan','26-27/T-11641 · 23 Oct','Solaryaan - GTI - SYS3600W','SYS3600W', '3.6kw inverter - Solaryaan','EXISTING','Inverter','NOS',1,'Nos','Serial 119116126J05078'),
]

wb = Workbook(); ws = wb.active; ws.title = 'Supplier → our item'
hdr = ['#', 'Supplier', 'Supplier GSTIN', 'Invoice', 'Supplier wording (as printed)', 'Supplier code / model', 'Our item', 'Status', 'Family', 'Invoice unit', '1 invoice unit =', 'Stock unit', 'Note / CHECK', 'OK? (✓ / correction)']
ws.append(hdr)
for c in ws[1]: c.fill, c.font, c.alignment, c.border = HEAD, HF, W, BOX
for i, r in enumerate(R, 1):
    sup, gst = S[r[0]]
    ws.append([i, sup, gst, r[1], r[2], r[3], r[4], r[5], r[6], r[7], r[8], r[9], r[10], ''])
    row = ws[ws.max_row]
    for c in row: c.alignment, c.border = W, BOX
    if r[5] == 'NEW':
        for c in row[6:9]: c.fill = NEW
    if r[5] == 'IGNORE':
        for c in row: c.fill = IGN
    if r[10].startswith('CHECK'):
        row[12].fill = CHK; row[12].font = Font(bold=True)
for col, w in zip('ABCDEFGHIJKLMN', (4, 24, 19, 22, 48, 20, 40, 10, 22, 9, 9, 9, 46, 16)):
    ws.column_dimensions[col].width = w
ws.freeze_panes = 'E2'

rm = wb.create_sheet('Read me', 0)
for l in [
    f'NRG — Supplier wording → our items {VERSION} (10 Dec 2026)',
    '',
    'Built from the 30 practice invoices. Each row: how the supplier writes the item → which item it is in our app → unit conversion.',
    'Green = a new item to create. Grey = not a material (freight etc.), always left out. Yellow = needs your decision.',
    'Please mark the last column ✓ or write the correction. After that I load every row into the supplier memory, so when these',
    "suppliers' invoices are really scanned, the lines go green on their own (remembered for this supplier).",
    '',
    'Not in the table: the Vashi Integrated Solutions invoice (billed to Accura, not to NRG — never scan it).',
    'NEEC GST-903: the discount line is a one-time settlement — use the printed rates.',
    'Pradeep GST-590: the Amount column includes GST — the rate is the "Price" column.',
]:
    rm.append([l])
rm['A1'].font = Font(bold=True, size=13); rm.column_dimensions['A'].width = 140
wb.save(OUT); print(OUT, len(R))
