# Parklane Solitaire - step 3: walkways + straight panel columns (walk.py v1.2, 2026-12-27)
# v1.2 (owner markup): no single-row tables - tables are 2 or 3 rows deep (walkway 1.0 m behind 2 rows, 1.5 m behind 3 rows);
#       no small isolated groups - a frame (connected block of panels) with 5 panels or fewer is left out.
# v1.1: real cabin shadows from shade.py v1.0 (north side plus the west / east wedges), was a box north of the cabin only.
# From step 2 (cabins + their shade removed, structure 3 m). Owner rules:
#  - tables 1 or 2 rows deep (cleaning), walkway 0.6 m behind a 1-row and 1.0 m behind a 2-row table (no table shades the
#    one behind it, December 10 am - 2 pm); 1.0 m walkway between the side wings' last table and the north wing.
#  - panel columns in a straight line: every panel of a block sits on one east-west grid (no row is shifted sideways),
#    unless an offset is really needed. Portrait only, 10 deg tilt, 20 mm gaps.
# Blocks: West wing, East wing, North wing (one grid; option 'split' = separate grids west and east of C2, for comparison).
import json, math, sys
from shade import shadow
from shapely.geometry import Polygon, box, LineString, Point
from shapely.ops import unary_union
PPM = 15.4
def M(p): return ((p[1] - 40) / PPM, (p[0] - 63) / PPM)
ROOF_PLAN = [(65,40),(512,40),(512,128),(580,128),(580,527),(552,527),(552,650),(63,650),(63,545),(150,545),(150,532),
             (270,532),(270,525),(345,525),(345,532),(460,532),(460,137),(115,137),(115,125),(65,125)]
CAB_PLAN = {'C1': [(248,40),(330,40),(330,137),(248,137)], 'L1': [(185,40),(222,40),(222,72),(185,72)],
            'L2': [(352,40),(390,40),(390,72),(352,72)], 'C2': [(458,300),(585,300),(585,377),(458,377)],
            'C3': [(268,525),(345,525),(345,650),(268,650)]}
PANELS = {'625': (1.134, 2.382, 0.625), '710': (1.303, 2.384, 0.710)}
GAP, C10, STEP = 0.02, math.cos(math.radians(10)), 0.05
WALK = {2: 1.0, 3: 1.5}
MIN_FRAME = 6
LOW = 3.0; dh = 4.57 - LOW; NORTH, SIDE = dh / 0.84, dh * 1.33 * 0.5
roof = Polygon([M(p) for p in ROOF_PLAN]); inner = roof.buffer(-0.23, join_style=2)
cabs = {k: Polygon([M(p) for p in v]) for k, v in CAB_PLAN.items()}
ko, SHADE = [], []
for c in cabs.values():
    sh = shadow(c, dh); ko += [c, sh]; SHADE.append(list(sh.exterior.coords))
region = roof.difference(unary_union(ko))
C2x = cabs['C2'].centroid.x

def intervals(reg, vb, pd):
    cur = None
    for k in range(9):
        v = vb + 0.002 + (pd - 0.004) * k / 8
        g = reg.intersection(LineString([(-5, v), (50, v)]))
        iv = [(min(a[0] for a in s.coords), max(a[0] for a in s.coords)) for s in getattr(g, 'geoms', [g]) if not s.is_empty and s.length > 0]
        cur = iv if cur is None else [(max(a0,b0), min(a1,b1)) for a0,a1 in cur for b0,b1 in iv if min(a1,b1) - max(a0,b0) > 0.05]
        if not cur: return []
    return cur

def slots(ivs, u0, pw):
    p = pw + GAP; ks = []
    for a, b in ivs:
        k = math.ceil((a - u0) / p - 1e-9)
        while u0 + k * p + pw <= b + 1e-9: ks.append(k); k += 1
    return ks

def frames(rows):
    """split a table into frames (runs of neighbouring columns); drop frames of fewer than MIN_FRAME panels"""
    ks = sorted(set(k for r in rows for k in r))
    runs, cur = [], []
    for k in ks:
        if cur and k != cur[-1] + 1: runs.append(cur); cur = []
        cur.append(k)
    if cur: runs.append(cur)
    keep = set()
    for r in runs:
        rs = set(r); n = sum(len(rs.intersection(row)) for row in rows)
        # a frame needs at least 2 rows of panels in it (no single row hanging alone)
        if n >= MIN_FRAME and sum(1 for row in rows if rs.intersection(row)) >= 2: keep |= rs
    return [[k for k in row if k in keep] for row in rows]

def pack(reg, pw, pd):
    if reg.is_empty: return (0, [], 0)
    x0, y0, x1, y1 = reg.bounds
    N = int((y1 - y0) / STEP) + 2; vs = [y0 + i * STEP for i in range(N)]
    di = int(round((pd + GAP) / STEP)); IV = {}
    def iv(i):
        if i not in IV: IV[i] = intervals(reg, vs[i], pd) if vs[i] + pd <= y1 + 1e-6 else []
        return IV[i]
    best = None; p = pw + GAP
    for t in range(int(p / 0.04) + 1):
        u0 = x0 + t * 0.04
        cnt = {}
        def c(i):
            if i not in cnt: cnt[i] = slots(iv(i), u0, pw) if i < N else []
            return cnt[i]
        B = [(0, None)] * (N + 200)
        for i in range(N - 1, -1, -1):
            b = B[i + 1]
            for rows in (2, 3):
                r = frames([c(i + k * di) for k in range(rows)])
                if sum(len(x) for x in r) == 0: continue
                j = i + int(math.ceil((rows * pd + (rows - 1) * GAP + WALK[rows]) / STEP))
                tot = sum(len(x) for x in r) + (B[j][0] if j < N else 0)
                if tot > b[0]: b = (tot, (i, rows, j))
            B[i] = b
        if best is None or B[0][0] > best[0]:
            tables, i = [], 0
            while i < N and B[i][1] is not None:
                i0, rows, j = B[i][1]
                fr = frames([c(i0 + k * di) for k in range(rows)])
                tables.append([(vs[i0 + k * di], [u0 + kk * p for kk in fr[k]]) for k in range(rows) if fr[k]]); i = j
            best = (B[0][0], tables, u0)
    return best

def run(kind, split_north, sW, sE):
    w, l, wp = PANELS[kind]; pd = l * C10
    Z = {'West wing': box(-2, -2, 16, sW - 1.0), 'East wing': box(28, -2, 42, sE - 1.0)}
    north = unary_union([box(-2, sW, 16, 40), box(16, 20, 28, 40), box(28, sE, 42, 40)])
    if split_north:
        Z['North wing (west of C2)'] = north.intersection(box(-2, -2, C2x, 40))
        Z['North wing (east of C2)'] = north.intersection(box(C2x, -2, 42, 40))
    else: Z['North wing'] = north
    res = {z: pack(region.intersection(b), w, pd) for z, b in Z.items()}
    return sum(r[0] for r in res.values()), res

def region_part(kind, s, side):
    """panels of the north wing on one side of C2, for a meeting line s on that side"""
    w, l, wp = PANELS[kind]; pd = l * C10
    north = unary_union([box(-2, s, 16, 40), box(16, 20, C2x, 40)]) if side == 'W' else unary_union([box(C2x, 20, 28, 40), box(28, s, 42, 40)])
    return pack(region.intersection(north), w, pd)[0]

def legs(tables, pw, pd):
    """one column under each row on rafters 2.5-3 m apart, every leg inside the parapet and off the cabins"""
    ok = inner.buffer(-0.1, join_style=2).difference(unary_union([c.buffer(0.15) for c in cabs.values()]))
    out, bad = [], []
    for t in tables:
        for v, us in t:
            runs, cur = [], [us[0]]
            for u in us[1:]:
                if abs(u - cur[-1] - (pw + GAP)) < 1e-6: cur.append(u)
                else: runs.append(cur); cur = [u]
            runs.append(cur)
            for r in runs:
                a, b = r[0], r[-1] + pw; L = b - a
                nr = 2 if L < 5.2 else max(2, math.ceil((L - 0.6) / 3.0) + 1)
                for i in range(nr):
                    u = a + 0.3 + i * (L - 0.6) / (nr - 1) if nr > 1 else (a + b) / 2
                    best = None
                    for du in [0] + [s * k * 0.1 for k in range(1, 15) for s in (1, -1)]:
                        for dv in [0] + [s * k * 0.1 for k in range(1, 10) for s in (1, -1)]:
                            uu, vv = u + du, v + pd / 2 + dv
                            if a + 0.1 <= uu <= b - 0.1 and v + 0.15 <= vv <= v + pd - 0.15 and ok.contains(Point(uu, vv)):
                                if best is None or abs(du) + abs(dv) < best[0]: best = (abs(du) + abs(dv), uu, vv)
                    if best: out.append(best[1:])
                    else: bad.append((u, v + pd / 2))
    return out, bad

if __name__ == '__main__':
    out = {'roof': list(roof.exterior.coords), 'inner': list(inner.exterior.coords),
           'cabins': {k: list(c.exterior.coords) for k, c in cabs.items()}, 'shade': SHADE, 'low': LOW}
    SPL = [23.5 + 0.25 * i for i in range(17)]
    for kind in PANELS:
        w, l, wp = PANELS[kind]; pd = l * C10
        for split in (False,):
            # full search of where each side wing meets the north wing (west and east lines are independent:
            # the west line only changes the west wing + the west part of the north wing, so search each on its own)
            sW = max(SPL, key=lambda s: (run(kind, split, s, 25.5)[1]['West wing'][0] + region_part(kind, s, 'W'), -abs(s - 25.5)))
            sE = max(SPL, key=lambda s: (run(kind, split, 25.5, s)[1]['East wing'][0] + region_part(kind, s, 'E'), -abs(s - 25.5)))
            tot, res = run(kind, split, sW, sE)
            key = '%s_%s' % (kind, 'split' if split else 'one')
            allt = [t for r in res.values() for t in r[1]]
            lg, bad = legs(allt, w, pd)
            out[key] = {'wp': wp, 'pw': w, 'pd': pd, 'total': tot, 'splits': [sW, sE], 'legs': lg, 'bad_legs': bad,
                        'blocks': {z: {'n': r[0], 'u0': r[2], 'tables': r[1]} for z, r in res.items()}}
            print(key, tot, '%.1f kWp' % (tot * wp), 'splits', sW, sE, {z: r[0] for z, r in res.items()},
                  'legs', len(lg), 'bad', len(bad))
    json.dump(out, open('src/walk v1.2.json', 'w'), indent=1)
