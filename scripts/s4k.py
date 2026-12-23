# s4k.py - kit of the four previews: people of each place, houses, boats, streets (no Indian signs here)
from k30 import *
import assets as AS, lib
R4 = {}
def sc(f): R4[f.__name__] = f; return f
PEO = dict(us=(['#f0c8a4', '#e3b087', '#c98f66', '#8d5a3b', '#6b432c', '#f3d2b3', '#d9a679'], ['#2a1d15', '#5a3a22', '#8a5a2e', '#c99a55', '#17120f', '#8c8a86'], dict(shirt=.3, tee=.2, cap=.13, girl=.17, suit=.08, wsuit=.12)),
 af=(['#5a3826', '#6b432c', '#7a4a30', '#4a2e20', '#8d5a3b'], ['#17120f', '#1d1613'], dict(shirt=.3, tee=.2, girl=.16, kurta=.16, wsuit=.08, suit=.04, cap=.06)),
 id=(['#b98056', '#c9966b', '#a56e48', '#d3a277', '#96613f'], ['#17120f', '#1d1613', '#241a15'], dict(shirt=.27, tee=.16, cap=.13, girl=.1, hijab=.28, suit=.03, wsuit=.03)),
 mix=(['#f0c8a4', '#c98f66', '#8d5a3b', '#6b432c', '#b98056', '#e3b087'], ['#2a1d15', '#17120f', '#8a5a2e', '#8c8a86'], dict(shirt=.24, tee=.14, cap=.07, girl=.12, suit=.12, wsuit=.1, hijab=.07, kurta=.07, sari=.04, salwar=.03)))
WRD = dict(us=['DINER', 'HARDWARE', 'BANK', 'BAKERY', 'BOOKS', 'PHARMACY', 'BARBER', 'COFFEE', 'TOOLS', 'PIZZA', 'FLOWERS', 'SHOES'], af=['PHONES', 'BAKERY', 'TAILOR', 'BOOKS', 'BARBER', 'PHARMACY', 'SHOES', 'CAFE', 'MUSIC', 'FABRICS'], id=['WARUNG', 'TOKO BUKU', 'BAKSO', 'APOTEK', 'SOTO', 'KOPI', 'PULSA', 'NASI UDUK', 'BENGKEL', 'SALON', 'BATIK', 'ROTI'], mix=['CAFE', 'BANK', 'BOOKS', 'BAKERY', 'SHOES', 'PHARMACY', 'MARKET', 'TAILOR'])
def theme(p):
    s, h, k = PEO[p]; lib.SKIN[:] = [lin(c) for c in s]; lib.HAIR[:] = [lin(c) for c in h]; lib.KW[:] = [k.get(q, 0) for q in KINDS]; AS.WORDS[:] = WRD[p]
def kd(rng, n): return [KINDS[i] for i in rng.choice(len(KINDS), n, p=lib.KW / lib.KW.sum())]
def pp(S, nm, L, rng, kinds=None, **k): return ppl(S, nm, L, rng, kinds or kd(rng, len(L)), **k)
def D(x, y, yaw=0., **k): return dict(x=x, y=y, yaw=yaw, **k)
def house(rng, col='#e9e2d0', rf='#6b4a3e', w=11, d=8, fl=1, porch=True, lit=False, door='#8a3a2a'):
    """American wooden house, front -y"""
    m = MB(); c = lin(col); r = lin(rf); H = 3.0 * fl + .4; tr = lin('#fbf8f0'); g = GLOW if lit else GD; m.box(0, 0, 0, w + .3, d + .3, .4, lin('#a39c90')); m.box(0, 0, .4, w, d, H - .4, c); [m.box(0, s * (d / 2 + .01), .6 + i * .3, w, .03, .03, shade(c, .86)) for s in (-1, 1) for i in range(int((H - .8) / .3))]
    m.prism([(-d / 2 - .5, H - .1), (d / 2 + .5, H - .1), (0, H + d * .42)], -w / 2 - .4, w / 2 + .4, r, side=c); m.box(w * .28, .8, H + .6, .9, .9, d * .42 + .5, lin('#a4553e')); F = -d / 2
    for f in range(fl):
        for x in ((-w * .32, w * .32) if f == 0 else (-w * .32, 0, w * .32)): z = .4 + 3 * f; m.box(x, F - .03, z + .85, 1.7, .08, 1.55, tr); m.quad((x - .72, F - .08, z + .95), (x + .72, F - .08, z + .95), (x + .72, F - .08, z + 2.3), (x - .72, F - .08, z + 2.3), g); m.box(x, F - .1, z + .95, .06, .04, 1.35, tr); [m.box(x + s * 1.05, F - .06, z + .85, .36, .06, 1.55, lin('#3f5f58')) for s in (-1, 1)]
    m.box(0, F - .05, .4, 1.35, .1, 2.4, tr); m.box(0, F - .1, .4, 1.05, .08, 2.2, lin(door)); m.blob(.38, F - .17, 1.45, .05, lin('#e8b23a', .4), sub=1); [m.box(s * (w / 2 + .01), y, 1.25, .06, 1.4, 1.4, g) for s in (-1, 1) for y in (-1.8, 1.8)]
    if porch: m.box(0, F - 1.3, 0, w * .92, 2.6, .38, lin('#b08a62')); m.box(0, F - 1.3, 2.95, w * .96, 2.9, .16, r, bottom=True); [m.box(x, F - 2.4, .38, .16, .16, 2.6, tr) for x in np.linspace(-w * .43, w * .43, 5)]; m.box(0, F - 2.95, 0, 1.8, .7, .19, lin('#b08a62')); [m.box((x0 + x1) / 2, F - 2.4, .38 + q, x1 - x0, .06, .07, tr) for x0, x1 in ((-w * .43, -1), (1, w * .43)) for q in (.45, .85)]
    return m
def mailbox(col='#c8371f', flag=0.):
    m = MB(); c = lin(col, .5); m.box(0, 0, 0, .12, .12, 1.05, WOOD, bottom=True); m.prism([(-.28, 1.05), (.28, 1.05), (.28, 1.27), (.2, 1.38), (.08, 1.43), (-.08, 1.43), (-.2, 1.38), (-.28, 1.27)], -.13, .13, c) if 0 else m.loft([(-.3, .14, .17), (.3, .14, .17)], c, 12, np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, -1, 0, 1.24], [0, 0, 0, 1]], float)); m.box(0, 0, 1.03, .26, .6, .2, c, bottom=True); a = flag * PI / 2; m.tube((.17, .05, 1.2), (.17, .05 + .3 * math.sin(a) * 0 + .28 * math.cos(a), 1.2 + .30 * math.sin(a)), .018, lin('#f3c84b', .4), 5); return m
def pickup(col='#3d6fa3', load=None, rng=None):
    m = MB(); c = lin(col, .5); W = 1.9; m.box(0, 0, .5, W, 5.3, .32, c); m.box(0, 1.95, .8, W, 1.4, .42, c, top=(.94, .9)); m.box(0, .55, .8, W, 1.5, .42, c); m.box(0, .5, 1.22, W * .94, 1.45, .62, GD, top=(.86, .72), topc=c); [m.box(s * (W / 2 - .06), -1.45, .8, .12, 2.4, .45, c) for s in (-1, 1)]; m.box(0, -2.6, .8, W, .1, .45, c); m.box(0, 2.66, .5, W, .08, .24, lin('#c9cdd1', .4)); lights(m, W, 2.67, -2.66, .85); wheels(m, (-W / 2 + .08, W / 2 - .08), (-1.6, 1.7), .42, .26)
    if load == 'move': q = rng; [m.box(q.uniform(-.5, .5), -.7 - i * .55, .84 + .35 * (i % 2), q.uniform(.5, .9), .5, q.uniform(.4, .8), lin(['#d9b98a', '#c9a066', '#8a5a36', '#b5442e', '#5f8f9a'][i % 5])) for i in range(4)]; m.box(0, -1.4, 1.7, 1.4, 1.9, .2, lin('#e9e2d0')); [m.tube((s * .85, -.5, 1.25), (-s * .6, -2.3, 1.9), .015, DARK, 3) for s in (-1, 1)]
    return m
def boat(col='#c8371f', L_=6., cab=False):
    """open wooden boat, bow +y, waterline z=0"""
    m = MB(); a = L_ / 2; c = lin(col, .6); w = L_ * .15; m.add([(-w, -a, .6), (w, -a, .6), (w, a * .4, .6), (0, a, .95), (-w, a * .4, .6), (-w * .7, -a + .2, -.25), (w * .7, -a + .2, -.25), (w * .7, a * .35, -.25), (0, a * .85, -.2), (-w * .7, a * .35, -.25), (-w * .85, -a + .15, .2), (w * .85, -a + .15, .2), (w * .85, a * .37, .2), (0, a * .85, .3), (-w * .85, a * .37, .2)], [(5, 6, 1, 0), (6, 7, 2, 1), (7, 8, 3, 2), (8, 9, 4, 3), (9, 5, 0, 4), (10, 11, 12, 13, 14), (0, 1, 11, 10), (1, 2, 12, 11), (2, 3, 13, 12), (3, 4, 14, 13), (4, 0, 10, 14)], [c] * 5 + [WOOD2] * 6); [m.box(0, y, .42, w * 1.8, .3, .06, WOOD2, bottom=True) for y in (-a * .5, a * .1)]
    if cab: m.box(0, -a * .35, .5, w * 1.5, L_ * .3, 1.3, WHITE); m.box(0, -a * .35, 1.8, w * 1.8, L_ * .36, .1, c, bottom=True); m.box(0, -a * .35 + L_ * .151, 1.05, w * 1.2, .03, .5, GD)
    return m
def stilt(rng, col='#c9a066', rf='#8a4a35', w=6., d=5., h=2.2, lit=False, sink=0.):
    """house on stilts, front -y, ground z=0"""
    m = MB(); c = lin(col); [m.cyl(x, y, -3, .13, h + 3, WOOD, 6) for x in np.linspace(-w / 2 + .2, w / 2 - .2, 4) for y in (-d / 2 + .2, 0, d / 2 - .2)]; m.box(0, -.7, h, w + .4, d + 1.8, .14, WOOD2, bottom=True); m.box(0, 0, h + .14, w, d, 2.4, c); [m.box(x, -d / 2 - .02, h + .14, .06, .04, 2.4, shade(c, .8)) for x in np.arange(-w / 2 + .5, w / 2, .5)]; m.prism([(-d / 2 - 1.4, h + 2.35), (d / 2 + .5, h + 2.35), (.0, h + 4.2)], -w / 2 - .5, w / 2 + .5, lin(rf), side=c); g = GLOW if lit else GD
    m.box(-w * .18, -d / 2 - .04, h + .14, 1.0, .08, 2.0, lin('#5d3b28')); m.quad((w * .1, -d / 2 - .06, h + 1.0), (w * .4, -d / 2 - .06, h + 1.0), (w * .4, -d / 2 - .06, h + 2.0), (w * .1, -d / 2 - .06, h + 2.0), g); [m.tube((x, -d / 2 - 1.5, h + .14), (x, -d / 2 - 1.5, h + 1.0), .03, WOOD, 4) for x in np.linspace(-w / 2, w / 2, 7) if abs(x + w * .18) > .5]; [m.tube((a, -d / 2 - 1.5, h + 1.0), (b, -d / 2 - 1.5, h + 1.0), .035, WOOD, 4) for a, b in ((-w / 2, -w * .18 - .55), (-w * .18 + .55, w / 2))]; return m
def palms(rng, L, s=(.7, 1.2), n=4): t = [tree(rng, 'palm', 1.).mesh(f'pm{rng.integers(1e6)}') for _ in range(n)]; [inst(t[i % n], T(x, y, z, rng.random() * 6, rng.uniform(*s))) for i, (x, y, z) in enumerate(L)]
def trees(rng, L, kind='neem', s=(.8, 1.4), n=4): t = [tree(rng, kind, 1.).mesh(f'tr{rng.integers(1e6)}') for _ in range(n)]; [inst(t[i % n], T(x, y, z, rng.random() * 6, rng.uniform(*s))) for i, (x, y, z) in enumerate(L)]
def water(S, z=0., hz=(.80, .87, .93, 1), **k): k = {**dict(deep=(.02, .20, .28, 1), sh=(.05, .38, .44, 1)), **k}; sea(S, hz, z, **k)
def bob(S, L, amp=.06, v=0.):
    """L: (mesh or object, x, y, z, yaw, speed)"""
    O = [(inst(q) if isinstance(q, bpy.types.Mesh) else q, *r) for q, *r in L]
    def f(t):
        for i, (o, x, y, z, r, v_) in enumerate(O): o.matrix_world = mat4(T(x - v_ * t * math.sin(r), y + v_ * t * math.cos(r), z + amp * math.sin(t * 1.5 + i * 1.7), r + .02 * math.sin(t * .8 + i))) @ Matrix.Rotation(.03 * math.sin(t * 1.2 + i * 2.1), 4, 'Y')
    on(S, f); return O
def town(rng, L, lit=0., shop=True, n=8, fl=(2, 5), signs=False, w=(9, 14), cols=None): k = [indian(rng, rng.uniform(*w), 11, int(rng.integers(*fl)), col=lin(cols[rng.integers(len(cols))]) if cols else None, shop=shop, signs=signs, lit=lit, style='flat')[0].mesh(f'tn{rng.integers(1e6)}') for i in range(n)]; [inst(k[(i * 5 + 3) % n], T(x, y, z, r)) for i, (x, y, z, r) in enumerate(L)]
def hideall(names): [setattr(o, 'hide_render', True) for o in bpy.context.scene.objects if o.name.split('.')[0] in names]
