import json,subprocess,numpy as np,sys
from faster_whisper import WhisperModel
q,n=int(sys.argv[1]),int(sys.argv[2]); L=json.load(open('L.json')); M=WhisperModel('medium',compute_type='int8',cpu_threads=4); R={}
for l in L[q::n]:
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f"w/{l['id']}.ogg",'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); x=np.concatenate([np.zeros(6400,np.float32),a,np.zeros(9600,np.float32)]); s,_=M.transcribe(x,language='es',beam_size=5,condition_on_previous_text=False,word_timestamps=True); R[l['id']]=[(w.word,round(w.start-.4,2),round(w.end-.4,2),round(w.probability,2)) for z in s for w in z.words]
json.dump(R,open('R2.json','w'),ensure_ascii=False)
