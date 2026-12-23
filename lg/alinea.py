# tomas de Fish -> frases cortadas, pausas recortadas, palabras alineadas (STT) -> vo/<id>.wav y largo_t.json
import json,os,re,sys,subprocess,difflib,numpy as np
sys.path.insert(0,'/home/claude/p120/tools');from tts import stt
W='/home/claude/p120/lg/';SR=44100
ID=['9805b7a362db40469a1288a5f9b8e252','b3a5514f5d31482995a3ca045630ca35','cc6710d577bd4859875d71ba58dcba3b','9b9de12c28f445c2ac500074854aacc1','15f8d62f515f4abe9767f0839db6662e','4e64fc46684d4e3cb404e2c74630d05e','b31b823bdca349e29bff7cb8976fc1b2','75ee6b4d8b1a4afdbb0fbf186f92e034','613edc1cf0f340a692a2daf2c138c0a5','bda3fe7ec49b4cd18971196e29f28de7','e1a0854294d047daa026b5a8ca261894','c7cd160af74146bea49c5402e3e7eadb','4f800cd198764d38b2bc9be0192d39e1']
MS=json.load(open(W+'largo.json'))['msgs'];chs=[];[chs.append(m['ch']) for m in MS if m['ch'] not in chs]
TOM=[[c] for c in chs[:12]]+[chs[12:]];nz=lambda s:re.sub(r'[^a-z0-9]','',s.lower());out=[];avisos=[]
for k,(tid,cc) in enumerate(zip(ID,TOM)):
    f=f'{W}takes/{k:02d}.mp3'
    if not os.path.exists(f): subprocess.run(['curl','-sSf','-o',f,f'https://platform.r2.fish.audio/tasks/2026-12-23/{tid}.mp3'],check=True)
    j=f'{W}takes/{k:02d}.json'
    if not os.path.exists(j): json.dump(stt(f),open(j,'w'))
    ws=[(nz(w['word']),w['start'],w['end']) for w in json.load(open(j))['words'] if nz(w['word'])]
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af','highpass=f=70','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
    h=441;e=np.array([np.sqrt(np.mean(a[i:i+h]**2)+1e-12) for i in range(0,len(a)-h,h)]);q=20*np.log10(e/np.percentile(e,95))<-36
    ms=[m for m in MS if m['ch'] in cc];g=[(i,n,nz(w)) for i,m in enumerate(ms) for n,w in enumerate(re.split(r'[ ]',m['texto']))]
    # alineación por caracteres: a cada palabra del guion, el tiempo del carácter que le toca
    A=''.join(x[2] for x in g);B=''.join(w[0] for w in ws);tb=[s+(t-s)*c/len(w) for w,s,t in ws for c in range(len(w))]
    pa=np.full(len(A),np.nan)
    for x,y,n in difflib.SequenceMatcher(None,A,B,autojunk=False).get_matching_blocks():
        for z in range(n): pa[x+z]=tb[y+z]
    ok=~np.isnan(pa);pa=np.interp(np.arange(len(A)),np.nonzero(ok)[0],pa[ok]);pa=np.maximum.accumulate(pa);pos=0;T=[[] for _ in ms]
    for i,n,w in g: T[i].append(float(pa[min(pos,len(A)-1)]));pos+=len(w)
    cuts=[0]
    for i in range(len(ms)-1):
        lo=int(max(T[i][-1]+.1,cuts[-1]/100+.2)*100);hi=int((T[i+1][0]+.25)*100);best=(0,None);z=lo
        while z<min(hi,len(q)):
            if q[z]:
                y=z
                while y<len(q) and q[y]: y+=1
                if y-z>best[0]: best=(y-z,(y+z)//2)
                z=y
            else: z+=1
        if best[0]<18: avisos.append((ms[i]['id'],best[0]*10))
        cuts.append(best[1] or int(T[i+1][0]*100))
    cuts.append(len(q))
    for i,m in enumerate(ms):
        c0,c1=cuts[i],cuts[i+1];x=a[c0*h:c1*h];qq=q[c0:c1];on=np.nonzero(~qq)[0];k0,k1=max(0,on[0]-3),min(len(qq),on[-1]+6);keep=np.zeros(len(qq),bool);keep[k0:k1]=True;z=k0
        while z<k1:
            if qq[z]:
                y=z
                while y<k1 and qq[y]: y+=1
                if y-z>30: keep[z+12:y-10]=False
                z=y
            else: z+=1
        cum=np.concatenate(([0],np.cumsum(keep)));y=np.concatenate([x[z*h:(z+1)*h] for z in range(len(qq)) if keep[z]])
        o=f"{W}vo/{m['id']}.wav";TP=1.03
        subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={TP},loudnorm=I=-16:TP=-1.5,aresample={SR}','-ar',str(SR),'-ac','1',o],input=y.astype(np.float32).tobytes(),check=True)
        d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',o],capture_output=True,text=True).stdout)
        t=[round(float(cum[int(min(len(qq),max(0,round(v*100-c0))))]/100/TP),2) for v in T[i]];t[0]=0. if t[0]<.2 else t[0]
        out.append(dict(m,d=round(d,3),w=t))
t=0
for m in out: t+=m['antes'];m['t0']=round(t,3);t+=m['d']+.05
json.dump({'msgs':out,'fin':round(t+.45,3)},open(W+'largo_t.json','w'),ensure_ascii=False);print('total',round(t,1),'s; avisos',avisos)
c=None
for m in out:
    if m['ch']!=c: c=m['ch'];print(c,m['t0'])
