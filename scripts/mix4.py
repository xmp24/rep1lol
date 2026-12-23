# mix4.py V -> mix_V.wav (-14 LUFS, TP <= -1.5): voice, CC0 music by sections with ducking, few soft effects
import sys, os, json, subprocess, numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.ndimage import uniform_filter1d, maximum_filter1d
from scipy.signal import resample_poly
HERE = os.path.dirname(os.path.abspath(__file__)); A = HERE + '/../aud/'; SR = 48000; V = sys.argv[1]; SH = json.load(open(HERE + '/shots4.json')); Z = json.load(open(HERE + '/voz4.json')); L = Z['v'][V]; ids = [k for _, k in L]; N = int(SH[ids[-1]][3] / 60 * SR)
load = lambda f: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
MUS = dict(W=[('w01', 'Cold Journey', 0), ('w05', 'Hidden Truth', 4)], O=[('o01', 'The Drama', 0), ('o06', 'Driving Concern', 6)],
 U=[('u01', 'The Story', 0), ('u06', 'Hidden Truth', 0), ('u10', 'Driving Concern', 0), ('u12', 'The Drama', 0), ('u17', 'Night Vigil', 8), ('u20', 'Beginning of Conflict', 0), ('u24', 'The Range', 0), ('u27', 'Lonely Mountain', 4), ('u30', 'Hidden Truth', 30)],
 P=[('p01', 'Evil Incoming', 0), ('p05', 'Inventing Flight', 0), ('p10', 'Honor Bound', 0), ('p12', 'Evil Incoming', 60), ('p14', 'Go On Without Me', 0), ('p17', 'Wisdom in the Sun', 0), ('p20', 'Inventing Flight', 70), ('p22', 'Finally See The Light', 0), ('p25', 'Infinite Wonder', 40)])[V]
FX = dict(w05=[('sub_drop', 'goes', -12)], w08=[('sub_drop', 'half', -8)], o01=[('whoosh_heavy', 'delete', -13)], o05=[], o08=[('sub_drop', 'draws', -11)], u02=[('whoosh_heavy', 'look', -16)], u13=[('sub_drop', 'gives', -9)], u20b=[('sub_drop', 'The', -7)], u31=[('sub_drop', 'star', -9)], p12=[('impact_big', 'Giliran', -11)], p02=[('whoosh_heavy', 'pulau', -16)], p13=[('sub_drop', 'menyerah', -10)], p27=[('sub_drop', 'panas', -9)])
db = lambda x: 20 * np.log10(np.sqrt(np.mean(np.square(x, dtype=np.float64))) + 1e-9); vo = np.zeros(N, np.float32)
for t, k in L: x, sr = sf.read(A + f'v/{k}.ogg'); x = x.astype(np.float32); x = x if sr == SR else resample_poly(x, SR, sr).astype(np.float32); i = int(t * SR); m = min(len(x), N - i); vo[i:i + m] += x[:m]
vo *= 10 ** ((-20 - db(vo[np.abs(vo) > 2e-3])) / 20); mus = np.zeros((N, 2), np.float32); XF = int(1.6 * SR); st = [int(SH[k][2] / 60 * SR) for k, _, _ in MUS] + [N]
for i, (k, n, off) in enumerate(MUS):
    x = load(A + n + '.mp3')[off * SR:]; a, b = max(0, st[i] - (XF // 2 if i else 0)), min(N, st[i + 1] + (XF // 2 if i + 1 < len(MUS) else 0)); x = np.concatenate([x] * (1 + (b - a) // len(x)))[:b - a]; x = x / (np.sqrt(np.maximum(uniform_filter1d(np.mean(x ** 2, 1), int(3 * SR)), 0)) + .02)[:, None] * .1; f = np.ones(b - a, np.float32); i and f.__setitem__(slice(0, XF), np.sin(np.linspace(0, np.pi / 2, XF))); i + 1 < len(MUS) and f.__setitem__(slice(-XF, None), np.cos(np.linspace(0, np.pi / 2, XF))); mus[a:b] += x.astype(np.float32) * f[:, None]
e = uniform_filter1d(maximum_filter1d((np.sqrt(np.maximum(uniform_filter1d(vo ** 2, 960), 0)) > .006).astype(np.float32), int(.35 * SR)), int(.22 * SR)); g = 10 ** ((-32.0 - 0) / 20) / 10 ** (db(mus) / 20); mus *= g * (10 ** (-4.0 / 20) * e + 10 ** (2.5 / 20) * (1 - e))[:, None]; mus[-int(.5 * SR):] *= np.linspace(1, 0, int(.5 * SR))[:, None]; fx = np.zeros((N, 2), np.float32)
def put(n, t, d): x = load(A + n + '.flac'); x *= 10 ** (d / 20) * .5 / np.abs(x).max(); i = max(0, int(t * SR)); m = min(len(x), N - i); m > 0 and fx.__setitem__(slice(i, i + m), fx[i:i + m] + x[:m])
for i, k in enumerate(ids[1:]): (SH[k][0] != SH[ids[i]][0]) and put('whoosh_fast', SH[k][2] / 60 - .16, -17)
for k in ids:
    for n, w, d in FX.get(k, []): t = [a for x, a in Z['d'][k][1] if x.lower().strip('.,?!') == w.lower()][0]; put(n, t + dict(L and [(b, a) for a, b in L])[k] - (.25 if n[0] == 'w' else 0), d)
y = np.stack([vo, vo], 1) + mus + fx; M = pyln.Meter(SR)
for _ in range(3):   # loudness + soft limiter (4x true peak)
    y *= 10 ** ((-14 - M.integrated_loudness(y)) / 20); p = np.abs(resample_poly(y, 4, 1, axis=0)).max(1)[:N * 4].reshape(-1, 4).max(1); c = 10 ** (-1.9 / 20); r = np.minimum(1, c / np.maximum(p, 1e-6)); r = uniform_filter1d(-maximum_filter1d(-r, int(.008 * SR)), int(.004 * SR)); y = (y * r[:, None]).astype(np.float32)
tp = 20 * np.log10(np.abs(resample_poly(y, 4, 1, axis=0)).max()); print('MIX', V, 'LUFS', round(M.integrated_loudness(y), 2), 'TP', round(tp, 2), 'voz-musica dB', round(db(vo[e > .9]) - db(mus[e > .9]), 1), 'dur', N / SR); sf.write(f'mix_{V}.wav', y, SR, subtype='PCM_24')
