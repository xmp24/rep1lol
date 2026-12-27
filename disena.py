import sys,torch,soundfile as sf,time,numpy as np
from qwen_tts import Qwen3TTSModel
from voces import V
t=time.time(); m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign",device_map="cpu",dtype=torch.float32); print('carga',time.time()-t,flush=True)
for k in sys.argv[1].split(','):
    for s in (1,2,3):
        torch.manual_seed(100*s+7); np.random.seed(s); t=time.time(); w,sr=m.generate_voice_design(text=V[k][1],language="Spanish",instruct=V[k][0]); sf.write(f'salida/{k}_{s}.wav',w[0],sr); print(k,s,sr,round(len(w[0])/sr,2),'s en',round(time.time()-t),flush=True)
