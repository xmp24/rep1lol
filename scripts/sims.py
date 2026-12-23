#!/usr/bin/env python3
"""Four toy simulations (fixed seed): W world, O one country, U USA, P Indonesia. Every invented number of the previews comes from here.
Real starting points: see FUENTES.md. Year 1 = 2027."""
import csv, json, math, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = H + '/../sim/'; os.makedirs(D, exist_ok=True)
sm = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(min(max((x - a) / (b - a), 0), 1))
def out(n, R): w = csv.DictWriter(open(D + n + '.csv', 'w', newline=''), list(R[0])); w.writeheader(); w.writerows(R)
def world():
    # calibrated to the UN medium path: 8.3 bn now, peak about 10.3 bn around 2084; after that fertility stays at 1.75
    p, sea, R = 8.30e9, 0., []
    for y in range(1, 1001):
        g = .0084 * (1 - sm(y, -13, 64)) - .0042 * sm(y, 44, 130) + .0030 * sm(y, 230, 420)
        ev = ''
        if y == 214: p *= .86; ev = 'grid failure: half of the lights out, bad decade'
        R.append(dict(year=y, population=round(p), sea_m=round(sea, 2), event=ev)); p *= 1 + g; sea += .0045 + .0085 * sm(y, 10, 90) - .008 * sm(y, 150, 400)
    return R
def one():
    # one country: same people, unity index falls as decisions pile up in one capital
    R, u = [], 100.
    for d in range(1, 366):
        cand = round(40 * (1 - math.exp(-d * 24 / 14))) if d == 1 else round(40 + 260 * sm(d, 1, 60)); u -= .02 + .42 * sm(d, 20, 120)
        R.append(dict(day=d, population=round(8.30e9 * (1 + .0084 * d / 365)), capital_candidates=cand, unity=round(max(u, 0), 1), borders=1 if d >= 100 else 0))
    return R
SW, NW_, LK, CO, PL, NE = 'southwest pacific lakes coast plains northeast'.split()
def usa():
    # 342.3 M people split in six regions (approx. shares); water, river and sea push people around
    P = {SW: 25.0, NW_: 52.0, LK: 88.0, CO: 82.0, PL: 45.0, NE: 50.3}; R, left, sea = [], 0., 0.
    for y in range(1, 1001):
        nat = .0018 * (1 - sm(y, 0, 5)) - .0022 * sm(y, 4, 40) + .0030 * sm(y, 90, 160); mig = .0012
        P = {k: v * (1 + nat + mig) for k, v in P.items()}
        dry = .034 * sm(y, 18, 22) * (1 - sm(y, 30, 42)); m = P[SW] * dry; P[SW] -= m; left += m; P[LK] += .7 * m; P[PL] += .1 * m; P[NE] += .2 * m
        fl = P[CO] * (.012 * sm(y, 50, 56) * (1 - sm(y, 60, 72)) + .0045 * sm(y, 62, 80) * (1 - sm(y, 100, 130))); P[CO] -= fl; P[LK] += .5 * fl; P[NE] += .3 * fl; P[PL] += .2 * fl
        if y == 88: P[NW_] *= .9985
        R.append(dict(year=y, population=round(sum(P.values()) * 1e6), **{k: round(v, 2) for k, v in P.items()}, left_southwest=round(left, 2), sea_m=round(sea, 2), blocks=0 if y < 89 else min(5, 1 + (y - 89) // 2), stars=50 if y < 118 else 49)); sea += .0065 + .008 * sm(y, 10, 80) - .007 * sm(y, 150, 400)
    return R
def indo():
    # 287 M, 55 % on Java; the north coast sinks 3.5 cm/yr, less and less as pumping stops; 17,380 islands
    j, o = 287 * .55, 287 * .45; line, isl, R, mv = 0., 17380, [], 0.
    for y in range(1, 1001):
        g = .0078 * (1 - sm(y, 0, 42)) - .0026 * sm(y, 30, 80); m = j * (.0012 + .021 * sm(y, 46, 49) * (1 - .72 * sm(y, 58, 80)) * (j > 60)); j = j * (1 + g) - m; o = o * (1 + g) + m; mv += m if 47 <= y <= 56 else 0
        line += (.035 * (1 - .75 * sm(y, 20, 60))) + .004 + .006 * sm(y, 10, 70); isl = 17380 - 2310 * sm(y, 12, 88) - 1500 * sm(y, 90, 400)
        R.append(dict(year=y, population=round((j + o) * 1e6), java=round(j * 1e6), other=round(o * 1e6), java_pct=round(100 * j / (j + o), 1), line_m=round(line, 2), islands=round(isl), krakatau_m=round(min(110 + 6.1 * (y + 8), 390)) if y < 47 else 60 + 5 * (y - 47), moved_10y=round(mv, 1)))
    return R
if __name__ == '__main__':
    for n, f in dict(world=world, one=one, usa=usa, indo=indo).items(): out(n, f())
    g = lambda n: list(csv.DictReader(open(D + n + '.csv')))
    W, O, U, P = map(g, ('world', 'one', 'usa', 'indo')); q = max(W, key=lambda r: int(r['population'])); print('W peak', q); [print({k: r[k] for k in ('year', 'population', 'sea_m')}) for r in W if int(r['year']) in (1, 23, 90, 120, 213, 214, 1000)]
    [print(r) for r in O if int(r['day']) in (1, 2, 100)]; [print(r) for r in U if int(r['year']) in (1, 4, 19, 30, 34, 52, 60, 70, 88, 98, 118)]; [print(r) for r in P if int(r['year']) in (1, 19, 23, 40, 47, 56, 57, 80, 96, 112)]
