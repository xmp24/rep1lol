import json,sys,re,numpy as np,subprocess as S,difflib
SR=48000
G=json.loads(S.run(['node','-e',"import('./guion.mjs').then(m=>console.log(JSON.stringify(m.LIN.map(l=>({id:l.id,sp:l.sp,cap:l.cap})))))"],capture_output=True,text=True).stdout);L={l['id']:l for l in G}
P=json.load(open('tts/partes.json'))
NUM={'1984':'','five':'5','two':'2','four':'4','seven':'7','nine':'9','ten':'10','three':'3','hundred':'100','thousand':'1000'}
def nz(w):return re.sub(r"[^a-z0-9]",'',w.lower().replace('í','i').replace('ó','o'))
def carga(f):return np.frombuffer(S.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
def corta(tag,ids):
    y=carga(f'voz/{tag}.mp3');W=[w for w in json.load(open(f'voz/{tag}.json')) if nz(w[2])]
    A=[];own=[]
    for i in ids:
        for w in L[i]['cap'].split():
            if nz(w):A.append(nz(w));own.append(i)
    B=[nz(w[2]) for w in W]
    n,m=len(A),len(B);D=np.zeros((n+1,m+1));D[:,0]=np.arange(n+1);D[0,:]=np.arange(m+1)
    sim=lambda a,b:0 if a==b else (.35 if difflib.SequenceMatcher(None,a,b).ratio()>.6 else 1.1)
    C=np.array([[sim(a,b) for b in B] for a in A])
    for i in range(1,n+1):
        for j in range(1,m+1):D[i,j]=min(D[i-1,j-1]+C[i-1,j-1],D[i-1,j]+1,D[i,j-1]+1)
    i,j=n,m;M={}
    while i>0 and j>0:
        if D[i,j]==D[i-1,j-1]+C[i-1,j-1]:
            if C[i-1,j-1]<1:M[i-1]=j-1
            i-=1;j-=1
        elif D[i,j]==D[i-1,j]+1:i-=1
        else:j-=1
    h=int(.005*SR);e=np.sqrt(np.convolve(y[:len(y)//h*h].reshape(-1,h).__pow__(2).mean(1),np.ones(3)/3,'same'));db=20*np.log10(e+1e-7);pk=np.percentile(db,95);sil=db<pk-34
    # silencios
    R=[];k=0
    while k<len(sil):
        if sil[k]:
            q=k
            while q<len(sil) and sil[q]:q+=1
            if q-k>=12:R.append((k*.005,q*.005))
            k=q
        else:k+=1
    mid=[]
    fw={};lw={}
    for a,b in M.items():
        o=own[a];fw.setdefault(o,W[b][0]);fw[o]=min(fw[o],W[b][0]);lw[o]=max(lw.get(o,0),W[b][1])
    res={};cuts=[0.]
    for a,b in zip(ids,ids[1:]):
        ta=lw.get(a);tb=fw.get(b)
        if ta is None:ta=cuts[-1]+.2
        if tb is None:tb=ta+.3
        c=(ta+tb)/2;best=None
        for s,t in R:
            mm=(s+t)/2
            if mm<=cuts[-1]+.12:continue
            d=0 if ta-.15<=mm<=tb+.15 else min(abs(mm-ta),abs(mm-tb))
            sc=d*3-min(t-s,.8)
            if best is None or sc<best[0]:best=(sc,mm,t-s,d)
        cuts.append(best[1]);
        if best[3]>.4 or best[2]<.09:print('  ojo',tag,a,b,'dist',round(best[3],2),'sil',round(best[2],2),L[a]['cap'][-25:],'|',L[b]['cap'][:25])
    cuts.append(len(y)/SR)
    for i,a,b in zip(ids,cuts,cuts[1:]):
        s=y[int(a*SR):int(b*SR)];hh=h;ee=20*np.log10(np.sqrt(s[:len(s)//hh*hh].reshape(-1,hh).__pow__(2).mean(1))+1e-7);v=np.where(ee>pk-36)[0]
        if len(v)==0:print('  VACIA',i,L[i]['cap']);res[i]=s;continue
        a2=max(0,v[0]*hh-int(.05*SR));b2=min(len(s),v[-1]*hh+int(.13*SR));z=s[a2:b2].copy();f=int(.008*SR);z[:f]*=np.linspace(0,1,f);f=int(.04*SR);z[-f:]*=np.linspace(1,0,f);res[i]=z
        falt=[A[k] for k in range(n) if own[k]==i and k not in M]
        if len(falt)>0 and len(falt)>=max(1,.34*len([1 for k in own if k==i])):print('  faltan',i,L[i]['cap'],falt)
    return res
if __name__=='__main__':
    import librosa
    for t in sys.argv[1:]:
        r=corta(t,P[0]['ids']);print(t,'util',round(sum(len(z) for z in r.values())/SR,1));Q={}
        for i,z in r.items():
            q=librosa.resample(z,orig_sr=SR,target_sr=16000)
            if len(q)<4000:continue
            f,v,_=librosa.pyin(q,fmin=60,fmax=500,sr=16000);f=f[v]
            if len(f)>5:Q.setdefault(L[i]['sp'],[]).append((np.median(f),np.percentile(f,95)-np.percentile(f,5)))
        for k,v in Q.items():print('  ',k,'med',[int(a) for a,_ in v][:12],'rango',int(np.mean([b for _,b in v])))
