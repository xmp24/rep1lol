import sys; FINAL='final' in sys.argv
if FINAL: sys.argv.remove('final')
from base import *
import importlib
E=importlib.import_module('e_roba2' if FINAL else 'e_roba'); bolas(list(E.CH(0)))
PA=mat('#2f8f97',.9,bump=.35,esc=9,var=.07); ZO=mat('#d9793f',.8,bump=.3,esc=10,var=.1); MD=mat('#8a4b25',.55,bump=.25,esc=8,var=.12,co=.2); MC=mat('#b5753f',.5,bump=.2,esc=9,var=.1,co=.2); BL=mat('#fff4e0',.7,bump=.1,esc=20)
# suelo de baldosas de barro
q=random.Random(2); TS=[mat(c,.62,bump=.25,esc=7,var=.10,co=.15) for c in('#b8542f','#c4623a','#a94a29')]
for i in range(-9,10):
    for j in range(-9,7): caja(i*.62,j*.62,-.05,.595,.595,.1,q.choice(TS),None,.02)
caja(0,-1.1,-.09,12,10.5,.1,mat('#5b3324',.9))
# pared con ventana (hueco x 1.65..3.2, z 1.30..2.85)
Y=3.35; [caja(x,Y,z,a,.2,c,PA,None,0) for x,z,a,c in((-2.65,2,8.6,4.2),(4.7,2,3.0,4.2),(2.425,.60,1.55,1.40),(2.425,3.5,1.55,1.3))]; caja(-5.6,0,2,.2,8,4.2,PA,None,0); caja(5.4,0,2,.2,8,4.2,PA,None,0)
caja(0,Y-.12,.14,11,.08,.28,ZO,None,.02); caja(0,Y-.12,1.05,11,.05,.07,ZO,None,.02) if 0 else None
for a,b,c,d in((-.82,0,.12,1.75),(.82,0,.12,1.75),(0,.82,1.76,.12)): caja(2.425+a,Y-.12,2.08+b,c,.14,d,BL,None,.02)
caja(2.425,Y-.22,1.24,1.95,.36,.10,BL,None,.02); caja(1.35,Y+.35,2.08,.05,.75,1.55,BL,None,.02,rz=.35); caja(3.5,Y+.35,2.08,.05,.75,1.55,BL,None,.02,rz=-.35)
# cortinas
CT=[]; mc=mat('#e8455a',.85,bump=.1,esc=30,var=.05)
for s in(-1,1):
    n=26; v=[]; f=[]
    for j in range(14):
        for i in range(n): u=i/(n-1); w=j/13; v.append((s*(.95-.42*u*(1-.25*math.sin(w*3.1))),-.03+.045*math.sin(u*19),-w*1.95))
    f=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(13) for i in range(n-1)]; o=malla(v,f,mc,None,True); o.location=(2.425,Y-.30,3.10); CT.append(o)
tubo([(1.2,Y-.30,3.12),(2.4,Y-.30,3.12),(3.65,Y-.30,3.12)],.03,mat('#e0b050',.3,me=1))
# cama
bx=-1.2; caja(bx,1.3,.34,2.05,3.3,.30,MC,None,.05); [caja(bx+sx*.92,1.3+sy*1.5,.12,.14,.14,.26,MD,None,.03) for sx in(-1,1) for sy in(-1,1)]; caja(bx,1.3,.60,1.94,3.2,.32,BL,None,.10)
caja(bx,3.02,.95,2.2,.14,1.55,MC,None,.06); [esf(bx+s*1.02,3.0,1.82,.11,MD) for s in(-1,1)]; [caja(bx+i*.42,2.93,1.05,.30,.05,1.05,MD,None,.03) for i in(-2,-1,0,1,2)]
o=esf(bx,2.55,1.12,1,mat('#fffaf0',.85,bump=.15,esc=6)); o.scale=(.92,.30,.46)
# manta sarape
C7=['#e2323c','#ffc83a','#0f8a4a','#fff4e0','#e2323c','#1f6fd0','#ff7a2e','#0f8a4a','#ffc83a','#8a2be2']; nx,ny=44,64; v,f=[],[]; top=.79; hw=1.0; rm=random.Random(5)
for j in range(ny):
    for i in range(nx):
        s=-1.42+2.84*i/(nx-1); t=2.30-3.35*j/(ny-1); x=max(-hw,min(hw,s)); z=top-max(0,abs(s)-hw); y=max(-.36,t); z-=max(0,-.36-t); d=math.hypot((s)/1.,(y-2.05)/.95)
        z+=.43*(1-ss((d-.62)/.62))*(abs(s)<hw)*(1-ss((abs(s)-.8)/.2)*.6)+.018*math.sin(s*9+t*4)+.015*math.sin(t*13+s*3); x+=.05*(1 if s>0 else -1)*(abs(s)>hw)*(1+.5*math.sin(t*11)); v.append((bx+x,y-(.05 if t<-.36 else 0),z))
o=malla(v,[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)],mat(C7[0],.95,bump=.5,esc=40),None,True)
for c in C7[1:]: o.data.materials.append(mat(c,.95,bump=.5,esc=40))
rr=[]; 
while len(rr)<ny: rr+= [len(rr)*7%10]*rm.choice([2,3,4,5])
for k,p in enumerate(o.data.polygons): p.material_index=rr[k//(nx-1)]
sd=o.modifiers.new('g','SOLIDIFY'); sd.thickness=.03
# mesilla redonda, plato y tacos
torno([(.30,0),(.27,.04),(.07,.10),(.06,.80),(.16,.86),(.44,.87),(.46,.90),(.44,.94)],MD,None,.45,2.15,0,n=40); torno([(.16,0),(.30,.035),(.37,.065),(.36,.075),(.28,.045),(.02,.03)],mat('#fdfdfd',.2,co=.6),None,.45,2.15,.94,n=44); torno([(.335,.066),(.36,.078),(.35,.080),(.325,.068)],mat('#2f6fd6',.25,co=.6),None,.45,2.15,.94,n=44)
def taco():
    q=vac(0,0,-9); n,m=26,17; R0=.21; v=[]
    for j in range(n):
        x=-R0+2*R0*j/(n-1); h=math.sqrt(max(0,R0*R0-x*x))
        for i in range(m): w=h*(-1+2*i/(m-1)); v.append((x*(1+.04*math.sin(i)),.42*w,math.sqrt((.9*w)**2+.0004)))
    k=malla(v,[(j*m+i,j*m+i+1,(j+1)*m+i+1,(j+1)*m+i) for j in range(n-1) for i in range(m-1)],mat('#f2b63d',.6,bump=.4,esc=18,var=.12),q,True); s=k.modifiers.new('s','SOLIDIFY'); s.thickness=.014; r=random.Random(3)
    for i in range(34): x=r.uniform(-.16,.16); h=math.sqrt(R0*R0-x*x); esf(x,r.uniform(-.045,.045),h*.80+r.uniform(-.03,.03),r.uniform(.022,.034),mat(['#58b83a','#e23a2e','#ffd84a','#7a3a1c','#6cc83f'][i%5],.6),q,(1.3,1,.8),10)
    return q
TA=[taco() for _ in range(3)]
# decoración: papel picado, sombrero, cuadro, cactus, lámpara, alfombra
P=[(-5.4+i*.36,Y-.25,3.72-.34*math.sin((i%10)/10*math.pi)) for i in range(31)]; tubo(P,.012,BL)
for i in range(1,30): x,y,z=P[i]; m=mat(['#ff3d7f','#ffc83a','#3fd06a','#4aa8ff','#ff7a2e'][i%5],.8); malla([(x-.15,y,z),(x+.15,y,z),(x+.15,y-.01,z-.30),(x+.075,y-.01,z-.36),(x,y-.01,z-.30),(x-.075,y-.01,z-.36),(x-.15,y-.01,z-.30)],[(0,6,5,4,3,2,1)],m)
so=torno([(.62,.10),(.60,.03),(.50,0),(.30,.02),(.24,.10),(.20,.34),(.10,.46),(.01,.48)],mat('#e9b44c',.85,bump=.5,esc=26,var=.1),None,-1.2,Y-.12,2.55,n=60); so.rotation_euler=(math.pi/2,0,0); k=torno([(.255,.09),(.262,.10),(.250,.17),(.24,.17)],mat('#e2323c',.7),None,-1.2,Y-.12,2.55,n=50); k.rotation_euler=(math.pi/2,0,0)
caja(-3.3,Y-.14,2.35,.95,.06,.75,MD,None,.03); caja(-3.3,Y-.18,2.35,.80,.03,.60,mat('#ffd9a0',.8),None,0); [tubo([(-3.3+a,Y-.21,2.10),(-3.3+a,Y-.21,2.10+h)],.05,mat('#2f9a4a',.8)) for a,h in((0,.36),)]; esf(-3.08,Y-.2,2.50,.08,mat('#ff7a2e',.8),None,(1,.2,1))
torno([(.26,0),(.34,.40),(.38,.42),(.37,.50),(.30,.50),(.05,.44)],mat('#e2703a',.7,bump=.15,esc=30,var=.08),None,4.05,2.45,0,n=40); gc=mat('#3f9a4a',.75,bump=.15,esc=30,var=.1)
def cac(x,y,z,r,h): torno([(r*.8,0),(r,.1*h),(r*1.02,.7*h),(r*.75,.92*h),(r*.25,h)],gc,None,x,y,z,n=60,on=lambda a,j:.07*math.cos(12*a))
cac(4.05,2.45,.44,.21,1.15); tubo([(4.05,2.42,.95),(4.42,2.40,1.0),(4.45,2.40,1.35)],.085,gc); tubo([(4.05,2.42,1.1),(3.70,2.40,1.15),(3.68,2.40,1.45)],.075,gc); esf(4.05,2.40,1.62,.08,mat('#ff5aa0',.6))
torno([(.30,0),(.27,.04),(.07,.10),(.06,.72),(.16,.78),(.40,.79),(.40,.86)],MD,None,-2.95,2.3,0,n=36); torno([(.13,0),(.12,.03),(.05,.08),(.06,.30)],mat('#2f6fd6',.3,co=.6),None,-2.95,2.3,.86,n=30); torno([(.30,.28),(.19,.66)],mat('#ffd890',.7,em=3.2),None,-2.95,2.3,.86,n=36)
for i,(r,c) in enumerate(((1.45,'#e2323c'),(1.25,'#ffc83a'),(1.05,'#0f8a4a'),(.85,'#fff4e0'),(.6,'#1f6fd0'),(.35,'#ffc83a'))): torno([(r,0),(r,.012+.004*i)],mat(c,.95,bump=.5,esc=40),None,1.5,.2,.001,n=64)
# gorros (unidad: radio de la bola =1)
def gorro(col,b2,punta=False):
    q=vac(0,0,-50); m=mat(col,.95,bump=.5,esc=10); torno([(.985,.36),(1.05,.38),(1.07,.46),(1.03,.55),(.96,.56)],mat(b2,.95,bump=.6,esc=12),q,n=50); torno([(.99,.44),(.90,.62),(.70,.86),(.42,1.02),(.05,1.09)],m,q,n=50)
    if punta: tubo([(0,0,1.0),(.25,0,1.35),(.75,-.05,1.35),(1.05,-.1,.95)],.20,m,q); esf(1.08,-.12,.82,.19,mat('#ffffff',.95,bump=.6,esc=12),q)
    return q
GO={'AR':gorro('#20222c','#33374a'),'MX':gorro('#3a6fd8','#ffffff',True)} if not FINAL else {'MX':gorro('#3a6fd8','#ffffff',True)}
# saco del ladrón
SA=vac(0,0,-50); torno([(.05,0),(.24,.03),(.30,.20),(.24,.40),(.10,.50),(.13,.60),(.10,.60)],mat('#a88355',.95,bump=.6,esc=14,var=.15),SA,n=36); texto3('$',0,-.33,.22,.30,mat('#4a2f18',.9),SA,.01)
# luces: luna azul por la ventana, lámpara cálida, relleno
cielo('#0c1747','#33479a',.35); esf(8.9,24,3.7,1.25,mat('#fff2c8',1,em=3.2)); r=random.Random(6); [esf(r.uniform(-6,16),40,r.uniform(1,18),r.uniform(.04,.10),mat('#ffffff',1,em=5),None,n=6) for _ in range(120)]
area(3.6,6.2,4.6,.9,.5,.4,900,1.6,(.50,.66,1)); punto(-2.95,2.05,1.75,60,(1,.68,.34),.16); area(-2.0,-5,4.2,.2,2,1,260,4,(.62,.70,1)); area(2.5,-3,2.4,.7,2,1,75,2,(1,.74,.48))
def pinta(t):
    H=E.CH(t)
    for c,g in GO.items(): P,Sx,rot=H[c]; g.location=P; g.scale=Sx; g.rotation_euler=(-.10,rot,0)
    for i,o in enumerate(CT): o.rotation_euler=(.10*math.sin(t*1.7+i)+.05,0,0) if not FINAL else (.03*math.sin(t*1.5+i),0,0)
    if not FINAL: x,y,z=H['AR'][0]; SA.location=(x+.74,y+.30,max(0,z-.66)); SA.rotation_euler=(0,.12+.05*math.sin(t*6),0)
    for i,o in enumerate(TA):
        a=.45+(i-1)*.17; P=(a,2.12+.05*(i-1),1.0); tb=E.COME[i]; o.scale=(1.15,)*3; o.rotation_euler=(0,0,1.25+.15*i); o.location=P
        if tb and t>tb-.35:
            c='UY' if FINAL else 'AR'; B=H[c][0]; u=(t-tb+.35)/.35; k=ss(u); o.location=(P[0]+(B[0]-P[0])*k,P[1]+(B[1]-.5-P[1])*k,P[2]+(B[2]-.2-P[2])*k+.45*4*cl(u)*(1-cl(u))); o.rotation_euler=(0,4*k,1.25+.15*i); o.scale=(1.15*(1-ss((u-1)/.25))+.0001,)*3
if __name__=='__main__': corre(E,pinta)
