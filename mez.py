import numpy as np,soundfile as sf,subprocess,json
from scipy.signal import butter,sosfilt,resample_poly
import e_min1 as E
sr=48000; N=int(60*sr); rg=np.random.default_rng(3); vo=np.zeros(N); fx=np.zeros((N,2))
for k,c,t,d in E.L:
    x,_=sf.read(f'vo/{k}.wav'); ev=np.sqrt(np.convolve(x**2,np.ones(9600)/9600,'same'))+1e-3; x=x*np.clip((np.percentile(ev,85)/ev),1,4)**.45; act=x[abs(x)>.02]; g=.105/np.sqrt((act**2).mean()); g*=dict(RU=1.05,TV=.95).get(c,1); g*= .85 if k in('a6',) else 1; i=int(t*sr); vo[i:i+len(x)]+=x*g
def T(d): return np.arange(int(d*sr))/sr
def fil(x,a,b,o=2): return sosfilt(butter(o,[a,b],'band',fs=sr,output='sos'),x)
def pon(t,x,g=1.,p=0.):
    i=int(t*sr); n=min(len(x),N-i); 
    if n>0: fx[i:i+n,0]+=x[:n]*g*min(1,1-p); fx[i:i+n,1]+=x[:n]*g*min(1,1+p)
def golpe(d=.5,f=95,f2=42): t=T(d); return np.sin(2*np.pi*(f2*t+(f-f2)*.05*(1-np.exp(-t/.05))))*np.exp(-t*9)+.25*fil(rg.normal(size=len(t)),200,1800)*np.exp(-t*38)
def pop(f=420): t=T(.09); return np.sin(2*np.pi*(f*t+f*2.2*t*t*4))*np.exp(-t*42)*np.minimum(1,t*600)
def fsh(d,a=400,b=3200,sube=True): t=T(d); u=t/d; x=fil(rg.normal(size=len(t)),a,b); return x*np.sin(np.pi*u)**(1.6 if sube else .8)*(u if sube else 1)
def bong(f=880,d=.9): t=T(d); return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r,a,k in((1,.6,5),(2.01,.25,8),(3.9,.12,14)))
def rueda(d): t=T(d); return fil(rg.normal(size=len(t)),45,190)*(.6+.4*np.sin(2*np.pi*3.2*t))*np.sin(np.pi*np.minimum(1,t/d*1.02))**.6*2.2
def muelle(d=.6): t=T(d); return np.sin(2*np.pi*(190*t+26*np.sin(2*np.pi*11*t)*np.exp(-t*3)))*np.exp(-t*7)
pon(.42,golpe(.5),.42); 
for t,p in((.0,-.5),(.55,.5),(1.15,-.1)): pon(max(0,t),fil(rg.normal(size=int(.9*sr)),90,900)*np.exp(-T(.9)*6),.34,p); pon(t+.15,fil(rg.normal(size=int(.9*sr)),3000,9000)*np.exp(-T(.9)*4)*(rg.random(int(.9*sr))>.985)*6,.30,p)
# grillo en el silencio
t=T(.34); gr=np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*31*t)>0)*np.sin(np.pi*t/.34)
for a in(3.2,3.72,5.32): pon(a,gr,.05,.35)
pon(9.3,rueda(1.4),.30,.4); pon(10.55,golpe(.45,70,36),.40,.3); pon(11.4,pop(520),.20,-.2); pon(13.3,pop(300),.14)
for i in range(1,12): pon(20.05+.10*i,pop(300+38*i),.20,-.6+.11*i)
pon(21.95,bong(740),.22); pon(22.75,fsh(.3),.10); pon(29.62,fsh(.35,600,4200),.16); pon(29.75,pop(240),.2)
pon(32.35,fsh(.4,500,2600),.12,.3); pon(32.9,pop(760),.24,.3)
for a in(36.2,36.75,37.3): pon(a,pop(820),.13,.2)
pon(39.75,rueda(1.7),.26); pon(39.85,golpe(.4),.26,-.3); pon(40.75,golpe(.5,80,38),.36,-.3); pon(41.4,bong(520,.6),.13)
pon(42.3,fsh(.7),.13,.3); pon(43.05,golpe(.4),.30,.3); pon(43.08,muelle(),.10,.3); pon(45.62,fsh(.5,900,3600),.10); pon(46.05,bong(990),.20)
pon(46.35,rueda(1.1),.30,-.5); pon(48.35,fsh(.9,150,1200),.24,-.3); pon(E.LANZ,golpe(.8,85,30),.62,-.2); pon(E.LANZ+.02,muelle(.9),.18,.2); pon(E.LANZ+.05,fsh(1.2,500,5000,False),.18,.3)
pon(51.4,bong(1760,.8),.13); 
for a in np.arange(52.3,53.05,.13): pon(a,fil(rg.normal(size=int(.09*sr)),1800,6000)*np.hanning(int(.09*sr)),.10,.3)
pon(53.05,bong(660),.24)
t=T(1.15); pon(57.3,np.sin(2*np.pi*(1500*t-430*t*t))*np.minimum(1,t*2)*.5,.12); pon(58.5,golpe(.9,90,28),.66,.1); pon(58.52,fil(rg.normal(size=int(.6*sr)),300,2500)*np.exp(-T(.6)*8),.22,.1)
# murmullo del público cuando sale volando
t=T(2.0); mur=fil(rg.normal(size=len(t)),350,1500)*np.sin(np.pi*t/2.0)**.7*(.7+.3*np.sin(2*np.pi*5*t)); pon(E.LANZ+.15,mur,.10)
raw=subprocess.run(['ffmpeg','-v','error','-i','/mnt/user-data/outputs/music_lib/freepd/Managing Mischief.mp3','-t','62','-ar',str(sr),'-ac','2','-f','f32le','-'],capture_output=True).stdout
m=np.frombuffer(raw,np.float32).reshape(-1,2).astype(float); on=np.where(abs(m).max(1)>.02)[0][0]; m=m[on:on+N]; print('musica',len(m)/sr,'empieza',on/sr)
env=np.sqrt(np.convolve((m**2).mean(1),np.ones(sr)/sr,'same'))+1e-4; m=m/env[:,None]**.75; act=vo[abs(vo)>.01]; rv=np.sqrt((act**2).mean()); m*=rv*10**(-19/20)/np.sqrt((m**2).mean())
m[-int(.4*sr):]*=np.linspace(1,.0,int(.4*sr))[:,None]
mix=vo[:,None]*1.0+fx*.55+m[:N]; mix=np.tanh(mix*1.0/.95)*.95; sf.write('mix_raw.wav',mix.astype(np.float32),sr,subtype='FLOAT')
fr=vo; print('voz rms',20*np.log10(rv),'musica rms',20*np.log10(np.sqrt((m**2).mean())),'dif',round(20*np.log10(rv/np.sqrt((m**2).mean())),1))
