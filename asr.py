import json,sys,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8');o={}
for j,f,l in json.load(open('q.json'))[int(sys.argv[1])::14]:
    y=np.fromfile(f'{j}.raw',np.int16).astype(np.float32)/32768;y=np.concatenate([np.zeros(8000,np.float32),y,np.zeros(8000,np.float32)])
    s,_=m.transcribe(y,word_timestamps=True,beam_size=5,condition_on_previous_text=False,language=l,vad_filter=False)
    o[f]=[[round(w.start-.5,3),round(w.end-.5,3),w.word,round(w.probability,2)] for x in s for w in x.words]
json.dump(o,open('o.json','w'))
