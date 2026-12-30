from cap import *
import cap
E13=['Massachusetts','New Hampshire','Rhode Island','Connecticut','New York','New Jersey','Pennsylvania','Delaware','Maryland','Virginia','North Carolina','South Carolina','Georgia']
MOD={x['n']:x['G'] for x in historia(20000101)}
def S(n):return MOD[n]
def G_(*n,nombre=''):return Geo([MOD[k].g for k in n],nombre)
COL=[S(n) for n in E13]
import motor as _mt
_p={}
for x in _mt._h:
    if x['tipo']=='State' and x['n'] in E13:_p[x['n']]=min(_p.get(x['n'],99999999),x['a'])
for n in E13:
    g=MOD[n].g if n!='Massachusetts' else MOD[n].g.union(MOD['Maine'].g)
    _mt._h.append(dict(n=n,id='c13_'+n,tipo='State',a=17760704,b=_p[n]-1,area=0,g=[g],G=Geo(g,n)))
print('13 desde',sorted(set(_p.values())))
from shapely.geometry import Polygon,box
TIERRA=Geo([pais('US').g,pais('CA').g,pais('MX').g]).g
COLU=Geo([z.g for z in COL]+[S('Maine').g]).g
def zona(P):return Geo(Polygon(P).buffer(2.2).buffer(-4.4).buffer(2.2).intersection(TIERRA).difference(COLU.buffer(.02)))
FRANCIA=zona([(-91,29),(-94,29.2),(-95,32),(-100,36),(-106,41),(-108,46),(-104,49),(-95,50),(-88,49.5),(-80,50),(-70,51),(-60,51.5),(-63,47.5),(-69,47.5),(-74.7,45),(-79,43),(-80,40),(-82.5,37.5),(-85,34.5),(-88,31.5),(-88,30)])
ESP_=Geo([pais('MX').g,G_('Florida','Texas','New Mexico','Arizona','California').g])
MEXN=Geo([pais('MX').g,G_('California','Nevada','Utah','Arizona','New Mexico','Texas').g,G_('Colorado').g.intersection(box(-110,36,-105.8,42)),G_('Wyoming').g.intersection(box(-112,40,-107,42))])
CESION=Geo([G_('California','Nevada','Utah').g,G_('Arizona').g.intersection(box(-116,32.8,-108,38)),G_('New Mexico').g.intersection(box(-110,31.9,-106.6,38)),G_('Colorado').g.intersection(box(-110,36,-106.6,41.1)),G_('Wyoming').g.intersection(box(-112,40,-107,42))])
R_=np.random.default_rng(4)
def nube_p(G,n,s=1,poly=None):
    g=(poly or G.g);b=g.bounds;o=[];r=np.random.default_rng(s)
    from shapely.geometry import Point
    from shapely.prepared import prep
    q=prep(g)
    while len(o)<n:
        p=(r.uniform(b[0],b[2]),r.uniform(b[1],b[3]))
        if q.contains(Point(p)):o.append(p)
    return o
US48=Geo([MOD[k].g for k in MOD if k not in('Alaska','Hawaii')])
PUEBLOS=nube_p(Geo([US48.g,pais('CA').g.intersection(box(-130,45,-60,56)),pais('MX').g]),520,3)
HIELO=Geo(Polygon([(-141,75),(-152,62),(-150,59.5),(-140,58.6),(-133,53.5),(-128,49.5),(-122,47.5),(-116,48),(-110,48.6),(-104,47),(-100,44.5),(-97,42.2),(-94,42),(-91,43),(-89,40.2),(-85,39.4),(-81.5,40.4),(-78,41.7),(-74.5,40.8),(-71,41),(-68,42.5),(-62,44),(-52,46.5),(-50,60),(-50,75)]))
def hielo(d,dt=0.,sale=1.5,fx=None):
    ap=[]
    def f(c,v,t,u):
        a=env(t,0,d,.8,sale)
        if isinstance(v,Globo):tenir(c,v,HIELO,'#eef8ff',.92*a,0,.3*a);return
        q=skia.Path(HIELO.p(20));q.transform(v.m);c.drawPath(q,pt('#9fd3ee',.35*a,blur=26));c.save();c.clipPath(q,skia.ClipOp.kIntersect,True);c.drawPath(q,pt('#eef7fd',.93*a))
        cap._M.pegar(c,v,.5*a);c.drawPath(q,pt('#f2f9fe',.50*a));nubes(c,v,3,.5*a,0)
        for w,al in((70,.16),(34,.2),(12,.35)):c.drawPath(q,pt('#5fb6e0',al*a,w=w))
        c.restore();c.drawPath(q,pt('#ffffff',a,w=4))
    ev('t',T_()+dt,d,f)
def T_():return cap.T
def pie(c,x,y,h,ang,izq,color,a):
    k=h/100;c.save();c.translate(x,y);c.rotate(ang);c.scale(-k if izq else k,k);p=pt(color,a);q=skia.Path();q.moveTo(-13,40);q.cubicTo(-15,20,-12,8,-17,-10);q.cubicTo(-22,-30,8,-36,17,-22);q.cubicTo(24,-8,14,12,14,30);q.cubicTo(14,54,-11,56,-13,40);c.drawPath(q,p)
    for tx,ty,r in((-14,-38,6.6),(-4.5,-43,5),(4,-42,4.5),(11,-38.5,4),(17,-33,3.5)):c.drawOval(skia.Rect.MakeXYWH(tx-r,ty-r*1.2,2*r,2.4*r),p)
    c.restore()
def pasos(L,d=5.,dt=0.,n=9,tam=.055,sub=1.4,color='#5a4022',paso=.5):
    """huellas que aparecen andando sobre el mapa. L: ruta"""
    q=en=ruta(L,60)
    def f(c,v,t,u):
        k=env(t,0,d,0,.5)
        for i in range(n):
            g=cl((t-i*paso)/.25)
            if g<=0:continue
            a,b=en_ruta(q,(i+.2)/n),en_ruta(q,(i+.5)/n);A,B=v.xy(*a),v.xy(*b);an_=math.degrees(math.atan2(B[1]-A[1],B[0]-A[0]));s=v.esc(*a)*tam;o=(1 if i%2 else -1)*s*.42
            r=math.radians(an_+90);x,y=A[0]+math.cos(r)*o,A[1]+math.sin(r)*o
            for cc,dx,al in(('#fff6df',s*.05,.65),('#2a1a08',-s*.035,.6),(color,0,.95)):pie(c,x+dx,y+dx,s*1.25*(1.4-.4*eo(g)),an_+90,i%2==0,cc,al*k*eo(g))
    ev('l',T_()+dt,d,f);[sfx('paso',T_()+dt+i*paso,.5) for i in range(n)]
MISP=[(-95.2,47.2),(-93.2,45),(-91.2,43),(-91,40.5),(-90.2,38.7),(-89.2,37),(-90.1,35.1),(-91.1,32.5),(-91.2,30.6),(-90,29.5),(-89,28.5)]
FR_E=Geo(FRANCIA.g.intersection(Polygon(MISP+[(-40,28.5),(-40,60),(-95.2,60)])));FR_O=Geo(FRANCIA.g.difference(FR_E.g))
HOY=[x for x in historia(20000101) if x['tipo']=='State'];HOY.sort(key=lambda x:-min([z['a'] for z in __import__('motor')._h if z['id']==x['id'] or (z['n']==x['n'] and z['tipo']=='State')]))
def caen(t0,d,orden=HOY,sube=.0):
    """los estados se levantan y caen del más nuevo al más antiguo"""
    n=len(orden)
    def f(c,v,t,u):
        for i,x in enumerate(orden):
            ini=i/n*(d-1.1);q=(t-ini)/1.0
            if q<0:relleno(c,v,x['G'],AZ,.42,ab=.9)
        for i,x in enumerate(orden):
            ini=i/n*(d-1.1);q=(t-ini)/1.0
            if 0<=q<1:levanta(c,v,x['G'],AZ,46*eo(q*3),.5,caida=ei((q-.3)/.7),mapa=cap._M)
    ev('t',t0,d,f);[sfx('caida',t0+i/n*(d-1.1)+.35,.35) for i in range(0,n,3)]
# ======================================================== COLD OPEN
musica('Movement_Proposition',0,1.)
CK.append([0,-97,38.2,64,24,0]);anio(2026.99)
sin_hud(42.5);noc(9.6,.72,0,.01,1.2,1.);ter(0,.01)
def hoy(d,dt=0.,a=.30):
    def f(c,v,t,u):
        k=env(t,0,d,.5,.01)
        for i,x in enumerate(HOY):relleno(c,v,x['G'],AZ,a*k,ab=.75*k)
    ev('t',T_()+dt,d,f)
hoy(20.95,0)
cam(-97,37.6,54,30,0,5.5)
P('This is the *most powerful country* on Earth.')
P('And almost none of it was *supposed to be here.*')
LP=Geo(next(x for x in historia(18030501) if x['n']=='Louisiana Purchase')['g']);AK=S('Alaska')
cam(-99,41,40,30,0,1.4);tin(LP,ORO,3.4,.1,.6,(-90.1,30),1.);cuen(0,4,'AN ACRE',2.9,.5,.8,.78,.32,150,suf='¢')
P('This part was *bought* for four cents an acre.')
cam(-112,35,38,30,0,1.2);tin(CESION,RO,3.,.1,.58,(-106,33),1.);ico('crossed-swords',2.4,.4,.2,.34,210)
P('This part was *taken in a war.*')
cam(-99,31.5,24,32,0,1.1);tin(S('Texas'),'#1fae5a',2.8,.1,.6,(-97.7,30.3),.8);rot(-99.6,31.2,'REPUBLIC OF TEXAS',1.15,2.7,.2)
P('This one was its *own country.*')
cam(-150,60,62,34,0,1.7);tin(AK,'#7fd4ff',6,.3,.6,(-135,58),1.2)
P('And this one, people called a *frozen joke…*')
tin(AK,ORO,3.,0,.7,(-165,64),.7);ico('gold-nuggets',2.2,.1,.22,.36,230,ORO);sfx('moneda',T_()+.2,.8);fla(0,ORO,.4,.5)
P('until they found the *gold.*')
cam(-100,40.5,72,26,0,1.5)
for e in []:pass
tq=T_()
P('Take away the last state.',1.7)
caen(tq+.2,8.9)
def cuenta50(d,dt=0.):
    n=len(HOY)
    def f(c,v,t,u):
        k=max(0,n-int(max(0,(t-.35))/(8.9-1.1)*n)) ;al=env(t,0,d,.3,.3);texto(c,str(k),W/2,H*.27,'A',330,'#ffffff',al,extr=12,extc='#0d2a6b');texto(c,'STATES',W/2,H*.27+74,'M9',58,ORO,al)
    ev('s',tq+dt,d,f)
cuenta50(10.6)
P('And the next one. Keep going.',2.2);P('*Fifty. Thirty.*',2.);P('*Thirteen.*',1.6);P('*Zero.*',2.4)
bw(.8,.9,1.5);cam(-98,40,60,30,0,3)
P('Now there’s no border, *no flag, and no name.*');P('*Just land.*',1.5)
P('So how did *this* become *that?*',2.2);
def titulazo(d):
    def f(c,v,t,u):
        al=env(t,0,d,.3,.45);oscuro(c,W,H,.45*al);texto(c,'THE ENTIRE HISTORY OF THE',W/2,H*.40,'M9',92,'#ffffff',al*eo((t)/.4),borde='#06111d');g=1+1.6*(1-eo((t-.35)/.25))
        c.save();c.translate(W/2,H*.66);c.scale(g,g);texto(c,'USA',0,0,'A',430,ORO,al*cl((t-.35)/.1),extr=18,extc='#5b4300',borde='#06111d',bw=26);c.restore()
    ev('s',T_(),d,f);sfx('impacto',T_()+.45,1.);temb(.7,16,.45)
titulazo(3.2);esp(1.2);P('Let’s press *play.*',1.8);esp(.2)
# ======================================================== 21.000 a. C.
musica('Winter',0,1.)
anio(-21000,2.0);bw(.75,.92,1);cam(-98,44,74,20,0,2);hielo(17.5,.2)
titulo('21,000 BC','The footprint')
cam(-95,49,66,36,0,3);rot(-96,53,'ICE SHEET',4.2,7,.2,'#dff4ff')
P('Ice covers the *north of the continent.*');P('In places, it’s *more than a mile thick.*')
cam(-106.35,33.0,14,34,0,3.2);pin(-106.33,32.85,'WHITE SANDS','New Mexico, today','footprint',5.5,1.6)
P('And here, in what will one day be *New Mexico…*')
cam(-106.33,32.83,.95,46,0,2.6);pasos([(-106.62,32.72),(-106.45,32.78),(-106.3,32.80),(-106.1,32.9)],11,2.0,12,.052,paso=.62)
P('somebody walks across the mud *beside a lake.*')
cam(-106.28,32.83,.62,44,0,4)
P('Many of the footprints are small. *Teenagers. Children.*')
P('They had no idea their steps would *dry, harden, and wait…*');gor('20,000+ YEARS',2.8,.4,.5,.30,190,ORO)
P('for more than *twenty thousand years.*')
cam(-106.35,32.85,1.8,40,0,3)
P('They’re among the *oldest human footprints* ever found in the Americas.')
mano(-106.3,32.82,.24,.12,3.4,.2)
P('*Remember them.* We’ll need them at the end.')
# ======================================================== 1100
musica('Honor Bound',.6,1.)
anio(1100,6.,.6);bw(1,1,2);cam(-97,39.5,66,24,0,3);pun(PUEBLOS,14,1.,'#ffcf7a',5,5.5);hielo(3,0,2.6)
P('The ice melts. *The years fly.*')
for a,b in(((-123,46),(-108,46)),((-108,46),(-90,39)),((-90,39),(-84,46.5)),((-90,39),(-81,31)),((-90,39),(-90,30)),((-90,39),(-76,42)),((-110,33),(-99,20)),((-110,33),(-117,33)),((-108,36),(-90,39))):flu([a,((a[0]+b[0])/2,(a[1]+b[1])/2+1.2),b],8.5,2.2,'#ffe9b0',26,.13,.4,4)
P('And the map fills up with people: *hundreds of nations,* hundreds of languages…')
P('and trade routes *from ocean to ocean.*',3.)
cam(-90.06,38.68,3.0,42,0,3.2)
titulo('1100','The forgotten city')
pin(-90.06,38.66,'CAHOKIA','near today’s St. Louis','huts-village',3.4,.0)
P('Next to the *Mississippi River* stands a city called *Cahokia.*')
cam(-90.05,38.66,.85,48,0,2.5)
mont=[(-90.06+R_.normal(0,.13),38.66+R_.normal(0,.06)) for _ in range(46)]
def monticulos(d,dt=0.):
    P_=sorted(mont,key=lambda p:-p[1])
    def f(c,v,t,u):
        k=env(t,0,d,0,.5)
        for i,p in enumerate(P_):
            g=eb(cl((t-(i*37%46)*.045)/.4))
            if g<=0:continue
            x,y=v.xy(*p);s=v.W/2560*(30+(i*13%26)+(70 if i==23 else 0))*g;q=skia.Path();q.addPoly([skia.Point(x-s,y),skia.Point(x-s*.5,y-s*.72),skia.Point(x+s*.5,y-s*.72),skia.Point(x+s,y)],True);c.drawOval(skia.Rect.MakeXYWH(x-s*1.1,y-s*.12,s*2.6,s*.42),pt('#000000',.35*k,blur=8));c.drawPath(q,pt('#7d8f3f',k));q2=skia.Path();q2.addPoly([skia.Point(x+s*.1,y),skia.Point(x+s*.18,y-s*.72),skia.Point(x+s*.5,y-s*.72),skia.Point(x+s,y)],True);c.drawPath(q2,pt('#55652a',k));c.drawLine(x-s*.5,y-s*.72,x+s*.5,y-s*.72,pt('#c9d57f',k,w=4))
    ev('l',T_()+dt,d,f)
monticulos(12.5,.4)
P('It has plazas, neighborhoods, and *more than a hundred giant mounds* of earth…')
P('moved by hand, *one basket at a time.*')
cuen(0,20000,'PEOPLE  (ESTIMATES: 10,000 – 20,000)',5.4,.2,1.8,.5,.27,180)
P('Between *ten and twenty thousand* people live here.');P('That’s about the size of *London* at the time.')
cam(-90,38.7,2.2,44,0,3);anio(1400,2.2);osc(.55,5,.6,1.5,.8)
P('By fourteen hundred, *it’s empty.*');P('Nobody knows *exactly why.*')
cam(-95,39,58,22,0,2.6);pun(PUEBLOS,9.5,.6,'#ffcf7a',5,1.2)
P('So when people say America was an *empty land* waiting to be discovered…')
P('look at this map. *It was never empty.*')
anio(1491,1.2);cam(-60,30,62,30,0,3);via([(-30,28),(-45,26),(-58,24.6)],'caravel',5,.4,'#ffffff',150,1);via([(-28,30),(-43,28),(-56,26.6)],'caravel',5,.6,'#f3e7c9',115,1);via([(-28.5,26.4),(-43.5,24.2),(-57,22.8)],'caravel',5,.8,'#f3e7c9',115,1);sfx('mar',T_(),.5)
P('And in the east, there are *sails on the horizon.*',3.6)
# ======================================================== 1492
musica('A_Mission',.2,1.)
anio(1492,.6)
titulo('1492','The wrong door')
cam(-52,28,82,24,0,2.5)
for i,(L,cc) in enumerate((([(-6.9,37.2),(-17,28),(-45,25.5),(-74.5,24)],'#ffffff'),([(-6.3,36.5),(-17,27.5),(-40,19),(-61.4,15.5),(-66.5,18.3),(-71,19.8)],'#ffe08a'),([(-6.3,36.7),(-24,15.5),(-45,9),(-61,10),(-70,18)],'#9fe3ff'),([(-6.3,36.5),(-17,28),(-45,17),(-61,14.6),(-77,16),(-83.5,15.8),(-82,9.4)],'#ffb0a0'))):via(L,'caravel',2.6,.2+i*1.25,cc,95,-1,7-i*1.3)
P('Columbus crosses the Atlantic. He’ll make *four voyages.*');P('He lands on islands: Cuba, Hispaniola, *Puerto Rico.*')
cam(-84,32,50,24,0,2);tin(US48,'#ffffff',4.4,.2,.18,None,1,.3);gor('NEVER HERE',2.6,1.4,.5,.33,170,'#ff6b5e',-4)
P('But he *never sets foot* on the mainland of what becomes the United States.')
bw(.45,.75,1.2);cam(-88,33,58,26,0,2.4)
P('Something else gets there: *disease.*')
for i,(lo,la) in enumerate([(-81,26),(-90,30),(-97,26),(-77,38),(-105,31),(-84,35),(-90,38),(-71,42),(-99,38),(-110,33)]):mancha(lo,la,6.5+i%3*2,14-i*.45,.3+i*.45)
pun(PUEBLOS[:300],4.5,0,'#ffcf7a',5,.1,4)
P('*Smallpox, measles, flu.* People here have no defense against any of it.')
P('It travels *faster than the ships,* from village to village.')
P('In many places it kills most of the population *before they ever see a European.*')
bw(1,1,1);anio(1565,3.);cam(-81.3,29.9,9,38,0,3)
tin(Geo(S('Florida').g),ORO,8,1.2,.45,(-81.3,29.9),1.6);pin(-81.31,29.9,'SAINT AUGUSTINE','founded 1565','castle',8.6,1.6,ORO)
P('The Spanish come first. In 1565 they build *Saint Augustine,* in Florida.')
cam(-81.32,29.9,2.2,44,0,3)
P('It’s still there: the *oldest European-founded city* in the continental United States.')
gor('¡HOLA!',2.4,.3,.24,.42,190,ORO,-8,'pop')
P('They spoke Spanish in it *decades* before the first English colony took hold.')
cam(-60,40,76,24,0,2.6);via([(-4.5,50.3),(-25,45),(-50,38),(-74.8,36.9)],'galleon',5,.3,'#ff9c94',130,-1)
P('The English are *late.*');P('And when they finally arrive… *they almost all die.*')
# ======================================================== 1607
musica('Lurking Sloth' if False else 'Cold Journey',.1,1.)
anio(1607,1.);cam(-76.75,37.15,3,42,0,2.4)
titulo('1607','The worst start possible')
pin(-76.78,37.21,'JAMESTOWN','Virginia','wooden-fence' if False else 'block-house',9,0,RO);
P('About a *hundred men and boys* land in Virginia and build a fort.')
P('They call it *Jamestown.*',1.6);ico('gold-nuggets',2.6,.1,.78,.4,220,ORO)
P('They’ve come looking for *gold.*');gor('NO GOLD',2.,0,.78,.42,150,'#ff6b5e',-6)
P('There is no gold.',1.5);cam(-76.77,37.2,1.1,46,0,2.)
P('There’s a swamp, bad water, *and winter.*')
anio(1609.9,1.5);bw(.25,1.05,1.2);
def nieve(d,dt=0.,n=170):
    r=np.random.default_rng(8).random((n,4))
    def f(c,v,t,u):
        a=env(t,0,d,.8,.8)
        for q in r:
            z=.5+q[2];x=(q[0]*W+t*70*z+math.sin(t*1.3+q[3]*9)*26)%W;y=(q[1]*H+t*190*z)%H;c.drawCircle(x,y,2.2+4*q[2],pt('#ffffff',.75*a))
    ev('s',T_()+dt,d,f)
nieve(17,.3);sfx('viento',T_()+.3,.6)
P('The winter of 1609 gets its own name: *the Starving Time.*')
ico('horse-head',1.7,.2,.3,.36,210,'#ffffff');ico('sniffing-dog' if False else 'jumping-dog',1.7,1.3,.5,.36,210);ico('leather-boot',2.,2.7,.7,.36,210)
P('They eat the *horses.* Then the *dogs.*');P('Then the *leather from their boots.*')
gente(300,240,6.4,.1,1.6,2.6,'person',.5,.33,30,44,s='JAMESTOWN, WINTER OF 1609–1610')
P('Of roughly *three hundred* people in that fort…');P('about *sixty* walk out alive.',3.2)
bw(1,1,1);anio(1610.5,.8);cam(-76.4,37.1,2.6,42,0,2)
via([(-76.77,37.2),(-76.6,37.08),(-76.45,36.98)],'galleon',4.4,.3,'#ffffff',130,1);via([(-75.85,36.95),(-76.1,36.97),(-76.36,36.99)],'galleon',4.4,1.6,ORO,130,-1,3)
P('They pack up. They get on the ships. *They leave.*')
P('And on the way down the river, they meet a *supply fleet* coming the other way.');mano(-76.4,36.985,.16,.09,2.6,.2)
P('*That’s how close this was.*');P('A few days later, and there is *no Jamestown.*')
cam(-77.2,37.3,7,38,0,2.2);anio(1618,3.,.3)
VIR=nube_p(Geo(S('Virginia').g.intersection(box(-78,36.5,-75.5,38.5))),60,9)
def cultivos(d,ic_,dt=0.,Q=VIR,tam=54,color='#a6e05a'):
    def f(c,v,t,u):
        k=env(t,0,d,0,.5)
        for i,p in enumerate(Q):
            g=eb(cl((t-i*.05)/.35))
            if g>0:x,y=v.xy(*p);imagen(c,icono(ic_,color),x,y,tam*g,k,math.sin(t*2+i)*6,sombra=0)
    ev('l',T_()+dt,d,f)
cultivos(9,'curled-leaf',.4)
P('What saves them isn’t gold. *It’s a plant: tobacco.*');P('England can’t get enough.',1.8)
P('But tobacco needs land. *And it needs workers.*');P('*A lot* of workers.',1.7)
# ======================================================== 1619
musica(None,0);anio(1619.65,1.);bw(.35,.7,1.2)
titulo('1619','The ship',color='#c9d3de')
cam(-32,14,104,22,0,2.6)
A19=[(13.2,-8.8),(4,-9),(-14,-4),(-38,8),(-62,20),(-78,22),(-79.5,28),(-76.2,36.9)]
via(A19,'galleon',7.5,.2,'#e9eef4',130,-1,3);pin(13.2,-8.8,'ANGOLA',None,None,7,.4,'#c9d3de',0,-90);rot(20,9,'AFRICA',8,8,.3,'#d9dfe6');sfx('mar',T_(),.5)
P('Late August, 1619. A ship called the *White Lion…*');P('arrives at *Point Comfort,* Virginia.')
cam(-76.3,37.0,3.2,42,0,3);pin(-76.31,37.0,'POINT COMFORT','August 1619',None,6,1.6,'#c9d3de')
P('On board are *twenty-some Africans,* captured in what is now Angola.');P('They are *traded for food.*',2.6)
cam(-45,18,96,24,0,2.6)
for z in([(13,-8.8),(-10,0),(-45,18),(-79.5,32.6)],[(3,6),(-20,8),(-50,22),(-76,36.8)],[(-15,14),(-35,18),(-60,28),(-73,40.5)],[(-13,8.5),(-35,14),(-62,22),(-89.8,29.2)]):flu(z,8.5,.2,'#e9eef4',34,.10,2.4,5,2.4)
cuen(0,388000,'PEOPLE BROUGHT TO NORTH AMERICA IN CHAINS',6,.4,2.4,.5,.27,170,'#ffffff')
P('Over the next two centuries, *nearly four hundred thousand people* will be brought to North America in chains.')
cam(-85,35,50,24,0,2.4);cuen(1619,1865,'YEARS OF SLAVERY: 246',5.4,.1,2.4,.5,.27,170,'#ffffff',mil=False)
P('Slavery here will last *two hundred and forty-six years.*');P('Keep that number in mind.',2.)
def grieta(L,d,dt=0.,w=16,fin=.6,color='#0a0508',brillo='#ff5030'):
    r=np.random.default_rng(3);q=ruta(L,46);q=q+np.c_[r.normal(0,.12,len(q)),r.normal(0,.16,len(q))]
    def f(c,v,t,u):
        k=env(t,0,d,0,fin);g=eio(t/1.1);frontera(c,v,q,g,brillo,w*1.3,.9,k);p=v.xyn(q);linea(c,p,g,color,w*.75,0,k)
    ev('m',T_()+dt,d,f);sfx('grieta',T_()+dt,.8)
MASON=[(-75,39.8),(-79.5,39.6),(-81.5,38.9),(-84.5,38.8),(-88,37.3),(-89.5,36.6),(-94.5,36.5),(-103,36.6)]
grieta(MASON,3.4,.5)
P('It’s going to *tear this map in half.*',3.2)
# ======================================================== 1620-1732
musica('Noble_Race',0,1.);bw(1,1,1);anio(1620.9,.8)
titulo('1620','Everybody wants a piece')
cam(-50,46,64,26,0,2.);via([(-4.1,50.4),(-20,49),(-45,44),(-69.8,42.1)],'galleon',4.6,.1,'#ffffff',140,-1)
P('A year later, the *Mayflower* lands in the north with 102 passengers.')
cam(-70.7,41.95,2.6,44,0,2.4);pin(-70.67,41.96,'PLYMOUTH','1620','church',7,1.2,RO)
gente(102,50,4.8,.5,1.3,1.5,'person',.5,.3,26,54,s='MAYFLOWER PASSENGERS')
P('By spring, *half of them are dead.*',3.4)
ico('corn',3.4,.3,.78,.38,220,ORO,s='WAMPANOAG FARMING')
P('The survivors make it thanks to the *Wampanoag,* who show them how to farm this soil.')
gor('1675',2.6,2.6,.8,.3,170,ORO)
P('The peace between them holds for *about fifty years.*');boom(-71.2,41.75,120,.3);boom(-70.9,41.95,90,.9);boom(-71.5,41.9,80,1.4);fue(-71.2,41.75,2.6,.5)
P('Then comes a war *that destroys it.*')
anio(1664.7,1.6);cam(-74.0,40.72,1.5,46,0,2.4);pin(-74.01,40.705,'NEW AMSTERDAM','Dutch trading town','windmill',7.4,1.2,'#ff9d2e')
P('Farther south, the *Dutch* build a little trading town on an island called *Manhattan.*')
for i in range(4):via([(-73.78,40.40-.03*i),(-73.95,40.52),(-74.03+.02*i,40.62+.012*i)],'galleon',3.6,.2+.3*i,'#ff9c94',110,-1,5)
P('1664: *English warships* sail into the harbor.')
P('The Dutch governor wants to fight. *His own people beg him not to.*')
fla(.9,'#ffffff',.4,.6);pin(-74.01,40.705,'NEW YORK','no battle, new name','crown',4,.9,RO,0,-120,54)
P('So the town surrenders without a battle, *and gets a new name.*')
cam(-77.5,37.7,27,30,0,2.2)
fechas=[1607,1629,1636,1636,1664,1664,1681,1638,1634,1607,1663,1663,1732]
orden=['Virginia','Massachusetts','Maryland','Rhode Island','Connecticut','New Hampshire','North Carolina','South Carolina','New York','New Jersey','Delaware','Pennsylvania','Georgia']
anio(1680,.01);anio(1732.5,5.2,.2)
def colonias(d,dt=0.,paso=.42,a=.5,rot_=True):
    for i,n in enumerate(orden):
        tin(S(n) if n!='Massachusetts' else Geo([S(n).g,S('Maine').g]),RO,d-i*paso,dt+i*paso,a*.8,S(n).c,.6,.5);sfx('pop',T_()+dt+i*paso,.4)
colonias(18,.1)
P('The counter runs. *Massachusetts. Maryland. Carolina. Pennsylvania.*',4.)
P('By 1732 there are *thirteen colonies* in a thin line along the coast.')
cam(-88,37,58,24,0,2.2);tin(FRANCIA,VI,9.4,.3,.42,(-71,47),1.6);rot(-88,42.5,'NEW FRANCE',2.9,6.5,1.2,'#e3dbff');tin(ESP_,ORO,8,1.8,.38,(-99,19.4),1.6);rot(-107,33.2,'NEW SPAIN',2.4,5.6,2.6,'#fff1c2',6);rot(-69.6,36.4,'BRITISH COLONIES',1.6,6.6,.6,'#ffd6d3',-52)
P('England on this side. *France* on that one. *Spain* down here.',4.4)
P('All it needs is *a spark.*',1.8);cam(-79.65,39.88,5,40,0,2.6);pu(-79.65,39.88,3,.8,'#ff7a2e',110)
P('And the spark is *twenty-two years old.*',2.6)
