# asr4.py ID=lang ... : word times of the Fish takes
import sys, json, urllib.request, subprocess, numpy as np
from faster_whisper import WhisperModel
M = WhisperModel('medium', device='cpu', compute_type='int8', cpu_threads=4)
for a in sys.argv[1:]:
    v, u, l = a.split('='); open(v + '.mp3', 'wb').write(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=90).read())
    s, _ = M.transcribe(v + '.mp3', language=l, word_timestamps=True, beam_size=5, condition_on_previous_text=False); json.dump([(w.word.strip(), round(w.start, 3), round(w.end, 3)) for q in s for w in q.words], open(f'f/{v}.json', 'w'), ensure_ascii=False); print(v)
