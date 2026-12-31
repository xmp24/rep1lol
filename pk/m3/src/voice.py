"""joins the takes, aligns the script with the recording -> audio/<v>.wav, <v>_t.json: per shot [start,end,[[word,t],...]]"""
import sys,re,json,subprocess,difflib,importlib,numpy as np,soundfile as sf
sys.path[:0]=['/home/claude/uscan/audio/v3','/home/claude/m3/scr','/home/claude/m3/src']
import w; from tts import parts
SR=44100; A='/home/claude/m3/audio/'
def ld(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ar',str(SR),'-ac','1','-'],capture_output=True).stdout,np.float32).copy()
NUM={'0':'zero','1':'one','2':'two','3':'three','4':'four','5':'five','6':'six','7':'seven','8':'eight','9':'nine','10':'ten','30':'thirty','14':'fourteen','90':'ninety','96':'ninetysix','70':'seventy','40':'forty','48':'fortyeight'}
nz=lambda s:(lambda q:NUM.get(q,q))(re.sub(r"[^a-z0-9]",'',s.lower().replace('í','i').replace('á','a').replace('ñ','n').replace('é','e')))
def trim(a): e=np.convolve(np.abs(a),np.ones(441)/441,'same'); k=np.where(e>.004)[0]; return a[max(0,k[0]-int(.04*SR)):k[-1]+int(.12*SR)]
def run(v,gap=.42,sec=.55):
    S=importlib.import_module(v).S; P=[]
    for i in range(4): P.append(trim(ld(f'{A}{v}_{i}.mp3')))
    out=[];off=[];t=0
    for i,a in enumerate(P): k=int(.01*SR); a[:k]*=np.linspace(0,1,k); a[-k:]*=np.linspace(1,0,k); off.append(t); out+=[a,np.zeros(int(gap*SR),np.float32)]; t+=len(a)/SR+gap
    y=np.concatenate(out); sf.write(f'{A}{v}_raw.wav',y,SR); v16=w.load16(f'{A}{v}_raw.wav'); W=w.words(v16,0,len(v16)/16000)
    R=[(nz(q[0]),q[1]) for q in W if nz(q[0])]; T=[(nz(q),i,q) for i,s in enumerate(S) for q in s['text'].split() if nz(q)]
    m=difflib.SequenceMatcher(None,[q[0] for q in T],[q[0] for q in R],autojunk=False); tm=[None]*len(T); n=0
    for a,b,l in m.get_matching_blocks():
        for k in range(l): tm[a+k]=R[b+k][1]; n+=1
    # numbers etc: spread unmatched words between neighbours
    idx=[i for i,q in enumerate(tm) if q is not None]; tm=np.interp(range(len(T)),idx,[tm[i] for i in idx])
    for a,b in zip([0]+idx,idx): 
        if b-a>1: # weight by letters
            c=np.cumsum([0]+[len(T[k][2])+1.5 for k in range(a,b)]); tm[a:b+1]=tm[a]+(tm[b]-tm[a])*c/c[-1]
    e=np.sqrt(np.convolve(v16**2,np.ones(480)/480,'same')); st=[]
    for i in range(len(S)):
        k=[j for j,q in enumerate(T) if q[1]==i][0]; q=tm[k]; a=int(max(0,q-.45)*16000); b=int((q+.04)*16000); st.append(0. if i==0 else (a+int(np.argmin(e[a:b])))/16000 if b>a else q)
    # breathing room before each chapter stamp
    cuts=[i for i,s in enumerate(S) if any(o.get('style')=='stamp' and o['s'][:1].isdigit() for o in s['ov'])]; Y=[];last=0;add=[0]*len(S);acc=0
    for i in range(len(S)):
        if i in cuts and i>0: p=int(st[i]*SR); Y+=[y[last:p],np.zeros(int(sec*SR),np.float32)]; last=p; acc+=sec
        add[i]=acc
    Y.append(y[last:]); Y=np.concatenate(Y); L=len(Y)/SR; st2=[a+b for a,b in zip(st,add)]
    for i in cuts: 
        if i: st2[i]-=sec*.55
    O=[]
    for i in range(len(S)): O.append([round(st2[i],3),round(st2[i+1] if i+1<len(S) else L,3),[[T[j][2],round(float(tm[j])+add[i],3)] for j in range(len(T)) if T[j][1]==i]])
    sf.write(f'{A}{v}.wav',Y,SR); json.dump(O,open(f'{A}{v}_t.json','w')); d=[b-a for a,b,_ in O]; print(v,'dur',round(L,1),'match',round(n/len(T),3),'shots',len(O),'min',min(d),'max',max(d),[ (i,round(q,1)) for i,q in enumerate(d) if q<1.2 or q>17])
if __name__=='__main__':
    for v in sys.argv[1:]: run(v)
