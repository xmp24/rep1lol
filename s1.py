from comun import *
# ---- S1 Año Nuevo
YRS=[('ET',39.5,8.6,'2019','#2fd27a'),('IR',54.2,32.6,'1405','#ff8a2b'),('NP',84.0,28.3,'2083','#3aa0ff'),('TH',101.3,15.6,'2570','#ff4f8b')]
def e1(c,v,t,d):
    for i,(k,lo,la,y,cc) in enumerate(YRS):
        f=cl((t+.25-i*.42)/.35)
        relleno(c,v,pais(k),cc,.72*f,glow=f,crece=(lo,la,eo(f*1.2)),bw=3)
        if f>0:
            x,yy=v.xy(lo,la);tit(c,y,x,yy-34,128,BL,f,rot=-5+3*(i%2)*2,ext=12);carap(c,v,(lo,la),25,t,'guau' if t-i*.42<.7 else 'feliz',mira=(0,-.4),sem=i,a=f) if 0 else None
    tit(c,'IT IS|*NOT 2027|HERE',540,300,190,BL,cl((t+.3)/.3))
def fa(c,v,t,L):
    for i,(x,y,t0,cc) in enumerate(L):fuegos_art(c,x,y,t-t0,190,cc,i)
KIR=(-157.4,1.87)
def e2(c,v,t,d):
    for k in('KI',):relleno(c,v,pais(k),'#ffb02e',.8,glow=1)
    x,y=v.xy(*KIR);pulso(c,v,*KIR,t,r=120)
    eti(c,'KIRITIMATI, KIRIBATI',x,y-190,cl((t-.45)/.35),'ki',46,punta=(x,y))
    fa(c,v,t,[(x-230,y-420,.9,'#ff4f8b'),(x+220,y-500,1.3,AM),(x-40,y-620,1.8,'#58d8ff'),(x+260,y-250,2.4,'#7CFC6a'),(x-260,y-300,2.9,AM),(x+40,y-520,3.4,'#ff8a2b')])
    tit(c,'*#1',540,330,250,AM,cl((t-.2)/.3))
_tierra=None
def luna(G,l0,l1):
    """franja de longitudes visible como senda en pantalla"""
    la=np.linspace(-89,89,40);A=np.stack([np.full(40,l0),la],1);B=np.stack([np.full(40,l1),la[::-1]],1);T=np.stack([np.linspace(l0,l1,30),np.full(30,89.)],1);Q=np.stack([np.linspace(l1,l0,30),np.full(30,-89.)],1)
    return np.vstack([A,T,B,Q])
def vf(t):x=cl(t/6.9);return .45*x+.55*ss(x)
def fg3(c,t):
    lon=175-342*vf(t);G=Globo(W,H,lon,12,500,0,-75);G.fondo(c,t);return G
def e3(c,G,t,d):
    f=vf(t);fr=180-340*f;lonc=G.lon
    # medianoche: tramos de 6 grados ya celebrados
    c.save();p=skia.Path();p.addCircle(G.X,G.Yc,G.R);c.clipPath(p,skia.ClipOp.kIntersect,True)
    q=skia.Path();vis=[l for l in np.arange(lonc-90,lonc+90,4) if l+2>=fr and l<=180+2]
    for l in vis:
        la=np.linspace(-90,90,24);A=G.rot(np.stack([np.full(24,l),la],1));B=G.rot(np.stack([np.full(24,l+4.1),la[::-1]],1));X=np.r_[A[0],B[0]];Y2=np.r_[A[1],B[1]];q.addPoly([skia.Point(float(G.X+a*G.R),float(G.Yc-b*G.R)) for a,b in zip(X,Y2)],True)
    c.save();c.clipPath(q,skia.ClipOp.kIntersect,True)
    for k in LG:
        g=LG[k]
        if g[1] and G.cara(*g[1])<-.45:continue
        c.drawPath(G.senda(g[0]),pt('#ff2f45',.62))
    c.restore();c.restore()
    la=np.linspace(-88,88,60);L=np.stack([np.full(60,fr),la],1);lin_globo(c,G,L,1,'#ffd23f',9,1.3)
    R=rnd(60,9)
    for i in range(26):
        lo=170-i*13.;la=(R[i]-.4)*70;t0=float(np.interp((180-lo)/340,[vf(z/20) for z in range(139)],[z/20 for z in range(139)]))
        z=G.cara(lo,la)
        if z>.25:x,y=G.xy(lo,la);fuegos_art(c,x,y,t-t0-.05,95,['#ffd23f','#ff4f8b','#58d8ff','#7CFC6a'][i%4],i)
    h=min(25,int(26*f));tit(c,f'+{h} H',540,290,190,AM,1)
from shapely.geometry import MultiPolygon
def _lg():
    o={}
    for k,x in paises().items():
        g=x['g'].simplify(.25);q=[z for z in(g.geoms if hasattr(g,'geoms') else [g]) if z.area>.4]
        if q and k!='AQ':G=Geo(MultiPolygon(q));o[k]=(G,G.c if G.g.area<300 else None)
    return o
LG=_lg()
AS=(-170.7,-14.3);BK=(-176.48,.19)
def e4(c,v,t,d):
    relleno(c,v,pais('AS'),'#3aa0ff',.8,glow=1);relleno(c,v,pais('WS'),'#2fd27a',.6)
    x,y=v.xy(*AS)
    if t<2.9:
        pulso(c,v,*AS,t,'#58d8ff',r=110);eti(c,'AMERICAN SAMOA',x,y-170,cl((t-.3)/.35),'as',50,punta=(x,y));tit(c,'25 HOURS|*LATER',540,300,165,BL,cl((t-.5)/.3));fa(c,v,t,[(x-190,y-380,.9,AM),(x+200,y-440,1.4,'#ff4f8b'),(x,y-560,1.9,'#58d8ff')])
def e4b(c,v,t,d):
    x,y=v.xy(*BK);pulso(c,v,*BK,t,'#ffffff',r=110);eti(c,'BAKER ISLAND',x,y-170,cl((t-.1)/.3),'us',50,punta=(x,y));tit(c,'26 HOURS LATER|*PEOPLE: 0',540,290,130,BL,cl((t-.3)/.3))
    for i,(dx,f) in enumerate(((-210,0),(0,1),(210,0))):
        g=cl((t-.8-i*.18)/.3);ico(c,'seagull',x+dx,y+165-abs(math.sin(t*5+i*1.1))*34,190,g,BL,flip=bool(f));ico(c,'party-hat',x+dx+(-28 if not f else 28),y+65-abs(math.sin(t*5+i*1.1))*34,74,g,['#ff4f8b',AM,'#58d8ff'][i],rot=12)
SEIS=[('SA',45,24,'SAUDI ARABIA'),('IR',54.2,32.4,'IRAN'),('AF',66,34,'AFGHANISTAN'),('ET',39.6,8.6,'ETHIOPIA'),('NP',84.2,28.3,'NEPAL'),('IL',35,31.4,'ISRAEL')]
def e5(c,v,t,d):
    for i,(k,lo,la,n) in enumerate(SEIS):
        f=cl((t-.25-i*.2)/.3);relleno(c,v,pais(k),'#7f8ea3',.72*f,crece=(lo,la,eo(f)),bw=3)
        if f>0 and k!='IL':carap(c,v,(lo,la),30 if k!='NP' else 15,t,'dormido',f,sem=i*2)
        if f>0:
            x,y=v.xy(lo,la);dx,dy=dict(IL=(-120,-110),NP=(20,-110),AF=(70,-120)).get(k,(0,110));eti(c,n,x+dx,y+dy,f,k.lower(),30,punta=(x,y) if k=='IL' else None)
    calendario(c,540,395,330,cl((t-1.7)/.3),'JANUARY',1,'2027')
    sello(c,'NOT A HOLIDAY',540,420,92,t-2.35)
def anyo(c,t,viejo,nuevo,cc,t0=.15):
    f=cl((t-t0)/1.0);n=lerp(viejo,nuevo,eio(f));tit(c,str(round(n)),540,375,330,cc,cl((t+.1)/.25)*1.,ext=26)
def tar(c,t,t0,mes,dia,x=885,y=1130,w=240,cc='#d63a35',rot=0):calendario(c,x,y,w,cl((t-t0)/.3),mes,dia,'NEW YEAR',cc)
def e6(c,v,t,d):
    relleno(c,v,pais('ET'),'#2fd27a',.55,glow=1,bw=4);carap(c,v,(39.6,8.6),82,t,'gafas' if t>2.3 else 'feliz',mira=(.2,-.5));ban(c,'et',215,560,210,cl((t-.1)/.3),rot=-6);anyo(c,t,2027,2019,AM)
    if t>2.3:tit(c,'8 YEARS|YOUNGER!',690,545,96,BL,cl((t-2.3)/.3),rot=-3)
    tar(c,t,3.6,'SEPT',12);
def e7(c,v,t,d):
    relleno(c,v,pais('IR'),NA,.55,glow=1,bw=4);carap(c,v,(54.2,32.4),82,t,'feliz',mira=(.2,-.4));ban(c,'ir',215,560,210,cl((t-.1)/.3),rot=-6);anyo(c,t,2019,1405,AM,.1)
    R=rnd(60,4)
    for i in range(16):
        g=cl((t-1.9-i*.05)/.3);an=i/16*6.283;x,y=v.xy(54.2+math.cos(an)*9.5,32.6+math.sin(an)*7.2);ico(c,'flower-emblem' if i%2 else 'daisy',x,y,60+R[i+32]*30,g,['#ff8ac0','#ffe14d','#ffffff'][i%3],rot=t*40+i*30)
    tar(c,t,2.0,'MARCH',21)
def e8(c,v,t,d):
    relleno(c,v,pais('NP'),AZ,.6,glow=1,bw=4);carap(c,v,(84.0,28.2),46,t,'guau' if t<1.6 else 'feliz',mira=(.3,-.5));ban(c,'np',215,585,150,cl((t-.1)/.3),rot=-6);anyo(c,t,1405,2083,AM,.1)
    if t>1.8:tit(c,'56 YEARS|AHEAD',690,545,104,BL,cl((t-1.8)/.3),rot=-3)
    tar(c,t,2.6,'APRIL',14)
def e9(c,v,t,d):
    relleno(c,v,pais('TH'),'#ff4f8b',.55,glow=1,bw=4);carap(c,v,(101.6,15.6),62,t,'feliz' if t<2.6 else 'guau',mira=(.2,-.4));ban(c,'th',215,560,210,cl((t-.1)/.3),rot=-6);anyo(c,t,2083,2570,AM,.1)
    if t>2.6:
        for s in(-1,1):
            x0,y0=540+s*400,1010;ico(c,'water-gun',x0,y0,210,cl((t-2.6)/.25),'#58d8ff',flip=s>0)
            for i in range(22):
                f=((t-2.9)*1.5+i/22)%1
                if t-2.9>f/1.5 and t>2.9:c.drawCircle(x0-s*(90+f*330),y0-60-math.sin(f*2.9)*190+f*60,13*(1-f*.4),pt('#7fe3ff',.9*(1-f*.5)))
    tar(c,t,2.4,'APRIL',13,890,1160,230,'#1e88e5')
def e10(c,v,t,d):
    relleno(c,v,pais('CN'),'#e02b2b',.5,glow=1,bw=4);carap(c,v,(103,35.5),80,t,'feliz',mira=(0,-.4));tit(c,'*LUNAR|NEW YEAR',540,300,170,BL,cl((t+.05)/.3))
    x0,_=v.xy(103,35);fa(c,v,t,[(300,720,.5,'#ff3b46'),(790,650,.8,AM),(540,760,1.3,'#ff8a2b'),(240,900,1.8,AM),(860,880,2.1,'#ff3b46'),(520,640,2.6,AM),(330,780,3.1,'#ff3b46'),(780,760,3.5,AM)])
    calendario(c,250,1235,235,cl((t-.9)/.3),'FEB',6,'2027');ico(c,'goat',815,1235+math.sin(t*4)*12,250,cl((t-2.1)/.3),BL)
FIN=[('SA',45,23.6,'1448','#19b36b'),('IL',35,31.4,'5787','#58a8ff')]+[(k,a,b,y,cc) for k,a,b,y,cc in YRS]
def e11(c,v,t,d):
    for i,(k,lo,la,y,cc) in enumerate(FIN):
        f=cl((t+.05-i*.09)/.25);relleno(c,v,pais(k),cc,.72*f,glow=f,bw=3)
        if f>0:x,yy=v.xy(lo,la);tit(c,y,x-(70 if k=='IL' else 0),yy-(60 if k=='IL' else -24),64 if k=='IL' else 104,BL,f,rot=-4+(i%2)*7,ext=9)
    tit(c,'WHAT YEAR IS IT|*WHERE YOU LIVE?',540,300,150,BL,cl((t-.4)/.3))
E=[Esc(3.3,[[0,71,37,100,10,-3],[3.2,70,36,94,17,2]],e1,'Not everyone lives in the *same year.*',ef=[(0,'impact_big',-6),(.17,'pop_in',-8),(.59,'pop_in',-8),(1.0,'pop_in',-8)]),
Esc(4.4,[[0,-157,8,60,10,0],[.9,-157.3,2.6,15,28,-6],[4.4,-157.4,2.2,11,36,5]],e2,[(0.1,2.1,'First to get 2027:'),(2.1,4.3,'*Kiribati,* deep in the Pacific.')],corte=True,ef=[(.2,'impact_punch',-8),(.9,'fireworks',-10),(2.9,'fireworks',-14)]),
Esc(7.0,None,e3,[(.1,3.2,'Then midnight rolls *west*'),(3.2,6.9,'one hour at a time, around the *whole planet.*')],corte=True,fondo=fg3,ef=[(0,'slowmo_whoosh',-8),(1.2,'fireworks',-15),(4,'fireworks',-14)]),
Esc(3.1,[[0,-171,-12,26,20,4],[3.1,-170.7,-13.2,12,34,-5]],e4,'Last people to toast: *American Samoa.*',corte=True,ef=[(.3,'pop_in',-8),(.9,'fireworks',-14)]),
Esc(4.0,[[0,-171.5,-9,22,26,-3],[1.1,-176.3,1.2,10,34,3],[4,-176.48,1.0,8.5,38,-3]],e4b,[(.2,2.0,'The very last place on Earth?'),(2.0,3.95,'Only *birds* celebrate there.')],ef=[(0,'whoosh_passby',-8),(.8,'pop_in',-8),(1,'pop_in',-8),(1.2,'pop_in',-8),(2.1,'crowd_laugh',-16)]),
Esc(5.0,[[0,58,17,96,10,3],[5,57,17,82,20,-3]],e5,[(.1,2.3,'But in these six countries'),(2.3,4.9,'January 1 is just a *normal day.*')],corte=True,ef=[(.25+i*.2,'pop_in',-12) for i in range(6)]+[(2.47,'impact_punch',-5)]),
Esc(5.4,[[0,42,14,46,14,-4],[1.0,40.2,10.8,27,26,3],[5.4,39.8,10.6,24,34,-4]],e6,[(.1,2.3,'In *Ethiopia,* it is still 2019.'),(2.3,3.6,'You would be *8 years younger.*'),(3.6,5.3,'New Year comes in *September.*')],corte=True,ef=[(.15,'rewind',-10),(2.3,'trophy_shine',-8),(3.6,'pop_in',-8)]),
Esc(4.2,[[0,44,18,46,22,-4],[1.0,54.2,34,38,28,3],[4.2,54.2,33.6,33,34,-3]],e7,[(.1,1.9,'*Iran* is in the year 1405.'),(1.9,4.1,'Its New Year starts with *spring.*')],ef=[(0,'whoosh_passby',-8),(.1,'rewind',-13),(2,'pop_in',-8)]),
Esc(4.4,[[0,60,32,46,28,3],[1.0,84,28.7,17,30,-4],[4.4,84,28.5,14,36,4]],e8,[(.1,1.8,'*Nepal* already passed 2080.'),(1.8,4.3,'Next New Year: *mid-April.*')],ef=[(0,'whoosh_passby',-8),(.1,'riser',-14),(1.8,'impact_punch',-9),(2.6,'pop_in',-8)]),
Esc(5.4,[[0,88,26,40,28,3],[1.0,101.5,14.8,24,28,-3],[5.4,101.4,14.4,20,34,4]],e9,[(.1,2.4,'In *Thailand* it just became 2570.'),(2.4,5.3,'And in April: a giant *water fight.*')],ef=[(0,'whoosh_passby',-8),(.1,'riser',-14),(2.6,'cartoon_pew',-9),(3.4,'cartoon_pew',-12),(2.6,'crowd_cheer',-16)]),
Esc(4.8,[[0,102,22,46,26,3],[1.0,104,33,78,18,-3],[4.8,104,33,68,28,3]],e10,[(.1,2.1,'*China* saves its biggest party'),(2.1,4.7,'for February: the *Year of the Goat.*')],y=1540,ef=[(0,'whoosh_passby',-8),(.5,'fireworks',-9),(2.1,'fireworks',-11),(2.1,'pop_in',-8)]),
Esc(3.8,[[0,72,32.5,103,11,3],[3.8,71,32.5,100,10,-3]],e11,'Tell me your *country* and your *year.*',y=1530,corte=True,ef=[(0,'impact_big',-7),(.4,'pop_in',-8)])]
V=Vid('its_not_2027_here',E,2,0)
