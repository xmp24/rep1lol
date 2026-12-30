from pz import *
COR=[(0,3.22,0.),(3.26,3.95,3.75),(4.0,5.42,4.75),(5.48,6.42,6.75),(6.44,7.8,8.0),(7.82,8.48,10.0),(8.5,10.1,11.2),(10.18,12.64,13.35),(12.66,13.72,16.05),(13.78,15.12,17.75),(15.14,16.32,19.55),(16.34,17.4,21.0),(17.55,20.08,22.75),(20.1,20.97,25.75),(20.98,22.6,27.0),(22.6,23.9,28.9),(23.95,25.6,31.0)]
FR=['¡Le quito Portugal a España!','¿Qué país encaja en el hueco?','¿Brasil?','¡Si no cabe ni un pie!','Suiza cabe...','¡pero baila ahí dentro!','¿Italia?','¡Le sobra toda la bota!','Corea del Sur,','cincuenta y siete por ciento.','Va mejorando.','Hungría, de lado...','¡sesenta y ocho!','¡Uy, casi!','Pero el país que mejor encaja del mundo entero es...','¡Liberia!','¡Setenta y uno por ciento!','¡Y está en África!','¿Y ahora qué país quitamos?']
VO=Voz('ts2.json',COR,FR);DUR=33.4
PA=[('BR','br','BRASIL',3.55,4.35,6.5,1.03,1),('CH','ch','SUIZA',6.6,7.2,9.6,44.52,1),('IT','it','ITALIA',9.75,10.4,13.0,29.1,-1),('KR','kr','COREA DEL SUR',13.15,13.8,17.3,57.4,1),('HU','hu','HUNGRÍA',17.5,19.3,22.3,67.92,-1),('LR','lr','LIBERIA',25.1,26.35,31.6,70.72,1)]
Pz={p[0]:Pieza(p[0]) for p in PA};PT=Pieza('PT');cP=Z['cP'];PTL=[ilaea(*PT.c,r[:,0],r[:,1]) for r in PT.R]
ESg=pri('ES',1);IMP=[(p[4],1.7 if p[0]=='BR' else 1.) for p in PA]+[(32.55,1.2)]
B=(-7.55,39.35);K=[[0,*B,10.6,22,2],[.8,-7.75,39.5,12.2,24,0,'s'],[3.2,-7.6,39.5,11.8,26,-2,'s'],[3.6,-7.6,39.5,12.4,22,0,'s'],[4.5,-7.4,38,52,16,0,'s'],[5.9,-7.4,37.6,56,16,2,'s'],[7.0,-7.7,39.45,11.6,24,0,'s'],[9.5,-7.9,39.4,10.3,30,-3,'s'],[10.4,-7.7,39.3,13.2,24,0,'s'],[12.9,-7.6,39.2,12.4,28,3,'s'],[13.9,-7.7,39.4,11.8,24,0,'s'],[17.2,-7.8,39.4,10.4,30,-3,'s'],[18.0,-7.7,39.5,12.2,24,0,'s'],[22.0,-7.8,39.4,10.4,30,3,'s'],[23.4,-7.6,39.5,12.8,20,0,'s'],[25.0,-7.6,39.5,11.4,24,0,'s'],[26.3,-7.7,39.5,11.6,26,0,'s'],[28.6,-7.8,39.4,10.2,32,-3,'s'],[31.2,-7.7,39.45,11.8,26,2,'s'],[DUR,*B,10.6,22,2,'s']]
R0=np.random.default_rng(5);OL=R0.random((46,3))
def pal(p):return '#ff5a5f' if p<35 else NA if p<55 else AM if p<70 else VE
def fr(c,t,M):
    k=camara(K,t);sx,sy=golpe(t,IMP);sx+=7*math.sin(t*70)*(1-cl(t/.5)) ;w=k[2];v=Vi([k[0]+w*.004*math.sin(t*1.1),k[1]+w*.004*math.cos(t*.9),w,k[3],k[4]+.8*math.sin(t*.7)],sx,sy+10)
    M.fondo(c,v);borde_mapa(c,v);act=None
    for p in PA:
        if p[4]<=t<p[5]:act=p
    # España
    rellena_img(c,v,ESg,bandera('es'),.62,1,3.2);G=1-cl((w-20)/25)
    pt_=sen([v.xyn(r) for r in PTL]);b=pt_.getBounds()
    if t<32.55:
        # hueco: acantilado y mar dentro
        c.save();c.clipPath(pt_,skia.ClipOp.kIntersect,True);c.drawPath(pt_,pt('#6b4a2c'));u=G
        for i,cc in((40,'#7d5a38'),(30,'#5a3d24'),(20,'#8a6740'),(10,'#4a321e')):
            c.save();c.translate(-i*.45*u,(44-i)*u);c.drawPath(pt_,pt(cc));c.restore()
        c.translate(-16*u,46*u);c.drawPath(pt_,pt('#0b4f78'));e=skia.Paint();e.setShader(skia.GradientShader.MakeLinear([skia.Point(b.left(),0),skia.Point(b.right(),0)],[col('#1488a8'),col('#06304f')]));c.drawPath(pt_,e)
        for x_,y_,z_ in OL:
            X=b.left()+b.width()*x_+14*math.sin(t*1.6+z_*9);Y1=b.top()+b.height()*y_;l=(26+40*z_)*G;q=skia.Path();q.moveTo(X,Y1);q.quadTo(X+l/2,Y1-11,X+l,Y1);q.quadTo(X+l*1.5,Y1+9,X+l*2,Y1);c.drawPath(q,pt('#c9f3ff',.5+.3*math.sin(t*3+z_*20),w=4))
        c.drawPath(pt_,pt('#e8fbff',.55+.2*math.sin(t*5),w=12));c.restore()
        c.drawPath(pt_,pt('#07131f',.9,w=9));e=pt(AM,1,w=5);e.setPathEffect(skia.DashPathEffect.Make([20,13],-t*40));c.drawPath(pt_,e)
        if act is None and t>1.3 and G>.5:
            texto(c,'?',b.centerX()-6,b.centerY()+92,'A',250*(1+.05*math.sin(t*7)),AM,cl((t-1.3)/.2)*G,borde='#06111d',bw=22)
    X,Y_=v.xy(-4.15,40.05);r=66*12/w
    if w<30:cara(c,X,Y_,r,t,'guau' if t<3 or 25.9<t<27.5 or 4.2<t<6.6 else 'enfado' if 7.8<t<13.2 else 'feliz',mira=(-1,.1),sem=2)
    # Portugal: arrancado, flota en el mar y vuelve
    if t<3:f=eo(cl(t/.75));al=26+190*math.sin(cl(t/1.3)*3.1416)+40*f*(1-cl((t-1.3)/.4));P=(-330*f,205*f,lerp(1,.62,f),-14*f,al if t<1.7 else 10)
    elif t<31.75:P=(-330,205,.62,-14+4*math.sin(t*1.7),10+9*math.sin(t*2.6))
    else:
        f=cl((t-31.75)/.8);g=eio(f);P=(-330*(1-g),205*(1-g),lerp(.62,1,g),-14*(1-g),10+420*math.sin(f*3.1416)*.8 if f<1 else 4+30*cl((t-33.0)/.4)*abs(math.sin(t*40)))
    dib_pt=lambda:PT.dib(c,v,cP,(0,0,0),*P[:2],P[4],P[3],P[2],1,1,'guau' if t<3 or 25.9<t<28 or t>32.9 else 'feliz' if t>31.7 else 'enfado',t,mira=(.8,-.3),canto=22) if w<30 or t<1 else None
    if t<31.75:dib_pt()
    pz_=None
    for p in PA:
        kk,cc,nom,t0,t1,t2,pc,d=p
        if not t0<=t<t2+.62:continue
        O=Pz[kk];pos=(0,0,0) if kk=='BR' else POS['pt'+kk][1:];x=y=ro=0.;z=zy=1.;alt=6;ex='feliz'
        if t<t1:
            f=(t-t0)/(t1-t0);ex='guau' if kk=='BR' else 'feliz'
            if kk in('HU','LR'):
                g=eb(cl((t-t0)/.4));alt=lerp(1400,190,g);h=cl((t-t0-.45)/(t1-t0-.75));aa=pos[0]-360 if pos[0]>180 else pos[0];ro=lerp(aa,0,eio(h))+(360 if kk=='LR' else 0)*(1-eio(h));q=cl((t-t1+.28)/.28);alt=lerp(alt,6,ei(q))
            else:alt=6+1400*(1-ei(f));ro=d*170*(1-f);z=lerp(1.2,1,f)
        else:
            u=t-t1;alt+=34*abs(math.sin(u*9))*math.exp(-u*6);zy=1-.06*math.exp(-u*9)*math.cos(u*30)
            if kk=='CH' and t>7.7:h=cl((t-7.7)/.3);x=26*math.sin(t*9)*h;y=22*abs(math.sin(t*9))*-h+10*h;ro=17*math.sin(t*9+.6)*h
            if kk=='IT':ro=1.5*math.sin(t*22)*(1-cl((t-11.6)/.4));ex='guau' if t>11 else 'feliz'
            if kk=='BR':ex='gafas' if t<5.6 else 'feliz'
            if kk=='KR':ex='gafas' if t>16 else 'feliz'
        if t>t2:
            f=cl((t-t2)/.6);e=ei(f);x=d*1300*e;y=-330*math.sin(f*3.14);ro=d*220*f;ex='guau'
            if kk=='LR':x=900*e;y=-1300*e
        O.dib(c,v,cP,pos,x,y,alt,ro,z,zy,.96,ex,t,mira=(.3,.1),canto=22);pz_=(p,O)
        if t1<t<t2 and kk not in('BR','CH'):
            f=cl((t-t1-.12)/.25);h=sen([v.xyn(r) for g in Z['hueco'+kk] for r in g]);s_=sen([v.xyn(r) for g in Z['sobra'+kk] for r in g]);c.save();c.translate(0,-6)
            c.drawPath(s_,pt('#ff2338',(.46+.14*math.sin(t*9))*f));c.drawPath(s_,pt('#ffd0d4',.9*f,w=4));c.drawPath(h,pt('#19b8ff',(.55+.2*math.sin(t*9+1))*f));c.drawPath(h,pt('#d8f5ff',f,w=4));c.restore()
            e=pt(AM,f,w=5);e.setPathEffect(skia.DashPathEffect.Make([20,13],-t*40));c.save();c.translate(0,-6);c.drawPath(pt_,e);c.restore()
        if kk=='CH' and t1<t<t2:
            e=pt(AM,1,w=5);e.setPathEffect(skia.DashPathEffect.Make([20,13],-t*40));c.drawPath(pt_,e)
            for i in range(3):
                q=(t*.8+i/3)%1;imagen(c,icono('musical-notes',AM),b.centerX()+(-150+150*i)+20*math.sin(t*5+i),b.top()-20-170*q,70,math.sin(q*3.14)) if t>7.8 else None
    if t>=31.75:dib_pt()
    x_,y_=v.xy(*cP)
    for p in PA:polvo(c,x_,y_,t-p[4],420 if p[0]=='BR' else 270)
    polvo(c,x_,y_,t-32.55,280);polvo(c,x_,y_,t-.02,300,'#e9d5b0')
    gl=lambda s,a,b_,x,y,px,py,**k:bocadillo(c,s,x,y,px,py,cl((t-a)/.2),a=1-cl((t-b_+.12)/.12),**k) if a<=t<b_ and px is not None else None
    if PT.pc and w<30:
        px,py,R_=PT.pc;q=lambda s,a,b_,**k:gl(s,a,b_,px+70,py-300,px+R_*.7,py-R_*.9,**k)
        q('¡EH!|¿Y YO?',1.5,3.4);q('ESTOY|AQUÍ, ¿EH?',14.6,16.2);q('¿¿LIBERIA??',26.6,28.5);q('¡ME VUELVO!',30.4,31.7)
    q=lambda s,a,b_,**k:gl(s,a,b_,X-10,Y_+300,X,Y_+r*1.9,**k)
    if w<30:q('¡QUÉ ALIVIO!' if False else '¡DEVUÉL-|VEMELO!' if False else '¡UY, QUÉ|FRESQUITO!',1.0,3.0,tam=48);q('¡AY! ¡LA|BOTA NO!',11.7,13.0,tam=48);q('¡ENCANTADA!',29.0,30.9,tam=48)
    if pz_ and pz_[1].pc:
        kk=pz_[0][0];px,py,R_=pz_[1].pc;q=lambda s,a,b_,dx=200,dy=-250,**k:gl(s,a,b_,px+dx,py+dy,px+R_*.9,py-R_*.6,**k)
        if kk=='BR':q('¿QUEPO?',4.75,6.4,150,-330,tam=64)
        if kk=='CH':q('¡CUÁNTO|SITIO!',7.75,9.5,230,-250)
        if kk=='KR':q('¡CASI|MÍO!',15.9,17.2,240,-260)
        if kk=='HU':q('¡NOOO!',20.95,22.3,240,-260)
        if kk=='LR':q('¡HOLA,|VECINA!',27.45,28.42,250,-270)
    for a_ in(26.35,):
        for i,(x1,y1,q_) in enumerate(((200,640,AM),(880,620,'#58d8ff'),(540,480,'#ff4f8b'),(820,1050,VE))):fuegos_art(c,x1,y1,t-a_-.1-i*.22,230,q_,i)
    destello(c,W,H,t-26.35,.3,a=.6);vineta(c,W,H,.42);degrada(c,W,H,1180,1920,a=.5);degrada(c,W,H,0,380,a=.35,arriba=True)
    if t<3.45:tit(c,'PORTUGAL FUERA|*¿QUIÉN ENCAJA?',540,240,150,BL,1,a=1-cl((t-3.25)/.2))
    if t>DUR-.28:tit(c,'PORTUGAL FUERA|*¿QUIÉN ENCAJA?',540,240,150,BL,cl((t-DUR+.28)/.26))
    if 22.6<=t<25.15:tit(c,'EL N.º 1|*DEL MUNDO ES...',540,240,150,BL,cl((t-22.6)/.25),a=1-cl((t-24.95)/.2))
    for p in PA:
        kk,cc,nom,t0,t1,t2,pc,d=p;e=t2+.25 if kk!='LR' else 32.3
        if t0<=t<e:
            f=eo((t-t1-.1)/(.7 if kk!='LR' else 1.0));n=pc*f if t<t2 else pc*(1-cl((t-t2)/.2))
            ficha(c,cc,nom,'ENCAJE',n,cl((t-t0)/.22)*(1-cl((t-e+.15)/.15)*.999),pal(n),rr=max(0,math.sin(cl((t-t1-.8)/.25)*math.pi)))
            if kk=='BR':sello(c,'NI UN PIE',540,520,130,t-5.75)
            if kk=='CH':sello(c,'BAILA',250,540,120,t-9.0,NA)
            if kk=='IT':sello(c,'¡SOBRA BOTA!',540,520,112,t-12.45)
            if kk=='HU':sello(c,'¡UY!',830,560,130,t-21.35,NA)
            if kk=='LR' and t<31.55:sello(c,'EL QUE MEJOR ENCAJA',540,520,100,t-28.45,'#12a150',-5)
    VO.sub(c,t)
V=Corto('hueco_de_portugal',DUR,fr)
