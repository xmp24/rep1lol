from g2 import *
import cap
# ======================================================== 1867
musica('Winter',0,1.,20);anio(1867.2,1.5)
titulo('1867','The frozen joke')
cam(-158,60,80,30,0,3);RUS=Geo(pais('RU').g.intersection(box(-180,50,-160,75)).union(pais('RU').g.intersection(box(100,40,180,80))))
cam(-150,61,58,32,0,2.4);tin(AK,'#8f6bff',7.6,.2,.5,(-152,60),1.);rot(-152,64.5,'RUSSIAN AMERICA',1.7,6.5,.6,'#e8dcff')
P('Two years later, *Russia* has a problem.',2.4);P('It owns a giant piece of North America that it can’t defend, *and it needs money.*')
ico('candle-flame',5.,.2,.2,.36,220,'#ffcf7a',s='MARCH 30, 1867 – 4 A.M.');osc(.45,5,.1);P('So one night, the Russian ambassador and the American *secretary of state* stay up until morning and close a deal.')
limpia(T_());anio(1867.82,.4);tin(AK,AZ,3.,0,.55,(-140,60),1.2);rot(-152,65.6,'ALASKA',2.4,8,.4);cuen(0,7.2,'MILLION DOLLARS',5.2,.1,1.6,.28,.33,190,pre='$',dec=1);cuen(0,2,'AN ACRE',4.4,1.2,.8,.72,.33,190,suf='¢')
P('*Alaska.* 7.2 million dollars.',2.8);P('About *two cents* an acre.',2.4)
gor('SEWARD’S ICEBOX',3.6,.5,.5,.32,190,'#bfe9ff',-4);nieve(6,.1);P('Some newspapers laugh. They call it *Seward’s Icebox.*',4.)
ico('gold-nuggets',4.,1.2,.3,.34,210,ORO,s='1890s: GOLD RUSH');ico('oil-rig',3.8,3.6,.7,.34,210,'#ffffff',s='1968: PRUDHOE BAY OIL FIELD');pin(-139.4,64.06,'KLONDIKE',None,None,4,1.2)
P('Thirty years later, there’s a *gold rush.*');P('A century later, one of the *biggest oil fields* in North America.');P('*Nobody’s laughing now.*',2.2)
# ======================================================== 1869
musica('Prelude_and_Action',0,1.);anio(1869.2,1.4)
titulo('1869','The last nail')
CP=[(-121.5,38.58),(-120.2,39.3),(-119,39.7),(-117.7,40.97),(-115.8,40.83),(-114,41.3),(-112.55,41.62)];UP=[(-95.95,41.26),(-98.3,40.9),(-100.8,41.1),(-103,41.15),(-104.8,41.14),(-107.2,41.8),(-109.2,41.6),(-111,41.2),(-112,41.25),(-112.55,41.62)]
cam(-108.5,40.2,31,34,0,2.4)
def via_tren(L,d,dt=0.,mv=9.,color='#ffffff'):
    q0=ruta(L,60)
    def f(c,v,t,u):
        k=env(t,0,d,.2,.5);g=eio(t/mv);q=v.xyn(q0);e=linea(c,q,g,'#2a1c12',15,0,k);linea(c,q,g,color,6,.4,k,1.3)
        imagen(c,icono('steam-locomotive','#ffffff'),e[0],e[1]-40,100,k,0,flip=L[0][0]>L[-1][0] is False and False,sombra=5);humo(c,e[0],e[1]-86,t,26,5,'#e9e9e9',.5*k)
    ev('l',T_()+dt,d,f);sfx('tren',T_()+dt,.5)
via_tren(UP,20,.4,14.,'#8db4ff');via_tren(CP,20,.4,14.,'#ffcf7a');pin(-95.95,41.26,'OMAHA','Union Pacific',None,6,.4,'#8db4ff');pin(-121.5,38.58,'SACRAMENTO','Central Pacific',None,6,.8,'#ffcf7a')
P('Two railroads are *racing toward each other.*');P('From the east, thousands of *Irish workers* and Civil War veterans.');P('From the west, up to *twenty thousand Chinese workers…*')
P('cutting tunnels through *solid granite,* sometimes only inches a day.');anio(1869.36,1.)
cam(-112.5,41.62,1.6,46,0,2.2);pin(-112.55,41.62,'PROMONTORY SUMMIT','May 10, 1869','railway',6,.8);P('May 10th, 1869. They *meet in Utah.*');fla(.1,ORO,.5,.7);temb(.5,12,.1);sfx('clavo',T_()+.1,1.);ico('nails',2.6,.1,.5,.33,230,ORO);P('One *golden spike.*',2.4)
cam(-97,39.5,58,26,0,2.);gor('“DONE.”',3.,.6,.5,.32,260,'#ffffff');[ola(-112.55,41.62,34,3.,.6+i*.35,ORO,1.6,0,5) for i in range(3)];sfx('telegrafo',T_()+.4,.7);P('A telegraph sends *one word* to the whole country.')
lin(UP[::-1],.4,0,'#ffffff',5,9);lin(CP[::-1],.4,0,'#ffffff',5,9);lin([(-95.95,41.26),(-91.5,41.6),(-87.6,41.9),(-83,41.5),(-79,40.6),(-74,40.7)],1.,0,'#ffffff',5,8.4);cuen(180,7,'DAYS TO CROSS THE CONTINENT (APPROX.)',4.8,.2,2.4,.5,.3,220);P('Crossing the continent used to take *months.* Now it takes *about a week.*',5.)
ico('padlock',4.2,.6,.5,.33,220,'#ff8a7d',s='CHINESE EXCLUSION ACT, 1882');P('And thirteen years later, Congress passes a law to *keep Chinese workers out.*')
# ======================================================== 1877-1890
musica('Burt\'s Requiem',0,1.,60);anio(1877.3,1.2);bw(.7,.9,1.)
titulo('1877','The promises that broke')
cam(-95,37.5,56,26,0,2.2);SURG=Geo([S(n).g for n in SEP]);tin(SURG,'#c0453b',4.6,.3,.45,(-84,33),1.4);P('Watch *two things* happen at the same time.',2.8)
cam(-86,33.5,28,30,0,2.);ico('vote',4.4,.2,.5,.33,220,'#ffffff');P('In the South, Black Americans had *voted, won elections,* and sat in Congress.')
tin(SURG,'#5a2420',14,.4,.5,(-84,33),2.4,.2);P('In 1877, the last federal troops protecting that are *pulled back.*');P('Within a generation, *most of it is gone.*')
gor('SEPARATE',5.6,.2,.5,.3,210,'#ffb0a6');P('New laws separate people *by color* in schools, trains and restaurants…');P('and keep Black citizens *from voting.*');P('It will last *more than seventy years.*')
BUF=nube_p(Geo(Polygon([(-112,48.5),(-99,48.5),(-97,44),(-97,33),(-103,31),(-105,38),(-110,43)])),120,12);cam(-104,41,32,30,0,2.2)
def bufalos(d,dt=0.,t1=2.2,dur=4.):
    def f(c,v,t,u):
        k=env(t,0,d,.6,.5);n=len(BUF)
        for i,p in enumerate(BUF):
            m=1-cl((t-t1-i/n*dur)/.4) if i<n-2 else 1
            if m>0:x,y=v.xy(*p);imagen(c,icono('bison','#3a2212'),x+math.sin(t*.8+i)*8,y,62*m**.5,k*m,flip=i%2)
    ev('l',T_()+dt,d,f)
bufalos(9.4,.1);P('In the West, the *buffalo* disappear.');P('There were *tens of millions.* By 1890, only a few hundred are left in the wild.')
TN=[(5.5,17800101),(4.4,18510101),(3.0,18680101),(1.7,18900101)]
RES=Geo(Polygon([(-104,49),(-97,49),(-97,43),(-99,37),(-103,34),(-105,40),(-111,45),(-112,49)]).buffer(.6));anio(1890.5,5.,.2)
def encoge(d,dt=0.):
    pas=[Geo(RES.g.buffer(-b)) for b in(0,.8,1.6,2.4,3.)]
    def f(c,v,t,u):
        k=env(t,0,d,.5,.6);i=min(4,int(t/(d*.72)*5));relleno(c,v,pas[i],'#e5383b',.30*k,ab=k,bw=6,borde='#ffd0c8')
    ev('t',T_()+dt,d,f)
encoge(7.6,.2);P('The nations of the plains lose their *food,* and then their *land.*',4.)
cam(-102.4,43.1,8,38,0,2.2);pin(-102.365,43.142,'WOUNDED KNEE','December 29, 1890',None,6,.8,'#c9d3de');osc(.4,7.5,.2);P('In 1890, at *Wounded Knee,* soldiers kill more than *two hundred and fifty Lakota.*');P('Many of them *women and children.*',2.8)
bw(1,1,1.2);cam(-97,38.6,60,24,0,2.4);gor('FRONTIER CLOSED',3.6,1.8,.5,.31,180,ORO);P('That same year, the census makes an announcement: *the frontier no longer exists.*');P('*The map is full.*',2.2)
# ======================================================== 1892
musica('Slice of Life',0,1.);anio(1892.01,1.);cam(-74.02,40.72,1.2,46,0,2.4)
titulo('1892','A million a year')
P('So now *the world* comes here.',2.);ico('torch',5.4,.1,.75,.36,280,'#8fe0c8',s='STATUE OF LIBERTY, 1886');P('In New York harbor there’s a new statue, *a gift from France.*')
pin(-74.04,40.699,'ELLIS ISLAND','January 1, 1892','cargo-ship',9,.3);P('And beside it, on January 1st, 1892, *a new door opens.*')
P('The first person through is a teenager from Ireland: *Annie Moore.*')
cam(-28,46,96,24,0,2.4);anio(1897.9,6.,.5)
for a_,cc,n_ in (((-7.5,53),'#8fe08f','IRISH'),((14,41),'#ffcf7a','ITALIANS'),((20,51.5),'#ff9a8f','POLES'),((28,51.5),'#9fc4ff','JEWS'),((10,52),'#ffe9b0','GERMANS'),((14,60),'#b8f0ff','SCANDINAVIANS')):
    flu([a_,((a_[0]-74)/2,(a_[1]+44)/2+5),(-74,40.6)],13,.2,cc,46,.13,1.6,5,2.6);rot(a_[0]+1,a_[1],n_,1.5,8,.6,cc)
cuen(0,12000000,'IMMIGRANTS THROUGH ELLIS ISLAND, 1892–1954',5.6,.6,3.4,.3,.3,170);P('Behind her will come *twelve million more.*');P('In 1907 alone, *more than a million.*')
P('Italians. Poles. *Jews* running from the Russian Empire.')
cam(-74.0,40.74,.9,50,0,2.4)
def torres(d,dt=0.,n=70):
    r=np.random.default_rng(6);L=[(-73.99+r.normal(0,.012)+(.35*(q:=r.random())-.1)*.12,40.70+q*.13,.4+r.random()) for _ in range(n)];L.sort(key=lambda p:-p[1])
    def f(c,v,t,u):
        k=env(t,0,d,0,.5)
        for i,(lo,la,h) in enumerate(L):
            g=eo((t-(i*31%n)/n*2.4)/.8)
            if g<=0:continue
            x,y=v.xy(lo,la);w=22;hh=h*190*g;c.drawRect(skia.Rect.MakeLTRB(x-w,y-hh,x+w*.3,y),pt('#d8c7a4',k));c.drawRect(skia.Rect.MakeLTRB(x+w*.3,y-hh,x+w,y),pt('#8f7c5c',k))
            for z in range(int(hh/16)):c.drawRect(skia.Rect.MakeXYWH(x-w+5,y-hh+6+z*16,w*.9,7),pt('#4a3f30',.8*k))
    ev('l',T_()+dt,d,f)
torres(7.6,.3);sfx('construye',T_()+.4,.5);P('They build the *subways,* the *bridges,* and the *skyscrapers.*')
P('And they fill the factories of a country that has just become *the largest economy in the world.*')
# ======================================================== 1898
musica('Hitman' if False else 'Prelude_and_Action',0,1.,30);anio(1898.12,1.6)
globo(4.4,[[0,-88,30,560],[4.4,-84,24,660]],0,.4)
titulo('1898','An empire by accident')
cam(-82.36,23.14,1.6,44,0,1.4,.6);esp(.3)
via([(-82.2,23.25),(-82.33,23.17),(-82.35,23.14)],'iron-hulled-warship',1.4,0,'#ffffff',130,1,3);pin(-82.35,23.14,'HAVANA','USS Maine, February 15, 1898',None,6,.2,RO)
P('1898. An American battleship *explodes* in Havana.');boom(-82.35,23.142,190,-.9,1.);fue(-82.35,23.142,6,-.8,60);temb(.8,20,-.9)
P('*Nobody knows for sure why.* The newspapers blame Spain.');P('The war lasts *less than four months.*')
def imperio(d,dt=0.):
    pass
globo(15.5,[[0,-75,20,600],[4,-90,15,620],[9,-190,14,640],[15.5,-160,20,640]],.1,.5)
for i,(iso,lo,la,n_) in enumerate((('PR',-66.4,18.2,'PUERTO RICO'),('CU',-79,21.8,'CUBA (OCCUPIED)'),('GU',144.8,13.4,'GUAM'),('PH',122,12,'THE PHILIPPINES'))):tin(pais(iso),ORO,14-i*.4,1.+i*1.4,.6)
tin(S('Hawaii'),ORO,6,9.2,.7)
def rot_g(L,d,dt=0.):
    def f(c,v,t,u):
        if not isinstance(v,Globo):return
        for i,(lo,la,n_,t1) in enumerate(L):
            if v.cara(lo,la)>.25 and t>t1:
                x,y=v.xy(lo,la);g=eb((t-t1)/.4);c.drawCircle(x,y,26*g,pt(ORO,.35));c.drawCircle(x,y,9,pt(ORO));texto(c,n_,x,y-34,'M9',40*g+.1,'#ffffff',env(t,0,d),borde='#06111d')
    ev('l',T_()+dt,d,f)
rot_g([(-66.4,18.2,'PUERTO RICO',2.6),(144.8,13.4,'GUAM',5.5),(122,12,'PHILIPPINES',6.5),(-157,20.8,'HAWAII',9.6)],15,.2)
P('And a country that was born by *leaving an empire* suddenly has one.');P('*Puerto Rico. Guam. The Philippines.*',5.);P('And, that same summer, *Hawaii.*',4.)
# ======================================================== 1903
musica('Funshine',0,1.);anio(1903.96,1.6);cam(-75.67,36.02,1.3,46,0,2.)
titulo('1903','Twelve seconds')
pin(-75.668,36.02,'KITTY HAWK','December 17, 1903','biplane',6,.2);P('December 1903. A cold beach in *North Carolina.*');P('Two brothers who *fix bicycles* put an engine on a kite.')
def vuelo(d,dt=0.):
    def f(c,v,t,u):
        k=env(t,0,d,.3,.4);g=cl(t/5.);x=W*lerp(.2,.72,g);y=H*(.47-.05*math.sin(g*9)-.05*math.sin(g*3.14));c.drawOval(skia.Rect.MakeXYWH(x-90,H*.60,180,26),pt('#000000',.35*k,blur=10));imagen(c,icono('biplane','#ffffff',512),x,y,250,k,math.sin(t*3)*4,sombra=8)
        n=min(12,g*12);texto(c,f'{n:.1f} s',W*.5,H*.27,'A',200,ORO,k,extr=6,extc='#3b2c00')
    ev('s',T_()+dt,d,f);sfx('helice',T_()+dt,.6)
vuelo(6.4,.1);P('It flies for *twelve seconds.*',3.);P('*Remember that number too.* Twelve seconds.',3.6)
anio(1913.9,2.);cam(-83.1,42.37,1.6,46,0,2.2);pin(-83.1,42.405,'HIGHLAND PARK','Ford assembly line, 1913','factory',8,.8);P('In Detroit, *Henry Ford* asks a different question.');P('What if *the car comes to the worker?*')
def cadena(d,dt=0.):
    def f(c,v,t,u):
        k=env(t,0,d,.4,.4);y=H*.70;c.drawRect(skia.Rect.MakeXYWH(0,y,W,16),pt('#2b3440',k))
        for i in range(-1,40):x=(i*90+t*260)%(W+90)-45;c.drawCircle(x,y+8,9,pt('#7d8896',k))
        for i in range(8):
            x=(i*360+t*260)%(W+360)-180;imagen(c,icono('jeep' if False else 'city-car','#ffffff' if x>W*.55 else '#9aa7b5'),x,y-54,170,k,sombra=5)
        for i in range(6):imagen(c,icono('person',ORO),W*(.12+.15*i),y-150-abs(math.sin(t*6+i))*10,92,k)
    ev('s',T_()+dt,d,f);sfx('maquina',T_()+dt,.4)
cadena(10.6,.2);cuen(750,93,'MINUTES TO BUILD A MODEL T',5.6,.6,2.4,.5,.23,190);P('Building a *Model T* used to take more than twelve hours.');P('In a year, it takes about *ninety minutes.* The price collapses.')
P('And ordinary people get something only the rich had: *the freedom to leave.*')
anio(1914.5,1.4);P('Everything is *getting faster.*',2.);cam(10,48,46,26,0,2.4);boom(18.41,43.86,140,2.,.9);pin(18.41,43.86,'SARAJEVO','June 28, 1914',None,4,1.4,RO);P('And in Europe, somebody *shoots an archduke.*',3.6)
# ======================================================== 1917
musica('Round_Drums',0,1.);anio(1917.27,2.2)
titulo('1917','The party')
AL=Geo([pais(x).g for x in('GB','FR','IT','BE')]);CEN=Geo([pais(x).g for x in('DE','AT','HU')]);tin(CEN,'#5c6470',8,-1.2,.5);tin(AL,'#7a5cff',8,-.9,.4);fuegos([(2.9,50.4),(3.9,49.6),(5.4,49.2),(6.6,48.4)],7,-.5,34)
P('For almost three years, America *stays out* of the First World War.');P('In 1917, *it goes in.*',2.)
cam(-36,45,86,24,0,2.2)
for i in range(6):via([(-74,40.5-.2*i),(-50,43-i),(-20,47-1.2*i),(-2.2,47.2)],'iron-hulled-warship',4.,.2+.3*i,'#dfe8f5',90,-1,2)
cuen(0,2,'MILLION SOLDIERS CROSS THE OCEAN',4.,.4,1.6,.5,.28,190);P('*Two million soldiers* cross the ocean.',3.6);anio(1918.85,1.6)
cam(-95,38.5,58,24,0,2.2);bw(.5,.85,.8)
for i,(lo,la) in enumerate(((-96.8,39.1),(-71,42.3),(-75.2,40),(-87.6,41.9),(-90,30),(-122.4,37.8),(-104.9,39.7),(-84.4,33.7))):mancha(lo,la,7,6.4-i*.2,.2+i*.35,'#7a2bd6',2.4,.6)
cuen(0,675000,'AMERICANS KILLED BY THE FLU',4.6,1.2,2.,.5,.29,190,'#ffffff');P('Then a flu pandemic kills around *675,000 Americans.* More than the war.',5.6)
musica('Bollywood Groove' if False else 'Slice of Life',0,1.,50);bw(1,1,.8);anio(1920.6,1.4);noc(16.5,.62,.6,1.,.8,1.)
P('Then, peace. *And everybody wants to forget.*');ico('vote',4.2,.1,.3,.33,210,s='WOMEN VOTE NATIONWIDE');P('1920: *women win the right to vote* across the country.');ico('bottle-vapors' if False else 'wine-bottle',4.2,.1,.7,.33,210,'#ff9a8f',s='PROHIBITION');P('Alcohol is *banned,* so everyone learns where to find it.')
anio(1929.6,6.,0)
for i,n_ in enumerate(('pocket-radio','saxophone','film-projector','city-car')):ico(n_,3.6-i*.4,.1+i*.45,.2+.2*i,.33,190,[ORO,'#ff9ad0','#8fd6ff','#a6f28f'][i])
P('*Radio. Jazz. Movies. Cars.*',3.2)
def bolsa(d,dt=0.,cae=False):
    r=np.random.default_rng(3);n=90;a_=np.cumsum(r.normal(.9,1.6,n));a_=(a_-a_.min())/(a_.max()-a_.min());b_=np.r_[a_,1-np.linspace(0,.86,26)**.7+r.normal(0,.03,26)]
    def f(c,v,t,u):
        k=env(t,0,d,.4,.4);x0,y0,w,h=W*.16,H*.62,W*.68,H*.42;c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0-40,y0-h-60,w+80,h+110),30,30),pt('#04101e',.62*k));q=b_ if cae else a_;m=len(q);g=eio(t/(d*.75)) if not cae else (n/m+(1-n/m)*ei(cl(t/1.6)));X_=x0+np.arange(m)/(len(b_)-1)*w;Y_2=y0-q*h
        for i in range(5):c.drawLine(x0,y0-i*h/4,x0+w,y0-i*h/4,pt('#ffffff',.1*k,w=2))
        e=linea(c,np.stack([X_,Y_2],1),g,'#ff4d4d' if cae and g>n/m else '#4be08a',9,.7,k);c.drawCircle(float(e[0]),float(e[1]),16,pt('#ffffff',k));texto(c,'NEW YORK STOCK EXCHANGE',x0,y0-h-14,'M9',38,'#ffffff',.85*k,'l')
    ev('s',T_()+dt,d,f)
bolsa(8.6,.1);P('And the stock market only goes *one way.*');P('People borrow money to buy shares. The shares go up. *So they borrow more.*')
# ======================================================== 1929
musica('The_Complex' if False else 'Crisis',0,1.,30);anio(1929.82,1.);cam(-96,38.6,60,24,0,2.)
titulo('1929','The floor disappears')
bolsa(4.2,.0,True);sfx('caida',T_()+.4,.9);P('October 1929. In a few days, *billions of dollars* vanish.',4.);P('But the crash isn’t the disaster. *The disaster is what comes after.*')
BAN=nube_p(US48,260,21)
def bancos(d,dt=0.,t1=1.4,dur=5.5):
    r=np.random.default_rng(5).random(len(BAN))
    def f(c,v,t,u):
        k=env(t,0,d,.5,.5)
        for p,z in zip(BAN,r):
            x,y=v.xy(*p);o=(t-t1-z*dur*1.6)/.3;a=1 if o<0 else max(.0,1-o)
            if a>0:c.drawCircle(x,y,22,pt('#ffcf5a',.25*a*k));c.drawCircle(x,y,8,pt('#ffe9b0',a*k))
            else:c.drawLine(x-9,y-9,x+9,y+9,pt('#ff4d4d',.8*k,w=4));c.drawLine(x+9,y-9,x-9,y+9,pt('#ff4d4d',.8*k,w=4))
    ev('l',T_()+dt,d,f)
bw(.5,.8,1.);ter(.4,1);bancos(15.6,.1);anio(1933.2,7.,1.)
P('Banks close. When a bank closes, *your savings are gone.*');P('So everyone runs to take their money out, *and more banks close.*');cuen(0,9000,'BANKS FAILED (ESTIMATES: 7,000 – 9,000)',4.,.1,1.8,.5,.28,180,'#ffffff');P('*Thousands* of them.',2.4)
gente(20,5,4.8,.2,1.2,1.,'person',.5,.28,20,92,'#ffffff','#e0413a',False,'1933: 1 IN 4 WORKERS WITHOUT A JOB');P('By 1933, *one in four workers* has no job.',4.)
cam(-100,37.5,30,30,0,2.2);anio(1934.4,1.2)
def polvo(d,dt=0.,mv=16.):
    def f(c,v,t,u):
        k=env(t,0,d,1.,1.);r=np.random.default_rng(9).random((80,4))
        for q in r:
            g=t/mv;lo=-110+q[0]*12+g*36*(.5+.6*q[1]);la=33.5+q[2]*9+g*2.5+math.sin(t*.7+q[0]*9)*.4;x,y=v.xy(lo,la);z=v.s*(.7+1.3*q[3])*(1+g*.6);c.drawCircle(x,y,z,pt(['#5b3d20','#7a5531','#3e2a17'][int(q[1]*3)],.42*k*(1-.35*g),blur=z*.45))
    ev('l',T_()+dt,d,f);sfx('viento',T_()+dt,.9)
polvo(13,.2);P('Then *the sky turns black.*',2.4);P('On the plains, years of drought and bad farming *lift the soil into the air.*');cam(-84,38.5,52,26,0,3.4);P('Dust from the plains falls on ships *in the Atlantic.*')
cam(-108,36.5,34,30,0,2.2);flu([(-97.5,35.4),(-101.8,35.2),(-106.7,35.1),(-111.6,35.2),(-114.6,34.9),(-118.9,35.3)],7.4,.3,'#ffe9b0',70,.13,.5,6,2.4);lin([(-97.5,35.4),(-101.8,35.2),(-106.7,35.1),(-111.6,35.2),(-114.6,34.9),(-118.9,35.3)],2.4,.3,ORO,6,5,3.);via([(-97.5,35.4),(-106.7,35.1),(-111.6,35.2),(-118.9,35.3)],'old-wagon' if False else 'truck',5,.6,'#ffffff',110,-1,2)
P('Hundreds of thousands of families put what they have on a truck and drive to *California.*')
bw(1,1,1.6);ter(1,1.4);cam(-96,38.6,58,24,0,2.2);anio(1938,3.)
for i,(lo,la,n_) in enumerate(((-114.74,36.02,'dam'),(-118,47.96,'dam'),(-83.9,35.9,'dam'))):pin(lo,la,('HOOVER DAM','GRAND COULEE','TVA')[i],None,None,6,.4+i*.4,'#5fd0ff',0,-90,36)
puls=nube_p(US48,140,33);pun(puls,6.6,.2,'#a6f28f',6,2.6);P('*Franklin Roosevelt* puts millions to work building roads, dams, schools and parks.')
P('It helps. But it *doesn’t end* the Depression.',3.);osc(.5,2.8,.1);P('*Something much darker does.*',2.8)
# ======================================================== 1941
musica('Black_Vortex',0,1.,40);anio(1941.9,2.);cam(-172,30,66,26,0,.8)
CK.append([T_()+.9,-172,30,66,26,0]);titulo('1941','Sunday morning')
FL=[(-185,42),(-178,41),(-168,36),(-160,30),(-157.8,25.4)]
for i in range(6):via([(a_+.9*(i%3)-.9,b_+.9*(i//3)) for a_,b_ in FL],'carrier',4.2,.1+.1*i,'#ffb0a6',88,1,2)
rot(-157,17.6,'HAWAII',1.6,8,.2);P('December 7th, 1941. *Hawaii.*',3.);cale('DEC',7,1941,6,-.6,.84,.4,300)
cam(-157.95,21.36,.9,48,0,2.);P('7:55 in the morning. *Six Japanese carriers* have come within range.')
def aviones(L,d,dt=0.,n=9,ic_='airplane',col_='#ffb0a6',tam=70):
    q0=ruta(L,40)
    def f(c,v,t,u):
        q=v.xyn(q0)
        for i in range(n):
            g=(t-i*.16)/(d*.7)
            if 0<g<1:z=en_ruta(q,g);r=en_ruta(q,min(1,g+.02))-z;imagen(c,icono(ic_,col_),z[0]+(i%3-1)*70,z[1]+(i//3-1)*50,tam,1,math.degrees(math.atan2(r[1],r[0]))+45,sombra=4)
    ev('l',T_()+dt,d,f);sfx('avion',T_()+dt,.6)
pin(-157.95,21.365,'PEARL HARBOR',None,'battleship',8,-1.8,RO);aviones([(-158.1,21.75),(-157.99,21.5),(-157.93,21.3),(-157.8,21.1)],4.4,-.6);aviones([(-157.6,21.7),(-157.85,21.45),(-158,21.3),(-158.2,21.1)],4.4,.8)
for i in range(9):boom(-157.95+.03*math.sin(i*2.3),21.36+.018*math.cos(i*1.7),100+i%3*30,1.+i*.42,.55)
fuegos([(-157.955,21.363),(-157.94,21.35),(-157.97,21.37),(-157.93,21.372)],7,1.6,50);temb(4,7,1.)
cuen(0,2403,'AMERICANS KILLED',4.4,1.6,2.,.5,.27,190,'#ffffff');P('In less than two hours, more than *2,400 Americans* are dead.',4.6);P('The next day, *the country is at war.*')
musica('Heroic_Age',0,1.,40);anio(1943.5,3.);cam(-90,39.5,46,26,0,2.2);pin(-83.55,42.24,'WILLOW RUN','one bomber per hour','factory',7,.6);P('Car factories *stop making cars.*');
aviones([(-83.5,42.2),(-79,42),(-74,41),(-66,42)],7,0,14,'airplane','#dfe8f5',76);P('At one plant near Detroit, a *bomber* rolls off the line *every hour.*')
P('*Women* build the ships and the planes.',2.4);cuen(0,296601,'AIRCRAFT BUILT DURING THE WAR',4.4,.1,2.4,.3,.3,180);P('By the end, the country has made almost *three hundred thousand aircraft.*')
bw(.45,.8,1.);cam(-106,36.2,42,26,0,2.2)
CA=[(-118.15,36.73,'MANZANAR'),(-121.38,41.88,'TULE LAKE'),(-114.25,42.68,'MINIDOKA'),(-108.95,44.67,'HEART MOUNTAIN'),(-112.77,39.41,'TOPAZ'),(-102.26,38.05,'AMACHE'),(-114.3,34.15,'POSTON'),(-111.9,33.1,'GILA RIVER'),(-91.3,33.4,'ROHWER'),(-91.45,33.75,'JEROME')]
for i,(lo,la,n_) in enumerate(CA[:9]):pin(lo,la,n_,None,'barbed-wire' if False else None,8,.4+i*.22,'#ff8a7d',0,-70,30)
P('And at the same time, more than *a hundred thousand Japanese Americans,* most of them citizens, are locked in camps.');P('*For looking like the enemy.*',2.8);bw(1,1,1)
# ======================================================== 1944
musica('Hitman',0,1.);anio(1944.43,1.4);cam(-.9,49.75,3.2,42,0,2.4)
titulo('1944','The end, and the beginning')
for i in range(12):via([(-1.6+.24*i,50.6),(-1.4+.14*i,50.),(-1.25+.115*i,49.47-.012*i)],'iron-hulled-warship',3.2,.05*i,'#dfe8f5',66,1,3,bob=6)
for i,n_ in enumerate(('UTAH','OMAHA','GOLD','JUNO','SWORD')):pin(-1.17+.22*i,[49.41,49.37,49.35,49.34,49.30][i],n_,None,None,6,1.6+.15*i,ORO,0,-60,30)
[boom(-1.2+.1*i,49.33+.01*(i%3),60,1.8+i*.3,.4) for i in range(10)]
P('June 6th, 1944. *156,000 Allied soldiers* land in Normandy.');anio(1945.36,2.6)
cam(5,49.6,20,30,0,2.4);[lin(L,3.2,.4+i*.15,'#6aa0ff',14,3.4) for i,L in enumerate(([(-1,49.3),(2.3,48.9),(4.5,50.6),(7,51.6),(10.6,52.6)],[(-1,49.2),(1.6,48.2),(5.9,49),(8.3,50),(12.2,51.2)],[(5.5,43.3),(5.7,46),(7.5,48.4),(11.5,48.3),(12.6,48.6)]))];lin([(24,53),(19,52.3),(14.5,52.4),(13.4,52.5)],3.2,.6,'#ff6b5e',14,3.4)
P('Eleven months later, *Germany surrenders.*',3.8)
cam(150,24,80,24,0,2.4);ISL=[(159.9,-9.4,'GUADALCANAL'),(173,1.4,'TARAWA'),(145.7,15.2,'SAIPAN'),(141.3,24.8,'IWO JIMA'),(127.9,26.5,'OKINAWA')]
for i,(lo,la,n_) in enumerate(ISL):boom(lo,la,80,.8+i*.55,.4);pin(lo,la,n_,None,None,4,.8+i*.55,'#6aa0ff',0,-70,34)
lin([(z[0],z[1]) for z in ISL],3.,.8,'#6aa0ff',9,3);tin(pais('JP'),RO,6,.2,.6);P('But *Japan fights on.*',4.4)
musica(None,0);anio(1945.54,.8);cam(-106.42,33.25,2.6,44,0,2.6);noc(9.8,.45,.4,1.2,.05,0);pin(-106.48,33.68,'TRINITY','July 16, 1945  5:29 a.m.','nuclear',4,3.2,'#ffffff');mano(-106.33,32.83,.13,.07,3.,1.4)
P('And in the desert of New Mexico, not far from *those old footprints…*',4.6);cam(-106.48,33.98,2.3,42,0,2.4);P('scientists have built *something.*',2.8)
def hongo(lo,la,d,dt=0.,s=1.):
    def f(c,v,t,u):
        x,y=v.xy(lo,la);k=env(t,0,d,0,1.);
        if t<1.6:destello(c,W,H,t,1.8,'#fffdf0',1.)
        R=s*(60+260*eo(t/3.));h=s*(40+430*eo(t/4.))
        c.drawOval(skia.Rect.MakeXYWH(x-R*1.5,y-R*.28,R*3,R*.56),pt('#e8b27a',.35*k,blur=26));
        for i in range(12):q=i/11;w=R*(.20+.16*(q-.4)**2+.05*math.sin(i*2+t));c.drawOval(skia.Rect.MakeXYWH(x-w,y-h*q-w*.6,2*w,w*1.2),pt(mez('#c9702e','#f3d2a0',q),.75*k,blur=8))
        r=np.random.default_rng(4).random((26,2))
        for q in r:a=q[0]*6.283;z=R*.42;c.drawCircle(x+math.cos(a)*R*.62*q[1]**.5,y-h+math.sin(a)*R*.3*q[1]**.5,z*(.6+.5*q[1]),pt(mez('#ff9a3c','#ffe9c4',.5+.5*math.sin(a)*-1),.55*k,blur=z*.25))
    ev('l',T_()+dt,d,f)
hongo(-106.48,33.68,7.,.2);sfx('nuclear',T_()+.2,1.);temb(2.4,26,.3);P('July 16th, 5:29 in the morning.',2.8);P('For a moment, *there are two suns.*',3.6)
bw(.35,.6,1.);anio(1945.62,1.);cam(132,33.6,12,36,0,2.4);pin(132.455,34.394,'HIROSHIMA','August 6, 1945',None,7,1.);fla(1.6,'#fffdf0',1.2,.9);ola(132.455,34.394,1.3,6.,1.6,'#ffd9a0',2.,.25,6);P('Three weeks later, *Hiroshima.*',3.6)
pin(129.88,32.77,'NAGASAKI','August 9, 1945',None,6,.4);fla(.6,'#fffdf0',1.2,.9);ola(129.88,32.77,1.2,4.4,.6,'#ffd9a0',2.,.25,6);P('Three days after that, *Nagasaki.*',3.4);P('*The war is over.*',2.6)
globo(8.4,[[0,60,40,600],[4,0,42,620],[8.4,-120,50,620]],0,.6);tin(pais('US'),AZ,7.6,.6,.65);tin(pais('RU'),RO,7.6,1.,.6)
P('Europe is in ruins. Japan is in ruins.',3.4);P('And there are only *two giants* left standing.',4.6)
bw(1,1,.2)
