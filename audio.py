# audio.py video idioma... : voz + musica en bucle a compas + efectos -> /dev/shm/shm/au/<video>_<idioma>[_sinmusica].wav
import json,sys,subprocess as S,numpy as np,soundfile as sf,pyloudnorm as pn,os,librosa
from scipy.signal import resample_poly
SR=48000;B='/home/claude/frb/nv/sfx/';O='/dev/shm/shm/au/';os.makedirs(O,exist_ok=True);db=lambda x:10**(x/20);FX={}
def fx(n):
    if n not in FX:
        y,r=sf.read(B+n+'.flac',always_2d=True);y=resample_poly(y,SR,r) if r!=SR else y;y=np.repeat(y,2,1) if y.shape[1]==1 else y;FX[n]=y/np.sqrt(np.max(np.convolve((y**2).mean(1),np.ones(2400)/2400,'same'))+1e-12)
    return FX[n]
def pon(M,n,t,g,dur=None,pan=0,ton=1.0):
    y=fx(n);y=librosa.resample(y.T,orig_sr=SR,target_sr=int(SR/ton)).T if ton!=1 else y.copy()
    if dur:y=y[:int(dur*SR)].copy();k=min(len(y),int(.08*SR));y[-k:]*=np.linspace(1,0,k)[:,None]
    a=int(t*SR);i=(a+np.arange(len(y)))%len(M);y=y*db(g)*np.array([1-max(0,pan),1+min(0,pan)]);np.add.at(M,i,y)  # la cola da la vuelta: bucle
def lufs(y):return pn.Meter(SR).integrated_loudness(np.concatenate([y,y]))
def musica(f,D,ini):
    y,_=librosa.load(f,sr=SR,mono=False,offset=ini,duration=D*1.25+8);y=y.T;tp,bt=librosa.beat.beat_track(y=y.mean(1)[::2],sr=SR//2,units='time');bt=np.asarray(bt);a=bt[2];n=min(range(4,len(bt)-2),key=lambda k:abs((bt[k]-a)/D-1)+(0 if (k-2)%4==0 else .03));L=bt[n]-a;r=L/D
    o=S.run(['ffmpeg','-v','error','-ss',f'{ini+a-.25:.4f}','-t',f'{L+.5:.4f}','-i',f,'-af',f'atempo={r:.6f}','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    z=np.frombuffer(o,np.float32).reshape(-1,2).astype(float);p=int(.25/r*SR);N=round(D*SR);x=z[p:p+N].copy();x=np.pad(x,((0,N-len(x)),(0,0)));k=int(.05*SR);w=np.linspace(0,1,k)[:,None];x[-k:]=x[-k:]*np.cos(w*np.pi/2)+z[p-k:p]*np.sin(w*np.pi/2);print(f,'tempo',round(float(np.atleast_1d(tp)[0]),1),'compases',(n-2)/4,'estira',round(r,3));return x
def limita(y,t=-1.3):
    from scipy.ndimage import minimum_filter1d,uniform_filter1d
    u=np.abs(resample_poly(y,4,1,axis=0)).max(1);u=u[:len(y)*4].reshape(-1,4).max(1);g=np.minimum(1,db(t)/(u+1e-9));g=minimum_filter1d(g,481,mode='wrap');return y*uniform_filter1d(g,241,mode='wrap')[:,None]
def eventos(v,J):
    M=np.zeros((round(J['dur']*SR),2));D=J['dur'];p=lambda *a,**k:pon(M,*a,**k)
    if v=='serie':
        W=J['w'];p('whoosh_heavy',0,-25,1.0);p('riser',.05,-33,.9)
        for i in range(8):p('pop_in',.12+i*.095,-31,pan=(i%3-1)*.4,ton=1+.05*i)
        p('impact_big',.55,-24,1.0);p('trophy_shine',.9,-29,1.2)
        for t in(.18,.68,1.18):p('impact_punch',W[1][0]+t,-25,.5);p('boing',W[1][0]+t+.1,-33,.4)
        p('whoosh_fast',W[2][0]-.1,-27);p('pop_in',W[2][0]+.55,-22);p('scoreboard_beep',W[2][0]+.62,-30,.4)
        for i in range(8):p('pop_in',W[3]+i*.17,-32,pan=(i%3-1)*.5,ton=1.1+.05*i)
        p('crowd_cheer',W[3],-33,1.4);p('whoosh_passby',D-.45,-27,.6);return M
    L=J['L'];z0=L[1][0]-.1;tC=L[4][0]-.08;tF=L[5][0]-.1
    a=fx('amb_stadium');N=len(M);a=np.resize(a[:min(len(a),N+SR)],(N+SR//2,2)) if len(a)<N+SR//2 else a[:N+SR//2].copy();k=SR//2;w=np.linspace(0,1,k)[:,None];c=a[:N].copy();c[:k]=a[:k]*w+a[N:N+k]*(1-w);M+=c*db(-41)
    p('whoosh_heavy',0,-26,.9);p('trophy_shine',.02,-29,1.3)
    for i in range(16):p('pop_in',.53+i*.055,-28 if i%2 else -31,pan=-.45 if i%2 else .45,ton=.9+.025*i)
    p('whistle',1.52,-31,.45);p('whoosh_fast',z0+.05,-24);p('impact_big',z0+.42,-25,.9);p('impact_punch',L[1][0]+.72,-24,.5);p('crowd_cheer',z0+.4,-33,1.8)
    p('whoosh_fast',L[2][0]-.05,-27);p('boing',L[2][0]+.18,-31,.5);p('crowd_ooh',L[2][0]+.3,-34,1.3);p('impact_punch',L[3][0]+.1,-23,.5);p('whoosh_fast',L[3][0]-.06,-28);p('crowd_roar',L[3][0]+.25,-35,1.5)
    p('whoosh_passby',tC,-27,.5);p('impact_punch',tC+.25,-27,.4);p('impact_punch',tC+.39,-26,.4);t=tC+.55+.31;i=0
    while t<tF-.05:p('pop_in',t,-28,pan=.2,ton=1+.04*i);t+=.42;i+=1
    p('whoosh_heavy',tF,-26,.7);p('scoreboard_beep',tF+.2,-30,.4)
    for i in range(4):p('scoreboard_beep',tF+.55+i*.25,-36,.09)
    p('crowd_chant_loop',tF+.4,-37,max(.5,D-tF-.5));p('whoosh_passby',D-.45,-27,.6);return M
v=sys.argv[1];J=json.load(open(f'lineas/{v}.json'));D=J['dur'];E=eventos(v,J);mf,ini={'a1':('mus/bolly.mp3',20),'serie':('mus/busy.mp3',12)}.get(v,('mus/movement.mp3',{'m1':30,'m2':44,'m3':58,'m4':72,'a2':86,'a3':30,'a4':58}.get(v,30)))
mu=musica(mf,D,ini);mu*=db(-18-17-lufs(mu))
for l in sys.argv[2:]:
    V,_=sf.read(f'voz/{v}_{l}.wav');V=np.repeat(V[:,None],2,1);N=len(E);V=V[:N];assert len(V)==N==len(mu)
    for suf,X in(('',V+mu+E),('_sinmusica',V+E)):
        for _ in range(3):X=limita(X*db(-14-lufs(X)))
        sf.write(O+f'{v}_{l}{suf}.wav',X,SR,'PCM_24');print(v,l+suf,'LUFS',round(lufs(X),1),'pico',round(20*np.log10(np.abs(X).max()),1),'musica-voz',round(lufs(mu)-lufs(V),1),'salto bucle',round(float(np.abs(X[0]-X[-1]).max()),4))
