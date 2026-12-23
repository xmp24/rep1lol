# sc_map30.py - map shots after 8:00: the nations that leave, on the same globe (labels and charts come from the compositor)
import sc_globe as G, sc_map8 as M8_; from sc_globe import *
from sc_map8 import MUM, DEL, CHE, PAR, gc, route
C_ = lambda *k: [(a, b) for a, b in k]
NAT = dict(eu=(0, 0, '#2f6fd0'), af=(0, 1, '#8a4fc0'), asia=(0, 2, '#f2c23c'), sam=(1, 0, '#1fa89a'), nam=(1, 1, '#d8433a'), au=(1, 2, '#3f9a4a'), cen=(2, 0, '#56b4e0'), nor=(2, 1, '#8fe3e0')); BORN = dict(eu=154, af=166, asia=257, sam=316, nam=570, au=619, cen=809, nor=948)
MRS, NBO, LYO = (5.2, 42.9), (36.8, -1.3), (4.8, 45.8)
HUB = [(77.2, 28.6), (72.9, 19.1), (55.3, 25.2), (36.8, -1.3), (31.2, 30.), (12.5, 41.9), (2.3, 48.8), (103.8, 1.3), (121.4, 31.2), (28, -26), (139.7, 35.7), (151, -33.8), (3.4, 6.5), (37.6, 55.7), (-46.6, -23.5), (-3.7, 40.4), (18, 59), (69, 41), (-74, 40.7), (-99, 19.4), (-118, 34), (-70.6, -33.4), (115.8, -31.9), (100.5, 13.7), (76.9, 43.2)]
# year: (from, to) drives the settled land; new: {nation: second at which it leaves}; war: list of points; keys at 0..10.4 (nominal length 10)
M = {
 'split1': dict(cam=C_((0, (12, 41, 96, 27, -2)), (5, (7, 45, 78, 31, 2)), (10.4, (4, 46.5, 66, 35, 6))), year=(154, 154), new=dict(eu=2.2), sun=(34, 22), night=.45),
 'split1+b': dict(cam=C_((0, (-6, 41, 58, 40, 24)), (5, (2, 44, 50, 42, 12)), (10.4, (9, 46, 46, 43, -4))), year=(154, 154), new=dict(eu=-9), sun=(-40, 26), night=.35),
 'voyage': dict(cam=C_((0, (68, 17, 62, 33, 3)), (3.4, (48, 13, 66, 34, -4)), (6.4, (35, 26, 64, 34, -4)), (10.4, (12, 40, 60, 34, -2))), year=(154, 154), new=dict(eu=-9), sun=(30, 24), night=.4),
 'split2': dict(cam=C_((0, (22, 26, 132, 20, 0)), (4.6, (33, 6, 104, 24, 2)), (10.4, (37, -4, 84, 29, 4))), year=(160, 166), new=dict(eu=-9, af=5.2), sun=(30, 20), night=.45),
 'y200': dict(cam=C_((0, (50, 14, 214, 8, 0)), (5, (22, 20, 206, 9, -2)), (10.4, (-14, 26, 196, 11, -4))), year=(166, 200), sun=(28, 18), night=.6),
 'race': dict(cam=C_((0, (-62, 34, 150, 15, 3)), (5, (-88, 34, 118, 20, 0)), (10.4, (-104, 30, 100, 24, -4))), year=(200, 234), sun=(26, 22), night=.55),
 'full': dict(cam=C_((0, (-60, -8, 190, 12, 0)), (5, (-30, 0, 204, 9, 0)), (10.4, (14, 8, 214, 8, 0))), year=(236, 250), sun=(24, 16), night=.65),
 'full+b': dict(cam=C_((0, (72, 21, 70, 26, 6)), (5, (74, 21, 118, 18, 2)), (10.4, (70, 18, 206, 9, 0))), year=(250, 250), sun=(26, 20), night=.6),
 'split3': dict(cam=C_((0, (90, 18, 116, 21, -3)), (5, (103, 10, 92, 27, 0)), (10.4, (112, 4, 84, 30, 5))), year=(250, 257), new=dict(asia=2.0), sun=(-30, 20), night=.45),
 'rivers': dict(cam=C_((0, (86, 24, 66, 30, -4)), (3.6, (58, 30, 116, 22, -2)), (7, (32, 18, 104, 24, 0)), (10.4, (22, 30, 112, 22, 2))), year=(301, 301), sun=(32, 20), night=.35),
 'split4': dict(cam=C_((0, (-34, 2, 150, 15, 2)), (5, (-56, -12, 112, 22, 0)), (10.4, (-62, -20, 98, 27, -3))), year=(310, 316), new=dict(sam=3.6), sun=(30, 10), night=.45),
 'y400': dict(cam=C_((0, (110, 12, 206, 9, 0)), (5, (76, 16, 212, 8, 0)), (10.4, (38, 18, 206, 9, 0))), year=(390, 400), sun=(28, 20), night=.7),
 'y400+b': dict(cam=C_((0, (24, 34, 92, 30, -4)), (5, (40, 32, 86, 32, 0)), (10.4, (58, 30, 84, 33, 4))), year=(400, 400), sun=(80, 14), night=1.0),
 'war417': dict(cam=C_((0, (22, 30, 118, 20, 0)), (5, (17, 34, 84, 29, 2)), (10.4, (14, 37, 70, 34, 5))), year=(417, 417), war=[(9.5, 37.2), (15, 38), (23.7, 37.9), (29.9, 31.2), (5.3, 43.2), (18.6, 40.4), (3, 36.7), (35, 34), (12.5, 45.4)], sun=(62, 12), night=.9, amb=.36),
 'y500': dict(cam=C_((0, (92, 18, 214, 8, 0)), (5, (68, 20, 168, 13, -2)), (10.4, (48, 23, 92, 26, -4))), year=(490, 500), sun=(80, 14), night=1.15, amb=.34),
 'split56': dict(cam=C_((0, (-84, 34, 136, 18, 0)), (2.9, (-98, 40, 122, 21, -2)), (5.0, (-176, 4, 168, 14, 0)), (6.8, (-220, -21, 128, 21, 1)), (10.4, (-228, -26, 104, 24, 3))), year=(570, 619), new=dict(nam=2.0, au=6.1), sun=(-14, 10), night=.45),
 'net': dict(cam=C_((0, (38, 0, 84, 29, 0)), (5, (44, 10, 160, 15, 0)), (10.4, (54, 16, 214, 8, 0))), year=(687, 687), sun=(96, 8), night=1.0, amb=.34),
 'y750': dict(cam=C_((0, (-40, 14, 212, 8, 0)), (10.4, (22, 20, 200, 10, 0))), year=(740, 750), sun=(26, 18), night=.7),
 'y750+b': dict(cam=C_((0, (4, 40, 78, 32, 8)), (10.4, (20, 38, 74, 34, -2))), year=(750, 750), sun=(-34, 22), night=.4),
 'split7': dict(cam=C_((0, (72, 30, 116, 20, 0)), (5, (67, 40, 86, 29, 1)), (10.4, (64, 44, 72, 34, 4))), year=(800, 809), new=dict(cen=2.0), sun=(34, 24), night=.45),
 'y900': dict(cam=C_((0, (96, 20, 216, 8, 0)), (5, (56, 22, 212, 8, 0)), (10.4, (16, 26, 204, 9, 0))), year=(890, 900), sun=(150, 6), night=1.35, amb=.24),
 'split8': dict(cam=C_((0, (22, 50, 116, 22, 0)), (5, (18, 59, 84, 30, 0)), (10.4, (12, 55, 62, 34, -2))), year=(940, 948), new=dict(nor=2.6), war=[(9.5, 54.6), (11, 54.2), (13.5, 54.3), (8.5, 53.6), (12.5, 55.6), (17, 54.6), (10, 56.2)], wt=6.2, sun=(40, 26), night=.7),
 'y1000': dict(cam=C_((0, (120, 14, 210, 8, 0)), (5, (70, 18, 214, 8, 0)), (10.4, (20, 20, 210, 8, 0))), year=(990, 1000), sun=(26, 18), night=.7),
 'y1000+b': dict(cam=C_((0, (20, 24, 200, 9, 0)), (5, (56, 24, 130, 17, 2)), (10.4, (76, 23, 72, 27, 0))), year=(1000, 1000), sun=(70, 14), night=1.0, amb=.38),
 'end': dict(cam=C_((0, (42, 34, 118, 22, -2)), (10.4, (44, 28, 206, 9, 0))), year=(1000, 1000), sun=(80, 14), night=1.1, amb=.36),
 'question': dict(cam=C_((0, (44, 27, 208, 9, 0)), (10.4, (52, 24, 260, 5, 0))), year=(1000, 1000), sun=(80, 14), night=1.1, amb=.36)}
for k, v in M.items(): G.CAM[k] = v['cam']
_gm = G.globe_mat   # already the version of sc_map8
def globe_mat(name, colimg, indimg=None):
    m = _gm(name, colimg, indimg); nt = m.node_tree; L = nt.links.new; p = [n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'][0]; src = p.inputs['Base Color'].links[0].from_socket; es = p.inputs['Emission Strength'].links[0].from_socket; ec = p.inputs['Emission Color'].links[0].from_socket; uvn = [n for n in nt.nodes if n.type == 'UVMAP' and n.uv_map == 'W'][0]; T_ = []
    for i in range(3): t = nd(nt, 'ShaderNodeTexImage', image=img(f'g_nat{i + 1}.png', True), interpolation='Cubic', extension='EXTEND'); L(uvn.outputs[0], t.inputs[0]); s = nd(nt, 'ShaderNodeSeparateColor'); L(t.outputs[0], s.inputs[0]); T_.append(s)
    x, gl = src, None
    for k, (i, c, col) in NAT.items():
        ms = T_[i].outputs[c]; mk = sstep(nt, ms, .30, .70); u = uniform(nt, 'n_' + k, 0.); mx = nd(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MIX'); L(math_n(nt, 'MULTIPLY', math_n(nt, 'MULTIPLY', mk, u), .66), mx.inputs[0]); L(x, mx.inputs[6]); mx.inputs[7].default_value = lin(col); x = mx.outputs[2]
        ed = math_n(nt, 'MULTIPLY', math_n(nt, 'MULTIPLY', math_n(nt, 'MULTIPLY', ms, math_n(nt, 'SUBTRACT', 1.0, ms)), 4.0), u); fl = math_n(nt, 'MULTIPLY', mk, uniform(nt, 'f_' + k, 0.)); g = math_n(nt, 'ADD', math_n(nt, 'MULTIPLY', ed, .55), fl); gl = g if gl is None else math_n(nt, 'ADD', gl, g)
    L(x, p.inputs['Base Color']); fu = math_n(nt, 'MULTIPLY', T_[2].outputs[2], uniform(nt, 'fut', 0.)); L(math_n(nt, 'ADD', math_n(nt, 'ADD', es, fu), gl), p.inputs['Emission Strength']); mc = nd(nt, 'ShaderNodeMix', data_type='RGBA'); L(math_n(nt, 'MINIMUM', gl, 1.0), mc.inputs[0]); L(ec, mc.inputs[6]); mc.inputs[7].default_value = (1, .97, .90, 1); L(mc.outputs[2], p.inputs['Emission Color']); return m
RIV = dict(ganges=[(78.9, 30.4), (78.2, 28.8), (79.9, 27.1), (81.8, 25.4), (83.0, 25.3), (85.2, 25.6), (87.9, 25.0), (89.8, 23.8), (90.6, 22.6)], indus=[(77.6, 34.1), (74.6, 35.6), (72.3, 33.9), (71.0, 32.0), (70.7, 29.0), (68.3, 27.0), (68.2, 25.0), (67.6, 24.0)], nile=[(33.0, .4), (31.6, 3.6), (31.4, 7.5), (30.8, 9.6), (32.6, 12.5), (32.5, 15.6), (33.9, 17.8), (31.8, 19.4), (30.5, 20.6), (32.9, 24.1), (32.6, 25.7), (31.0, 28.0), (31.2, 30.0), (30.6, 31.4)], bnile=[(37.4, 11.6), (35.1, 11.2), (33.8, 13.2), (32.5, 15.6)], danube=[(9.0, 48.0), (12.1, 49.0), (16.4, 48.2), (19.0, 47.5), (19.0, 45.6), (20.5, 44.8), (22.7, 44.3), (26.0, 43.7), (28.0, 45.0), (29.6, 45.2)], rhine=[(8.6, 46.8), (7.6, 47.6), (8.4, 49.5), (6.9, 51.0), (4.6, 51.9)], tigris=[(39.6, 38.4), (42.4, 37.1), (43.2, 36.2), (44.4, 33.3), (46.8, 31.6), (48.4, 30.0)], volga=[(33.0, 57.2), (38.8, 58.0), (44.0, 56.3), (49.0, 55.8), (50.1, 53.2), (46.0, 51.5), (44.5, 48.7), (47.8, 46.3)], niger=[(-10.6, 9.4), (-7.6, 12.7), (-3.0, 16.6), (0.0, 16.3), (3.4, 12.0), (5.8, 9.0), (6.5, 6.0), (6.1, 4.4)], congo=[(25.4, -10.0), (26.8, -6.0), (25.2, .5), (22.4, 2.2), (18.3, .1), (15.3, -4.3), (12.5, -6.0)], mekong=[(98.6, 28.5), (100.8, 22.0), (102.1, 18.0), (104.8, 16.5), (105.8, 13.5), (105.0, 11.5), (106.5, 9.9)])
def build(sn):
    c = M[sn]; keep = G.globe_mat; G.globe_mat = globe_mat; S = G.build(sn); G.globe_mat = keep; S['tr'], S['fx'], S['wp'] = [], [], []; rng = np.random.default_rng(sum(map(ord, sn))); ms, mp = ship_mesh(), plane_mesh(); w1, w2 = emit_mat('t1', (.95, .97, 1, 1), None, .8), emit_mat('t2', (1, .62, .18, 1), None, 1.3)
    air = lambda a, b, t, d, z=1.5, mat=w2, me=mp: S['tr'].append(Trail(gc(a, b, 5 + 13 * math.acos(np.clip(sph(*a, 1.) @ sph(*b, 1.), -1, 1))), t, d, .30 * z, mat, me, 1.25 * z)); sea = lambda P, t, d, z=1.4: S['tr'].append(Trail(route(P), t, d, .42 * z, w1, ms, 1.35 * z))
    def line(P, off, col, k=1.8, w=.34, h=.22): i = len(S['fx']); S['fx'].append(off); pt = route(P) if h else P; lines(f'cb{i}', [[(math.degrees(math.atan2(p[1], p[0])), math.degrees(math.asin(p[2] / np.linalg.norm(p)))) for p in pt]], R + .22, w, emit_mat(f'cb{i}', col, f'cb{i}', k))
    if sn == 'voyage': sea([MUM, (62, 14), (51, 12.4), (43.4, 12.3), (38, 20), (33, 28.5), (32.5, 31.7), (18, 35.4), (9, 38.6), MRS], .3, 8.9, 2.3)
    if sn == 'rivers': [line(P, .3 + .55 * i, (.18, .72, 1, 1), 2.6, .42) for i, P in enumerate(RIV.values())]
    if sn in ('split1', 'split1+b'): [air([(31.2, 30), (28, 41), (18, 59), (36.8, -1.3), (2.3, 36)][i % 5], LYO, .2 + 1.3 * i, 3.4, 1.2) for i in range(6)]
    if sn == 'net':
        gm = emit_mat('t3', (.30, 1, .62, 1), None, 1.6); a = NBO
        for i, b in enumerate([h for h in HUB if h != NBO]): air(a, b, 1.0 + .16 * i, 2.4, 1.5, gm)
        for i in range(34): p, q = rng.choice(len(HUB), 2, replace=False); air(HUB[p], HUB[q], 4.6 + .12 * i, 2.0, 1.4, gm)
    if sn in ('y200', 'full', 'full+b', 'y400', 'y500', 'y750', 'y900', 'y1000', 'y1000+b', 'race'):
        for i in range(70): p, q = rng.choice(len(HUB), 2, replace=False); air(HUB[p], HUB[q], -2.5 + i * 12.6 / 70, rng.uniform(2.8, 4.2), 1.7)
    if sn in ('split2', 'split3', 'split4', 'split56', 'split7', 'split8', 'y750+b', 'y400+b'):
        for i in range(26): p, q = rng.choice(len(HUB), 2, replace=False); air(HUB[p], HUB[q], -2.5 + i * 12.6 / 26, rng.uniform(2.8, 4.2), 1.3)
    if sn in ('end', 'question'):
        S['call'] = 1; gm = emit_mat('t4', (1, .80, .30, 1), None, 2.4); P = gc((72.9, 19.1), PAR, 15.); n = MB(); [n.tube(tuple(P[i]), tuple(P[i + 1]), .34, WHITE, 7) for i in range(len(P) - 1)]; me = n.mesh('call'); me.materials.clear(); me.materials.append(gm); inst(me); bl = MB(); bl.blob(0, 0, 0, 1.0, WHITE, sub=2); b_ = bl.mesh('pulse'); b_.materials.clear(); b_.materials.append(emit_mat('t5', (1, .95, .80, 1), None, 3.2)); S['pul'] = [(inst(b_), P, q) for q in (0, .25, .5, .75)]; [inst(b_, mat4(T(*(sph(*c_, R + .6)), 0, 1.5))) for c_ in ((72.9, 19.1), PAR)]
    if c.get('war'):
        em = emit_mat('war', (1, .10, .03, 1), None, 1.9); b = MB(); b.blob(0, 0, 0, 1, WHITE, sub=1); me = b.mesh('hit'); me.materials.clear(); me.materials.append(em)
        for lo, la in c['war']:
            for _ in range(4): S['wp'].append((inst(me), sph(lo + rng.uniform(-1.8, 1.8), la + rng.uniform(-1.4, 1.4), R + .35), rng.random() * 6.28, rng.uniform(1.5, 2.6)))
    return S
def update(S, sn, t):
    c = M[sn]; pos, tgt, up, h = G.cam_at(sn, t); look(S['cam'], pos, tgt, up=up); q = float(smooth(t, .5, 9.4))
    if 'l0' not in S: g = G.cam_at(sn, 5.)[1]; S['l0'] = math.degrees(math.atan2(g[1], g[0]))
    d = sph(S['l0'] + c['sun'][0], c['sun'][1], 1.0); S['sun'].rotation_quaternion = Vector(-d).to_track_quat('-Z', 'Y'); S['atm_sun'].default_value = tuple(d); y0, y1 = c['year']; y = y0 + (y1 - y0) * q; setu('settled', min(settled(y), 1.) + (.02 if y > 300 else 0)); setu('wave', -1.); setu('flash', 0); setu('amb', c.get('amb', .5)); setu('night', c['night']); setu('fut', 4.2 * float(np.interp(y, [300, 450, 700, 900], [0, .3, .7, 1.])) * min(1.1, c['night'])); setu('grey', .5); setu('itint', .48); setu('bord', .05); setu('ind', 1.); setu('atm', float(np.clip((h - 9) / 25, 0, 1))); setu('black', 0.)
    for k in NAT: t0 = c.get('new', {}).get(k); on_ = (1. if y0 > BORN[k] or (y0 == BORN[k] and t0 is None) else 0.) if t0 is None else float(smooth(t, t0, t0 + .8)); setu('n_' + k, on_); setu('f_' + k, 1.5 * math.exp(-((t - t0 - .45) / .42) ** 2) if t0 is not None and t0 > -5 else 0.)
    for i, o in enumerate(S['fx']): setu(f'cb{i}', float(smooth(t, o, o + .7)) * (.82 + .18 * math.sin(t * 2.6 + i)))
    wt = c.get('wt', .6)
    for o, p, ph, s in S['wp']: v = max(0., math.sin(t * 3.1 * s / 2 + ph)) ** 3 * float(smooth(t, wt, wt + 1.2)); o.hide_render = v < .02; o.matrix_world = mat4(T(*p, 0, max(.001, s * .62 * v)))
    for o, P, ph in S.get('pul', []): u = (t * .42 + ph) % 1 * (len(P) - 1); i = min(int(u), len(P) - 2); p = P[i] + (P[i + 1] - P[i]) * (u - i); o.matrix_world = mat4(T(*p, 0, .75))
    for o, lo_, la, s, r in S['cl']:
        l2 = lo_ + .2 * t; p = sph(l2, la, 1.0); e = np.array([-math.sin(math.radians(l2)), math.cos(math.radians(l2)), 0]); n_ = np.cross(p, e); a = math.cos(r) * .3; u, v = e * math.cos(a) + n_ * math.sin(a), n_ * math.cos(a) - e * math.sin(a); X = np.eye(4); X[:3, 0], X[:3, 1], X[:3, 2], X[:3, 3] = u * s, v * s, p * s * .7, p * (R + 2.0); o.matrix_world = mat4(X)
    for x in S['tr']: x.update(t)
