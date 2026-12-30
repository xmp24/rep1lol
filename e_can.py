from n6 import *
U=J('can'); B=U['B']; NO=[tuple(x) for x in U['n']]; q=random.Random(11); r=.60; G=15.
OR='br jp es us fr de it mx gb in kr ca ar se tr za gr au ch no pt co eg nl pe th fi cl ke ie vn ma jm no dk be ng pl nz ph hu ec cu ro uy gh cz my pk at eg pa ge ve hr sk np do cr tn kz mg'.split()
SEQ=[OR[i%len(OR)] for i in range(len(NO))]; last=len(NO)-1; SEQ[-1]='mundo'
T_=[t for t,_ in NO]
# recorrido: zigzag que baja; la bola siempre mira a cámara
PT=[]; z=0.; lado=1
for i,(t,p) in enumerate(NO):
    dt=(T_[i]-T_[i-1]) if i else 0
    b=t/B
    if 48<=b<52: k=int(round((b-48)*4)); x=-1.9+3.8*(k%8)/7 if k<8 else 1.9-3.8*(k%8)/7; z-=.52; y=0
    else: lado=-lado; x=lado*(.55+.75*min(1,dt/B)+.45*q.random()); x=cl(x,-1.75,1.75); z-=.85+.95*min(2,dt/B)*.8; y=.45*math.sin(i*1.3)
    if i==last: x,y=0,0; z-=2.2
    PT.append((x,y,z))
CTR=PT
def bola_en(t):
    i,d=ult(T_,t)
    if i<0: g=T_[0]-t; return (PT[0][0],PT[0][1],PT[0][2]+3*g),-1,0
    if i>=last: return PT[last],last,d
    a,c=PT[i],PT[i+1]; D_=T_[i+1]-T_[i]; u=d/D_; dz=c[2]-a[2]; g=max(G,2*(abs(dz)+.35+1.5*D_)/D_**2*.9 if D_<.3 else G); v=(dz+g/2*D_*D_)/D_; return (a[0]+(c[0]-a[0])*u,a[1]+(c[1]-a[1])*u,a[2]+v*d-g/2*d*d),i,d
cielo('#4fb2ff','#ffcbe6',1.0)
ZF=PT[-1][2]
# almohadillas-tambor con su bandera
PAD=[]; RB=[mat(c,.3,co=.8) for c in CO6]
for i,(x,y,z) in enumerate(PT[:-1]):
    g=vac(x,y,z); b=NO[i][0]/B; ch=48<=b<52; R=.84 if not ch else .52
    k=vac(0,0,0,g); k.scale=(R,)*3; cu=torno([(.74,-.46),(.98,-.34),(1.07,-.16),(1.07,-.03),(1.0,.0)],RB[NO[i][1]%6],k,n=44); cu.rotation_euler=(math.radians(38),0,0); aro=torno([(.93,-.01),(.97,.05),(1.05,.04),(1.06,-.02)],mat('#fffaf0',.3,co=.7),k,n=44,tapa=False); aro.rotation_euler=(math.radians(38),0,0); m,e=emimat('#ffffff',.0)
    fb=bandera(f'fl/{SEQ[i]}.png'); bs=next(n for n in fb.node_tree.nodes if n.type=='BSDF_PRINCIPLED'); im=next(n for n in fb.node_tree.nodes if n.type=='TEX_IMAGE'); fb.node_tree.links.new(im.outputs[0],bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value=.1
    N_=40; o=malla([(0,-.045,0)]+[(.95*math.cos(a),-.02,.95*math.sin(a)) for a in [2*math.pi*h/N_ for h in range(N_)]],[(0,1+h,1+(h+1)%N_) for h in range(N_)],fb,k,True); o.rotation_euler=(math.radians(-52),0,0)
    an=torno([(.985,-.012),(1.015,-.012),(1.015,.012),(.985,.012)],m,None,n=48,tapa=False); PAD.append((g,k,bs,an,e))
# nubes, globos, colinas flotantes
DEC=[]
nn=int(-ZF/3.2)+10
for i in range(nn):
    zz=5-i*3.2+q.uniform(-1,1); s=1 if i%2 else -1
    N=nube(s*q.uniform(3.4,7.),q.uniform(5,12),zz,q.uniform(1.,2.),None,i); DEC.append((N,q.uniform(0,6),.10))
    if i%3==0:
        g=vac(-s*q.uniform(3.6,5.),q.uniform(4,7),zz+1.2); c1,c2=RB[i%6],mat('#fff7e8',.5,co=.4)
        for k in range(12): a=k*math.pi/6; esf(.42*math.cos(a),.42*math.sin(a),0,.86,c1 if k%2 else c2,g,(.62,.62,1.12),18)
        caja(0,0,-1.75,.46,.46,.36,mat('#a9693a',.7,bump=.5,esc=20),g,.05); [tubo([(sx*.2,sy*.2,-1.55),(sx*.5,sy*.5,-.75)],.02,c2,g) for sx in(-1,1) for sy in(-1,1)]; DEC.append(([g],q.uniform(0,6),.25))
    if i%4==2:
        g=vac(-s*3.9,6.5,zz-.6); torno([(.05,-1.5),(.7,-.8),(1.25,-.15),(1.3,.05),(.02,.12)],mat('#b98055',.9,bump=.8,esc=4),g,n=26,on=lambda a,j:.08*math.sin(a*5+j)); torno([(1.32,-.05),(1.36,.08),(.9,.22),(.02,.26)],mat('#6fd05a',.9,bump=.5,esc=9),g,n=26); arbol(.2,0,1.5,'#ff9ac0' if i%8==2 else '#58b84a',g,i,.2); DEC.append(([g],q.uniform(0,6),.18))
D0=[[tuple(o.location) for o in L] for L,_,_ in DEC]
# público abajo: todos los países en una isla y la gran batuta final
BAS=vac(0,0,ZF); torno([(1.2,-6),(4.6,-2.2),(7.2,-.6),(7.5,-.25)],mat('#b98055',.9,bump=.8,esc=2),BAS,n=60,on=lambda a,j:.05*math.sin(a*7+j)); torno([(7.5,-.3),(7.6,-.12),(7.2,-.02),(.02,0)],mat('#6fd05a',.95,bump=.6,esc=6),BAS,n=60)
torno([(1.75,-.35),(2.0,-.2),(2.0,.02),(1.8,.10)],mat('#ff4d7d',.3,co=.8),BAS,0,0,0,n=60); TA=torno([(1.8,.0),(1.78,.12),(.02,.13)],mat('#fff6e2',.5),BAS,n=60)
PB=[]
for i,c in enumerate(OR[1:40]):
    a=2*math.pi*(i%13+.5*(i//13))/13; R=2.75+1.25*(i//13); P=pais(c,.52); PB.append((P,(R*math.cos(a)*1.0,R*math.sin(a)*.9-.4),i))
H1=Pais('br',r); ORO=mat('#ffc22e',.22,me=.75,co=.5,em=.12); CZ=vac(0,0,.0,H1.h); torno([(.66,.74),(.72,1.02),(.70,1.04),(.62,.78)],ORO,CZ,n=40,tapa=False); [torno([(.13,0),(.01,.34)],ORO,CZ,.70*math.cos(a),.70*math.sin(a),1.0,n=10) for a in [k*1.0472 for k in range(6)]]; [esf(.70*math.cos(a),.70*math.sin(a),1.36,.07,mat(CO6[k],.2,co=1,em=.3),CZ,n=12) for k,a in enumerate([k*1.0472 for k in range(6)])]
MB={c:bandera(f'fl/{c}.png') for c in set(SEQ) if c!='mundo'}
mt=mat('#2a8fe8',.35,co=.5)
TIE=vac(0,0,-90)
ES=[esf(0,0,-900,.05,emi(CO6[i%6],3),None,n=8) for i in range(60)]
CF=Conf(170,CO6,5,.12)
sl=sol(.75,-.5,3.4,(1,.95,.86),.12); LL=vac(); area(-3.5,-7,3.5,0,0,0,420,5,(1,.95,.95),LL)
def zcam(t):
    s=0;w=0
    for k in range(-9,10): tt=t+.10*k; g=math.exp(-(k/5)**2); s+=g*bola_en(max(T_[0],min(tt,T_[-1])))[0][2]; w+=g
    return s/w
def pinta(t):
    b=t/B; (x,y,z),i,d=bola_en(t); im=max(0,i)
    for k,(g,s,bs,an,e) in enumerate(PAD):
        v=abs(PT[k][2]-z)<11; 
        if not v: g.location.z=PT[k][2]-900; lejos(an); continue
        td=t-T_[k]; h=math.exp(-7*td) if td>=0 else 0; en=ss((T_[k]-t)/.5+0) ; ap=cl((t-(T_[k]-2.6))/.35) if T_[k]>1.5 else 1; po=mue(ap*.6,2.2,6) if ap<1 else 1
        g.location=(PT[k][0],PT[k][1],PT[k][2]-.20*h*math.cos(td*22)); g.scale=(max(.01,po),)*3; bs.inputs['Emission Strength'].default_value=.10+2.2*h
        if 0<=td<.55: u=td/.55; R=.8+.85*eo(u); an.location=(PT[k][0],PT[k][1]-.1,PT[k][2]-.05); an.rotation_euler=(.66,0,0); an.scale=(R,R,1.6*(1-u)+.05); bri(e,5*(1-u)**2,CO6[NO[k][1]%6])
        else: lejos(an)
    c=SEQ[im]; fin=i>=last
    H1.cu.data.materials[0]=MB[c] if c!='mundo' else ORO
    CZ.scale=(1,)*3 if fin else (.0001,)*3
    # giro: una vuelta en los botes largos
    nx=(T_[i+1]-T_[i]) if 0<=i<last else 1; u=d/nx if i>=0 else 0; dx=(PT[i+1][0]-PT[i][0]) if 0<=i<last else 0
    gir=6.283*ss(u)*(1 if dx>0 else -1) if nx>B*1.6 else dx*.10*math.sin(math.pi*u)
    vel=abs(u-.45); st=.10*vel*(nx>.2); ap=.34*math.exp(-22*d) if i>=0 else -.06
    E_=[dict(sm=1,op=.75,cej=(.8,0),ojo=1.1),dict(sm=.9,op=.15,cej=(.5,0),ojo=1.),dict(sm=.2,op=.7,cej=(1,.1),ojo=1.25),dict(sm=.9,op=.0,cej=(.3,-.25),ojo=.85)][(im*7)%4]
    if 48<=b<52: E_=dict(sm=-.2,op=.9,cej=(1,.3),ojo=1.35)
    if fin: 
        g=t-T_[last]; H1.r=.95; H1.pon((0,0),t,z0=ZF+.12+(.0),salta=(1.0*abs(math.sin(math.pi*(b-68)))) if b<72 else 0,apl=.3*math.exp(-14*g),sm=1,op=.9,cej=(.8,0),ojo=1.15,incl=.2*math.sin(math.pi*b))
    else: H1.pon((x,y),t,z0=z+.0-0*H1.r,salta=0,apl=ap-st,incl=gir,mira=(cl(dx*.35),-.75),**E_)
    for j,o in enumerate(ES):                                                            # chispas del bote
        k=im-(j//20); 
        if k<0 or i<0: lejos(o); continue
        g=t-T_[k]; a=j*2.399
        if 0<=g<.5 and k<last: s=2.2*(1-math.exp(-4*g)); o.location=(PT[k][0]+math.cos(a)*s*.55,PT[k][1]-.3+math.sin(a)*s*.25,PT[k][2]+.1+(.4+.6*((j*7)%5)/5)*s*1.0-3.5*g*g); o.scale=(.055*(1-g/.5),)*3
        else: o.location=(0,0,-900)
    zc=zcam(t)
    for (L,f,am_),P0 in zip(DEC,D0):
        for o,p in zip(L,P0): o.location.z=p[2]+am_*math.sin(t*1.1+f); o.location.x=p[0]+am_*.6*math.sin(t*.6+f)
    for P,(px,py),k in PB:
        if z>ZF+16: P.g.location=(0,0,-900); continue
        h=abs(math.sin(math.pi*b)) if k%2==int(b)%2 or fin else 0; P.pon((px,py),t,z0=ZF+.28*(k//13)*0,salta=(.25+.5*fin)*h,apl=.12*(1-h)*fin,mira=(0,cl((z-ZF)*.15,-1,1)),sm=1,op=.8 if fin else .25*h,cej=(.8,0),ojo=1.1,fase=k,incl=.12*math.sin(math.pi*b+k),gira=-px*.10)
    CF.pon(t,T_[last],(0,0,ZF+.3),1.,3.2,suelo=ZF+.03)
    LL.location=(0,0,zc)
    ph=pul(T_,t,9)*.02
    w=ss((b-52)/2)*(1-ss((b-66)/2)); 
    if b<1.2 and 0: pass
    ant=1.9 if b<48 else 1.2
    if not fin and b<66.5: camara((.9*math.sin(b*.22),-8.4-1.8*w-(1.2 if 48<=b<52 else 0),zc+.9),(0.0+.12*x,0,zc-ant*.5),46,t,ph)
    else: v=ss((b-66.2)/2.2); zc2=zc*(1-v)+(ZF+1.0)*v; camara((.9*math.sin(b*.22)*(1-v),-8.4-3.0*v,zc2+.9+4.7*v),(.12*x*(1-v),.6*v,zc2-ant*.5*(1-v)-.35*v),46+3*v,t,ph+vib(t,[(T_[last],.2)]))
if __name__=='__main__': corre(pinta)
