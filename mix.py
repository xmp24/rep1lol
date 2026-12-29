# voz + música por escena + efectos → mix.flac (−14 LUFS, TP ≤ −1.5)
import json,subprocess,os,sys,numpy as np,soundfile as sf
from scipy.ndimage import uniform_filter1d as uf,maximum_filter1d
from scipy.signal import butter,sosfilt
SR=48000; S=json.load(open('tl.json')); N=int(round(S[-1]['t1']*30)/30*SR); ML='/mnt/user-data/outputs/music_lib/'; D='/mnt/user-data/outputs/61_nobody_picked/v4/audio/sfx/'
db=lambda x:20*np.log10(np.sqrt(np.mean(np.square(x,dtype=np.float64)))+1e-9)
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
SN='Stereotype News'
MUS=['Machinations','Heroic_Age','Funshine','Slice of Life','Mistake_the_Getaway','Busybody','Lurking Sloth','Lurking Sloth','Winter','Journey of Hope','Prelude_and_Action','Going Bananas','Round_Drums','Take_a_Chance','Slice of Life','Hitman','Movement_Proposition','Round_Drums','Finally See The Light','The_Complex','Heroic_Age','Bollywood Groove','Cold Journey','Machinations','Finally See The Light','Wisdom in the Sun']
MU={s['k']:MUS[i] for i,s in enumerate(S)}
assert 'Plans_in_Motion' not in MU.values()
for n in sorted(set(MU.values())):
    p=next(p for p in(ML+'freepd/'+n+'.mp3',ML+'kevin_macleod/'+n+'.mp3') if os.path.exists(p)); x=subprocess.run(['ffprobe','-v','error','-show_entries','format_tags=artist,composer','-of','default=nw=1',p],capture_output=True,text=True).stdout; assert 'Krux' not in x and x.strip(),(n,x); print('autor',n,'|',x.split('\n')[0])
ruta=lambda n:next(p for p in(ML+'freepd/'+n+'.mp3',ML+'kevin_macleod/'+n+'.mp3') if os.path.exists(p))
vo=np.zeros(N,np.float32); falta=[]
bp=butter(3,[380,3300],'bp',fs=SR,output='sos')
for s in S:
    for t,d,c,e,i_,tx in s['L']:
        f=next((f for f in(f"voz/f/{i_}.wav",f"voz/f/{int(i_):03d}.wav") if os.path.exists(f)),None)
        if not f: falta.append(i_); continue
        a,_=sf.read(f,dtype='float32'); r=np.sqrt((a[np.abs(a)>.01]**2).mean()); a=a*np.clip(.115/r,.35,3.5); i=int(t*SR); q=min(len(a),N-i); vo[i:i+q]+=a[:q]
print('faltan voces',len(falta),falta); vo=sosfilt(butter(2,75,'hp',fs=SR,output='sos'),vo).astype(np.float32)
m=np.zeros((N,2),np.float32); C={}; USO={}
for z,s in enumerate(S):
    n=MU[s['k']]; a=0. if z==0 else s['t0']-.15; b=S[z+1]['t0']+.15 if z<len(S)-1 else N/SR; x=load(ruta(n)); _r=np.sqrt((x[:len(x)//SR*SR]**2).mean(1).reshape(-1,SR//2).mean(1)); _k=np.where(_r>np.percentile(_r,60)*.18)[0]; x=x[_k[0]*SR//2:(_k[-1]+1)*SR//2]; e=np.sqrt(np.maximum(0,uf((x**2).mean(1).astype(np.float64),int(1.6*SR)))+1e-9); x*=np.clip(10**(-24/20)/e,.3,9.)[:,None].astype(np.float32)
    k=np.sqrt(np.maximum(0,uf((x**2).mean(1).astype(np.float64),SR))); so=int(np.argmax(k>10**(-28/20))) if n not in USO else USO[n]; nn=int((b-a)*SR); so=0 if so+5*SR>len(x) else so; assert np.isfinite(x).all(); y=np.zeros((nn,2),np.float32); p=0; X=int(.6*SR); r=x[so:]
    while p<nn:
        q=min(nn-p,len(r)); c=r[:q].copy()
        if p: c[:min(X,q)]*=np.linspace(0,1,min(X,q))[:,None]
        if q==len(r): c[-X:]*=np.linspace(1,0,X)[:,None]
        y[p:p+q]+=c; USO[n]=(so+q)%len(x); p+=q-(X if q==len(r) else 0); r=x
    f=int(.3*SR)
    if z: y[:f]*=np.linspace(0,1,f)[:,None]
    y[-f:]*=np.linspace(1,0,f)[:,None]; i=int(a*SR); q=min(nn,N-i); m[i:i+q]+=y[:q]
vv=uf(maximum_filter1d((np.sqrt(uf(vo**2,int(.03*SR))+1e-12)>.012).astype(np.float32),int(.5*SR)),int(.3*SR)); hab=vv>.9
for z in S:
    q0=next((a for a,n in z['V'] if n=='frio' and z['k']!='00'),None)
    if q0: i0,i1=int(q0*SR),int(next(a for a,n in z['V'] if n=='f12')*SR); r_=int(.8*SR); g_=np.ones(N,np.float32); g_[i0:i1]=.55; g_=uf(g_,r_); m*=g_[:,None]
m*=(10**((2.-2.*vv)/20))[:,None]; m*=10**((db(vo[hab])-19.-db(m[hab]))/20); f=int(.5*SR); m[-f:]*=np.linspace(1,0,f)[:,None]
# ------------------------------------------------ efectos
rng=np.random.default_rng(1); tt=lambda d:np.arange(int(d*SR))/SR; env=lambda t,a,b,d:np.minimum(1,t/a)*np.minimum(1,(d-t)/b)
def sint(n,d=1.):
    t=tt(d)
    if n=='claxon': return (np.sin(2*np.pi*311*t)+.35*np.sin(2*np.pi*933*t)+np.sin(2*np.pi*392*t))*env(t,.01,.05,d)
    if n=='claxon2': return (np.sin(2*np.pi*466*t)+.35*np.sin(2*np.pi*1398*t)+.8*np.sin(2*np.pi*554*t))*env(t,.01,.05,d)
    x=rng.standard_normal(len(t))
    if n=='lluvia': return (x-uf(x,14))*.5*env(t,.4,.5,d)+uf(x,8)*env(t,.4,.5,d)*.8
    if n=='viento': return (uf(x,26)-uf(x,500))*(.65+.35*np.sin(2*np.pi*.23*t))*env(t,.5,.6,d)
    if n=='fuego': return (uf(x,12)-uf(x,300))*np.exp(-1.4*t)*env(t,.05,.2,d)
    if n=='motor': return (sum(np.sin(2*np.pi*q*t)/i for i,q in enumerate((52,104,156,208),1))+uf(x,60)*2)*np.sin(np.pi*t/d)**.6
    if n=='trueno': return uf(x,120)*np.exp(-1.6*t)*env(t,.02,.1,d)
    if n=='agua': return (uf(x,5)-uf(x,70))*np.exp(-4*t)*np.minimum(1,t/.02)
    if n=='golpe': return np.sin(2*np.pi*(120*np.exp(-9*t)+45)*t)*np.exp(-9*t)
    if n=='sello': return np.sin(2*np.pi*(150*np.exp(-12*t)+50)*t)*np.exp(-8*t)+.25*uf(x,4)*np.exp(-30*t)
    if n=='campana': return (np.sin(2*np.pi*880*t)+.5*np.sin(2*np.pi*1320*t)+.3*np.sin(2*np.pi*1760*t))*np.exp(-4*t)
    if n=='triste': return sum(np.where((t>=i*.22),np.sin(2*np.pi*f_*(t-i*.22))*np.exp(-6*np.maximum(0,t-i*.22)),0) for i,f_ in enumerate((392,370,349)))
    if n=='tic': return np.sin(2*np.pi*1500*t)*np.exp(-60*t)
    q=2*np.pi*t; F=lambda f:np.sin(2*np.pi*np.cumsum(f)/SR)
    if n=='fuego2': r=rng.random(len(t)); return uf(x,40)*2*env(t,.5,.5,d)+(r>.9996)*8.
    if n=='motor2': return (np.sin(q*58)+.5*np.sin(q*87.3)+uf(x,80)*3)*env(t,.6,.6,d)
    if n=='caida': return F(900*np.exp(-1.1*t/d))*env(t,.03,.08,d)
    if n=='corcho': return F(300+900*t/d)*np.exp(-14*t)
    if n=='desague': return (F(160+90*np.sin(q*7)+260*(t/d)**2)*(.6+.4*np.sin(q*13))+.5*(uf(x,9)-uf(x,90))*3)*env(t,.1,.2,d)
    if n=='tintin': return (np.sin(q*2350)+.6*np.sin(q*3710)+.4*np.sin(q*5280))*np.exp(-14*t)
    if n=='chirrido': return (F(2300-700*t/d+60*np.sin(q*31))*.6+(uf(x,3)-uf(x,12)))*env(t,.03,.25,d)
    if n=='mu': p=2*np.pi*np.cumsum(135+45*np.sin(np.pi*np.minimum(1,t/d))-25*t/d)/SR; return sum(np.sin(p*i)/i**(1.0 if i<4 else 1.6) for i in range(1,9))*env(t,.12,.3,d)
    if n in('honk','cuac'): p=2*np.pi*np.cumsum((330 if n=='honk' else 445)*(1-.22*t/d))/SR; return sum(np.sin(p*i)*w for i,w in((1,.5),(2,1.),(3,.9),(4,.6),(5,.5),(7,.3)))*env(t,.015,.08,d)
    if n=='telefono': return np.sin(q*165)*(np.sin(q*24)>-.2)*env(t,.01,.05,d)
    if n=='loro': return F(1500+900*np.sin(q*9+rng.random()*6))*env(t,.02,.08,d)
    if n=='zumbido': return (np.sin(q*120)+.6*np.sin(q*240)+.4*np.sin(q*361))*env(t,.2,.3,d)
    if n=='sirena': return F(np.where(t<d/2,880.,660.))*env(t,.01,.04,d)
    if n=='galope': return sum(np.where(t>=a_,np.sin(2*np.pi*95*(t-a_))*np.exp(-28*np.maximum(0,t-a_)),0) for k_ in range(int(d/.36)) for a_ in(k_*.36,k_*.36+.09,k_*.36+.18))
    if n=='foco': return np.sin(q*70)*np.exp(-14*t)+.7*uf(x,3)*np.exp(-60*t)+.25*np.sin(q*2100)*np.exp(-40*t)
    if n=='raspa': return (uf(x,4)-uf(x,24))*(.4+.6*np.abs(np.sin(q*2.6)))*env(t,.05,.2,d)
    if n=='papel': return (x-uf(x,8))*np.exp(-16*t)*np.minimum(1,t/.01)
    if n=='verter': return ((uf(x,6)-uf(x,40))*(.7+.3*np.sin(q*11))+.25*F(380+320*t/d)*(.5+.5*np.sin(q*17)))*env(t,.15,.2,d)
    if n=='sorbo': return (uf(x,5)-uf(x,30))*(.5+.5*np.sin(q*23))*env(t,.1,.1,d)
    if n=='grillo': return np.sin(q*4300)*(np.sin(q*28)>0)*(np.sin(q*1.6)>-.1)*env(t,.05,.1,d)
    if n=='dun': return sum(np.where(t>=a_,np.sin(2*np.pi*f_*(t-a_))*np.exp(-3*np.maximum(0,t-a_)),0) for a_,f_ in((0,98),(0,196),(.32,92.5),(.32,185),(.64,73.4),(.64,146.8)))
    if n=='clonc': return (np.sin(q*233)+.7*np.sin(q*571)+.5*np.sin(q*933)+.3*np.sin(q*1540))*np.exp(-4.5*t)
    if n[:3]=='luz' and n[3:].isdigit(): f=440*2**([0,2,4,5,7,9,11,12,14,16,17][int(n[3:])]/12); return (np.sin(q*f)+.4*np.sin(q*2*f)+.2*np.sin(q*3*f))*np.exp(-7*t)*np.minimum(1,t/.004)
    if n=='campanon': return sum(np.sin(q*f)*w*np.exp(-d_*t) for f,w,d_ in((110,1.,1.1),(220,.7,1.3),(277,.4,1.8),(330,.4,1.9),(440,.35,2.2),(660,.2,3.)))
    if n=='latido': return sum(np.where(t>=a_,np.sin(2*np.pi*(52+18*np.exp(-30*np.maximum(0,t-a_)))*(t-a_))*np.exp(-11*np.maximum(0,t-a_)),0) for k_ in range(int(d/.95)) for a_ in(k_*.95,k_*.95+.26))
    if n=='palmada': return (uf(x,2)-uf(x,16))*np.exp(-38*t)
    if n=='pasito': return np.sin(2*np.pi*(190*np.exp(-20*t)+80)*t)*np.exp(-26*t)
    raise SystemExit(n)
fx=np.zeros((N,2),np.float32); SX=[]
def pon(t,n,g=0.,d=None,pan=0.): SX.append((t,n,g,d,pan))
LAR={'whoosh_fast':.8,'riser':2.,'crowd_cheer':3.,'crowd_laugh':2.,'footsteps_run_loop':2.,'mud_squelch':.8,'whoosh_passby':1.6,'fireworks':3.5,'crowd_ooh':2.,'crowd_gasp':1.6}
AMB=dict(grada=('amb_stadium',-22),zonas=('amb_stadium',-30),arena=('amb_stadium',-27),robo=('amb_stadium',-29),noche=('amb_field',-26),final=('amb_stadium',-27),mar=('amb_beach',-21),playa=('amb_beach',-21),isla=('amb_beach',-20),vias=('amb_field',-24),jardin=('amb_field',-22),canon=('amb_field',-22),mercado=('amb_field',-20),arbusto=('amb_field',-22),gimnasio=('amb_gym',-27),cumbre=('viento',-24),llano=('viento',-21),dentro=('viento',-15),hielo=('viento',-25),sauna=('fuego2',-27),capsula=('motor2',-30),luna=('motor2',-34),boveda=('motor2',-33))
EVS=dict(rie=[(0,'crowd_laugh',-9,2.6)],corea=[(0,'crowd_chant_loop',-9,3.4),(0,'crowd_cheer',-16)],uh=[(0,'crowd_ooh',-9)],frio=[(0,'latido',-9,7.)],calla=[(0,'crowd_gasp',-13)],palma=[(0,'palmada',-5,.3),(.55,'palmada',-5,.3),(1.0,'palmada',-6,.3)],corte=[(0,'sub_drop',-7)],motor=[(-.1,'riser',-14,1.2)],
 r=[(.16*i,'luz%d'%i,-13,.35) for i in range(11)],u4=[(.62*i,'luz%d'%i,-9,.4) for i in range(4)],u6=[(.62*i,'luz%d'%(4+i),-9,.4) for i in range(2)],u9=[(.55*i,'luz%d'%(6+i),-9,.4) for i in range(3)],u10=[(0,'luz9',-8,.5)],u11=[(0,'luz10',-6,.7),(0,'impact_big',-14)],f6=[(.52*i,'luz%d'%i,-11,.4) for i in range(6)],f9=[(.6*i,'luz%d'%(6+i),-10,.4) for i in range(3)],f10=[(0,'luz9',-9,.5)],f11=[(0,'luz10',-8,.6)],f12=[(0,'campanon',-3,3.),(0,'sub_drop',-6)],lagus=[],lagus2=[],lagtv=[],arregla=[(0,'raspa',-12,1.),(.55,'pop_in',-9)],palabra=[(0,'raspa',-11,1.1),(.95,'trophy_shine',-10)],fuegos=[(0,'fireworks',-9,3.)],papel=[(.0,'pop_in',-16)],balanza=[(0,'rope_creak',-9),(1.1,'impact_big',-13)],pesa=[(0,'scoreboard_beep',-14)],lanza=[(0,'boing',-5),(.05,'whoosh_heavy',-6),(.2,'crowd_gasp',-9)],clava=[(-1.0,'caida',-14,1.),(0,'impact_big',-3),(0,'island_crack',-8)],
 cima=[(0,'riser',-14,1.6)],sube1=[(0,'footsteps_run_loop',-13,1.2),(1.0,'whoosh_passby',-12)],sube2=[(0,'footsteps_run_loop',-13,1.2),(1.0,'whoosh_passby',-12)],sube3=[(0,'footsteps_run_loop',-13,1.5),(1.2,'whoosh_passby',-9)],fin_sube=[(0,'impact_punch',-10)],
 tapon=[(0,'corcho',-5,.4)],vacia=[(0,'desague',-8,2.8)],pez=[(.2,'agua',-14,.5),(.8,'agua',-16,.5),(1.4,'agua',-16,.5)],tazas=[(.1*i,'tintin',-19,.12) for i in range(16)],salen=[(0,'whistle',-15)],zas=[(0,'whoosh_heavy',-3),(.05,'whoosh_passby',-5)],cabina=[(0,'motor',-12,3.),(0,'viento',-15,4.)],freno=[(0,'chirrido',-12,1.)],vaca=[(.3,'mu',-9,1.2)],vuelve=[(-.5,'whoosh_passby',-8),(.1,'chirrido',-18,.4)],
 cangrejo=[(.16*i,'tic',-14,.05) for i in range(20)],suena=[(0,'telefono',-9,1.0),(1.2,'telefono',-9,1.0)],entierra=[(.3+.42*i,'sand_land',-9) for i in range(4)],globos=[(0,'pop_in',-10),(.2,'trophy_shine',-14)],pum=[(.16*i,'pop_in',-4) for i in range(6)]+[(1.2,'whoosh_fast',-12)],splash=[(0,'agua',-2,1.2),(0,'impact_big',-10)],sale=[(0,'agua',-5,1.)],
 ganso2=[(.1,'cuac',-14,.25)],ganso3=[(.1,'honk',-8,.35)],honk=[(0,'honk',-4,.4)],mini=[(0,'viento',-13,2.)],grandes=[(0,'trueno',-7,2.4),(.2,'viento',-11,5.)],volar=[(0,'rope_creak',-8),(.3,'whoosh_heavy',-8),(1.1,'mu',-10,1.1)],aspira=[(0,'whoosh_heavy',-4),(.1,'caida',-16,.9)],vaca2=[(.6,'mu',-9,1.2)],para=[(0,'time_freeze',-10)],caen=[(0,'boing',-12),(.1,'caida',-13,1.)],vacai=[(.1+.22*i,'golpe',-13,.25) for i in range(5)]+[(1.2,'mu',-10,1.)],
 loros=[(.24*i,'loro',-15-(i%3),.2,(-1)**i*.5) for i in range(14)],bananas=[(.12*i,'golpe',-14,.2) for i in range(12)],galleta=[(0,'pop_in',-12)],mochila=[(0,'trophy_shine',-13)],lasers=[(0,'zumbido',-24,3.5),(0,'rope_strain',-13)],moneda=[(.55,'tintin',-9,.5),(.95,'tintin',-12,.4)],alarma=[(.45*i,'sirena',-13,.4) for i in range(6)],crece=[(.13*i,'tintin',-20,.2) for i in range(30)],luxe=[(0,'trophy_shine',-10)],gimnasia=[],
 mesa=[(0,'pop_in',-10)],abuelo=[(.2,'golpe',-15,.2),(.6,'golpe',-15,.2)],corre=[(0,'whoosh_heavy',-4),(.1,'footsteps_run_loop',-12,1.5)],vaca3=[(0,'galope',-9,2.0),(.7,'mu',-10,1.)],sopa=[(.1,'whoosh_fast',-18),(.8,'tintin',-20,.3)],luz1=[(0,'foco',-6,.4)],luz2=[(0,'foco',-6,.4)],luz3=[(0,'foco',-6,.4)],empuja=[(0,'rope_strain',-10)],corre2=[(0,'footsteps_run_loop',-14,2.)],hamaca=[(0,'rope_creak',-11)],luces=[(0,'foco',-6,.4)],pesas=[(0,'impact_punch',-11),(.63,'impact_punch',-12),(1.26,'impact_punch',-12)],potro=[(.1,'boing',-9),(1.35,'boing',-9)],medallas=[(0,'tintin',-10,.5)],avalancha=[(0,'impact_big',-7)]+[(.06*i,'tintin',-15-i%4,.3,(-1)**i*.4) for i in range(34)]+[(1.2,'crowd_cheer',-11)],
 limpia=[(0,'raspa',-13,1.2)],geiser=[(0,'agua',-3,1.6),(0,'impact_big',-10),(.1,'viento',-10,3.)],koala=[(0,'mud_squelch',-9)],huellas=[(0,'trophy_shine',-18)],vaca4=[(.5,'mu',-12,1.2)],samosa=[(0,'pop_in',-11)],tiembla=[(0,'motor',-7,4.),(0,'trueno',-8,3.)],urna=[(.4+.56*i,'papel',-9,.2) for i in range(6)],papeleta=[(0,'papel',-8,.3),(.1,'trophy_shine',-13)],fiesta=[(0,'crowd_cheer',-5),(.2,'fireworks',-9),(1.8,'fireworks',-11)],taza=[(.45,'impact_punch',-12),(.5,'trophy_shine',-13)],cacao=[(.4,'verter',-12,1.5)],regala=[(.0,'crowd_cheer',-5),(.35,'pop_in',-10),(.6,'fireworks',-9),(2.4,'fireworks',-10),(.2,'crowd_chant_loop',-14,3.)],gafas=[(.1,'baton_slap',-14),(.15,'trophy_shine',-12)],bebe=[(.8,'sorbo',-15,.6)],noche=[(0,'crowd_applause',-16)],silencio=[(0,'record_scratch',-9)])
FXS=dict(grillo=[(0,'grillo',-20,1.2)],rueda=[(0,'ball_roll_loop',-9,1.1)],dun=[(0,'dun',-6,1.6)],redoble=[(0,'riser',-13,1.4)],risas=[(0,'crowd_laugh',-11)],cae=[(0,'impact_punch',-9)],clin=[(0,'tintin',-9,.5)],clonc=[(0,'clonc',-2,1.2)],pop=[(0,'pop_in',-7)],publico=[(0,'crowd_applause',-12)])
for z,s in enumerate(S):
    a,b=s['t0'],s['t1']; am=AMB.get(s['n'])
    if z: pon(a-.20,'whoosh_heavy',-10)
    if am: pon(a,am[0],am[1],b-a)
    if 'tit' in s: pon(a+.32,'impact_big',-11); pon(a+.44,'pop_in',-10)
    for t,n in s['V']:
        if n not in EVS: print('sin efecto:',n)
        for r in EVS.get(n,[]): pon(t+r[0],*r[1:])
    for t,n in s['X']:
        for r in FXS.get(n,[]): pon(t+r[0],*r[1:])
    for mv in s['M']:
        t,q=mv[0],mv[1]
        if q=='ve' and abs(mv[3])<60:
            d=float(mv[5]) if len(mv)>5 else 1.; mo=mv[6] if len(mv)>6 else 'salta'
            if mo in('salta','bota'): k=max(1,round(d/.32)); [pon(t+d*(i+1)/k,'pasito',-15 if mv[2]!='TV' else -20,.16) for i in range(k)]
            elif mo in('rueda','empuje'): pon(t,'ball_roll_loop',-13,d)
            elif mo in('desliza','esqui'): pon(t,'whoosh_fast',-13)
            elif mo=='punta': [pon(t+.2*i,'tic',-20,.05) for i in range(round(d/.2))]
        elif q in('cae','cae2'): pon(t+(float(mv[-1]) if q=='cae' else .62),'golpe',-5,.5); pon(t,'whoosh_fast',-16)
        elif q=='vuela' and s['n']!='arena': pon(t,'whoosh_heavy',-9)
    for t,d,c,e,i_,tx in s['L']:
        if e in('euforia','susto','enfado') and c!='FI': pon(t+.02,'boing',-24)
for a,g in json.load(open('marcador.json')): pon(a,'trophy_shine' if g=='U' else 'scoreboard_beep',-11); pon(a+.06,'pop_in',-13)
C={}
for t,n,g,d,pan in SX:
    f_=D+n+'.flac'
    if os.path.exists(f_):
        if n not in C: x=load(f_); pk=np.sort(np.abs(x).ravel())[-max(1,len(x)//2000)]; C[n]=(x/pk*.5).astype(np.float32)
        x=C[n]; d=d or LAR.get(n,2.5)
        if n.startswith('amb'): x=x/10**(db(x)/20)*.13; x=np.tile(x,(int(d*SR/len(x))+1,1))
        if d and len(x)>d*SR: x=x[:int(d*SR)].copy(); k=min(len(x)//3,int(.25*SR)); x[-k:]*=np.linspace(1,0,k)[:,None]
    else:
        x=sint(n,d or .8); x=x/np.sort(np.abs(x))[-max(1,len(x)//2000)]*.5; x=np.repeat(x[:,None],2,1).astype(np.float32); k=min(480,len(x)//4); x[-k:]*=np.linspace(1,0,k)[:,None]
    if pan: x=x*np.array((1-max(0,pan),1+min(0,pan)),np.float32)
    i=max(0,int(t*SR)); q=min(len(x),N-i)
    if q>0: fx[i:i+q]+=x[:q]*10**(g/20)
fx*=(10**((1-4*vv)/20))[:,None]; print('efectos',len(SX))
y=m+fx+vo[:,None]; sf.write('_p.wav',y,SR,subtype='FLOAT')
def lu(f): r=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.splitlines(); return float([q for q in r if q.strip().startswith('I:')][-1].split()[1]),float([q for q in r if 'Peak:' in q][-1].split()[1])
g=-14-lu('_p.wav')[0]
for _ in range(4):
    subprocess.run(['ffmpeg','-v','error','-y','-i','_p.wav','-af',f'volume={g}dB,aresample=192000,alimiter=limit=0.79:level=0:attack=4:release=60,aresample=48000','-c:a','flac','-sample_fmt','s32','mix.flac']); I,tp=lu('mix.flac')
    if abs(I+14)<.2: break
    g+=-14-I
os.remove('_p.wav'); print('LUFS',I,'TP',tp,'| música bajo voz',round(db(vo[hab])-db(m[hab]),1),'| pistas',sorted(set(MU.values())))
q=[db(m[int(i*SR):int((i+1)*SR)]) for i in range(int(N/SR)-1)]; print('música por segundo, relativa a la voz: min',round(min(q)-db(vo[hab]),1),'max',round(max(q)-db(vo[hab]),1))

h=[(i,round(v-db(vo[hab]),1)) for i,v in enumerate(q) if v-db(vo[hab])<-25]; print('segundos flojos',len(h),h[:40])
