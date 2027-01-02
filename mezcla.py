# mezcla.py: voz + efectos + musica -> mezcla.flac / mezcla.m4a (duracion exacta de linea.json). ~40 s
import json,re,sys,subprocess as S,numpy as np,soundfile as sf,pyloudnorm as pn,warnings,os
from scipy.signal import butter,sosfilt,resample_poly,resample
from scipy.ndimage import minimum_filter1d,uniform_filter1d
warnings.filterwarnings('ignore');SR=48000
D=json.load(open('linea.json'));LL=D['L'];N=round(D['dur']*SR);J=json.load(open('voz/cortes.json'))
G=json.loads(S.run(['node','-e',"import('./guion.mjs').then(m=>console.log(JSON.stringify(m.LIN)))"],capture_output=True,text=True).stdout)
db=lambda x:10**(x/20)
VOZ=np.zeros(N,np.float32);MUS=np.zeros((N,2),np.float32);SFX=np.zeros((N,2),np.float32)
for x in LL:
    if str(x['id']) not in J:continue
    z,_=sf.read(f"voz/l/{x['id']}.wav",dtype='float32');a=round((x['t0']-J[str(x['id'])]['v0'])*SR);k=max(0,-a);a+=k;z=z[k:][:N-a];VOZ[a:a+len(z)]+=z
hp=butter(2,75,'high',fs=SR,output='sos');VOZ=sosfilt(hp,VOZ).astype(np.float32)
# ---------- musica
ML='/mnt/user-data/outputs/music_lib/'
ESC=json.load(open('esc.json'));e0={e['id']:LL[e['l'][0]]['s0'] for e in ESC}
# (pista, escena donde empieza, segundo de la pista)
_P=[('freepd/Lurking Sloth.mp3','night',0),('freepd/Managing Mischief.mp3','wake2',30),('freepd/Slice of Life.mp3','hole',0),('freepd/Funshine.mp3','party',4),('freepd/Silly Boy.mp3','lisboa',0),('freepd/Emotional Blockbuster 2.mp3','fado',0),('freepd/Busybody.mp3','azores',0),
('freepd/Going Bananas.mp3','plaza',0),('kevin_macleod/Mistake_the_Getaway.mp3','futbol',0),('freepd/Attic Secrets.mp3','cafe',0),('freepd/Stereotype News.mp3','lluvia',0),('kevin_macleod_historia_usa/River Valley Breakdown.mp3','pub',0),('freepd/Going Bananas.mp3','espresso',50),
('freepd/Slice of Life.mp3','hueco3',40),('freepd/Busybody.mp3','grecia',50),('kevin_macleod_historia_usa/Too Cool.mp3','bins',0),('freepd/Wisdom in the Sun.mp3','agosto',0),('kevin_macleod/Take_a_Chance.mp3','eurovision',0),
('kevin_macleod_historia_usa/Americana.mp3','turno',0),('freepd/Funshine.mp3','caja',40),('freepd/Silly Boy.mp3','viaje',40),('kevin_macleod_historia_usa/Fireflies and Stardust.mp3','canyon',0),('freepd/Hopeful.mp3','fiesta',0),
('freepd/Winter.mp3','frio',0),('freepd/Attic Secrets.mp3','carton',50),('kevin_macleod/Machinations.mp3','reunion',0),('freepd/Go On Without Me.mp3','adios',0),('kevin_macleod/Heroic_Age.mp3','empuja',10),('freepd/Funshine.mp3','home',60),('freepd/Lurking Sloth.mp3','vuelta',20),('freepd/Managing Mischief.mp3','fin',30)]
PM=[(f,e0[k],e0[_P[i+1][1]] if i+1<len(_P) else D['dur'],off) for i,(f,k,off) in enumerate(_P)]

MD=float(os.environ.get('MUS','-37.6')) # voz a -18
class Med: # LUFS (BS.1770) por canal y por trozos, sin copias grandes
    def __init__(s):s.f=[(q.b,q.a) for q in pn.Meter(SR)._filters.values()]
    def integrated_loudness(s,X):
        from scipy.signal import lfilter
        X=X[:,None] if X.ndim==1 else X;h=SR//10;E=0
        for c in range(X.shape[1]):
            zi=[np.zeros(max(len(b),len(a))-1) for b,a in s.f];o=[]
            for i in range(0,len(X)//h*h,h*600):
                y=X[i:min(i+h*600,len(X)//h*h),c].astype(np.float64)
                for k,(b,a) in enumerate(s.f):y,zi[k]=lfilter(b,a,y,zi=zi[k])
                o.append((y.reshape(-1,h)**2).mean(1))
            E=E+np.concatenate(o)
        e=np.convolve(E,np.ones(4)/4,'valid');l=-.691+10*np.log10(e+1e-12);e=e[l>-70];g=-.691+10*np.log10(e.mean())-10;e=e[-.691+10*np.log10(e)>g];return -.691+10*np.log10(e.mean())
m=Med()
for n,(f,a,b,off) in enumerate(PM):
    ult=len(PM)-1;seco=n==ult-1;fi=.35 if n not in(0,ult) else .25;ini=max(0,a-(.3 if 0<n<ult else 0));fin=min(D['dur'],b+(0 if seco or n==ult else .3))
    y=np.frombuffer(S.run(['ffmpeg','-v','error','-ss',str(off),'-t',str(fin-ini+.2),'-i',ML+f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
    q=round((fin-ini)*SR);y=np.concatenate([y]*(1+q//max(1,len(y)))) if len(y)<q-SR//2 else y;(print('bucle',f,round(len(y)/SR),round(fin-ini)) if 0 else None);y=np.pad(y[:q],((0,max(0,q-len(y))),(0,0))).astype(np.float64)
    r=np.sqrt(uniform_filter1d((y**2).mean(1),6*SR,mode='nearest')+1e-9);me=np.median(r);y*=np.clip(me/r,.4,2.2)[:,None]**.8  # nivel parejo
    y*=db(MD-m.integrated_loudness(y));e=np.ones(q);k=int(fi*SR);e[:k]=np.sin(np.linspace(0,np.pi/2,k))
    k=int((.05 if seco else 1.3 if n==ult else .6)*SR);e[-k:]*=np.cos(np.linspace(0,np.pi/2,k));i=round(ini*SR);q=min(q,N-i);MUS[i:i+q]+=(y*e[:,None])[:q].astype(np.float32)
# ---------- efectos
FX={};B='/home/claude/frb/nv/sfx/'
def fx(n):
    if n not in FX:
        p=f'sfx/{n}.flac' if os.path.exists(f'sfx/{n}.flac') else B+n+'.flac';y,sr=sf.read(p,always_2d=True)
        if sr!=SR:y=resample_poly(y,SR,sr)
        if y.shape[1]==1:y=np.repeat(y,2,1)
        y=sosfilt(butter(2,[45,11000 if n in('tornado','tren','coche','roca','sarten') else 15000],'band',fs=SR,output='sos'),y,axis=0)
        e=np.sqrt(uniform_filter1d((y**2).mean(1),int(.12*SR))+1e-12);FX[n]=y/e.max()
    return FX[n]
LOG=[]
def pon(n,t,g=-31,dur=None,fi=.004,fo=.12,pan=0,ton=1.0,lazo=False,ini=0):
    """g = nivel maximo (dBFS RMS corto) antes de masterizar; la voz va a unos -18"""
    y=fx(n)[int(ini*SR):]
    if ton!=1:y=resample(y,int(len(y)/ton)) if len(y)<12*SR else y
    if dur:
        q=int(dur*SR)
        if lazo and len(y)<q:
            o=y;x=int(.5*SR);w=np.linspace(0,1,x)[:,None]
            while len(o)<q:o=np.concatenate([o[:-x],o[-x:]*np.sqrt(1-w)+y[:x]*np.sqrt(w),y[x:]])
            y=o
        y=y[:q]
    y=y.copy();k=min(len(y)//2,max(2,int(fi*SR)));y[:k]*=np.linspace(0,1,k)[:,None];k=min(len(y)//2,int(fo*SR));y[-k:]*=np.linspace(1,0,k)[:,None]
    y=y*db(g)*np.array([min(1,1-pan),min(1,1+pan)]);i=max(0,round(t*SR));y=y[:N-i];SFX[i:i+len(y)]+=y.astype(np.float32);LOG.append((round(t,2),n,g))
pl=[]
for x,g in zip(LL,G):
    n=len(g['sh']);co=[x['s0']]+[x['s0']+(min(x['s1'],x['t1']+.5)-x['s0'])*k/n for k in range(1,n)]+[x['s1']]
    for k,s in enumerate(g['sh']):pl.append((x['id'],k,co[k],co[k+1],s,g['e'],g['sp']))
BG={e['n']:e['bg'] for e in ESC};EI={e['n']:e['id'] for e in ESC}
def amb(cond,n,g,**kw):
    r=[]
    for p in pl:
        if cond(p):
            if r and p[2]-r[-1][1]<.6:r[-1][1]=p[3]
            else:r.append([p[2],p[3]])
    for a,b in r:pon(n,a,g,dur=b-a+.25,fi=.25,fo=.35,lazo=True,**kw)
e_=lambda p:EI[p[5]]
amb(lambda p:BG[p[5]] in('map:hole','map:holesea','bg:beach_south'),'olas',-40)
amb(lambda p:'~snow' in p[4] or 'eusnow' in BG[p[5]] or '*viento' in p[4],'ventisca',-40)
amb(lambda p:'*kevin' in p[4],'tornado',-38)
amb(lambda p:e_(p) in('cafe','pub','tapas','plaza','diner'),'amb_field',-46)
amb(lambda p:e_(p)=='futbol','amb_stadium',-41)
amb(lambda p:'*coche' in p[4] or '*rotonda' in p[4],'coche',-39)
amb(lambda p:'*lluvia' in p[4],'sarten',-43)
amb(lambda p:'*slide:go' in p[4] or '*slide:in' in p[4],'roca',-36)
# efecto por animacion: nombre[:arg] -> [(sonido, retraso, nivel, opciones)] al empezar ese arg
S_={'choque':[('impact_big',.02,-22),('sub_drop',.02,-29,dict(dur=1,fo=.6))],'sombrilla':[('dodge_hit',.25,-32)],'calendario':[('volley_net',.5+.35*0,-35),('volley_net',1.1,-35),('volley_net',1.7,-35)],'revela':[('whoosh_heavy',0,-29)],'regla':[('baton_slap',.3,-33)],
'estado':[('pop_in',.15,-32)],'beso':[('mud_squelch',.6,-35)],'estatua:sube':[('whoosh_heavy',.1,-31),('trophy_shine',.5,-33)],'estatua:mira':[('rope_creak',.1,-37)],'caiman:entra':[('footsteps_run_loop',.1,-38,dict(dur=1.0))],'caiman:muerde':[('dodge_catch',.35,-30),('dodge_catch',.75,-31)],'caiman:abrazo':[('boing',.2,-35)],
'hueco:los2':[('crowd_ooh',99,-60)],'megafono':[('pop_in',.1,-33)],'playaca':[('mud_squelch',.5,-35)],'playaca:hielo':[('hielo',.1,-32)],'cartelventa':[('baton_slap',.25,-32)],'chat':[('chat',.05,-30)],'chat:pt':[('chat',.05,-30)],'chat:gb':[('chat',.05,-31,dict(ton=1.1))],'chat:us':[('chat',.05,-31,dict(ton=.93))],
'piernas':[('boing',.15,-34)],'tranvia:entra':[('campana',.1,-33,dict(dur=1.1,fo=.5)),('tren',.1,-37,dict(dur=1.6,fo=.5))],'tranvia:sale':[('campana',.1,-34,dict(dur=.9,fo=.5)),('tren',.2,-38,dict(dur=1.4,fo=.5))],'pastel:uno':[('trophy_shine',.2,-34)],'pastel:come':[('dodge_catch',.3,-35),('trophy_shine',.9,-32)],'pastel:bandeja':[('pop_in',.1,-33)],'pastel:vacio':[('pop_in',.1,-35)],
'azores:clavadas':[('boing',.3,-34)],'azores:abuela':[('pop_in',.1,-33)],'reloj22':[('campana',.1,-35,dict(dur=1,fo=.5))],'bebe':[('baton_slap',.5,-36),('baton_slap',.8,-36)],'tapas:1':[('pop_in',.2,-34)],'tapas:40':[('dodge_throw',.1,-34),('dodge_catch',.35,-35),('dodge_throw',.6,-34),('dodge_catch',.85,-35),('dodge_throw',1.1,-34),('dodge_catch',1.35,-35),('dodge_catch',1.8,-34)],'tapas:monte':[('rope_creak',.3,-37)],
'persiana':[('roca',.1,-36,dict(dur=.5,fo=.1)),('impact_punch',.5,-34)],'hamaca':[('rope_creak',.3,-36)],'tomates':[('mud_squelch',.1,-31),('mud_squelch',.5,-32,dict(ton=1.15)),('mud_squelch',.95,-31,dict(ton=.9)),('mud_squelch',1.4,-32)],'balon:rueda':[('volley_bump',.3,-34)],'balon:toque':[('volley_bump',.2,-34),('volley_bump',.7,-34),('volley_bump',1.2,-34)],'balon:gol':[('volley_spike',.05,-28),('volley_net',.35,-30),('crowd_roar',.4,-30,dict(dur=3.6,fo=1))],'balon:libro':[('volley_net',.2,-36)],'confeti':[('flag_gun_pop',.1,-33)],
'ticket:4':[('moneda',.15,-31)],'ticket:1':[('moneda',.15,-31,dict(ton=1.1))],'tuberia':[('mud_squelch',.3,-36)],'quesos':[('trophy_shine',.2,-35)],'quesos:vivo':[('mud_squelch',.3,-36)],'spray:lata':[('trophy_shine',.2,-34)],'spray':[('hielo',.2,-38,dict(dur=.5,fo=.2))],'spray:prueba':[('hielo',.2,-36,dict(dur=.5,fo=.2)),('trophy_shine',1.7,-32)],'spray:vacio':[('dodge_whiff',.3,-34),('dodge_whiff',.8,-34)],
'pancarta':[('whoosh_fast',.1,-34)],'pancarta:blanco':[('whoosh_fast',.4,-34)],'torre':[('camera_flashes',.2,-35)],'rotonda:3':[('record_scratch',.05,-33)],'paraguas':[('volley_net',.1,-36)],'coche:izq':[('buzzer',.4,-38,dict(dur=.5,fo=.2)),('whoosh_passby',.6,-31)],'coche:turbo':[('whoosh_passby',.1,-28),('riser',0,-35,dict(dur=1.6,fo=.3))],'cartera':[('moneda',.3,-34)],'puente:desierto':[('pop_in',.1,-33)],
'jarras:1':[('moneda',.3,-35)],'jarras:fiesta':[('crowd_cheer',.1,-36,dict(dur=2.4,fo=.8))],'jarras:dia':[('record_scratch',.02,-34)],'taza:turbo':[('riser',0,-34,dict(dur=2,fo=.3))],'taza:turbo2':[('whoosh_passby',.2,-31),('whoosh_passby',.8,-32,dict(ton=1.1)),('whoosh_passby',1.4,-32)],'reloj1101':[('impact_punch',.35,-31)],'olla':[('sarten',0,-39,dict(dur=2.4,fo=.5))],'espagueti:dobla':[('rope_strain',.3,-35)],'espagueti:roto':[('island_crack',.02,-28)],'pizza:caja':[('whoosh_fast',.05,-33)],'pizza:abre':[('sub_drop',.05,-30,dict(dur=1.4,fo=.6))],
'pisa:empuja':[('rope_strain',.2,-34),('roca',.3,-34,dict(dur=1.1,fo=.3))],'pisa:recta':[('trophy_shine',.05,-32)],'pisa:vuelve':[('roca',.2,-34,dict(dur=1,fo=.3))],'columna':[('sand_land',.5,-33)],'antorcha':[('whoosh_fast',.1,-34)],'yogur':[('trophy_shine',.1,-32)],'nubes':[('pop_in',.2,-34),('pop_in',1.5,-34),('pop_in',3.0,-34)],'bins':[('pop_in',.1,-34),('pop_in',.3,-34,dict(ton=1.1)),('pop_in',.5,-34,dict(ton=1.2))],'bins:alarma':[('buzzer',.05,-33,dict(dur=1.0,fo=.3))],
'bicis:timbre':[('campana',.1,-36,dict(dur=.4,fo=.2,ton=1.6)),('campana',.5,-35,dict(dur=.4,fo=.2,ton=1.7))],'bicis:mil':[('campana',.05,-34,dict(dur=.4,fo=.2,ton=1.6)),('impact_punch',.35,-30),('impact_punch',.8,-31),('impact_punch',1.3,-31),('whoosh_passby',.1,-30),('whoosh_passby',.9,-31)],'patatas:abre':[('hielo',.2,-31,dict(dur=.7,fo=.2))],'patatas:lento':[('hielo',.3,-38,dict(dur=.8,fo=.3,ton=.8))],'patatas:crunch':[('island_crack',.35,-28),('sub_drop',.4,-31,dict(dur=1,fo=.5))],'panel:tarde':[('scoreboard_beep',.1,-35)],
'cerrado':[('baton_slap',.3,-36),('baton_slap',.6,-36),('baton_slap',.9,-36)],'telefono':[('chat',.05,-34)],'correo':[('chat',.15,-32)],'correo:rompe':[('impact_punch',.2,-29)],'aguila':[('whoosh_heavy',.1,-32),('fireworks',.5,-36,dict(dur=2,fo=.6))],'cero':[('scoreboard_beep',.2,-35),('impact_punch',.7,-31)],
'vaso:cubo':[('impact_big',.3,-25)],'vaso:rellena':[('sarten',.1,-37,dict(dur=1.6,fo=.5)),('mud_squelch',.8,-36)],'carrito':[('whoosh_passby',.1,-29),('record_scratch',1.2,-35)],'recibo':[('volley_net',.2,-36)],'propina':[('chat',.1,-33)],'bus:entra':[('coche',0,-35,dict(dur=1.2,fo=.4)),('hielo',1.0,-37,dict(dur=.4,fo=.2))],'bus:fotos':[('camera_flashes',.05,-33),('crowd_cheer',.2,-37,dict(dur=2,fo=.7))],'vasorojo':[('trophy_shine',.05,-32)],'ventanilla':[('campana',.2,-36,dict(dur=.5,fo=.3))],'ventanilla:cinta':[('pop_in',.3,-34),('pop_in',.9,-34),('pop_in',1.5,-34),('pop_in',2.1,-34),('campana',2.8,-34,dict(dur=.8,fo=.4))],'torrevegas':[('trophy_shine',.3,-33)],
'kevin:roba':[('dodge_catch',.3,-31)],'kevin:suelta':[('impact_punch',1.9,-32)],'artificio':[('fireworks',.1,-34,dict(dur=3,fo=.8))],'tarta':[('pop_in',.1,-33)],'tehielo':[('hielo',.2,-33)],'siestahielo':[('hielo',.2,-34,dict(ton=1.1))],'golfo:2':[('impact_big',.3,-28)],'miradas':[('sub_drop',.05,-33,dict(dur=1.2,fo=.6))],'aprieta':[('rope_strain',.2,-35)],'aguacates':[('mud_squelch',.5,-38)],'aguacates:lluvia':[('pop_in',.2,-34),('pop_in',.5,-34),('pop_in',.9,-34)],'carton:saca':[('pop_in',.2,-33)],'carton:vuela':[('whoosh_heavy',.15,-29),('mud_squelch',1.4,-29)],
'pergamino':[('volley_net',.3,-34)],'sierra':[('rope_strain',.3,-36)],'silbato':[('whistle',.5,-34,dict(dur=.7,fo=.2))],'kevinempuja':[('tornado',0,-30,dict(dur=2,fo=.4)),('impact_big',.6,-29)],'slide:vuelve':[('whoosh_passby',.05,-27),('roca',.1,-32,dict(dur=1.8,fo=.5))],'aterriza':[('impact_big',.05,-24)],'alaskaventana':[('pop_in',.1,-33)],'huecopt:flecha':[('scoreboard_beep',.2,-35)],'final':[('pop_in',.2,-32),('pop_in',.7,-33,dict(ton=1.1)),('trophy_shine',1.3,-33)]}
WH=['whoosh_fast','whoosh_passby','dodge_throw','dodge_whiff'];wi=0;ant={};ue=None;uw=-9;uh=-9
for i,k,a,b,s,e,sp in pl:
    if e!=ue:
        if ue is not None:pon(WH[wi%4],a-.06,-35,ton=[1,1.1,.92][wi%3]);wi+=1;uw=a
        ant={};ue=e
    hoy={}
    for m_ in re.finditer(r'[*](\w+)(?::(\w+))?',s):
        n_,ar=m_.group(1),m_.group(2) or '';hoy[n_]=ar
        if ant.get(n_)==ar:continue
        for q in S_.get(n_+':'+ar if ar else n_,[]):
            if a+q[1]<b+1.2:pon(q[0],a+q[1],q[2],**(q[3] if len(q)>3 else {}))
    ant=hoy
    if re.search(r'\w\w<[lru]',s):pon('pop_in',a+.1,-33)
    if '~burst' in s:pon('impact_punch',a,-30,ton=[1,.9,1.1][i%3])
    if '~dark' in s:pon('sub_drop',a,-33,dur=1.5,fo=.7)
    if '!faint' in s:pon('sand_land',a+(b-a)*.45+.45,-30)
    if '!hop' in s and a-uh>11:pon('boing',a+.1,-36,ton=[1,1.2,.88][i%3]);uh=a

# la voz aparta un poco los efectos
v=np.sqrt(uniform_filter1d(VOZ**2,int(.05*SR)));act=uniform_filter1d((v>db(-38)).astype(np.float32),int(.12*SR));SFX*=db(-5*act)[:,None].astype(np.float32)
# tope por ventana: los efectos nunca pasan de -23 dBFS RMS corto (voz a -18), ni aunque coincidan varios
r=np.sqrt(uniform_filter1d((SFX[:,0]**2+SFX[:,1]**2)/2,int(.1*SR))+1e-12);SFX*=np.minimum(1,db(-23)/r)[:,None].astype(np.float32)
lv=m.integrated_loudness(VOZ);lm=m.integrated_loudness(MUS)
np.save('/dev/shm/e2/vm.npy',np.stack([VOZ[::3],MUS.mean(1)[::3],SFX.mean(1)[::3]]).astype(np.float16))
SFX+=MUS;del MUS;SFX+=VOZ[:,None];X=SFX
def limita(X,c):
    p=np.zeros(N)
    p=p.astype(np.float32);Q=SR*20;o=64
    for h in(0,1):
        for i in range(0,N,Q):
            a=max(0,i-o);b=min(N,i+Q+o);u=np.abs(resample_poly(X[a:b,h],4,1)).reshape(-1,4).max(1)[i-a:i-a+min(Q,N-i)];p[i:i+len(u)]=np.maximum(p[i:i+len(u)],u)
    g=np.minimum(1,c/np.maximum(p,1e-9));w=int(.006*SR);g=uniform_filter1d(minimum_filter1d(g,2*w+1),w);g=g.astype(np.float32);return X*g[:,None],g
g=-14-m.integrated_loudness(X)
for _ in range(3):Y,lg=limita(X*np.float32(db(g)),db(-2.0));g+=-14-m.integrated_loudness(Y)
Y,lg=limita(X*np.float32(db(g)),db(-2.0))
sf.write('mezcla.flac',Y,SR,subtype='PCM_24');S.run('ffmpeg -v error -y -i mezcla.flac -c:a aac -b:a 256k -movflags +faststart mezcla.m4a',shell=True,check=True)
print('voz LUFS %.1f musica %.1f -> diferencia %.1f dB | LUFS final %.2f | limitador max %.1f dB, activo %.2f%% | efectos %d'%(lv,lm,lv-lm,m.integrated_loudness(Y),-20*np.log10(lg.min()),100*(lg<.89).mean(),len(LOG)))
json.dump(sorted(LOG),open('voz/efectos.json','w'))
