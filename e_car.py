from n6 import *
"""huida de la bola de discoteca gigante, 141 bpm"""
U=J('car'); B=U['B']; q=random.Random(31); r=.60; FIN=80; VE=2.4           # unidades por tiempo
BT=[k*B for k in range(90)]; b_=lambda t:t/B
cielo('#1b0b52','#ff5aa0',.62)
# sol retro al fondo
SO=vac(0,0,0); 
for k in range(13):
    z0=-7.4+k*1.13; h=1.13-max(0,(8-k))*.10+.35*(k==12)
    if h<.1: continue
    N_=10; zs=[max(-7.59,min(7.59,z0+h*a/N_)) for a in range(N_+1)]; u=k/12; m=emi('#%02x%02x%02x'%(255,int(70+150*u),int(120-60*u)),1.25); V_=[(s_*math.sqrt(7.6**2-z_*z_),0,z_) for z_ in zs for s_ in(-1,1)]; malla(V_,[(2*a,2*a+1,2*a+3,2*a+2) for a in range(N_)],m,SO)
SO.location=(0,95,16); SO.scale=(2.1,)*3
[esf(q.uniform(-70,70),110,q.uniform(18,100),q.uniform(.12,.3),emi('#ffffff',5),None,n=6) for _ in range(130)]
# carretera: se mueve bajo ellos
SU=caja(0,20,-.15,60,140,.2,mat('#170a3a',.16,co=1.),None,.0); RE=[]
for i in range(48): RE.append((caja(0,0,-.03,60,.05,.02,emi('#a63dff',2.6),None,0),i*2.4))
for x in range(-12,13): 
    if abs(x)>1: caja(x*2.4+.0,20,-.035,.05,140,.02,emi('#a63dff',2.0),None,0)
caja(0,20,-.04,7.0,140,.02,mat('#24124f',.22,co=1.),None,0)
for s in(-1,1): caja(s*3.55,20,.02,.14,140,.10,emi('#25e6ff',4),None,.02)
RA=[(caja(0,0,-.02,.18,1.3,.02,emi('#fff27a',2.4),None,0),x,i*2.4*2) for i in range(24) for x in(-1.17,1.17)]
PAL=[]
def palm(s,y,sd):
    r_=random.Random(sd); g=vac(s*5.4,0,0); h=r_.uniform(4.6,6.2); tubo([(0,0,0),(-s*.25,0,h*.5),(-s*.8,0,h)],.12,emi('#ff4fc0',1.1) if sd%2 else emi('#39d7ff',1.0),g); m=mat('#15e0a0',.5,em=.55)
    for k in range(8):
        a=k*.785; P=[];F=[]; L=1.9
        for j in range(6): u=j/5; w=.24*math.sin(math.pi*(u*.9+.08)); zz=.55*L*u-.85*L*u*u; px,py=L*u*math.cos(a),L*u*math.sin(a); nx,ny=-math.sin(a)*w,math.cos(a)*w; P+=[(px-nx,py-ny,zz),(px+nx,py+ny,zz)]
        F=[(2*j,2*j+1,2*j+3,2*j+2) for j in range(5)]; o=malla(P,F,m,g,True); o.location=(-s*.8,0,h)
    PAL.append((g,s*5.4,y))
for i in range(9):
    for s in(-1,1): palm(s,i*9.6,i*2+(s>0))
ED=[]
for i in range(22):
    s=1 if i%2 else -1; h=q.uniform(5,16); c=CO6[i%6]; g=vac(0,0,0); w=q.uniform(3,4.6); caja(0,0,h/2,w,4,h,mat('#1c1048',.35,co=.6),g,.05); [caja(0,-2.03,k*1.5+1.2,w*.78,.04,.16,emi(c,2.4),g,0) for k in range(int(h/1.5)-1)]; ED.append((g,s*q.uniform(10,15),i*4.4))
MO=[]
# la bola de discoteca
R0=3.1; BD=vac(0,0,0); BR=vac(0,0,0,BD); esf(0,0,0,R0*.985,mat('#2a2f45',.3,me=.7),BR,n=48)
ME=[mat(c,.12,me=.55,em=e) for c,e in(('#e8f2ff',.35),('#ffc4ec',.55),('#a8f0ff',.55),('#fff0a8',.5),('#cdb7ff',.5))]
vv=[[] for _ in ME]; ff=[[] for _ in ME]
NL=20
for a in range(NL):
    la=-math.pi/2+(a+.5)*math.pi/NL; n=max(3,int(2*math.pi*math.cos(la)*NL/math.pi)); dl=math.pi/NL*.44; do_=math.pi/n*.88
    for k in range(n):
        lo=(k+.5*(a%2))*2*math.pi/n; j=0 if q.random()<.62 else q.randrange(1,5); i0=len(vv[j])
        for x,y in((-1,-1),(1,-1),(1,1),(-1,1)): A_,O=la+y*dl,lo+x*do_; vv[j].append((R0*1.012*math.sin(A_),R0*1.012*math.cos(A_)*math.cos(O),R0*1.012*math.cos(A_)*math.sin(O)))
        ff[j].append((i0+3,i0+2,i0+1,i0))
for v,f,m in zip(vv,ff,ME): malla(v,f,m,BR)
CB=Pais('us',R0*1.0); CB.cu.scale=(.90,)*3                                           # solo la cara
CB.cu.data.materials[0]=mat('#2a2f45',.3)
HAZ=[]
for i in range(12): m,b=emimat(CO6[i%6],3.); b.inputs['Alpha'].default_value=.11; g=vac(0,0,-900); o=torno([(.06,0),(1.7,30)],m,g,n=20,tapa=False); HAZ.append((g,b,i))
# corredores
RU=[('br',-2.3,.0,0),('it',-1.15,-1.2,1),('us',0,.15,0),('jp',1.15,-1.2,1),('gb',2.3,.0,0)]
def ga(p): return gafas(p)
P_={c:pais(c,r) for c,*_ in RU}
PB=[(pais(c,.52),x,y,k) for k,(c,x,y) in enumerate((c,(-1)**i*(1.0+.62*i)*1.0,0) for i,c in enumerate('fr de es mx kr ca ar se'.split()))]
# obstáculos: (tiempo de llegada, tipo)
OB=[(b,'v') for b in(12,16,20,24)]+[(28,'p'),(32,'v'),(34,'v'),(36,'p'),(40,'v'),(42,'v'),(44,'p')]+[(b,'v') for b in(56,58,60,62)]+[(64,'p'),(66,'v'),(68,'p'),(70,'v'),(72,'v'),(73,'v'),(74,'v'),(75,'v')]
def valla(t):
    g=vac(0,0,-900); c='#ffe14a' if t=='v' else '#ff3d6e'; h=.62 if t=='v' else 1.35
    [caja(s*3.0,0,h/2,.12,.12,h,mat('#f4f0ff',.4,co=.4),g,.03) for s in(-1,0,1)] if t=='v' else [caja(s*3.1,0,1.05,.16,.16,2.1,mat('#f4f0ff',.4,co=.4),g,.03) for s in(-1,1)]
    if t=='v': caja(0,-.02,h,6.3,.14,.20,emi(c,2.6),g,.05)
    else: caja(0,-.02,1.78,6.4,.18,.62,mat('#2b1360',.4,co=.5),g,.06); [caja(0,-.13,1.78+k*.26,6.2,.05,.08,emi(c,3.4),g,.02) for k in(-1,1)]; [caja(-2.4+1.2*k,-.13,1.78,.34,.05,.10,emi('#ffe14a',3),g,.02,ry=.7) for k in range(5)]
    return g
OG=[(b,t,valla(t)) for b,t in OB]; TRZ=[(caja(0,0,-900,q.uniform(.1,.35),.1,.12,emi('#ffe14a',2.),None,.02),q.uniform(-1.5,1.5),q.uniform(2,6),q.uniform(3,8),q.uniform(4,14)) for _ in range(16)]
# pista final
PI=[]
for i in range(-4,5):
    for j in range(-7,6): m,b=emimat(CO6[(i*2+j)%6],.5); o=caja(i*1.3,j*1.3,-900,1.24,1.24,.10,m,None,.03); PI.append((o,b,i,j))
CF=Conf(190,CO6,6,.12)
KY=area(-3.5,-9,6,0,0,1,560,5,(1,.88,.95)); K2=area(4.5,-6,3,0,0,1,240,3,(.6,.85,1)); AT=area(0,6,7,0,-2,1,700,4,(1,.55,.9)); PL=punto(0,2,8,0,(1,1,1),.4); PL.visible_glossy=False
def dist(b):
    """distancia recorrida; se para en FIN-4"""
    if b<76: return VE*b
    u=min(b,79)-76; return VE*76+VE*(u-u*u/6)
def yb(b):
    """distancia de la bola de discoteca a los corredores (detrás, +y)"""
    P=[(0,13.),(8,10.5),(16,9.5),(28,7.6),(44,6.6),(48,5.4),(52,7.4),(64,6.2),(76,5.0),(79,4.6),(90,4.6)]; return rampa(b,P)
def pinta(t):
    b=t/B; D_=dist(b); par=b>=77; p=pul(BT,t,8); fin=b>=80; bb=b-math.floor(b)
    for o,y in RE: o.location.y=((y+D_)%(48*2.4))-14
    for o,x,y in RA: o.location=(x,((y+D_)%(24*4.8))-14,-.02)
    for g,x,y in PAL: g.location=(x,((y+D_)%86.4)-12,0)
    for g,x,y in ED: g.location=(x,((y+D_)%96.8)-10,-.1)
    # avanzan hacia la cámara: el suelo va hacia +y
    for (b0,ty,g) in OG:
        y=-(b0-b)*VE*1.0 if 1 else 0; y=-(dist(b0)-D_)
        roto=ty=='v' and b0 in(24,42,62,75) 
        g.location=(0,-RUY(y),0) if -26<y<14 and not(roto and b>b0) else (0,0,-900)
        if g.location.y>yb(b)-2.6 and b>b0: g.scale=(1,1,max(.03,1-2.*(g.location.y-yb(b)+2.6)))
        else: g.scale=(1,1,1)
    ro=[x for x in(24,42,62,75) if x<=b]; g0=(b-ro[-1])*B if ro else 9
    for o,vx,vy,vz,w in TRZ:
        if g0<1.1: o.location=(0+vx*1.6*g0+vx*.3,vy*g0*1.0,max(.05,.6+vz*g0-9*g0*g0)); o.rotation_euler=(w*g0,w*.7*g0,0)
        else: lejos(o)
    # disco
    yy=yb(b); rod=D_/R0; cae=abs(math.sin(math.pi*b)) if not par else 0; zb=R0+.35*cae*(b>=8)
    if b>=77: zb=R0+ (1.0*math.sin(math.pi*cl(b-77)) if b<78 else 0)
    sube=ss((b-78.4)/1.4); zb+=3.6*sube; yy+=.6*sube
    BD.location=(0,yy,zb); BR.rotation_euler=(rod if not par else dist(77)/R0,0,0) if b<78 else (dist(77)/R0,0,(b-78)*.35)
    m_=('mal' if b<77 else 'fin'); an=.5+.5*math.sin(math.pi*b)
    if m_=='mal': kw=dict(sm=.9 if int(b//8)%2 else .7,op=.35+.5*p,cej=(-.1,-.65),ojo=1.02,mira=(.5*math.sin(t*2),-.55))
    else: kw=dict(sm=1,op=.6+.3*p if b>78.6 else .1,cej=(.7,.05),ojo=1.15,mira=(0,-.5))
    CB.pon((0,yy-.42),t,z0=zb-R0,salta=0,fase=2,**kw); CB.g.scale=(R0*1.018,)*3; CB.g.location=(0,yy-.03,zb)
    # corredores
    nb=[x for x in OB if x[0]>=b-1.2]; 
    for n,(c,x0,y0,f) in enumerate(RU):
        P=P_[c]; k=int(math.floor(b+f*.5+1e-6)); u=(b+f*.5)-k; hz=.30*math.sin(math.pi*u); x=x0+.10*math.sin(math.pi*b+n); y=y0; inc=.16*math.sin(math.pi*(b+f*.5)); apl=.12*max(0,1-u*6); sm=.2; op=.55; cej=(.9,.25); ojo=1.15; gi=.0; mi=(0,0); zz=hz; agp=0
        for b0,ty in OB:                                                                  # salto o agacharse en su tiempo exacto, cada uno pasa cuando la valla está en su y
            bt=b0+(y0)/VE*-0+ (y0/VE if 1 else 0)*-1*0
            bt=b0-y0/VE*(-1)*0+ (y0/VE)
            e=b-bt
            if ty=='v' and abs(e)<.95 and not(b0>=72 and abs(e)>.5):
                a=.95 if b0<72 else .5; zz=max(zz*0,(1.25 if a>.6 else .95)*(1-(e/a)**2)); apl=0; sm=.6; op=.7; inc=.10*math.sin(n)
                if b0 in(24,42,62,75) and c=='us': zz=.25; op=1; sm=-.4; cej=(0,-.6)
            if ty=='p' and abs(e)<.75: agp=max(agp,ss((.75-abs(e))/.3)); 
        if agp: apl=.46*agp; zz*=1-agp; ojo=1.1; sm=-.4; op=.1; cej=(.6,.5)
        if b<8:                                                                          # tranquilos, no lo ven
            sm=.9; op=.35 if int(b)%2==n%2 else .1; cej=(.4,0); ojo=1.; 
            if b>=4 and c=='it': gi=2.6*ss((b-4)/.5) if b<6 else 2.6*(1-ss((b-6)/.35)); 
            if b>=6.3 and c=='it': sm=-.6; op=1; cej=(1,.4); ojo=1.35
            if b>=7 : sm=-.5; op=.9; cej=(1,.35); ojo=1.3
        if 48<=b<52:                                                                     # casi la alcanza a Japón, que tropieza
            if c=='jp': w=math.sin(math.pi*cl((b-48)/4)); y=y0+3.0*w; inc=6.283*2*ss((b-48.2)/1.8); zz=.25*abs(math.sin(math.pi*b*2)); op=1; ojo=1.35; sm=-.6; cej=(1,.5)
            else: gi=.0; mi=(cl((1.15-x)*.4),.2)
        if 52<=b<56 and c=='jp': y=y0-1.3*math.sin(math.pi*cl((b-52)/4)); op=.8
        if b>=76.5 and b<78.6: v=cl((b-76.5)/1.); y=y0-.9*eo(v); zz=0; apl=.06; inc=.03*math.sin(t*50+n); gi=2.7*ss((b-77)/.6)*(1 if n%2 else -1); sm=-.6; op=.4; cej=(1,.5); ojo=1.35
        elif b>=78.6: y=y0-.9; gi=2.7*(1-ss((b-78.6)/.8))*(1 if n%2 else -1); zz=.45*abs(math.sin(math.pi*b)) if b>79.4 else 0; sm=1; op=.85; cej=(.8,0); ojo=1.1; inc=.18*math.sin(math.pi*b+n); apl=0
        P.pon((x,y),t,z0=0,salta=max(0,zz),apl=apl,incl=inc,gira=gi,mira=mi,sm=sm,op=op,cej=cej,ojo=ojo,fase=n)
    for P,x,y,k in PB:
        if b<78.8: P.fuera(); continue
        u=cl((b-78.8-.05*k)/.8); xx=(5.2 if x>0 else -5.2)*(1-u)+x*u; P.pon((xx*.72,1.0),t,z0=.02,salta=1.4*math.sin(math.pi*u) if u<1 else .4*abs(math.sin(math.pi*b)),sm=1,op=.8,cej=(.8,0),fase=k,incl=.15*math.sin(math.pi*b+k))
    for o,m,i,j in PI:
        u=ss((b-77.6-.12*math.hypot(i,j))/.5)
        if u>0: o.location=(i*1.3,j*1.3-1.2,-.025); o.scale=(u,u,1); bri(m,.25+1.6*((i+j+int(b*1))%2==0)*(1-.5*bb),CO6[(i*2+j+int(b))%6])
        else: lejos(o)
    for g,m,i in HAZ:
        if b>=78.8: a=i*math.pi/6+t*.5; g.location=(0,yy,zb); g.rotation_euler=(0,0,0); d=Vector((math.cos(a),-.35+.3*math.sin(a*2),math.sin(a)*.9)); g.rotation_euler=d.to_track_quat('Z','Y').to_euler(); bri(m,1.2+2.*p)
        else: lejos(g)
    PL.data.energy=260*ss((b-78.4))
    CF.pon(t,79.9*B,(0,-.5,2.6),1.05,3.2,suelo=.02)
    gol=[x*B for x in ro]; sac=.035*p*(b>=8)*(not par)+vib(t,[(8*B,.10),(77.9*B,.20)]+[(x,.13) for x in gol]); v=lambda a,z:(b-a)/(z-a)
    KY.data.energy=600+140*p; AT.data.energy=600+500*p
    if b<8: u=v(0,8); camara((.0,-9.6+.6*u,1.9),(0,0,1.55+.4*u),44,t,sac)
    elif b<16: u=v(8,16); camara((-1.8+1.4*u,-10.4,2.7),(0,0,2.1),43,t,sac)
    elif b<24: u=v(16,24); camara((3.4-1.2*u,-7.6,1.2),(.1,0,1.6),41,t,sac)
    elif b<28: camara((.5,-7.4,2.5),(0,0,1.15),48,t,sac)
    elif b<36: u=v(28,36); camara((-3.0+2.4*u,-10.6,3.7),(0,0,1.8),46,t,sac)
    elif b<44: u=v(36,44); camara((5.4,-7.4+1.2*u,1.7),(0,.9,1.4),42,t,sac)
    elif b<48: camara((0,-9.2,1.1),(0,0,2.1),43,t,sac)
    elif b<52: u=v(48,52); camara((2.2-.6*u,-6.2,1.9),(.95,.6,1.35),45,t,sac)
    elif b<56: u=v(52,56); camara((-.5,-8.6,1.6),(0,0,1.6),46,t,sac)
    elif b<64: u=v(56,64); camara((-4.6+1.6*u,-8.4,2.2),(0,0,1.6),43,t,sac)
    elif b<72: u=v(64,72); camara((2.6-2.2*u,-10.6,3.2),(0,0,1.9),44,t,sac)
    elif b<76.5: u=v(72,76.5); camara((0,-8.4+.6*u,1.4),(0,0,1.55),46,t,sac)
    elif b<78.6: u=v(76.5,78.6); camara((.8,-9.6,2.4),(0,.5,2.0),43,t,sac)
    else: u=ss(v(78.6,82)); camara((.8-.8*u,-10.4-3.0*u,2.8+1.0*u),(0,.6,2.4+.7*u),42,t,sac)
def RUY(y): return -y
if __name__=='__main__': corre(pinta)
