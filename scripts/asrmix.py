# asrmix.py AUDIO LANG OUT.json : transcribe la mezcla final (con musica) por trozos de 26 s cortados en pausas de la voz
import sys, json, subprocess, numpy as np
from faster_whisper import WhisperModel
f, L, o = sys.argv[1:4]; SR = 16000; X = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).copy(); M = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8', cpu_threads=4); O = []
if L == 'hi':   # el hindi llena el limite de texto de Whisper en 30 s: se transcribe plano a plano
    import os; S = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/shots4.json')); B = sorted((v[2] / 60, v[3] / 60) for v in S.values() if v[3] > v[2])
    for a, b in B:
        x = X[int(max(0, a - .4) * SR):int((b + 1.4) * SR)]; w = ' '.join(s.text.strip() for s in M.transcribe(x, language=L, beam_size=2, condition_on_previous_text=False, temperature=0.)[0]); O.append([round(a, 2), round(b, 2), w])
else:
    for s in M.transcribe(X, language=L, beam_size=2, condition_on_previous_text=False, vad_filter=True, temperature=0.)[0]: O.append([round(s.start, 2), round(s.end, 2), s.text.strip()])
json.dump(O, open(o, 'w'), ensure_ascii=False); print('ASR', L, len(O), 'frases, ultima', O[-1][1], 'huecos>6s', [(a[1], b[0]) for a, b in zip(O, O[1:]) if b[0] - a[1] > 6], flush=True)
