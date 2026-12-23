# comp6.py - counter, cards and pins of World, 1,000 years (machinery of comp4)
import comp4 as C; from comp4 import *
import guion as GU
TOT = max(v[3] for v in SH.values()); ORD = [k for _, k in VZ['v']['O']]; IX = {k: i for i, k in enumerate(ORD)}
Y_ = dict(h01=1, h02=1, h03=410, h04=(108, 200), h05=214, h06=452, h07=622, h08=1000, h09=1000, h10=214, h11=655, h12=214, h13=790, h14=1, q001=1, q004=(1, 22), q005=23, q007=(23, 26), q008=26, q010=28, r01=29, r02=30, q011=30, q012=(31, 34), q013=35, q015=37, q016=(38, 60), q017=62, q019=(64, 74), q020=(75, 90), q021=90, q022=90, q023=90, q024=90, q025=90, r03=90, r04=90, q026=90, q027=(90, 100), q028=102, q029=104, q030=106, q031=108, q033=110, r17=130, q034=(131, 180), q035=184, q036=(185, 190), q037=196, q038=198, q040=200, q043=214, q044=214, q088=(214, 215), q089=215, q090=216, q091=217, q092=218, q093=219, q094=(224, 245), q095=246, q096=250, q097=252, q098=259, q099=265, q100=270, q101=(270, 300), r05=302, r07=306, q102=310, q103=330, r19=335, q104=(340, 380), q105=385, r20=395, r08=(396, 401), r09=402, q106=410, q107=(412, 440), q108=452, q109=452, q115=453, q119=456, q120=500, q121=505, q123=520, q124=560, r21=568, q125=575, q126=(580, 600), q127=611, q131=615, q133=622, q135=(623, 640), q136=640, q137=641, q138=641, q139=643, q140=655, q144=656, q145=731, r10=(745, 754), r11=754, q147=790, q156=(790, 800), q157=800, q158=802, q159=805, q160=810, q161=820, q162=830, r12=866, r23=866, r15=905, r24=912, r25=930, q163=974, q164=(975, 1000), q165=1000)
_d = {}; cur = 1
for k in ORD: v = Y_.get(k); cur = v if v is not None else (cur[1] if isinstance(cur, tuple) else cur); _d[k] = cur
_bars = bars
def bars(l, rows, q): import ui4; q >= 1 and ui4._c.pop(('bars', l, 1.0), None); return _bars(l, rows, q)
RET = (35, 108, 183, 259, 334, 410, 486, 562, 637, 713, 790, 866, 941)
def yr6(s, t, D): v = _d[s]; return v if not isinstance(v, tuple) else v[0] + (v[1] - v[0]) * sm(t, .3, D * .85)
def hud(s, t, D):
    y = yr6(s, t, D); q = round((SH[s][2] + t * 60) / TOT, 3); a, b = 'YEAR', f'{int(y + 1e-6):,}'; g = lambda c: at('world', c, max(1, y))
    pop = f"{int(g('population')):,}"; sea = f"+{g('sea_m'):.2f} m"
    if s == 'q078': pop = f"{int(at('world', 'population', 213)):,}"
    if s == 'q088': pop = f"{int(at('world', 'population', 213) - (at('world', 'population', 213) - at('world', 'population', 214)) * sm(t, .5, D * .85)):,}"
    elif s in ('h05', 'h10', 'h12') or IX['q043'] <= IX[s] < IX['q088']: pop = f"{int(at('world', 'population', 213)):,}"
    def mk(): c = panel(660, 62, None, k=HK); c.rr((8, 5, 150, 67), 9, INK + (255,)); c.rect((130, 5, 150, 67), INK + (255,)); c.t((79, 12), a, 'Bold', 13, TB['O'], 'ma'); c.t((79, 26), b, 'Bold', 32, (255, 255, 255), 'ma'); c.t((168, 13), 'PEOPLE ON EARTH', 'Bold', 13, GR); c.t((168, 30), pop, 'Bold', 27, INK); c.rect((451, 16, 452, 56), (215, 207, 190)); c.t((470, 13), 'SEA LEVEL', 'Bold', 13, BLUE); c.t((470, 30), sea, 'Bold', 27, INK); c.rr((8, 70, 668, 75), 2, (255, 255, 255, 130)); c.rr((8, 70, 8 + max(5, 660 * q), 75), 2, GOLD + (255,)); return c
    return sprite(('hud', a, b, pop, sea, q), mk)
T_ = dict(r17=('Mars, year 130', '12:05'), r19=('An old radio station', 'Listening for 40 years'), r20=('The Great Army', '11 people'), r21=('Paris, year 568', 'Free this weekend'), r23=('Year 866, 9 p.m.', 'Their first rain'), r24=('The Pacific, year 912', '680 years of work'), r25=('The museum, year 930', 'New arrival'), r01=('Baghdad, 9 p.m.', 'First class of the day'), r02=('Greenland, year 30', 'Too many strawberries'), r03=('Date night, year 90', 'All the singles in town'), r05=('A school, year 302', 'History class'), r07=('The bank of chocolate', 'Year 306'), r09=('A port, year 402', 'The last letter'), r10=('A desert, year 745', 'A very old hard drive'), r12=('Year 866', "Halley's Comet, visit 12 of 13"), r15=('Methuselah, California', 'A real tree, over 4,800 years old'), q002=('Lagos, Nigeria', 'Amara, eleven minutes old'), q005=('Lagos, year 23', '1 in 4 people is African'), q006=("Amara's stall, Lagos", 'Year 23'), q008=('A coffee farm', 'Year 26'), q009=('A cafe, year 26', 'The line is still long'), q010=('Southern Sweden', 'Year 28'), q013=('Lagos, year 35', "Halley's Comet, visit 1 of 13"), q015=('The tallest building', 'Year 37'), q017=('A school, year 62', '1 student'), q020=('An empty street', 'Every house is free'), q021=('A village in the hills', 'Price: 1 coin'), q022=('A supermarket', 'New customers'), q026=("Amara's house", 'She is 89'), q028=('Venice, year 102', 'Ground floor: closed'), q029=('Shanghai', 'The new wall'), q031=('Lagos, year 108', "Halley's Comet, visit 2 of 13"), q032=('Launch day', '400 people, one way'), q033=('Mars', 'The noon call'), q035=('A driving test', 'She is 131'), q036=('The Network', 'One system, whole planet'), q040=('The last school for electricians', 'Year 200'), q044=('A telegraph office, 1859', 'This really happened'), q045=('Cairo, year 214', 'The sky at 11 p.m.'), q079=('Day 2', 'No water, no money, no doors'), q080=('Day 4', 'Nobody is coming'), q081=('A power station', 'Burned in one night'), q082=('Mars', 'Nobody answers'), q083=('Lisbon', 'One window'), q089=('A golf course', 'Now: potatoes'), q092=('The Andes, Peru', 'The new internet'), q095=('A wall, year 246', 'The only law everybody knows'), q098=('Year 259', "Halley's Comet, visit 4 of 13"), q099=('The Atlantic, year 265', 'No fuel needed'), q100=('Upper Lagos, the port', 'Year 270'), q102=('A highway, year 310', '0 cars'), q106=('Miami, year 410', 'Best diving on Earth'), q108=('Year 452', 'Something is waking up'), q115=('Rome, July', 'Year 453'), q117=('Svalbard, Norway', 'The real seed vault'), q121=('A museum, year 505', 'Things nobody understands'), q123=('Giza, Egypt', 'Year 520'), q125=('The World Symphony', 'All of it'), q127=('Year 611', 'She is ten years old'), q130=('DART, 2022', 'This really happened'), q131=('A museum', 'Year 615'), q133=('Year 622', '19 cities, 1 rocket'), q136=('Antarctica, year 640', 'A beach'), q140=('Antarctica, year 655', '900 people, 1 beach'), q147=('Comet Day, year 790', "Halley's Comet, visit 11 of 13"), q153=('Mars, year 790', '11,000 people'), q157=('Year 800', 'Nobody is missing'), q160=('Upper Lagos', 'Light number 1'), q161=('Lisbon', 'Light number 2'), q162=('Amara, Antarctica', 'Light number 3'), q165=('Amara, Antarctica', 'Year 1,000'))
def cards(s, t, D):
    o = []; R = lambda sp, a=.4, b=None, y=150: o.append((sp, a, min(b or D - .12, D - .12), None, y, 1)); L = lambda sp, a=.4, b=None, y=500: o.append((sp, a, min(b or D - .12, D - .12), 36, y, -1)); q = lambda a, d=1.6: sm(t, a, a + d); W = lambda w, n=0: WT(s, w, n); N = lambda x: f'{x:,.0f}'
    mid = lambda sp, a, b, y: o.append((sp, a, b, 640 - sp.shape[1] / K / 2, y, 1)); w_ = lambda x: at('world', 'population', x) / 1e9
    def cnt(lb, v, a, sub='', col=GOLD, f=N, d=1.4, vc=INK, pre=.35, **k): R(stat(lb, up(v, t, a - pre, a - pre + d, f), sub, col, vc), max(.1, a - pre), **k)
    bn, ml = (lambda x: f'{x:.1f} billion'), (lambda x: f'{x:.0f} million')
    if s in T_: L(tag(*T_[s], col=GOLD), .25, 3.4, 528)
    if s == 'h01': mid(big('1,000 YEARS', 104), W('thousand') - .25, D + 1, 420)
    if s == 'h03': mid(big('+7 METERS', 100, (120, 200, 255)), .15, D + 1, 170)
    if s == 'h04': mid(big('8 OUT OF 10', 104, (255, 90, 70)), .12, D + 1, 170)
    if s == 'h05': mid(big('LIGHTS OUT', 100), W('half') - .1, D + 1, 170)
    if s == 'h06': mid(big('NO SUMMER', 100), .3, D + 1, 170)
    if s == 'h07': mid(big('IMPACT?', 110, (255, 90, 70)), .2, D + 1, 170)
    if s == 'h08': mid(big('3 LIGHTS', 104, (255, 214, 120)), W('Three') - .1, D + 1, 470)
    if s == 'h09': mid(big('WHERE IS EVERYBODY?', 88), .1, D + 1, 470)
    if s == 'h13': mid(big('THE 4TH LIGHT', 92, (255, 150, 110)), .5, D + 1, 170)
    if s == 'q001': cnt('BABIES BORN TODAY', 360000, W('three'), 'Real figure, UN, about', d=1.2)
    if s == 'q004': cnt('NEW PEOPLE EVERY YEAR', 70, W('Seventy'), 'About one Thailand', f=lambda x: f'+{x:.0f} million')
    if s == 'q008': R(bars('GOOD LAND FOR COFFEE', [('Today', '100%', 1., GREEN), ('Around 2050', '50%', 1 - .5 * q(W('half') + .1), RED)], 1.), W('half') - .5, W('one') - .4); cnt('ONE CUP OF COFFEE', 19, W('one'), 'Simulation, year 26', RED, f=lambda x: f'${x:.0f}', d=.9)
    if s == 'q012': R(bars('PEOPLE ON EARTH, AROUND 2050', [('Over 65', '2', q(W('two') - .3), RED), ('Under 5', '1', .48, BLUE)], 1.), W('every') - .3)
    if s == 'q014': cnt('NEXT VISIT IN', 76, .6, 'About every 76 years', f=lambda x: f'{x:.0f} years')
    if s == 'q015': cnt('PEOPLE', 10, W('ten'), 'Year 37', f=bn, d=.9)
    if s in ('q016', 'q034', 'q126'):
        a, b = dict(q016=(1, 90), q034=(1, 200), q126=(1, 1000))[s]; xs = np.linspace(a, b, 120); tk = dict(q016=[(4, 'year 1'), (58, 'year 58'), (86, '90')], q034=[(8, 'year 1'), (100, '100'), (190, '200')], q126=[(40, 'year 1'), (500, '500'), (950, '1,000')])[s]; R(chart('PEOPLE ON EARTH (BILLIONS)', xs, [w_(x) for x in xs], (.10 + .9 * sm(t, .4, D * .85)) if s != 'q034' else (.45 + .55 * sm(t, .4, D * .85)), ' billion', tk, y0=0 if s != 'q016' else 7.6, col=RED if s != 'q016' else TEAL, dec=1), .3)
    if s == 'q019': cnt('COUNTRIES BELOW 2.1 CHILDREN PER WOMAN', 1, .8, 'Real figure, UN: more than half', RED, f=lambda x: 'over 50%', d=.1)
    if s == 'q020': cnt('EMPTY HOUSES IN JAPAN', 9, W('nine'), 'Real figure, 2023', f=ml, d=.9, b=W('ninety') - .5); cnt('EMPTY HOUSES ON EARTH', 150, W('hundred'), 'Simulation, year 90', RED, f=ml, d=.9)
    if s == 'q025': R(stat('GAMES THE ROBOT HAS WON', '0', 'Out of 4,212', GOLD), W('loses') - .3)
    if s == 'q027': cnt('SEA LEVEL, YEAR 100', at('world', 'sea_m', 100), W('ninety'), 'Simulation', BLUE, f=lambda x: f'+{x:.2f} m')
    if s == 'q035': R(stat('AGE', '131', 'Real record so far: 122', GOLD), W('hundred') - .4)
    if s == 'q041': R(stat('THE BEST CENTURY EVER', '14 years left', 'Nobody knows it yet', RED, RED), W('best') - .3)
    if s == 'q043': cnt('DISTANCE', 150, W('hundred'), 'From here to the Sun', f=lambda x: f'{x:.0f} million km')
    if s == 'q078': R(stat('LIGHTS OUT', '1 in 2', 'Year 214, one night', RED, RED), W('half') - .3)
    if s == 'q081': R(stat('A NEW ONE TAKES', 'over a year', 'And it needs electricity', RED, RED), W('more') - .4)
    if s == 'q085': n = 11 if t < W('third') - .2 else 214; R(stat('PEOPLE AT THE DOOR', str(n), 'First night' if n == 11 else 'Third night', GOLD), W('eleven') - .3)
    if s == 'q088': a = (at('world', 'population', 213) - at('world', 'population', 214)) / 1e6; cnt('THE WORLD LOSES', a, W('nine') - .5, 'In ten years', RED, f=lambda x: f'{x:.0f} million', vc=RED)
    if s == 'q089': R(stat('FOOD IN A SUPERMARKET', '3 days', 'About', RED), W('three') - .3)
    if s == 'q093': R(stat('DELIVERY TIME', '8 months', 'By bicycle and boat', GOLD), W('eight') - .3, W('salt') - .2)
    if s == 'q104': v = 7000 if t < W('ninety') - .5 else 7000 - 6910 * q(W('ninety') - .5, 1.); R(stat('LANGUAGES', f'{v:,.0f}', 'Simulation', GOLD), .4)
    if s == 'q107': R(stat('HIGH AMSTERDAM', '11 m', 'Above the sea. Very proud.', GOLD), W('eleven') - .4)
    if s == 'q109': R(stat('TAMBORA', '1815', 'Next year: no summer', RED, RED), W('fifteen') - .5)
    if s == 'q115': R(stat('ROME, JULY 14', '-3 °C', 'Simulation, year 453', BLUE, BLUE), .5)
    if s == 'q117': R(stat('SEED SAMPLES', '1.4 million', 'Real figure, 2026', GREEN), W('million') - .5)
    if s == 'q120': cnt('PEOPLE', w_(500), W('Two'), 'Like in the early 1950s', f=bn, d=.9)
    if s == 'q129': cnt('ARRIVES IN', 11, W('eleven'), '200 meters wide', RED, f=lambda x: f'{x:.0f} years', d=.6, vc=RED)
    if s == 'q134': R(stat('IMPACT', 'NO', 'It passes on the left', GREEN, GREEN), 1.0)
    if s == 'q139': R(stat('ANSWERS', "0 say no", '1 says: are you sure?', GOLD), W('Not') - .2)
    if s == 'q145': cnt('PEOPLE', 2, W('Two'), 'Year 731', f=bn, d=.9)
    if s == 'q150': R(bars("CAN'T SEE THE MILKY WAY", [('Today', '1 in 3', .34 * q(W('three') - .4), RED)], 1.), W('one') - .3)
    if s == 'q152': R(stat('WAITING FOR AN ANSWER', '576 years', 'Every night', RED, RED), W('five') - .4)
    if s == 'q156': R(stat('LIGHTS', 'going out', 'But this time, on purpose' if t > D - 1.6 else 'Again', RED if t <= D - 1.6 else GOLD, RED if t <= D - 1.6 else INK), .5)
    if s == 'q159': R(stat('LIGHTS THAT STAY ON', '3', 'So the ships get home', GOLD), W('three') - .3)
    if s == 'q163': R(stat('NEXT NORTH STAR', 'Errai', 'Around the year 3000', BLUE), W('another') - .3)
    if s == 'q164': xs = np.linspace(1, 1000, 120); R(chart('PEOPLE ON EARTH (BILLIONS)', xs, [w_(x) for x in xs], .08 + .92 * sm(t, .4, D * .6), ' billion', [(40, 'year 1'), (500, '500'), (950, '1,000')], y0=0, col=RED, dec=1), .3)
    if s == 'q165': cnt('BABIES BORN TODAY', 40000, W('forty'), 'Year 1,000', d=1.0, b=W('eleven') - .3)
    return o
LG, LS, AM = (3.4, 6.6), (-9.1, 38.7), (-60.5, -64.2)
PINS.clear(); PINS.update(h08=[], q007=[('COFFEE COUNTRY', 36, 6, 3.4, 99, RED)], q078=[], q094=[('LISBON', *LS, 3.0, 99, GOLD)], q107=[('NEW SHANGHAI', 121.4, 31.2, 1.6, 3.6, BLUE), ('UPPER LAGOS', *LG, 3.2, 5.0, GREEN), ('HIGH AMSTERDAM', 4.9, 52.4, 4.6, 99, GOLD)], q109=[('TAMBORA', 118, -8.2, .8, 5.0, RED)], q135=[('ANTARCTICA', AM[0], AM[1], 4.4, 99, GOLD)], q137=[('TUVALU', 179.2, -8.5, .9, 4.0, TEAL), ('KIRIBATI', 173, 1.4, 1.7, 4.0, TEAL), ('MALDIVES', 73.4, 4.2, 3.4, 99, TEAL)], q159=[('UPPER LAGOS', *LG, 1.4, 99, GOLD), ('LISBON', *LS, 1.9, 99, GOLD), ('AMARA', *AM, 2.4, 99, GOLD)], h11=[('NOT YET', *AM, 1.2, 99, RED)], h14=[('LAGOS', *LG, 2.4, 99, GOLD)], q169=[('UPPER LAGOS', *LG, .2, 99, GOLD), ('LISBON', *LS, .2, 99, GOLD), ('AMARA', *AM, .2, 99, GOLD)])
C.hud, C.cards = hud, cards
if __name__ == '__main__': C.main()
