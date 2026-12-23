# comp30.py - titles, counter, charts and captions of 1:25-27:20 + 30->60 fps. Runs on GitHub (no Blender) or here.
#   comp30.py SHOT CLIP OUT.mp4 [a b]      one shot (all frames, or a..b relative)      comp30.py --still SHOT CLIP T OUT.png
import sys, os, csv, math, json, subprocess, re, difflib, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); cv2.setNumThreads(1)
W, H, K = 1920, 1080, 1.5; HK = K * 1.4; FD = next(d for d in (HERE + '/fonts/', '/home/claude/i30/gh/r/scripts/fonts/') if os.path.isdir(d))
CREAM, INK, SAF, RED, GR, BLUE, GREEN = (252, 247, 236), (24, 30, 44), (240, 127, 26), (205, 40, 36), (104, 104, 104), (47, 111, 208), (46, 140, 88)
_r = lambda n: next(p for p in (HERE + '/../' + n, '/mnt/user-data/outputs/116_sim_india/' + n) if os.path.exists(p))
SIMR = list(csv.DictReader(open(_r('sim_1000_years.csv')))); col = lambda k: np.array([float(r[k]) for r in SIMR]); POP, OUTP, NATN, EN, SET = col('population'), col('pop_outside'), col('nations'), col('energy_index'), col('empty_land_settled_pct'); DAYS = list(csv.DictReader(open(_r('sim_first_year_days.csv'))))
SH = json.load(open(HERE + '/shots30.json')); VOZ = json.load(open(HERE + '/voz30.json')); at = lambda a, y: float(np.interp(y, range(1001), a))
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
# ---------------------------------------------------------------- counter. days: ('D', d0, d1); years: (y0, y1)
YR = dict(n01=('D', 1, 1), n02=('D', 1, 1), n03=('D', 1, 1), n04=('D', 1, 1), n05=('D', 2, 3), n06=('D', 12, 12), n07=('D', 12, 40), n08=('D', 40, 40), n09=('D', 40, 40), n10=('D', 40, 40), n11=('D', 41, 41), n12=('D', 45, 45), n13=('D', 45, 365), n14=(1, 1), n15=(5, 5), n16=(5, 5), n17=(5, 5), n18=(5, 5), n19=(5, 5), n20=(9, 9), n21=(9, 9), n22=(9, 9), n23=(9, 9), n24=(10, 25), n25=(25, 25), n26=(26, 26), n27=(30, 30), n28=(30, 45), n29=(45, 50), n30=(75, 75), n31=(80, 100), n32=(104, 104), n33=(108, 108), n34=(108, 112), n35=(131, 131), n36=(140, 154),
 p09=(160, 166), p10=(166, 166), p11=(168, 168), p12=(180, 181), p13=(181, 200), p14=(203, 203), p15=(205, 205), p16=(207, 207), p17=(209, 209), p18=(210, 234), p19=(250, 250), p20=(250, 250), p21=(253, 253), p22=(254, 257), p23=(270, 270), p24=(280, 280), p25=(300, 300), p26=(300, 300), p27=(300, 300), p28=(301, 301), p29=(301, 301), p30=(310, 316), p31=(330, 330), p32=(340, 340), p33=(350, 350), p34=(390, 400), p35=(405, 405), p36=(410, 417), p37=(424, 424), p38=(470, 470), p39=(477, 477), p40=(480, 480), p41=(490, 500), p42=(501, 501), p43=(508, 508), p44=(508, 508), p45=(523, 523), p46=(523, 523), p47=(543, 543), p48=(570, 619), p49=(620, 620), p50=(620, 620), p51=(631, 631), p52=(640, 680), p53=(682, 682), p54=(684, 684), p55=(687, 687), p56=(687, 687), p57=(687, 687), p58=(688, 688), p59=(740, 750), p60=(752, 752), p61=(755, 755), p62=(756, 756), p63=(760, 760), p64=(800, 800), p65=(800, 809), p66=(857, 857), p67=(880, 880), p68=(885, 885), p69=(890, 900), p70=(905, 905), p71=(940, 948), p72=(958, 958), p73=(990, 990), p74=(990, 1000))
YB = dict(p12=181, p20=250, p34=400, p59=750, p63=771, p74=1000)   # year of the second half
# (start, end) of the sweep of the year: it lands on the final year when the voice says it
WIN = dict(n24=(3.1, 4.6), n29=(0, .9), n31=(0, 1.6), p09=(.2, 2.2), p13=(0, 1.1), p18=(.2, 4.2), p22=(.2, 2.3), p30=(0, .9), p34=(0, 1.), p36=(.3, 2.7), p41=(0, 1.), p48=(3.3, 4.5), p59=(0, 1.), p65=(.2, 2.2), p69=(0, 1.), p71=(0, .9), p74=(0, 1.))
DAYK = dict(n07=((0, 2.0, 3.6, 5.0), (12, 30, 30, 40)), n13=((0, 1.4, 2.4, 3.0, 4.2, 5.3), (45, 45, 140, 230, 300, 365)))   # day at each second of the shot
day = lambda s, t: float(np.interp(t, *DAYK[s]))
def year(s, t, D):
    b = s[0] == 'p' and s.endswith('b'); k = s[:3]; v = YR.get(k) or ((154, 154) if (s[0] == 'n' or int(s[1:3]) < 9) else (1000, 1000))
    if s in DAYK: return None, int(round(day(s, t)))
    if v[0] == 'D': return None, int(round(v[1] + (v[2] - v[1]) * sm(t, .5, D * .8)))
    return (float(YB.get(k, v[1])) if b else v[0] + (v[1] - v[0]) * sm(t, *WIN.get(k, (.5, D * .82)))), None
def fuel_stock(d): return float(np.interp(d, [float(r['day']) for r in DAYS], [float(r['stock_days']) for r in DAYS]))
def hud(s, t, D):
    y, d = year(s, t, D); yr = y if y is not None else (d - 1) / 365; P, O = int(at(POP, yr)), int(at(OUTP, yr)); N = int(NATN[int(yr + 1e-6)]); a, b = ('DAY', f'{d}') if y is None else ('YEAR', f'{int(y + 1e-6):,}')
    if y is not None and int(y + 1e-6) in (154, 166, 257, 316, 570, 619, 809, 948) and s in NEW and not s.endswith('b'): N -= t < NEW[s][-1][0] and int(y + 1e-6) == NEW[s][-1][2]
    if s in ('n36', 'n37', 'n38', 'n39') or (s[:3] == 'p01'): N = 1
    l2, v2 = 'WORLD POPULATION', f'{P:,}'; l3, v3 = ('FUEL IN STOCK', f'{74 if d <= 1 else fuel_stock(d):.0f} days') if y is None else ('LIVING ABROAD', f'{O:,}') if y < 153.9 else ('NATIONS', f'{N}')
    def mk():
        c = panel(640, 62, None, k=HK); c.rr((8, 5, 150, 67), 9, INK + (255,)); c.rect((130, 5, 150, 67), INK + (255,)); c.t((79, 12), a, 'Bold', 13, (255, 190, 110), 'ma'); c.t((79, 26), b, 'Bold', 32, (255, 255, 255), 'ma'); c.t((168, 13), l2, 'Bold', 13, GR); c.t((168, 30), v2, 'Bold', 27, INK); c.rect((421, 16, 422, 56), (215, 207, 190)); c.t((438, 13), l3, 'Bold', 13, (205, 98, 8)); c.t((438, 30), v3, 'Bold', 27, INK)
        c.rr((8, 70, 648, 75), 2, (255, 255, 255, 130)); c.rr((8, 70, 8 + max(5, 640 * yr / 1000), 75), 2, SAF + (255,)); return c
    return sprite(('hud', a, b, v2, v3, l3, round(yr)), mk)
# ---------------------------------------------------------------- captions: the written words with the times of the voice
WEAK = set('a an the of in to and or for from with by at on is are was it its that this than more most new old just almost every one two their his her your our my as but if who had has have not no into over'.split())
def chunks(k): return chunks_of(VOZ['d'][k]), VOZ['d'][k][0]
def chunks_of(v):
    d, asr, txt = v; w = txt.split(); n = lambda x: re.sub(r'[^a-z0-9]', '', x.lower()); A = [n(a[0]) for a in asr]; B = [n(x) for x in w]; T = [None] * len(w)
    for i, j, m in difflib.SequenceMatcher(None, B, A, autojunk=False).get_matching_blocks():
        for q in range(m): T[i + q] = asr[j + q][1]
    if T[0] is None: T[0] = 0.
    ix = [i for i, x in enumerate(T) if x is not None]; L = np.cumsum([0] + [len(x) + 1 for x in w]); T = np.interp(L[:-1], [L[i] for i in ix] + [L[-1]], [T[i] for i in ix] + [d]); o, cur = [], [0]
    for i in range(1, len(w)):
        s = ' '.join(w[cur[0]:i]); e = w[i - 1][-1]; full = len(s) + 1 + len(w[i]) > 36
        if full or e in '.?!:' or (e == ',' and len(s) > 17):
            j = i
            if full and e not in '.?!:,':
                while j - 1 > cur[0] + 1 and n(w[j - 1]) in WEAK: j -= 1
            o.append(cur[0]); cur = [j]
    o.append(cur[0]); o = sorted(set(o)); P = [(o[q], o[q + 1] if q + 1 < len(o) else len(w)) for q in range(len(o))]
    # a lonely short word joins its neighbour when it is the same sentence
    R = []
    for a, b in P:
        s = ' '.join(w[a:b])
        if R and len(s) < 9 and w[a - 1][-1] not in '.?!' and len(' '.join(w[R[-1][0]:b])) < 44: R[-1] = (R[-1][0], b)
        else: R.append((a, b))
    return [(float(T[a]), ' '.join(w[a:b])) for a, b in R]
def cap(s):
    def mk():
        sz = 35
        while TL('Bold', sz, s) > 1100: sz -= 1
        w = TL('Bold', sz, s) + 44; c = Card(w, 62); c.t((w / 2, 31), s, 'Bold', sz, (0, 0, 0, 170), 'mm', stroke_width=6, stroke_fill=(0, 0, 0, 100)); c.blur(2.4); c.t((w / 2, 30), s, 'Bold', sz, (255, 255, 255, 255), 'mm', stroke_width=3, stroke_fill=INK + (255,)); return c
    return sprite(('cap', s), mk)
# ---------------------------------------------------------------- cards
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
def chart(l, xs, ys, q, unit, xl, marks=(), y0=0, col=RED):
    q = round(q, 3)
    def mk():
        w, h = 470, 262; c = panel(w, h, col); c.t((30, 16), l, 'Bold', 17, GR); X = lambda x: 44 + (x - xs[0]) / (xs[-1] - xs[0]) * (w - 74); top = max(ys) * 1.08; Y = lambda v: 226 - (v - y0) / (top - y0) * 126; [c.rect((44, Y(g) - .5, w - 30, Y(g) + .5), (222, 214, 197)) for g in np.linspace(y0, top, 4)]; e = xs[0] + (xs[-1] - xs[0]) * q; P = [(X(x), Y(v)) for x, v in zip(xs, ys) if x <= e]; ve = float(np.interp(e, xs, ys)); P.append((X(e), Y(ve))); len(P) > 1 and c.line(P, col + (255,), 4); c.d.ellipse(c.q((X(e) - 6, Y(ve) - 6, X(e) + 6, Y(ve) + 6)), col + (255,)); c.t((30, 40), f'{ve:.0f}{unit}', 'Bold', 40, col); [c.t((X(x), 234), s, 'SemiBold', 15, GR, 'ma') for x, s in xl]; return c
    return sprite(('chart', l, q), mk)
FL = dict(eu=[('#1f4e8c', 3), ('#f4efe0', 1), ('#d9a62e', 1)], af=[('#e9802b', 1), ('#3a2a5a', 3), ('#e9802b', 1)], asia=[('#7a2f8a', 2), ('#f2c23c', 2), ('#7a2f8a', 1)], sam=[('#1f8a8c', 2), ('#f4efe0', 1), ('#c8452f', 2)], nam=[('#c8452f', 1), ('#26374f', 3), ('#f4efe0', 1)], au=[('#e0a030', 2), ('#2a6b57', 3)], cen=[('#26374f', 1), ('#4aa3c8', 3), ('#e8b23a', 1)], nor=[('#26374f', 2), ('#8fd0e0', 1), ('#f4efe0', 2)])
rgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
def born(k, name, n, y):
    def mk():
        w = max(TL('Bold', 30, name), TL('Bold', 17, f'NATION {n} · YEAR {y}')) + 160; c = panel(w, 92, rgb(FL[k][0][0])); yy = 19; u = 64 / sum(a for _, a in FL[k])
        for h, a in FL[k]: c.rect((30, yy, 118, yy + a * u), rgb(h) + (255,)); yy += a * u
        c.d.rectangle(c.q((30, 19, 118, 83)), outline=(150, 145, 130, 255), width=2); c.t((136, 22), f'NATION {n} · YEAR {y}', 'Bold', 17, GR); c.t((136, 46), name, 'Bold', 30, INK); return c
    return sprite(('born', k), mk)
def pin(s, col=SAF):
    def mk(): w = TL('Bold', 27, s) + 38; c = Card(w, 70); c.rr((0, 0, w - 1, 47), 8, col + (255,)); c.poly([(w / 2 - 10, 46), (w / 2 + 10, 46), (w / 2, 67)], col + (255,)); c.t((w / 2, 23.5), s, 'Bold', 27, (255, 255, 255), 'mm'); return c
    return sprite(('pin', s), mk)
def big(s, size, col=(255, 255, 255)):
    def mk(): w = TL('Anton', size, s) + 70; h = size * 1.4; c = Card(w, h); c.t((w / 2, h / 2 + 6), s, 'Anton', size, (0, 0, 0, 170), 'mm'); c.blur(7); c.t((w / 2, h / 2), s, 'Anton', size, col + (255,), 'mm', stroke_width=max(2, size / 45), stroke_fill=INK + (255,)); return c
    return sprite(('big', s, size, col), mk)
M_ = lambda v: f'{v / 1e9:.2f} billion' if v >= 1e9 else f'{int(v / 1e6 + 1e-6)} million'
up = lambda v, t, a, b, f=lambda x: f'{x:,.0f}': f(v * sm(t, a, b))
BORN = dict(eu=154, af=166, asia=257, sam=316, nam=570, au=619, cen=809, nor=948); NM = dict(eu='WESTERN EUROPE', af='EAST AFRICA', asia='SOUTHEAST ASIA', sam='SOUTH AMERICA', nam='NORTH AMERICA', au='AUSTRALIA', cen='CENTRAL ASIA', nor='NORTHERN EUROPE')
NEW = dict(p03=[(2.2, 'eu', 154)], p09=[(5.2, 'af', 166)], p22=[(2.0, 'asia', 257)], p30=[(3.6, 'sam', 316)], p48=[(2.0, 'nam', 570), (6.1, 'au', 619)], p65=[(2.0, 'cen', 809)], p71=[(2.6, 'nor', 948)])   # scene seconds (nominal 10 s)
for s in NEW: k = SH[s][5]; NEW[s] = [(t / k, n, y) for t, n, y in NEW[s]]
TAGS = dict(n01=('Mumbai, India', 'The Rao family'), n03=('Delhi airport', 'Every departure cancelled'), n05=('Hospital store room', 'Delhi, India'), n06=('Street market', 'Mumbai, India'), n08=('Delhi, India', 'The avenue without engines'), n09=('Punjab, India', 'Wheat harvest'), n11=('Port of Mumbai', 'The first convoy'), n12=('Persian Gulf', '1,900 km from Mumbai'), n14=('A dam in the Alps', 'Nobody inside'), n15=('Paris, France', 'Five years empty'), n17=('Delhi, India', 'Who owns the planet?'), n19=('Port of Mumbai', 'The first volunteers'), n20=('Arabian Sea', 'Anu Rao leaves home'), n22=('Coast of East Africa', 'Forty houses and one well'), n23=('East Africa', 'The first school'), n25=('East Africa', 'The first baby born outside India'), n27=('Arabian Desert', "Anu's solar farm"), n30=('Mombasa, East Africa', 'Year 75'), n32=('Lyon, France', "Anu's granddaughter"), n33=('Mombasa, East Africa', 'Pandemic'), n35=('Lyon, France', 'The first assembly'), n37=('Delhi, India', 'Communications centre'), n39=('Paris, France', 'The same table'),
 p01=('Paris, France', "Leela, Anu's descendant"), p02=('Delhi, India', 'No procedure for this'), p04=('Delhi, India', 'Three days of debate'), p06=('Marseille, France', 'The Delhi team arrives'), p07=('Paris, France', 'First international match in 154 years'), p08=('Paris, France', 'The Treaty of Paris'), p10=('Lyon, France', 'New jobs, new flags'), p11=('The first border post', 'Om, border guard'), p12=('East Africa', '180 years without hunters'), p14=('Mumbai to Lisbon', 'Monday to Friday'), p15=('Great Plains', 'North America'), p16=('New York', 'The canals of Manhattan'), p17=('Great Plains', 'North America'), p19=('Patagonia', 'The last free land'), p21=('One river', 'Two owners'), p23=('Lyon, France', 'Same words, new languages'), p24=('Old English', 'About 1,000 years before day one'), p25=('The dam', 'The water treaty runs out'), p28=('The bridge', 'Kabir Rao, engineer'), p31=('Delhi, India', 'The capital of trees'), p32=('Svalbard', 'The global seed vault'), p33=('The orchard', 'Ten years later'), p35=('Delhi, India', 'A hot night'), p37=('The World Library', 'Five nations'), p38=('The World Library', 'A note from before day one'), p39=('Voyager 1', 'Launched by NASA in 1977'), p40=('The listening field', 'What if we go too?'), p42=('Arabian Desert', "Anu's solar farm, year 501"), p43=('Coast of Andhra Pradesh', 'Nine people on board'), p44=('The Moon', 'Tara Rao'), p45=('Moon base', 'Forty people, one shower'), p46=('The Moon', 'The third war, seen from above'), p47=('A classroom', 'Every classroom on Earth'), p49=('World Cup final', '200,000 people'), p51=('Memorial', 'Two wars in seven years'), p52=('The vertical cities', 'Thirteen times more energy'), p53=('Above the clouds', '600 metres up'), p54=('The first town under the sea', '400 people, 11 cats'), p55=('Pandemic', 'The worst in the simulation'), p57=('Nairobi, East Africa', 'Doctor Achieng, 26'), p58=('The day the doors opened', 'Seven nations, one sea'), p60=('Mars', 'The first baby born on Mars'), p61=('Paris, France', 'What is left of the Eiffel Tower'), p62=('Iron pillar, Delhi', 'More than 6 tons, about 1,600 years old on day one'), p63=('The metal lab', 'Engineer Rao'), p64=('Low Earth orbit', '4 km long, one way'), p66=('The snow line', '226 years of peace end here'), p67=('The ship leaves', 'Nobody on board will see the end'), p68=('Inside the ship', 'Fields all the way round'), p70=('Himalayas', 'India moves about 4 cm every year'), p72=('The bridge', 'Six hundred and fifty years later'), p73=('Port of Mumbai', 'The same dock'), p75=('Delhi, India', 'The same street'), p76=('Indian Ocean', 'The North Star is changing'), p77=('Paris, France', 'A small museum'), p80=('Port of Mumbai', 'The old box on the wall'))
def rng_t(s, a=.35, b=None, D=9): return a, b or D - .15
def cards(s, t, D):
    """(sprite, t0, t1, x, y, side)  x,y in 1280x720 units"""
    o = []; R = lambda sp, a=.4, b=None, x=None, y=150: o.append((sp, a, min(b or D - .12, D - .12), x, y, 1)); L = lambda sp, a=.4, b=None, y=500: o.append((sp, a, min(b or D - .12, D - .12), 36, y, -1))
    if s in TAGS: L(tag(*TAGS[s]), .35, 3.9 if s != 'p62' else 4.6, 528)
    if s in NEW: [L(born(k, NM[k], sorted(BORN.values()).index(y) + 2, y), a + .1, a + 4.0 if s == 'p48' and i == 0 else None, 500) for i, (a, k, y) in enumerate(NEW[s])]
    if s == 'n07': xs = np.arange(1, 41); R(chart('FUEL USED IN INDIA (DAY 1 = 100%)', xs, np.interp(xs, [1, 3, 30, 40], [100, 100, 49, 38]), (day(s, t) - 1) / 39, '%', [(1, 'day 1'), (30, 'day 30'), (40, '40')]), .5)
    if s == 'n13': xs = np.arange(1, 366, 2); R(chart('OIL + FUEL LEFT', xs, [fuel_stock(x) for x in xs], (day(s, t) - 1) / 364, ' days', [(10, 'day 1'), (182, 'day 180'), (355, '365')]), .4)
    if s == 'n24': R(stat('LIVING ABROAD', M_(at(OUTP, year(s, t, D)[0])), 'Year 10 to year 25'), .5)
    if s == 'n29': R(stat('LIVING ABROAD', M_(at(OUTP, year(s, t, D)[0])), f'{100 - at(SET, 50):.0f}% of the empty land is still empty'), .5)
    if s == 'n31': R(stat('LIVING ABROAD', M_(at(OUTP, year(s, t, D)[0])), 'Europe today: about 740 million'), .5)
    if s == 'n34': R(bars('HELP FROM DELHI', [('Promised', '1 week', .08, GREEN), ('Arrives', '1 season', 1., RED)], sm(t, .7, 2.2)), .5)
    if s == 'n36': R(bars('WHERE PEOPLE LIVE', [('Outside India', M_(at(OUTP, 154)), 1., SAF), ('In India', M_(at(POP, 154) - at(OUTP, 154)), .362, BLUE)], sm(t, .7, 2.4)), .5)
    if s == 'p13': R(stat('WORLD POPULATION', M_(at(POP, year(s, t, D)[0])), '85% of the empty land is settled'), .5)
    if s == 'p18': R(stat('EMPTY LAND LEFT', f'{100 - at(SET, year(s, t, D)[0]):.0f}%', '', RED, RED), .5)
    if s == 'p20': R(stat('EMPTY LAND FILLED', up(132, t, .5, 2.6, lambda x: f'{x:.0f} million km²'), '250 years'), .5)
    if s == 'p20b': R(bars('ONE COUNTRY, FORTY TIMES ITS SIZE', [('India', '3.3 million km²', .025, BLUE), ('Land it filled', '132 million km²', 1., SAF)], sm(t, .7, 2.6)), .5)
    if s == 'p27': R(stat('YEAR 300 · PEOPLE LOST', '-' + up(95, t, .6, 2.6, lambda x: f'{x:.0f} million'), 'In one year', RED, RED), .5)
    if s == 'p34': R(stat('WORLD POPULATION', M_(at(POP, year(s, t, D)[0])), 'Year 400'), .5)
    if s == 'p34b': R(bars('PEOPLE ON EARTH', [('Today', '8.3 billion', 1., BLUE), ('Year 400', '4.7 billion', .566, SAF)], sm(t, .7, 2.4)), .5)
    if s == 'p36': R(stat('YEAR 417 · PEOPLE LOST', '-' + up(120, t, 6.8, 8.3, lambda x: f'{x:.0f} million'), '', RED, RED), 6.6)
    if s == 'p41': xs = np.arange(0, 501, 5); R(chart('ENERGY (DAY ONE = 100)', xs, [at(EN, x) for x in xs], sm(t, .6, D * .75), '', [(12, 'day 1'), (250, 'year 250'), (485, '500')], col=SAF), .5)
    if s == 'p46': R(stat('YEAR 523 · PEOPLE LOST', '-' + up(111, t, .8, 3.0, lambda x: f'{x:.0f} million'), 'The third war', RED, RED), .7, 5.6)
    if s == 'p51': R(stat('YEARS 624 AND 631 · PEOPLE LOST', '-' + up(198, t, 1.6, 3.6, lambda x: f'{x:.0f} million'), 'Two wars', RED, RED), .7)
    if s == 'p52': R(stat('ENERGY', 'x' + up(13, t, 4.6, 6.4, lambda x: f'{max(x, 1):.0f}'), 'Year 700 compared with day one'), 4.4)
    if s == 'p55': R(stat('YEAR 687 · PEOPLE LOST', '-' + up(205, t, 5.4, 7.2, lambda x: f'{x:.0f} million'), 'Pandemic', RED, RED), 5.2)
    if s == 'p59': R(stat('WITHOUT A WAR', up(119, t, 1.4, 3.6, lambda x: f'{x:.0f} years'), 'Population: 5.8 billion', GREEN), .5)
    if s == 'p66': R(stat('YEAR 857 · PEOPLE LOST', '-' + up(173, t, 3.6, 5.3, lambda x: f'{x:.0f} million'), '', RED, RED), 3.4)
    if s == 'p69': R(stat('WORLD POPULATION', M_(at(POP, year(s, t, D)[0])), 'Year 900'), .5)
    if s == 'p71': R(stat('YEARS 957 AND 958 · PEOPLE LOST', '-' + up(195, t, 5.5, 6.9, lambda x: f'{x:.0f} million'), 'Two winters', RED, RED), 5.3)
    if s == 'p74': R(stat('YEAR 1,000', M_(at(POP, 1000)), 'Nine nations · one in nine lives in India'), .5)
    if s == 'p74b': R(bars('PEOPLE ON EARTH', [('Last day of the old world', '8.3 billion', 1., BLUE), ('Year 1,000', '6.9 billion', .835, SAF)], sm(t, .7, 2.4)), .5)
    return o
PINS = dict(n02=[('MUMBAI', 72.4, 18.8, .5, 3.4, SAF), ('MARSEILLE', 5.4, 43.2, 1.6, 4.6, RED)], n10=[('THE GULF', 51.5, 25.6, 2.6, 6.8, SAF)], n21=[('THE GULF', 51.5, 25.6, .6, 2.6, SAF), ('EAST AFRICA', 39.5, -6.5, 1.8, 4.4, SAF), ('THAILAND', 100.5, 13.7, 5.0, 7.6, SAF)], n28=[('NAIROBI', 36.8, -1.3, 3.0, 9, SAF), ('CAIRO', 31.2, 30., 3.6, 7.4, SAF), ('BAGHDAD', 44.4, 33.3, 4.2, 6.6, SAF)], n34=[('DELHI', 77.2, 28.6, .5, 4.6, SAF), ('LYON', 4.8, 45.8, 1.4, 8.6, BLUE)], n38=[('PARIS', 2.3, 48.8, .5, 6.2, RED)], p05=[('MUMBAI', 72.9, 19.1, .4, 2.4, SAF), ('SUEZ', 32.5, 30.2, 2.6, 5.4, SAF), ('MARSEILLE', 5.3, 43.3, 4.6, 7.2, BLUE)], p41=[('ARABIAN DESERT', 47, 23, 4.8, 9.4, SAF)], p56=[('NAIROBI', 36.8, -1.3, .5, 6.6, GREEN)], p82=[('PARIS', 2.3, 48.8, .3, 4.1, BLUE), ('MUMBAI', 72.9, 19.1, .3, 4.1, SAF)], p83=[('PARIS', 2.3, 48.8, 0, 2.5, BLUE), ('MUMBAI', 72.9, 19.1, 0, 2.5, SAF)], p29=[('GANGES', 83, 25.3, .8, 3.4, BLUE), ('NILE', 31.8, 19.4, 4.4, 8.6, BLUE), ('DANUBE', 20.5, 44.8, 5.6, 8.6, BLUE)])
CAMS = json.load(open(HERE + '/cams30.json')) if os.path.exists(HERE + '/cams30.json') else {}
class Spl0:
    def __init__(s, t, y):
        s.t, s.y = np.array(t, float), np.array(y, float); n = len(t); h = np.diff(s.t); A = np.zeros((n, n)); B = np.zeros_like(s.y); A[0, 0] = A[-1, -1] = 1
        for i in range(1, n - 1): A[i, i - 1], A[i, i], A[i, i + 1] = h[i - 1], 2 * (h[i - 1] + h[i]), h[i]; B[i] = 6 * ((s.y[i + 1] - s.y[i]) / h[i] - (s.y[i] - s.y[i - 1]) / h[i - 1])
        s.m, s.h = np.linalg.solve(A, B), h
    def __call__(s, t): i = int(np.clip(np.searchsorted(s.t, t) - 1, 0, len(s.h) - 1)); h = s.h[i]; a = (s.t[i + 1] - t) / h; b = (t - s.t[i]) / h; return a * s.y[i] + b * s.y[i + 1] + ((a ** 3 - a) * s.m[i] + (b ** 3 - b) * s.m[i + 1]) * h * h / 6
sph = lambda lo, la, r=100.: r * np.array([math.cos(math.radians(la)) * math.cos(math.radians(lo)), math.cos(math.radians(la)) * math.sin(math.radians(lo)), math.sin(math.radians(la))])
_s = {}
def proj(s, t, lo, la, r=101.):
    if s not in _s: k = CAMS[SH[s][1]]; _s[s] = Spl0([a for a, _ in k], [(*b[:2], math.log(b[2]), *b[3:]) for _, b in k])
    lo0, la0, h, ti, hd = _s[s](t * SH[s][5]); h = math.exp(h); P = sph(lo0, la0, 1.); e = np.array([-math.sin(math.radians(lo0)), math.cos(math.radians(lo0)), 0]); n = np.cross(P, e); fw = n * math.cos(math.radians(hd)) + e * math.sin(math.radians(hd)); ti = math.radians(ti); pos = P * 100 + (P * math.cos(ti) - fw * math.sin(ti)) * h; up_ = fw * math.cos(ti) + P * math.sin(ti)
    p = sph(lo, la, r); f = P * 100 - pos; f /= np.linalg.norm(f); x = np.cross(f, up_); x /= np.linalg.norm(x); u = np.cross(x, f); v = p - pos; z = v @ f; k = 32 / 36 * W; return W / 2 + k * (v @ x) / z, H / 2 - k * (v @ u) / z, (p / np.linalg.norm(p)) @ (pos - p) > 8
def overlay(fr, s, t):
    f0, f1 = SH[s][2:4]; D = (f1 - f0) / 60; T = f0 / 60 + t; h = hud(s, t, D); paste(fr, h, W / 2 - h.shape[1] / 2, 16)
    for n, lo, la, a, b, col in PINS.get(s, []):
        if a <= t < min(b, D): x, y, v = proj(s, t, lo, la); sp = pin(n, col); sc = max(.05, back((t - a) / .3)) if a > 0 else 1.; ed = 60; x_in = -40 < x < W + 40 and 150 < y < H + 30; (v and x_in) and paste(fr, sp, min(max(x, sp.shape[1] / 2 + 12), W - sp.shape[1] / 2 - 12) - sp.shape[1] * sc / 2, min(max(y, 262), 900) - sp.shape[0] * sc, (min(1, (t - a) / .12) if a > 0 else 1.) * (1 - sm(t, min(b, D) - .2, min(b, D)) if b < D - .05 else 1), sc)
    for sp, a, b, x, y, side in cards(s, t, D):
        if a <= t < b: q = back((t - a) / .4); e = sm(t, b - .25, b); x = 1280 - 36 - sp.shape[1] / K + 8 if x is None else x; paste(fr, sp, (x + side * (1 - q) * 150) * K, y * K, min(1, (t - a) / .2) * (1 - e))
    if s == 'p83': pass
    for t0, k in VOZ['v']:
        if t0 - .05 <= T < t0 + VOZ['d'][k][0] + .4 and f0 / 60 - .01 <= t0 < f1 / 60:
            C, d = CH(k); e = t0 + d + .18
            nxt = [a for a, q in VOZ['v'] if a > t0]; e = min(e, nxt[0]) if nxt else e
            for i, (a, tx) in enumerate(C):
                a += t0; b = t0 + C[i + 1][0] if i + 1 < len(C) else e
                if a <= T < b: sp = cap(tx); sc = .95 + .05 * back((T - a) / .14); paste(fr, sp, W / 2 - sp.shape[1] * sc / 2, 1000 - sp.shape[0] * sc / 2, min(1, (T - a) / .08 + .3) * (1 - sm(T, e - .12, e) if i + 1 == len(C) else 1), sc)
_ch = {}
def CH(k): return _ch.setdefault(k, chunks(k))
def post(fr, s):
    if 'map' in SH[s][0]: q = cv2.resize(fr, (W // 4, H // 4), interpolation=cv2.INTER_AREA); g = cv2.GaussianBlur(np.maximum(q - 150, 0), (0, 0), 7); fr += cv2.resize(g, (W, H)) * .35
    return fr
class Clip:
    """60 fps map clips are read as they are; 30 fps clips (even frames) get their odd frames by optical flow"""
    def __init__(c, p, s):
        c.c = cv2.VideoCapture(p); c.n = int(c.c.get(7)); c.s = s; N = SH[s][3] - SH[s][2]; c.full = c.n >= N; assert c.full or c.n == N // 2 + 1, (s, c.n, N); c.pos = -1; c.buf = {}
    def raw(c, i):
        if i in c.buf: return c.buf[i]
        if i != c.pos + 1: c.c.set(1, i)
        ok, im = c.c.read(); assert ok, (c.s, i); c.pos = i; c.buf = {k: v for k, v in c.buf.items() if k >= i - 1}; c.buf[i] = im; return im
    def get(c, f):
        if c.full: im = c.raw(f)
        elif f % 2 == 0: im = c.raw(f // 2)
        else: import interp; a = c.raw(f // 2); im = interp.mid(a, c.raw(f // 2 + 1))
        return post(im[:, :, ::-1].astype(np.float32), c.s)
def main():
    if sys.argv[1] == '--still':
        s, p, t, o = sys.argv[2:6]; f = int(float(t) * 60); N = SH[s][3] - SH[s][2]
        if p.endswith(('.jpg', '.png')): im = cv2.resize(cv2.imread(p), (W, H), interpolation=cv2.INTER_CUBIC)[:, :, ::-1].astype(np.float32)
        else: im = Clip(p, s).get(min(f, N - 1))
        overlay(im, s, f / 60); cv2.imwrite(o, im.clip(0, 255).astype(np.uint8)[:, :, ::-1]); return
    s, p, o = sys.argv[1:4]; N = SH[s][3] - SH[s][2]; a, b = map(int, sys.argv[4:6]) if len(sys.argv) > 5 else (0, N); C = Clip(p, s)
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '60', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', o], stdin=subprocess.PIPE)
    for f in range(a, b): im = C.get(f); overlay(im, s, f / 60); ff.stdin.write(im.clip(0, 255).astype(np.uint8).tobytes())
    ff.stdin.close(); assert ff.wait() == 0; print('frames', s, b - a, flush=True)
if __name__ == '__main__': main()
