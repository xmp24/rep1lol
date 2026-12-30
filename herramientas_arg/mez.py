import numpy as np,json,subprocess,wave
from scipy.signal import butter,sosfilt,sosfiltfilt,resample_poly,fftconvolve
SR=48000;T=json.load(open('/home/claude/r1/src/arg_tl.json'));N=int(T['total']/60*SR);rg=np.random.default_rng(3)
lp=lambda x,f,o=2:sosfilt(butter(o,f,'low',fs=SR,output='sos'),x);hp=lambda x,f,o=2:sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
v=np.load('/home/claude/v/voz.npy')[:N].astype(np.float64);v=np.pad(v,(0,N-len(v)));v=hp(v,75)
# ---- musica
def rd(n):
    p=subprocess.run(['ffmpeg','-v','error','-i',f'/home/claude/mus/audio/tracks/{n}.wav','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(p,np.float32).reshape(-1,2).astype(np.float64)
ro={r[1]:r[0] for r in T['RO'][1:]};f={l.get('a'):l['t'] for l in T['L'] if 'a' in l}
sec=[(0,'drive'),(ro['cab'],'newsroom'),(ro['mis'],'spy'),(ro['fsa'],'newsroom'),(ro['ent'],'chase'),(ro['nqn'],'voyage'),(ro['sfe'],'drive'),(ro['lpa'],'spy'),(ro['cba'],'heroic'),(ro['chu'],'tension'),(ro['bue'],'chase'),(f['f1']-.3,'voyage'),(f['f3'],'heroic')]
M=np.zeros((N+SR*3,2));C={}
for j,(a,n) in enumerate(sec):
    b=sec[j+1][0] if j+1<len(sec) else N/SR;x=C.setdefault(n,rd(n));off=0 if j<2 else int(12*SR)
    L=int((b-a+.6)*SR);y=x[off:];
    while len(y)<L: k=SR//2;w=np.linspace(0,1,k)[:,None];y=np.concatenate([y[:-k],y[-k:]*(1-w)+x[:k]*w,x[k:]])
    y=y[:L].copy();e=np.sqrt((y**2).mean());y*=10**(-20/20)/e;q=int(.6*SR);y[:q]*=np.linspace(0,1,q)[:,None] if j else 1;y[-q:]*=np.linspace(1,0,q)[:,None];i=int(a*SR);M[i:i+L]+=y
M=M[:N];M=np.stack([lp(M[:,z],8500) for z in (0,1)],1)
env=np.sqrt(np.convolve(v[::48]**2,np.ones(250)/250,'same'));g=1-.55*np.clip(env/.05,0,1);g=np.convolve(g,np.hanning(300)/np.hanning(300).sum(),'same');M*=np.repeat(g,48)[:N,None] if len(g)*48>=N else np.interp(np.arange(N)/48,np.arange(len(g)),g)[:,None]
M*=10**(-12.5/20) # cama baja
# ---- efectos (limpios, sinteticos)
t=lambda d:np.arange(int(d*SR))/SR
def nz(d,f0,f1):
    n=rg.standard_normal(int(d*SR));o=np.zeros(len(n));K=16;m=len(n)
    for k in range(K):
        c=f0*(f1/f0)**((k+.5)/K);w=np.exp(-.5*((np.arange(m)/m*K-k-.5)/.7)**2);o+=sosfilt(butter(2,[c*.7,min(c*1.4,20000)],'band',fs=SR,output='sos'),n)*w
    return o/abs(o).max()
def whoosh(): d=.42;x=nz(d,500,2600);return x*np.sin(np.pi*np.arange(len(x))/len(x))**2
def pop(f):  # golpe + burbuja
    a=t(.34);x=np.sin(2*np.pi*(f*a+(f*1.4)*(1-np.exp(-a*26))/26))*np.exp(-a*13);n=nz(.22,1800,500)*np.exp(-t(.22)*18)*.35;x[:len(n)]+=n;b=np.sin(2*np.pi*62*a*(1+.6*np.exp(-a*30)))*np.exp(-a*16);return x*.5+b*.7
def bell(fs,d=1.1): a=t(d);return sum(np.sin(2*np.pi*f*a)*np.exp(-a*(3.5+k*.8))/(1+k*.35) for k,f in enumerate(fs))/2.2
def blip(f): a=t(.07);return np.sin(2*np.pi*f*a)*np.exp(-a*45)
def boing(): a=t(.28);return np.sin(2*np.pi*(330*a+22*np.sin(2*np.pi*13*a)*np.exp(-a*7)/6))*np.exp(-a*11)
S=np.zeros((N+SR*3,2))
def put(x,q,db,pan=0):
    x=np.asarray(x)/max(1e-9,abs(x).max());f=min(240,len(x)//4);x=x.copy();x[:f//4]*=np.linspace(0,1,f//4);x[-f:]*=np.linspace(1,0,f);i=int(q*SR)
    if i<0:return
    a=10**(db/20);S[i:i+len(x),0]+=x*a*(1-max(0,pan));S[i:i+len(x),1]+=x*a*(1+min(0,pan))
W=whoosh();lastw=-9
for c in T['CAM'][1:]:
    if c[0]-lastw>1.1 and (c[2]=='G' or 'C' in c): put(W,c[0]-.05,-25,rg.uniform(-.3,.3));lastw=c[0]
sc=[0,2,4,7,9,12]
for j,k in enumerate([[0,T['GBH'][0]]]+T['K']): put(pop(196*2**(sc[j%6]/12)),k[1],-15.5)
for a,b,x,n in T['TX']: put(bell([523,659,784] if n else [392,494,587,784]),a,-20)
for d in T['DU']:
    for z in range(9): put(blip(700+z*55),d[0]+.5+z*.1,-29)
for l in T['L']:
    if l['w']!='N': put(boing(),l['t']-.08,-26)
for c,q in T['ME']: put(blip(980),q,-26)
for c,q in T['OL'][::3]: put(pop(300),q,-24)
put(bell([523,659,784,1046],1.6),f['f5'],-19)
S=S[:N]
X=M+S+v[:,None]*10**(0/20)
pk=lambda x:20*np.log10(abs(x).max())
r=lambda x:20*np.log10(np.sqrt((x**2).mean()))
print('voz',r(v),'musica',r(M),'sfx',r(S),'pico',pk(X))
import os
def w(p,x): 
    q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-c:a','pcm_s24le',p],stdin=subprocess.PIPE);q.communicate(x.astype(np.float32).tobytes())
w('/home/claude/v/mix.wav',X)
