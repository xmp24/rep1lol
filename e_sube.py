from mates import *
VOZF='/home/claude/cortos/vo.json'
VOZ=[('b0','N',.05),('b1','FR',1.10),('b2','RU',2.75),('b3','N',4.35),('b4','RU',7.35),('b5','US',8.30),('b6','N',10.75),('b7','MX',13.65),('b8','RU',15.30),('b9','RU',16.95),('b10','MX',19.25)]
CORTES=[2.65,4.25,7.25,8.2,13.55,15.2,16.35,19.1,20.3]; DUR=21.1
L=2.75; HF=1.02; TH0=math.asin(HF*.86/L)      # medio largo, alto del eje y ángulo de reposo (Rusia abajo a la izquierda)
AF,AE,AU_,AM=2.35,5.75,9.75,16.45                 # caídas: Francia, Europa, USA, México
EU=[('DE',.36,1.60,.02),('ES',.38,2.10,-.05),('IT',.33,2.50,.10),('GB',.32,1.95,.62),('SE',.35,2.42,.66),('PL',.30,1.50,.60),('GR',.27,2.18,1.12)]
VUELVE_=20.55
def ang(t):
    """ángulo de la tabla: + = Rusia abajo"""
    a=TH0; a-=.012*mue(t-AF,4,6); a-=.03*mue(t-AE-.35,3,4)
    a-=(TH0*.62)*(mue(t-AU_,1.4,2.6) if t>AU_ else 0)+(.012*math.sin(t*9) if AU_+.8<t<AM else 0)
    if t>AM: a=TH0*.36-(TH0*1.36)*min(1.06,1.25*eo((t-AM)/.22)-.25*ss((t-AM-.2)/.3))
    if t>VUELVE_: a=-TH0+2*TH0*eo((t-VUELVE_)/.16)
    return a
def en(t,x,r,dz=0):
    """punto apoyado en la tabla a distancia x del eje (x>0 derecha)"""
    a=ang(t); c,s=math.cos(a),math.sin(a); n=r+.09+dz; return x*c-n*s*1.,HF+x*s*1.+n*c
def cayendo(t,T,z1,h=6.5,d=.62): u=(t-T)/d; return z1+h*(u*u) if u<0 else z1
def apl(t,T,k=.24): u=t-T; return 1-k*math.exp(-7*u)*math.cos(u*21) if u>0 else 1.08
def cam(t):
    i,q=corta(t,[(0,)]+[(c,) for c in CORTES]); s=.06*vib(t,[(AF,.35),(AE+.05,.5),(AE+.3,.6),(AU_,1.3),(AM,1.6)]); zr=rusia(t)[1]
    p,o,l=[((0,-13.6+.35*q,1.9),(0,0,2.25),72),((-1.9,-6.6+.15*q,1.0),(-2.2,0,1.25),64),((.35,-14.2+.3*q,2.0),(.25,0,2.55),70),((-1.9,-6.2+.15*q,1.0),(-2.2,0,1.25),66),((0,-14.0+.2*q,1.9),(0,0,2.5),68),((2.6+.1*q,-8.2+.2*q,1.2),(2.7,0,1.85),52),((-1.95,-5.6+.2*q,1.25),(-2.25,0,1.55),64),((-.3,-13.5,1.6+.25*min(7,max(0,zr-2))),(-.35,0,2.6+(zr-2.6)*.93*ss((t-16.4)/.2)),62),((2.0,-6.8+.25*q,1.35),(2.1,0,1.45),58),((0,-13.6,1.9),(0,0,2.25),72)][i]
    if i==7: p,o,l=(-.5,-13.8,2.0+.55*max(0,zr-3)),(-1.2,0,max(2.5,zr-.3)),58
    return (p[0],p[1],p[2]+s),(o[0],o[1],o[2]+s),l
RR=1.02
def rusia(t):
    if t<AM+.10: x,z=en(t,-2.22,RR); return x,z
    if t<VUELVE_: u=t-AM-.10; x0,z0=en(AM+.10,-2.22,RR); return x0+.45*min(u,2.2),z0+13.5*u-1.9*u*u if u<2.7 else 60
    x,z=en(max(t,VUELVE_),-2.22,RR); return x,z
def CH(t):
    D={}; x,z=rusia(t); a=ang(t); s=1+.012*math.sin(t*2.2) if t<AM else 1.; s*=apl(t,VUELVE_,.16) if t>VUELVE_ else 1
    if t>VUELVE_-.32 and t<VUELVE_: x,z=en(VUELVE_,-2.22,RR)[0],3.0+30*(VUELVE_-t)
    D['RU']=((x,0,z-RR*(1-s)),(RR/s**.5,RR/s**.5,RR*s),-a*.8 if t<AM+.1 else -a*0+(t-AM)*2.6 if t<19 else 0)
    def en_t(c,r,xx,dz,T,h=6.5,d=.62,x0=None):
        if t<T-d: return
        X,Zz=en(t,xx,r,dz); k=apl(t,T); 
        if t<T: X0,Z0=en(T,xx,r,dz); u=(T-t)/d; X,Zz=X0+(0 if x0 is None else x0*u),Z0+h*u*u
        if t>VUELVE_+.05: u=t-VUELVE_-.05; X+=(2.2+.8*math.sin(xx*7))*u; Zz+=17*u-3*u*u
        D[c]=((X,-.02*len(D),Zz-r*(1-k)),(r/k**.5,r/k**.5,r*k),-a*.8+(9*(t-VUELVE_-.05) if t>VUELVE_+.05 else 0))
    en_t('FR',.42,1.12 if t>AE-.4 else 2.1-0*.98*ss((t-4.3)/.5),0,AF,5.5,.85)
    if 4.3<t<AE+.5: X,Zz=en(t,2.1-.98*ss((t-4.4)/.6),.42); P=D['FR']; D['FR']=((X,P[0][1],Zz),P[1],P[2])
    for i,(c,r,xx,dz) in enumerate(EU): en_t(c,r,xx,dz,AE+.07*i,7,.6)
    en_t('US',.86,2.02,1.50,AU_,8,.62)
    if t>13.2:
        r=.46; 
        if t<AM-.55: u=ss((t-13.45)/.7); X=5.8-2.05*u; D['MX']=((X,-.6,r+.22*abs(math.sin(t*8))*(u<1)+.05*abs(math.sin(t*6))),(r,r,r),(1-u)*3.2+.06*math.sin(t*4))
        else:
            X1,Z1=en(max(t,AM),2.62,r,1.12); u=cl((t-AM+.55)/.55); X=3.75+(X1-3.75)*u; Zz=r+(Z1-r)*u+3.4*4*u*(1-u); k=apl(t,AM) if t>AM else 1
            if t>VUELVE_+.05: q=t-VUELVE_-.05; X+=3*q; Zz+=17*q
            D['MX']=((X,-.45,Zz-r*(1-k)),(r/k**.5,r/k**.5,r*k),-a*.8*(u>=1)-6.28*u*(u<1))
    return D
def ve(c,t): return not(c=='RU' and 18.6<t<VUELVE_-.3)
_g=lambda a,b='susto':[(0,'alucina'),(6.6,a),(10.7,'miedo'),(AM,'alucina'),(VUELVE_,b)]
GES=dict(RU=[(0,'meh'),(2.65,'duda'),(4.25,'meh'),(AU_,'sorpresa'),(10.9,'miedo'),(13.0,'listo'),(15.2,'susto'),(VUELVE_,'meh')],FR=[(0,'listo'),(2.4,'duda'),(4.25,'meh'),(AE,'susto'),(10.7,'miedo'),(AM,'alucina'),(VUELVE_,'susto')],DE=_g('listo'),ES=_g('feliz'),IT=_g('alucina'),GB=_g('listo'),SE=_g('feliz'),PL=_g('duda'),GR=_g('alucina'),US=[(0,'alucina'),(10.4,'duda'),(12.4,'enfado'),(AM,'alucina'),(VUELVE_,'susto')],MX=[(0,'feliz'),(15.8,'listo'),(AM,'sorpresa'),(18.0,'feliz'),(VUELVE_,'susto')])
def mira(c,t):
    if c=='RU': return (.5*math.sin(t*1.3),-.1) if t<2.6 else (.85,.05) if t<8 else (.85,-.35) if t<13.5 else (.9,-.1) if t<AM else (0,.6)
    if c=='MX': return (-.8,-.35) if t<AM else (-.5,-.9) if t<18.9 else (0,0)
    if c=='FR' and t<2.6: return (0,.3) if t<AF else (-.9,0)
    return (-.75,.15) if t<AM else (-.55,-.9)
def FRENTE(c,t): return (0,-1,0)
KM=[(AF,.55),(AE+.4,6.2),(AU_,16.0),(AM,18.0)]
_I=[]
def despues(cx,K,t):
    import arte as A,hud3
    if not _I: _I.extend(hud3.lineas(VOZF,VOZ))
    v=0; tt=-9
    for a,n in KM:
        if t>=a and t<VUELVE_: v+=(n-v)*eo((t-a)/.5); tt=a
    y=250
    for x,s1,s2,co,p in((290,'RUSSIA','17.1M',(1,.36,.32),1),(790,'EVERYONE ELSE',f'{v:.1f}M',(.45,1,.55) if v>17.1 else (1,.86,.35),1+.12*math.exp(-7*(t-tt)))):
        w,h,r=(440,230,34); 
        for q,c_ in((8,(.05,.04,.09,.85)),(0,(.13,.15,.30,.93))):
            cx.new_sub_path(); X0,Y0=x-w/2-q,y-h/2-q; W1,H1=w+2*q,h+2*q; cx.arc(X0+W1-r,Y0+r,r,-math.pi/2,0); cx.arc(X0+W1-r,Y0+H1-r,r,0,math.pi/2); cx.arc(X0+r,Y0+H1-r,r,math.pi/2,math.pi); cx.arc(X0+r,Y0+r,r,math.pi,1.5*math.pi); cx.close_path(); cx.set_source_rgba(*c_); cx.fill()
        hud3.rotulo(cx,A,s1,x,y-42,50,(1,1,1),1,.18); hud3.rotulo(cx,A,s2,x,y+72,112,co,p,.15)
    hud3.rotulo(cx,A,'KM²',540,y+30,54,(1,1,1),1,.2)
    if t<2.55: hud3.rotulo(cx,A,'WHO CAN LIFT RUSSIA?',540,470,84,(1,.86,.25),1+.03*math.sin(t*6),.24)
    hud3.sub(cx,A,_I,t)
