# mezcla3.py: voz + efectos + musica de PLANETAS v3 -> mezcla_en.flac / mezcla_es.flac (misma duracion exacta)
import json,re,sys,subprocess as S,numpy as np,soundfile as sf,warnings,os
warnings.filterwarnings('ignore');SR=48000;TMP='/dev/shm/pla3/mz/';os.makedirs(TMP,exist_ok=True)
D=json.load(open('linea.json'));LI=D['L'];L=[l for l in LI if l];G=json.load(open('lin.json'));N=round(D['dur']*SR);C=json.load(open('voz/cortes4.json'));SC={s['id']:s for s in D['SC']}
M=open('mezcla.py').read();db=lambda x:10**(x/20)
from scipy.signal import butter,sosfilt,resample_poly,resample
from scipy.ndimage import minimum_filter1d,uniform_filter1d
import pyloudnorm as pn
exec(M[M.index('class Med'):M.index('for n,(f,a,b,off)')])
hp=butter(2,75,'high',fs=SR,output='sos')
def voz(lg):
    v=np.zeros(N,np.float32);RM={}
    for l in L:
        i=str(l['i'])
        if i in C[lg]:
            z,_=sf.read(f'voz/{lg}/{i}.wav',dtype='float32',start=max(0,round(C[lg][i]['v0']*SR)),stop=round(C[lg][i]['v1']*SR));p=uniform_filter1d(z.astype(np.float64)**2,int(.1*SR));RM[i]=10*np.log10(p[p>p.max()*.03].mean()+1e-12)
    me=np.median(list(RM.values()));print(lg,'nivel por frase: mediana %.1f, min %.1f, max %.1f'%(me,min(RM.values()),max(RM.values())))
    for l in L:
        i=str(l['i'])
        if i not in C[lg]:continue
        q=C[lg][i];z,_=sf.read(f'voz/{lg}/{i}.wav',dtype='float32',start=max(0,round((q['v0']-.03)*SR)),stop=round((q['v1']+.08)*SR))
        if lg=='es' and l['es']>1.004:
            sf.write(TMP+'a.wav',z,SR);S.run(['ffmpeg','-v','error','-y','-i',TMP+'a.wav','-af',f"atempo={l['es']}",TMP+'b.wav'],check=True);z,_=sf.read(TMP+'b.wav',dtype='float32')
        z=z*np.float32(db(np.clip(me-RM[i],-7,6)*.8));k=int(.008*SR);z=z.copy();z[:k]*=np.linspace(0,1,k);z[-k:]*=np.linspace(1,0,k)
        a=max(0,round((l['t0']-.03)*SR));z=z[:N-a];v[a:a+len(z)]+=z
    return sosfilt(hp.astype(np.float32),v).astype(np.float32)
# ---------- musica: (pista, escena, segundo)
ML='/dev/shm/pla3/mus/'
P=[('Going_Bananas.mp3','h1',0),('Managing_Mischief.mp3','h2',0),('Busybody.mp3','h4',0),('Stereotype_News.mp3','p1',0),('Lurking_Sloth.mp3','p2',0),('Silly_Boy.mp3','n1',0),('Slice_of_Life.mp3','e1',0),('Lurking_Sloth.mp3','e2',40),
('Comic_Game_Loop_-_Mischief.mp3','m1',0),('Wisdom.mp3','m2',0),('Going_Bananas.mp3','j1',50),('Busybody.mp3','y1',30),('Silly_Boy.mp3','y2',40),('Funshine.mp3','t1',4),('Slice_of_Life.mp3','t2',40),('Managing_Mischief.mp3','v1',50),('Funshine.mp3','a1',60),('Stereotype_News.mp3','a2',40),('Heroic_Age.mp3','a3',10),('Going_Bananas.mp3','z1',0)]
PM=[(f,SC[k]['t0'] if k!='h1' else 0,SC[P[i+1][1]]['t0'] if i+1<len(P) else D['dur'],off) for i,(f,k,off) in enumerate(P)]
MUS=np.zeros((N,2),np.float32);MD=-37.6
m=Med()
exec(M[M.index('for n,(f,a,b,off)'):M.index('# ---------- efectos')].replace('seco=n==ult-1','seco=False'))
# ---------- efectos
B='/home/claude/frb/nv/sfx/';SFX=np.zeros((N,2),np.float32)
ef=M[M.index('FX={};B='):M.index('pl=[]\nfor x,g')].replace("f'sfx/{n}.flac'","f'/home/claude/ind/sfx/{n}.flac'");exec(ef)
cont=json.load(open('aterrizajes.json')) # [t, escena, pais, radio angular]
ult=-9
for t,s,k,r in cont:
    if t<0 or t-ult<(.16 if r<.12 else .08):continue
    ult=t;big=r>.45
    if r<.05:pon('pop_in',t,-38,ton=1.15+.25*((hash(k)%7)/7),dur=.18,fo=.06)
    elif r<.16:pon('pop_in',t,-35,ton=.85+.3*((ord(k[0])*7+ord(k[1]))%9)/9,dur=.25,fo=.08)
    elif not big:pon('dodge_catch',t,-32,ton=.9+.02*(ord(k[0])%8),dur=.5)
    else:pon('impact_big',t-.02,-25,dur=1.2,fo=.5)
W_=lambda i,w:next((x[1] for x in L[i]['w'] if x[0].lower().startswith(w)),LI[i]['t0'])
for e in D['EV']:
    f,a,t=e['f'],e['a'],e['t'];l=LI[e['i']]
    if f=='rebota':pon('whoosh_passby',e['t1']-.5,-32,dur=.7,fo=.2);pon('impact_punch',e['t1'],-26);pon('boing',e['t1']+.05,-31)
    if f=='cae':pon('whoosh_heavy',e['t1']-.75,-31,dur=.8,fo=.15)
    if f=='vacia':pon('whoosh_heavy',t,-30,dur=1.2,fo=.4);pon('whoosh_fast',t+.15,-34)
    if f=='sello':pon('baton_slap',t+(float(a[1]) if len(a)>1 else 0)+.14,-28);pon('sub_drop',t+(float(a[1]) if len(a)>1 else 0)+.14,-32,dur=.8,fo=.4)
    if f=='titulo':pon('whoosh_fast',t+.05,-32);pon('impact_punch',t+.3,-32)
    if f=='record':pon('crowd_cheer',max(t,l['t0'])+.6,-35,dur=2.6,fo=.9);pon('flag_gun_pop',max(t,l['t0'])+.6,-32)
    if f=='num':pon('trophy_shine',l['t0']+(float(a[2]) if len(a)>2 else 0)+.05,-35)
    if f=='total':pon('crowd_roar',l['t0']+.5,-31,dur=4,fo=1.2);pon('fireworks',l['t0']+1,-34,dur=3,fo=.8)
    if f=='tiembla':pon('roca',t,-35,dur=3.4,fo=.5,lazo=True)
    if f=='gafas':pon('trophy_shine',t+.15,-34)
    if f=='regla':pon('pop_in',t+.15,-31);pon('whoosh_fast',t,-34)
    if f=='dobla':pon('boing',t+l['d'],-31)
    if f=='foto':pon('camera_flashes',t+l['d']*.62,-31,dur=.5)
    if f=='seis':[pon('pop_in',t+j*.28+.05,-33,ton=1+.06*j) for j in range(6)] if not a else pon('trophy_shine',t+.1,-33)
    if f=='tres':[pon('whoosh_passby',t+2+j*.35,-34) for j in range(3)]
    if f=='versus':pon('whoosh_fast',t,-32);pon('whoosh_fast',t+.9,-32);pon('impact_punch',t+2.0,-31)
    if f=='meanwhile':pon('pop_in',t,-33)
    if f=='hueco':pon('heartbeat_loop',t,-33,dur=l['d'],fo=.4,lazo=True)
    if f=='astros':[pon('pop_in',t+.1+j*.16,-34,ton=1.2-.06*j) for j in range(6)]
    if f=='pregunta':pon('trophy_shine',t+.5,-33);[pon('pop_in',t+.1+j*.16,-36,ton=1.2-.06*j) for j in range(6)]
# gags de suelo
GS={'maletas:us':[('pop_in',.1+j*.13,-35,dict(ton=.8+.05*(j%4))) for j in range(8)],'cohetes:fuego':[('roca',0,-34,dict(dur=3.2,fo=.5,lazo=True)),('whoosh_heavy',2.0,-26)],'termo:-230':[('hielo',.15,-31)],'termo:-180':[('hielo',.15,-31)],'termo:430':[('scoreboard_beep',.1,-35),('sarten',.3,-35,dict(dur=2,fo=.5))],'termo:465':[('scoreboard_beep',.1,-35)],
'hielo:ca':[('hielo',.02,-29)],'hielo:gb':[('hielo',.02,-29)],'orbita':[('pop_in',.1,-32)],'tarta':[('pop_in',.05,-32),('hielo',.8,-33)],'tarta:muerde':[('impact_punch',.14,-27)],'pantalla':[('pop_in',.1,-32),('whoosh_passby',.6,-36)],'barba':[('boing',.05,-33)],'corte':[('pop_in',.5,-32),('pop_in',1.35,-32,dict(ton=1.2))],'toalla':[('volley_net',.55,-32),('pop_in',.85,-33)],
'grieta:1':[('island_crack',.05,-32)],'grieta:2':[('boing',.1,-31),('impact_big',.9,-25),('mud_squelch',.95,-30)],'luz':[('trophy_shine',.05,-34)],'luz:2':[('sub_drop',.4,-29,dict(dur=1.6,fo=.7)),('crowd_gasp',.8,-36)],'mudo':[],'noche':[('sub_drop',.02,-32,dict(dur=1,fo=.5))],'luna2':[('pop_in',.1,-33)],'cama':[('volley_net',.1,-34)],
'ciento':[('pop_in',.9+j*.11,-37,dict(ton=.9+.03*j)) for j in range(12)]+[('impact_punch',1.65,-32)],'playa':[('pop_in',.15,-33)],'caen':[('slowmo_whoosh',0,-30),('whoosh_heavy',1.2,-32),('whoosh_heavy',2.6,-32)],'siesta:fuego':[('sarten',0,-32,dict(dur=3,fo=.6)),('whoosh_fast',.02,-32)],'moreno':[('trophy_shine',.1,-31)],'manta':[('volley_net',.05,-34)],
'paraguas':[('volley_net',.1,-34)],'cocina':[('sarten',1.1,-36,dict(dur=1.4,fo=.5)),('pop_in',1.15,-33)],'alas':[('pop_in',1.0,-32),('whoosh_fast',1.6,-33),('whoosh_fast',2.3,-33),('whoosh_fast',3.0,-33)],'vuelo':[('whoosh_passby',.1,-32),('whoosh_passby',1.2,-33)],'saltan':[('sarten',0,-34,dict(dur=2.2,fo=.5)),('boing',.3,-34),('boing',.9,-34,dict(ton=1.15)),('boing',1.5,-34,dict(ton=.9))],'aplasta':[('rope_strain',.1,-31),('mud_squelch',.4,-30)],
'volcan':[('pop_in',.95,-32),('roca',1.3,-35,dict(dur=.9,fo=.3))],'muro:1':[],'muro:2':[('tornado',.3,-29,dict(dur=3.2,fo=.8)),('whoosh_heavy',.7,-29)],'salto':[('boing',.02,-31),('boing',1.95,-32,dict(ton=1.1))],'patatas:1':[('pop_in',.1,-31)],'patatas:2':[('pop_in',.05+j*.07,-34,dict(ton=.9+.04*j)) for j in range(8)],'patatas:3':[('roca',.2,-34,dict(dur=1.8,fo=.5))]+[('dodge_catch',.3+j*.16,-35,dict(ton=.9+.03*j)) for j in range(8)]}
def amb(n,a,b,g,**k):pon(n,a,g,dur=b-a,fi=.3,fo=.4,lazo=True,**k)
for s in G['S']:
    q=SC[s['id']];vis=set()
    if s['k']=='suelo':
        for i in s['l']:
            for f in LI[i]['fx'] if 'fx' in LI[i] else G['L'][i]['fx']:
                if f[0]!='*' or f in vis:continue
                vis.add(f);n=f[1:]
                for z in GS.get(n,[]):pon(z[0],LI[i]['s0']+z[1],z[2],**(z[3] if len(z)>3 else {}))
                if n=='vuelo:choque':pon('impact_big',LI[i]['t0']+LI[i]['d']*.8+.3,-24);pon('island_crack',LI[i]['t0']+LI[i]['d']*.8+.32,-30)
    if s['id'] in('p2','y3'):amb('ventisca',q['t0'],q['t1'],-42)
    if s['id']=='e3':amb('olas',q['t0'],q['t1'],-42)
    if s['id']=='t2':amb('sarten',q['t0'],q['t1'],-45)
    if s['id']=='n1':amb('coche',q['t0'],q['t1'],-44)
    if s['id']=='a2':amb('tornado',LI[s['l'][1]]['s0'],q['t1'],-42)
for a in D['SC'][1:]:pon('whoosh_fast',a['t0']-.17,-31,ton=1+.1*(len(a['id'])%3))
co={'p1':1.5,'y1':1.3,'a1':1.9,'m1':1.5}
for e in D['EV']:
    if e['f']=='titulo' and e['s'] in co:pon('pop_in',e['t']+co[e['s']],-31)
    if e['f']=='todos':[pon('baton_slap',e['t']+j*.5,-32) for j in range(3)]
ub=-9
for l in L:
    g=G['L'][l['i']]
    if g['c'] in('N',) or l['t0']-ub<5:continue
    if g['f'] in('furious','shock','scared'):pon('dodge_catch',l['s0']+.02,-33,ton=.85);ub=l['t0']
    elif g['f'] in('laugh','love','happy'):pon('boing',l['s0']+.03,-37,ton=1.3);ub=l['t0']
# silencio real en la Luna (chiste del sonido)
mu=next(l for l in L if G['L'][l['i']]['t']=='x');a,b=round(mu['t0']*SR),round((mu['t0']+1.7)*SR);k=int(.05*SR);h=np.ones(N,np.float32);h[a:b]=0;h[a-k:a]=np.linspace(1,0,k);h[b:b+k]=np.linspace(0,1,k);MUS*=h[:,None];SFX*=h[:,None]
import gc
fu=M[M.index('def limita'):M.index('g=-14-m')]
np.save(TMP+'s.npy',SFX.astype(np.float16));del SFX;FX.clear();gc.collect()
m=Med();lm=m.integrated_loudness(MUS)
def lim(X,c):
    p=np.zeros(N,np.float32);Q=SR*10;o=64
    for h in(0,1):
        for i in range(0,N,Q):
            a=max(0,i-o);b=min(N,i+Q+o);u=np.abs(resample_poly(X[a:b,h],4,1)).reshape(-1,4).max(1)[i-a:i-a+min(Q,N-i)];p[i:i+len(u)]=np.maximum(p[i:i+len(u)],u)
    np.maximum(p,1e-9,out=p);g=np.minimum(np.float32(1),np.float32(c)/p);del p;w=int(.006*SR);return uniform_filter1d(minimum_filter1d(g,2*w+1),w)
for lg in('en','es'):
    v=voz(lg);v*=np.float32(db(-18-m.integrated_loudness(v)))
    e=np.sqrt(uniform_filter1d(v**2,int(.05*SR)));act=uniform_filter1d((e>db(-38)).astype(np.float32),int(.12*SR));del e
    X=np.load(TMP+'s.npy').astype(np.float32);X*=np.power(np.float32(10),act*np.float32(-.25))[:,None];del act
    r=np.sqrt(np.maximum(uniform_filter1d((X[:,0]**2+X[:,1]**2)/2,int(.1*SR)),1e-12));np.minimum(np.float32(1),np.float32(db(-23))/r,out=r);X*=r[:,None];del r
    X+=MUS;X+=v[:,None];del v;gc.collect();g=-14-m.integrated_loudness(X)
    for _ in range(3):
        X*=np.float32(db(g));G_=lim(X,db(-2.0));X*=G_[:,None];fin=m.integrated_loudness(X);mx=-20*np.log10(G_.min());ac=100*(G_<.89).mean();del G_;print(lg,'paso',round(fin,2),round(float(mx),1),round(float(ac),2));g=-14-fin
        if abs(g)<.04:break
    sf.write(f'/dev/shm/pla3/mz4_{lg}.flac',X,SR,subtype='PCM_16')
    print(lg,'voz -18 | musica %.1f (dif %.1f dB) | final %.2f LUFS | efectos %d | %.3f s'%(lm,-18-lm,fin,len(LOG),len(X)/SR),flush=True);del X;gc.collect()
