# usa2: same years 1-118 as the approved preview; afterwards population levels off and the sea slows down like in "World"
import csv, os
H = os.path.dirname(os.path.abspath(__file__)); R = list(csv.DictReader(open('/home/claude/sim4/sim/usa.csv'))); sm = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(min(max((x - a) / (b - a), 0), 1)); K = 'southwest pacific lakes coast plains northeast'.split(); W = {k: float(R[117][k]) for k in K}; sea = float(R[117]['sea_m']); O = []
ST = [(118, 49), (150, 45), (200, 38), (260, 33), (300, 28), (340, 20), (390, 7), (411, 2), (412, 1), (701, 1), (702, 61), (1000, 61)]; CT = [(88, 1), (98, 5), (118, 5), (200, 7), (300, 14), (412, 32), (520, 48), (650, 61), (701, 61), (702, 1), (1000, 1)]
def st(T, y):
    for (a, x), (b, z) in zip(T, T[1:]):
        if y <= b: return x if y < b and T is ST and (b - a) < 3 else round(x + (z - x) * (y - a) / (b - a)) if y >= a else x
    return T[-1][1]
for y in range(1, 1001):
    r = dict(R[y - 1])
    if y > 118:
        g = .0016 * (1 - sm(y, 170, 230)) - .0011 * sm(y, 190, 280) + .0010 * sm(y, 640, 760); W = {k: v * (1 + g + (.0009 if k == 'southwest' and 135 < y < 220 else 0) - (.0040 * sm(y, 200, 210) * (1 - sm(y, 240, 260)) if k == 'plains' else 0)) for k, v in W.items()}; sea += .0125 * (1 - sm(y, 118, 420)) + .0050 * sm(y, 118, 420); r.update({k: round(v, 2) for k, v in W.items()}, population=round(sum(W.values()) * 1e6), sea_m=round(sea, 2), stars=st(ST, y), blocks=st(CT, y))
    O.append(r)
w = csv.DictWriter(open(H + '/../sim/usa.csv', 'w', newline=''), list(O[0])); w.writeheader(); w.writerows(O)
for y in (118, 128, 150, 180, 206, 230, 300, 340, 345, 412, 500, 650, 688, 702, 800, 1000): r = O[y - 1]; print(y, round(r['population'] / 1e6, 1) if not isinstance(r['population'], str) else r['population'], r['sea_m'], r['stars'], r['blocks'], r['lakes'])
