# UN-style view for "one country": Crimea with Ukraine, Somaliland with Somalia, N. Cyprus with Cyprus (colours + lines)
import json, cv2, numpy as np
from shapely.geometry import shape, LineString, box
from shapely.ops import unary_union
T = '../tex2/'; F = {f['properties']['ADMIN']: shape(f['geometry']).buffer(0) for f in json.load(open('/mnt/attach/outputs/_archivo/dbl/ne/geojson/ne_10m_admin_0_countries.geojson'))['features']}; im = cv2.imread(T + 's4_co.png'); H, W = im.shape[:2]
print([k for k in F if 'yprus' in k or 'omali' in k or 'aikonur' in k])
def paint(g, at):
    m = np.zeros((H * 2, W * 2), np.uint8); [cv2.fillPoly(m, [((np.array(p.exterior.coords)[:, :2] - [-180, 90]) * [W * 2 / 360, -H * 2 / 180]).round().astype(np.int32)], 255) for p in ([g] if g.geom_type == 'Polygon' else g.geoms)]; m = cv2.resize(cv2.dilate(m, np.ones((3, 3), np.uint8)), (W, H), interpolation=cv2.INTER_AREA)[..., None] / 255.; c = im[int((90 - at[1]) / 180 * H), int((at[0] + 180) / 360 * W)].astype(float); im[:] = (im * (1 - m) + c * m).round()
cr = unary_union([p for p in F['Russia'].geoms if box(32, 44, 36.8, 46.4).contains(p.centroid)]); print('crimea', cr.area); paint(cr, (31, 49)); paint(F['Somaliland'], (45.3, 4)); nc = next((F[k] for k in F if 'orthern Cyprus' in k or 'N. Cyprus' in k), None); nc is not None and paint(nc, (33, 34.9)); cv2.imwrite(T + 's4_co.png', im, [cv2.IMWRITE_PNG_COMPRESSION, 9])
cut = [F['Somaliland'].boundary.intersection(F['Somalia'].boundary.buffer(.03)).buffer(.06), cr.boundary.intersection(F['Ukraine'].buffer(.05)).buffer(.08)] + ([nc.boundary.intersection(F['Cyprus'].buffer(.03)).buffer(.05)] if nc is not None else []); cut = unary_union(cut); L = [g for v in json.load(open(T + 'borders.json')).values() for g in v]; out = []
for g in L:
    l = LineString(g)
    if not l.intersects(cut): out.append(g); continue
    d = l.difference(cut); out += [[(round(x, 3), round(y, 3)) for x, y in q.coords] for q in ([d] if d.geom_type == 'LineString' else d.geoms) if q.length > .05]
J = json.load(open(T + 's4_lines.json')); J['world'] = out; json.dump(J, open(T + 's4_lines.json', 'w')); print(len(L), len(out))
