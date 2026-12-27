# Parklane Solitaire - 3D viewer builder (build3d.py v1.2, 2026-12-27) - NRG Technologists
# v1.2: structure view looks north under the north wing frame (east of C2); own caption for the south view.
# v1.1: camera pulled back for the 46 m tower (scene extent = roof height); wing labels over the largest group of panels.
# Builds one self-contained 3D file per panel option (625 Wp and 710 Wp) from the approved step 3 v1.2 layout
# (src/walk v1.2.json, walk.py v1.2), with the Design Lab viewer look (src/viewer/viewer.template.html v2.3-pk1).
# Tower: C shape from the brochure plan, 14 floors of flats over a ground floor (roof 45.6 m, assumed), parapet 1.0 m,
# turned 3 deg clockwise from north. Cabins 15 ft (4.57 m). Panels portrait, 10 deg south, lowest edge 3.0 m above the
# terrace; each table is one tilted plane (2 or 3 rows). Frames, columns and base plates are drawn by the viewer.
#   <venv>/bin/python build3d.py  -> output/"Parklane Solitaire - 3D v1.0 - 625 Wp.html" and "... - 710 Wp.html"
import json, math, os, sys, base64
VER = 'v1.0'   # 3D file version (build3d.py v1.1 makes 3D v1.0)
here = os.path.dirname(os.path.abspath(__file__))
L = json.load(open(os.path.join(here, 'src/walk v1.2.json')))
ROOF_H, PARAPET, CAB_H, LOW, TILT = 45.6, 1.0, 4.57, L['low'], math.radians(10)
ROT = math.radians(3.0)
VIEWER = os.path.join(here, 'src/viewer'); LIB = os.path.join(here, '../../design-lab/worker/viewer')

def site(u, v):
    """building frame (u east, v north, m) -> viewer site frame (x east, y south), with the 3 deg turn"""
    E = u * math.cos(ROT) + v * math.sin(ROT); N = -u * math.sin(ROT) + v * math.cos(ROT)
    return [round(E, 3), round(-N, 3)]

def outline_cw(pts):
    P = [site(*p) for p in pts[:-1]] if pts[0] == pts[-1] else [site(*p) for p in pts]
    a = sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(P, P[1:] + P[:1]))
    return P if a < 0 else P[::-1]          # clockwise in x east / y south (as the Design Lab writes it)

def build(kind):
    K = L['%s_one' % kind]; pw, pd, wp = K['pw'], K['pd'], K['wp']
    roof = outline_cw(L['roof'])
    faces = [{'key': 'R1', 'kind': 'flat', 'used': True, 'parapet': PARAPET, 'roof': 1, 'down': [0, 1],
              'poly': [[x, y, ROOF_H] for x, y in roof]}]
    buildings = [{'no': 1, 'name': 'Parklane Solitaire', 'kind': 'flat', 'outline': roof, 'h': ROOF_H, 'base': 0.0,
                  'parapet': PARAPET, 'used': True, 'onRoof': False, 'faces': ['R1']}]
    obstacles = []
    for k, c in L['cabins'].items():
        P = outline_cw(c)
        xs, ys = [p[0] for p in P], [p[1] for p in P]
        obstacles.append({'kind': 'cabin', 'poly': P, 'base': ROOF_H, 'top': ROOF_H + CAB_H, 'zs': [ROOF_H] * len(P),
                          'area': round((max(xs) - min(xs)) * (max(ys) - min(ys)), 2)})
    modules, labels, sx, sy, sz, n = [], [], 0, 0, 0, 0
    for name, b in K['blocks'].items():
        bx = by = bn = 0; top = 0; pts = []
        for t in b['tables']:
            vt = t[0][0]
            for v, us in t:
                zl = ROOF_H + LOW + (v - vt) * math.tan(TILT); zh = zl + pd * math.tan(TILT)
                for u in us:
                    c = [site(u, v + pd) + [round(zh, 3)], site(u + pw, v + pd) + [round(zh, 3)],
                         site(u + pw, v) + [round(zl, 3)], site(u, v) + [round(zl, 3)]]
                    modules.append({'c': c, 'o': 'P', 'k': 'flat', 'base': ROOF_H})
                    m = site(u + pw / 2, v + pd / 2); bx += m[0]; by += m[1]; bn += 1; top = max(top, zh); pts.append((u, m))
                    sx += m[0]; sy += m[1]; sz += (zl + zh) / 2; n += 1
        if bn:
            pts.sort(key=lambda q: q[0]); groups, cur = [], [pts[0]]
            for q in pts[1:]:
                if q[0] - cur[-1][0] > 2.0: groups.append(cur); cur = []
                cur.append(q)
            groups.append(cur); g = max(groups, key=len)
            labels.append({'x': sum(q[1][0] for q in g) / len(g), 'y': sum(q[1][1] for q in g) / len(g), 'z': top + 1.6,
                           't': name, 's': '%d panels · %.2f kWp' % (bn, bn * wp)})
    for k, c in L['cabins'].items():
        if k.startswith('C'):
            P = [site(*p) for p in c[:-1]]; cx = sum(p[0] for p in P) / len(P); cy = sum(p[1] for p in P) / len(P)
            labels.append({'x': cx, 'y': cy, 'z': ROOF_H + CAB_H + 1.0, 't': 'Stair + lift cabin ' + k, 's': '15 ft'})
    xs = [p[0] for p in roof]; ys = [p[1] for p in roof]
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    extent = math.hypot(max(xs) - min(xs), max(ys) - min(ys)) / 2
    total = n; kwp = round(total * wp, 2); units = int(round(kwp * 1450, -2))
    head = '%d × %d Wp = %.2f kWp' % (total, wp * 1000, kwp)
    # structure view: low, from the south-west, under the east wing tables south of C3
    nw = max(K['blocks']['North wing']['tables'], key=lambda t: sum(len(r[1]) for r in t))
    v0 = nw[0][0]; east = [u for u in nw[0][1] if u > 24.0] or nw[0][1]; u0 = sum(east) / len(east)
    st = site(u0, v0 + 1.0)
    scene = {
        'title': 'Parklane Solitaire — %s solar (3D %s)' % (head, VER),
        'spec': ['Parklane Solitaire, Vishwamitri Rd', 'NEW %s' % head, 'Option 1: common 70 kW · Option 2: 1 panel per flat (84 flats)',
                 '≈ %s units a year' % format(units, ','), 'Structure 3 m · cabins 15 ft · tables 2-3 rows'],
        'note': 'Concept visualisation · roof from the brochure plan fitted on Google satellite; 14 floors, heights and facade representative — verify on site · 3D %s' % VER,
        'center': [round(cx, 3), round(cy, 3)], 'extent': round(max(extent, ROOF_H), 2),
        'focus': [round(sx / n, 3), round(sy / n, 3), round(sz / n, 3)], 'roofMid': round(ROOF_H * 0.55, 2),
        'ground': None, 'faces': faces, 'obstacles': obstacles, 'modules': modules, 'style': 'residential', 'buildings': buildings,
        'walkways': [], 'inverter': None, 'labels': labels,
        'timeline': [{'at': 0, 't': 'Parklane Solitaire', 's': head},
                     {'at': 10, 't': 'Panels above the stair cabins\' shade', 's': 'Lowest edge 3 m · 10° south · walkways between tables for cleaning'},
                     {'at': 32, 't': '%s kWp in all' % kwp, 's': '≈ %s units a year' % format(units, ',')}],
        'duration': 40, 'capAll': head + ' · 14-floor tower', 'capClose': 'Tables 2-3 rows deep, walkways for cleaning, 15 ft cabins kept clear of panels',
        'structView': {'az': 195, 'el': 10, 'dist': 9, 't': [st[0], st[1], ROOF_H + 1.6]},
        'capSouth': '14-floor tower · heights and facade representative — verify on site',
        'capStruct': 'One GI column under each panel row, rafters about every 2.5 panels, base plates · no cross bracing',
    }
    tpl = open(os.path.join(VIEWER, 'viewer.template.html'), encoding='utf-8').read()
    three = open(os.path.join(LIB, 'three-r158.min.js'), encoding='utf-8').read()
    if three.startswith('console.warn('): three = '0' + three[three.index(')') + 1:]
    logo = 'data:image/png;base64,' + base64.b64encode(open(os.path.join(LIB, 'nrg-logo.png'), 'rb').read()).decode()
    html = (tpl.replace('/*__TITLE__*/', scene['title']).replace('/*__LOGO__*/', logo)
               .replace('/*__SCENE__*/null', json.dumps(scene, separators=(',', ':'), ensure_ascii=False).replace('</', '<\\/'))
               .replace('/*__THREE__*/', three))
    out = os.path.join(here, 'output', 'Parklane Solitaire - 3D %s - %s Wp.html' % (VER, kind))
    open(out, 'w', encoding='utf-8').write(html)
    print(out, total, kwp)

for k in ('625', '710'): build(k)
