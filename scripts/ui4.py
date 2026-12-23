# ui4.py - drawing helpers shared with the India video (cards, captions, pins, charts)
#   comp30.py SHOT CLIP OUT.mp4 [a b]      one shot (all frames, or a..b relative)      comp30.py --still SHOT CLIP T OUT.png
import sys, os, csv, math, json, subprocess, re, difflib, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); cv2.setNumThreads(1)
W, H, K = 1920, 1080, 1.5; HK = K * 1.4; FD = HERE + '/fonts/'
CREAM, INK, SAF, RED, GR, BLUE, GREEN = (252, 247, 236), (24, 30, 44), (240, 127, 26), (205, 40, 36), (104, 104, 104), (47, 111, 208), (46, 140, 88)
_f = {}
def F(n, px): return _f.setdefault((n, px), ImageFont.truetype(FD + ('Anton-Regular.ttf' if n == 'Anton' else f'Inter-{n}.otf'), px))
class Card:
    def __init__(s, w, h, k=K): s.k, s.w, s.h = k, w, h; s.im = Image.new('RGBA', (math.ceil(w * k), math.ceil(h * k)), (0, 0, 0, 0)); s.d = ImageDraw.Draw(s.im)
    def q(s, v): return tuple(x * s.k for x in v)
    def rr(s, box, r, c): s.d.rounded_rectangle(s.q(box), r * s.k, c)
    def rect(s, box, c): s.d.rectangle(s.q(box), c)
    def poly(s, p, c): s.d.polygon([s.q(a) for a in p], c)
    def line(s, p, c, w): s.d.line([s.q(a) for a in p], c, round(w * s.k), joint='curve')
    def t(s, xy, txt, f, sz, c, an='la', **k): s.d.text(s.q(xy), txt, font=F(f, round(sz * s.k)), fill=c, anchor=an, **{a: round(b * s.k) if a == 'stroke_width' else b for a, b in k.items()})
    def blur(s, r): s.im = Image.fromarray(cv2.GaussianBlur(np.asarray(s.im).copy(), (0, 0), r * s.k)); s.d = ImageDraw.Draw(s.im)
def TL(f, sz, s, k=K): return F(f, round(sz * k)).getlength(s) / k
sm = lambda x, a, b: float(np.clip((x - a) / (b - a), 0, 1)) ** 2 * (3 - 2 * float(np.clip((x - a) / (b - a), 0, 1)))
def back(x): x = min(max(x, 0), 1); return 1 + 2.0 * (x - 1) ** 3 + 1.0 * (x - 1) ** 2
_c = {}
def sprite(key, fn):
    if key not in _c:
        if len(_c) > 80: _c.clear()
        a = np.asarray(fn().im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; _c[key] = a
    return _c[key]
def paste(fr, q, x, y, a=1., s=1.):
    if a <= .003: return
    h, w = q.shape[:2]; x0, y0 = math.floor(x), math.floor(y); bw, bh = w, h
    if s != 1 or x != x0 or y != y0: bw, bh = int(w * s) + 3, int(h * s) + 3; q = cv2.warpAffine(q, np.float32([[s, 0, x - x0], [0, s, y - y0]]), (bw, bh), flags=cv2.INTER_AREA if s < .7 else cv2.INTER_LINEAR)
    X0, Y0, X1, Y1 = max(x0, 0), max(y0, 0), min(x0 + bw, W), min(y0 + bh, H)
    if X1 <= X0 or Y1 <= Y0: return
    q = q[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]; r = fr[Y0:Y1, X0:X1]; r *= 1 - q[..., 3:] / 255 * a; r += q[..., :3] * a
def panel(w, h, tab=SAF, bg=CREAM, k=K, al=246):
    c = Card(w + 16, h + 18, k); c.rr((8, 9, w + 8, h + 9), 9, (0, 0, 0, 95)); c.blur(4); c.rr((8, 5, w + 8, h + 5), 9, bg + (al,))
    if tab: c.rr((8, 5, 14, h + 5), 3, tab + (255,))
    return c
def cap(s):
    def mk():
        sz = 35
        while TL('Bold', sz, s) > 1100: sz -= 1
        w = TL('Bold', sz, s) + 44; c = Card(w, 62); c.t((w / 2, 31), s, 'Bold', sz, (0, 0, 0, 170), 'mm', stroke_width=6, stroke_fill=(0, 0, 0, 100)); c.blur(2.4); c.t((w / 2, 30), s, 'Bold', sz, (255, 255, 255, 255), 'mm', stroke_width=3, stroke_fill=INK + (255,)); return c
    return sprite(('cap', s), mk)
def tag(a, b, col=SAF):
    def mk(): w = max(TL('Bold', 28, a), TL('Medium', 18, b)) + 48; c = panel(w, 74, col); c.t((28, 12), a, 'Bold', 28, INK); c.t((28, 47), b, 'Medium', 18, (80, 80, 86)); return c
    return sprite(('tag', a, b), mk)
def stat(l, v, sub='', col=SAF, vc=INK):
    def mk(): w = max(TL('Bold', 17, l), TL('Bold', 56, v), TL('SemiBold', 19, sub)) + 58; h = 146 if sub else 118; c = panel(w, h, col); c.t((30, 16), l, 'Bold', 17, GR); c.t((30, 38), v, 'Bold', 56, vc); sub and c.t((30, 110), sub, 'SemiBold', 19, (80, 80, 86)); return c
    return sprite(('stat', l, v, sub), mk)
def bars(l, rows, q):
    """rows: (name, value text, share 0..1, colour)"""
    q = round(q, 2)
    def mk():
        w = 430; c = panel(w, 58 + 62 * len(rows)); c.t((30, 16), l, 'Bold', 17, GR)
        for i, (n, v, s, col) in enumerate(rows): y = 46 + i * 62; c.t((30, y), n, 'Bold', 19, INK); c.t((w - 10, y - 4), v, 'Bold', 24, INK, 'ra'); c.rr((30, y + 28, w - 10, y + 44), 8, (224, 215, 196)); c.rr((30, y + 28, 30 + max(16, (w - 40) * s * q), y + 44), 8, col)
        return c
    return sprite(('bars', l, q), mk)
def chart(l, xs, ys, q, unit, xl, marks=(), y0=0, col=RED, dec=0):
    q = round(q, 3)
    def mk():
        w, h = 470, 262; c = panel(w, h, col); c.t((30, 16), l, 'Bold', 17, GR); X = lambda x: 44 + (x - xs[0]) / (xs[-1] - xs[0]) * (w - 74); top = max(ys) * 1.08; Y = lambda v: 226 - (v - y0) / (top - y0) * 126; [c.rect((44, Y(g) - .5, w - 30, Y(g) + .5), (222, 214, 197)) for g in np.linspace(y0, top, 4)]; e = xs[0] + (xs[-1] - xs[0]) * q; P = [(X(x), Y(v)) for x, v in zip(xs, ys) if x <= e]; ve = float(np.interp(e, xs, ys)); P.append((X(e), Y(ve))); len(P) > 1 and c.line(P, col + (255,), 4); c.d.ellipse(c.q((X(e) - 6, Y(ve) - 6, X(e) + 6, Y(ve) + 6)), col + (255,)); c.t((30, 40), f'{ve:.{dec}f}{unit}', 'Bold', 40, col); [c.t((X(x), 234), s, 'SemiBold', 15, GR, 'ma') for x, s in xl]; return c
    return sprite(('chart', l, q), mk)
def pin(s, col=SAF):
    def mk(): w = TL('Bold', 27, s) + 38; c = Card(w, 70); c.rr((0, 0, w - 1, 47), 8, col + (255,)); c.poly([(w / 2 - 10, 46), (w / 2 + 10, 46), (w / 2, 67)], col + (255,)); c.t((w / 2, 23.5), s, 'Bold', 27, (255, 255, 255), 'mm'); return c
    return sprite(('pin', s), mk)
def big(s, size, col=(255, 255, 255)):
    def mk(): w = TL('Anton', size, s) + 70; h = size * 1.4; c = Card(w, h); c.t((w / 2, h / 2 + 6), s, 'Anton', size, (0, 0, 0, 170), 'mm'); c.blur(7); c.t((w / 2, h / 2), s, 'Anton', size, col + (255,), 'mm', stroke_width=max(2, size / 45), stroke_fill=INK + (255,)); return c
    return sprite(('big', s, size, col), mk)
class Spl0:
    def __init__(s, t, y):
        s.t, s.y = np.array(t, float), np.array(y, float); n = len(t); h = np.diff(s.t); A = np.zeros((n, n)); B = np.zeros_like(s.y); A[0, 0] = A[-1, -1] = 1
        for i in range(1, n - 1): A[i, i - 1], A[i, i], A[i, i + 1] = h[i - 1], 2 * (h[i - 1] + h[i]), h[i]; B[i] = 6 * ((s.y[i + 1] - s.y[i]) / h[i] - (s.y[i] - s.y[i - 1]) / h[i - 1])
        s.m, s.h = np.linalg.solve(A, B), h
    def __call__(s, t): i = int(np.clip(np.searchsorted(s.t, t) - 1, 0, len(s.h) - 1)); h = s.h[i]; a = (s.t[i + 1] - t) / h; b = (t - s.t[i]) / h; return a * s.y[i] + b * s.y[i + 1] + ((a ** 3 - a) * s.m[i] + (b ** 3 - b) * s.m[i + 1]) * h * h / 6
sph = lambda lo, la, r=100.: r * np.array([math.cos(math.radians(la)) * math.cos(math.radians(lo)), math.cos(math.radians(la)) * math.sin(math.radians(lo)), math.sin(math.radians(la))])