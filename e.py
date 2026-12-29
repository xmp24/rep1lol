import json,glob,subprocess,numpy as np,torch
import functools
from resemblyzer import VoiceEncoder,preprocess_wav
torch.load=functools.partial(torch.load,weights_only=False)
E=VoiceEncoder('cpu'); R={}
for f in sorted(glob.glob('w/*.ogg')):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    try: w=preprocess_wav(a.copy(),16000); w=np.tile(w,int(np.ceil(26000/max(1,len(w))))) if len(w)<26000 else w; R[f[2:-4]]=[round(float(x),4) for x in E.embed_utterance(w)]
    except Exception as e: print(f,e)
json.dump(R,open('E.json','w')); print(len(R))
