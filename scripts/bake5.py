# bake5.py: small-countries maps (warped Voronoi on land), 3 "proposals", vote map, masks -> tex2/s5_*.png , s5_pts.json
import json, cv2, numpy as np
from scipy.spatial import cKDTree
from shapely.geometry import shape
T = '/home/claude/sim4/tex2/'; W, H = 6144, 3072; rng = np.random.default_rng(7)
D = cv2.resize(cv2.imread(T + 'g_data.png'), (W, H), interpolation=cv2.INTER_AREA); land = D[..., 1] > 110; light = cv2.GaussianBlur(D[..., 0].astype(np.float32), (0, 0), 14)   # BGR: blue = lights, green = land
lo = (np.arange(W) + .5) / W * 360 - 180; la = 90 - (np.arange(H) + .5) / H * 180; print('luz', D[..., 0].mean(), D[..., 2].mean())
yy, xx = np.nonzero(land & ((la > -57) & (la < 78))[:, None]); sph = lambda x, y: np.stack([np.cos(np.radians(y)) * np.cos(np.radians(x)), np.cos(np.radians(y)) * np.sin(np.radians(x)), np.sin(np.radians(y))], -1)
def noise(k, a): return sum(a / 2 ** o * cv2.resize(rng.normal(size=(max(2, int(k * 2 ** o) // 2), int(k * 2 ** o))).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) for o in range(4))
nx, ny = noise(90, 1.0), noise(90, 1.0); LO, LA = lo[xx] + nx[yy, xx], la[yy] + ny[yy, xx]; P = sph(LO, LA)
pal = np.array([(214, 96, 70), (232, 170, 62), (120, 168, 88), (64, 150, 158), (84, 118, 186), (150, 98, 168), (222, 128, 150), (176, 186, 90), (108, 176, 214), (198, 142, 96), (240, 214, 130), (96, 190, 150)], np.uint8)
def cells(n, w):
    p = (.12 + light[yy, xx] / light.max() * w) * np.cos(np.radians(la[yy])); p /= p.sum(); s = rng.choice(len(yy), n, replace=False, p=p); return s, cKDTree(sph(lo[xx[s]], la[yy[s]])).query(P, workers=2)[1]
def paint(idx, colr, edge=(246, 246, 240), px=1, lw=True):
    I = np.full((H, W), -1, np.int32); I[yy, xx] = idx; im = np.zeros((H, W, 3), np.uint8); im[yy, xx] = colr[idx][:, ::-1]
    if lw: e = np.zeros((H, W), bool); [e.__ior__((I != np.roll(I, s, a)) & (I >= 0) & (np.roll(I, s, a) >= 0)) for s in (1, -1) for a in (0, 1)]; e = cv2.dilate(e.astype(np.uint8), np.ones((px, px), np.uint8)) > 0; im[e & land] = edge
    im = np.where(land[..., None], im, 0); return im, (e if lw else None)
def col(s, idx, n):   # neighbours in different colours
    I = np.full((H, W), -1, np.int32); I[yy, xx] = idx; a, b = I[:, :-1], I[:, 1:]; m = (a != b) & (a >= 0) & (b >= 0); E = set(map(tuple, np.sort(np.stack([a[m], b[m]], 1), 1))); a, b = I[:-1], I[1:]; m = (a != b) & (a >= 0) & (b >= 0); E |= set(map(tuple, np.sort(np.stack([a[m], b[m]], 1), 1))); N = [[] for _ in range(n)]; [(N[i].append(j), N[j].append(i)) for i, j in E]; c = -np.ones(n, int)
    for i in rng.permutation(n): u = [c[j] for j in N[i] if c[j] >= 0]; c[i] = min(range(len(pal)), key=lambda q: (u.count(q), rng.random()))
    return pal[c], N
wr = lambda n, im: cv2.imwrite(T + n, im, [cv2.IMWRITE_PNG_COMPRESSION, 9])
s, idx = cells(2304, 1.6); c, N = col(s, idx, 2304); im, e = paint(idx, c); wr('s5_new.png', im); edge = e
mp = np.arange(2304); q = rng.permutation(2304)[:620]
for i in q:
    if N[i]: mp[i] = mp[rng.choice(N[i])]
for _ in range(6): mp = mp[mp]
wr('s5_new2.png', paint(mp[idx], c)[0])
v = rng.random(2304) + .18 * np.sin(np.radians(lo[xx[s]]) * 3) ; th = np.quantile(v, .42); vc = np.where((v < th)[:, None], np.array([[60, 178, 120]]), np.array([[226, 78, 58]])).astype(np.uint8); vc = (vc * rng.uniform(.82, 1.08, (2304, 1))).clip(0, 255).astype(np.uint8); wr('s5_vote.png', paint(idx, vc)[0])
for k, n in enumerate((70, 150, 38)): s2, i2 = cells(n, .9); c2, _ = col(s2, i2, n); wr(f's5_m{k}.png', cv2.resize(paint(i2, c2, px=3)[0], (4096, 2048), interpolation=cv2.INTER_AREA))
NE = {f['properties']['ADMIN']: shape(f['geometry']) for f in json.load(open('/mnt/attach/outputs/_archivo/dbl/ne/geojson/ne_10m_admin_0_countries.geojson'))['features']}
LEFT = 'United Kingdom|Ireland|Malta|Cyprus|India|Pakistan|Bangladesh|Sri Lanka|Nepal|Bhutan|Thailand|Malaysia|Singapore|Brunei|Indonesia|East Timor|Papua New Guinea|Solomon Islands|Australia|New Zealand|Fiji|Japan|Hong Kong S.A.R.|Macao S.A.R|South Africa|Lesotho|eSwatini|Namibia|Botswana|Zimbabwe|Zambia|Malawi|Mozambique|United Republic of Tanzania|Kenya|Uganda|Mauritius|Seychelles|Guyana|Suriname|Jamaica|The Bahamas|Barbados|Trinidad and Tobago'.split('|'); print('no', [k for k in LEFT if k not in NE])
def ras(gs): m = np.zeros((2048, 4096), np.uint8); [cv2.fillPoly(m, [((np.array(p.exterior.coords)[:, :2] - [-180, 90]) * [4096 / 360, -2048 / 180]).round().astype(np.int32)], 255) for g in gs for p in ([g] if g.geom_type == 'Polygon' else g.geoms)]; return m
L = ras([NE[k] for k in LEFT if k in NE]); ed = cv2.resize(cv2.dilate(edge.astype(np.uint8), np.ones((3, 3))) * 255, (4096, 2048), interpolation=cv2.INTER_AREA); so = np.zeros((2048, 4096), np.uint8); so[1024:] = 255; cv2.imwrite(T + 's5_mask.png', np.dstack([so, ed, L]), [cv2.IMWRITE_PNG_COMPRESSION, 9])   # R left, G cracks, B south
p = (.02 + light[yy, xx] / light.max()) * np.cos(np.radians(la[yy])); p /= p.sum(); k = rng.choice(len(yy), 2600, replace=False, p=p); json.dump([(round(float(lo[xx[i]]), 2), round(float(la[yy[i]]), 2)) for i in k], open(T + 's5_pts.json', 'w')); print('ok')
