from n6 import *
U=J('fab2'); B=U['B']; q=random.Random(7); SP=1.75; r=.62
OR='es br jp fr in it kr de id ar gb mx se ca tr gr ng au ch co cn za ke us'.split(); NC=24
PS_=U['paso']; PASO=PS_+[32]                                                          # tiempos en que la cinta llega (24 pasos por vuelta)
def cinta(b):
    """índice de paso, posición suave, cuánto hace del paso y cuánto falta"""
    n=max(k for k,x in enumerate(PS_) if x<=b+1e-6); L=PASO[n+1]-PASO[n]; u=b-(PASO[n+1]-.86); return n,n+ss(u/.62),b-PASO[n],PASO[n+1]-b
esq=lambda s:5.2-s*SP
cielo('#bfeaff','#fff3da',.75)
am,ro_,az,cr,vi=mat('#ffc52e',.35,co=.6),mat('#ff5a5f',.35,co=.6),mat('#39b7e8',.35,co=.6),mat('#fff6e6',.45,co=.4),mat('#8a6cff',.35,co=.6); gris=mat('#3a4258',.4,me=.3,co=.3); goma=mat('#2f3547',.7,bump=.2,esc=20); plata=mat('#dfe6ee',.22,me=.85)
for i in range(-8,9):
    for j in range(-10,8): caja(i*1.6,j*1.6,-1.0,1.58,1.58,.2,mat('#ffe3c2' if (i+j)%2 else '#ffd0b0',.35,co=.5),None,.03)
caja(0,11,11,40,.4,26,mat('#7fd3e8',.8),None,.02); [caja(s*13,0,11,.4,34,26,mat('#86d6ea',.8),None,.02) for s in(-1,1)]; [caja(s*12.7,y,11,.2,.5,26,mat('#92def0',.8),None,.02) for s in(-1,1) for y in range(-9,11,2)];
[caja(x,10.75,11,.5,.2,26,mat('#92def0',.8),None,.02) for x in range(-18,19,2)]
for o_ in list(S.collection.objects):
    if o_.type=='MESH' and abs(o_.location.z-11)<.01: o_.visible_shadow=False; o_.visible_diffuse=False
def eng(x,y,z,R,m,p=None,n=10):
    v=vac(x,y,z,p); k=vac(0,0,0,v); o=torno([(R,-.12),(R,.12)],m,k,n=n*6,on=lambda a,j:.16*(1 if math.sin(a*n)>0 else 0)); o2=torno([(R*.55,-.16),(R*.55,.16)],cr,k,n=30); esf(0,0,.16,R*.2,m,k,n=16); v.rotation_euler=(math.pi/2,0,0); return k
EN=[(eng(-3.4,10.4,8.2,1.7,am),1),(eng(-1.1,10.4,9.9,1.1,ro_),-1.5),(eng(3.5,10.4,8.8,1.9,vi),-1),(eng(1.0,10.4,6.7,1.0,az),1.6)]
for s in(-1,1):
    for k in range(3): tubo([(s*(3.2+k*.5),10.2,-1),(s*(3.2+k*.5),10.2,3.+k),(s*(4.4+k*.5),9.8,4.2+k),(s*9,9.8,4.2+k)],.17,(am,ro_,az)[k],None)
# cinta
caja(0,.55,-.36,1.75,16.3,.42,az,None,.08); LIS=[caja(0,0,0,1.5,.10,.05,mat('#4a5470',.6),None,.01) for _ in range(24)]; caja(0,.55,-.15,1.52,16.3,.10,goma,None,.02)
for s in(-1,1): caja(s*.86,.55,-.06,.16,16.3,.26,cr,None,.05); BO_=[esf(s*.86,y*.875-10,.09,.055,emi('#ffd84a',2.5),None,n=10) for y in range(3,22)]
PO=vac(0,0,0)
def portico(y,m,alto=3.3):
    for s in(-1,1): caja(s*1.28,y,alto/2-.5,.34,.6,alto+1,m,PO,.1); esf(s*1.28,y,alto+.12,.24,am,PO,n=18)
    caja(0,y,alto-.1,3.0,.7,.62,m,PO,.12); [caja(-1.1+.55*k,y-.36,alto-.1,.26,.03,.40,mat('#2b2f3f' if k%2 else '#ffd84a',.5),PO,.01) for k in range(5)]
portico(esq(2),ro_); portico(esq(4),vi)
def cab(y,f): g=vac(0,y,0); torno([(.17,0),(.17,4.2)],plata,g,0,0,.42,n=24); f(g); return g
def pren(g): torno([(.52,.02),(.80,.10),(.84,.30),(.60,.46),(.25,.50)],am,g,n=48); torno([(.30,0),(.50,.0),(.52,.03)],goma,g,n=40)
def campa(g): torno([(.82,-1.30),(.86,-1.26),(.84,-.55),(.64,-.12),(.25,.05),(.2,.42)],mat('#5fe0c0',.25,co=.9),g,n=48,tapa=False); torno([(.87,-1.30),(.90,-1.22),(.87,-1.14)],am,g,n=48,tapa=False); texto3('?',0,-.86,-.72,.62,cr,g,.04)
PR,CA=cab(esq(2),pren),cab(esq(4),campa)
TU=vac(0,esq(0),0); torno([(.86,2.0),(.90,2.1),(.86,2.2),(.80,2.2),(.80,7.5)],mat('#7fe08a',.3,co=.8),TU,n=48,tapa=False); torno([(.94,1.96),(.98,2.1),(.94,2.24)],cr,TU,n=48,tapa=False)
SA=vac(0,esq(7),0); caja(0,0,-.06,1.3,1.2,.10,ro_,SA,.05); LAM=[]                       # trampolín
for s in(-1,1): m,b=emimat('#ff2a2a',1.); esf(s*1.28,esq(4)-.1,3.78,.20,m,PO,n=20); LAM.append(b)
BLA_=mat('#ffffff',.3,co=.7); BLK=[esf(0,0,-90,1,BLA_,None,n=64) for _ in range(9)]
# gradas, sitios y trampillas
SI=[]
for fila in range(3):
    for j in range(4):
        for s in(-1,1): SI.append((s*(2.35+fila*1.24),-6.5+j*1.62+.4*(fila%2),-.90+fila*.55))
q.shuffle(SI); SI.sort(key=lambda p:abs(p[0])+.8*q.random()); GR=[]
for s in(-1,1):
    for f in range(3): GR.append((caja(s*(2.35+f*1.24),-3.9,-.88+f*.275,1.22,7.4,.10+f*.55,(cr,az,ro_)[f],None,.05),-.88+f*.275,f))
    caja(s*3.6,-3.9,-.895,3.9,7.6,.02,mat('#0d0b18',.9),None,0); [caja(s*3.6+k*1.98,-3.9,-.88,.10,7.8,.04,mat('#ffd84a',.5),None,.01) for k in(-1,1)]; [caja(s*3.6,-3.9+k*3.85,-.88,3.9,.10,.04,mat('#ffd84a',.5),None,.01) for k in(-1,1)]
# botón gigante
YB=-9.7; BT=vac(0,YB,-.9); torno([(1.75,0),(1.80,.12),(1.62,.34),(1.45,.40)],mat('#ffd02e',.3,co=.8),BT,n=64); torno([(1.47,.38),(1.43,.46),(1.28,.46)],plata,BT,n=64,tapa=False)
for k in range(12):
    a=k*math.pi/6; o=caja(1.70*math.cos(a),1.70*math.sin(a),.20,.10,.42,.20,mat('#23263a',.5),BT,.02,rz=a+.0); o.rotation_euler=(0,-.55,a) if 0 else (0,0,a)
MB_,mb=emimat('#ff2436',.35); BO2=torno([(1.24,-.30),(1.26,.22),(1.12,.46),(.72,.60),(.02,.66)],MB_,vac(0,0,.42,BT),n=64); BP=BO2.parent; CB_=Pais('us',1.0); 
P1=[pais(c,r) for c in OR]; P2=[pais(OR[j],r) for j in range(7)]
CB_.cu.data.materials[0]=MB_; CB_.fuera(); CB_.g.location=(0,0,-900)
CH=[Conf(26,CO6,k,.07) for k in range(2)]; CG=Conf(190,CO6,9,.12); m_,AE=emimat('#fff27a',6.); ANI=torno([(.97,-.015),(1.03,-.015),(1.03,.015),(.97,.015)],m_,None,n=72,tapa=False)
area(-5,-8,9,0,-1,.5,900,6,(1,.95,.88)); area(6,-3,7,0,0,.5,420,5,(.85,.93,1)); area(-3,-17,6,0,-9,0,520,4,(1,.96,.9)); LR=area(0,-6,7,0,0,1,0,4,(1,.15,.1))
W_=2*math.pi/10
def hun(b): return ss(b/.22)*math.exp(-2.6*max(0,b-.30)) if b<6 else 0
def vuelo_us(b):
    """el último: salta en 27, desaparece por arriba y cae en el botón en 32=0"""
    u=(b-27)/5.; y=esq(7)+(YB-esq(7))*ss(u*1.05); return y,(6.4*4*u*(1-u))+.18*u
def pinta(t):
    t=t%10.; b=t/B; n,S_,dp,fp=cinta(b); f1=max(0,1-fp/.24); baja=cl(f1)**2 if fp<.24 else 0; arr=1-ss((dp-.06)/.34); d=max(baja,arr)
    PR.location.z=2.55-(2.55-r*2+.05)*d; CA.location.z=2.75-(2.75-r*2-.05)*d
    for j,o in enumerate(LIS): y=8.9-((j*.875+S_*SP)%21.0); o.location=(0,y,-.09 if -7.5<y<8.6 else -900)
    for (g,v) in EN: g.rotation_euler=(0,0,(n+ss((b-(PASO[n+1]-.86))/.62))*2*math.pi/10*(1 if v>0 else -1))
    al=b>=19; 
    for x in LAM: bri(x,8*(int(b)%2==0) if al else .3)
    LR.data.energy=620*(int(b)%2==0) if al else 0
    for o in BLK: lejos(o)
    nb=0; us=set()
    # trampilla: las gradas se hunden al pulsar y vuelven
    hu=ss((b-.02)/.35)*(1-ss((b-1.05)/.5))
    for o,z,f in GR: o.location.z=z-2.2*hu
    def viva(P,j,bl,Sl,c):
        """persona j en el tiempo local bl y posición de cinta Sl"""
        s=Sl-(j-7); fa=j*1.7; te=PASO[j] if j<24 else 0
        if j==23 and bl>=27:
            if bl<32: y,h=vuelo_us(bl); u=bl-27; giro=2*math.pi*2*ss((u-.4)/4.) ; P.pon((0,y),t,z0=h,apl=-.10*(1-abs(u/5-.5)*2),incl=0,gira=0,cab=-giro,sm=.6 if bl<30.5 else 1,op=.9,cej=(.9,0) if bl<30 else (.2,-.6),ojo=1.25,fase=fa); return
            g=bl-32; ap=.55*math.exp(-4.2*max(0,g-.22))*math.cos(max(0,g-.22)*8)*ss(g/.22)-.10*(1-ss(g/.12)); u=cl((g-.80)/1.1); zb=.18-.55*hun(g)
            P.pon((4.6*u,YB-1.6*u),t,z0=zb-.9*u*u,salta=2.6*4*u*(1-u) if u>0 else 0,apl=ap if u<=0 else 0,incl=5.5*u,sm=1,op=.9,cej=(.6,-.3),ojo=1.1-.2*ap,fase=fa); return
        if bl>=te and s>=7-1e-6:
            X=SI[j]; u=(bl-te)/1.6
            if bl>=32:                                                                   # se abre el suelo
                g=(bl-32)*B; z=X[2]-(0 if g<.05 else 52*(g-.05)**2); P.pon(X[:2],t,z0=z,gira=0,mira=(0,-1),op=1,sm=-.5,cej=(1,.25),ojo=1.35,fase=fa,incl=.5*(g*6)*(1 if j%2 else -1)*(g>.05),apl=-.10*(g>.05)); return
            if u<1 and 6<=(bl%32)<12: P.fuera(); P.g.location=(0,0,-900); return
            if u<1: P.pon((X[0]*u,esq(7)+(X[1]-esq(7))*u),t,z0=X[2]*u,salta=2.7*4*u*(1-u),incl=6.283*u*(1 if X[0]>0 else -1),op=.9,sm=.9,cej=(.9,0),ojo=1.2,fase=fa); return
            g=bl-te-1.6; h=abs(math.sin(math.pi*bl/2)); gr=(j%2==int(bl/2)%2)
            kw=dict(salta=.32*h*gr,gira=(-.55 if X[0]>0 else .55),mira=(0,.1),op=.45*gr*h,sm=1,cej=(.7,0),ojo=1.1,incl=.14*math.sin(math.pi*bl/2+j)*gr)
            if bl>=27.2:                                                                 # todos siguen con la mirada al último
                y,z=vuelo_us(bl); up=cl((z-1.5)/3); kw=dict(salta=.04*abs(math.sin(W_*32*t+j)),gira=(-.75 if X[0]>0 else .75)*(1-.5*up),mira=((-.6 if X[0]>0 else .6),up*1.0-.1),op=.5+.4*(bl>30.6),sm=-.2 if bl>30.2 else .3,cej=(1,.2 if bl>30.2 else 0),ojo=1.25,incl=0)
            P.pon(X[:2],t,z0=X[2],apl=.28*math.exp(-6*g)*math.cos(g*10) if g<1.5 else 0,fase=fa,**kw); return
        e=(bl-PASO[int(cl(j-3,0,23))]) if j>=3 else (bl+32-PASO[21+j] if bl<8 else 9); e=max(0,s-4)
        if s<4-1e-3:                                                                      # aún sin cara: bola con bandera
            y=esq(s); P.fuera(); a=apl_(s,dp); P.g.location=(0,y,r*(1-a)); P.g.scale=(r*(1+a*.5),)*2+(r*(1-a),); P.cara.location=(0,0,-80); P.g.rotation_euler=(0,0,0); P.h.rotation_euler=(0,0,0); return
        P.cara.location=(0,0,0); P.pon((0,esq(min(s,7))),t,apl=apl_(s,dp),fase=fa,gira=.45*math.sin(fa)*cl(e-.6),mira=(.5*math.sin(W_*4*t+j),0) if b<27.6 else (0,.9),sm=.85,op=.6*math.exp(-2.*e),cej=(.6+.4*math.exp(-3*e),0),ojo=1.05+.25*math.exp(-3*e))
    def apl_(s,dp): k=round(s); return .30*math.exp(-5.5*dp*1.0)*math.cos(dp*8) if abs(s-k)<1e-3 and k in(0,2,4) else 0
    usado1,usado2=set(),set()
    for j in range(NC):
        lim=1.9 if j==23 else 1.02
        if b<lim: viva(P1[j],j,b+32,S_+24,1); usado1.add(j)
    for c in(0,-1):
        for j in range(NC):
            Sl=S_+24*c; s=Sl-(j-7)
            if s<-.98: continue
            if s<2-1e-6:                                                                  # bola en blanco
                if s<0: u=s+1; z=4.4*(1-ss((u-.05)/.0001)*0)*(1-cl((u-.30)/.70)**2); y=esq(0)
                else: z,y=0,esq(s)
                if nb<9: a=apl_(s,dp); BLK[nb].location=(0,y,z+r*(1-a)); BLK[nb].scale=(r*(1+a*.5),)*2+(r*(1-a),); nb+=1
                continue
            if c==0 and j not in usado1: viva(P1[j],j,b,Sl,0); usado1.add(j)
            elif j<7 and j not in usado2: viva(P2[j],j,b+32*c,Sl,c); usado2.add(j)
    for j in range(NC):
        if j not in usado1: P1[j].fuera()
    for j in range(7):
        if j not in usado2: P2[j].fuera()
    for j,st_ in enumerate((2,4)): CH[j].pon(t,PASO[n]*B,(0,esq(st_)-.3,.9),.42,.9,dur=.9)
    # botón
    pu=hun(b); BP.location.z=.42-.55*pu; bri(mb,.25+1.5*math.exp(-3*b)+(.9*(int(b)%2==0) if al else 0)); g=t
    if g<.7: R_=1.6+9*eo(g/.7); ANI.location=(0,YB,-.75); ANI.scale=(R_,R_,2); bri(AE,8*(1-g/.7)**2)
    else: lejos(ANI)
    CG.pon(t,0,(0,YB,.2),.95,2.6,suelo=-.85,dur=3.4)
    sac=.035*pul([x*B for x in PS_],t,11)+vib(t,[(0,.30)]); v=lambda a,z:(b-a)/(z-a); y2,y4=esq(2),esq(4)
    if b<2.2 or b>=27.5: u=b if b<2.2 else b-32; y,h=vuelo_us(b) if b>=27.5 else (YB,.6); k=ss((h-2.2)/4.5)*(b>=27.5); camara((.9+.16*u,-18.4+.30*u,3.1+.4*k),(0,-6.6,1.35+1.2*k),51-5*k,t,sac)
    elif b<6: u=v(2.2,6); camara((3.9-.7*u,y2-3.0,2.0),(0,y2+.05,.95),36+3*u,t,sac)
    elif b<12: u=v(6,12); camara((.7-1.3*u,y4-4.7,3.0),(0,y4+.1,.95),39,t,sac)
    elif b<18: u=v(12,18); camara((3.6-2.6*u,-13.2,5.6),(0,-2.2,.7),45,t,sac)
    elif b<22: u=v(18,22); camara((-3.6+1.4*u,-14.6,2.5),(-.1,-4.6,1.0),42,t,sac)
    else: u=v(22,27.5); camara((-2.6+3.6*ss(u),-17.2-.4*u,5.2-1.6*u),(0,-4.8,1.0),50,t,sac)
if __name__=='__main__': corre(pinta)
