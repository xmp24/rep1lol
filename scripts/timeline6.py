# timeline5.py -> shots4.json, voz4.json (one video, key 'O'), partes.json
import json, os, guion as GU
H = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(H + '/../voz/dur.json')); SH, L, f = {}, [], 0
TAIL = dict(h02=.1, h08=.35, h14=.25, q009=.15, q018=.25, q026=.3, q014=.2, q045=.5, q078=.8, q082=.6, q083=.8, q087=.4, q093=.3, q105=.3, q108=.8, q118=.3, q122=.6, q132=.5, q139=.3, q143=.5, q144=.5, q146=.5, q149=.8, q151=.6, q152=.3, q155=.4, q157=.5, q158=.3, q159=.4, q160=.2, q161=.3, q162=.5, q166=.9, q168=.5, q169=1.1)
for k, q, _ in GU.rows(): m, sn = q.split(':'); lag = .05 if k[0] == 'h' else .08; d = lag + D[k][0] + (.04 if k[0] == 'h' else .21) + TAIL.get(k, 0); n = round(d * 30) * 2; SH[k] = [m, k if m == 'm' else sn, f, f + n, n / 60, 2]; L.append([round(f / 60 + lag, 3), k]); f += n
old = json.load(open(H + '/shots4.json')) if os.path.exists(H + '/shots4.json') else {}; bad = [k for k in SH if k in old and k[0] != 'h' and old[k][3] - old[k][2] != SH[k][3] - SH[k][2]]; bad and print('CAMBIAN', bad)
json.dump(SH, open(H + '/shots4.json', 'w')); json.dump(dict(v=dict(O=L), d={k: D[k] for _, k in L}), open(H + '/voz4.json', 'w'), ensure_ascii=False); ids = [k for _, k in L]; P, c, t = [], [], 0; T = f / 16
for k in ids:
    c.append(k); t += SH[k][3] - SH[k][2]
    if t >= T * .97 and len(P) < 15: P.append(c); c, t = [], 0
P.append(c); json.dump(dict(O=P), open(H + '/partes.json', 'w')); print(len(ids), 'planos', f, 'fotogramas', round(f / 3600, 2), 'min', len(P), 'partes', 'gancho', SH['q001'][2] / 60)
