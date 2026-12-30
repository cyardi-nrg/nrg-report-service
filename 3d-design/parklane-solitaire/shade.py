# Parklane Solitaire - real cabin shadows (shade.py v1.0, 2026-12-27)
# Sun at Vadodara (22.3 N) on 21 December, every 15 min from 10 am to 2 pm (solar time). A cabin standing dh metres above
# the panels throws its footprint along the shadow vector; the shaded area is the hull of the footprint and all those
# shifted copies. This covers the north side AND the wedges on the west (morning) and east (afternoon) sides.
# Building turned 3 deg clockwise from north: sun azimuths are turned into the building frame (u = east, v = north).
import math
from shapely.geometry import Polygon, MultiPoint
from shapely.affinity import translate
LAT, DEC, ROT = math.radians(22.3), math.radians(-23.44), math.radians(3.0)
def sun(hour):
    H = math.radians(15 * (hour - 12))
    alt = math.asin(math.sin(LAT) * math.sin(DEC) + math.cos(LAT) * math.cos(DEC) * math.cos(H))
    az = math.atan2(math.sin(H), math.cos(H) * math.sin(LAT) - math.tan(DEC) * math.cos(LAT))   # from south, + = west
    return alt, az
def vectors(dh):
    out = []
    for k in range(17):
        alt, az = sun(10 + k * 0.25)
        L = dh / math.tan(alt)
        # shadow points away from the sun: sun at azimuth az (from south, west +) -> shadow east = +L sin(az), north = +L cos(az)
        e, n = L * math.sin(az), L * math.cos(az)
        # true frame -> building frame (building turned 3 deg clockwise, so true north is 3 deg anticlockwise of building up)
        u = e * math.cos(ROT) + n * math.sin(ROT); v = -e * math.sin(ROT) + n * math.cos(ROT)
        out.append((u, v))
    return out
def shadow(poly, dh):
    pts = list(poly.exterior.coords)
    for u, v in vectors(dh): pts += list(translate(poly, u, v).exterior.coords)
    return MultiPoint(pts).convex_hull
if __name__ == '__main__':
    for h in (10, 12, 14):
        a, z = sun(h); print('%d h: altitude %.1f deg, azimuth %.1f deg from south' % (h, math.degrees(a), math.degrees(z)))
    v = vectors(1.57); print('shadow 10 am (u,v) %.2f %.2f | noon %.2f %.2f | 2 pm %.2f %.2f' % (v[0] + v[8] + v[16]))
