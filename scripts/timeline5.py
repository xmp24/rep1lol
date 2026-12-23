# timeline5.py -> shots4.json, voz4.json (one video, key 'O'), partes.json
import json, os, guion as GU
H = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(H + '/../voz/dur.json')); SH, L, f = {}, [], 0
TAIL = dict(q049=.25, q082=.2, r07=.5, r16=.7, q089=.4, q028=.2, q079=.25, q103=.5, q111=.35, q112=.15, q113=.9, r10=.2, q041=.2, q012=.15, q092=.3, h02=.35, h15=.2, h16=.35, h03=-.06, h04=-.06, h05=-.06)
for k, q, _ in GU.rows(): m, sn = q.split(':'); lag = .05 if k[0] == 'h' else .08; d = lag + D[k][0] + (.04 if k[0] == 'h' else .10) + TAIL.get(k, 0); n = round(d * 30) * 2; SH[k] = [m, k if m == 'm' else sn, f, f + n, n / 60, 2]; L.append([round(f / 60 + lag, 3), k]); f += n
old = json.load(open(H + '/shots4.json')) if os.path.exists(H + '/shots4.json') else {}; bad = [k for k in SH if k in old and k[0] != 'h' and old[k][3] - old[k][2] != SH[k][3] - SH[k][2]]; assert not bad, bad
json.dump(SH, open(H + '/shots4.json', 'w')); json.dump(dict(v=dict(O=L), d={k: D[k] for _, k in L}), open(H + '/voz4.json', 'w'), ensure_ascii=False); ids = [k for _, k in L]; P, c, t = [], [], 0; T = f / 16
for k in ids:
    c.append(k); t += SH[k][3] - SH[k][2]
    if t >= T * .97 and len(P) < 15: P.append(c); c, t = [], 0
P.append(c); json.dump(dict(O=P), open(H + '/partes.json', 'w')); print(len(ids), 'planos', f, 'fotogramas', round(f / 3600, 2), 'min', len(P), 'partes', 'gancho', SH['q001'][2] / 60)
