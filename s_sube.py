from base import *
import e_sube as E
bolas(['RU','FR','US','MX']+[c for c,*_ in E.EU]); J=jardin(verde='#5fae3c'); q=random.Random(5)
# arenero bajo el balancín
AR=mat('#e9cf97',.95,bump=.5,esc=26,var=.08); torno([(3.75,0),(3.72,.035),(3.6,.05),(.1,.055)],AR,None,0,0,.01,n=80); BO_=mat('#b5753f',.6,bump=.3,esc=9,var=.1)
for i in range(34): a=i/34*2*math.pi; caja(3.82*math.cos(a),3.82*math.sin(a),.07,.20,.68,.20,BO_,None,.04,rz=a)
for i in range(16): esf(q.uniform(-3.2,3.2),q.uniform(-3,2.6),.06,q.uniform(.02,.05),mat(q.choice(['#d9b877','#c9a35f']),.9),None,(1,1,.6),8)
# balancín
RO=mat('#e8353d',.32,co=.7); AM_=mat('#ffc83a',.3,co=.7); AZ=mat('#2f7fe0',.32,co=.7); ME=mat('#c9d0da',.28,me=.9)
for s in(-1,1):
    for k in(-1,1): tubo([(s*.62,k*.42,.02),(s*.30,k*.42,.55),(0,k*.42,E.HF)],.055,AZ)
    tubo([(-.46,s*.42,.28),(0,s*.42,.28),(.46,s*.42,.28)],.035,AZ)
torno([(.09,-.56),(.09,.56)],ME,None,0,0,E.HF,n=28).rotation_euler=(math.pi/2,0,0); [esf(0,s*.58,E.HF,.12,AM_,None,(1,.6,1)) for s in(-1,1)]
TB=vac(0,0,E.HF); caja(0,0,.05,2*E.L+.5,.62,.09,RO,TB,.035); [caja(x,0,.052,.16,.625,.093,AM_,TB,.02) for x in(-2.6,-1.35,1.35,2.6)]
for s in(-1,1):
    tubo([(s*1.28,-.20,.08),(s*1.28,-.20,.44),(s*1.28,0,.52),(s*1.28,.20,.44),(s*1.28,.20,.08)],.032,ME,TB); torno([(.16,-.30),(.17,-.26),(.17,-.16),(.15,-.12)],mat('#2a2c36',.7),TB,s*2.62,0,.10,n=24)
# tobogán, columpio y castillo al fondo
T_=vac(-3.3,5.4,0); [tubo([(x,y,0),(x,y,2.0)],.06,AM_,T_) for x in(-.4,.4) for y in(-.4,.4)]; caja(0,0,2.0,1.0,1.0,.08,AZ,T_,.03); [caja(0,.42+0*i,.35+i*.4,.8,.06,.06,ME,T_,.02) for i in range(4)]
P=[(0,-.45,2.05),(0,-1.1,1.75),(0,-1.9,.95),(0,-2.6,.40),(0,-3.1,.32)]; [tubo([(s*.40+a,b,c+.12) for a,b,c in P],.05,RO,T_) for s in(-1,1)]; malla([(s*.40,b,c) for a,b,c in P for s in(-1,1)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(4)],mat('#ff6a5a',.3,co=.6),T_,True,sub=1)
caja(-.5,0,2.5,.06,1.0,.9,AM_,T_,.02); caja(.5,0,2.5,.06,1.0,.9,AM_,T_,.02); torno([(.85,0),(.02,.75)],RO,T_,0,0,2.95,n=4,liso=False).rotation_euler=(0,0,math.pi/4)
C_=vac(3.6,5.6,0); [tubo([(s*1.25,k*.7,0),(s*1.15,0,2.6)],.06,AZ,C_) for s in(-1,1) for k in(-1,1)]; tubo([(-1.2,0,2.6),(0,0,2.6),(1.2,0,2.6)],.06,AZ,C_); CO_=[]
for x in(-.5,.5): k=vac(x,0,2.6,C_); [tubo([(s*.2,0,0),(s*.2,0,-1),(s*.2,0,-1.95)],.012,ME,k) for s in(-1,1)]; caja(0,0,-1.95,.5,.22,.05,RO,k,.02); CO_.append(k)
flores(random.Random(9),(-6,6),(-4.4,-3.95),24); [copa(x,y,r*.5,r,'#4a9a3a',None,30+i,8) for i,(x,y,r) in enumerate(((-6.0,2.6,.9),(6.1,2.4,1.0),(-5.2,-1.2,.55),(5.4,-1.0,.6)))]
# nubes en altura para el vuelo de Rusia
NU=[(nube(x,y,z,s,None,k),k) for k,(x,y,z,s) in enumerate(((-5,16,10,1.6),(5,18,14,2.0),(-3.5,14,19,1.5),(4,15,24,1.8),(-6,40,9,3),(12,44,13,3.2)))]
PO=[(esf(0,0,-9,1,mat('#efd9a8',.95),None,n=14),random.Random(i).uniform(0,6.28),random.Random(i+50).uniform(.4,1)) for i in range(34)]
cielo('#3f9be8','#ffe7c4',.95); sol(.85,-.62,3.6,(1,.90,.74),.04); area(3,-12,5,0,0,1.5,420,6,(.75,.86,1))
def pinta(t):
    TB.rotation_euler=(0,-E.ang(t),0)
    for i,k in enumerate(CO_): k.rotation_euler=(.28*math.sin(t*2.1+i*1.4),0,0)
    for j,(o,a,s) in enumerate(PO):
        G=[(E.AE+.25,2.7),(E.AU_,2.4),(E.AM,2.4),(E.VUELVE_,-2.4)]; T0,x=next(((T0,x) for T0,x in G[::-1] if t>T0),(99,0)); u=(t-T0)/1.1; o.location=(x+math.cos(a)*(.4+1.9*eo(u)*s),math.sin(a)*(.3+1.5*eo(u)*s)-.2,.12+.6*eo(u)*s) if 0<u<1 else (0,0,-9); o.scale=(.30*s*(.4+eo(u))*(1-ss((u-.3)/.7))+.001,)*3
if __name__=='__main__': corre(E,pinta)
