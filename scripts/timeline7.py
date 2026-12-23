# timeline7.py -> shots4.json, voz4.json (key 'O'), partes.json   (USA larga). Los planos u* conservan su duracion exacta (clips s4raw-u* ya hechos)
import json, os, guion as GU
H = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(H + '/../voz/dur.json')); SH, L, f = {}, [], 0; S4 = json.load(open('/home/claude/sim4/scripts/shots4.json')); U4 = {k: t for t, k in json.load(open('/home/claude/sim4/scripts/voz4.json'))['v']['U']}
TAIL = dict(h02=.1, h08=.4, h09=.2, h12=.35, q004=.3, q011=.15, q014=.35, q016=.3, q018=.2, q020=.15, q021=.4, q023=.3, q025=.5, q029=.35, q034=.3, q036=.25, q039=.5, q042=.25, q043=.3, q045=.6, q047=.3, q050=.3, q051=.4, q053=.35, q054=.3, q055=.7, q058=.3, q062=.5, q065=.3, q067=.2, q069=.3, q072=.4, q074=.4, q078=.3, q079=.8, q081=.6, q083=.5, q084=.7, q085=.5, q086=.5, q087=.3, q092=.3, q093=.3, q095=.5, q097=.4, q098=.4, q091=.6, q113=.4, q114=.4, q117=.7, q119=.7, q120=1.2, q121=1.0)
for k, q, _ in GU.rows():
    m, sn = q.split(':'); lag = .05 if k[0] == 'h' else .08
    if k[0] == 'u': n = S4[k][3] - S4[k][2]; lag = round(U4[k] - S4[k][2] / 60, 3)
    else: n = round((lag + D[k][0] + (.04 if k[0] == 'h' else .20) + TAIL.get(k, 0)) * 30) * 2
    SH[k] = [m, k if m == 'm' else sn, f, f + n, n / 60, S4[k][5] if k[0] == 'u' else 2]; L.append([round(f / 60 + lag, 3), k]); f += n
json.dump(SH, open(H + '/shots4.json', 'w')); json.dump(dict(v=dict(O=L), d={k: D[k] for _, k in L}), open(H + '/voz4.json', 'w'), ensure_ascii=False); ids = [k for _, k in L]; P, c, t = [], [], 0; T = f / 14
for k in ids:
    c.append(k); t += SH[k][3] - SH[k][2]
    if t >= T * .97 and len(P) < 13: P.append(c); c, t = [], 0
P.append(c); json.dump(dict(O=P), open(H + '/partes.json', 'w')); print(len(ids), 'planos', f, 'fotogramas', round(f / 3600, 2), 'min', len(P), 'partes; gancho', SH['u03'][2] / 60, 's')
