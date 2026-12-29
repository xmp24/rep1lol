# alinea cada toma (whisper) con el guion y corta por el silencio más cercano
import json,re,subprocess,numpy as np,sys,os
L={l['id']:l for l in json.load(open('lineas.json'))}; N=lambda w:re.sub(r'[^a-z0-9]','',w.lower())
NUM={'0':'zero','1':'one','2':'two','3':'three','4':'four','5':'five','6':'six','7':'seven','8':'eight','9':'nine','10':'ten','24':'twentyfour'}
def toma(k,ids=None):
    ids=ids or json.load(open(f'voz/{k}.ids')); W=json.load(open(f'voz/asr/{k}.json')); a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'voz/{k}.mp3','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    T=[(i,N(w)) for i in ids for w in re.split(r'[\s\-]+',L[i]['tx'].replace('...',' ')) if N(w)]; A=[(s,e,N(w)) for s,e,w0 in W for w in re.split(r'[\s\-]+',w0) if N(w)]
    n,m=len(T),len(A); import difflib
    f=lambda x,y:0 if x==y or NUM.get(y)==x else .35 if (x[:3]==y[:3] and len(x)>2) or difflib.SequenceMatcher(None,x,y).ratio()>.7 else 1.
    D=np.zeros((n+1,m+1)); D[:,0]=np.arange(n+1)*.8; D[0,:]=np.arange(m+1)*.55; B=np.zeros((n+1,m+1),int)
    C={}
    for i in range(1,n+1):
        for j in range(1,m+1):
            c=C.get((T[i-1][1],A[j-1][2])); 
            if c is None: c=C[(T[i-1][1],A[j-1][2])]=f(T[i-1][1],A[j-1][2])
            o=(D[i-1,j-1]+c,D[i-1,j]+.8,D[i,j-1]+.55); q=int(np.argmin(o)); D[i,j]=o[q]; B[i,j]=q
    P={}; i,j=n,m
    while i>0 and j>0:
        q=B[i,j]
        if q==0:
            if C[(T[i-1][1],A[j-1][2])]<.9: P[i-1]=j-1
            i-=1; j-=1
        elif q==1: i-=1
        else: j-=1
    h=480; en=np.sqrt(np.convolve(a[:len(a)//h*h].reshape(-1,h).astype(float).__pow__(2).mean(1),np.ones(3)/3,'same')); pi=np.percentile(en,95); sil=en<pi*.045
    R={}; k0=0; mal=[]
    G=[]
    for i in ids:
        q=[x for x in range(n) if T[x][0]==i]; hit=[P[x] for x in q if x in P]; G.append((i,len(hit)/max(1,len(q)),A[min(hit)][0] if hit else None,A[max(hit)][1] if hit else None,0 in [x-q[0] for x in q if x in P],(q[-1] in P)))
    for z,(i,p,s,e,pri,ult) in enumerate(G):
        if p<.5: mal.append((i,round(p,2))); continue
        pe=max([g[3] for g in G[:z] if g[3]] or [0]); nx=min([g[2] for g in G[z+1:] if g[2]] or [len(a)/48000])
        # inicio: último silencio entre pe y s ; fin: primer silencio tras e
        x=int(s*100); lo=int(pe*100)-8; b=min(x+12,len(sil)-1)
        while b>lo and sil[b]: b-=1
        while b>max(lo,0) and not (sil[b] and sil[max(0,b-3)] and sil[max(0,b-6)]): b-=1
        c=int(e*100)-10; hi=int(nx*100)+10
        while c<min(hi,len(sil)-7) and not (sil[c] and sil[c+4] and sil[c+8 if c+8<len(sil) else -1]): c+=1
        s2,e2=max(0,b/100-.02),c/100+.09; R[i]=(s2,e2)
        if (not pri or not ult): mal.append((i,round(p,2),'borde'))
        o=a[int(s2*48000):int(e2*48000)].copy(); 
        if len(o)<4000: mal.append((i,'corto',len(o))); continue
        fa=np.linspace(0,1,480); o[:480]*=fa; o[-960:]*=np.linspace(1,0,960); r=np.sqrt((o[np.abs(o)>.01]**2).mean()); o=np.clip(o*(.13/r),-1,1); o.astype(np.float32).tofile(f'voz/w/{i}.f32'); R[i]=(s2,e2,len(o)/48000)
    return R,mal
if __name__=='__main__':
    os.makedirs('voz/w',exist_ok=True); Q=json.load(open('voz/cortes.json')) if os.path.exists('voz/cortes.json') else {}
    for k in sys.argv[1:]:
        R,m=toma(k); 
        for i,v in R.items(): Q[i]=dict(k=k,c=[round(float(x),3) for x in v])
        print(k,len(R),'mal:',m)
        for i,v in R.items():
            nw=len(L[i]['tx'].split()); d=v[-1]
            if d/nw>1.05 or d/nw<.13: print('   raro',i,round(d,2),nw,L[i]['tx'][:50])
    json.dump(Q,open('voz/cortes.json','w'))
