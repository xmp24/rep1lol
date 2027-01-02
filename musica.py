# busca en cada pista el trozo que mejor hace bucle con 5 s / 7 s (estirando <=7%) y con golpes en la rejilla de 0,5 s
import numpy as np,subprocess as S,glob,json,os
from scipy.ndimage import uniform_filter1d
from concurrent.futures import ProcessPoolExecutor
ML='/mnt/user-data/outputs/music_lib/';SR=22050;H=256
F=[f for f in open('pistas.txt').read().split('\n') if f]
def una(f):
    y=np.frombuffer(S.run(['ffmpeg','-v','error','-i',f,'-t','200','-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
    n=2048;T=(len(y)-n)//H;w=np.hanning(n).astype(np.float32);fr=np.fft.rfftfreq(n,1/SR);b=np.clip(np.round(12*np.log2(np.maximum(fr,1)/65.4)),-1,71).astype(int);M=np.zeros((73,len(fr)),np.float32)
    for i,k in enumerate(b):
        if k>=0:M[k,i]=1
    X=np.zeros((T,72),np.float32);on=np.zeros(T,np.float32);prev=None
    for a in range(0,T,2000):
        q=np.stack([y[i*H:i*H+n]*w for i in range(a,min(T,a+2000))]);s=np.abs(np.fft.rfft(q,axis=1)).astype(np.float32);l=np.log1p(20*s);X[a:a+len(s)]=np.log1p(10*(s@M.T))[:,:72]
        d=np.maximum(0,np.diff(l,axis=0,prepend=(l[:1] if prev is None else prev))).mean(1);on[a:a+len(s)]=d;prev=l[-1:]
    en=uniform_filter1d((y[:T*H].reshape(T,H)**2).mean(1),200);X=X-uniform_filter1d(X,400,axis=0);X/=np.linalg.norm(X,axis=1,keepdims=True)+1e-6
    on=on/(uniform_filter1d(on,400)+1e-6);o3=np.maximum(on,np.maximum(np.roll(on,1),np.roll(on,-1)));R=[]
    for L in(5,7):
        nb=L*2;best=None
        for P in range(int(L/1.07*SR/H),int(L*1.07*SR/H)+1):
            if T-P<400:continue
            c=uniform_filter1d((X[:T-P]*X[P:]).sum(1),170);g=sum(o3[(np.round(np.arange(T-P)+k*P/nb)).astype(int)] for k in range(nb))/nb
            sc=c+.16*np.minimum(g,3);sc[:100]=-9;sc[-100:]=-9;sc[en[:T-P]<np.median(en)*.5]=-9
            i=int(sc.argmax())
            if best is None or sc[i]>best[0]:best=(float(sc[i]),float(c[i]),float(g[i]),i*H/SR,P*H/SR)
        R.append((L,os.path.basename(f),*[round(v,3) for v in best]))
    return R
if __name__=='__main__':
    O=[]
    with ProcessPoolExecutor(2) as e:
        for r in e.map(una,F):O+=r
    O.sort(key=lambda r:-r[2]);json.dump(O,open('musica.json','w'))
    for L in(5,7):
        print('==',L)
        for r in [r for r in O if r[0]==L][:28]:print(*r[1:])
