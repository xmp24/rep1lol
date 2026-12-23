# s7map.py - globe shots of USA, 1,000 years (long), on top of s4map
import s4map as B; from s4map import *
X7 = json.load(open(TX + 's7_geo.json')); CEN = X7['cen']; NEB = tuple(CEN['Nebraska']); W_, GO, BL, RD = (1, .97, .9, 1), (1, .72, .24, 1), (.12, .55, 1, 1), (1, .20, .10, 1)
OFF = ['Hawaii', 'Arizona', 'Nevada', 'Texas', 'California', 'Florida', 'New Mexico', 'Utah', 'Vermont', 'Oregon', 'Washington', 'Louisiana', 'Maine', 'New Hampshire', 'Idaho', 'Montana', 'Colorado', 'Georgia', 'South Carolina', 'Michigan', 'New York', 'Wyoming', 'Alabama', 'Mississippi', 'Massachusetts', 'Rhode Island', 'Connecticut', 'New Jersey', 'North Carolina', 'Delaware', 'Maryland', 'Virginia', 'North Dakota', 'South Dakota', 'Tennessee', 'Arkansas', 'Oklahoma', 'Minnesota', 'Wisconsin', 'West Virginia', 'Kentucky', 'Pennsylvania', 'Indiana', 'Illinois', 'Ohio', 'Missouri', 'Iowa', 'Kansas', 'Nebraska']; OFF = [k for k in OFF if k in CEN]; assert len(OFF) == 48, set(CEN) - set(OFF)
C = lambda *k: [(i / (len(k) - 1), q) for i, q in enumerate(k)]
G7 = dict(v='U', night=.5, sun=(30, 24)); FR = ('lakes', 'coast', 'plains', 'southwest', 'pacific'); ALL5 = lambda q, a=-9: {k: (a, a + 1, q) for k in FR + ('northeast',)}
# dt: groups of dots [points, first off/on, last, radius, colour, 'on'|'off']   ln: [lines key, t0, t1, width, colour, k(0..1 at end)]   st: state lights  mode, times
M7 = {
 'h02': dict(cam=C((-96, 38, 70, 26, 0), (-97, 38.4, 60, 28, 0)), reg=dict(usa=(0, .5, .40)), trace=(.1, .6)),
 'h09': dict(cam=C((-97, 38, 74, 24, 0), (-97, 38.4, 62, 27, 0)), reg=dict(usa=(-9, -8, .10)), st=('hunt',), night=.22, sun=(150, 8), amb=.36),
 'h12': dict(cam=C((-97, 38, 60, 27, 0), (-96, 36, 120, 17, 0)), reg=dict(usa=(-9, -8, .30)), night=1.2, sun=(120, 10), amb=.32),
 'q005': dict(cam=C((-94.6, 38.8, 26, 34, 0), (-96, 38, 56, 28, 0), (-97, 38, 74, 24, 0)), reg=ALL5(.52), front=True),
 'q012': dict(cam=C((-88, 42, 54, 30, 0), (-96, 38.5, 60, 28, 0), (-102, 37.5, 62, 27, 0)), reg=dict(northeast=(-9, -8, .18), lakes=(3.0, 3.6, .72), plains=(4.6, 5.2, .72), coast=(6.1, 6.7, .72), pacific=(7.7, 8.3, .72), southwest=(9.5, 10.1, .8)), front=True),
 'q020': dict(cam=C((-83, 31, 32, 33, 0), (-81.8, 28.2, 21, 37, -4)), reg=dict(usa=(-9, -8, .10), flood=(-1, 1.6, .85))),
 'q026': dict(cam=C((-88, 42, 50, 31, 0), (-93, 39.6, 48, 31, 0), (-95.5, 39, 50, 31, 0)), reg=dict(lakes=(-9, -8, .35), plains=(-9, -8, .35)), front=True, rings=[((-86.8, 43.5), 3.5 + .5 * i, 2.4, .10, BL) for i in range(4)] + [((-98, 38.6), 5.7 + .5 * i, 2.4, .10, GO) for i in range(4)], fr2=True),
 'q030': dict(cam=C((-99, 41, 60, 28, 0), (-101, 38.4, 36, 33, 0), (-101, 37.4, 32, 34, 0)), reg=dict(plains=(-9, -8, .16)), dt=[[X7['oga'], 2.6, 6.0, .135, BL, 'on', (9.4, 13.0, .86)]], ln=[('ogl', 5.8, 6.8, .10, BL)]),
 'q037': dict(cam=C((-100, 40, 60, 28, 0), (-110.6, 44.5, 22, 37, 0)), reg=dict(usa=(-9, -8, .12)), rings=[((-110.6, 44.5), 1.5 + .45 * i, 2.2, .05, RD) for i in range(5)]),
 'q046': dict(cam=C((-110, 48, 90, 22, 0), (-140, 60, 60, 28, 0), (-152, 63.5, 42, 31, 0)), reg=dict(usa=(-9, -8, .12)), ln=[('ala', 2.8, 4.2, .16, GO)], dt=[[X7['alp'], 4.2, 7.4, .30, GO, 'on', None]], night=.8, sun=(50, 16)),
 'q048': dict(cam=C((-90, 38, 66, 27, 0), (-97, 38.5, 62, 27, 0)), reg=dict(usa=(-9, -8, .08)), st=('off', 48, 36, .8, 6.0), night=.22, sun=(150, 8), amb=.36),
 'q054': dict(cam=C((-93, 38, 72, 25, 0), (-96, 38.6, 62, 27, 0), (-99, 41, 44, 31, 0)), reg=dict(usa=(-9, -8, .06)), st=('keys', [(0, 26), (1.6, 20), (3.2, 20), (5.2, 7), (5.8, 7), (7.9, 1)]), night=.22, sun=(150, 8), amb=.36),
 'q055': dict(cam=C((-99, 41, 44, 31, 0), (-99.7, 41.4, 24, 36, 0)), reg=dict(usa=(-9, -8, .05)), st=('keys', [(0, 1), (9, 1)]), ln=[('neb', 2.5, 3.2, .17, GO)], rings=[(NEB, 2.7 + .5 * i, 2.6, .10, GO) for i in range(4)], night=.22, sun=(150, 8), amb=.36),
 'q063': dict(cam=C((-92, 37.5, 76, 24, 0), (-98, 38.5, 66, 26, 0)), reg=dict(usa=(-9, -8, .16)), ln=[('v45', .5, 2.8, .12, W_), ('out', -9, -8, .13, GO)], sts=0.),
 'q073': dict(cam=C((-97, 38.5, 70, 25, 0), (-92, 39, 60, 27, 0), (-82.9, 40.1, 20, 37, 0)), reg=dict(usa=(-9, -8, .16)), ln=[('v45', -9, -8, .12, W_, (.6, 1.4)), ('v61', 1.2, 2.6, .12, W_), ('out', -9, -8, .13, GO)], rings=[((-82.9, 40.1), 5.6 + .4 * i, 1.8, .03, GO) for i in range(4)], sts=0.),
 'q075': dict(cam=C((-140, 38, 70, 26, 0), (-122, 38, 48, 31, 0)), reg=dict(usa=(-9, -8, .10)), ln=[('v61', -9, -8, .10, W_)], flow=[((-150, 32), (-121, 38)), ((-152, 36), (-122, 41)), ((-148, 28), (-118, 35)), ((-154, 40), (-123, 45))], fk=30, fd=2.6, sts=0., night=.8),
 'q077': dict(cam=C((-120, 37.5, 44, 32, 0), (-104, 38.5, 72, 25, 0)), reg=dict(usa=(-9, -8, .10)), ln=[('v61', -9, -8, .10, W_)], dt=[[sorted(X7['pts'], key=lambda p: p[0])[:560], .5, 3.4, .62, BL, 'on', None]], sts=0., night=.8),
 'q086': dict(cam=C((-84, 38, 64, 27, 0), (-97, 38.5, 78, 23, 0), (-97, 38.5, 66, 26, 0)), reg=dict(usa=(2.4, 5.0, .34)), ln=[('v61', -9, -8, .09, W_), ('out', 1.6, 4.4, .24, GO)], pls=[[X7['p61'], 9.4, 12.2, .55, GO]], sts=0.),
 'q096': dict(cam=C((-70, 46, 50, 30, 0), (-100, 49, 46, 31, 0), (-118, 49, 26, 35, 0)), reg=dict(usa=(-9, -8, .10)), ln=[('l49', .8, 3.4, .22, (.95, 1, .55, 1))], sts=0.),
 'q091': dict(cam=C((-78, 39, 66, 27, 0), (-97, 38.5, 74, 24, 0), (-116, 39, 62, 27, 0)), reg=dict(usa=(-9, -8, .30)), ln=[('out', -9, -8, .20, GO)], pls=[[X7['p61'], 3.8, 6.6, .55, GO]], flow=[(a, (-119, 38)) for a in (CHI, KANSAS, ATL, NYC, DEN, POR, NOLA)], fk=26, fd=2.6, fs=10.0, night=1.0, sun=(70, 14), sts=0.),
 'q110': dict(cam=C((-97, 38.5, 74, 24, 0), (-95.4, 38.9, 26, 34, 0), (-94.62, 38.85, 12, 39, 0)), reg=dict(usa=(-9, -8, .16)), rings=[((-94.62, 38.85), 2.6 + .5 * i, 2.2, .022, GO) for i in range(5)], sts=.35),
 'q121': dict(cam=C((-97, 38.4, 60, 27, 0), (-97, 38, 72, 24, 0)), reg=dict(usa=(-9, -8, .10)), st=('hunt', ), night=.22, sun=(150, 8), amb=.36),
}
for k, c in M7.items(): B.M[k] = {**G7, **c}
json.dump({k: v['cam'] for k, v in B.M.items()}, open(os.path.join(HERE, 'cams4.json'), 'w')) if __name__ == '__main__' else None
X7['l49'] = [[[-123.0 + .35 * i, 49.0] for i in range(80)]]; LK = lambda k: X7[k] if k in ('v45', 'v61', 'l49') else [X7[k]]
def on7(t, a, b): return float(smooth(t, a, b))
def build(sn):
    c = B.M[sn]; S = B.build(sn); S['f7'] = []; hm = float(np.mean([k[1][2] for k in c['cam']])); f = S['f7']
    if 'fs' in c: [setattr(q, 't0', q.t0 + c['fs'] - .9) for q in S['tr']]
    for i, (k, a, b, w, col, *z) in enumerate(c.get('ln', [])): u = f'l7{i}'; lines(u, LK(k), R + .15 + .01 * i, w * hm / 60 + .01, emit_mat(u, col, u, 1.9)); f.append(lambda t, u=u, a=a, b=b, z=z: setu(u, on7(t, a, b) * (1 - on7(t, *z[0]) if z else 1)))
    for i, (P, a, b, r, col, md, dry) in enumerate(c.get('dt', [])):
        n = 26; I = np.linspace(0, len(P), n + 1).astype(int); q = P if 'oga' in str(i) else P; o = np.random.default_rng(3).permutation(len(P)) if dry else None
        for j in range(n): u = f'd7{i}_{j}'; dots(u, [q[k] for k in (range(I[j], I[j + 1]) if o is None else o[I[j]:I[j + 1]])], r, emit_mat(u, col, u, 1.7), .16); a_ = a + (b - a) * j / n; g = (dry[0] + (dry[1] - dry[0]) * j / n) if dry and j / n < dry[2] else 99; f.append(lambda t, u=u, a_=a_, g=g: setu(u, .8 * on7(t, a_, a_ + .5) * (1 - on7(t, g, g + .5))))
    for i, (P, a, b, r, col) in enumerate(c.get('pls', [])):
        n = 15; I = np.linspace(0, len(P), n + 1).astype(int)
        for j in range(n): u = f'p7{i}_{j}'; dots(u, P[I[j]:I[j + 1]], r, emit_mat(u, col, u, 2.6), .4); a_ = a + (b - a) * j / n; f.append(lambda t, u=u, a_=a_: setu(u, on7(t, a_, a_ + .35)))
    if 'st' in c:
        m, *z = c['st']; r = .95 * hm / 66
        for i, k in enumerate(OFF):
            u = f's7{i}'; dots(u, [CEN[k]], r, emit_mat(u, GO, u, 2.6), .4); lf = len(OFF) - i   # lf = lights left when this one is still on
            if m == 'off': n0, n1, a, b = z; g = -9 if lf > n0 else a + (b - a) * (n0 - lf) / max(1, n0 - n1) if lf > n1 else 99
            elif m == 'keys': K = z[0]; g = next((a + (b - a) * (x - lf + 1) / (x - y) for (a, x), (b, y) in zip(K, K[1:]) if y < lf <= x), -9 if lf > K[0][1] else 99)
            else: g = None
            if g is None: f.append(lambda t, u=u, i=i: setu(u, .22 + 1.0 * math.exp(-(((i * 29) % 48 / 48 * 1.0 - (t * .9) % 1.0) * 22) ** 2)))
            else: f.append(lambda t, u=u, g=g: setu(u, 1. - .97 * on7(t, g, g + .35) + (1.0 * math.exp(-((t - g) * 9) ** 2) if 0 < g < 90 else 0)))
    return S
def update(S, sn, t, D=9.):
    c = S['c']; B.update(S, sn, t, D); 'sts' in c and setu('states', c['sts']); [q(t) for q in S['f7']]
    if c.get('fr2'): setu('front', .8 + .9 * abs(math.sin(t * 5)) * on7(t, 5.4, 6.4))
