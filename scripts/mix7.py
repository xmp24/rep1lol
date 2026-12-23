# mix5.py LANG OUT.wav : voice of LANG + ducked music + soft effects, -14 LUFS, TP <= -1.5.  beds (music, fx) are built once in ../out/bed_*.npy
import sys, os, json, subprocess, numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.ndimage import uniform_filter1d, maximum_filter1d
from scipy.signal import resample_poly, butter, sosfilt
H = os.path.dirname(os.path.abspath(__file__)); SR = 48000; LG, OUT = sys.argv[1], sys.argv[2]; SH = json.load(open(H + '/shots4.json')); Z = json.load(open(H + '/voz4.json')); L = Z['v']['O']; ids = [k for _, k in L]; T0 = {k: t for t, k in L}; N = int(SH[ids[-1]][3] / 60 * SR); VO = None
db = lambda x: 20 * np.log10(np.sqrt(np.mean(np.square(x, dtype=np.float64))) + 1e-9); dec = lambda f: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
MUS = [('h01', 'Evil Incoming', 0), ('h09', 'The Britons', 0), ('u03', 'Inventing Flight', 4), ('u05', 'Driving Concern', 0), ('u08', 'Go On Without Me', 20), ('u12', 'The Crown', 0), ('u14', 'Strength of the Titans', 0), ('u15', 'New Hero in Town', 0), ('u17', 'Honor Bound', 0), ('u20', 'Evil Incoming', 40), ('u22', 'Finally See The Light', 0), ('u26', 'The Britons', 70), ('u29', 'New Hero in Town', 0), ('q005', 'Driving Concern', 60), ('q007', 'The Crown', 90), ('q011', 'Honor Bound', 60), ('q013', 'Infinite Wonder', 50), ('q015', 'Adventures of Flying Jack', 5), ('q019', 'Wisdom in the Sun', 0), ('q022', 'Inventing Flight', 50), ('q026', 'Evil Incoming', 90), ('q028', 'Finally See The Light', 60), ('q030', 'Cold Journey', 60), ('q033', 'The Story', 30), ('q035', 'Journey of Hope', 15), ('q037', 'Strength of the Titans', 0), ('q040', 'The Britons', 150), ('q043', 'New Hero in Town', 0), ('q044', 'Go On Without Me', 90), ('q046', 'Novus Initium', 25), ('q048', 'Night Vigil', 20), ('q050', 'Adventures of Flying Jack', 40), ('q054', 'Evil Incoming', 40), ('q056', 'Honor Bound', 0), ('q063', 'Driving Concern', 0), ('q067', 'Inventing Flight', 4), ('q070', 'Infinite Wonder', 0), ('q073', 'The Crown', 0), ('q075', 'Evil Incoming', 0), ('q078', 'Night Vigil', 60), ('q079', 'Journey of Hope', 120), ('q084', 'New Hero in Town', 0), ('q086', 'Finally See The Light', 0), ('q089', 'Space Ambience', 20), ('q090', 'Wisdom in the Sun', 60), ('q094', 'Journey of Hope', 200), ('q096', 'The Britons', 0), ('q091', 'Novus Initium', 60), ('q110', 'The Story', 60), ('q114', 'Infinite Wonder', 50), ('q121', 'Evil Incoming', 0)]
SFX = {'h02': [('click', .2, -6), ('impact_big', .25, -11)], 'h03': [('sub_drop', 0, -13)], 'h04': [('impact_big', .3, -11)], 'h05': [('whoosh_heavy', 0, -13)], 'h06': [('sub_drop', 0, -13)], 'h07': [('whoosh_heavy', 0, -13)], 'h08': [('sub_drop', 0, -11)], 'h12': [('impact_big', 'thousand', -13)], 'q008': [('sub_drop', 'water.', -13)], 'q025': [('impact_big', .3, -14)], 'q031': [('whoosh_heavy', 0, -13)], 'q037': [('sub_drop', 'Yellowstone.', -10)], 'q039': [('impact_big', 'nothing.', -15)], 'q045': [('sub_drop', 1.6, -11)], 'q054': [('sub_drop', 'One.', -10)], 'q055': [('impact_big', 'Nebraska.', -12)], 'q075': [('sub_drop', 0, -11)], 'q079': [('sub_drop', 0, -14)], 'q086': [('impact_big', 'If', -15)], 'q120': [('impact_big', .15, -14)], 'q121': [('sub_drop', 0, -14)]}
os.makedirs(H + '/../cama', exist_ok=True); B = H + '/../cama/bed'
def bed():
    mus = np.zeros((N, 2), np.float32); XF = int(1.4 * SR); st = [int(SH[k][2] / 60 * SR) for k, _, _ in MUS] + [N]
    for i, (k, n, off) in enumerate(MUS):
        x = dec(H + f'/../mus/{n}.mp3')[off * SR:]; a, b = max(0, st[i] - (XF // 2 if i else 0)), min(N, st[i + 1] + (XF // 2 if i + 1 < len(MUS) else 0)); x = np.concatenate([x] * (1 + (b - a) // len(x)))[:b - a]; x = x / (np.sqrt(np.maximum(uniform_filter1d(np.mean(x ** 2, 1), int(3 * SR)), 0)) + .012)[:, None] * .1; f = np.ones(b - a, np.float32)
        if i: f[:XF] = np.sin(np.linspace(0, np.pi / 2, XF))
        if i + 1 < len(MUS): f[-XF:] = np.cos(np.linspace(0, np.pi / 2, XF))
        mus[a:b] += x.astype(np.float32) * f[:, None]
    mus *= 10 ** ((-32. - db(mus)) / 20); t = np.arange(N) / SR; mus *= (10 ** (np.interp(t, [0, SH['u03'][2] / 60, SH['u03'][2] / 60 + 3], [5, 5, 1.0]) / 20)).astype(np.float32)[:, None]; np.save(B + '_m.npy', mus); del mus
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
    np.save(B + '_f.npy', fx)
if LG == 'en' or not os.path.exists(B + '_f.npy'): bed()
vo = np.zeros(N, np.float32); x = dec(H + f'/../voz/{LG}.ogg')[:N, 0]; vo[:len(x)] = x; del x   # pista entera ya colocada (dob/dob.py)
vo *= 10 ** ((-20 - db(vo[np.abs(vo) > 2e-3])) / 20); e = uniform_filter1d(maximum_filter1d((np.sqrt(np.maximum(uniform_filter1d(vo ** 2, 960), 0)) > .006).astype(np.float32), int(.35 * SR)), int(.22 * SR)); y = np.load(B + '_m.npy'); y *= (10 ** (-4 / 20) * e + 10 ** (2.5 / 20) * (1 - e))[:, None]; md = db(vo[e > .9]) - db(y[e > .9]); y[-int(.5 * SR):] *= np.linspace(1, 0, int(.5 * SR), dtype=np.float32)[:, None]; del e; y += np.load(B + '_f.npy'); y += vo[:, None]; del vo; M = pyln.Meter(SR)
def pk(y):
    o = np.empty(N, np.float32)
    for a in range(0, N, SR * 60): s = y[max(0, a - 200):a + SR * 60 + 200]; q = np.abs(resample_poly(s, 4, 1, axis=0)).max(1).reshape(-1, 4).max(1); o[a:a + SR * 60] = q[a - max(0, a - 200):][:len(o[a:a + SR * 60])]
    return o
lufs = lambda: M.integrated_loudness(y)
for _ in range(3): y *= np.float32(10 ** ((-14 - lufs()) / 20)); r = np.minimum(1, 10 ** (-1.9 / 20) / np.maximum(pk(y), 1e-6)); r = uniform_filter1d(-maximum_filter1d(-r, int(.008 * SR)), int(.004 * SR)); y *= r[:, None].astype(np.float32)
print('MIX', LG, 'LUFS', round(lufs(), 2), 'TP', round(20 * np.log10(pk(y).max()), 2), 'voz-musica dB', round(md, 1), 'dur', round(N / SR, 2)); sf.write(OUT, y, SR, subtype='PCM_16')
