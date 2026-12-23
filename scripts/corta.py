# corta.py MP3 n : silences of a take with [long pause] between lines -> cut points of the n-1 longest inner silences
import sys, subprocess, numpy as np
SR = 48000
def load(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).copy()
def sil(x):
    h = 480; n = len(x) // h; e = np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1)); q = e < np.percentile(e, 95) * 10 ** (-32 / 20); o, s = [], None
    for i, v in enumerate(np.append(q, False)):
        if v and s is None: s = i
        elif not v and s is not None: o.append(((i - s) * h / SR, s * h, i * h)); s = None
    return [g for g in o if g[1] > .15 * SR and g[2] < len(x) - .1 * SR]
def cut(f, n):
    x = load(f); g = sorted(sil(x), reverse=True); k = sorted(g[:n - 1], key=lambda q: q[1]); e = [0] + [k_[2] for k_ in k]; b = [k_[1] for k_ in k] + [len(x)]
    return x, [(max(0, a - 1500), min(len(x), z + 3500)) for a, z in zip(e, b)], g[n - 2][0], g[n - 1][0]
if __name__ == '__main__':
    x, S, lo, hi = cut(sys.argv[1], int(sys.argv[2])); print('corte minimo', round(lo, 2), 's | siguiente silencio', round(hi, 2), 's | total', round(len(x) / SR, 1)); print([round((b - a) / SR, 1) for a, b in S])
