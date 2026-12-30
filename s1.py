from pz import *
# (inicio, fin en la toma, colocación en el vídeo)
COR=[(0,3.3,0.),(3.36,5.80,3.45),(5.84,6.98,6.15),(7.08,9.78,7.6),(9.84,11.52,11.0),(11.53,12.92,13.0),(12.96,14.32,14.95),(14.34,15.82,16.55),(15.84,18.1,18.2),(18.22,19.86,21.0),(19.9,20.92,23.05),(20.96,23.0,24.45),(23.02,24.80,26.85),(24.82,26.8,28.95),(26.86,28.8,32.25)]
FR=['¡Está lloviendo en México!','¿Qué país le sirve de paraguas?','¿España?','Tapa un veinticinco por ciento.','¡Eso es una gorra!','¿Indonesia?','¡Tiene más agujeros que un colador!','Groenlandia tapa el ochenta...','¡y se la lleva el viento!','Rusia lo tapa entero...','¡y también medio planeta!','Eso no es un paraguas,','¡es un techo!','India,','ochenta y siete.','¡Casi, casi!','Pero sin contar a los gigantes,','gana...','¡Argentina,','tumbada!','¡Noventa y uno por ciento seco!','¿Y a tu país,','quién lo taparía?']
VO=Voz('ts1.json',COR,FR);DUR=34.8
#      k   bandera nombre         entra aterriza sale  %   
PA=[('ES','es','ESPAÑA',3.35,3.95,7.25,25.4,-1),('ID','id','INDONESIA',7.35,8.0,10.75,39.8,1),('GL','gl','GROENLANDIA',10.9,11.5,13.1,79.7,1),('RU','ru','RUSIA',14.75,15.45,20.35,100,-1),('IN','in','INDIA',20.7,21.3,24.4,86.6,1),('AR','ar','ARGENTINA',25.3,28.05,33.6,91.2,-1)]
Pz={p[0]:Pieza(p[0]) for p in PA};MXp=pickle.load(open(AQ+'piezas/MX.pkl','rb'));MXL=[ilaea(*MXp['c'],r[:,0],r[:,1]) for r in MXp['R']]
IMP=[(p[4],1.6 if p[0]=='RU' else 1.) for p in PA]
K=[[0,-102.2,24.2,39,28,-2],[.9,-102.2,24.6,35,30,0,'s'],[3.3,-102.2,24.4,37.5,30,2,'s'],[7.2,-102.4,24.8,35,34,-2,'s'],[10.7,-101.6,24.6,38,26,2,'s'],[13.0,-102.2,24.8,36,32,-2,'s'],[14.6,-102.2,24.4,38.5,28,0,'s'],[15.6,-102,26,42,24,0,'s'],[16.9,-101,25,140,10,0,'s'],[18.8,-101,24,132,10,2,'s'],[20.4,-102.2,24.6,39,28,0,'s'],[24.3,-101.6,24.8,36.5,33,-2,'s'],[25.6,-101.5,25.5,47,26,0,'s'],[28.0,-101.8,24.6,44,30,1,'s'],[29.0,-101.8,24.6,40,32,0,'s'],[32.0,-102.2,24.4,43,28,-2,'s'],[33.4,-102.2,24.2,41,28,-2,'s'],[DUR,-102.2,24.2,39,28,-2,'s']]
R0=np.random.default_rng(3);GX=R0.random((420,3));PX=R0.random((330,4))
LLp=np.stack([-120+GX[:,0]*36,12+GX[:,1]*23],1)
def lluvia(c,t,i0,i1,a=1.,v=1.):
    """cortina de lluvia inclinada"""
    for i in range(i0,i1):
        x,y,z,s=PX[i];l=70+90*z;vy=(2100+1500*z)*v;Yp=(y*2300+t*vy)%2300-190;Xp=(x*1400-160+math.sin(i)*20)-(Yp*.16);c.drawLine(Xp,Yp,Xp-l*.16,Yp+l,pt('#d8ecff',(.20+.42*z)*a,w=2+3.2*z))
def salpica(c,v,t,dentro=None,fuera=None,n=150,a=1.):
    q=v.xyn(LLp[:n])
    for i in range(n):
        f=(t*2.6+GX[i,2])%1;x,y=float(q[i][0]),float(q[i][1])
        if not(-20<x<W+20 and -20<y<H+20):continue
        if fuera is not None and fuera.contains(x,y):continue
        if dentro is not None and not dentro.contains(x,y):continue
        r=6+30*f;c.drawOval(skia.Rect.MakeXYWH(x-r,y-r*.5,2*r,r),pt('#eaf6ff',(1-f)*.8*a,w=3.2*(1-f)+.6))
        if f<.5:
            for s in(-1,1):c.drawCircle(x+s*26*f,y-30*math.sin(f*2*math.pi)*1.,3.6*(1-f),pt('#ffffff',.9*a))
def paleta(p):return '#ff5a5f' if p<45 else NA if p<75 else AM if p<88 else VE
def fr(c,t,M):
    k=camara(K,t);sx,sy=golpe(t,IMP);w=k[2];v=Vi([k[0]+w*.004*math.sin(t*1.1),k[1]+w*.004*math.cos(t*.9),w,k[3],k[4]+.8*math.sin(t*.7)],sx,sy+20)
    M.fondo(c,v);borde_mapa(c,v)
    seco=0.;act=None
    for p in PA:
        if p[4]<=t<p[5]:act=p
    fz=lambda n:sen([v.xyn(r) for g in Z[n+act[0]] for r in g])
    c.drawRect(skia.Rect.MakeWH(W,H),pt('#2c5a96',.30,bm=BM.kMultiply));c.drawRect(skia.Rect.MakeWH(W,H),pt('#0a2348',.08))
    # México
    mx=sen([v.xyn(r) for r in MXL]);b=mx.getBounds()
    for i in range(16,0,-2):c.save();c.translate(0,i);c.drawPath(mx,pt('#0c3b2a'));c.restore()
    c.save();c.clipPath(mx,skia.ClipOp.kIntersect,True);im=bandera('mx');R=skia.Rect.MakeLTRB(b.left(),b.top(),b.right(),b.bottom());h=b.width()*im.height()/im.width();c.drawImageRect(im,skia.Rect.MakeXYWH(b.left(),b.centerY()-max(h,b.height())/2,b.width(),max(h,b.height())),LIN,pt('#000000',.82));c.drawPath(mx,pt('#1c62c9',.24));c.drawPath(mx,pt('#ffffff',.3,w=26,bm=BM.kOverlay));c.restore()
    c.drawPath(mx,pt('#07131f',.9,w=9));c.drawPath(mx,pt('#ffffff',1,w=4.5))
    grande=cl((w-60)/50)
    cx,cy=v.xy(-102.9,24.6);r=.075*W*40/w
    if act is None or t<act[4]+.05:cara(c,cx,cy,r,t,'guau' if t<3.3 or t>33.5 or (t*1.2)%2<1 else 'enfado',mira=(0,-.8),sem=1)
    lluvia(c,t,0,150,1-.55*grande)
    # piezas
    pz_=None
    for p in PA:
        kk,cc,nom,t0,t1,t2,pc,d=p
        if not t0<=t<t2+.62:continue
        pos=POS['mx'+kk][1:];P=Pz[kk];ex='feliz';alt=12+5*math.sin(t*3);x=y=ro=0.;z=zy=1.;a=1.
        if t<t1:
            f=(t-t0)/(t1-t0);alt=12+1500*(1-ei(f));ro=d*150*(1-f);z=lerp(1.25,1,f);ex='guau'
            if kk=='AR':
                # entra de pie, mira, se tumba y cae
                u=t-t0;f=eb(cl(u/.45));alt=lerp(1500,230,f);z=.86;g=cl((t-26.95)/.75);ro=(POS['mxAR'][1]-360)+0*g if False else lerp(POS['mxAR'][1],0,eio(g));ex='gafas' if t>26.0 else 'feliz';q=cl((t-27.6)/.45);alt=lerp(alt,12,ei(q));z=lerp(.86,1,q)
        else:
            u=t-t1;alt+=46*abs(math.sin(u*9))*math.exp(-u*6);zy=1-.07*math.exp(-u*9)*math.cos(u*30)
        if kk=='ES':ex='feliz' if t<5.9 else 'enfado'
        if kk=='ID':ex='guau' if t>8.6 else ex
        if kk=='GL' and t>12.75:ex='guau'
        if kk=='RU':ex='gafas' if t<18 else 'feliz'
        if kk=='AR' and t>=t1:ex='gafas' if t<31.6 else 'enfado'
        if kk=='GL' and 12.75<t<13.12:ro=6*math.sin(t*50);alt+=30*(t-12.75)/.37
        if t>t2:
            f=cl((t-t2)/.6);e=ei(f)
            if kk=='GL':x=1500*e;y=-500*e;ro=420*f;alt+=300*f
            elif kk=='RU':y=-2600*e;ro=-12*f
            else:x=d*1300*e;y=-260*math.sin(f*3.14);ro=d*200*f
        if kk=='ID' and t>9.4:x+=5*math.sin(t*55)
        P.dib(c,v,MXp['c'],pos,x,y,alt,ro,z,zy,a*(.93 if kk!='RU' else .9),ex,t,varas=True,mira=(0,.5) if ex!='guau' else (0,-.6));pz_=(p,P)
        if t<t2 and t>=t1:
            q=P.q
            if kk!='RU':
                # zona mojada y seca
                m=fz('moj');f=cl((t-t1-.05)/.25);c.drawPath(m,pt('#1477ff',(.42+.13*math.sin(t*9))*f));c.drawPath(m,pt('#9fd4ff',.95*f,w=5))
                e=pt('#ffffff',.85*f,w=5);e.setPathEffect(skia.DashPathEffect.Make([22,15],-t*50));c.drawPath(mx,e)
                salpica(c,v,t,None,q,150)
                if kk=='ID' or kk=='ES':
                    for i in range(26):
                        g=LLp[(i*7)%420];xx,yy=v.xy(*map(float,g));u=(t*1.6+i*.37)%1
                        if m.contains(float(xx),float(yy)):c.drawCircle(xx,yy-190*(1-u),9,pt('#58b6ff',.95));c.drawCircle(xx-3,yy-190*(1-u)-3,3,pt('#ffffff'))
            else:
                salpica(c,v,t,None,q,40,1-grande)
            # gotas que rebotan en el paraguas
            for i in range(0 if kk=='RU' and grande>.5 else 46):
                xx=b.left()-60+(b.width()+120)*GX[i,0];yy=b.top()-60+(b.height()+160)*GX[i,1];f=(t*3+GX[i,2])%1
                if q.contains(float(xx),float(yy)):
                    for s in(-1,0,1):c.drawCircle(xx+s*34*f,yy-44*math.sin(f*3.14)*(1 if s==0 else .7),5*(1-f)+1,pt('#eaf6ff',.95*(1-f)))
    for p in PA:
        if p[0]!='RU':x_,y_=v.xy(*MXp['c']);polvo(c,x_,y_,t-p[4],330)
    if act is None:salpica(c,v,t,None,None,150)
    # viento de Groenlandia
    for i in range(16):
        f=cl((t-12.55)/1.2)
        if 0<f<1:
            u=(f*2.2+GX[i,0]*1.1-.6);yy=560+GX[i,1]*800;x0=u*1300-200;c.drawLine(x0,yy+20*math.sin(u*5),x0+190+120*GX[i,2],yy+20*math.sin(u*5+.6),pt('#ffffff',.75*math.sin(f*3.14),w=7))
    lluvia(c,t,150,330,(.9 if act is None else .6)*(1-.6*grande))
    nubarron(c,t)
    # bocadillos
    gl=lambda s,a,b_,x,y,px,py,**k:bocadillo(c,s,x,y,px,py,min(cl((t-a)/.2),1),a=1-cl((t-b_+.12)/.12),**k) if a<=t<b_ else None
    gl('¡ME MOJO!',.0,3.2,760,cy-250,cx+r*1.3,cy-r*.9,tam=70);
    if pz_:
        X,Y_,R_=pz_[1].pc if pz_[1].pc else (540,960,60)
        q=lambda s,a,b_,dx=230,dy=-210,**k:gl(s,a,b_,X+dx,Y_+dy-R_*.6,X+R_*1.0,Y_-R_*.6,**k)
        kk=pz_[0][0]
        if kk=='ES':q('¡OYE, QUE|ABRIGO!',4.35,6.1)
        if kk=='ID':q('UY...|¡PERDÓN!',8.9,10.7,200,-240)
        if kk=='GL':q('¡ADIÓOOOS!',12.8,13.6,150,-210)
        if kk=='RU':q('¿ME HE|PASADO?',17.1,19.3,120,-290)
        if kk=='IN':q('¡YO CASI!',22.5,24.3,230,-250)
        if kk=='AR':q('¡PERMISO,|CHE!',25.75,27.0,290,40);q('¡DE NADA,|MÉXICO!',29.6,31.1,260,-300);q('¡ME CANSÉ!',32.55,33.6,240,-250)
    if act and act[0]=='AR':x_,y_=v.xy(-113.6,28.6);gl('¡GRACIAS!',30.4,31.9,x_+150,y_+330,x_,y_,tam=58)
    if act and act[0]=='ID':x_,y_=v.xy(-104.5,19.0);gl('¡SIGO MOJADO!',9.45,10.72,300,y_+165,x_,y_,tam=54)
    if grande>.3 and act:tit(c,'100 %... Y MEDIO PLANETA',540,470,84,BL,cl((t-17.0)/.25))
    # luz de relámpago
    for a_ in(.02,3.95,8.0,14.0,21.3,34.1):
        u=t-a_
        if 0<=u<.3:c.drawRect(skia.Rect.MakeWH(W,H),pt('#eaf4ff',.42*(1-u/.3)))
    vineta(c,W,H,.45);degrada(c,W,H,1180,1920,a=.5)
    # rótulos
    if t<3.25:tit(c,'LLUEVE SOBRE|*MÉXICO',540,250,168,BL,1,a=1-cl((t-3.05)/.2));tit(c,'¿QUÉ PAÍS LE SIRVE DE PARAGUAS?',540,600,92,BL,cl((t-1.7)/.25),a=1-cl((t-3.05)/.2))
    if t>DUR-.28:tit(c,'LLUEVE SOBRE|*MÉXICO',540,250,168,BL,cl((t-DUR+.28)/.26))
    for p in PA:
        kk,cc,nom,t0,t1,t2,pc,d=p;e=t2+.25 if kk!='AR' else DUR-.35
        if t0<=t<e:
            f=eo((t-t1-.1)/.7);n=pc*f if t<t2 else pc*(1-cl((t-t2)/.2));n=100. if kk=='RU' and t1+.7<t<t2 else n
            if kk=='AR' and t<t1:n=0
            ficha(c,cc,nom,'MÉXICO SECO',n,min(cl((t-t0)/.22),1)*(1-cl((t-e+.15)/.15)*.999),paleta(n),rr=max(0,math.sin(cl((t-t1-.8)/.25)*math.pi)))
            if kk=='RU' and t>18.3:sello(c,'¡ES UN TECHO!',540,520,112,t-19.35)
            if kk=='ES' and t>6.2:sello(c,'GORRA',760,560,120,t-6.75)
            if kk=='IN':sello(c,'¡CASI!',300,560,120,t-23.3,NA)
            if kk=='AR':
                sello(c,'EL MEJOR PARAGUAS',540,520,104,t-29.95 if t<33.6 else -1,'#12a150',-5)
                for i,(x_,y_,q_) in enumerate(((230,640,AM),(850,600,'#58d8ff'),(540,470,'#ff4f8b'))):fuegos_art(c,x_,y_,t-28.15-i*.25,230,q_,i)
    destello(c,W,H,t-28.05,.3,a=.6)
    VO.sub(c,t)
V=Corto('llueve_sobre_mexico',DUR,fr)
