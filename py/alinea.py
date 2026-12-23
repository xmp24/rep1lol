# alinea.py msgs.json URL salida -> marcas por palabra de la toma unica
import subprocess,json,sys,unicodedata,urllib.request,difflib,numpy as np
from faster_whisper import WhisperModel
ms=json.load(open(sys.argv[1]))['msgs'];r=urllib.request.Request(sys.argv[2],headers={'User-Agent':'Mozilla/5.0'});open('t.mp3','wb').write(urllib.request.urlopen(r,timeout=90).read())
AU=np.frombuffer(subprocess.run('ffmpeg -v error -i t.mp3 -ac 1 -ar 16000 -f f32le -'.split(),capture_output=True,check=True).stdout,np.float32).copy()
MD=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=4);sg,_=MD.transcribe(AU,language='es',word_timestamps=True,beam_size=5,condition_on_previous_text=False);sg=list(sg);ws=[w for s in sg for w in s.words]
nz=lambda s:''.join(c for c in unicodedata.normalize('NFKD',s.lower()) if c.isalnum())
A='';TA=[];TE=[]
for w in ws:
    n=nz(w.word)
    for i,c in enumerate(n): A+=c;TA.append(w.start+(w.end-w.start)*i/len(n));TE.append(w.start+(w.end-w.start)*(i+1)/len(n))
B='';IN=[]
for i,m in enumerate(ms):
    for p in m['texto'].split(' '): IN.append((i,len(B),len(B)+len(nz(p))));B+=nz(p)
mp=[None]*(len(B)+1);SM=difflib.SequenceMatcher(None,A,B,autojunk=False)
for x,y,n in SM.get_matching_blocks():
    for k in range(n): mp[y+k]=x+k
ks=np.array([k for k,v in enumerate(mp) if v is not None])
def tm(k,fin=False):
    if mp[k] is not None: return (TE if fin else TA)[mp[k]]
    p=ks[ks<k];n=ks[ks>k];a=TE[mp[p[-1]]] if len(p) else 0.;b=TA[mp[n[0]]] if len(n) else TE[-1];u=(k-(p[-1] if len(p) else -1))/((n[0] if len(n) else len(B))-(p[-1] if len(p) else -1));return a+(b-a)*u
R=[[] for _ in ms];F=[0]*len(ms);CO=[0]*len(ms);TO=[0]*len(ms)
for i,x,y in IN:
    t=tm(min(x,len(B)-1));t=max(t,R[i][-1]) if R[i] else t;R[i].append(round(t,3));F[i]=round(tm(max(x,y-1),True),3);CO[i]+=sum(mp[q] is not None for q in range(x,y));TO[i]+=y-x
en=np.sqrt(np.convolve(AU**2,np.ones(320)/320,'same')[::160]+1e-12).round(5).tolist()
json.dump(dict(ini=R,fin=F,par=[round(a/max(b,1),2) for a,b in zip(CO,TO)],asr=' '.join(s.text.strip() for s in sg),dur=len(AU)/16000,parecido=round(SM.ratio(),3)),open(sys.argv[3],'w'),ensure_ascii=False)
print(SM.ratio(),len(AU)/16000,[(ms[i]['id'],round(CO[i]/max(TO[i],1),2)) for i in range(len(ms)) if CO[i]<.85*TO[i]])
