import sys,os,json,re,numpy as np,soundfile as sf,subprocess,glob,pyloudnorm as pl
A='/home/claude/uscan/audio/'; os.chdir(A); sys.path[:0]=[A,'/home/claude/m3/src','/home/claude/m3/scr']
from scipy.signal import butter,sosfilt
from scipy.ndimage import maximum_filter1d,uniform_filter1d
import whoosh,film
v=sys.argv[1]; F=film.Film(v); SR=44100; DUR=F.end; N=int(SR*DUR)+1; O='/home/claude/m3/audio/'
# -------- music: the sampled-orchestra engine with a new plan per video
STY={'v1':['calm','pizz','sneak','travel','open','sneak','pizz','travel','night','open'],'v2':['march','engine','sneak','travel','pizz','engine','build','heavy','storm','sneak','open'],'v3':['heavy','sneak','march','calm','night','travel','pizz','sneak','open','sober']}[v]
off={'v1':2,'v2':-1,'v3':4}[v]; m,M=(0,3,7),(0,4,7); PG=[[(38,m),(34,M),(41,M),(36,M)],[(40,m),(36,M),(43,M),(38,M)],[(43,m),(39,M),(46,M),(41,M)],[(45,m),(41,M),(36,M),(43,M)],[(37,m),(33,M),(44,M),(39,M)],[(41,m),(37,M),(44,M),(39,M)]]
ch=[0]+[i for i in range(1,F.n) if any(o['o']=='text' and o['style']=='stamp' and (o['s'][:1].isdigit() or 'TWIST' in o['s'] or 'TEST' in o['s']) for o in F.S[i]['ov'])]
T_=[]; 
for a,b in zip(ch,ch[1:]+[F.n]):
    cut=[F.t0[a]]; 
    for i in range(a+1,b):
        if F.t0[i]-cut[-1]>21 and (F.t0[b] if b<F.n else F.end)-F.t0[i]>13: cut.append(F.t0[i])
    T_+=cut
T_+=[F.end+.02]; BPM=dict(calm=100,pizz=108,sneak=98,travel=106,open=108,night=100,march=112,engine=122,build=110,heavy=96,storm=108,sober=74,final=72)
BL=[(a,b,BPM[s],s,[(r+(off if r+off<47 else off-12),q) for r,q in PG[(k+off)%6]]) for k,(a,b) in enumerate(zip(T_,T_[1:])) for s in [('build' if False else STY[k%len(STY)]) if b<F.end else 'final']]
s=open('music5.py').read(); i0=s.index('BL=[(0,11.4'); i1=s.index('for bi,(a,b,bpm,st,P)'); s=s[:i0]+s[i1:]; s=s.replace("_Q=np.array(json.load(open('remap3.json'))); _p=_P(_Q[:,1],_Q[:,0]); DUR=float(_Q[-1,0])+.02; _t=lambda t:float(_p(min(t,_Q[-1,1])))","DUR=_DUR").replace('music5.wav',O+v+'_music.wav').replace('default_rng(8)',f'default_rng({ord(v[1])})')
exec(compile(s,'music','exec'),{'BL':BL,'_DUR':DUR,'__name__':'__m__'}); print('bloques',len(BL))
# -------- effects from the picture itself
K=dict(whoosh.K); K.update({os.path.basename(p)[:-4]:p for p in glob.glob('sfx/*.mp3')}); cache={}
fx=np.zeros((N,2),np.float32); wh=fx.copy(); miss=set(); last={}; ns=0
def put(n,t,db=-24,pan=0,dur=None,fo=.08,hp=80,gap=.12):
    global ns
    if n not in K: miss.add(n); return
    if t<0 or t-last.get(n,-9)<gap: return
    last[n]=t
    if n not in cache: cache[n]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',K[n],'-f','f32le','-ar',str(SR),'-ac','2','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
    a=cache[n].copy()
    if dur: a=a[:int(dur*SR)]
    a=sosfilt(butter(2,hp,'hp',fs=SR,output='sos'),a,axis=0); a=sosfilt(butter(1,8500,'lp',fs=SR,output='sos'),a,axis=0); a=a/max(1e-6,np.abs(a).max())*10**(min(db,-17)/20); k=min(len(a),int(fo*SR)); a[-k:]*=np.linspace(1,0,k)[:,None]; a=a*[np.sqrt((1-pan*.8)/2)*1.41,np.sqrt((1+pan*.8)/2)*1.41]; i=int(t*SR); e=min(len(a),N-i)
    if e>0: fx[i:i+e]+=a[:e]; ns+=1
W_=[]; SP={'snow':('wind',-37),'smoke':('fire',-38),'embers':('fire',-37),'rain':('waves',-40),'haze':('wind',-42)}
for i,q in enumerate(F.S):
    t0=F.t0[i]; d=F.t1[i]-t0; at=F.at(i); tr=F.tr[i][0] if i else None
    if i==0: W_.append((t0+d*.55,1.9,.9,-.4,.4)); put('riser-2s-soft',.0,-30,dur=2.2); put('impact-deep-soft',at(q['ov'][0]['at']) if q['ov'] else d*.7,-24)
    elif tr in('zoom','whip'): W_.append((t0+.12,1.25 if tr=='zoom' else 1.0,.35,-.6 if i%2 else .6,.6 if i%2 else -.6))
    elif tr=='wipe' or tr=='push': W_.append((t0+.18,1.1,.18,-.6,.6))
    if q['kind']=='map':
        k=np.array([(z+(0,)*5)[:3] for z in q['keys']],float); mv=abs(np.log(k[-1,2]/k[0,2]))+np.hypot(*(k[-1,:2]-k[0,:2]))*111/k[:,2].mean()
        if mv>1.15 and i: W_.append((t0+min(d*.5,2.2),1.9,.22+.06*min(mv,4),-.5,.5))
    if q.get('fx') in SP: put(SP[q['fx']][0],t0,SP[q['fx']][1],dur=min(d,7),fo=1.,gap=.5)
    for o in q['ov']:
        if o['o']=='day': put('time-clock',t0,-29,dur=1.); put('impact-light-soft',t0+.12,-25); continue
        if not o.get('at'): continue
        t=t0+at(o['at']); p=(o.get('x',.5)-.5)*1.2
        if o['o']=='text': put({'stamp':'impact-medium-soft','big':'pop-large-in','plate':'pop-medium-in','label':'pop-small-in'}[o['style']],t+(.1 if o['style']=='stamp' else 0),{'stamp':-20.5,'big':-24}.get(o['style'],-27),p)
        elif o['o']=='num': put('data-countup-medium' if o['dur']>.9 else 'data-countup-short',t,-29,p,dur=o['dur']); put('data-number-land',t+o['dur'],-27,p)
        elif o['o']=='pin': put('pop-medium-in',t,-27)
        elif o['o'] in('path','arc'): put('data-progress-long',t,-32,dur=2.)
        elif o['o']=='rails': put('digital-power-up',t-.4,-31,dur=1.5)
        elif o['o']=='stop': put('digital-power-down',t,-25); put('impact-deep-soft',t,-24)
        elif o['o'] in('reg','lake','band','equator'): put('appear-materialise',t-.1,-29,dur=1.2)
    if q['kind']=='montage': [put('mechanical-shutter-light',t0+at(w)-.1,-28) for w in q['words'][1:]]
    if q['kind']=='split': put('pop-medium-in',t0+.47,-28,-.5); put('pop-medium-in',t0+.72,-28,.5)
    if q['kind']=='chart':
        n=q['name']; D=q['d']; a=lambda w:t0+at(w)
        def seq(ws,s,db=-27): [put(s,a(w),db,(j-(len(ws)-1)/2)*.35) for j,w in enumerate(ws)]
        if n in('bars',): [put('data-bar-grow',(a(r[2]) if r[2] else t0+.15),-27) for r in D['rows']]
        elif n=='recap': [put('foley-card-slide',max(t0+.05,a(r[2])-.5),-24) for r in D['rows']]; [put('impact-light-soft',a(r[2])-.25,-25) for r in D['rows']]
        elif n=='bignum': put('impact-deep-soft',a(D['a'])-.4,-21); put('money-coins-pour',a(D['a'])-.3,-29,dur=2.5) if D['v'][0] in '$€' else 0; put('pop-large-in',a(D['bw']),-26)
        elif n=='versus': put('data-countup-medium',t0+.5,-29,dur=1.1); put('impact-medium-soft',t0+1.6,-24)
        elif n=='counter': [put('data-countup-medium',a(r[2]),-28) for r in D['rows']]; put('pop-large-in',a('every'),-26)
        elif n=='line': put('data-chart-reveal',t0+.3,-27); [put('pop-small-in',a(z[2]),-27) for z in D['marks']]
        elif n=='flip': [(put('writing-marker-draw',t0+.95+j*.72,-25,dur=.4),put('click-snap-soft',t0+1.1+j*.72,-24)) for j in range(4)]
        elif n=='checklist': [put('writing-marker-tick',a(r[1]),-24) for r in D['rows']]
        elif n=='crops': [put('notification-failure-thud',a(w)+.4*(w!='dead'),-25) for w in('Wheat','Corn','dead')]
        elif n=='block': put('data-bar-grow',t0+.1,-28); put('impact-medium-soft',a(D['word']),-23)
        elif n=='profile': put('writing-marker-draw',t0+.15,-27); put('pop-large-in',a('Alps'),-26)
        elif n=='ladder': put('data-decrease-long',a('start')+.3 if D['start']<60 else a('climb'),-30,dur=2.5); put('pop-large-in',a('freezer' if D['start']<60 else 'spring'),-25)
        elif n=='oxygen': [put('pop-small-out',a('forty')-.2+j*.09,-29,gap=.05) for j in range(14)]; put('impact-medium-soft',a('forty')+.1,-22)
        elif n=='famine': put('impact-deep-soft',a('empty'),-24); put('shimmer-short-soft',a('free'),-27)
        elif n=='sandwich': seq(['desert','jungle','middle'],'pop-large-in')
        elif n=='rule': seq(['Near','Far'],'data-bar-grow'); seq(['air','freezer'],'pop-large-in')
        elif n=='overlay': put('foley-paper-slide',a('size')-.4,-25)
        elif n=='race': put('digital-process-subtle',a('two')-.2,-32,dur=2.); put('time-clock-fast',a('thirty')-.3,-31,dur=min(4,t0+d-a('thirty')))
        elif n=='divide': put('pop-large-in',a('mountain')-.4,-26); put('pop-large-out',a('low')-.1,-26)
        elif n=='year1848': put('impact-medium-soft',t0+.25,-22); seq(['canal','railroad','telegraph','Board'],'foley-card-slide',-24); put('keyboard-typing-quick-short',a('telegraph'),-29)
        elif n=='split_us': put('writing-marker-draw',t0+.3,-27); put('notification-failure-thud',a('one'),-24)
        elif n=='sixroads': [put('tone-step-%d'%min(5,j+1),t0+.35+j*.33,-31) for j in range(5)]; put('impact-medium-soft',a('Chicago')-.2,-23)
        elif n=='timezones': put('impact-medium-soft',a('eighteen')+.1,-24); [put('time-clock',a('divided')-.2+j*.25,-28,dur=.6,gap=.05) for j in range(4)]
        elif n=='river': put('waves',t0,-33,dur=7,fo=1.5); put('props-splash',a('sewage'),-28); put('impact-medium-soft',a('backwards'),-22)
        elif n=='junction': put('digital-denied',a('everybody'),-29); put('impact-medium-soft',a('everybody')+.1,-23)
        elif n=='trucks': put('data-countup-long',a('replaces'),-30,dur=2.2); put('data-countup-long',a('four')-.3,-28,dur=1.6); put('impact-deep-soft',a('Every')+.1,-22)
        elif n=='detour': seq(['Kansas','Saint','Memphis','New'],'pop-medium-in'); put('notification-failure-low',a('busy'),-26); put('impact-medium-soft',a('none')+.1,-23)
        elif n=='progress': put('data-progress-long',a('two'),-29,dur=3.); put('money-coin-stack',a('billions')-.3,-27); put('impact-medium-soft',a('still')+.1,-22)
        elif n=='hubs': seq(['Highways','Pipelines','airports','Data'],'pop-large-in')
        elif n=='flipflop': put('data-bar-grow',a('fifteen')-.3,-26); put('data-bar-grow',a('four.')-.3,-27)
        elif n=='strata': seq(['south','close','north','half'],'pop-medium-in'); put('impact-deep-soft',a('dives')+.6,-26)
        elif n=='transfer': [put('money-coin-drop',a('help')-.4+j*.55,-30) for j in range(8)]; put('impact-medium-soft',a('receiving'),-23)
        elif n=='magnets': seq(['banks','insurers','machine','engineers'],'foley-card-slide',-26); put('impact-medium-soft',a('running'),-23)
        elif n=='lockin': [(put('foley-card-slide',a(w)-.2,-26),put('mechanical-lock-light',a(k),-24)) for w,k in(('coal','competing'),('unions','save'),('politicians','both'))]; put('impact-medium-soft',a('both')+.15,-22)
        elif n=='versusidea': seq(['rich','one','protecting'],'pop-medium-in'); seq(['looking','next'],'pop-medium-in'); put('notification-success-soft',a('next')+.1,-29)
        elif n=='clean': seq(['dirty','computers'],'pop-large-in'); put('notification-failure-thud',a('close'),-26); put('shimmer-medium-soft',a('straight')-.4,-29)
        elif n=='cross': put('data-chart-reveal',t0+.3,-28); put('notification-success-soft',a('paying'),-28)
        elif n=='football': [put('tone-step-%d'%(j%5+1),a('won')-.3+j*.1,-33,gap=.05) for j in range(5)]; put('celebration-applause-small',a('thirty')-.6,-31,dur=2.5,fo=.8); put('impact-medium-soft',a('thirty')+.1,-23)
        elif n=='sink': put('bass-rumble-medium',a('sunk')-.4,-24,dur=2.4,fo=.6); put('pop-large-in',a('twenty-five'),-26); put('data-bar-grow',a("That's"),-27)
        elif n=='forever': put('data-countup-short',a('three')-.3,-28); put('shimmer-long-soft',a('no'),-30); put('impact-medium-soft',a('word')+.1,-23)
        elif n=='mirror': seq(['Big','powerful','protect'],'foley-card-slide',-26); put('impact-medium-soft',a('remind'),-22)
W_.sort(); keep=[]
for w in W_:
    if keep and w[0]-keep[-1][0]<4.5:
        if w[2]>keep[-1][2]: keep[-1]=w
        continue
    keep.append(w)
for i,(t,L,s_,a,b) in enumerate(keep):
    y=whoosh.make(L,s_,a,b,i)*10**((-26.5+8*s_)/20); i0=int((t-.52*L)*SR); j=max(0,-i0); y=y[j:]; i0=max(0,i0); e=min(len(y),N-i0)
    if e>0: wh[i0:i0+e]+=y[:e]
mt=pl.Meter(SR); 
subprocess.run(['ffmpeg','-v','error','-y','-i',O+v+'.wav','-ar',str(SR),'-ac','1','-c:a','pcm_f32le','/tmp/'+v+'.wav'],check=True); x,_=sf.read('/tmp/'+v+'.wav'); x=np.pad(x,(0,max(0,N-len(x))))[:N]; x=sosfilt(butter(2,75,'hp',fs=SR,output='sos'),x); x=x+.14*sosfilt(butter(1,2800,'hp',fs=SR,output='sos'),x)
# even loudness every ~12 s so no take sticks out
c=np.arange(0,N,SR*6); L_=np.array([mt.integrated_loudness(x[max(0,i-SR*7):i+SR*7]) for i in c]); med=np.median(L_[np.isfinite(L_)]); g=np.clip(med-L_,-3,3); g[~np.isfinite(L_)]=0; x*=10**(np.interp(np.arange(N),c,g)/20)
x*=10**((-17.-mt.integrated_loudness(x))/20); g=np.minimum(1,.74/np.maximum(maximum_filter1d(np.abs(x),int(.012*SR)),1e-6)); x=np.clip(x*uniform_filter1d(g,int(.012*SR)),-.82,.82); vo=np.stack([x,x],1)
mu,_=sf.read(O+v+'_music.wav'); mu=np.pad(mu,((0,max(0,N-len(mu))),(0,0)))[:N]; mu*=10**((-35.5-mt.integrated_loudness(mu))/20)
en=np.convolve(np.abs(x)[::50],np.ones(110)/110,'same'); en=np.interp(np.arange(N),np.arange(len(en))*50,en); talk=np.clip(en/.04,0,1)[:,None]
mix=vo+mu*(1.3-.35*talk)+(fx+wh)*(1.-.25*talk); pk=np.abs(mix).max(); mix*=min(1,.86/pk); mix[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR))[:,None]; sf.write(O+v+'_mix.wav',mix.astype(np.float32),SR,subtype='PCM_24')
print(v,round(DUR,1),'LUFS',round(mt.integrated_loudness(mix),1),'pico',round(20*np.log10(np.abs(mix).max()),1),'música',round(mt.integrated_loudness(mu),1),'whooshes',len(keep),'fx',ns,'faltan',miss,'sin sincronía',set(F.miss))
