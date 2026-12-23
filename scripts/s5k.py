# s5k.py - helpers of the full "One Country" video
from s4k import *
import s30a, s30b, s30c, s30d, s30e, s30f, s4b, s4c, s4a, s4k as K4
def KK(S, V, **c): K(S, 'a', c.get(V) or c['a'])
def dress(S, nm, L, rng, kinds, top, bot=None, small=None, hair=None):
    """people with a fixed colour (characters)"""
    h = lib.HAIR[:]; hair and lib.HAIR.__setitem__(slice(None), [lin(hair)] * len(h)); k = lib.TOPS, lib.BOTT, lib.SARI; lib.TOPS, lib.SARI = [lin(top)] * 15, [lin(top)] * 10; lib.BOTT = [lin(bot)] * 7 if bot else lib.BOTT; c = pp(S, nm, L, rng, kinds, small=small); lib.TOPS, lib.BOTT, lib.SARI = k; lib.HAIR[:] = h; return c
GUARD, INES, ELI, PAINT = '#4f7f96', '#f2b81f', '#d9623a', lin('#f7f5ee')
SEED = lambda s: np.random.default_rng(sum(map(ord, s)))
TF = lambda t, s, c: text_mb(t, s, c, FONT, depth=0.)   # text lying on paper
def table(m, x, y, r=.45, h=.74, c=WHITE): m.cyl(x, y, 0, .05, h, DARK, 6); m.cyl(x, y, 0, .24, .03, DARK, 10); m.cyl(x, y, h, r, .04, c, 14)
def cup(m, x, y, z, c=WHITE, k=1.): m.cyl(x, y, z, .035 * k, .085 * k, c, 9, r2=.045 * k); m.cyl(x, y, z + .078 * k, .038 * k, .003, lin('#4a2a18'), 9)
def sit(S, rng, L):
    """L: (x, y, yaw, kind[, z])"""
    return [inst(static_person(q[3], 'sit', rng).mesh('st'), T(q[0], q[1], (q[4] if len(q) > 4 else .46), q[2])) for q in L]
def cars(rng, n=8): return [car(CARC[i], ['hatch', 'sedan', 'suv', 'van'][i % 4]).mesh(f'cr{i}') for i in range(n)]
def move(S, L):
    """L: (obj, x, y, yaw, speed, z)"""
    on(S, lambda t: [o.__setattr__('matrix_world', mat4(T(x - math.sin(r) * v * t, y + math.cos(r) * v * t, z, r))) for o, x, y, r, v, z in L])
def dog(c='#8a5a36'):
    m = MB(); k = lin(c); m.loft([(-.32, .07, .09), (-.25, .12, .14), (.18, .13, .16), (.3, .08, .1)], k, 8, np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, -1, 0, .46], [0, 0, 0, 1]], float)); [m.cyl(a, b, 0, .035, .4, k, 5) for a in (-.08, .08) for b in (-.22, .2)]; m.tube((0, .24, .5), (0, .38, .68), .07, k, 6); m.blob(0, .42, .72, .105, k, sub=1); m.box(0, .54, .64, .09, .16, .08, shade(k, .8), bottom=True); m.blob(0, .62, .70, .025, DARK, sub=0); [m.box(s * .08, .38, .76, .04, .06, .12, shade(k, .6), bottom=True) for s in (-1, 1)]; [m.blob(s * .05, .505, .75, .015, DARK, sub=0) for s in (-1, 1)]; m.tube((0, -.3, .52), (0, -.5, .74), .025, k, 5); return m
def tent(c='#e9e2d0', w=6, d=8, h=3.4): m = MB(); q = lin(c); m.prism([(-d / 2, 0), (d / 2, 0), (d / 2, h * .55), (0, h), (-d / 2, h * .55)], -w / 2, w / 2, q, T(0, 0, 0, PI / 2), side=shade(q, .93)); m.box(0, -w / 2 - .02, 0, 1.5, .06, 2.1, lin('#4a3a2c')); return m
def goal(m, x, y, rz=0): M = T(x, y, 0, rz); [m.cyl(s * 1.5, 0, 0, .05, 2.0, WHITE, 7, M) for s in (-1, 1)]; m.tube((-1.5, 0, 2.), (1.5, 0, 2.), .05, WHITE, 7, M); [m.tube((s * 1.5, 0, 2.), (s * 1.5, .9, 0), .03, WHITE, 5, M) for s in (-1, 1)]; [m.tube((-1.5 + i * .3, .02 + .0 * i, 2.), (-1.5 + i * .3, .9, 0), .008, WHITE, 3, M) for i in range(11)]; [m.tube((-1.5, .9 * q, 2 - 2 * q), (1.5, .9 * q, 2 - 2 * q), .008, WHITE, 3, M) for q in (.2, .4, .6, .8)]
def ballm(r=.14): m = MB(); v, f = ico(1); m.add(v * r, f, [DARK if i % 7 == 0 else WHITE for i in range(len(f))]); return m
def tankm(c='#6b7348'):
    t = MB(); c = lin(c, .7); [t.box(s * 1.45, 0, .1, .62, 6.6, .95, DARK, top=(1, .84)) for s in (-1, 1)]; t.box(0, 0, .65, 2.4, 6.2, .75, c, top=(1, .9)); t.box(0, 0, 1.0, 3.7, 6.3, .14, c, bottom=True); t.box(0, -.4, 1.4, 2.4, 3.0, .85, c, top=(.72, .7)); t.tube((0, .8, 1.85), (0, 5.2, 2.05), .11, shade(c, .8), 8); t.cyl(.4, -.7, 2.25, .4, .14, shade(c, .8), 9)
    for s in (-1, 1): [t.merge(MB().loft([(-.05, .33, .33), (.05, .33, .33)], shade(c, .7), 9), np.array([[0, 0, 1, s * 1.79], [0, 1, 0, -2.3 + q * 1.15], [-1, 0, 0, .52], [0, 0, 0, 1]], float)) for q in range(5)]
    return t
TK = ('#6b7348', '#8a7a52', '#5a6a5a', '#7a6a4a')
def town(S, o=None, line=True, cr=True):
    """Elias's street: the same buildings as shot o08"""
    theme('mix'); r = SEED('line'); sky(r, S, o or SUNNY, **({} if o else dict(sn=(184, 40, 4.4, (1, .90, .74))))); street(r, S, 9.5, -30, 170, floors=(3, 6), cols=['#e9d9b5', '#d9a98a', '#c9d6c0', '#b8c9d6', '#e6d0b0'], lit=.55 if o is NIGHT else 0.)
    if line: m = MB(); m.box(0, 10, .021, 11.8, .30, .012, PAINT); m.obj('wline')
    if cr: c = cars(r, 6); [inst(c[i % 6], T((-5.6, 5.6)[i % 2], 34 + 6 * (i // 2), .02, PI)) for i in range(18)]
def gateset(S, o=SUNNY, rust=False, cafe=True, night=False, up=True):
    """the border post of shot o03, later in the story"""
    theme('mix'); r = SEED('gate'); import s4a as A; hf = A.hillset2(r, S, o, ('#a9b06a', '#b8b472', '#9aa65e')); m = MB(); Y = 16; W_, B_ = (WHITE, lin('#1f4e8c', .6)) if not rust else (lin('#c9b8a0'), lin('#6f7f8a')); [m.box(x, 300, .02, 5.6, 900, .05, ASPH) for x in (-6.4, 0, 6.4)]; [m.box(x, y, .07, .16, 2.4, .02, WHITE) for x in (-6.4, 0, 6.4) for y in range(-50, 300, 6)]
    m.box(0, Y, 6.2, 27, 9, .6, lin('#e9e4d8') if not rust else lin('#cbbfa6'), bottom=True); m.box(0, Y - 4.6, 5.9, 27.2, .3, 1.4, B_, bottom=True); m.merge(text_mb('BORDER' if not rust else 'B RD R', 1.0, WHITE, FONT), T(0, Y - 4.78, 6.2)); [m.box(x, Y, 0, .6, .6, 6.2, W_) for x in (-12.4, 12.4)]
    for x in (-9.6, -3.2, 3.2, 9.6): m.box(x, Y, 0, 1.7, 3.6, .25, lin('#e8b23a')); m.box(x, Y, .25, 1.35, 2.4, 2.6, W_); [m.box(x + s * .69, Y, 1.3, .04, 1.7, 1.1, GLOW if night else GD) for s in (-1, 1)]; m.box(x, Y - 1.22, 1.3, 1.0, .04, 1.1, GLOW if night else GD)
    for x in (-8.6, -2.2, 4.2):
        b = MB(); [b.box(i * .85 + .42, 0, -.07, .85, .12, .14, (lin('#c62828') if not rust else lin('#9a5a44')) if i % 2 else W_, bottom=True) for i in range(5)]; o_ = b.obj('bar'); o_.matrix_world = mat4(T(x, Y - 1.9, 1.05)) @ Matrix.Rotation(-1.35 if up else 0, 4, 'Y'); rust and on(S, lambda t, o_=o_, x=x: o_.__setattr__('matrix_world', mat4(T(x, Y - 1.9, 1.05)) @ Matrix.Rotation(-1.35 + .05 * math.sin(t * 1.9 + x), 4, 'Y')))
    if cafe:   # stove, counter, six chairs between the first two booths
        m.box(-6.4, 10.4, 0, 3.4, .8, .95, WOOD); m.box(-6.4, 10.4, .95, 3.6, .95, .06, WOOD2); m.cyl(-7.5, 10.4, 1.0, .16, .34, STEEL, 10); m.cyl(-6.9, 10.4, 1.0, .09, .22, lin('#c8452f', .4), 9); [cup(m, -6.3 + i * .17, 10.2 + .1 * (i % 2), 1.01) for i in range(7)]; sign(m, 'COFFEE', -6.4, 10.0, 2.7, 2.6, .62, '#7a3a2a', '#ffe9c0', .4); [m.cyl(-6.4 + s * 1.25, 10.05, 0, .04, 3.3, WOOD, 6) for s in (-1, 1)]; table(m, -6.4, 7.2, .8, .74, WOOD2); [chair(m, -6.4 + 1.25 * math.sin(a), 7.2 + 1.25 * math.cos(a), PI - a, lin(['#c8452f', '#2f7f6b', '#e8b23a', '#1f4e8c', '#8a5a9a', '#e9802b'][i])) for i, a in enumerate(np.linspace(0, 6.283, 7)[:-1])]
    m.obj('post'); return hf
def shelves(m, rng, x, y, w=3., rows=5, h=2.4, rz=0, pal=('#c9a066', '#8a5a36', '#5f8f9a', '#b5442e', '#e9e2d0', '#4f6b4a')):
    M = T(x, y, 0, rz); [m.box(0, 0, h * i / rows, w, .5, .04, shade(WOOD, .8), M, bottom=True) for i in range(rows + 1)]; [m.box(s * w / 2, 0, 0, .05, .5, h, shade(WOOD, .7), M) for s in (-1, 1)]; n = int(w / .13); [m.box(-w / 2 + .1 + i * .13, 0, h * j / rows + .04, .1, .38, h / rows * rng.uniform(.6, .85), lin(pal[rng.integers(len(pal))]), M) for j in range(rows) for i in range(n) if rng.random() < .9]
def screen(m, x, y, z, w, h, c=SCR, rz=0): M = T(x, y, 0, rz); m.box(0, 0, z, w + .16, .1, h + .16, DARK, M, bottom=True); m.quad((-w / 2, -.06, z + .08), (w / 2, -.06, z + .08), (w / 2, -.06, z + h + .08), (-w / 2, -.06, z + h + .08), c, M)
def face(m, x, y, z, k=1., top=INES, rz=0):
    """flat portrait of Ines for screens and posters (facing -y)"""
    M = T(x, y, z, rz, k); m.box(0, .02, -.75, 1.3, .02, .62, lin(top, 0) if isinstance(top, str) else top, M, bottom=True, top=(.6, 1)); m.box(0, .0, -.2, .74, .02, .82, lin('#2a1d15'), M, bottom=True, top=(.8, 1)); m.box(0, -.015, -.18, .5, .02, .64, lin('#c98f66', 0) if 0 else lin('#d39a70'), M, bottom=True, top=(.92, 1)); [m.box(s * .12, -.03, .16, .06, .02, .07, DARK, M, bottom=True) for s in (-1, 1)]; m.box(0, -.03, -.06, .16, .02, .03, lin('#8a3a2a'), M, bottom=True)
def confetti(S, rng, box, n=240):
    P = rng.uniform(box[0], box[1], (n, 3)); h = box[1][2] - box[0][2]; q = np.array([(0, 0, 0), (.09, 0, 0), (.09, .03, .06), (0, .03, .06)]); m = MB(); m.v = [np.zeros((4 * n, 3))]; m.n = 4 * n; m.f = [tuple(4 * i + j for j in range(4)) for i in range(n)]; m.c = [SIGN[i % 8] for i in range(n)]; me = m.mesh('conf'); inst(me)
    def f(t): p = P.copy(); p[:, 2] = box[0][2] + (P[:, 2] - box[0][2] - 1.1 * t) % h; p[:, 0] += .3 * np.sin(t * 2 + P[:, 1] * 5); me.vertices.foreach_set('co', (p[:, None] + q[None]).astype(np.float32).ravel()); me.update()
    on(S, f)
