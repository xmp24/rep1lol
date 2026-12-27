import glob,json,re,unicodedata
from faster_whisper import WhisperModel
from voces import V
import difflib,librosa,numpy as np
m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8'); n=lambda s:re.sub(r'[^a-z0-9 ]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')).split(); O={}
for f in sorted(glob.glob('dis_v/*.wav')):
    k=f.split('/')[-1][:-4]; x,sr=librosa.load(f,sr=16000); s,_=m.transcribe(x,language='es',beam_size=5); t=' '.join(z.text for z in s); p,_,_=librosa.pyin(x,fmin=60,fmax=400,sr=sr); O[k]=dict(t=t,ok=round(difflib.SequenceMatcher(None,n(V[k.split('_')[0]][1]),n(t)).ratio(),2),d=round(len(x)/sr,2),f0=round(float(np.nanmedian(p))),f0r=round(float(np.nanstd(12*np.log2(p/np.nanmedian(p)))),1),pico=round(float(abs(x).max()),2)); print(k,O[k],flush=True)
json.dump(O,open('salida/asr.json','w'),ensure_ascii=False)
