from comun import *
A=(66.67,25.28);B=(162.23,58.62);L,KM=gcl(A,B,1600)
LW=L.copy()
def e1(c,v,t,d):
    relleno(c,v,pais('PK'),'#19b36b',.6,glow=1,bw=4);x,y=v.xy(*A);f=.012+.05*eo(t/3.4);q=v.xyn(L[:400]);p=linea(c,q[:max(3,int(1600*f))],1,'#ff3b46',11,1.2)
    n=int(1600*f);carap(c,v,(69.4,30.2),62,t,'guau',mira=(-.5,.6));ico(c,'sailboat',p[0],p[1]-46+math.sin(t*5)*6,170,1,BL,flip=True,rot=math.sin(t*3)*6)
    tit(c,'32,090 KM|*ZERO TURNS',540,330,190,BL,cl((t+.3)/.3))
def e2(c,v,t,d):
    relleno(c,v,pais('PK'),'#19b36b',.65,glow=1,bw=3);relleno(c,v,pri('RU',1),'#3aa0ff',.4*cl((t-.4)/.4),bw=2.4)
    a=v.xy(*A);b=v.xy(*B);eti(c,'PAKISTAN',a[0]+40,a[1]+110,cl((t-.1)/.3),'pk',44,punta=a);eti(c,'KAMCHATKA',b[0]-110,b[1]-120,cl((t-.5)/.3),'ru',44,punta=b)
    f=cl((t-1.0)/.7);flecha(c,a[0]+20,a[1]-20,lerp(a[0],b[0],.55),lerp(a[1],b[1],.55),f,'#ffffff',18);aspa(c,lerp(a[0],b[0],.6),lerp(a[1],b[1],.6),95,cl((t-1.9)/.3))
    if t>2.6:
        q=v.xyn(L[:200]);linea(c,q,cl((t-2.6)/.8),'#ff3b46',11,1.2)
KT=[(0,.0),(2.2,3000),(5.0,5300),(6.6,7800),(9.4,11600),(12.4,15150),(13.6,16600),(18.6,27500),(20.4,30300),(23.2,31000),(25.2,KM)]
def km(t):
    for (a,x),(b,y) in zip(KT,KT[1:]):
        if a<=t<b:return lerp(x,y,(t-a)/(b-a))
    return KM
_kt=np.array([km(i/60) for i in range(0,1700)]);_kt=np.convolve(np.pad(_kt,30,mode='edge'),np.ones(61)/61,'valid')
def kms(t):i=min(len(_kt)-2,max(0,t*60));j=int(i);return lerp(_kt[j],_kt[j+1],i-j)
def pos(k):i=min(1598.999,k/KM*1599);j=int(i);return L[j]+(L[j+1]-L[j])*(i-j)
def fg(c,t):
    k=kms(t);p=pos(k);z=1+.55*(ss((t-3.2)/1)-ss((t-5.4)/1))+.9*(ss((t-19.4)/1)-ss((t-22.6)/1.2));G=Globo(W,H,float(p[0]),float(cl(p[1],-52,56)),620*z,0,-60);G.fondo(c,t);return G
def e3(c,G,t,d):
    for k,cc,a,b in(('MG','#2fd27a',3,6.5),('MZ',NA,3,6.5),('AR',AZ,11,15),('CL','#ff4f8b',11,15),('ZA','#ffd23f',6,9)):
        q=env(t,a,b,.4,.4)
        if q>0:G.relleno(c,pri(k,3),cc,.6*q,.9*q,3)
    k=kms(t);i=max(3,int(k/KM*1599)+1);lin_globo(c,G,L[:i+1],1,RO,12,1.2);p=pos(k);x,y=G.xy(*map(float,p));ico(c,'sailboat',x,y-44+math.sin(t*5)*7,150,1,BL,flip=t<10 or t>12.5,rot=math.sin(t*3)*7)
    def E_(s,lo,la,a,b,iso=None,dy=-110,dx=0):
        q=env(t,a,b,.3,.25)
        if q>0 and G.cara(lo,la)>.1:X,Y2=G.xy(lo,la);eti(c,s,cl(X+dx,230,850),Y2+dy,q,iso,40,punta=(X,Y2))
    E_('MADAGASCAR',46.7,-19.5,3.2,6.0,'mg',0,150);E_('MOZAMBIQUE',37,-15,3.4,6.0,'mz',-150,-60);E_('ANTARCTICA',-58,-64.5,11.2,14.2,'aq',150,-60);E_('CHILE & ARGENTINA',-69,-50,11.0,14.2,None,-170,30);E_('ALASKA ISLANDS',-176.6,51.9,19.6,22.8,'us',170,-100);E_('KAMCHATKA',160,56,23.2,27,'ru',-190,-40)
    c.save();R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(540-300,170,600,170),34,34);c.drawRRect(R,pt('#08131f',.8));c.drawRRect(R,pt('#ffffff',.9,w=4));odometro(c,500,302,min(k,32090),140,AM,'A','c');texto(c,'KM',715,300,'A',74,BL,1,'l',sombra=False) if 0 else texto(c,'KM',700,302,'A',70,BL,1,'l',sombra=False);c.restore()
    if t>25.2:
        fuegos_art(c,300,620,t-25.3,190,AM,1);fuegos_art(c,800,560,t-25.6,190,'#ff4f8b',2);fuegos_art(c,540,480,t-26,190,'#58d8ff',3)
def e4(c,v,t,d):
    f=cl(t/2.0)
    for off in(-360,0,360):
        q=LW.copy();q[:,0]+=off;linea(c,v.xyn(q),eio(f),RO,9,1.2)
    tit(c,'STRAIGHT?|*REALLY?',540,290,165,BL,cl((t-.2)/.3))
def fg5(c,t):
    G=Globo(W,H,40+t*36,-25+t*2,440,0,-40);G.fondo(c,t);return G
def e5(c,G,t,d):
    lin_globo(c,G,L,1,RO,13,1.3);tit(c,'NO CURVE.|*JUST A CURVED PLANET.' if t<3.9 else 'WOULD YOU|*SAIL IT?',540,250,150,BL,cl((t-.1)/.3) if t<3.9 else cl((t-3.9)/.3))
    f=(t*.16)%1;p=pos(f*KM)
    if G.cara(*map(float,p))>.1:x,y=G.xy(*map(float,p));ico(c,'sailboat',x,y-40,120,1,BL)
E=[Esc(3.3,[[0,66,26,42,22,-4],[3.3,65,22,54,28,3]],e1,'The longest *straight line* you can sail.',ef=[(0,'impact_big',-7),(.1,'whoosh_heavy',-10)]),
Esc(4.6,[[0,80,32,74,20,3],[1.2,112,33,117,8,0],[4.6,110,33,112,12,-2]],e2,[(.1,2.3,'From *Pakistan* to *Russia.*'),(2.3,4.55,'Asia blocks it. So go the *other way.*')],ef=[(0,'whoosh_passby',-8),(.1,'pop_in',-9),(.5,'pop_in',-9),(1.9,'buzzer',-14)]),
Esc(27.0,None,e3,[(.1,3.0,'Leave the beach. *Never turn.*'),(3.1,6.0,'Slip between *Africa* and *Madagascar.*'),(6.1,9.0,'Dive under *all of Africa.*'),(9.1,11.1,'Down to the *frozen south.*'),(11.2,14.2,'Thread the gap to *Antarctica.*'),(14.3,19.4,'Then 15,000 km of *nothing but Pacific.*'),(19.5,22.9,'Squeeze between two *Alaskan islands.*'),(23.1,25.2,'And finally hit land in...'),(25.2,26.9,'*Russia!*')],corte=True,fondo=fg,ef=[(3.2,'pop_in',-10),(6.1,'whoosh_passby',-9),(9.1,'whoosh_passby',-10),(11.1,'pop_in',-10),(14.3,'riser',-14),(19.5,'rope_strain',-12),(25.2,'impact_big',-7),(25.3,'fireworks',-10),(25.3,'crowd_cheer',-14)]),
Esc(4.2,[[0,60,12,330,0,0],[4.2,60,12,300,0,-3]],e4,[(.1,2.1,'On a flat map it looks *crazy.*'),(2.1,4.1,'But maps *lie.* Earth is round.')],corte=True,ef=[(.1,'slowmo_whoosh',-9),(2.1,'record_scratch',-12)]),
Esc(7.2,None,e5,[(.1,3.8,'On a globe, it is *perfectly straight.*'),(3.9,7.1,'Two scientists found it in *2018.*')],corte=True,fondo=fg5,ef=[(0,'trophy_shine',-8),(3.9,'impact_punch',-9)])]
V=Vid('longest_straight_line_at_sea',E,4,0)
