# asr6.py ID=url ... : palabras con tiempos, troceando por pausas (max 26 s) para que whisper no se salte nada. ID = <lang><toma>
import sys, json, urllib.request, subprocess, numpy as np
from faster_whisper import WhisperModel
M = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8', cpu_threads=4); SR = 16000
for a in sys.argv[1:]:
    k, u = a.split('=', 1); urllib.request.urlretrieve(u, 'x.mp3') if False else open('x.mp3', 'wb').write(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})).read())
    X = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'x.mp3', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).copy(); e = np.sqrt(np.convolve(X ** 2, np.ones(240) / 240, 'same'))[::16]; q = np.append(e < np.percentile(e, 90) * 10 ** (-28 / 20), False); P, s = [], None
    for i, v in enumerate(q):
        if v and s is None: s = i
        elif not v and s is not None: P.append((i - s, (i + s) / 2000)); s = None
    T = len(X) / SR; C = [0.]
    while T - C[-1] > 26: c = [p for p in P if C[-1] + 8 < p[1] < C[-1] + 26]; C.append(max(c)[1] if c else C[-1] + 25)
    C.append(T); O = []
    for a_, b_ in zip(C, C[1:]):
        S, _ = M.transcribe(X[int(a_ * SR):int(b_ * SR)], language=k[:2], word_timestamps=True, beam_size=5, condition_on_previous_text=False, temperature=0.)
        for g in S:
            for w in g.words: O.append([w.word.strip(), round(w.start + a_, 3), round(w.end + a_, 3)])
    O = [w for w in O if w[0]]; json.dump(O, open(f'f/{k}.json', 'w'), ensure_ascii=False); print(k, len(O), 'palabras', round(T, 1), 's', 'huecos>2s', [(round(x[2], 1), round(y[1], 1)) for x, y in zip(O, O[1:]) if y[1] - x[2] > 2], flush=True)
