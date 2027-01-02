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
_P=[('freepd/Lurking Sloth.mp3','old',0),('freepd/Managing Mischief.mp3','choque',30),('freepd/Funshine.mp3','colon',4),('freepd/Busybody.mp3','vino',0),('freepd/Slice of Life.mp3','pueblo',0),('freepd/Silly Boy.mp3','casa1',0),
('freepd/Stereotype News.mp3','reunion',0),('freepd/Breaking Bollywood.mp3','pimienta',60),('freepd/Going Bananas.mp3','siesta',0),('freepd/Slice of Life.mp3','hueco2',60),('freepd/Busybody.mp3','cola',50),('kevin_macleod_historia_usa/Too Cool.mp3','museo',0),('freepd/Bollywood Groove.mp3','tetera',40),('kevin_macleod/Mistake_the_Getaway.mp3','cricket1',0),
('kevin_macleod/Take_a_Chance.mp3','autobahn',0),('freepd/Funshine.mp3','pago',40),('freepd/Silly Boy.mp3','tren',40),('freepd/Wisdom in the Sun.mp3','suiza1',0),('freepd/Breaking Bollywood.mp3','suiza2',8),('freepd/Slice of Life.mp3','hueco3',0),
('freepd/Managing Mischief.mp3','pizza',0),('freepd/Busybody.mp3','ajedrez',20),('freepd/Going Bananas.mp3','regateo',40),('kevin_macleod_historia_usa/Fireflies and Stardust.mp3','luna',0),('freepd/Bollywood Groove.mp3','boda1',0),('freepd/Silly Boy.mp3','comida',80),('freepd/Breaking Bollywood.mp3','baile2',100),('freepd/Lurking Sloth.mp3','boda5',30),('freepd/Bollywood Groove.mp3','holi',70),
('kevin_macleod/Machinations.mp3','nube',0),('freepd/Busybody.mp3','tejado',60),('freepd/Go On Without Me.mp3','madre2',0),('freepd/Managing Mischief.mp3','atasco',50),('freepd/Funshine.mp3','llega',60),('freepd/Wisdom in the Sun.mp3','diwali',30),('freepd/Lurking Sloth.mp3','eubye',20),('freepd/Managing Mischief.mp3','fin',30)]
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
amb(lambda p:BG[p[5]] in('map:bay','map:channel','map:holeasia','map:dry'),'olas',-42)
amb(lambda p:BG[p[5]] in('map:eurain','bg:london_flood'),'sarten',-42)
amb(lambda p:BG[p[5]] in('bg:indian_wedding','bg:indian_buffet','bg:irish_pub','bg:tapas_bar'),'amb_field',-46)
amb(lambda p:BG[p[5]]=='bg:cricket_ground','amb_stadium',-42)
amb(lambda p:'*coches' in p[4],'coche',-40)
# efecto por animacion: nombre[:arg] -> [(sonido, retraso, nivel, opciones)] al empezar ese arg
d_=dict
S_={'viejo:corre':[('riser',0,-31,d_(dur=2.2,fo=.3)),('whoosh_passby',.3,-28)],'viejo:choca':[('impact_big',.35,-22),('roca',.5,-29,d_(dur=1.8,fo=.5)),('sub_drop',.35,-29,d_(dur=1,fo=.6))],'viejo:noche':[('time_freeze',.1,-36)],'cumbre':[('pop_in',.1,-34)],'puntillas':[('dodge_whiff',.2,-35),('dodge_whiff',.7,-35,d_(ton=1.1)),('dodge_whiff',1.2,-35)],'ruta:0':[('whoosh_passby',.05,-28),('roca',.1,-35,d_(dur=1.6,fo=.5))],'ruta:1':[('whoosh_passby',.05,-29,d_(ton=.9))],'pasa':[('whoosh_heavy',.1,-30)],'pasa:2':[('whoosh_heavy',.1,-31)],'barquito':[('olas',0,-36,d_(dur=3.5,fo=.6)),('rope_creak',.6,-38)],'sombra':[('sub_drop',0,-31,d_(dur=1.2,fo=.5)),('riser',0,-34,d_(dur=1,fo=.1))],
'encaja':[('impact_big',.02,-22),('roca',.1,-30,d_(dur=1,fo=.4))],'hueco:clic':[('pop_in',.55,-29),('trophy_shine',.7,-32)],'apretado':[('rope_strain',.1,-36)],'colon:fiesta':[('crowd_cheer',.1,-36,d_(dur=2,fo=.6)),('fireworks',.2,-37,d_(dur=2,fo=.6))],'colon:mapa':[('volley_net',.2,-35)],
'teteria':[('pop_in',.2,-34)],'teteria:cae':[('impact_punch',.35,-29)],'copate':[('mud_squelch',.3,-36)],'aroma:fuerte':[('trophy_shine',.2,-35)],'nado':[('olas',0,-33,d_(dur=2,fo=.4)),('whoosh_passby',.1,-30)],'mojado':[('mud_squelch',.1,-35)],'cucharas':[('moneda',.2,-34),('moneda',.5,-35,d_(ton=1.15))],'lista':[('volley_net',.1,-35)],'contador':[('scoreboard_beep',.3,-35),('scoreboard_beep',.7,-35,d_(ton=1.1)),('scoreboard_beep',1.1,-34,d_(ton=1.2))],'sillas':[('pop_in',.2,-34),('pop_in',.5,-34),('pop_in',.8,-34)],'crece:0':[('roca',0,-32,d_(dur=2,fo=.5))],'crece:1':[('roca',0,-32,d_(dur=1.5,fo=.4))],'crece:2':[('riser',0,-34,d_(dur=1.6,fo=.3))],'crece:3':[('whoosh_heavy',.1,-32)],'regla':[('baton_slap',.3,-33)],'flota':[('olas',0,-36,d_(dur=3,fo=.5))],'olasnp':[('olas',0,-36,d_(dur=3,fo=.5))],'playanp:2':[('mud_squelch',.2,-35),('crowd_cheer',.2,-38,d_(dur=1.5,fo=.5))],'vacio':[('dodge_whiff',.2,-36)],
'confeti':[('flag_gun_pop',.05,-31),('crowd_cheer',.15,-37,d_(dur=2,fo=.7))],'pelota:bota':[('volley_bump',.2,-35),('volley_bump',.8,-35)],'pelota:fuera':[('dodge_whiff',.2,-35)],'pelota:saca':[('trophy_shine',.2,-33)],'bate:uno':[('pop_in',.1,-34)],'bate:todos':[('volley_spike',.5,-30),('crowd_roar',.6,-37,d_(dur=2,fo=.6))],'telefono:47':[('chat',.05,-32),('chat',.3,-32),('chat',.55,-32)],'telefono:madre':[('sub_drop',.1,-31,d_(dur=1.2,fo=.5))],'grieta':[('island_crack',.1,-35)],
'mesa':[('baton_slap',.2,-34),('baton_slap',.45,-34)],'cabeceo':[('boing',.05,-38,d_(ton=1.3))],'interroga':[('pop_in',.2,-35)],'interroga:mas':[('pop_in',.1,-35),('pop_in',.3,-35),('pop_in',.5,-35)],'grafico':[('volley_net',.2,-35)],'grafico:fin':[('volley_net',.2,-34),('volley_net',.6,-34)],'pimienta:cofre':[('rope_creak',.1,-35),('trophy_shine',.6,-32)],'pimienta:huevo':[('pop_in',.2,-34)],'salsa:gota':[('mud_squelch',.4,-36)],'salsa:bebe':[('mud_squelch',.2,-36),('mud_squelch',.6,-36)],'empresa:1':[('pop_in',.3,-34)],'empresa:4':[('pop_in',.1,-34),('pop_in',.3,-34),('pop_in',.5,-34)],'reloj:22':[('campana',.1,-35,d_(dur=1,fo=.5))],'fila:aprieta':[('rope_strain',.1,-33),('boing',.5,-35)],'fila:corre':[('footsteps_run_loop',.05,-35,d_(dur=1.4,fo=.4)),('whoosh_passby',.3,-32)],'vitrinas':[('trophy_shine',.3,-34)],'etiquetas':[('baton_slap',.5,-34),('baton_slap',1.1,-34),('baton_slap',1.7,-34),('baton_slap',2.1,-34),('baton_slap',2.4,-34)],'numero:dos':[('pop_in',.1,-35)],'numero:uno':[('impact_punch',.1,-32)],
'taza:gb':[('moneda',.3,-37)],'taza:palida':[('boing',.2,-37,d_(ton=.8))],'chai:cuece':[('sarten',0,-37,d_(dur=5,fo=.5,lazo=True)),('dodge_throw',.5,-35),('dodge_throw',1.3,-35),('dodge_throw',2.1,-35)],'chai:sube':[('sarten',0,-35,d_(dur=2,fo=.4)),('riser',0,-35,d_(dur=1.5,fo=.2))],'chai:vuela':[('whoosh_heavy',.1,-32),('mud_squelch',.8,-36)],'chai:vaso':[('moneda',.1,-37)],'chai:sorbe':[('mud_squelch',.2,-38),('trophy_shine',1.1,-31)],'plato:tikka':[('trophy_shine',.2,-34)],'plato:prueba':[('dodge_catch',.2,-36)],'seis':[('volley_spike',.05,-26),('whoosh_heavy',.15,-31),('crowd_roar',.2,-34,d_(dur=2.6,fo=.8)),('fireworks',.6,-36,d_(dur=2,fo=.6))],'dia:2':[('scoreboard_beep',.1,-35)],'dia:3':[('scoreboard_beep',.1,-35)],'dia:4':[('scoreboard_beep',.1,-35)],'dia:5':[('scoreboard_beep',.1,-35),('crowd_applause',.3,-38,d_(dur=2,fo=.6))],
'coches:nueve':[('whoosh_passby',.1,-31),('buzzer',.6,-39,d_(dur=.35,fo=.15))],'coches:bocina':[('buzzer',.1,-38,d_(dur=.3,fo=.1,ton=1.3)),('buzzer',.6,-38,d_(dur=.25,fo=.1,ton=1.6)),('buzzer',1.0,-38,d_(dur=.3,fo=.1,ton=1.1)),('buzzer',1.4,-38,d_(dur=.3,fo=.1,ton=1.45))],'crono':[('scoreboard_beep',.2,-35)],'cartelcash':[('baton_slap',.25,-32)],'movil':[('chat',.1,-34)],'monedas':[('moneda',.1,-33),('moneda',.35,-34,d_(ton=1.1)),('moneda',.6,-34)],'coco:qr':[('chat',.5,-33)],'coco:cabra':[('chat',.5,-33,d_(ton=1.15)),('boing',.15,-36)],'fax':[('hielo',.2,-36,d_(dur=.8,fo=.3))],'anden:tarde':[('scoreboard_beep',.2,-36)],'vagon:llena':[('crowd_cheer',.1,-35,d_(dur=2.2,fo=.6)),('footsteps_run_loop',.1,-36,d_(dur=2,fo=.5))],'vagon:sale':[('tren',.1,-33,d_(dur=2.2,fo=.6)),('whistle',.1,-37,d_(dur=.5,fo=.2))],'bici:nl':[('campana',.2,-37,d_(dur=.4,fo=.2,ton=1.6))],'bici:in':[('campana',.2,-36,d_(dur=.4,fo=.2,ton=1.7)),('rope_creak',.6,-36)],'vaca':[('campana',.4,-38,d_(dur=.8,fo=.4,ton=.7))],'viento2':[('ventisca',0,-37,d_(dur=2.5,fo=.5))],
'baile:1':[('riser',0,-33,d_(dur=1.4,fo=.1)),('crowd_cheer',1.0,-37,d_(dur=1.4,fo=.5))],'baile:2':[('flag_gun_pop',.05,-31)],'baile:3':[('flag_gun_pop',.05,-32,d_(ton=1.1))],'baile:4':[('flag_gun_pop',.05,-32,d_(ton=.9)),('trophy_shine',.2,-33)],'baile:5':[('flag_gun_pop',.05,-31),('crowd_applause',.3,-38,d_(dur=2,fo=.6))],'baile:fin':[('record_scratch',.02,-36)],
'pizza:tres':[('trophy_shine',.2,-34)],'pizza:paneer':[('dodge_throw',.1,-34),('dodge_catch',.4,-35),('dodge_throw',.7,-34),('dodge_catch',1.0,-35)],'pizza:brilla':[('trophy_shine',.1,-33)],'pizza:come':[('dodge_catch',1.6,-35)],'madre:llama':[('chat',.05,-31),('sub_drop',.1,-33,d_(dur=1,fo=.5))],'madre:lupa':[('whoosh_heavy',.1,-33)],'madre:cerca':[('sub_drop',.05,-32,d_(dur=1.2,fo=.5))],'madre:llama2':[('chat',.05,-32),('sub_drop',.1,-33,d_(dur=1.2,fo=.5))],'ruido':[('ventisca',.3,-37,d_(dur=1.6,fo=.2))],'cero:sale':[('pop_in',.2,-32)],'cero:baila':[('boing',.2,-36)],'cero:gira':[('whoosh_fast',.1,-34)],'cuenta:sin':[('dodge_throw',.05,-33),('dodge_throw',.3,-33),('dodge_throw',.55,-33),('record_scratch',.05,-36)],'ceros':[('boing',.2,-37,d_(ton=1.3))],'precio:10':[('baton_slap',.1,-32)],'precio:baja':[('scoreboard_beep',.1,-34),('scoreboard_beep',.6,-34,d_(ton=.9)),('scoreboard_beep',1.1,-34,d_(ton=.8))],'precio:silla':[('moneda',.3,-32)],'cuadro:alma':[('trophy_shine',.2,-33)],'luna:cohete':[('whoosh_heavy',.3,-31),('roca',.3,-35,d_(dur=1.6,fo=.6))],'luna:in':[('whoosh_passby',.2,-32),('pop_in',1.1,-34)],'invita':[('volley_net',.2,-34),('trophy_shine',.5,-32)],
'invitados':[('crowd_chant_loop',0,-40,d_(dur=3,fo=.8))],'curry:olla':[('sarten',0,-38,d_(dur=2,fo=.5))],'curry:come':[('dodge_catch',.2,-35),('riser',.7,-33,d_(dur=1.3,fo=.05))],'curry:fuego':[('whoosh_heavy',.05,-27),('impact_punch',.05,-29)],'buffet':[('whoosh_fast',.1,-34)],'barrigas':[('sub_drop',.1,-35,d_(dur=.8,fo=.4))],'bombilla':[('crowd_applause',.1,-39,d_(dur=2.5,fo=.6))],'bombilla:gb':[('crowd_cheer',.1,-36,d_(dur=2.4,fo=.7))],'cartelensayo':[('baton_slap',.2,-32)],'polvos:1':[('impact_big',.05,-26),('crowd_cheer',.15,-34,d_(dur=2.2,fo=.7)),('dodge_hit',.5,-33),('dodge_hit',.9,-33)],'polvos:2':[('dodge_hit',.2,-34),('dodge_hit',.8,-34),('dodge_hit',1.5,-34)],'polvos:3':[('trophy_shine',.3,-34)],
'nubes:trueno':[('roca',.1,-34,d_(dur=1.8,fo=.6)),('sub_drop',.2,-32,d_(dur=1.5,fo=.6))],'monzon:0':[('ventisca',0,-33,d_(dur=3,fo=.5)),('riser',.5,-34,d_(dur=2,fo=.2))],'monzon:1':[('impact_big',.05,-25),('sarten',.1,-35,d_(dur=2.5,fo=.6))],'paraguas':[('volley_net',.1,-36),('sarten',0,-41,d_(dur=3,fo=.5))],'cubo':[('impact_big',.15,-24),('olas',.1,-32,d_(dur=2,fo=.6))],'bailelluvia':[('mud_squelch',.2,-34),('mud_squelch',.6,-34,d_(ton=1.1)),('mud_squelch',1.0,-34)],'dique:1':[('baton_slap',.3,-33)],'dique:2':[('olas',0,-31,d_(dur=2,fo=.5)),('impact_punch',.4,-30)],'sopa':[('mud_squelch',.2,-36)],'esponja':[('mud_squelch',.2,-36,d_(ton=.8))],
'tuppers:1':[('pop_in',.1,-34),('pop_in',.35,-34)],'tuppers:2':[('dodge_catch',.2,-35),('dodge_catch',.5,-35),('dodge_catch',.8,-35)],'tira:0':[('rope_strain',.1,-31)],'lux':[('rope_creak',.1,-35)],'aceite':[('mud_squelch',.3,-36)],'pop':[('flag_gun_pop',.05,-25),('whoosh_passby',.1,-29)],'vuelta:0':[('whoosh_passby',.1,-30)],'frena':[('riser',0,-32,d_(dur=2,fo=.1)),('roca',.1,-32,d_(dur=2.4,fo=.3))],'masalto':[('impact_big',.05,-24)],'masalto:mide':[('scoreboard_beep',.3,-34)],'lamparas':[('trophy_shine',.2,-36)],'fuegos':[('fireworks',.1,-35,d_(dur=3,fo=.8))],'llovizna':[('sarten',0,-42,d_(dur=3,fo=.6))],'cuenta2':[('pop_in',.2,-36),('pop_in',.5,-36),('pop_in',.8,-36)],'cuenta2:hueco':[('sub_drop',.1,-31,d_(dur=1.2,fo=.5))],'hamaca':[('rope_creak',.3,-36)],'maleta':[('pop_in',.1,-32)],'maleta:te':[('moneda',.2,-37)],'final':[('whoosh_heavy',.05,-31),('pop_in',.5,-34),('pop_in',.8,-34)]}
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
np.save('/dev/shm/ind/vm.npy',np.stack([VOZ[::3],MUS.mean(1)[::3],SFX.mean(1)[::3]]).astype(np.float16))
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
