import librosa,glob,json,re,difflib
from faster_whisper import WhisperModel
O={z[0]:z for L in json.load(open('tomas.json')).values() for z in L}
m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8'); n=lambda s:re.sub(r'[^a-z0-9 ]','',s.lower().replace('-',' ')).split(); R={}
import os
os.makedirs('salida',exist_ok=True)
for f in sorted(glob.glob('vo_v2/*.wav')):
    k=f.split('/')[-1][:-4]; x,sr=librosa.load(f,sr=16000); s,_=m.transcribe(x,language='en',beam_size=5); t=' '.join(z.text for z in s).strip(); R[k]=[round(difflib.SequenceMatcher(None,n(O[k][2]),n(t)).ratio(),2),O[k][1],t]
json.dump(R,open('salida/asr.json','w'),ensure_ascii=False)
