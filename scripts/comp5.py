# comp5.py - counter, cards and pins of the full "One Country" video (machinery of comp4)
import comp4 as C; from comp4 import *
import guion as GU
TOT = max(v[3] for v in SH.values()); Yr = lambda y: ('Y', y)
D_ = dict([('h01', 1), ('q001', (100, 2)), ('q002', 2), ('q006', (2, 5)), ('q007', 5), ('q008', 6), ('q010', (6, 9)), ('q011', 9), ('q013', 10), ('r02', 12), ('q016', 15), ('q018', 16), ('r04', (17, 23)), ('q019', 24), ('q020', 25), ('q021', (25, 31)), ('q022', 33), ('q024', 36), ('q026', 40), ('r20', 41), ('q027', 43), ('q029', 43), ('q030', 48), ('q031', 52), ('q033', 59), ('q036', 60), ('q037', 74), ('q038', 76), ('r21', 80), ('q039', 82), ('q040', 83), ('q041', 84), ('q042', 85), ('q043', 86), ('q044', 88), ('q045', 89), ('q046', 90), ('q047', (90, 100)), ('q048', 100), ('q052', 101), ('q055', 109), ('q057', 111), ('q059', (112, 119)), ('q060', 121), ('q061', 140), ('q062', 140), ('r08', 141), ('r09', 280), ('q063', 365), ('q067', (366, 420)), ('q068', 421), ('q070', 440), ('r11', 450), ('q071', Yr(2)), ('q081', Yr(3)), ('r14', Yr(4)), ('q096', Yr(5)), ('r24', Yr(5)), ('r18', Yr(6)), ('q099', Yr(9)), ('q100', Yr(12)), ('q104', ('YR', 13, 22)), ('r25', ('YR', 22, 26)), ('r19', Yr(26)), ('q105', Yr(33)), ('q106', Yr(35)), ('r26', Yr(36)), ('q107', Yr(40)), ('q109', ('YR', 40, 50)), ('q110', Yr(50))])
ORD = [k for _, k in VZ['v']['O']]; _d = {}; cur = None; IX = {k: i for i, k in enumerate(ORD)}
for k in ORD: v = D_.get(k); cur = v if v is not None else (cur[1] if isinstance(cur, tuple) and isinstance(cur[0], int) else cur); _d[k] = cur
LN = dict(q051=(1, 60), r06=(61, 61), r07=(61, 61), q052=(2000, 2000), q053=(2000, 2000), q054=(2100, 2100), q055=(4000, 4000), q056=(4000, 4000), q057=(5000, 5000), q058=(5000, 5000), q059=(9000, 30000))
_bars = bars
def bars(l, rows, q): import ui4; q >= 1 and ui4._c.pop(('bars', l, 1.0), None); return _bars(l, rows, q)
def nlines(s, t, D):
    if not IX['q051'] <= IX[s] < IX['q096']: return None
    a, b = LN.get(s, (30000, 30000)); return int(round(a * (b / a) ** sm(t, .3, D * .85), -3 if a > 8000 else 0))
def nctry(s, t, D):
    i = IX[s]
    if s == 'h01': return 195
    if s == 'h02': return round(195 ** (1 - sm(t, CLICK, CLICK + 1.0)))
    if s == 'q112': return 195 if t < 1.6 else round(195 ** (1 - sm(t, 1.6, 2.8))) if t < 4.0 else round(2417 ** sm(t, 4.2, 6.8))
    if s == 'q113': return 195
    if i < IX['q096']: return 1
    if s == 'q104': return round(2304 - 404 * sm(t, 3.0, 6) + 260 * sm(t, 7, D - .5))
    if s == 'r25': return round(1900 + 800 * sm(t, 2.6, 6.0))
    return 2304 if i < IX['q104'] else 2700 if i < IX['q105'] else 2417
CLICK = .95
def hud(s, t, D):
    v = _d[s]; q = round((SH[s][2] + t * 60) / TOT, 3); y = 0
    if s in ('h01', 'q113') or (s == 'h02' and t < CLICK): a, b = 'TONIGHT', '23:59'
    elif s in ('h02', 'h03', 'h04', 'h05', 'h06'): a, b = 'MIDNIGHT', '00:00'
    elif s in ('h07', 'h08', 'h09'): a, b = 'DAY', '???'
    elif s in ('h15', 'h16'): a, b = 'DAY', '100'
    elif s == 'q112': a, b, y = 'YEAR', '50', 50
    elif isinstance(v, tuple) and v[0] == 'Y': a, b, y = 'YEAR', str(v[1]), v[1]
    elif isinstance(v, tuple) and v[0] == 'YR': y = v[1] + (v[2] - v[1]) * sm(t, .3, D * .85); a, b = ('YEARS', '12–50') if s in ('q104', 'r25') else ('YEAR', str(int(y)))
    else: d = v if not isinstance(v, tuple) else v[0] + (v[1] - v[0]) * sm(t, .2, D * .8); a, b, y = 'DAY', str(int(round(d))), d / 365
    pop = f"{int(at('one', 'population', max(1, y * 365)) if y <= 1 else at('one', 'population', 365) * at('world', 'population', y) / at('world', 'population', 1)):,}"; n = nlines(s, t, D); l3, v3 = ('LINES', f'{n:,}') if n else ('COUNTRIES', f'{nctry(s, t, D):,}'); lb = 'WORLD POPULATION' if a == 'TONIGHT' else 'PEOPLE IN THIS COUNTRY' if IX[s] < IX['q096'] else 'PEOPLE WITH ONE PASSPORT'
    def mk(): c = panel(660, 62, None, k=HK); c.rr((8, 5, 150, 67), 9, INK + (255,)); c.rect((130, 5, 150, 67), INK + (255,)); c.t((79, 12), a, 'Bold', 13, TB['O'], 'ma'); c.t((79, 26), b, 'Bold', 32, (255, 255, 255), 'ma'); c.t((168, 13), lb, 'Bold', 13, GR); c.t((168, 30), pop, 'Bold', 27, INK); c.rect((431, 16, 432, 56), (215, 207, 190)); c.t((450, 13), l3, 'Bold', 13, GOLD); c.t((450, 30), v3, 'Bold', 27, RED if n else INK); c.rr((8, 70, 668, 75), 2, (255, 255, 255, 130)); c.rr((8, 70, 8 + max(5, 660 * q), 75), 2, GOLD + (255,)); return c
    return sprite(('hud', a, b, pop, v3, l3, lb, q), mk)
def button(p):
    """the DELETE ALL BORDERS button; p = pressed amount"""
    p = round(p, 1)
    def mk():
        w, h = 560, 120; c = Card(w + 30, h + 34); c.rr((18, 22, w + 12, h + 24), 26, (0, 0, 0, 130)); c.blur(6); y = 8 * p; c.rr((12, 18, w + 6, h + 16), 24, (120, 16, 14, 255)); c.rr((12, 6 + y, w + 6, h + 4 + y), 24, (222, 50, 44, 255) if p < .5 else (184, 30, 26, 255)); c.rr((22, 12 + y, w - 4, 40 + y), 16, (236, 92, 84, 255) if p < .5 else (204, 62, 56, 255)); c.t((w / 2 + 9, h / 2 + 5 + y), 'DELETE ALL BORDERS', 'Bold', 44, (255, 255, 255), 'mm'); return c
    return sprite(('btn', p), mk)
def cursor():
    def mk(): c = Card(70, 90); P = [(12, 8), (12, 66), (26, 53), (36, 76), (47, 71), (37, 49), (55, 47)]; c.poly([(x + 3, y + 4) for x, y in P], (0, 0, 0, 120)); c.blur(2); c.poly(P, (20, 24, 32, 255)); c.poly([(16, 17), (16, 57), (27, 46), (38, 70), (42, 68), (31, 45), (46, 43)], (255, 255, 255, 255)); return c
    return sprite(('cur',), mk)
T_ = dict(h10=('A border crossing', 'Day 1'), h11=('New York', '193 members, 0 flags'), h12=('A tank depot', 'Nobody left to fight'), h15=('An ordinary street', 'Day 100'), q002=('A government office', 'Day 2'), q004=('An airport', 'Nothing to declare'), r01=('A border fence', 'Four years of work'), q007=('A street, day 5', 'Everybody is packing'), q011=('The Ministry of Money', 'About 180 currencies'), q013=('The new treasury', 'Real public debt: over $100 trillion'), q016=('Two hospitals', 'Same job, same country'), r04=('Every road on Earth', '27 million soldiers with shovels'), q020=('Sweden, September 3, 1967', 'This really happened'), q022=('Law number 1', '7,000 languages'), q024=('A storage site', 'Real total: more than 12,000 warheads'), r20=('A secret service', 'Not anymore'), q027=('The World Cup final', 'One team'), q030=('The embassy district', 'Now serving lunch'), q036=('Bir Tawil', 'A real place'), q037=('The capital of the world', 'Population: 40,000'), q040=('Ines Moreno', 'School bus driver, president of the world'), q043=('The DMZ, Korea', 'Real wildlife refuge, by accident'), q045=('The gate', 'Nora and Tariq, still at work'), q048=('The same street', 'Day 100'), q054=('The Republic of Elm Street', 'Population: 212'), q057=('The white line', 'Ines, on a plastic chair'), r08=('Baarle, Belgium / Netherlands', 'A real town'), r09=('A wedding', 'Two sides, one cake'), q065=('The last village', 'Nine weeks later'), q066=('Lisbon to Singapore', 'One ticket'), q068=('Norway', 'Law number 44'), q069=('Lagos, Nigeria', 'Law number 44'), q071=('The dam', 'Year 2'), q072=('Downstream', 'The same river'), q078=('A basement', 'Two old folders'), q080=('Ines', 'Live, everywhere'), q085=('A line in a field', 'Year 3'), q087=('The coffee stand at the gate', "Nobody's side"), r14=('The agreement', '411 of 412'), q097=('A flag factory', 'Year 5'), q098=('Elm Street', 'Still independent'), r18=('The way to school', 'Four countries, eleven minutes'), q101=('A city in the Andes', 'Year 12'), r19=('School bus, line 9', 'Driver: Ines'), q105=('A soup war', 'Six years without talking'), q106=('A tank park', 'Year 35'), r26=('Antarctica', 'No lines'), q107=('The gate', 'Nora is 81. Tariq is 79.'), q110=('Elias, 88', 'And his granddaughter'))
def cards(s, t, D):
    o = []; R = lambda sp, a=.4, b=None, y=150: o.append((sp, a, min(b or D - .12, D - .12), None, y, 1)); L = lambda sp, a=.4, b=None, y=500: o.append((sp, a, min(b or D - .12, D - .12), 36, y, -1)); q = lambda a, d=1.6: sm(t, a, a + d); W = lambda w, n=0: WT(s, w, n); N = lambda x: f'{x:,.0f}'
    mid = lambda sp, a, b, y: o.append((sp, a, b, 640 - sp.shape[1] / K / 2, y, 1))
    def cnt(lb, v, a, sub='', col=GOLD, f=N, d=1.4, vc=INK, side=R, pre=.35, **k): side(stat(lb, up(v, t, a - pre, a - pre + d, f), sub, col, vc), max(.1, a - pre), **k)
    if s in T_: L(tag(*T_[s], col=GOLD), .25, 3.4, 528)
    if s == 'h01': o.append((button(0), .35, D + 1, 640 - 295, 440, 1))
    if s == 'h02': p = 1 - abs(sm(t, CLICK - .12, CLICK) - sm(t, CLICK + .06, CLICK + .25)) if 0 else sm(t, CLICK - .12, CLICK) * (1 - sm(t, CLICK + .1, CLICK + .3)); t < CLICK + .75 and o.append((button(p), -1, CLICK + .75, 640 - 295, 440, 1)); u = sm(t, 0, CLICK - .15); t < CLICK + .5 and o.append((cursor(), -1, CLICK + .5, 960 - 250 * u, 680 - 175 * u + 6 * p, 0))
    if s in ('h03', 'h04', 'h05'): x = dict(h03='NO FLAGS', h04='NO ENEMIES', h05='NO PASSPORTS')[s]; mid(big(x, 96), .08, D + 1, 300)
    if s == 'h06': mid(big('1 COUNTRY', 104), W('one', 0) - .1 if len([1 for w, _ in VZ['d'][s][1] if w.lower().strip('.,') == 'one']) else 1.8, D + 1, 290)
    if s == 'h07': mid(big('THE END OF WAR?', 88), W('end') - .2, W('Or') - .05, 170); mid(big('OR THE WORST ONE?', 88, (255, 90, 70)), W('Or'), D + 1, 170)
    if s == 'h08': mid(big('8 BILLION. 1 COUNTRY?', 84), W('eight') - .1, D + 1, 170)
    if s == 'h09': cnt('SIMULATION', 50, W('fifty'), 'day by day', f=lambda x: f'{x:.0f} years', d=.9)
    if s == 'h12': cnt('SPENT ON ARMIES IN 2025', 2.9, W('three'), 'Source: SIPRI', f=lambda x: f'${x:.1f} trillion')
    if s == 'h13': cnt('CITIES THAT WANT TO BE THE CAPITAL', 33, W('thirty-three'), 'Day 1', d=.9)
    if s == 'h14': cnt('VOTERS', 5.9, W('Six') + .1, 'Everyone over 18, estimate', f=lambda x: f'{x:.1f} billion', d=.8)
    if s == 'q002': cnt('PEOPLE WITH NO NATIONALITY', 4.4, W('four'), 'UN refugee agency', f=lambda x: f'{x:.1f} million')
    if s == 'q006': cnt('WOULD MOVE ABROAD FOR GOOD', 900, W('nine'), 'Gallup survey, 2021', f=lambda x: f'{x:.0f} million')
    if s == 'q010': cnt('PEOPLE ON THE MOVE', 60, W('sixty'), 'Simulation, first month', f=lambda x: f'{x:.0f} million')
    if s == 'q011': cnt('CURRENCIES', 180, W('one'), 'Now: 1')
    if s == 'q016': R(bars('SAME JOB, SAME COUNTRY', [('Nurse 1', '$300', .05, RED), ('Nurse 2', '$6,000', 1., GREEN)], q(W('twenty') - .3)), W('twenty') - .5, None, 400)
    if s == 'r04': cnt('SOLDIERS', 27, W('twenty-seven'), 'about 27 million, worldwide', f=lambda x: f'{x:.0f} million')
    if s == 'q018': R(stat('ON STRIKE', 'everybody', 'Day 16', RED, RED), W('strike') - .6)
    if s == 'q019': R(bars('THE WORLD DRIVES ON THE...', [('Right', '2 in 3', .65, RED), ('Left', '1 in 3', .35, BLUE)], q(W('third') - .3)), W('third') - .5, W('nine') - .4); R(stat('TIME BEFORE THE CRASH', f'{max(0, min(9, 9 - 8 * (t - W("nine")) / 1.0)):.0f} s', '', RED, RED), W('nine') - .3)
    if s == 'q021': R(bars('THE VOTE', [('Left side', '35%', .35, BLUE), ('Right side', '65%', .65, RED)], q(.5)), .3)
    if s == 'q022': cnt('LIVING LANGUAGES', 7000, W('seven'), 'Real figure', f=lambda x: f'{x:,.0f}+')
    if s == 'q024': cnt('NUCLEAR WARHEADS', 12000, W('twelve'), 'Real figure, SIPRI', RED, f=lambda x: f'{x:,.0f}+')
    if s in ('q025', 'q026'): a = W('missing') if s == 'q025' else .3; R(stat('WARHEADS MISSING', '1', 'Nobody has been told', RED, RED), a - .2)
    if s == 'q031': cnt('RIVER BASINS SHARED BY COUNTRIES', 300, W('three'), 'Real figure', BLUE, f=lambda x: f'{x:.0f}+')
    if s == 'q033': cnt('CITIES THAT WANT TO BE THE CAPITAL', 33, W('thirty-three'), 'Day 59', d=.9)
    if s == 'q035': cnt('CLAIMED BY NOBODY', 2060, W('two'), 'A real place', f=lambda x: f'{x:,.0f} km²')
    if s == 'q037': cnt('COFFEE MACHINES', 1, W('one'), 'for 40,000 officials', d=.1)
    if s == 'q039': cnt('VOTES COUNTED', 5.9, W('Almost'), '', f=lambda x: f'{x:.1f} billion')
    if s == 'q041': cnt('CALLS ON THE FIRST DAY', 140e6, W('one'), '', RED)
    if s == 'q050': mid(big('IT HAS STARTED', 96), W('It') - .05, D + 1, 190)
    if s == 'q051': cnt('VIEWS', 100e6, W('hundred'), 'In one hour', RED)
    if s == 'q060': R(stat('PRICE TO CROSS', '1 candy', 'Day 121', GOLD), W('one') - .4)
    if s == 'q061': a, b, c = W('coin'), W('form'), W('uniform'); R(stat('PRICE TO CROSS', '1 coin' if t < b - .2 else '1 coin + form' if t < c - .2 else 'open the bag', 'Day 128' if t < b - .2 else 'Day 135' if t < c - .2 else 'Day 140', GOLD if t < c - .2 else RED), a - .4)
    if s == 'q062': cnt('FROM A CANDY TO A CUSTOMS OFFICE', 19, W('nineteen'), '', RED, f=lambda x: f'{x:.0f} days')
    if s == 'q064': R(stat('TOKYO', '00:00', 'Powered by the Sahara, 16:00', GOLD), W('midnight') - .3)
    if s == 'q067': R(bars('HOW RICH THE WORLD IS', [('Before', '100', .5, GR), ('In theory', '200', q(W('twice') - .3), GOLD), ('In the simulation', '133', .665 * q(W('third') - .3), RED)], 1.), .4)
    if s == 'r11': cnt('CALLS ON HOLD', 900e6, W('Nine'), 'Estimated wait: 11 years', RED)
    if s == 'q073': R(bars('WHO IS FASTER?', [('The answer', '40 days', 1. * q(.3, .8), RED), ('The rice', '20 days', .5 * q(W('rice') - .2, .8), GREEN)], 1.), .15)
    if s == 'q074': xs = np.arange(0, 60); R(chart('PRICE OF BREAD, EVERYWHERE', xs, [1 + 2.1 / (1 + math.exp(-(x - 30) / 5)) for x in xs], sm(t, .4, D * .7), 'x', [(3, 'day 1'), (30, '30'), (56, '60')], y0=0, col=RED, dec=1), .3)
    if s == 'q081': R(stat('VOTERS', '5.9 billion', 'One question', GOLD), .3)
    if s == 'q083': cnt('MAPS RECEIVED', 412, W('four'), 'None of them match', RED)
    if s == 'q084': R(stat('EARTHS NEEDED', '3', 'We have 1', RED, RED), W('three') - .3)
    if s == 'r13': cnt('NEW GATES', 900, W('nine'), 'And 400 walls, in one week', RED)
    if s == 'q091': a, b = W('Four'), W('Eleven'); L(bars('CROSSED THE GATE SINCE DAY 1', [('Went and came back', '3,989,000', q(a - .2), GOLD), ('Stayed', '11,000', .012 if t > b - .2 else 0, RED)], 1.), a - .4, None, 150)
    if s == 'q096': cnt('SMALL COUNTRIES', 2304, W('two'), 'One passport', GOLD)
    if s == 'r24': cnt('PASSPORTS, DAY 1', 190, W('hundred'), '', f=lambda x: f'{x:.0f} million', b=W('second') - .2); R(stat('ALREADY LOST', '1 million', 'Day 2', RED, RED), W('second'))
    if s == 'q100': R(stat('YEAR 12', '03:00', 'Simulation', RED, RED), W('three') - .3)
    if s == 'q102': n = 1 if t < W('forty') - .1 else 40 if t < W('hundred') - .3 else 400; R(stat('PLANES ON THE WAY', str(n), 'Permission needed: 0', GOLD), W('first') - .2)
    if s == 'q103': R(stat('RESCUERS FROM', '60 places', '', GOLD), W('sixty') - .3)
    if s == 'q113': o.append((button(0), .25, D + 1, 640 - 295, 440, 1))
    return o
PINS.clear(); PINS.update(q035=[('BIR TAWIL', 33.75, 21.95, 3.2, 99, RED), ('EGYPT', 30, 25.5, .6, 4.6, GR), ('SUDAN', 31, 17.6, 1.0, 4.6, GR)], q042=[('NORTH KOREA', 126.6, 39.6, 1.6, 99, GR), ('SOUTH KOREA', 127.8, 36.6, 2.1, 99, GR)], q047=[('THE GATE', 21, 46, 6.4, 99, GOLD)], q064=[('SAHARA', 8, 23, .4, 4.2, GOLD), ('TOKYO', 139.7, 35.7, 5.4, 99, BLUE)], r11=[('BIR TAWIL', 33.75, 21.9, 1.2, 99, GOLD)], q074=[('THE DRY VALLEY', 78, 26, .3, 3.4, RED)], q091=[('THE GATE', 20.8, 46, .3, 99, GOLD)], q100=[('THE ANDES', -71.8, -14.2, 5.4, 99, RED)], q102=[('THE ANDES', -71.8, -14.2, .3, 99, RED)], q109=[('THE SAME TOWN', 21, 46, 5.0, 99, GOLD)], q033=[('NEW YORK', -74, 40.7, .4, 3.6, BLUE), ('LONDON', -.1, 51.5, 2.6, 7.0, RED), ('CAIRO', 31.2, 30, 3.4, 8.2, GOLD), ('DELHI', 77.2, 28.6, 5.6, 99, GREEN), ('BEIJING', 116.4, 39.9, 6.6, 99, PUR)])
C.hud, C.cards = hud, cards
if __name__ == '__main__': C.main()
