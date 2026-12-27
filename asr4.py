import librosa,glob,json,re,difflib,sys,os,unicodedata
from faster_whisper import WhisperModel
O=json.load(open('tomas_h2.json')); p=sys.argv[1].split(','); LG=sys.argv[2]
m=WhisperModel('small',device='cpu',compute_type='int8'); n=lambda s:re.sub(r'[^a-z0-9 ]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')).split(); R={}
os.makedirs('salida',exist_ok=True)
for f in sorted(glob.glob('hv/*.flac')):
    k=f.split('/')[-1][:-5]
    if O[k][0] not in p: continue
    x,sr=librosa.load(f,sr=16000); s,_=m.transcribe(x,language=LG,beam_size=3); t=' '.join(z.text for z in s).strip(); R[k]=[round(difflib.SequenceMatcher(None,n(O[k][2]),n(t)).ratio(),2),O[k][1],t]
json.dump(R,open('salida/asr.json','w'),ensure_ascii=False)
