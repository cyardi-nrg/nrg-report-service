# Parklane Solitaire - 2D panel layout engine (layout.py v1.1, 2026-12-27)
# Building frame: u = east (m), v = north (m), origin = SW outer corner of the west wing.
# Geometry from the brochure typical floor plan (15.4 px/m, plan-right = north), see outline.py v1.2.
# Rules: tables 1 or 2 rows deep (cleaning), walkway 0.6 m behind a 1-row and 1.0 m behind a 2-row table (no table
# shades the one behind it, Dec 10 am - 2 pm); 15 ft cabins with their winter shade kept free; legs inside the parapet.
import json, math, sys
from shapely.geometry import Polygon, box, LineString
from shapely.ops import unary_union
PPM = 15.4
def M(p): return ((p[1] - 40) / PPM, (p[0] - 63) / PPM)
ROOF_PLAN = [(65,40),(512,40),(512,128),(580,128),(580,527),(552,527),(552,650),(63,650),(63,545),(150,545),(150,532),
             (270,532),(270,525),(345,525),(345,532),(460,532),(460,137),(115,137),(115,125),(65,125)]
CAB_PLAN = {'C1': [(248,40),(330,40),(330,137),(248,137)], 'L1': [(185,40),(222,40),(222,72),(185,72)],
            'L2': [(352,40),(390,40),(390,72),(352,72)], 'C2': [(458,300),(585,300),(585,377),(458,377)],
            'C3': [(268,525),(345,525),(345,650),(268,650)]}
WALL, CAB_H, GAP = 0.23, 4.57, 0.02
LOW = float(sys.argv[3]) if len(sys.argv) > 3 else 2.1   # lowest panel edge above the terrace (m)
WALK = {1: 0.6, 2: 1.0}
PANELS = {'625': (1.134, 2.382, 0.625), '710': (1.303, 2.384, 0.710)}
TILT = math.radians(10)
OVH = float(sys.argv[1]) if len(sys.argv) > 1 else 0.0       # panel overhang beyond the outer parapet (m)
TAG = sys.argv[2] if len(sys.argv) > 2 else 'base'
roof = Polygon([M(p) for p in ROOF_PLAN])
inner = roof.buffer(-WALL, join_style=2)
cabs = {k: Polygon([M(p) for p in v]) for k, v in CAB_PLAN.items()}
dh = CAB_H - LOW
north, side = dh / 0.84, dh * 1.33 * 0.5
keep = []
for k, c in cabs.items():
    x0, y0, x1, y1 = c.bounds
    keep.append(box(x0 - 0.5, y0 - 0.5, x1 + 0.5, y1 + 0.5))
    keep.append(box(x0 - side, y0, x1 + side, y1 + north))
area_ok = (roof.buffer(OVH, join_style=2) if OVH > 0 else inner)
free = area_ok.difference(unary_union(keep))
ZONES = {'West wing': box(-2, -2, 6.6, 25.4), 'North wing': box(-2, 25.4, 42, 40), 'East wing': box(31.2, -2, 42, 25.4)}

def intervals(reg, vb, pd):
    cur = None
    for k in range(13):
        v = vb + 0.002 + (pd - 0.004) * k / 12
        g = reg.intersection(LineString([(-5, v), (50, v)]))
        iv = [(min(a[0] for a in s.coords), max(a[0] for a in s.coords)) for s in getattr(g, 'geoms', [g]) if not s.is_empty and s.length > 0]
        if cur is None: cur = iv
        else:
            cur = [(max(a0, b0), min(a1, b1)) for a0, a1 in cur for b0, b1 in iv if min(a1, b1) - max(a0, b0) > 0.05]
        if not cur: return []
    return cur

def row(reg, vb, pd, pw):
    cols = []
    for a, b in intervals(reg, vb, pd):
        n = int((b - a + GAP) // (pw + GAP))
        if n > 0:
            L = n * pw + (n - 1) * GAP
            cols.append((a + (b - a - L) / 2, n))
    return cols

def nrow(cols): return sum(n for _, n in cols)

def pack(zone, pw, pd, vlo, vhi, step=0.05):
    reg = free.intersection(zone)
    N = int((vhi - vlo) / step) + 1
    vs = [vlo + i * step for i in range(N)]
    rowcache = {}
    def R(i):
        if i not in rowcache: rowcache[i] = row(reg, vs[i], pd, pw)
        return rowcache[i]
    di = int(round((pd + GAP) / step))
    best = [(0, None)] * (N + 400)
    # DP from the north end down: best[i] = most panels using tables whose low edge is at or after vs[i]
    for i in range(N - 1, -1, -1):
        b = best[i + 1] if i + 1 < N else (0, None)
        for rows in (1, 2):
            top = vs[i] + rows * pd + (rows - 1) * GAP
            if top > vhi + 1e-6: continue
            r = [R(i)] + ([R(i + di)] if rows == 2 and i + di < N else [])
            if rows == 2 and len(r) < 2: continue
            if any(not x for x in r): continue
            cnt = sum(nrow(x) for x in r)
            j = i + int(math.ceil((rows * pd + (rows - 1) * GAP + WALK[rows]) / step))
            rest = best[j] if j < N else (0, None)
            if cnt + rest[0] > b[0]:
                b = (cnt + rest[0], (i, rows, j))
        best[i] = b
    tables, i = [], 0
    while i < N and best[i][1] is not None:
        i0, rows, j = best[i][1]
        tables.append([(vs[i0] + k * (pd + GAP), R(i0 + k * di)) for k in range(rows)])
        i = j
    return tables

def count(ts): return sum(nrow(c) for t in ts for _, c in t)

def solve(kind):
    pw, pd = PANELS[kind][0], PANELS[kind][1] * math.cos(TILT)
    res = {}
    bN = None
    for k in range(0, 30):
        vlo = 25.0 + k * 0.1
        t = pack(ZONES['North wing'], pw, pd, vlo, 36)
        if bN is None or count(t) > count(bN): bN = t
    res['North wing'] = bN
    firstN = min((t[0][0] for t in bN), default=36)
    for wz in ('West wing', 'East wing'):
        res[wz] = pack(ZONES[wz], pw, pd, -1.0, firstN - 1.0)   # 1.0 m walkway before the north wing tables
    return res, pw, pd

if __name__ == '__main__':
    out = {'roof': list(roof.exterior.coords), 'inner': list(inner.exterior.coords), 'ovh': OVH,
           'cabins': {k: list(c.exterior.coords) for k, c in cabs.items()},
           'keep': [list(k.exterior.coords) for k in keep], 'low': LOW, 'cab_h': CAB_H,
           'roof_m2': roof.area, 'free_m2': free.area}
    for kind in PANELS:
        res, pw, pd = solve(kind)
        out[kind] = {'pw': pw, 'pd': pd, 'wp': PANELS[kind][2],
                     'wings': {w: [[(vb, cols) for vb, cols in t] for t in ts] for w, ts in res.items()},
                     'count': {w: count(ts) for w, ts in res.items()}}
        print(TAG, kind, out[kind]['count'], sum(out[kind]['count'].values()))
    json.dump(out, open('src/layout %s.json' % TAG, 'w'), indent=1)
