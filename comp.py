# compositor: python3 comp.py f t1 t2 … (fotos) | r f0 f1 salida.mp4
import json,sys,os,subprocess
from dib import *
T=json.load(open('tl.json')); SC=T['S']
C0=((0,-12,2.15),(0,0,1.35),35.); NOM=dict(US='us',BR='br',MX='mx',AR='ar',IN='in',ID='id',ES='es',FR='fr',IT='it',CN='cn',RU='ru',GB='gb',CA='ca')
SPR=dict(monkey='monkey_',komodo='komodo_',mate='mate_',car='car_',ball='ball_',piranha='piranha'); NF=dict(baggs=3,capy=8,bear=8,komodo_=8,monkey_=6,piranha=4,rick=3,bus=3,scoot=3,car_=3,truck=3,phone=2,gavel=3,tornado=8,hielo=2)
MIRA=dict(rick=1,scoot=1,car_=1,bus=-1,truck=-1); ESC=float(os.environ.get('ESC','220')); PLW=0
GAN=dict(jungle_d=1.30,river_d=1.45,volcano_n=1.30,crater_d=1.25,monsoon_d=1.12,plaza_n=1.10,beach_n=1.12,tower_n=1.12)
VUELO=json.load(open('vuelo.json')); NV=54
def cam_de(p,o,l):
    p,o=np.array(p,float),np.array(o,float); f=o-p; f/=np.linalg.norm(f); r=np.cross(f,(0,0,1)); r/=np.linalg.norm(r); u=np.cross(r,f); return p,r,u,f,l/36*W
CAM0=cam_de(*C0)
def pr(P,cam=CAM0):
    p,r,u,f,k=cam; d=np.array(P,float)-p; z=max(.3,d@f); return W/2+k*(d@r)/z,H/2-k*(d@u)/z,k/z
def vuelo_cam(n,u):
    a=VUELO.get(n,[-7,-19,7.5,-1]); e=1-(1-u)**2.6; p=[a[i]+(C0[0][i]-a[i])*e for i in range(3)]; o=[a[3]*(1-e),2*(1-e),1.35+1.1*(1-e)]; return cam_de(p,o,30+5*e)
@functools.lru_cache(7)
def placa(n,v):
    f=f'pl/{n}_{v}.jpg'
    if not os.path.exists(f): f=f'pl/{n}_d.jpg'
    if not os.path.exists(f): return np.full((720,1280,3),110,np.uint8)
    a=cv2.imread(f); g=GAN.get(n+'_'+v); return a if not g else cv2.LUT(a,np.clip(255*(np.arange(256)/255.)**(1/g)*(1+.12*(g-1)),0,255).astype(np.uint8))
@functools.lru_cache(5)
def frente(n,v):
    f=f'pl/{n}_{v}_fg.png'; f=f if os.path.exists(f) else f'pl/{n}_d_fg.png'
    if not os.path.exists(f): return None
    a=cv2.imread(f,-1); 
    if a is None or a.shape[2]<4 or a[...,3].max()==0: return None
    return cv2.GaussianBlur(a,(0,0),a.shape[1]/2560*5)
# ------------------------------------------------- preparación de cada escena
@functools.lru_cache(60)
def suelo(n):
    al=sprite(n,0)[1]; r=np.where(al.max(1)>.3)[0]; return max(0.,(al.shape[0]-1-r[-1])/ESC-.03)
def arg(f,k): return f[len(k)+1:]
for si,s in enumerate(SC):
    s['c']={c:dict(x=x,z=z,r=r,en=-9,ini=(x,z)) for c,x,z,r in s['cast']}; s['mov']=[]; s['obj']=[]; s['ev']=[]; s['fon']=[(s['t0']-1,s['set'],'d')]; s['est']=[]; vis=s['set']; var='d'; cor=False
    for j,l in enumerate(s['L']):
        t,d=l['t'],l['d']
        for f in l['F']:
            k=re_=f.split(':')[0]; a=arg(f,k) if ':' in f else ''
            if f[0]=='+':
                n,q=f[1:].split('@'); q=q.split(','); n=SPR.get(n,n); x,z=float(q[0]),float(q[1]); an=q[2]; x,z=dict(komodo_=(1.75,-1.1),monkey_=(.25,-.7),capy=(.25,-.7),bear=(1.5,1.4)).get(n,(x,z))
                if an.startswith('drive') : z=3.2 if z<.8 else 4.6
                s['obj'].append(dict(n=n,x=x,z=z,an=an,t=t-.05 if an!='drop' else t+.02,fin=s['t1'],cut=cor,set=vis))
            elif k=='enter': c,q=a.split('@'); q=[float(v) for v in q.split(',')]; s['c'][c]=dict(x=q[0],z=q[1],r=q[2] if len(q)>2 else 1.,en=t-.42,ini=(q[0],q[1]))
            elif k=='cut': cor=True; vis={'storm':'siberia','traffic':'street'}.get(a,a); s['fon'].append((t-.06,vis,'d'))
            elif k=='cutend':
                vis=s['set']; cor=False; tc=t+d+.40 if 'run' in l['F'] else t-.06; s['fon'].append((tc,vis,var)); s['ev'].append(dict(k='cutend',a='',t=tc,d=d,c=l['c']))
                for o in s['obj']:
                    if o['cut'] or o['n']=='capy': o['fin']=min(o['fin'],tc)
            elif k in('night','sunrise','sunset'): var='n' if k=='night' else 's'; s['fon'].append((t,vis,var))
            else: s['ev'].append(dict(k=k,a=a,t=t,d=d,c=l['c']))
    for e in s['ev']:
        if e['k']=='hat':
            for o in s['obj']:
                if o['n']=='hat': o['fin']=min(o['fin'],e['t'])
    for o in s['obj']:
        # las raciones nuevas sustituyen a la anterior del mismo sitio
        for q in s['obj']:
            if q is not o and q['t']>o['t'] and q['an']=='drop' and o['an']=='drop' and abs(q['x']-o['x'])<.16 and o['n']!='grill': o['fin']=min(o['fin'],q['t'])
HP=[(0,100.)]; HORA=[]; PUN=[(0,0)]
for s in SC:
    if s['id'][0] in 'bmadoeftcrz' and s['id'] in('b1','m1','a1','d1','o1','e1','f1','t1','c1'): HP.append((s['t0'],max(HP[-1][1],85 if s['id']!='b1' else 100)))
    if s['hora'] not in('--',''): HORA.append((s['t0'],float(s['hora'].split(':')[0])+float(s['hora'].split(':')[1])/60))
    for e in s['ev']:
        if e['k']=='hp': HP.append((e['t']+.3,float(e['a'])))
        if e['k']=='clock': HORA.append((e['t'],float(e['a'])))
        if e['k']=='stamp': PUN.append((e['t'],PUN[-1][1]+1))
def ult(L,t):
    i=max((k for k,v in enumerate(L) if v[0]<=t),default=0); return i
def suave(L,t,d=.8):
    i=ult(L,t); 
    if i==0: return L[0][1]
    return L[i-1][1]+(L[i][1]-L[i-1][1])*ss((t-L[i][0])/d)
def evs(s,k,t=None,a=None): return [e for e in s['ev'] if e['k']==k and (t is None or e['t']<=t) and (a is None or e['a']==a)]
def activo(s,k,t,cola=0.): return next((e for e in s['ev'] if e['k']==k and e['t']-.03<=t<e['t']+e['d']+cola),None)
def nivel(s,k,c,t):
    """estados con valor: red:US1, frozen:US0, wet:US …"""
    v0=v=0.; tt=-9
    for e in s['ev']:
        if e['k']==k and e['a'][:2]==c and e['t']<=t: q=e['a'][2:]; v0=v; v=float(q) if q else 1.; tt=e['t']
    return v0+(v-v0)*ss((t-tt)/.45),t-tt
# ------------------------------------------------- personajes
EST=dict(US=(2.0,.05,.03),BG=(3.3,.03,.07),BR=(2.6,.09,.07),MX=(1.7,.04,.05),AR=(1.1,.025,.03),IN=(1.9,.03,.10),ID=(1.2,.05,.02),ES=(2.9,.08,.04),FR=(1.0,.015,.05),IT=(2.3,.06,.09),CN=(3.0,.02,.02),RU=(.8,.03,.03),GB=(.9,.01,.02),CA=(1.6,.03,.04))
def linea(s,t):
    L=s['L']; i=max((k for k,l in enumerate(L) if l['t']<=t),default=-1); return i,(L[i] if i>=0 else None)
def pers(s,c,t):
    q=s['c'][c]; 
    if t<q['en']: return None
    i,l=linea(s,t); L=s['L']; hab=l is not None and l['c']==c and t<l['t']+l['d']+.05 and not l['mudo']; bo=0.
    if hab: u=(t-l['t'])*30; k=int(u); e=l['en']; bo=(e[min(k,len(e)-1)]*(1-u+k)+e[min(k+1,len(e)-1)]*(u-k)) if k<len(e) else 0
    f,am,ro=EST[c]; ph=sum(map(ord,c)); x,z,r=q['x'],q['z'],q['r']; h=0.; rot=ro*math.sin(t*f*2.1+ph); sq=1+.018*math.sin(t*f*2.6+ph); mx=0.
    if hab: h+=abs(math.sin((t-l['t'])*f*2.4))*am*(.5+bo)*1.5; sq*=1+.05*(bo-.35); rot+=ro*.6*math.sin((t-l['t'])*f*3.1)
    # emoción: la de su última línea; si calla, reacciona
    em='neutral'; te=-9; ant='neutral'
    for k,o in enumerate(L):
        if o['t']-.12>t: break
        if o['c']==c and o['e'] in EM: ant,em,te=em,o['e'],o['t']-.12
    if not hab and t-te>3.2 and em in('panic','shock','angry','splat','dizzy'): ant,em,te=em,'worry' if c in('US','BG') else 'calm',te+3.2
    # llegada
    if q['en']>-5:
        u=(t-q['en'])/.62
        if u<1.6: sd=1 if x>0 else -1; e=eo(u); x0=x+sd*6.5*(1-e); rot+=-sd*(x-x0)*-1/r*.9 if False else sd*(x0-x)/r*-1*-.8; x=x0; h+=abs(math.sin(u*7))*.28*(1-cl(u)); sq*=1-.12*math.exp(-6*max(0,u-1))*math.sin(max(0,u-1)*20)*(u>1)
    # sucesos
    for e in s['ev']:
        dt=t-e['t']; 
        if dt<0: continue
        k,a=e['k'],e['a']
        if k=='jump' and e['c'] in(c,'BG') and dt<.9 and (e['c']==c or c in('US','BG')): h+=.75*max(0,math.sin(math.pi*dt/.45))*(dt<.45)+.35*max(0,math.sin(math.pi*(dt-.45)/.4))*(.45<dt<.85); sq*=1-.18*math.exp(-9*abs(dt-.46))
        elif k=='shake' and dt<.7: x+=.05*math.sin(t*70+ph)*(1-dt/.7)
        elif k=='dance' and dt<e['d']+4: b=t*2.2*math.pi+ph; h+=.24*abs(math.sin(b)); rot+=.26*math.sin(b); mx+=.18*math.sin(b*.5)
        elif k=='spin' and a==c and dt<1.7: rot+=ss(dt/1.7)*6.2832*2; h+=.5*math.sin(math.pi*cl(dt/1.2))
        elif k=='roll' and a==c and dt<2.6: mx+=1.5*math.sin(dt*2.4); rot+=mx/r
        elif k=='fly' and a==c: x+=2.8*dt*dt*.4; h+=5.5*max(0,dt-.45)**1.5; rot+=9*max(0,dt-.3); z+=2*dt
        elif k=='run' and dt<e['d']+.40: b=ss(dt/(e['d']+.4)); x+=10*b*b*(1.+.12*(ph%3)); rot-=10*b*b/r; h+=.25*abs(math.sin(dt*13+ph))
        elif k=='climb' and dt<e['d']+.2: b=dt*3.1+ph*.4; h+=.55*abs(math.sin(b)); sq*=1-.12*abs(math.cos(b))**6
        elif k=='sink' and dt<e['d']+.7: h-=.42*ss(dt/e['d'])*(1-ss((dt-e['d'])/.4)); 
        elif k=='cross' and c=='US' and not any(e['t']<w['t']<=t for w in evs(s,'cutend')):
            u=dt/max(1.2,e['d']+.4); 
            if u<1: z+=6.6*ss(u); h+=.10*abs(math.sin(dt*9)); rot+=u*5; x+=.5*math.sin(u*9)
            else: z+=6.6
        elif k=='kick' and c=='BG' and .75<dt<1.5: rot+=.5*math.sin((dt-.75)*20)*math.exp(-4*(dt-.75))
        elif k=='wobble' and dt<e['d']+.4: rot+=.35*math.sin(dt*8)*(c=='US')
        elif k in('gondola','boatfast') and dt<40: h+=.05*math.sin(t*2.+x*.3)
        elif k=='flash' and dt<.5: sq*=1.02
        elif k=='confetti' and dt<2.4 and c!='BG': h+=.16*abs(math.sin(t*6+ph))
        elif k=='crowd2' and dt<e['d']+3 and c=='US': mx+=.12*math.sin(t*9)
        elif k=='speed' and dt<9: x+=.03*math.sin(t*47+ph); h+=.02*math.sin(t*61+ph)
        elif k=='tornado' and dt<5: x+=.10*math.sin(t*31+ph)*cl(dt/2); rot+=.12*math.sin(t*9)
        elif k=='snap' and c=='IT' and dt<1.5: h+=.5*math.exp(-4*dt)*abs(math.sin(dt*11))
        elif k=='cutend' : pass
    fz,_=nivel(s,'frozen',c,t); x+=.028*fz*math.sin(t*63+ph)
    ga,_=nivel(s,'fat',c,t); r*=1+.30*ga; ml,_=nivel(s,'melt',c,t); fl_,tf=nivel(s,'flat',c,t); 
    if c=='BG' and any(e['a']=='BG' for e in evs(s,'flat',t)) : fl_=fl_*(1-ss((t-max(e['t'] for e in evs(s,'flat',t)) -7)/.4))
    if c=='US' and activo(s,'crowd2',t): pass
    if c=='US' and fl_>0 and any(tf>=t-w['t'] for w in evs(s,'cutend',t)): fl_*=1-ss((t-max(w['t'] for w in evs(s,'cutend',t)))/.3)
    wd=1.
    if ml>0: sq*=1-.52*ml; wd*=1+.08*ml
    if fl_>0: sq*=1-(.50 if c=='BG' else .26)*fl_; wd*=1+(.22 if c=='BG' else -.10)*fl_
    if te>-5 and t-te<.35: sq*=1+.09*math.sin((t-te)*18)*math.exp(-7*(t-te))
    # mirada
    if hab: o=next((L[k]['c'] for k in range(i-1,-1,-1) if L[k]['c'] not in(c,'N') and L[k]['c'] in s['c']),None); 
    else: o=l['c'] if l and l['c']!='N' else None
    mi=[.22*math.sin(t*.7+ph),.1*math.sin(t*.9+ph)]
    if o in s['c'] and o!=c: d=s['c'][o]['x']-x; mi=[cl(d/2.4,-1,1)*(.62 if hab else .85),.05]
    if hab and int((t-l['t'])/1.5)%2==1: mi=[mi[0]*.25,0]
    ob=[p for p in s['obj'] if p['t']-.05<=t<min(p['fin'],p['t']+1.7) and p['set']==fondo_de(s,t)[0]]
    if ob: mi=[cl((ob[-1]['x']-x)/1.6,-1,1),.55 if ob[-1]['an']=='drop' and t-ob[-1]['t']>.25 else -.4 if ob[-1]['an']=='drop' else 0]
    if any(activo(s,k,t,.8) for k in('icefall','sunrise','zoomout','smoke','tornado')) and not hab: mi=[mi[0]*.3,-.75]
    bl=math.exp(-((((t+ph*.37)%3.4)-1.7)/.055)**2); return dict(x=x+mx,z=z,r=r,h=h,rot=rot,sq=sq,wd=wd,em=em,ant=ant,ke=ss((t-te)/.16),bo=bo,mi=mi,bl=bl,hab=hab)
def fondo_de(s,t): f=s['fon'][ult(s['fon'],t)]; return f[1],f[2]
# ------------------------------------------------- plano y cámara
def plano(s,t):
    P=s['P']; i=max((k for k,p in enumerate(P) if p['t']<=t+1e-6),default=0); return P[i],t-P[i]['t']
def encuadre(s,t):
    p,q=plano(s,t); u=cl(q/max(.3,p['d']))
    if p['k']=='vuelo': return None,p,q
    z=p['z0']+(p['z1']-p['z0'])*ss(u); X=[]
    if p['k'] in('cara','dos'):
        for c in dict.fromkeys(p['c']):
            if c in s['c'] : 
                a=pers(s,c,max(t,s['c'][c]['en']+.7)); 
                b=s['c'][c]; X.append((b['x']*.8+(a['x'] if a else b['x'])*.2,b['z'],b['r']*(1.0 if c!='BG' else 1.05)))
        if 'p' in p: X.append((p['p'][0],p['p'][1],.4))
        A=[pr((x,y,r)) for x,y,r in X]; cx=(min(a[0] for a in A)+max(a[0] for a in A))/2; cy=sum(a[1] for a in A)/len(A)-18/z; an=max(a[0] for a in A)-min(a[0] for a in A)+2.7*max(a[2] for a in A)
        if p['k']=='cara': z*=min(1.25,max(.85,1/max(.55,X[0][2])**.6)) 
        z=min(z,W/an*.98) if p['k']=='dos' else z; z=max(1.,z); cx+=p.get('dx',0)*60
        i,l=linea(s,t)
        if p['k']=='cara' and len(s['c'])>1: o=[v['x'] for k,v in s['c'].items() if k not in p['c'] and t>v['en']]; m=(sum(o)/len(o)-X[0][0]) if o else 0; cx+=(42 if m>0 else -42)/z*1.6
    else: cx,cy=W/2,H/2-6*(z-1)*10
    cx+=5*math.sin(t*.9)/z; cy+=3.5*math.sin(t*1.23+1)/z; sh=0.
    for e in s['ev']:
        dt=t-e['t']
        if e['k'] in('shake','icefall','kick') and 0<=dt<.75: sh+=13*(1-dt/.75)
        if e['k'] in('rumble','boatfast','speed','tornado') and 0<=dt<e['d']+.5: sh+=2.6
    cx+=sh*math.sin(t*83)/z; cy+=sh*math.cos(t*71)/z
    hw,hh=W/2/z,H/2/z; return (cl(cx,hw,W-hw),cl(cy,hh,H-hh),z),p,q
def corta(I,e,modo=cv2.INTER_LINEAR):
    cx,cy,z=e; k=I.shape[1]/W; M=np.array([[k/z,0,(cx-W/2/z)*k],[0,k/z,(cy-H/2/z)*k]],np.float32); q=k/z
    if q>1.5: M2=M.copy(); I2=I
    return cv2.warpAffine(I,M,(W,H),flags=(cv2.INTER_AREA if False else cv2.INTER_LINEAR)|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
@functools.lru_cache(8)
def media(n,v): a=placa(n,v); return cv2.resize(a,(1280,720),interpolation=cv2.INTER_AREA) if a.shape[1]>1400 else a
@functools.lru_cache(40)
def luzde(n,v):
    a=media(n,v).astype(np.float32)/255; ar=a[:int(len(a)*.36)].reshape(-1,3).mean(0)[::-1]; ab=a[int(len(a)*.6):].reshape(-1,3).mean(0)[::-1]; m=(ar*.5+ab*.5); m=m/max(m.max(),.05); br=float(np.clip((a.mean()*1.6)**.45,.62,1.06)); return tuple(.62+.38*m),br
def base(s,t,e,p):
    """fondo ya encuadrado, con fundido de día a noche"""
    F=s['fon']; i=ult(F,t); _,n,v=F[i]; I=corta(placa(n,v) if e[2]>1.3 else media(n,v),e); dt=t-F[i][0]
    if i>0 and F[i-1][1]==n and v!=F[i-1][2] and dt<1.1: J=corta(placa(n,F[i-1][2]) if e[2]>1.3 else media(n,F[i-1][2]),e); I=cv2.addWeighted(I,ss(dt/1.1),J,1-ss(dt/1.1),0)
    if e[2]>1.32: I=cv2.GaussianBlur(I,(0,0),min(5.5,(e[2]-1.2)*5.2))
    return I.astype(np.float32)/255,n,v
def sombra(F,x,y,w,op):
    w=int(w); h=int(w*.26); 
    if w<6 or h<3: return
    X,Y=int(x-w),int(y-h); a,b,c,d=max(0,X),max(0,Y),min(W,X+2*w),min(H,Y+2*h)
    if a>=c or b>=d: return
    yy,xx=np.mgrid[b-Y:d-Y,a-X:c-X].astype(np.float32); q=((xx-w)/w)**2+((yy-h)/h)**2; F[b:d,a:c]*=(1-op*np.clip(1-q,0,1)**1.1)[...,None]
class Q: pass
def cuadro(t):
    si=max(k for k,s in enumerate(SC) if s['t0']<=t+1e-6); s=SC[si]; e,p,q=encuadre(s,t); n,v=fondo_de(s,t)
    if e is None:
        k=min(NV-1,int(q/1.8*NV)); f=f'pl/{n}_v{k:03d}.jpg'; cam=vuelo_cam(n,k/(NV-1)); z=1.; e=(W/2,H/2,1.)
        if os.path.exists(f): F=cv2.imread(f); F=(F if F.shape[1]==W else cv2.resize(F,(W,H),interpolation=cv2.INTER_LINEAR)).astype(np.float32)/255
        else: u=k/(NV-1); e=(W/2+90*(1-u)*(1 if si%2 else -1),H/2,1.42-.42*eo(u)); F,n,v=base(s,t,e,p); cam=CAM0
        vu=cam is not CAM0
    else: F,n,v=base(s,t,e,p); cam=CAM0; vu=False
    ex,ey,ez=e; amb,br=luzde(n,v); A=lambda P:(lambda a:((a[0]-ex)*ez+W/2,(a[1]-ey)*ez+H/2,a[2]*ez))(pr(P,cam))
    S_=ca.ImageSurface(ca.FORMAT_ARGB32,W,H); 
    def lienzo(): nonlocal S_; S_=ca.ImageSurface(ca.FORMAT_ARGB32,W,H); return ca.Context(S_)
    def vuelca(op=1.):
        S_.flush(); b=np.frombuffer(S_.get_data(),np.uint8).reshape(H,W,4); ys=np.where(b[...,3].max(1)>0)[0]
        if len(ys)==0: return
        a,c=ys[0],ys[-1]+1; b=b[a:c].astype(np.float32)/255; F[a:c]*=1-b[...,3:]*op; F[a:c]+=b[...,:3]*op
    # cosas lejanas
    ice=next((x for x in evs(s,'icefall',t) if t<x['t']+2.2),None)
    if ice:
        dt=t-ice['t']; 
        for k in range(3): y=5.6-9.8*max(0,dt-.1*k)**2*.55; X,Y,E=A((-3.4+k*2.6,23,y-1)); O=sprite('hielo',k%2) if os.path.exists('ob/hielo_0.png') else None; R=O and afin(*O,E/ESC*1.35,E/ESC*1.35,dt*(1.2-k)); (pega(F,*R,X,Y) if R and y>-1.6 else 0)
        if dt>.9: cx=lienzo(); r_=random.Random(4); u=(dt-.9)/1.2; [cx.arc(*A((-4.5+9*r_.random(),22,-.2+(3+5*r_.random())*u-6*u*u))[:2],4+9*r_.random(),0,7) or cx.close_path() or cx.new_sub_path() for _ in range(70)]; cx.set_source_rgba(.9,.97,1,.9*(1-u)); cx.fill(); vuelca()
    tor=next(iter(evs(s,'tornado',t)),None)
    if tor and fondo_de(s,t)[0]=='highway':
        dt=t-tor['t']; X,Y,E=A((-7+3.2*dt,24-3.6*min(dt,4.4),0)); O=sprite('tornado',int(t*12)%8); R=afin(*O,E/ESC*(1.7),E/ESC*(1.7),.04*math.sin(t*5)); (pega(F,*R,X,Y-R[1].shape[0]*.47) if R else 0)
    # multitud detrás
    cr=evs(s,'crowd',t)+evs(s,'crowd2',t)
    COSAS=[]
    if cr and fondo_de(s,t)[0]==s['set']:
        c=NOM[(evs(s,'crowd',t) or [dict(a='CN')])[-1]['a'][:2]] ; r_=random.Random(6); N=30 if evs(s,'crowd2',t) else 17; t1=cr[0]['t']
        for k in range(N): x=-6.6+13.2*(k+.5)/N+r_.uniform(-.25,.25); z=r_.uniform(1.9,3.4) if k%3 or N==17 else r_.uniform(-1.,.6); r=r_.uniform(.30,.48); ph=r_.uniform(0,6); z=z if z>1 or abs(x)>3.6 else 2.2+z*.5; COSAS.append((z,'mini',(c,x,r,ph,t1)))
    for c in s['c']:
        a=pers(s,c,t) if not (n=='siberia' and s['set']=='studio' and c not in('US','BG')) else None
        if a: COSAS.append((a['z'],'per',(c,a)))
    for o in s['obj']:
        if o['t']<=t<o['fin'] and (o['set']==n): COSAS.append((o['z']-(.02 if o['an']=='drop' else 0),'obj',o))
    COSAS.sort(key=lambda x:-x[0]); pil=None
    for z_,tipo,o in COSAS:
        if tipo=='mini':
            c,x,r,ph,t1=o; u=mue(t-t1-abs(x)*.06,2,6); 
            if u<.03: continue
            h=.22*abs(math.sin(t*5.5+ph)); X,Y,E=A((x,z_,r*u+h)); sombra(F,*A((x,z_,0))[:2],r*E*1.05,.42); O,al=esfera(c,2*r*E*u,.2*math.sin(t*4+ph),0,amb=amb,oscuro=br*.94); pega(F,O,al,X,Y)
            cx=lienzo(); cara(cx,X,Y,r*E*u,'happy' if ph<4 else 'proud',(cl(-x/4,-1,1),0),.5*abs(math.sin(t*7+ph))); vuelca()
        elif tipo=='per':
            c,a=o; r=a['r']; rx,ry=r*a['wd']/a['sq']**.45,r*a['sq']; X,Y,E=A((a['x'],a['z'],ry+a['h'])); 
            if X<-400 or X>W+400 or Y<-500: continue
            g=A((a['x'],a['z'],0)); so=cl(1-a['h']/3); sombra(F,g[0],g[1]+2,rx*E*(1.12+.1*a['h']),.55*so)
            if c=='BG':
                k=r/.7*.78; f=0 if a['mi'][0]<-.35 else 2 if a['mi'][0]>.35 else 1; O=sprite('baggs',f); sx,sy=E/ESC*k*a['wd']/a['sq']**.45,E/ESC*k*a['sq']; R=afin(np.minimum(O[0]*br*1.16*np.array(amb[::-1],np.float32),O[1][...,None]),O[1],sx,sy,a['rot']); alto=2.7*k*a['sq']; Yc=g[1]-(a['h'])*E-alto*E*.47
                if R: pega(F,*R,g[0],Yc)
                cx=lienzo(); yo=.93 if f==1 else .95; dx=(-.10 if f==0 else .10 if f==2 else 0)*k; cy_=1.12*k*a['sq']; ca_,sa=math.cos(a['rot']),math.sin(a['rot']); cyy=(cy_-alto*.47)*E; cara(cx,g[0]+dx*E*ca_+cyy*sa,Yc-cyy*ca_,.80*k*E,a['em'],(a['mi'][0]*.6,a['mi'][1]),a['bo'],a['bl'],t,(a['wd'],a['sq']),a['rot'],a['ant'],a['ke'],(.93,.66,.16)); vuelca(); continue
            ti=None; re_,_=nivel(s,'red',c,t); fz,_=nivel(s,'frozen',c,t); gr,_=nivel(s,'green',c,t); we,tw=nivel(s,'wet',c,t)
            if re_>.02: ti=(re_*.62*(1+.12*math.sin(t*9)),(1,.12,.05))
            elif fz>.02: ti=(fz*.52,(.45,.78,1))
            elif gr>.02: ti=(gr*.45,(.45,.85,.25))
            if activo(s,'hotcold',t) and c in('US','RU'): ti=(.45,(1,.3,.1)) if int((t-activo(s,'hotcold',t)['t'])*2.2)%2==0 else (.45,(.4,.75,1))
            d=2*max(rx,ry)*E; O,al=esfera(NOM[c],min(d,900),a['rot'],0,amb=amb,oscuro=br,tinte=ti)
            if d>900: O,al=cv2.resize(O,(int(d),int(d))),cv2.resize(al,(int(d),int(d)))
            if abs(rx-ry)>.004*r: wh=(max(4,int(2*rx*E)),max(4,int(2*ry*E))); O,al=cv2.resize(O,wh,interpolation=cv2.INTER_AREA),cv2.resize(al,wh,interpolation=cv2.INTER_AREA)
            pega(F,O,al,X,Y); cx=lienzo(); R_=r*E; gi=a['rot']%(2*math.pi); gi=gi-2*math.pi if gi>math.pi else gi; sol_=abs(gi)>1.2 or any(x['k'] in('spin','roll','fly','run','cross') and 0<=t-x['t']<1.8 for x in s['ev'])
            em=a['em']; cara(cx,X,Y,R_,em,a['mi'],a['bo'],a['bl'],t,(rx/r,ry/r),a['rot'] if sol_ else a['rot']*.75,a['ant'],a['ke'],piel(NOM[c]))
            # añadidos
            if fz>.1:
                for k in range(7): b=-2.5+k*.33; x0,y0=X+rx*E*.93*math.sin(b*.9+1.35),Y-ry*E*(.10+.80*math.cos(b*.9+1.35)); cx.move_to(x0-.07*R_,y0); cx.line_to(x0+.07*R_,y0); cx.line_to(x0,y0+(.20+.10*(k%3))*R_*fz); cx.close_path()
                cx.set_source_rgba(.80,.94,1,.9); cx.fill_preserve(); cx.set_source_rgba(.25,.45,.70,.8); cx.set_line_width(R_*.02); cx.stroke()
            if we>.1 and tw<9:
                for k in range(6): u=(t*.9+k*.37)%1; gota(cx,X+R_*math.sin(k*2.3)*.85,Y+R_*(.1+u*1.0),R_*.055,(1-u)*we)
            sw=next((x for x in evs(s,'sweat',t,c) if t<x['t']+4.5),None)
            if sw or em=='sweat' and a['ke']>.9:
                for k in range(3): u=(t*.8+k/3)%1; gota(cx,X+(-1 if k%2 else 1)*R_*(.62+.15*u),Y-R_*(.60-.95*u*u),R_*.085,1-u*.8)
            if em=='dizzy' or any(x['a']==c and 0<t-x['t']<3 for x in evs(s,'spin',t)):
                for k in range(4): b=t*4+k*1.571; x0,y0,rr_=X+R_*.8*math.cos(b),Y-ry*E*1.08+R_*.16*math.sin(b),R_*.12; [(cx.move_to if j==0 else cx.line_to)(x0+(rr_ if j%2==0 else rr_*.45)*math.sin(j*.628+t*3),y0-(rr_ if j%2==0 else rr_*.45)*math.cos(j*.628+t*3)) for j in range(10)]; cx.close_path(); cx.set_source_rgb(1,.86,.25); cx.fill_preserve(); cx.set_source_rgb(.35,.2,.02); cx.set_line_width(R_*.02); cx.stroke()
            fi=activo(s,'fire',t,.7)
            if fi and c=='US': llama(cx,X+R_*.05,Y+R_*.40,R_*2.1*cl((t-fi['t'])/.2),R_*.42,t,.25+.12*math.sin(t*4))
            sm=next((x for x in evs(s,'steam',t,c) if t<x['t']+x['d']+2),None)
            if sm: [cx.arc(X+sd*(R_*.85+R_*.9*((t*1.5+k*.25)%1)),Y-R_*.35-R_*.4*((t*1.5+k*.25)%1),R_*(.08+.2*((t*1.5+k*.25)%1)),0,7) or cx.close_path() or cx.new_sub_path() for k in range(4) for sd in(-1,1)]; cx.set_source_rgba(1,1,1,.55); cx.fill()
            if em=='love' and a['ke']>.8:
                for k in range(2): u=((t*.7+k*.5)%1); x0,y0,h_=X+(-1 if k else 1)*R_*(.75+.1*math.sin(t*3+k)),Y-R_*(.65+.8*u),R_*.13*(1-u*.4); cx.move_to(x0,y0+h_); cx.curve_to(x0-h_*1.6,y0,x0-h_*.9,y0-h_*1.2,x0,y0-h_*.35); cx.curve_to(x0+h_*.9,y0-h_*1.2,x0+h_*1.6,y0,x0,y0+h_); cx.close_path(); cx.set_source_rgba(1,.30,.42,1-u); cx.fill()
            vuelca()
            if evs(s,'hat',t,c): O=sprite('hat',0); k=E/ESC*r*1.02; R=afin(*O,k,k,a['rot']*.75); pega(F,*R,X+R_*.9*math.sin(a['rot']*.75),Y-ry*E*.98) if R else 0
            tm=activo(s,'tomato',t,3.2)
            if tm and c==('US' if tm['c']=='US' else 'BG' if tm['c']=='BG' else 'US'):
                u=cl((t-tm['t']+.05)/.12); O=sprite('splat',0); k=E/ESC*r*.95*u; R=afin(*O,k,k*(1+.05*(t-tm['t'])),.1); pega(F,*R,X,Y-R_*.05+R_*.07*(t-tm['t'])) if R else 0
        else:
            nn=o['n']; dt=t-o['t']; N=NF.get(nn,1); f=0; x,z,h,an=o['x'],o['z'],0.,0.; k=1.; fl=1; sq=1.
            if not os.path.exists(f'ob/{nn}_0.png'): continue
            if o['an']=='drop': u=dt/.34; h=5.5*(1-u*u) if u<1 else 0; sq=1-.22*math.exp(-9*(dt-.34))*math.cos((dt-.34)*30) if u>=1 else 1.06; k=.78 if nn not in('grill','hat','soda','stool') else .92
            elif o['an'].startswith('drive'): sd=-1 if 'L' in o['an'] else 1; T0=2.6 if nn!='bus' else 3.6; u=((dt+.5*abs(x))%T0)/T0 if nn!='truck' else dt/2.2; x=sd*(-11+22*u); f=int(t*14)%3; fl=sd*MIRA.get(nn,1)
            elif o['an']=='walk': u=cl(dt/2.4); x0=8 if x>-1 else -8; x=x0+(x-x0)*eo(u) if u<1 else x; f=int(t*7)%N if u<.93 else 0; fl=-1 if x0>0 else 1
            elif o['an']=='jumpy': u=(dt%1.35)/1.35; h=-1.5+4.4*4*u*(1-u)*.72; f=int(t*10)%N; an=(u-.5)*2.2; z=-.2
            elif o['an']=='steal': u=cl(dt/.7); f=int(t*9)%N; x=5-(5-x)*eo(u); h=.5*abs(math.sin(dt*6))*(dt<1.4); x+=(max(0,dt-2.6))**2*3
            elif o['an']=='bounce':
                h=abs(math.sin(dt*4))*1.1*math.exp(-.35*dt); an=dt*3; kk=next(iter(evs(s,'kick',t)),None)
                if kk:
                    g_=t-kk['t']; 
                    if g_<.35: u=g_/.35; x=o['x']+(-1.4-o['x'])*u; h=.4+.9*u
                    elif g_<.78: u=(g_-.35)/.43; x=-1.4-1.8*u; h=1.3-.3*u+1.2*u*(1-u)
                    else: u=g_-.78; x=-3.2-6*u; h=1+4*u-4*u*u
                    an=g_*16
            if nn=='capy' and evs(s,'sit',t): u=cl((t-evs(s,'sit',t)[0]['t'])/.55); b=s['c']['BG']; x=x+(b['x']-x)*ss(u); h=1.5*4*u*(1-u)+.62*u; f=0; z=b['z']-.05
            if nn=='phone' and evs(s,'crackphone',t): f=1
            if nn=='milk' or nn=='soda': k*=1.1
            O=sprite(nn,f); X,Y,E=A((x,z,h)); 
            if X<-900 or X>W+900: continue
            g=A((x,z,0)); h0=O[1].shape[0]/ESC; w0=O[1].shape[1]/ESC; sombra(F,g[0],g[1],w0*.42*k*E*cl(1-h/6,.3),.45*cl(1-h/5)) if h>-.2 else 0
            R=afin(O[0]*br*np.array(amb[::-1],np.float32),O[1],E/ESC*k*fl/sq**.5,E/ESC*k*sq,an)
            if R: pega(F,*R,X,Y-(h0*.5-suelo(nn))*k*sq*E)
    # primer plano desenfocado
    fr=frente(n,v) if not vu else None
    if fr is not None and ez<1.75:
        e2=(W/2+(ex-W/2)*1.35,H/2+(ey-H/2)*1.2,ez*1.04); I=corta(fr,e2).astype(np.float32)/255; al=I[...,3:]*(1-cl((ez-1.35)/.4)); 
        if al.max()>.02: F*=1-al; F+=I[...,:3]*al
    # ------------------------------------------------ clima y ambiente
    cx=lienzo(); dib=False
    ra=[x['t'] for x in evs(s,'rain',t)]; rc=[x['t'] for x in evs(s,'clearrain',t)]; 
    if ra and (not rc or max(rc)<max(ra)): lluvia(cx,t); F*=np.array((.93,.86,.82),np.float32); dib=True
    storm=n in('siberia','cars'); wi=1. if activo(s,'wind',t,99) else .25
    if storm or activo(s,'snow',t,99) and n in('glacier','siberia','wall'): nieve(cx,t,150 if storm else 90,wi*.55); dib=True
    for x in evs(s,'confetti',t):
        if t-x['t']<4.6: confeti(cx,t,t-x['t']+.35); dib=True
    sp=next((x for x in evs(s,'splash',t) if t<x['t']+1.),None)
    if sp:
        u=t-sp['t']; r_=random.Random(2); 
        for k in range(60): X0=W*.36+r_.uniform(-120,120); vx,vy=r_.uniform(-520,520),r_.uniform(500,1150); gota(cx,X0+vx*u,H*.80-vy*u+1300*u*u,r_.uniform(5,15),cl(1.6-1.6*u))
        dib=True
    if activo(s,'tomatoes',t,.6) or activo(s,'tomato',t):
        r_=random.Random(int(s['t0'])); 
        for k in range(26):
            u=((t*1.25+k*.137)%1); sd=1 if k%2 else -1; x0=W/2-sd*(W*.62)+sd*W*1.25*u; y0=H*(.35+.4*r_.random())-H*.5*u*(1-u)*(1+r_.random()); r0=14+16*r_.random(); cx.arc(x0,y0,r0,0,7); cx.set_source_rgb(.88,.16,.10); cx.fill_preserve(); cx.set_source_rgb(.35,.03,.03); cx.set_line_width(2.5); cx.stroke(); cx.arc(x0-r0*.35,y0-r0*.35,r0*.22,0,7); cx.set_source_rgba(1,1,1,.7); cx.fill()
        dib=True
    if activo(s,'speed',t,6) or activo(s,'boatfast',t,.5) or activo(s,'wind',t,2) or activo(s,'run',t,.4):
        r_=random.Random(int(t*15)); cx.set_source_rgba(1,1,1,.42); 
        for k in range(26): y=r_.uniform(0,H); l_=r_.uniform(120,460); x0=r_.uniform(-100,W); cx.set_line_width(r_.uniform(1.5,4)); cx.move_to(x0,y); cx.line_to(x0+l_,y); cx.stroke()
        dib=True
    if activo(s,'cheeses',t,1.5) or activo(s,'pastas',t,1.2):
        nn='cheese' if activo(s,'cheeses',t,1.5) else None; vuelca(); cx=lienzo(); r_=random.Random(5)
        for k in range(13):
            u=((t*.42+k*.077)%1); X0,Y0=60+W*r_.random()*.92,-80+(H+180)*u
            if nn and os.path.exists('ob/cheese_0.png'): O=sprite(nn,0); R=afin(*O,.42,.42,t*1.2+k); pega(F,*R,X0,Y0) if R else 0
            else:
                cx.save(); cx.translate(X0,Y0); cx.rotate(t*1.4+k); m=k%4; cx.set_line_cap(ca.LINE_CAP_ROUND)
                for lw,co in((26,(.35,.20,.02)),(18,(1,.80,.36))):
                    cx.set_line_width(lw); cx.set_source_rgb(*co)
                    if m==0: cx.arc(0,0,26,.4,3.6)
                    elif m==1: cx.move_to(-36,0); cx.line_to(36,0)
                    elif m==2: cx.move_to(-34,-20); cx.line_to(34,20); cx.move_to(-34,20); cx.line_to(34,-20)
                    else: [(cx.move_to if j==0 else cx.line_to)(-40+j*4,12*math.sin(j*.9)) for j in range(21)]
                    cx.stroke()
                cx.restore()
        dib=True
    sk=activo(s,'stink',t,2.5)
    if sk:
        X0,Y0,E=A((.6,-.4,.8)); cx.set_line_cap(ca.LINE_CAP_ROUND)
        for k in range(4):
            [(cx.move_to if j==0 else cx.line_to)(X0+(k-1.5)*46+16*math.sin(j*.55+t*4+k),Y0-j*13-10*((t*2+k*.3)%1)) for j in range(15)]; cx.set_source_rgba(.55,.80,.20,.75); cx.set_line_width(9); cx.stroke()
        dib=True
    no=activo(s,'notes',t,.4)
    if no:
        for k in range(5): u=((t*.5+k*.2)%1); X0,Y0,E=A((-.6+k*.35+2*u,0,2.4+1.7*u)); r0=13; cx.save(); cx.translate(X0,Y0); cx.rotate(.2*math.sin(t*3+k)); cx.arc(0,0,r0,0,7); cx.rectangle(r0-4,-46,5,48); cx.move_to(r0-1,-46); cx.line_to(r0+20,-32); cx.line_to(r0+20,-22); cx.line_to(r0-1,-34); cx.close_path(); cx.set_source_rgba(1,.92,.35,1-u); cx.fill_preserve(); cx.set_source_rgba(.1,.05,.1,1-u); cx.set_line_width(2.5); cx.stroke(); cx.restore()
        dib=True
    cu=activo(s,'crumble',t,1.) or activo(s,'gavel',t,.3) and None
    if cu:
        u=t-cu['t']; r_=random.Random(3); [cx.rectangle(W*.3+r_.uniform(-140,140)+r_.uniform(-90,90)*u,H*.45+r_.uniform(-60,60)+520*u*u,r_.uniform(14,46),r_.uniform(12,34)) for _ in range(22)]; cx.set_source_rgb(.90,.85,.75); cx.fill(); dib=True
    if dib: vuelca()
    for x in evs(s,'gavel',t):
        u=t-x['t']-.05
        if 0<=u<1.7: f=0 if u<.18 else 1 if u<.28 else 2; O=sprite('gavel',f); k=1.25/ESC*220*mue(u,2,9); R=afin(*O,k,k,0); al_=1-ss((u-1.4)/.3); pega(F,*R,W*.80,H*.74,al_) if R else 0
    # luces globales
    if activo(s,'sun',t,2.): x=activo(s,'sun',t,2.); u=cl((t-x['t'])/.6); F+=np.array((.02,.09,.17),np.float32)*u; F*=1+.05*u
    al_=activo(s,'alarm',t,14) 
    if al_ and n in('siberia','cars'): F[...,2]+=.10*(.5+.5*math.sin(t*7)); F[...,:2]*=.96
    dk=activo(s,'dark',t,.35)
    if dk: F*=1-.55*ss((t-dk['t'])/.3)
    if activo(s,'dance',t,3): F*=np.array([1+.10*math.sin(t*5+k*2.1) for k in range(3)],np.float32)
    fa=next((x for x in evs(s,'flash',t) if t<x['t']+.35),None)
    if fa: F+=.9*(1-(t-fa['t'])/.35)
    np.clip(F,0,1.4,out=F); vineta(F,.24); 
    # corte rápido entre planos: destello suave de lado en cambio de escena
    dtc=t-s['t0']
    if si and dtc<.22: u=dtc/.22; w=int(W*(1-eo(u))); G=np.zeros((1,1,3),np.float32)+np.array((.10,.62,1.),np.float32); (F.__setitem__((slice(None),slice(0,w) if si%2 else slice(W-w,W)),G) if w>0 else 0)
    # ------------------------------------------------ rótulos y marcadores
    cx=lienzo(); est=s['set']=='studio'
    if not est:
        pa=s['pais']; en=mue(dtc-.25,2.2,7) if si==0 or SC[si-1]['pais']!=pa else 1.
        hh=suave(HORA,t,.7); H_=int(hh)%24; M_=int((hh%1)*60)
        rr(cx,18,16-70*(1-en),206,58,29); cx.set_source_rgba(.07,.06,.17,.82); cx.fill_preserve(); cx.set_source_rgba(1,1,1,.9); cx.set_line_width(3); cx.stroke(); rotulo(cx,f'{H_:02d}:{M_:02d}',146,60-70*(1-en),36,'blanco',1,0,1,.14)
        hp=suave(HP,t,.7); X0,Y0=W-318,18-80*(1-en); rr(cx,X0,Y0,298,54,27); cx.set_source_rgba(.07,.06,.17,.82); cx.fill_preserve(); cx.set_source_rgba(1,1,1,.9); cx.set_line_width(3); cx.stroke(); rr(cx,X0+58,Y0+14,226,26,13); cx.set_source_rgba(1,1,1,.16); cx.fill()
        co=(.30,.88,.42) if hp>50 else (1,.76,.18) if hp>25 else (1,.27,.24); rr(cx,X0+58,Y0+14,max(26,226*hp/100),26,13); cx.set_source_rgb(*co); cx.fill(); rr(cx,X0+62,Y0+17,max(18,226*hp/100-8),8,4); cx.set_source_rgba(1,1,1,.35); cx.fill(); rotulo(cx,f'{hp:.0f}%',X0+171,Y0+37,24,'blanco',1+.25*(hp<25)*abs(math.sin(t*6))*.4,0,1,.2)
        x,y=X0+30,Y0+27; [(cx.move_to if j==0 else cx.line_to)(x+a_,y+b_) for j,(a_,b_) in enumerate(((3,-19),(-11,3),(-1,3),(-4,19),(11,-5),(1,-5)))]; cx.close_path(); cx.set_source_rgb(1,.86,.22); cx.fill_preserve(); cx.set_source_rgb(.25,.12,.02); cx.set_line_width(2.4); cx.set_line_join(ca.LINE_JOIN_ROUND); cx.stroke()
        pil=(pa,48,45-70*(1-en))
    ba=activo(s,'bar',t,.3)
    if ba: u=mue(t-ba['t'],2,7); hp=100-100*ss((t-ba['t']-.3)/1.5); X0,Y0=W/2-250,70-140*(1-u); rr(cx,X0,Y0,500,64,32); cx.set_source_rgba(.07,.06,.17,.9); cx.fill_preserve(); cx.set_source_rgb(1,1,1); cx.set_line_width(4); cx.stroke(); rr(cx,X0+12,Y0+12,max(40,476*hp/100),40,20); cx.set_source_rgb(*((.30,.88,.42) if hp>50 else (1,.76,.18) if hp>25 else (1,.27,.24))); cx.fill(); rotulo(cx,'ENERGY',W/2,Y0+47,38,'blanco',1,0,1,.18)
    for x in evs(s,'score',t):
        u=t-x['t']
        if u<4.5: rotulo(cx,f"{x['a']} / 10",W/2,150,150,'oro',1+.03*math.sin(t*5),-.03,1-ss((u-4.1)/.4),.2,u+.1)
    ti=next((x for x in evs(s,'title',t) if t<x['t']+3.0),None)
    if ti:
        u=t-ti['t']; al=1-ss((u-2.55)/.4); rotulo(cx,ti['a'],W/2,H*.29,150 if len(ti['a'])<8 else 126,'oro',1+.02*math.sin(t*3),-.035,al,.17,u-.05)
        num={'BRAZIL':1,'MEXICO':2,'ARGENTINA':3,'INDIA':4,'INDONESIA':5,'SPAIN':6,'FRANCE':7,'ITALY':8,'CHINA':9,'RUSSIA':10,'USA':11}[ti['a']]; rotulo(cx,f'COUNTRY {num}',W/2,H*.29+66,44,'blanco',mue(u-.35,2,7),-.035,al,.2)
    pp=next((x for x in evs(s,'pop',t)[::-1] if t<x['t']+max(1.6,min(3.4,x['d']+.35))),None)
    if pp and not (ti and pp['t']-ti['t']<.1):
        i,l=linea(s,pp['t']+.01); re=pp['t']+(max(0,l['d']-1.5) if False else min(.9,.25*l['d']) if l['c']=='N' else .12); u=t-re; fin=pp['t']+max(1.6,min(3.4,pp['d']+.35)); al=1-ss((t-fin+.25)/.25); tam=min(104,1050/max(1,ancho(pp['a'],1))); co='rojo' if pp['a'] in('NOT SPICY','ILLEGAL','CAREFUL','RUDE','TRY AGAIN','MIDNIGHT') else 'hielo' if '-50' in pp['a'] else 'oro'
        if u>0: rotulo(cx,pp['a'],W/2,H*.25 if not est else H*.22,tam,co,1+.015*math.sin(t*4),.02*math.sin(t*2.3),al,.18,u)
    if ti and pp and pp['t']-ti['t']<.1 and pp['a'][:7]!='COUNTRY': u=t-pp['t']-1.1; rotulo(cx,pp['a'],W/2,H*.29+126,46,'rojo',mue(u,2,7),0,1-ss((t-ti['t']-2.55)/.4)) if u>0 else 0
    st=next((x for x in evs(s,'stamp',t) if t<x['t']+x['d']+2.2),None)
    if st:
        u=t-st['t']-min(.8,st['d']*.35)
        if u>0: z=1+2.2*math.exp(-14*u); cx.save(); cx.translate(W*.5,H*.32); cx.rotate(-.12); cx.scale(z,z); w_=ancho('SURVIVED',104)+70; rr(cx,-w_/2,-84,w_,122,22); cx.set_source_rgba(.05,.30,.12,.78*cl(u*8)); cx.fill_preserve(); cx.set_source_rgba(.45,1,.45,cl(u*8)); cx.set_line_width(9); cx.stroke(); rotulo(cx,'SURVIVED',0,12,104,'verde',1,0,cl(u*8),.12); cx.restore(); rotulo(cx,f'{PUN[ult(PUN,t)][1]}/10',W*.5,H*.32+112,62,'blanco',mue(u-.35,2,7),-.06)
    ho=activo(s,'horn',t,.2)
    if ho: u=t-ho['t']; [rotulo(cx,'HONK!',x0,y0,46+10*k,'oro',mue(u-k*.22,3,7),.15*(-1)**k,1-ss((u-1.3-k*.1)/.3)) for k,(x0,y0) in enumerate(((230,250),(1040,220),(880,330)))]
    sn=activo(s,'snap',t,.8)
    if sn: rotulo(cx,'SNAP!',W/2,H*.40,170,'rojo',mue(t-sn['t']-.05,3,8),-.06)
    ck=activo(s,'crack',t,.5)
    if ck: rotulo(cx,'crrrack...',W*.62,H*.30,64,'hielo',mue(t-ck['t']-.2,2,7),.05)
    bi=activo(s,'bill',t,2.4)
    if bi:
        u=t-bi['t']; k_=max(.02,mue(u,2,7)); cx.save(); cx.translate(W*.79,H*.47); cx.rotate(.05); cx.scale(k_,k_); rr(cx,-130,-150,260,300,10); cx.set_source_rgb(1,.99,.94); cx.fill_preserve(); cx.set_source_rgb(.2,.16,.2); cx.set_line_width(4); cx.stroke()
        for j,(a_,b_) in enumerate((('COFFEE','$5'),('+ TAX','???'),('+ TIP','20%'),('TOTAL','$8'))):
            if u>.35+j*.55: rotulo(cx,a_,-52,-86+j*68,30,'rojo' if j==3 else 'oro',mue(u-.35-j*.55,2.4,8)); rotulo(cx,b_,78,-86+j*68,36,'rojo' if j==3 else 'oro',mue(u-.35-j*.55,2.4,8))
        cx.restore()
    co_=activo(s,'count',t,.2)
    if co_: u=(t-co_['t'])/co_['d']*5; k_=int(u); (rotulo(cx,str(5-k_),W/2,H*.50,300,'oro',mue((u-k_)*.5,2,7),0,1) if k_<5 else 0)
    cl_=next((x for x in evs(s,'call',t) if t<x['t']+x['d']+1.3),None)
    vuelca()
    if pil:
        O,al=esfera(NOM[pil[0]],40,0,0,amb=(1,1,1)); pega(F,O,al,pil[1],pil[2])
    if cl_:
        c=cl_['a']; u=mue(t-cl_['t']+.15,2,7)*(1-ss((t-cl_['t']-cl_['d']-1.)/.25)); R0=128*u
        if R0>12:
            X,Y=W-210,250; cx=lienzo(); cx.arc(X,Y,R0+12,0,7); cx.set_source_rgb(.07,.06,.17); cx.fill(); cx.arc(X,Y,R0+5,0,7); cx.set_source_rgb(1,1,1); cx.fill(); g=ca.LinearGradient(0,Y-R0,0,Y+R0); g.add_color_stop_rgb(0,.35,.72,1); g.add_color_stop_rgb(1,.10,.28,.62); cx.arc(X,Y,R0,0,7); cx.set_source(g); cx.fill(); vuelca()
            l=next(l for l in s['L'] if l['t']==cl_['t']); k=int((t-l['t'])*30); bo=l['en'][k] if 0<=k<len(l['en']) else 0; b_=.05*math.sin(t*5); O,al=esfera(NOM[c],1.55*R0,b_,0); pega(F,O,al,X,Y+R0*.10-5*bo); cx=lienzo(); cara(cx,X,Y+R0*.10-5*bo,.775*R0,l['e'],(-.6,.1),bo,0,t,(1,1),b_,None,0,piel(NOM[c])); rr(cx,X-46,Y+R0-8,92,30,15); cx.set_source_rgb(.20,.80,.36); cx.fill_preserve(); cx.set_source_rgb(1,1,1); cx.set_line_width(3); cx.stroke(); rotulo(cx,'LIVE',X,Y+R0+14,20,'blanco'); vuelca()
    rw=next((x for x in evs(s,'rewind',t) if x['t']+x['d']-.05<t<x['t']+x['d']+.85),None)
    if rw:
        r_=random.Random(int(t*30)); 
        for k in range(16): y0=r_.randrange(0,H-40); h_=r_.randrange(6,40); F[y0:y0+h_]=np.roll(F[y0:y0+h_],r_.randrange(-90,90),1)
        F[...]=F*np.array((1.15,.85,.85),np.float32); F[::3]*=.75; cx=lienzo(); [(cx.move_to(W/2+a_,H/2-70),cx.line_to(W/2+a_-90,H/2),cx.line_to(W/2+a_,H/2+70),cx.close_path()) for a_ in(0,95)]; cx.set_source_rgba(1,1,1,.92); cx.fill(); vuelca()
    return (np.clip(F,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='f':
        os.makedirs('fr',exist_ok=True)
        for a in sys.argv[2:]: cv2.imwrite(f'fr/{float(a):08.2f}.jpg',cuadro(float(a)),[1,90])
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]); P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','slow','-crf',os.environ.get('CRF','19'),'-pix_fmt','yuv420p','-g','60','-x264-params','open-gop=0','-video_track_timescale','15360',sys.argv[4]],stdin=subprocess.PIPE)
        for i in range(a,b): P.stdin.write(cuadro(i/30).tobytes())
        P.stdin.close(); sys.exit(P.wait())
