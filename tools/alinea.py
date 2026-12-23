# alinea.py CLAVE[:idioma]... -> transcribe la toma única (faster-whisper, tiempos por palabra) y la casa con el guion por letras -> plan/marcas/CLAVE.json {ini:[[..]],fin:[..],asr,parecido}
import subprocess,json,sys,os,re,unicodedata,urllib.request,difflib
import numpy as np
from faster_whisper import WhisperModel
W='/home/claude/pN';U=json.load(open(W+'/plan/voces.json'));os.makedirs(W+'/takes',exist_ok=True);os.makedirs(W+'/plan/marcas',exist_ok=True)
MD=WhisperModel(os.environ.get('WM','medium'),device='cpu',compute_type='int8',cpu_threads=4)
nz=lambda s:''.join(c for c in unicodedata.normalize('NFKD',s.lower()) if c.isalnum())
for a in sys.argv[1:]:
    K,_,lg=a.partition(':');lg=lg or 'en';f=f'{W}/takes/{K}.mp3';h=f'{W}/plan/takes/{K}.mp3'
    if os.path.exists(h): import shutil;shutil.copy(h,f)
    if not os.path.exists(f):
        r=urllib.request.Request(U[K],headers={'User-Agent':'Mozilla/5.0'});open(f,'wb').write(urllib.request.urlopen(r,timeout=60).read())
    g=f'{W}/plan/guiones/{K}.json';g=g if os.path.exists(g) else f'{W}/sp/src/shorts/{K}.json';ms=json.load(open(g))['msgs']
    AU=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
    sg,_=MD.transcribe(AU,language=lg,word_timestamps=True,beam_size=5,condition_on_previous_text=False);ws=[w for s in sg for w in s.words]
    A='';TA=[];TE=[]
    for w in ws:
        n=nz(w.word)
        for i,c in enumerate(n): A+=c;TA.append(w.start+(w.end-w.start)*i/len(n));TE.append(w.start+(w.end-w.start)*(i+1)/len(n))
    B='';IN=[]
    for i,m in enumerate(ms):
        for j,p in enumerate(m['texto'].split(' ')): IN.append((i,j,len(B),len(B)+len(nz(p))));B+=nz(p)
    mp=[None]*(len(B)+1);SM=difflib.SequenceMatcher(None,A,B,autojunk=False)
    for x,y,n in SM.get_matching_blocks():
        for k in range(n): mp[y+k]=x+k
    ks=[k for k,v in enumerate(mp) if v is not None]
    def tm(k,fin=False):
        if mp[k] is not None: return (TE if fin else TA)[mp[k]]
        p=[q for q in ks if q<k];n=[q for q in ks if q>k];a0=TE[mp[p[-1]]] if p else 0.;b0=TA[mp[n[0]]] if n else TE[-1];u=(k-(p[-1] if p else -1))/((n[0] if n else len(B))-(p[-1] if p else -1));return a0+(b0-a0)*u
    R=[[] for _ in ms];F=[0]*len(ms)
    for i,j,x,y in IN:
        t=tm(min(x,len(B)-1));t=max(t,R[i][-1]) if R[i] else t;R[i].append(round(t,2));F[i]=round(tm(max(x,y-1),True),2)
    tx=''.join(w.word for w in ws).strip();json.dump({'ini':R,'fin':F,'asr':tx,'parecido':round(SM.ratio(),3)},open(f'{W}/plan/marcas/{K}.json','w'),ensure_ascii=False);print(K,round(SM.ratio(),3),tx)
