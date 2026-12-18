# Version: v2 (2026-12-18) — owner: inverter on the terrace, EAST parapet wall, south end. Home runs added (route,
#   lengths, sizes, voltage drop): along the row to its east end, across onto the east parapet, along it to the inverter.
# Was v1 (2026-12-18) — Rajesh Parikh residence: layout redrawn north-up + string / wiring layout
# 62 x Waaree 625 Wp (38.75 kWp) on the terrace, raised tables in 6 rows (portrait, long side N–S, facing south),
# one Sungrow 33 kW (SG33CX, 3 MPPT). Geometry read off the client drawing "TOTAL 62 SOLAR PANELS (38.4 KW)"
# (owner's phone screenshot, north = right side of the screen), turned so north is up.
# Rows numbered from the south: T1 = 4, T2 = 11, T3 = 6, T4 = 13, T5 = 14, T6 = 14; east ends in line.
#   python3 parikh_wiring.py   ->  Rajesh-Parikh_Wiring-Layout_v1.png
import os

from PIL import Image, ImageDraw, ImageFont

VERSION = 'v2'
HERE = os.path.dirname(os.path.abspath(__file__))
BRAND = 'WAAREE'

# ---------------------------------------------------------------- geometry (px of the north-up drawing, 35.2 px = 1 m)
PPM = 35.2
EAST = 790                     # common east end of all rows
CW = 40.6                      # panel pitch along a row (1.134 m + gap)
ROWS = {                       # name: (panels, west x, top y, bottom y)
    'T6': (14, 222, 130, 215),
    'T5': (14, 222, 245, 325),
    'T4': (13, 262, 357, 440),
    'T3': (6, 545, 475, 555),
    'T2': (11, 345, 590, 670),
    'T1': (4, 385, 707, 790),
}
T1_OFFSET = 6                  # T1's panels sit under T2's columns 6–9 counted from the east
OUTLINE = [(120, 25), (830, 25), (830, 705), (645, 705), (645, 840), (275, 840), (275, 485),
           (120, 485), (120, 365), (150, 365), (150, 230), (120, 230)]


def cell(row, k):
    """panel k of a row, counted from the EAST end (0 = east) -> (x0, y0, x1, y1)"""
    n, xw, y0, y1 = ROWS[row]
    if row == 'T1':
        k = k - T1_OFFSET
        x1 = 545 - k * CW
    else:
        x1 = EAST - k * CW
    return x1 - CW + 2, y0, x1 - 1, y1


def centre(row, k):
    x0, y0, x1, y1 = cell(row, k)
    return (x0 + x1) / 2, (y0 + y1) / 2


def run(row, a, b):
    step = 1 if b >= a else -1
    return [(row, k) for k in range(a, b + step, step)]


# ---------------------------------------------------------------- strings (owner's rules: ends together, + meets +, never red by black)
STRINGS = [
    # MPPT 1: Y pair, mirror images meeting at columns 7 / 8 of T6 and T5
    ('S1', 1, run('T6', 6, 0) + run('T5', 0, 6)),          # + T6 col 7, − T5 col 7 (cols counted 1.. from the east)
    ('S2', 1, run('T6', 7, 13) + run('T5', 13, 7)),        # + T6 col 8, − T5 col 8  -> + beside +, − beside −
    # MPPT 2: T3 + T4 (19)
    ('S3', 2, run('T3', 5, 0) + run('T4', 0, 12)),         # + T3 west end, − T4 west end (− beside S2's −)
    # MPPT 3: T2 + T1 (15)
    ('S4', 3, run('T2', 0, 10) + run('T1', 9, 6)),         # + T2 east end, − T1 east end
]
SCOL = {'S1': '#e6194b', 'S2': '#f58231', 'S3': '#4363d8', 'S4': '#3cb44b'}

# ---------------------------------------------------------------- electrical (TO CONFIRM against the datasheets)
VOC, VMP, ISC, IMP = 49.4, 41.4, 15.95, 15.10        # Waaree 625 Wp TOPCon, typical
BETA_VOC, GAMMA_VMP = -0.0025, -0.0029               # per °C
INV = dict(name='Sungrow SG33CX', vmax=1100, standby=1000, mppt=(200, 1000), i_mppt=26.0, isc_mppt=40.0, n_mppt=3)


def checks():
    out = []
    for m in (1, 2, 3):
        ss = [s for s in STRINGS if s[1] == m]
        n = len(ss[0][2])
        voc5 = n * VOC * (1 + BETA_VOC * (5 - 25))
        vmp70 = n * VMP * (1 + GAMMA_VMP * (70 - 25))
        out.append((m, '+'.join(s[0] for s in ss), n, len(ss), voc5, vmp70, len(ss) * IMP, len(ss) * ISC))
    return out


# ---------------------------------------------------------------- home runs (owner: inverter on the east parapet, south end)
INV_XY = (812, 684)            # inverter on the inside face of the east parapet (x 830), just north of the corner (y 705)
WALL_X = 822                   # cables clipped along the inside of the east parapet
ALLOW = 3.0                    # m per conductor: down off the structure onto the parapet, into the inverter, slack
R4, R6 = 5.09e-3, 3.39e-3      # ohm/m, 4 / 6 sq mm tinned Cu at 20 °C


def y_point(row):
    """the Y-connector of S1 + S2 sits under the panels between columns 7 and 8 of the row"""
    (xa, ya), (xb, yb) = centre(row, 6), centre(row, 7)
    return (xa + xb) / 2, (ya + yb) / 2


def home_runs():
    """[(mppt, pol, label, size, waypoints px)] — along the row to its east end, onto the east parapet, to the inverter"""
    ix, iy = INV_XY
    T1_EAST, NOTCH_X, NOTCH_Y = 545, 637, 713       # T1 ends short of the east wall: go to the notch wall, then east
    ends = [(1, '+', 'Y+ (S1+S2)', 6, y_point('T6')), (1, '−', 'Y− (S1+S2)', 6, y_point('T5')),
            (2, '+', 'S3 +', 4, centre('T3', 5)), (2, '−', 'S3 −', 4, centre('T4', 12)),
            (3, '+', 'S4 +', 4, centre('T2', 0)), (3, '−', 'S4 −', 4, centre('T1', 6))]
    out = []
    for m, pol, lab, mm2, (x, y) in ends:
        if y > 700:                                   # T1, south of the notch
            pts = [(x, y), (NOTCH_X, y), (NOTCH_X, NOTCH_Y), (WALL_X, NOTCH_Y), (WALL_X, iy), (ix, iy)]
        else:
            pts = [(x, y), (WALL_X, y), (WALL_X, iy), (ix, iy)]
        out.append((m, pol, lab, mm2, pts))
    return out


def run_len(pts):
    return sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(pts, pts[1:])) / PPM + ALLOW


def label_corners(seq):
    """label corner on the + side: panels joined east–west; + east -> 'NE' (as delivered), + west -> 'SW' (turned 180°)"""
    out = {}
    for i, c in enumerate(seq):
        nxt = seq[i + 1] if i + 1 < len(seq) else None
        prv = seq[i - 1] if i > 0 else None
        if nxt and nxt[0] == c[0]:
            plus_east = nxt[1] > c[1]            # next panel is further WEST (higher k) -> − faces west, + faces east
        elif prv and prv[0] == c[0]:
            plus_east = prv[1] < c[1]
        else:
            plus_east = True
        out[c] = 'NE' if plus_east else 'SW'
    return out


def font(sz, bold=False):
    return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf' % ('-Bold' if bold else ''), sz)


def main():
    used = [c for _, _, s in STRINGS for c in s]
    assert len(used) == 62 and len(set(used)) == 62
    S, OX, OY = 1.25, 30, 130                      # drawing scale and offset on the sheet

    def P(x, y):
        return OX + x * S, OY + y * S
    im = Image.new('RGB', (2000, 1300), 'white')
    d = ImageDraw.Draw(im)
    d.text((30, 20), f'Rajesh Parikh residence — 38.75 kWp — layout (north up) and wiring layout ({VERSION})', fill='#1e3a8a', font=font(30, True))
    d.text((30, 62), f'62 × Waaree 625 Wp (portrait, raised tables facing south) · 1 × {INV["name"]} (3 MPPT) · 4 strings: 14 + 14 (Y) · 19 · 15',
           fill='#333', font=font(17))
    d.text((30, 88), 'Redrawn from the client drawing "TOTAL 62 SOLAR PANELS (38.4 KW)" turned so north is up · rows numbered from the south (T1–T6)',
           fill='#555', font=font(14))
    # terrace, services
    d.polygon([P(*p) for p in OUTLINE], outline='#111', width=4)
    d.rectangle([P(30, 230), P(150, 365)], outline='#555', width=2)
    d.text(P(90, 297), "13'-6\"", fill='#555', font=font(12, True), anchor='mm')
    d.rectangle([P(258, 482), P(352, 552)], fill='#e5e7eb', outline='#111', width=2)
    d.text(P(305, 517), 'TFA', fill='#111', font=font(13, True), anchor='mm')
    d.text(P(305, 562), '(fresh-air unit)', fill='#555', font=font(11), anchor='mt')
    for x in (375, 425, 490, 540, 590, 640, 690):
        d.rectangle([P(x, 47), P(x + 40, 70)], fill='#f1f5f9', outline='#64748b')
    d.text(P(560, 40), 'SPLIT / VRF ODUs (north parapet)', fill='#64748b', font=font(12, True), anchor='mb')
    d.rectangle([P(170, 50), P(270, 85)], fill='#f1f5f9', outline='#64748b')
    d.text(P(220, 92), 'HEAT PUMPS', fill='#64748b', font=font(11, True), anchor='mt')
    d.rectangle([P(290, 605), P(322, 650)], fill='#f1f5f9', outline='#64748b')
    d.text(P(306, 655), 'TFA ODU', fill='#64748b', font=font(10, True), anchor='mt')
    # north arrow
    nx, ny = 1110, 170
    d.polygon([(nx, ny - 40), (nx - 14, ny + 6), (nx, ny - 4), (nx + 14, ny + 6)], fill='#111')
    d.text((nx, ny - 46), 'N', fill='#111', font=font(22, True), anchor='mb')
    # row names
    for r, (n, xw, y0, y1) in ROWS.items():
        xa = 385 if r == 'T1' else xw
        if r == 'T2':                                  # west of T2 is the TFA ODU: label above the row's west end
            d.text(P(xa, y0 - 3), f'{r} · {n}', fill='#1f3bb8', font=font(15, True), anchor='lb')
        else:
            d.text(P(xa - 6, (y0 + y1) / 2), f'{r} · {n}', fill='#1f3bb8', font=font(15, True), anchor='rm')
    # panels + label corners
    for sid, m, seq in STRINGS:
        corners = label_corners(seq)
        for c in seq:
            x0, y0, x1, y1 = cell(*c)
            a, b = P(x0, y0)
            e, f = P(x1, y1)
            d.rectangle([a, b, e, f], fill=SCOL[sid], outline='#1f2937')
            s = 10
            if corners[c] == 'NE':
                d.polygon([(e, b), (e - s, b), (e, b + s)], fill='#fde047', outline='#111')
                d.text((e - 2, b + s + 1), BRAND, fill='#111', font=font(7, True), anchor='rt')
            else:
                d.polygon([(a, f), (a + s, f), (a, f - s)], fill='#fde047', outline='#111')
                d.text((a + 2, f - s - 1), BRAND, fill='#111', font=font(7, True), anchor='lb')
    # wiring
    for sid, m, seq in STRINGS:
        pts = [P(*centre(*c)) for c in seq]
        d.line(pts, fill='white', width=3)
        for (x, y), sym in ((pts[0], '+'), (pts[-1], '−')):
            d.ellipse([x - 11, y - 11, x + 11, y + 11], fill='white', outline='black', width=2)
            d.text((x, y), sym, fill='black', font=font(16, True), anchor='mm')
        for a, b in zip(seq, seq[1:]):
            if a[0] != b[0]:                               # row hop across the 3 ft aisle
                pa, pb = P(*centre(*a)), P(*centre(*b))
                mx, my = (pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2
                d.rectangle([mx - 8, my - 7, mx + 8, my + 7], fill='#ffd400', outline='black')
                d.text((mx, my), 'J', fill='black', font=font(10, True), anchor='mm')
        mid = pts[len(pts) // 2 + 3]
        d.rounded_rectangle([mid[0] - 40, mid[1] - 13, mid[0] + 40, mid[1] + 13], 4, fill='white', outline='black')
        d.text(mid, f'{sid} · M{m}', fill='black', font=font(14, True), anchor='mm')
    # Y-connectors for S1 + S2 between columns 7 and 8
    for row, pol, col in (('T6', '+', '#d62828'), ('T5', '−', '#111111')):
        xa, ya = P(*centre(row, 6))
        xb, yb = P(*centre(row, 7))
        ym = (ya + yb) / 2
        yy = ym - 34 if row == 'T6' else ym + 34
        for xx in (xa, xb):
            d.line([(xx, ym), (xx, yy), ((xa + xb) / 2, yy)], fill=col, width=3)
        cx = (xa + xb) / 2
        d.ellipse([cx - 10, yy - 10, cx + 10, yy + 10], fill=col, outline='black')
        d.text((cx, yy), 'Y', fill='white', font=font(12, True), anchor='mm')
    yx, yy = P(*centre('T6', 6))
    d.text((yx + 22, yy - 92), 'Y+ (S1 + S2)', fill='#d62828', font=font(13, True), anchor='ls')
    yx, yy = P(*centre('T5', 6))
    d.text((yx + 30, yy + 50), 'Y− (S1+S2)', fill='#111', font=font(13, True))
    # home runs + inverter
    for m, pol, lab, mm2, pts in home_runs():
        off = -3 if pol == '+' else 3
        q = [P(x, y) for x, y in pts]
        q = [(a + off, b + off) for a, b in q]
        col = '#d62828' if pol == '+' else '#111111'
        for a, b in zip(q, q[1:]):                                   # dashed: cable on its route
            n = max(1, int((abs(b[0] - a[0]) + abs(b[1] - a[1])) / 10))
            for i in range(0, n, 2):
                t0, t1 = i / n, min(1, (i + 1) / n)
                d.line([(a[0] + (b[0] - a[0]) * t0, a[1] + (b[1] - a[1]) * t0), (a[0] + (b[0] - a[0]) * t1, a[1] + (b[1] - a[1]) * t1)], fill=col, width=3)
    ix, iy = P(*INV_XY)
    d.rectangle([ix - 34, iy - 26, ix + 10, iy + 26], fill='#22c55e', outline='black', width=2)
    d.line([(ix - 34, iy + 26), (ix + 10, iy - 26)], fill='black', width=1)
    d.text((ix + 30, iy - 10), 'INVERTER', fill='#065f46', font=font(13, True), anchor='lm')
    d.text((ix + 30, iy + 8), 'Sungrow 33 kW', fill='#065f46', font=font(12), anchor='lm')
    d.text((ix + 30, iy + 24), 'on the east parapet', fill='#065f46', font=font(11), anchor='lm')
    # side panel: schedule + checks
    x0, y = 1235, 230
    d.text((x0, y), 'STRING / MPPT SCHEDULE', fill='#111', font=font(18, True))
    y += 30
    cols = [x0, x0 + 70, x0 + 135, x0 + 420, x0 + 520]
    for xx, h in zip(cols, ['STRING', 'MPPT', 'PANELS (rows, columns from the east)', 'COUNT', 'ENDS']):
        d.text((xx, y), h, fill='#111', font=font(13, True))
    y += 24
    info = {'S1': ('T6 c1–7 + T5 c1–7', 'col 7 of T6 / T5'), 'S2': ('T6 c8–14 + T5 c8–14', 'col 8 of T6 / T5'),
            'S3': ('T3 c1–6 + T4 c1–13', 'west ends of T3 / T4'), 'S4': ('T2 c1–11 + T1 (4)', 'east ends of T2 / T1')}
    for sid, m, seq in STRINGS:
        for xx, v in zip(cols, [sid, f'MPPT {m}', info[sid][0], str(len(seq)), info[sid][1]]):
            d.text((xx, y), v, fill=SCOL[sid] if v == sid else '#111', font=font(13, sid == v))
        y += 22
    y += 14
    d.text((x0, y), 'DESIGN CHECK (values to confirm on the datasheets)', fill='#111', font=font(16, True))
    y += 26
    for m, names, n, k, voc5, vmp70, imp, isc in checks():
        ok_v = '✓' if voc5 < INV['standby'] else '⚠ above 1,000 V standby'
        ok_i = '✓' if imp <= INV['i_mppt'] else f'⚠ > {INV["i_mppt"]:.0f} A: slight clipping at peak'
        d.text((x0, y), f'MPPT {m} ({names}): {k} × {n} · Voc@5 °C {voc5:,.0f} V {ok_v} · Vmp@70 °C {vmp70:,.0f} V ✓', fill='#111', font=font(13))
        y += 20
        d.text((x0 + 20, y), f'Imp {imp:.1f} A {ok_i} · Isc {isc:.1f} A ≤ {INV["isc_mppt"]:.0f} A ✓', fill='#111', font=font(13))
        y += 24
    y += 8
    d.text((x0, y), 'HOW IT IS WIRED', fill='#111', font=font(16, True))
    y += 26
    notes = ['• Every string goes out along one row and back along the next (one hop',
             '  across the 3 ft aisle, J), so its + and − end up side by side.',
             '• S1 and S2 are mirror images: + beside + (T6) and − beside − (T5) at',
             '  columns 7 / 8 → one + Y and one − Y, one 6 sq mm home run to MPPT 1.',
             '• S3 (19) on MPPT 2 and S4 (15) on MPPT 3, each with its own home run.',
             '  Their − ends never sit next to another string\'s + end.',
             f'• Yellow corner = {BRAND} label, on each panel\'s + side: top-right as',
             '  delivered, bottom-left = panel turned 180°; it flips on the return row.',
             '• Y-connectors must be rated ≥ 40 A, same make as the panel connectors.',
             '• Home runs (dashed): along the row (under the panels) to its east end,',
             '  across onto the east parapet, clipped along it to the inverter.']
    for t in notes:
        d.text((x0, y), t, fill='#333', font=font(13))
        y += 20
    y += 12
    d.text((x0, y), 'DC HOME RUNS (per conductor, incl. 3 m for drops / tails)', fill='#111', font=font(16, True))
    y += 26
    hc = [x0, x0 + 70, x0 + 190, x0 + 290, x0 + 380, x0 + 470]
    for xx, h in zip(hc, ['MPPT', 'FROM', 'CABLE', '+ (m)', '− (m)', 'ΔV']):
        d.text((xx, y), h, fill='#111', font=font(13, True))
    y += 22
    hr = home_runs()
    tot = {4: 0.0, 6: 0.0}
    for m in (1, 2, 3):
        pr = [h for h in hr if h[0] == m]
        lp, lm = run_len(pr[0][4]), run_len(pr[1][4])
        n = len([s for s in STRINGS if s[1] == m][0][2])
        k = len([s for s in STRINGS if s[1] == m])
        mm2 = pr[0][3]
        vd = k * IMP * (R6 if mm2 == 6 else R4) * (lp + lm) / (n * VMP) * 100
        tot[mm2] += lp + lm
        for xx, v in zip(hc, [f'MPPT {m}', pr[0][2].split(' ')[0] if m > 1 else 'Y pair', f'{mm2} sq mm', f'{lp:.1f}', f'{lm:.1f}', f'{vd:.2f} %']):
            d.text((xx, y), v, fill='#111', font=font(13))
        y += 20
    jumps = sum(1 for _, _, sq in STRINGS for a, b in zip(sq, sq[1:]) if a[0] != b[0])
    y += 4
    d.text((x0, y), f'6 sq mm: {tot[6]:.0f} m → order {int(-(-tot[6] * 1.1 // 5) * 5)} m · 4 sq mm: {tot[4]:.0f} m + {jumps} row-hop jumpers × 3 m '
           f'→ order {int(-(-(tot[4] + jumps * 3) * 1.1 // 5) * 5)} m', fill='#111', font=font(13, True))
    y += 20
    d.text((x0, y), 'Y-connector sets: 1 (≥ 40 A) · MC4 pairs: 6 home-run ends + 4 jumpers + spares', fill='#111', font=font(13))
    y += 30
    d.text((x0, y), 'TO CONFIRM: Waaree 625 Wp datasheet (Voc, Isc, β) · AC: where is the meter / LT panel? ·', fill='#b45309', font=font(13, True))
    y += 20
    d.text((x0, y), 'SG33CX version (26 A or 30 A+ per MPPT) · roof outline on site.', fill='#b45309', font=font(13, True))
    d.text((30, im.height - 34), f'NRG Technologists · Rajesh Parikh wiring layout {VERSION} · 18-12-2026 · redrawn from the client drawing — verify on site',
           fill='#777', font=font(13))
    out = os.path.join(HERE, f'Rajesh-Parikh_Wiring-Layout_{VERSION}.png')
    im.save(out)
    for c in checks():
        print(c)
    print(out)


if __name__ == '__main__':
    main()
