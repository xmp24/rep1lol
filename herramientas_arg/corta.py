# alinea STT con el guion y corta cada linea; devuelve tiempos por palabra
import json,re,difflib,unicodedata,subprocess,numpy as np,sys
from guion import G
SR=48000
s=lambda x:re.sub(r'<[^>]*>|\{..\}|\[..\]','',x)
nz=lambda w:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',w.lower()).encode('ascii','ignore').decode())
def carga(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def alinea(k,ids):
    a=carga(f'/home/claude/v/{k}.mp3'); S=json.load(open(f'/home/claude/v/{k}.json'))['segments']
    W=[];own=[]
    for i in ids:
        for j,w in enumerate(s(G[i][2]).split()): W.append(nz(w));own.append((i,j))
    H=[nz(x['text']) for x in S]
    st=[None]*len(W);en=[None]*len(W)
    sm=difflib.SequenceMatcher(None,W,H,autojunk=False)
    for tag,a0,a1,b0,b1 in sm.get_opcodes():
        if tag=='equal':
            for q in range(a1-a0): st[a0+q]=S[b0+q]['start'];en[a0+q]=S[b0+q]['end']
        elif tag=='replace': # reparte por longitud
            t0,t1=S[b0]['start'],S[b1-1]['end'];L=[len(w)+1 for w in W[a0:a1]];c=np.cumsum([0]+L)/sum(L)
            for q in range(a1-a0): st[a0+q]=t0+(t1-t0)*c[q];en[a0+q]=t0+(t1-t0)*c[q+1]
    for q in range(len(W)):
        if st[q] is None:
            r=q
            while r<len(W) and st[r] is None:r+=1
            t0=en[q-1] if q else 0;t1=st[r] if r<len(W) else len(a)/SR
            for z in range(q,r):st[z]=t0+(t1-t0)*(z-q)/(r-q+0.0);en[z]=t0+(t1-t0)*(z-q+1)/(r-q)
    # energia para afinar cortes
    h=480;e=np.array([np.sqrt((a[x:x+h]**2).mean()+1e-12) for x in range(0,len(a),h)]);db=20*np.log10(e)
    out={}
    for n,i in enumerate(ids):
        q=[z for z in range(len(W)) if own[z][0]==i];t0,t1=st[q[0]],en[q[-1]]
        prev=en[q[0]-1] if q[0] else 0;nxt=st[q[-1]+1] if q[-1]+1<len(W) else len(a)/SR
        def minimo(x,y):
            x,y=max(0,int(x*100)),min(len(db),int(y*100)+1)
            return (x+int(np.argmin(np.convolve(db[x:y],np.ones(5)/5,'same'))))/100 if y-x>5 else (x+y)/200
        c0=0 if q[0]==0 else minimo(prev-.12,t0+.1); c1=len(a)/SR if q[-1]+1==len(W) else minimo(t1-.12,nxt+.1)
        v=np.where(db[int(c0*100):int(c1*100)]>-42)[0]
        b0=c0+max(0,v[0]-3)/100;b1=c0+min(int((c1-c0)*100),v[-1]+9)/100
        x=a[int(b0*SR):int(b1*SR)].copy();f=int(.008*SR);x[:f]*=np.linspace(0,1,f);x[-f*3:]*=np.linspace(1,0,f*3)
        out[i]=dict(x=x,p=[max(0,round(st[z]-b0,3)) for z in q],e=[round(en[z]-b0,3) for z in q],gap=nxt-t1)
    bad=[(own[x][0],W[x:y],H[u:v]) for t,x,y,u,v in sm.get_opcodes() if t!='equal' for _ in [0]]
    return out,bad
if __name__=='__main__':
    tot=0
    for m in json.load(open('narr.json')):
        o,b=alinea(m['k'],m['ids']); tot+=sum(len(v['x']) for v in o.values())/SR
        for x in b: print(x)
    print('narracion',tot)
