import json,subprocess,numpy as np,sys
from faster_whisper import WhisperModel
q,n=int(sys.argv[1]),int(sys.argv[2]); a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','m.ogg','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
L=json.load(open('L.json')); M=WhisperModel('medium',compute_type='int8',cpu_threads=4); R={}
for l in L[q::n]:
    x=a[int(max(0,l['t']-.05)*16000):int((l['t']+l['d']+.12)*16000)]; x=np.concatenate([np.zeros(4800,np.float32),x,np.zeros(8000,np.float32)]); s,_=M.transcribe(x,language='es',beam_size=5,condition_on_previous_text=False,word_timestamps=True); R[l['id']]=[(w.word,round(w.start-.3,2),round(w.end-.3,2),round(w.probability,2)) for z in s for w in z.words]
json.dump(R,open('R.json','w'),ensure_ascii=False)
