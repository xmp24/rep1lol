# s4map.py - globe shots of the 4 previews (own material: regions, countries, blackout, flows, rings). Uses the helpers of sc_globe.
import sc_globe as G; from sc_globe import *
_J = {}
def LN():
    if not _J: _J.update(json.load(open(TX + 's4_lines.json'))); _J.setdefault('world', [g for v in json.load(open(TX + 'borders.json')).values() for g in v])
    return _J
UB, IB = (-128, 23, -64, 51), (94, -12, 142, 8)
RU = dict(lakes=(1, 0, '#2f7fd0'), coast=(1, 1, '#e8a23a'), plains=(1, 2, '#7fb04a'), southwest=(2, 0, '#d8553a'), pacific=(2, 1, '#2fa99a'), northeast=(2, 2, '#9a7fc8'), flood=(3, 0, '#1f78c8'), kansas=(3, 1, '#ffd24a'), usa=(3, 2, '#f0a03c'))
RP = dict(java=(1, 0, '#e8a23a'), sumatra=(1, 1, '#4f9fd8'), kalimantan=(1, 2, '#5fae5a'), sulawesi=(2, 0, '#c878c0'), papua=(2, 1, '#2fa99a'), other=(2, 2, '#e0705a'), utara=(3, 0, '#1f78c8'), toba=(3, 1, '#2aa8d8'), indo=(3, 2, '#f0a03c'))
KANSAS, PHX, LAX, LVS, CHI, DET, BUF, CLE, NOLA, MIA, POR, SEA, SFO, DCA, ATL, DEN, NYC, KSMO = (-98.4, 38.5), (-112.1, 33.4), (-118.2, 34.0), (-115.1, 36.2), (-87.7, 41.8), (-83.1, 42.4), (-78.9, 42.9), (-81.7, 41.5), (-90.1, 30.0), (-80.3, 25.8), (-122.7, 45.5), (-122.3, 47.6), (-122.4, 37.8), (-77, 38.9), (-84.3, 33.8), (-105, 39.7), (-74, 40.7), (-94.61, 38.9)
JKT, SBY, IKN, BPN, MKS, MDN, SRG, JYP, KRA, TOB, SMG = (106.85, -6.15), (112.7, -7.3), (116.7, -0.97), (116.85, -1.25), (119.4, -5.1), (98.7, 3.6), (135.5, -3.4), (140.7, -2.6), (105.42, -6.10), (98.85, 2.62), (110.4, -7.0)
COLO = [(-105.8, 40.4), (-106.9, 39.6), (-108.5, 39.1), (-109.6, 38.4), (-110.2, 37.9), (-110.9, 37.2), (-111.6, 36.9), (-111.9, 36.3), (-112.9, 36.3), (-113.9, 36.1), (-114.7, 36.0), (-114.6, 35.0), (-114.2, 34.3), (-114.6, 33.5), (-114.7, 32.7), (-114.9, 31.9)]
MISS = [(-94.9, 47.2), (-93.9, 45.8), (-93.0, 44.8), (-91.3, 43.7), (-91.1, 42.6), (-90.3, 41.7), (-91.1, 40.8), (-91.4, 39.9), (-90.3, 38.7), (-89.5, 37.3), (-89.3, 36.7), (-89.7, 35.9), (-90.2, 35.0), (-91.0, 33.9), (-91.1, 32.9), (-91.0, 32.2), (-91.6, 31.2)]; OLDM = [(-91.6, 31.2), (-91.4, 30.7), (-91.1, 30.3), (-90.6, 30.05), (-90.05, 29.95), (-89.5, 29.4), (-89.25, 29.05)]; NEWM = [(-91.6, 31.2), (-91.75, 30.8), (-91.75, 30.4), (-91.5, 30.0), (-91.25, 29.7), (-91.35, 29.35)]
CITY = [(-74, 40.7), (-99.1, 19.4), (-46.6, -23.5), (-58.4, -34.6), (3.4, 6.5), (31.2, 30), (36.8, -1.3), (28, -26.2), (2.3, 48.8), (13.4, 52.5), (37.6, 55.7), (29, 41), (51.4, 35.7), (77.2, 28.6), (72.9, 19.1), (90.4, 23.8), (100.5, 13.7), (106.8, -6.2), (103.8, 1.3), (121.4, 31.2), (116.4, 39.9), (139.7, 35.7), (126.9, 37.5), (151.2, -33.8), (-0.1, 51.5), (-3.7, 40.4), (-118.2, 34), (-79.4, 43.7), (-74.1, 4.7), (-77, -12), (18, 59), (46.7, 24.7), (69.2, 41.3)]
# v: which masks ('U','P','O','W'); cam: (fraction of the shot, (lon, lat, altitude, tilt, heading)); sun relative to the target; reg: {region: (t0, t1, amount)}; dark ...
D_ = dict(night=.5, amb=.5, sun=(26, 20), line=1.)
M = {
 'w01': dict(v='W', cam=[(0, (-10, 18, 250, 6, 0)), (.5, (14, 18, 214, 8, -2)), (1, (38, 18, 190, 10, -3))], night=1.25, sun=(150, 10), amb=.30),
 'w02': dict(v='W', cam=[(0, (36, 14, 208, 8, 0)), (1, (6, 8, 224, 6, 0))], night=1.25, sun=(150, 10), amb=.26, only=(1.0, 2.6)),
 'w05': dict(v='W', cam=[(0, (96, 18, 210, 8, 0)), (1, (62, 20, 196, 10, -2))], night=.8, sun=(34, 16)),
 'w08': dict(v='W', cam=[(0, (40, 26, 206, 9, 0)), (.55, (56, 26, 188, 11, 0)), (1, (58, 27, 172, 13, 2))], night=1.35, sun=(150, 8), amb=.26, black=('d', (104, 28), 3.7, 2.3, .62)),
 'o01': dict(v='O', cam=[(0, (12, 22, 226, 7, 0)), (.6, (30, 24, 190, 10, -2)), (1, (38, 24, 180, 11, -2))], night=.35, sun=(24, 22), pol=(-9, -8, .62), uni=('w', (10, 46), 6, 1.6), bord=1.0),
 'o02': dict(v='O', cam=[(0, (38, 24, 180, 11, -2)), (.5, (60, 20, 196, 9, 0)), (1, (86, 18, 210, 8, 0))], night=.6, sun=(24, 22), pol=(-9, -8, .62), uni=('w', (10, 46), 0, 3.6), bord=1.0),
 'o06': dict(v='O', cam=[(0, (100, 24, 204, 9, 2)), (.5, (50, 26, 196, 10, 0)), (1, (4, 28, 200, 10, -2))], night=.7, sun=(30, 18), pol=(-9, -8, 0), uni=('w', (10, 46), -9, 1), cap=33),
 'u01': dict(v='U', cam=[(0, (-84, 30, 150, 14, 0)), (.55, (-94, 36, 86, 22, 0)), (1, (-97, 37, 70, 25, 0))], night=1.3, sun=(140, 8), amb=.30, reg=dict(usa=(-9, -8, .10))),
 'u02': dict(v='U', cam=[(0, (-97, 37, 70, 25, 0)), (1, (-95, 38, 62, 28, 3))], night=.8, sun=(60, 18), reg=dict(usa=(0, 1.2, .50)), trace=(1.6, 5.0)),
 'u05': dict(v='U', cam=[(0, (-80, 36, 66, 30, -8)), (1, (-92, 37, 74, 26, -2))], night=.6, sun=(30, 24), reg=dict(usa=(-9, -8, .42))),
 'u07': dict(v='U', cam=[(0, (-107, 40, 44, 32, 10)), (.5, (-111, 37, 36, 36, 4)), (1, (-113.6, 34, 30, 38, 0))], night=.45, sun=(26, 24), reg=dict(southwest=(3.4, 6.5, .55)), river=[(COLO, -9, (.05, .42, 1, 1), 'dry')]),
 'u10': dict(v='U', cam=[(0, (-108, 36, 60, 28, 8)), (.5, (-95, 40, 58, 30, 6)), (1, (-85.5, 43.4, 42, 34, 2))], night=.55, sun=(26, 24), reg=dict(southwest=(-9, -8, .45), lakes=(2.0, 4.6, .42)), flow=[(PHX, CHI), (LVS, DET), (LAX, CHI), (PHX, BUF), (LVS, CLE), (DEN, CHI)], fk=16),
 'u12': dict(v='U', cam=[(0, (-93, 43, 56, 32, -4)), (.5, (-91, 37, 48, 34, 0)), (1, (-91.2, 31.8, 26, 38, 3))], night=.4, sun=(-30, 26), reg=dict(usa=(-9, -8, .16)), river=[(MISS + OLDM[1:], -9, (.05, .42, 1, 1), 'on')]),
 'u14': dict(v='U', cam=[(0, (-91.6, 31.6, 20, 36, 3)), (.5, (-91.2, 30.7, 16.5, 38, 0)), (1, (-90.7, 30.2, 17.5, 38, -4))], night=.4, sun=(-30, 26), reg=dict(usa=(-9, -8, .12), flood=(6.2, 9.5, .72)), river=[(MISS, -9, (.05, .42, 1, 1), 'on'), (NEWM, .5, (.10, .62, 1, 1), 'grow'), (OLDM, -9, (.20, .60, .9, 1), 'fade')]),
 'u17': dict(v='U', cam=[(0, (-84, 35, 72, 28, -6)), (1, (-97, 38.5, 72, 24, 0))], night=.6, sun=(28, 24), reg={k: (3.0 + i * .9, 4.2 + i * .9, .50) for i, k in enumerate(('lakes', 'coast', 'plains', 'southwest', 'pacific'))}),
 'u19': dict(v='U', cam=[(0, (-82.2, 30.5, 30, 34, 4)), (.55, (-81.4, 27.4, 20, 38, 2)), (1, (-82, 28.3, 25, 37, -6))], night=.5, sun=(30, 24), reg=dict(usa=(-9, -8, .10), flood=(.8, 4.2, .8))),
 'u21': dict(v='U', cam=[(0, (-124, 40.5, 40, 36, 6)), (.5, (-123.4, 45, 38, 36, 2)), (1, (-122.6, 47.2, 44, 34, -4))], night=.5, sun=(30, 24), reg=dict(usa=(-9, -8, .10)), rings=[((-125.2, 44.5), .3 + .9 * i, 3.2, .13, (1, .30, .12, 1)) for i in range(7)], red=[POR, SEA, SFO, (-123.1, 49.2), (-124.1, 40.8), (-123.0, 44.0)]),
 'u24': dict(v='U', cam=[(0, (-119, 41, 56, 30, 4)), (1, (-120.5, 41.5, 46, 33, 2))], night=.55, sun=(30, 24), reg=dict(usa=(-9, -8, .08), pacific=(.2, 1.5, .62)), trace=None),
 'u25': dict(v='U', cam=[(0, (-116, 40, 60, 28, 3)), (.45, (-96, 38, 68, 26, 0)), (1, (-96, 37.5, 78, 23, 0))], night=.5, sun=(30, 24), reg=dict(pacific=(-9, -8, .60), lakes=(3.0, 3.6, .6), coast=(3.9, 4.5, .6), plains=(4.8, 5.4, .6), southwest=(5.7, 6.3, .6), northeast=(6.4, 7.6, .30))),
 'u29': dict(v='U', cam=[(0, (-95.8, 39.8, 34, 34, 2)), (.6, (-94.8, 38.9, 15, 38, 0)), (1, (-94.62, 38.8, 11, 40, -4))], night=.4, sun=(30, 24), reg=dict(plains=(-9, -8, .52), lakes=(-9, -8, .52)), front=True),
 'u31': dict(v='U', cam=[(0, (-98.4, 38.4, 30, 32, 0)), (1, (-96.5, 38, 78, 23, 0))], night=.55, sun=(30, 24), reg=dict(lakes=(-9, -8, .5), coast=(-9, -8, .5), plains=(-9, -8, .5), southwest=(-9, -8, .5), pacific=(-9, -8, .5), northeast=(-9, -8, .22), kansas=(2.6, 3.6, .95)), front=True),
 'p01': dict(v='P', cam=[(0, (112, 6, 150, 10, 0)), (.5, (116, 0, 88, 18, 0)), (1, (117.5, -2.5, 66, 24, 0))], night=1.35, sun=(140, 6), amb=.30, reg=dict(indo=(2.6, 4.0, .20))),
 'p02': dict(v='P', cam=[(0, (117.5, -2.5, 66, 24, 0)), (1, (110.4, -6.6, 32, 34, 2))], night=.9, sun=(50, 16), reg=dict(indo=(-9, -8, .16), java=(3.4, 4.6, .62))),
 'p05': dict(v='P', cam=[(0, (109.8, -7.2, 32, 34, -4)), (1, (107.0, -6.3, 14.5, 38, 3))], night=.45, sun=(28, 24), reg=dict(java=(-9, -8, .26), utara=(1.6, 5.2, .78))),
 'p08': dict(v='P', cam=[(0, (118, -2, 58, 28, 0)), (1, (110.6, -6.4, 36, 33, 0))], night=.9, sun=(60, 14), reg=dict(indo=(-9, -8, .18), java=(.4, 1.6, .66), utara=(5.2, 8, .5))),
 'p11': dict(v='P', cam=[(0, (105.6, -5.6, 20, 34, 0)), (.35, (108, -8, 80, 20, 0)), (1, (108, -14, 186, 9, 0))], night=.5, sun=(30, 16), reg=dict(indo=(-9, -8, .22)), rings=[(KRA, 1.6 + 1.25 * i, 7.5, .753, (1, .55, .18, 1)) for i in range(5)]),
 'p12c': dict(v='P', cam=[(0, (105.6, -5.4, 22, 34, 0)), (1, (106.2, -6.4, 34, 32, 3))], night=.9, sun=(60, 16), reg=dict(indo=(-9, -8, .14)), black=('d', KRA, .4, 4.6, .22), smooth_black=True),
 'p13': dict(v='P', cam=[(0, (105.3, -6.2, 19, 34, 4)), (1, (106.6, -6.3, 13.5, 38, 2))], night=.9, sun=(100, 10), amb=.4, reg=dict(java=(-9, -8, .16), utara=(3.0, 6.0, .85)), rings=[(KRA, .1 + .8 * i, 4.6, .034, (.35, .85, 1, 1)) for i in range(6)]),
 'p15': dict(v='P', cam=[(0, (109, -6, 42, 32, 4)), (.5, (115, -3.5, 56, 28, 0)), (1, (120, -2.5, 66, 25, -2))], night=.6, sun=(30, 22), reg=dict(java=(-9, -8, .40), kalimantan=(2.6, 4.2, .55), sulawesi=(3.2, 4.8, .55), papua=(3.8, 5.4, .55), sumatra=(3.0, 4.6, .4)), flow=[(JKT, BPN), (SMG, BPN), (SBY, MKS), (JKT, MDN), (SBY, SRG), (SBY, JYP), (SMG, IKN), (JKT, MKS)], fk=30),
 'p18': dict(v='P', cam=[(0, (121, -2.5, 62, 27, 0)), (1, (116, -2, 46, 31, 3))], night=.7, sun=(30, 22), reg={k: (.3 + .5 * i, 1.2 + .5 * i, .55) for i, k in enumerate(('kalimantan', 'sulawesi', 'papua', 'sumatra', 'java', 'other'))}),
 'p20': dict(v='P', cam=[(0, (127, -5, 44, 32, 4)), (.5, (118, -6, 40, 33, 0)), (1, (108, -3.5, 46, 31, -4))], night=.7, sun=(30, 20), reg=dict(indo=(-9, -8, .22)), isl=(2.6, 7.4)),
 'p24': dict(v='P', cam=[(0, (106, -5.6, 30, 34, 0)), (.55, (116, -2.2, 60, 28, 0)), (1, (108, -1, 52, 29, 0))], night=1.1, sun=(80, 12), reg=dict(indo=(-9, -8, .16), kalimantan=(-9, -8, .35), sulawesi=(-9, -8, .3), papua=(-9, -8, .3)), river=[([(105.75, -5.93), (105.95, -6.02)], -9, (1, .75, .3, 1), 'on')], net=0),
 'p25': dict(v='P', cam=[(0, (108, -1, 52, 29, 0)), (.55, (100, 1.8, 24, 35, 0)), (1, (98.95, 2.35, 10.5, 40, 4))], night=.9, sun=(100, 10), amb=.4, reg=dict(indo=(-9, -8, .10), toba=(3.6, 5.6, .9))),
}
def lnk(nt, a, b): nt.links.new(a, b)
def mat4map(c):
    v = c['v']; m = bpy.data.materials.new('gm'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); L = nt.links.new; uv = nd(nt, 'ShaderNodeUVMap', uv_map='W')
    def tex(n, data=True, mp=None, ip='Linear'):
        t = nd(nt, 'ShaderNodeTexImage', image=img(n, data), interpolation=ip, extension='CLIP' if mp else 'EXTEND'); s = uv.outputs[0]
        if mp: q = nd(nt, 'ShaderNodeMapping'); k = (360 / (mp[2] - mp[0]), 180 / (mp[3] - mp[1])); q.inputs['Scale'].default_value = (*k, 1); q.inputs['Location'].default_value = (-(mp[0] + 180) / 360 * k[0], -(mp[1] + 90) / 180 * k[1], 0); L(s, q.inputs[0]); s = q.outputs[0]
        L(s, t.inputs[0]); return t
    def mix(f, a, b):
        n = nd(nt, 'ShaderNodeMix', data_type='RGBA')
        L(f, n.inputs[0]) if hasattr(f, 'is_output') else setattr(n.inputs[0], 'default_value', f)
        for i, x in ((6, a), (7, b)): L(x, n.inputs[i]) if hasattr(x, 'is_output') else setattr(n.inputs[i], 'default_value', x)
        return n.outputs[2]
    MU = lambda a, b: math_n(nt, 'MULTIPLY', a, b); AD = lambda a, b: math_n(nt, 'ADD', a, b); IN = lambda a: math_n(nt, 'SUBTRACT', 1.0, a)
    x = tex('g_worldhd.jpg', False).outputs[0]; d = nd(nt, 'ShaderNodeSeparateColor'); L(tex('g_data.png').outputs[0], d.inputs[0]); lights, land = d.outputs[2], d.outputs[1]; em = MU(MU(lights, land), uniform(nt, 'night', 1.)); glow = None
    g = nd(nt, 'ShaderNodeNewGeometry'); no = nd(nt, 'ShaderNodeVectorMath', operation='NORMALIZE'); L(g.outputs['Position'], no.inputs[0])
    def ang(p): q = nd(nt, 'ShaderNodeVectorMath', operation='DOT_PRODUCT'); L(no.outputs[0], q.inputs[0]); q.inputs[1].default_value = sph(*p, 1.); return math_n(nt, 'ARCCOSINE', q.outputs['Value'])
    if v in 'UP':
        R_, bb, n = (RU, UB, 'us') if v == 'U' else (RP, IB, 'id'); T_ = {}
        for i in {R_[k][0] for k in c.get('reg', {})}: s = nd(nt, 'ShaderNodeSeparateColor'); L(tex(f's4_{n}{i}.png', True, bb, 'Cubic').outputs[0], s.inputs[0]); T_[i] = s
        for k in sorted(c.get('reg', {}), key=lambda k: k in ('flood', 'utara', 'kansas', 'toba')): i, ch, col = R_[k]; mk = MU(sstep(nt, T_[i].outputs[ch], .35, .65), uniform(nt, 'r_' + k, 0.)); x = mix(mk, x, lin(col))
    front = None
    if v == 'O':
        co = tex('s4_co.png', False).outputs[0]; x = mix(MU(land, uniform(nt, 'pol', 0.)), x, co); an = ang(c['uni'][1]); w = uniform(nt, 'uni', -1.); gone = MU(IN(sstep(nt, math_n(nt, 'SUBTRACT', an, w), -.10, .06)), land); x = mix(MU(gone, .66), x, (.95, .55, .12, 1)); front = MU(MU(IN(sstep(nt, math_n(nt, 'ABSOLUTE', math_n(nt, 'SUBTRACT', an, w)), .0, .11)), land), uniform(nt, 'ufr', 1.))
    if 'black' in c: an = ang(c['black'][1]); nz = nd(nt, 'ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .055; L(g.outputs['Position'], nz.inputs['Vector']); b = IN(sstep(nt, math_n(nt, 'SUBTRACT', AD(an, MU(nz.outputs[0], .5)), uniform(nt, 'bw', -1.)), -.03, .03)); em = MU(em, IN(b)); x = mix(MU(b, .72), x, (.004, .006, .016, 1))
    if 'only' in c: em = MU(em, IN(uniform(nt, 'only', 0.)))
    p = nd(nt, 'ShaderNodeBsdfPrincipled'); L(x, p.inputs['Base Color']); L(AD(MU(land, .5), .42), p.inputs['Roughness']); p.inputs['Specular IOR Level'].default_value = .015; p.inputs['Emission Color'].default_value = (1, .62, .22, 1); s = MU(em, 4.0)
    if front is not None: s = AD(s, MU(front, 1.6))
    L(s, p.inputs['Emission Strength']); o = nd(nt, 'ShaderNodeOutputMaterial'); L(p.outputs[0], o.inputs[0]); m.cycles.emission_sampling = 'NONE'; return m
def atmosphere(S):   # same rim as minute 1
    a = bpy.data.materials.new('atm'); a.use_nodes = True; nt = a.node_tree; nt.nodes.clear(); g = nd(nt, 'ShaderNodeNewGeometry'); vd = nd(nt, 'ShaderNodeVectorMath', operation='DOT_PRODUCT'); nt.links.new(g.outputs['Normal'], vd.inputs[0]); nt.links.new(g.outputs['Incoming'], vd.inputs[1]); c = math_n(nt, 'ABSOLUTE', vd.outputs['Value']); s_ = math_n(nt, 'SQRT', math_n(nt, 'SUBTRACT', 1.0, math_n(nt, 'MULTIPLY', c, c))); rp = nd(nt, 'ShaderNodeValToRGB'); nt.links.new(s_, rp.inputs[0]); cr = rp.color_ramp; cr.interpolation = 'EASE'; k = R / 104.5
    for i, (p, v) in enumerate([(.0, 0), (.70, .05), (k - .004, .62), (k + .004, .50), (.985, .07), (1.0, 0)]): e_ = cr.elements[i] if i < 2 else cr.elements.new(p); e_.position = p; e_.color = (v, v, v, 1)
    ls = nd(nt, 'ShaderNodeVectorMath', operation='DOT_PRODUCT'); nt.links.new(g.outputs['Normal'], ls.inputs[0]); S['atm_sun'] = ls.inputs[1]; day = math_n(nt, 'ADD', math_n(nt, 'MULTIPLY', sstep(nt, ls.outputs['Value'], -.35, .5), .85), .22)
    e = nd(nt, 'ShaderNodeEmission'); e.inputs[0].default_value = (.20, .50, 1, 1); nt.links.new(day, e.inputs[1]); tr = nd(nt, 'ShaderNodeBsdfTransparent'); mx = nd(nt, 'ShaderNodeMixShader'); nt.links.new(math_n(nt, 'MULTIPLY', rp.outputs[0], uniform(nt, 'atm', 1.)), mx.inputs[0]); nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(e.outputs[0], mx.inputs[2]); o = nd(nt, 'ShaderNodeOutputMaterial'); nt.links.new(mx.outputs[0], o.inputs[0]); a.cycles.emission_sampling = 'NONE'
    v, f = ico(5); am = bpy.data.meshes.new('atm'); am.from_pydata((v * 104.5).tolist(), [], f); am.polygons.foreach_set('use_smooth', np.ones(len(f), bool)); am.materials.append(a); S['atm'] = inst(am); [setattr(S['atm'], q, False) for q in ('visible_shadow', 'visible_diffuse', 'visible_glossy')]
def frame_at(lo, la): P = sph(lo, la, 1.); e = np.array([-math.sin(math.radians(lo)), math.cos(math.radians(lo)), 0]); return P, e, np.cross(P, e)
def dots(name, pts, r, mat, h=.25):
    V, F_ = [], []
    for lo, la in pts:
        P, e, n = frame_at(lo, la); b = len(V); z = R + h + 2.6 * float(hgt(np.array([lo]), np.array([la]))[0]) ** 1.15; V += [tuple(P * z + r * (math.cos(a) * e + math.sin(a) * n)) for a in np.linspace(0, 2 * PI, 13)[:-1]]; F_.append(tuple(range(b, b + 12)))
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], F_); me.materials.append(mat); o = inst(me); [setattr(o, q, False) for q in ('visible_shadow', 'visible_diffuse', 'visible_glossy')]; return o
def circle(P, e, n, a, w, r=R + .5):
    t = np.linspace(0, 2 * PI, 161)[:, None]; f = lambda b: (P * math.cos(b) + (np.cos(t) * e + np.sin(t) * n) * math.sin(b)) * r; return np.concatenate([f(max(a - w, 1e-4)), f(a)])
def drape(name, P, w, mat, step=.25, h=.14):
    q = dens(P, step); return lines(name, [q], R + h, w, mat)
def build(sn):
    c = {**D_, **M[sn]}; S = dict(c=c, fx=[], tr=[]); rng = np.random.default_rng(11); v = c['v']; h0 = min(k[1][2] for k in c['cam']); G.CAM[sn] = None
    main_material((0, 0, 0, 1), 1e7); w = bpy.data.worlds.new('W'); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear(); b1, b2 = nd(nt, 'ShaderNodeBackground'), nd(nt, 'ShaderNodeBackground'); b1.inputs[0].default_value = (.30, .42, .75, 1); nt.links.new(uniform(nt, 'amb', .3), b1.inputs[1]); b2.inputs[0].default_value = (.004, .008, .022, 1); lp = nd(nt, 'ShaderNodeLightPath'); ms = nd(nt, 'ShaderNodeMixShader'); nt.links.new(lp.outputs['Is Camera Ray'], ms.inputs[0]); nt.links.new(b1.outputs[0], ms.inputs[1]); nt.links.new(b2.outputs[0], ms.inputs[2]); o = nd(nt, 'ShaderNodeOutputWorld'); nt.links.new(ms.outputs[0], o.inputs[0])
    m = mat4map(c); J = LN()
    if v in 'UP': bb = (UB if v == 'U' else IB); bb = (bb[0] - 3, bb[2] + 3, bb[1] - 3, bb[3] + 3); patch('world', (-180, 180, -90, 90), 1080, 540, m, sink=[bb]); patch('near', bb, 900, 520, m, .006)
    else: patch('world', (-180, 180, -90, 90), 1440, 720, m)
    hm = np.mean([k[1][2] for k in c['cam']]); lw = .0011 * hm + .012; lines('bo', J['world'], R + .10, lw * .75, emit_mat('mo', (.80, .88, 1., 1), 'bord', .55))
    if v == 'U': lines('st', J['states'], R + .11, lw * .8, emit_mat('ms', (.92, .95, 1., 1), 'states', .5)); lines('us', J['coast_us'], R + .13, lw * 1.1, emit_mat('mu', (1, .74, .28, 1), 'out', 1.1)); c.get('front') and lines('fr', J['fronts'], R + .16, lw * 1.9, emit_mat('mf', (1, .20, .10, 1), 'front', 2.0))
    if v == 'P': lines('ip', J['idn'], R + .12, lw * .8, emit_mat('mi', (1, .78, .36, 1), 'out', .9)); sn == 'p25' and lines('tb', J['toba'], R + .2, .07, emit_mat('mt', (.3, .95, 1, 1), 'toba', 2.2))
    for i, (P, t0, col, kd) in enumerate(c.get('river', [])): drape(f'rv{i}', P, lw * 2.4 if v == 'P' else lw * 3.6, emit_mat(f'rv{i}', col, f'rv{i}', 1.5)); kd == 'grow' and S['fx'].append(('grow', bpy.data.objects[-1] if 0 else None))
    if 'only' in c: S['pl'] = [(dots(f'pl{i}', [p], 2.3, emit_mat(f'pl{i}', (1, .80, .40, 1), f'pl{i}', 3.0), .7), p) for i, p in enumerate([(20, 13), (46, 23), (-3, -21)])]
    if 'isl' in c: P = J['isl']; k = rng.permutation(len(P)); n = 14; S['isl'] = [dots(f'is{i}', [P[j] for j in k[i::n]], .13, emit_mat(f'is{i}', (1, .72, .25, 1), f'is{i}', 2.6), .3) for i in range(n)]
    if 'red' in c: dots('red', c['red'], .30, emit_mat('red', (1, .15, .08, 1), 'redk', 2.4), .4)
    if 'cap' in c: S['cap'] = [(dots(f'cp{i}', [p], 1.15, emit_mat(f'cp{i}', (1, .95, .75, 1), f'cp{i}', 2.6), .8), 2.6 + i * .115) for i, p in enumerate(CITY[:33])]
    S['ring'] = []
    for i, (p, t0, du, amax, col) in enumerate(c.get('rings', [])):
        me = bpy.data.meshes.new('ring'); k = 161; me.from_pydata([(0, 0, 0)] * (2 * k), [], [(j, j + 1, k + j + 1, k + j) for j in range(k - 1)]); me.materials.append(emit_mat(f'rg{i}', col, f'rg{i}', 1.7)); o = inst(me); o.visible_shadow = o.visible_diffuse = False; S['ring'].append((o, me, frame_at(*p), t0, du, amax, f'rg{i}'))
    ball = MB(); ball.blob(0, 0, 0, .5, lin('#ffd98a', 0), sub=2); bm = ball.mesh('ball'); bm.materials.clear(); bm.materials.append(emit_mat('ball', (1, .80, .38, 1), None, 2.6)); tm = emit_mat('trl', (1, .62, .20, 1), None, 1.1); FL = c.get('flow', [])
    for i in range(c.get('fk', 0)): a, b = FL[i % len(FL)]; j = lambda p, s=.9: (p[0] + rng.uniform(-s, s), p[1] + rng.uniform(-s * .5, s * .5)); a, b = j(a), j(b); d = math.acos(np.clip(sph(*a, 1.) @ sph(*b, 1.), -1, 1)); S['tr'].append(Trail(gc(a, b, 1.2 + 12 * d), .9 + i * c.get('fd', 7.2) / c['fk'], rng.uniform(2.6, 3.4), .0042 * hm, tm, bm, .0068 * hm))
    if c.get('net'):
        pm, mp = plane_mesh(), emit_mat('t2', (1, .62, .18, 1), None, 1.3)
        for i in range(c['net']): a, b = rng.choice(len(CITY), 2, replace=False); a, b = CITY[a], CITY[b]; d = math.acos(np.clip(sph(*a, 1.) @ sph(*b, 1.), -1, 1)); S['tr'].append(Trail(gc(a, b, 5 + 13 * d), .6 + i * .2, rng.uniform(3, 4.4), .5, mp, pm, 2.0))
    atmosphere(S); st = MB(); d = rng.normal(size=(900, 3)); d /= np.linalg.norm(d, axis=1, keepdims=True); [st.blob(*(p * 3000), rng.uniform(1.1, 2.6), shade(lin('#dfe8ff', 0), rng.uniform(.15, .55)), sub=0) for p in d]; so = st.obj('stars'); so.visible_diffuse = so.visible_glossy = False
    cm = [cloud(rng, 1.9, 2).mesh(f'c{i}') for i in range(5)]; S['cl'] = []; F0 = np.array([sph(*k[1][:2], 1.) for k in c['cam']]); sc = float(np.clip(hm / 150, .22, .9))
    for i in range(230): p = rng.normal(size=3); p /= np.linalg.norm(p); la, lo = math.degrees(math.asin(p[2])), math.degrees(math.atan2(p[1], p[0])); abs(la) < 72 and (F0 @ p).max() < math.cos(.16 + .0021 * hm) and S['cl'].append((inst(cm[i % 5]), lo, la, rng.uniform(.5, 1.1) * sc, rng.random() * 6))
    S['sun'] = sun(0, 0, 3.6, (1, .95, .86), 1.0); S['cam'] = camera(32, .01, 9000); return S
_cs = {}
def cam_at(sn, u):
    if sn not in _cs: _cs[sn] = Spl([(a, (*b[:2], math.log(b[2]), *b[3:])) for a, b in M[sn]['cam']]) if len(M[sn]['cam']) > 2 else Spl([(0, (*M[sn]['cam'][0][1][:2], math.log(M[sn]['cam'][0][1][2]), *M[sn]['cam'][0][1][3:])), (.5, tuple(np.mean([(*k[1][:2], math.log(k[1][2]), *k[1][3:]) for k in M[sn]['cam']], 0))), (1, (*M[sn]['cam'][1][1][:2], math.log(M[sn]['cam'][1][1][2]), *M[sn]['cam'][1][1][3:]))])
    ck, lib.Spl.CK = lib.Spl.CK, 1.0; lo, la, h, ti, hd = _cs[sn](u); lib.Spl.CK = ck; h = math.exp(h); P, e, n = frame_at(lo, la); fw = n * math.cos(math.radians(hd)) + e * math.sin(math.radians(hd)); ti = math.radians(ti); return P * R + (P * math.cos(ti) - fw * math.sin(ti)) * h, P * R, fw * math.cos(ti) + P * math.sin(ti), h
import lib
def update(S, sn, t, D=9.):
    c = S['c']; pos, tgt, up, h = cam_at(sn, float(np.clip(t / D, 0, 1))); look(S['cam'], pos, tgt, up=up)
    if 'l0' not in S: a = cam_at(sn, .5)[1]; S['l0'] = math.degrees(math.atan2(a[1], a[0]))
    d = sph(S['l0'] + c['sun'][0], c['sun'][1], 1.0); S['sun'].rotation_quaternion = Vector(-d).to_track_quat('-Z', 'Y'); S['atm_sun'].default_value = tuple(d); setu('amb', c['amb']); setu('night', c['night'] * (float(np.clip(h / 70, .25, 1)) if c['v'] in 'UP' and c['night'] < .85 else 1)); setu('atm', float(np.clip((h - 9) / 25, 0, 1))); S['atm'].hide_render = h < 9.5
    setu('bord', c.get('bord', .10)); setu('states', .85); setu('out', .85); setu('front', .75 + .25 * math.sin(t * 4)); setu('toba', float(smooth(t, 3.4, 5.4)) * (.75 + .25 * math.sin(t * 3)))
    for k, (a, b, q) in c.get('reg', {}).items(): setu('r_' + k, q * float(smooth(t, a, b)))
    if c.get('trace'): a, b = c['trace']; setu('out', .85 + 1.6 * float(smooth(t, a, a + 1)) * (1 - float(smooth(t, b, b + 1))))
    if 'pol' in c: a, b, q = c['pol']; setu('pol', q * float(smooth(t, a, b)))
    if 'uni' in c: _, _, t0, du = c['uni']; w = -.3 + 3.6 * float(np.clip((t - t0) / du, 0, 1)); w = (2.0 if t0 < -5 else w); setu('uni', w); setu('ufr', 0. if t0 < -5 else 1.); setu('bord', c.get('bord', .12) * (1 - float(smooth(t, t0 + .2 * du, t0 + 1.0 * du))) + .02)
    if 'black' in c:
        _, _, t0, du, am = c['black']; u = float(np.clip((t - t0) / du, 0, 1)); st = np.floor(u * 9) / 9 + (1 / 9) * float(smooth((u * 9) % 1, 0, .35)); setu('bw', -.2 + (am + .55) * min(st, 1.)) if not c.get('smooth_black') else setu('bw', .25 + am * float(smooth(u, 0, 1)))
    if 'only' in c:
        a, b = c['only']; setu('only', float(smooth(t, a, b)))
        for i, (o, p) in enumerate(S['pl']): k = float(smooth(t, 1.6 + .5 * i, 2.1 + .5 * i)); k *= (.8 + .2 * math.sin(t * 3 + i)) if i != 2 else (.35 + .65 * (math.sin(t * 7) > 0) if t > 4.2 else .9); setu(f'pl{i}', k)
    for i, (P, t0, col, kd) in enumerate(c.get('river', [])): k = 1. if kd == 'on' else 1 - .92 * float(smooth(t, 1.2, 4.2)) if kd == 'dry' else 1 - .8 * float(smooth(t, 1.5, 5)) if kd == 'fade' else float(smooth(t, t0, t0 + 1.6)); setu(f'rv{i}', k)
    if 'isl' in S: a, b = c['isl']; n = len(S['isl']); [setu(f'is{i}', 1. if i % 7 == 0 else (1 - float(smooth(t, a + (b - a) * i / n, a + (b - a) * i / n + .5)))) for i in range(n)]
    if 'red' in c: setu('redk', float(smooth(t, 1.0, 1.4)) * (.55 + .45 * math.sin(t * 6)))
    for i, (o, t0) in enumerate(S.get('cap', [])): setu(f'cp{i}', float(smooth(t, t0, t0 + .25)))
    for o, me, (P, e, n), t0, du, am, u in S['ring']:
        x = (t - t0) / du; o.hide_render = not 0 < x < 1
        if 0 < x < 1: me.vertices.foreach_set('co', circle(P, e, n, am * x, (.0035 + .02 * am) * (.35 + x)).astype(np.float32).ravel()); me.update(); setu(u, (1 - x) ** .8)
    for o, lo_, la, s, r in S['cl']:
        l2 = lo_ + .2 * t; p, e, n = frame_at(l2, la); a = math.cos(r) * .3; u_, v_ = e * math.cos(a) + n * math.sin(a), n * math.cos(a) - e * math.sin(a); Q = np.eye(4); Q[:3, 0], Q[:3, 1], Q[:3, 2], Q[:3, 3] = u_ * s, v_ * s, p * s * .7, p * (R + 2.0); o.matrix_world = mat4(Q)
    for x in S['tr']: x.update(t)
