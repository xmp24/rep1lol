# corta todas las partes -> voz/l/<id>.wav (48k mono, nivelado) + voz/cortes.json. Las tomas sueltas voz/r<id>.mp3 mandan.
import corta2 as c,numpy as np,json,os,soundfile as sf,pyloudnorm as pn,warnings,sys
warnings.filterwarnings('ignore');SR=48000;os.makedirs('voz/l',exist_ok=True)
R={}
for k,p in enumerate(c.P):R.update(c.corta(f'p{k}s',p['ids'],log='v' in sys.argv))
for i in c.L:
    f=f'voz/r{i}.wav'
    if not os.path.exists(f):f=f'voz/r{i}.mp3'
    if os.path.exists(f):
        y=c.carga(f);e=10*np.log10((y[:len(y)//240*240].reshape(-1,240)**2).mean(1)+1e-10);v=np.where(e>np.percentile(e,95)-36)[0];a0=v[0]*.005;b0=(v[-1]+1)*.005
        a=max(0,a0-.09);b=min(len(y)/SR,b0+.2);z=y[int(a*SR):int(b*SR)].copy();q=480;z[:q]*=np.linspace(0,1,q);z[-2400:]*=np.linspace(1,0,2400)
        R[i]=dict(z=z,v0=a0-a,v1=b0-a,a=a,dicho='',r=1,tag=f'r{i}')
import librosa
m=pn.Meter(SR,block_size=.4);J={};Q={}
from guion_tx import TX
for i in sorted(R):
    q=R[i];z=q['z'].astype(float);v=z[int(q['v0']*SR):int(q['v1']*SR)]
    n=max(len(v),SR//2);t=np.tile(v,int(np.ceil(3*n/len(v))))  # repetida para medir frases cortas
    lu=m.integrated_loudness(t);tx=TX[i].split(']')[0].lower() if TX[i][0]=='[' else ''
    ob=-18+(2 if any(k in tx for k in('scream','shout')) else -2 if any(k in tx for k in('whisper','small, distant','softly')) else 0)
    g=10**((ob-lu)/20);z=z*g;pk=np.abs(z).max()
    if pk>.95: # limitador suave de picos sueltos
        z=np.where(np.abs(z)>.7,np.sign(z)*(.7+.25*np.tanh((np.abs(z)-.7)/.25)),z)
    sf.write(f'voz/l/{i}.wav',z.astype(np.float32),SR,subtype='PCM_16')
    J[i]=dict(v0=round(q['v0'],3),v1=round(q['v1'],3),a=round(q['a'],3),len=len(z)/SR,tag=q['tag'],lu=round(lu,1),dicho=q['dicho'])
    if 'f' in sys.argv:
        f,vv,_=librosa.pyin(librosa.resample(v.astype(np.float32),orig_sr=SR,target_sr=16000),fmin=60,fmax=500,sr=16000,frame_length=1024);f=f[vv]
        if len(f)>8:Q.setdefault(c.L[i]['sp'],[]).append((i,int(np.median(f)),q['tag'][:2]))
json.dump(J,open('voz/cortes.json','w'))
FR={}
for k,p in enumerate(c.P):
    W=json.load(open(f'voz/p{k}s.json'))
    for i in p['ids']:
        if i in J and J[i]['tag']==f'p{k}s':
            a=J[i]['a'];FR[i]=[[round(w[0]-a,3),round(w[1]-a,3),w[2]] for w in W if a-.02<=(w[0]+w[1])/2<=a+J[i]['len']]
json.dump(FR,open('voz/frases.json','w'),ensure_ascii=False)
print('voz neta',round(sum(j['v1']-j['v0'] for j in J.values()),1),'n',len(J))
for s,v in Q.items():
    M={}
    for _,f,t in v:M.setdefault(t,[]).append(f)
    md=np.median([f for _,f,_ in v]);print(s,'med',int(md),{t:int(np.median(f)) for t,f in M.items()},'raras',[(i,f) for i,f,_ in v if f>md*1.7 or f<md/1.6])
