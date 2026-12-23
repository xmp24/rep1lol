# timeline4.py -> shots4.json {id: [mod, scene, f0, f1, D, step]} (frames at 60 fps, every video starts at 0) and voz4.json {v: [[t, id]]}
import json, os, guion as GU
H = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(H + '/../voz/dur.json')); SH, VZ = {}, {}
TAIL = dict(w09=1.7, o08=.7, u31=1.3, p27=1.3, w08=.15, o05=.1, u20b=.4, p12=.4); FULL60 = {'u10', 'p15'}; LAG = dict(w09=.35)
for v in GU.V:
    f, L = 0, []
    for k, q, _ in GU.rows(v): m, sn = q.split(':'); lag = LAG.get(k, .08); d = lag + D[k][0] + .10 + TAIL.get(k, 0); n = round(d * 30) * 2; SH[k] = [m, k if m == 'm' else sn, f, f + n, n / 60, 1 if k in FULL60 else 2]; L.append([round(f / 60 + lag, 3), k]); f += n
    VZ[v] = L; print(v, f / 60, len(L))
json.dump(SH, open(H + '/shots4.json', 'w')); json.dump(dict(v=VZ, d=D), open(H + '/voz4.json', 'w'), ensure_ascii=False)
