import sys; FINAL='final' in sys.argv
if FINAL: sys.argv.remove('final')
from base import *
import importlib
E=importlib.import_module('e_ment2' if FINAL else 'e_ment'); bolas(['ES','FR']); J=jardin(); MD=mat('#8a4b25',.55,bump=.25,esc=8,var=.12,co=.2)
# mesa de cumpleaños con mantel
MA=mat('#fffaf2',.85,bump=.12,esc=24); RO=mat('#ff5a7a',.8); n=120; v,f=[],[]; TX,TY,TA_,TB=-.15,2.0,1.75,.62
for j in range(9):
    w=j/8
    for i in range(n): a=2*math.pi*i/n; c_,s_=math.cos(a),math.sin(a); e=(abs(c_)**5+abs(s_)**5)**(-.2); k=1+(.05+.035*math.sin(a*26))*w; v.append((TX+TA_*c_*e*k,TY+TB*s_*e*(1+(.12+.09*math.sin(a*26))*w),.86-.62*w))
f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(8) for i in range(n)]+[tuple(range(n))[::-1]]; malla(v,f,MA,None,True)
for i in range(n): 
    if i%3==0: a=2*math.pi*i/n; k=1.05; e=(abs(math.cos(a))**5+abs(math.sin(a))**5)**(-.2); esf(TX+TA_*math.cos(a)*e*(k+.035*math.sin(a*26)),TY+TB*math.sin(a)*e*(1.12+.09*math.sin(a*26))-.01,.25,.035,RO,None,n=10)
# plato de tarta vacío con migas y un trocito
g_=mat('#ff9cc0',.3,co=.6); torno([(.26,0),(.24,.03),(.06,.08),(.05,.22),(.10,.27),(.52,.28),(.54,.32),(.50,.32),(.02,.30)],g_,None,TX,TY-.05,.87,n=56); q=random.Random(8)
for _ in range(60): a=q.uniform(0,6.28); r=.42*math.sqrt(q.random()); esf(TX+r*math.cos(a),TY-.05+r*math.sin(a),1.19+.01,q.uniform(.012,.034),mat(q.choice(['#e8b26a','#c98a4a','#fff4e4','#ff6f8f']),.9),None,(1,1,.8),8)
for a in range(7): esf(TX-.2+.055*math.cos(a*.9),TY-.18+.05*math.sin(a*.9),1.20,.034,mat('#fff6ea',.6),None,(1.2,1,.6),12)
# platos, vasos, gorrito, regalos
for x in(-1.35,1.05): torno([(.10,0),(.22,.03),(.24,.045),(.02,.03)],mat('#ffffff',.25,co=.5),None,TX+x,TY-.2,.87,n=36); torno([(.07,0),(.09,.22),(.08,.22),(.06,.03)],mat('#4aa8ff',.3,co=.6),None,TX+x+.32,TY-.05,.87,n=24)
def regalo(x,y,s,c1,c2):
    k=vac(x,y,0); caja(0,0,.5*s,s,s,s,mat(c1,.5,co=.3),k,.03); caja(0,0,.5*s,s*.18,s*1.02,s*1.02,mat(c2,.4,co=.4),k,.01); caja(0,0,.5*s,s*1.02,s*.18,s*1.02,mat(c2,.4,co=.4),k,.01); [esf(e*.16*s,0,1.08*s,.15*s,mat(c2,.4,co=.4),k,(1,.5,.6)) for e in(-1,1)]
regalo(-3.35,1.7,.75,'#8a4fe0','#ffd23f'); regalo(-2.75,2.35,.55,'#2fb56a','#ffffff'); regalo(3.35,2.7,.7,'#ff7a2e','#4aa8ff')
# globos
GL=[]
for i,(x,y,z,c) in enumerate(((-3.1,2.9,2.7,'#ff3b4e'),(-2.65,3.1,3.15,'#ffc83a'),(-3.5,3.2,3.35,'#4aa8ff'),(2.9,3.2,2.8,'#3fd06a'),(3.4,3.0,3.3,'#ff7ad0'),(2.55,3.4,3.4,'#8a4fe0'))):
    k=vac(x,y,z); torno([(.04,-.52),(.10,-.44),(.30,-.22),(.40,.08),(.36,.34),(.20,.52),(.01,.58)],mat(c,.18,co=1.),k,n=40); tubo([(0,0,-.5),(.08,0,-1.2),(-.05,0,-1.9),(.02*(x>0),0,-2.6)],.008,mat('#ffffff',.6),k); GL.append((k,i))
# banderines y cartel
P=[(-5.5+i*.28,3.6,3.9-.55*math.sin(((i%20)/20)*math.pi)) for i in range(41)]; tubo(P,.014,MA)
for i in range(0,40,1): x,y,z=P[i]; malla([(x-.12,y,z),(x+.12,y,z),(x,y-.01,z-.30)],[(0,2,1)],mat(['#ff3b4e','#ffc83a','#3fd06a','#4aa8ff','#ff7ad0'][i%5],.8))
# gorrito de fiesta de España (unidad r=1)
GO=vac(0,0,-50); torno([(.46,.86),(.24,1.32),(.02,1.80)],mat('#4aa8ff',.45,co=.4),GO,n=40); [torno([(.47-.13*k,.90+.25*k),(.45-.13*k,.97+.25*k)],mat('#ffd23f',.45,co=.4),GO,n=40) for k in(0,1,2)]; esf(0,0,1.84,.13,mat('#ff5a7a',.95,bump=.6,esc=14),GO)
flores(random.Random(9),(-5,5.5),(-3.4,-1.1),30); [copa(x,y,r*.5,r,'#4a9a3a',None,30+i,8) for i,(x,y,r) in enumerate(((-5.4,1.6,.8),(5.4,1.6,.9)))]
CF=[(esf(0,0,-20,1,mat(['#fff6ea','#ff6f8f','#e8b26a','#2f55d4','#ffffff','#e8323c','#ffc83a'][i%7],.6),None,(1,1,1),12),random.Random(i)) for i in range(150)]; CF=[(o,r.uniform(0,6.28),r.uniform(-.5,1.25),r.uniform(4,11),r.uniform(.05,.17)) for o,r in CF]
cielo('#3f9be8','#ffe7c4',.95); sol(.85,-.62,3.6,(1,.90,.74),.04); area(3,-10,4,0,0,1,260,5,(.75,.86,1)); [nube(x,48,z,s,None,k) for k,(x,z,s) in enumerate(((-17,16,2.6),(4,21,3.2),(22,15,2.4)))]
def pinta(t):
    P,Sx,rot=E.CH(t)['ES']; GO.location=P; GO.scale=Sx; GO.rotation_euler=(-.05,rot+.16,0)
    for k,i in GL: k.rotation_euler=(.05*math.sin(t*1.3+i),.07*math.sin(t*1.7+i*2),0)
    u=t-E.BUM
    for o,a,e,s,r in CF:
        if u<=0: o.location=(0,0,-20); continue
        d=s*(1-math.exp(-3.2*u))/3.2*2.0; o.location=(2.2+math.cos(a)*math.cos(e)*d,.9+math.sin(a)*math.cos(e)*d-1.2*u,1.5+math.sin(e)*d-2.2*u*u); o.scale=(r,)*3
if __name__=='__main__': corre(E,pinta)
