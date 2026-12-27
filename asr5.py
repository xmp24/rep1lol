import librosa,glob,json,re,difflib,sys,os,unicodedata
from faster_whisper import WhisperModel
LG=sys.argv[1]; T=json.load(open('tr/todo.json'))[LG]; ids=T['ids']; tx=T['tx']; m=WhisperModel('medium' if LG=='hi' else 'small',device='cpu',compute_type='int8')
n=lambda s:re.sub(r'[^\w ]','',s.lower()); R={}; os.makedirs('salida',exist_ok=True)
for i,k in enumerate(ids):
    f=f'dv/{LG}/{k}.ogg'
    if not os.path.exists(f): R[k]='FALTA'; continue
    x,sr=librosa.load(f,sr=16000); s,_=m.transcribe(x,language=LG,beam_size=3); t=' '.join(z.text for z in s).strip(); r=lambda q:difflib.SequenceMatcher(None,n(q),n(t)).ratio()
    a=r(tx[k]); v=[(r(tx[z]),z) for z in ids if z!=k]; b=max(v); R[k]=[round(a,2),round(b[0],2),b[1],t]
json.dump(R,open('salida/asr.json','w'),ensure_ascii=False)
