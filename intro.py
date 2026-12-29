"""voces, tiempos y lista de la intro nueva → tl_i.json"""
import json,subprocess,numpy as np,soundfile as sf
def aud(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'voz/i/{f}.mp3','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
AU={f:aud(f) for f in('us','gb')}; D=json.load(open('voz/dur.json')); ENV=json.load(open('env.json'))
def corta(i,f,S,H,tempo=1.,fin=None):
    T=[]
    for n,(p,q) in enumerate(S):
        y=AU[f][int(max(0,p-.03)*48000):int((q+.05)*48000)].copy(); y[:200]*=np.linspace(0,1,200); y[-480:]*=np.linspace(1,0,480)
        if n: T.append(np.zeros(int(H[n-1]*48000)))
        T.append(y)
    y=np.concatenate(T)
    if tempo!=1: y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af',f'atempo={tempo}','-f','f32le','-'],input=y.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32).astype(float)
    if fin: y=y[:int(fin*48000)]; y[-900:]*=np.linspace(1,0,900)
    ac=y[np.abs(y)>max(.004,.08*np.abs(y).max())]; y=y*(.115/np.sqrt((ac**2).mean())); y=np.where(np.abs(y)>.62,np.sign(y)*(.62+.25*np.tanh((np.abs(y)-.62)/.25)),y); sf.write(f'voz/f/{i}.wav',y.astype(np.float32),48000); d=len(y)/48000; D[i]=round(d,3); E=[]
    for j in range(int(d*30)+1):
        w=y[j*1600:(j+1)*1600+400]; e=np.sqrt((w**2).mean()) if len(w) else 0; F=np.abs(np.fft.rfft(w*np.hanning(len(w)))) if len(w)>400 else np.zeros(9); fr=np.fft.rfftfreq(len(w),1/48000) if len(w)>400 else np.arange(9); c=(F*fr).sum()/(F.sum()+1e-9); E.append([min(1,(e/.16)**.8),float(np.clip((900-c)/700,0,1))])
    E=np.array(E); 
    for h in(0,1): E[:,h]=np.convolve(np.pad(E[:,h],1,'edge'),[.22,.56,.22],'valid')
    ENV[i]=[[round(float(p),2),round(float(q),2)] for p,q in E]
corta('900','us',[(.03,1.92)],[],1.,1.52)
corta('901','gb',[(5.08,5.70),(6.0,7.03),(7.33,7.9),(8.04,9.18)],[.06,.10,.02],1.06)
W=[(10.04,10.83),(11.23,12.07),(12.41,13.4),(13.72,14.49),(14.75,15.6),(16.01,17.17)]
for n,s in enumerate(W): corta(f'91{n}','gb',[s],[])
corta('902','us',[(10.45,13.38)],[])
json.dump(D,open('voz/dur.json','w')); json.dump(ENV,open('env.json','w'))
CL=[('02',1802,38,'SIZE'),('04',3945,38,'SPEED'),('13',16477,39,'STORMS'),('16',20430,38,'GOLD'),('19',24625,39,'THE MOON'),('21',27550,48,'BANANAS?!')]; B0=248; b=B0; BU=[]
for k,f,n,w in CL: BU.append([k,f,n,w,b]); b+=n
B1=b; assert B1==488; T1=721
L=lambda t,i,c,e,x:[round(t,3),D[i],c,e,i,x]
V=[L(0,'900','US','euforia',"I'm the BEST country in the WOR—"),L(2.38,'004','RU','meh','Says who?'),L(3.33,'005','US','euforia','Says my MUG!'),L(4.60,'901','GB','listo','Prove it. Twelve tests. Lose... and we keep the mug!')]+[L(BU[n][4]/30+.03,f'91{n}','XX','feliz',w) for n,w in enumerate(('Size!','Speed!','Storms!','Gold!','The MOON!','And bananas.'))]+[L(16.33,'902','US','orgullo','Easy! If I win, you ALL say it with me!'),L(19.42,'014','TV','euforia','I can keep score! I brought my own chalk!'),L(21.66,'015','US','duda','Who is that?'),L(22.66,'017','RU','meh','Get on the scale.')]
M=[[0,'pos','US',0.,1.5],[0,'pos','GB',-5.7,-.5],[0,'pos','CN',3.3,-.2],[0,'pos','FI',4.9,.3],[0,'pos','ES',-5.6,1.5],[0,'pos','TZ'],[1.5,'cara','US','susto'],[1.08,'cae','RU',0.,1.5,.42],[3.3,'vuela','US',-1.,-1.5,0.,.5,'pan'],[4.25,'ve','GB',-3.4,-.4,.45,'salta'],[16.2,'pos','US',0.,-1.6],[19.0,'cae','TV',2.1,-3.,.4],[21.62,'fija','US','TV']]
C=[[0,['cima']],[1.5,['choque']],[2.35,['rusa']],[3.3,['salto']],[4.62,['gb']],[6.52,['taza']],[B0/30,['cima']],[B1/30,['orb']],[17.72,['todos']],[19.0,['tv']],[20.42,['tv2']],[21.62,['bajo']],[22.6,['rusa2']]]
S=dict(k='i0',n='intro',t0=0,t1=T1/30,L=V,M=M,C=[[round(a,3),z] for a,z in C],V=[[1.5,'aplasta'],[1.55,'uh'],[3.3,'rie'],[17.9,'corea'],[6.62,'robo_taza']],X=[],Q=['CN','ES','FI','GB','RU','TV','US'],BU=BU)
json.dump([S],open('tl_i.json','w')); [print(*l[:3],l[5]) for l in V]; json.dump(BU,open('burst.json','w'))
