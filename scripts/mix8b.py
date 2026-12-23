# mix5.py LANG OUT.wav : voice of LANG + ducked music + soft effects, -14 LUFS, TP <= -1.5.  beds (music, fx) are built once in ../out/bed_*.npy
import math, sys, os, json, subprocess, numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.ndimage import uniform_filter1d, maximum_filter1d
from scipy.signal import resample_poly, butter, sosfilt
H = os.path.dirname(os.path.abspath(__file__)); SR = 48000; LG, OUT = sys.argv[1], sys.argv[2]; SH = json.load(open(H + '/shots4.json')); Z = json.load(open(H + '/voz4.json')); L = Z['v']['O']; ids = [k for _, k in L]; T0 = {k: t for t, k in L}; N = int(SH[ids[-1]][3] / 60 * SR); VO = None
db = lambda x: 20 * np.log10(np.sqrt(np.mean(np.square(x, dtype=np.float64))) + 1e-9); dec = lambda f: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
# musica: ../mus2/mus2.json (toma, tramo, dB, entrada, pista, segundo de la pista)
SFX = {'h02': [('click', 1.7, -6), ('impact_big', 1.75, -11)], 'h03': [('sub_drop', 0, -11)], 'h04': [('whoosh_heavy', 0, -13)], 'h05': [('sub_drop', 0, -13)], 'h07': [('sub_drop', 'berhenti', -12)], 'h12': [('impact_big', .1, -13)], 'p12': [('impact_big', 2.2, -9)], 'p13': [('whoosh_heavy', 0, -14)], 'n002': [('sub_drop', 'naik', -13)], 'n006': [('impact_big', 1.1, -8), ('sub_drop', .9, -9)], 'n014': [('click', .4, -12)], 'n016': [('sub_drop', 2.9, -12)], 'n020': [('sub_drop', 0, -15)], 'n023': [('whoosh_heavy', 0, -14)], 'n031': [('sub_drop', 'berhenti', -10)], 'n038': [('sub_drop', 0, -15)], 'n041': [('impact_big', 'Masih', -13)], 'n054': [('whoosh_heavy', .8, -15)], 'n057': [('sub_drop', 0, -11)], 'n060': [('whoosh_heavy', .4, -14)], 'n084': [('impact_big', 3.6, -14)], 'n088': [('sub_drop', 0, -14)]}
KT = {'n038': [(5.4 + .26 * i, -9) for i in range(6)], 'n039': [(.05, -4), (.62, -4), (1.2, -4), (2.6, -15), (2.9, -15), (3.2, -15)], 'n040': [(.4 + .62 * i, -12) for i in range(10)], 'n041': [(.3 + .35 * i, -14) for i in range(18)], 'n043': [(.8 + 1.57 * i, -14) for i in range(4)], 'n058': [(.35 * i, -12) for i in range(24)], 'n059': [(.2 * i, -11) for i in range(16)], 'n071': [(6.4 + .27 * i, -11) for i in range(10)], 'n072': [(.39 * i, -13) for i in range(14)], 'n087': [(.63 * i, -12) for i in range(12)], 'n088': [(.15, -6), (.55, -6), (.95, -6), (3.3, -9), (3.7, -9)]}
os.makedirs(H + '/../cama2', exist_ok=True); B = H + '/../cama2/bed'
def bed():
    MU = json.load(open(H + '/../mus2/mus2.json')); mus = np.zeros((N, 2), np.float32); st = [SH[q[0]][2] / 60 for q in MU] + [N / SR]
    def bq(f, g, q): A = 10 ** (g / 40); w = 2 * np.pi * f / SR; a = np.sin(w) / (2 * q); c = np.cos(w); z = np.array([1 + a * A, -2 * c, 1 - a * A, 1 + a / A, -2 * c, 1 - a / A]); return z / z[3]
    EQ = np.vstack([butter(2, 32, 'hp', fs=SR, output='sos'), bq(2300, -3, .6), bq(4200, -1.5, 1.)]); KW = np.array([[1.53512485958697, -2.69169618940638, 1.19839281085285, 1, -1.69065929318241, .73248077421585], [1, -2, 1, 1, -1.99004745483398, .99007225036621]])
    for i, (k, f, g, ty, tit, off) in enumerate(MU):
        nx = MU[i + 1][3] if i + 1 < len(MU) else None; pre = 0 if i == 0 else (.03 if ty != 's' else 1.); post = 0 if nx is None else (.8 if nx != 's' else 1.5); a = int((st[i] - pre) * SR); n = min(N - a, int((st[i + 1] + post) * SR) - a); x = dec(H + '/../mus2/' + f)[int((2 - pre) * SR):][:n]
        if len(x) < n: x = np.pad(x, ((0, n - len(x)), (0, 0)))
        x = sosfilt(EQ, x, axis=0).astype(np.float32); hl = 10 * np.log10(np.maximum(uniform_filter1d(np.mean(x.astype(np.float64) ** 2, 1), int(4 * SR), mode='nearest'), 0) + 1e-9); rf = 10 * np.log10(np.mean(10 ** (hl / 10))); v = uniform_filter1d(np.clip((rf - hl) * .55, -5, 9), SR, mode='nearest'); tt = np.arange(n) / SR; T = n / SR
        if nx == 'g': v += 2.5 * np.clip((tt - (T - post - 5)) / 5, 0, 1) ** 1.5       # crescendo hacia el giro
        if ty == 'g': v += 1.5 * np.exp(-np.maximum(tt - pre, 0) / 1.5)               # acento al entrar
        x *= (10 ** (v / 20))[:, None].astype(np.float32); x *= np.float32(10 ** ((-20 + g - db(sosfilt(KW, x, axis=0))) / 20)); q = np.minimum(1, .5 / np.maximum(maximum_filter1d(np.abs(x).max(1), 960), 1e-6)); x *= uniform_filter1d(q, 480)[:, None].astype(np.float32)
        if i: p = max(2, int(pre * SR)); x[:p] *= np.sin(np.linspace(0, np.pi / 2, p, dtype=np.float32))[:, None]
        if nx: p = int((post + (0 if nx != 's' else 1.)) * SR); x[-p:] *= np.cos(np.linspace(0, np.pi / 2, p, dtype=np.float32))[:, None]
        if not nx: p = int(1.2 * SR); x[-p:] *= np.linspace(1, 0, p, dtype=np.float32)[:, None] ** .7
        mus[a:a + n] += x; del x, v, hl, q, tt
    mus *= 10 ** ((-32. - db(mus)) / 20); t = np.arange(N) / SR; mus *= (10 ** (np.interp(t, [0, SH['p05'][2] / 60, SH['p05'][2] / 60 + 3], [4, 4, 1.0]) / 20)).astype(np.float32)[:, None]; np.save(B + '_m.npy', mus); del mus
    fx = np.zeros((N, 2), np.float32); r = np.random.default_rng(3)
    def put(n, t, d):
        if n == 'click': q = np.arange(int(.05 * SR)) / SR; x = (np.sin(2 * np.pi * 1900 * q) * np.exp(-q * 160) + .6 * r.normal(size=len(q)) * np.exp(-q * 420)); x = np.stack([x, x], 1)
        else: x = dec(H + f'/../aud/{n}.flac')
        x = x * 10 ** (d / 20) * .5 / np.abs(x).max(); i = max(0, int(t * SR)); m = min(len(x), N - i); fx[i:i + m] += x[:m].astype(np.float32)
    for i, k in enumerate(ids[1:]):
        if SH[k][0] != SH[ids[i]][0] or k[0] == 'h': put('whoosh_fast', SH[k][2] / 60 - .15, -19 if k[0] != 'h' else -16)
    w = {k: {x.lower().strip('.,?!'): a for x, a in reversed(Z['d'][k][1])} for k in SFX}
    for k, Q in SFX.items():
        for n, a, d in Q: put(n, T0[k] + w[k][a.lower().strip('.,?!')] if isinstance(a, str) else SH[k][2] / 60 + a, d)
    def tok(t, d, k):
        q = np.arange(int(.22 * SR)) / SR; f0 = 430 * (1 + .05 * math.sin(7 * k)); x = np.sin(2 * np.pi * f0 * q) * np.exp(-q * 34) + .5 * np.sin(2 * np.pi * f0 * 2.41 * q) * np.exp(-q * 60) + .25 * r.normal(size=len(q)) * np.exp(-q * 380); x = np.stack([x, x], 1) * 10 ** (d / 20) * .5 / np.abs(x).max(); i = max(0, int(t * SR)); n = min(len(x), N - i); n > 0 and fx.__setitem__(slice(i, i + n), fx[i:i + n] + x[:n].astype(np.float32))
    [tok(SH[k][2] / 60 + a, d, j) for k, Q in KT.items() for j, (a, d) in enumerate(Q) if a < SH[k][4] - .1]
    np.save(B + '_f.npy', fx)
if LG == 'id' or not os.path.exists(B + '_f.npy'): bed()
vo = np.zeros(N, np.float32); x = dec(H + f'/../voz/{LG}.ogg')[:N, 0]; vo[:len(x)] = x; del x   # pista entera ya colocada (dob/dob.py)
vo *= 10 ** ((-20 - db(vo[np.abs(vo) > 2e-3])) / 20); e = uniform_filter1d(maximum_filter1d((np.sqrt(np.maximum(uniform_filter1d(vo ** 2, 960), 0)) > .006).astype(np.float32), int(.35 * SR)), int(.22 * SR)); y = np.load(B + '_m.npy'); y *= (10 ** (-4.5 / 20) * e + 10 ** (3 / 20) * (1 - e))[:, None]; md = db(vo[e > .9]) - db(y[e > .9]); y[-int(.5 * SR):] *= np.linspace(1, 0, int(.5 * SR), dtype=np.float32)[:, None]; del e; y += np.load(B + '_f.npy'); y += vo[:, None]; del vo; M = pyln.Meter(SR)
def pk(y):
    o = np.empty(N, np.float32)
    for a in range(0, N, SR * 60): s = y[max(0, a - 200):a + SR * 60 + 200]; q = np.abs(resample_poly(s, 4, 1, axis=0)).max(1).reshape(-1, 4).max(1); o[a:a + SR * 60] = q[a - max(0, a - 200):][:len(o[a:a + SR * 60])]
    return o
lufs = lambda: M.integrated_loudness(y)
for _ in range(3): y *= np.float32(10 ** ((-14 - lufs()) / 20)); r = np.minimum(1, 10 ** (-1.9 / 20) / np.maximum(pk(y), 1e-6)); r = uniform_filter1d(-maximum_filter1d(-r, int(.008 * SR)), int(.004 * SR)); y *= r[:, None].astype(np.float32)
print('MIX', LG, 'LUFS', round(lufs(), 2), 'TP', round(20 * np.log10(pk(y).max()), 2), 'voz-musica dB', round(md, 1), 'dur', round(N / SR, 2)); sf.write(OUT, y, SR, subtype='PCM_16')
