from faster_whisper import WhisperModel
M=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=4)
s,_=M.transcribe('a.ogg',language='id',beam_size=5,condition_on_previous_text=False,word_timestamps=True)
for q in s: print(f'{q.start:.2f}|{q.end:.2f}|{q.text.strip()}',flush=True)
