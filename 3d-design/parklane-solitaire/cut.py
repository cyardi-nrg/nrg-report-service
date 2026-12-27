# Parklane Solitaire - MAX tiling minus cabins and cabin shade (cut.py v1.0, 2026-12-27)
# Owner: start from the end-to-end tiling (tile.py v1.1, portrait only), remove the panels over the stair / lift cabins and
# where the cabins would shade them, with the structure 3 m high. No walkways removed yet (owner's step-by-step).
# Shade: cabin 15 ft (4.57 m), lowest panel edge 3.0 m -> 1.57 m above the panels. December 10 am - 2 pm: shadow
# reaches 1.57 / 0.84 = 1.87 m north of the cabin and spreads 1.57 x 1.33 x 0.5 = 1.04 m to the east and west.
import json, sys
from shapely.geometry import box, Polygon
from shapely.ops import unary_union
LOW = float(sys.argv[1]) if len(sys.argv) > 1 else 3.0
CAB_H = 4.57
T = json.load(open('src/tile v1.1.json'))
dh = CAB_H - LOW; north, side = dh / 0.84, dh * 1.33 * 0.5
keep, zones = [], []
for k, c in T['cabins'].items():
    x0, y0, x1, y1 = Polygon(c).bounds
    keep.append(box(x0, y0, x1, y1))
    keep.append(box(x0 - side, y1, x1 + side, y1 + north))
    zones.append(list(box(x0 - side, y1, x1 + side, y1 + north).exterior.coords))
ko = unary_union(keep)
out = {k: T[k] for k in ('roof', 'inner', 'cabins')}; out['shade'] = zones; out['low'] = LOW
for key in ('roof_625', 'roof_710'):
    K = T[key]; wings = {}; tot = 0; removed = {}
    for z, r in K['wings'].items():
        rows, n0 = [], 0
        for v, cols in r['rows']:
            keepcols = []
            for st, n in cols:
                for i in range(n):
                    x = st + i * (r['pw'] + 0.02); n0 += 1
                    if not box(x, v, x + r['pw'], v + r['pd']).intersects(ko): keepcols.append((x, 1))
            if keepcols: rows.append((v, keepcols))
        cnt = sum(1 for _, c in rows for _ in c)
        wings[z] = dict(r, rows=rows, n=cnt); removed[z] = n0 - cnt; tot += cnt
    out[key] = {'wp': K['wp'], 'wings': wings, 'total': tot, 'max': K['total'], 'removed': removed}
    print(key, 'max', K['total'], '-> kept', tot, 'removed', removed)
print('shade north %.2f m, sides %.2f m' % (north, side))
json.dump(out, open('src/cut3m v1.0.json', 'w'), indent=1)
