"""motor: python mo.py ESCENA out f t1 t2…   |   python mo.py ESCENA out p I0 I1 (planos → mp4 por trozos)"""
import sys,json,os,time,subprocess
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from props import *
import base
CA=__import__('cara_v1' if os.environ.get('CARA') else 'cara')
from tl import RAD; RAD['DE']=.80
RR=float(os.environ.get('ESC','1')); SCL=float(os.environ.get('SCL','1.3333333333')); W,H=round(1920*SCL),round(1080*SCL); RW,RH=round(2016*SCL/8)*8,round(2016*SCL/8)*9//2; FPS=30
TL=json.load(open(os.environ.get('TLF','tl.json'))); ENV=json.load(open('env.json')) if os.path.exists('env.json') else {}
S0=next(s for s in TL if s['k']==sys.argv[1]); T0,T1=S0['t0'],S0['t1']
EV={}
for a,n in S0['V']: EV.setdefault(n,[]).append(a)
def ev(n,df=1e9): return EV.get(n,[df])[0]
def evs(n): return EV.get(n,[])
import esc,esc4,esc5
esc.ev,esc.evs,esc.T0,esc.T1,esc.S0=ev,evs,T0,T1,S0
SC=getattr(esc5,'S_'+S0['n'])()                        # construye el sitio
gz=SC.get('suelo',lambda x,y:0.)
QU=list(dict.fromkeys([c for c in S0['Q'] if c in RAD]+SC.get('extra',[])))
with capa('bola'): bolas([c for c in QU]); K={c:CA.Cara(BO[c],c) for c in QU}
AX=SC.get('acc',lambda:None)()
Rr=lambda c: SC.get('rad',{}).get(c,RAD.get(c,.62))
# ------------------------------------------------ movimientos
MV={c:[] for c in QU}
for m in S0['M']:
    if m[1] not in('mira','fija') and m[2] in MV: MV[m[2]].append(m)
MIRA=[m for m in S0['M'] if m[1]=='mira']
EST=dict(US='salta',TV='salta')
def pos(c,t):
    """devuelve (x,y,z_extra,vis,escala_vertical,ry,rx,rz_forzada)"""
    x=y=None; z=0.; k=1.; ry=rx=0.; rz=None; vis=False; r=Rr(c); fl=0; tb=0
    for m in MV[c]:
        a,q=m[0],m[1]; v=m[3:]
        if a>t: break
        u=t-a
        if q=='pos':
            if len(v)<2 or abs(v[0])>50: vis=False; x=y=None
            else: x,y=v[0],v[1]; vis=True; z=0; fl=0; rx=ry=0.; k=1.
        elif q=='cae':
            x,y,d=v; vis=True; w=u/d; z=8*(1-min(1,w)**2) if w<1 else 0; k=1.12 if w<1 else ap(u-d); 
        elif q=='cae2':
            x,y=v[:2]; vis=True; d=.62; w=u/d
            if w<1: z=-2.2*(1-w)+4.6*w*(1-w); k=1.1
            else: z=0; k=ap(u-d)
        elif q=='baja':
            x,y,z0,d=v; vis=True; z=z0*(1-ss(u/d)); rx=.12*math.sin(u*5)*(u<d); fl=0
        elif q=='ve':
            X,Y,d,mo=v; vis=True; w=cl(u/d); x0,y0=(x,y) if x is not None else (X+(7 if X>0 else -7),Y); D_=math.hypot(X-x0,Y-y0)
            e=ss(w) if mo not in('rueda','empuje') else eo(w) if mo=='rueda' else w; x,y=x0+(X-x0)*e,y0+(Y-y0)*e; z=0
            if w<1:
                n=max(1,round(D_/(1.15 if mo=='salta' else 2.4))); f=(e*n)%1; sg=1 if X>x0 else -1
                if mo in('salta','bota'): h=(.34 if mo=='salta' else .95)*(r/.85)**.5; z=h*4*f*(1-f); k=1+.12*math.sin(f*math.pi)-.10*(f<.12 or f>.88); ry=sg*.10
                elif mo=='punta': n=round(D_/.35); f=(e*n)%1; z=.06*4*f*(1-f); k=1.10; ry=.05*math.sin(e*n*math.pi)
                elif mo=='desliza' or mo=='esqui': ry=-sg*.22*math.sin(w*math.pi)
                elif mo=='empuje': ry=sg*.30; z=0; tb=.02
                elif mo=='flota': z=.35+.08*math.sin(u*3)
            if mo=='rueda': n=max(1,round(D_/(6.283*r))); ry=(1 if X>x0 else -1)*6.283*n*(e-1)
        elif q=='vuela':
            X,Y,Z,d,mo=v; w=cl(u/d); x0,y0=(x,y) if x is not None else (-5.5,-.2)
            x,y=x0+(X-x0)*w,y0+(Y-y0)*w; vis=True
            if mo=='pan': z=Z*w+4*1.7*w*(1-w); k=1.1 if w<1 else ap(u-d); ry=0 if w>=1 else -6.283*ss(w)*(1 if X>x0 else -1)
            elif mo=='agujero': z=Z*w*w+4*2.6*w*(1-w); ry=6.283*w; vis=w<1
            elif mo=='nada': z=Z*w**1.6; x+=1.6*math.sin(w*9)*w; ry=u*9; rx=u*4; vis=w<1
            elif mo=='cae': z=-7*w**2.2; ry=.5*math.sin(u*14); 
            elif mo=='clonc': z=Z*w+4*1.6*w*(1-w); rx=2.6*w if w<1 else 2.6-.25*math.sin(cl((u-d)/.3)*3.14)-2.3*ss((u-d-.85)/.45); k=1.05
            elif mo=='chorro': z=Z*eo(w)+(.35*math.sin(u*4+(c=='AU')) if w>.5 else 0); ry=.25*math.sin(u*2.6+(c=='AU')*2)
        elif q=='flota': fl=a
        elif q=='tiembla': tb=max(tb,.012 if u<v[0] else 0)
        elif q=='gira': rz=(rz if u<.28 else None) if v[0]>90 else v[0] if not v[1] else (rz or 0)+(v[0]-(rz or 0))*mue(u,1.2,6)
    if fl: i=sum(map(ord,c)); z+=.55+.16*math.sin((t-fl)*1.5+i); ry+=.14*math.sin(t*.9+i); rx+=.08*math.sin(t*1.2+i)
    if tb: x=(x or 0)+tb*math.sin(t*61); 
    return x,y,z,vis,k,ry,rx,rz
def ap(u,k=.24): return 1-k*math.exp(-6.5*u)*math.cos(u*19) if u>0 else 1.08
VOZ=S0['L']
def habla(c,t):
    if c in PUBLI: return SC['coro'](c,t) if 'coro' in SC else (0.,0.)
    for a,d,w,e,i,x in VOZ:
        if w==c and a<=t<a+d: E=ENV.get(i) or [[.3+.3*math.sin(j*1.9),0] for j in range(int(d*30)+1)]; return E[min(len(E)-1,int((t-a)*30))]
    return 0.,0.
def quien(t):
    l=[v for v in VOZ if v[0]-.15<=t]; return l[-1] if l else None
FUER={'euforia','susto','enfado','sorpresa'}
def pose(c,t):
    if c in SC.get('extra',()): return SC['pose'](c,t,None)
    x,y,z,vis,k,ry,rx,rz=pos(c,t)
    if not vis or x is None: return None
    r=Rr(c); i=sum(map(ord,c)); q=quien(t); g=gz(x,y); ha=habla(c,t)
    if q and q[2]==c and q[3] in FUER and z==0: z+=salto(t,q[0]+.02,.26*r,.30)+(salto(t,q[0]+.42,.14*r,.26) if q[1]>1.2 else 0)
    if z==0: k*=1+.016*math.sin(t*(2.2+i%5*.22)+i)
    k*=1+.05*ha[0]
    # hacia quien mira
    if rz is None:
        T=meta(c,t); rz=max(-.40,min(.40,math.atan2(T[0]-x,max(.6,abs(T[1]-y)+1.8))*.75)) if T else 0.
        rz+=.06*math.sin(t*.8+i)
    if q and q[2]==c: ry+=.045*math.sin(t*6.3+i)*min(1,ha[0]*2.2)
    P=[x,y,g+z+r*k]; sx=r/max(.5,k)**.5
    o=[P,[sx,sx,r*k],[rx,ry+.035*math.sin(t*1.5+i),rz]]
    if 'pose' in SC: o=SC['pose'](c,t,o) or o
    return o
def meta(c,t):
    """punto al que mira c"""
    f=[m for m in S0['M'] if m[1]=='fija' and m[2]==c and m[0]<=t]
    if f and f[-1][3]!='-':
        if f[-1][3]=='CAM': return None
        X=pos(f[-1][3],t); return (X[0],X[1],X[2]+Rr(f[-1][3])) if X[3] and X[0] is not None else None
    m=[m for m in MIRA if m[2]==c and m[0]<=t and not any(l[0]>m[0]+.05 and l[0]<t and l[2]==c for l in VOZ)]
    if m: return m[-1][3:6]
    q=quien(t)
    if q is None: return None
    if q[2]!=c or t>q[0]+q[1]+.6: w=q[2]
    else:
        p=[l for l in VOZ if l[0]<q[0] and l[2]!=c]; n=[l for l in VOZ if l[0]>q[0] and l[2]!=c]; w=p[-1][2] if p else n[0][2] if n else None
        if (t-q[0])%3.1>1.9: return None                     # de vez en cuando, a cámara
    if w is None or w==c or w not in MV: return None
    X=pos(w,t); return (X[0],X[1],X[2]+Rr(w)) if X[3] and X[0] is not None else None
BASE_E=dict(US='feliz',RU='meh',TV='feliz',GB='orgullo',CN='plano',FI='plano',ES='meh',NP='feliz',CA='feliz',PG='feliz',CH='plano',JP='plano',NO='feliz',AU='feliz',IN='feliz',FR='duda')
def gesto(c,t):
    L=[(T0-9,BASE_E.get(c,['plano','meh','feliz','duda','listo'][sum(map(ord,c))%5]))]; n=0
    for a,d,w,e,i,x in VOZ:
        if a>t+.2: break
        if w==c: L+=[(a-.08,e),(a+d+2.4,L[0][1])] if c!='US' else [(a-.08,e)]
        elif c not in PUBLI and c!='FI' and e in('susto','euforia','pena') and (sum(map(ord,c))+n)%2==0: L+=[(a+.18,'pena' if e=='pena' else 'sorpresa'),(a+1.5,L[0][1])]
        n+=1
    L+=[(m[0],m[3] if len(m[3])>1 else __import__('tl').EXN[m[3]]) for m in S0['M'] if m[1]=='cara' and m[2]==c]; L+=SC.get('gestos',lambda c:[])(c)
    L=sorted([l for l in L if l[0]<=t],key=lambda l:l[0]); return CA.expr(L[-2:] if len(L)>1 else L,t)
def pinta(t):
    for i,c in enumerate(QU):
        p=pose(c,t); o=BO[c]
        if p is None: 
            if not o.get('ho'): o['ho']=True; ve2(o,False)
            continue
        if o.get('ho',True) or t<T0+.001: 
            o['ho']=False; ve2(o,True)
            for f in SC.get('tras',[]): f(t)
        ha=habla(c,t); T=meta(c,t); x,y,z=p[0]; q=quien(t); cx,cy=CP[0][:2]; tc_=math.atan2(cx-x,y-cy)
        if abs(p[2][2])<2 and not SC.get('girolibre'): p[2][2]=max(tc_-.58,min(tc_+.58,p[2][2]))
        o.location,o.scale,o.rotation_euler=p; rz=p[2][2]
        if T: d=max(1.,math.dist((T[0],T[1]),(x,y))); an_=math.atan2(T[0]-x,y-T[1]); an_=max(tc_-1.45,min(tc_+1.45,an_)); m=((an_-rz)/.95,(T[2]-z)/d*1.1)
        else: m=((tc_-rz)/.95+.10*math.sin(t*.9+i),(CP[0][2]-z)/max(3,math.dist(CP[0],p[0]))*.8)
        cie=parpa_(t,i+1); K[c].pon(gesto(c,t),m,ha,cie)
    if AX: AX(t)
    if 'anima' in SC: SC['anima'](t)
CP=[(0,-9,2)]; LIM=os.environ.get('LIMPIO')
parpa_=CA.parpa
# ------------------------------------------------ cámaras
def fun(p,o,l): return tuple(p),tuple(o),l
def plano(j):
    a,z=S0['C'][j]; b=S0['C'][j+1][0] if j+1<len(S0['C']) else T1; z=[str(x) for x in z]; q=z[0]; tm=a+min(.7,(b-a)*.5); X=SC.get('cams',{})
    if q in X: TAPA[j]=set(SC.get('quita',{}).get(q,())); return X[q]
    if 'tren' in SC and SC['tren'][0]-.02<=a<SC['tren'][1]-.05 and q in('m','c','t','w'):
        cb=SC['tren'][2]; return cb if q in('w','t') else SC['cerca'](z[1])
    if q=='w': return SC['w']
    if q=='raw': f=[float(v) for v in z[1:]]; return fun(f[:3],f[3:6],f[6])
    if q=='d': x,y,h,r=map(float,z[1:]); s=(-1)**j; g=max(0,h-.3); d=r*2*1.95; pc=(x+s*.22*d,y-d*.95,h+.16*d); TAPA[j]=tapan(pc,[((x,y,h),r)],tm,[c for c in QU if (lambda p:p and math.dist(p[0],(x,y,h))<r+p[1][0]*.6 and p[0][1]>y-.2)(pose(c,tm))]); return fun(pc,(x,y,h),42)
    if q=='sigue': return X.get('sigue_'+z[1])
    V=[c for c in z[1:] if c in MV]
    for c in V:
        for m in MV[c]:
            if m[1]=='vuela' and m[0]<=tm<m[0]+m[6]+.1<b: tm=m[0]+m[6]+.1
    P={c:pose(c,tm) or pose(c,b-.1) for c in V}; P={c:p for c,p in P.items() if p}
    if not P: return SC['w']
    otros=[(p[0],p[1][0]) for c in QU if c not in V for p in [pose(c,tm)] if p]
    if q=='t' and len(P)>1:
        A=[p[0] for p in P.values()]; R=[Rr(c) for c in P]; x0=min(a_[0]-r for a_,r in zip(A,R)); x1=max(a_[0]+r for a_,r in zip(A,R)); wd=(x1-x0)+1.0; hh=max(wd*.5625,2.7*max(R)); o=((x0+x1)/2,sum(a_[1] for a_ in A)/len(A),(max(a_[2] for a_ in A)*.62+.35) if min(a_[2]-r for a_,r in zip(A,R))<1.5 else sum(a_[2] for a_ in A)/len(A)); l=40; d=hh/(.5625*36/l); lado=[.16,-.16,.34,-.34,.5,-.5]
    else:
        c=next(iter(P)); p=P[c]; r=Rr(c); hh=r*(3.35 if q=='m' else 2.5)+(.45 if r<.6 else 0); l=42 if q=='m' else 52; d=hh/(.5625*36/l); o=(p[0][0],p[0][1],p[0][2]+.04*r); b_=p[2][2]*.55; e_=.14 if (j+int(S0['k']))%2 else -.14; lado=[b_+e_,b_-e_,b_+2.4*e_,b_-2.4*e_,.6,-.6,.8,-.8]
    if q=='t' and (j+int(S0['k']))%2: lado=[-v for v in lado]
    if q!='t' or len(P)<2: lado=[b_+e_,b_-e_,b_+2*e_,b_-2*e_]
    else: lado=[v for v in lado if abs(v)<.36]
    mx=SC.get('lado',9); lado=[max(-mx,min(mx,v)) for v in lado]; mej=None; suj=[(P[c][0],Rr(c)) for c in P] if q=='t' else [(p[0],r)]
    for al in lado:
        pc=(o[0]+d*math.sin(al),o[1]-d*math.cos(al),max(.28,o[2]+d*SC.get('alt',.07))); ta=tapan(pc,suj,tm,V); n=len(ta)
        if mej is None or n<mej[0]: mej=(n,pc,ta)
        if n==0: break
    TAPA[j]=mej[2]; return fun(mej[1],o,l)
TAPA={}
def tapan(pc,suj,t,V):
    """bolas que se cruzan entre la cámara y lo que se enseña"""
    R=set(); pc=Vector(pc)
    for c in QU:
        if c in V or c in PUBLI: continue
        p=pose(c,t)
        if not p: continue
        q=Vector(p[0]); rb=p[1][0]
        if (q-pc).length<rb+.5: R.add(c); continue
        for o_,r in suj:
            o_=Vector(o_); L=(o_-pc).length; u=(o_-pc)/L; s=(q-pc).dot(u)
            if .1<s<L-.25*r and ((q-pc)-u*s).length*L/s < r*.72+rb*L/s: R.add(c)
    return R
PUBLI=set(SC.get('extra',[]))
def camara(p,o,l,dof=None):
    p,o=Vector(p),Vector(o); CAM.location=p; CAM.rotation_euler=(o-p).to_track_quat('-Z','Y').to_euler(); cd.lens=l; cd.dof.use_dof=dof is not None
    if dof: cd.dof.focus_distance=dof[0]; cd.dof.aperture_fstop=dof[1]
TODO=[o for o in S.objects if o.type not in('LIGHT','CAMERA','EMPTY')]
SET=[o for o in TODO if o.get('c')=='set']; SUE=[o for o in TODO if o.get('c')=='suelo']; TAP=[o for o in TODO if o.get('c')=='tapa']; VIV=[o for o in TODO if o.get('c') in('vivo','bola')]
def ajusta(sp,transp,fmt='PNG'):
    prep(int(RW*RR),int(RH*RR),sp,transp); S.cycles.adaptive_threshold=.06 if transp else .04; S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGBA' if transp else 'RGB'; S.render.image_settings.compression=5; S.render.image_settings.color_depth='8'
    S.cycles.max_bounces=3 if transp else 5
def lee():
    I=cv2.imread(TMP,cv2.IMREAD_UNCHANGED); return I if RR==1 else cv2.resize(I,None,fx=1/RR,fy=1/RR,interpolation=cv2.INTER_LINEAR)
TMP=f'/dev/shm/us3_{os.getpid()}.png'
def rinde(): S.render.filepath=TMP; bpy.ops.render.render(write_still=True)
def fondo(cam,t):
    """placa del decorado sin personajes"""
    p,o,l=cam; d=math.dist(p,o); pinta(t); g=[(x,x.hide_render) for x in VIV]
    for x in VIV: x.hide_render=True
    for x in SET+TAP: x.hide_render=x.get('no',False)
    for x in SUE: x.hide_render=False; x.is_shadow_catcher=False
    for x in TAP: x.is_holdout=False
    S.render.use_border=False; ajusta(SP_F,False); camara(p,o,l,(d,1.1+.55*d) if d<9 else None); rinde()
    for x,h in g: x.hide_render=h
    for x in SET: x.hide_render=True
    for x in SUE: x.is_shadow_catcher=True
    for x in TAP: x.is_holdout=True
    camara(p,o,l); ajusta(SP_V,True); I=lee()[:RH,:RW,:3]; I=I if I.shape[:2]==(RH,RW) else cv2.resize(I,(RW,RH)); return I.astype(np.float32)/255
SOL=SC.get('sol',(.35,.25))
def visible(o):
    return not o.hide_render and o.matrix_world.translation.z>-40 and (o.location.z>-40 or o.parent is not None)
_g=[None]
def cielo2d(g):
    """cielo para los planos con cámara en marcha"""
    M=np.array(CAM.matrix_world)[:3,:3]; f=cd.lens/36*2; y=(1-2*(np.arange(RH)+.5)/RH)*RH/RW/f; d=np.stack([np.zeros(RH),y,-np.ones(RH)],1)@M.T; z=np.clip(d[:,2]/np.linalg.norm(d,axis=1)/.45,0,1)[:,None]; c=np.array(g.cB)*(1-z)+np.array(g.cA)*z; c=np.where(c<=.0031308,c*12.92,1.055*np.clip(c,1e-6,1)**(1/2.4)-.055); return np.repeat(c[:,None,::-1],RW,1).astype(np.float32)
_pl={}
def compone(B,cam,quita=()):
    """personajes y objetos vivos por OpenGL sobre la placa"""
    import gl
    cx,cy,_=CAM.location
    for o in AC:
        if o.location.z>-40: v=o.rotation_euler; o.rotation_euler=(v[0],v[1],math.atan2(cx-o.location.x,o.location.y-cy)*.92+(o['ex'] if 'ex' in o else 0.))
    C.view_layer.update()
    if _g[0] is None: g=_g[0]=gl.GL(RW,RH,VIV,SET+SUE+TAP,None,None)
    g=_g[0]; f=SC.get('foco',(0,.5,1)); b=(B[int(RH*.72):].reshape(-1,3).mean(0)[::-1]**2.2 if B is not None else np.array(SC.get('col_s',(.4,.38,.3)))); g.luces(tuple(np.clip(b*SC.get('reb',1.)+.02,0,1)),f,SC.get('rebote',.07))
    vis=[r for r in g.V if visible(r['o'])]
    def arriba(o):
        while o.parent: o=o.parent
        return o
    Z=[(BO[c],BO[c].location.copy(),max(BO[c].scale)) for c in quita]
    def fuera(o):
        a=arriba(o)
        if a.get('tv'): return 'TV' in quita
        return any(a==b or (a not in BO.values() and (a.location-l).length<1.5*r and a.type=='EMPTY') for b,l,r in Z)
    vis=[r for r in vis if arriba(r['o']).location.z>-40 and not(Z and fuera(r['o']))]
    E=[(*BO[c].location,max(BO[c].scale)*.96) for c in BO if c not in quita and not BO[c].hide_render and BO[c].location.z>-40]
    p,o,l=cam; cen=SC.get('csom'); 
    if cen is None: d=min(math.dist(p,o),14); cen=(o[0],o[1],max(0,min(o[2],2))); R=SC.get('rsom',max(3.2,min(11,d*.85)))
    else: R=SC.get('rsom',9)
    esp=SC.get('espejo'); I,RF=g.pinta(CAM.matrix_world,cd.lens,vis,E,cen,R,B is None,(esp[1],1) if esp else None)
    if B is None: B=cielo2d(g)
    if RF is not None:
        r=cv2.GaussianBlur(RF[0].astype(np.float32)/255,(0,0),esp[2]); m=cv2.GaussianBlur(RF[1],(3,3),0).astype(np.float32)/255*esp[0]; r=cv2.resize(r*m[...,None],(RW,RH)); B=B*(1-r[:,:,3:4])+r[:,:,2::-1]
    a=I[:,:,3:4].astype(np.float32)/255; F=I[:,:,2::-1].astype(np.float32)/255; return F+B*(1-a)
# ------------------------------------------------ rótulos y transiciones
def fuente(s): return ImageFont.truetype('lilita.ttf',s)
def letrero(tx,tam,col=(255,255,255),b=(24,28,58),pad=30,an=.13):
    tam=int(tam*SCL); pad=int(pad*SCL); f=fuente(tam); w=int(f.getlength(tx))+2*pad; h=int(tam*1.35)+2*pad; I=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(I); s=int(tam*an); d.text((pad+4,pad+int(tam*.09)),tx,font=f,fill=(0,0,0,110),stroke_width=s,stroke_fill=(0,0,0,110)); d.text((pad,pad),tx,font=f,fill=(*col,255),stroke_width=s,stroke_fill=(*b,255)); return np.array(I)
def pega(F,I,cx,cy,z=1.,rot=0.,al=1.):
    if z<=.03: return
    cx,cy=cx*SCL,cy*SCL; h,w=I.shape[:2]; A=cv2.getRotationMatrix2D((w/2,h/2),rot,z); W2,H2=int(w*z*1.1)+6,int(h*z*1.25)+6; A[0,2]+=W2/2-w/2; A[1,2]+=H2/2-h/2; J=cv2.warpAffine(I,A,(W2,H2),flags=cv2.INTER_AREA if z<1 else cv2.INTER_LINEAR); x,y=int(cx-W2/2),int(cy-H2/2); X0,Y0=max(0,x),max(0,y); X1,Y1=min(W,x+W2),min(H,y+H2)
    if X1<=X0 or Y1<=Y0: return
    J=J[Y0-y:Y1-y,X0-x:X1-x].astype(np.float32); a=J[:,:,3:4]/255*al; F[Y0:Y1,X0:X1]=F[Y0:Y1,X0:X1]*(1-a)+J[:,:,2::-1]/255*a
MARC=[(ev_,g) for ev_,g in json.load(open(os.environ.get('MARCF','marcador.json')))]
def marcador(t):
    if S0['k']=='00': return 6,6,-9,None
    u=w=0; ult=-9;q=None
    for a,g in MARC:
        if a<=t: u+=g=='U'; w+=g=='W'; ult=a; q=g
    return u,w,ult,q
_h={}
def hud(F,t):
    if LIM or S0['k']=='i0': return
    if t<S0['t0']+.3 or SC.get('sinhud'): return
    if t<MARC[0][0]-6 and S0['k']!='00': return
    u,w,a,q=marcador(t); k=(u,w)
    if k not in _h:
        I=Image.new('RGBA',(470,92),(0,0,0,0)); d=ImageDraw.Draw(I); d.rounded_rectangle((4,8,466,88),26,fill=(0,0,0,70)); d.rounded_rectangle((4,4,466,82),26,fill=(22,26,56,235),outline=(242,182,50,255),width=5)
        for s,x,c in(('USA',72,(255,255,255)),(str(u),172,(255,206,58)),('-',235,(255,255,255)),(str(w),298,(255,206,58)),('WORLD',385,(255,255,255))): f=fuente(48 if len(s)<2 else 34); d.text((x,44),s,font=f,fill=(*c,255),anchor='mm')
        _h[k]=np.array(I)
    z=.92+.32*math.exp(-3.5*(t-a))*abs(math.cos((t-a)*8)) if t>=a else .92; pega(F,_h[k],250,72,z*SCL)
TIT=None
if 'tit' in S0: TIT=(letrero(f"TEST {S0['tit'][0]}" if S0['tit'][0]!='*' else 'THE USA vs THE WORLD',70,(255,206,58)),letrero(S0['tit'][1],128 if len(S0['tit'][1])<20 else 104),S0['t0']+.30)
def titulo(F,t):
    if LIM: return
    if not TIT: return
    u=t-TIT[2]
    if 0<u<2.3:
        s=1-ss((u-2.05)/.25); dy=600 if S0['tit'][0]=='*' else 230 if S0['tit'][0]=='13' else SC.get('tity',0)
        if S0['tit'][0]=='13': q_=s*ss(u/.2); G_=cv2.GaussianBlur(F,(0,0),9); F[:]=(F*(1-q_)+G_*(1-.55)*q_).astype(F.dtype)
        pega(F,TIT[0],960,205+dy,mue(u,2.0,8)*s,-2); 
        if u>.12: pega(F,TIT[1],960,320+dy,mue(u-.12,2.0,8)*s,-2)
YY,XX=np.mgrid[0:H,0:W].astype(np.float32)/SCL
def cortina(F,t):
    """barrido diagonal de barras y estrellas entre escenas"""
    for c,ent in((T0,1),(T1,0)):
        u=(t-c)/.36 if ent else (t-c+.36)/.36
        if (ent and not 0<=u<1) or (not ent and not 0<=u<1): continue
        if ent and S0['k'] in('00','i0') or LIM: continue
        if S0['n'] in SC.get('sincor',()) : continue
        D=XX+(YY-540)*.38; x=-500+2920*ss(u)
        M=D<x if not ent else D>x; B=np.zeros((H,W,3),np.float32); q=np.abs(D-x); col=np.where((q<70)[...,None],(.20,.71,.95),np.where((q<150)[...,None],(.23,.19,.84),np.where((q<230)[...,None],(.96,.97,1.),(.47,.22,.13)))).astype(np.float32)
        # estrellas sobre el azul
        sx,sy=(XX%170)-85,((YY+85*((XX//170)%2))%170)-85; an=np.arctan2(sy,sx); rr=np.hypot(sx,sy); w_=(an+1.570796)%1.256637; w_=np.minimum(w_,1.256637-w_); st=(rr*(np.cos(w_)*9.1108+np.sin(w_)*25.4603)<346.21)&(q>=260); col[st]=(1,1,1); F[M]=col[M]
SH=dict(lanza=1.6,clava=1.8,pesa=.7,splash=.8,suelo=1.2,clonc=1.,aspira=1.2,volar=.6,tapon=.7,freno=1.2,geiser=1.4,tiembla=1.0,avalancha=1.,bananas=1.,caja=1.)
VB=[(a+SC.get('ret',{}).get(n,0),SH[n]*17) for n,L_ in EV.items() if n in SH for a in L_]+[(m[0]+(m[-1] if m[1]=='cae' else 0),9*Rr(m[2])) for m in S0['M'] if m[1]=='cae']
def cuadro(I,t,u,sg):
    """encuadre digital: empuje suave + vibración"""
    z=1.012+.034*(ss(u) if sg>0 else 1-ss(u))*SC.get('emp',1); s=W/RW*1.05*z/1.0; s=max(W/RW,W/RW*z); mx=(RW*s-W)/2; my=(RH*s-H)/2; dx=SCL*sum(k*math.exp(-6*(t-b))*math.sin((t-b)*52) for b,k in VB if 0<t-b<1); dy=max(-my,min(my,dx)); dx=max(-mx,min(mx,.4*dx+3*math.sin(t*.7)))
    A=np.float32([[s,0,-mx+dx],[0,s,-my+dy]]); return np.clip(cv2.warpAffine(I,A,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),0,1)
def acaba(I,t,u,sg):
    F=cuadro(I,t,u,sg); 
    if 'extra2d' in SC: SC['extra2d'](F,t)
    if LIM: palabra(F,t)
    hud(F,t); titulo(F,t); cortina(F,t); return (F*255+.5).astype(np.uint8)
_pa=[None]
def palabra(F,t):
    w,f0=LIM.rsplit('|',1)
    x_,y_,k_=dict(SIZE=(960,890,230),SPEED=(960,985,150),GOLD=(960,180,230),PEOPLE=(960,170,210),MILITARY=(960,170,210),STORMS=(960,175,230)).get(w,(960,170,230)) if w!='THE MOON' else (800,170,210)
    if _pa[0] is None: _pa[0]=letrero(w,k_,(255,206,58),an=.10)
    u=t-int(f0)/30+.05; pega(F,_pa[0],x_,y_,mue(u,2.6,9),-3)
def jplano(t): return max(j for j,(a,z) in enumerate(S0['C']) if a<=t+1e-6)
SP_F,SP_V=int(os.environ.get('SF',40)),int(os.environ.get('SV',12))
def hace(ts,sale):
    j0=es0=None
    for t in ts:
        z0=time.time(); j=jplano(t); a=S0['C'][j][0]; b=S0['C'][j+1][0] if j+1<len(S0['C']) else T1; u=(t-a)/(b-a); sg=1 if j%2 else -1
        es=SC['estado'](t) if 'estado' in SC else 0
        if j!=j0 or es!=es0: cam=plano(j) if j!=j0 else cam; j0=j; es0=es; B=None
        if callable(cam):
            c=cam(t); CP[0]=c[0]; pinta(t); c=cam(t); camara(*c); I=compone(None,c,TAPA.get(j,())); B=None
        else:
            CP[0]=cam[0]
            if B is None:
                z1=time.time(); kc=repr([round(float(v),2) for v in(*cam[0],*cam[1],cam[2])])+repr(es); 
                if kc not in _pl: _pl[kc]=fondo(cam,t); print('PLACA',round(time.time()-z1,1),flush=True)
                B=_pl[kc]; camara(*cam)
            pinta(t); C.view_layer.update(); I=compone(B,cam,TAPA.get(j,()))
        sale(t,acaba(I,t,u,sg)); print('CUADRO',round(t,2),j,round(time.time()-z0,2),os.cpu_count(),flush=True)
if __name__=='__main__':
    out=sys.argv[2]; os.makedirs(out,exist_ok=True); m=sys.argv[3]
    if m=='f': hace([float(x)+(T0 if float(x)<T0-.01 or os.environ.get('REL') else 0) for x in sys.argv[4:]],lambda t,F:cv2.imwrite(f'{out}/{S0["k"]}_{round(t*30):05d}.jpg',F,[1,93]))
    elif m=='h':                                           # un fotograma por plano
        n=len(S0['C']); r=sys.argv[4:]; J=range(n) if not r else range(int(r[0]),min(n,int(r[1])))
        hace([S0['C'][j][0]+((S0['C'][j+1][0] if j+1<n else T1)-S0['C'][j][0])*float(os.environ.get('U','.6')) for j in J],lambda t,F:cv2.imwrite(f'{out}/{S0["k"]}_{round(t*30):05d}.jpg',cv2.resize(F,(960,540),interpolation=3),[1,92]))
    else:                                                  # r F0 F1 fotogramas absolutos
        f0,f1=int(sys.argv[4]),int(sys.argv[5]); P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','slow','-crf','17','-pix_fmt','yuv420p','-g','60','-bf','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','30000',f'{out}/{f0:06d}.mp4'],stdin=subprocess.PIPE)
        hace([f/30 for f in range(f0,f1)],lambda t,F:P.stdin.write(F.tobytes())); P.stdin.close(); sys.exit(P.wait())
