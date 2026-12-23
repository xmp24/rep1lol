# voz4.py: cuts each Fish take into lines (word times of whisper + energy), trims inner silences > .34 s -> voz/v/<id>.wav, voz/dur.json {id: [dur, [(word, t0, t1)], text]}
import json, re, difflib, subprocess, numpy as np, soundfile as sf, os, sys, unicodedata, guion as GU
W = '/home/claude/sim4/voz/'; os.makedirs(W + 'v', exist_ok=True); SR = 48000; D = json.load(open(W + 'dur.json')) if os.path.exists(W + 'dur.json') else {}
nz = lambda s: ''.join(c for c in unicodedata.normalize('NFKD', s.lower()) if c.isalnum())
def comp(x, mx=.32, to=.24):
    e = np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, 'same')); m = np.where(e > e.max() * 10 ** (-40 / 20))[0]; a, b = max(0, m[0] - 700), min(len(x), m[-1] + 3800); g = np.where(np.diff(m) > int(mx * SR))[0]; seg, p = [], a
    for j in g: s, t = m[j], m[j + 1]; h = int(to * SR / 2); seg.append((p, s + h + 1400)); p = t - h + 1400
    seg.append((p, b)); o, mp, n = [], [], 0
    for s, t in seg: y = x[s:t].copy(); f = min(400, len(y) // 4); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); o.append(y); mp.append((s / SR, t / SR, n / SR)); n += len(y)
    return np.concatenate(o), mp
def tr(t, mp):
    for s, e, n in mp:
        if t < e: return max(n, n + t - s)
    return mp[-1][2] + mp[-1][1] - mp[-1][0]
for v in sys.argv[1:]:
    X = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', W + v + '.mp3', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32).copy(); A = json.load(open(f'/home/claude/sim4/out/asr/f/{v}.json')); R = GU.rows(v); txt = [nz(t) for _, _, t in R]; ch, pos = '', []
    for w, a, b in A:
        for i, c in enumerate(nz(w)): ch += c; pos.append(a + (b - a) * i / max(1, len(nz(w))))
    full = ''.join(txt); sm_ = difflib.SequenceMatcher(None, full, ch, autojunk=False); mp = np.full(len(full), np.nan)
    for i, j, n in sm_.get_matching_blocks():
        for q in range(n): mp[i + q] = pos[j + q]
    ok = ~np.isnan(mp); mp = np.interp(np.arange(len(full)), np.where(ok)[0], mp[ok]); print(v, 'parecido', round(sm_.ratio(), 3)); env = np.sqrt(np.convolve(X ** 2, np.ones(960) / 960, 'same')); st = np.cumsum([0] + [len(t) for t in txt]); cut = [0]
    for i in range(1, len(R)):
        a, b = mp[st[i] - 1], mp[st[i]]; i0, i1 = int(max(0, a - .6) * SR), int((b + .15) * SR); w = env[i0:i1]; q = w < max(w.min() * 1.6, 2e-3); best = (0, i0 + int(np.argmin(w))); s = None   # middle of the longest quiet run
        for k in range(len(q) + 1):
            if k < len(q) and q[k]: s = k if s is None else s
            elif s is not None: best = max(best, (k - s, i0 + (s + k) // 2)); s = None
        cut.append(best[1]); (best[0] < .12 * SR) and print('  corte dudoso', R[i][0], round(best[0] / SR, 2))
    cut.append(len(X))
    for i, (k, _, t) in enumerate(R):
        x = X[cut[i]:cut[i + 1]]; y, m = comp(x); y *= 10 ** (-20 / 20) / np.sqrt(np.mean(y[np.abs(y) > 2e-3] ** 2)) * 1.0; sf.write(f'{W}v/{k}.wav', y, SR); n = st[i]; L = []
        for w in t.split(): c = nz(w); a = mp[min(n, len(mp) - 1)]; n += len(c); L.append((w, round(tr(a - cut[i] / SR, m), 3)))
        D[k] = [round(len(y) / SR, 3), L, t]
    print(v, round(sum(D[k][0] for k, _, _ in R), 1), 's'); hy = [w for w, _, _ in A]; [print('   ', o, full[a:b], '|', ch[c:d]) for o, a, b, c, d in sm_.get_opcodes() if o != 'equal' and max(b - a, d - c) > 4]
json.dump(D, open(W + 'dur.json', 'w'), ensure_ascii=False)
