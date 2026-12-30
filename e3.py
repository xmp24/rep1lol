from mot3 import *
from shapely.geometry import MultiPoint,Point
from shapely.ops import voronoi_diagram
E={};KA=[]
def esc(k):
    def d(f):E[k]=f;return f
    return d
# ================= I Austria-Hungría: se rompe como un cristal
KA+=[[s('i1',.1),17.5,47.6,30,0,0],[s('i2'),17.8,47.7,26,6,0],[s('i3'),17.8,47.7,25,6,0],[s('i4'),17.50,48.35,24.50,6,0],[s('i6'),18.00,48.15,25.50,4,0],[s('i7',.2),16.00,46.35,19.00,6,0],[s('i8',.2),14.80,46.65,15.00,6,0],[e('i8',.6),14.60,46.75,14.50,6,0]]
AHX='AT HU CZ SK SI HR BA RO RS UA PL IT ME'.split()
S(s('i1',-.5),'whoosh_heavy',-15);S(W_('i1',3),'pop_in',-15);S(W_('i1',5),'pop_in',-15);[S(W_('i2',3)+i*.11,'pop_in',-20) for i in range(10)];XI=e('i3',-.75)
for i in range(4):S(W_('i3',2)+i*.8,'cristal',-20+i*2)
S(XI,'rotura',-7);S(s('i4'),'pop_in',-15);S(s('i5'),'pop_in',-15);[S(W_('i6',0)+i*.17,'pop_in',-18) for i in range(13)];S(s('i7',.3),'slowmo_whoosh',-20);S(s('i8',.8),'mud_squelch',-16)
_SH=None
def trozos():
    global _SH
    if _SH is None:
        g=G['AH'].g.buffer(0);R=np.random.default_rng(11);b=g.bounds;P=[]
        while len(P)<46:
            q=Point(R.uniform(b[0],b[2]),R.uniform(b[1],b[3]))
            if g.contains(q):P.append(q)
        _SH=[]
        for z in voronoi_diagram(MultiPoint(P)).geoms:
            k=z.intersection(g)
            if k.area>.02:q=Geo(k,'x');_SH.append((q,k.centroid.x,k.centroid.y,R.random(3),z))
    return _SH
@esc('i')
def i_(c,v,t):
    fronteras(c,v,.28);cap=((16.37,48.2,'VIENNA'),(19.05,47.5,'BUDAPEST'))
    if t<XI:
        n=F(t,W_('i3',2),XI-W_('i3',2));q=temb(t,XI-.25,.3,6);c.save();c.translate(*q);pieza(c,v,'AH','AH',alt=14)
        if n>0:
            x0,y0=17.6,47.4;pp=senda_px('AH',v);c.save();c.translate(0,-14);c.clipPath(pp,skia.ClipOp.kIntersect,True)
            for g,x,y,r,z in trozos():
                d=math.hypot(x-x0,(y-y0)*1.5)/9.5
                if d<n*1.15:
                    f=cl((n*1.15-d)*4);L=v.xyn(list(z.exterior.coords));m=max(2,int(len(L)*f));w=skia.Path();w.moveTo(*map(float,L[0]));[w.lineTo(*map(float,a)) for a in L[1:m]];c.drawPath(w,pt('#07131f',.8,w=7));c.drawPath(w,pt('#eaf7ff',.95,w=2.6))
            c.restore()
        C(c,v,'AH',84,t,'feliz' if t<s('i3') else 'guau',mira=(.2,-.3),pos=(18.4,46.7));c.restore()
        a_=1-F(t,s('i3'),.3)
        for i,(lo,la,nm) in enumerate(cap):chincheta(c,v,lo,la,nm,F(t,W_('i1',3)+i*.7,.35)*a_,dy=-96,tam=42)
        if t<s('i2',.2):ico(c,'crown',v.xy(18.4,47.3)[0],v.xy(18.4,47.3)[1]-330,150,F(t,W_('i1',7),.35),AM,rot=4*math.sin(t*2))
        if s('i2')<=t<s('i3',.2):
            for i in range(10):
                g=F(t,W_('i2',3)+i*.11,.3)*(1-F(t,s('i3'),.2))
                if g>0:
                    c.save();c.translate(W/2,1240);c.rotate((i-4.5)*6.2);R=skia.Rect.MakeXYWH(-95,-430*eo(g),190,110);RR=skia.RRect.MakeRectXY(R,10,10);c.drawRRect(RR,pt(['#c9e4d2','#e9d7b0','#cfd9ef'][i%3]));c.drawRRect(RR,pt('#25323f',w=5));texto(c,str(i+1),0,-430*eo(g)+76,'A',66,'#25323f',sombra=False);c.restore()
            caja(c,'10 LANGUAGES',W/2,1000,50,F(t,W_('i2',7),.3)*(1-F(t,s('i3'),.2)),ic='banknote')
    else:
        d=t-XI;hueco(c,v,'AH',.7*(1-F(t,XI+1,1)))
        for i,k in enumerate(AHX):
            g=F(t,XI+.35+.03*i,.5);x,y=v.xy(*G['ah'+k].c);X,Y_=v.xy(18.4,47.3);l=max(1,math.hypot(x-X,y-Y_));u=26*(l/420)**.6;b=0
            if t>=s('i6',-.05):b=10*math.sin(3.14*F(t,W_('i6',0)+i*.17,.35))
            sep=u*(1-.55*F(t,s('i7'),1));pieza(c,v,'ah'+k,k,a=g,dx=(x-X)/l*sep,dy=(y-Y_)/l*sep-b*2,alt=10+b,caja=cont(G[k]) if k in G else GG.G[k]['b'])
        if d<1.6: # cristales volando
            for g,x,y,r,z in trozos():
                f=d/1.6;X,Y_=v.xy(x,y);CX,CY=v.xy(17.6,47.4);dx=(X-CX)*(1.3+r[0]*1.8)*eo(f);dy=(Y_-CY)*(1.1+r[1])*eo(f)+900*f*f-160*f;g.c=(x,y);pieza(c,v,g,'AH',dx=dx,dy=dy,rot=(r[2]-.5)*320*f,alt=8,e=1+.5*f,a=1-F(f,.6,.4),caja=cont(G['AH']),bw=2)
            destello(c,W,H,d,.22,a=.55)
        if t<s('i7',.6):
            m=t>=s('i4',-.1)
            if m:C(c,v,'ahAT',40,t,'feliz' if t<s('i5') else 'normal',quien='at',mira=(.7,.2) if t>=s('i5') else(0,-.4));C(c,v,'ahHU',42,t,'picaro' if t>=s('i5') else 'normal',quien='hu',mira=(-.7,-.2))
            x,y=v.xy(*G['ahAT'].c);f=F(t,W_('i4',3),.35)*(1-F(t,s('i6'),.3));ico(c,'violin' if False else 'musical-notes',x-60,y-150,150,f,AM,rot=8*math.sin(t*5));x,y=v.xy(*G['ahHU'].c);ico(c,'chili-pepper',x+40,y-150,170,F(t,W_('i5',3),.35)*(1-F(t,s('i6'),.3)),'#ff5a2e',rot=10*math.sin(t*5))
            if t>=s('i6'):
                n=min(13,1+int((t-W_('i6',0))/.17));tit(c,f'{n}',1660,860,250,F(t,s('i6'),.3)*(1-F(t,s('i7'),.4)),AM);tit(c,'COUNTRIES TODAY',1600,1010,72,F(t,s('i6',.4),.3)*(1-F(t,s('i7'),.4)))
        else:
            C(c,v,'ahAT',46,t,'triste',quien='at',mira=(-.3,.9))
        # la marina
        f=env(t,s('i7',.2),DUR,.5,0)
        if f:
            fantasma(c,v,'AH','AH',t,a=min(1,F(t,s('i7'),.6))*(1-F(t,s('i8',.1),.6)),dy=400,dx=-800,esc=.36,ex='triste',r=74)
            x,y=v.xy(14.9,44.5);seco=F(t,s('i8',.6),.9);ico(c,'iron-hulled-warship',x-170+60*F(t,s('i7'),5),y+8*math.sin(t*2)*(1-seco),210,F(t,W_('i7',3),.4)*(1-F(t,s('i8',.4),.4)),BL,rot=3*math.sin(t*1.7))
            if t>=s('i8',.4):
                X,Y_=v.xy(14.2,47.1);g=eo(F(t,s('i8',.4),.6));ico(c,'iron-hulled-warship',X+190,lerp(-200,Y_+40,ei(F(t,s('i8',.4),.45))),170,1,BL,rot=-14*F(t,s('i8',.85),.2));polvo(c,X+190,Y_+100,t-s('i8',.85),130,2)
                caja(c,'LANDLOCKED',X+190,Y_+190,44,F(t,s('i8',1.2),.35),RO,borde=RO)
    lapida(c,'AUSTRIA-HUNGARY','1867 – 1918',t-s('i1',.9),8)
    if t<s('i7'):año(c,1914 if t<s('i3') else 1918 if t<s('i6') else 'TODAY',a=F(t,s('i1',.6),.3))
    if t<s('i4'):caja(c,'approximate borders',1700,1040,26,F(t,s('i1',1),.3),borde='#8fd3f5')
# ================= J Pakistán y sus dos alas (sin bromas)
KA+=[[s('j1',.1),79.5,26,56,0,0],[s('j2'),79.3,26,50,0,0],[s('j3'),79.3,26,46,4,0],[s('j4'),79.3,26,46,4,0],[s('j5',.1),84,25,34,6,0],[s('j6'),82,25.4,42,4,0],[e('j6'),86,24.8,31,4,0],[s('j7',.2),90,23.9,15.5,6,0],[e('j7',1.2),90.1,23.9,13.5,6,0]]
S(s('j1',-.5),'whoosh_heavy',-19);S(s('j2',.4),'pop_in',-18);S(W_('j2',10),'slowmo_whoosh',-20);S(s('j6'),'sub_drop',-15);S(s('j7',-.3),'riser',-24)
@esc('j')
def j_(c,v,t):
    fronteras(c,v,.26);am=F(t,s('j7',-.5),1.4)
    pieza(c,v,'IN','IN',alt=2,gris=.45,halo=0)
    pieza(c,v,'PK','PK',alt=12)
    ap=F(t,W_('j6',8),1.4)
    if am<1:pieza(c,v,'BD','PK',alt=12*(1-ap),a=max(0,1-ap*.85)*(1-am),gris=ap,caja=cont(G['PK']) if False else None)
    if am>0:
        pieza(c,v,'BD','BD',alt=16,onda=rad(7)*eo(am) if am<1 else None,ori=(90.3,23.7))
    C(c,v,'IN',62,t,'guau' if s('j3')<=t<s('j4') else 'serio',mira=(math.sin(t*2)*.9,0) if s('j3')<=t<s('j4') else(.3,0))
    C(c,v,'PK',40,t,'serio',mira=(.8,0));C(c,v,'BD',30 if t<s('j7',-.4) else 50,t,'serio' if t<s('j4') else 'triste' if t<s('j7',-.3) else 'feliz',mira=(-.8,0) if t<s('j7') else(0,-.2),a=1-.8*ap*(1-am))
    f=env(t,s('j2',.6),s('j5'),.4,.4)
    if f:
        x,y=v.xy(69,24.2);caja(c,'WEST PAKISTAN',x-10,y+30,38,F(t,s('j2',.6),.35)*f,borde='#2fd27a');x,y=v.xy(90.6,20.2);caja(c,'EAST PAKISTAN',x+40,y+20,38,F(t,s('j2',1.1),.35)*f,borde='#2fd27a')
    f=F(t,W_('j2',9),1.0)*(1-F(t,s('j4'),.4))
    if f>0:
        A,B=v.xy(73.6,30.9),v.xy(88.7,25.1);frontera(c,v,ruta([(73.6,30.9),(88.7,25.1)]),F(t,W_('j2',9),1.0),'#ffffff',9,.3,1-F(t,s('j4'),.4),2.2);caja(c,f'{int(1600*eo(F(t,W_("j2",9),1.0))):,} km',(A[0]+B[0])/2,(A[1]+B[1])/2-70,58,f)
    f=env(t,s('j4',.1),s('j5',.1),.4,.4)
    if f:
        x,y=v.xy(90.3,28.2);
        for i in range(8):ico(c,'person',x-100+(i%4)*70,y-140+(i//4)*96,84,F(t,W_('j4',2)+i*.07,.3)*f,FA)
        x,y=v.xy(66,33.5)
        for i in range(4):ico(c,'person',x-90+i*66,y-80,80,F(t,W_('j4',2)+i*.07,.3)*f,FA)
        ico(c,'capitol' if False else 'congress',x+20,y+40,150,F(t,W_('j4',11),.35)*f,AM)
    f=env(t,s('j5',.2),s('j6'),.4,.4)
    if f:
        x,y=v.xy(*G['BD'].c);ico(c,'discussion' if False else 'talk',x+10,y-240,150,f,BL);c.drawLine(x-70,y-170,x+90,y-310,pt('#07131f',f,w=22));c.drawLine(x-70,y-170,x+90,y-310,pt(RO,f,w=12))
    gris_(c,.88*F(t,s('j6'),1.4)*(1-am))
    oscuro(c,W,H,.42*F(t,s('j6'),1.6)*(1-am))
    if am>0:
        x,y=v.xy(96,24);p=skia.Paint();p.setShader(skia.GradientShader.MakeRadial(skia.Point(x,y),1500,[col('#ffd58a',.42*am),col('#ff9a4a',.14*am),col('#ff9a4a',0)],[0,.45,1]));p.setBlendMode(BM.kPlus);c.drawRect(skia.Rect.MakeWH(W,H),p)
        tit(c,'BANGLADESH',W/2,930,170,F(t,W_('j7',3),.5))
    lapida(c,'PAKISTAN’S EAST WING','1947 – 1971',t-s('j2',.2),9)
    if t<s('j7'):año(c,1947 if t<s('j4') else 1947+int(24*F(t,s('j4'),6)) if t<s('j6') else 1971,a=F(t,s('j2',.3),.3))
    else:año(c,1971)
# ================= K Yugoslavia
KA+=[[s('k1',.1),17.90,45.35,21.00,0,0],[s('k2'),17.70,45.05,17.00,6,0],[s('k3'),17.70,44.6,16.50,6,0],[s('k4'),19.2,44.6,16.00,4,0],[s('k5'),20.3,44.0,12.20,6,0],[s('k6'),20.3,43.9,11.50,6,0],[s('k7',.2),20.2,43.3,8.60,6,0],[s('k8',.2),17.8,43.7,17.50,2,0],[e('k8',.5),17.8,43.6,17.00,2,0]]
S(s('k1',-.5),'whoosh_heavy',-15);S(W_('k1',4),'pop_in',-15);S(W_('k2',1),'pop_in',-15);S(W_('k2',3),'pop_in',-15);S(W_('k2',5),'pop_in',-15);S(s('k3'),'sub_drop',-16);S(W_('k4',8),'pop_in',-15);S(s('k5'),'pop_in',-17);S(W_('k6',4),'whoosh_fast',-16);S(W_('k6',5),'pop_in',-15);[S(W_('k8',4)+i*.14,'pop_in',-16) for i in range(6)]
SAL={'SI':0,'HR':.35,'MK':1.0,'BA':1.7}
@esc('k')
def k_(c,v,t):
    fronteras(c,v,.26);x0=s('k3',.5);x6=W_('k6',4);sp=eio(F(t,x6,.8));dos=t>=s('k4')
    if t<x0:pieza(c,v,'YU','YU',alt=14,a=1);C(c,v,'YU',70,t,'normal' if t<s('k2') else 'feliz' if t<s('k3') else 'serio')
    else:
        for k,d in SAL.items():
            # el color viejo se apaga y nace el nuevo
            f=F(t,x0+d,.9);g=F(t,x0+d+.6,.9)
            if g<1:pieza(c,v,k,'YU',alt=12,gris=f,a=1-g,caja=cont(G['YU']))
            if g>0:pieza(c,v,k,k,alt=12*g,a=g)
        cam_=F(t,W_('k4',8),.8)
        if t<x6:
            if cam_<1:pieza(c,v,'SM','YU',alt=14,a=1,caja=cont(G['YU']))
            if cam_>0:pieza(c,v,'SM','FY',alt=14,a=cam_)
        else:
            pieza(c,v,'RS','RS',alt=14,dx=30*sp*0);pieza(c,v,'ME','ME',alt=14+10*math.sin(sp*3.14),dx=-16*sp,dy=12*sp)
            pieza(c,v,'XK','XK' if False else None,color='#7d93b8',al=.62,alt=14,borde='#dfe7f2',bw=1.6)
            if t<s('k7'):pass
            L=G['XK'].g;L=max(L.geoms,key=lambda q:q.area) if hasattr(L,'geoms') else L;q=v.xyn(list(L.exterior.coords));q[:,1]-=14
            if t>=s('k7',.2):linea(c,q,F(t,s('k7',.2),1.2),AM,7,.4,1,2.0)
        for k,d in SAL.items():C(c,v,k,24 if k!='BA' else 30,t,'serio' if t<s('k4') else 'normal',a=F(t,x0+d+.9,.5)*(1-F(t,s('k7'),.4)*0))
        if t<s('k5'):C(c,v,'SM',44,t,'serio')
        else:
            C(c,v,'RS',42,t,'normal',mira=(-.6,.5));C(c,v,'ME',22,t,'normal',dx=-16*sp,dy=12*sp,mira=(.7,-.6))
    f=env(t,W_('k1',4),s('k2'),.2,.3);tit(c,'×2',1560,840,280,f,AM)
    if s('k2')<=t<s('k3',.3):
        a_=1-F(t,s('k3'),.3);X=330
        for i,k in enumerate(('SI','HR','BA','RS','ME','MK')):x,y=v.xy(*G[k].c);tit(c,str(i+1),x+(-40 if k=='RS' else 0),y+(110 if k=='RS' else 20 if k=='BA' else 0)-10,64,F(t,W_('k2',1)+i*.08,.25)*(1-F(t,W_('k2',3),.3)),AM)
        g=F(t,W_('k2',3),.35)*a_;caja(c,'ABC   АБВ',X,600,72,g);ico(c,'soccer-ball',X,830,190,F(t,W_('k2',5),.4)*a_,BL,rot=t*60)
    # rótulo que se parte
    f=env(t,W_('k4',6),s('k5'),.3,.2);tit(c,'YUGOSLAVIA',1560,560,130,f)
    if t>=s('k5'):
        a_=1-F(t,s('k7'),.4);g=F(t,W_('k5',3),.35);k=sp;y=560
        if a_>0:
            tit(c,'SERBIA',1590,y-130-50*k,120,g*1,BL,a=a_);tit(c,'MONTENEGRO',1590,y+130+50*k,120,F(t,W_('k5',5),.35),BL,a=a_)
            h=F(t,x6,.7);tit(c,'AND',1590,y+700*h*h,90,F(t,W_('k5',4),.3),AM,rot=70*h,a=a_*(1-F(h,.8,.2)))
    if t>=s('k7'):
        f=env(t,s('k7',.3),s('k8'),.35,.35);x,y=v.xy(*G['XK'].c);caja(c,'KOSOVO',x,y-14,40,f,borde=AM);tx=('declared independence in 2008','recognized by many countries','not recognized by Serbia and many others')[0 if t<W_('k7',5) else 1 if t<W_('k7',9) else 2];caja(c,tx,W/2,1000,42,f,borde=AM)
    if t>=s('k8'):
        fantasma(c,v,'YU','YU',t,a=F(t,s('k8'),.7)*.8,dy=-150,dx=330,esc=.6,ex='triste',r=80)
        for i,k in enumerate(('SI','HR','BA','RS','ME','MK')):
            g=F(t,W_('k8',4)+i*.14,.35);
            if g>0:
                z=eb(g);c.save();c.translate(360+i*240,900+6*math.sin(t*2+i));c.rotate((i-2.5)*2.5);c.scale(z,z);R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-88,-120,176,240),16,16);c.save();c.translate(5,10);c.drawRRect(R,pt('#000000',.5,blur=9));c.restore();c.drawRRect(R,pt(['#7a1f2b','#1f3b7a','#24406e'][i%3]));c.drawRRect(R,pt('#e7c66a',w=4));ban(c,k,0,-24,120);texto(c,'PASSPORT',0,86,'M9',24,'#e7c66a',sombra=False);c.restore()
    gris_(c,.6*env(t,s('k3',.2),s('k4',.3),1.,.8));
    lapida(c,'YUGOSLAVIA','1918 – 1992  /  2003',t-s('k1',.9),10)
    if t<s('k8'):año(c,1991 if t<x0+1.4 else 1992 if t<W_('k4',8) else 2003 if t<x6 else 2006 if t<s('k7',.2) else 2008,a=F(t,s('k2'),.3))
