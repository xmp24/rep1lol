from comun import *
from shapely.affinity import translate
def ea(x,l):return lerp(eio(x),cl(x),l)
_t={}
def G_(k,off=0,n=1):
    if (k,off,n) not in _t:g=pri(k,n).g;_t[k,off,n]=Geo(translate(g,off) if off else g)
    return _t[k,off,n]
def viaje(K):
    """K: ciudad, (lon,lat), lon destino, iso destino, off, cara (lon,lat), color, km, t0, t1"""
    ci,A,x1,iso,off,fc,cc,kms_,t0,t1,isoA,nom=K
    def dib(c,v,t,d):
        f=ea(cl((t-t0)/(t1-t0)),.8 if isoA=='ar' else 0);x=lerp(A[0],x1,f);L=[(z,A[1]) for z in np.linspace(A[0],x,60)]
        linea(c,v.xyn(L),1,AM,12,1.3) if f>0 else None
        a=v.xy(*A);eti(c,ci,a[0],a[1]-150,cl((t+.05)/.3)*(1 if t<t0+1.2 else 0),isoA,46,punta=a);pulso(c,v,*A,t,r=90)
        if f>0:p=v.xy(x,A[1]);ico(c,'airplane' if 0 else 'paper-plane',p[0],p[1],120,1-cl((t-t1)/.2) if t>t1 else 1,BL,rot=(45 if x1>A[0] else -135)+math.sin(t*5)*5) if t<t1+.2 else None
        if 0<f:odometro(c,540,300,kms_*f,170,BL if f<1 else AM,'A','c',1);texto(c,'KM',540,385,'A',70,BL,1,borde='#071320')
        g=cl((t-t1)/.35);G=G_(iso,off);relleno(c,v,G,cc,.6*g,crece=(x1,A[1],eo(g)),glow=g,bw=4)
        if g>0:x,y=v.xy(*fc);cara(c,x,y,60 if iso not in('PT',) else 26,t,'guau' if t-t1<1 else 'feliz',g);g*=1-cl((t-6.4)/.2) if iso=='PT' else 1;ban(c,iso.lower(),215,560,210,min(g,cl((t-t1)/.3)),rot=-6);tit(c,nom,650,590,120,AM,min(g,cl((t-t1)/.3)),maxw=620)
    return dib
NY=('NEW YORK',(-73.6,40.58),-8.77,'PT',0,(-8.0,39.6),'#19b36b',5489,1.9,5.0,'us','PORTUGAL')
SJ=("ST. JOHN'S",(-52.65,47.56),-3.13,'FR',0,(2.4,46.6),'#4a6cff',3720,.9,3.6,'ca','FRANCE')
RJ=('RIO DE JANEIRO',(-43.1,-22.99),14.41,'NA',0,(17.2,-22.2),NA,5894,.9,3.9,'br','NAMIBIA')
SF=('SAN FRANCISCO',(-122.55,37.75),-218.99,'JP',-360,(-221.6,36.4),'#e0384a',8489,.9,4.2,'us','JAPAN')
LI=('LIMA',(-77.2,-12.1),-216.87,'AU',-360,(-226,-24.5),AM,15203,.9,4.4,'pe','AUSTRALIA')
MP=('MAR DEL PLATA',(-57.5,-38.0),140.54,'AU',0,(134,-25),AM,17372,1.0,6.6,'ar','AUSTRALIA')
def e1(c,v,t,d):
    viaje(NY)(c,v,t,d)
    if t<1.9:tit(c,"WHAT'S STRAIGHT|*ACROSS THE OCEAN?",540,330,150,BL,cl((t+.3)/.3)*(1-cl((t-1.7)/.2)))
    if 5.0<t<9:
        q=cl((t-6.6)/.3);x,y=v.xy(-1.5,52.6)
        if q>0:relleno(c,v,pri('GB',1),RO,.5*q,bw=3);cara(c,x,y,24,t,'enfado',q);aspa(c,x,y,52,cl((t-6.9)/.3),w=14)
def e6(c,v,t,d):
    viaje(MP)(c,v,t,d)
    if 2.2<t<4.9:
        q=env(t,2.3,4.6,.3,.3);relleno(c,v,pri('ZA',1),RO,.55*q,bw=3);x,y=v.xy(24.5,-30);cara(c,x,y,40,t,'guau',q,mira=(0,.8))
def e7(c,v,t,d):
    for i,(k,lo,la) in enumerate((('US',-98,39.5),('BR',-52,-10),('FR',2.4,46.8),('NG',8,9.5),('AR',-65,-36))):
        q=cl((t-.1-i*.12)/.3);relleno(c,v,pri(k,1),[AZ,'#19b36b','#4a6cff',NA,'#58d8ff'][i],.5*q,glow=q,bw=3);carap(c,v,(lo,la),34 if k!='FR' else 16,t,'feliz',q,sem=i)
    tit(c,"WHAT'S ACROSS|*FROM YOUR BEACH?",540,330,150,BL,cl((t-.1)/.3))
def cv(A,x1,t0,t1,d,w0,w1,wv,dy=4.,fin=None,l=0):
    s=1 if x1>A[0] else -1;m=(A[0]+x1)/2;f=fin or (x1,A[1]+dy,w1);n=8
    K=[[0,A[0]+s*w0*.12,A[1]+dy*.4,w0,14,-3],[t0,A[0]+s*w0*.1,A[1]+dy*.4,w0*.95,18,2]]
    for i in range(1,n):q=ea(i/n,l);K.append([t0+(t1-t0)*i/n,lerp(A[0],x1,q),A[1]+dy*.5,wv*(.75+.25*math.sin(math.pi*i/n)),20,2-4*i/n,'l'])
    return K+[[t1+.35,f[0],f[1],f[2]*1.06,22,-3],[d,f[0],f[1],f[2],28,3]]
E=[Esc(9.0,cv(NY[1],NY[2],1.9,5.0,9.0,34,30,62,3,(-5.5,47.6,36)),e1,[(.1,1.9,'Stand on a beach in *New York.*'),(1.9,5.0,'Go straight *east.* Never turn.'),(5.05,6.6,'You land in *Portugal!*'),(6.6,8.9,'Not England. England is *way up north.*')],ef=[(0,'impact_big',-8),(1.9,'whoosh_passby',-9),(5.0,'impact_punch',-7),(6.9,'buzzer',-15)]),
Esc(5.8,cv(SJ[1],SJ[2],.9,3.6,5.8,30,24,48,1),viaje(SJ),[(.1,3.5,'East from *Canada?*'),(3.6,5.7,'*France.* Bonjour!')],corte=True,ef=[(.9,'whoosh_passby',-9),(3.6,'impact_punch',-7)]),
Esc(6.0,cv(RJ[1],RJ[2],.9,3.9,6.0,34,30,58,2),viaje(RJ),[(.1,3.8,"Rio's sunny beaches look at..."),(3.9,5.9,"the *world's oldest desert.*")],corte=True,ef=[(.9,'whoosh_passby',-9),(3.9,'impact_punch',-7)]),
Esc(6.4,cv(SF[1],SF[2],.9,4.2,6.4,34,28,70,1),viaje(SF),[(.1,4.1,'Now *west* from San Francisco...'),(4.2,6.3,'*Japan.* Two weeks by ship.' if 0 else 'Hello, *Japan!*')],corte=True,ef=[(.9,'whoosh_passby',-9),(4.2,'impact_punch',-7)]),
Esc(6.6,cv(LI[1],LI[2],.9,4.4,6.6,34,58,84,-6,(-224,-20,62)),viaje(LI),[(.1,4.3,'*Peru* has a surprise neighbor:'),(4.4,6.5,'*Australia,* 15,000 km away.')],corte=True,ef=[(.9,'whoosh_passby',-9),(4.4,'impact_punch',-7)]),
Esc(9.4,cv(MP[1],MP[2],1.0,6.6,9.4,40,62,92,6,(134,-24,64)),e6,[(.1,2.2,'And now the *crazy* one.'),(2.2,4.9,'From *Argentina* you miss *all of Africa*'),(4.9,6.5,'and keep going... and going...'),(6.6,9.3,'until you hit *Australia. Again!*')],corte=True,ef=[(1.0,'riser',-12),(2.4,'crowd_gasp',-15),(4.9,'whoosh_passby',-9),(6.6,'impact_big',-6),(6.7,'crowd_cheer',-15)]),
Esc(3.8,[[0,-32,14,112,8,3],[3.8,-32,14,104,14,-3]],e7,'Pick a *beach* in the comments.',corte=True,ef=[(0,'impact_punch',-8)])]
V=Vid('whats_straight_across_the_ocean',E,1,0)
