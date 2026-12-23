# sc_map8.py - map shots of 1:25-8:00 on the same globe as minute 1 (labels, graphs and the glow are added by the compositor)
import sc_globe as G; from sc_globe import *
DEL, MUM, CHE, KOC, PAR = (77.2, 28.6), (72.4, 18.8), (80.9, 13.0), (75.8, 9.6), (2.3, 48.8)
AFR, GLF, THA, MYA = (39.5, -6.5), (51.5, 25.5), (100.5, 13.7), (96.1, 17.0)
C_ = lambda *k: [(a, b) for a, b in k]
# sn: camera keys (scene time, (lon, lat, altitude, tilt, heading)), sun lon (relative to target) and lat, night, year range, grey, tint
M8 = {
 'cables': dict(cam=C_((0, (66, 16, 120, 20, -3)), (5, (58, 18, 126, 22, -5)), (9.5, (48, 21, 134, 23, -6))), sun=(20, 20), night=.55, tint=.40),
 'turn': dict(cam=C_((0, (52, 24, 112, 24, -4)), (5, (60, 23, 102, 27, -1)), (9.5, (70, 22, 88, 30, 3))), sun=(16, 24), night=.35, tint=.42),
 'fuel': dict(cam=C_((0, (80, 20.5, 62, 24, 4)), (6, (79, 21.5, 54, 28, 0)), (11.5, (78, 22.5, 48, 31, -4))), sun=(66, 14), night=(1.0, .38), tint=.30),
 'gulf': dict(cam=C_((0, (74, 20, 50, 32, 2)), (6, (63, 22.5, 47, 36, -5)), (12.5, (52.5, 25.8, 38, 40, -10))), sun=(26, 22), night=.4, tint=.42),
 'year1': dict(cam=C_((0, (56, 22, 52, 34, -6)), (5, (61, 21.4, 56, 34, -2)), (10.5, (67, 20.6, 60, 32, 2))), sun=(22, 24), night=.35, tint=.42, year=(.12, 1)),
 'nightw': dict(cam=C_((0, (40, 24, 214, 8, -6)), (4.5, (55, 23, 208, 9, -3)), (9.5, (70, 22, 198, 11, 0))), sun=(150, 8), night=1., tint=.34, amb=.26),
 'rule': dict(cam=C_((0, (77, 20, 92, 24, 4)), (4.5, (70, 17, 112, 23, 0)), (9.5, (61, 13, 132, 20, -4))), sun=(24, 22), night=.4, tint=.45, year=(4, 6)),
 'first': dict(cam=C_((0, (56, 24, 60, 34, -5)), (3.2, (45, 4, 66, 32, -4)), (6.2, (72, 9, 84, 28, 2)), (9.5, (97, 16, 58, 33, 5))), sun=(24, 22), night=.45, tint=.45, year=(5, 9)),
 'y10': dict(cam=C_((0, (62, 14, 132, 18, -2)), (5, (57, 12, 142, 17, -3)), (10.5, (50, 10, 154, 15, -4))), sun=(26, 20), night=.5, tint=.48, year=(10, 25)),
 'grid': dict(cam=C_((0, (52, 22, 74, 30, -4)), (5, (46, 12, 86, 28, -6)), (10.5, (38, 0, 98, 25, -8))), sun=(74, 12), night=1., tint=.36, year=(30, 45)),
 'y50': dict(cam=C_((0, (44, 10, 196, 10, -4)), (6, (60, 12, 204, 9, -2)), (12.5, (78, 14, 212, 8, 0))), sun=(28, 20), night=.6, tint=.48, year=(45, 50)),
 'y100': dict(cam=C_((0, (86, 14, 208, 10, 2)), (5.5, (56, 18, 196, 12, 0)), (11.5, (26, 24, 180, 14, -3))), sun=(28, 20), night=.6, tint=.48, year=(80, 100)),
 'delay': dict(cam=C_((0, (72, 29, 92, 28, -6)), (5, (46, 36, 112, 27, -8)), (10.5, (18, 41, 96, 30, -8))), sun=(34, 22), night=.7, tint=.48, year=(108, 112)),
 'y154': dict(cam=C_((0, (36, 28, 190, 12, -3)), (5, (24, 36, 140, 20, -2)), (10.5, (12, 43, 96, 28, 0))), sun=(30, 22), night=.75, tint=.48, year=(140, 154)),
 'red': dict(cam=C_((0, (9, 45, 78, 30, 0)), (3.5, (7, 45.6, 70, 32, 2)), (7.5, (5, 46.2, 60, 34, 4))), sun=(70, 10), night=1., tint=.40, year=(154, 154), amb=.34)}
for k, v in M8.items(): G.CAM[k] = v['cam']
_gm = G.globe_mat
def globe_mat(name, colimg, indimg=None):
    """same material, with the 16k world picture (same grain as the Asia tile: no visible join) and no sun glare on the sea"""
    m = _gm(name, 'g_worldhd.jpg' if colimg == 'g_world.jpg' else colimg, indimg)
    for n in m.node_tree.nodes:
        if n.type == 'BSDF_PRINCIPLED': n.inputs['Specular IOR Level'].default_value = .015
    return m
G.globe_mat = globe_mat
def back_path(a, b, f0, f1, side):
    """a plane already under way: goes on to f1, turns round in a wide loop, comes home"""
    P = gc(a, b, 5 + 13 * math.acos(np.clip(sph(*a, 1.) @ sph(*b, 1.), -1, 1))); q = lambda s: np.stack([np.interp(s, np.linspace(0, 1, 60), P[:, i]) for i in range(3)], -1)
    o = q(np.linspace(f0, f1, 40)); r = q(np.linspace(f1, .02, 90)); d = np.cross(np.gradient(r, axis=0), r); d /= np.linalg.norm(d, axis=1, keepdims=True); r = r + side * d * (3.2 * np.sin(np.linspace(0, 1, 90) ** .6 * PI))[:, None]; v = np.concatenate([o, r])
    for _ in range(60): v[1:-1] = .5 * v[1:-1] + .25 * (v[:-2] + v[2:])
    return v
def build(sn):
    c = M8[sn]; S = G.build(sn); S['tr'] = []; S['fx'] = []; ms, mp = ship_mesh(), plane_mesh(); w1, w2 = emit_mat('t1', (.95, .97, 1, 1), None, .8), emit_mat('t2', (1, .62, .18, 1), None, 1.3); rng = np.random.default_rng(5)
    air = lambda a, b, t, d, z=1.4: S['tr'].append(Trail(gc(a, b, 5 + 13 * math.acos(np.clip(sph(*a, 1.) @ sph(*b, 1.), -1, 1))), t, d, .30 * z, w2, mp, 1.25 * z)); sea = lambda P, t, d, z=1.15: S['tr'].append(Trail(route(P), t, d, .42 * z, w1, ms, 1.35 * z))
    GR = [MUM, (66, 21), (60.5, 24.6), (56.8, 26.1), (52.6, 26.6), (50.4, 28.2)]; AR = [MUM, (62, 9), (52, 1), (42, -3.6), (40.4, -4.3)]; ER = [(80.9, 13), (88, 9), (94, 9.5), (97.4, 12.5), (97.0, 15.6)]
    def cable(P, off, col=(.25, .85, 1, 1), k=1.6, w=.30): i = len(S['fx']); S['fx'].append(off); lines(f'cb{i}', [[(math.degrees(math.atan2(p[1], p[0])), math.degrees(math.asin(p[2] / np.linalg.norm(p)))) for p in route(P)]], R + .22, w, emit_mat(f'cb{i}', col, f'cb{i}', k))
    if sn == 'cables':
        for i, P in enumerate(([MUM, (62, 14), (51, 12.4), (43.4, 12.3), (38, 20), (33, 28.5), (32.5, 31.5), (18, 35), (5.4, 43.2)], [MUM, (66, 21.4), (60.2, 25), (56.6, 26.2), (51.6, 26)], [KOC, (64, 4), (52, -2), (40.2, -4.6)], [CHE, (90, 8), (96, 5.6), (103.8, 1.1)], [KOC, (62, -10), (58, -21), (40, -34), (18.5, -35), (8, -20), (3.5, 6)], [CHE, (92, 13), (97, 15.5)], [(103.9, 1.2), (110, 10), (114.4, 22), (128, 30), (139.8, 35)], [(32.4, 31.6), (20, 35), (15.5, 37), (12, 41.5)], [CHE, (92, -8), (104, -20), (115.5, -32)], [(5.4, 43.2), (-4, 36), (-10, 38), (-9, 47), (-5, 50)])): cable(P, 1.6 + .72 * [3, 0, 2, 1, 7, 4, 6, 5, 8, 9][i])
    if sn == 'turn':
        for i, b in enumerate(((55.3, 25.2), PAR, (-.4, 51.5), (31.2, 30), (36.8, -1.3), (103.8, 1.3), (12.5, 41.9), (100.5, 13.7), (37.6, 55.7), (28, -26), (8.5, 50), (69, 41), (46.7, 24.7), (114, 22.3), (19, 59.5), (44, 15))):
            a = [DEL, (72.9, 19.1), (80.2, 13)][i % 3]; f = rng.uniform(.42, .66); S['tr'].append(Trail(back_path(a, b, f - .22, f, 1 if i % 2 else -1), -1.6 + .18 * (i % 7), 11.2 + .3 * (i % 5), .42, w2, mp, 1.75))
    if sn == 'gulf': cable(GR, -1, (1, .62, .18, 1), 1.8, .34)
    if sn == 'year1': [sea(GR if i % 2 else GR[::-1], -4 + i * 1.15, 6.4) for i in range(13)]
    if sn == 'rule': [sea([GR, AR, ER][i % 3], .3 + .8 * i, 5.5) for i in range(11)]; [air([DEL, (72.9, 19.1), (80.2, 13)][i % 3], [(55.3, 25.2), (36.8, -1.3), (96.1, 17), (45, 2), (100.5, 13.7)][i % 5], 1.2 + .7 * i, 3.6) for i in range(12)]
    if sn == 'first': [sea(GR, -1.2 + .6 * i, 3.4) for i in range(3)]; [sea(AR, .6 + .6 * i, 3.6) for i in range(4)]; [sea(ER, 4.2 + .6 * i, 3.6) for i in range(5)]
    N = [(55.3, 25.2), (46.7, 24.7), (36.8, -1.3), (39.3, -6.8), (31.2, 30.), (32.6, 15.6), (38.7, 9.0), (45.3, 2.0), (28, -15), (28, -26), (18.4, -33.9), (44.4, 33.3), (51.4, 35.7), (29, 41), (12.5, 41.9), (100.5, 13.7), (96.1, 17), (103.8, 1.3), (106.7, 10.8), (5, 45)]
    if sn in ('y10', 'y50', 'y100', 'y154'):
        n = dict(y10=16, y50=34, y100=60, y154=50)[sn]; A = [DEL, (72.9, 19.1), (80.2, 13), (88.4, 22.6)] + (N if sn != 'y10' else [])
        for i in range(n): a, b = A[rng.integers(len(A))], N[rng.integers(len(N))]; air(a, b, -2 + i * 12.5 / n, rng.uniform(3, 4.4), 1.6) if a != b else None
        [sea([GR, AR, ER, AR[:3] + [(46, -14), (34, -30), (19, -35.2)]][i % 4], -2 + i * 1.3, 5.2, 1.6) for i in range(9)]
    if sn == 'grid':
        E = [(12, 1), (1, 0), (0, 4), (4, 5), (5, 6), (6, 7), (6, 2), (2, 3), (3, 8), (8, 9), (9, 10), (0, 12), (11, 13), (13, 14)]
        for i, (a, b) in enumerate(E): cable([N[a], ((N[a][0] + N[b][0]) / 2 + .8, (N[a][1] + N[b][1]) / 2), N[b]], .5 + .6 * i, (1, .72, .25, 1), 2.4, .36)
    if sn == 'delay': [air(*((DEL, (4.8, 45.8)) if i % 2 else ((4.8, 45.8), DEL)), .2 + 2.2 * i, 5.4, 1.9) for i in range(5)]
    if sn == 'red': [air([(18, 59), (31.2, 30), (28, 41), (12.5, 41.9)][i % 4], PAR, -.5 + 1.2 * i, 3.2, 1.3) for i in range(5)]
    return S
def update(S, sn, t):
    c = M8[sn]; dur = c['cam'][-1][0]; pos, tgt, up, h = G.cam_at(sn, t); look(S['cam'], pos, tgt, up=up); lo = math.degrees(math.atan2(tgt[1], tgt[0])); q = float(smooth(t, .6, dur - .8))
    if 'l0' not in S: S['l0'] = math.degrees(math.atan2(*G.cam_at(sn, dur * .5)[1][1::-1]))
    d = sph(S['l0'] + c['sun'][0], c['sun'][1], 1.0); S['sun'].rotation_quaternion = Vector(-d).to_track_quat('-Z', 'Y'); S['atm_sun'].default_value = tuple(d); n = c['night']; n = n[0] + (n[1] - n[0]) * q if isinstance(n, tuple) else n
    y = c.get('year'); setu('settled', settled(y[0] + (y[1] - y[0]) * q) if y else 0.); setu('wave', -1.); setu('flash', 0); setu('amb', c.get('amb', .5)); setu('night', n); setu('grey', .5); setu('itint', c['tint']); setu('bord', .07); setu('ind', 1.); setu('atm', float(np.clip((h - 9) / 25, 0, 1)))
    bl = float(smooth(t, 8.4, 9.0)) * (.55 + .45 * math.sin(t * 9)) if sn == 'y154' else 1. if sn == 'red' else 0.; p = .5 + .5 * math.sin(t * 4.4); setu('black', bl); setu('redk', .06 + .9 * p * p)
    for i, o in enumerate(S['fx']): setu(f'cb{i}', (.10 + .90 * (1 - float(smooth(t, o, o + .5)))) if sn == 'cables' else float(smooth(t, o, o + .6)) * (.8 + .2 * math.sin(t * 2.6)))
    for o, lo_, la, s, r in S['cl']:
        l2 = lo_ + .2 * t; p = sph(l2, la, 1.0); e = np.array([-math.sin(math.radians(l2)), math.cos(math.radians(l2)), 0]); n_ = np.cross(p, e); a, k = math.cos(r) * .3, 0; u, v = e * math.cos(a) + n_ * math.sin(a), n_ * math.cos(a) - e * math.sin(a); M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = u * s, v * s, p * s * .7, p * (R + 2.0); o.matrix_world = mat4(M)
    for x in S['tr']: x.update(t)
