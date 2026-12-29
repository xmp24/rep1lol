"""minuto 1: tiempos, posiciones, gestos y cámaras (sin bpy)"""
from mates import *
import json,random
V=json.load(open('vo.json'))
T0=dict(a0=.05,a1=4.15,a2=5.6,a3=10.05,a4=11.45,a5=13.45,a6=15.65,a7=17.15,a8=22.85,a9=24.35,a10=25.95,a11=29.7,a12=31.15,a13=36.15,a14=38.1,a15=39.7,a16=42.35,a17=47.05,a18=49.45,a19=52.3)
FIN=60.0
L=[(k,V[k]['c'],t,V[k]['d']) for k,t in T0.items()]
try: ENV=json.load(open('env.json'))
except Exception: ENV={}
def habla(c,t):
    for k,w,a,d in L:
        if w==c and a<=t<a+d: E=ENV.get(k) or [0]; return E[min(len(E)-1,int((t-a)*30))]
    return 0.
RIV=['RU','NP','CN','ES','FI','CA','PG','CH','JP','NO','AU','IN']          # los doce
PUB=['BR','DE','IT','GR','SE','PL','KR','PK','ZA','EG','TR','NZ','VN','NG','TH','ID','PH','CO','AR','CL','PE','IE','BE','NL','PT','DK','UY','MX']
RUR=2.1; PODZ=1.10; MUG=(-2.75,1.55)
LANZ=49.32                                                                     # Rusia aterriza en la balanza
HB=1.25; LB=3.25; BY=-1.0
def sube(t): return ss((t-39.75)/1.7)
def angb(t):
    """+ = lado derecho (US) abajo"""
    a=.0; a+=.17*mue(t-43.05,1.8,5) if t>43.05 else 0
    if t>LANZ: a=.17-.50*min(1.04,1.18*eo((t-LANZ)/.10)-.18*ss((t-LANZ-.1)/.25))
    return a
def pan(t,s):
    a=angb(t); return s*LB*math.cos(a),BY,HB-s*LB*math.sin(a)+.10
def arco(t,a,b,P,Q,h):
    u=cl((t-a)/(b-a)); return P[0]+(Q[0]-P[0])*u,P[1]+(Q[1]-P[1])*u,P[2]+(Q[2]-P[2])*u+4*h*u*(1-u),u
def ap(t,T,k=.24): u=t-T; return 1-k*math.exp(-6.5*u)*math.cos(u*19) if u>0 else 1.08
def US(t):
    r=.90; R=[0,0,0]; z0=PODZ
    if t<.42: u=t/.42; return (0,1.5,PODZ+r+2.6*(1-u*u)),(r*.93,r*.93,r*1.14),(0,0,0)
    if t<22.75:
        k=ap(t,.42,.30); x,y=0,1.5; h=0
        for a in(1.2,2.0,2.62): h+=salto(t,a,.30,.34)
        for a in(6.6,8.55): h+=salto(t,a,.42,.36)
        h+=salto(t,11.5,.25,.3)+salto(t,12.1,.18,.28)
        k*=1+.02*math.sin(t*3.2); k*=1+.05*ss((t-5.6)/.2)*(1-ss((t-9.4)/.4))
        if 15.4<t<17.1: k*=.93
        rz=0
        if 9.6<t<11.4: rz=2.45*ss((t-10.2)/.35)       # se gira a mirar a Rusia
        if 11.4<=t<13.3: rz=-.75
        if 13.3<=t<15.4: rz=2.4
        if 15.4<=t<17.1: rz=.25*math.sin(t*2)
        return (x,y,z0+r*k+h),(r/k**.5,r/k**.5,r*k),(0,.05*math.sin(t*2.2)*(h==0),rz)
    if t<39.6:                                         # abrazado a la taza
        k=1+.025*math.sin(t*3.3); h=salto(t,23.0,.22,.3)+salto(t,29.75,.5,.4); e=ss((t-29.6)/.12); k*=1+.12*e*math.exp(-3*max(0,t-29.7))
        sq=.02*math.sin(t*37)*(29.7<t<31); return (MUG[0]+1.18+sq,1.15,r*k+h),(r/k**.5,r/k**.5,r*k),(0,-.10,-.35 if t<38 else .22)
    if t<42.2: k=1+.02*math.sin(t*3); return (4.6,-1.2,r*k+salto(t,41.6,.2,.3)),(r,r,r*k),(0,0,-.9)
    X,Y,Z=pan(t,1)
    if t<43.05: x,y,z,u=arco(t,42.3,43.05,(4.6,-1.2,r),(X,Y,Z+r),1.5); return (x,y,z),(r*.95,r*.95,r*1.1),(0,-6.283*ss(u),0)
    if t<LANZ:
        k=ap(t,43.05,.22)*(1+.02*math.sin(t*3)); g=1+.16*ss((t-44.6)/.5)*(1-.3*ss((t-46.9)/.4)); h=salto(t,44.0,.16,.26)+salto(t,45.05,.22,.3); r2=r*g; return (X,Y,Z+r2*k+h),(r2/k**.5,r2/k**.5,r2*k),(0,angb(t),-.45)
    q=t-LANZ; x=X-.3*q; z=2.6+19*q-1.1*q*q
    if 57.75<t<58.5: return (1.9,-2.1,.4+34*((58.5-t)/.75)**1.2),(r*.86,r*.86,r*1.25),(3.14,t*3,0)
    if t<58.5: return (x,BY+1.2*q,z),(r*.86,r*.86,r*1.25) if q<.3 else (r,r,r),(1.2*q,q*5.2,0)
    # cae de cabeza y queda clavado
    u=t-58.5; return (1.9,-2.1,.34+.05*math.sin(t*22)*math.exp(-3*u)),(r*1.05,r*1.05,r*.95),(-.22,.10*math.sin(t*3),.22)
def RUS(t):
    r=RUR; 
    if t<9.35: return None
    if t<22.7:
        u=eo((t-9.35)/1.35); x=9.5*(1-u)+3.05*u; k=1+.012*math.sin(t*2); return (x,4.35,r*k),(r,r,r*k),(0,(1-u)*3.2,-.30)
    if t<46.3: return None
    if t<48.35: u=eo((t-46.35)/1.1); x=-12.5*(1-u)-6.3*u; k=1+.012*math.sin(t*2)-.10*ss((t-48.05)/.2)*(t<48.4); return (x,BY-.1,r*k),(r/k**.5,r/k**.5,r*k),(0,-(1-u)*2.9,.55)
    X,Y,Z=pan(max(t,LANZ),-1)
    if t<LANZ: x,y,z,u=arco(t,48.35,LANZ,(-6.3,BY-.1,r),(X,Y,Z+r+.1),2.3); return (x,y,z),(r*.95,r*.95,r*1.08),(0,0,.45)
    k=ap(t,LANZ,.20)*(1+.012*math.sin(t*2)); return (X,Y,Z+r*k),(r/k**.5,r/k**.5,r*k),(0,angb(t)*.6,.35-.2*ss((t-52)/.5))
def TUV(t):
    r=.40; 
    if t<32.35: return None
    x0,y0=4.15,1.0
    u=cl((t-32.35)/.55); h=1.3*4*u*(1-u)
    for a in(36.2,36.75,37.3): h+=salto(t,a,.24,.24)
    for a in(52.35,53.4,54.7): h+=salto(t,a,.18,.24)
    k=(1+.03*math.sin(t*5))*(ap(t,32.9,.25) if u>=1 else 1); return (x0+.5*(1-u),y0+.7*(1-u),r*k+h),(r/k**.5,r/k**.5,r*k),(0,.08*math.sin(t*4),.12)
def riv(i,t):
    """los doce rivales caen en fila"""
    if not(17.1<t<22.78 or t>=22.78): return None
    x=-6.05+1.1*i; T=20.05+.10*i; r=.52+.05*((i*7)%4); y=-1.1+.35*((i*5)%3)*.6
    if RIV[i]=='RU' : r=.95; x-=.45
    if t<T-.42: return None
    if t<22.78:
        q=t-T; k=ap(t,T,.26); z=6*(q/.42)**2 if q<0 else 0; return (x,y,r*k+z+salto(t,T+.5+.05*i,.16,.25)),(r/k**.5,r/k**.5,r*k),(0,.06*math.sin(t*3+i),0)
    if RIV[i]=='RU' or t>=31.05: return None              # ya sale en grande / despejan la pista
    # semicírculo a la derecha mientras se habla de la taza
    a=.35+.17*i; X=1.6+4.9*math.cos(a)*1.0; Y=3.2+1.7*math.sin(a); k=1+.02*math.sin(t*3+i); return (X,Y,r*k),(r,r,r*k),(0,.05*math.sin(t*2.4+i*1.3),-.35)
def GBR(t):
    if not 22.78<t<31.05: return None
    r=.80; e=ss((t-26.0)/.4); k=1+.02*math.sin(t*2.8); return (3.35,-.35-.25*e,r*k),(r,r,r*k),(.10*e,-.10*e+.05*math.sin(t*2)*e,-.25)
def grada(i,t):
    """público en tres filas"""
    f=i%3; n=[9,10,9][f]; j=i//3; a=math.radians(28+124*(j+.5)/n)+.05*(f-1); R=(8.6,9.9,11.2)[f]; z=(.75,1.55,2.35)[f]; r=.60+.05*((i*5)%3); h=0; b=i*.13%.5
    if LANZ+.1<t<51.6: h=.55*abs(math.sin((t+b)*6.5))*(1-ss((t-51)/.6))
    if 12.2<t<12.21: h=0
    k=1+.022*math.sin(t*2.6+i); return (R*math.cos(a),1.0+R*math.sin(a)*.78,z+r*k+h),(r,r,r*k),(0,.04*math.sin(t*1.7+i),(math.pi/2-a)*-.55)
GES=dict(
US=[(0,'euforia'),(3.1,'feliz'),(4.4,'duda'),(5.55,'enfado'),(6.5,'euforia'),(9.45,'feliz'),(10.0,'sorpresa'),(11.4,'listo'),(12.4,'euforia'),(13.3,'miedo'),(15.4,'verguenza'),(17.1,'listo'),(22.75,'listo'),(24.3,'feliz'),(26.6,'duda'),(29.55,'susto'),(31.0,'miedo'),(38.0,'duda'),(39.6,'sorpresa'),(41.3,'listo'),(43.2,'listo'),(44.4,'euforia'),(46.9,'listo'),(48.4,'sorpresa'),(48.9,'susto'),(58.5,'mareo')],
RU=[(0,'plano'),(9.35,'meh'),(11.4,'listo'),(13.3,'meh'),(15.4,'listo'),(17.1,'meh'),(46.3,'meh'),(47.6,'listo'),(48.4,'listo'),(LANZ,'listo'),(52,'feliz'),(56,'listo')],
TV=[(0,'feliz'),(36.0,'euforia'),(37.9,'feliz'),(52.2,'feliz'),(54.3,'ternura'),(56,'ternura'),(58.5,'sorpresa')],
GB=[(0,'listo'),(29.6,'listo')])
def gesto(c,t,i=0):
    if c in GES: return GES[c]
    b=.03*(i%7)
    return [(0,['plano','meh','duda','plano','meh'][i%5]),(5.4,['plano','meh','duda'][i%3]),(9.6+b,'sorpresa'),(11.3,['listo','feliz','plano'][i%3]),(17.1,['feliz','listo'][i%2]),(29.7+b,['feliz','listo','sorpresa'][i%3]),(39.7,'sorpresa'),(41.6,['listo','duda','feliz'][i%3]),(47.0+b,'sorpresa'),(LANZ+b,'euforia'),(52.1,'feliz'),(55.9+b,'sorpresa'),(58.5+b,'susto')]
def mirada(c,t,P):
    """dirección de pupilas"""
    if c=='US':
        if 4.2<t<5.5: return (.0,.75)
        if t<9.4: return (.35*math.sin(t*1.6),0)
        if t<11.4: return (.5,.7)
        if t<13.3: return (-.7,-.2)
        if t<15.4: return (.3,.8)
        if t<17.1: return (-.75 if t<16.3 else .75,-.25)
        if t<26: return (.75,.15) if t<24.2 else (.2,.0)
        if t<29.6: return (.85,-.1)
        if t<31: return (0,.1)
        if t<39.6: return (.85,-.35)
        if t<42.3: return (-.7,.35)
        if t<LANZ: return (-.2,0) if t<46.9 else (-.95,.1)
        return (0,0) if t<58.5 else (.4*math.cos(t*7),.4*math.sin(t*7))
    if c=='RU': return (-.75,-.55) if t<22 else (.75,.0) if t<48.3 else (.9,.7) if LANZ<t<52 else (.75,-.45)
    if c=='TV': return (-.2,.35) if t<36 else (0,.1) if t<38 else (-.8,.5) if t<44 else (0,0) if t<55 else (-.4,.95)
    if c=='GB': return (-.65,.05)
    # todos siguen la acción
    F=(0,1.5) if t<9.6 else (2.7,4.5) if t<11.4 else (0,1.5) if t<17 else (0,-1) if t<22.8 else (-2,1.4) if t<31 else (4.2,1) if t<39.6 else (3,-1) if t<46.4 else (-6,-1) if t<48.4 else (3,-1)
    dx=max(-1,min(1,(F[0]-P[0])/7)); up=0 if t<LANZ else .9 if t<58.4 else -.3; return (dx*.9,up if up else -.35 if P[2]>1.3 else 0)
CORTES=[(0,),(3.1,),(5.5,),(9.45,),(11.4,),(13.3,),(15.4,),(17.1,),(21.75,),(22.78,),(25.88,),(29.62,),(31.05,),(36.08,),(38.02,),(39.62,),(42.2,),(45.6,),(46.95,),(48.2,),(49.95,),(52.05,),(56.0,),(58.5,)]
def cam(t):
    i,q=corta(t,CORTES); s=.05*vib(t,[(.42,.8),(9.9,.5),(10.5,.4),(LANZ,2.4),(58.5,2.2)]); e=eo(q/1.6)
    S=[((1.5-.25*q,-6.6+.35*q,1.15),(.05,1.5,2.35),30),
     ((0,-8.8-.25*q,3.1),(0,4,2.35),30),
     ((-.7+.12*q,-3.9+.38*q,2.25),(0,1.5,2.12),42),
     ((-.55,-4.7+.2*q,1.0),(1.55,3.0,2.75),25),
     ((-4.3+.12*q,-3.6,1.75),(-1.55,1.5,1.85),36),
     ((2.2,-3.6+.15*q,2.3),(3.05,4.3,2.35),42),
     ((-.35,-3.2+.2*q,2.1),(0,1.5,1.98),50),
     ((-3.2+1.15*q,-11.2,2.5),(-1.9+.75*q,0,1.35),34),
     ((0,1.2+.4*q,5.6),(0,12.6,6.9),40),
     ((-2.6,-3.9+.12*q,1.35),(-2.25,1.4,1.12),42),
     ((2.75+.1*q,-4.6+.1*q,1.05),(3.05,-.3,.95),42),
     ((-1.75,-2.6-.9*e,1.25),(-1.75,1.3,1.05),44),
     ((3.6+.08*q,-3.6+.16*q,.95),(4.45,1.4,.95),40),
     ((4.0,-1.45,.62),(4.18,1.0,.55),46),
     ((-1.35,-3.1,1.3),(-1.55,1.2,1.0),44),
     ((0,-11.6+.25*q,2.3),(0,0,2.25),32),
     ((4.9,-6.4+.12*q,1.9),(3.05,-1,1.95),40),
     ((0,-5.9+.25*q,3.45),(0,-1,3.35),46),
     ((-3.3,-7.6+.15*q,1.7),(-6.1,-1,2.15),36),
     ((0,-12.6,2.4),(-.9,-1,3.0),30),
     ((1.6,-13,3),(2.6,0,9),40),
     ((3.35,-3.2+.12*q,1.1),(4.6,1.3,1.02),36),
     ((2.4,-11.2,1.5),(1.5,3,2.75),30),
     ((2.7,-6.4+.35*q,1.25),(1.95,-2.0,.68),42)][i]
    p,o,l=S
    if i==20:                                               # sigue a US por el cielo
        z=US(t)[0][2]; x=US(t)[0][0]; o=(x,BY+1.2*(t-LANZ),z-1.0-.8*q); p=(1.6,-15,2.0+.06*z); l=40
    if i==19 and t>LANZ: k=ss((t-LANZ)/.5); o=(o[0]+1.2*k,o[1],o[2]+3.2*k)
    return (p[0],p[1],p[2]+s),(o[0],o[1],o[2]+s),l
