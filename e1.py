from mot3 import *
E={}
def esc(k):
    def d(f):E[k]=f;return f
    return d
# ================= A · B Checoslovaquia
KA=[[0,64,56,172,0,0],[s('x2'),64,55,160,0,0],[s('x3',-.35),72,54,178,0,0],[s('x3',.3),33.4,30.6,34,6,0],[e('x3',-.28),33.6,31,29,8,0],[s('x4',.24),18,47.4,31,4,0],[s('x6',-.1),18,47.5,26,8,0],[s('x6',.65),-78,14,118,0,0],[s('x6',1.75),-66,19,124,0,0],[s('x6',2.95),42,46,160,0,0],[e('x6',.1),64,46,166,0,0],[s('x7',.7),17.5,49.5,20,0,0],[s('x8',.2),17.4,49.3,14.5,8,0],[s('a3'),17.4,49.2,12.8,14,0],[s('a4'),17.40,49.15,11.60,16,0],[s('a4',.35),17.4,49.5,14.2,10,0],[e('a6'),17.4,49.55,14.6,8,0],[s('b1',.2),17.4,49.45,13.30,8,0],[e('b4'),17.4,49.45,12.30,12,0],[s('b6'),17.5,49.55,12.90,12,0],[s('b8'),17.2,49.65,12.10,14,0],[s('b9'),16.4,50.05,10.50,14,0],[e('b9',.3),17.3,49.55,12.20,12,0],[e('b10',.2),17.6,49.85,13.30,8,0]]
R15=['UA','BY','KZ','LT','LV','EE','GE','AM','AZ','UZ','TM','KG','TJ','MD','RU']
KO0=.2;TB+=[(KO0,30),(s('x3',.75),14),(s('x4',.62),30),(s('a4'),26)]
S(KO0,'impact_big',-7);S(KO0+.04,'rotura',-9);S(s('x2',.05),'whoosh_heavy',-15);S(W_('x2',5),'sub_drop',-13);S(s('x3',-.1),'whoosh_fast',-13);S(s('x3',.75),'island_crack',-9);S(s('x4',-.1),'whoosh_fast',-13);S(s('x4',.62),'rotura',-8);S(s('x6',-.05),'whoosh_heavy',-13);[S(s('x6',.35)+i*.16,'pop_in',-17) for i in range(10)];S(W_('x6',0),'impact_punch',-13);S(s('x7'),'whoosh_heavy',-14)
S(s('x8'),'clock',-13);[S(s('a3')+x,'heart',-10) for x in(0,1.0,2.0)];S(s('a4',-.05),'island_crack',-8);S(s('a4'),'impact_big',-9);S(s('a6',.5),'whoosh_heavy',-18)
SEP=dict(UA=(-80,50,-10),BY=(-80,-14,-8),LT=(-100,-10,6),LV=(-96,-44,-6),EE=(-84,-80,8),MD=(-110,70,8),GE=(-120,150,6),AM=(-70,190,8),AZ=(-10,170,-6),KZ=(10,110,4),UZ=(-10,190,-5),TM=(-70,230,-6),KG=(90,170,7),TJ=(60,220,6),RU=(70,-70,3))
def tex3(c,l1,l2,t,t0,col2=AM):
    tit(c,l1,W/2,120,104,F(t,t0,.22));tit(c,l2,W/2,250,150,F(t,t0+.12,.25),col2)
@esc('o')
def o_(c,v,t):
    x3,x4,x6=s('x3',-.1),s('x4',-.1),s('x6',-.05)
    if t<x3: # la URSS revienta en el primer instante
        k=res(F(t,KO0,1.1)) if t>=KO0 else 0;k*=1+.10*F(t,KO0+.6,4)
        if t<KO0:pieza(c,v,'SU','SU',alt=16);C(c,v,'SU',118,t,'guau')
        else:
            hueco(c,v,'SU',.9*min(1,k))
            for i,q in enumerate(R15):
                dx,dy,r=SEP[q];pieza(c,v,q,'SU' if t<KO0+.12+.03*i else q,dx=dx*k,dy=dy*k,rot=r*k*2.2,alt=16+60*math.sin(3.14*F(t,KO0,.7)),caja=cont(G['SU']) if t<KO0+.12+.03*i else None,halo=.7)
            for q,r in((('RU',74),('KZ',44),('UA',26)) if t<s('x2',.9) else (('UA',26),)):dx,dy,_=SEP[q];C(c,v,q,r,t,'guau',quien='su' if q=='RU' else 'x',dx=dx*k,dy=dy*k-16,mira=(-.6*(q=='RU')+.5*(q!='RU'),.2))
            X,Y_=v.xy(70,57);explosion(c,X,Y_,t-KO0,190,3);onda_choque(v,70,57,(t-KO0)/1.0,60);destello(c,W,H,t-KO0,.16,a=.5)
            if t>=s('x2',.9):fantasma(c,v,'SU','SU',t,a=.95*F(t,s('x2',.9),.4),dy=-20,dx=0,esc=.62,ex='enfado',r=96)
        tex3(c,'THE BIGGEST COUNTRY','GONE',t,W_('x2',1)) if t<W_('x2',5) and False else None
        tit(c,'THE BIGGEST COUNTRY',W/2,120,112,F(t,W_('x2',1),.22));tit(c,'GONE',W/2,925,250,F(t,W_('x2',5),.2),RO,rot=-4)
    elif t<x4:
        k=eo(F(t,s('x3',.75),.7));pieza(c,v,'EG','UR',alt=14);hueco(c,v,'SY',.8*k);pieza(c,v,'SY','UR' if t<s('x3',.75) else 'SY',dx=130*k,dy=-90*k,rot=16*k,alt=14+40*math.sin(3.14*k));C(c,v,'EG',66,t,'guau',quien='x',mira=(.8,-.6));C(c,v,'SY',44,t,'feliz',quien='x',dx=130*k,dy=-90*k-10,mira=(.4,-.4));tit(c,'3.5 YEARS',W/2,945,190,F(t,W_('x3',2),.2));tit(c,'GONE',1560,170,170,F(t,s('x3',.05),.2),RO,rot=-6)
    elif t<x6:
        from e3 import trozos;d=t-s('x4',.62)
        if d<0:pieza(c,v,'AH','AH',alt=14,e=1+.02*math.sin(t*40)*F(t,s('x4'),.4));C(c,v,'AH',84,t,'guau',quien='x',pos=(18.4,46.7))
        else:
            hueco(c,v,'AH',.9);CX_,CY_=v.xy(17.6,47.4)
            for g,x,y,r,z in trozos():
                f=d/1.5;X,Y_=v.xy(x,y);g.c=(x,y);pieza(c,v,g,'AH',dx=(X-CX_)*(1.4+r[0]*2)*eo(f),dy=(Y_-CY_)*(1.2+r[1])*eo(f)+700*f*f-160*f,rot=(r[2]-.5)*340*f,e=1+.6*f,a=1-F(f,.75,.25),caja=cont(G['AH']))
            destello(c,W,H,d,.18,a=.6);onda_choque(v,17.6,47.4,d/.8,16)
        tit(c,'SHATTERED',W/2,945,200,F(t,s('x4',.05),.2),FA,rot=3)
    else:
        FN=[('CS','CS'),('GC','GC'),('UR','UR'),('CA','CA'),('YU','YU'),('SE','SEU'),('NO','NOU'),('AH','AH'),('DD','DD'),('MY','MY'),('SU','SU')];OR=[1,3,5,6,8,0,7,4,2,10,9]
        for i,n in enumerate(OR):
            k,f=FN[n];g=F(t,s('x6',.2)+i*.24,.35)
            if g>0:fantasma(c,v,k,f,t+i,a=g,dy=62,esc=1+.05*math.sin(t*3+i),r={'SU':84,'GC':40,'CA':22,'UR':34,'SE':26,'NO':20,'MY':26}.get(k,20),ex='triste')
        f=env(t,W_('x6',0),W_('x6',6)-.05,.2,.18);tit(c,'11 COUNTRIES',W/2,838,190,f);tit(c,'THAT NO LONGER EXIST',W/2,985,96,min(f,F(t,W_('x6',2),.2)),BL);tit(c,'THEIR GHOSTS TALK',W/2,925,150,env(t,W_('x6',8),s('x7',.2),.25,.2),FA)
@esc('a')
def a_(c,v,t):
    x0=s('a4');sep=res(F(t,x0,1.1)) if t>=x0 else 0
    if t<s('x8',-.05): # el fantasma vuela hacia nosotros
        g=F(t,s('x7',.1),.6);hueco(c,v,'CS',.8*g);fantasma(c,v,'CS','CS',t,a=min(1,g*1.4),dy=30,esc=1+.10*math.sin(t*3),ex='feliz',r=96)
    elif t<x0:
        z=1+.014*math.sin(t*6.3);pieza(c,v,'CS','CS',alt=12,e=z,halo=.6);g=F(t,s('a3'),x0-s('a3'))
        if g>0:L=FR['CZSK'][0];frontera(c,v,np.array(L),g,'#ffffff',7,1.);[pulso(c,v,*L[int(len(L)*g*.98)],t,RO,40)]
        C(c,v,'CS',66,t,'feliz' if t<W_('x8',3) else 'guau',mira=(0,.5),pos=(17.0,49.4))
    else:
        d=62*sep;hueco(c,v,'CS',.8*sep);pieza(c,v,'CZ','CZ',dx=-d,dy=-10*sep,rot=-3*sep,alt=16);pieza(c,v,'SK','SK',dx=d,dy=16*sep,rot=4*sep,alt=16)
        C(c,v,'CZ',44,t,'guau',dx=-d,dy=-26,mira=(.8,0));C(c,v,'SK',36,t,'guau',dx=d,dy=0,mira=(-.8,0));fantasma(c,v,'CS','CS',t,a=min(F(t,x0,.25),1-F(t,e('a6',-.2),.5))*.95,dy=-60-190*eo(F(t,x0,1.4)),dx=130,esc=.66,ex='triste',r=62)
        X,Y_=v.xy(17.9,49.1);explosion(c,X,Y_,t-x0,120,3);onda_choque(v,17.9,49.1,(t-x0)/1.,9)
        for i in range(4):fuegos_art(c,300+i*440,210+70*(i%2),t-x0-.5-i*.5,170,[AM,'#ff6b8a',FA][i%3],i)
        f=env(t,W_('a6',0),W_('a6',4),.2,.2);tit(c,'NO WAR',W/2,930,150,f);f=env(t,W_('a6',8),e('a6',.3),.25,.25);tit(c,'STOPPED EXISTING',W/2,930,140,f,RO)
    if t>=s('x8'):
        r=max(0,x0-t);q=F(t,s('x8'),.25)*(1-F(t,x0+1.0,.3));k='00:00' if t>=x0 else '23:59:%02d'%(60-min(5,max(1,math.ceil(r*5/(x0-s('x8',2.6))))) if t>s('x8',2.6) else 55);z=(1+.12*max(0,1-((r*5/(x0-s('x8',2.6)))%1)*4) if t<x0 and t>s('x8',2.6) else 1)*eb(q)
        if q>0:c.save();c.translate(W/2,934 if t<x0 else 934);c.scale(z,z);panel(c,skia.Rect.MakeXYWH(-330,-86,660,172),30,q);c.restore();pon_s(c,sprite(k,148,'rojo' if t<x0 else 'verde'),W/2,934,z,q)
        año(c,'DEC 31, 1992' if t<x0 else 'JAN 1, 1993',a=F(t,s('x8',.1),.3)*(1-F(t,e('a6'),.3)),tam=92,y=120,color=BL if t<x0 else AM)
S(s('b1',.1),'whoosh_heavy',-16);S(s('b2'),'pop_in',-15);[S(s('b5')+x,'whoosh_fast',-17) for x in(0,.7,1.4)];S(s('b5',2.2),'pop_in',-14);S(W_('b5',10),'rope_strain',-18);S(s('b7'),'whoosh_fast',-16);S(s('b8'),'record_scratch',-17);S(s('b9'),'boing',-17);S(s('b10'),'whoosh_heavy',-19)
@esc('b')
def b_(c,v,t):
    fronteras(c,v,.3);hueco(c,v,'CS',.7);d=34
    pa=F(t,s('b8',.2),.2)*(1-F(t,e('b9',.2),.3))
    z=1+.05*pa;pieza(c,v,'CZ','CZ',dx=-d,alt=14,e=z);pieza(c,v,'SK','SK',dx=d,alt=14)
    ex='picaro' if t<s('b8') else 'guau';C(c,v,'CZ',52,t,ex,dx=-d,dy=-16,mira=(.7,.1) if t<s('b8') else(0,-.7))
    C(c,v,'SK',42,t,'enfado' if s('b3')<=t<s('b4') or s('b8')<=t<s('b10') else 'feliz' if s('b6')<=t<s('b7') else 'normal',dx=d,dy=-2,mira=(-.9,-.1))
    A,B=v.xy(*G['CZ'].c),v.xy(*G['SK'].c)
    # reparto 2:1
    L=[('steam-locomotive',W_('b5',0)),('airplane',W_('b5',1)),('battle-tank',W_('b5',2))]
    for j,(n,t1) in enumerate(L):
        for q,(P,dd) in enumerate(((A,-70),(A,60),(B,0))):
            f=eio(F(t,t1+q*.09,.75))
            if f>0 and t<s('b7'):
                x=lerp(W/2,P[0]+(j-1)*118+(-d if q<2 else d),f);y=lerp(130,P[1]+(250 if q<2 else 235)+(q%2)*96,f)-math.sin(f*math.pi)*90;ico(c,n,x,y,98,1,[AM,FA,'#a7e08a'][j],rot=(1-f)*40)
    for i,n,id_ in((0,'2','b2'),(1,'1','b2')):
        f=F(t,s(id_)+i*.5,.35)*(1-F(t,s('b6'),.3))
        if f>0:tit(c,n,(A[0]-d-250) if i==0 else(B[0]+d+260),(A if i==0 else B)[1],170,f,AM)
    f=env(t,s('b4'),e('b5'),.3,.3)
    if f>0:caja(c,'10.3 million',A[0]+250,A[1]-210,42,f,ic='person');caja(c,'5.3 million',B[0]+d+120,B[1]-190,42,f,ic='person')
    # himno partido
    t1=W_('b5',10);f=env(t,t1,s('b7'),.35,.35)
    if f>0:
        k=eo(F(t,s('b5',0) if False else t1+1.1,.5));
        for sd in(-1,1):
            c.save();c.translate(sd*(8+k*150),0);c.translate(150,0);c.rotate(sd*k*5,W/2,200);R=skia.Rect.MakeXYWH(W/2-330 if sd<0 else W/2,110,330,190);c.drawRect(R,pt('#fff8e6',f));[c.drawLine(R.left()+10,145+i*28,R.right()-10,145+i*28,pt('#333333',.8*f,w=3)) for i in range(5)]
            for i in range(4):imagen(c,icono('musical-notes','#7a1420' if sd<0 else '#0b4ea2'),R.left()+48+i*78,200+22*math.sin(i*2.1+t*3),64,f)
            c.restore()
    # la bandera vieja: nadie
    f=env(t,s('b7'),s('b8'),.3,.2)
    if f>0:
        ban(c,'CS',W/2,190,300,f,rot=3*math.sin(t*3));g=F(t,W_('b7',5) if len(TL['L'])else 0,.35)
        for q,(a1,b1) in enumerate((((-150,-90),(150,90)),((150,-90),(-150,90)))):
            h=cl(g*2-q)
            if h>0:
                for cc,ww in((BL,36),(RO,24)):c.drawLine(W/2+a1[0],190+a1[1],W/2+lerp(a1[0],b1[0],h),190+lerp(a1[1],b1[1],h),pt(cc,w=ww))
    if t>=s('b8'):
        f=env(t,s('b8',.3),s('b10'),.25,.3)
        if f>0:circulo_mano(c,A[0]-d,A[1]-10,300,175,f,RO,10);tit(c,'SAME FLAG',A[0]-d,A[1]+250,92,f,RO,borde='#ffffff')
        if s('b9')<=t<s('b10'):
            for i in range(26):
                g=(t*.35+i*.137)%1;c.drawCircle((i*173+t*40)%W,g*H,3+i%4,pt(BL,.8))
    g=F(t,s('b10',-.2),.5)
    if g>0:fantasma(c,v,'CS','CS',t,a=g,dy=-250,dx=190,esc=.62,r=70);caja(c,'NO REFERENDUM',W/2,960,50,F(t,s('b10',.6),.35),ic='vote')
    lapida(c,'CZECHOSLOVAKIA','1918 – 1992',t-s('b1',.2),1)
# ================= C República Árabe Unida
KA+=[[s('c1',.0),33,30.8,32,0,0],[e('c1'),33,31.0,29.5,4,0],[e('c2'),33,31.0,28.8,4,0],[s('c4'),33.4,31.2,27.6,4,0],[s('c6'),33.4,31.3,27,4,0],[s('c7'),34,32,25,4,0],[s('c8'),33,31,27.5,4,0],[s('c9',-.2),32.5,30.6,26,4,0],[e('c9',.3),31.2,29.0,22,4,0]]
S(s('c1',-.4),'whoosh_heavy',-14);S(s('c2'),'trophy_shine',-18);S(W_('c3',4),'buzzer',-20);S(s('c4'),'pop_in',-15);S(s('c5'),'pop_in',-15);S(W_('c6',0),'trophy_shine',-17);S(s('c7',.5),'rope_strain',-14);S(s('c7',1.15),'baton_slap',-12);S(s('c7',1.2),'whoosh_heavy',-13);S(s('c8',1),'clock',-20);S(s('c9'),'boing',-16)
@esc('c')
def c__(c,v,t):
    fronteras(c,v,.3);x0=s('c7',1.15);sal=eo(F(t,x0,1.0));ale=t<x0;tarde=t>=e('c8',.05)
    n=F(t,x0-.7,.7)*(1-F(t,x0,.05));vib=math.sin(t*60)*5*n
    if not ale:hueco(c,v,'SY',.7)
    pieza(c,v,'EG','UR' if not tarde else 'EG',alt=12+8*n,dx=-vib);pieza(c,v,'SY','UR' if ale else 'SY',alt=12+34*sal,dx=vib+44*sal+16*n,dy=-34*sal-6*n,rot=6*sal)
    P,Q=v.xy(33.9,29.8),v.xy(36.6,33.1);Q=(Q[0]+44*sal,Q[1]-60*sal)
    if s('c3')<=t<x0+.5: # cuerda entre los dos trozos
        f=F(t,s('c3',.2),.6);roto=t>=x0;g=F(t,x0,.35)
        for (a1,b1) in(((P,Q),) if not roto else((P,(lerp((P[0]+Q[0])/2,P[0],g),lerp((P[1]+Q[1])/2,P[1]+70,g))),(Q,(lerp((P[0]+Q[0])/2,Q[0],g),lerp((P[1]+Q[1])/2,Q[1]+70,g))))):
            m=(a1[0]*.5+b1[0]*.5,a1[1]*.5+b1[1]*.5+(26*(1-n) if not roto else 10));p=skia.Path();p.moveTo(*a1);p.quadTo(m[0],m[1],lerp(a1[0],b1[0],f),lerp(a1[1],b1[1],f));c.drawPath(p,pt('#2b1a0a',w=15));c.drawPath(p,pt('#d9a45b',w=9))
    if t<s('c4'):
        if t>=s('c2'):cara(c,*v.xy(29.4,26.8),74,t,'feliz' if t<s('c3') else 'guau',hab('ur',t),(.4,-.3))
    else:
        G['EG'].c=(29.2,28.2)
        C(c,v,'EG',66,t,'picaro' if t<s('c6') else 'triste' if t>=s('c8') and not tarde else 'guau' if x0<t<s('c8') else 'triste' if tarde else 'normal',mira=(.8,-.6));C(c,v,'SY',44,t,'enfado' if s('c5')<=t<x0 else 'feliz' if t>=x0 else 'serio',dx=44*sal+vib,dy=-60*sal,mira=(-.8,.5))
    f=env(t,W_('c1',2),s('c2'),.3,.2)
    if f:tit(c,'?',*v.xy(35.6,31.2),240,f,AM)
    f=env(t,W_('c3',4),s('c4',.3),.3,.3)
    if f:caja(c,'NO SHARED BORDER',v.xy(35.3,31.2)[0]+260,v.xy(35.3,31.2)[1]+30,44,f,ic='broken-wall',borde=RO)
    f=env(t,s('c6'),e('c6',.4),.3,.3)
    if f:
        for i,k in enumerate(('EG','SY')):
            x,y=v.xy(*G[k].c);g=eb(F(t,W_('c6',0)+i*.35,.5));p=(x,y-150);est(c,p[0],p[1],62*g+5*math.sin(t*5+i),AM,math.sin(t*2)*12);est(c,p[0],p[1],46*g,'#007a3d',math.sin(t*2)*12)
    if t>=s('c8'):
        yr=1961+int(10*F(t,W_('c8',5),1.9));tit(c,'UNITED ARAB REPUBLIC',W/2,930,96,env(t,s('c8',.6),s('c9'),.35,.3),AM);caja(c,'members: 1',W/2,1028,40,env(t,s('c8',1.2),s('c9'),.35,.3))
    else:yr=1958 if t<W_('c6',9) else 1958+int(3.99*F(t,W_('c6',9),1.4))
    if t>=s('c9'):
        x,y=v.xy(27.4,29.2)
        for i in range(12):
            g=eo(F(t,s('c9')+i*.05,.3))
            if g>0:c.save();c.translate(1350+7*math.sin(i*2),900-i*22+(1-g)*-300);c.rotate(3*math.sin(i*1.7));R=skia.Rect.MakeXYWH(-150,-16,300,30);c.drawRect(R,pt('#f3ead6'));c.drawRect(R,pt('#5b5347',w=3));c.restore()
        ban(c,'UR',1350,600,190,F(t,s('c9',.6),.3),rot=-6)
    lapida(c,'UNITED ARAB REPUBLIC','1958 – 1961',t-s('c1',.9),2);año(c,yr,a=F(t,s('c1',.5),.3))
# ================= D Suecia-Noruega
KA+=[[s('d1',.1),15.5,64.0,38,0,0],[s('d4'),14,63.4,33,6,0],[e('d5'),14,63.4,32,6,0],[s('d6',.3),7.2,62.9,33,4,0],[s('d10',-.2),7.2,62.8,32,4,0],[s('d11',.55),13.5,62.7,30.5,6,0],[e('d11',.9),15.3,63,33,4,0]]
S(s('d1',-.5),'whoosh_heavy',-14);S(s('d2'),'pop_in',-15);S(W_('d4',9) if False else s('d4',2.6),'boing',-16);S(s('d5'),'pop_in',-16);S(s('d6'),'heart',-13);S(s('d7'),'sand_land',-11);S(s('d7',1.4),'crowd_cheer',-19);S(s('d9'),'pop_in',-13);S(s('d11',.45),'mud_squelch',-11);S(s('d11',.5),'whoosh_heavy',-13)
@esc('d')
def d_(c,v,t):
    fronteras(c,v,.28);x0=s('d11',.45);k=eio(F(t,x0,.85));des=t>=x0
    hueco(c,v,'NO',.7*k);pieza(c,v,'SE','SEU' if not des else 'SE',alt=12)
    # Noruega se despega como una pegatina
    pieza(c,v,'NO','NOU' if not des else 'NO',alt=12+30*math.sin(k*3.14),dx=-70*k,dy=-16*k,rot=-5*k)
    C(c,v,'SE',60,t,'feliz' if t<s('d4') else 'guau' if s('d8')<=t<s('d11') else 'triste' if t>=s('d11') else 'normal',mira=(-.8,.1));C(c,v,'NO',50,t,'serio' if t<x0 else 'feliz',dx=-70*k,dy=-16*k-8,mira=(.8,.1) if t<x0 else(-.6,-.2))
    x,y=v.xy(12.6,64.6);f=env(t,s('d1',.8),s('d4'),.4,.3)
    if f:ico(c,'imperial-crown',x+(26 if t<s('d3') else lerp(26,130,eo(F(t,W_('d3',2),.4)))),y-210+8*math.sin(t*3),130,f,AM,rot=6*math.sin(t*2))
    # bandera grande con el cantón
    f=env(t,s('d4',.2),s('d6'),.35,.3)
    if f:
        z=eo(F(t,s('d4',2.0),.6));c.save();X,Y_=225,600;ban(c,'SEU',X,Y_-130,340,f,rot=-3);ban(c,'NOU',X,Y_+130,340,f,rot=2)
        if z>0:
            u,w_=1480,600;R=skia.Rect.MakeXYWH(u-250*z,w_-190*z,500*z,380*z);im=fl('SEU');c.save();c.translate(0,8);c.drawRect(R,pt('#000000',.6,blur=16));c.restore();c.drawImageRect(im,skia.Rect.MakeWH(1200*.3125,750*.4),R,LIN,skia.Paint(AntiAlias=True),skia.Canvas.kStrict_SrcRectConstraint);c.drawRect(R,pt(AM,w=8))
            c.drawLine(X-110,Y_-195,R.left(),R.top(),pt(AM,.8,w=4));c.drawLine(X-110,Y_-145,R.left(),R.bottom(),pt(AM,.8,w=4));caja(c,'“HERRING SALAD”',u,w_+262,50,F(t,s('d4',2.7),.35));ico(c,'fish-smoking' if False else 'salmon',u+205*z,w_-190*z,130,F(t,s('d4',2.9),.4),FA,rot=8*math.sin(t*4))
            if t>=s('d5'):ico(c,'sandwich',u-215,w_-190,150,F(t,s('d5',.3),.3),AM,rot=-10+6*math.sin(t*5))
        c.restore()
    # referéndum
    f=env(t,s('d6'),x0,.35,.3)
    if f:
        for i,(l,val,cc,t1) in enumerate((('YES',368208,VE,W_('d7',1)),('NO',184,RO,s('d9')))):
            X=240 if i==0 else 640;Y0=1020;g=F(t,s('d6',1.2)+i*.2,.35);R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(X-180,Y0-200*g,360,200*g),18,18);c.drawRRect(R,pt('#152a5c',.95*f));c.drawRRect(R,pt(cc,f,w=8));tit(c,l,X,Y0-100,120*(1+(.09*max(0,math.sin(t*4+i*3.14)) if t<s('d7') else 0)),g*f,cc)
            q=F(t,t1,2.4 if i==0 else .2)
            if q>0:
                n=int((230 if i==0 else 3)*q)
                RR=rnd(1500,9)
                for j in range(n):
                    th=t1+j*(2.4/230 if i==0 else .25);h=ei(F(t,th,.38));L_=j//11;xx=X-165+ (j%11)*31+RR[j]*14;yy=lerp(-40,Y0-218-L_*17-RR[j+400]*8,h);c.save();c.translate(xx,yy);c.rotate((RR[j+800]-.5)*46*(1.6-h));c.drawRect(skia.Rect.MakeXYWH(-19,-13,38,26),pt('#fbf6e9',f));c.drawRect(skia.Rect.MakeXYWH(-19,-13,38,26),pt('#6b6355',f,w=2));c.restore()
                caja(c,f'{int(val*eo(q)):,}',X,335 if i==0 else 700,66 if i==0 else 90,1,cc,a=f,borde=cc)
    f=env(t,W_('d6',5),s('d7',.1),.3,.25)
    if f:tit(c,'LEAVE?',440,560,190,f*(1+.03*math.sin(t*7)),AM);ico(c,'vote',440,360,150,f,FA,rot=6*math.sin(t*4))
    lapida(c,'SWEDEN–NORWAY','1814 – 1905',t-s('d1',.9),3,1-.0);
    if not (s("d7")<=t<x0):año(c,1814+int(91*F(t,s('d1',.8),1.8)) if t<s('d6') else 1905,a=F(t,s('d1',.6),.3))
