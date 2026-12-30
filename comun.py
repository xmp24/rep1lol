import sys,os
for p in(os.path.join(os.path.dirname(os.path.abspath(__file__)),'plantilla_mapa'),'/home/claude/plantilla_mapa'):
    if os.path.isdir(p):sys.path.insert(0,p);break
from motor import *
import motor as MT
from shapely.geometry import box,Polygon,LineString,Point
from shapely.ops import unary_union
def _dec(b):
    a=cv2.imdecode(np.frombuffer(b,np.uint8),cv2.IMREAD_UNCHANGED)
    if a.ndim==2:a=cv2.cvtColor(a,cv2.COLOR_GRAY2BGRA)
    if a.shape[2]==3:a=np.dstack([a,np.full(a.shape[:2],255,np.uint8)])
    a=a.astype(np.float32);a[...,:3]*=a[...,3:]/255;return skia.Image.fromarray(np.ascontiguousarray(a.round().astype(np.uint8)),colorType=skia.kBGRA_8888_ColorType,copy=True).withDefaultMipmaps()
_im={}
def bandera(cc,px=640):
    if ('b',cc) not in _im:
        import cairosvg;_im['b',cc]=_dec(cairosvg.svg2png(url=MT.D+f'banderas/{cc}.svg',output_width=640))
    return _im['b',cc]
def icono(n,color='#ffffff',px=256):
    if (n,color) not in _im:
        import cairosvg
        if MT._IC is None:MT._IC=json.load(open(MT.D+'iconos.json'))['icons']
        _im[n,color]=_dec(cairosvg.svg2png(bytestring=('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">'+MT._IC[n]['body'].replace('currentColor',color)+'</svg>').encode(),output_width=256,output_height=256))
    return _im[n,color]
MT.icono=icono;MT.bandera=bandera
W,H,FPS=1080,1920,60;KW=2150
AM='#ffd23f';RO='#ff3b46';BL='#ffffff';VE='#2fd27a';AZ='#3aa0ff';NA='#ff8a2b';MO='#a566ff'
def Vi(k,dx=0,dy=0):
    v=Vista(W,H,*k,dx=dx,dy=dy);v.W=KW;return v
_pr={}
def pri(iso,n=1,caja=None):
    """parte principal de un país (n polígonos mayores, o lo que cae en caja)"""
    k=(iso,n,caja)
    if k not in _pr:
        g=pais(iso).g
        if caja:g=g.intersection(box(*caja))
        q=sorted(g.geoms if hasattr(g,'geoms') else [g],key=lambda z:-z.area)
        _pr[k]=Geo(unary_union(q[:n]) if n else g)
    return _pr[k]
def tit(c,s,x,y,tam,color=BL,f=1.,a=1.,ext=None,borde='#071320',rot=0,maxw=880,n='A'):
    """título grande con canto; f entrada con rebote. '|' separa líneas, '*' color"""
    if f<=0 or a<=0:return
    L=s.split('|');z=eb(f)
    for i,l in enumerate(L):
        cc=color
        if l.startswith('*'):l=l[1:];cc=AM
        t=min(tam,tam*maxw/max(1,ancho(l,n,tam)));c.save();c.translate(x,y+i*tam*1.12);c.rotate(rot);c.scale(z,z);texto(c,l,0,0,n,t,cc,a*min(1,f*3),borde=borde,bw=t*.17,extr=ext if ext is not None else t*.09,extc=borde);c.restore()
def sub(c,s,t,d,y=1405,tam=172):
    if t>=0:subtitulo(c,W,H,s,t,d,y=y,tam=tam,clave=AM,maxw=.86,n='M9')
_np=None
def nepal():
    global _np
    if _np is None:
        a=np.zeros((480,360,4),np.uint8);S=skia.Surface(a,colorType=skia.kBGRA_8888_ColorType);c=S.getCanvas();p=skia.Path();p.moveTo(18,30);p.lineTo(338,232);p.lineTo(170,232);p.lineTo(338,462);p.lineTo(18,462);p.close();c.drawPath(p,pt('#003893',w=32));c.drawPath(p,pt('#dc143c'))
        def est(x,y,R,r,n):
            q=skia.Path();q.addPoly([skia.Point(x+math.sin(i*math.pi/n)*(R if i%2==0 else r),y-math.cos(i*math.pi/n)*(R if i%2==0 else r)) for i in range(2*n)],True);c.drawPath(q,pt('#ffffff'))
        est(96,370,62,36,12);c.save();k=skia.Path();k.addCircle(96,150,52);c.clipPath(k,skia.ClipOp.kIntersect,True);k=skia.Path();k.addCircle(96,128,50);c.clipPath(k,skia.ClipOp.kDifference,True);c.drawRect(skia.Rect.MakeXYWH(0,80,220,150),pt('#ffffff'));c.restore();est(96,166,34,20,8);S.flushAndSubmit() if hasattr(S,'flushAndSubmit') else None;_np=skia.Image.fromarray(a,colorType=skia.kBGRA_8888_ColorType,copy=True).withDefaultMipmaps()
    return _np
def ban(c,iso,x,y,w,f=1.,a=1.,rot=0):
    if f<=0 or a<=0:return
    if iso=='np':return imagen(c,nepal(),x,y,w*.8*eb(f),a,rot,sombra=5)
    z=eb(f);im=bandera(iso);h=w*im.height()/im.width();c.save();c.translate(x,y);c.rotate(rot);c.scale(z,z);R=skia.Rect.MakeXYWH(-w/2,-h/2,w,h);c.save();c.translate(0,7);c.drawRect(R,pt('#000000',.55*a,blur=11));c.restore()
    p=skia.Paint(AntiAlias=True);p.setAlphaf(a);c.drawImageRect(im,R,LIN,p);c.drawRect(R,pt('#ffffff',a,w=5));c.restore()
def eti(c,s,x,y,f=1.,iso=None,tam=46,color=BL,a=1.,fondo='#0b1a2b',borde=None,punta=None):
    """etiqueta con bandera; punta=(x,y) dibuja varilla"""
    if f<=0 or a<=0:return
    z=eb(f);w=ancho(s,'M9',tam);fw=tam*1.5 if iso else 0;B=w+fw+(tam*.35 if iso else 0)+tam*.9;h=tam*1.65;x=cl(x,B/2+26,W-B/2-26)
    if punta:
        for cc,q in(('#000000',10),('#ffffff',5)):c.drawLine(x,y,lerp(x,punta[0],cl(f*1.6)),lerp(y,punta[1],cl(f*1.6)),pt(cc,(.5 if q==10 else 1)*a,w=q))
        c.drawCircle(*punta,11,pt('#ffffff',a));c.drawCircle(*punta,7,pt(borde or AM,a))
    c.save();c.translate(x,y);c.scale(z,z);R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-B/2,-h/2,B,h),h*.28,h*.28);c.save();c.translate(0,7);c.drawRRect(R,pt('#000000',.55*a,blur=11));c.restore();c.drawRRect(R,pt(fondo,.95*a));c.drawRRect(R,pt(borde or '#ffffff',a,w=4))
    if iso:ban(c,iso,-B/2+tam*.45+fw/2,0,fw,1,a)
    texto(c,s,B/2-tam*.45,tam*.36,'M9',tam,color,a,'r',sombra=False);c.restore()
def cara(c,x,y,r,t,ex='feliz',a=1.,mira=(0,0),sem=0):
    """ojos y boca sobre un país. r = medio ancho entre ojos"""
    if r<3 or a<=0:return
    y+=math.sin(t*3.1+sem)*r*.08;pa=((t*.9+.5+sem*.37)%3.1)<.11;er=r*.62
    c.saveLayerAlpha(None,int(255*cl(a))) if a<1 else c.save()
    dor=ex=='dormido'
    for s in(-1,1):
        X=x+s*r*.72
        if ex=='gafas':continue
        if pa or dor:
            p=skia.Path();p.moveTo(X-er*.8,y);p.quadTo(X,y+er*.7,X+er*.8,y);c.drawPath(p,pt('#0b0f14',w=max(3,r*.16)));continue
        e=er*(1.22 if ex=='guau' else 1);c.drawOval(skia.Rect.MakeXYWH(X-e,y-e*1.12,2*e,2.24*e),pt('#0b0f14'));e2=e*.86;c.drawOval(skia.Rect.MakeXYWH(X-e2,y-e2*1.14,2*e2,2.28*e2),pt('#ffffff'))
        px,py=X+mira[0]*e*.36+math.sin(t*1.3+sem)*e*.1,y+mira[1]*e*.36;q=e*(.36 if ex=='guau' else .5);c.drawCircle(px,py,q,pt('#0b0f14'));c.drawCircle(px-q*.32,py-q*.36,q*.32,pt('#ffffff'))
        if ex=='enfado':
            p=skia.Path();p.moveTo(X-s*e*1.1,y-e*.55);p.lineTo(X+s*e*1.1,y-e*1.5);c.drawPath(p,pt('#0b0f14',w=max(4,r*.24)))
    if ex=='gafas':
        for s in(-1,1):c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x+s*r*.76-er*.98,y-er*.62,er*1.96,er*1.35),er*.4,er*.4),pt('#0b0f14'));c.drawLine(x+s*r*.76-er*.5,y+er*.3,x+s*r*.76,y-er*.35,pt('#ffffff',.75,w=max(2,r*.12)))
        c.drawLine(x-r*1.4,y-er*.4,x+r*1.4,y-er*.4,pt('#0b0f14',w=max(4,r*.18)))
    by=y+r*1.12;p=skia.Path()
    if ex in('feliz',):
        p.moveTo(x-r*.62,by-r*.12);p.quadTo(x,by+r*.95,x+r*.62,by-r*.12);p.close();c.drawPath(p,pt('#0b0f14',w=max(3,r*.14)));c.drawPath(p,pt('#7a1420'));c.save();c.clipPath(p,skia.ClipOp.kIntersect,True);c.drawCircle(x,by+r*.62,r*.34,pt('#ff7a8a'));c.restore()
    elif ex=='guau':c.drawOval(skia.Rect.MakeXYWH(x-r*.3,by-r*.1,r*.6,r*.78),pt('#0b0f14'))
    elif ex=='enfado':p.moveTo(x-r*.45,by+r*.3);p.quadTo(x,by-r*.15,x+r*.45,by+r*.3);c.drawPath(p,pt('#0b0f14',w=max(3,r*.17)))
    elif dor:c.drawOval(skia.Rect.MakeXYWH(x-r*.16,by-r*.1,r*.32,r*.36*(1+.3*math.sin(t*2.4))),pt('#0b0f14'))
    else:p.moveTo(x-r*.5,by);p.quadTo(x+r*.1,by+r*.42,x+r*.55,by-r*.12);c.drawPath(p,pt('#0b0f14',w=max(3,r*.17)))
    if dor:
        for i in range(3):
            f=(t*.45+i/3)%1;texto(c,'Z',x+r*1.3+f*r*1.1+math.sin(f*6)*r*.15,y-r*.6-f*r*2.1,'M9',r*(.5+f*.6),'#ffffff',math.sin(f*3.14),borde='#0b0f14')
    c.restore()
def carap(c,v,iso_o_ll,r,t,ex='feliz',a=1.,**k):
    x,y=v.xy(*iso_o_ll);cara(c,x,y,r,t,ex,a,**k)
def sello(c,s,x,y,tam,t,color=RO,rot=-9):
    """sello que cae con golpe (t s desde que empieza a caer; golpea en .12)"""
    if t<0:return
    f=cl(t/.12);z=lerp(2.6,1,ei(f));a=cl(t/.07);w=ancho(s,'A',tam);tam=min(tam,tam*900/w);w=ancho(s,'A',tam);c.save();c.translate(x,y);c.rotate(rot);c.scale(z,z);R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2-34,-tam*.72,w+68,tam*1.3),18,18);c.drawRRect(R,pt('#ffffff',.93*a));c.drawRRect(R,pt(color,a,w=11));texto(c,s,0,tam*.33,'A',tam,color,a,sombra=False);c.restore()
def aspa(c,x,y,r,f,color=RO,w=26):
    if f<=0:return
    for i,(s,g) in enumerate(((1,cl(f*2)),(-1,cl(f*2-1)))):
        if g>0:
            for cc,q in(('#ffffff',w*1.6),(color,w)):c.drawLine(x-s*r,y-r,x-s*r+2*s*r*g,y-r+2*r*g,pt(cc,w=q))
def flecha(c,x0,y0,x1,y1,f,color=AM,w=20):
    if f<=0:return
    g=eo(f);X,Y_=lerp(x0,x1,g),lerp(y0,y1,g);an=math.atan2(y1-y0,x1-x0);p=skia.Path();h=w*2.3;p.moveTo(X,Y_);p.lineTo(X+math.cos(an+2.5)*h,Y_+math.sin(an+2.5)*h);p.lineTo(X+math.cos(an-2.5)*h,Y_+math.sin(an-2.5)*h);p.close();e=(X-math.cos(an)*h*.6,Y_-math.sin(an)*h*.6)
    for cc,q in(('#08131f',w*1.5),(color,w)):
        c.drawLine(x0,y0,*e,pt(cc,w=q));c.drawPath(p,pt(cc,w=q*.55));c.drawPath(p,pt(cc))
def ico(c,n,x,y,w,f=1.,color=BL,rot=0,flip=False,a=1.):
    if f<=0:return
    z=eb(f)
    for dx,dy in((-4,0),(4,0),(0,-4),(0,4)):imagen(c,icono(n,'#07131f'),x+dx,y+dy,w*z,a,rot,flip)
    imagen(c,icono(n,color),x,y,w*z,a,rot,flip)
def gc(a,b,n=200):
    """círculo máximo a->b (lon,lat)"""
    v=lambda p:np.array([math.cos(math.radians(p[1]))*math.cos(math.radians(p[0])),math.cos(math.radians(p[1]))*math.sin(math.radians(p[0])),math.sin(math.radians(p[1]))]);A,B=v(a),v(b);w=math.acos(np.clip(A@B,-1,1));t=np.linspace(0,1,n)[:,None];Q=(np.sin((1-t)*w)*A+np.sin(t*w)*B)/math.sin(w);return np.stack([np.degrees(np.unwrap(np.arctan2(Q[:,1],Q[:,0]))),np.degrees(np.arcsin(Q[:,2]))],1)
def circ(lon,lat,km,n=180):
    d=km/6371;la=math.radians(lat);lo=math.radians(lon);t=np.linspace(0,2*np.pi,n);y=np.arcsin(math.sin(la)*math.cos(d)+math.cos(la)*math.sin(d)*np.cos(t));x=lo+np.arctan2(np.sin(t)*math.sin(d)*math.cos(la),math.cos(d)-math.sin(la)*np.sin(y));return np.stack([np.degrees(x),np.degrees(y)],1)
def lin_globo(c,G,L,f,color=RO,w=10,glow=.8,atras=.0):
    """línea lon/lat sobre el globo; solo la cara visible"""
    n=max(2,int(len(L)*cl(f)));x,y,z=G.rot(L[:n]);P=np.stack([G.X+x*G.R,G.Yc-y*G.R],1);i=0
    while i<n:
        if z[i]>0:
            j=i
            while j<n and z[j]>0:j+=1
            if j-i>1:linea(c,P[i:j],1,color,w,glow)
            i=j
        else:i+=1
    return P[n-1],z[n-1]
def borde_mapa(c,v):
    if v.w>130:return
    c.save();c.concat(v.m)
    for a,b in((56.,75.6),(-131.,-139.7)):
        if v.vb[1]<max(a,b)+99 and (v.vb[3]>a if b>a else v.vb[1]<a):
            p=skia.Paint();p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,a),skia.Point(0,b)],[col('#0b3047',0),col('#0b3047',1)]));c.drawRect(skia.Rect.MakeLTRB(v.vb[0]-5,min(a,b),v.vb[2]+5,max(a,b)+(99 if b>a else 0)) if b>a else skia.Rect.MakeLTRB(v.vb[0]-5,b-99,v.vb[2]+5,a),p)
    c.restore()
# ---------- montaje
class Esc:
    """dur, texto(s), camara [[dt,lon,lat,w,tilt,rot[,modo]]...] o None, dib(c,v,t,d), corte: entra con latigazo; ef: [(dt,sonido,dB)]"""
    def __init__(s,dur,cam=None,dib=None,txt=None,corte=False,ef=(),fil=None,y=1490,tam=172,fondo=None):s.__dict__.update(dur=dur,cam=cam,dib=dib,txt=txt,corte=corte,ef=list(ef),fil=fil,y=y,tam=tam,fondo=fondo)
class Vid:
    def __init__(s,nom,E,mus,desde=0):
        s.nom,s.E,s.mus,s.desde=nom,E,mus,desde;t=0;s.K=[[]]
        for e in E:
            e.t0=t
            if e.cam:
                if e.corte and s.K[-1]:s.K.append([])
                for k in e.cam:s.K[-1].append([t+k[0],*k[1:]])
                e.k=len(s.K)-1
            else:
                e.k=None
                if s.K[-1]:s.K.append([])
            t+=e.dur
        s.dur=t;s.N=round(t*FPS);s.M=None
    def escena(s,t):
        for e in s.E:
            if t<e.t0+e.dur-1e-6:return e
        return s.E[-1]
    def cam(s,e,t):
        k=camara(s.K[e.k],t);w=k[2];return [k[0]+w*.006*math.sin(t*.9),inv(Y(k[1])+w*.006*math.cos(t*.7)),w,k[3]+.8*math.sin(t*.6),k[4]+.7*math.sin(t*.5)]
    def cuadro(s,i,a,S):
        if s.M is None:s.M=Mapa(W,H)
        c=S.getCanvas();t=i/FPS;e=s.escena(t);u=t-e.t0;c.resetMatrix();v=None;c.save()
        if e.k is not None:
            v=Vi(s.cam(e,t));s.M.fondo(c,v,e.fil(u) if e.fil else None);borde_mapa(c,v)
        elif e.fondo:v=e.fondo(c,u)
        else:c.clear(col('#050b14'))
        if v is not None and e.k is not None and 42<v.w<130:nubes(c,v,t,.13*cl((v.w-42)/25))
        if e.dib:e.dib(c,v,u,e.dur)
        c.restore();vineta(c,W,H,.42)
        degrada(c,W,H,1130,1920,a=.55)
        T=e.txt if isinstance(e.txt,list) else [(0.05,e.dur-.05,e.txt)] if e.txt else []
        for a0,a1,x in T:
            if a0<=u<a1:sub(c,x,u-a0,a1-a0,e.y,e.tam)
        S.flushAndSubmit() if hasattr(S,'flushAndSubmit') else None
        o=a
        for q in s.E:
            if q.corte and abs(t-q.t0)<.13:
                f=1-abs(t-q.t0)/.13;o=barrido(a[...,:4].copy(),260*f*f+1)
        return o
    def render(s,f0,f1,out):
        a,S=lienzo(W,H)
        with Video(out,W,H,FPS,19,'veryfast') as Vv:
            for i in range(f0,f1):Vv.pon(s.cuadro(i,a,S))
    def foto(s,ts,out,cols=6,esc=.34):
        a,S=lienzo(W,H);L=[]
        for t in ts:
            q=cv2.resize(s.cuadro(round(t*FPS),a,S)[...,:3],None,fx=esc,fy=esc,interpolation=cv2.INTER_AREA).copy();cv2.putText(q,f'{t:.1f}',(4,16),0,.5,(0,255,255),1);L.append(q)
        while len(L)%cols:L.append(L[0]*0)
        cv2.imwrite(out,np.vstack([np.hstack(L[i:i+cols]) for i in range(0,len(L),cols)]),[1,88])
paises().update(pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'extra.pkl'),'rb')))
def gcl(a,b,n=600):
    """a->b por el lado LARGO del círculo máximo; devuelve lon/lat (lon desenrollada) y km"""
    v=lambda p:np.array([math.cos(math.radians(p[1]))*math.cos(math.radians(p[0])),math.cos(math.radians(p[1]))*math.sin(math.radians(p[0])),math.sin(math.radians(p[1]))]);A,B=v(a),v(b);k=np.cross(A,B);k/=np.linalg.norm(k);w=2*math.pi-math.acos(A@B);t=-np.linspace(0,w,n)[:,None];Q=A*np.cos(t)+np.cross(k,A)*np.sin(t);return np.stack([np.degrees(np.unwrap(np.arctan2(Q[:,1],Q[:,0]))),np.degrees(np.arcsin(Q[:,2]))],1),w*6371
