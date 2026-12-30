from comun import *
import pickle,json
AQ=os.path.dirname(os.path.abspath(__file__))+'/'
Z=pickle.load(open(AQ+'zonas.pkl','rb'));POS=json.load(open(AQ+'pos.json'))
def ilaea(lo0,la0,x,y):
    R=6371.0072;p0=math.radians(la0);r=np.hypot(x,y)+1e-9;c=2*np.arcsin(np.clip(r/(2*R),0,1));la=np.arcsin(np.cos(c)*math.sin(p0)+y*np.sin(c)*math.cos(p0)/r);lo=math.radians(lo0)+np.arctan2(x*np.sin(c),r*math.cos(p0)*np.cos(c)-y*math.sin(p0)*np.sin(c));return np.stack([np.degrees(lo),np.degrees(la)],-1)
def sen(L):
    p=skia.Path()
    for q in L:p.addPoly([skia.Point(float(x),float(y)) for x,y in q],True)
    p.setFillType(skia.PathFillType.kEvenOdd);return p
class Pieza:
    """país a tamaño real que se coloca sobre otro (ang grados antihorario, dx,dy km respecto al centro del destino)"""
    G=15
    def __init__(s,k):
        d=pickle.load(open(AQ+f'piezas/{k}.pkl','rb'));s.__dict__.update(d);s.k=k;a=cv2.imread(AQ+f'piezas/{k}.webp');s.im=skia.Image.fromarray(np.ascontiguousarray(np.dstack([a,np.full(a.shape[:2],255,np.uint8)])),colorType=skia.kBGRA_8888_ColorType,copy=True).withDefaultMipmaps()
        s.pc=None;s.q=skia.Path()
        s.sh=s.im.makeShader(skia.TileMode.kClamp,skia.TileMode.kClamp,LIN);n=s.G;b=s.b;u=np.linspace(0,1,n);U,V=np.meshgrid(u,u);s.mal=np.stack([b[0]+(b[2]-b[0])*U.ravel(),b[3]-(b[3]-b[1])*V.ravel()],1);H_,W_=a.shape[:2]
        s.tex=[skia.Point(float(x*W_),float(y*H_)) for x,y in zip(U.ravel(),V.ravel())];s.idx=[i for r in range(n-1) for q in range(n-1) for i in(r*n+q,r*n+q+1,r*n+n+q,r*n+q+1,r*n+n+q+1,r*n+n+q)]
        r=max(s.R,key=len);r=s.R[0];ct=np.array(s.ct);d_=r-ct;th=np.arctan2(d_[:,1],d_[:,0]);di=np.hypot(*d_.T);s.va=[]
        for i in range(8):
            t=-np.pi+i*np.pi/4+.3;w=np.abs((th-t+np.pi)%(2*np.pi)-np.pi);c_=np.where(w<.2)[0]
            if len(c_):s.va.append(r[c_[di[c_].argmax()]])
    def proy(s,v,dest,ang,dx,dy,P):
        a=math.radians(ang);C,S=math.cos(a),math.sin(a);P=np.asarray(P,float);x=P[:,0]*C-P[:,1]*S+dx;y=P[:,0]*S+P[:,1]*C+dy;q=ilaea(*dest,x,y);return v.xyn(np.stack([q[:,0],np.clip(q[:,1],-80,83.5)],1))
    def dib(s,c,v,dest,pos=(0,0,0),sx=0,sy=0,alt=0,rot=0,z=1.,zy=1.,a=1.,ex='feliz',t=0,varas=False,mira=(0,.2),canto=20,cr=1.,sombra=True):
        ang,dx,dy=pos;f=lambda P:s.proy(v,dest,ang,dx,dy,P);C0=f([(s.R[0].min(0)+s.R[0].max(0))/2])[0];g=z*(1+alt/2600)
        def mm(X,Y_,g,r):m=skia.Matrix();m.setTranslate(float(X),float(Y_));m.preRotate(float(r));m.preScale(float(g),float(g*zy));m.preTranslate(float(-C0[0]),float(-C0[1]));return m
        p=sen([f(r) for r in s.R]);M=mm(C0[0]+sx,C0[1]+sy-alt,g,rot);q=skia.Path(p);q.transform(M);b=q.getBounds()
        if b.right()<-80 or b.left()>W+80 or b.bottom()<-120 or b.top()>H+120:return None
        if sombra:
            w=skia.Path(p);w.transform(mm(C0[0]+sx+alt*.10+8,C0[1]+sy+alt*.16+canto*.8+6,z,rot));c.drawPath(w,pt('#000000',.42*a/(1+alt/900),blur=9+alt*.05))
        co='#1b2430'
        for i in range(int(canto),0,-2):c.save();c.translate(0,i);c.drawPath(q,pt(mez(co,'#3b4b60',1-i/canto),a));c.restore()
        c.save();c.clipPath(q,skia.ClipOp.kIntersect,True);c.concat(M);vt=skia.Vertices(skia.Vertices.kTriangles_VertexMode,[skia.Point(float(x),float(y)) for x,y in f(s.mal)],s.tex,None,s.idx);pp=skia.Paint();pp.setShader(s.sh);pp.setAlphaf(a);c.drawVertices(vt,pp,BM.kSrcOver if False else BM.kModulate)
        if varas:
            ct=f([s.ct])[0];V_=f(s.va)
            for i in range(0,len(V_),2):
                A_,B_=V_[i],V_[(i+1)%len(V_)];k=skia.Path();E1=ct+(A_-ct)*3;E2=ct+(B_-ct)*3;k.moveTo(*map(float,ct));k.lineTo(*map(float,E1));k.lineTo(*map(float,E2));k.close();c.drawPath(k,pt('#000000',.13*a))
        c.restore()
        c.save();c.clipPath(q,skia.ClipOp.kIntersect,True);c.drawPath(q,pt('#ffffff',.35*a,w=22,bm=BM.kOverlay));c.restore()
        if varas:
            c.save();c.concat(M)
            for e in V_:
                m=(ct+e)/2+np.array([0,-6.]);k=skia.Path();k.moveTo(*map(float,ct));k.quadTo(*map(float,m),*map(float,e));c.drawPath(k,pt('#0a1420',.55*a,w=9));c.drawPath(k,pt('#f2f6ff',.95*a,w=4))
                c.drawCircle(*map(float,e),9,pt('#0a1420',a));c.drawCircle(*map(float,e),6,pt(AM,a))
            c.restore()
        c.drawPath(q,pt('#07131f',.9*a,w=9));c.drawPath(q,pt('#ffffff',a,w=4.5))
        w=lambda P:M.mapXY(*map(float,f([P])[0]))
        if varas:
            e=w(s.ct);c.drawLine(e.x(),e.y(),e.x(),e.y()-46,pt('#0a1420',a,w=17));c.drawLine(e.x(),e.y(),e.x(),e.y()-46,pt('#f2f6ff',a,w=9));c.drawCircle(e.x(),e.y()-50,14,pt('#0a1420',a));c.drawCircle(e.x(),e.y()-50,10,pt(RO,a))
        e=w(s.cara);u=f([s.cara,(s.cara[0]+s.rc,s.cara[1])]);r=cl(math.hypot(*(u[1]-u[0]))*g*.46,24,98)*cr;yy=e.y()+(12 if varas else 0)
        if ex:cara(c,e.x(),yy,r,t,ex,a,mira=mira,sem=hash(s.k[0])%7)
        s.pc=(e.x(),yy,r);s.q=q;return s.pc
def bocadillo(c,s,x,y,px,py,f,tam=50,col1='#ffffff',col2='#0b1a2b',a=1.):
    if f<=0 or a<=0:return
    z=eb(f);L=s.split('|');w=max(ancho(l,'M9',tam) for l in L)+tam*1.1;h=len(L)*tam*1.12+tam*.75;x=cl(x,w/2+24,W-w/2-24);c.save();c.translate(px,py);c.scale(z,z);c.translate(-px,-py)
    d=math.atan2(py-y,px-x);n=(-math.sin(d)*24,math.cos(d)*24);p=skia.Path();p.moveTo(x+n[0],y+n[1]);p.lineTo(px,py);p.lineTo(x-n[0],y-n[1]);p.close();R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-w/2,y-h/2,w,h),34,34);q=skia.Path();q.addRRect(R)
    for k in(p,q):c.drawPath(k,pt('#000000',a,w=13))
    for k in(p,q):c.drawPath(k,pt(col1,a))
    for i,l in enumerate(L):texto(c,l,x,y-h/2+tam*.375+tam*1.12*i+tam*.86,'M9',tam,col2,a,sombra=False)
    c.restore()
def nubarron(c,t,a=1.):
    R=rnd(60,9)
    for k,(co,y0,r0) in enumerate((('#1a2740',-30,150),('#33435f',-70,140))):
        for i in range(11):
            x=((R[i+k*11]*1500+t*(26+18*k))%1500)-200;c.drawCircle(x,y0+30*math.sin(t*.8+i)+R[i+30]*40,r0*(.7+.5*R[i+22]),pt(co,.62*a,blur=26))
class Voz:
    """une cortes de una toma y da palabras con su tiempo en el vídeo. cor: [(a,b,t0)] ; frases con signos"""
    def __init__(s,js,cor,frases):
        seg=json.load(open(AQ+js));P=[w for f in frases for w in f.split()];assert len(P)==len(seg),(len(P),len(seg));s.cor=cor;s.w=[]
        for w,g in zip(P,seg):
            for a,b,t in cor:
                if a-.12<=g['start']<b:s.w.append((w,t+max(0,g['start']-a),t+g['end']-a));break
            else:raise Exception((w,g))
        s.ch=[];q=[]
        for i,x in enumerate(s.w):
            q.append(x);n=s.w[i+1] if i+1<len(s.w) else None;l=sum(len(k[0])+1 for k in q)
            if n is None or n[1]-x[2]>.28 or l+len(n[0])>19 or x[0][-1] in '.!?…':s.ch.append(q);q=[]
    def sub(s,c,t,y=1452,tam=88):
        for i,q in enumerate(s.ch):
            fin=s.ch[i+1][0][1]-.02 if i+1<len(s.ch) else 1e9;fin=min(fin,q[-1][2]+.45)
            if q[0][1]-.04<=t<fin:
                T=' '.join(k[0] for k in q);tt=min(tam,tam*930/ancho(T,'M9',tam));sp=ancho(' ','M9',tt)*1.25;x=W/2-ancho(T,'M9',tt)/2-sp*.1*(len(q)-1);e=.86+.14*eb((t-q[0][1]+.04)/.16);c.save();c.translate(W/2,y);c.scale(e,e);c.translate(-W/2,-y)
                for j,(w,a,b) in enumerate(q):
                    on=t>=a-.02 and (j+1==len(q) or t<q[j+1][1]-.02);an=ancho(w,'M9',tt);c.save()
                    if on:g=1+.05*math.sin(cl((t-a)/.16)*math.pi);c.translate(x+an/2,y-tt*.3);c.scale(g,g);c.translate(-x-an/2,-y+tt*.3)
                    texto(c,w,x,y,'M9',tt,AM if on else BL,1,'l',borde='#06111d',bw=tt*.2);c.restore();x+=an+sp
                c.restore();return
def golpe(t,L,am=22):
    """temblor tras los impactos L=[(t,fuerza)]"""
    x=y=0.
    for a,k in L:
        u=t-a
        if 0<=u<.45:e=am*k*(1-u/.45)**2;x+=e*math.sin(u*75);y+=e*math.cos(u*61+.6)
    return x,y
def polvo(c,x,y,t,r=200,col_='#ffffff',n=18,sem=0):
    if not 0<=t<.6:return
    f=eo(t/.6);R=rnd(n*2,sem+5)
    for i in range(n):
        a=i/n*6.283+R[i];d=r*(.55+.6*R[n+i])*f;c.drawCircle(x+math.cos(a)*d,y+math.sin(a)*d*.55,(16+22*R[i])*(1-f*.6),pt(col_,.5*(1-f),blur=6))
    c.drawOval(skia.Rect.MakeXYWH(x-r*1.3*f,y-r*.72*f,r*2.6*f,r*1.44*f),pt('#ffffff',.8*(1-f),w=12*(1-f)+1))
def ficha(c,cc,nom,lab,val,f,color,y=250,rr=0):
    """marcador superior: bandera+nombre y número"""
    if f<=0:return
    z=eb(f);c.save();c.translate(W/2,y);c.scale(z,z);w=900;tn=min(66,66*395/ancho(nom,'M9',66));R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2,-92,w,184),40,40);c.save();c.translate(0,10);c.drawRRect(R,pt('#000000',.5,blur=14));c.restore();c.drawRRect(R,pt('#0b1a2b',.95));c.drawRRect(R,pt(color,1,w=7))
    ban(c,cc,-w/2+92,-24,118);texto(c,nom,-w/2+168,-2,'M9',tn,BL,1,'l',sombra=False);texto(c,lab,-w/2+34,66,'M9',42,'#9fb6cf',1,'l',sombra=False)
    n=f'{val:.0f} %';u=1+.12*rr;c.save();c.translate(w/2-34,46);c.scale(u,u);texto(c,n,0,0,'A',118,color,1,'r',borde='#06111d',bw=10,sombra=False);c.restore();c.restore()
class Corto:
    def __init__(s,nom,dur,f):s.nom,s.dur,s.N,s.f=nom,dur,round(dur*FPS),f;s.M=None
    def cuadro(s,i,a,S):
        if s.M is None:s.M=Mapa(W,H)
        c=S.getCanvas();c.resetMatrix();s.f(c,i/FPS,s.M);S.flushAndSubmit() if hasattr(S,'flushAndSubmit') else None;return a
    render=Vid.render;foto=Vid.foto
