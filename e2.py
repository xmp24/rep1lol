from mot3 import *
E={};KA=[]
def esc(k):
    def d(f):E[k]=f;return f
    return d
# ================= E Malasia-Singapur
KA+=[[s('e1',.1),108,3.6,29,0,0],[s('e2'),107,3.4,26,8,0],[s('e3'),106.00,4.10,22.00,8,0],[s('e5'),105.50,3.80,20.00,8,0],[s('e6'),105.40,3.30,17.00,8,0],[s('e6',.1),104.4,3.0,16.50,8,0],[s('e7'),103.9,2.9,14.50,10,0],[e('e7',.4),103.80,2.9,13.50,12,0],[e('e8',.4),103.60,3.0,15.00,8,0]]
S(s('e1',-.5),'whoosh_heavy',-14);S(W_('e1',9),'boing',-17);S(W_('e2',3),'pop_in',-15);S(s('e3'),'scoreboard_beep',-20);S(s('e5'),'scoreboard_beep',-15);S(e('e5',.15),'volley_spike',-9);S(e('e5',.6),'mud_squelch',-15);S(s('e7',2.2),'riser',-22);[S(W_('e7',7)+i*.13,'pop_in',-16) for i in range(6)];S(e('e7'),'trophy_shine',-17)
@esc('e')
def e_(c,v,t):
    fronteras(c,v,.3);x0=e('e5',.2);k=F(t,x0,.75);pieza(c,v,'MY','MY',alt=10)
    X,Y_=v.xy(103.82,1.35);dentro=t<x0;f=F(t,W_('e2',2),.45)
    C(c,v,'MY',44,t,'normal' if t<s('e3') else 'serio' if t<s('e5') else 'guau' if t>=e('e7',-1) else 'picaro' if t<s('e8') else 'triste',mira=(.4,.8))
    px=X+(0 if dentro else lerp(0,400,eo(k)));py=Y_+(8 if dentro else lerp(8,60,k)-math.sin(k*3.14)*200);z=lerp(3.2,8.5,eo(F(t,x0,1.0)));rt=0 if dentro else 360*eo(k)
    if t>=W_('e1',7):
        g=F(t,W_('e1',7),.35)
        if dentro:c.drawCircle(X,Y_+8,88*eb(g)+4*math.sin(t*6),pt(AM,1,w=7));c.drawCircle(X,Y_+8,88*eb(g),pt(AM,.18))
        # ficha de Singapur ampliada
        c.save();c.translate(px,py);c.rotate(rt);r=lerp(66,185,eo(F(t,x0,1.0)))*eb(g);c.restore()
        q=G['SG'];pw=skia.Path(q.p(9999));b=q.box;s_=2*r/(b[2]-b[0]);m=skia.Matrix();m.setScale(s_,s_);m.preTranslate(-(b[0]+b[2])/2,-(b[1]+b[3])/2);pw.transform(m)
        c.save();c.translate(px,py);c.rotate(rt);c.save();c.translate(6,14);c.drawPath(pw,pt('#000000',.45,blur=10));c.restore()
        for i in range(12,0,-3):c.save();c.translate(0,i);c.drawPath(pw,pt('#14202c'));c.restore()
        c.save();c.clipPath(pw,skia.ClipOp.kIntersect,True);im=fl('SG');bb=pw.getBounds();w=bb.width()*1.02;h=w*im.height()/im.width();h2=max(h,bb.height()*1.02);w2=h2*im.width()/im.height();c.drawImageRect(im,skia.Rect.MakeXYWH(-w2/2,-h2/2,w2,h2),LIN,skia.Paint(AntiAlias=True));c.restore();c.drawPath(pw,pt(BL,w=5));c.restore()
        cara(c,px,py-r*.02,r*.36,t,'feliz' if t<s('e5') else 'guau' if t<s('e7') else 'picaro',hab('sg',t),(-.6,-.5))
        if not dentro:polvo(c,px,py+60,t-x0-.7,110,4,FA)
        if t>=s('e7'):
            for i,n in enumerate(('modern-city','bank','cargo-ship','commercial-airplane','money-stack','modern-city')):
                g2=F(t,W_('e7',7)+i*.16,.35);a_=(-150+i*24)*math.pi/180*1.0;ico(c,n,px+math.cos(a_)*400,py+math.sin(a_)*330,150,g2,AM if i%2==0 else FA,rot=5*math.sin(t*2+i))
    if t<s('e2'):
        for i,(n,xx) in enumerate((('flying-flag',560),('raised-fist' if False else 'flying-flag',860),('flying-flag',1160))):ico(c,n,xx,900,120,F(t,W_('e1',2)+i*.15,.35)*(1-F(t,W_('e1',7),.3)),[AM,FA,VE][i],rot=8*math.sin(t*4+i))
        f=F(t,W_('e1',8),.3);tit(c,'THROWN OUT',W/2,900,170,f*(1-F(t,s('e2',-.2),.2)),RO,borde='#ffffff',rot=-3)
    f=env(t,s('e3',.2),x0+.1,.35,.2)
    if f:
        c.save();c.translate(1380,330);c.scale(eb(f),eb(f));R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-330,-170,660,340),26,26);c.drawRRect(R,pt('#152a5c',.95));c.drawRRect(R,pt(AM,1,w=7));n=int(126*eo(F(t,s('e5',.1),.9)));texto(c,'GO',-170,-85,'M9',52,'#8fd3f5',sombra=False);texto(c,'STAY',170,-85,'M9',52,'#8fd3f5',sombra=False);texto(c,str(n) if t>=s('e5') else '?',-170,110,'A',190,RO,sombra=False);texto(c,'0' if t>=s('e5',1.1) else '?',170,110,'A',190,VE,sombra=False);c.restore()
    lapida(c,'SINGAPORE IN MALAYSIA','1963 – 1965',t-s('e2',.1),4)
    if t>=s('e2'):año(c,1963 if t<W_('e2',5) else 1965 if t<W_('e7',6) else 'TODAY',a=F(t,s('e2',.3),.3))
# ================= F Gran Colombia
KA+=[[s('f1',.1),-71,3.5,46,0,0],[s('f3'),-71,3.4,40,8,0],[s('f4'),-71,4.0,38,8,0],[s('f5'),-70.5,4.6,34,8,0],[s('f8'),-73,4.6,33,8,0],[s('f10'),-76.5,6.0,31,8,0],[e('f10',.8),-76,5.8,31,6,0],[s('f11',.2),-71,2.6,44,0,0],[e('f11',.4),-71,2.4,43,0,0]]
S(s('f1',-.5),'whoosh_heavy',-14);S(s('f2'),'impact_big',-13);S(s('f3',.2),'record_scratch',-19);S(s('f4',1.8),'whoosh_fast',-19);S(s('f5',.9),'island_crack',-11);S(s('f6',.4),'island_crack',-11);S(s('f7'),'pop_in',-14);S(s('f7',.6),'pop_in',-14);S(s('f10',.45),'island_crack',-10);S(s('f10',.5),'boing',-17);[S(s('f11',.6)+i*.25,'pop_in',-15) for i in range(3)]
def der(t,t0,dx,dy,rot,d=1.6):
    k=eo(F(t,t0,d))*.86+.14*F(t,t0,9) if t>=t0 else 0;return dict(dx=dx*k,dy=dy*k+(3*math.sin(t*2) if k else 0),rot=rot*k,alt=12+14*k)
@esc('f')
def f_(c,v,t):
    fronteras(c,v,.26);tv,te_,tp=s('f5',.9),s('f6',.4),s('f10',.45);u=t<tv
    if u:
        z=1+(.03*math.sin(t*3) if t<s('f3') else 0)+.04*env(t,s('f2'),e('f2'),.2,.3);pieza(c,v,'GC','GC',alt=14,e=z);cara(c,*v.xy(-71+1.8*F(t,s('f4'),.6),5.0-1.6*F(t,s('f4'),.6)),92,t,'feliz' if t<s('f3') else 'serio',hab('gc',t),(0,-.4) if t<s('f3') else(.6,-.4))
    else:
        for k in('VE','EC','PA'):
            if t>={'VE':tv,'EC':te_,'PA':tp}[k]:hueco(c,v,k,.75)
        D_={'CO':dict(alt=12),'VE':der(t,tv,80,-34,5),'EC':der(t,te_,-64,46,-7),'PA':der(t,tp,-74,-40,-9)}
        for k in('CO','PA','EC','VE'):
            ido=t>={'CO':1e9,'VE':tv+.5,'EC':te_+.5,'PA':tp+.5}[k];ff=k if ido or t>=s('f11') else 'GC'
            pieza(c,v,k,ff,caja=None if ff==k else cont(G['GC']),**D_[k])
        C(c,v,'CO',56,t,'guau' if t<s('f7') else 'triste' if t<s('f9') or t>=tp and t<s('f11') else 'feliz',dy=-10,mira=(.4,-.6) if t<s('f9') else(-.6,-.8),pos=(-72.2,3.3) if t<s('f8') else None)
        C(c,v,'VE',44,t,'serio' if t<s('f7') else 'feliz',dx=D_['VE']['dx'],dy=D_['VE']['dy']-20,mira=(-.8,.2))
        if t>=te_-.6:C(c,v,'EC',30,t,'feliz',dx=D_['EC']['dx'],dy=D_['EC']['dy']-14,mira=(.7,-.6))
        if t>=s('f8',-.3):C(c,v,'PA',26,t,'picaro',dx=D_['PA']['dx'],dy=D_['PA']['dy']-14,mira=(.8,.5))
    bo,ca,qu=(-74.07,4.71),(-66.9,10.4),(-78.5,-.2)
    a_=env(t,s('f4'),s('f8'),.3,.4)
    if a_:
        chincheta(c,v,*bo,'BOGOTÁ',F(t,W_('f4',5),.35),dy=-84,tam=44,a=a_);chincheta(c,v,*ca,'CARACAS',F(t,W_('f4',9),.35),dy=-84,tam=44,a=a_)
        L=ruta([ca,(-69,8.2),(-71.4,7.2),bo]);f=F(t,W_('f4',9),2.6);frontera(c,v,L,1,'#ffffff',4,.2,.5*a_,2.4)
        p=en_ruta(v.xyn(L),f);ico(c,'envelope',p[0],p[1]-26+6*math.sin(t*9),92,F(t,W_('f4',9),.3)*(1-F(t,s('f5',.2),.3)),AM,rot=6*math.sin(t*7))
        if t<s('f5'):caja(c,f'day {int(1+34*f)}',p[0]+190,p[1]-26,42,F(t,W_('f4',10),.3),ic='sands-of-time')
    if s('f7',-.2)<=t<s('f8'):
        x,y=v.xy(*G['CO'].c)
        for i in range(2):g=eo(F(t,s('f7',-.1)+i*.6,.35));ico(c,'envelope',lerp(x+(500 if i==0 else -420),x-90+i*180,g),lerp(y-300,y+170,g),130,1 if g>0 else 0,[AM,FA][i],rot=(-10,9)[i])
    if t<s('f4'):
        n=1822 if t<s('f3') else 1822+int(9*F(t,W_('f3',2),.9));tit(c,'12 YEARS',W/2,950,150,F(t,W_('f3',2),.35),AM)
    else:n=1831 if t<W_('f10',1) else 1903
    if t>=tp and t<s('f11'):sello(c,'1903',*(lambda p:(p[0]-60,p[1]+210))(v.xy(*G['PA'].c)),110,t-tp-.2)
    if t>=s('f11'):
        for i,k in enumerate(('CO','VE','EC')):g=F(t,s('f11',.6)+i*.25,.45);ban(c,k,1290+i*225,880,205,g,rot=3*math.sin(t*2.4+i))
        g=env(t,W_('f11',6),DUR,.4,0);ban(c,'GC',1515,650,300,g,.9,rot=2*math.sin(t*2));ico(c,'ghost',1515,480,90,g,FA)
    lapida(c,'GRAN COLOMBIA','1819 – 1831',t-s('f1',.6),5);
    if t<s('f11'):año(c,1822 if t<s('f3') else n,a=F(t,s('f1',.5),.3))
    if t<s('f4'):caja(c,'approximate borders',1700,1040,26,F(t,s('f1',1),.3),borde='#8fd3f5')
# ================= G Centroamérica
KA+=[[s('g1',.1),-87.30,13.70,25.00,0,0],[s('g2'),-87.50,13.40,21.00,8,0],[s('g7'),-87.60,13.3,19.0,8,0],[e('g8'),-88.6,13.6,16.00,10,0],[s('g9',.3),-88.4,13.1,22.00,0,0],[e('g9',.6),-88.4,13.0,21.50,0,0]]
S(s('g1',-.5),'whoosh_heavy',-15);S(s('g2'),'trophy_shine',-18);[S(s(k,.05),'whoosh_fast',-14) for k in('g3','g4','g5','g6')];[S(s(k,.3),'pop_in',-15) for k in('g3','g4','g5','g6')];S(s('g7'),'crowd_ooh',-26);[S(s('g9',.4)+i*.22,'pop_in',-15) for i in range(5)]
SA=dict(NI=('g3',64,34,6),HN=('g4',30,-74,-5),CR=('g5',78,58,9),GT=('g6',-84,-30,-7))
@esc('g')
def g_(c,v,t):
    fronteras(c,v,.26);jun=eio(F(t,s('g9',0),.8))
    if t<s('g3'):pieza(c,v,'CA','CA',alt=14,e=1+.02*math.sin(t*4));cara(c,*v.xy(-86.4,13.9),74,t,'feliz',hab('ca',t),(0,-.3))
    else:
        for k in('CR','NI','HN','GT','SV'):
            if k in SA:
                i,dx,dy,r=SA[k];q=res(F(t,s(i,.05),.8))*(1-jun);ido=t>=s(i,.05);hueco(c,v,k,.7*min(1,q));pieza(c,v,k,k if ido else 'CA',caja=None if ido else cont(G['CA']),dx=dx*q,dy=dy*q,rot=r*q,alt=12+18*q);C(c,v,k,27 if k!='CR' else 22,t,'feliz' if ido else 'serio',dx=dx*q,dy=dy*q-8)
                if ido and t<s('g8'):x,y=v.xy(*G[k].c);caja(c,'LEFT',x+dx*q,y+dy*q+92,30,F(t,s(i,.4),.3),RO,borde=RO)
            else:pieza(c,v,'SV','CA' if t<s('g9') else 'SV',caja=None,alt=20,e=1+.10*F(t,s('g7'),.4)*(1-jun));C(c,v,'SV',19 if t<s('g7') else 24,t,'normal' if t<s('g7') else 'triste' if t<s('g9') else 'feliz',mira=(math.sin(t*3.2),-.3) if s('g7')<=t<s('g9') else(0,0),dy=-4)
    if t<s('g3'):
        for i,k in enumerate(('GT','SV','HN','NI','CR')):x,y=v.xy(*G[k].c);tit(c,str(i+1),x+(0 if k!='HN' else 215),y+(66 if k not in('SV','HN') else 90 if k=='SV' else -10),84,F(t,W_('g1',7)+i*.12,.3)*(1-F(t,s('g2'),.3)),AM)
    if s('g8')<=t<s('g9'):x,y=v.xy(*G['SV'].c);circulo_mano(c,x,y,190,130,F(t,W_('g8',3),.6),AM,10)
    if t>=s('g9'):
        for i,k in enumerate(('GT','HN','SV','NI','CR')):
            g=F(t,s('g9',.4)+i*.22,.4);ban(c,k,170+i*215,930+10*math.sin(t*2.6+i),190,g,rot=3*math.sin(t*2+i))
        g=F(t,W_('g9',3),.5);ban(c,'CA',470,650,300,g,.92,rot=2*math.sin(t*2));ico(c,'ghost',240,640,96,g,FA)
    lapida(c,'CENTRAL AMERICA','1823 – 1841',t-s('g1',.8),6)
    if t<s('g9'):año(c,1823 if t<s('g3') else 1838 if t<s('g6') else 1839 if t<s('g8') else 1841,a=F(t,s('g1',.6),.3))
# ================= H Alemania Oriental
KA+=[[s('h1',.1),11.6,51.5,24,0,0],[s('h2'),12.0,51.6,21.5,6,0],[s('h3'),12.2,51.55,21,6,0],[s('h5'),12.2,51.5,20.5,6,0],[s('h7'),12.8,51.7,19.5,6,0],[s('h8'),11.8,52.0,13,6,0],[s('h8',.1),12.0,52.1,12.5,6,0],[W_('h8',5),13.38,52.5,2.6,0,0],[e('h8',.6),13.40,52.48,1.75,0,0]]
S(s('h1',-.5),'whoosh_heavy',-15);S(s('h2'),'pop_in',-15);S(W_('h2',6),'impact_punch',-15);S(W_('h2',8),'pop_in',-15);S(W_('h2',12),'pop_in',-15);S(s('h3'),'slowmo_whoosh',-19);S(s('h4'),'sub_drop',-14);S(s('h4',.4),'island_reassemble',-13);S(s('h5'),'crowd_applause',-24);S(s('h7',1),'pop_in',-15);S(s('h8'),'whoosh_heavy',-17)
_BP=None
def berlin(c,v,a,t):
    global _BP
    if _BP is None:
        from shapely.geometry import Point
        from shapely.prepared import prep
        R=np.random.default_rng(5);b=G['BE'].g.bounds;A_,B_=prep(G['BEW'].g),prep(G['BE'].g);L=[]
        while len(L)<2600:
            x,y=R.uniform(b[0],b[2]),R.uniform(b[1],b[3]);d=math.hypot((x-13.4)*.61,y-52.51)
            if R.random()<math.exp(-d*7) and B_.contains(Point(x,y)):L.append((x,y,A_.contains(Point(x,y)),R.random()))
        _BP=L
    q=v.xyn([(p[0],p[1]) for p in _BP]);z=max(.35,min(1,v.s/1050))
    for (x,y),(_,_,w,r) in zip(q,_BP):k='#d6f2ff' if w else '#ff9a2e';c.drawCircle(float(x),float(y),(9+8*r)*z,pt(k,.09*a,bm=BM.kPlus));c.drawCircle(float(x),float(y),(2.0+1.8*r)*z,pt(k,(.75+.25*math.sin(t*3+r*20))*a))
@esc('h')
def h_(c,v,t):
    x0=s('h4');nk=env(t,s('h3'),s('h4',.5),1.2,.8)*.58+F(t,s('h8'),1.2)*1.;une=eio(F(t,x0+.4,1.5))
    fronteras(c,v,.28*(1-F(t,W_('h8',3),.8)))
    fin=F(t,s('h8',.2),1.0);al=1-fin
    if al>0:
        pieza(c,v,'DW' if une<1 else 'DE','DW',alt=10*al,a=al,caja=cont(G['DE']))
        if une<1:pieza(c,v,'DD','DD',alt=12*al,a=al,e=1-.015*une)
        if 0<une<1:
            # la bandera del oeste inunda el este
            pieza(c,v,'DD','DW',alt=12*al,a=al,caja=cont(G['DE']),onda=rad(9.5)*une,ori=(9.9,51.4))
        # muro
        mu=F(t,W_('h2',6),.8)*(1-F(t,x0+.2,.5))
        if mu>0:
            for L in FR['DDDW']:
                q=v.xyn(L);d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];n=int(d[-1]/26)
                for i in range(n):
                    f=cl(mu*n*1.1-i)
                    if f<=0:continue
                    X=float(np.interp(i*26,d,q[:,0]));Y_=float(np.interp(i*26,d,q[:,1]));h=30*eb(f);c.drawRect(skia.Rect.MakeXYWH(X-15,Y_-h,30,h+5),pt('#8d9299'));c.drawRect(skia.Rect.MakeXYWH(X-15,Y_-h,30,h+5),pt('#23272d',w=3));c.drawRect(skia.Rect.MakeXYWH(X-15,Y_-h,30,8),pt('#c3c8cf'))
        dor=s('h3',1.2)<=t<x0+.5
        C(c,v,'DW',62,t,'dormido' if dor else 'feliz' if t>=x0 else 'normal',a=al,quien='de',mira=(.8,0))
        if une<1:C(c,v,'DD',46,t,'dormido' if dor else 'serio' if t<s('h3') else 'guau',a=al*(1-une),mira=(-.7,0))
        if dor:
            for i in range(6):
                f=(t*.4+i/6)%1;X,Y_=v.xy(*G[('DW','DD')[i%2]].c);texto(c,'Z',X+90+f*70+10*math.sin(f*7),Y_-70-f*170,'M9',34+f*40,BL,math.sin(f*3.14),borde='#0b0f14')
    if nk>0:noche(c,v,nk*.92,.75 if t<s('h8') else 1-F(t,s('h8',.7),1.0)*.93)
    if t>=s('h8'):
        oscuro(c,W,H,.90*F(t,s('h8',.7),.9),'#04081a')
        k=F(t,s('h8',1.0),1.0);berlin(c,v,k,t)
        if t>=W_('h8',8):tit(c,'WEST',560,880,92,F(t,W_('h8',8),.4),'#d6f2ff');tit(c,'EAST',1380,880,92,F(t,W_('h8',8)+.2,.4),'#ff9a2e');
        caja(c,'illustration of Berlin at night',W/2,1030,28,k,borde='#8fd3f5')
    for n,w_,X in(('brick-wall',6,560),('battle-tank',8,960),('chocolate-bar',12,1360)):ico(c,n,X+100,950,140,env(t,W_('h2',w_),s('h3',.2),.35,.3),[FA,'#a7e08a',AM][(X-560)//400],rot=5*math.sin(t*3+X))
    f=env(t,s('h3',.8),s('h5'),.35,.4)
    if f:
        g=F(t,x0-.1,.4);c.save();c.translate(1590,560);c.scale(eb(f),eb(f));R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-150,-150,300,300),24,24);c.drawRRect(R,pt('#f7f3ea'));c.drawRect(skia.Rect.MakeXYWH(-150,-150,300,74),pt('#d63a35'));texto(c,'OCT 1990',0,-96,'M9',46,BL,sombra=False)
        texto(c,'2' if g<.5 else '3',0,110,'A',180*(abs(1-2*g)*.9+.1),'#1a1a1a',sombra=False);c.drawRRect(R,pt('#23272d',w=6));c.restore()
        caja(c,'16 million people',1590,770,44,F(t,s('h3',.2),.4)*f,ic='person')
    if s('h4',1.9)<=t<s('h6',.8):
        for i in range(5):fuegos_art(c,[300,1300,560,1660,1050][i],[330,240,760,330,420][i],t-s('h4',1.9)-i*.75,190,[AM,'#ff6b8a',FA][i%3],i)
    if s('h6',-.4)<=t<s('h8',.6):
        a_=env(t,s('h6',-.4),s('h8',.6),.5,.6);fantasma(c,v,'DD','DD',t,a=a_,dy=-40,dx=560,esc=.8,ex='triste' if t<s('h7') else 'feliz',r=62)
        g=env(t,W_('h7',5),s('h8',.2),.4,.3)
        if g:
            X=1500;R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(X-92,600,184,400),40,40);c.save();c.scale(1,1);c.drawRRect(R,pt('#14181d',g));c.drawRRect(R,pt('#454d57',g,w=8));an=int(t*1.4)%2
            for i,(k,n) in enumerate((('#ff3b46','person'),('#2fe07a','walk'))):
                on=i==(1 if t>=W_('h7',11) else 0);c.drawCircle(X,700+i*200,78,pt(k,(.24 if on else .06)*g,blur=14 if on else 0));c.drawCircle(X,700+i*200,72,pt('#0a0d10',g));imagen(c,icono(n,k if on else '#3a4048'),X,700+i*200,108,g)
            c.restore()
    lapida(c,'EAST GERMANY','1949 – 1990',t-s('h1',.8),7,1-F(t,s('h8',.4),.5));
    if t<s('h3'):año(c,1949 if t<W_('h2',5) else 1961 if t<W_('h2',7) else 'COLD WAR',a=F(t,s('h2'),.3))

def NK(t):
    x0=s('h4');return min(1.,env(t,s('h3'),s('h4',.5),1.2,.8)*.58+F(t,s('h8'),1.2))*(1-F(t,e('h8',.1),.45))
