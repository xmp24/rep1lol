# masks and lines of the maps: US regions (us-atlas), Indonesia (Natural Earth), one colour per country -> tex2/s4_*.png, s4_lines.json
import json, cv2, numpy as np, math
from shapely.geometry import shape, Polygon, MultiPolygon, LineString, mapping, box
from shapely.ops import unary_union
T = '/home/claude/sim4/tex2/'; NE = '/mnt/attach/outputs/_archivo/dbl/ne/geojson/ne_10m_admin_0_countries.geojson'
F = json.load(open(NE))['features']; A = json.load(open('/home/claude/sim4/geo/package/states-10m.json')); sc, tr = A['transform']['scale'], A['transform']['translate']; ARC = []
for a in A['arcs']: x = y = 0; o = []; [(o.append(((x := x + p[0]) * sc[0] + tr[0], (y := y + p[1]) * sc[1] + tr[1]))) for p in a]; ARC.append(o)
def ring(ix):
    o = []
    for i in ix: a = ARC[i] if i >= 0 else ARC[~i][::-1]; o += a if not o else a[1:]
    return o
REG = dict(southwest='32 04 35 49 08', pacific='53 41 06', lakes='27 55 19 29 17 18 26 39 42 36', coast='51 54 37 45 13 12 01 28 22 05 47 21', plains='38 46 31 20 40 48 30 56 16', northeast='')
RG = {c: k for k, v in REG.items() for c in v.split()}; ST = {}; own = {}
for g in A['objects']['states']['geometries']:
    f = g['id']
    if f in ('02', '15', '72', '78', '60', '66', '69'): continue
    P = [g['arcs']] if g['type'] == 'Polygon' else g['arcs']; ST[f] = P; k = RG.get(f, 'northeast')
    for p in P:
        for r in p:
            for i in r: own.setdefault(i if i >= 0 else ~i, []).append((f, k))
poly = {f: unary_union([Polygon(ring(p[0])).buffer(0) for p in P]) for f, P in ST.items()}; reg = {k: unary_union([poly[f] for f in poly if RG.get(f, 'northeast') == k]) for k in REG}; us = unary_union(list(poly.values()))
def ras(bb, W, layers, ss=2):
    H = round(W * (bb[3] - bb[1]) / (bb[2] - bb[0])); out = []
    for g in layers:
        m = np.zeros((H * ss, W * ss), np.uint8)
        for p in ([] if g is None else [g] if g.geom_type == 'Polygon' else [q for q in g.geoms if q.geom_type == 'Polygon']):
            to = lambda r: ((np.array(r)[:, :2] - [bb[0], bb[3]]) * [W * ss / (bb[2] - bb[0]), -H * ss / (bb[3] - bb[1])] * 16).round().astype(np.int32); cv2.fillPoly(m, [to(p.exterior.coords)] + [to(r.coords) for r in p.interiors], 255, cv2.LINE_AA, 4)
        out.append(cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA))
    return out
def save(n, L): cv2.imwrite(T + n, np.dstack(L[::-1]), [cv2.IMWRITE_PNG_COMPRESSION, 9])
UB = (-128, 23, -64, 51); coast = us.boundary; south = us.intersection(box(-98, 24, -75, 34.5)); sea_line = unary_union([LineString(ARC[i]) for i, o in own.items() if len(o) == 1]); fl = south.intersection(unary_union([sea_line.buffer(.34).intersection(box(-83.6, 24, -79, 30.8)), sea_line.buffer(.42).intersection(box(-94, 28, -88.6, 30.9)), sea_line.buffer(.22).intersection(box(-81.8, 30, -75, 34.6)), box(-81.6, 24.9, -80.1, 26.3).intersection(us)]))
L = ras(UB, 4096, [reg['lakes'], reg['coast'], reg['plains'], reg['southwest'], reg['pacific'], reg['northeast'], fl, poly['20'], us]); save('s4_us1.png', L[:3]); save('s4_us2.png', L[3:6]); L[6] = cv2.GaussianBlur(L[6], (0, 0), 5); save('s4_us3.png', L[6:])
idn = next(shape(f['geometry']) for f in F if f['properties']['ADMIN'] == 'Indonesia'); ps = [p for p in idn.geoms]; ID = {k: [] for k in 'java sumatra kalimantan sulawesi papua other'.split()}
for p in ps:
    x, y = p.centroid.x, p.centroid.y
    k = 'java' if 105 < x < 114.65 and -8.9 < y < -5.8 else 'sumatra' if x < 106.2 or (x < 108.9 and y > -3.6 and x < 108.4 and y < 1.2) else 'kalimantan' if x < 118.2 and y > -4.2 else 'sulawesi' if 118.6 < x < 125.4 and -6.4 < y < 2 else 'papua' if x > 129.6 and y > -9 and not (x < 135 and y < -4.9) else 'other'; ID[k].append(p)
ID = {k: unary_union(v) for k, v in ID.items()}; java_n = ID['java'].intersection(unary_union([LineString([(105.9, -5.95), (106.7, -6.1), (107.1, -5.95), (108.0, -6.25), (108.6, -6.75), (109.5, -6.85), (110.4, -6.95), (110.9, -6.45), (111.4, -6.65), (112.5, -6.9), (112.8, -7.3)]).buffer(.27)]))
tb = np.array([(98.50, 2.86), (98.62, 2.93), (98.80, 2.82), (98.98, 2.66), (99.10, 2.50), (99.12, 2.38), (99.02, 2.34), (98.90, 2.40), (98.84, 2.52), (98.70, 2.60), (98.56, 2.70)]); sam = Polygon([(98.62, 2.74), (98.74, 2.70), (98.90, 2.58), (98.92, 2.50), (98.80, 2.55), (98.66, 2.65)]); toba = Polygon(tb).buffer(.02).difference(sam)
IB = (94, -12, 142, 8); L = ras(IB, 4096, [ID['java'], ID['sumatra'], ID['kalimantan'], ID['sulawesi'], ID['papua'], ID['other'], java_n, toba, idn]); save('s4_id1.png', L[:3]); save('s4_id2.png', L[3:6]); L[6] = cv2.GaussianBlur(L[6], (0, 0), 6); save('s4_id3.png', L[6:])
# one colour per country (neighbours differ enough: greedy choice)
pal = [(214, 96, 70), (232, 170, 62), (120, 168, 88), (64, 150, 158), (84, 118, 186), (150, 98, 168), (222, 128, 150), (176, 186, 90), (108, 176, 214), (198, 142, 96)]; G = [(f['properties']['ADMIN'], shape(f['geometry']).buffer(0).simplify(.03)) for f in F if f['properties']['ADMIN'] != 'Antarctica']; col = {}
from shapely.strtree import STRtree
B = [g.buffer(.35) for _, g in G]; tree = STRtree(B); order = sorted(range(len(G)), key=lambda i: -G[i][1].area)
for i in order: use = [col[j] for j in map(int, tree.query(B[i], 'intersects')) if j in col]; col[i] = min(range(len(pal)), key=lambda c: (use.count(c), (c * 7 + i * 3) % 10))
W, H = 8192, 4096; im = np.zeros((H, W, 3), np.uint8)
for i in order:
    for p in ([G[i][1]] if G[i][1].geom_type == 'Polygon' else G[i][1].geoms): cv2.fillPoly(im, [((np.array(p.exterior.coords)[:, :2] - [-180, 90]) * [W / 360, -H / 180] * 16).round().astype(np.int32)], pal[col[i]][::-1], cv2.LINE_AA, 4)
cv2.imwrite(T + 's4_co.png', cv2.resize(im, (4096, 2048), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_PNG_COMPRESSION, 9])
rd = lambda a: [(round(x, 3), round(y, 3)) for x, y in a]; simp = lambda a, e: rd(LineString(a).simplify(e).coords); LN = dict(states=[simp(ARC[i], .012) for i, o in own.items() if len(o) == 2], coast_us=[simp(p.exterior.coords, .02) for p in (us.geoms if us.geom_type != 'Polygon' else [us]) if p.area > .05], fronts=[simp(ARC[i], .01) for i, o in own.items() if len(o) == 2 and o[0][1] != o[1][1]], ksmo=[simp(ARC[i], .01) for i, o in own.items() if len(o) == 2 and {o[0][0], o[1][0]} == {'20', '29'}], idn=[simp(p.exterior.coords, .012) for p in ps if p.area > .02], java=[simp(p.exterior.coords, .01) for p in ID['java'].geoms if p.area > .02], toba=[rd(Polygon(tb).buffer(.02).exterior.coords)])
LN['isl'] = [(round(p.centroid.x, 2), round(p.centroid.y, 2)) for p in ps if p.area < .004]; json.dump(LN, open(T + 's4_lines.json', 'w')); print({k: len(v) for k, v in LN.items()}, len(ps))
