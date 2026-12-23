# k30.py - shared kit of the 3D shots after 8:00: cameras A/B, terrain, walking animals, flags, sea, interiors
from sc_ch import *
import sc_ch as C, sc_new as N, sc_paris as PZ, sc_port as PT, lib
REG = {}
def scene(f): REG[f.__name__] = f; return f
def K(S, V, a, b=None):
    """a, b = (lens, [3 positions], [3 targets]); nominal shot length 10 s"""
    l, P, Q = b if V == 'b' and b else a; ts = (-.5, 4.6, 10.2) if len(P) == 3 else (-.5, 10.2); P = P if len(P) == 3 else [P[0], tuple((np.array(P[0]) + P[1]) / 2), P[1]]; Q = Q if len(Q) == 3 else [Q[0], tuple((np.array(Q[0]) + Q[1]) / 2), Q[1]] if len(Q) == 2 else [Q[0]] * 3; ts = (-.5, 4.6, 10.2)
    cam(S, l, list(zip(ts, P)), list(zip(ts, Q)))
SUNNY = dict(hz=(.78, .86, .94, 1)); GOLD = dict(hz=(1., .80, .56, 1), top=(.24, .44, .76, 1), light=(.78, .76, .92, 1), sn=(-62, 17, 4.2, (1, .78, .50))); GREY = dict(hz=(.74, .78, .83, 1), top=(.46, .55, .66, 1), light=(.74, .80, .92, 1), sn=(200, 48, 1.9, (.96, .97, 1))); NIGHT = dict(hz=(.10, .13, .27, 1), top=(.012, .02, .075, 1), light=(.22, .32, .75, 1), sn=(130, 40, .75, (.62, .74, 1)), n=8)
def sky(rng, S, o, **k): clouds_sky(rng, S, {**o, **k})
def stars(rng, n=500, lo=.04, R=6000, k=(4, 9)):
    st = MB(); [st.blob(*(np.array((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))) * R), rng.uniform(*k), lin('#dfe8ff', 0), sub=0) for a, e in zip(rng.uniform(0, 6.28, n), rng.uniform(lo, 1.45, n))]; o = st.obj('stars'); o.visible_shadow = False; return o
def sea(S, hz, z=0., deep=(.02, .20, .28, 1), sh=(.05, .38, .44, 1), y0=-5000, y1=5000, x0=-5000, x1=5000, sc=.10, dist=1900):
    water_material(hz, dist, deep, sh, sc, .35, 80); s = MB(); s.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), WHITE); me = s.mesh('sea'); me.materials.clear(); me.materials.append(MAT['w']); inst(me); on(S, lambda t: setu('wt', t * .32))
def terrain(x0, x1, y0, y1, nx, ny, hf, cf, name='terrain'):
    """faceted height field; hf(X, Y) -> Z ; cf(x, y, z, slope) -> colour"""
    X, Y = np.meshgrid(np.linspace(x0, x1, nx), np.linspace(y0, y1, ny)); Z = hf(X, Y); m = MB(); v = np.stack([X, Y, Z], 2).reshape(-1, 3); f, c = [], []
    for j in range(ny - 1):
        for i in range(nx - 1):
            a, b, d, e = j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i
            for q in ((a, b, d), (a, d, e)): p = v[list(q)]; n = np.cross(p[1] - p[0], p[2] - p[0]); q_ = p.mean(0); f.append(q); c.append(cf(q_[0], q_[1], q_[2], 1 - n[2] / (np.linalg.norm(n) + 1e-9)))
    m.add(v, f, c); m.obj(name); return hf
def bumps(rng, n, sc):
    q = [(rng.uniform(-1, 1) / s, rng.uniform(-1, 1) / s, rng.random() * 6.28, s) for s in np.linspace(sc, sc / 4, n)]; k = sum(s for *_, s in q); return lambda X, Y: sum(s * np.sin(a * X * 2.2 + b * Y * 2.2 + p) for a, b, p, s in q) / k
def jit(rng, h, a=.88, b=1.12): c = lin(h) if isinstance(h, str) else h; return lambda *_: shade(c, rng.uniform(a, b))
NF = dict(eu=[('#1f4e8c', 3), ('#f4efe0', 1), ('#d9a62e', 1)], af=[('#e9802b', 1), ('#3a2a5a', 3), ('#e9802b', 1)], asia=[('#7a2f8a', 2), ('#f2c23c', 2), ('#7a2f8a', 1)], sam=[('#1f8a8c', 2), ('#f4efe0', 1), ('#c8452f', 2)], nam=[('#c8452f', 1), ('#26374f', 3), ('#f4efe0', 1)], au=[('#e0a030', 2), ('#2a6b57', 3)], cen=[('#26374f', 1), ('#4aa3c8', 3), ('#e8b23a', 1)], nor=[('#26374f', 2), ('#8fd0e0', 1), ('#f4efe0', 2)])   # invented flags
def nflag(k): return [lin(c) for c, n in NF[k] for _ in range(n)] if k != 'in' else tiranga()
def flagpole(m, x, y, z, h): m.cyl(x, y, z, .09, h, lin('#e6e4dc'), 7); m.blob(x, y, z + h + .1, .16, lin('#e8b23a', .5), sub=1)
def flags(S, L):
    """L: (x, y, z of the pole foot, pole height, flag width, yaw, key)"""
    m = MB(); [flagpole(m, x, y, z, h) for x, y, z, h, w, yaw, k in L]; m.obj('poles'); S.setdefault('anim', []).append(Flags('fl', [(x, y, z + h - w * .66 - .1, w, w * .66, yaw, nflag(k)) for x, y, z, h, w, yaw, k in L], 48))
def grass_(rng, m, pts, h=(.2, .5), col=('#6f9b3e', '#83ad48', '#5c8a36', '#94b657')):
    c = [lin(q) for q in col]
    for x, y, z in pts:
        k = rng.uniform(*h); a = rng.random() * 6.28; g = shade(c[rng.integers(len(c))], rng.uniform(.85, 1.15))
        for j in range(3): b = a + j * 2.1; dx, dy = math.cos(b), math.sin(b); m.add([(x - dy * k * .09, y + dx * k * .09, z), (x + dy * k * .09, y - dx * k * .09, z), (x + dx * k * .35, y + dy * k * .35, z + k)], [(0, 1, 2), (2, 1, 0)], g)
def beast(kind, ph, rng_seed=3):
    """a walking animal at phase ph (0..2pi); nose +y, feet on z=0"""
    m = MB(); r = np.random.default_rng(rng_seed); s = math.sin; Y = lambda z0: np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, -1, 0, z0], [0, 0, 0, 1]], float)
    def leg(x, y, H, r0, r1, off, c, foot, amp=.34):
        a = amp * s(ph + off); k = .55 * amp / .34 * max(0, s(ph + off + 2.0)); kn = np.array((x, y + s(a) * H * .5, H - math.cos(a) * H * .5)); b = a - k; ft = kn + (0, s(b) * H * .5, -math.cos(b) * H * .5); ft[2] = max(ft[2], .0); m.tube((x, y, H * 1.06), kn, r0, c, 7); m.tube(kn, ft + (0, 0, .02), r1, c, 7); m.cyl(ft[0], ft[1], ft[2], r1 * 1.25, H * .06 + .02, foot, 7)
    if kind == 'elephant':
        c, d = lin('#8a8784'), lin('#6e6b69'); m.loft([(-1.55, .35, .45, 0, -.1), (-1.3, .85, .95), (-.4, 1.02, 1.10, 0, .05), (.6, .95, 1.02, 0, .08), (1.25, .62, .75, 0, .12)], c, 10, Y(2.15)); [leg(sx * .55, sy, 1.75, .30, .24, o, c, d, .22) for sx, sy, o in ((-1, 1.0, 0), (1, 1.0, PI), (-1, -1.05, PI * .5), (1, -1.05, PI * 1.5))]
        m.blob(0, 1.75, 2.62, .66, c, r, 1.15, .05, 2); b = .10 * s(ph); P = [(0, 2.25, 2.45), (0, 2.55, 1.9), (b, 2.62, 1.3), (b * 1.6, 2.55, .75), (b * 2, 2.72, .42)]; [m.tube(p, q, .25 - .045 * i, c, 7) for i, (p, q) in enumerate(zip(P, P[1:]))]; [m.tube((q * .30, 2.2, 2.2), (q * .42, 2.85, 1.95), .07, lin('#efe7d2'), 6) or m.tube((q * .42, 2.85, 1.95), (q * .40, 3.15, 2.12), .045, lin('#efe7d2'), 6) for q in (-1, 1)]
        for q in (-1, 1): e = .22 + .14 * s(ph * 2 + 1); m.add([(q * .5, 1.75, 3.15), (q * (.75 + e * 2), 1.25, 3.2), (q * (.8 + e * 2.2), 1.05, 2.5), (q * .6, 1.4, 1.95), (q * .52, 1.7, 2.3)], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], shade(c, .92)); m.blob(q * .5, 2.12, 2.75, .05, DARK, sub=0)
        m.tube((0, -1.5, 2.3), (.06 * s(ph), -1.75, 1.2), .05, d, 5)
    elif kind == 'bison':
        c, d, k = lin('#6b4426'), lin('#3a2415'), lin('#8a5c34'); m.loft([(-1.25, .18, .25, 0, -.05), (-1.05, .46, .50), (-.3, .52, .60, 0, -.03), (.45, .60, .86, 0, -.18), (.95, .48, .70, 0, -.12), (1.2, .3, .4)], c, 10, Y(1.22)); m.loft([(.25, .62, .84, 0, -.17), (.75, .60, .86, 0, -.16), (1.15, .40, .55, 0, -.02)], d, 10, Y(1.24)); [leg(sx * .28, sy, 1.0, .13, .075, o, d, DARK) for sx, sy, o in ((-1, .75, 0), (1, .75, PI), (-1, -.85, PI * .5), (1, -.85, PI * 1.5))]
        z = 1.05 + .03 * s(ph * 2); m.blob(0, 1.5, z, .36, d, r, 1.15, .06, 1); m.box(0, 1.78, z - .30, .3, .34, .3, d, top=.8, bottom=True); m.blob(0, 1.42, z - .42, .16, d, r); [m.tube((q * .28, 1.42, z + .2), (q * .46, 1.45, z + .34), .05, lin('#d9cdb0'), 5) or m.tube((q * .46, 1.45, z + .34), (q * .42, 1.48, z + .55), .03, lin('#d9cdb0'), 5) for q in (-1, 1)]; m.tube((0, -1.2, 1.4), (.05 * s(ph), -1.4, .75), .03, d, 5)
    elif kind == 'goat':
        c = [lin('#ece5d6'), lin('#8a6a4a'), lin('#c9b79a'), lin('#4a4038')][rng_seed % 4]; d = shade(c, .7); m.loft([(-.48, .08, .1), (-.4, .16, .2), (.1, .17, .22), (.42, .13, .17)], c, 8, Y(.66)); [leg(sx * .10, sy, .52, .04, .026, o, c, DARK) for sx, sy, o in ((-1, .3, 0), (1, .3, PI), (-1, -.34, PI), (1, -.34, 0))]
        m.tube((0, .36, .72), (0, .56, 1.0), .07, c, 6); m.blob(0, .62, 1.02, .085, c, sub=1); m.tube((0, .62, 1.0), (0, .78, .93), .05, c, 6); m.tube((0, .72, .9), (0, .72, .78), .02, d, 4); [m.tube((q * .04, .58, 1.08), (q * .09, .46, 1.24), .016, lin('#5a4a3a'), 4) or m.tube((q * .07, .6, 1.04), (q * .17, .57, 1.0), .02, d, 4) for q in (-1, 1)]; m.tube((0, -.46, .74), (0, -.56, .84), .025, d, 4)
    elif kind == 'deer':
        c, w, d = lin('#a86f3f'), lin('#ead9bf'), lin('#5b3a22'); m.loft([(-.55, .10, .12), (-.45, .20, .24), (0, .19, .25), (.42, .21, .27), (.58, .10, .16)], c, 8, Y(.98)); [leg(sx * .13, sy, .84, .05, .032, o, c, d) for sx, sy, o in ((-1, .42, 0), (1, .42, PI), (-1, -.42, PI), (1, -.42, 0))]; h = np.array((0, .86, 1.62)); m.tube((0, .5, 1.1), h, .085, c, 6); m.blob(*(h + (0, .04, 0)), .115, c, sub=1); m.tube(h + (0, .05, 0), h + (0, .27, -.06), .055, c, 5); [m.tube(h + (q * .05, 0, .09), h + (q * .24, -.08, .42), .016, w, 4) or m.tube(h + (q * .17, -.05, .28), h + (q * .30, .08, .42), .013, w, 4) or m.tube(h + (q * .24, -.08, .42), h + (q * .20, -.12, .62), .013, w, 4) or m.tube(h + (q * .07, 0, .05), h + (q * .2, -.03, .1), .025, c, 4) for q in (-1, 1)]
    return m
STR = dict(elephant=2.1, bison=1.5, goat=.72, deer=1.3)
def herd(S, kind, L, hf=None, n=40, seeds=1):
    """L: (x, y, yaw, speed, scale, seed). Walk cycle = n meshes, so 30/60 fps stay smooth. speed 0 = standing"""
    me = [[beast(kind, 2 * PI * i / n, sd).mesh(f'{kind}{sd}_{i}') for i in range(n)] for sd in range(seeds)]; st = STR[kind]; O = [(inst(me[0][0]), *q) for q in L]; ph0 = [(i * 7) % n for i in range(len(O))]
    if any(q[4] == 0 for q in O): idle = [beast(kind, .15, sd).mesh(f'{kind}_id{sd}') for sd in range(seeds)]
    def f(t):
        for i, (o, x, y, yaw, v, s, sd) in enumerate(O):
            d = v * t; X, Y_ = x - math.sin(yaw) * d, y + math.cos(yaw) * d; o.data = me[sd % seeds][int(ph0[i] + d / (st * s) * n) % n] if v else idle[sd % seeds]; o.matrix_world = mat4(T(X, Y_, float(hf(X, Y_)) if hf else 0., yaw + (0 if v else .05 * math.sin(t * .7 + i)), s))
    on(S, f); return O
def raise_hands(c, t0, t1, rng, p=.92):
    """crowd whose left arms go up between t0 and t1 (one after another)"""
    R = [(A, rng.random(len(A['x'])), rng.random(len(A['x'])) < p) for _, A in c.g]
    def f(t):
        for A, r, k in R: A['wave'] = k * smooth(t, t0 + r * (t1 - t0) * .7, t0 + r * (t1 - t0) * .7 + .5)
    return f
def white(S, name, pp, rng, kinds): return ppl(S, name, pp, rng, kinds, white=True)
def bat(m, x, y, z=0., rz=0., tilt=0.): M = T(x, y, z, rz); m.box(0, 0, 0, .11, .05, .6, WOOD2, M, bottom=True); m.cyl(0, 0, .6, .018, .3, DARK, 5, M)
def paper(m, x, y, z, w=.21, h=.3, rz=0, lines=6): M = T(x, y, z, rz); m.quad((-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0), lin('#faf7ec'), M); [m.quad((-w * .38, h * (.34 - i * .12), .001), (w * (.38 - .2 * (i % 3 == 2)), h * (.34 - i * .12), .001), (w * (.38 - .2 * (i % 3 == 2)), h * (.36 - i * .12), .001), (-w * .38, h * (.36 - i * .12), .001), lin('#4a4f5a'), M) for i in range(lines)]
def sign(m, txt, x, y, z, w, h, bg='#2f5d8c', fg='#ece8dd', size=None, rz=0, th=.08):
    M = T(x, y, z, rz); m.box(0, 0, 0, w, th, h, lin(bg, .6), M, bottom=True); s = size or h * .55; m.merge(text_mb(txt, s, lin(fg), FONT), M @ T(0, -th / 2 - .01, h / 2 - s * .36))
def rail_box(m, x0, y0, x1, y1, z, h=1.05, c=WHITE, n=None):
    L_ = math.hypot(x1 - x0, y1 - y0); n = n or max(2, int(L_ / 1.6)); [m.tube((x0, y0, z + q), (x1, y1, z + q), .03, c, 5) for q in (h, h * .55)]; [m.tube((x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, z), (x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, z + h), .03, c, 5) for i in range(n + 1)]
def hausrow(rng, L, lit=0., n=5, fl=(4, 6)):
    PZ.LIT = GLOW if lit else GD; k = [PZ.haus(rng, rng.uniform(14, 18), 13, lit or .3, int(rng.integers(*fl))).mesh(f'hr{i}') for i in range(n)]; [inst(k[(i * 3) % n], T(x, y, z, r)) for i, (x, y, z, r) in enumerate(L)]
def ferry(rng, L_=62, col='#1f5f8f'):
    """passenger ship, bow +y, waterline z=0"""
    m = MB(); a = L_ / 2; hb = lin(col, .6); wh = lin('#f3efe6'); m.add([(-7, -a, 7), (7, -a, 7), (7, a * .47, 7), (0, a, 8.4), (-7, a * .47, 7), (-5.4, -a + 1, -1), (5.4, -a + 1, -1), (5, a * .43, -1), (0, a * .85, -1), (-5, a * .43, -1)], [(0, 1, 2, 3, 4), (5, 6, 1, 0), (6, 7, 2, 1), (7, 8, 3, 2), (8, 9, 4, 3), (9, 5, 0, 4)], [WOOD2] + [hb] * 5); m.box(0, -a + 13, 7, 11, 20, 3.2, wh); m.box(0, -a + 12, 10.2, 9.5, 16, 3.0, wh); [m.box(q * 5.52, -a + 5 + i * 2.2, 8.2, .05, 1.2, 1.0, GD) for q in (-1, 1) for i in range(9)]; m.box(0, -a + 20.1, 11, 8.6, .06, 1.4, GD); m.cyl(0, -a + 10, 13.2, 1.5, 4.4, lin('#e8762a', .6), 12); m.cyl(0, -a + 10, 16, 1.54, .8, WHITE, 12); r = [(-7, -a + 24), (-7, a * .47), (-3.5, a * .735), (0, a), (3.5, a * .735), (7, a * .47), (7, -a + 24)]; [m.tube((*p, 8.1 + (.9 if p[1] > a * .7 else 0)), (*q, 8.1 + (.9 if q[1] > a * .7 else 0)), .05, WHITE, 4) for p, q in zip(r, r[1:])]; return m
