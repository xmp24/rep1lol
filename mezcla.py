import numpy as np,subprocess as s,sys,os
from voz import S
SR=48000;T=11.25;N=int(SR*T);V='/home/claude/she/voz/';X='/home/claude/claude-render/elmapahincha/public/'
def lee(f,af=None,sr=SR):
    r=s.run(['ffmpeg','-v','error','-i',f]+(['-af',af] if af else [])+['-f','f32le','-ac','2','-ar',str(sr),'-'],capture_output=True);assert r.returncode==0,r.stderr
    return np.frombuffer(r.stdout,np.float32).reshape(-1,2).astype(float)
def pon(b,y,t,g=1):
    i=(int(round(t*SR))+np.arange(len(y)))%N;np.add.at(b,i,y*g)   # lo que sobra da la vuelta: bucle
def db(x):return 10**(x/20)
def rms(y):
    q=np.sqrt((y.mean(1)[:len(y)//2400*2400].reshape(-1,2400)**2).mean(1));return np.sqrt((q[q>q.max()*.15]**2).mean())
def voz(k):
    b=np.zeros((N,2));n,L=S[k];y=lee(V+n+'.mp3');y/=rms(y)/db(-17)
    alt=lee(V+'es1.mp3');alt/=rms(alt)/db(-17);IN=[0,None,5.17,5.95,6.85,7.75,8.5];MX=[2.3,2.9,.74,.84,.84,.7,2.5];inf=[]
    for j,g in enumerate(L):
        src=y
        if g is None:g=S['es1'][1][j];src=alt
        a,z=g[0],g[1];c=src[int(a*SR):int(z*SR)].copy();d=z-a;f=1.
        if d>MX[j]:
            f=min(1.25,d/MX[j]);open('/dev/shm/she/t.raw','wb').write(c.astype(np.float32).tobytes());r=s.run(['ffmpeg','-v','error','-f','f32le','-ac','2','-ar','48000','-i','/dev/shm/she/t.raw','-af',f'atempo={f}','-f','f32le','-'],capture_output=True);c=np.frombuffer(r.stdout,np.float32).reshape(-1,2).astype(float)
        m=int(.006*SR);c[:m]*=np.linspace(0,1,m)[:,None];m=int(.03*SR);c[-m:]*=np.linspace(1,0,m)[:,None]
        t=IN[j] if j!=1 else 4.4-(g[2]-a)/f
        inf.append((round(t,2),round(t+len(c)/SR,2),round(f,2)));pon(b,c,t)
    for a,c in zip(inf,inf[1:]):
        if a[1]>c[0]+.02:print('  SOLAPE',k,a,c)
    assert inf[-1][1]<11.2,inf
    return b,inf
def sfx():
    b=np.zeros((N,2));C={}
    def p(f,t,g,af=None):
        k=f+str(af)
        if k not in C:
            y=lee(X+f,af);q=np.abs(y).max();y=y[np.argmax(np.abs(y).max(1)>q*.06):]/q;C[k]=y[:int(2.2*SR)]
        pon(b,C[k],t,db(g))
    for i,t in enumerate([.46,.54,.6,.66,.72,.78,.83,.88,.92]):p(f'sfx2/../sfx/pop_{i%4+1}.wav',t,-17+i*.5)
    p('sfx3/swish.wav',.12,-16);p('sfx3/boomimp.wav',1.0,-8,'atrim=0:1.2,afade=t=out:st=0.5:d=0.7')
    p('sfx3/wrong.wav',2.36,-17,'atrim=0:0.7,afade=t=out:st=0.4:d=0.3');p('sfx3/dwhit.wav',4.4,-10,'atrim=0:1,afade=t=out:st=0.5:d=0.5')
    p('sfx3/swish.wav',5.2,-17)
    for t in(5.95,6.85,7.75):p('sfx/tick.wav',t,-12);p('sfx/tick.wav',t+.45,-18)
    p('sfx3/uipop.wav',8.45,-13)
    for i in range(4):p(f'sfx/pop_{i+1}.wav',8.75+i*.1,-15)
    p('sfx3/spop.wav',9.6,-14);p('sfx3/swish.wav',10.8,-12)
    return b
MU={'ng':('freepd/Stereotype News',24),'mc':('freepd/The Drama',24),'aow':('freepd/Bollywood Groove',32)}
def musica(k):
    import librosa
    f,nb=MU[k];p='/mnt/user-data/outputs/music_lib/'+f+'.mp3';m,sr=librosa.load(p,sr=22050);_,bt=librosa.beat.beat_track(y=m,sr=sr,trim=False);bt=librosa.frames_to_time(bt,sr=sr)
    ch=librosa.feature.chroma_cqt(y=m,sr=sr);rm=librosa.feature.rms(y=m)[0];F=lambda t:int(t*sr/512);best=None
    for i in range(4,len(bt)-nb-5):
        a,z=bt[i],bt[i+nb]
        e=rm[F(a):F(z)].mean()/rm.max();x=ch[:,F(a):F(a)+80].ravel();y=ch[:,F(z):F(z)+80].ravel()
        if len(x)!=len(y):continue
        c=np.corrcoef(x,y)[0,1]+.5*e-abs(rm[F(a):F(a)+40].mean()-rm[F(z):F(z)+40].mean())/rm.max()
        if best is None or c>best[0]:best=(c,a,z)
    c,a,z=best;r=(z-a)/T;y=lee(p,f'atrim={max(0,a-.4*r)}:{z+1},asetpts=PTS-STARTPTS,atempo={r}');o=int(.4*SR);L=y[o:o+N].copy();x=int(.03*SR);w=np.linspace(0,1,x)[:,None]
    L[-x:]=L[-x:]*(1-w)+y[o-x:o]*w;print(k,f,'desde',round(a,2),'factor',round(r,3),'encaje',round(c,2));return L/rms(L)
def sale(b,f,lufs=-14):
    for it in range(3):
        open('/dev/shm/she/m.raw','wb').write(np.concatenate([b,b,b]).astype(np.float32).tobytes())
        import re;r=s.run(['ffmpeg','-hide_banner','-f','f32le','-ac','2','-ar','48000','-i','/dev/shm/she/m.raw','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
        I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]);b=b*db(lufs-I)
        # limitador suave circular
        from scipy.ndimage import maximum_filter1d,uniform_filter1d
        pk=maximum_filter1d(np.abs(b).max(1),960,mode='wrap');g=np.minimum(1,db(-1.5)/np.maximum(pk,1e-9));g=uniform_filter1d(g,480,mode='wrap');b=b*g[:,None]
    open('/dev/shm/she/m.raw','wb').write(b.astype(np.float32).tobytes())
    s.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar','48000','-i','/dev/shm/she/m.raw','-c:a','pcm_s16le',f],check=True);return round(I,1)
if __name__=='__main__':
    O='/dev/shm/she/au/';os.makedirs(O,exist_ok=True);E=sfx();M={k:musica(k) for k in MU};J=dict(de=('ng',['de','en1']),fr=('ng',['fr','en1']),it=('ng',['it','en1']),pl=('ng',['pl','en1']),mc1=('mc',['es1']),mc2=('mc',['es2']),aow1=('aow',['en1','hi1','id1']),aow2=('aow',['en2','hi2','id2']))
    VZ={k:voz(k) for k in S}
    for k,(b,i) in VZ.items():print(k,i);sale(b,O+f'voz_{k}.wav',-16)
    for id,(m,L) in J.items():
        for v in L:
            for mus in(1,0):
                b=VZ[v][0]+E+(M[m]*db(-17-16) if mus else 0);print(id,v,mus,sale(b,O+f'{id}_{v}{"" if mus else "_sm"}.wav'))
