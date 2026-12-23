from faster_whisper import WhisperModel
for mo in ('large-v3','medium'):
    M=WhisperModel(mo,device='cpu',compute_type='int8',cpu_threads=4)
    for f in ('luar3.wav','lento.wav','laut6.wav'):
        s,_=M.transcribe(f,language='id',beam_size=5,word_timestamps=True)
        for q in s: print(mo,f,q.text,[(w.word,round(w.start,2),round(w.end,2),round(w.probability,2)) for w in q.words],flush=True)
