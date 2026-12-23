# mix5.py LANG OUT.wav : voice of LANG + ducked music + soft effects, -14 LUFS, TP <= -1.5.  beds (music, fx) are built once in ../out/bed_*.npy
import math, sys, os, json, subprocess, numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.ndimage import uniform_filter1d, maximum_filter1d
from scipy.signal import resample_poly, butter, sosfilt
H = os.path.dirname(os.path.abspath(__file__)); SR = 48000; LG, OUT = sys.argv[1], sys.argv[2]; SH = json.load(open(H + '/shots4.json')); Z = json.load(open(H + '/voz4.json')); L = Z['v']['O']; ids = [k for _, k in L]; T0 = {k: t for t, k in L}; N = int(SH[ids[-1]][3] / 60 * SR); VO = None
db = lambda x: 20 * np.log10(np.sqrt(np.mean(np.square(x, dtype=np.float64))) + 1e-9); dec = lambda f: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
MUS = [('h01', 'Evil Incoming', 0), ('h08', 'The Britons', 0), ('p03', 'Infinite Wonder', 0), ('p05', 'Driving Concern', 0), ('p07', 'Inventing Flight', 4), ('p10', 'Night Vigil', 20), ('p12', 'Evil Incoming', 40), ('p14', 'Go On Without Me', 20), ('p16', 'Wisdom in the Sun', 0), ('p18', 'Adventures of Flying Jack', 5), ('p22', 'Honor Bound', 0), ('p25', 'Cold Journey', 60), ('n001', 'The Crown', 0), ('n005', 'Night Vigil', 60), ('n006', 'Strength of the Titans', 0), ('n008', 'New Hero in Town', 0), ('n010', 'The Story', 30), ('n012', 'Finally See The Light', 0), ('n015', 'Novus Initium', 25), ('n018', 'New Hero in Town', 0), ('n020', 'Cold Journey', 130), ('n022', 'Adventures of Flying Jack', 40), ('n023', 'Honor Bound', 60), ('n025', 'Inventing Flight', 50), ('n027', 'Infinite Wonder', 50), ('n029', 'Wisdom in the Sun', 60), ('n031', 'Evil Incoming', 90), ('n034', 'Go On Without Me', 90), ('n036', 'Finally See The Light', 60), ('n038', 'Space Ambience', 20), ('n040', 'Journey of Hope', 15), ('n044', 'Honor Bound', 0), ('n046', 'New Hero in Town', 0), ('t06', 'The Britons', 70), ('n048', 'The Story', 60), ('n050', 'Novus Initium', 60), ('n053', 'Adventures of Flying Jack', 5), ('n055', 'Driving Concern', 60), ('n057', 'The Crown', 90), ('n060', 'Journey of Hope', 120), ('n062', 'Strength of the Titans', 0), ('n065', 'Finally See The Light', 0), ('n068', 'New Hero in Town', 0), ('n069', 'Inventing Flight', 4), ('t08', 'The Britons', 150), ('n071', 'Journey of Hope', 200), ('n074', 'Adventures of Flying Jack', 40), ('n076', 'The Crown', 0), ('n078', 'Wisdom in the Sun', 0), ('n080', 'The Story', 30), ('n082', 'Infinite Wonder', 0), ('n086', 'Honor Bound', 60), ('n088', 'Evil Incoming', 0)]
SFX = {'h02': [('click', 1.7, -6), ('impact_big', 1.75, -11)], 'h03': [('sub_drop', 0, -11)], 'h04': [('whoosh_heavy', 0, -13)], 'h05': [('sub_drop', 0, -13)], 'h07': [('sub_drop', 'berhenti', -12)], 'h12': [('impact_big', .1, -13)], 'p12': [('impact_big', 2.2, -9)], 'p13': [('whoosh_heavy', 0, -14)], 'n002': [('sub_drop', 'naik', -13)], 'n006': [('impact_big', 1.1, -8), ('sub_drop', .9, -9)], 'n014': [('click', .4, -12)], 'n016': [('sub_drop', 2.9, -12)], 'n020': [('sub_drop', 0, -15)], 'n023': [('whoosh_heavy', 0, -14)], 'n031': [('sub_drop', 'berhenti', -10)], 'n038': [('sub_drop', 0, -15)], 'n041': [('impact_big', 'Masih', -13)], 'n054': [('whoosh_heavy', .8, -15)], 'n057': [('sub_drop', 0, -11)], 'n060': [('whoosh_heavy', .4, -14)], 'n084': [('impact_big', 3.6, -14)], 'n088': [('sub_drop', 0, -14)]}
KT = {'n038': [(5.4 + .26 * i, -9) for i in range(6)], 'n039': [(.05, -4), (.62, -4), (1.2, -4), (2.6, -15), (2.9, -15), (3.2, -15)], 'n040': [(.4 + .62 * i, -12) for i in range(10)], 'n041': [(.3 + .35 * i, -14) for i in range(18)], 'n043': [(.8 + 1.57 * i, -14) for i in range(4)], 'n058': [(.35 * i, -12) for i in range(24)], 'n059': [(.2 * i, -11) for i in range(16)], 'n071': [(6.4 + .27 * i, -11) for i in range(10)], 'n072': [(.39 * i, -13) for i in range(14)], 'n087': [(.63 * i, -12) for i in range(12)], 'n088': [(.15, -6), (.55, -6), (.95, -6), (3.3, -9), (3.7, -9)]}
os.makedirs(H + '/../cama', exist_ok=True); B = H + '/../cama/bed'
def bed():
    mus = np.zeros((N, 2), np.float32); XF = int(1.4 * SR); st = [int(SH[k][2] / 60 * SR) for k, _, _ in MUS] + [N]
    for i, (k, n, off) in enumerate(MUS):
        x = dec(H + f'/../mus/{n}.mp3')[off * SR:]; a, b = max(0, st[i] - (XF // 2 if i else 0)), min(N, st[i + 1] + (XF // 2 if i + 1 < len(MUS) else 0)); x = np.concatenate([x] * (1 + (b - a) // len(x)))[:b - a]; x = x / (np.sqrt(np.maximum(uniform_filter1d(np.mean(x ** 2, 1), int(3 * SR)), 0)) + .012)[:, None] * .1; f = np.ones(b - a, np.float32)
        if i: f[:XF] = np.sin(np.linspace(0, np.pi / 2, XF))
        if i + 1 < len(MUS): f[-XF:] = np.cos(np.linspace(0, np.pi / 2, XF))
        mus[a:b] += x.astype(np.float32) * f[:, None]
    mus *= 10 ** ((-32. - db(mus)) / 20); t = np.arange(N) / SR; mus *= (10 ** (np.interp(t, [0, SH['p03'][2] / 60, SH['p03'][2] / 60 + 3], [5, 5, 1.0]) / 20)).astype(np.float32)[:, None]; np.save(B + '_m.npy', mus); del mus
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
vo *= 10 ** ((-20 - db(vo[np.abs(vo) > 2e-3])) / 20); e = uniform_filter1d(maximum_filter1d((np.sqrt(np.maximum(uniform_filter1d(vo ** 2, 960), 0)) > .006).astype(np.float32), int(.35 * SR)), int(.22 * SR)); y = np.load(B + '_m.npy'); y *= (10 ** (-4 / 20) * e + 10 ** (2.5 / 20) * (1 - e))[:, None]; md = db(vo[e > .9]) - db(y[e > .9]); y[-int(.5 * SR):] *= np.linspace(1, 0, int(.5 * SR), dtype=np.float32)[:, None]; del e; y += np.load(B + '_f.npy'); y += vo[:, None]; del vo; M = pyln.Meter(SR)
def pk(y):
    o = np.empty(N, np.float32)
    for a in range(0, N, SR * 60): s = y[max(0, a - 200):a + SR * 60 + 200]; q = np.abs(resample_poly(s, 4, 1, axis=0)).max(1).reshape(-1, 4).max(1); o[a:a + SR * 60] = q[a - max(0, a - 200):][:len(o[a:a + SR * 60])]
    return o
lufs = lambda: M.integrated_loudness(y)
for _ in range(3): y *= np.float32(10 ** ((-14 - lufs()) / 20)); r = np.minimum(1, 10 ** (-1.9 / 20) / np.maximum(pk(y), 1e-6)); r = uniform_filter1d(-maximum_filter1d(-r, int(.008 * SR)), int(.004 * SR)); y *= r[:, None].astype(np.float32)
print('MIX', LG, 'LUFS', round(lufs(), 2), 'TP', round(20 * np.log10(pk(y).max()), 2), 'voz-musica dB', round(md, 1), 'dur', round(N / SR, 2)); sf.write(OUT, y, SR, subtype='PCM_16')
