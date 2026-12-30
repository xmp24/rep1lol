"""mix.py CAP : musica + efectos → m{n}.wav y e{n}.wav (solo efectos)"""
import sys,subprocess,numpy as np,os,json,re
import soundfile as sf
from scipy.signal import butter,sosfilt
import caps
SR=48000; n=int(sys.argv[1]); E=caps.hace(n).fin(); N=round(E.dur*SR); OUT='/dev/shm/n11/'
D='/mnt/user-data/outputs/61_nobody_picked/v4/audio/sfx/'; Q='/home/claude/claude-render/elmapahincha/public/sfx/'; ML='/mnt/user-data/outputs/music_lib/'
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
R=np.random.default_rng(3); t_=lambda d:np.arange(int(d*SR))/SR; bp=lambda x,a,b:sosfilt(butter(2,[a,b],'bp',fs=SR,output='sos'),x); lp=lambda x,a:sosfilt(butter(2,a,fs=SR,output='sos'),x)
def sw(d,a,b,k=1): t=t_(d); f=a*(b/a)**((t/d)**k); return np.sin(2*np.pi*np.cumsum(f)/SR)
def env(x,a,r): m=len(x); e=np.minimum(1,np.arange(m)/max(1,a*SR))*np.exp(-np.arange(m)/(r*SR)); return x*e
def sint(k):
    if k=='rayo':
        d=1.25; t=t_(d); x=sum(sw(d,f,f*4,1.6)*a for f,a in((220,.5),(331,.35),(442,.3),(663,.2)))*(.6+.4*np.sin(2*np.pi*11*t)); x+=bp(R.normal(size=len(t)),2500,9000)*.35*(t/d); return x*np.minimum(1,t/.06)*np.minimum(1,(d-t)/.35)*.5
    if k=='alarma':
        d=4.2; t=t_(d); f=np.where((t*2.2)%1<.5,520,410); x=np.tanh(2*np.sin(2*np.pi*np.cumsum(f)/SR)); return lp(x,1800)*np.minimum(1,t/.05)*np.clip((d-t)/2.2,0,1)*.4
    if k=='caida': d=.75; return sw(d,1500,330)*np.minimum(1,t_(d)/.03)*np.minimum(1,(d-t_(d))/.08)*.35
    if k=='campanita': t=t_(1.6); return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*r) for f,a,r in((1240,.5,3.5),(2510,.35,5),(3390,.22,7),(4980,.12,10)))*np.minimum(1,t/.002)
    if k=='apagon': d=.7; return (np.tanh(3*sw(d,320,38,.7))*np.exp(-t_(d)*3)*.6+env(lp(R.normal(size=int(d*SR)),900),.001,.05))
    if k=='encendido': d=.5; return sw(d,60,240,.6)*np.exp(-t_(d)*4)*.6+env(bp(R.normal(size=int(d*SR)),1500,7000),.001,.03)*.7
    if k=='grave': d=1.8; return np.tanh(1.8*sw(d,86,30,.5))*np.exp(-t_(d)*1.9)*.95
    if k=='pum': d=.9; return np.tanh(2*sw(d,150,40,.35))*np.exp(-t_(d)*5)+env(bp(R.normal(size=int(d*SR)),200,2500),.001,.05)*.8
    if k=='dun': d=1.7; t=t_(d); return sum(np.tanh(1.6*np.sin(2*np.pi*f*t))*a for f,a in((73.4,.5),(110,.3),(155.6,.25),(220,.12)))*np.exp(-t*2.1)*np.minimum(1,t/.004)+env(lp(R.normal(size=len(t)),500),.001,.06)
    if k=='explota': d=1.6; x=R.normal(size=int(d*SR)); return np.tanh(3*(env(lp(x,900),.002,.32)+env(x,.001,.03)*.4))+sw(d,95,28,.4)*np.exp(-t_(d)*3)*.8
    if k=='brillo': t=t_(1.1); y=np.zeros(len(t)); [y.__iadd__(np.where(t>i*.055,np.sin(2*np.pi*f*(t-i*.055))*np.exp(-np.maximum(0,t-i*.055)*6),0)*.25) for i,f in enumerate((1568,1976,2349,3136,3951))]; return y
    if k=='glitch': d=.45; t=t_(d); x=np.sign(np.sin(2*np.pi*(180+900*((t*31).astype(int)*7919%13)/13)*t)); return x*((t*46).astype(int)%3>0)*np.exp(-t*3)*.28
    if k=='gravedad': d=1.4; t=t_(d); return (sw(d,70,420,1.2)*.5+sw(d,105,640,1.2)*.3)*np.sin(np.pi*t/d)*(.7+.3*np.sin(2*np.pi*7*t))
    if k=='silbido': d=.42; x=bp(R.normal(size=int(d*SR)),500,3800); return x*np.sin(np.pi*t_(d)/d)**2*1.1
    if k=='patada': return np.tanh(2.6*(sw(.28,240,62,.4)*np.exp(-t_(.28)*14)+env(bp(R.normal(size=int(.28*SR)),900,4200),.001,.012)))
    if k=='bonk': d=.35; t=t_(d); return (np.sin(2*np.pi*410*t*(1-.25*t))+.5*np.sin(2*np.pi*655*t))*np.exp(-t*16)*.8+sw(d,170,60)*np.exp(-t*13)*.6
    if k=='boing': d=.45; t=t_(d); return np.sin(2*np.pi*(190*t+130*t*t+7*np.sin(2*np.pi*13*t)/6))*np.exp(-t*6)*.45
    if k=='pop': d=.11; return sw(d,380,1050)*np.exp(-t_(d)*26)*.7
    if k=='burb': d=.07; return sw(d,620,1200)*np.exp(-t_(d)*42)*.32
    if k=='tic': d=.06; return env(bp(R.normal(size=int(d*SR)),1800,6500),.0005,.008)*1.4
    if k=='click': d=.22; return env(bp(R.normal(size=int(d*SR)),1200,7000),.0004,.007)*1.6+sw(d,190,70)*np.exp(-t_(d)*20)*.8
    if k=='pitido': y=np.zeros(int(.55*SR)); t=t_(.12); [y.__setitem__(slice(int(a*SR),int(a*SR)+len(t)),np.sin(2*np.pi*980*t)*np.minimum(1,np.minimum(t,.12-t)/.006)*.4) for a in(0,.2,.4)]; return y
    if k=='tictac': t=t_(.05); return np.sin(2*np.pi*1900*t)*np.exp(-t*110)*.5
    if k=='latido': y=np.zeros(int(.75*SR)); x=sw(.22,92,42)*np.exp(-t_(.22)*13); y[:len(x)]+=x; y[int(.24*SR):int(.24*SR)+len(x)]+=x*.75; return y*1.3
    if k=='golpeteo': d=.35; return np.tanh(2*(sw(d,150,58,.4)*np.exp(-t_(d)*15)+env(bp(R.normal(size=int(d*SR)),300,1800),.001,.02)))*.9
    if k=='cruje': d=1.1; t=t_(d); return lp(np.sign(np.sin(2*np.pi*np.cumsum(58+26*np.sin(2*np.pi*1.3*t)+9*np.sin(2*np.pi*9*t))/SR)),1500)*np.sin(np.pi*t/d)*.33
    if k=='motor': d=2.6; t=t_(d); return (lp(np.sign(np.sin(2*np.pi*46*t)),420)+lp(R.normal(size=len(t)),260)*1.2)*np.sin(np.pi*t/d)*.5
    if k=='clang': d=1.6; t=t_(d); return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*r) for f,a,r in((233,.4,3),(417,.4,4),(823,.35,5),(1377,.25,7),(2210,.2,10)))+env(R.normal(size=len(t)),.0005,.006)
    if k=='mordisco': d=.2; return sum(np.pad(env(bp(R.normal(size=int(.06*SR)),900,5200),.001,.012),(int(o*SR),int(d*SR)-int(.06*SR)-int(o*SR))) for o in(0,.05,.1))*1.3
    if k=='cristal': d=1.2; t=t_(d); y=env(bp(R.normal(size=len(t)),2500,11000),.0005,.06)*1.2; [y.__iadd__(np.where(t>o,np.sin(2*np.pi*f*(t-o))*np.exp(-np.maximum(0,t-o)*18),0)*.22) for o,f in zip(R.uniform(0,.5,16),R.uniform(2600,7600,16))]; return y
    if k=='fallo': d=.5; t=t_(d); return lp(np.sign(np.sin(2*np.pi*np.where(t<.2,196,147)*t)),1500)*np.minimum(1,(d-t)/.1)*.35
    if k=='coro': d=2.; t=t_(d); return sum(np.sin(2*np.pi*f*t+2*np.sin(2*np.pi*5*t)*.1) for f in(523,659,784,1046))*np.sin(np.pi*t/d)*.13
FI=dict(boom=D+'impact_big.flac',raya=D+'record_scratch.flac',rebobina=D+'rewind.flac',publico=D+'crowd_cheer.flac')
_c={}
def efe(k):
    if k not in _c:
        if k in FI: x=load(FI[k])
        else: x=sint(k); x=np.repeat(np.asarray(x,np.float32)[:,None],2,1)
        x=x/(np.abs(x).max()+1e-6)*.5; f=int(.012*SR); x[-f:]*=np.linspace(1,0,f)[:,None]; _c[k]=x
    return _c[k]
e=np.zeros((N+SR*4,2),np.float32)
def pon(t,k,g=0,pan=0,mx=None):
    x=efe(k); x=x if mx is None else x[:int(mx*SR)]; i=int(max(0,t)*SR)
    if i>=N: return
    m=min(len(x),len(e)-i); e[i:i+m]+=x[:m]*10**(g/20)*np.array((1-max(0,pan)*.5,1+min(0,pan)*.5),np.float32)
G=dict(boom=-2,publico=-11,alarma=-4,burb=-8,tictac=-8,campanita=-3,pop=-2,dun=-1,grave=-1,rebobina=-6,raya=-6)
for t,k,g in E.S: pon(t,k,g+G.get(k,-3),mx=2.6 if k=='publico' else None)
for b in E.B: pon(b[0],'burb',-2 if b[4]=='n' else 1)
for c,L in E.M.items():
    for m in L:
        t,q=m[0],m[1]
        if t<=0: continue
        if q in('ve','salta'):
            nn=max(1,round(m[4]/.34)) if q=='ve' else m[2]; [pon(t+i*(m[4]/nn if q=='ve' else .34)+.0,'burb',-9,mx=.1) for i in range(min(nn,6))]
for a,b,v,ve in E.T:
    k=0
    while a+k<b: pon(a+k,'tictac',-4+min(6,max(0,(10-(v-k*ve))*.8))); k+=1
e=e[:N]; e*=.9
m=np.zeros((N,2),np.float32); M=E.mus; USO=[]
for i,(t,nm,so,g) in enumerate(M):
    if not nm: continue
    f=next(p for p in(ML+'freepd/'+nm+'.mp3',ML+'kevin_macleod/'+nm+'.mp3') if os.path.exists(p)); tg=subprocess.run(['ffprobe','-v','error','-show_entries','format_tags=artist,composer','-of','default=nw=1',f],capture_output=True,text=True).stdout; assert 'Krux' not in tg and tg.strip() and 'Plans' not in nm,(nm,tg); USO.append((nm,re.sub(r'.*?=','',tg.strip().split('\n')[0]))) 
    b=M[i+1][0] if i+1<len(M) else E.dur; x=load(f); a=int(max(0,so-.4)*SR); y=np.abs(x[a:a+int(1.2*SR)]).mean(1); h=480; en=np.sqrt((y[:len(y)//h*h].reshape(-1,h)**2).mean(1)); dd=np.maximum(0,en[2:]-en[:-2]); p=a+int(np.argmax(dd))*h if len(dd) else a
    k=int((b-t)*SR); z=x[p:p+k]; 
    if len(z)<k: z=np.vstack([z,x[:k-len(z)]])
    r=np.sqrt((z**2).mean())+1e-6; z=z*(10**(-27/20)/r)*10**(g*1.2/20); fa,fb=int(.006*SR),int(.07*SR); z[:fa]*=np.linspace(0,1,fa)[:,None]; z[-fb:]*=np.linspace(1,0,fb)[:,None]; j=int(t*SR); q=min(len(z),N-j); m[j:j+q]+=z[:q]
ev=np.sqrt(np.convolve((e**2).mean(1),np.ones(4800)/4800,'same')); m*=(1-.35*np.clip(ev/.10,0,1))[:,None]
def fin(x,f):
    sf.write(f+'_.wav',x,SR,subtype='FLOAT'); o=subprocess.run(['ffmpeg','-hide_banner','-i',f+'_.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1]); g=-15-I; subprocess.run(['ffmpeg','-v','error','-y','-i',f+'_.wav','-af',f'volume={g}dB,alimiter=limit=0.70:level=0:attack=3:release=70','-ar','48000',f+'.wav']); os.remove(f+'_.wav'); return round(I,1)
print(n,'LUFS antes',fin(e+m,OUT+f'm{n}'),fin(e.copy(),OUT+f'e{n}'),USO); json.dump(USO,open(f'uso{n}.json','w'))
