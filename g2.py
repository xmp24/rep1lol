from g1 import *
import cap
def cuad(lo,la,w,h,color,lo2=None,la2=None,d=4.,dt=0.,mv=1.5,n=5,ic='person'):
    """fila de tropas que avanza de (lo,la) a (lo2,la2)"""
    lo2,la2=(lo if lo2 is None else lo2),(la if la2 is None else la2)
    def f(c,v,t,u):
        k=env(t,0,d,.3,.4);g=eio(t/mv)
        for i in range(n):
            for j in range(2):
                x,y=v.xy(lerp(lo,lo2,g)+(i-(n-1)/2)*w/n,lerp(la,la2,g)-j*h);s=54*v.W/2560;c.drawOval(skia.Rect.MakeXYWH(x-s*.35,y+s*.38,s*.7,s*.2),pt('#000000',.4*k));imagen(c,icono(ic,'#0a1420'),x+2,y+3+abs(math.sin(t*9+i))*-5*(g<1),s*1.12,k);imagen(c,icono(ic,color),x,y+abs(math.sin(t*9+i))*-5*(g<1),s,k)
    ev('l',T_()+dt,d,f)
def fuegos(L,d=4.,dt=0.,r=36):
    for i,(lo,la) in enumerate(L):fue(lo,la,d,dt+i*.12,r)
# ======================================================== 1754
musica('Crisis',0,1.);anio(1754.4,1.)
titulo('1754','The boy who started a world war')
cam(-79.68,39.87,1.6,46,0,2.4);pin(-79.665,39.879,'JUMONVILLE GLEN','May 28, 1754','oak-leaf',5,.6)
cuad(-79.9,39.8,.18,.05,'#ff8d86',-79.74,39.86,9.5,.3,3.);cuad(-79.5,39.95,.18,.05,'#c3b2ff',-79.6,39.9,9.5,1.5,2.5)
P('A young officer from Virginia goes into the forest to tell the *French* to go home.')
P('He finds a French patrol. *Somebody fires.*',3.2);fla(-.8,'#fff2c0',.3,.7);boom(-79.67,39.885,100,-.8);boom(-79.7,39.87,70,-.4);boom(-79.63,39.89,70,.1)
P('Fifteen minutes later, *a French officer is dead.*')
globo(11,[[0,-60,38,560],[4,-20,34,610],[11,50,26,640]],.2)
CLA=[(-79.7,39.9),(-71.2,46.8),(-61.5,14.6),(8,52),(-5.9,43),(80.3,13),(88.3,24),(-17,14.7),(121,14.6)]
for i,q in enumerate(CLA):boom(*q,80,1.+i*.75,.5);pu(*q,8-i*.6,1.+i*.75,'#ff7a2e',60)
P('That skirmish grows into a war fought on *several continents.*');P('The young officer’s name is *George Washington.*',4.6)
limpia(T_());CK.append([T_()-.01,-85,40,60,24,0]);anio(1763.2,1.5)
cam(-86,38,54,26,0,1.5);tin(FRANCIA,VI,1.4,0,.42);tin(FR_E,RO,13,1.2,.34,(-73,43),1.6);tin(FR_O,ORO,12.4,1.8,.34,(-95,30),1.4);tin(ESP_,ORO,12.4,1.8,.34,(-99,19.4),1.4);colonias(15,-.2,0.01,.5);
P('*Britain wins.* France loses almost everything it had here.')
P('It’s one of the biggest victories in British history. And the *beginning of the end.*')
ico('two-coins',4.5,.2,.5,.33,230,ORO);P('Because *wars cost money.*',2.2);P('And London decides *who is going to pay.*')
# ======================================================== 1773
anio(1773.95,2.);cam(-71.05,42.35,2.0,42,0,2.4)
titulo('1773','The tea')
for i,(a_,b_) in enumerate((('honeypot','SUGAR'),('scroll-unfurled','PAPER'),('teapot','TEA'))):ico(a_,5.6-i*.9,.1+i*1.35,.26+.24*i,.32,190,'#ffffff',s=b_)
P('A tax on *sugar.* A tax on *paper.* A tax on *tea.*',4.2);P('And *not one colonist* gets to vote on any of them.')
cam(-71.02,42.345,.62,48,0,2.);cale('DEC',16,1773,4.6,.3);pin(-71.05,42.352,'BOSTON',None,'teapot',6,.8,RO,0,90)
for i in range(3):via([(-70.93,42.31+.012*i),(-71.0,42.33+.01*i),(-71.03,42.343+.006*i)],'galleon',2.4,.1+.2*i,'#ffffff',120,-1,9)
P('A crowd boards *three ships* in Boston…')
cuen(0,342,'CHESTS OF TEA IN THE HARBOR',7.5,.2,2.4,.5,.24,180,'#ffcf7a')
def cajas(d,dt=0.,n=60):
    r=np.random.default_rng(2).random((n,4))
    def f(c,v,t,u):
        for q in r:
            z=t-q[0]*2.4
            if z<0:continue
            g=cl(z/.7);x,y=v.xy(-71.03+(q[1]-.35)*.12,42.343-(q[2])*.035);x0=x+(q[3]-.5)*60;h=(1-g)*g*4*120;imagen(c,icono('cargo-crate','#c98a4b'),lerp(x0,x,g),y-90*(1-g)-h+(math.sin(t*2+q[3]*9)*5 if g>=1 else 0),46,env(t,0,d,0,.4),q[3]*360*(1-g)+q[1]*40)
    ev('l',T_()+dt,d,f);[sfx('agua',T_()+dt+i*.5+.5,.4) for i in range(5)]
cajas(12,.1)
P('and throws *342 chests of tea* into the harbor.')
P('*London is furious.* It closes the port and sends soldiers.')
anio(1775.3,1.);cam(-71.2,42.44,.55,48,0,2.);pin(-71.23,42.449,'LEXINGTON','April 19, 1775',None,7,.6,RO)
cuad(-71.02,42.38,.10,.025,'#ff6b66',-71.19,42.435,11,.2,3.6,7);cuad(-71.255,42.452,.07,.02,'#8db4ff',None,None,10.5,.8,.1,4)
P('April 1775. In a village called *Lexington…*');P('about *77 militiamen* stand in front of hundreds of British soldiers.')
fla(1.,'#fff2c0',.3,.8);boom(-71.22,42.443,110,1.);sfx('disparo',T_()+1.,.9)
P('Somebody fires. *To this day, nobody knows who.*',4.)
# ======================================================== 1776
musica('Heroic_Age',0,1.);anio(1776.53,1.);bw(1,1,.5)
titulo('1776','Fifty-six signatures');ter(1.,.5)
cam(-75.16,39.95,1.6,44,0,2.2);cale('JULY',4,1776,5,.4,.82,.42);pin(-75.15,39.949,'PHILADELPHIA','Independence Hall','capitol',6,.6)
P('Philadelphia. Summer. *Fifty-six men* are about to sign a document…')
gor('ALL MEN ARE CREATED EQUAL',3.,.6,.5,.27,130,'#fff3cf',0,'pluma')
P('that says all men are *created equal.*')
gente(56,41,5.2,.1,1.2,1.4,'person',.5,.24,28,60,'#ffffff','#e0913a',False,'SIGNERS WHO OWNED ENSLAVED PEOPLE (EST. 41 OF 56)')
P('Many of the men in that room *own other human beings.*');P('That contradiction is there *from the first day.*')
cam(-77.5,37.5,30,28,0,2.2)
P('And if they lose this war, every signature on that page is *evidence of treason.*')
bw(.35,.95,1.);anio(1776.98,1.);nieve(15.5,.2);sfx('viento',T_()+.2,.5);cam(-74.9,40.25,1.7,44,0,2.2);gor('THEY ARE LOSING',2.3,0,.5,.30,150,'#ff6b5e',-3)
P('*They are losing it.*',2.4)
P('By Christmas, Washington’s army is *freezing, hungry, and almost gone.*')
P('Most of his soldiers can go home *in a week.*')
cam(-74.84,40.27,.62,50,0,2.);noc(9.5,.40,0,.6,.8,0);pin(-74.77,40.22,'TRENTON','Dec 26, 1776',None,6.5,1.2,RO);cuad(-74.95,40.31,.09,.02,'#8db4ff',-74.80,40.245,8.6,.4,5.4,7)
P('So on Christmas night, he does *something crazy.*');P('He crosses a *river full of ice,* in the dark, in a storm…');
boom(-74.77,40.22,120,.8);boom(-74.79,40.215,80,1.3);fla(.8,'#fff2c0',.3,.6)
P('and attacks at dawn. *He wins.*',2.8);bw(1,1,1.2)
P('It’s a small battle. *But the army doesn’t disappear.*')
anio(1778.1,1.6);cam(-40,42,78,24,0,2.2);tin(pais('FR'),VI,7,.4,.6,(2.3,48.8),1.);gor('PLOT TWIST',1.9,0,.5,.3,170,ORO,-4,'pop')
for i in range(4):via([(-4.8,47.2-.6*i),(-30,42-i),(-60,38-1.2*i),(-75.4,36.6-.2*i)],'galleon',4.4,1.2+.25*i,'#d7ccff',100,-1,3)
P('Then comes the twist. In 1778, *France* joins his side.');P('The country Washington *once helped to defeat.*')
anio(1781.8,1.2);cam(-76.35,37.15,2.0,46,0,2.2);pin(-76.51,37.23,'YORKTOWN','October 1781','castle',7,1.,RO)
for i in range(5):via([(-75.5,36.75+.09*i),(-75.85,36.9+.03*i),(-76.02+.02*i,36.96+.045*i)],'galleon',2.4,.4+.15*i,'#c3b2ff',92,-1,9)
cuad(-76.95,37.3,.3,.035,'#8db4ff',-76.63,37.2,9,1.6,2.6,7)
P('At Yorktown, the *French fleet* closes the sea, and *Washington* closes the land.')
ola(-76.51,37.23,.16,4.6,.1,'#ff5a4a',.8,.18,7);P('The British army *is trapped.*',2.8)
musica('Finally See The Light',0,1.)
anio(1783.7,1.4);cam(-86,38.5,44,26,0,2.4);MIS=[(-95.2,47.2),(-93.2,45),(-91.2,43),(-91,40.5),(-90.2,38.7),(-89.2,37),(-90.1,35.1),(-91.1,32.5),(-91.2,30.6)]
lin(MIS,2.4,2.,'#5fd0ff',9,9);cuen(1,2,'THE COUNTRY DOUBLES IN SIZE',3.4,5.8,1.,.72,.3,170,pre='×')
P('1783. *Peace.*',2.);P('The new country gets everything *up to the Mississippi.*');P('It *doubles in size* with one signature.')
P('They’ve beaten the greatest empire in the world.');P('Now they have to do something harder: *agree with each other.*')
# ======================================================== 1787
musica('Machinations',0,1.);anio(1787.5,1.5)
titulo('1787','The windows are closed')
cam(-78,38.2,30,30,0,2.2)
def tirones(d,dt=0.):
    L=[x for x in historia(17870801) if x['tipo']=='State']
    def f(c,v,t,u):
        k=env(t,0,d,.8,.8)
        for i,x in enumerate(L):
            a=math.atan2(x['G'].c[1]-39,x['G'].c[0]+77);m=22*k*(1+.6*math.sin(t*5+i*2));c.save();c.translate(math.cos(a)*m*1.3,-math.sin(a)*m);relleno(c,v,x['G'],[AZ,'#3f8cff','#6a5cff','#1fa3c9'][i%4],.5*k,ab=k,bw=3);c.restore()
    ev('t',T_()+dt,d,f)
tirones(8.6,.1)
P('Thirteen states. *Thirteen governments* pulling in thirteen directions.');P('The country is four years old *and already falling apart.*')
cam(-75.15,39.95,.8,48,0,2.2);pin(-75.15,39.949,'PHILADELPHIA','May – September 1787','capitol',9,.8);gente(55,0,5.,1.,9,1,'person',.5,.24,28,56,s='55 DELEGATES')
P('So in the summer of 1787, *fifty-five men* meet in Philadelphia.')
P('It’s hot. *They shut the windows anyway,* so nobody outside can listen.')
ico('scroll-quill',6,.4,.76,.36,270,'#fff3cf',s='THE CONSTITUTION');sfx('pluma',T_()+.4,.6)
P('They argue for *almost four months.*');P('And they come out with *four pages* that still run this country today.')
bw(.5,.85,.8);cam(-82,34.5,24,30,0,2.2);gor('3/5',4.4,.8,.5,.34,300,'#ffffff')
P('They also make a deal: each enslaved person counts as *three-fifths of a person* when dividing up power.')
P('They don’t solve the problem. *They hand it to their grandchildren.*');bw(1,1,1)
# ======================================================== 1790
musica('Noble_Race',0,1.,40);anio(1790.6,1.2);cam(-79,38.5,34,28,0,2.2)
titulo('1790','Count everybody')
P('*George Washington* becomes president.');P('And in 1790, the government *counts its people* for the first time.')
cuen(0,3929214,'PEOPLE IN THE FIRST CENSUS',6.2,.1,2.4,.5,.3,190)
P('*3.9 million.* About as many as live in the city of *Los Angeles* today.')
gente(20,4,4.2,.1,1.2,.8,'person',.5,.3,20,92,'#ffffff','#e0913a',False,'NEARLY 1 IN 5 IS ENSLAVED')
P('Nearly *one in five* of them is enslaved.',3.4)
anio(1803.25,7.,.2);cam(-85,37,32,30,0,3)
P('The counter moves. *Vermont. Kentucky. Tennessee. Ohio.*',4.4);P('The country is *pushing west.*',2.2)
cam(-90.1,30.6,8,40,0,2.6);lin([(-90.2,38.7),(-89.2,37),(-90.1,35.1),(-91.1,32.5),(-91.2,30.6),(-90.1,29.95),(-89.3,29.1)],2.2,.6,'#5fd0ff',11,8);pin(-90.08,29.96,'NEW ORLEANS','whoever owns it controls the river','ship-wheel',7,2.2,VI)
P('And then it hits a wall: *this river, and this port.*');P('Whoever owns it can *choke half the country.*');P('And it belongs to *Napoleon.*',2.4)
# ======================================================== 1803
musica('Take_a_Chance',0,1.)
titulo('1803','The best deal in history')
cam(-48,42,84,24,0,2.2);arc((-77,38.9),(2.35,48.85),2.6,.4,'#ffffff',5,3,.18,'galleon',tam=100);tin(pais('FR'),VI,8,1.8,.6,(2.3,48.8),1.);ico('money-stack',3.6,3.4,.5,.3,220,'#8fe08f',s='UP TO $10 MILLION')
P('President *Jefferson* sends a mission to Paris with one job: buy New Orleans.');P('He’s ready to pay up to *ten million dollars.* For a city.')
cam(-37,34,104,22,0,2.4);boom(-72.3,18.9,90,.5);fue(-72.3,18.9,4.6,.6,34);pin(-72.3,18.9,'HAITI','army lost',None,4,.5,RO);pin(-1.5,52.5,'BRITAIN','war is coming','crossed-swords',4,2.2,RO)
P('But Napoleon has just *lost an army in Haiti,* a new war with Britain is coming, and he needs cash.')
P('So the French ask a question *nobody expected.*')
osc(.72,3.6,.1);gor('“WHAT WOULD YOU GIVE US',3.2,.2,.5,.40,120,'#e3dbff',0,'pop');gor('FOR ALL OF IT?”',2.6,.9,.5,.53,190,ORO)
P('*All of it.*',3.2);anio(1803.99,.8,.3)
cam(-98,40,46,28,0,1.8);tin(LP,ORO,13,.6,.5,(-90.1,30),2.6);sfx('riser',T_()-.6,.6);sfx('impacto',T_()+2.6,.9)
cuen(0,828000,'SQUARE MILES',3.4,.8,2.,.26,.31,150);cuen(0,15,'MILLION DOLLARS',3.4,1.4,1.8,.74,.31,150,pre='$')
P('*828,000 square miles.* Fifteen million dollars.',4.2);cuen(0,4,'AN ACRE',2.6,.2,.6,.5,.32,210,suf='¢')
P('About *four cents an acre.*',2.4);P('They don’t have permission. It would take weeks to ask. *They sign.*');ico('quill-ink',2.6,-2.4,.76,.34,200,'#ffffff');sfx('pluma',T_()-2.2,.7)
P('And just like that, the United States *doubles in size.* Without firing a shot.')
NAT=[(-101,46.5,'MANDAN'),(-103,43.6,'LAKOTA'),(-99,41.3,'PAWNEE'),(-94,37.5,'OSAGE'),(-108.5,46.3,'CROW'),(-111.5,48.2,'BLACKFEET'),(-101.5,37,'COMANCHE'),(-94,33.6,'CADDO')]
for i,(a_,b_,n_) in enumerate(NAT):rot(a_,b_,n_,1.15,7,.2+i*.28,'#fff0cc')
P('There’s only one detail nobody mentions in the contract:');P('dozens of *Native nations* already live there. *Nobody asked them.*')
# ======================================================== 1804
musica('Journey of Hope',0,1.);anio(1804.4,.8);ter(.35,1)
titulo('1804','What did we buy?')
LC=[(-90.2,38.7),(-94.6,39.1),(-96.4,42.5),(-100.4,44.4),(-101.4,47.3),(-104,48),(-109,47.7),(-111.3,47.5),(-113.4,45),(-114.2,46.7),(-117,46.4),(-119,46.1),(-121.5,45.7),(-123.9,46.2)]
def niebla(L,d,dt=0.,mv=9.):
    q0=ruta(L,60)
    def f(c,v,t,u):
        k=env(t,0,d,1.,1.2);g=eio(t/mv);q=v.xyn(q0);n=max(2,int(len(q)*g));c.saveLayer(None,None);c.drawRect(skia.Rect.MakeWH(W,H),pt('#dfe7ec',.80*k));p=skia.Path();p.moveTo(*map(float,q[0]));[p.lineTo(*map(float,z)) for z in q[1:n]]
        for w,al in((430,.35),(330,.5),(230,.8),(150,1.)):c.drawPath(p,pt('#000000',al,w=w,bm=BM.kDstOut,blur=40))
        x,y=v.xy(-84,37);c.drawCircle(x,y,560,pt('#000000',1.,bm=BM.kDstOut,blur=160));c.restore()
    ev('n',T_()+dt,d,f)
cam(-106,43.5,42,28,0,2.2);niebla(LC,17,.1,11.5);via(LC,'canoe',11.5,.4,'#ffe14d',110,-1,5)
P('Now somebody has to *go and look.*');P('*Lewis and Clark* leave Saint Louis with about forty men and head into the unknown.')
P('They’re gone for *more than two years.*');anio(1805.9,2.,-1.5)
lin(LC,.6,.2,'#ffe14d',7,14);P('They make it to the *Pacific,* helped by Native nations all along the way…')
ico('person',5.4,.3,.3,.32,250,'#ffcf9a',s='SACAGAWEA');P('and by a Shoshone teenager who travels *with her baby on her back.*');P('Her name is *Sacagawea.*',2.)
anio(1806.75,1.);P('When they return, many people had already given them up *for dead.*');ter(1.,1)
# ======================================================== 1814
musica('Dangerous',0,1.);anio(1814.64,2.4);cam(-76.7,38.75,3,42,0,2.6)
titulo('1814','The White House is on fire')
for i in range(5):via([(-75.9+.05*i,36.9),(-76.15,37.6+.05*i),(-76.35+.03*i,38.2),(-76.42+.04*i,38.42+.03*i)],'galleon',3.4,.1+.18*i,'#ff9c94',92,-1,4)
P('1814. *The British are back.*')
cam(-77.02,38.9,.6,50,0,2.);noc(17.5,.36,1.,.9,.9,0);pin(-77.037,38.897,'THE WHITE HOUSE','August 24, 1814','capitol',9,.5,'#ff7a2e');cuad(-76.85,38.93,.07,.02,'#ff6b66',-76.99,38.905,8.5,.3,3.,6)
P('They march into Washington, walk into the *White House…*');P('and find *dinner still on the table.* They eat it.');fuegos([(-77.037,38.89),(-77.01,38.888),(-77.055,38.9),(-77.02,38.875)],7,.6,62)
P('Then they *burn the building down.*',3.);P('The country isn’t even forty years old, *and its capital is in flames.*')
cam(-76.57,39.25,.5,50,0,2.2);pin(-76.58,39.263,'FORT McHENRY','Baltimore',None,9,1.);noc(9.6,.38,.6,.4,1.6,0)
for i in range(11):arc((-76.47+.012*(i%4),39.19+.008*(i%3)),(-76.59+.012*(i%5)-.01,39.258+.006*(i%3)),.8,1.2+i*.55,'#ffb347',4,.3,.5,None,70)
P('A few weeks later, the same fleet attacks *Baltimore.*');P('It bombs the fort *all night.*')
def flagge(d,dt=0.):
    def f(c,v,t,u):
        k=env(t,0,d,.6,.4);X,Y_=W*.5,H*.33;w,h=420,250;c.drawLine(X-w/2,Y_-h/2-20,X-w/2,Y_+h,pt('#d9c08a',k,w=10));n=28
        for i in range(n):
            x=X-w/2+i*w/n;o=math.sin(t*5-i*.35)*10*(i/n);sh=.82+.18*math.cos(t*5-i*.35)
            for j in range(15):c.drawRect(skia.Rect.MakeXYWH(x,Y_-h/2+o+j*h/15,w/n+1,h/15+1),pt(mez('#000000','#c8202f' if j%2==0 else '#f4efe2',sh),k))
            if i<n*.42:c.drawRect(skia.Rect.MakeXYWH(x,Y_-h/2+o,w/n+1,h*8/15),pt(mez('#000000','#1f3270',sh),k))
        for q in range(15):
            i=(q%5+.7)*n*.42/5.6;x=X-w/2+i*w/n;o=math.sin(t*5-i*.35)*10*(i/n);imagen(c,icono('round-star','#ffffff'),x,Y_-h/2+o+h*8/15*(q//5+.55)/3.1,26,k)
    ev('s',T_()+dt,d,f)
flagge(8.4,.8)
P('And in the morning, a lawyer named *Francis Scott Key* looks through the smoke…');P('to see *which flag is flying.*')
P('He writes a poem about it. *You know the tune.*')
# ======================================================== 1830
musica('Burt\'s Requiem',0,1.);anio(1821.6,3.);cam(-86,33,28,30,0,2.6)
P('Spain signs *Florida* away in 1819. The states keep coming. And the settlers *want more land.*',5.)
anio(1838.4,2.2);bw(.55,.85,1.2);ter(.55,1.)
titulo('1830','The trail',color='#e9dcc3')
CHE=Geo(Polygon([(-86.4,34.2),(-86,35),(-84.4,35.5),(-83.2,35.2),(-83.5,34.2),(-85,33.8)]).buffer(.3))
cam(-85.5,34.2,13,36,0,2.4);tin(CHE,'#f0a93a',23,.4,.6,(-84.8,34.5),1.);rot(-84.85,34.55,'CHEROKEE',.72,12,.8,'#fff3d6');ico('open-book',4.6,3.,.8,.34,180,'#ffffff',s='CONSTITUTION & NEWSPAPER')
P('Here, in the southeast, live the *Cherokee.*');P('They have farms, schools, a *written constitution,* and a newspaper in their own language.')
ico('banging-gavel',3.4,.1,.5,.3,220,ORO,s='SUPREME COURT, 1832');P('Their fight goes all the way to the *Supreme Court.* And they *win.*');P('*It doesn’t matter.*',2.2)
P('Congress has passed the *Indian Removal Act,* and President *Andrew Jackson* wants them gone.')
cam(-90,35.2,22,30,0,2.6)
TR=[[(-84.8,35.1),(-86.8,36.1),(-88.6,37.1),(-90.2,37.4),(-92.5,37.4),(-94.7,35.9)],[(-85,34.7),(-87.5,34.8),(-90,35.1),(-92.3,34.8),(-94.8,35.6)],[(-89,33.2),(-91,33.6),(-93,34),(-95.3,34)],[(-85.9,32.6),(-88,32),(-90.5,31.2),(-92.8,34.2),(-95.7,35.6)],[(-88.9,34.4),(-90.2,35),(-93,34.7),(-96,34.4)],[(-82,28.5),(-85,28.6),(-90,29.3),(-92,33),(-96.3,35.1)]]
for i,L in enumerate(TR[:2]):lin(L,6,.3+i*.6,'#f0c27a',7,14,3.4);flu(L,18,.8+i*.6,'#fff0cf',30,.055,.25,5,8)
P('In 1838, soldiers pull families from their homes *at gunpoint.*');P('About *sixteen thousand* Cherokee are forced west.')
gente(16,4,4.6,.1,1.2,2.,'person',.5,.27,16,84,'#ffffff','#c9563c',True,'1 FIGURE = 1,000 PEOPLE');P('Around *four thousand* of them die.',4.2)
for i,L in enumerate(TR[2:]):lin(L,3.5,.2+i*.35,'#f0c27a',7,10,3.4);flu(L,12,.6+i*.35,'#fff0cf',22,.06,.25,5,5)
P('They aren’t the only ones. The *Choctaw,* the *Creek,* the *Chickasaw* and the *Seminole* go through it too.')
P('They call it *the Trail of Tears.*',3.4);bw(1,1,1.2);ter(1,1)
# ======================================================== 1836-1848
musica('Mechanolith',0,1.);cam(-101,28.6,36,28,0,2.4)
titulo('1836 – 1848','Sea to sea')
tin(MEXN,VE,1.2,0,.45);MEX2=Geo(MEXN.g.difference(S('Texas').g));tin(MEX2,VE,20,1.,.42,None,1,.5);rot(-104,27.4,'MEXICO',2.2,12,.3,'#d8ffe4');rot(-99.4,31.3,'REPUBLIC OF TEXAS',1.05,9,1.4);grieta([(-106.5,31.8),(-103,29.2),(-101,29.7),(-99.5,27.5),(-97.2,25.9)],3,.6,12,1.,'#120805','#ffe14d')
P('Meanwhile, down here, *Texas* breaks away from Mexico and becomes *its own country.*')
P('For almost ten years it has its own president, its own army, *and its own debts.*');anio(1845.99,2.2,-.6)
limpia(T_()+.5);P('In 1845 it *joins the Union.*',2.8)
anio(1846.6,.8);P('Mexico never accepted that. *War begins the next year.*')
cam(-101,24,30,30,0,2.2);lin([(-97.4,26),(-99.8,25.6),(-101,25.4)],1.6,.3,'#6aa0ff',10,6);via([(-90.1,29.2),(-95,24),(-96.1,19.3)],'galleon',2.4,.4,'#8db4ff',100,-1,2);lin([(-96.1,19.2),(-97.5,19.4),(-99.1,19.4)],1.6,2.8,'#6aa0ff',10,5);boom(-96.1,19.2,90,2.8);boom(-98.2,19.1,80,3.6);boom(-99.13,19.43,130,4.5);pin(-99.13,19.43,'MEXICO CITY','September 1847',None,4,4.2,VE)
P('American troops march all the way to *Mexico City.*',5.2);anio(1848.3,1.8)
cam(-108,32.6,44,28,0,2.2);rot(-103.6,26.4,'MEXICO',2.2,8,1.6,'#d8ffe4');tin(CESION,'#ff5a4a',10.5,.6,.42,(-106,32),2.);cuen(0,55,'OF MEXICO’S TERRITORY LOST',4.4,1.4,1.8,.74,.3,180,'#ff8a7d',suf='%')
P('When it’s over, in 1848, Mexico has lost *more than half of its territory:*');P('California, Nevada, Utah, New Mexico, *most of Arizona and Colorado.*')
cam(-121,38.6,3.4,42,0,2.4);cale('FEB',2,1848,8.6,.3,.78,.42,300);P('Now watch *these two dates.*',2.2);P('The treaty is signed on *February 2nd.*',2.4)
cale('JAN',24,1848,6.4,0,.22,.42,300);pin(-120.89,38.80,'SUTTER’S MILL','Coloma, California','gold-mine',8,1.);P('But on *January 24th,* nine days earlier, a carpenter in California…')
P('had seen something *shining in a river.*');fla(.1,ORO,.6,.8);gor('GOLD',3.,0.1,.5,.36,330,ORO);sfx('moneda',T_()+.2,1.)
P('*Gold.*',2.);P('Mexico had just signed away *one of the richest places on Earth.*');P('And nobody at the table *knew.*',2.4)
# ======================================================== 1849
musica('Mistake_the_Getaway',0,1.);anio(1849.5,.8)
titulo('1849','Everybody go')
cam(-95,18,130,18,0,2.2);SF=(-122.4,37.7)
for L,cc in(([(-90.2,38.7),(-96,41),(-106,42.4),(-114,41.5),(-121,38.7)],'#ffe14d'),([(-74,40.6),(-76,30),(-80,9.3),(-88,9),(-106,19),(-118,31),SF],'#ff9d5c'),([(-74,40.6),(-50,20),(-32,-8),(-45,-30),(-66,-56.5),(-78,-48),(-82,-15),(-105,15),(-121,33),SF],'#7fd4ff'),([(-71.6,-33),(-80,-15),(-105,12),(-121,33),SF],'#a6f28f')):lin(L,3.4,.2,cc,5,1.6,3);flu(L,5.6,.8,cc,46,.09,1.2,6,3)
for i,(a_,b_,n_) in enumerate(((-71.6,-33,'CHILE'),(-79.6,9,'PANAMA'),(-67.3,-55.9,'CAPE HORN'))):pin(a_,b_,n_,None,None,7,1.+i*.5,ORO,0,-80,38)
P('They come from everywhere. New York, Chile, *China, Australia.*',4.6)
cam(-122.2,37.75,1.4,46,0,2.6);pin(-122.42,37.78,'SAN FRANCISCO','from village to city','family-house',9,1.2)
BAR=[(-122.36+.02*(i%7)+.006*(i//7),37.72+.013*(i//7)+.004*(i%3)) for i in range(35)]
def barcos(d,dt=0.):
    def f(c,v,t,u):
        for i,p in enumerate(sorted(BAR,key=lambda q:-q[1])):
            g=eb(cl((t-(i*17%35)*.09)/.4))
            if g>0:x,y=v.xy(*p);imagen(c,icono('galleon','#e9dcc3'),x,y+math.sin(t*1.6+i)*3,64*g,env(t,0,d,0,.5),math.sin(t+i)*4,flip=i%2)
    ev('l',T_()+dt,d,f)
barcos(16,.8)
P('In a couple of years, San Francisco goes from *a village to a city.*');P('Sailors jump ship to dig, and *hundreds of empty boats* rot in the harbor.')
ico('war-pick',3.2,.1,.35,.34,210,s='MOST GO HOME POOR');ico('spade',4.,2.2,.65,.34,210,ORO,s='SHOVEL SELLERS: FINE');P('Most miners go home *poor.*',2.3);P('The ones who sell them the *shovels* do just fine.')
anio(1850.8,1.);cam(-98,38.5,56,26,0,2.2);P('California becomes a state in *1850.* And here comes *the problem.*')
LIB=['California','Iowa','Wisconsin','Illinois','Michigan','Indiana','Ohio','Pennsylvania','New York','New Jersey','Connecticut','Rhode Island','Massachusetts','Vermont','New Hampshire','Maine'];ESC=['Texas','Missouri','Arkansas','Louisiana','Mississippi','Alabama','Georgia','Florida','South Carolina','North Carolina','Virginia','Tennessee','Kentucky','Maryland','Delaware']
VIR60=Geo([S('Virginia').g,S('West Virginia').g])
GE=lambda n:VIR60 if n=='Virginia' else S(n)
def bandos(d,dt=0.,a=.5):
    for i,n in enumerate(LIB):tin(GE(n),'#3f8cff',d,dt+i*.05,a,GE(n).c,.5,.2)
    for i,n in enumerate(ESC):tin(GE(n),'#b8433a',d,dt+.8+i*.05,a,GE(n).c,.5,.2)
bandos(8.6,.1);gor('FREE?',4.6,.4,.36,.27,150,'#9cc4ff');gor('OR SLAVE?',3.8,1.4,.64,.27,150,'#ff9a8f')
P('Every new state has to answer one question: *free, or slave?*');P('And there’s no compromise *left.*',2.8)
# ======================================================== 1860
musica('Evil_March' if False else 'Volatile_Reaction',0,1.);anio(1860.9,1.6)
titulo('1860','The map tears')
SUR=Geo([GE(n).g for n in ESC]);PA=nube_p(Geo([S(n).g for n in('Georgia','Alabama','Mississippi','South Carolina','Louisiana')]),90,6);cam(-86,33.2,22,34,0,2.4);cultivos(8.6,'cotton-flower',.2,PA,50,'#ffffff');cuen(0,3950000,'PEOPLE ENSLAVED (CENSUS OF 1860)',4.4,.3,1.8,.5,.28,170,'#ffffff')
P('Nearly *four million people* are now enslaved in this country.');P('The *cotton* they pick is its biggest export.')
cam(-95,38.5,54,28,0,2.2);cale('NOV',6,1860,4.6,.3,.84,.4,290);P('November 1860. *Abraham Lincoln* is elected president.');P('In much of the South, he *wasn’t even on the ballot.*')
SEP=['South Carolina','Mississippi','Florida','Alabama','Georgia','Louisiana','Texas','Virginia','Arkansas','North Carolina','Tennessee']
VA2=S('Virginia')
def rompe(lista,d,dt=0.,paso=.75,sep=1.,ini=0):
    """estados que se levantan, se tiñen y se separan hacia el sur"""
    def f(c,v,t,u):
        k=env(t,0,d,.01,.6)
        for i,n in enumerate(lista):
            g=eio((t-i*paso)/.7) if ini==0 else 1.
            if g<=0:continue
            G=VA2 if n=='Virginia' else S(n);o=(10+58*sep*eio((t-len(lista)*paso*.55)/2.2)) if ini==0 else 68*sep
            c.save();c.translate(-o*.25*g,o*.9*g);relleno(c,v,G,'#a63a32',.62*g*k,ab=.9*k,bw=3,glow=max(0,1-(t-i*paso)/1.2)*1.5 if ini==0 else 0);c.restore()
    ev('t',T_()+dt,d,f)
    if ini==0:[sfx('impacto',T_()+dt+i*paso+.1,.45) for i in range(len(lista))]
anio(1861.1,4.5,.2);rompe(SEP[:7],12.6,.2,.68,0);
P('*South Carolina* leaves in December.',2.);P('Then Mississippi. Florida. Alabama. Georgia. *Louisiana. Texas.*',4.8);gor('7 STATES GONE',2.6,0,.5,.27,140,'#ff9a8f');P('Seven states are gone *before a single shot.*',3.)
cam(-79.9,32.74,1.,48,0,2.);anio(1861.28,.8);pin(-79.875,32.752,'FORT SUMTER','April 12, 1861','castle',6,.5,'#ff7a2e')
for i in range(9):arc((-79.96+.02*(i%4),32.70+.025*(i%4)),(-79.875+.004*(i%3),32.752),.7,1.2+i*.42,'#ffb347',4,.3,.55,None,80)
P('April 1861. *Fort Sumter.*',2.6);P('*The first shots.*',2.6)
anio(1861.6,1.);cam(-90,36,42,28,0,2.2);rompe(SEP[:7],8,-.2,0,0,1);rompe(SEP[7:],7.6,.6,.45,0);grieta([(-75.5,38),(-77.3,38.6),(-79.5,39),(-81.8,37.3),(-84,36.6),(-88,36.5),(-89.6,36.5),(-90.4,36.3),(-94.5,36.5),(-94.6,33.7),(-98,34),(-100,34.5),(-100,36.5),(-103,36.5)],7,2.4,20)
P('Then four more follow. *Eleven.*',3.);P('Both sides think it will be over *by summer.*')
# ======================================================== 1863
musica('Black_Vortex',0,1.);anio(1863.02,1.4)
titulo('1863','Three days in July')
rompe(SEP,20,-.5,0,0,1);P('*It lasts four years.*',2.);ico('breaking-chain',5.4,.2,.5,.3,250,ORO,s='EMANCIPATION PROCLAMATION')
P('On January 1st, 1863, *Lincoln* signs the Emancipation Proclamation.');P('The war to save the Union becomes a war *to end slavery.*')
cuen(0,200000,'BLACK SOLDIERS AND SAILORS (APPROX.)',4.4,.2,1.6,.5,.28,170,'#ffffff');P('By the end, close to *two hundred thousand Black men* will have fought for that.')
anio(1863.5,1.);cam(-77.3,39.2,5,40,0,2.2);lin([(-77.9,38.5),(-78.1,39.2),(-77.7,39.7),(-77.25,39.84)],2.6,.5,'#ff6b5e',12,5);lin([(-77.3,38.8),(-77.1,39.4),(-77.2,39.8)],2.6,1.1,'#6aa0ff',12,5)
P('Then *Robert E. Lee* marches north, to win it all in one battle.')
cam(-77.235,39.822,.17,52,0,2.6);pin(-77.231,39.832,'GETTYSBURG','Pennsylvania',None,4,.6)
P('Two armies crash into each other in a small town: *Gettysburg.*')
def batalla(d,dt=0.):
    r=np.random.default_rng(11).random((80,3))
    def f(c,v,t,u):
        for q in r:
            z=t-q[0]*(d-1);
            if 0<=z<1:x,y=v.xy(-77.235+(q[1]-.5)*.06,39.818+(q[2]-.5)*.035);explosion(c,x,y,z,46,int(q[0]*99))
        k=env(t,0,d);x,y=v.xy(-77.235,39.818);humo(c,x-160,y,t,120,8,'#d8d5cf',.35*k);humo(c,x+140,y+30,t+2,130,8,'#d8d5cf',.35*k,3)
    ev('l',T_()+dt,d,f);[sfx('boom',T_()+dt+.4+i*.8,.35) for i in range(int(d/.8))]
batalla(6.6,.2);cuad(-77.262,39.822,.03,.004,'#ff8d86',-77.248,39.82,13,.1,2.,8);cuad(-77.222,39.814,.03,.004,'#8db4ff',-77.229,39.816,13,.1,2.,8)
cuen(0,51000,'KILLED, WOUNDED, CAPTURED OR MISSING',4.6,1.8,1.8,.2,.33,150,'#ffffff')
P('*Three days.*',2.);P('Around *fifty thousand* dead, wounded, captured and missing.',3.8)
def carga(d,dt=0.):
    def f(c,v,t,u):
        k=env(t,0,d,.3,.4);g=eio(t/4.2)
        for j in range(4):
            for i in range(11):
                q=(i*7+j*13)%44/44;m=1-cl((g-.35-q*.6)/.12);x,y=v.xy(-77.258+.028*min(g,.35+q*.6)+.0035*j*-1,39.804+.0031*i)
                if m>0:imagen(c,icono('person','#ff8d86'),x,y,40,k*m,(1-m)*80)
    ev('l',T_()+dt,d,f)
carga(7,.1);batalla(6.,.6);P('On the last day, Lee sends more than *twelve thousand men* across an open field.');P('It takes *less than an hour.*',2.4);P('The South *never gets that far again.*')
# ======================================================== 1865
musica('Go On Without Me',0,1.);anio(1865.28,1.8);cam(-85,36.5,40,28,0,2.4)
titulo('1865','The price',color='#c9d3de')
rompe(SEP,2.,-1.,0,0,1);cale('APR',9,1865,3.2,.2,.84,.4,290);P('April 9th, 1865. *Lee surrenders.*',3.)
cam(-77.025,38.897,1.,46,0,2.);bw(.4,.7,1.);pin(-77.026,38.897,'FORD’S THEATRE','April 14, 1865','theater-curtains',5,.6,'#c9d3de');cale('APR',14,1865,3.4,.1,.84,.4,290);P('Five days later, *Lincoln* goes to the theater.');P('*He doesn’t come home.*',2.8)
cam(-90,38,46,26,0,2.6);cuen(0,698000,'DEATHS (2024 ESTIMATE)',6.,.2,2.8,.5,.3,220,'#ffffff');P('The newest estimate says about *698,000 people died.*',3.8);P('In a country of *thirty-one million.*',2.6)
anio(1865.95,1.);bw(1,1,1.4);cuen(1619,1865,'246 YEARS',4.2,.1,1.8,.5,.3,190,'#ffffff',mil=False);P('Slavery is over, after *two hundred and forty-six years.*')
grieta([(-75.5,38),(-77.3,38.6),(-79.5,39),(-81.8,37.3),(-84,36.6),(-88,36.5),(-89.6,36.5),(-94.5,36.5)],6.4,1.6,8,1.);P('The map is *whole again.* But look closely.',3.);P('*The crack is still there.*',3.)
