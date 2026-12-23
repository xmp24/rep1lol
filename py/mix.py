# mix.py V -> V/mix.flac (voz + musica agachada + efectos limpios), -14 LUFS, TP<=-1.5
import json,sys,subprocess,os,numpy as np,soundfile as sf
from scipy.ndimage import uniform_filter1d,maximum_filter1d
V=sys.argv[1];SR=48000;T=json.load(open(V+'/tl.json'));A={l['id']:l for l in T['L']};N=int(round(T['total']*SR))
sys.path.insert(0,'/home/claude/mk');import musica
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
db=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9);norm=lambda x,t:(x*10**((t-db(x))/20)).astype(np.float32)
vo=sf.read(V+'/voz.wav',dtype='float32')[0][:N];vo=np.pad(vo,(0,N-len(vo)));m=np.zeros((N,2),np.float32)
# voz a -18 rms de tramo hablado (ya a -20): limpieza leve de graves
from scipy.signal import butter,sosfilt
vo=sosfilt(butter(2,75,'hp',fs=SR,output='sos'),vo).astype(np.float32)
MU=json.load(open(V+'/mus.json'));t0=[0 if i==0 else A[x[0]]['a']+x[1] for i,x in enumerate(MU)]+[T['total']];cr=[]
for (k,d,n,so,g),a,b in zip(MU,t0,t0[1:]):
    s=load(musica.ruta(n));cr.append(n);e=np.sqrt(uniform_filter1d((s**2).mean(1),4*SR)+1e-9);s*=np.clip(10**(-24/20)/e,.32,3.)[:,None].astype(np.float32);s=s[int(so*SR):]
    nn=int((b-a+.5)*SR);y=np.zeros((nn,2),np.float32);p=0;X=int(.6*SR)
    while p<nn:
        q=min(nn-p,len(s));z=s[:q].copy()
        if p: z[:min(X,q)]*=np.linspace(0,1,min(X,q))[:,None]
        if q==len(s): z[-X:]*=np.linspace(1,0,X)[:,None]
        y[p:p+q]+=z;p+=q-(X if q==len(s) else 0)
    f=int(.5*SR)
    if a>0: y[:f]*=np.linspace(0,1,f)[:,None]
    y[-f:]*=np.linspace(1,0,f)[:,None];i=int(a*SR);q=min(nn,N-i);m[i:i+q]+=y[:q]*10**(g/20)
vv=maximum_filter1d((np.sqrt(uniform_filter1d(vo**2,int(.03*SR))+1e-12)>.012).astype(np.float32),int(.5*SR));vv=uniform_filter1d(vv,int(.3*SR));base=-33.5
m=norm(m,base+1.5);m*=(10**((3.2-5.2*vv)/20))[:,None]
f=int(.35*SR);m[-f:]*=np.linspace(1,0,f)[:,None]
fx=np.zeros((N,2),np.float32);D='/mnt/user-data/outputs/61_nobody_picked/v4/audio/sfx/';C={};MAP=dict(heartbeat='heartbeat_loop',rumble='sub_drop')
rng=np.random.default_rng(1);tt=lambda d:np.arange(int(d*SR))/SR
def tono(fr,d,k): t=tt(d);return np.sin(2*np.pi*fr*t)*np.exp(-k*t)*np.minimum(1,t/.004)
def sint(n):
    if n=='motor': t=tt(3);x=sum(np.sin(2*np.pi*f_*t+np.sin(2*np.pi*3*t)*.4)/i for i,f_ in enumerate([46,92,138,184],1))+uniform_filter1d(rng.standard_normal(len(t)),60)*.8;return x*np.sin(np.pi*t/3)**.5
    if n=='claxon': t=tt(.55);return (np.sign(np.sin(2*np.pi*311*t))*.4+np.sin(2*np.pi*311*t)+np.sin(2*np.pi*392*t))*np.minimum(1,t/.01)*np.minimum(1,(.55-t)/.05)
    if n=='gota': t=tt(.16);return np.sin(2*np.pi*(700+900*t/.16)*t)*np.exp(-18*t)
    if n=='viento': t=tt(2.6);x=rng.standard_normal(len(t));x=uniform_filter1d(x,30)-uniform_filter1d(x,400);return x*np.sin(np.pi*t/2.6)**1.5
    if n=='trueno': t=tt(2.2);x=uniform_filter1d(rng.standard_normal(len(t)),110);return x*np.exp(-2*t)*np.minimum(1,t/.02)
    if n=='chispa': t=tt(.35);x=rng.standard_normal(len(t));return (x-uniform_filter1d(x,6))*(np.sin(2*np.pi*47*t)>.2)*np.exp(-7*t)
    if n=='apaga': t=tt(.7);return np.sin(2*np.pi*(260*np.exp(-3.2*t))*t)*np.exp(-3*t)*np.minimum(1,t/.01)+.25*np.sin(2*np.pi*60*t)*np.exp(-5*t)
    if n=='enciende': return np.concatenate([tono(523,.09,14),tono(784,.4,7)])
    if n=='tic': return tono(1500,.05,60)
    if n=='campana': return tono(880,.9,4)+.5*tono(1760,.9,6)
    raise SystemExit('efecto? '+n)
for t,n,g,p in json.load(open(V+'/sfx.json')):
    if n not in C:
        f_=D+MAP.get(n,n)+'.flac';x=load(f_) if os.path.exists(f_) else np.repeat(sint(n)[:,None],2,1).astype(np.float32)
        if n in('heartbeat','rope_strain','riser','crowd_cheer','mud_squelch','whoosh_passby'): x=x[:int(dict(heartbeat=.9,rope_strain=1.4,riser=2.6,crowd_cheer=3,mud_squelch=.8,whoosh_passby=2).get(n,3)*SR)];k=int(.12*SR);x[-k:]*=np.linspace(1,0,k)[:,None]
        pk=np.sort(np.abs(x).ravel())[-max(1,len(x)//2000)];C[n]=(x/pk*.5).astype(np.float32)
    x=C[n];i=int(t*SR)
    if i>=N: continue
    q=min(len(x),N-i);fx[i:i+q]+=x[:q]*10**(g/20)
fx*=(10**((-3*vv)/20))[:,None]
y=m+fx+vo[:,None]*10**(2/20);sf.write(V+'/_p.wav',y,SR,subtype='FLOAT')
r=subprocess.run(['ffmpeg','-hide_banner','-i',V+'/_p.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;I=float([q for q in r.splitlines() if q.strip().startswith('I:')][-1].split()[1])
g=-14-I
for _ in range(3):
    subprocess.run(['ffmpeg','-v','error','-y','-i',V+'/_p.wav','-af',f'volume={g}dB,aresample=192000,alimiter=limit=0.8:level=0:attack=4:release=60,aresample=48000','-c:a','flac','-sample_fmt','s32',V+'/mix.flac'])
    r=subprocess.run(['ffmpeg','-hide_banner','-i',V+'/mix.flac','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;I2=float([q for q in r.splitlines() if q.strip().startswith('I:')][-1].split()[1]);tp=[q for q in r.splitlines() if 'Peak:' in q][-1].split()[1]
    if abs(I2+14)<.25: break
    g+=-14-I2
os.remove(V+'/_p.wav');hab=vv>.9;print('LUFS',I2,'TP',tp,'| musica bajo voz',round(db(vo[hab]*1.26)-db(m[hab]),1),'dB | fx pico',round(float(np.abs(fx).max()),2),'| pistas',sorted(set(cr)))
