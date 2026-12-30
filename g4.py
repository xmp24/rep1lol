from g3 import *
import cap
# ======================================================== 1945-56
musica('Slice of Life',0,1.,10);anio(1949,1.6);cam(-95,39,54,26,0,2.2)
titulo('1945','The American dream, with small print')
CIU=[(-74,40.7),(-87.6,41.9),(-118.2,34),(-122.3,37.8),(-83,42.3),(-75.2,40),(-71,42.3),(-77,38.9),(-90.2,38.6),(-81.7,41.5),(-95.4,29.8),(-96.8,32.8),(-84.4,33.7),(-93.3,45),(-105,39.7),(-122.3,47.6),(-112,33.4),(-94.6,39.1),(-90,30),(-80.2,25.8),(-86.8,36.2),(-79,35.2),(-111.9,40.8),(-97.5,35.5)]
def barrios(d,dt=0.,dur=6.):
    r=np.random.default_rng(12);P_=[]
    for i,(lo,la) in enumerate(CIU):
        for j in range(15 if i<8 else 9):q=r.uniform(0,6.28);z=.35+.12*j;P_.append((lo+math.cos(q)*z*1.2,la+math.sin(q)*z*.8,r.random()*dur))
    P_.sort(key=lambda p:-p[1])
    def f(c,v,t,u):
        k=env(t,0,d,0,.6)
        for a_,b_,z in P_:
            g=eb(cl((t-z)/.35))
            if g>0:x,y=v.xy(a_,b_);imagen(c,icono('family-house','#ffe9b0'),x,y,40*g,k)
    ev('l',T_()+dt,d,f)
P('*Millions of soldiers* come home.',2.4);barrios(19,.1)
P('The government pays for *college* and helps them *buy a house.*');P('Whole towns appear *in months.*',2.4)
for i,n_ in enumerate(('city-car','sprout','tv')):ico(n_,3.4-i*.5,.1+i*.6,.3+.2*i,.33,200,['#8fd6ff','#a6f28f','#ffffff'][i],s=('A CAR','A LAWN','A TELEVISION')[i])
P('A car, a lawn, *a television.*',3.2)
anio(1956.5,2.2);AUT=[[(-71,42.3),(-73.8,42.7),(-78.8,42.9),(-81.7,41.5),(-87.6,41.9),(-93.6,41.6),(-96,41.2),(-104.8,41.1),(-111.9,40.8),(-119.8,39.5),(-122.3,37.8)],[(-80.2,25.8),(-81.6,30.3),(-81,34),(-77.4,37.5),(-77,38.9),(-75.2,40),(-74,40.7),(-71,42.3),(-68.8,44.8)],[(-81.6,30.3),(-86.8,30.8),(-90,30),(-95.4,29.8),(-98.5,29.4),(-106.5,31.8),(-112,33.4),(-118.2,34)],[(-117.1,32.7),(-118.2,34),(-121.5,38.6),(-122.7,45.5),(-122.3,47.6)],[(-122.3,47.6),(-112,46),(-108.5,45.8),(-100.8,46.8),(-93.3,45),(-87.9,43),(-87.6,41.9)],[(-77.9,34.2),(-78.6,35.8),(-86.8,36.2),(-90,35.1),(-97.5,35.5),(-106.7,35.1),(-117,34.9)],[(-97.4,27.8),(-98.5,29.4),(-97.7,30.3),(-96.8,32.8),(-97.5,35.5),(-97.3,37.7),(-94.6,39.1),(-93.6,41.6),(-93.3,45),(-92.1,46.8)],[(-77,38.9),(-80,40.4),(-83,40),(-86.2,39.8),(-90.2,38.6),(-94.6,39.1),(-105,39.7),(-112.5,38.6)],[(-90,30),(-90.2,32.3),(-90,35.1),(-90.2,38.6),(-88.2,40.1),(-87.6,41.9)],[(-80.2,25.8),(-82.5,28),(-84.4,33.7),(-84.5,39.1),(-83,42.3),(-84.4,46.5)]]
for i,L in enumerate(AUT):lin(L,4.6,.2+i*.18,'#ffe14d',7,5.6)
cuen(0,41000,'MILES OF INTERSTATE HIGHWAY',4.6,1.,2.4,.5,.3,200);P('And in 1956, the *biggest road project* the world had ever seen:',3.8);P('*forty-one thousand miles* of highway.',3.)
bw(.5,.75,1.);osc(.35,6,.1);gor('SMALL PRINT',3.,.2,.5,.3,170,'#ffb0a6',-3);P('But there’s *small print.*',2.2);P('In much of the country, that house and that loan are for *white families only.*')
cam(-86.3,32.38,3,44,0,2.2);pin(-86.3,32.38,'MONTGOMERY','Alabama','bus',9,.8);cale('DEC',1,1955,4.4,.4,.84,.4,290);P('December 1955. *Montgomery, Alabama.*');P('A woman named *Rosa Parks* is told to give up her seat on a bus.');gor('NO.',2.6,.1,.5,.34,340,'#ffffff');P('*She says no.*',2.6)
gente(48,0,5.6,.2,9,1,'walk',.5,.25,24,76,s='381 DAYS ON FOOT');P('For *381 days,* the Black citizens of that city walk to work instead of taking the bus.')
P('Leading them is a preacher who is only *twenty-six:* Martin Luther King Jr.');bw(1,1,1)
# ======================================================== 1959
musica('Honor Bound',0,1.,20);anio(1959.0,1.6);cam(-128,43,92,24,0,2.4)
titulo('1959','The last pieces')
P('*Stop the counter* for a second.',2.2);anio(1959.03,.4);cale('JAN',3,1959,3.6,.1,.84,.42,290);cam(-150,58,60,30,0,1.8);tin(AK,ORO,4.4,1.,.5,(-150,64),1.);sfx('impacto',T_()+1.6,.8);P('January 1959: *Alaska.*',3.2)
anio(1959.645,.8,.8);cale('AUG',21,1959,3.6,.1,.84,.42,290);cam(-157.5,20.6,12,34,0,2.);tin(S('Hawaii'),ORO,4.4,1.2,.6,(-155.5,19.6),1.);sfx('impacto',T_()+1.8,.8);P('August: *Hawaii.*',3.2);anio(1960.2,.5)
cam(-120,45,96,22,0,2.4);gor('49',1.4,.2,.42,.33,260,'#ffffff');gor('50',3.,1.2,.58,.33,320,ORO);P('Forty-nine. *Fifty.*',3.);P('This is it. This is *the map you know.*');P('It took *a hundred and eighty-three years* to finish.')
osc(.5,3,.1);P('And three years later, *it was almost erased.*',3.4)
# ======================================================== 1962
musica('Dangerous',0,1.,20);anio(1962.79,1.4)
titulo('1962','Thirteen days')
cam(-82.5,24,20,34,0,2.2);pin(-83.2,22.7,'SOVIET MISSILES','San Cristóbal, Cuba','missile-pod',7,.6,RO,-230,-60);via([(-90,26),(-86,23.8),(-82,22.6),(-79,23.5)],'airplane',4.,.2,'#dfe8f5',80,1,1);P('October 1962. A *spy plane* takes a photo over Cuba.');[fla(-1.2+i*.3,'#ffffff',.18,.35) for i in range(3)];sfx('camara',T_()-1.2,.8)
dis((-80.7,25.1),(-81.4,23.15),'90 miles',4.2,.4);P('Soviet *nuclear missiles,* ninety miles from Florida.')
cam(-92,36,66,26,0,2.4)
for r_,n_ in((18.3,'1,100 nautical miles'),(36.7,'2,200 (planned missiles)')):ola(-83.2,22.7,r_,7.6,.2+r_*.03,'#ff4433',1.6,.12,7)
def rad(d,dt=0.):
    def f(c,v,t,u):
        k=env(t,0,d,.6,.4)
        for r_,n_ in((18.3,'1,100 nautical miles'),(36.7,'2,200 (planned missiles)')):x,y=v.xy(-83.2-r_*.28,22.7+r_*.955);texto(c,n_,x,y+44,'M9',42,'#ffd0c8',k,borde='#2a0505')
    ev('l',T_()+dt,d,f)
rad(6.4,1.4);cuen(1,13,'DAYS',5.,.6,4.,.84,.42,230);P('For *thirteen days,* the world holds its breath.')
P('Even Washington is *within range.*',3.)
cam(-67,26.5,12,40,0,2.4);bw(.8,.8,1.2);via([(-70,24.5),(-68,26),(-65.6,27.2)],'submarine',9,.4,'#ff9a8f',150,1,13);
for i in range(9):boom(-67.8+.35*(i%4)+.1*i,25.8+.2*(i%3),50,2.+i*.6,.3)
P('Deep under the ocean, a Soviet submarine *loses contact with Moscow…*');P('while American ships drop *warning charges* on top of it.')
P('The captain thinks *the war may have started.* He has a nuclear torpedo.');ico('nuclear',3.2,-1.6,.5,.33,240,'#ffcf5a')
P('By most accounts, another officer on board *has to agree.*');P('His name is *Vasily Arkhipov.*',2.6);gor('NO.',2.8,.1,.5,.34,340,'#ffffff');P('*He says no.*',2.8);bw(1,1,1)
cam(-86,30,46,26,0,2.2);P('The missiles go home. Most people *never learned his name.*')
# ======================================================== 1963-68
musica('Burt\'s Requiem',0,1.,30);anio(1963.66,1.);cam(-77.03,38.9,2.0,46,0,2.2)
titulo('1963','The country shakes')
pin(-77.03,38.89,'WASHINGTON','August 28, 1963','capitol',6,.4)
def marcha(d,dt=0.,n=170):
    r=np.random.default_rng(31).random((n,3))
    def f(c,v,t,u):
        k=env(t,0,d,0,.6)
        for i,q in enumerate(r):
            a_=q[0]*6.283;R=1.1*(1-eio(cl((t-q[2]*1.5)/3.4)))+.05+.16*q[1];x,y=v.xy(-77.03+math.cos(a_)*R,38.885+math.sin(a_)*R*.55);imagen(c,icono('walk',['#ffffff','#ffe1b0','#cfe3ff'][i%3]),x,y-abs(math.sin(t*7+i))*6,46,k,flip=math.cos(a_)>0)
    ev('l',T_()+dt,d,f);sfx('gente',T_()+dt,.4)
marcha(8,.1);P('*A quarter of a million people* march on Washington.',4.4);anio(1963.9,1.);cam(-96.8,32.78,2.6,44,0,2.2);bw(.3,.7,1.);pin(-96.808,32.779,'DALLAS','November 22, 1963',None,4,.8,'#c9d3de');P('Three months later, President *Kennedy* is shot in Dallas.')
bw(1,1,1.);anio(1965.6,2.4);cam(-90,36,44,26,0,2.2);ico('scroll-unfurled',5.6,.2,.34,.33,220,'#fff3cf',s='1964: CIVIL RIGHTS ACT');ico('vote',4.4,2.,.66,.33,220,'#fff3cf',s='1965: VOTING RIGHTS ACT');tin(SURG,AZ,8,1.,.3,(-84,33),2.);P('1964: the *Civil Rights Act.* 1965: the *Voting Rights Act.*',4.4);P('The promise broken in 1877 is *finally written into law.*')
globo(5.4,[[0,-120,30,560],[2.6,150,22,600],[5.4,108,16,900]],0,.5);tin(pais('VN'),RO,16,2.4,.5);P('But on the other side of the world, there’s a war that *nobody knows how to win.*')
corte(108,15.5,16,34);rot(110.5,16.5,'VIETNAM',.9,8,.1,'#ffffff',-60);[boom(105.8+(i*37%30)/12,11+(i*53%60)/6.5,70,.3+i*.5,.35) for i in range(14)];cuen(0,58220,'AMERICANS KILLED',5.,1.,2.,.28,.33,180,'#ffffff');P('More than *58,000 Americans* will die there, along with *millions of Vietnamese.*');ico('tv',2.8,.2,.75,.33,240);P('And it’s the first war people *watch at dinner.*')
musica('Crisis',0,1.,50);anio(1968.27,1.6);corte(-93,38.4,60,26);cam(-93,38.4,56,26,0,3);bw(.5,.8,1.);gor('1968',2.4,.2,.5,.3,240,ORO);pin(-90.05,35.13,'MEMPHIS','April 4, 1968',None,8,.8,'#c9d3de');P('1968. In April, *Martin Luther King* is murdered…',3.4)
RIO=CIU+[(-88,42.5),(-76.6,39.3),(-84.5,39.1),(-80,40.4),(-94.6,39),(-81.4,28.5),(-83.7,43),(-73.8,42.6),(-78.9,36)]
fuegos([RIO[i] for i in(0,1,4,5,7,8,9,12,17,20,25,26,27,24)],9,.2,30);P('and riots break out in *more than a hundred cities.*');pin(-118.29,34.06,'LOS ANGELES','June 5, 1968',None,5,.1,'#c9d3de');P('In June, *Robert Kennedy* is killed too.',3.);grieta([(-104,48.5),(-101,44),(-98,41.5),(-95,39),(-91.5,37),(-90,34),(-90.5,30)],5,.3,14);P('It feels like the map is *tearing again.*',3.)
osc(.75,4.,.1,.8,.4);bw(.8,.6,1.);P('And then, one summer night, *everybody looks up.*',3.6)
# ======================================================== 1969
musica('Finally See The Light',0,1.,20);anio(1969.55,1.2);bw(1,1,.5);cam(-80.6,28.55,1.8,46,0,2.)
titulo('1969','The second footprint')
def cohete(d,dt=0.):
    def f(c,v,t,u):
        x,y=v.xy(-80.6,28.6);h=ei(cl(t/3.4))*H*1.1;k=env(t,0,d,.2,.01);yy=y-h-60
        for i in range(16):q=i/16;c.drawCircle(x+math.sin(i*3.1+t*3)*(14+20*q),y-h*(1-q)+10,22+46*q*cl(t/1.2),pt(mez('#fff0b0','#e8e8e8',q*1.6),.5*k,blur=14))
        fuego(c,x,yy+80,t,34,k);imagen(c,icono('rocket','#ffffff',512),x,yy,150,k,-45,sombra=6)
    ev('l',T_()+dt,d,f);sfx('cohete',T_()+dt,1.);temb(3,8,dt)
pin(-80.6,28.6,'KENNEDY SPACE CENTER','Apollo 11','rocket',2.4,0);cohete(3.6,1.);esp(3.9)
def luna(c,W_,t,zoom=1.,a=1.):
    """superficie lunar vista en perspectiva, con la Tierra encima"""
    if a<=0:return
    c.saveLayerAlpha(None,int(255*cl(a)));c.drawRect(skia.Rect.MakeWH(W,H),pt('#020308'));r=np.random.default_rng(3).random((260,3))
    for q in r:c.drawCircle(q[0]*W,q[1]*H*.6,1+q[2]*2,pt('#ffffff',.3+.6*q[2]))
    ex,ey=W*.72,H*.20;R=120
    for i in(4,3,2,1):c.drawCircle(ex,ey,R*(1+i*.05),pt('#58c8ff',.10))
    im=_tierra();c.save();q=skia.Path();q.addCircle(ex,ey,R);c.clipPath(q,skia.ClipOp.kIntersect,True);c.drawImageRect(im,skia.Rect.MakeXYWH(ex-R,ey-R,2*R,2*R),LIN,skia.Paint());p=skia.Paint();p.setShader(skia.GradientShader.MakeLinear([skia.Point(ex-R,ey-R*.4),skia.Point(ex+R,ey+R*.5)],[col('#000000',0),col('#000000',.15),col('#000008',.9)],[0,.45,.9]));c.drawCircle(ex,ey,R+1,p);c.restore()
    im=_suelo();c.save();hz=H*.50;m=skia.Matrix()
    src=[skia.Point(0,0),skia.Point(im.width(),0),skia.Point(im.width(),im.height()),skia.Point(0,im.height())];z=zoom;dst=[skia.Point(-W*.15*z,hz),skia.Point(W*(1+.15*z),hz),skia.Point(W*(1+1.1*z),H*(1+.45*z)),skia.Point(-W*1.1*z,H*(1+.45*z))];m.setPolyToPoly(src,dst);q=skia.Path();q.moveTo(0,H);q.lineTo(0,hz+16)
    for i in range(41):q.lineTo(W*i/40,hz-16*math.sin(i*.31)-9*math.sin(i*.9+1)+6)
    q.lineTo(W,H);q.close();c.clipPath(q,skia.ClipOp.kIntersect,True);c.drawRect(skia.Rect.MakeWH(W,H),pt('#77767a'));c.concat(m);c.drawImage(im,0,0,LIN,skia.Paint());c.restore();c.restore()
_L={}
def _tierra():
    if 't' not in _L:
        a,S_=lienzo(260,260);g=Globo(260,260,-60,20,128);c=S_.getCanvas();g.fondo(c,0);S_.flushAndSubmit() if hasattr(S_,'flushAndSubmit') else 0;_L['t']=skia.Image.fromarray(a.copy(),colorType=skia.kBGRA_8888_ColorType,copy=True)
    return _L['t']
def _suelo(s=2000,sem=2,n=260,tono=(.52,.52,.54)):
    k=(s,sem)
    if k not in _L:
        r=np.random.default_rng(sem);h=np.zeros((s,s),np.float32)
        for o in range(2,10):
            z=r.standard_normal((2**o+3,2**o+3)).astype(np.float32);h+=cv2.resize(z,(s,s),interpolation=cv2.INTER_CUBIC)*.55**o*26
        yy,xx=np.mgrid[0:s,0:s].astype(np.float32)
        for i in range(n):
            R=6+150*r.random()**7+14*r.random();x,y=r.random(2)*s;a,b,c_,d=int(max(0,y-2*R)),int(min(s,y+2*R)),int(max(0,x-2*R)),int(min(s,x+2*R));D_=np.hypot(xx[a:b,c_:d]-x,yy[a:b,c_:d]-y)/R;h[a:b,c_:d]+=R*.42*(np.where(D_<1,(D_**2-1)*.9,0)+np.exp(-((D_-1.05)/.22)**2)*.42)
        sh=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)*.8+cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)*.5;L=np.clip(.62+np.tanh(sh*.10)*.42,0.05,1.1);L*=1+r.standard_normal((s,s)).astype(np.float32)*.05;b=np.dstack([np.clip(L*tono[2]*255*1.15,0,255),np.clip(L*tono[1]*255*1.15,0,255),np.clip(L*tono[0]*255*1.15,0,255),np.full((s,s),255)]).astype(np.uint8);_L[k]=skia.Image.fromarray(b,colorType=skia.kBGRA_8888_ColorType,copy=True).withDefaultMipmaps()
    return _L[k]
def bota(c,x,y,h,ang,a=1.,color='#26262a',luz_='#d9d9de'):
    """huella de bota con tacos"""
    k=h/200;c.save();c.translate(x,y);c.rotate(ang);c.scale(k,k)
    def forma():
        q=skia.Path();q.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-38,-100,38,18),38,40));q.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-31,12,31,100),30,30));q.setFillType(skia.PathFillType.kWinding);return q
    q=forma();c.save();c.translate(3,4);c.drawPath(q,pt(luz_,.75*a,blur=1.5));c.restore();c.drawPath(q,pt(mez(color,'#808088',.35),a));c.save();c.clipPath(q,skia.ClipOp.kIntersect,True)
    for i in range(-11,12):c.drawRect(skia.Rect.MakeXYWH(-42,i*9-2,84,4.6),pt(color,a));c.drawRect(skia.Rect.MakeXYWH(-42,i*9+2.6,84,1.5),pt(luz_,.4*a))
    c.restore();c.drawPath(q,pt('#141417',.55*a,w=3));c.restore()
globo(4.6,[[0,-80,26,700],[4.6,-70,22,210]],-.6,.5)
def viaje(d,dt=0.):
    def f(c,v,t,u):
        k=env(t,0,d,.5,.01);g=eio(t/d);X=W*.80;Y_=H*.30;R=60+200*g;c.save();q=skia.Path();q.addCircle(X,Y_,R);c.clipPath(q,skia.ClipOp.kIntersect,True);c.drawImageRect(_suelo(1000,7,220),skia.Rect.MakeXYWH(X-R,Y_-R,2*R,2*R),LIN,skia.Paint(Alphaf=k));p=skia.Paint();p.setShader(skia.GradientShader.MakeRadial(skia.Point(X-R*.35,Y_-R*.3),R*1.5,[col('#000000',0),col('#000008',.88)],[.35,1]));c.drawCircle(X,Y_,R+1,p);c.restore()
        q=np.stack([np.linspace(W*.5,X-R*.7,50),H*.52-np.sin(np.linspace(0,1,50)*3.1)*H*.16+np.linspace(0,1,50)*(Y_-H*.52)],1);e=linea(c,q,g,ORO,6,.6,k,2.4)
        c.drawCircle(float(e[0]),float(e[1]),12,pt('#ffffff',k))
    ev('s',T_()+dt,d,f)
viaje(4.2,-.2);P('July 20th, 1969. *Two men* are landing on the Moon.',4.)
def escena_luna(d,dt=0.,i=.5,o=.5,z0=1.,z1=1.25):ev('L',T_()+dt,d,lambda c,v,t,u:luna(c,W,t,lerp(z0,z1,t/d),env(t,0,d,i,o)))
escena_luna(17.6,-.2)
def modulo(d,dt=0.):
    def f(c,v,t,u):
        k=env(t,0,d,.5,.5);g=eio(t/6.4);x=W*.44;y=H*lerp(.12,.60,g);s=1+.35*g
        c.drawOval(skia.Rect.MakeXYWH(x-160*g-30,H*.70,320*g+60,54),pt('#000000',.5*k*g,blur=16));c.save();c.translate(x,y);c.scale(s,s)
        if g<.985:
            for j in range(8):q=(t*3+j*.125)%1;c.drawCircle(math.sin(j*4)*14,86+q*110,20+26*q,pt('#ffd79a',.32*(1-q),blur=10))
        for sx in(-1,1):c.drawLine(sx*60,40,sx*120,100,pt('#c9a24a',k,w=9));c.drawRect(skia.Rect.MakeXYWH(sx*120-22,98,44,8),pt('#c9a24a',k))
        q=skia.Path();q.addPoly([skia.Point(*z) for z in((-90,8),(-66,-14),(66,-14),(90,8),(90,44),(66,66),(-66,66),(-90,44))],True);c.drawPath(q,pt('#c9a24a',k));c.drawRect(skia.Rect.MakeXYWH(-90,18,180,8),pt('#8f6f2a',k));q=skia.Path();q.addPoly([skia.Point(*z) for z in((-56,-16),(-68,-56),(-40,-98),(38,-98),(66,-56),(54,-16))],True);c.drawPath(q,pt('#b9bcc4',k));c.drawRect(skia.Rect.MakeXYWH(-34,-78,24,24),pt('#20242c',k));c.drawRect(skia.Rect.MakeXYWH(12,-78,24,24),pt('#20242c',k));c.drawRect(skia.Rect.MakeXYWH(-14,64,28,20),pt('#5c5f68',k));c.restore()
        if g<.96 and t>1.2:
            b=.5+.5*math.sin(t*9);texto(c,'1202 ALARM',W*.16,H*.34,'M9',56,mez('#7a1010','#ff4d4d',b),k,borde='#1a0505');texto(c,f'FUEL {max(17,int(60-43*cl((t-2)/4))):d} s',W*.16,H*.42,'M9',56,ORO,k,borde='#1a0505')
    ev('L',T_()+dt,d,f);sfx('alarma',T_()+1.3,.4)
modulo(12.6,.1);P('The computer is showing *alarms.* There are *rocks* everywhere.');P('And they have *less than a minute* of fuel left.')
sfx('impacto',T_()+.1,.7);P('Hundreds of millions of people are watching.',3.);P('*The Eagle has landed.*',3.)
def huella_luna(d,dt=0.):
    def f(c,v,t,u):
        k=env(t,0,d,.5,.6);c.saveLayerAlpha(None,int(k*255));im=_suelo(1400,9,90,(.56,.56,.58));z=1.5+.1*t;w=W*z*.9;c.drawImageRect(im,skia.Rect.MakeXYWH(W/2-w/2,H*.42-w/2,w,w),LIN,skia.Paint());g=eo((t-.6)/.3)
        if g>0:bota(c,W/2,H*.40,640*(1.12-.12*g),14,g)
        vineta(c,W,H,.7);c.restore()
    ev('L',T_()+dt,d,f);sfx('paso',T_()+dt+.7,1.);sfx('impacto',T_()+dt+.7,.5)
huella_luna(5.2,0);esp(.4);P('*Twelve seconds* over a beach in North Carolina…',3.);P('And sixty-five years later, *this.*',2.2)
corte(-95,38.4,60,24);noc(4.4,.6,-.2,.3,.6,1.);pun(nube_p(US48,300,91),4.2,0,'#ffe9b0',5,1.6);P('There were people alive that night who had been *born before the airplane.*')
# ======================================================== 1974-91
musica('Volatile_Reaction',0,1.,30);corte(-92,39,58,24);anio(1974.6,1.8)
titulo('1974','Down, and up again')
P('After the Moon, *the fall.*',2.);pin(-77.03,38.9,'WASHINGTON','August 9, 1974','capitol',8,.1);P('*Richard Nixon* becomes the only president ever to resign.')
anio(1980,3.);cam(-85,41.4,17,34,0,2.2);bw(.6,.85,1.)
for i in range(9):via([(-88.8+i*.75,40.4+.05*i),(-88.6+i*.75,40.4+.05*i)],'city-car',2.4,.05*i,'#ffffff',74,1,2)
RUST=[(-83,42.3,'DETROIT'),(-81.7,41.5,'CLEVELAND'),(-80,40.4,'PITTSBURGH'),(-87.4,41.6,'GARY'),(-83.7,43,'FLINT'),(-80.65,41.1,'YOUNGSTOWN'),(-78.9,42.9,'BUFFALO')]
for i,(lo,la,n_) in enumerate(RUST):pin(lo,la,n_,None,'factory',5,1.8+i*.25,'#d9803a',0,-80,32);mancha(lo,la,1.6,8,2.+i*.25,'#8a3d14',2.,.7)
P('*Lines for gas.* Factories closing.',3.);P('Whole cities in the Midwest *start to rust.*')
bw(1,1,1.);cam(-122.05,37.45,1.4,48,0,2.4);anio(1984,2.);noc(9.6,.6,.6,1.,.6,1.)
GAR=[(-122.07,37.34),(-122.14,37.44),(-122.03,37.37),(-121.95,37.33),(-122.18,37.46),(-122.0,37.4),(-122.1,37.39),(-121.89,37.33),(-122.2,37.49)]
def garajes(d,dt=0.):
    def f(c,v,t,u):
        k=env(t,0,d,0,.5)
        for i,p in enumerate(GAR):
            g=eb(cl((t-.3-i*.28)/.4))
            if g>0:
                x,y=v.xy(*p);c.drawCircle(x,y,70*g,pt('#7fe0ff',.28*k*(.8+.2*math.sin(t*5+i)),blur=24));imagen(c,icono('house','#dfeaf5'),x,y,72*g,k);imagen(c,icono('tv','#7fe0ff'),x,y+4,30*g,k)
    ev('l',T_()+dt,d,f)
garajes(9.4,.2);P('But look over here, *in California.*',2.4);P('In garages and spare rooms, a few kids are building *machines nobody asked for.*');P('*Computers.* For your house.',2.6)
globo(16,[[0,-60,40,560],[3,13,46,640],[8,40,52,640],[16,90,56,640]],0,.5);anio(1989.86,1.6);URS=[pais(x) for x in('RU','UA','BY','KZ','UZ','TM','KG','TJ','GE','AM','AZ','LT','LV','EE','MD')]
def urss(d,dt=0.):
    def f(c,v,t,u):
        g=ei(cl((t-6.6)/3.))
        for i,G in enumerate(URS):tenir(c,v,G,RO,.55*env(t,0,d,.6,.6)*(1-cl(g*2.2-i*.08)),0,.8*env(t,0,d,.6,.6))
    ev('t',T_()+dt,d,f)
urss(15,.4);rot_g([(13.4,52.5,'BERLIN',.8)],5,.4);sfx('grieta',T_()+2.,.9);temb(.8,14,2.);P('1989. *The Berlin Wall falls.*',4.6);anio(1991.98,1.6);P('1991. The *Soviet Union* disappears from the map.',4.4)
P('For the first time, there’s *only one giant* left.');P('And it thinks *the hard part is over.*',2.8)
# ======================================================== 2001
musica(None,0);anio(2001.695,2.);cam(-80,39.6,26,28,0,2.4)
titulo('2001','A blue sky',color='#c9e4ff')
r_=np.random.default_rng(77);VUE=[]
for i in range(230):
    a_,b_=r_.choice(len(CIU),2,replace=False);VUE.append((CIU[a_],CIU[b_],r_.random(),.05+.04*r_.random(),r_.random()))
def trafico(d,dt=0.,ap=None):
    def f(c,v,t,u):
        k=env(t,0,d,.6,.5)
        for A_,B_,q,vel,z in VUE:
            if ap and t>ap[0]+z*(ap[1]-ap[0]):continue
            g=(q+t*vel)%1;x,y=v.xy(lerp(A_[0],B_[0],g),lerp(A_[1],B_[1],g));c.drawCircle(x,y,13,pt('#ffe9b0',.25*k));c.drawCircle(x,y,5,pt('#fff6df',k))
    ev('l',T_()+dt,d,f)
trafico(31,-1.);P('September 11th, 2001. *A Tuesday,* with a perfectly blue sky.')
BO,NW,DU,LA_=(-71.01,42.36),(-74.17,40.69),(-77.46,38.95),(-118.4,33.9);WTC,PEN,SHA=(-74.013,40.712),(-77.056,38.871),(-78.9,40.05)
for L in([BO,(-72.8,42.7),(-73.9,42.7),(-73.9,41.6),WTC],[BO,(-72.5,41.8),(-74.6,41.1),(-75,40.5),WTC],[DU,(-80,39),(-82.7,38.4),(-80,38.6),PEN],[NW,(-77.5,41),(-81.8,41.2),(-80.4,40.4),SHA]):lin(L,7.5,.2,'#ff5a4a',7,17)
P('*Four planes.*',2.4);cuen(0,102,'MINUTES',4.,.1,2.2,.5,.3,220,'#ffffff');P('*A hundred and two minutes.*',3.4);osc(.4,6,.1);cuen(0,2977,'LIVES',4.6,.1,2.4,.5,.3,230,'#ffffff');P('Nearly *three thousand people.*',4.8)
cam(-96,38.8,60,22,0,2.6)
for e in EV:
    pass
ev('l',T_(),.01,lambda *a:None)
def apaga(d,dt=0.):
    pass
i_=[e for e in EV if e['z']=='l' and abs(e['a']-0)>1 and e['b']-e['a']==31][-1];t0_=T_()-i_['a'];_f=i_['f']
def _tr(c,v,t,u,ap=(t0_+1.4,t0_+6.4)):
    k=env(t,0,31,.6,.5);n=0
    for A_,B_,q,vel,z in VUE:
        if t>ap[0]+z*(ap[1]-ap[0]):continue
        g=(q+t*vel)%1;x,y=v.xy(lerp(A_[0],B_[0],g),lerp(A_[1],B_[1],g));c.drawCircle(x,y,13,pt('#ffe9b0',.25*k));c.drawCircle(x,y,5,pt('#fff6df',k))
i_['f']=_tr
P('For the first time in history, *every civilian plane* in the country is ordered to land.',6.);P('*Silence.*',2.6)
musica('Black_Vortex',0,1.,60);globo(12.6,[[0,-60,34,600],[4,55,33,700],[12.6,60,32,760]],0,.6);tin(pais('AF'),'#ff9d5c',11,1.6,.6);tin(pais('IQ'),'#ff9d5c',9.4,3.4,.6);rot_g([(66,34,'AFGHANISTAN',2.),(43.7,33,'IRAQ',3.8)],11.4,.4);anio(2003.3,2.4,1.)
P('What follows is a war in Afghanistan that will last *twenty years,* and another in Iraq.');P('Soldiers will be sent to fight who *weren’t even born* on that Tuesday.')
# ======================================================== 2007-2020
musica('Movement_Proposition',0,1.,30);anio(2007.03,1.6);cam(-122.35,37.78,1.6,46,0,2.2)
titulo('2007','Everything, faster')
pin(-122.402,37.784,'SAN FRANCISCO','January 9, 2007',None,5,.1);ico('smartphone',5.,1.2,.5,.33,280,'#ffffff');P('A man in a black sweater takes *a phone* out of his pocket…');cam(-96,38.6,60,24,0,2.2)
[ola(-122.4,37.78,60,3.6,.1+i*.4,'#7fe0ff',2.6,0,5) for i in range(4)];pun(nube_p(US48,420,51),5,.4,'#7fe0ff',5,3.);P('and the whole world *changes how it lives.*')
anio(2008.72,1.4);cuen(1850,2008,'LEHMAN BROTHERS, 1850 – 2008',4.6,1.6,1.4,.5,.29,190,'#ff8a7d',mil=False);P('2008. *The housing market breaks.* Banks more than a hundred years old die in a weekend.')
CAS=nube_p(US48,360,61)
def desahucios(d,dt=0.):
    r=np.random.default_rng(7).random(len(CAS))
    def f(c,v,t,u):
        k=env(t,0,d,.4,.5)
        for p,z in zip(CAS,r):x,y=v.xy(*p);g=cl((t-.6-z*3.4)/.3);imagen(c,icono('house',mez('#dfeaf5','#ff3b30',g)),x,y+g*6,34*(1+.3*math.sin(g*3.14)),k*(1-.25*g),g*12)
    ev('l',T_()+dt,d,f)
desahucios(5.2,0);P('*Millions of families* lose their homes.',4.2);anio(2008.86,.6)
cale('NOV',4,2008,5.4,.4,.84,.42,290);P('And in November, a country that once counted people as *three-fifths…*');P('elects its first Black president: *Barack Obama.*');
anio(2020.25,3.);bw(.4,.75,1.4);noc(6.,.5,.5,1.,.8,1.,(1.,4.));P('2020. *A virus* empties the streets.',3.6)
CON=nube_p(US48,900,71)
def casos(d,dt=0.):
    r=np.random.default_rng(8);w=np.array([min(math.hypot(p[0]-q[0],p[1]-q[1]) for q in CIU) for p in CON]);o=(w/w.max()*.7+.3*r.random(len(w)))
    def f(c,v,t,u):
        k=env(t,0,d,.3,.6)
        for p,z in zip(CON,o):
            g=eo((t-z*4.2)/.5)
            if g>0:x,y=v.xy(*p);c.drawCircle(x,y,13*g,pt('#ff3b30',.42*k));c.drawCircle(x,y,5*g,pt('#ffb0a6',.8*k))
    ev('l',T_()+dt,d,f)
casos(11.6,.1);cuen(0,1200000,'AMERICANS KILLED BY COVID-19 (APPROX.)',4.8,.6,2.6,.5,.29,190,'#ffffff');P('*More than a million* Americans will die.',4.4)
P('The country argues about *almost everything:* masks, police, elections, the past.');grieta([(-104,48.5),(-101,44),(-98,41.5),(-95,39),(-91.5,37),(-90,34),(-90.5,30)],7,.3,14,.8);P('Its two halves look at the *same map,* and see *two different countries.*')
bw(1,1,1.4);P('Maybe that sounds new. But you’ve just watched *the whole thing.*');P('*It isn’t.*',2.2)
# ======================================================== 2026
musica('Heroic_Age',0,1.,20);anio(2026.5,2.);cam(-97,38.4,62,24,0,2.2)
titulo('2026','Two hundred and fifty')
noc(12.4,.62,-.4,.8,1.,1.)
r_=np.random.default_rng(5)
for i in range(34):
    lo,la=CIU[i%len(CIU)];s_=i;cc=[ORO,'#ff5a5a','#8fd6ff','#ffffff'][i%4]
    ev('l',T_()+.1+i*.31,1.8,(lambda lo,la,s_,cc:lambda c,v,t,u:fuegos_art(c,*(np.array(v.xy(lo,la))-[0,60]),t,130+s_%3*30,cc,s_))(lo,la,s_,cc))
[sfx('fuegosart',T_()+.2+i*2.6,.5) for i in range(4)]
cale('JULY',4,2026,5,.2,.5,.34,360);P('July 4th, 2026. The United States turns *two hundred and fifty.*',4.6);cuen(3.9,341.8,'MILLION PEOPLE',5.4,.2,3.,.5,.3,230,dec=1);P('*3.9 million* people have become almost *three hundred and forty-two million.*',5.4)
globo(6.4,[[0,-85,30,640],[6.4,-60,24,230]],.0,.6)
def artemis(d,dt=0.):
    def f(c,v,t,u):
        k=env(t,0,d,.5,.5);X,Y_,R=W*.84,H*.27,110;c.save();q=skia.Path();q.addCircle(X,Y_,R);c.clipPath(q,skia.ClipOp.kIntersect,True);c.drawImageRect(_suelo(1000,7,220),skia.Rect.MakeXYWH(X-R,Y_-R,2*R,2*R),LIN,skia.Paint(Alphaf=k));p=skia.Paint();p.setShader(skia.GradientShader.MakeRadial(skia.Point(X-R*.35,Y_-R*.3),R*1.5,[col('#000000',0),col('#000008',.88)],[.35,1]));c.drawCircle(X,Y_,R+1,p);c.restore()
        T1=np.linspace(0,1,40);go=np.stack([lerp(W*.5,X,T1),lerp(H*.5,Y_-R*1.6,T1)-np.sin(T1*3.14)*90],1);th=np.linspace(-1.57,1.57,24);v_=np.stack([X+np.cos(th)*R*1.6,Y_+np.sin(th)*R*1.6],1);ba=np.stack([lerp(X,W*.52,T1),lerp(Y_+R*1.6,H*.55,T1)+np.sin(T1*3.14)*70],1);q=np.vstack([go,v_,ba]);e=linea(c,q,eio(t/(d*.9)),ORO,6,.6,k);c.drawCircle(float(e[0]),float(e[1]),13,pt('#ffffff',k));texto(c,'ARTEMIS II',X,Y_+R*2.5,'M9',44,'#ffffff',k,borde='#06111d')
    ev('s',T_()+dt,d,f)
artemis(6.2,.2);P('And that same spring, *four astronauts* flew around the Moon…',3.2);P('farther from Earth than *any human being* had ever been.',3.2)
# ======================================================== FINAL
musica('Finally See The Light',0,1.,60);corte(-97,38.6,62,22);sfx('rebobina',T_(),1.);sin_hud(0)
T_r=T_();ny=[2026.5,1959,1900,1861,1803.5,1776.6,1491,1100,-21000];anio(1959.9,.9,.05);anio(1890,1.5);anio(1803.3,1.6);anio(1776.6,1.1);anio(1500,.7);anio(-21000,1.4);ter(1,.01)
hielo(6.4,6.2,1.2);P('So *rewind it.*',2.);P('*Fifty. Thirteen. Zero.*',4.4);P('Back to the *ice…*',2.);bw(.8,.92,1.)
cam(-106.33,32.83,.9,46,0,3.);pasos([(-106.62,32.72),(-106.45,32.78),(-106.3,32.80),(-106.1,32.9)],9.4,.6,12,.052,paso=.3);P('and to the mud *beside a lake.*',3.2)
P('Somebody walked across this land and left *a footprint.*',4.2)
def doble(d,dt=0.):
    def f(c,v,t,u):
        k=env(t,0,d,.6,.01);g=eio((t-2.6)/.9);c.saveLayerAlpha(None,int(255*k));ba=_suelo(1400,15,0,(.78,.66,.46));m_=_suelo(1400,9,90,(.56,.56,.58));X=lerp(W,W/2,g);z=1.+.012*t
        c.save();c.clipRect(skia.Rect.MakeLTRB(0,0,X,H));w=W*1.1*z;c.drawImageRect(ba,skia.Rect.MakeXYWH(X/2-w/2,H*.42-w/2,w,w),LIN,skia.Paint())
        for cc,dx,al in(('#fff3d6',9,.7),('#2e1c08',-6,.6),('#6a4a24',0,.97)):pie(c,X/2+dx,H*.42+dx,700,8,False,cc,al)
        texto(c,'21,000 BC',X/2,H*.80,'A',110,'#ffffff',1,borde='#06111d');c.restore()
        if g>0:
            c.save();c.clipRect(skia.Rect.MakeLTRB(X,0,W,H));cx=(X+W)/2;c.drawImageRect(m_,skia.Rect.MakeXYWH(cx-w/2,H*.42-w/2,w,w),LIN,skia.Paint());bota(c,cx,H*.42,690,10,cl(g*2-1));texto(c,'1969',cx,H*.80,'A',110,'#ffffff',cl(g*2-1),borde='#06111d');c.restore();c.drawRect(skia.Rect.MakeXYWH(X-5,0,10,H),pt('#ffffff'))
        c.restore()
    ev('L',T_()+dt,d,f);sfx('paso',T_()+dt+3.,1.);sfx('impacto',T_()+dt+3.,.6);sfx('paso',T_()+dt+.4,1.)
doble(11.6,0);sin_hud(11.6);P('More than twenty thousand years later, *somebody from this same land* left another one.',5.4);P('*Here.*',1.8);P('A whole country fits *between those two steps.*',4.4)
corte(-97,38.4,60,22);anio(2026.99,1.2);cam(-97,38.4,54,24,0,4.);P('*Which year changed America the most?*',4.,.0);sin_hud(.01)
