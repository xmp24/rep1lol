from comun import *
CO=(102.54,24.35);C=circ(*CO,4000);RIOS=pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'rios.pkl'),'rb'))
def cir(c,v,f=1.,al=.22,color=AM,fuera=0.):
    q=v.xyn(C);p=skia.Path();p.addPoly([skia.Point(float(x),float(y)) for x,y in q],True)
    if fuera:
        p2=skia.Path(p);p2.setFillType(skia.PathFillType.kInverseEvenOdd);c.drawPath(p2,pt('#030912',fuera))
    if al:c.drawPath(p,pt(color,al))
    linea(c,np.vstack([q,q[:2]]),f,color,12,1.4)
def e1(c,v,t,d):
    f=eio(cl((t+.95)/1.5));cir(c,v,f,.25*ss((t-.7)/.5),AM,.45*ss((t-.6)/.6))
    for i,(k,lo,la) in enumerate((('IN',79,22),('CN',104,35),('ID',113.5,-.8))):carap(c,v,(lo,la),34 if k!='ID' else 24,t,'guau',cl((t-.9-i*.15)/.2),sem=i)
    tit(c,'*55%| OF HUMANITY',540,350,230,BL,cl((t+.3)/.3))
def fg2(c,t):
    G=Globo(W,H,102-150*eio(cl(t/4.6))*0+t*9-14,18,470,0,-40);G.fondo(c,t);return G
def e2(c,G,t,d):
    p=skia.Path();q=G.xyn(C);x,y,z=G.rot(C);p.addPoly([skia.Point(float(a),float(b)) for a,b in q],True);c.drawPath(p,pt(AM,.38));lin_globo(c,G,np.vstack([C,C[:2]]),1,AM,12,1.3);tit(c,'*9.5%|OF THE PLANET',540,270,190,BL,cl((t-.1)/.3))
def e3(c,v,t,d):
    cir(c,v,1,.10,AM,.45)
    for i,(s,lo,la,ic_,dx,dy) in enumerate((('OCEAN',128,14,'big-wave',0,-140),('HIMALAYAS',86,29,'mountains',-60,-150),('GOBI DESERT',104,43,'cactus',0,-140))):
        f=cl((t-.3-i*.65)/.3);x,y=v.xy(lo,la)
        if f>0:eti(c,s,cl(x+dx,250,830),y+dy,f,None,44,punta=(x,y));ico(c,ic_,cl(x+dx,250,830),y+dy-105,120,f)
PO=[('IN',79,22,'1.4 BILLION+',NA,60),('CN',104,35,'1.4 BILLION','#e02b2b',70),('BD',90.2,24,'170 MILLION+','#19b36b',15),('PH',122.6,12,'110 MILLION+',AZ,17),('VN',107.8,14.5,'100 MILLION+','#ff4f8b',14)]
def e4(c,v,t,d):
    noche(c,v,.72*(1-ss((t-1.3)/.6)),1);cir(c,v,1,0,AM,.35)
    for i,(k,lo,la,s,cc,r) in enumerate(PO):
        t0=1.5+i*1.25;f=cl((t-t0)/.4);relleno(c,v,pais(k),cc,.62*f,crece=(lo,la,eo(f)),glow=f,bw=3)
        if f>0:carap(c,v,(lo,la),r,t,'guau' if t-t0<.7 else 'feliz',f,sem=i)
        if env(t,t0,t0+1.25 if i<4 else 99,.2,.15)>0:ban(c,k.lower(),220,395,220,cl((t-t0)/.25));tit(c,s,650,430,118,AM,cl((t-t0)/.25),maxw=640)
def e5(c,G,t,d):
    for k in('US','BR','CA','MX','AR','CO','PE','VE','CL','BO','NG','DZ','CD','FR','ES','GB','ZA','EG','SD','LY'):G.relleno(c,pri(k,2),AZ,.4,.5,1.6) if G.cara(*pri(k,1).c)>-.2 else None
    B=1290;h1=eo((t-.5)/.9)*640;h2=eo((t-1.6)/.9)*640*3.4/4.32
    for x,h,cc,s,n in((310,h2,AZ,'3.4 B','5 CONTINENTS'),(770,h1,AM,'4.3 B','INSIDE')):
        if h>4:
            R=skia.Rect.MakeXYWH(x-140,B-h,280,h);c.drawRect(skia.Rect.MakeXYWH(x-128,B-h+14,280,h),pt('#000000',.5,blur=14));c.drawRect(R,pt(cc,.93));c.drawRect(R,pt('#ffffff',w=6));tit(c,s,x,B-h-40,120,BL,1);cara(c,x,B-h*.55,58,t,'feliz' if cc==AM else 'guau')
            texto(c,n.replace('*',''),x,B-34,'A',50,BL,1,borde='#071320')
JA=(110.2,-7.25)
def e4b(c,v,t,d):
    cir(c,v,1,0,AM,0);g=pri('ID',1,(104.5,-8.9,114.7,-5.8));relleno(c,v,g,'#ffd23f',.6,glow=1,bw=4);x,y=v.xy(*JA);eti(c,'JAVA, INDONESIA',x,y-210,cl((t-.2)/.3),'id',52,punta=(x,y-30));carap(c,v,JA,30,t,'gafas' if t>2.8 else 'feliz')
    if t>1.5:tit(c,'157 MILLION',540,330,175,AM,cl((t-1.5)/.3))
    if t>2.8:ban(c,'ru',300,520,190,cl((t-2.8)/.3));tit(c,'144 MILLION',680,548,100,BL,cl((t-2.8)/.3),maxw=560)
def fg5(c,t):
    G=Globo(W,H,-60+t*14,10,700,0,-60);G.fondo(c,t);c.drawRect(skia.Rect.MakeWH(W,H),pt('#030912',.45));return G
def e6(c,v,t,d):
    cir(c,v,1,0,AM,.4);f=eio(cl((t-.2)/2.2))
    for k,LL in RIOS.items():
        for a in LL:linea(c,v.xyn(a[::max(1,len(a)//90)]),1,'#5fe6ff',5,1.6,cl(f*1.6-(a[:,0].mean()-70)/90))
    for i,(s,lo,la) in enumerate((('INDUS',70.5,30),('GANGES',82,25.5),('YANGTZE',112,30),('MEKONG',105.3,15.5),('YELLOW RIVER',111,37.5))):x,y=v.xy(lo,la);eti(c,s,cl(x,160,900),y-58,cl((t-.9-i*.25)/.3),None,32,'#9ff1ff')
    if t>3:
        for i in range(70):
            z=((t-3)*1.4+rnd(70,2)[i])%1;x=rnd(70,3)[i]*W;y=520+z*760;c.drawLine(x,y,x-10,y+46,pt('#bfefff',.55*cl((t-3)/.4),w=4))
        ico(c,'wheat',540,400,230,cl((t-3.2)/.3),AM)
def e7(c,v,t,d):
    cir(c,v,1,.2+.06*math.sin(t*6),AM,.5);tit(c,'ARE YOU|*INSIDE|OR OUTSIDE?',540,280,160,BL,cl((t-.05)/.3))
    for i,(k,lo,la) in enumerate((('IN',79,22),('CN',104,35),('ID',113.5,-.8))):carap(c,v,(lo,la),34 if k!='ID' else 24,t,'feliz',sem=i)
CA=[[0,102,29,112,8,2],[3.4,102,29,104,14,-3]]
E=[Esc(3.4,CA,e1,'lives inside *this circle.*',ef=[(0,'impact_big',-7),(.1,'slowmo_whoosh',-9)]),
Esc(4.4,None,e2,'But the circle covers *less than 10%* of Earth.',corte=True,fondo=fg2,ef=[(.1,'impact_punch',-10)]),
Esc(4.8,[[0,102,27,104,10,2],[4.8,102,27,92,18,-3]],e3,[(.1,2.4,'And a lot of it is *empty:*'),(2.4,4.7,'*water,* ice and sand.')],corte=True,ef=[(.3,'pop_in',-9),(.95,'pop_in',-9),(1.6,'pop_in',-9)]),
Esc(8.6,[[0,102,27,92,16,-3],[1.4,96,28,84,20,2],[5,98,26,84,18,-2],[8.6,103,25,86,20,3]],e4,[(.1,1.5,'So who *lives* in there?'),(1.5,2.75,'*India*'),(2.75,4.0,'*China*'),(4.0,5.25,'*Bangladesh*'),(5.25,6.5,'the *Philippines*'),(6.5,8.5,'*Vietnam...* and many more.')],ef=[(0,'whoosh_passby',-10)]+[(1.5+i*1.25,'impact_punch',-9-i) for i in range(5)]),
Esc(5.6,[[0,106,12,60,18,3],[1.0,110.2,-5.5,20,26,-4],[5.6,110.2,-5.8,15.5,34,4]],e4b,[(.1,2.7,'One single island: *Java.*'),(2.7,5.5,'More people than *all of Russia.*')],ef=[(0,'whoosh_passby',-8),(1.5,'impact_punch',-9),(2.8,'crowd_ooh',-13)]),
Esc(7.0,None,e5,[(.1,3.3,'*Africa, Europe, the Americas and Oceania*'),(3.3,6.9,'put together have *fewer people.*')],corte=True,fondo=fg5,ef=[(.5,'riser',-13),(1.6,'whoosh_heavy',-12),(3.3,'impact_big',-9)]),
Esc(6.2,[[0,96,29,82,14,-2],[6.2,95,27,66,24,3]],e6,[(.1,3.0,'Why here? *Giant rivers,*'),(3.0,6.1,'*monsoon rain* and up to 3 rice harvests a year.')],corte=True,ef=[(.2,'slowmo_whoosh',-9),(3.2,'pop_in',-8)]),
Esc(4.0,[[0,102,29,98,16,3],[4,102,29,112,8,2]],e7,'Tell me in the *comments.*',corte=True,ef=[(0,'impact_punch',-7)])]
V=Vid('half_of_humanity_lives_here',E,1,0)
