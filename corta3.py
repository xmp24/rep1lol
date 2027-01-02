# corta los bloques en frases -> voz/en/<i>.wav voz/es/<i>.wav + voz/cortes.json {lg:{i:{v0,v1}}}. uso: corta3.py [bloque_lg ...]
import json,re,subprocess,numpy as np,os,unicodedata,difflib,sys,soundfile as sf,pyloudnorm as pn,warnings
from num2words import num2words
warnings.filterwarnings('ignore');SR=48000
L=json.load(open('lin.json'))['L'];BL=json.load(open('voz/bloques.json'));AS=json.load(open('voz/asr_b.json'));CO=json.load(open('voz/cortes.json')) if os.path.exists('voz/cortes.json') else {'en':{},'es':{}};m=pn.Meter(SR,block_size=.4)
nm=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
def ex(w,lg):
    w=w.replace('%',' percent' if lg=='en' else ' por ciento').replace('°C','').replace('°','');w=re.sub(r'(\d)[.,](\d{3})',r'\1\2',w)
    w=re.sub(r'\d+',lambda q:' '+num2words(int(q[0]),lang=lg)+' ',w);return [re.sub(r'(.)\1\1+',r'\1\1',nm(x)) for x in re.split(r'[\s\-]+',w) if nm(x)]
def sim(a,b):return 0 if a==b else .4 if difflib.SequenceMatcher(None,a,b).ratio()>.6 else 1.1
sel=sys.argv[1:] or [f'{b}_{lg}' for lg in('en','es') for b in BL if b[0]!='r']
for bl in sel:
    b,lg=bl.split('_');q=[L[i] for i in BL[b]];os.makedirs('voz/'+lg,exist_ok=True)
    W=AS[f'voz/{bl}.mp3'];A=[]
    for s,e,w,_ in W:
        t=ex(w,lg);A+=[(s+(e-s)*k/len(t),s+(e-s)*(k+1)/len(t),x) for k,x in enumerate(t)]
    T=[(i,x) for i,l in enumerate(q) for w in re.split(r'[\s\-]+',l[lg].replace('...',' ')) for x in ex(w,lg)]
    n,k=len(T),len(A);D=np.zeros((n+1,k+1));D[:,0]=np.arange(n+1)*.7;D[0]=np.arange(k+1)*.7;C=np.array([[sim(t[1],a[2]) for a in A] for t in T])
    for i in range(1,n+1):
        for j in range(1,k+1):D[i,j]=min(D[i-1,j-1]+C[i-1,j-1],D[i-1,j]+.7,D[i,j-1]+.7)
    i,j=n,k;R={}
    while i and j:
        if abs(D[i,j]-D[i-1,j-1]-C[i-1,j-1])<1e-9:
            if C[i-1,j-1]<1:R.setdefault(T[i-1][0],[]).append(j-1)
            i-=1;j-=1
        elif abs(D[i,j]-D[i-1,j]-.7)<1e-9:i-=1
        else:j-=1
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'voz/{bl}.mp3','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
    h=240;e=20*np.log10(np.convolve(np.sqrt((a[:len(a)//h*h].reshape(-1,h)**2).mean(1)),np.ones(3)/3,'same')+1e-7);pk=np.percentile(e,95);sil=e<pk-34
    S=[];x=0
    while x<len(sil):
        if sil[x]:
            y=x
            while y<len(sil) and sil[y]:y+=1
            if y-x>=20:S.append((x*.005,y*.005))
            x=y
        else:x+=1
    # un silencio por frontera, en orden: coste = desvio respecto a los tiempos del texto - longitud
    nb=len(q)-1;nr=len(S);F=np.full((nb+1,nr+1),1e9);F[0,:]=0;K=np.zeros((nb+1,nr+1),int);ult=0
    fin=[max([A[z][1] for z in R[i]]) if i in R else None for i in range(len(q))];ini=[min([A[z][0] for z in R[i]]) if i in R else None for i in range(len(q))]
    for i in range(1,nb+1):
        e0=fin[i-1];s1=ini[i]
        for j in range(1,nr+1):
            x,y=S[j-1];c=-1.2*min(y-x,1.2)
            if e0 is not None:c+=3*max(0,e0-.25-y)+3*max(0,x-e0-.6)
            if s1 is not None:c+=3*max(0,x-s1-.1)+3*max(0,s1-y-.6)
            v=F[i-1,j-1]+c;F[i,j]=F[i,j-1];K[i,j]=0
            if v<F[i,j]:F[i,j]=v;K[i,j]=1
    i,j=nb,nr;cu=[]
    while i>0:
        if K[i,j]:cu.append(S[j-1]);i-=1
        j-=1
    cu=[(0,S[0][1] if S and S[0][0]<.05 else 0)]+cu[::-1]+[(S[-1][0] if S[-1][1]>len(e)*.005-.1 else len(a)/SR,len(a)/SR)]
    for i,l in enumerate(q):
        v0,v1=cu[i][1],cu[i+1][0];a0=max(cu[i][0],v0-.07);b0=min(cu[i+1][1],v1+.18);z=a[int(a0*SR):int(b0*SR)].copy();vz=z[int((v0-a0)*SR):int((v1-a0)*SR)]
        lu=m.integrated_loudness(np.tile(vz,int(np.ceil(1.5*SR/max(1,len(vz))))));z*=10**((-18-lu)/20);z=np.clip(z,-.95,.95);z[:360]*=np.linspace(0,1,360);z[-2400:]*=np.linspace(1,0,2400)
        v0-=a0;v1-=a0
        # silencios internos
        ee=20*np.log10(np.sqrt((z[:len(z)//h*h].reshape(-1,h)**2).mean(1))+1e-7);s=ee<ee.max()-36;Z=[];x=int(v0*200)+2;fi=int(v1*200)-2
        ws=[(A[t][1]-a0,A[t][2],W) for t in sorted(R.get(i,[]))];P=[(w[0]-a0,w[1]-a0,w[2].strip()) for w in W if w[1]>a0-.1 and w[0]<b0]
        while x<fi:
            if s[x]:
                y=x
                while y<len(s) and s[y]:y+=1
                if y<fi:
                    t0,t1=x/200,y/200;pr=[w for w in P if (w[0]+w[1])/2<(t0+t1)/2];u=pr[-1][2][-1:] if pr else '';lim=.26 if u in list('.!?') and u else .17 if u==',' else .22 if '...' in l[lg] else .13
                    if t1-t0>lim+.03:Z.append((t0+lim/2,t1-lim/2))
                x=y
            else:x+=1
        if Z:
            o=z[:int(Z[0][0]*SR)]
            for c,(x,y) in enumerate(Z):
                n2=z[int(y*SR):int(Z[c+1][0]*SR) if c+1<len(Z) else len(z)].copy();f=240
                if len(o)>f and len(n2)>f:w=np.linspace(0,1,f);o=np.concatenate([o[:-f],o[-f:]*(1-w)+n2[:f]*w,n2[f:]])
                else:o=np.concatenate([o,n2])
            v1-=(len(z)-len(o))/SR;z=o
        sf.write(f'voz/{lg}/{l["i"]}.wav',z.astype(np.float32),SR,subtype='PCM_16');CO[lg][str(l['i'])]=dict(v0=round(v0,3),v1=round(v1,3))
        nt=len([1 for t in T if t[0]==i]);ok=len(R.get(i,[]))/nt
        if ok<.75 or v1-v0<.25 or v1-v0>1.2+nt*.62:print('OJO',lg,l['i'],l['c'],round(v1-v0,2),l[lg],'|',' '.join(A[t][2] for t in sorted(R.get(i,[]))))
json.dump(CO,open('voz/cortes.json','w'))
for lg in CO:print(lg,len(CO[lg]),round(sum(x['v1']-x['v0'] for x in CO[lg].values()),1))
