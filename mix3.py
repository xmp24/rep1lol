# python3 mix_h.py <slug> <render_dir>: voices (Fish) + CC0 music (-35 LUFS bed, -12 dB duck) + soft SFX -> mix.flac  -14 LUFS / TP<=-1.5
import json,os,sys,subprocess,numpy as np,soundfile as sf,pyloudnorm as pyln
from scipy.ndimage import uniform_filter1d,maximum_filter1d
SL=sys.argv[1]; R=f'/home/claude/fk/r_{SL}'; W=f'/home/claude/fk/{SL}'; LANG=sys.argv[2] if len(sys.argv)>2 else ''; SR=48000; FPS=60
TL=json.load(open(f'{R}/src/FakeTimeline.json')); MP=json.load(open(f'{W}/mixplan.json')); N=int(TL['total']/FPS*SR)+SR//2
F='/mnt/user-data/outputs/music_lib/freepd'   # FreePD, CC0 1.0
MUSM=dict(hook='Lurking Sloth',comic='Managing Mischief',tense='Find Them',funky='Busybody',party='Funshine',sad='Emotional Blockbuster 2',reveal='The Drama',warm='Hopeful',news='Stereotype News'); MUSM.update({'de':dict(comic='Silly Boy'),'fr':dict(comic='Going Bananas',warm='Slice of Life'),'jp':dict(comic='Attic Secrets',warm='Slice of Life'),'br':dict(comic='Going Bananas',warm='Funshine')}.get(SL,{}))
MUS={k:f'{F}/{v}.mp3' for k,v in MUSM.items()}
def load(fn): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',fn,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def put(buf,x,t,g=0.,pan=0.):
    i=int(round(t*SR)); g=10**(g/20)
    if x.ndim==1: x=np.stack([x*np.sqrt(1-pan),x*np.sqrt(1+pan)],1)*.7071
    if i<0: x=x[-i:]; i=0
    n=min(len(x),len(buf)-i)
    if n>0: buf[i:i+n]+=(x[:n]*g).astype(np.float32)
db=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9); norm=lambda x,t:(x*10**((t-db(x))/20)).astype(np.float32)
CH=SR*20
def lufs(x,mask=None):
    fn=f'{W}/_l.wav'
    with sf.SoundFile(fn,'w',SR,2,subtype='PCM_16') as o:
        for c in range(0,len(x),CH):
            y=x[c:c+CH]; y=y if mask is None else y[mask[c:c+CH]]
            if len(y): o.write(np.clip(y,-1,1))
    r=subprocess.run(['ffmpeg','-hide_banner','-i',fn,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr; os.remove(fn)
    return float([q for q in r.splitlines() if q.strip().startswith('I:')][-1].split()[1])
mm_=lambda n: np.lib.format.open_memmap(f'{W}/_{n}.npy','w+',np.float32,(N,2))
vo=mm_('vo')
DS=json.load(open(f'{W}/dubstart.json')) if LANG else {}
for l in TL['lines']:
    fn=f"{W}/vo{LANG}/{l['i']:03d}.wav"
    if l.get('vo') and os.path.exists(fn):
        x=sf.read(fn,dtype='float32')[0]; put(vo,x,DS.get(str(l['i']),l['start']/FPS),-2 if l['o'].get('whisper') else 0)
def flat(x):
    e=np.sqrt(uniform_filter1d((x**2).mean(1),3*SR)+1e-9); g=np.clip(10**(-24/20)/e,10**(-9/20),10**(9/20)); return (x*uniform_filter1d(g,SR)[:,None]).astype(np.float32)
mus=mm_('mus'); acts=[[c['music'],c['t']] for c in MP['cues'] if c['ev']=='scene' and c.get('music')]+[['end',N/SR]]; XF=1.2
for (k,t0),(_,t1) in zip(acts[:-1],acts[1:]):
    src=flat(load(MUS[k])); a=max(0,t0-XF/2); n=int((t1-a+XF)*SR); XL=int(.8*SR); x=np.zeros((n,2),np.float32); p=0
    while p<n:
        m=min(n-p,len(src)); y=src[:m].copy()
        if p>0: y[:min(XL,m)]*=np.linspace(0,1,min(XL,m))[:,None]
        if m==len(src): y[-XL:]*=np.linspace(1,0,XL)[:,None]
        x[p:p+m]+=y; p+=m-(XL if m==len(src) else 0)
    f=int(XF*SR); x[:f]*=np.linspace(0,1,f)[:,None]; x[-f:]*=np.linspace(1,0,f)[:,None]; put(mus,x,a)
q_=10**((-25-lufs(mus))/20)
for c in range(0,N,CH): mus[c:c+CH]*=q_
                                            # bed -25 LUFS alone, -29.5 under voice (~15.5 dB below voice), duck -4.5 dB
p_=np.concatenate([(vo[c:c+CH]**2).mean(1) for c in range(0,N,CH)]).astype(np.float32); ve=np.sqrt(np.maximum(uniform_filter1d(p_,int(.03*SR)),0)); del p_; gate=maximum_filter1d((ve>10**(-42/20)).astype(np.float32),int(.6*SR)); del ve; gate=uniform_filter1d(gate,int(.35*SR)).astype(np.float32)
S={k:norm(load(f'/mnt/user-data/outputs/61_nobody_picked/v4/audio/sfx/{k}.flac'),-22) for k in('whoosh_fast','pop_in','boing','impact_big','crowd_cheer','fireworks','riser','record_scratch','scoreboard_beep','crowd_gasp','crowd_applause','camera_flashes')}
t_=lambda d:np.arange(int(d*SR))/SR
def tone(fr,d,dec=6.): t=t_(d); return np.sin(2*np.pi*fr*t)*np.exp(-dec*t)
rb=t_(.9); S['ring']=norm(np.concatenate([(np.sin(2*np.pi*1300*rb)+np.sin(2*np.pi*1700*rb))*(uniform_filter1d((np.sin(2*np.pi*20*rb)>0).astype(float),200))*.5,np.zeros(int(.3*SR))]),-27)
S['doorbell']=norm(np.concatenate([tone(880,.6,3.2),tone(698,1.,2.6)]),-21)
rg=np.random.default_rng(2); S['stamp']=norm(rg.standard_normal(int(.09*SR))*np.exp(-t_(.09)*45)+tone(120,.09,30),-24)
nn=rg.standard_normal(int(.16*SR)); S['snap']=norm((nn-np.convolve(nn,np.ones(5)/5,'same'))*np.exp(-t_(.16)*38)*(1+(t_(.16)>.045)*np.exp(-(t_(.16)-.045)*60)),-19)
wn=rg.standard_normal(int(.42*SR)); S['pen']=norm((wn-np.convolve(wn,np.ones(8)/8,'same'))*np.sin(np.pi*t_(.42)/.42)*(0.7+.3*np.sin(2*np.pi*17*t_(.42))),-32)
S['blip']=norm(tone(660,.09,30),-28)
fx=mm_('fx'); cue=lambda n,t,g=0.,p=0.: put(fx,S[n],t,g,p); sc=TL['scenes']

S['mon']=norm(tone(988,.16,9),-25); S['crack']=norm((nn-np.convolve(nn,np.ones(4)/4,'same'))*np.exp(-t_(.16)*30)*(1+(t_(.16)>.03)*.8+(t_(.16)>.07)*.7),-17); S['send']=norm(np.concatenate([tone(660,.08,22),tone(990,.2,12)]),-24)
S['ding']=norm(tone(1318,.6,5)+tone(1975,.6,7)*.5,-24); S['msg']=norm(tone(1568,.12,30)+tone(2093,.12,30),-30)
fx=mm_('fx'); cue=lambda n,t,g=0.,p=0.: put(fx,S[n],t,g-2,p)
for c in MP['cues']:
    t=c['t']
    if c['ev']=='scene':
        k=c['kind']
        if not c.get('same') and t>.1: cue('whoosh_fast',t-.05,-6)
        if k=='title': cue('impact_big',t+.05,-5)
        if k=='question': cue('ding',t+.2,-4)
        if 'fireworks' in (c.get('fx') or ''): cue('fireworks',t+.5,-12)
        continue
    o=c['o']
    if c['kind']=='chat': cue('msg',t,0); continue
    if c['spk']!='N' and not o.get('nv'): cue('pop_in',t,-20)
    if o.get('unmask'): cue('record_scratch',t,-4); cue('impact_big',t+.25,-4); cue('crowd_gasp',t+.4,-7); cue('crowd_cheer',t+3.,-13); cue('camera_flashes',t+.6,-12)
    elif o.get('jump')=='all' or o.get('all')=='shock': cue('crowd_gasp',t+.1,-11)
    if o.get('hop'): cue('boing',t+.05,-15)
    if o.get('emo') or o.get('pop'): cue('pop_in',t+.25,-11)
    if o.get('fact'): cue('ding',t+.05,-9)
    if o.get('shake') and not o.get('unmask'): cue('boing',t,-17)
    if o.get('meter'): cue('ding' if o['meter']=='real' else 'msg',t+.4,-6)
    if o.get('drops'): cue('pop_in',t+1.,-12)
    if o.get('crack'): cue('crack',t+.1,-10)
VG=10**((-14-lufs(vo))/20); D=mm_('mix')
def seg(c): return mus[c:c+CH]*((1-gate[c:c+CH]*(1-10**(-4.5/20)))).astype(np.float32)[:,None]
for c in range(0,N,CH): D[c:c+CH]=vo[c:c+CH]*VG+fx[c:c+CH]*.89+seg(c)
g=10**((-13.6-lufs(D))/20); raw=f'{W}/raw_mix.wav'; clip=0
with sf.SoundFile(raw,'w',SR,2,subtype='FLOAT') as o:
    for c in range(0,N,CH): y=D[c:c+CH]*g; clip+=int((np.abs(y)>1).sum()); o.write(y)
out=f'{W}/mix{LANG}.flac'
subprocess.run(['ffmpeg','-v','error','-y','-i',raw,'-af','aresample=192000,alimiter=limit=0.79:attack=2:release=80:level=false,aresample=48000','-c:a','flac','-sample_fmt','s32',out],check=True); os.remove(raw)
r=subprocess.run(['ffmpeg','-i',out,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
for c in range(0,N,CH): D[c:c+CH]=seg(c)*g
print([x.strip() for x in r.splitlines() if 'I:' in x or 'Peak:' in x or 'LRA:' in x][-3:],'musica bajo voz',lufs(D,gate>.98),'sin voz',lufs(D,gate<.02),'muestras>1 antes del limitador:',clip)
import glob
[os.remove(q) for q in glob.glob(f'{W}/_*.npy')]
