import sys,json,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=4)
for k in sys.argv[1:]:
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',k+'.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    s,_=m.transcribe(a,word_timestamps=True,beam_size=5,condition_on_previous_text=False)
    json.dump([[round(float(w.start),3),round(float(w.end),3),w.word.strip()] for x in s for w in x.words],open(f'salida/{k}.json','w'))
