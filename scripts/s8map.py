# s8map.py - globe shots of Indonesia, 1.000 tahun (larga), on top of s4map
import s4map as B; from s4map import *
import s4map
X8 = json.load(open(TX + 's8_geo.json')); W_, GO, BL, RD, GN = (1, .97, .9, 1), (1, .72, .24, 1), (.12, .55, 1, 1), (1, .20, .10, 1), (.22, .95, .42, 1); CY = (.30, .95, 1, 1)
C = lambda *k: [(i / (len(k) - 1), q) for i, q in enumerate(k)]; G8 = dict(v='P', night=.6, sun=(30, 22)); NG = dict(night=.05, sun=(150, 8), amb=.34); IDN = lambda q=.20, a=-9: dict(indo=(a, a + 1, q))
BTN, LPG, PLB, BKA, KLM, MKS_, AMB, JYP_, SBG, MRK, RUN, SLW, LOM, BALI, DPK = (106.0, -6.1), (105.3, -5.4), (104.75, -3.0), (106.1, -2.1), (110.5, -1.5), (119.4, -5.1), (128.2, -3.7), (140.7, -2.6), (95.3, 5.9), (140.4, -8.5), (129.68, -4.56), (120.9, -2.2), (116.45, -8.42), (115.2, -8.4), (106.8, -6.2)
CHAIN = [SBG, (98.7, 3.6), (101.4, .5), PLB, BKA, BTN, (110.4, -7.0), (112.7, -7.3), BALI, LOM, (120.0, -8.6), (123.6, -10.2), MKS_, (123.0, -4.0), AMB, (131.3, -.9), (135.5, -3.4), (138.0, -5.0), MRK]
# dt: [points, t0, t1, radius, colour, 'on'|'off', keep (fraction never off)]   ln: [polyline(s) or key, t0, t1, width, colour, 'grow'|'fade']
M8 = {
 'h02': dict(cam=C((118, -2, 70, 24, 0), (117, -2.4, 58, 27, 0)), night=1.1, sun=(80, 12), reg=IDN(.30, 0)),
 'h08': dict(cam=C((116, -2.5, 58, 28, 0), (110, -5, 40, 32, 0)), **NG, dt=[['all', -1, -.5, .20, GO, 'on', 0]]),
 'h12': dict(cam=C((110, -5, 46, 31, 0), (107, -6.1, 14, 38, 0)), **NG, dt=[['all', -1, -.5, .17, GO, 'on', 0]], rings=[((106.85, -6.0), .8 + .5 * i, 2.4, .02, RD) for i in range(5)]),
 'n003': dict(cam=C((98.9, 2.4, 16, 37, 0), (104, 4, 90, 20, 0), (108, 8, 200, 9, 0)), night=.7, sun=(40, 18), rings=[(TOB, .8 + .75 * i, 5.0, 1.25, RD) for i in range(7)]),
 'n009': dict(cam=C((98.9, 2.4, 14, 38, 0), (100, .5, 34, 33, 0), (101.6, -.8, 44, 31, 0)), **NG, dt=[['sum', 1.2, 5.6, .21, GO, 'on', 0]], rings=[(TOB, .4 + .6 * i, 3.0, .06, GO) for i in range(4)]),
 'n015': dict(cam=C((130, -3, 56, 28, 0), (137.2, -4.1, 22, 36, 0), (137.16, -4.08, 11, 40, 0)), reg=dict(papua=(-9, -8, .16)), dt=[[[(137.16 + .10 * math.cos(a) * q, -4.08 + .06 * math.sin(a) * q) for q in (0, .5, 1) for a in np.arange(0, 6.2, 1.05)], -1, -.5, .055, (.92, .97, 1, 1), 'on', 0], ], fadeall=(7.8, 9.6), rings=[((137.16, -4.08), 4.0 + .5 * i, 2.0, .010, (.9, .97, 1, 1)) for i in range(3)]),
 'n017': dict(cam=C((125, -8, 60, 28, 0), (130, -13, 58, 28, 0), (128, -10, 50, 30, 0)), reg=IDN(.14), ln=[['aus', .2, 1.4, .16, (1, .62, .25, 1), 'fade']], flow=[((133, -17), (131.5, -9.8)), ((127, -17.5), (125.4, -10.6)), ((138, -19), (137.4, -9.6)), ((123, -19), (121.6, -10.8))], fk=26, fd=6.6),
 'n019': dict(cam=C((113, -5, 40, 32, 0), (110.4, -6.8, 24, 36, 0)), night=.3, reg=dict(java=(4.6, 8.4, .5)), rgc=dict(java='#2f8f3f'), dt=[['java', 3.4, 8.0, .13, GO, 'off', .2]]),
 'n025': dict(cam=C((116.5, -1.5, 40, 32, 0), (119, -2, 34, 33, 0), (120.6, -2, 24, 36, 0)), reg=dict(kalimantan=(-9, -8, .22), sulawesi=(2.8, 4.0, .55)), ln=[[[IKN, (118.2, -1.0), SLW], 1.8, 3.8, .26, GO, 'grow']], rings=[(SLW, 3.9 + .5 * i, 2.4, .05, GO) for i in range(4)]),
 'n031': dict(cam=C((117, -2, 70, 24, 0), (118, -2.4, 62, 27, 0)), **NG, ln=[['net', -9, -8, .07, BL, 'net']], netoff=(4.0, 4.8), dt=[['all', 5.6, 8.4, .23, GO, 'off', .015]], netpulse=True),
 'n034': dict(cam=C((112, -2, 60, 27, 0), (120, -3, 66, 26, 0)), night=0., sun=(150, 8), amb=.40, dt=[['all', -1, -.5, .16, (.55, .60, .75, 1), 'on', 0]]),
 'n035': dict(cam=C((126, -4, 40, 32, 0), (129.4, -4.6, 13, 38, 0), (129.7, -4.6, 9.6, 39, 0)), night=.1, reg=IDN(.12), rings=[(RUN, 3.0 + .6 * i, 2.6, .012, GO) for i in range(5)], dt=[[[RUN], 2.8, 3.0, .085, GO, 'on', 0]]),
 't04': dict(cam=C((110, -4, 62, 27, 0), (120, -5, 60, 28, 0)), night=.1, reg=IDN(.16), flow=[((99, -4.4), (118, -5.6)), ((108, -5.4), (128, -5.8)), ((104, 1), (118, -3.2)), ((118, -8.9), (134, -7.4))], fk=24, fd=2.4, fs=2.6, flow2=[((134, -7.4), (118, -8.9)), ((128, -5.8), (108, -5.4)), ((118, -3.2), (104, 1)), ((118, -5.6), (99, -4.4))], fs2=5.0),
 'n040': dict(cam=C((105.6, -5.6, 16, 37, 0), (106, -3.6, 26, 35, 0), (108.4, -2.6, 34, 33, 0)), **NG, reg=IDN(.10), ln=[[[BTN, LPG, PLB, BKA, KLM], .4, 6.0, .22, GO, 'grow']], hop=[[BTN, LPG, PLB, BKA, KLM], .4, 6.0], dt=[['all', 6.0, 8.6, .16, GO, 'on', 0]]),
 'n041': dict(cam=C((99, 3.6, 40, 32, 0), (117, -4, 62, 28, 0), (137, -7, 42, 32, 0)), **NG, reg=IDN(.12), ln=[[CHAIN, .3, 6.6, .20, GO, 'grow']], hop=[CHAIN, .3, 6.6]),
 'n045': dict(cam=C((108, -3, 56, 28, 0), (120, -3.4, 60, 28, 0), (130, -4, 52, 30, 0)), reg=IDN(.18), jump=[[SLW, BALI, AMB, (98.7, 3.6), (122, -8.7), JYP_, (127.4, .8)], 3.6, .75]),
 't06': dict(cam=C((115.8, -8.4, 13, 38, 0), (116.4, -6, 34, 33, 0), (118, -3, 58, 28, 0)), reg=dict(java=(6.2, 7.4, .42), sumatra=(6.2, 7.4, .42), kalimantan=(6.2, 7.4, .42), sulawesi=(8.2, 9.2, .42), papua=(8.2, 9.2, .42), other=(8.2, 9.2, .30)), ln=[[[(115.72, -10.6), (115.75, -8.6), (116.2, -6.8), (117.6, -4), (118.6, -1.0), (119.6, 1.6), (122.2, 3.8), (125.6, 5.0)], 3.2, 6.0, .24, (1, .95, .4, 1), 'grow']]),
 'n050': dict(cam=C((112, -2, 60, 27, 0), (121, -3, 66, 26, 0)), night=0., sun=(70, 14), amb=.42, reg=IDN(.14), dt=[['all', -1, 2.4, .19, GO, 'on', 0]]),
 'n059': dict(cam=C((105.7, -5.9, 13, 38, 0), (106.6, -6.2, 30, 34, 0)), **NG, dt=[['near', .1, 2.6, .10, GO, 'on', 0]], rings=[(KRA, .1 + .35 * i, 2.4, .055, GO) for i in range(6)]),
 'n062': dict(cam=C((116.45, -8.4, 13, 38, 0), (116.5, -4, 90, 20, 0), (110, 6, 230, 5, 0)), night=.4, sun=(40, 18), rings=[(LOM, 4.6 + .65 * i, 6.0, 1.5, (1, .5, .2, 1)) for i in range(8)]),
 'n065': dict(cam=C((108, -5.4, 30, 34, 0), (113, -6.4, 32, 34, 0), (118, -5, 48, 30, 0)), night=0., reg=IDN(.10), ln=[['idn', 5.6, 7.0, .22, GN, 'fade'], ['idn', -9, -8, .12, (.62, .62, .64, 1), 'fade', (5.4, 6.2)]]),
 'n071': dict(cam=C((116, -2, 66, 26, 0), (120, -3, 58, 28, 0)), **NG, dt=[['all', -1, 2.0, .14, GO, 'on', 0]], rg_all=(6.2, 28)),
 'n078': dict(cam=C((116, -5, 48, 30, 0), (110.2, -7.1, 24, 36, 0)), **NG, dt=[['javafew', -1, -.5, .16, GO, 'on', 0], ['all', -1, -.5, .10, GO, 'on', 0]]),
 'n081': dict(cam=C((117, -2, 76, 23, 0), (118, -2.4, 60, 27, 0)), night=0., sun=(60, 16), amb=.5, reg=IDN(.24, .6), dt=[['all', 1.4, 4.6, .19, GO, 'on', 0]]),
 'n086': dict(cam=C((112, -3, 52, 29, 0), (118, -3, 58, 28, 0), (122, -4, 60, 28, 0)), night=0., sun=(70, 14), amb=.42, reg=IDN(.14), jumpoff=[[DPK, IKN, SLW, BALI, AMB], 2.0, .28], dt=[['small', 5.6, 8.0, .24, BL, 'off', .1]]),
 'n088': dict(cam=C((118, -2.4, 58, 28, 0), (118, -2.2, 66, 26, 0)), **NG, dt=[['all', -1, .9, .20, GO, 'on', 0]], rg_all=(.3, 34)),
}
for k, c in M8.items(): B.M[k] = {**G8, **c}
json.dump({k: v['cam'] for k, v in B.M.items()}, open(os.path.join(HERE, 'cams4.json'), 'w')) if __name__ == '__main__' else None
on7 = lambda t, a, b: float(smooth(t, a, b))
def PTS(k):
    if not isinstance(k, str): return k
    if k == 'near': return sorted([p for p in X8['java'] + X8['sum'] if math.hypot(p[0] - KRA[0], p[1] - KRA[1]) < 5.4], key=lambda p: math.hypot(p[0] - KRA[0], p[1] - KRA[1]))
    if k == 'javafew': return X8['java'][:12]
    if k == 'small': return X8['small']
    return X8[k]
def build(sn):
    c = B.M[sn]; [B.RP.__setitem__(k, (*B.RP[k][:2], v)) for k, v in c.get('rgc', {}).items()]; S = B.build(sn); f = S['f8'] = []; hm = float(np.mean([k[1][2] for k in c['cam']])); rng = np.random.default_rng(5); h1 = c['cam'][-1][1][2]
    if 'fs' in c: [setattr(q, 't0', q.t0 + c['fs'] - .9) for q in S['tr']]
    if 'flow2' in c:
        bm = S['tr'][0].o.data; tm = S['tr'][0].me.materials[0]
        for i in range(24): a, b = c['flow2'][i % 4]; j = lambda p: (p[0] + rng.uniform(-.9, .9), p[1] + rng.uniform(-.5, .5)); a, b = j(a), j(b); d = math.acos(np.clip(sph(*a, 1.) @ sph(*b, 1.), -1, 1)); S['tr'].append(Trail(gc(a, b, 1.2 + 12 * d), c['fs2'] + i * .1, rng.uniform(2.6, 3.4), .0042 * hm, tm, bm, .0068 * hm))
    for i, (P, a, b, r, col, md, keep) in enumerate(c.get('dt', [])):
        P = PTS(P); o = np.random.default_rng(3).permutation(len(P)) if P is not None and len(P) > 30 and not (isinstance(c['dt'][i][0], str) and c['dt'][i][0] == 'near') else np.arange(len(P)); n = min(30, len(P)); I_ = np.linspace(0, len(P), n + 1).astype(int); rr = r * max(1., hm / 30) ** .5
        for j in range(n):
            u = f'd8{i}_{j}'; dots(u, [P[k] for k in o[I_[j]:I_[j + 1]]], rr, emit_mat(u, col, u, 2.2), .16); a_ = a + (b - a) * j / n; fa = c.get('fadeall')
            if md == 'on': f.append(lambda t, u=u, a_=a_: setu(u, .95 * on7(t, a_, a_ + .35) * ((1 - on7(t, fa[0], fa[1])) if fa else 1) + .8 * math.exp(-((t - a_ - .2) * 5) ** 2)))
            else: kp = j / n < keep; f.append(lambda t, u=u, a_=a_, kp=kp: setu(u, .95 if kp else .95 * (1 - on7(t, a_, a_ + .3)) + (.8 * math.exp(-((t - a_) * 7) ** 2))))
    for i, (P, a, b, w, col, md, *z) in enumerate(c.get('ln', [])):
        u = f'l8{i}'; wd = w * hm / 60 + .01
        if md == 'net':
            Q = PTS('all'); L = []
            for _ in range(70): p, q = Q[rng.integers(len(Q))], Q[rng.integers(len(Q))]; math.hypot(p[0] - q[0], p[1] - q[1]) < 16 and L.append(dens([p, q], .5))
            lines(u, L, R + .22, wd, emit_mat(u, col, u, 1.6)); x, y = c['netoff']; f.append(lambda t, u=u: setu(u, (.55 + .25 * math.sin(5 * t)) * (1 - on7(t, x, y)) + (.9 * float(math.sin(40 * t) > .3) if x < t < y else 0)))
        elif md == 'grow':
            q = dens(P, .25); n = max(2, min(40, len(q) // 3)); I_ = np.linspace(0, len(q) - 1, n + 1).astype(int)
            for j in range(n): v = f'{u}_{j}'; lines(v, [q[I_[j]:I_[j + 1] + 1]], R + .2, wd, emit_mat(v, col, v, 2.0)); a_ = a + (b - a) * j / n; f.append(lambda t, v=v, a_=a_: setu(v, on7(t, a_, a_ + .15)))
        else: J = LN(); L = J['idn'] if P == 'idn' else [X8['aus']] if P == 'aus' else [P]; lines(u, L, R + .2 + .02 * i, wd, emit_mat(u, col, u, 1.9)); f.append(lambda t, u=u, a=a, b=b, z=z: setu(u, on7(t, a, b) * ((1 - on7(t, *z[0])) if z else 1)))
    def spot(n, p, r, t0, t1=99., col=GO): dots(n, [p], r, emit_mat(n, col, n, 2.8), .5); f.append(lambda t: setu(n, on7(t, t0, t0 + .15) * (1 - on7(t, t1, t1 + .3)) * (1 + 1.4 * math.exp(-((t - t0 - .1) * 6) ** 2))))
    if 'hop' in c: P, a, b = c['hop']; D_ = np.cumsum([0] + [math.hypot(q[0] - p[0], q[1] - p[1]) for p, q in zip(P, P[1:])]); D_ = D_ / D_[-1]; [spot(f'h8{i}', p, .011 * hm, a + (b - a) * d) for i, (p, d) in enumerate(zip(P, D_))]
    if 'jump' in c: P, a, d = c['jump']; [spot(f'j8{i}', p, .016 * hm, a + d * i, a + d * (i + 1)) for i, p in enumerate(P)]
    if 'jumpoff' in c: P, a, d = c['jumpoff']; [spot(f'j8{i}', p, .014 * hm, -1, a + d * i, RD) for i, p in enumerate(P)]
    if 'rg_all' in c:
        t0, n = c['rg_all']; Q = PTS('all'); S['rg8'] = []
        for i in range(n):
            me = bpy.data.meshes.new('rg8'); k = 81; me.from_pydata([(0, 0, 0)] * (2 * k), [], [(j, j + 1, k + j + 1, k + j) for j in range(k - 1)]); me.materials.append(emit_mat(f'g8{i}', GO, f'g8{i}', 1.8)); o = inst(me); o.visible_shadow = o.visible_diffuse = False; S['rg8'].append((o, me, frame_at(*Q[rng.integers(len(Q))]), t0 + rng.uniform(0, 1.4), rng.uniform(1.2, 1.7), f'g8{i}'))
    return S
def circ(P, e, n, a, w, r=R + .4): t = np.linspace(0, 2 * PI, 81)[:, None]; f = lambda b: (P * math.cos(b) + (np.cos(t) * e + np.sin(t) * n) * math.sin(b)) * r; return np.concatenate([f(max(a - w, 1e-4)), f(a)])
def update(S, sn, t, D=9.):
    B.update(S, sn, t, D); [q(t) for q in S['f8']]
    for o, me, (P, e, n), t0, per, u in S.get('rg8', []):
        x = ((t - t0) % per) / per if t > t0 else -1; o.hide_render = x < 0
        if x >= 0: me.vertices.foreach_set('co', circ(P, e, n, .035 * x + .001, .0022).astype(np.float32).ravel()); me.update(); setu(u, (1 - x) ** .8)
