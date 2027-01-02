# corta2.py: alinea guion y whisper, corta por frase en silencio real -> cl/<id>.npy (48k mono) + cortes.json
import json,re,os,difflib,numpy as np,sys
from corta import carga,L,P,SR,nz
import unicodedata
U='cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciseis diecisiete dieciocho diecinueve veinte'.split();T='x x veinte treinta cuarenta cincuenta sesenta setenta ochenta noventa'.split();H='x ciento doscientos trescientos cuatrocientos quinientos seiscientos setecientos ochocientos novecientos'.split()
def num(n):
    if n<=20:return [U[n]]
    if n<100:return [T[n//10]]+(['y',U[n%10]] if n%10 else [])
    if n==100:return ['cien']
    if n<1000:return [H[n//100]]+(num(n%100) if n%100 else [])
    return ([] if n<2000 else num(n//1000))+['mil']+(num(n%1000) if n%1000 else [])
def toks(w):
    w=w.lower().replace('ñ','ny');w=unicodedata.normalize('NFD',w);w=''.join(c for c in w if unicodedata.category(c)!='Mn').replace('€',' euros').replace("'",'').replace('’','').replace(',','').replace('.','')
    r=[]
    for x in re.findall(r'\d+|[a-z]+',w):r+=num(int(x)) if x.isdigit() and int(x)<1000000 else [re.sub(r'(.)\1\1+',r'\1\1',x)]
    return r
def sim(a,b):
    if a==b:return 0
    if a[:2]=='aa' and b[:1] in 'a':return .3
    return .45 if difflib.SequenceMatcher(None,a,b).ratio()>.6 else 1.3
def alin(ids,W):
    """W=[ini,fin,palabra]. -> A tokens (id,indice palabra cap,tok), B tokens (ini,fin,tok), M"""
    A=[(i,k,t) for i in ids for k,w in enumerate(L[i]['cap'].split()) for t in toks(w)]
    B=[]
    for a,b,w in W:
        ts=toks(w)
        for q,t in enumerate(ts):B.append((a+(b-a)*q/len(ts),a+(b-a)*(q+1)/len(ts),t))
    n,m=len(A),len(B);D=np.zeros((n+1,m+1));D[:,0]=np.arange(n+1);D[0,:]=np.arange(m+1)
    c={}
    C=np.array([[c.setdefault((a[2],b[2]),sim(a[2],b[2])) for b in B] for a in A])
    for i in range(1,n+1):
        for j in range(1,m+1):D[i,j]=min(D[i-1,j-1]+C[i-1,j-1],D[i-1,j]+1,D[i,j-1]+1)
    i,j=n,m;M={}
    while i>0 and j>0:
        if D[i,j]==D[i-1,j-1]+C[i-1,j-1]:M[i-1]=j-1;i-=1;j-=1
        elif D[i,j]==D[i-1,j]+1:i-=1
        else:j-=1
    return A,B,M,C
def une(W):
    r=[]
    for a,b,w in W:
        if r and re.match(r'^,\d{3}',w.strip()):r[-1]=[r[-1][0],b,r[-1][2]+w.strip()]
        else:r.append([a,b,w])
    return r
def corta(tag,ids,W=None,log=True):
    y=carga(f'voz/{tag}.mp3');W=une(W or json.load(open(f'voz/{tag}.json')));A,B,M,C=alin(ids,W)
    h=240;e=(y[:len(y)//h*h].reshape(-1,h)**2).mean(1);db=10*np.log10(np.convolve(e,np.ones(3)/3,'same')+1e-10);pk=np.percentile(db,95);sil=db<pk-36
    R=[];k=0
    while k<len(sil):
        if sil[k]:
            q=k
            while q<len(sil) and sil[q]:q+=1
            if q-k>=14:R.append((k*.005,q*.005))
            k=q
        else:k+=1
    fw={};lw={}
    for a,b in M.items():
        o=A[a][0]
        fw[o]=min(fw.get(o,1e9),B[b][0]);lw[o]=max(lw.get(o,0),B[b][1])
    # programacion dinamica sobre silencios: un silencio por frontera, en orden
    nb=len(ids)-1;nr=len(R);F=np.full((nb+1,nr+1),1e9);F[0,:]=0;K=np.full((nb+1,nr+1),-1)
    est=[max(.25,len(L[i]['cap'])/17) for i in ids]
    for x in range(nb):
        a,b=ids[x],ids[x+1];ta=lw.get(a);tb=fw.get(b)
        if ta is None and tb is not None:ta=tb-.3
        if tb is None and ta is not None:tb=ta+.3
        if ta is None:ta=fw.get(a,lw.get(ids[x-1],0)+est[x]);tb=ta+1
        for r in range(nr):
            s,t=R[r];mm=(s+t)/2
            d=max(0,min(ta,tb)-.08-t)+max(0,s-max(ta,tb)-.06)
            co=F[x,r]+3.5*d-.6*min(t-s,.5)
            if co<F[x+1,r+1]-1e-9:F[x+1,r+1]=co;K[x+1,r+1]=r
            if F[x+1,r]<F[x+1,r+1]:F[x+1,r+1]=F[x+1,r];K[x+1,r+1]=K[x+1,r]
    cut=[];r=nr
    for x in range(nb,0,-1):r=K[x,r];cut.append(R[r])
    cut=[(0,0)]+cut[::-1]+[(len(y)/SR,)*2]
    res={}
    for x,i in enumerate(ids):
        a0=cut[x][1];b0=cut[x+1][0];lo=(cut[x][0]+cut[x][1])/2 if x else 0;hi=(cut[x+1][0]+cut[x+1][1])/2 if x<nb else len(y)/SR
        v=np.where(~sil[int(a0/.005):int(b0/.005)])[0]
        if x==0 and len(v):a0=v[0]*.005
        if x==nb and len(v):b0=a0*(x!=0)+(v[-1]+1)*.005 if x else (v[-1]+1)*.005
        a=max(lo,a0-.09);b=min(hi,b0+.2);z=y[int(a*SR):int(b*SR)].copy();f=int(.01*SR);z[:f]*=np.linspace(0,1,f);f=int(.05*SR);z[-f:]*=np.linspace(1,0,f)
        dd=' '.join(w for s,t,w in [(p,q,w.strip()) for p,q,w in W] if a0-.02<=(s+t)/2<=b0+.02)
        want=[t for w in L[i]['cap'].split() for t in toks(w)];got=toks(dd)
        ra=difflib.SequenceMatcher(None,''.join(want),''.join(got)).ratio()
        res[i]=dict(z=z,v0=a0-a,v1=b0-a,a=a,dicho=dd,r=ra,g0=a0-lo,g1=hi-b0,tag=tag)
        if log and (ra<.9 or a0-lo<.05 or hi-b0<.05):print(tag,i,L[i]['sp'],f"r={ra:.2f} dur={b0-a0:.2f} mg={a0-lo:.2f}/{hi-b0:.2f}",L[i]['cap'],'<<',dd)
    return res
