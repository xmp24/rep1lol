# corrige 113/114, sube el tono de las islas y del Eraser pequeño, mete coro en 'al', y manda a transcribir cada frase
import json,subprocess as S,numpy as np,soundfile as sf,os,pyloudnorm as pn,warnings
warnings.filterwarnings('ignore')
SR=48000;J=json.load(open('voz/cortes.json'));G=json.load(open('lin.json'))
def carga(f):return np.frombuffer(S.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
m=pn.Meter(SR,block_size=.4)
def niv(z,o=-18):
    l=m.integrated_loudness(np.tile(z,int(np.ceil(3*max(len(z),SR//2)/len(z)))));return np.clip(z*10**((o-l)/20),-.95,.95)
def trim(y):
    e=10*np.log10((y[:len(y)//240*240].reshape(-1,240)**2).mean(1)+1e-10);v=np.where(e>np.percentile(e,95)-36)[0];return v[0]*240,(v[-1]+1)*240
def pon(i,y):
    a,b=trim(y);a0=max(0,a-int(.07*SR));z=y[a0:b+int(.15*SR)].copy();z=niv(z);z[:480]*=np.linspace(0,1,480);z[-2400:]*=np.linspace(1,0,2400);sf.write(f'voz/l/{i}.wav',z.astype(np.float32),SR,subtype='PCM_16');J[str(i)].update(v0=round((a-a0)/SR,3),v1=round((b-a0)/SR,3),len=len(z)/SR)
y=carga('voz/p2s.mp3');pon(113,y[int(56.33*SR):int(59.13*SR)]);pon(114,y[int(59.15*SR):int(60.2*SR)])
def tono(i,st):
    r=2**(st/12);f=f'voz/l/{i}.wav';S.run(['ffmpeg','-v','error','-y','-i',f,'-af',f'rubberband=pitch={r}:formant=shifted:tempo=1.06','/dev/shm/t.wav'],check=True);pon(i,carga('/dev/shm/t.wav'))
for g in G:
    if g['sp']=='an':tono(g['id'],6.5 if g['id'] in(54,225,257) else 4)
    if g['sp']=='er' and g['ac']>=7 and 'Again' in g['cap'] or g['id']==263:tono(g['id'],7)
# coro
x=carga('voz/pxs.mp3');h=240;e=10*np.log10(np.convolve((x[:len(x)//h*h].reshape(-1,h)**2).mean(1),np.ones(5)/5,'same')+1e-10);v=e>np.percentile(e,95)-34;R=[];k=0
while k<len(v):
    if v[k]:
        q=k
        while q<len(v) and v[q:q+36].any():q+=1
        R.append((k,q));k=q
    else:k+=1
R=[r for r in R if r[1]-r[0]>25];print('trozos coro',[(round(a*.005,2),round(b*.005,2)) for a,b in R])
al=[g['id'] for g in G if g['sp']=='al']
if len(R)==6:
    for i,rs in zip(al,(R[:3],R[3:])):
        z,_=sf.read(f'voz/l/{i}.wav');a=int(J[str(i)]['v0']*SR);o=np.zeros(len(z)+SR)
        o[:len(z)]+=z
        for n,(p,q) in enumerate(rs):
            w=niv(x[p*h:q*h]);d=a+int(.03*n*SR);w=w[:len(o)-d];o[d:d+len(w)]+=w*.75
        pon(i,o)
json.dump(J,open('voz/cortes.json','w'))
