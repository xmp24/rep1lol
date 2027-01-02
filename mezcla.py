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
ML='/dev/shm/esp/mus/'
ESC=json.load(open('esc.json'));e0={e['id']:LL[e['l'][0]]['s0'] for e in ESC}
# (pista, escena donde empieza, segundo de la pista)
_P=[('flamenco.flac','salida',0),('Slice_of_Life.mp3','solo',0),('cumbia2.flac','caribe',0),('Comic_Game_Loop_-_Mischief.mp3','chile',0),('tango.flac','plata',0),('Managing_Mischief.mp3','aduana',0),
('cumbia1.flac','bus',0),('mariachi.flac','torta',0),('Busybody.mp3','cebolla',0),('mariachi2.flac','ahorita',0),('joropo.flac','arepa',0),('bossa.flac','tinto',0),('Silly_Boy.mp3','vosotros',0),('Stereotype_News.mp3','doblaje',0),('drama.flac','novela',0),('Going_Bananas.mp3','hueco1',0),
('tango.flac','asado',60),('bossa.flac','mate',58),('Funshine.mp3','futbol',0),('cumbia2.flac','faltan',74),('merengue.flac','fiesta',0),('Busybody.mp3','junio',30),('Comic_Game_Loop_-_Mischief.mp3','agosto',20),('cumbia1.flac','adios',80),('flamenco.flac','vuelta',50),('mariachi2.flac','casa',40),('flamenco.flac','casa2',90),('merengue.flac','ahora',40)]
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
amb(lambda p:e_(p) in('salida','solo','cajita','hueco1','hueco2','vuelta'),'olas',-42)
amb(lambda p:'playa_fria' in BG[p[5]],'ventisca',-40)
amb(lambda p:BG[p[5]] in('bg:mercado_mexicano','bg:calle_latina','bg:fonda_mexicana'),'amb_field',-47)
amb(lambda p:'stadium' in BG[p[5]],'amb_stadium',-41)
amb(lambda p:'*temblor' in p[4],'roca',-33)
amb(lambda p:'*guagua' in p[4],'coche',-40)
amb(lambda p:'*parrilla:2' in p[4] or '*parrilla:3' in p[4],'sarten',-40)
# efecto por animacion: nombre[:arg] -> [(sonido, retraso, nivel, opciones)] al empezar ese arg
S_={'viaje:arranca':[('island_crack',.15,-25),('roca',.2,-31,dict(dur=1.6,fo=.5))],'viaje:cruza':[('whoosh_passby',.1,-28)],'viaje:vuelve':[('whoosh_passby',.1,-29)],'titulo':[('pop_in',.3,-33),('pop_in',.5,-33,dict(ton=1.1)),('pop_in',.7,-33,dict(ton=1.2)),('trophy_shine',.95,-32)],'dosmares':[('pop_in',.1,-33),('pop_in',.35,-33,dict(ton=1.15))],
'cajita:tira':[('rope_strain',.3,-34)],'cajita:dentro':[('baton_slap',.1,-32)],'cajita:casa':[('baton_slap',.2,-34),('baton_slap',.45,-34)],'caribe:1':[('whoosh_heavy',.1,-30)],'caribe:3':[('rope_strain',.1,-32),('rope_creak',.7,-33)],'caribe:5':[('impact_big',.02,-24),('island_crack',.05,-29)],'medida':[('volley_net',.4,-34),('scoreboard_beep',1.5,-35)],'domino':[('mud_squelch',.15,-32)],'barriga':[('rope_strain',.4,-33)],'gorrilla':[('whistle',.1,-35,dict(dur=.5,fo=.2))],'chapa':[('hielo',.4,-31,dict(dur=.6,fo=.2,ton=.7))],
'tecito:fin':[('hielo',.3,-35,dict(dur=.3,fo=.1,ton=1.3))],'lampara:cuelga':[('rope_creak',.2,-34)],'lampara:cae':[('whoosh_fast',.3,-33),('hielo',.62,-26,dict(dur=.9,fo=.3)),('impact_punch',.62,-30)],'plata:llega':[('whoosh_passby',.1,-30)],'plata:clic':[('impact_big',.3,-25),('trophy_shine',.6,-33)],'plata:galicia':[('scoreboard_beep',.5,-35)],'plata:sale':[('whoosh_heavy',.4,-27),('roca',.4,-33,dict(dur=1.4,fo=.5))],'esquina':[('pop_in',.05,-33)],
'bandera':[('whoosh_fast',.1,-34)],'ventana':[('rope_creak',.1,-36),('baton_slap',.75,-33)],'papeleo':[('baton_slap',.45,-31),('baton_slap',.9,-31),('baton_slap',1.35,-31),('baton_slap',1.8,-31),('baton_slap',2.2,-31)],'oro':[('moneda',.2,-32),('moneda',1.1,-34,dict(ton=.9)),('dodge_whiff',1.5,-35)],'recibo':[('volley_net',.15,-32),('volley_net',.5,-34)],'jamon':[('trophy_shine',.15,-33)],'jamon:huele':[('trophy_shine',.1,-31),('crowd_ooh',.4,-38,dict(dur=1.5,fo=.6))],'confeti':[('flag_gun_pop',.1,-33)],
'parada':[('coche',0,-36,dict(dur=1.2,fo=.4)),('campana',1.2,-36,dict(dur=.5,fo=.3))],'asoma:mx':[('pop_in',.05,-32)],'asoma:ar':[('pop_in',.05,-32)],'asoma:uy':[('pop_in',.05,-33,dict(ton=.85))],'asoma:cl':[('pop_in',.05,-32)],'busvaso':[('mud_squelch',.2,-34),('hielo',.1,-36,dict(dur=.4,fo=.2))],'guagua:1':[('campana',.5,-35,dict(dur=.6,fo=.3))],'guagua:2':[('pop_in',.15,-34),('pop_in',.4,-34),('pop_in',.7,-34),('crowd_cheer',.3,-38,dict(dur=1.8,fo=.6))],'guagua:3':[('record_scratch',.02,-33),('boing',.3,-34)],
'torta:sale':[('whoosh_fast',.1,-34),('baton_slap',.55,-35)],'torta:vela':[('pop_in',.15,-34)],'guante':[('boing',.02,-31),('impact_punch',.22,-24)],'tortilla:es':[('baton_slap',.15,-35)],'tortilla:mx':[('trophy_shine',.1,-33)],'tortilla:come':[('dodge_catch',.1,-33),('dodge_catch',.45,-33),('dodge_catch',.8,-33),('dodge_catch',1.15,-33)],'parte:0':[('island_crack',.1,-28)],'parte:1':[('island_crack',0,-24)],'parte:2':[('impact_punch',.1,-30)],
'reloj:1':[('scoreboard_beep',1.0,-35)],'reloj:3':[('scoreboard_beep',1.0,-35,dict(ton=.8))],'ruleta':[('camera_flashes',.1,-36),('camera_flashes',1.0,-36)],'ruleta:fin':[('campana',.7,-34,dict(dur=.7,fo=.4))],'salsa:come':[('dodge_catch',.6,-33)],'salsa:sube':[('riser',.1,-33,dict(dur=1.6,fo=.2))],'salsa:fuego':[('whoosh_heavy',0,-26),('sarten',.1,-34,dict(dur=1.6,fo=.5))],'salsa:hielo':[('hielo',.05,-30,dict(dur=.8,fo=.3)),('sarten',.1,-36,dict(dur=1.2,fo=.5))],
'duelo:1':[('sub_drop',.05,-30,dict(dur=1.4,fo=.6)),('whoosh_fast',.3,-34)],'duelo:3':[('crowd_applause',.1,-38,dict(dur=1.5,fo=.6))],'copa':[('hielo',.15,-36,dict(dur=.3,fo=.1))],'copa:agua':[('mud_squelch',.3,-36)],'taza:co':[('pop_in',.1,-35)],'vinoesconde':[('whoosh_fast',.3,-34),('hielo',.75,-33,dict(dur=.5,fo=.2))],'cuenta':[('baton_slap',.1,-35)],'regalos':[('impact_punch',.42,-33),('impact_punch',.6,-34),('impact_punch',.78,-33),('impact_punch',.95,-34),('impact_punch',1.15,-33),('boing',2.1,-33)],'perro':[('pop_in',.1,-34)],'perro:corbata':[('trophy_shine',.15,-34)],'corona':[('impact_punch',.5,-31),('trophy_shine',.55,-32)],'flechas':[('dodge_throw',.05,-33),('dodge_throw',.25,-33),('dodge_throw',.45,-33)],'subtitulos':[('buzzer',.1,-38,dict(dur=.3,fo=.1)),('buzzer',1.4,-38,dict(dur=.3,fo=.1)),('buzzer',2.6,-38,dict(dur=.3,fo=.1))],
'pantalla:hasta':[('scoreboard_beep',.4,-34)],'pantalla:sayo':[('scoreboard_beep',.4,-34,dict(ton=1.2))],'foco':[('impact_punch',.02,-34)],'zoom3':[('impact_big',0,-26),('impact_big',.28,-26,dict(ton=1.1)),('impact_big',.56,-25,dict(ton=1.2))],'puerta:mx':[('impact_big',.05,-27)],'puerta:pe':[('impact_big',.05,-27,dict(ton=1.08))],'puerta:cu':[('impact_big',.05,-27,dict(ton=1.16))],'puerta:ar':[('impact_big',.05,-27,dict(ton=1.24))],'pension':[('volley_net',.2,-32)],'continuara':[('sub_drop',.05,-29,dict(dur=1.6,fo=.7)),('trophy_shine',.2,-33)],
'llama:br':[('chat',.05,-31),('chat',.5,-32)],'ancla':[('impact_big',.26,-28),('rope_creak',.5,-35)],'andorra':[('pop_in',.05,-34,dict(ton=1.4))],'toalla':[('volley_net',.1,-34)],'toalla:hunde':[('mud_squelch',.2,-32,dict(ton=.8))],'cartelamerica':[('baton_slap',.15,-32)],
'parrilla:2':[('whoosh_heavy',.05,-33)],'parrilla:3':[('crowd_cheer',.1,-37,dict(dur=2,fo=.7))],'tripa':[('roca',.05,-31,dict(dur=.6,fo=.2,ton=1.4))],'carne':[('baton_slap',.15,-32)],'mate:pasa':[('whoosh_fast',.3,-35)],'mate:sorbe':[('mud_squelch',.5,-36)],'mate:bombilla':[('rope_creak',1.0,-34)],'mate:alarma':[('buzzer',.02,-31,dict(dur=1.3,fo=.3))],'mate:roto':[('sand_land',.1,-31)],
'copas:3':[('moneda',.1,-33)],'copas:5':[('moneda',.1,-33,dict(ton=1.1))],'copas:4':[('moneda',.1,-33,dict(ton=.95))],'copas:2':[('buzzer',.1,-36,dict(dur=.4,fo=.2))],'estrellas4':[('trophy_shine',.1,-32)],'copaes':[('trophy_shine',.2,-31),('crowd_ooh',.5,-37,dict(dur=1.5,fo=.6))],'multa':[('baton_slap',.15,-32),('baton_slap',1.2,-32)],'pases:1':[('volley_bump',.1+.42*k,-34) for k in range(6)],'pases:2':[('volley_bump',.1+.3*k,-35) for k in range(6)],'pases:3':[('volley_bump',.1+.2*k,-36) for k in range(8)],'gol':[('volley_spike',.03,-28),('volley_net',.28,-30),('crowd_roar',.3,-29,dict(dur=3.2,fo=1))],
'pancartas':[('whoosh_fast',.1,-34),('crowd_boo',.2,-40,dict(dur=1.5,fo=.6))],'sombreropa':[('trophy_shine',1.3,-33)],'barquitopy':[('campana',.2,-36,dict(dur=.8,fo=.4,ton=.7))],'baile':[('boing',.2,-36)],'tabla':[('rope_creak',.2,-32),('rope_creak',.9,-33)],'caderas':[('boing',.6,-33),('trophy_shine',1.2,-34),('crowd_cheer',1.0,-37,dict(dur=2,fo=.7))],'luces:dia':[('record_scratch',.02,-32)],
'globo:1':[('whoosh_heavy',.05,-33)],'globo:2':[('rewind',.1,-34,dict(dur=.9,fo=.3))],'navidad':[('campana',.1,-35,dict(dur=.6,fo=.3,ton=1.6))],'termo':[('hielo',.4,-32,dict(dur=.8,fo=.3))],'hamacas':[('whoosh_passby',1.0,-30),('whoosh_passby',1.5,-30)],'pinguino:1':[('boing',.38,-33)],'pinguino:2':[('footsteps_run_loop',.2,-36,dict(dur=1.4,fo=.3))],'rojo':[('sarten',.3,-35,dict(dur=1.4,fo=.5))],'toallahielo':[('hielo',.1,-30,dict(dur=.6,fo=.2))],'folleto':[('volley_net',.1,-33)],'contador':[('camera_flashes',.1,-36),('camera_flashes',.9,-36)],'contador:2':[('slowmo_whoosh',.05,-32),('impact_big',1.0,-28)],
'cortina:1':[('whoosh_fast',.05,-32),('campana',.5,-36,dict(dur=.6,fo=.3))],'cortina:2':[('whoosh_fast',.05,-32),('campana',.5,-36,dict(dur=.6,fo=.3))],'cortina:3':[('whoosh_fast',.05,-32),('campana',.5,-36,dict(dur=.6,fo=.3))],'bandejas':[('dodge_throw',.1,-34),('dodge_catch',.5,-34),('dodge_catch',.8,-34),('dodge_catch',1.1,-34)],'panza':[('boing',.1,-34,dict(ton=.7))],'regalo:co':[('dodge_throw',.15,-34),('dodge_catch',.8,-33)],'regalo:ve':[('dodge_throw',.15,-34),('dodge_catch',.8,-33),('trophy_shine',.9,-34)],'regalo:cl':[('pop_in',.2,-33,dict(ton=1.3))],'regalo:bus':[('campana',.1,-34,dict(dur=.5,fo=.3))],
'encaja:viene':[('whoosh_passby',.3,-27)],'encaja:choca':[('impact_big',.05,-22),('sub_drop',.05,-29,dict(dur=1,fo=.6))],'sombra':[('sub_drop',.1,-29,dict(dur=1.8,fo=.8)),('riser',.3,-34,dict(dur=1.4,fo=.3))],'latam:0':[('roca',.5,-33,dict(dur=1.4,fo=.5))],'latam:1':[('whoosh_heavy',.05,-26),('crowd_roar',.3,-35,dict(dur=2,fo=.7))],'vienen:ar':[('pop_in',.1,-32)],'vienen:do':[('pop_in',.1,-32,dict(ton=1.15))],'vienen:ve':[('pop_in',.1,-32,dict(ton=1.3))],'maletaslat':[('impact_punch',.35,-31),('impact_punch',.47,-31),('impact_punch',.59,-31),('impact_punch',.71,-31)],'pregunta':[('pop_in',.2,-32),('trophy_shine',.5,-33)]}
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
np.save('/dev/shm/esp/vm.npy',np.stack([VOZ[::3],MUS.mean(1)[::3],SFX.mean(1)[::3]]).astype(np.float16))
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
sf.write('/dev/shm/esp/mezcla.flac',Y,SR,subtype='PCM_24');S.run('ffmpeg -v error -y -i /dev/shm/esp/mezcla.flac -c:a aac -b:a 256k -movflags +faststart /dev/shm/esp/mezcla.m4a',shell=True,check=True)
print('voz LUFS %.1f musica %.1f -> diferencia %.1f dB | LUFS final %.2f | limitador max %.1f dB, activo %.2f%% | efectos %d'%(lv,lm,lv-lm,m.integrated_loudness(Y),-20*np.log10(lg.min()),100*(lg<.89).mean(),len(LOG)))
json.dump(sorted(LOG),open('voz/efectos.json','w'))
