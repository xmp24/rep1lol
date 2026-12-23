# s5map.py - globe shots of the full "One Country" video, on top of s4map
import s4map as B; from s4map import *
import s4map
GATE = (21.0, 46.0); BT = (33.75, 21.87); RIV = dict(nile=[(31.4, 4), (31.7, 9), (32.5, 15.6), (33.8, 18.5), (31, 20), (32.8, 24), (32.6, 26.2), (30.9, 29), (31.1, 31.3)], danube=[(8.6, 48), (13, 48.6), (16.4, 48.2), (19, 47.6), (19, 45.4), (22.6, 44.5), (27, 44.1), (29.6, 45.1)], rhine=[(9.4, 47), (7.6, 47.6), (8.4, 50), (6.8, 51.3), (4.4, 51.9)], mekong=[(97.5, 31), (100, 25), (100.8, 20.3), (104, 17.5), (105.8, 14), (105, 11.6), (106.6, 9.8)], indus=[(80, 32.5), (75, 35.3), (72.4, 33.6), (70.8, 30), (68, 25.5), (67.7, 24)], brahma=[(83, 30.2), (90, 29.3), (95, 29.4), (92, 26.3), (89.7, 25), (90.3, 22.8)], congo=[(27, -10), (26, -3), (25, .6), (20, 1.8), (17, -1), (15.3, -4.3), (12.6, -6)], niger=[(-10.5, 9.5), (-6, 13.5), (-3, 16.7), (0, 16), (3, 12.2), (6, 8), (6.2, 4.6)], amazon=[(-73.5, -4.5), (-70, -3.9), (-64, -3.4), (-59, -3), (-54, -2.3), (-50.6, -.6)], parana=[(-48, -19.5), (-52, -22.6), (-54.6, -25.6), (-58.6, -27.4), (-60.5, -32), (-58.4, -34.2)], tigris=[(39.5, 38.6), (38.2, 36.5), (40.5, 34.9), (43.5, 33.2), (46, 31.2), (48.3, 30)], zambezi=[(23, -13), (24.5, -17.6), (28.5, -16.6), (33, -16), (36.2, -18.7)], colorado=[(-106, 40), (-110, 38), (-113.8, 36), (-114.7, 32.8)], amur=[(117, 50), (123, 53), (128, 49.6), (134.5, 48.2), (140, 53)], rio=[(-106.5, 37.5), (-106.6, 32), (-103, 29), (-99.5, 27.4), (-97.3, 25.9)], orange=[(28.5, -29.5), (24, -29), (20, -28.5), (16.6, -28.6)])
def RV(d=.55, t0=.2, col=(.10, .55, 1, 1)): return [(P, t0 + d * i * .5, col, 'grow') for i, P in enumerate(RIV.values())]
N_ = json.load(open(TX + 's5_pts.json')); G1 = dict(v='O', pol=(-9, -8, 0), uni=('w', (10, 46), -9, 1), bord=.0, night=.7, sun=(28, 20)); W_ = (1, .97, .9, 1); RD = (1, .16, .08, 1)
C = lambda *k: [(i / (len(k) - 1), q) for i, q in enumerate(k)]
# tx: [(texture, uniform keys [(t, v)...])]  gold: keys of the "one country" tint   pt: [(n0, n1, t0, t1, radius, colour)] dots   ln: same, little lines   kp: extra single dots
M5 = {
 'q001': dict(cam=C((21, 46, 13, 38, 0), (24, 38, 90, 16, 0), (30, 22, 214, 8, 0)), night=.5),
 'q006': dict(cam=C((-60, 24, 204, 9, 0), (0, 24, 190, 10, 0), (48, 22, 204, 8, 0)), net=46),
 'q010': dict(cam=C((70, 26, 196, 10, 0), (30, 32, 150, 14, 0), (12, 41, 84, 24, 0)), flow=[((77, 28), (2, 49)), ((36, 0), (12, 42)), ((3, 6), (-3, 40)), ((-74, 4), (-3, 40)), ((67, 25), (54, 25)), ((-99, 19), (-95, 32)), ((106, 11), (127, 37)), ((44, 33), (13, 52)), ((31, 30), (12, 42)), ((90, 24), (54, 25))], fk=46),
 'q018': dict(cam=C((10, 24, 206, 8, 0), (60, 22, 196, 9, 0), (104, 20, 206, 8, 0)), pt=[(0, 700, .6, 5.4, 1.9, RD)]),
 'q021': dict(cam=C((112, 6, 190, 10, 0), (76, 8, 178, 11, 0), (46, 6, 196, 9, 0)), msk=[(0, (.10, .42, .95, 1), [(0, .85), (4.2, .85), (5.4, 0)]), (3, (.95, .30, .16, 1), [(0, .0), (4.2, 0), (5.4, .55)])]),
 'q026': dict(cam=C((40, 50, 190, 10, 0), (-20, 46, 196, 10, 0), (-88, 42, 190, 10, 0)), night=1.2, sun=(150, 8), amb=.3, gold=.25, scan=True),
 'q031': dict(cam=C((-58, -6, 120, 16, 0), (8, 12, 130, 15, 0), (34, 24, 100, 20, 0), (88, 27, 110, 20, 0)), bord=.7, rv=1),
 'q033': dict(cam=C((-70, 26, 200, 9, 0), (20, 28, 196, 9, 0), (104, 26, 204, 9, 0)), cap=33),
 'q035': dict(cam=C((26, 26, 120, 18, 0), (32, 23, 46, 30, 0), (33.6, 21.9, 15, 38, 0)), bord=.9, gold=.35, kp=[(BT, .42, (1, .35, .12, 1), 2.2)]),
 'q042': dict(cam=C((118, 34, 96, 22, 4), (126, 37, 40, 32, 0), (127.4, 38.0, 15, 38, -4)), gold=.3, river=[([(126.15, 37.72), (126.7, 37.95), (127.1, 38.28), (127.8, 38.33), (128.36, 38.62)], .8, (1, .25, .10, 1), 'grow')]),
 'q047': dict(cam=C((60, 30, 190, 10, 0), (30, 42, 70, 24, 0), (21, 46, 14, 38, 0)), kp=[(GATE, .36, (1, .95, .7, 1), 3.6)]),
 'q051': dict(cam=C((21, 44, 40, 30, 0), (34, 34, 130, 15, 0), (52, 24, 206, 8, 0)), rings=[(GATE, .1 + .7 * i, 4.4, 1.5, (1, .95, .8, 1)) for i in range(7)], pt=[(0, 420, .8, 5.6, 1.7, W_)], night=.9, sun=(60, 14)),
 'q059': dict(cam=C((0, 34, 130, 17, 0), (44, 28, 160, 13, 0), (84, 24, 196, 9, 0)), ln=[(0, 420, .1, 2.4, 2.4, W_), (420, 2200, 2.6, 6.2, 2.0, W_)]),
 'q062': dict(cam=C((88, 24, 150, 14, 0), (96, 20, 110, 20, 0), (104, 16, 84, 25, 0)), ln=[(0, 2200, -1, -.5, 2.0, (1, .9, .75, 1))], pt=[(0, 760, .4, 5.0, 1.5, RD)]),
 'q063': dict(cam=C((-30, 20, 212, 7, 0), (10, 24, 196, 9, 0), (40, 26, 184, 10, 0)), night=1.1, sun=(90, 10), ln=[(0, 900, -1, -.5, 1.6, (1, .9, .75, 1))]),
 'q064': dict(cam=C((14, 24, 150, 13, 0), (70, 32, 170, 11, 0), (128, 34, 120, 18, 0)), night=1.35, sunat=(-6, 14), amb=.24, wire=[[(-8, 22), (10, 25), (31, 28), (47, 30), (60, 33), (75, 32), (91, 28), (103, 26), (114, 28), (121, 31.5), (130, 33.5), (139.7, 35.7)], [(10, 25), (2, 42), (10, 50), (30, 52), (60, 56), (90, 54), (116, 42), (127, 37), (139.7, 35.7)], [(-8, 22), (-20, 20), (-50, 10), (-60, -4), (-46, -23)], [(31, 28), (34, 2), (28, -26)]]),
 'q067': dict(cam=C((-90, 34, 190, 10, 0), (-30, 36, 200, 9, 0), (26, 34, 190, 10, 0)), night=1.5, sun=(120, 8), amb=.3, net=30),
 'q070': dict(cam=C((-60, -4, 204, 7, 0), (-20, 2, 200, 7, 0), (24, 0, 206, 7, 0)), gold=.2, msk=[(2, (.98, .55, .10, 1), [(0, 0), (1.4, .85), (4.6, .85), (5.6, .18)]), (4, (.30, .62, 1, 1), [(0, 0), (1.4, .85), (4.6, .85), (5.6, .18)])]),
 'r11': dict(cam=C((90, 26, 190, 10, 0), (54, 24, 150, 13, 0), (34, 21, 96, 20, 0)), gold=.45, flow=[(p, BT) for p in ((-74, 40.7), (-46, -23), (77, 28), (116, 40), (139, 35), (37, 55), (2, 48), (28, -26), (106, -6), (151, -33), (3, 6), (-99, 19))], fk=60, night=.9, sun=(70, 12)),
 'q074': dict(cam=C((78, 26, 90, 24, 0), (66, 26, 150, 14, 0), (40, 26, 206, 8, 0)), rings=[((78, 26), .3 + .9 * i, 5.0, 2.4, RD) for i in range(5)], pt=[(0, 520, 2.0, 5.6, 1.9, RD)]),
 'q077': dict(cam=C((-6, 40, 96, 24, 0), (12, 44, 80, 26, 0), (28, 46, 92, 24, 0)), night=1.4, sun=(150, 6), amb=.28, gold=.3, ln=[(0, 2600, -1, -.5, 3.4, RD)], pulse=True),
 'q081': dict(cam=C((-70, 24, 206, 8, 0), (0, 26, 196, 9, 0), (60, 24, 206, 8, 0)), tx=[('s5_vote.png', [(0, 0), (1.4, 0), (5.4, .85)])]),
 'q083': dict(cam=C((-10, 30, 170, 12, 0), (30, 28, 178, 11, 0), (70, 26, 190, 10, 0)), tx=[('s5_m0.png', [(0, 0), (.8, .85), (2.6, .85), (2.9, 0)]), ('s5_m1.png', [(0, 0), (2.6, 0), (2.9, .85), (4.4, .85), (4.7, 0)]), ('s5_m2.png', [(0, 0), (4.4, 0), (4.7, .85), (6.1, .85), (6.4, 0)]), ('s5_new.png', [(0, 0), (6.1, 0), (6.4, .85)])]),
 'r13': dict(cam=C((-4, 38, 150, 14, 0), (24, 36, 120, 18, 0), (46, 34, 96, 22, 0)), night=.9, sun=(80, 10), msk=[(1, (1, .12, .05, 1), [(0, 0), (.4, .15), (5.4, 1.0)])], hot=True),
 'q091': dict(cam=C((24, 47, 40, 30, 0), (21.4, 46.2, 26, 35, 0), (18, 45.4, 30, 34, 0)), river=[([(21, 40.6), (20.4, 43), (21, 46), (20.6, 49), (21.4, 52)], -9, (1, .95, .85, 1), 'on')], flow=[((14, 47), (28, 45.6)), ((29, 48), (13, 44)), ((15, 43), (27, 49)), ((28, 43), (14, 50))], fk=46),
 'q095': dict(cam=C((8, 46, 60, 27, 0), (2, 42, 90, 22, 0), (-4, 34, 130, 16, 0)), tx=[('s5_new.png', [(0, 0), (.4, 0), (4.0, .85)])], pt=[(0, 1200, .6, 5.4, .8, W_)]),
 'q096': dict(cam=C((-4, 34, 130, 16, 0), (24, 28, 186, 10, 0), (56, 22, 210, 7, 0)), tx=[('s5_new.png', [(0, .85), (1, .92)])]),
 'q100': dict(cam=C((-50, -2, 170, 11, 0), (-66, -10, 84, 24, 0), (-71, -14.4, 32, 34, 0)), night=1.3, sun=(150, 6), amb=.30, tx=[('s5_new.png', [(0, .5), (1, .5)])], rings=[((-71.8, -14.2), 6.2 + .55 * i, 2.6, .16, RD) for i in range(9)]),
 'q102': dict(cam=C((-50, -6, 130, 17, 0), (-30, 4, 190, 9, 0), (-14, 8, 210, 7, 0)), night=1.0, sun=(100, 8), tx=[('s5_new.png', [(0, .6), (1, .6)])], flow=[(p, (-71.8, -14.2)) for p in ((33, 22), (2, 48), (-99, 19), (-74, 40), (-46, -23), (3, 6), (28, -26), (-3, 40), (-118, 34), (31, 30), (-58, -34), (-79, 43), (-155, 20), (-17, 14))], fk=84, plane=True),
 'q104': dict(cam=C((60, 24, 206, 8, 0), (96, 20, 196, 9, 0), (128, 14, 204, 8, 0)), tx=[('s5_new.png', [(0, .88), (1, .88)]), ('s5_new2.png', [(0, 0), (3.6, 0), (5.2, .9), (6.6, .9), (8.2, 0), (9.6, 0), (11, .9)])]),
 'r25': dict(cam=C((130, 4, 200, 8, 0), (90, 14, 180, 11, 0), (60, 20, 190, 10, 0)), tx=[('s5_new2.png', [(0, .9), (3.0, .9), (4.4, 0)]), ('s5_new.png', [(0, 0), (3.0, 0), (4.4, .9)])], pt=[(0, 160, 5.2, 8.6, 2.0, (1, .95, .6, 1))]),
 'q109': dict(cam=C((62, 26, 196, 10, 0), (32, 40, 74, 24, 0), (21, 46, 13, 38, 0)), tx=[('s5_new.png', [(0, .88), (3, .8)])], kp=[(GATE, .30, (1, .95, .7, 1), 3.2)]),
 'q112': dict(cam=C((-70, 26, 206, 8, 0), (-10, 26, 192, 9, 0), (40, 24, 204, 8, 0)), tx=[('s4_co.png', [(0, .7), (1.6, .7), (2.8, 0)]), ('s5_new.png', [(0, 0), (4.2, 0), (6.6, .9)])], goldk=[(0, 0), (1.6, 0), (2.8, .66), (4.2, .66), (6.6, .1)], ln=[(0, 1400, 3.4, 5.4, 2.0, W_)]),
 'q113': dict(cam=C((40, 24, 204, 8, 0), (52, 23, 216, 7, 0)), tx=[('s4_co.png', [(0, .7), (1, .7)])], goldk=[(0, 0), (1, 0)], bord=1.0),
}
for k, c in M5.items(): B.M[k] = {**G1, **c}
json.dump({k: v['cam'] for k, v in B.M.items()}, open(os.path.join(HERE, 'cams4.json'), 'w')) if __name__ == '__main__' else None
_mm = B.mat4map
def key(K, t):
    if t <= K[0][0]: return K[0][1]
    for (a, x), (b, y) in zip(K, K[1:]):
        if t <= b: return x + (y - x) * float(smooth(t, a, b))
    return K[-1][1]
def mat5(c):
    """relief globe + lights + layers of colour textures + channel masks (R left side, G cracks, B south)"""
    if 'k5' not in c: return _mm(c)
    m = bpy.data.materials.new('gm'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); L = nt.links.new; uv = nd(nt, 'ShaderNodeUVMap', uv_map='W')
    def tex(n, data=True): t = nd(nt, 'ShaderNodeTexImage', image=img(n, data), interpolation='Linear', extension='EXTEND'); L(uv.outputs[0], t.inputs[0]); return t
    def mix(f, a, b):
        n = nd(nt, 'ShaderNodeMix', data_type='RGBA'); L(f, n.inputs[0])
        for i, x in ((6, a), (7, b)): L(x, n.inputs[i]) if hasattr(x, 'is_output') else setattr(n.inputs[i], 'default_value', x)
        return n.outputs[2]
    MU = lambda a, b: math_n(nt, 'MULTIPLY', a, b); x = tex('g_worldhd.jpg', False).outputs[0]; d = nd(nt, 'ShaderNodeSeparateColor'); L(tex('g_data.png').outputs[0], d.inputs[0]); lights, land = d.outputs[2], d.outputs[1]; x = mix(MU(land, uniform(nt, 'gold', .62)), x, (.95, .55, .12, 1)); hot = None
    for i, (n, K) in enumerate(c.get('tx', [])): x = mix(MU(land, uniform(nt, f'tx{i}', 0.)), x, tex(n, False).outputs[0])
    if c.get('msk'):
        s = nd(nt, 'ShaderNodeSeparateColor'); L(tex('s5_mask.png').outputs[0], s.inputs[0]); inv = lambda q: math_n(nt, 'SUBTRACT', 1.0, q)
        for i, (ch, col, K) in enumerate(c['msk']): f = s.outputs[ch] if ch < 3 else inv(s.outputs[0]) if ch == 3 else inv(s.outputs[2]); f = MU(MU(f, land), uniform(nt, f'mk{i}', 0.)); x = mix(f, x, col); hot = f if c.get('hot') else None
    p = nd(nt, 'ShaderNodeBsdfPrincipled'); L(x, p.inputs['Base Color']); L(math_n(nt, 'ADD', MU(land, .5), .42), p.inputs['Roughness']); p.inputs['Specular IOR Level'].default_value = .015; s = MU(MU(MU(lights, land), uniform(nt, 'night', 1.)), 4.0)
    if hot is not None: s = math_n(nt, 'ADD', s, MU(hot, 1.3))
    p.inputs['Emission Color'].default_value = (1, .30, .12, 1) if hot is not None else (1, .62, .22, 1); L(s, p.inputs['Emission Strength']); o = nd(nt, 'ShaderNodeOutputMaterial'); L(p.outputs[0], o.inputs[0]); m.cycles.emission_sampling = 'NONE'; return m
B.mat4map = mat5
def segs(n0, n1, L_, rng): return [[(x - L_ * math.cos(a) / max(.3, math.cos(math.radians(y))), y - L_ * math.sin(a)), (x + .15 * L_ * math.sin(a), y + .15 * L_ * math.cos(a)), (x + L_ * math.cos(a) / max(.3, math.cos(math.radians(y))), y + L_ * math.sin(a))] for (x, y), a in zip(N_[n0:n1], rng.random(n1 - n0) * 6.28)]
def build(sn):
    c = B.M[sn]
    if sn not in M5: return B.build(sn)
    c['k5'] = 1; fl = c.get('fk'); S = B.build(sn); rng = np.random.default_rng(5); S['bat'] = []; H = np.mean([k[1][2] for k in c['cam']])
    for kind in ('pt', 'ln'):
        for j, (a, b, t0, t1, r, col) in enumerate(c.get(kind, [])):
            n = 16 if t1 > 0 else 1; I = np.linspace(a, b, n + 1).astype(int); 
            for i in range(n): u = f'{kind}{j}_{i}'; mt = emit_mat(u, col, u, 2.2); (dots(u, [N_[q] for q in range(I[i], I[i + 1])], r * H / 210, mt, .35) if kind == 'pt' else lines(u, segs(I[i], I[i + 1], r * .42 * H / 180, rng), R + .35, .55 * H / 190, mt)); S['bat'].append((u, t0 + (t1 - t0) * i / n))
    for i, (p, r, col, k) in enumerate(c.get('kp', [])): dots(f'kp{i}', [p], r, emit_mat(f'kp{i}', col, f'kp{i}', k), .45)
    for i, P in enumerate(c.get('wire', [])): n = 14; q = dens(P, .6); I = np.linspace(0, len(q) - 1, n + 1).astype(int); [lines(f'wr{i}_{j}', [q[I[j]:I[j + 1] + 1]], R + .6, .9, emit_mat(f'wr{i}_{j}', (1, .82, .30, 1), f'wr{i}_{j}', 3.0)) for j in range(n)]; S['bat'] += [(f'wr{i}_{j}', .5 + .32 * j + .3 * i) for j in range(n)]
    if c.get('rv'): q_ = [dens(P, .8) for P in RIV.values()]; [lines(f'rr{i}', [P], R + .4, .95, emit_mat(f'rr{i}', (.08, .50, 1, 1), f'rr{i}', 2.6)) for i, P in enumerate(q_)]; S['bat'] += [(f'rr{i}', .3 + .16 * i) for i in range(len(q_))]
    if c.get('scan'): c['rings'] = []; S['ring'] += [mkring(frame_at(*p), .3 + 1.15 * i, 2.6, .42, f'sc{i}') for i, p in enumerate(((37, 55), (10, 50), (-3, 55), (75, 34), (-100, 47), (-98, 39), (-116, 36)))]
    return S
def mkring(fr, t0, du, am, u): me = bpy.data.meshes.new('ring'); k = 161; me.from_pydata([(0, 0, 0)] * (2 * k), [], [(j, j + 1, k + j + 1, k + j) for j in range(k - 1)]); me.materials.append(emit_mat(u, (.35, 1, .55, 1), u, 1.7)); o = inst(me); o.visible_shadow = o.visible_diffuse = False; return (o, me, fr, t0, du, am, u)
def update(S, sn, t, D=9.):
    B.update(S, sn, t, D); c = S['c']
    if sn not in M5: return
    g = c.get('gold', .62); setu('gold', key(c['goldk'], t) if 'goldk' in c else g if not c.get('tx') else g * (1 - max(key(K, t) for _, K in c['tx']) * .9)); [setu(f'tx{i}', key(K, t)) for i, (_, K) in enumerate(c.get('tx', []))]; [setu(f'mk{i}', key(q[2], t)) for i, q in enumerate(c.get('msk', []))]; setu('bord', c.get('bord', 0.)); setu('uni', 9.) if 0 else None
    for u, t0 in S['bat']: k = float(smooth(t, t0, t0 + .35)) if t0 > -.6 else 1.; setu(u, k * (.55 + .45 * math.sin(t * 4 + sum(map(ord, u)) % 7) if c.get('pulse') else 1))
    for i in range(len(c.get('kp', []))): setu(f'kp{i}', float(smooth(t, D * .45, D * .6)) * (.75 + .25 * math.sin(t * 5)))
    if 'sunat' in c: d = sph(*c['sunat'], 1.0); S['sun'].rotation_quaternion = Vector(-d).to_track_quat('-Z', 'Y'); S['atm_sun'].default_value = tuple(d); setu('night', c['night'])
