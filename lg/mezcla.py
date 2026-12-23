# mezcla.py: voz + efectos + música CC0 por capítulos -> lg/mix.flac (-14 LUFS, TP <= -1,5). Música ~15-16 dB bajo la voz con ducking de -4,5 dB
import json,sys,os,re,subprocess,numpy as np,soundfile as sf,pyloudnorm as pyln
A=os.path.dirname(os.path.abspath(__file__))+'/';SR=48000;FF=os.environ.get('FF','ffmpeg');J=json.load(open(A+'largo_t.json'));M={m['id']:m for m in J['msgs']};N=int(np.ceil(J['fin']*60)/60*SR);rng=np.random.default_rng(7)
a=lambda i:M[i]['t0'];z=lambda i:M[i]['t0']+M[i]['d'];w=lambda i,k:M[i]['t0']+M[i]['w'][k]
src=open(A+'../herramientas/audio_ev.py').read() if os.path.exists(A+'../herramientas/audio_ev.py') else open('/home/claude/p120/sp/herramientas/audio_ev.py').read()
fx=np.zeros(N+SR);ini=src.index('def pon');fin=src.index('def trocea');exec("X=lambda d:np.arange(int(d*SR))/SR\n"+src[ini:fin].replace('fx[i:j]+=s[:j-i]*v','fx[i:j]+=s[:j-i]*v') if False else "X=lambda d:np.arange(int(d*SR))/SR\n"+src[ini:fin])
def gallo(t0,v=.045):
    for f0,f1,d,q in((520,760,.13,0),(760,700,.1,.16),(640,980,.16,.28),(980,560,.5,.46)): x=X(d);f=f0+(f1-f0)*x/d;s=np.sin(2*np.pi*np.cumsum(f)/SR)+.4*np.sin(4*np.pi*np.cumsum(f)/SR);pon(s*np.minimum(1,x/.02)*np.minimum(1,(d-x)/.04),t0+q,v)
def fila(q0,q1,n,f0,df,v=.06):
    for i in range(n): pon(ficha(f0+df*i),q0+(q1-q0)*i/n,v)
def ola(t0,d,v=.05): pon(aire(d,40,14),t0,v)
# hilang
gallo(.35);pon(posa(),1.7,.6);pon(silba(.5,480,230),a('hilang2')+.1,.045);[pon(splash(),a('hilang2')+.4+k*.33,.05) for k in range(4)];pon(posa(),a('hilang3')-.4,.6);pon(aire(1.2),a('hilang4')-.2,.09);pon(retumbo(1.2),a('hilang4')+.3,.4)
for k in range(3): q=w('hilang6',6+k*2)-.15;pon(pup(260+50*k),q-.35,.2);pon(posa(),q+.1,.6)
[pon(posa(),a('hilang7')+.2+k*.28,.2) for k in range(9)];pon(retumbo(2.4),w('hilang8',6),.5);pon(sube(1.6,140,300),w('hilang8',6),.04)
# puzzle
pon(aire(1.4),a('puzzle1')+.2,.1);pon(silba(1.1,500,1150),a('puzzle1')+.3,.03);pon(retumbo(1.4),a('puzzle3'),.45)
JU=[w('puzzle4',0)+.1,w('puzzle5',0)+.1,w('puzzle7',0)+.1,w('puzzle8',3),w('puzzle10',1),w('puzzle11',1)+.1]
for k,q in enumerate(JU): pon(aire(.9),q,.08);pon(posa(),q+.85,.8);fila(q+.35,q+.95,14,560,50)
for q in(w('puzzle7',4),w('puzzle11',2)): pon(posa(),q,1.);pon(ficha(1300),q,.25);pon(campana(),q+.05,.12)
pon(campana(),a('puzzle12')-.1,.16);pon(retumbo(1.),a('puzzle12')-.1,.45)
# luas
pon(posa(),a('luas2')-.1,.8);pon(aire(.6),a('luas4'),.05);[pon(pup(260+40*k),w('luas5',i),.2) for k,i in enumerate((0,2,4))];pon(campana(),w('luas4',6)+.3,.14);pon(posa(),a('luas6')-.25,.5);pon(posa(),a('luas8')-.35,.7);pon(posa(),w('luas9',3),.6)
# pantai
pon(silba(.8,900,260),w('pantai1',7),.045);fila(w('pantai2',4),w('pantai2',4)+1.4,24,420,28);pon(silba(.7,1000,300),w('pantai3',5),.045);pon(posa(),w('pantai5',4),.5);[pon(pup(200),w('pantai5',4)+.4+k*.5,.14) for k in range(3)];pon(posa(),a('pantai7')-.3,.5);pon(posa(),w('pantai7',4),.4);pon(silba(.5,480,230),a('pantai9')+.4,.04)
# jalan
def tren(q0,q1,v=.05):
    q=q0
    while q<q1: pon(ficha(300),q,v);pon(ficha(340),q+.09,v*.8);q+=.36
pon(campana((784,988,1175)),w('jalan1',5),.13);ola(a('jalan2'),2.4);tren(a('jalan3')+.2,z('jalan5'));pon(campana(),w('jalan4',3),.13)
def pito(q,f=440): x=X(.28);pon((np.sin(2*np.pi*f*x)+.7*np.sin(2*np.pi*f*1.26*x))*np.minimum(1,x/.02)*np.minimum(1,(.28-x)/.05),q,.05)
for k in range(9): pito(a('jalan8')+1.+k*.62,380+40*(k%4))
pon(motor(5.,80),a('jalan8')+.4,.035);[pon(posa(),a('jalan10')+k*.15,.5) for k in range(3)]
# tetangga
def tel(q):
    x=X(.5);pon((np.sin(2*np.pi*1180*x)+np.sin(2*np.pi*1480*x))*(np.sin(2*np.pi*22*x)>0)*np.minimum(1,(.5-x)/.05),q,.03)
[tel(a('tetangga1')+.6+k*.7) for k in range(4)];ola(a('tetangga2'),3.);[pito(a('tetangga2')+1.2+k*2.1,150) for k in range(3)];pon(aire(1.4),w('tetangga4',8)-.1,.08);pon(silba(.6,480,230),a('tetangga5')+.3,.04);pon(aire(1.),a('tetangga6')-.1,.07);pon(aire(3.,18,8),a('tetangga7')-.2,.06);pon(posa(),a('tetangga10')-.1,.8)
# kota
[pon(pup(260+45*k),a('kota1')+.2+k*.22,.2) for k in range(5)];pon(campana(),a('kota4')-.1,.15);pon(posa(),a('kota6')+.1,.5);[pon(splash(),a('kota8')+.6+k*.4,.06) for k in range(6)];ola(a('kota8')+.6,3.,.06)
# arus
pon(aire(1.),a('arus1')+.6,.08);pon(aire(3.4,24,8),a('arus2'),.09);pon(aire(3.4,24,8),a('arus2')+3.2,.09);fila(a('arus3'),a('arus3')+.8,16,420,40);pon(posa(),w('arus5',6),.9);pon(ficha(900),w('arus5',6),.25);[pon(splash(),w('arus5',6)+k*.22,.1) for k in range(8)];pon(aire(2.6,20,6),w('arus5',6),.12)
# hujan
pon(aire(1.2),w('hujan2',6),.09);pon(sube(.8,260,520),w('hujan2',9),.03);[pon(aire(.9,6,3),w('hujan2',12)+k*.6,.05) for k in range(6)];[pon(pup(300+60*k),a('hujan3')+k*.45,.2) for k in range(4)];fila(a('hujan4')+.5,a('hujan4')+1.9,18,500,30);pon(silba(.6,480,230),a('hujan5')+.1,.045);[pon(pup(260+20*(k%7)),a('hujan7')+k*.05,.1) for k in range(22)]
# gunung
[pon(retumbo(1.3),a('gunung1')+q,.6) for q in(.6,1.,1.5)];[pon(ficha(300+4*k),a('gunung2')+.1+(z('gunung2')-a('gunung2')-.4)*k/60,.07) for k in range(60)];pon(retumbo(2.),a('gunung2')+.4,.4);[pon(llama(),w('gunung4',k),.3) for k in range(4)];[pon(retumbo(.7),w('gunung4',k),.5) for k in range(4)]
# hewan
pon(posa(),a('hewan1')-.3,.5);pon(aire(1.),a('hewan2')-.1,.07);fila(a('hewan2')+.4,a('hewan2')+2.,26,420,24);[pon(pup(230+40*k),w('hewan3',i)-.05,.22) for k,i in enumerate((0,2,5,7))];pon(aire(1.),w('hewan4',2),.09);pon(posa(),w('hewan4',2)+.9,.7)
[pon(posa(),a('hewan5')+k*.23,.35) for k in range(12)];[pon(pup(230+30*k),a('hewan6')+k*.12,.15) for k in range(7)];[pon(silba(.3,600-40*k,300),w('hewan7',5)+k*.16,.03) for k in range(7)]
# orang
[pon(pup(300+20*(k%8)),a('orang1')+.5+k*.05,.07) for k in range(20)];pon(aire(1.6),w('orang3',0),.07);fila(w('orang3',4),w('orang3',11)+.6,20,420,30);pon(campana((784,988,1175)),w('orang5',4),.12);pon(silba(.5,480,230),a('orang6')+.2,.04);[pon(pup(320+45*k),a('orang7')+.5+k*.35,.2) for k in range(5)]
# sunda
pon(aire(1.6),a('sunda1')+.2,.08);pon(aire(2.6,50,14),a('sunda2')+.2,.09);[pon(ficha(760-9*k),a('sunda2')+.4+k*.045,.05) for k in range(40)];pon(campana(),w('sunda3',7),.14);pon(aire(2.2,18,8),w('sunda5',3)-.6,.1);[pon(splash(),w('sunda5',3)+k*.3,.08) for k in range(5)]
# laut
pon(retumbo(2.),a('laut1')+.2,.5);pon(retumbo(1.4),a('laut3'),.9);pon(posa(),a('laut3'),1.);pon(aire(1.4),a('laut4')+.2,.08);fila(w('laut5',7),w('laut5',7)+.9,20,420,34);pon(silba(.9,1000,260),w('laut6',5),.05);pon(retumbo(1.4),w('laut7',1),.6);pon(posa(),w('laut8',1),.8);[pon(splash(),a('laut9')+k*.2,.08) for k in range(8)];[pito(a('laut10')+.4+k*1.5,150) for k in range(3)]
# pulang
[pon(aire(3.,18,8),a('pulang1')+k*2.8,.05) for k in range(4)];pon(campana(),w('pulang5',5),.14);pon(retumbo(1.4),a('pulang6'),.6)
for q in(w('pulang7',0),w('pulang7',3),w('pulang7',6),a('pulang8')+.2,a('pulang8')+.5): pon(aire(1.),q,.09);pon(splash(),q+.85,.16);pon(posa(),q+.9,.5)
gallo(a('pulang9')+.3);[ola(a('pulang9')+k*2.,2.4,.07) for k in range(4)];pon(posa(),a('pulang9')+.8,.5)
fx=np.tanh(fx[:N]*.85);fx=np.repeat(fx[:,None],2,1)
def lee(f):
    r=subprocess.run([FF,'-v','error','-i',f,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout;return np.frombuffer(r,np.float32).reshape(-1,2).astype(np.float64)
voz=np.zeros((N,2));act=np.zeros(N)
for m in J['msgs']:
    v=lee(f"{A}vo/{m['id']}.wav");p=int(m['t0']*SR);n=min(len(v),N-p);voz[p:p+n]+=v[:n];act[max(0,p-int(.05*SR)):p+n+int(.08*SR)]=1
met=pyln.Meter(SR);LU=met.integrated_loudness
# música por tramos con fundido cruzado
TR=[('hilang1','Lurking Sloth',3),('puzzle1','Busybody',1),('luas1','Silly Boy',1),('pantai1','Managing Mischief',2),('jalan1','Funshine',1),('tetangga1','Lurking Sloth',20),('kota1','Going Bananas',1),('arus1','Find Them',1),('hujan1','Silly Boy',40),('gunung1','Find Them',30),('hewan1','Busybody',30),('orang1','Funshine',30),('sunda1','Hopeful',1),('laut1','The Drama',1),('pulang1','Hopeful',20)]
mu=np.zeros((N,2));cf=int(.6*SR);cache={}
for k,(i,f,off) in enumerate(TR):
    s=cache.setdefault(f,lee(f'{A}mus/{f}.mp3'));p=max(0,int((a(i)-.35)*SR));q=N if k==len(TR)-1 else int((a(TR[k+1][0])-.35)*SR)+cf;o=int(off*SR)%max(1,len(s)-SR);y=s[o:]
    while len(y)<q-p: y=np.concatenate([y,s])
    y=y[:q-p].copy();l=LU(y);y*=10**((-24-l)/20);r=np.linspace(0,1,cf)[:,None]
    if k: y[:cf]*=np.sqrt(r)
    if k<len(TR)-1: y[-cf:]*=np.sqrt(r[::-1])
    mu[p:q]+=y[:N-p]
mu[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None]
k=int(.14*SR);c=np.cumsum(np.pad(act,(k,k),mode='edge'));s=((c[2*k:]-c[:-2*k])/(2*k))[:N];s=np.pad(s,(0,N-len(s)),mode='edge');mu*=(10**((-4.5*s)/20))[:,None]
lv=LU(voz);fx*=10**((lv-13.5-LU(fx))/20);pk=np.abs(fx).max();fx*=min(1,.28/pk);bajo=mu[act>0];mu*=10**((lv-15.5-LU(bajo))/20)
mix=voz+fx+mu;mix*=10**((-14-LU(mix))/20);sf.write(A+'pre.wav',mix.astype(np.float32),SR,subtype='FLOAT')
def lim(g): subprocess.run([FF,'-v','error','-y','-i',A+'pre.wav','-af',f'volume={g}dB,aresample=192000,alimiter=limit=0.76:attack=3:release=60:level=false,aresample=48000','-c:a','flac','-sample_fmt','s32',A+'mix.flac'],check=True)
def mide():
    r=subprocess.run([FF,'-hide_banner','-i',A+'mix.flac','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1])
lim(0);I,T=mide()
if abs(I+14)>.15: lim(-14-I);I,T=mide()
os.remove(A+'pre.wav');g=10**((-14-LU(voz+fx+mu))/20);print(json.dumps(dict(I=I,TP=T,voz=round(LU(voz*g),1),musica_bajo_voz=round(LU((mu*g)[act>0]),1),fx=round(LU(fx*g),1),dur=round(N/SR,2))))
