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
ML='/home/claude/mem/mus/'
ESC=json.load(open('esc.json'));e0={e['id']:LL[e['l'][0]]['s0'] for e in ESC}
# (pista, escena donde empieza, segundo de la pista)
_P=[('Crisis.mp3', 'gancho', 0), ('pixel_peeker_polka.mp3', 'mesa', 0), ('Lurking Sloth.mp3', 'vacio', 0), ('Managing Mischief.mp3', 'reglas', 0), ('Hillbilly Swing.mp3', 'usa', 0), ('Inventing Flight.mp3', 'cometa', 20), ('The Britons.mp3', 'taza', 0), ('Village Tarantella.mp3', 'pizza', 0), ('Going Bananas.mp3', 'bate', 0), ('Busybody.mp3', 'diente', 0), ('bossa_antigua.mp3', 'cono', 0), ('Del Rio Bravo.mp3', 'chile', 0), ('Funshine.mp3', 'rapido', 4), ('Slice of Life.mp3', 'japon', 0), ('Finally See The Light.mp3', 'puzle', 0), ('Lurking Sloth.mp3', 'regla', 50), ('pixel_peeker_polka.mp3', 'mueble', 60), ('Breaking Bollywood.mp3', 'cine', 0), ('Slice of Life.mp3', 'vecinos', 45), ('Go On Without Me.mp3', 'borde', 0), ('Finally See The Light.mp3', 'miran', 30), ('Bollywood Groove.mp3', 'vuelve', 0), ('Wisdom in the Sun.mp3', 'islas', 0), ('Managing Mischief.mp3', 'final', 30)]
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
        p=next(q for q in(f'sfx2/{n}.flac',f'sfx/{n}.flac',B+n+'.flac') if os.path.exists(q));y,sr=sf.read(p,always_2d=True)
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
EI={e['n']:e['id'] for e in ESC};BG=EI
def amb(cond,n,g,**kw):
    r=[]
    for p in pl:
        if cond(p):
            if r and p[2]-r[-1][1]<.3:r[-1][1]=p[3]
            else:r.append([p[2],p[3]])
    for a,b in r:pon(n,a,g,dur=b-a,fi=.08,fo=.15,lazo=True,**kw)
T_=lambda *k:(lambda p:any(q in p[4] for q in k))
amb(T_('*dib:','*manos','*edge:pk','*edge:bd','*edge:np','*edge:lk','*carta','*todosdib:0','*dibislas:0','*dibislas:2','*pato:dibuja'),'lapiz',-34)
amb(T_('*barrido:va','*barrido:fin','*borratodo'),'goma',-31)
amb(T_('*viento','*vuelo:feliz','*vuelo:sube','*aire'),'ventisca',-40)
amb(lambda p:EI[p[5]] in('islas','cono') and '*dib:' not in p[4],'olas',-42)
amb(T_('*calor','*hierve'),'sarten',-40)
amb(T_('*persigue'),'footsteps_run_loop',-36)
amb(lambda p:EI[p[5]]=='bate2','amb_stadium',-42)
amb(T_('*pasos:1'),'rope_creak',-37)
# efecto por animacion: nombre[:arg] -> [(sonido, retraso, nivel, opciones)] al empezar ese arg
d_=dict
S_={'barrido:hook':[('impact_punch',.28,-27),('whoosh_heavy',.45,-29),('goma',.5,-30,dict(dur=2.0,fo=.3))],'ronda':[('pop_in',.02+.3*i,-31,dict(ton=1+.07*i)) for i in range(6)],'carta:crumb':[('whoosh_fast',0,-33)],'carta:faster':[('whoosh_fast',0,-32),('sub_drop',.5,-33,dict(dur=1,fo=.5))],'espejo':[('trophy_shine',.15,-33)],'etiqueta':[('pop_in',1.0,-33),('pop_in',2.1,-33,dict(ton=1.1)),('pop_in',3.5,-32,dict(ton=.85))],
'pimienta:come':[('dodge_catch',1.0,-35)],'lupa:busca':[('volley_net',.1,-36),('scoreboard_beep',1.5,-34)],'lupa:miga':[('pop_in',.03,-33)],'lupa:cerca':[('whoosh_fast',0,-33)],'lupa:cerca2':[('whoosh_fast',0,-33)],'estornudo:1':[('riser',0,-35,dict(dur=1.3,fo=.1))],'estornudo:2':[('impact_big',.05,-23),('whoosh_heavy',.15,-28)],'barrido:va':[('whoosh_passby',0,-29)],'barrido:sentado':[('sand_land',.05,-31),('boing',.25,-36)],
'mapahueco:hola':[('boing',.1,-35)],'mapahueco:hola2':[('boing',.1,-35,dict(ton=1.2))],'mapahueco:nube':[('tornado',.0,-38,dict(dur=1.6,fo=.5))],'mapahueco:cae':[('rope_creak',.2,-34)],'mapahueco:cae2':[('roca',.1,-33,dict(dur=1.8,fo=.4))],'dedos:3':[('pop_in',.05,-32)],'dedos:1':[('pop_in',.05,-32)],'dedos:2':[('pop_in',.05,-32,dict(ton=1.1))],'dedos:no':[('buzzer',.05,-35,dict(dur=.5,fo=.2))],
'pato:vive':[('pop_in',.1,-29),('cuac',.45,-27)],'talla':[('dodge_whiff',1.2,-35)],'puerta':[('trophy_shine',.2,-35)],'lapizcae':[('baton_slap',.75,-31),('baton_slap',1.05,-35)],'escoba':[('goma',.1,-35,dict(dur=1.3,fo=.2))],'caballete':[('pop_in',.1,-34)],'globo:1':[('ball_roll_loop',0,-36,dict(dur=.5,fo=.1)),('pop_in',.5,-31)],'globo:2':[('ball_roll_loop',0,-36,dict(dur=.5,fo=.1)),('pop_in',.5,-31,dict(ton=1.2))],
'vuelo:mapa':[('whoosh_passby',.1,-32)]+[('baton_slap',.45+.34*i,-37) for i in range(10)],'vuelo:tira':[('rope_strain',.1,-34)],'leche:0':[('sub_drop',.1,-32,dict(dur=1.4,fo=.5))],'leche:1':[('mud_squelch',.35,-34)],'azucar':[('mud_squelch',.6+.32*i,-35,dict(ton=1.3+.1*i)) for i in range(4)],'galleta':[('dodge_hit',.05,-31)],'hierve':[('whistle',.35,-33,dict(dur=1.3,fo=.4)),('riser',0,-36,dict(dur=.9,fo=.2))],
'hambre:0':[('campana',.15,-34,dict(dur=1.0,fo=.4)),('tornado',1.3,-37,dict(dur=.9,fo=.3))],'hambre:1':[('heartbeat_loop',0,-33,dict(dur=2.4,fo=.3))],'persigue':[('crowd_cheer',.1,-37,dict(dur=2.2,fo=.5))],'mastica':[('island_crack',.1,-35,dict(dur=.4,fo=.1)),('island_crack',.6,-37,dict(dur=.4,fo=.1))],'pimientas':[('pop_in',.1,-33)],'pesadilla':[('sub_drop',.05,-31,dict(dur=1.5,fo=.6)),('crowd_roar',.4,-38,dict(dur=1.6,fo=.5))],
'pelota:llega':[('whoosh_passby',0,-30),('volley_bump',.6,-34)],'pelota:tira':[('whoosh_fast',.3,-33)],'pelota:seis':[('volley_spike',0,-24),('crowd_roar',.2,-30,dict(dur=2.6,fo=.9)),('fireworks',.4,-36,dict(dur=2,fo=.7))],'estrellitas':[('trophy_shine',.5,-34)],'pelota:muchas':[('volley_spike',.3+.36*i,-33,dict(ton=1+.05*(i%3))) for i in range(11)]+[('crowd_cheer',.1,-36,dict(dur=4,fo=1))],'migas:pelota':[('dodge_hit',.25,-27)],'migas:papel':[('whoosh_fast',0,-35)],'migas:queja':[('footsteps_run_loop',.05,-36,dict(dur=.45,fo=.1))],'migas:mapa':[('record_scratch',0,-31)],'migas:noche':[('trophy_shine',.2,-36)],
'latido':[('heartbeat_loop',0,-32,dict(dur=1.3,fo=.2))],'helado':[('campana',.15,-34,dict(dur=.8,fo=.3,ton=1.4))],'helado:dib':[('pop_in',.1,-33)],'mango':[('trophy_shine',.2,-33)],'nevera:cierra':[('roca',.1,-36,dict(dur=.6,fo=.1)),('impact_big',1.1,-27)],'nevera:dentro':[('hielo',.05,-33)],'nevera:grita':[('impact_punch',.1,-30),('impact_punch',.4,-30),('impact_punch',.9,-31),('impact_punch',1.2,-31)],'calor':[('whoosh_heavy',.05,-31)],'rojo:0':[('sarten',.4,-35,dict(dur=1.0,fo=.3))],'rojo:1':[('fireworks',.25,-31,dict(dur=1.2,fo=.5)),('whoosh_passby',.3,-29),('baton_slap',1.25,-32)],
'trompo':[('ball_roll_loop',.4,-36,dict(dur=3,fo=.4))],'copias':[('pop_in',.5,-34),('pop_in',.9,-34,dict(ton=.9)),('pop_in',1.3,-34,dict(ton=.8))],'pangea':[('slowmo_whoosh',1.0,-33),('impact_punch',3.3,-31)],'encaja':[('dodge_catch',1.0,-28),('trophy_shine',1.1,-32)],'polvoojo':[('sub_drop',0,-34,dict(dur=.8,fo=.4))],'pasos:0':[('volley_net',.1,-34)],'pasos:94':[('scoreboard_beep',.1,-35),('campana',.8,-34,dict(dur=.8,fo=.4))],
'manual':[('volley_net',.1,-35)],'montar':[('impact_punch',.1+.37*i,-31,dict(ton=1+.06*(i%2))) for i in range(6)],'tornillo':[('trophy_shine',.1,-34)],'derrumbe:0':[('rope_creak',.1,-31),('rope_strain',.8,-33)],'derrumbe:1':[('impact_big',.05,-23),('roca',.1,-29,dict(dur=1.4,fo=.5)),('moneda',1.0,-34)],'heroe':[('impact_big',.1,-29),('riser',.2,-34,dict(dur=1.4,fo=.3))],'cuchara:1':[('impact_big',0,-27)],'cuchara:2':[('impact_big',0,-26,dict(ton=1.1))],'cuchara:3':[('impact_big',0,-24,dict(ton=.9)),('crowd_ooh',.1,-34)],
'intermedio:0':[('campana',.1,-31,dict(dur=1.2,fo=.5))],'intermedio:1':[('cuac',.35,-29),('cuac',1.1,-30,dict(ton=1.15)),('cuac',1.85,-29,dict(ton=.9)),('cuac',2.3,-30,dict(ton=1.2))],'palomitas':[('pop_in',.2,-36),('pop_in',.5,-37,dict(ton=1.3)),('pop_in',.95,-37,dict(ton=1.1))],'edge:todo':[('trophy_shine',.3,-31)],'soledad':[('sub_drop',.1,-34,dict(dur=1.8,fo=.8))],'pared:0':[('pop_in',.1,-34),('pop_in',.8,-34),('pop_in',1.5,-34),('pop_in',2.1,-34)],
'cruje':[('rope_creak',.05,-32,dict(dur=.6,fo=.1))],'ermini':[('pop_in',.05,-31,dict(ton=1.3))],'mirar':[('time_freeze',.1,-35),('trophy_shine',1.5,-33)],'nopimienta':[('whoosh_fast',0,-29),('dodge_hit',.25,-29)],'todosdib:1':[('riser',.1,-33,dict(dur=1.9,fo=.2))],'brillo':[('trophy_shine',.1,-29),('fireworks',.3,-34,dict(dur=2.4,fo=.8))],'manosindia':[('whoosh_fast',.42*i,-34,dict(ton=1+.06*(i%3))) for i in range(6)],'dibislas:1':[('pop_in',.1,-34),('pop_in',.9,-34,dict(ton=1.1))],'dibislas:an':[('pop_in',.05,-34)],'dibislas:an2':[('pop_in',.05,-34)],'dibislas:2':[('riser',.6,-34,dict(dur=1.7,fo=.2)),('moneda',2.5,-33)],
'retiro:0':[('footsteps_run_loop',.2,-38,dict(dur=2.4,fo=.4))],'retiro:1':[('trophy_shine',.3,-35),('cuac',2.4,-35)],'fin:0':[('fireworks',.1,-34,dict(dur=3,fo=.9)),('crowd_cheer',.2,-37,dict(dur=2.6,fo=.9))],'fin:gb':[('riser',0,-34,dict(dur=1.6,fo=.1))],'fin:no':[('impact_big',0,-26)],'fin:falsa':[('boing',.1,-35)],'fin:mal':[('pop_in',.35,-33)]}
for k in('pajama','shampoo','cero','chess','mango','pepper','curry','bat'):S_['pone:'+k]=[('pop_in',.06,-32),('whoosh_fast',.85,-35)]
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

fo=None
for i,k,a,b,s,e,sp in pl:
    m_=re.search(r'in=(\w+)',s)
    if m_ and m_[1]!=fo:
        if m_[1] not in('nada','cone2','cone3','pizzam','tablas'):pon('impact_punch',a+.03,-29,ton=.8);pon('pop_in',a+.12,-28);pon('whoosh_heavy',a+.02,-33)
        elif m_[1]=='pizzam':pon('island_crack',a,-27,dur=.5,fo=.2)
        fo=m_[1]
# cuenta atras final
t1=LL[-1]['t1'];d_=D['dur']-t1
for q in range(3):pon('scoreboard_beep',t1+d_*q/3+.02,-35,dur=.3,fo=.15)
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
