# objetos y animales con fondo transparente. Cada uno: (función(f,n), nº de cuadros, ancho del encuadre en unidades, alto)
from esc import *
def baggs(f,n):
    g=vac(0,0,0); g.rotation_euler=(0,0,[-.55,0,.55][f]); A=mat('#ffb21e',.45,co=.5,bump=.12,esc=26); B=mat('#c9701a',.5,co=.3); K=mat('#2a2630',.6)
    caja(0,0,1.02,1.62,.78,1.62,A,g,.2); [caja(x,0,1.02,.13,.83,1.66,B,g,.05) for x in(-.55,.55)]; [caja(a,b,.24+1.56*c,.26,.26,.26,B,g,.09) for a in(-.7,.7) for b in(-.29,.29) for c in(0,1)]
    for x in(-.52,.52): w=torno([(.13,-.07),(.16,-.05),(.16,.05),(.13,.07)],K,g,x,-.1,.15,n=20); w.rotation_euler=(1.57,0,0)
    tubo([(-.38,.05,1.8),(-.38,.05,2.2),(-.2,.05,2.32),(.2,.05,2.32),(.38,.05,2.2),(.38,.05,1.8)],.055,mat('#c9d0da',.3,me=.8),g)
    for i,(x,z,c) in enumerate(((-.3,.42,'#4aa8ff'),(.32,.42,'#ff5a7a'),(.0,.36,'#3fd06a'))): torno([(.12,0),(.12,.02)],mat(c,.5),g,x,-.40,z,n=20).rotation_euler=(1.57,0,0)
    caja(0,-.02,1.86,.5,.3,.08,B,g,.03)
def ojos3(g,x,y,z,r,sep,m='#17120f'): 
    for s in(-1,1): esf(x,y+s*sep,z,r,mat(m,.12,co=1),g,n=14); esf(x+r*.55,y+s*sep-r*.4,z+r*.45,r*.32,mat('#ffffff',.3,em=2),g,n=8)
def patas(g,P,u,h,r,m,amp=.35):
    for i,(x,y) in enumerate(P): a=math.sin(2*math.pi*(u+(.5 if i in(1,2) else 0)))*amp; k=vac(x,y,h,g); k.rotation_euler=(0,a,0); torno([(r,-h),(r*1.05,-h*.8),(r*.95,-h*.3),(r*1.2,0)],m,k,n=14)
def capy(f,n):
    u=f/n; g=vac(0,0,.03*abs(math.sin(2*math.pi*u))); m=mat('#a06a3c',.95,bump=.9,esc=16,var=.2); d=mat('#7a4e2c',.95,bump=.8,esc=14,var=.15); esf(-.1,0,.92,.72,m,g,(1.42,.82,.86),32); esf(.72,0,1.22,.42,m,g,(1.,.85,.95),24); caja(1.08,0,1.2,.62,.52,.5,d,g,.17); esf(1.36,-.13,1.33,.05,mat('#2a1a12',.5),g,n=8); esf(1.36,.13,1.33,.05,mat('#2a1a12',.5),g,n=8); ojos3(g,.92,0,1.47,.075,.30); [esf(.56,s*.27,1.60,.13,d,g,(.6,1,1),12) for s in(-1,1)]; patas(g,((-.75,-.3),(-.75,.3),(.42,-.3),(.42,.3)),u,.46,.14,d,.4)
def bear(f,n):
    u=f/n; g=vac(0,0,.05*abs(math.sin(2*math.pi*u))); m=mat('#6b4226',.95,bump=1,esc=12,var=.2); d=mat('#4f2f1a',.95,bump=.9,esc=12); esf(-.3,0,1.42,1.05,m,g,(1.42,.92,.92),36); esf(.55,0,1.75,.72,m,g,(1.,1.,1.),28); esf(1.25,0,1.95,.56,m,g,(1,.98,.95),28); esf(1.72,0,1.80,.28,mat('#a8784e',.9,bump=.5,esc=14),g,(1.1,.95,.8),18); esf(1.98,0,1.90,.10,mat('#17120f',.3,co=.6),g,(1,1.2,.8),12); ojos3(g,1.66,0,2.12,.07,.22); [esf(1.05,s*.42,2.42,.19,d,g,(.6,1,1),14) for s in(-1,1)]; patas(g,((-1.2,-.5),(-1.2,.5),(.8,-.5),(.8,.5)),u,.95,.30,d,.38)
    if 1: caja(1.30,0,2.50,.72,.9,.34,mat('#8a3a2a',.95,bump=.6,esc=20),g,.14); [esf(1.05,s*.55,2.35,.16,mat('#e8dcc8',.95,bump=.8,esc=20),g,(1,.6,1.6),12) for s in(-1,1)]
def komodo_(f,n):
    u=f/n; g=vac(0,0,0); m=mat('#7a7a52',.9,bump=1,esc=22,var=.3); v,ff=[],[]; N=40
    for i in range(N):
        t=i/(N-1); x=-3.1+5.6*t; r=.10+.52*math.exp(-((t-.60)/.20)**2)+.20*ss((t-.75)/.1)*(1-ss((t-.97)/.03))+.10*ss(t/.4)*(1-ss((t-.8)/.1)); y=.28*math.sin(t*6-2*math.pi*u)*(1-t)**.8; z=.52-.32*(1-ss(t/.45))+.22*ss((t-.74)/.12)
        if t>.985: r*=.4
        for a in range(18): b=2*math.pi*a/18; v.append((x,y+r*1.12*math.cos(b),max(.02,z+r*.80*math.sin(b))))
    ff=[(i*18+a,i*18+(a+1)%18,(i+1)*18+(a+1)%18,(i+1)*18+a) for i in range(N-1) for a in range(18)]+[tuple((N-1)*18+a for a in range(18))]; malla(v,ff,m,g,True); ojos3(g,2.02,0,.98,.06,.24,'#d8a020'); patas(g,((-.6,-.62),(-.6,.62),(1.1,-.58),(1.1,.58)),u,.46,.13,m,.55); tubo([(2.45,0,.68),(2.75,.02,.64+.05*math.sin(6.28*u)),(2.95,.10,.60)],.025,mat('#e0508a',.5),g); tubo([(2.75,0,.64),(2.95,-.10,.60)],.022,mat('#e0508a',.5),g)
def monkey_(f,n):
    g=vac(0,0,.10*abs(math.sin(math.pi*f/n))); m=mat('#8a7a6a',.95,bump=.9,esc=18,var=.2); c=mat('#e0b090',.7); esf(0,0,.72,.46,m,g,(1,.85,1.15),26); esf(0,-.1,1.42,.38,m,g,n=26); esf(0,-.36,1.38,.27,c,g,(1,.5,1),20); [esf(s*.38,-.05,1.45,.12,c,g,(1,.5,1),12) for s in(-1,1)]
    for s in(-1,1): esf(s*.11,-.49,1.47,.055,mat('#17120f',.12,co=1),g,n=12); tubo([(s*.36,0,1.),(s*.62,-.2,1.05+.25*math.sin(6.28*f/n+s)),(s*.5,-.45,1.3+.2*math.sin(6.28*f/n+s))],.09,m,g); tubo([(s*.2,-.1,.4),(s*.42,-.35,.35),(s*.34,-.4,.04)],.11,m,g)
    tubo([(0,.35,.5),(.5,.6,.5),(.85,.5,1.),(.7,.4,1.5)],.06,m,g); caja(0,-.5,1.27,.2,.03,.03,mat('#5a2a20',.6),g,.01)
def piranha(f,n):
    g=vac(0,0,.9); g.rotation_euler=(0,-.5+.25*math.sin(6.28*f/n),0); esf(0,0,0,.55,mat('#5a7a8a',.3,co=.7,bump=.3,esc=26),g,(1.25,.5,1.),30); esf(.1,0,-.2,.46,mat('#ff5a3a',.35,co=.6),g,(1.15,.48,.75),24); malla([(-.6,0,0),(-1.05,0,.4),(-.9,0,0),(-1.05,0,-.4)],[(0,1,2,3)],mat('#c0392b',.5),g); malla([(-.2,0,.5),(.25,0,.5),(-.35,0,.85)],[(0,1,2)],mat('#c0392b',.5),g); esf(.42,-.22,.16,.14,mat('#fff6e0',.2),g,(1,.6,1),14); esf(.46,-.31,.16,.07,mat('#17120f',.1),g,(1,.6,1),10); [malla([(.50+.05*i,-.17+.02*i,-.12),(.56+.05*i,-.17+.02*i,-.12),(.53+.05*i,-.2,-.26)],[(0,1,2)],mat('#ffffff',.3),g) for i in range(4)]; caja(.58,-.12,-.1,.3,.18,.03,mat('#3a1010',.6),g,.01)
def rueda(g,x,y,z,r,a=0): w=vac(x,y,z,g); k=torno([(r*.84,-.09),(r,-.07),(r,.07),(r*.84,.09)],mat('#1c1c22',.8),w,n=26); k.rotation_euler=(1.57,0,0); k=torno([(r*.5,-.1),(r*.5,.1)],mat('#c9d0da',.3,me=.8),w,n=6,liso=False); k.rotation_euler=(1.57,a,0)
def rick(f,n):
    g=vac(0,0,.02*math.sin(6.28*f/n)); G=mat('#2fa04a',.35,co=.7); Y=mat('#ffd23f',.4,co=.6); caja(-.2,0,.62,2.5,1.35,.62,G,g,.15); caja(1.05,0,.78,.62,1.05,.95,G,g,.22); caja(-.25,0,2.02,2.4,1.4,.16,Y,g,.08); [caja(x,s*.62,1.4,.07,.07,1.2,Y,g,.02) for x in(-1.35,.25,.92) for s in(-1,1)]; caja(1.0,0,1.5,.05,1.1,.7,mat('#bfe0f0',.05,co=1),g,.02); caja(-.75,0,1.1,.8,1.2,.7,mat('#8a2a2a',.7),g,.1); caja(-1.4,0,1.45,.1,1.3,1.1,Y,g,.05); esf(1.38,0,1.0,.15,mat('#fff6d8',.3,em=3),g,(.5,1,1),14); [rueda(g,x,y,.32,.32,f/n*1.05) for x,y in((-.95,-.62),(-.95,.62),(1.05,0),(1.05,-.45))]; [caja(-1.0+.4*i,-.70,.66,.2,.02,.2,mat(['#ff5a8a','#ffffff'][i%2],.6),g,.02) for i in range(5)]
def bus(f,n):
    g=vac(0,0,.02*math.sin(6.28*f/n)); m=mat('#e0483a',.35,co=.7); caja(0,0,1.75,6.4,1.9,2.5,m,g,.22); caja(0,0,3.05,6.1,1.8,.14,mat('#fff2cf',.5),g,.05); [caja(-2.5+i*.95,-.96,2.15,.72,.06,.8,mat('#24384c',.08,co=1),g,.05) for i in range(6)]; caja(0,-.97,1.35,6.3,.04,.22,mat('#ffd23f',.5),g,.01); [torno([(.2,0),(.2,.02)],mat(['#3fd06a','#4aa8ff','#ff7ad0'][i%3],.5),g,-2.6+i*.75,-.98,.98,n=16).__setattr__('rotation_euler',(1.57,0,0)) for i in range(8)]; [rueda(g,x,-.9,.5,.5,f/n*1.05) for x in(-2,2.1)]; [caja(-2+1.1*i,0,3.3,.7,.9,.45,mat(c,.8),g,.08) for i,c in enumerate(('#8a5a34','#3f7ab8','#c08a3a','#4a7a4a'))]; esf(-3.2,-.6,1.1,.16,mat('#fff6d8',.3,em=3),g,(.5,1,1),12)
def scoot(f,n):
    g=vac(0,0,.02*math.sin(6.28*f/n)); m=mat('#3f8ad0',.25,co=.9); K=mat('#23262e',.6); caja(-.35,0,.62,1.0,.42,.46,m,g,.18); caja(-.38,0,.92,.95,.40,.16,K,g,.07); caja(.15,0,.36,.7,.40,.10,m,g,.04); caja(.60,0,.75,.14,.52,.8,m,g,.06,ry=-.22); tubo([(.78,0,.35),(.52,0,1.35)],.05,K,g); tubo([(.52,-.36,1.38),(.52,.36,1.38)],.04,K,g); esf(.66,0,1.18,.13,mat('#fff6d8',.3,em=3),g,(.6,1,1),12); [rueda(g,x,0,.27,.27,f/n*1.05) for x in(-.65,.85)]
def car_(f,n): g=vac(0,0,.015*math.sin(6.28*f/n)); coche(0,0,'#2f7fe0',0,g)
def truck(f,n):
    g=vac(0,0,.02*math.sin(6.28*f/n)); m=mat('#2f5fc0',.3,co=.8); caja(1.4,0,2.1,6.4,1.9,2.9,mat('#e8ecf2',.4,co=.4),g,.08); caja(-2.7,0,1.7,1.5,1.9,2.4,m,g,.2); caja(-3.8,0,1.15,1.1,1.6,1.2,m,g,.2); caja(-4.37,0,1.15,.06,1.2,.8,mat('#c9d0da',.2,me=1),g,.02); caja(-2.7,-.97,2.2,.9,.05,.7,mat('#24384c',.08,co=1),g,.05); [torno([(.09,1.6),(.09,3.7)],mat('#c9d0da',.2,me=1),g,-1.85,s*.7,0,n=14) for s in(-1,1)]; [rueda(g,x,-.85,.5,.5,f/n*1.05) for x in(-3.7,-2.2,-1.1,2.7,3.8)]; [caja(-1.2+.9*i,-.97,2.1,.5,.03,.12,mat('#e0392b',.5),g,.01) for i in range(6)]
def plato(g,r=.55,c='#fffaf0'): torno([(r*.55,0),(r,.09),(r*.98,.11),(r*.55,.03),(.01,.03)],mat(c,.25,co=.8),g,n=44)
def cuenco(g,r=.5,c='#e0483a',h=.42): torno([(r*.4,0),(r*.5,.03),(r*.85,h*.5),(r,h),(r*.95,h),(r*.80,h*.55),(.01,h*.5)],mat(c,.25,co=.8),g,n=44)
def cake(f,n):
    g=vac(); plato(g,.9); m=mat('#fff0f2',.6); torno([(.72,.06),(.72,.62)],mat('#f09ab0',.6),g,n=44); torno([(.74,.55),(.74,.66),(.01,.68)],m,g,n=44); torno([(.46,.66),(.46,1.08)],mat('#f8b8c8',.6),g,n=40); torno([(.48,1.02),(.48,1.12),(.01,1.13)],m,g,n=40); [esf(.66*math.cos(i*.524),.66*math.sin(i*.524),.72,.09,mat('#e0304a',.3,co=.7),g,n=12) for i in range(12)]; caja(0,0,1.3,.1,.1,.34,mat('#4aa8ff',.5),g,.02); esf(0,0,1.54,.08,mat('#ffb52e',.4,em=14),g,(.7,.7,1.5),12); texto3('LOSER',0,-.75,.34,.3,mat('#7a1d2a',.5),g,.01)
def stool(f,n): g=vac(); torno([(.62,.5),(.64,.56),(.6,.62)],mat('#e0783a',.6),g,n=30); [tubo([(.3*a,.3*b,.52),(.45*a,.45*b,0)],.05,mat('#7a5532',.7),g) for a in(-1,1) for b in(-1,1)]
def _salsa(c,ch,k):
    g=vac(); cuenco(g,.62,ch); torno([(.52,.30),(.01,.34)],mat(c,.2,co=.7,bump=.4,esc=9),g,n=40); q=random.Random(k); [esf(q.uniform(-.3,.3),q.uniform(-.3,.3),.36,.06,mat(q.choice(['#ffffff','#3fae3c','#e0301e']),.4),g,n=8) for i in range(9)]
    if k>1:
        for i in range(k-1): P=[(-.1+.35*i,-.3,.42),(.12+.35*i,-.42,.62),(.40+.35*i,-.40,.60),(.60+.35*i,-.32,.72)]; tubo(P,.085 if k==2 else .12,mat('#3fae3c' if k==2 else '#ff7a1e',.2,co=.9),g); tubo([P[0],(P[0][0]-.12,-.28,.36)],.03,mat('#4a7a2a',.6),g)
def sauce1(f,n): _salsa('#e0483a','#3f7ab8',1)
def sauce2(f,n): _salsa('#5fae3c','#d08a3a',2)
def sauce3(f,n): _salsa('#ff6a1e','#2a2630',3)
def milk(f,n): g=vac(); torno([(.30,0),(.36,1.0),(.34,1.0),(.29,.05)],mat('#dff0ff',.05,co=1),g,n=36); torno([(.29,.04),(.335,.86),(.01,.87)],mat('#ffffff',.4),g,n=36); tubo([(.1,0,.3),(.2,0,1.0),(.32,0,1.4)],.035,mat('#ff5a7a',.4),g)
def hat(f,n): g=vac(0,0,.1); m=mat('#e8c86a',.9,bump=.8,esc=26,var=.12); torno([(1.15,.32),(1.2,.36),(.95,.10),(.52,.04),(.50,.10),(.44,.55),(.25,.82),(.01,.88)],m,g,n=60); torno([(.52,.10),(.50,.24)],mat('#e0304a',.6),g,n=50); torno([(1.17,.33),(1.22,.37),(1.17,.39)],mat('#3f9a5a',.6),g,n=60)
def grill(f,n):
    g=vac(); caja(0,0,.42,2.3,1.0,.84,mat('#a85a3a',.9,bump=.6,esc=5,var=.2),g,.05); caja(0,-.1,.86,2.1,.9,.08,mat('#ff5a1e',.6,em=6,bump=1,esc=10),g,0); [caja(-1.0+.16*i,-.05,1.08,.03,1.0,.03,mat('#3a3a42',.4,me=.8),g,0) for i in range(13)]; q=random.Random(2); [esf(-.8+.4*i,q.uniform(-.25,.15),1.16,.22,mat(['#8a3a22','#a04a2a','#6a2a1a'][i%3],.35,co=.6,bump=.6,esc=8),g,(1.1,.8,.38),18) for i in range(5)]; [esf(q.uniform(-.8,.8),.1,1.5+.3*i,.14+.05*i,mat('#d8d4d0',1,em=.1),g,n=12) for i in range(4)]
def mate_(f,n): g=vac(); torno([(.26,0),(.42,.2),(.46,.42),(.36,.68),(.32,.72),(.28,.70),(.01,.62)],mat('#8a4a22',.35,co=.7,bump=.2,esc=7),g,n=36); torno([(.34,.66),(.36,.74),(.30,.75)],mat('#d8dce2',.2,me=1),g,n=36); torno([(.28,.70),(.01,.76)],mat('#7a9a3a',.95,bump=1,esc=30),g,n=30); tubo([(.02,0,.6),(.18,0,1.05),(.44,0,1.28)],.035,mat('#e0c060',.2,me=1),g)
def meat(f,n): g=vac(); caja(0,0,.05,1.7,.95,.10,mat('#9a6a3c',.6,bump=.3,esc=6,var=.15),g,.05); esf(-.25,0,.28,.42,mat('#7a3018',.3,co=.7,bump=.5,esc=9),g,(1.2,.8,.5),26); [caja(.25+.17*i,0,.24,.13,.62,.34,mat('#c0584a',.35,co=.5),g,.05,ry=.35) for i in range(4)]; [esf(-.65+.1*i,-.35,.14,.06,mat('#5fae3c',.6),g,n=8) for i in range(5)]
def thali(f,n):
    g=vac(); torno([(.95,0),(1.0,.12),(.96,.12),(.92,.03),(.01,.03)],mat('#e0c070',.2,me=1),g,n=60); C=['#ffb52e','#e0582a','#5f9a3c','#fff2d8','#c0392b','#ffd98a']
    for i,c in enumerate(C): a=i/6*6.283; x,y=.64*math.cos(a),.64*math.sin(a); torno([(.17,.04),(.23,.20),(.20,.20)],mat('#e0c070',.2,me=1),g,x,y,0,n=24); torno([(.20,.16),(.01,.19)],mat(c,.25,co=.6,bump=.4,esc=12),g,x,y,0,n=22)
    esf(0,0,.10,.30,mat('#fffaf0',.8,bump=.8,esc=30),g,(1,1,.75),20); torno([(.34,0),(.33,.03)],mat('#e8c890',.8,bump=.5,esc=8),g,.1,-.1,.34,n=30).rotation_euler=(.2,.2,0)
def chai(f,n): g=vac(); torno([(.24,0),(.34,.62),(.32,.62),(.23,.04)],mat('#c0623a',.7,bump=.2),g,n=30); torno([(.32,.54),(.01,.55)],mat('#c08a5a',.2,co=.6),g,n=28); [esf(.06*math.sin(i*2),0,.8+.22*i,.09+.03*i,mat('#ffffff',1,em=.2),g,n=12) for i in range(4)]
def rice(f,n): g=vac(); torno([(1.,0),(1.02,.03),(.01,.04)],mat('#4a9a3c',.5,co=.3),g,n=8,liso=False); torno([(.36,.03),(.30,.2),(.16,.5),(.02,.72)],mat('#ffd23f',.8,bump=.9,esc=30),g,-.1,.1,0,n=30); C=['#c0392b','#8a5a34','#5fae3c','#ffb52e','#e8dcc0','#7a3018','#ff8a5a']; [esf(.62*math.cos(i*.9+.3),.62*math.sin(i*.9+.3),.10,.17,mat(c,.5,bump=.5,esc=14),g,(1.2,.9,.6),14) for i,c in enumerate(C)]
def olive(f,n): g=vac(); plato(g,.5); [esf(.15*math.cos(i*2.1),.15*math.sin(i*2.1),.14,.11,mat('#7a8a2a',.2,co=.9),g,(1.2,1,1),14) for i in range(1)]; esf(.02,-.02,.17,.13,mat('#7a8a2a',.2,co=.9),g,(1.25,1,1),18); esf(.17,-.05,.17,.05,mat('#e0392b',.4),g,n=10)
def paella(f,n):
    g=vac(); torno([(.95,0),(1.08,.18),(1.04,.18),(.92,.04),(.01,.04)],mat('#3a3a42',.35,me=.8),g,n=60); torno([(1.0,.13),(.01,.17)],mat('#ffb52e',.7,bump=1,esc=28,var=.15),g,n=50); q=random.Random(4)
    for i in range(9): a=q.uniform(0,6.28); r=q.uniform(.2,.8); tubo([(r*math.cos(a)+.14*math.cos(b),r*math.sin(a)+.14*math.sin(b),.24) for b in(0,1,2,3,3.8)],.055,mat('#ff7a4a',.35,co=.6),g)
    [esf(q.uniform(-.7,.7),q.uniform(-.7,.7),.19,.06,mat(q.choice(['#3fae3c','#e0301e']),.5),g,n=8) for i in range(24)]; [esf(.85*math.cos(i*1.05),.85*math.sin(i*1.05),.22,.13,mat('#ffe04a',.4),g,(1,.5,1),12) for i in range(6)]; [torno([(.06,-.12),(.06,.12)],mat('#c0392b',.5),g,s*1.16,0,.18,n=10) for s in(-1,1)]
def croissant(f,n):
    g=vac(); plato(g,.75); m=mat('#d8852e',.35,co=.6,bump=.3,esc=8,var=.15)
    for i in range(9): a=math.pi*(.02+.96*i/8); r=.13+.13*math.sin(a); esf(.42*math.cos(a),-.05+.34*math.sin(a),.12+r*.8,r,m,g,(.75,1.1,1),18)
def cheese(f,n): g=vac(); caja(0,0,.05,1.9,1.0,.1,mat('#9a6a3c',.6,bump=.3,esc=6),g,.04); malla([(-.85,-.3,.1),(-.05,-.35,.1),(-.4,.35,.1),(-.85,-.3,.6),(-.05,-.35,.6),(-.4,.35,.6)],[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)],mat('#ffd23f',.5),g); [esf(-.6+.2*i,-.33+.0*i,.25+.13*(i%2),.06,mat('#e0a820',.6),g,n=10) for i in range(3)]; torno([(.30,.1),(.30,.34),(.01,.36)],mat('#fffaf0',.7,bump=.3,esc=20),g,.28,.12,0,n=30); torno([(.24,.1),(.24,.42),(.01,.44)],mat('#c8d8c0',.8,bump=1.,esc=9,var=.3),g,.66,-.22,0,n=26)
def spag(f,n):
    g=vac(); plato(g,.95); q=random.Random(1); m=mat('#ffd98a',.4,co=.4)
    for i in range(46): a=q.uniform(0,6.28); r=q.uniform(.15,.55); tubo([(r*math.cos(a+b)*(1-.05*k),r*math.sin(a+b)*(1-.05*k),.10+.30*(1-r)+.05*math.sin(k+i)) for k,b in enumerate((0,.7,1.4,2.1,2.8))],.028,m,g)
    esf(0,0,.42,.30,mat('#d8301e',.3,co=.6,bump=.8,esc=9),g,(1.2,1.1,.5),24); [esf(.2*math.cos(i*2.1),.2*math.sin(i*2.1)-.05,.58,.12,mat('#7a3018',.5,bump=.6,esc=12),g,n=16) for i in range(3)]; malla([(0,-.1,.72),(.16,-.02,.76),(.30,-.08,.70),(.16,-.18,.72)],[(0,1,2,3)],mat('#3fae3c',.5),g)
def dim(f,n):
    g=vac(); m=mat('#d8a860',.8,bump=.5,esc=20,var=.1); torno([(.72,0),(.74,.42),(.68,.42),(.66,.1),(.01,.1)],m,g,n=50); [torno([(.75,z),(.75,z+.05)],mat('#a87838',.8),g,n=50) for z in(.05,.33)]
    for i in range(5): a=i*1.257; x,y=(.36*math.cos(a),.36*math.sin(a)); torno([(.20,.14),(.24,.30),(.14,.46),(.04,.52)],mat('#fff6e8',.5),g,x,y,0,n=16,on=lambda b,j:.06*math.sin(b*8)*(j>1))
    [esf(.1*math.sin(i*2),0,.75+.25*i,.12+.04*i,mat('#ffffff',1,em=.2),g,n=12) for i in range(4)]
def phone(f,n): g=vac(0,0,.02); g.rotation_euler=(-.25,0,.2); caja(0,0,.62,.62,.09,1.2,mat('#23262e',.3,co=.8),g,.08); caja(0,-.05,.62,.55,.02,1.08,mat('#7ab8ff',.2,em=2 if f==0 else .15),g,.03); (0 if f==0 else [tubo([(0,-.065,.7),(a,-.065,.7+b)],.008,mat('#ffffff',.4,em=1),g) for a,b in((.25,.4),(-.24,.35),(.26,-.3),(-.2,-.45),(.02,-.55),(.26,.05))])
def soup(f,n): g=vac(); cuenco(g,.75,'#3f7ab8',.5); torno([(.64,.36),(.01,.40)],mat('#c0243a',.2,co=.7,bump=.3,esc=8),g,n=40); esf(-.1,-.05,.42,.16,mat('#ffffff',.5),g,(1.2,1,.5),14); [esf(.25*math.cos(i*2),.2*math.sin(i*2),.42,.04,mat('#5fae3c',.6),g,n=8) for i in range(6)]; [esf(.1*math.sin(i*2),0,.75+.25*i,.12+.04*i,mat('#ffffff',1,em=.2),g,n=12) for i in range(4)]
def soda(f,n): g=vac(); torno([(.72,0),(.95,2.2),(.92,2.2)],mat('#e0392b',.35,co=.5),g,n=44); [torno([(.72+.105*z,z),(.72+.105*(z+.2),z+.2)],mat('#ffffff',.4),g,n=44).__setattr__('scale',(1.005,1.005,1)) for z in(.5,1.1,1.6)]; torno([(.98,2.18),(.98,2.30),(.9,2.36),(.01,2.38)],mat('#f4f7fa',.4,co=.5),g,n=44); tubo([(.1,0,2.2),(.22,0,3.0),(.5,0,3.35)],.09,mat('#ffd23f',.4),g); texto3('SMALL',0,-.88,1.42,.5,mat('#1a1a3a',.5),g,.01)
def gavel(f,n): g=vac(0,0,.15); k=mazo(g); k.scale=(1.6,)*3; k.rotation_euler=(0,[-.9,-.2,1.35][f],0); caja(.95,0,-.05,.7,.7,.14,mat('#6b3a22',.5,co=.4),g,.05)
def tornado(f,n):
    g=vac(); q=random.Random(3); u=f/n
    for i in range(150):
        z=q.random()**.8*7.5; r=.25+.055*z*z*.55+.10*z; a=q.uniform(0,6.28)+u*6.28*(2 if i%2 else 1)*1.; cx=.35*math.sin(z*.8+u*6.28); esf(cx+r*math.cos(a),r*math.sin(a),z+.1,.20+.075*z,mat(['#8a7f78','#a0948a','#6f6660'][i%3],1,bump=.8,esc=2),g,(1.4,1.4,.62),12)
    for i in range(26): a=q.uniform(0,6.28)+u*6.28; r=q.uniform(.6,1.8); caja(r*math.cos(a),r*math.sin(a),q.uniform(.2,2.4),.24,.05,.14,mat(q.choice(['#a86a3a','#f4efe4','#4a8a4a']),.8),g,.01,rz=a,ry=a*3)
def splat(f,n):
    g=vac(0,0,1.); q=random.Random(5); m=mat('#e0301e',.18,co=.9); esf(0,0,0,.6,m,g,(1,.18,.9),26); [esf(.62*math.cos(i*.52)*q.uniform(.8,1.5),-.02,.6*math.sin(i*.52)*q.uniform(.8,1.5),q.uniform(.08,.2),m,g,(1,.3,1),12) for i in range(12)]; [tubo([(-.3+.2*i,-.05,-.3),(-.3+.2*i,-.05,-.75-.18*(i%3))],.05,m,g) for i in range(4)]; [esf(q.uniform(-.4,.4),-.12,q.uniform(-.3,.4),.04,mat('#ffe08a',.4),g,(1,.5,1.4),8) for i in range(9)]
def tom(f,n): g=vac(0,0,.5); esf(0,0,0,.42,mat('#e0301e',.2,co=.9),g,(1,1,.86),26); [malla([(0,0,.36),(.2*math.cos(i*1.257-.25),.2*math.sin(i*1.257-.25),.36),(.38*math.cos(i*1.257),.38*math.sin(i*1.257),.30),(.2*math.cos(i*1.257+.25),.2*math.sin(i*1.257+.25),.36)],[(0,1,2,3)],mat('#3f8a3a',.6),g) for i in range(5)]
def ball_(f,n):
    g=vac(0,0,.5); g.rotation_euler=(.5,.3,0); esf(0,0,0,.5,mat('#fffdf6',.3,co=.6),g,n=48); P=(1+5**.5)/2; V=[Vector(v).normalized() for v in [(0,a,b*P) for a in(-1,1) for b in(-1,1)]+[(a,b*P,0) for a in(-1,1) for b in(-1,1)]+[(a*P,0,b) for a in(-1,1) for b in(-1,1)]]
    for v in V: o=torno([(.19,0),(.17,.022),(.01,.045)],mat('#1c1c26',.35,co=.6),g,n=5,liso=False); o.location=v*.47; o.rotation_euler=v.to_track_quat('Z','Y').to_euler()
def hielo(f,n): g=vac(0,0,1.); m=mat('#bfe6ff',.06,co=1,bump=.2,esc=2); q=random.Random(f); [caja(q.uniform(-.7,.7),q.uniform(-.4,.4),q.uniform(-.6,.6),q.uniform(.6,1.1),q.uniform(.5,.9),q.uniform(.6,1.2),m,g,.08,rz=q.uniform(-1,1),ry=q.uniform(-1,1)) for i in range(5)]
OBJ=dict(baggs=(baggs,3,3.0,2.7),capy=(capy,8,3.4,2.2),bear=(bear,8,5.4,3.3),komodo_=(komodo_,8,6.6,1.9),monkey_=(monkey_,6,2.4,2.2),piranha=(piranha,4,2.6,2.2),rick=(rick,3,3.6,2.5),bus=(bus,3,7.2,3.9),scoot=(scoot,3,2.2,1.8),car_=(car_,3,3.8,1.8),truck=(truck,3,9.8,4.1),cake=(cake,1,2.1,1.9),stool=(stool,1,1.6,.9),sauce1=(sauce1,1,1.6,1.1),sauce2=(sauce2,1,1.6,1.1),sauce3=(sauce3,1,2.0,1.2),milk=(milk,1,1.2,1.6),hat=(hat,1,2.7,1.3),grill=(grill,1,2.7,3.),mate_=(mate_,1,1.2,1.5),meat=(meat,1,2.,.8),thali=(thali,1,2.3,.9),chai=(chai,1,1.,1.9),rice=(rice,1,2.3,1.1),olive=(olive,1,1.2,.5),paella=(paella,1,2.6,.8),croissant=(croissant,1,1.7,.8),cheese=(cheese,1,2.2,1.),spag=(spag,1,2.1,1.),dim=(dim,1,1.7,2.),phone=(phone,2,1.2,1.5),soup=(soup,1,1.8,2.),soda=(soda,1,2.4,3.8),gavel=(gavel,3,3.2,2.2),tornado=(tornado,8,9.,8.6),splat=(splat,1,2.2,2.2),tom=(tom,1,1.1,1.1),ball_=(ball_,1,1.15,1.1),hielo=(hielo,2,3.4,2.8))
if __name__=='__main__':
    import time
    P=int(sys.argv[1]); esc_=float(sys.argv[2]); os.makedirs('ob',exist_ok=True)
    cielo('#8ab8f0','#e8e0d0',.75); sol(.75,-.6,3.0,(1,.94,.84),.08); area(4,-9,5,0,0,1,330,5,(.8,.88,1)); area(-3,5,5,0,0,1,300,4,(1,.95,.85)); LU={o.name for o in S.objects}
    for n in sys.argv[3:]:
        fn,N,w,h=OBJ[n]; el=math.radians(24) if n in('sauce1','sauce2','sauce3','mate_','meat','thali','chai','rice','olive','paella','croissant','cheese','spag','dim','soup','grill','stool') else math.radians(5); prof=min(w,2.2 if n not in('meat','cheese','grill') else 1.1)
        for f in range(N):
            for o in [o for o in S.objects if o.name not in LU and o.type!='CAMERA']: D.objects.remove(o,do_unlink=True)
            __import__("base")._e.clear(); z=time.time(); fn(f,N); d=16; h_=h*math.cos(el)+prof*math.sin(el)*(el>.2); CAM.location=(0,-d*math.cos(el),h/2+d*math.sin(el)); CAM.rotation_euler=(Vector((0,0,h/2))-CAM.location).to_track_quat('-Z','Y').to_euler(); cd.type='ORTHO'; cd.ortho_scale=max(w,h); W=int(max(w,h)*esc_*w/max(w,h)); H=int(h_*esc_); prep(W,H,P,True); cd.ortho_scale=max(W,H)/esc_; S.render.filepath=os.path.abspath(f'ob/{n}_{f}.png'); bpy.ops.render.render(write_still=True); print('CUADRO',n,f,round(time.time()-z,1),flush=True)
