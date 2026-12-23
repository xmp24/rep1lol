# timeline7.py -> shots4.json, voz4.json (key 'O'), partes.json   (Indonesia larga). Los planos p* conservan su duracion exacta (clips s4raw-p* ya hechos)
import json, os, guion as GU
H = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(H + '/../voz/dur.json')); D0 = json.load(open('/home/claude/sim4/voz/dur.json')); D.update({r[0]: D0[r[0]] for r in GU.PR}); SH, L, f = {}, [], 0; S4 = json.load(open('/home/claude/sim4/scripts/shots4.json')); U4 = {k: t for t, k in json.load(open('/home/claude/sim4/scripts/voz4.json'))['v']['P']}
TAIL = dict(h02=.1, h08=.3, h11=.35, h12=.4, n005=.4, n006=1.5, n007=.3, n009=.3, n010=.5, n014=.5, n016=1.2, n018=.3, t01=.5, n020=.3, n022=.4, t03=.5, n023=.3, n024=.4, n026=.3, n028=.5, n030=.6, n033=.5, n034=.4, n036=.4, n037=.4, n038=.5, n039=1.4, n041=.6, n042=.9, n043=.4, n046=.4, n047=.6, t05=.3, t07=1.6, n049=.5, n052=.3, n053=.4, n056=.5, n057=.4, n059=.4, n060=.6, n061=.4, n064=.4, n068=.4, n070=.4, t09=.4, n072=.5, n073=.5, n074=.4, n076=.4, n077=.4, t10=.4, n080=1.0, n082=.3, n083=.8, n084=1.2, n085=.8, n086=.4, n087=.9, n088=1.0)
for k, q, _ in GU.rows():
    m, sn = q.split(':'); lag = .05 if k[0] == 'h' else .08
    if k[0] == 'p': n = S4[k][3] - S4[k][2]; lag = round(U4[k] - S4[k][2] / 60, 3)
    else: n = round((lag + D[k][0] + (.04 if k[0] == 'h' else .20) + TAIL.get(k, 0)) * 30) * 2
    SH[k] = [m, k if m == 'm' else sn, f, f + n, n / 60, S4[k][5] if k[0] == 'p' else 2]; L.append([round(f / 60 + lag, 3), k]); f += n
json.dump(SH, open(H + '/shots4.json', 'w')); json.dump(dict(v=dict(O=L), d={k: D[k] for _, k in L}), open(H + '/voz4.json', 'w'), ensure_ascii=False); ids = [k for _, k in L]; P, c, t = [], [], 0; T = f / 15
for k in ids:
    c.append(k); t += SH[k][3] - SH[k][2]
    if t >= T * .97 and len(P) < 14: P.append(c); c, t = [], 0
P.append(c); json.dump(dict(O=P), open(H + '/partes.json', 'w')); print(len(ids), 'planos', f, 'fotogramas', round(f / 3600, 2), 'min', len(P), 'partes; gancho', SH['p03'][2] / 60, 's')
