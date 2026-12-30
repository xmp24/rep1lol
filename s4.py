from comun import *
def par(c,v,ka,kb,ca,cb,ga=None,gb=None,a=.5):
    relleno(c,v,ga or pais(ka),ca,a,glow=1,bw=4);relleno(c,v,gb or pais(kb),cb,a,glow=1,bw=4)
def nada(c,v,P,Q,t,t0,dur,s,n,pat=True):
    """medida + patito nadando de P a Q"""
    distancia(c,v,P,Q,'',cl((t-t0)/.5),AM)
    a,b=np.array(v.xy(*P)),np.array(v.xy(*Q));f=cl((t-t0-.5)/dur);p=a+(b-a)*(.04+.92*eio(f));
    if t>t0:
        z=np.array([40.,0]);
        for i in range(3):
            r=((t*1.2+i/3)%1);c.drawOval(skia.Rect.MakeXYWH(p[0]-70*r-20,p[1]+20-16*r,140*r+40,32*r+8),pt('#ffffff',.6*(1-r),w=5))
        ico(c,'plastic-duck',p[0],p[1]-34+math.sin(t*6)*7,130,cl((t-t0)/.3),AM,flip=b[0]<a[0],rot=math.sin(t*5)*7)
    tit(c,s,540,330,230,AM,cl((t-t0)/.3))
    tit(c,n,540,480,92,BL,cl((t-t0-.25)/.3))
ISL=pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'islas.pkl'),'rb'));US_,RU_=ISL['pq'];_o=sorted(ISL['dio'],key=lambda p:-p.area);GR,GU=Geo(_o[0]),Geo(_o[1]);SAI=Geo(max(ISL['sai'],key=lambda p:p.area))
GD=(-168.97,65.75)
def f_dio(c,v,t):
    ga=Geo(pais('RU').g.intersection(box(-169.5,65.5,-169,66)));return ga
_g={}
def geo(k,b):
    if (k,b) not in _g:_g[k,b]=Geo(pais(k).g.intersection(box(*b)))
    return _g[k,b]
BR=(-169.6,65.5,-168.99,66);BU=(-168.99,65.5,-168.6,66)
def dio(c,v,t,nom=True):
    relleno(c,v,GR,RO,.62,glow=1,bw=4);relleno(c,v,GU,AZ,.62,glow=1,bw=4)
    L=[(-168.977,65.4),(-168.977,66.1)];frontera(c,v,L,1,'#ffffff',4,.8,.9,3,t*3)
    if nom:x,y=v.xy(-169.06,65.80);X,Y2=v.xy(-168.93,65.74);ban(c,'ru',x-215,y+90,170,1);ban(c,'us',X+215,Y2+30,170,1)
def e1(c,v,t,d):
    dio(c,v,t);nada(c,v,US_,RU_,t+.6,0,3.2,'3.8 KM','FROM USA TO RUSSIA')
def bri(c,v,t,ka,kb,ca,cb,P,Q,km,sub_,fa,fb,ra=60,rb=60,ga=None,gb=None,t0=1.3,na=None,nb=None,bx=(0,0),by=(0,0)):
    par(c,v,ka,kb,ca,cb,ga,gb)
    t=t if v.w<9 else -9
    if t<0:return
    x,y=v.xy(*fa);X,Y2=v.xy(*fb);cara(c,x,y,ra,t,'feliz',cl((t-.5)/.3));cara(c,X,Y2,rb,t,'guau' if t<t0+1 else 'feliz',cl((t-.6)/.3),sem=2)
    ban(c,ka.lower(),x+bx[0],y+bx[1],140,cl((t-.5)/.3));ban(c,kb.lower(),X+by[0],Y2+by[1],140,cl((t-.6)/.3));nada(c,v,P,Q,t,t0,3.4,km,sub_)
def e2(c,v,t,d):bri(c,v,t,'FR','GB','#4a6cff','#e0384a',(1.605,50.881),(1.357,51.131),'33 KM','FRANCE TO ENGLAND',(2.0,50.45),(.62,51.32),62,62,bx=(170,-60),by=(-60,-170))
def e3(c,v,t,d):bri(c,v,t,'ES','MA',NA,'#19b36b',(-5.62,36.0),(-5.44,35.915),'14 KM','EUROPE TO AFRICA',(-5.62,36.42),(-5.55,35.5),58,50,bx=(190,-40),by=(200,10))
def e4(c,v,t,d):
    bri(c,v,t,'DK','SE','#e0384a','#2f80ff',(12.622,56.044),(12.677,56.067),'4 KM','DENMARK TO SWEDEN',(12.36,55.92),(13.0,56.1),55,55,bx=(-30,170),by=(60,170))
    if t>3.3:x,y=v.xy(12.62,56.04);eti(c,"HAMLET'S CASTLE",x-200,y-150,cl((t-3.3)/.3),None,36,punta=(x,y))
def e5(c,v,t,d):
    b=(142.4,-9.5,142.9,-9.36);bri(c,v,t,'AU','PG','#ffd23f','#e0384a',(142.637,-9.374),(142.633,-9.332),'4.6 KM','AUSTRALIA TO PAPUA NEW GUINEA',(142.69,-9.40),(142.62,-9.18),20,60,ga=SAI,bx=(170,120),by=(-260,-30))
def e6(c,v,t,d):
    if v.w>9:
        relleno(c,v,pri('RU',1),RO,.45,glow=1);relleno(c,v,pri('US',3),AZ,.45,glow=1);x,y=v.xy(-175,66.7);cara(c,x,y,60,t,'enfado');X,Y2=v.xy(-162.5,65.2);cara(c,X,Y2,60,t,'enfado',sem=1)
        relleno(c,v,Geo(pais('RU').g.intersection(box(-180,60,-169.1,72))),RO,.45,glow=1)
    dio(c,v,t,t>1.6)
    if t>1.9:
        q=cl((t-1.9)/.3);x,y=v.xy(-169.06,65.80);X,Y2=v.xy(-168.93,65.74);eti(c,'TOMORROW',x-215,y+215,q,None,46,'#ffffff',1,'#7a1420');eti(c,'TODAY',X+215,Y2+155,q,None,46,'#ffffff',1,'#123a7a');tit(c,'21 HOURS|*APART',540,300,175,BL,cl((t-1.9)/.3))
def e7(c,v,t,d):
    dio(c,v,t);nada(c,v,US_,RU_,t+.4,0,3.2,'1987','AN AMERICAN ACTUALLY DID IT')
DZ=[-168.985,65.757]
E=[Esc(3.6,[[0,*DZ,.62,16,-4],[3.6,*DZ,.52,24,3]],e1,'You could swim from *America to Russia.*',ef=[(0,'impact_big',-7),(.3,'pop_in',-9)]),
Esc(7.4,[[0,-2,49,34,18,3],[1.2,1.35,50.98,4.3,20,-4],[7.4,1.4,51.0,3.0,30,3]],e2,[(.1,2.0,'But first, the *famous one.*'),(2.0,4.8,'Swimmers cross the *English Channel*'),(4.8,7.3,'since *1875.* The duck is slower.')],corte=True,ef=[(.2,'whoosh_heavy',-10),(1.3,'impact_punch',-9),(1.8,'mud_squelch',-18)]),
Esc(6.8,[[0,-1,45,22,22,-3],[1.4,-5.5,35.92,4.0,22,4],[6.8,-5.53,35.95,2.5,32,-3]],e3,[(.1,2.4,'Now swim to *another continent.*'),(2.4,6.7,'*Spain* and *Morocco* can see each other.')],ef=[(0,'whoosh_passby',-8),(1.3,'impact_punch',-9)]),
Esc(6.8,[[0,5,50,24,22,3],[1.5,12.68,55.98,1.9,22,-4],[6.8,12.67,56.02,1.25,32,3]],e4,[(.1,2.4,'Even closer: *Denmark* and *Sweden.*'),(2.4,6.7,'From the castle, you *see the other side.*')],ef=[(0,'whoosh_passby',-8),(1.3,'impact_punch',-9),(3.3,'pop_in',-9)]),
Esc(7.0,[[0,125,8,60,20,-3],[1.6,142.66,-9.33,1.5,22,4],[7,142.65,-9.33,.85,32,-3]],e5,[(.1,2.4,'*Australia* looks alone. *It is not.*'),(2.4,6.9,'One of its islands almost touches *Papua New Guinea.*')],corte=True,ef=[(.2,'whoosh_heavy',-10),(1.3,'impact_punch',-9)]),
Esc(7.2,[[0,-169.5,65,40,14,3],[1.7,-169,65.7,15,20,-3],[2.4,*DZ,.75,24,-3],[7.2,*DZ,.62,32,3]],e6,[(.1,1.8,'And the craziest one:'),(1.8,7.1,'Two islands. Two countries. *Two different days.*')],corte=True,ef=[(.2,'riser',-11),(1.9,'impact_big',-6)]),
Esc(6.2,[[0,*DZ,.62,32,3],[6.2,*DZ,.62,16,-4]],e7,[(.1,2.9,'Lynne Cox swam it in *icy water.*'),(2.9,6.1,'Would *you* try it?')],ef=[(0,'crowd_cheer',-13),(.1,'impact_punch',-9)])]
V=Vid('swim_from_usa_to_russia',E,4,32)
