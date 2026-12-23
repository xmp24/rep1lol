# comp7.py - counter, cards and pins of USA, 1,000 years (long; machinery of comp4)
import comp4 as C; from comp4 import *
import guion as GU
TOT = max(v[3] for v in SH.values()); ORD = [k for _, k in VZ['v']['O']]; IX = {k: i for i, k in enumerate(ORD)}
Y_ = dict(h01=1, h02=1, h03=20, h04=88, h05=52, h06=119, h07=(118, 300), h08=412, h09=412, h10=1, h11=1000, h12=(1, 1000),
 q001=119, q004=119, q005=119, q006=122, q007=126, q008=128, q009=130, q010=133, q011=135, q012=138, q013=(140, 150), q014=150, q015=150, q016=150, q017=150, q018=150, q019=154, q020=156, q022=158, q023=160, q024=160, q026=161, q029=161, q030=(180, 206), q031=206, q032=208, q033=(212, 240), q034=250, q035=(255, 298), q036=300, q037=300, q040=300, q042=300, q043=300, q044=300, q045=300, q046=300, q047=302, q048=(305, 325), q049=326, q050=330, q051=333, q052=345, q054=(345, 412), q055=412, q056=413, q057=414, q058=415, q059=416, q062=418, q063=500, q064=510, q066=550, q067=560, q068=575, q070=600, q071=630, q073=650, q074=651, q075=688, q086=702, q087=703, q088=(703, 713), q089=720, q090=740, q092=760, q093=790, q094=(800, 890), q095=895, q096=895, q098=895, q091=900, q110=1000)
_d = {}; cur = 1
for k in ORD:
    v = Y_.get(k)
    if k[0] == 'u': _d[k] = {'u06': 4, 'u06b': 4, 'u07': (4, 19)}.get(k, C.Y.get(k, C.Y.get(k.rstrip('b'), 1))); continue
    cur = v if v is not None else (cur[1] if isinstance(cur, tuple) else cur); _d[k] = cur
def yr7(s, t, D): v = _d[s]; return v if not isinstance(v, tuple) else v[0] + (v[1] - v[0]) * sm(t, .3, D * .85)
KS = [(0, 20), (1.6, 20), (3.2, 20), (5.2, 7), (5.8, 7), (7.9, 1)]
def stars7(s, t, y):
    if s[0] == 'u': return 49 if s == 'u31' and t > WT('u31', 'comes') + .3 else 50
    if s == 'q054': return int(round(np.interp(t, *zip(*KS))))
    if s == 'h12': return 50
    if s == 'h07': return int(50 - 30 * sm(t, .2, SH[s][4] - .2))
    if s in ('h08', 'h09'): return 1
    if s == 'q086': return 1 + int(60 * sm(t, 9.4, 12.2))
    if IX[s] > IX['q086']: return 61
    if IX[s] >= IX['q054']: return 1
    return max(20, int(at('usa', 'stars', max(1, y))))
def hud(s, t, D):
    y = yr7(s, t, D); q = round((SH[s][2] + t * 60) / TOT, 3); a, b = 'YEAR', f'{int(y + 1e-6):,}'; pop = f"{int(at('usa', 'population', max(1, y))):,}"; i = IX[s]; col = BLUE
    if s in ('q023', 'q044', 'q045'): a, b = 'YEARS', '160–171' if s == 'q023' else '290–340'
    if IX['q063'] <= i < IX['q086']: l3, v3, col = 'COUNTRIES HERE', str(max(45, int(at('usa', 'blocks', y)))) if s not in ('q073',) else str(int(59 + 2.01 * sm(t, 1.2, 2.6))), RED
    else: l3, v3 = 'STARS ON THE FLAG', str(stars7(s, t, y))
    def mk(): c = panel(660, 62, None, k=HK); c.rr((8, 5, 150, 67), 9, INK + (255,)); c.rect((130, 5, 150, 67), INK + (255,)); c.t((79, 12), a, 'Bold', 13, TB['U'], 'ma'); c.t((79, 26 if len(b) < 7 else 29), b, 'Bold', 32 if len(b) < 7 else 27, (255, 255, 255), 'ma'); c.t((168, 13), 'PEOPLE ON THIS MAP', 'Bold', 13, GR); c.t((168, 30), pop, 'Bold', 27, INK); c.rect((431, 16, 432, 56), (215, 207, 190)); c.t((450, 13), l3, 'Bold', 13, col); c.t((450, 30), v3, 'Bold', 27, INK); c.rr((8, 70, 668, 75), 2, (255, 255, 255, 130)); c.rr((8, 70, 8 + max(5, 660 * q), 75), 2, BLUE + (255,)); return c
    return sprite(('hud', a, b, pop, l3, v3, q), mk)
T_ = dict(u03=C.TAGS['u03'])
T_ = {k: C.TAGS[k] for k in C.TAGS if k[0] == 'u'}
T_.update(q001=("Cal's kitchen, year 119", 'Two countries'), q003=('The border', 'Lunch time'), q006=('A bank, year 122', 'Five dollars, one name'), q007=('Fort Knox, Kentucky', 'About 4,580 tons of gold'), q009=('The great library', 'A to Z, by country'), q010=('An embassy, November', 'Purpose of visit: turkey'), q011=('The big game, year 135', 'Lakes against Plains'), q013=('The Desert, year 140', 'Mirrors instead of sand'), q015=('Las Vegas, year 150', 'Last machine working'), q017=('The Coast, year 150', 'Storm season'), q019=('New Orleans, year 154', 'Moving day'), q021=('Miami, year 156', 'New residents'), q022=('Chicago, year 158', 'Biggest city on the continent'), q024=('The Pacific, year 160', 'President number 1'), q027=('A shop, year 161', 'Day 11'), q028=('A bridge, year 161', 'Mississippi River'), q031=('The Plains, year 206', 'The wells are dry'), q032=('The Atlantic, 1934', 'This really happened'), q033=('Amish country', 'Population doubles every 20 years'), q035=('The Plains', 'The old owners'), q038=('Yellowstone', 'The countdown party'), q040=('New York, year 300', 'Moving a lady'), q041=('New York, 1885', '350 pieces. Really.'), q043=('Canal Street station', 'Year 300'), q044=('San Francisco', 'His last day'), q047=('Anchorage, Alaska', 'Year 302'), q049=('Philadelphia', 'She takes them off'), q050=('Texas', 'Exit number 3'), q051=('Hawaii', 'Wish you were here'), q052=('The White House Hotel', 'Breakfast until 10:30'), q056=('Nebraska', 'The whole country'), q057=('The Senate', '2 members'), q058=('The Army', 'On Tuesdays: 38'), q059=('The President', 'Also teaches gym'), q062=('The flag', '1 star'), q064=('Chicago, year 510', 'Ancient history class'), q066=('An interpreter, year 550', 'English to English'), q067=('A ballpark, year 560', 'Inning 7,204'), q068=('Mount Rushmore', 'Loses 1 inch in 10,000 years'), q070=('The Grand Canyon', 'Has not noticed us'), q071=('Near Atlanta, year 630', 'The Crypt of Civilization'), q074=('A parking lot in Ohio', 'Independent since 641'), q076=('Sacramento, 1862', 'This really happened'), q078=('Third night', '11 million people on the roofs'), q081=('The United States Army', 'All forty of them'), q082=('One wall', '61 countries'), q084=('Nebraska, the gym', 'Year 688'), q087=('Philadelphia, year 703', 'She puts them on'), q088=('Year 713', 'Eleven years of meetings'), q089=('The Moon', 'Six flags from 1969 to 1972'), q090=('Route 66, year 740', 'Pie: still open'), q092=('New York harbor', 'Year 760'), q093=('Detroit, year 790', 'Top speed: one horse'), q094=('The Desert, year 800', 'Tree number 1'), q095=('The Desert, year 895', 'Her bench'), q097=('The Canadian border', 'Somewhere around here'), q098=('One dollar, year 895', 'Again'), q111=('Kansas-Missouri line', "June's house, year 1,000"), q112=('The mailbox', 'Post: 11 times. Box: 4 times.'), q118=("June's house, year 1,000", 'Same house. Probably.'))
def cards(s, t, D):
    if s[0] == 'u' and s not in ('u31', 'u06b'): return C4(s, t, D)
    o = []; R = lambda sp, a=.4, b=None, y=150: o.append((sp, a, min(b or D - .12, D - .12), None, y, 1)); L = lambda sp, a=.4, b=None, y=500: o.append((sp, a, min(b or D - .12, D - .12), 36, y, -1)); q = lambda a, d=1.6: sm(t, a, a + d); W = lambda w, n=0: WT(s, w, n); N = lambda x: f'{x:,.0f}'
    mid = lambda sp, a, b, y: o.append((sp, a, b, 640 - sp.shape[1] / K / 2, y, 1)); up_ = lambda x: at('usa', 'population', x) / 1e6
    def cnt(lb, v, a, sub='', col=BLUE, f=N, d=1.4, vc=INK, pre=.35, **k): R(stat(lb, up(v, t, a - pre, a - pre + d, f), sub, col, vc), max(.1, a - pre), **k)
    ml = lambda x: f'{x:.0f} million'
    if s in T_: L(tag(*T_[s], col=BLUE), .25, 3.4, 528)
    if s == 'h01': mid(big('1,000 YEARS', 104), W('thousand') - .25, D + 1, 420)
    if s == 'h03': mid(big('NO WATER', 104, (120, 200, 255)), .12, D + 1, 170)
    if s == 'h04': mid(big('EARTHQUAKE', 104, (255, 90, 70)), .1, D + 1, 170)
    if s == 'h05': mid(big('NEW ADDRESS', 96), W('address') - .3, D + 1, 170)
    if s == 'h06': mid(big('BORDER', 100, (255, 90, 70)), .2, D + 1, 170)
    if s == 'u06b': L(stat('DEPEND ON THE COLORADO RIVER', up(40, t, .4, 1.8, ml), 'people', BLUE), .2, None, 150)
    if s == 'h07': n = int(50 - 30 * sm(t, .2, D - .2)); mid(big(f'{n} STARS', 104, (255, 214, 120)), .1, D + 1, 470)
    if s == 'h08': mid(big('1 STAR', 110, (255, 214, 120)), .15, D + 1, 470)
    if s == 'h09': mid(big('WHICH ONE?', 104), .08, D + 1, 470)
    if s == 'h11': mid(big('STILL HERE?', 100), W('Is') - .1, D + 1, 170)
    if s == 'h12': mid(big('1,000 YEARS LATER', 88), W('thousand') - .3, D + 1, 470)
    if s == 'u31': a = WT(s, 'star') - .1; R(flag50(np.clip((t - a) / 1.7, 0, 1)), .5)
    if s == 'q005': cnt('NEW COUNTRIES', 5, W('Five'), 'Year 119', f=lambda x: f'{x:.0f}', d=.6)
    if s == 'q007': cnt('GOLD IN FORT KNOX', 4580, W('four'), 'Real figure, about', GOLD, f=lambda x: f'{x:,.0f} tons', d=1.)
    if s == 'q012': R(bars('WHAT EACH ONE HAS', [('The Lakes', 'water', q(W('water') - .3, .5), BLUE), ('The Plains', 'bread', q(W('bread') - .3, .5), GREEN), ('The Coast', 'ports', q(W('ports') - .3, .5), GOLD), ('The Pacific', 'machines', q(W('machines') - .3, .5), TEAL), ('The Desert', 'sand', .06 * q(W('sand') - .3, .5), RED)], 1.), W('Lakes') - .4)
    if s == 'q014': R(stat('RICHEST COUNTRY ON THE MAP', 'The Desert', 'Year 150', RED), .3)
    if s == 'q017': R(stat('ATLANTIC STORMS WITH A NAME, 2020', '30', 'Real record', RED), W('names') - .6)
    if s == 'q023': R(stat('LAST SNOW IN CHICAGO', '171', 'Now sold in jars', BLUE), W('last') - .3)
    if s == 'q030': R(stat('THE OGALLALA AQUIFER', f'{100 - 78 * sm(t, 9.4, 13.):.0f}% full' if t > 9.2 else 'an invisible lake', 'Simulation, year 206' if t > 9.2 else 'Real. Under eight states.', BLUE, RED if t > 9.6 else INK), 5.6)
    if s == 'q035': R(bars('BISON IN NORTH AMERICA', [('1800', 'tens of millions', 1., GREEN), ('1889', 'under 1,000', .008 + .99 * (1 - q(W('By') - .2)), RED)], 1.), W('tens') - .5)
    if s == 'q036': cnt('BISON', 12, W('twelve'), 'Simulation, year 300', GREEN, f=ml, d=.9)
    if s == 'q039': R(stat('ERUPTIONS IN 1,000 YEARS', '0', 'As the scientists said', GREEN), W('absolutely') - .3)
    if s == 'q046': cnt('PEOPLE IN ALASKA', 18, W('Eighteen'), 'Simulation, year 300', GOLD, f=ml, d=.9)
    if s == 'q048': R(stat('STARS LEFT', f'{stars7(s, t, yr7(s, t, D))}', 'And falling', RED), .3)
    if s == 'q054': n = stars7(s, t, 0); mid(big(f'{n} STAR' + ('S' if n != 1 else ''), 104, (255, 214, 120)), .15, D + 1, 470)
    if s == 'q055': mid(big('NEBRASKA', 120, (255, 214, 120)), W('Nebraska') - .1, D + 1, 470)
    if s == 'q058': n = 40 if t < W('Tuesdays') else 38; R(stat('THE ARMY', str(n), 'people' if n == 40 else 'It is choir day', BLUE), W('forty') - .3)
    if s == 'q063': cnt('COUNTRIES', 45, W('forty-five'), 'Year 500', f=lambda x: f'{x:.0f}', d=.9)
    if s == 'q065': R(stat('ENGLISH, 1,000 YEARS AGO', 'Hwæt!', 'First word of Beowulf', GOLD), W('Beowulf') - .4)
    if s == 'q068': R(stat('MOUNT RUSHMORE', '-1 inch', 'Every 10,000 years. Real.', GREEN), W('inch') - .3)
    if s == 'q070': R(stat('THE GRAND CANYON', '+30 cm', 'After 600 years', RED), W('thirty') - .3)
    if s == 'q072': cnt('YEARS TO GO', 5400, W('five'), 'Please wait', f=N, d=1.)
    if s == 'q073': cnt('COUNTRIES', 61, W('sixty-one'), 'Year 650', f=lambda x: f'{x:.0f}', d=.7)
    if s == 'q078': cnt('PEOPLE ON THE ROOFS', 11, W('eleven'), 'Year 688', RED, f=ml, d=.7, vc=RED)
    if s == 'q086': L(stat('THE PROMISE', 'If the water comes, we come', 'Year 702', GOLD), W('If') - .3, None, 480)
    if s == 'q096': R(stat('THE STRIP', '6 m wide', 'Real. 5,525 miles of border.', GOLD), W('six') - .3)
    if s == 'q091': xs = np.linspace(1, 900, 120); R(chart('PEOPLE ON THIS MAP (MILLIONS)', xs, [up_(x) for x in xs], .08 + .92 * sm(t, .3, 3.4), ' million', [(40, 'year 1'), (450, '450'), (860, '900')], y0=0, col=BLUE, dec=0), .3, W('water') - .3)
    return o
PINS.clear(); PINS.update(q020=[('THE KEYS', -81.6, 27.9, 2.2, 99, BLUE)], q030=[('OGALLALA', -101, 38.2, 6.4, 99, BLUE)], q037=[('YELLOWSTONE', -110.6, 44.5, 2.2, 99, RED)], q046=[('ALASKA', -152, 63.8, 3.1, 99, GOLD)], q055=[], q073=[('KINGDOM OF THE PARKING LOT', -82.9, 40.1, 5.8, 99, GOLD)], q096=[('CANADA', -104, 50.6, 1.0, 99, RED), ('USA', -104, 46.9, 1.0, 99, BLUE)], q110=[("JUNE'S HOUSE", -94.62, 38.85, 3.2, 99, GOLD)])
C4 = C.cards; C.hud, C.cards = hud, cards
if __name__ == '__main__': C.main()
