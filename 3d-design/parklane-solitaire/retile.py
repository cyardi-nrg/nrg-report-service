# Parklane Solitaire - re-tiling around the cabins and their shade (retile.py v1.2, 2026-12-27)
# v1.2: real cabin shadows from shade.py v1.0 (north side plus the west / east wedges), was a box north of the cabin only.
# v1.1: each row is placed on its own (best row positions found row by row), not one offset for the whole wing.
# Same as tile.py v1.1 but the cabins + their 10 am - 2 pm shade (structure LOW m high) are cut out first, so rows can slide to fit.
# v1.1: portrait only everywhere (owner: never mix portrait and landscape).
#       The line where the north wing meets the west / east wing is searched (was fixed at 25.4 m) to close the corner gaps.
# Owner: cover the entire terrace end to end, cabin tops included, no walkways, to find the absolute max panels / kWp.
# Roof outline from the brochure plan (outline.py v1.2). Open flat terraces at the wing ends are not roof (left out).
# Panels at 10 deg tilt (plan depth = length x cos10), 20 mm gaps, rows back to back. Panels in portrait (long side
# north-south) everywhere; every row offset is tried and the best is kept.
import json, math, sys
from shade import shadow
from shapely.ops import unary_union
from shapely.geometry import Polygon, box, LineString
PPM = 15.4
def M(p): return ((p[1] - 40) / PPM, (p[0] - 63) / PPM)
ROOF_PLAN = [(65,40),(512,40),(512,128),(580,128),(580,527),(552,527),(552,650),(63,650),(63,545),(150,545),(150,532),
             (270,532),(270,525),(345,525),(345,532),(460,532),(460,137),(115,137),(115,125),(65,125)]
CAB_PLAN = {'C1': [(248,40),(330,40),(330,137),(248,137)], 'L1': [(185,40),(222,40),(222,72),(185,72)],
            'L2': [(352,40),(390,40),(390,72),(352,72)], 'C2': [(458,300),(585,300),(585,377),(458,377)],
            'C3': [(268,525),(345,525),(345,650),(268,650)]}
PANELS = {'625': (1.134, 2.382, 0.625), '710': (1.303, 2.384, 0.710)}
GAP, C10 = 0.02, math.cos(math.radians(10))
roof = Polygon([M(p) for p in ROOF_PLAN]); inner = roof.buffer(-0.23, join_style=2)
LOW = float(sys.argv[1]) if len(sys.argv) > 1 else 3.0
dh = 4.57 - LOW; NORTH, SIDE = dh / 0.84, dh * 1.33 * 0.5
_k, SHADE = [], []
for c in CAB_PLAN.values():
    cp = Polygon([M(p) for p in c]); sh = shadow(cp, dh)
    _k += [cp, sh]; SHADE.append(list(sh.exterior.coords))
roof_cut = roof.difference(unary_union(_k))
ZONES = {'West wing': box(-2, -2, 6.6, 25.4), 'North wing': box(-2, 25.4, 42, 40), 'East wing': box(31.2, -2, 42, 25.4)}

def intervals(reg, vb, pd):
    cur = None
    for k in range(9):
        v = vb + 0.002 + (pd - 0.004) * k / 8
        g = reg.intersection(LineString([(-5, v), (50, v)]))
        iv = [(min(a[0] for a in s.coords), max(a[0] for a in s.coords)) for s in getattr(g, 'geoms', [g]) if not s.is_empty and s.length > 0]
        cur = iv if cur is None else [(max(a0,b0), min(a1,b1)) for a0,a1 in cur for b0,b1 in iv if min(a1,b1) - max(a0,b0) > 0.05]
        if not cur: return []
    return cur

def tile(reg, pw, pd, step=0.05):
    x0, y0, x1, y1 = reg.bounds
    N = int((y1 - y0) / step) + 2; vs = [y0 + i * step for i in range(N)]
    di = int(math.ceil((pd + GAP) / step)); R = {}
    def row(i):
        if i not in R:
            cols = []
            for a, b in intervals(reg, vs[i], pd):
                n = int((b - a + GAP) // (pw + GAP))
                if n > 0: L = n * pw + (n - 1) * GAP; cols.append((a + (b - a - L) / 2, n))
            R[i] = cols
        return R[i]
    best = [(0, None)] * (N + di + 1)
    for i in range(N - 1, -1, -1):
        b = best[i + 1]
        if vs[i] + pd <= y1 + 1e-6:
            c = sum(n for _, n in row(i))
            if c and c + best[i + di][0] > b[0]: b = (c + best[i + di][0], i)
        best[i] = b
    rows, i = [], 0
    while i < N and best[i][1] is not None:
        j = best[i][1]; rows.append((vs[j], row(j))); i = j + di
    return (best[0][0], rows)

def zones(sW, sE):
    return {'West wing': box(-2, -2, 16, sW), 'East wing': box(28, -2, 42, sE),
            'North wing': unary_union([box(-2, sW, 16, 40), box(16, 20, 28, 40), box(28, sE, 42, 40)])}
def best_dir(reg, w, l):
    a = tile(reg, w, l * C10)                       # portrait only (owner): long side north-south everywhere
    return {'dir': 'portrait', 'pw': w, 'pd': l * C10, 'n': a[0], 'rows': a[1]}
out = {'roof': list(roof.exterior.coords), 'inner': list(inner.exterior.coords),
       'cabins': {k: [M(p) for p in v] for k, v in CAB_PLAN.items()}, 'shade': SHADE, 'low': LOW}
SPL = [23.0 + 0.5 * i for i in range(9)]
for edge, area in (('roof', roof_cut),):
    for kind, (w, l, wp) in PANELS.items():
        sW, sE, cache = 25.4, 25.4, {}
        def total(sW, sE):
            if (sW, sE) not in cache:
                z = zones(sW, sE); cache[(sW, sE)] = {k: best_dir(area.intersection(v), w, l) for k, v in z.items()}
            return sum(r['n'] for r in cache[(sW, sE)].values())
        for _ in range(2):
            sW = max(SPL, key=lambda x: (total(x, sE), -abs(x - 25.4)))
            sE = max(SPL, key=lambda x: (total(sW, x), -abs(x - 25.4)))
        res = cache[(sW, sE)]; tot = total(sW, sE)
        out['%s_%s' % (edge, kind)] = {'wp': wp, 'wings': res, 'total': tot, 'split': [sW, sE]}
        print(edge, kind, tot, '%.1f kWp' % (tot * wp), 'splits', sW, sE, {z: (r['n'], r['dir']) for z, r in res.items()})
print('roof area %.0f m2, inside parapet %.0f m2' % (roof.area, inner.area))
json.dump(out, open('src/retile3m v1.2.json', 'w'), indent=1)
