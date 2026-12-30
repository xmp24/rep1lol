"""arriba: un prado redondo al sol… que es la tapa de un botón verde gigante"""
from props import *
def isla():
    G=mat('#58b83c',.95,bump=1.,esc=7,var=.2); V=mat('#1fae45',.22,co=1.); V2=mat('#17873a',.3,co=.8); ME=mat('#c5cde2',.3,me=.8); AM=mat('#ffc928',.45,co=.4); NE=mat('#1b1d2a',.5,co=.3)
    with suelo(): torno([(6.9,-.12),(6.6,0),(.01,.0)],G,n=110)
    torno([(8.2,-3.2),(8.2,-1.4),(7.9,-.55),(7.3,-.16),(6.7,-.10),(6.5,-.2)],V,n=110); torno([(11.5,-6.2),(11.5,-3.6),(10.9,-3.1),(8.35,-3.1),(8.35,-3.6)],ME,n=110)
    for i in range(36): a=i*math.pi/18; caja(11.5*math.cos(a),11.5*math.sin(a),-4.9,.16,1.05,1.9,AM if i%2 else NE,None,0,rz=a)
    torno([(90,-6.4),(90,-6.2)],mat('#e9dcc0',.8,var=.04,esc=.3),n=60)
    q=random.Random(4); g=mat('#6fd04a',.9,var=.25,esc=3); vv,ff=[],[]
    for _ in range(4200):
        r=6.4*math.sqrt(q.random()); b=q.uniform(0,6.283); x,y=r*math.cos(b),r*math.sin(b); a=q.uniform(0,3.14); h=q.uniform(.06,.15); k=len(vv); dx,dy=math.cos(a)*.013,math.sin(a)*.013; vv+=[(x-dx,y-dy,0),(x+dx,y+dy,0),(x+q.uniform(-.05,.05),y+q.uniform(-.05,.05),h)]; ff.append((k,k+1,k+2))
    malla(vv,ff,g); flores(q,(-5.4,5.4),(-4.6,5),110,None,lambda x,y:x*x+y*y>33 or x*x+(y+1)**2<9)
    for i,(x,y,h) in enumerate(((-4.4,3.0,3.6),(4.5,3.2,4.1),(-2.2,5.0,3.2),(2.4,5.1,3.4))): arbol(x,y,h,q.choice(['#4fa23c','#7bb03a','#3f8f3a']),None,i)
    for i,(x,y,z,s) in enumerate(((-13,30,9,2.6),(12,34,13,3.),(0,40,18,3.4),(-24,44,16,3.6),(25,40,8,3.))): nube(x,y,z,s,None,i)
    caja(0,-12.3,-4.6,18.5,.4,3.2,NE,None,.2); caja(0,-12.25,-4.6,19.1,.3,3.8,AM,None,.25); texto3('DO NOT PRESS',0,-12.55,-4.6,2.5,mat('#ffd02c',.4,em=.7),None,.05)
    cielo('#3f9be8','#d8f0ff',1.); sol(.75,-.55,3.6,(1,.92,.78),.04); area(2,-13,7,0,0,1.6,520,7,(.8,.88,1)); area(-9,3,6,0,1.5,1.5,260,4,(1,.85,.6))
def anima(t): pass
