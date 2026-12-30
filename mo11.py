"""python mo11.py CAP out f t…  |  h (uno por plano)  |  r F0 F1 (60 fps → mp4)"""
import sys,os,json,time,subprocess,math,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from props import *
import base,cara as CA,sala as SA
W,H,FPS=1080,1920,60; RW,RH=1128,2008; ESC=float(os.environ.get('ESC','.62')); SPF=int(os.environ.get('SF','16')); HT=SA.H
NC=int(sys.argv[1]); import caps; E=caps.hace(NC).fin(); MODO=sys.argv[3]
FR0=int(sys.argv[4])/FPS if MODO=='r' else None
SIT=os.environ.get('SIT') or [s for a,s in E.sitio if a<=(FR0 if FR0 is not None else float(sys.argv[4]) if MODO=='f' else 0)+1e-6][-1]
if SIT=='sala': SA.sala()
else: import isla; isla.isla()
QU=list(E.M); R_={c:.80 for c in QU}; R_.update(CH=.70); R_.update(E.flags.get('rad',{}))
with capa('bola'): bolas(QU); K={c:CA.Cara(BO[c],c) for c in QU}
gafas_a=SA.gafas_p; gafas_o=lambda p:SA.gafas_p(p,.13,.245,.27,.235,1.05)
with vivo():
    AX=dict(FR=boina if 0 else SA.boina,FX=SA.boina,GB=SA.chistera,DE=SA.cadena,CH=SA.cencerro,US=gafas_a,UX=gafas_a,JP=cinta); NA=dict(campana=SA.cencerro); ACC={c:(NA[E.flags['acc'][c]] if c in E.flags.get('acc',{}) else AX[c])(BO[c]) for c in QU if c in AX and c not in E.flags.get('sin',())}; GAF={c:gafas_o(BO[c]) for c in E.flags.get('gaf',{}) if c in QU}
    CRI=Part(40,mat('#e6f6ff',.15,co=1,em=.5),'o')
    PIN=mat('#d8101c',.5,em=.001); MAN={}
    for c in E.flags.get('mancha',()): g=vac(0,0,0,BO[c]); [esf(1.0*math.sin(a)*math.cos(b),-1.0*math.cos(a)*math.cos(b),1.0*math.sin(b),r,PIN,g,(1,1,1),14) for a,b,r in((.62,-.42,.13),(.80,-.30,.08),(.50,-.60,.07),(.86,-.55,.055),(.74,-.62,.05))]; MAN[c]=g
    OJR=mat('#ff0808',.3,em=1.6); OJ={c:[esf(s*.225,-.99,.115,.12,OJR,BO[c],(1,.35,1.25),18) for s in(-1,1)] for c in QU if c in('FX','UX')}
    RJ,AZ=SA.RO(),SA.AZ()
    if SIT=='sala': BG=SA.tapon(RJ); B1,B2=SA.tapon(RJ,.40),SA.tapon(AZ,.40); TR=SA.trampilla(); PT=SA.puerta()
    CO=dict(L_boina=lambda:SA.boina(),L_reloj=SA.reloj,L_cinta=lambda:cinta(None),L_chistera=lambda:SA.chistera(),L_balon=SA.balon,L_lupa=SA.lupa,L_campana=SA.campana,L_gafas=lambda:gafas_o(None),balon=SA.balon,lupa=SA.lupa,croissant=SA.croissant,caja=SA.caja_r,martillo=SA.martillo,cupula=SA.cupula,burger=SA.burger,burger2=SA.burger,cartel=lambda:SA.cartel('DO NOT|PRESS'),ojazo=SA.ojazo)
    REP=dict(boina=(-2.7,.42,.1),reloj=(-1.75,.62,.30),cinta=(-.85,.34,-.05),chistera=(.10,.38,.02),balon=(1.0,.75,.30),lupa=(1.9,.62,.36),campana=(2.65,.95,.24))
    OB={n:(vac(),K_) for n,K_ in E.O}
    for n,(g,_) in OB.items(): o=CO[n.split('#')[0]](); o.parent=g; (setattr(o,'location',(0,0,0)) if n.startswith('L_') else 0)
    FIJ=[]
    if SIT=='sala':
        for n in E.flags.get('repisa',()): x,s,dz=REP[n]; o=CO['L_'+n](); o.location=(x,6.05,2.63+dz); o.scale=(s,)*3
    # textos de la pantalla
    if SIT=='sala':
        MB=mat('#ffd34a',.4,em=3.2); MR=mat('#ff3a3a',.4,em=4.); TX={}
        def tx(s,z,ta,m): 
            if (s,z) not in TX: o=texto3(s,0,6.30,z,ta,m,None,.01); o.data.bevel_depth=.004; TX[s,z]=o
        for _,n in E.N: tx(f'{n} LEFT' if not isinstance(n,str) else n,5.85,.92 if not isinstance(n,str) else .62,MB)
        sg=lambda v:f'0:{max(0,math.ceil(v-1e-6)):02d}'
        for a,b,v,ve_ in E.T: [tx(sg(v-(q/10)*ve_),4.75,1.15,MR) for q in range(int((b-a)*10)+2)]
    PO=Polvo('#cfd8f5'); CHI=Part(60,mat('#bff4ff',.4,em=7),'o'); TRO=Part(26,mat('#e8202a',.3,co=.6),'o'); CONF=Confeti(26) if E.flags.get('confeti') else None
VIV=[o for o in S.objects if o.type not in('LIGHT','CAMERA','EMPTY') and o.get('c') in('vivo','bola')]; FIJO=[o for o in S.objects if o.type not in('LIGHT','CAMERA','EMPTY') and o.get('c') in('set','suelo')]
# ------------------------------------------------ movimiento
def ap(u,k=.24): return 1-k*math.exp(-6.5*u)*math.cos(u*19) if u>0 else 1.08
FUERA=dict((c,t) for t,c in E.F)
def pos(c,t):
    x=y=0.; zr=0.; k=1.; ry=rx=0.; rz=None; vis=False; h=0.; r=R_[c]; tc=0.; tb=0.; gr=1.; i=sum(map(ord,c))
    for m in E.M[c]:
        a,q,v=m[0],m[1],m[2:]
        if a>t: break
        u=t-a; h=0.; ry=rx=0.; k=1.
        if q=='pos': gr=1.; rz=None; x,y=v[:2]; zr=v[2] if len(v)>2 else 0.; vis=v[0]<50
        elif q=='ve':
            X,Y,d=v[:3]; w=cl(u/max(d,1e-6)); D_=hy(X-x,Y-y); e=ss(w); n=max(1,round(D_/1.25)); f=(e*n)%1; sg=1 if X>x else -1
            if w<1: h=.42*4*f*(1-f); k=1+.13*math.sin(f*math.pi)-.10*(f<.12 or f>.88); ry=sg*.12
            else: k=ap(u-d,.12)
            x,y=x+(X-x)*e,y+(Y-y)*e
        elif q=='ir': X,Y,d=v[:3]; w=ss(u/max(d,1e-6)); ry=.16*math.sin(cl(u/d)*math.pi)*(1 if X>x else -1); x,y=x+(X-x)*w,y+(Y-y)*w
        elif q=='rueda': X,Y,d=v[:3]; w=eo(u/d); D_=X-x; n=round(D_/(6.283*r)) or (1 if D_>0 else -1); ry=6.283*n*(w-1); x,y=x+(X-x)*w,y+(Y-y)*w
        elif q=='en':                                   # salto a una altura
            X,Y,Z,d,hh=v[:5]; w=cl(u/max(d,1e-6)); x,y,zr=x+(X-x)*w,y+(Y-y)*w,zr+(Z-zr)*w; h=4*hh*w*(1-w); k=1.10 if w<1 else ap(u-d)
        elif q=='lanza':                                # sale despedido dando vueltas
            X,Y,Z,d,hh=v[:5]; g_=v[5] if len(v)>5 else 1; w=cl(u/max(d,1e-6)); x,y,zr=x+(X-x)*w,y+(Y-y)*w,zr+(Z-zr)*w; h=4*hh*w*(1-w); ry=6.283*g_*(eo(w)-1)*(1 if X>=x else -1); k=1. if w<1 else ap(u-d,.3)
        elif q=='cae': gr=1.; rz=None; X,Y,d=v[:3]; w=u/d; x,y,zr,vis=X,Y,0.,True; h=9*(1-min(1,w)**2); k=1.12 if w<1 else ap(u-d,.3)
        elif q=='sube':
            w=cl(u/1.05); 
            if w>=1: vis=False
            h=.35*ss(u/.3)+(HT-zr)*max(0,w-.22)**2*1.75; rz=9*w*w; gr=1-.55*ss((w-.45)/.5); k=1+.25*w
        elif q=='surge': X,Y,Z=v[:3]; x,y,zr,vis=X,Y,Z,True; gr=mue(u,2.,7)
        elif q=='techo': tc=ss(u/v[0])**1.4 if u<v[0] else 1.; k=1.1 if u<v[0] else ap(u-v[0],.3)
        elif q=='suelo': tc=1-ss(u/v[0])**1.4 if u<v[0] else 0.; k=1.1 if u<v[0] else ap(u-v[0],.3)
        elif q=='tiem': tb=.016*v[1] if len(v)>1 and u<v[0] else .016 if u<v[0] else 0
        elif q=='gira': rz=v[0]
        elif q=='salta': n=v[0]; f=u/.34; h=.36*4*(f%1)*(1-f%1) if f<n else 0
        elif q=='agacha': k=1-.34*ss(u/.12) if u<v[0] else ap(u-v[0],.3)
        elif q=='incl': ry=v[0]*mue(u,1.5,6)
        elif q=='fuera': vis=False
    if tb: x+=tb*math.sin(t*71); 
    r=r*gr; z=(zr+r*k+h)*(1-tc)+(HT-.10-r*k-h)*tc; ry+=math.pi*tc
    return x,y,z,vis and gr>.02,k,ry,rx,rz,r
hy=math.hypot
FJ=dict(boton=(0,0,1.2),techo=(0,0,HT),pantalla=(0,6.3,5.3),puerta=(*(SA.PU[:2] if SA.PU else (0,0)),2.2),cam=None)
def bocas(t): return [b for b in E.B if b[0]<=t<b[0]+b[1]]
def habla(c,t):
    for b in bocas(t):
        if b[2]==c and b[4]!='p' and t-b[0]<min(b[1]-.1,.13*len(b[3])+.15): u=t-b[0]; return .25+.65*abs(math.sin(u*13+.4)*math.sin(u*5.3+1)),0
    return 0.,0.
def meta(c,t):
    m=[g for g in E.G if g[0]<=t and g[1]==c]
    if m and m[-1][2] is not None:
        q=m[-1][2]
        if q in FJ: return FJ[q] or 'cam'
        if isinstance(q,str):
            if q in OB: return tuple(OB[q][0].location)
            p=pos(q,t); return p[:3] if p[3] else None
        return q
    l=[b for b in E.B if b[0]<=t and b[2]!=c and b[2] in E.M]
    if any(b[2]==c for b in bocas(t)): return 'cam' if (t*.7+ord(c[0]))%2<1.2 else FJ['boton']
    if l and t<l[-1][0]+l[-1][1]+.4: p=pos(l[-1][2],t); return p[:3] if p[3] else None
    return FJ['boton']
BE=dict(US='listo',GB='orgullo',JP='plano',BR='feliz',IN='plano',DE='meh',FR='duda',CH='plano',FX='feliz',UX='listo')
def gesto(c,t):
    L=[(-9,BE.get(c,'feliz'))]+[(a,e) for a,q,e in E.X if q==c and a<=t]; return CA.expr(L[-2:],t)
CP=[(0,-12,4)]
def pinta(t):
    for i,c in enumerate(QU):
        o=BO[c]; x,y,z,vis,k,ry,rx,rz,r=pos(c,t)
        if not vis: o.location=(0,0,-50); o.scale=(r_:=.8,)*3; ve2(o,False); continue
        ve2(o,True); T=meta(c,t); cx,cy,cz=CP[0]; tc=math.atan2(cx-x,y-cy)
        if rz is None:
            rz=tc*.8 if T in(None,'cam') else max(tc-.62,min(tc+.62,math.atan2(T[0]-x,max(.7,abs(T[1]-y)+1.6))*.8)); rz+=.05*math.sin(t*.9+i)
        k*=1+.016*math.sin(t*(2.2+i*.17)+i)+.04*habla(c,t)[0]
        s=r/max(.5,k)**.5; o.location=(x,y,z); o.scale=(s,s,r*k); o.rotation_euler=(rx,ry+.035*math.sin(t*1.5+i),rz)
        inv=-1 if abs((ry%6.283)-math.pi)<.8 else 1
        if T in(None,'cam'): m=((tc-rz)/.95,(cz-z)/max(3,math.dist(CP[0],(x,y,z)))*.8)
        else: d=max(1.,math.dist(T[:2],(x,y))); an=max(tc-1.45,min(tc+1.45,math.atan2(T[0]-x,y-T[1]))); m=((an-rz)/.95,(T[2]-z)/d*1.1)
        K[c].pon(gesto(c,t),(m[0]*inv,m[1]*inv),habla(c,t),CA.parpa(t,i+1))
        if c in OJ:
            on=E.flags.get('ojr',{}).get(c,1e9)<=t; [ve2(q,on) for q in OJ[c]]
        if c in E.flags.get('quitagafas',{}) and t>=E.flags['quitagafas'][c]: ve2(ACC[c],False)
        if c in E.flags.get('sinhasta',{}) and t<E.flags['sinhasta'][c]: ve2(ACC[c],False)
        if c in GAF: ve2(GAF[c],t>=E.flags['gaf'][c])
        if c in E.flags.get('mancha',{}): ve2(MAN[c],t>=E.flags['mancha'][c])
    if SIT=='sala':
        # botón
        db=E.flags.get('doble',1e9); du=t-db
        def hun(b): 
            v=0
            for a,q in E.P:
                if q==b and a-.03<=t: v=max(v,ss((t-a+.03)/.05)*(1-ss((t-a-.35)/.25)))
            return v
        if du<0: BG.location=(0,0,1.04-.17*hun('r')); ve2(BG,True); ve2(B1,False); ve2(B2,False)
        else:
            ve2(BG,False)
            for g,x,b in((B1,-.44,'r'),(B2,.44,'b')): ve2(g,True); q=mue(du,2.2,6); g.scale=(q,)*3; g.location=(x*min(1,q),0,1.04-.12*hun(b))
        # trampilla y puerta
        def nivel(n,df=0.):
            L=E.flags.get(n)
            if not L: return df
            v=df
            for a,b,d in L: v=v+(b-v)*ss((t-a)/d) if t>=a else v
            return v
        ab=nivel('abre'); 
        for s,g in zip((-1,1),TR): g.rotation_euler=(0,-s*1.9*ab*-1,0)
        PT.location=(0,.42,4.55*nivel('puerta'))
        for (s,z),o in TX.items(): o.hide_render=True
        n=[q for a,q in E.N if a<=t][-1]; o=TX[(f'{n} LEFT' if not isinstance(n,str) else n),5.85]; o.hide_render=False
        for a,b,v,ve_ in E.T:
            if a<=t<b: q=TX.get((sg(v-(t-a)*ve_),4.75)); q and setattr(q,'hide_render',False)
    # objetos
    for n,(g,L) in OB.items():
        i=max([j for j,q in enumerate(L) if q[0]<=t] or [-1])
        if i<0 or L[i][1] is None: g.location=(0,0,-60); [ve2(h,False) for h in g.children]; continue
        [ve2(h,True) for h in g.children]
        def res(q):
            q=list(q[1:])
            if isinstance(q[0],str): p=pos(q[0][1:],t); q=[p[0]+q[1],p[1]+q[2],p[2]+q[3]]+q[4:]
            q=[*q,*[0,0,0,1.,'ss'][len(q)-3:]]; return q
        A=res(L[i]); 
        if i+1<len(L) and L[i+1][1] is not None and res(L[i+1])[7]!='-':
            Bq=res(L[i+1]); w=(t-L[i][0])/max(1e-6,L[i+1][0]-L[i][0]); e=Bq[7]; q=w if e=='lin' or e[0]=='a' else w*w if e=='cae' else ss(w); A=[a+(b-a)*q for a,b in zip(A[:7],Bq[:7])]
            if e=='cae': A[2]=A[2]
            if e[0]=='a': A[2]+=4*float(e[1:])*w*(1-w)
        g.location=A[:3]; g.rotation_euler=A[3:6]; g.scale=(max(.001,A[6]),)*3
    PO.pon(t,E.flags.get('polvo',[]))
    F=[(a,c) for a,c in E.F if a-.05<t<a+1.6]
    if F: a,c=F[-1]; p=pos(c,a-.02); bx,by,bz=p[0],p[1],p[2]
    def ch(i):
        if not F: return None
        u=t-a-(i%12)*.045
        if not 0<u<.9: return None
        an=i*2.4+u*5; q=.95*(1-.4*u); return ((bx+math.cos(an)*q,by+math.sin(an)*q,bz-.6+u*u*8+u*1.5),.055*(1-u*.7),0,1.6)
    CHI.pon(ch)
    tz=E.flags.get('trozos',1e9)
    TRO.pon(lambda i:None if not 0<t-tz<1.4 else ((math.cos(i*2.4)*2.6*(t-tz)*(.5+i%5*.18),math.sin(i*2.4)*2.6*(t-tz)*(.5+i%5*.18),max(.06,1.2+(5+i%4)*(t-tz)-9*(t-tz)**2)),.10,0,.8))
    kt=E.flags.get('cristal',(1e9,0,0,1)); CRI.pon(lambda i:None if not 0<t-kt[0]<1.3 else (lambda u,a,v:((kt[1]+math.cos(a)*v*u,kt[2]+math.sin(a)*v*u,max(.05,kt[3]+(3+i%5)*u-8*u*u)),.09+.03*(i%3),0,1.5))(t-kt[0],i*2.4,1.2+(i%7)*.45))
    if CONF: CONF.pon(t if math.dist(CP[0],(0,0,2))>8 else -99,E.flags['confeti'],*((8,9,(-3,4)) if SIT=='sala' else (5,8,(-3,3))))
    if SIT!='sala': isla.anima(t)
# ------------------------------------------------ cámara
PRE=dict(w=((0,-13.2,4.9),(0,.4,3.0),49),alto=((0,-9.6,7.0),(0,.6,1.2),34),bajo=((.6,-6.4,.55),(0,.3,2.7),30),techo=((0,-6.2,1.2),(0,.6,6.9),30),boton=((.0,-5.4,2.55),(0,0,1.45),38),pantalla=((0,-7.5,4.2),(0,6.3,4.9),36),puerta=((-2.8,-5.2,2.7),(6.0,3.2,2.35),36),repisa=((-1.9,1.9,3.5),(-2.0,6.1,3.1),34),flip=((0,-13.4,2.6),(0,.4,5.0),46))
def fin_pl(j): return E.C[j+1][0] if j+1<len(E.C) else E.dur
def plano(j):
    a,z,k=E.C[j]; b=fin_pl(j); q=z[0]; tm=a+k.get('tm',min(.5,(b-a)*.5))
    if callable(q): return q
    if q in PRE: return PRE[q]
    if q=='raw': return tuple(z[1:4]),tuple(z[4:7]),z[7]
    P=[pos(c,tm) for c in z[1:]]; x0=min(p[0]-p[8] for p in P); x1=max(p[0]+p[8] for p in P); z0=min(p[2]-p[8] for p in P); z1=max(p[2]+p[8] for p in P); l=44
    an=dict(m=2.1,c=1.42,t=1.18).get(q,1.2)*(x1-x0); an=max(an,(z1-z0)*.72,1.9); an*=k.get('z',1.); d=an*l/36; o=((x0+x1)/2+k.get('dx',0),sum(p[1] for p in P)/len(P),(z0+z1)/2+an*k.get('up',.16)); y0=min(p[1] for p in P)
    al0=k.get('al',.10*(-1)**j-.25*max(-1,min(1,o[0]/3))); mj=None; suj=[(p[:3],p[8]) for p in P]
    for al,alt in ([(al0,k.get('alt',.05))] if 'al' in k else [(al0+q_,a_) for a_ in(k.get('alt',.05),.22) for q_ in(0,.18,-.18,.36,-.36,.55,-.55,.75,-.75)]):
        pc=(o[0]+d*math.sin(al),y0-d*math.cos(al)-.3,max(.35,o[2]+d*alt)); ta=tapan(pc,suj,tm,z[1:],a,b); n=len(ta)+(3 if peana(pc,suj) else 0)
        if mj is None or n<mj[0]-.01: mj=(n,pc,ta)
        if n==0: break
    TAPA[j]=mj[2]; return mj[1],o,l
TAPA={}
def cruza(pc,q,rb,suj):
    pc,q=Vector(pc),Vector(q)
    if (q-pc).length<rb+.7: return True
    for o_,r in suj:
        o_=Vector(o_); L=(o_-pc).length; u=(o_-pc)/L; s=(q-pc).dot(u)
        if .1<s<L-.3*r and ((q-pc)-u*s).length*L/s<r*.66+rb*L/s: return True
def peana(pc,suj): return any(cruza(pc,(0,0,h_),1.0,suj) for h_ in(.45,)) if SIT=='sala' else False
def tapan(pc,suj,t,V,a,b):
    R=[]
    for c in QU:
        if c in V: continue
        for u in(t,a+.1,b-.1):
            p=pos(c,u)
            if p[3] and cruza(pc,p[:3],p[8],suj): R.append(c); break
    for n,(g,L) in OB.items():
        q=[k for k in L if k[0]<=t and k[1] is not None and not isinstance(k[1],str)]
        if q and n.startswith('L_') and cruza(pc,q[-1][1:4],.5,suj): R.append(n)
    return R
def camara(p,o,l): CAM.location=p; CAM.rotation_euler=(Vector(o)-Vector(p)).to_track_quat('-Z','Y').to_euler(); cd.lens=l; C.view_layer.update()
TMP=f'/dev/shm/n11_{os.getpid()}.png'
def rinde():
    prep(int(RW*ESC),int(RH*ESC),SPF,False); S.cycles.adaptive_threshold=.05; S.cycles.max_bounces=4; S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGB'; S.render.image_settings.color_depth='8'; S.render.filepath=TMP
    for o in VIV: o['_h']=o.hide_render; o.hide_render=True
    cd.dof.use_dof=False; bpy.ops.render.render(write_still=True)
    for o in VIV: o.hide_render=bool(o['_h'])
    return cv2.resize(cv2.imread(TMP),(RW,RH),interpolation=cv2.INTER_LINEAR).astype(np.float32)/255
_pl={}
def luz_en(t):
    i=max(j for j,z in enumerate(E.Z) if z[0]<=t); a,e,d=E.Z[i]; k=ss((t-a)/d) if d>0 else 1; p=E.Z[i-1][1] if i else e; return p,e,k
def pluz(p,e,k): SA.pon_luz(p,e,k) if SIT=='sala' else None
def placa(cam,t):
    p,e,k=luz_en(t); R=[]
    for s in((p,e) if k<1 else (e,)):
        kc=(s if SIT=='sala' else 'x',*[round(float(v),2) for v in(*cam[0],*cam[1],cam[2])])
        if kc not in _pl:
            z=time.time(); pluz(s,s,1); camara(*cam); _pl[kc]=rinde(); print('PLACA',s,round(time.time()-z,1),flush=True)
            if len(_pl)>9: _pl.pop(next(iter(_pl)))
        R.append(_pl[kc])
    B=R[0] if len(R)==1 else R[0]*(1-k)+R[1]*k
    if e=='r': B=B*(1+.16*math.sin((t)*9))
    return B
_g=[None]
def arriba(o):
    while o.parent: o=o.parent
    return o
def cielo2d(g):
    M=np.array(CAM.matrix_world)[:3,:3]; f=cd.lens/36*2; y=(1-2*(np.arange(RH)+.5)/RH)*RH/RW/f; d=np.stack([np.zeros(RH),y,-np.ones(RH)],1)@M.T; z=np.clip(d[:,2]/np.linalg.norm(d,axis=1)/.45,0,1)[:,None]; c=np.array(g.cB)*(1-z)+np.array(g.cA)*z; c=np.where(c<=.0031308,c*12.92,1.055*np.clip(c,1e-6,1)**(1/2.4)-.055); return np.repeat(c[:,None,::-1],RW,1).astype(np.float32)
def compone(B,cam,t,quita=()):
    import gl
    p,e,k=luz_en(t); pluz(p,e,k)
    if SIT=='sala':
        SA.LZ['c'].data.energy=0; T_=Vector(cam[1]); T_.y=max(-2,min(2,T_.y)); T_.z=min(7,T_.z*.9)
        for q in('k','f','b'): L_=SA.LZ[q].location; SA.LZ[q].data.energy*=1.08*max(.30,min(1.05,(L_-T_).length_squared/(L_-Vector((0,0,.8))).length_squared))
    C.view_layer.update(); osc=(p=='o')*(1-k)+(e=='o')*k; uv=(p=='u')*(1-k)+(e=='u')*k
    if _g[0] is None: _g[0]=gl.GL(RW,RH,VIV,FIJO,None,None)
    g=_g[0]; g.mat(CA.BLA)['emi']=(.10+.55*osc,.10+.62*osc,.10+.70*osc); 
    if PIN.name in g.tex: g.tex[PIN.name]['emi']=(9*uv,.7*uv,5.2*uv)
    b=(B[int(RH*.72):].reshape(-1,3).mean(0)[::-1]**2.2 if B is not None else np.array((.3,.3,.36))); g.luces(tuple(np.clip(b+.02,0,1)),(0,0,.8) if SIT=='sala' else (0,0,.5),.07)
    fue=[BO[c] if c in BO else OB[c][0] for c in quita]; vis=[r for r in g.V if not r['o'].hide_render and arriba(r['o']).location.z>-40 and arriba(r['o']) not in fue]
    E_=[(*BO[c].location,max(BO[c].scale)*.96) for c in QU if BO[c].location.z>-40 and c not in quita]
    d=min(math.dist(cam[0],cam[1]),14); cen=(cam[1][0],cam[1][1],max(0,min(cam[1][2],2))); I,RF=g.pinta(CAM.matrix_world,cd.lens,vis,E_,cen,max(3.4,min(11,d*.85)),B is None,((0. if SIT=='sala' else 0),1) if SIT=='sala' else None)
    if B is None: B=cielo2d(g)
    if RF is not None: r=cv2.GaussianBlur(RF[0].astype(np.float32)/255,(0,0),6); m=cv2.GaussianBlur(RF[1],(3,3),0).astype(np.float32)/255*.26; r=cv2.resize(r*m[...,None],(RW,RH)); B=B*(1-r[:,:,3:4])+r[:,:,2::-1]
    a=I[:,:,3:4].astype(np.float32)/255; return I[:,:,2::-1].astype(np.float32)/255+B*(1-a)
def proy(P):
    v=np.linalg.inv(np.array(CAM.matrix_world))@np.array((*P,1.)); f=cd.lens/36*2; q=max(.05,-v[2]); return RW*(.5+.5*f*v[0]/q),RH*(.5-.5*f*RW/RH*v[1]/q),q
def rayo(I,t):
    for a,c in E.F:
        u=t-a
        if not -.12<u<1.25: continue
        p=pos(c,max(0,a-.02)); s=ss((u+.12)/.12)*(1-ss((u-.85)/.4)); x0,y0,q0=proy((p[0],p[1],p[2]-p[8])); x1,y1,q1=proy((p[0],p[1],HT)); f=cd.lens/36*RW; w0,w1=1.15*f/q0,.95*f/q1; M=np.zeros((RH//4,RW//4),np.float32); pt=np.array([(x0-w0,y0),(x0+w0,y0),(x1+w1,y1),(x1-w1,y1)],np.float32)/4; cv2.fillPoly(M,[pt.astype(np.int32)],1.); N=np.zeros_like(M); pt[:,0]=(pt[:,0]-np.repeat([x0/4,x1/4],2))*.45+np.repeat([x0/4,x1/4],2); cv2.fillPoly(N,[pt.astype(np.int32)],1.); cv2.ellipse(N,(int(x0/4),int(y0/4)),(int(w0/3.6),max(1,int(w0/12))),0,0,360,1.,-1)
        G=cv2.GaussianBlur(M,(0,0),7)*.42+cv2.GaussianBlur(N,(0,0),6)*.62; G=cv2.resize(G,(RW,RH))[...,None]*s*(.92+.08*math.sin(t*50)); I=I+(1-np.clip(I,0,1))*np.clip(G*np.array((1.,.92,.55),np.float32),0,1)
    return I
# ------------------------------------------------ rótulos
_f={}
def fu(s): return _f.setdefault(s,ImageFont.truetype('lilita.ttf',s))
def letrero(tx,tam,col,b=(20,18,44),an=.13):
    L=tx.split('|'); f=fu(tam); s=int(tam*an); pad=s+16; w=int(max(f.getlength(l) for l in L))+2*pad; lh=int(tam*1.04); h=lh*len(L)+2*pad+int(tam*.2); I=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(I)
    for dy,fc,sc in((int(tam*.09),(0,0,0,150),(0,0,0,150)),(0,(*col,255),(*b,255))): [d.text((w/2,pad+lh*i+lh*.5+dy),l,font=f,fill=fc,stroke_width=s,stroke_fill=sc,anchor='mm') for i,l in enumerate(L)]
    return np.array(I)
COL=dict(a=(255,208,52),b=(255,255,255),r=(255,72,72),v=(120,240,130),c=(120,214,255))
def pega(F,I,cx,cy,z=1.,rot=0.,al=1.):
    if z<=.03: return
    h,w=I.shape[:2]; A=cv2.getRotationMatrix2D((w/2,h/2),rot,z); W2,H2=int(w*z*1.1)+6,int(h*z*1.25)+6; A[0,2]+=W2/2-w/2; A[1,2]+=H2/2-h/2; J=I.astype(np.float32); J[:,:,:3]*=J[:,:,3:4]/255; J=cv2.warpAffine(J,A,(W2,H2),flags=cv2.INTER_AREA if z<1 else cv2.INTER_LINEAR); x,y=int(cx-W2/2),int(cy-H2/2); X0,Y0=max(0,x),max(0,y); X1,Y1=min(W,x+W2),min(H,y+H2)
    if X1<=X0 or Y1<=Y0: return
    J=J[Y0-y:Y1-y,X0-x:X1-x]/255; F[Y0:Y1,X0:X1]=F[Y0:Y1,X0:X1]*(1-J[:,:,3:4]*al)+J[:,:,2::-1]*al
_b={}
def globo2(tx,k):
    if (tx,k) in _b: return _b[tx,k]
    L=tx.split('|'); m=max(len(l) for l in L); ta=int(min(112 if k=='g' else 92,880/max(4,m)/.50)); f=fu(ta); w=int(max(f.getlength(l) for l in L))+92; lh=int(ta*1.05); h=lh*len(L)+64; I=Image.new('RGBA',(w+20,h+24),(0,0,0,0)); d=ImageDraw.Draw(I); d.rounded_rectangle((8,14,w+16,h+20),46,fill=(0,0,0,90)); d.rounded_rectangle((6,6,w+12,h+8),46,fill=(255,255,255,255) if k!='g' else (255,214,60,255),outline=(20,18,44,255),width=9)
    [d.text((w/2+9,7+32+lh*(i+.5)),l,font=f,fill=(20,18,44,255) if k!='r' else (215,25,40,255),anchor='mm') for i,l in enumerate(L)]; _b[tx,k]=(np.array(I),w,h); return _b[tx,k]
_ub={}
def bocadillos(F,t,A):
    US_=[]
    for b in sorted(bocas(t),key=lambda b:b[0]):
        t0,d,c,tx,k,dx,dy=b; u=t-t0; I,w,h=globo2(tx,k)
        if c in E.M: x,y,z,vis,_,ry,*_r,r=pos(c,t); ar=(z+r*(1.12 if ry<1.5 else 1.0)); X,Y,q=proy((x,y,ar)); X,Y=A@np.array((X,Y,1.)); 
        else: X,Y=W/2,H*.6; vis=True
        j=max((n for n,(a,_,_) in enumerate(E.C) if a<=t+1e-6)); ky=(t0,c,tx,j)
        if ky not in _ub: _ub[ky]=(X,Y)
        X0,Y0=_ub[ky]; bx=min(W-w/2-24,max(w/2+24,X0+dx)); by=Y0-h/2-78+dy; by=max(300+h/2,min(1430-h/2,by))
        for ax,ay,aw,ah in US_:
            if abs(bx-ax)<(w+aw)/2-10 and abs(by-ay)<(h+ah)/2+14: by=ay-(h+ah)/2-18 if ay-(h+ah)/2-18>300 else ay+(h+ah)/2+18
        US_.append((bx,by,w,h)); s=mue(u,2.6,11)*(1-ss((u-d+.09)/.09))
        if vis and s>.5 and Y>by and -80<X<W+80:
            tx_=max(bx-w/2+60,min(bx+w/2-60,X)); P=np.array([(tx_-30,by+h/2-12),(tx_+30,by+h/2-12),(X+(tx_-X)*.35,min(Y-12,by+h/2+72))],np.int32); y0=max(0,int(P[:,1].min())-14); y1=min(H,int(P[:,1].max())+14); x0=max(0,int(P[:,0].min())-14); x1=min(W,int(P[:,0].max())+14)
            G=(F[y0:y1,x0:x1]*255).clip(0,255).astype(np.uint8).copy(); Q=P-(x0,y0); cv2.polylines(G,[Q],True,(44,18,20),18,cv2.LINE_AA); cv2.fillPoly(G,[Q],(255,255,255) if k!='g' else (60,214,255),cv2.LINE_AA); F[y0:y1,x0:x1]=G.astype(np.float32)/255
        tem=5*math.sin(t*60) if k in('r','g') and u<.5 else 0; pega(F,I,bx+tem,by,s,(-1.5 if (int(t0*10)%2) else 1.5))
_h={}
def carta(F,t):
    L=E.flags.get('carta')
    if not L: return
    u=t-L[0]
    if not 0<=u<L[1]: return
    if 'carta' not in _h:
        I=Image.new('RGBA',(980,470),(0,0,0,0)); d=ImageDraw.Draw(I); d.rounded_rectangle((8,8,971,461),46,fill=(255,255,255,255),outline=(20,18,44,255),width=10)
        for x,f,n,c in((60,'fr','FRANCE',(20,18,44)),(520,'fx','HIM',(215,25,40))): g=Image.open(f'fl/{f}.png').convert('RGB').resize((400,267)); I.paste(g,(x,50)); d.rectangle((x,50,x+400,317),outline=(20,18,44,255),width=6); d.text((x+200,385),n,font=fu(86),fill=(*c,255),anchor='mm')
        _h['carta']=np.array(I)
    pega(F,_h['carta'],W/2,560,mue(u,2.2,9)*(1-ss((u-L[1]+.12)/.12)))
def hud(F,t):
    n=[(a,q) for a,q in E.N if a<=t][-1]; tm=next((v-(t-a)*q for a,b,v,q in E.T if a<=t<b),None)
    tx=f'PART {NC}'; k=('p',tx)
    if k not in _h:
        I=Image.new('RGBA',(260,84),(0,0,0,0)); d=ImageDraw.Draw(I); d.rounded_rectangle((4,4,255,78),30,fill=(20,18,44,215)); d.text((130,41),tx,font=fu(46),fill=(255,255,255,255),anchor='mm'); _h[k]=np.array(I)
    y=212; pega(F,_h[k],W/2 if E.flags.get('sinhud') else W/2-250,y,.95)
    if E.flags.get('sinhud'): return
    nv=n[1]; k=('n',nv)
    if k not in _h:
        s=f'{nv} LEFT' if not isinstance(nv,str) else '2 LEFT'; I=Image.new('RGBA',(300,84),(0,0,0,0)); d=ImageDraw.Draw(I); d.rounded_rectangle((4,4,295,78),30,fill=(214,32,44,240)); d.text((150,41),s,font=fu(50),fill=(255,255,255,255),anchor='mm'); _h[k]=np.array(I)
    pega(F,_h[k],W/2+(35 if tm is not None else 60),y,.95+.5*math.exp(-4*(t-n[0]))*abs(math.cos((t-n[0])*9)) if t-n[0]<3 else .95)
    if tm is not None:
        s=f'0:{max(0,math.ceil(tm-1e-6)):02d}'; k=('t',s)
        if k not in _h: I=Image.new('RGBA',(230,84),(0,0,0,0)); d=ImageDraw.Draw(I); d.rounded_rectangle((4,4,225,78),30,fill=(255,208,52,245)); d.text((115,41),s,font=fu(56),fill=(20,18,44,255),anchor='mm'); _h[k]=np.array(I)
        f=(tm%1); pega(F,_h[k],W/2+305,y,.95+(.20*math.exp(-7*(1-f)) if tm<11 else 0))
_v={}
def grandes(F,t):
    for a,d,tx,col,y,ta in E.V:
        u=t-a
        if 0<=u<d:
            k=(tx,col,ta)
            if k not in _v: _v[k]=letrero(tx,ta,COL[col]); 
            I=_v[k]; z=min(1.,930/I.shape[1]); pega(F,I,W/2,y,z*mue(u+.03,2.2,9)*(1-ss((u-d+.12)/.12)),-2)
YY,XX=np.mgrid[0:H,0:W].astype(np.float32); VIN=(1-.30*np.clip((((XX-W/2)/(W*.72))**2+((YY-H/2)/(H*.66))**2)-.35,0,1))[...,None]
def cuadro(t,j,I):
    a,z,k=E.C[j]; u=(t-a)/(fin_pl(j)-a); s0=max(W/RW,H/RH); e=k.get('emp',.05); s=s0*(1.004+(e*ss(u) if j%2==0 else e*(1-ss(u))))
    for q,f in k.get('golpe',()): s*=1+f*ss((t-q)/.10)*(1-ss((t-q-.35)/.5)) if t>q else 1
    vb=sum(p*math.exp(-6*(t-b))*math.sin((t-b)*52) for b,p in E.flags.get('vib',[]) if 0<t-b<1); mx,my=(RW*s-W)/2,(RH*s-H)/2; dy=max(-my,min(my,vb)); dx=max(-mx,min(mx,.5*vb+3*math.sin(t*.8)))
    return np.float32([[s,0,-mx+dx],[0,s,-my+dy]])
def acaba(I,t,j):
    A=cuadro(t,j,I); I=rayo(I,t); F=cv2.warpAffine(I,A,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    g=cv2.resize(np.clip(F,0,1.2),(W//6,H//6),interpolation=cv2.INTER_AREA); g=cv2.GaussianBlur(np.clip(g-.78,0,1),(0,0),9); F=F+cv2.resize(g,(W,H))*.75; F=np.clip(F*VIN,0,1)
    fl=max([math.exp(-9*(t-a)) for a,_ in E.F+[(q,0) for q in E.flags.get('flash',[])] if 0<=t-a<.6]+[0]); F=F+(1-F)*fl*.75
    bocadillos(F,t,A); carta(F,t); grandes(F,t); hud(F,t); return (np.clip(F,0,1)*255+.5).astype(np.uint8)
def hace(ts,sale):
    j0=None
    for t in ts:
        z=time.time(); j=max(i for i,(a,_,_) in enumerate(E.C) if a<=t+1e-6); 
        if j!=j0: cam=plano(j); j0=j
        cc=cam(t) if callable(cam) else cam; CP[0]=cc[0]; B=None if callable(cam) else placa(cc,t); pinta(t); camara(*cc); I=compone(B,cc,t,(*E.C[j][2].get('quita',()),*TAPA.get(j,()))); sale(t,acaba(I,t,j)); print('CUADRO',round(t,2),j,round(time.time()-z,2),flush=True)
out=sys.argv[2]; os.makedirs(out,exist_ok=True); gu=lambda t,F:cv2.imwrite(f'{out}/{NC:02d}_{round(t*100):05d}.jpg',cv2.resize(F,(540,960),interpolation=3) if not os.environ.get('G') else F,[1,92])
if MODO=='f': hace([float(x) for x in sys.argv[4:]],gu)
elif MODO=='h':
    ua=[float(x) for x in os.environ.get('U','.5').split(',')]; J=[j for j in range(len(E.C)) if [s for a,s in E.sitio if a<=E.C[j][0]+1e-6][-1]==SIT]; J=J if len(sys.argv)<6 else [j for j in J if int(sys.argv[4])<=j<int(sys.argv[5])]; hace([E.C[j][0]+(fin_pl(j)-E.C[j][0])*u for j in J for u in ua],gu)
else:
    f0,f1=int(sys.argv[4]),int(sys.argv[5]); P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','slow','-crf','17','-pix_fmt','yuv420p','-g','60','-bf','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','60000',f'{out}/{f0:06d}.mp4'],stdin=subprocess.PIPE); hace([f/FPS for f in range(f0,f1)],lambda t,F:P.stdin.write(F.tobytes())); P.stdin.close(); sys.exit(P.wait())
