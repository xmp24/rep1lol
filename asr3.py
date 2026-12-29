import json,subprocess,numpy as np,os
from faster_whisper import WhisperModel
P=json.load(open('P.json'));a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','todo.ogg','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
M=WhisperModel('small',compute_type='int8');t=0;R={}
for i,(d,tx,c) in P.items():
    x=a[int(t*16000):int((t+d)*16000)];t+=d;x=np.concatenate([np.zeros(4800,np.float32),x,np.zeros(8000,np.float32)]);s,_=M.transcribe(x,beam_size=3,condition_on_previous_text=False,language='en');R[i]=' '.join(q.text.strip() for q in s)
os.makedirs('salida',exist_ok=True);json.dump(R,open('salida/R.json','w'))
