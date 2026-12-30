# golpes visuales extra para que siempre pase algo cada 2-3 s
from mot3 import *
E={}
def esc(k):
    def d(f):E[k]=f;return f
    return d
P=lambda t,a,b,i=.3,o=.25:env(t,a,b,i,o)
for t_,n_,g_ in((W_('f1',3),'pop_in',-15),(s('b1',.4),'pop_in',-15),(s('c2',.3),'pop_in',-15),(s('c4',1.6),'pop_in',-16),(s('c5',2.2),'whoosh_fast',-19),(s('d8',.1),'pop_in',-15),(s('d10',.1),'pop_in',-15),(s('e2',4.4),'rope_strain',-20),(s('e4',.1),'scoreboard_beep',-20),(s('e6',.4),'pop_in',-15),(s('e6',1.8),'pop_in',-15),(s('e7',.2),'pop_in',-16),(s('e8',1.0),'pop_in',-14),(W_('f1',7),'pop_in',-16),(W_('f1',10),'pop_in',-16),(s('f2',.2),'pop_in',-15),(s('f2',2.4),'impact_punch',-15),(s('f9',.4),'pop_in',-16),(s('g2',.3),'pop_in',-15),(W_('g2',6),'pop_in',-15),(s('g7',.1),'pop_in',-17),(s('g7',.8),'pop_in',-17),(s('g8',1.6),'pop_in',-15)):S(t_,n_,g_)
@esc('b')
def _(c,v,t):
    f=P(t,s('b1',.4),s('b2'));tit(c,'WHO GETS WHAT?',W/2,960,120,f,AM);ico(c,'scales',W/2-500,960,140,f,FA,rot=9*math.sin(t*4))
@esc('c')
def _(c,v,t):
    f=P(t,s('c2',.3),s('c3'));ban(c,'UR',1560,620,400,f,rot=3*math.sin(t*2.4))
    f=P(t,s('c4',1.6),s('c6'));chincheta(c,v,31.24,30.04,'CAIRO',f,dy=-90,tam=42)
    if s('c5',2.2)<=t<s('c6',.2):
        A,B=v.xy(32.6,30.6),v.xy(37.6,34.2)
        for i in range(5):
            g=F(t,s('c5',2.2)+i*.26,.8)
            if 0<g<1:q=eio(g);ico(c,'briefcase',lerp(A[0],B[0],q),lerp(A[1],B[1],q)-130*math.sin(q*3.14),86,1,[AM,FA][i%2],rot=20*math.sin(t*8+i))
@esc('d')
def _(c,v,t):
    f=P(t,W_('d1',2),s('d2'));caja(c,'91 YEARS',440,560,74,f)
    f=P(t,s('d8',.1),s('d9'));tit(c,'?',640,640+12*math.sin(t*6),230,f,RO)
    f=P(t,s('d10',.1),s('d11'));tit(c,'184,000?',560,500,150,f,AM,rot=-4)
@esc('e')
def _(c,v,t):
    X,Y_=v.xy(103.82,1.35);f=P(t,s('e2',4.2),s('e3'))
    if f:
        for i in range(3):ico(c,'thunder-struck' if i==1 else 'lightning-trio',X+190+i*150,Y_-40+10*math.sin(t*9+i),120*(1+.08*math.sin(t*11+i*2)),f,[AM,RO,AM][i])
    f=P(t,s('e4',.1),s('e5'));ico(c,'drum',1380,640+10*abs(math.sin(t*11)),190,f,AM,rot=5*math.sin(t*22))
    if t>=s('e6') and t<s('e7',.3):
        px,py=X+400,Y_+60
        for i,(n,t1) in enumerate((('wheat',s('e6',.4)),('water-drop',s('e6',1.8)))):
            f=P(t,t1,s('e7',.2));x=px-110+i*230;y=py-300;ico(c,n,x,y,150,f,[AM,'#5cc8ff'][i])
            if f:k=F(t,t1+.25,.2);c.drawLine(x-70,y+70,x-70+140*k,y+70-140*k,pt('#07131f',f,w=24));c.drawLine(x-70,y+70,x-70+140*k,y+70-140*k,pt(RO,f,w=13))
    f=P(t,s('e7',.2),s('e7',2.6));caja(c,'AUGUST 9, 1965',1330,430,64,f)
    f=P(t,s('e8',1.0),DUR,.35);
    if t>=s('e8'):x,y=v.xy(102.6,3.4);ico(c,'meal',x-390,y+150,190,f,AM,rot=6*math.sin(t*4))
@esc('f')
def _(c,v,t):
    f=P(t,W_('f1',3),W_('f1',7));tit(c,'ONE GIANT',W/2,960,150,f,AM)
    f=P(t,W_('f1',7),s('f2',.2));x,y=v.xy(-72,13.2);caja(c,'CARIBBEAN SEA',x,y,46,f,borde=FA)
    f=P(t,W_('f1',10),s('f2',.4));x,y=v.xy(-62.5,-4.2);caja(c,'AMAZON',x,y,46,f,borde=VE);ico(c,'jungle',x,y-90,100,f,'#7fe08a')
    f=P(t,s('f2',.2),s('f3'));ban(c,'GC',1610,780,330,f,rot=3*math.sin(t*2.5))
    f=P(t,s('f2',2.4),s('f3'));tit(c,'FOREVER!',900,950,150,f,'#ffffff',rot=-3)
    if s('f9',.2)<=t<s('f10'):
        A,B=v.xy(-74.4,6.2),v.xy(-80.2,8.7)
        for i in range(4):
            g=F(t,s('f9',.4)+i*.4,1.0)
            if 0<g<1:ico(c,'hearts',lerp(A[0],B[0],g),lerp(A[1],B[1],g)-120*math.sin(g*3.14),84,1,RO,rot=14*math.sin(t*6+i))
@esc('g')
def _(c,v,t):
    f=P(t,s('g2',.3),s('g3'));ban(c,'CA',470,700,380,f,rot=3*math.sin(t*2.5))
    f=P(t,W_('g2',6),s('g3'));caja(c,'5 STATES · 1 FLAG',470,900,54,f)
    x,y=v.xy(-88.9,13.7)
    for i,(d,t1) in enumerate(((-150,s('g7',.1)),(150,s('g7',.8)))):f=P(t,t1,s('g8',.2));tit(c,'?',x+d,y+130+10*math.sin(t*6+i),150,f,AM)
    f=P(t,s('g8',1.6),s('g9',-.1));caja(c,'LAST ONE IN THE ROOM',x-250,y+240,50,f)
@esc('k')
def _(c,v,t):
    f=P(t,W_('k3',14),s('k4',.2),.5,.4);caja(c,'more than 100,000 people killed',W/2,1000,46,f,borde='#c9d1da')
