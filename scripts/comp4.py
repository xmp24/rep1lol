# comp4.py - counter, cards, pins and captions of the 4 previews + 30->60 fps.  comp4.py SHOT CLIP OUT.mp4 a b | --still SHOT IMG t OUT.jpg
from ui4 import *
SH = json.load(open(HERE + '/shots4.json')); VZ = json.load(open(HERE + '/voz4.json')); CAMS = json.load(open(HERE + '/cams4.json')); SD = next(d for d in (HERE + '/../sim/', '/home/claude/sim4/sim/') if os.path.isdir(d)); VID = {k: v for v, L in VZ['v'].items() for _, k in L}; T0 = {k: t for v, L in VZ['v'].items() for t, k in L}
S_ = {n: {k: np.array([float(r[k] or 0) for r in R]) for k in R[0] if k != 'event'} for n in ('world', 'one', 'usa', 'indo') for R in [list(csv.DictReader(open(SD + n + '.csv')))]}
at = lambda n, k, y: float(np.interp(y, np.arange(1, len(S_[n][k]) + 1), S_[n][k])); TEAL, GOLD, PUR = (20, 140, 150), (222, 150, 20), (128, 84, 176); ACC = dict(W=TEAL, O=GOLD, U=BLUE, P=RED); TB = dict(W=(140, 235, 235), O=(255, 215, 120), U=(160, 200, 255), P=(255, 170, 160))
# years of each shot (from, to)
Y = dict(w03=1, w04=23, w05=(23, 88), w06=90, w07=120, w08=(200, 214), w09=214,
 u03=1, u04=1, u05=(1, 4), u06=1, u07=(1, 19), u08=20, u09=(20, 34), u10=34, u11=40, u12=(40, 51), u13=52, u14=52, u15=52, u16=53, u17=(53, 60), u18=(61, 70), u18b=70, u19=71, u20=(72, 88), u20b=88, u21=88, u22=88, u23=89, u24=89, u25=(89, 97), u26=98, u27=118, u28=118, u29=118, u30=118, u31=118,
 p04=1, p05=(1, 10), p06=(10, 15), p06b=(15, 31), p07=(15, 19), p08=24, p09=23, p10=(24, 30), p10b=(30, 40), p11=40, p12=47, p12c=47, p13=47, p14=47, p15=(47, 56), p16=50, p17=57, p18=(57, 65), p19=66, p20=(66, 80), p21=82, p22=97, p23=97, p24=(97, 111), p25=111, p26=111, p27=112)
def yr(s, t, D):
    v = Y.get(s, Y.get(s.rstrip('b'), Y.get(s.rstrip('c'), 1))); return float(v) if not isinstance(v, tuple) else v[0] + (v[1] - v[0]) * sm(t, .4, D * .8)
def num(x, v): return f'{int(round(x)):,}' if v != 'P' else f'{int(round(x)):,}'.replace(',', '.')
def hud(s, t, D):
    v = VID[s]
    if v == 'O':
        d = 100 if s == 'o08' else 1; night = s == 'o01' or (s == 'o02' and t < .6); u = sm(t, .2, 3.4) if s == 'o02' else (0 if s == 'o01' else 1); n = max(1, round(195 - 194 * u)); a, b = ('TONIGHT', '23:59') if s == 'o01' and t < WT('o01', 'midnight') else ('MIDNIGHT', '00:00') if s == 'o01' else ('DAY', str(d)); l2, v2 = 'WORLD POPULATION' if n > 1 else 'PEOPLE IN THIS COUNTRY', num(at('one', 'population', d), v); l3, v3, q = 'COUNTRIES', str(n), d / 365
    else:
        y = yr(s, t, D); n = dict(W='world', U='usa', P='indo')[v]; first = s in ('w01', 'w02', 'u01', 'u02', 'p01', 'p02', 'p03', 'p03b'); a, b = ('TAHUN' if v == 'P' else 'YEAR', num(int(y + 1e-6), v)); q = y / 1000; pop = at(n, 'population', y) if not first else dict(W=8.3e9, U=342.3e6, P=287e6)[v]; v2 = num(pop, v); l2 = dict(W='WORLD POPULATION', U='PEOPLE IN THE USA', P='PENDUDUK INDONESIA')[v]
        if first: a, b = ('TAHUN' if v == 'P' else 'YEAR'), '0'
        if v == 'W': l3, v3 = 'SEA LEVEL', f"+{at(n, 'sea_m', y):.2f} m"
        if v == 'U': l3, v3 = ('STARS ON THE FLAG', '49' if s == 'u31' and t > WT('u31', 'comes') + .3 else '50')
        if v == 'P': l3, v3 = 'TINGGAL DI JAWA', f"{at(n, 'java_pct', y):.0f}%"
    def mk():
        c = panel(660, 62, None, k=HK); c.rr((8, 5, 150, 67), 9, INK + (255,)); c.rect((130, 5, 150, 67), INK + (255,)); c.t((79, 12), a, 'Bold', 13, TB[v], 'ma'); c.t((79, 26), b, 'Bold', 32, (255, 255, 255), 'ma'); c.t((168, 13), l2, 'Bold', 13, GR); c.t((168, 30), v2, 'Bold', 27, INK); c.rect((431, 16, 432, 56), (215, 207, 190)); c.t((450, 13), l3, 'Bold', 13, ACC[v]); c.t((450, 30), v3, 'Bold', 27, INK); c.rr((8, 70, 668, 75), 2, (255, 255, 255, 130)); c.rr((8, 70, 8 + max(5, 660 * q), 75), 2, ACC[v] + (255,)); return c
    return sprite(('hud', a, b, v2, v3, l3, l2, round(q, 3)), mk)
WEAK = set('a an the of in to and or for from with by at on is are was it its that this than your his her their who as but if so di ke dari dan yang itu ini tapi dalam oleh untuk sudah masih akan dengan pada para'.split())
def WT(s, w, n=0):
    """scene second at which word w is said"""
    L = [a for x, a in VZ['d'][s][1] if x.lower().strip('.,?!') == w.lower()]; return L[n] + T0[s] - SH[s][2] / 60
def chunks(k):
    d, W_, _ = VZ['d'][k]; w = [x for x, _ in W_]; T = [a for _, a in W_]; o, st = [], 0
    for i in range(1, len(w)):
        s = ' '.join(w[st:i]); e = w[i - 1][-1]; full = len(s) + 1 + len(w[i]) > 36
        if full or e in '.?!:' or (e == ',' and len(s) > 17):
            j = i
            if full and e not in '.?!:,':
                while j - 1 > st + 1 and w[j - 1].lower() in WEAK: j -= 1
            o.append((st, j)); st = j
    o.append((st, len(w))); R = []
    for a, b in o:
        if R and len(' '.join(w[a:b])) < 9 and w[a - 1][-1] not in '.?!' and len(' '.join(w[R[-1][0]:b])) < 44: R[-1] = (R[-1][0], b)
        else: R.append((a, b))
    return [(T[a], ' '.join(w[a:b])) for a, b in R], d
TAGS = dict(w03=('A maternity ward', 'One of thousands, one morning'), w04=('Lagos, Nigeria', 'Year 23'), w06=('A primary school', '900 desks, one student'), w07=('A flooded old town', 'Year 120'), o03=('A border crossing', 'Day 1'), o04=('New York', '193 members, 0 flags'), o05=('A tank depot', 'Nobody left to fight'), o07=('The first election', 'Page 1 of 1'), o08=('An ordinary street', 'Day 100'),
 u03=('Kansas-Missouri line', "June Keller's house"), u04=('Near Atlanta, Georgia', 'The Crypt of Civilization, a real room'), u06=('Lake Mead, Nevada and Arizona', 'Real record low: August 2026'), u08=('Phoenix, Arizona', 'Simulation, year 20'), u09=('Interstate 40', 'Simulation, year 34'), u11=('Buffalo, New York', 'Year 40'), u13=('Old River, Louisiana', 'Simulation, year 52'), u15=('New Orleans, Louisiana', 'Nine days later'), u16=('Eastern Kansas', 'Year 53'), u18=('Miami, Florida', 'High tide'), u20=('Oregon coast', 'Last big one: January 26, 1700'), u22=('Portland, Oregon', 'Year 88'), u23=('A school gym in Portland', 'Three states, one table'), u26=('The desert', 'Year 98'), u27=('Kansas-Missouri line', "June's house, year 118"), u30=("Cal's front yard", 'Two countries, one lawn'),
 p03=('Borobudur, Jawa Tengah', 'Dibangun sekitar abad ke-9'), p04=('Pesisir Jakarta Utara', 'Hari Sari lahir'), p06=('Tanggul laut raksasa', 'Rencana nyata: 535 km'), p07=('Nusantara, Kalimantan Timur', 'Target 2045: 1,9 juta orang'), p09=('Rumah Sari', 'Tahun 23'), p10=('Selat Sunda', 'Anak Krakatau'), p12=('Selat Sunda, 02.00', 'Simulasi, tahun 47'), p14=('Perbukitan Banten', 'Pagi setelahnya'), p16=('Pelabuhan Tanjung Priok', 'Simulasi, tahun 50'), p17=('Balikpapan, Kalimantan Timur', 'Warung Sari'), p19=('Pasar Balikpapan', 'Tahun 66'), p21=('Kepulauan Seribu', 'Kampung yang mengapung'), p22=('Jembatan Selat Sunda', 'Simulasi, tahun 97'), p23=('Peresmian jembatan', 'Sari, 96 tahun'), p26=('Danau Toba, Sumatra Utara', 'Kaldera supervulkan'), p27=('Danau Toba', 'Simulasi, tahun 112'))
def flag50(q):
    q = round(q, 2)
    def mk():
        c = panel(430, 262, BLUE); x0, y0, w, h = 30, 44, 386, 204; c.t((30, 15), 'THE FLAG', 'Bold', 17, GR); [c.rect((x0, y0 + h * i / 13, x0 + w, y0 + h * (i + 1) / 13), ((178, 34, 52) if i % 2 == 0 else (250, 250, 250)) + (255,)) for i in range(13)]; c.rect((x0, y0, x0 + w * .4, y0 + h * 7 / 13), (45, 50, 100, 255)); n = 0
        for r in range(9):
            for j in range(6 if r % 2 == 0 else 5):
                x = x0 + w * .4 * ((2 * j + 1 + r % 2) / 12); y = y0 + h * 7 / 13 * (r + 1) / 10; n += 1; k = 1.; al = 255
                if n == 28: k = 1 + 2.4 * min(1, q * 2.2); y += 150 * max(0, q - .35) ** 1.6 * 2; al = int(255 * (1 - sm(q, .7, 1)))
                R_ = 5.2 * k; P = [(x + (R_ if a % 2 == 0 else R_ * .4) * math.sin(math.pi * a / 5 + q * 3 * (n == 28)), y - (R_ if a % 2 == 0 else R_ * .4) * math.cos(math.pi * a / 5 + q * 3 * (n == 28))) for a in range(10)]; c.poly(P, ((255, 200, 60) if n == 28 and q > .02 else (255, 255, 255)) + (al,))
        return c
    return sprite(('flag50', q), mk)
up = lambda v, t, a, b, f: f(v * sm(t, a, b)); id_ = lambda x, d=1: f'{x:.{d}f}'.replace('.', ',')
def cards(s, t, D):
    o = []; R = lambda sp, a=.4, b=None, y=150: o.append((sp, a, min(b or D - .12, D - .12), None, y, 1)); L = lambda sp, a=.4, b=None, y=500: o.append((sp, a, min(b or D - .12, D - .12), 36, y, -1)); v = VID[s]; q = lambda a, d=2.0: sm(t, a, a + d)
    if s in TAGS: L(tag(*TAGS[s], col=ACC[v]), .3, 3.8, 528)
    if s == 'w03': a = WT(s, 'Three'); R(stat('BORN TODAY', up(362000, t, a, a + 2.0, lambda x: f'{x:,.0f}'), 'About 4 every second', TEAL), a - .1)
    if s == 'w04': R(bars('PEOPLE ON EARTH, 2050', [('Living in Africa', '1 in 4', .25, TEAL), ('Everywhere else', '3 in 4', .75, GR)], q(.6, 1.4)), .4, None, 440)
    if s == 'w05': xs = np.arange(1, 121); R(chart('WORLD POPULATION (BILLIONS)', xs, [at('world', 'population', x) / 1e9 for x in xs], .14 + .60 * sm(t, .4, D * .8), ' billion', [(5, 'year 1'), (58, 'year 58'), (114, '120')], y0=7.6, col=TEAL, dec=1), .3)
    if s == 'w06': a = WT(s, 'nine'); R(bars('STUDENTS IN THIS SCHOOL', [('Year 40', '900', 1., TEAL), ('Year 90', '1', .012, RED)], sm(t, a, a + 1.4)), a - .1)
    if s == 'w07': R(stat('SEA LEVEL', f"+{at('world', 'sea_m', 120) * sm(t, .6, 2.6):.2f} m", 'Simulation, year 120', TEAL), .5)
    if s == 'w08': a = WT(s, 'half'); R(stat('LIGHTS ON', f'{100 - 52 * sm(t, a, a + 2.4):.0f}%', 'Year 214', RED, RED), a - .1)
    if s == 'o05': a = WT(s, 'three'); R(stat('SPENT ON ARMIES IN 2025', '$' + up(2.9, t, a - .6, a + .8, lambda x: f'{x:.1f} trillion'), 'Source: SIPRI', GOLD), a - .7)
    if s == 'o06': a = WT(s, 'thirty-three'); R(stat('CITIES THAT WANT TO BE THE CAPITAL', f'{int(33 * np.clip((t - 2.6) / 3.8, 0, 1))}', 'Day 1', GOLD), 2.4)
    if s == 'o07': R(stat('VOTERS', up(5.9, t, .5, 2.0, lambda x: f'{x:.1f} billion'), 'Everyone over 18, estimate', GOLD), .3)
    if s == 'u05': R(bars('AMERICANS PER YEAR, AROUND 2030', [('Deaths', 'more', 1., RED), ('Births', 'fewer', .965, BLUE)], q(WT(s, 'more') - .3, 1.2)), WT(s, 'more') - .4)
    if s == 'u06b': L(stat('DEPEND ON THE COLORADO RIVER', up(40, t, .4, 1.8, lambda x: f'{x:.0f} million'), 'people', BLUE), .2, None, 600)
    if s == 'u09': R(stat('LEFT THE SOUTHWEST', up(at('usa', 'left_southwest', 34), t, .4, 3.2, lambda x: f'{x:.1f} million'), 'Simulation, years 19 to 34', RED, RED), .3)
    if s == 'u10': a = WT(s, 'fifth'); R(stat('FRESH SURFACE WATER ON EARTH', '1/5', 'In the Great Lakes', BLUE), a - .3)
    if s == 'u11b': R(stat('OFFERS FOR ONE HOUSE', f'{int(11 * np.clip((t - WT(s, "eleven") + .2) / .9, 0, 1))}', '', BLUE), WT(s, 'eleven') - .3)
    if s == 'u12': R(stat('HELD IN PLACE BY', 'a few gates', 'Old River Control, Louisiana', BLUE), WT(s, 'steel') - .4)
    if s == 'u17': R(bars('PEOPLE BY REGION (MILLIONS)', [(n, f"{at('usa', k, 60):.0f}", at('usa', k, 60) / 100, c) for n, k, c in (('The lakes', 'lakes', BLUE), ('The coast', 'coast', GOLD), ('The plains', 'plains', GREEN), ('The desert', 'southwest', RED), ('The Pacific', 'pacific', TEAL))], q(2.8, 3.6)), 2.6)
    if s == 'u20': R(stat('LAST GIANT EARTHQUAKE', '1700', 'January 26, about magnitude 9', RED), WT(s, 'January') - .4)
    if s == 'u20b': R(stat('SHAKING', f'{int(max(0, t - 1.6) * 62) // 60}:{int(max(0, t - 1.6) * 62) % 60:02d}', 'minutes', RED, RED), 1.4)
    if s == 'u25': R(stat('BLOCKS', f'{1 + sum(t > WT(s, w) for w in ("lakes", "coast", "plains", "desert"))}', 'None of them is a country. Yet.', BLUE), .3)
    if s == 'u31': a = WT(s, 'star') - .1; R(flag50(np.clip((t - a) / 1.7, 0, 1)), .5)
    if s == 'p05': a = WT(s, 'tiga'); R(stat('TANAH TURUN', up(3.5, t, a, a + 1.4, lambda x: id_(x) + ' cm'), 'per tahun, Jakarta Utara', RED, RED), a - .2)
    if s == 'p06b': R(bars('TANGGUL', [('Rencana', '535 km', 1., GR), ('Tahun ke-31', 'selesai', sm(t, .5, D * .8), RED)], 1.), .3)
    if s == 'p08': R(bars('PENDUDUK, TAHUN 24', [('Jawa', id_(at('indo', 'java_pct', 24), 0) + '%', at('indo', 'java_pct', 24) / 100, RED), ('Semua pulau lain', id_(100 - at('indo', 'java_pct', 24), 0) + '%', 1 - at('indo', 'java_pct', 24) / 100, BLUE)], q(1.0, 1.6)), .8)
    if s == 'p10b': xs = np.arange(1, 48); R(chart('TINGGI ANAK KRAKATAU (METER)', xs, [min(110 + 6.1 * (x + 8), 390) - 55 * 0 for x in xs], sm(t, .5, D * .8) * .84 + .02, ' m', [(3, 'tahun 1'), (24, '24'), (45, '47')], y0=50), .3)
    if s == 'p11': a = WT(s, 'lima'); R(stat('TERDENGAR SAMPAI', up(4800, t, a - .4, a + 1.2, lambda x: f'{x:,.0f} km'.replace(',', '.')), 'Letusan Krakatau, 1883', RED), a - .5)
    if s == 'p12b': a = .3; R(stat('WAKTU SEJAK SIRENE', f'{int(40 * sm(t, .6, D * .75))} menit', '', RED, RED), a)
    if s == 'p15': R(stat('PINDAH DARI JAWA', up(at('indo', 'moved_10y', 56), t, WT(s, 'Tiga') - .4, WT(s, 'Tiga') + 1.8, lambda x: f'{x:.0f} juta'), 'Dalam sepuluh tahun', RED), WT(s, 'Tiga') - .5)
    if s == 'p18': R(stat('BAHASA DAERAH', up(700, t, 2.6, 4.2, lambda x: f'{x:.0f}+'), 'Data nyata', RED), 2.4)
    if s == 'p20': a = WT(s, 'Lebih'); R(stat('PULAU YANG HILANG', '-' + up(17380 - at('indo', 'islands', 80), t, a - .4, a + 2.2, lambda x: f'{x:,.0f}'.replace(',', '.')), 'Simulasi, tahun 80', RED, RED), a - .5)
    if s == 'p24': R(bars('PENDUDUK, TAHUN 111', [('Jawa', id_(at('indo', 'java_pct', 111), 0) + '%', at('indo', 'java_pct', 111) / 100, RED), ('Semua pulau lain', id_(100 - at('indo', 'java_pct', 111), 0) + '%', 1 - at('indo', 'java_pct', 111) / 100, BLUE)], q(4.6, 1.6)), 4.4)
    if s == 'p26': a = WT(s, 'tujuh'); R(stat('LETUSAN TOBA', '74.000', 'tahun lalu', RED), a - .3)
    return o
PINS = dict(o01=[('PARIS', 2.3, 48.8, 0, 0, GOLD)], w02=[('?', 20, 13, 1.7, 9, TEAL), ('?', 46, 23, 2.2, 9, TEAL), ('?', -3, -21, 2.7, 9, RED)], u07=[('PHOENIX', -112.1, 33.4, 2.6, 9, RED), ('LAKE MEAD', -114.4, 36.2, .5, 5, BLUE)], u10=[('GREAT LAKES', -86.6, 44.0, 3.6, 9, BLUE)], u12=[('OLD RIVER', -91.6, 31.1, 5.6, 9, RED)], u14=[('OLD COURSE', -90.4, 30.0, 1.0, 5.4, GR), ('NEW COURSE', -91.6, 30.2, 2.0, 9, BLUE)], u19=[('MIAMI', -80.3, 25.8, .8, 7, BLUE)], u21=[('PORTLAND', -122.7, 45.5, 1.0, 9, RED), ('SEATTLE', -122.3, 47.6, 1.4, 9, RED)], u24=[('OREGON', -120.6, 44.0, .8, 9, TEAL), ('WASHINGTON', -120.3, 47.4, .5, 9, TEAL), ('CALIFORNIA', -119.6, 37.0, 1.1, 9, TEAL)], u25=[('PACIFIC', -120.5, 41, .1, 3, TEAL), ('LAKES', -88, 43, 3.1, 9, BLUE), ('COAST', -83.5, 33, 3.9, 9, GOLD), ('PLAINS', -99, 41.5, 4.7, 9, GREEN), ('DESERT', -111, 36.5, 5.5, 9, RED)], u29=[("JUNE'S HOUSE", -94.61, 38.75, 4.6, 9, RED), ('PLAINS', -96.6, 38.6, 1.2, 9, GREEN), ('LAKES', -92.9, 38.9, 2.6, 9, BLUE)],
 p02=[('JAWA', 110.2, -7.2, 3.6, 9, RED)], p05=[('JAKARTA', 106.85, -6.15, 1.4, 9, RED)], p08=[('JAWA', 110.2, -7.2, 3.4, 9, RED)], p11=[('KRAKATAU', 105.42, -6.1, .3, 4.5, RED), ('ALICE SPRINGS', 133.9, -23.7, 7.6, 12, GR)], p13=[('KRAKATAU', 105.42, -6.1, .2, 3, RED), ('JAKARTA', 106.85, -6.15, 1.4, 9, BLUE)], p15=[('BALIKPAPAN', 116.85, -1.25, 3.2, 9, GREEN), ('MAKASSAR', 119.4, -5.1, 3.8, 9, PUR), ('PAPUA', 138, -4, 4.6, 9, TEAL)], p24=[('JEMBATAN', 105.8, -5.95, 1.0, 3.6, RED), ('KOTA BARU', 116.7, -1, 3.2, 7, GREEN)], p25=[('DANAU TOBA', 98.85, 2.75, 3.2, 9, BLUE)]); PINS.pop('o01'); PINS['p12c'] = [('KRAKATAU', 105.42, -6.1, .1, 1.5, RED), ('LAMPUNG', 104.9, -4.6, 1.0, 9, GR), ('BANTEN', 106.3, -7.2, 1.7, 9, GR)]
_s = {}
def proj(s, t, lo, la, D, r=100.8):
    if s not in _s:
        k = CAMS[s]; g = lambda b: (*b[:2], math.log(b[2]), *b[3:]); a, b = [x for x, _ in k], [g(y) for _, y in k]
        if len(k) == 2: a, b = [0, .5, 1], [b[0], tuple(np.mean(b, 0)), b[1]]
        _s[s] = Spl0(a, b)
    lo0, la0, h, ti, hd = _s[s](min(t / D, 1)); h = math.exp(h); P = sph(lo0, la0, 1.); e = np.array([-math.sin(math.radians(lo0)), math.cos(math.radians(lo0)), 0]); n = np.cross(P, e); fw = n * math.cos(math.radians(hd)) + e * math.sin(math.radians(hd)); ti = math.radians(ti); pos = P * 100 + (P * math.cos(ti) - fw * math.sin(ti)) * h; up_ = fw * math.cos(ti) + P * math.sin(ti)
    p = sph(lo, la, r); f = P * 100 - pos; f /= np.linalg.norm(f); x = np.cross(f, up_); x /= np.linalg.norm(x); u = np.cross(x, f); v = p - pos; z = v @ f; k = 32 / 36 * W; return W / 2 + k * (v @ x) / z, H / 2 - k * (v @ u) / z, (p / np.linalg.norm(p)) @ (pos - p) > min(8, h * .2)
_ch = {}
def overlay(fr, s, t):
    D = SH[s][4]; h = hud(s, t, D); paste(fr, h, W / 2 - h.shape[1] / 2, 16)
    for n, lo, la, a, b, col in PINS.get(s, []):
        b = min(b, D)
        if a <= t < b:
            x, y, v = proj(s, t, lo, la, D); sp = pin(n, col); sc = max(.05, back((t - a) / .3))
            if v and -40 < x < W + 40 and 150 < y < H + 30: paste(fr, sp, min(max(x, sp.shape[1] / 2 + 12), W - sp.shape[1] / 2 - 12) - sp.shape[1] * sc / 2, min(max(y, 262), 930) - sp.shape[0] * sc, min(1, (t - a) / .12) * (1 - sm(t, b - .2, b) if b < D - .05 else 1), sc)
    for sp, a, b, x, y, side in cards(s, t, D):
        if a <= t < b: q = back((t - a) / .4); e = sm(t, b - .25, b); x = 1280 - 36 - sp.shape[1] / K + 8 if x is None else x; paste(fr, sp, (x + side * (1 - q) * 150) * K, y * K, min(1, (t - a) / .2) * (1 - e))
    C, d = _ch.setdefault(s, chunks(s)); t0 = T0[s] - SH[s][2] / 60; e = d + .12
    for i, (a, tx) in enumerate(C):
        a += t0; b = t0 + (C[i + 1][0] if i + 1 < len(C) else e)
        if a <= t < b: sp = cap(tx); sc = .95 + .05 * back((t - a) / .14); paste(fr, sp, W / 2 - sp.shape[1] * sc / 2, 1000 - sp.shape[0] * sc / 2, min(1, (t - a) / .08 + .3), sc)
def post(fr, s):
    if SH[s][0] == 'm': q = cv2.resize(fr, (W // 4, H // 4), interpolation=cv2.INTER_AREA); g = cv2.GaussianBlur(np.maximum(q - 150, 0), (0, 0), 7); fr += cv2.resize(g, (W, H)) * .35
    return fr
class Clip:
    def __init__(c, p, s): c.c = cv2.VideoCapture(p); c.n = int(c.c.get(7)); c.s = s; N = SH[s][3] - SH[s][2]; c.full = c.n >= N; assert c.full or c.n == N // 2 + 1, (s, c.n, N); c.pos = -1; c.buf = {}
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
    if sys.argv[1] == '--still': s, p, t, o = sys.argv[2:6]; im = post(cv2.resize(cv2.imread(p), (W, H), interpolation=cv2.INTER_CUBIC)[:, :, ::-1].astype(np.float32), s); overlay(im, s, float(t)); cv2.imwrite(o, im.clip(0, 255).astype(np.uint8)[:, :, ::-1], [1, 88]); return
    s, p, o = sys.argv[1:4]; a, b = map(int, sys.argv[4:6]); C = Clip(p, s); ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '60', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-maxrate', '18M', '-bufsize', '30M', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', o], stdin=subprocess.PIPE)
    for f in range(a, b): im = C.get(f); overlay(im, s, f / 60); ff.stdin.write(im.clip(0, 255).astype(np.uint8).tobytes())
    ff.stdin.close(); assert ff.wait() == 0
if __name__ == '__main__': main()
