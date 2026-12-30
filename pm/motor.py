"""motor.py: mapa satélite animado por eventos (skia, CPU). Ver README.md"""
import skia,numpy as np,cv2,json,math,os,pickle,io
D=os.path.dirname(os.path.abspath(__file__))+'/datos/'
merc=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(max(-85,min(85,la)))/2)))
Y=lambda la:-merc(la)
def YA(la):return -np.degrees(np.log(np.tan(np.pi/4+np.radians(np.clip(la,-85,85))/2)))
def inv(y):return math.degrees(2*math.atan(math.exp(math.radians(-y)))-math.pi/2)
cl=lambda x,a=0.,b=1.:a if x<a else b if x>b else x
def ss(x):x=cl(x);return x*x*(3-2*x)
def eo(x):x=cl(x);return 1-(1-x)**3
def ei(x):x=cl(x);return x**3
def eio(x):x=cl(x);return 4*x**3 if x<.5 else 1-(-2*x+2)**3/2
def eb(x,k=1.70158):x=cl(x);return 1+(k+1)*(x-1)**3+k*(x-1)**2
def lerp(a,b,t):return a+(b-a)*t
def env(t,a,b,i=.35,o=.35):
    """0..1 de presencia entre a y b"""
    return min(eo((t-a)/i) if i else float(t>=a),1-ei((t-b+o)/o) if o else float(t<b)) if a<=t<b else 0.
def col(c,a=1.):
    if isinstance(c,str):c=c.lstrip('#');r,g,b=int(c[0:2],16),int(c[2:4],16),int(c[4:6],16)
    else:r,g,b=c[:3]
    return skia.Color(r,g,b,int(cl(a)*255))
def mez(a,b,t):
    A=[int(a.lstrip('#')[i:i+2],16) for i in(0,2,4)];B=[int(b.lstrip('#')[i:i+2],16) for i in(0,2,4)]
    return '#%02x%02x%02x'%tuple(int(lerp(x,y,cl(t))) for x,y in zip(A,B))
BM=skia.BlendMode;LIN=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear);CUB=skia.SamplingOptions(skia.CubicResampler.Mitchell())
_F={};_T={}
def fuente(n,tam):
    k=(n,round(tam*4))
    if k not in _F:
        if n not in _T:
            f={'A':'Anton-Regular','B':'ArchivoBlack-Regular','M6':'M600','M8':'M800','M9':'M900','Mi':'M700i'}[n];_T[n]=skia.Typeface.MakeFromFile(D+'fuentes/'+f+'.ttf')
        f=skia.Font(_T[n],tam);f.setSubpixel(True);f.setEdging(skia.Font.Edging.kAntiAlias);_F[k]=f
    return _F[k]
def ancho(s,n,tam):return fuente(n,tam).measureText(s)
def pt(c=None,a=1.,**k):
    p=skia.Paint(AntiAlias=True)
    if c is not None:p.setColor(col(c,a))
    if 'w' in k:p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(k['w']);p.setStrokeJoin(skia.Paint.kRound_Join);p.setStrokeCap(skia.Paint.kRound_Cap)
    if 'bm' in k:p.setBlendMode(k['bm'])
    if 'blur' in k and k['blur']>0:p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,k['blur']))
    return p
def texto(c,s,x,y,n='M8',tam=40,color='#ffffff',a=1.,al='c',borde=None,bw=None,sombra=True,extr=0,extc='#10243c'):
    """texto plano con borde/sombra/extrusión. al: l c r"""
    if a<=0:return 0
    f=fuente(n,tam);w=f.measureText(s);x0=x-(w/2 if al=='c' else w if al=='r' else 0);b=skia.TextBlob.MakeFromString(s,f)
    if not b:return 0
    if sombra:c.drawTextBlob(b,x0,y+tam*.05,pt('#000000',.55*a,blur=tam*.09))
    for i in range(int(extr),0,-1):c.drawTextBlob(b,x0,y+i,pt(extc,a))
    if borde:c.drawTextBlob(b,x0,y,pt(borde,a,w=bw or tam*.14))
    c.drawTextBlob(b,x0,y,pt(color,a));return w
_IC=None;_ic={}
def _png(b):
    """PNG -> skia.Image con copia propia (MakeFromEncoded perdía la memoria y dejaba iconos negros o vacíos)"""
    a=cv2.imdecode(np.frombuffer(b,np.uint8),cv2.IMREAD_UNCHANGED)
    if a.shape[2]==3:a=np.dstack([a,np.full(a.shape[:2],255,np.uint8)])
    return skia.Image.fromarray(np.ascontiguousarray(a),colorType=skia.kBGRA_8888_ColorType,copy=True).withDefaultMipmaps()
def icono(n,color='#ffffff',px=256):
    """icono de game-icons.net (CC BY 3.0) teñido -> skia.Image"""
    global _IC
    k=(n,color,px)
    if k not in _ic:
        if _IC is None:_IC=json.load(open(D+'iconos.json'))['icons']
        import cairosvg
        q=cairosvg.svg2png(bytestring=('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">'+_IC[n]['body'].replace('currentColor',color)+'</svg>').encode(),output_width=px,output_height=px)
        _ic[k]=_png(q)
    return _ic[k]
def bandera(cc,px=640):
    k=('fl',cc,px)
    if k not in _ic:
        import cairosvg
        _ic[k]=_png(cairosvg.svg2png(url=D+f'banderas/{cc}.svg',output_width=px))
    return _ic[k]
def imagen(c,im,x,y,w,a=1.,rot=0,flip=False,sombra=0,bm=None):
    """dibuja im centrada en x,y con ancho w"""
    h=w*im.height()/im.width();c.save();c.translate(x,y);c.rotate(rot)
    if flip:c.scale(-1,1)
    R=skia.Rect.MakeXYWH(-w/2,-h/2,w,h)
    if sombra:
        p=skia.Paint(AntiAlias=True);p.setColorFilter(skia.ColorFilters.Blend(col('#000000',.5*a),BM.kSrcIn));p.setImageFilter(skia.ImageFilters.Blur(sombra,sombra));c.save();c.translate(0,sombra*1.2);c.drawImageRect(im,R,LIN,p);c.restore()
    p=skia.Paint(AntiAlias=True);p.setAlphaf(cl(a))
    if bm:p.setBlendMode(bm)
    c.drawImageRect(im,R,LIN,p);c.restore()
# ---------- geometría
def senda(polys,tol=0):
    """lista de shapely -> skia.Path en coordenadas de mundo (y=-merc)"""
    p=skia.Path()
    for g in(polys if isinstance(polys,(list,tuple)) else [polys]):
        if tol:g=g.simplify(tol)
        for q in(g.geoms if hasattr(g,'geoms') else [g]):
            if q.is_empty or q.geom_type!='Polygon':continue
            for r in[q.exterior,*q.interiors]:
                a=np.array(r.coords)[:,:2];a[:,1]=YA(a[:,1]);p.addPoly([skia.Point(float(x),float(y)) for x,y in a],True)
    p.setFillType(skia.PathFillType.kEvenOdd);return p
class Geo:
    """un territorio: self.g (shapely) + sendas con 3 niveles de detalle"""
    def __init__(s,g,nombre=''):
        from shapely.ops import unary_union
        s.g=unary_union(g) if isinstance(g,(list,tuple)) else g;s.n=nombre;s._p={}
        b=s.g.bounds;s.box=(b[0],Y(b[3]),b[2],Y(b[1]))
        q=max(s.g.geoms,key=lambda k:k.area) if hasattr(s.g,'geoms') else s.g;s.c=(q.representative_point().x,q.representative_point().y) if not q.contains(q.centroid) else (q.centroid.x,q.centroid.y)
    def p(s,esc):
        t=.0 if esc>330 else .004 if esc>90 else .018 if esc>28 else .05
        if t not in s._p:s._p[t]=senda(s.g,t)
        return s._p[t]
_paises=None
def paises():
    """dict ISO_A2_EH -> feature Natural Earth 10m"""
    global _paises
    if _paises is None:
        f=D+'paises.pkl'
        _paises=pickle.load(open(f,'rb'))
    return _paises
_gp={}
def pais(*iso):
    if iso not in _gp:_gp[iso]=Geo([paises()[i]['g'] for i in iso],paises()[iso[0]]['n'])
    return _gp[iso]
_h=None
def historia(fecha):
    """entidades de EE. UU. vigentes en AAAAMMDD: lista de dict con Geo en 'G'"""
    global _h
    if _h is None:_h=pickle.load(open(D+'hist.pkl','rb'))
    r=[x for x in _h if x['a']<=fecha<=x['b']]
    for x in r:
        if 'G' not in x:x['G']=Geo(x['g'],x['n'])
    return r
# ---------- cámara y lienzo
class Vista:
    """proyección mundo->pantalla de un fotograma"""
    def __init__(s,W,H,lon,lat,w,tilt=0,rot=0,dx=0,dy=0):
        s.W,s.H,s.lon,s.lat,s.w,s.tilt,s.rot=W,H,lon,lat,w,tilt,rot
        s.s=W/w;s.cx,s.cy=lon,Y(lat);t=math.radians(tilt);r=math.radians(rot);f=1.6*H;S,C=math.sin(t),math.cos(t)
        A=np.array([[s.s,0,-s.cx*s.s],[0,s.s,-s.cy*s.s],[0,0,1]]);R=np.array([[math.cos(r),-math.sin(r),0],[math.sin(r),math.cos(r),0],[0,0,1]])
        P=np.array([[1,0,0],[0,C,0],[0,-S/f,1]]);T=np.array([[1,0,W/2+dx],[0,1,H/2+dy],[0,0,1]]);s.M=T@P@R@A;s.I=np.linalg.inv(s.M)
        m=s.M;s.m=skia.Matrix.MakeAll(*[float(x) for x in m.ravel()])
        q=[s.mundo(x,y) for x,y in((0,0),(W,0),(W,H),(0,H))];s.vb=(min(p[0] for p in q),min(p[1] for p in q),max(p[0] for p in q),max(p[1] for p in q))
    def mundo(s,x,y):v=s.I@np.array([x,y,1.]);return v[0]/v[2],v[1]/v[2]
    def xy(s,lon,lat):v=s.M@np.array([lon,Y(lat),1.]);return v[0]/v[2],v[1]/v[2]
    def xyn(s,L):
        L=np.asarray(L,float);v=np.stack([L[:,0],YA(L[:,1]),np.ones(len(L))])
        v=s.M@v;return (v[:2]/v[2]).T
    def esc(s,lon,lat):
        """px por grado en ese punto"""
        a=s.xy(lon-.01,lat);b=s.xy(lon+.01,lat);return math.hypot(b[0]-a[0],b[1]-a[1])/.02
    def ve(s,box,m=.0):return not(box[2]<s.vb[0]-m or box[0]>s.vb[2]+m or box[3]<s.vb[1]-m or box[1]>s.vb[3]+m)
class Capa:
    def __init__(s,nom,J):s.__dict__.update(J[nom]);s.nom=nom;s._i=None;s.fx=min(s.x1-s.x0,s.y1-s.y0)*(.05 if s.ppd<300 else .2)*1.03
    @property
    def im(s):
        if s._i is None:
            a=cv2.imread(D+s.nom+'.jpg',cv2.IMREAD_REDUCED_COLOR_2 if s.nom=='mundo' and os.environ.get('LIGERO') else cv2.IMREAD_COLOR);h,w=a.shape[:2];al=np.full((h,w),255,np.uint8)
            if s.nom!='mundo':
                n=int(min(h,w)*(.05 if s.ppd<300 else .2));r=np.clip(np.arange(w)/n,0,1);r=np.minimum(r,r[::-1]);q=np.clip(np.arange(h)/n,0,1);q=np.minimum(q,q[::-1]);r,q=[z*z*(3-2*z) for z in(r,q)]
                al=(np.outer(q,r)*255).astype(np.uint8)
            b=np.dstack([a,al]);del a
            s._i=skia.Image.fromarray(b,colorType=skia.kBGRA_8888_ColorType,copy=True).withDefaultMipmaps()
        return s._i
class Mapa:
    """capas de satélite con cambio de nivel suave según el zoom"""
    def __init__(s,W=2560,H=1440):s.W,s.H=W,H;s.recarga()
    def recarga(s):
        J=json.load(open(D+'capas.json'));s.cap=sorted((Capa(n,J) for n in J),key=lambda c:c.ppd)
    def fondo(s,c,v,filtro=None):
        c.clear(col('#0b3047'));c.save();c.concat(v.m)
        U=[k for k in s.cap if v.ve((k.x0,k.y0,k.x1,k.y1))]
        base=[k for k in U if k.ppd<=v.s*1.001 or k is s.cap[0]]
        for i,k in enumerate(U):
            pr=max([z.ppd for z in U if z.ppd<k.ppd] or [0]);a=1. if pr==0 else ss((v.s/pr-.75)/.45)
            if a<=0.01:continue
            # si una capa más fina ya lo tapa todo, saltar
            if any(z.ppd>k.ppd and z.x0+z.fx<v.vb[0] and z.x1-z.fx>v.vb[2] and z.y0+z.fx<v.vb[1] and z.y1-z.fx>v.vb[3] and v.s/k.ppd>1.25 for z in U):continue
            im=k.im;ex=(k.x1-k.x0)/im.width();ey=(k.y1-k.y0)/im.height();p=skia.Paint();p.setAlphaf(a)
            if filtro:p.setColorFilter(filtro)
            for off in((0,360,-360) if k.nom=='mundo' else (0,)):
                if k.x1+off<v.vb[0] or k.x0+off>v.vb[2]:continue
                b0=max(0,int((v.vb[0]-k.x0-off)/ex)-4);b1=min(im.width(),int((v.vb[2]-k.x0-off)/ex)+5);q0=max(0,int((v.vb[1]-k.y0)/ey)-4);q1=min(im.height(),int((v.vb[3]-k.y0)/ey)+5)
                if b1<=b0 or q1<=q0:continue
                sr=skia.Rect.MakeLTRB(b0,q0,b1,q1);ds=skia.Rect.MakeLTRB(k.x0+off+b0*ex,k.y0+q0*ey,k.x0+off+b1*ex,k.y0+q1*ey)
                c.drawImageRect(im,sr,ds,CUB if v.s>k.ppd*1.15 and v.tilt<1 else LIN,p,skia.Canvas.kFast_SrcRectConstraint)
        c.restore()
# ---------- suelo cercano: textura nítida a cualquier zoom + ríos vectoriales
_tx={}
def _textura(n,mip=0):
    """RGBA->BGRA premultiplicada, con niveles de detalle"""
    if (n,0) not in _tx:
        from PIL import Image as _I
        a=np.array(_I.open(D+f'tx_{n}.webp').convert('RGBA'));al=a[...,3:].astype(np.uint16);p=(a[...,:3][...,::-1]*al//255).astype(np.uint8);b=np.dstack([p,a[...,3]])
        for k in range(4):_tx[n,k]=np.ascontiguousarray(b);b=cv2.resize(b,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
    return _tx[n,mip]
_mk={}
def _mascara(n):
    if n not in _mk:_mk[n]=cv2.imread(D+n+'_m.png',cv2.IMREAD_GRAYSCALE)
    return _mk[n]
def _malla(v):
    """coordenadas de mundo de cada píxel, relativas al centro (float32)"""
    I=v.I;x=np.arange(v.W,dtype=np.float32)+.5;y=(np.arange(v.H,dtype=np.float32)+.5)[:,None];I=I/I[2,2];J=I.copy();J[0]-=v.cx*I[2];J[1]-=v.cy*I[2]
    d=(J[2,0]*x+J[2,1]*y+J[2,2]).astype(np.float32);return ((J[0,0]*x+J[0,1]*y+J[0,2])/d).astype(np.float32),((J[1,0]*x+J[1,1]*y+J[1,2])/d).astype(np.float32)
def _tesela(g,v,n,px=1.,giro=14,mv=0.,nivel=None):
    """textura n en el nivel de detalle que toca (px: tamaño en pantalla) -> BGRA premultiplicada"""
    lv=math.floor(math.log2(v.s/px)+.5);lv=lv if nivel is None else max(lv-1,min(lv+1,nivel-(0 if px<2 else 1)));r=math.radians(giro);C,S_=math.cos(r),math.sin(r);e=2.**lv;N=2048;ox,oy=v.cx+(lv*37%11)*.013,v.cy+(lv*53%13)*.017
    mip=2 if v.s/e<.36 else 1 if v.s/e<.66 else 0;q=1/2**mip;T=_textura(n,mip);A=((ox*C+oy*S_)*e+mv)%N;B=((-ox*S_+oy*C)*e)%N
    return cv2.remap(T,((g[0]*C+g[1]*S_)*e+A)*q-.5,((-g[0]*S_+g[1]*C)*e+B)*q-.5,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
_ri=None
def _rios():
    global _ri
    if _ri is None:_ri=pickle.load(open(D+'rios.pkl','rb')) if os.path.exists(D+'rios.pkl') else []
    return _ri
def suelo(c,v,mapa,tipo='bosque',a=1.,filtro=None,t=0.,nieve=0.,px=1.,rios=True,mar=True,nivel=None):
    """suelo nítido para planos de menos de ~11 grados. tipo: bosque campos pinos prado desierto (o lista [(tipo,peso)])"""
    if isinstance(v,Globo):return
    a*=ss((11-v.w)/4)
    if a<=0.01:return
    U=[k for k in mapa.cap if k.ppd>300 and v.ve((k.x0,k.y0,k.x1,k.y1)) and os.path.exists(D+k.nom+'_m.png')]
    if not U and not os.path.exists(D+'usa_m.png'):return
    P0=skia.Paint();P0.setAlphaf(a)
    if filtro:P0.setColorFilter(filtro)
    g=_malla(v);M8=None
    for z in [q for q in mapa.cap if q.nom=='usa' and q.x0+1<v.cx<q.x1-1 and q.y0+1<v.cy<q.y1-1.3]+U:
        im=_mascara(z.nom);k=im.shape[1]/(z.x1-z.x0);mx=(g[0]+(v.cx-z.x0))*k-.5;my=(g[1]+(v.cy-z.y0))*k-.5
        if M8 is None and z.nom!='usa':M8=np.zeros((v.H,v.W),np.uint8)
        if M8 is None:M8=cv2.remap(im,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        else:cv2.copyTo(cv2.remap(im,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),cv2.inRange(mx,1,im.shape[1]-2)&cv2.inRange(my,1,im.shape[0]-2),M8)
    if M8 is None:return
    M8=np.clip((M8.astype(np.int16)-128)*8//5+128,0,255).astype(np.uint8)
    L=None
    for n,w in([(tipo,1.)] if isinstance(tipo,str) else tipo):
        T=_tesela(g,v,n,px,nivel=nivel)
        if nieve:
            k_=np.array([235,240,244,255],np.float32)*(.80*nieve);T=T.astype(np.float32);T=T+k_*(1-T[...,3:]/255);T=np.clip(T*(1-.16*nieve)+np.array([250,244,236,255])*.16*nieve,0,255).astype(np.uint8)
        if w<1:T=cv2.convertScaleAbs(T,alpha=w)
        L=T if L is None else cv2.add(T,cv2.multiply(L,cv2.merge([255-T[...,3]]*4),scale=1/255))
    M4=cv2.merge([M8]*4);L=cv2.multiply(L,M4,scale=1/255)
    if mar:L=cv2.add(L,cv2.multiply(cv2.convertScaleAbs(_tesela(g,v,'agua',2.2,0,t*26,nivel),alpha=.22),255-M4,scale=1/255))
    P0.setAlphaf(a);c.drawImage(skia.Image.fromarray(np.ascontiguousarray(L),colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType,copy=True),0,0,skia.SamplingOptions(),P0)
    if rios:
        c.save();c.concat(v.m);K=v.W/2560/v.s
        if filtro:q0=skia.Paint();q0.setColorFilter(filtro);c.saveLayer(None,q0)
        for bx,L,an in _rios():
            if not v.ve(bx):continue
            g=v.w*.12;d=np.flatnonzero((L[:,0]>v.vb[0]-g)&(L[:,0]<v.vb[2]+g)&(L[:,1]>v.vb[1]-g)&(L[:,1]<v.vb[3]+g))
            if not len(d):continue
            w=max(4.5*K,min(an*1.15,v.w*.016+an*.35));I='#dfe9f2' if nieve else None;P_=[]
            for h in np.split(d,np.flatnonzero(np.diff(d)>1)+1):
                h=L[max(0,h[0]-1):h[-1]+2];q=skia.Path();q.addPoly([skia.Point(float(x),float(y)) for x,y in h],False);P_.append((q,h))
            C=('#8fb4c4','#a9c8d4','#bcd6df') if nieve else ('#2a6d86','#33809a','#3d92aa')
            for co,e,al in((I or '#5d6638',w+6*K,.45*a),(I or '#c4b485',w+2.6*K,.55*a),(C[0],w,a),(C[1],w*.72,.55*a),(C[2],w*.42,.45*a)):
                for q,_ in P_:c.drawPath(q,pt(co,al,w=e))
            if v.w<4 and w>9*K:
                for q,h in P_:
                    if len(h)<3:continue
                    n=np.gradient(h,axis=0);n=np.stack([-n[:,1],n[:,0]],1)/np.maximum(np.hypot(*n.T),1e-9)[:,None]
                    for o,ds,ve,al in((.22,(9,71,17,113),26,.34),(-.18,(6,97,13,64),33,.28),(.02,(12,131),21,.22)):
                        z=pt('#e2f7ff',al*a,w=1.5*K);z.setPathEffect(skia.DashPathEffect.Make([x*K for x in ds],-t*ve*K));q2=skia.Path();q2.addPoly([skia.Point(float(x),float(y)) for x,y in h+n*w*o],False);c.drawPath(q2,z)
        if filtro:c.restore()
        c.restore()
# ---------- animaciones de territorio (c en pantalla; usan v.m dentro)
def relleno(c,v,G,color,a=.42,brillo=1.,borde='#ffffff',ab=.9,bw=2.2,glow=0,crece=None,realza=.35):
    """tiñe un territorio dejando ver el satélite. crece=(lon,lat,0..1): se inunda desde un punto"""
    if isinstance(v,Globo):return v.relleno(c,G,color,a,ab,bw)
    if a<=0 and ab<=0 or not v.ve(G.box):return
    p=G.p(v.s);k=v.W/2560
    c.save();c.concat(v.m)
    if crece is not None:
        lo,la,f=crece
        if f<=0:c.restore();return
        if f<1:
            b=G.box;r=max(math.hypot(lo-x,Y(la)-y) for x in(b[0],b[2]) for y in(b[1],b[3]))*f*1.02
            q=skia.Path();n=64;q.addPoly([skia.Point(lo+math.cos(i/n*6.2832)*r*(1+.05*math.sin(i*5.1+r*3)+.035*math.sin(i*11.7)),Y(la)+math.sin(i/n*6.2832)*r*(1+.05*math.sin(i*5.1+r*3)+.035*math.sin(i*11.7))) for i in range(n)],True)
            c.clipPath(q,skia.ClipOp.kIntersect,True)
    if realza:c.drawPath(p,pt(color,min(.66,1.35*a),bm=BM.kColor));c.drawPath(p,pt(color,min(1,.75*realza*a/.42),bm=BM.kOverlay))
    c.drawPath(p,pt(color,a*.62))
    if a>.08 and (G.box[2]-G.box[0])*v.s>40:
        # canto interior: el color se concentra hacia la frontera y deja respirar el relieve en el centro
        c.save();c.clipPath(p,skia.ClipOp.kIntersect,True);z=min(1.,(G.box[2]-G.box[0])*v.s/420);o=mez(color,'#ffffff',.10)
        for w,al in((86,.11),(52,.13),(26,.17)):c.drawPath(p,pt(o,al*a/.42,w=w*z*k/v.s))
        c.restore()
    if glow>0:
        c.save();c.clipPath(p,skia.ClipOp.kIntersect,True)
        for w,al in((34,.13),(20,.17),(9,.28)):c.drawPath(p,pt(mez(color,'#ffffff',.35),al*glow,w=w*k/v.s,bm=BM.kPlus))
        c.restore()
    if ab>0:
        c.drawPath(p,pt('#000000',.45*ab,w=bw*2.1*k/v.s));c.drawPath(p,pt(borde,ab,w=bw*k/v.s))
    c.restore()
_lag=None
def lagos(c,v,mapa,a=1.,filt=None):
    """vuelve a pintar los grandes lagos encima de los tintes (el agua no es de ningún color de país)"""
    global _lag
    if isinstance(v,Globo) or a<=0 or v.w<3 or v.w>120:return
    if _lag is None:
        _lag=skia.Path()
        for L in pickle.load(open(D+'lagos.pkl','rb')):
            for q in L:_lag.addPoly([skia.Point(float(x),float(y)) for x,y in q],True)
        _lag.setFillType(skia.PathFillType.kEvenOdd)
    k=next(z for z in mapa.cap if z.nom=='usa')
    if not v.ve((k.x0,k.y0,k.x1,k.y1)):return
    c.save();c.concat(v.m);c.drawPath(_lag,pt('#0a2c3a',.45*a,w=5*v.W/2560/v.s));c.clipPath(_lag,skia.ClipOp.kIntersect,True);p=skia.Paint();p.setAlphaf(a)
    if filt:p.setColorFilter(filt)
    c.drawImageRect(k.im,skia.Rect.MakeLTRB(k.x0,k.y0,k.x1,k.y1),LIN,p);c.drawPath(_lag,pt('#7fe3ee',.35*a,w=3*v.W/2560/v.s));c.restore()
def rellena_img(c,v,G,im,a=.8,ab=1.,bw=2.4,sombrea=True):
    """territorio con textura (bandera) ajustada a su caja, con el relieve asomando"""
    if isinstance(v,Globo):return
    if a<=0 or not v.ve(G.box):return
    p=G.p(v.s);b=G.box;c.save();c.concat(v.m);c.save();c.clipPath(p,skia.ClipOp.kIntersect,True)
    w,h=b[2]-b[0],b[3]-b[1];r=im.width()/im.height();W,H=(w,w/r) if w/h>r else (h*r,h);x,y=(b[0]+b[2]-W)/2,(b[1]+b[3]-H)/2
    q=skia.Paint();q.setAlphaf(a);c.drawImageRect(im,skia.Rect.MakeXYWH(x,y,W,H),LIN,q)
    q.setBlendMode(BM.kSoftLight);q.setAlphaf(a*.5);c.drawImageRect(im,skia.Rect.MakeXYWH(x,y,W,H),LIN,q)
    c.restore()
    if ab>0:c.drawPath(p,pt('#000000',.5*ab,w=bw*2.2*v.W/2560/v.s));c.drawPath(p,pt('#ffffff',ab,w=bw*v.W/2560/v.s))
    c.restore()
def levanta(c,v,G,color,alt,a=.55,caida=0,sat=None,borde='#ffffff',mapa=None):
    """territorio recortado del suelo y levantado alt px (con sombra y canto 3D). caida>0: cae y se apaga"""
    if isinstance(v,Globo):return
    if not v.ve(G.box,3) or caida>=1:return
    p=skia.Path();p.addPath(G.p(v.s),v.m,skia.Path.AddPathMode.kAppend_AddPathMode) if False else None
    q=skia.Path(G.p(v.s));q.transform(v.m);b=q.getBounds();cx,cy=b.centerX(),b.centerY();e=1+alt/900-caida*.75;al=1-ei(caida)
    c.save();c.translate(alt*.55,alt*.9);c.drawPath(q,pt('#000000',.42*al,blur=6+alt*.18));c.restore()
    c.save();c.translate(cx,cy-alt+caida*60);c.scale(e,e);c.rotate(caida*14*(1 if int(cx)%2 else -1));c.translate(-cx,-cy)
    n=max(3,int(10+alt*.12));
    for i in range(n,0,-2):c.save();c.translate(0,i);c.drawPath(q,pt(mez(color,'#000000',.55),al));c.restore()
    if mapa is not None:
        c.save();c.clipPath(q,skia.ClipOp.kIntersect,True);mapa.pegar(c,v,al);c.restore()
    c.drawPath(q,pt(color,a*al));c.drawPath(q,pt(borde,.95*al,w=2.4*v.W/2560));c.restore()
def _pegar(s,c,v,a=1):
    c.save();c.concat(v.m)
    k=[z for z in s.cap if v.ve((z.x0,z.y0,z.x1,z.y1))];k=[z for z in k if z.ppd<=max(v.s*2.2,31)][-1];im=k.im;p=skia.Paint();p.setAlphaf(a)
    c.drawImageRect(im,skia.Rect.MakeLTRB(k.x0,k.y0,k.x1,k.y1),LIN,p);c.restore()
Mapa.pegar=_pegar
def foco(c,v,G,a=.6,color='#04121f'):
    """oscurece todo menos el territorio"""
    if isinstance(v,Globo):return
    if a<=0:return
    p=skia.Path(G.p(v.s));p.transform(v.m);p.setFillType(skia.PathFillType.kInverseEvenOdd);c.drawPath(p,pt(color,a))
def frontera(c,v,L,f=1.,color='#ffffff',w=4,glow=.6,a=1.,guion=None,fase=0):
    """línea lon/lat dibujándose (f 0..1) con brillo"""
    q=v.xyn(L);return linea(c,q,f,color,w*v.W/2560,glow,a,guion,fase)
def linea(c,q,f=1.,color='#ffffff',w=4,glow=.6,a=1.,guion=None,fase=0,ini=0.):
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];T=d[-1]
    if T<=0 or f<=ini or a<=0:return q[0]
    fi=min(1,f)*T;n=int(np.searchsorted(d,fi));u=(fi-d[n-1])/max(1e-9,d[n]-d[n-1]) if 0<n<len(d) else 0
    P=[q[i] for i in range(min(n,len(q)))];e=q[n-1]+(q[n]-q[n-1])*u if 0<n<len(q) else q[-1];P.append(e)
    if ini>0:
        g=ini*T;m=int(np.searchsorted(d,g));P=P[min(m,len(P)-1):]
    p=skia.Path();p.moveTo(*map(float,P[0]))
    for x in P[1:]:p.lineTo(*map(float,x))
    if glow:
        for k,al in((5.,.10),(3.,.17),(1.9,.28)):c.drawPath(p,pt(color,al*glow*a,w=w*k))
    r=pt('#000000',.5*a,w=w*1.7);s=pt(color,a,w=w)
    if guion:
        for z in(r,s):z.setPathEffect(skia.DashPathEffect.Make([guion*w,guion*w*.9],-fase*w))
    c.drawPath(p,r);c.drawPath(p,s);return e
def arco(v,a,b,alto=.22,n=48):
    """arco 3D en pantalla entre dos lon/lat"""
    A,B=np.array(v.xy(*a)),np.array(v.xy(*b));t=np.linspace(0,1,n)[:,None];q=A+(B-A)*t;q[:,1]-=(4*t*(1-t))[:,0]*np.hypot(*(B-A))*alto;return q
def ruta(pts,n=40):
    """curva suave por puntos lon/lat"""
    P=np.asarray(pts,float)
    if len(P)<3:return np.linspace(P[0],P[-1],n)
    Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    for i in range(1,len(Q)-2):
        t=np.linspace(0,1,n//(len(P)-1)+2,endpoint=False)[:,None];a,b,c_,d=Q[i-1:i+3];o.append(.5*(2*b+(c_-a)*t+(2*a-5*b+4*c_-d)*t*t+(-a+3*b-3*c_+d)*t**3))
    return np.vstack(o+[P[-1:]])
def en_ruta(L,f):
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(L,axis=0).T))];x=cl(f)*d[-1];n=min(max(1,int(np.searchsorted(d,x))),len(L)-1);u=(x-d[n-1])/max(1e-9,d[n]-d[n-1]);return L[n-1]+(L[n]-L[n-1])*u
def vehiculo(c,v,L,f,ic,tam=90,color='#ffffff',a=1.,estela='#ffffff',t=0,mira=1,bob=4):
    """icono que recorre la ruta con estela; mira=1 si el dibujo mira a la derecha, -1 izquierda"""
    q=v.xyn(L);k=v.W/2560;p=en_ruta(q,f);r=en_ruta(q,min(1,f+.01))-en_ruta(q,max(0,f-.01));
    if estela:linea(c,q,f,estela,4*k,.5,a,2.4)
    imagen(c,icono(ic,color),p[0],p[1]-tam*k*.35+math.sin(t*4)*bob*k,tam*k,a,math.sin(t*3)*3,flip=(r[0]*mira<0),sombra=5*k);return p
# ---------- marcas
def pulso(c,v,lon,lat,t,color='#ffd23f',r=60,n=3,a=1.,per=1.4):
    x,y=v.xy(lon,lat);k=v.W/2560;e=max(.35,math.cos(math.radians(v.tilt)))
    c.save();c.translate(x,y);c.scale(1,e)
    for i in range(n):
        f=((t/per+i/n)%1);c.drawCircle(0,0,r*k*f+4,pt(color,(1-f)*.85*a,w=5*k*(1-f)+1))
    c.drawCircle(0,0,10*k,pt('#000000',.5*a));c.drawCircle(0,0,8*k,pt(color,a));c.drawCircle(0,0,3.4*k,pt('#ffffff',a));c.restore()
def chincheta(c,v,lon,lat,s,f=1.,color='#ffd23f',sub=None,dx=0,dy=-120,tam=44,a=1.,ic=None):
    """etiqueta con varilla y punto. f: aparición 0..1"""
    if f<=0 or a<=0:return
    k=v.W/2560;x,y=v.xy(lon,lat);g=eb(f);tx,ty=x+dx*k*g,y+dy*k*g;c.drawLine(x,y,tx,ty,pt('#000000',.5*a,w=7*k));c.drawLine(x,y,tx,ty,pt('#ffffff',a,w=3.4*k));c.drawCircle(x,y,9*k,pt('#ffffff',a));c.drawCircle(x,y,5.5*k,pt(color,a))
    w=max(ancho(s,'M9',tam*k),ancho(sub,'M8',tam*.74*k) if sub else 0)+44*k+(tam*1.5*k if ic else 0);h=(tam*1.5+(tam*.98 if sub else 0))*k
    c.save();c.translate(tx,ty);c.scale(g,g);R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2,-h,w,h),14*k,14*k);c.save();c.translate(0,6*k);c.drawRRect(R,pt('#000000',.5*a,blur=10*k));c.restore()
    c.drawRRect(R,pt('#0c1c2e',.93*a));c.drawRRect(R,pt(color,a,w=3*k));o=tam*.75*k if ic else 0
    if ic:imagen(c,icono(ic,color),-w/2+22*k+tam*.5*k,-h/2,tam*1.15*k,a)
    texto(c,s,o,-h+tam*1.12*k,'M9',tam*k,'#ffffff',a,sombra=False)
    if sub:texto(c,sub,o,-h+tam*2.02*k,'M8',tam*.74*k,color,a,sombra=False)
    c.restore()
def rotulo(c,v,lon,lat,s,tam=2.2,color='#ffffff',a=1.,esp=.12,rot=0,ext=8,extc='#1a2c42',f=1.,n='A'):
    """letras grandes tumbadas sobre el mapa (tam en grados de alto) con canto 3D"""
    if isinstance(v,Globo):return
    if a<=0 or f<=0:return
    u=80;F=fuente(n,u);L=list(s);W=[F.measureText(x)+esp*u for x in L];T=sum(W)-esp*u;e=tam/u;x=-T/2
    x0,y0=lon,Y(lat);k=v.W/2560
    for z in range(ext,-1,-1):
        c.save();c.translate(0,z*1.3*k);c.concat(v.m);c.translate(x0,y0);c.rotate(rot);c.scale(e,e);x=-T/2
        for i,(q,w) in enumerate(zip(L,W)):
            g=eb((f*(1+len(L)*.12))-i*.12) if f<1 else 1
            if g>0.01:
                c.save();c.translate(x+w/2,u*.36);c.scale(g,g)
                if z==ext:c.drawString(q,-w/2+4,6,F,pt('#000000',.45*a,blur=5))
                elif z:c.drawString(q,-w/2,0,F,pt(extc,a))
                else:c.drawString(q,-w/2,0,F,pt('#0a1420',a,w=7));c.drawString(q,-w/2,0,F,pt(color,a))
                c.restore()
            x+=w
        c.restore()
def circulo_mano(c,x,y,rx,ry,f,color='#ffe14d',w=9,a=1.):
    """círculo dibujado a mano"""
    if f<=0:return
    t=np.linspace(-.6,-.6+6.9*cl(f),70);r=1+.05*np.sin(t*2.3)+.02*t;q=np.stack([x+np.cos(t)*rx*r,y+np.sin(t)*ry*r],1);p=skia.Path();p.moveTo(*map(float,q[0]));[p.lineTo(*map(float,z)) for z in q[1:]]
    c.save();c.translate(3,5);c.drawPath(p,pt('#000000',.4*a,w=w));c.restore();c.drawPath(p,pt(color,a,w=w))
def distancia(c,v,a,b,s,f,color='#ffe14d'):
    """línea de medida con topes y texto"""
    if f<=0:return
    k=v.W/2560;A,B=np.array(v.xy(*a)),np.array(v.xy(*b));E=A+(B-A)*eo(f);n=(B-A)/max(1,np.hypot(*(B-A)));m=np.array([-n[1],n[0]])*16*k
    for cc,w in(('#000000',10),(color,5)):
        c.drawLine(*map(float,(*A,*E)),pt(cc,1 if w==5 else .5,w=w*k));[c.drawLine(*map(float,(*(P-m),*(P+m))),pt(cc,1 if w==5 else .5,w=w*k)) for P in(A,E)]
    q=(A+B)/2;texto(c,s,q[0],q[1]-26*k,'M9',46*k*eb(f*1.4),'#ffffff',1,borde='#0a1420')
# ---------- efectos
def rnd(n,s=0):return np.random.default_rng(s).random(n)
def explosion(c,x,y,t,r=90,sem=0):
    """t en segundos desde el golpe (dura ~1.1 s)"""
    if t<0 or t>1.3:return
    f=t/1.3;R=rnd(60,sem)
    if t<.10:c.drawCircle(x,y,r*1.5,pt('#ffffff',1-t/.1,blur=r*.4))
    c.drawCircle(x,y,r*2.2*eo(f*1.6),pt('#ffe9b0',.6*(1-f)**2,w=max(1,8*(1-f))))
    for i in range(16):
        a=R[i]*6.283;d=r*(.25+R[i+16]*.95)*eo(f*1.5);z=r*(.22+.35*R[i+32])*(1-.3*f)*(1.1 if f<.5 else 1)
        cc='#fff3a8' if f<.15 else '#ffa62b' if f<.36 else '#e2541b' if f<.55 else '#3b3230';c.drawCircle(x+math.cos(a)*d,y+math.sin(a)*d*.8-f*r*.6,z,pt(cc,(1-f)**.8*.8,blur=z*.35))
def humo(c,x,y,t,r=40,n=7,color='#40403f',a=.6,sem=1):
    R=rnd(n*2,sem)
    for i in range(n):
        f=(t*.28+R[i])%1;c.drawCircle(x+math.sin(f*4+i)*r*.45+f*r*1.1,y-f*r*3.2,r*(.3+f*.95),pt(color,a*math.sin(f*3.14)*.75,blur=r*.35))
def fuego(c,x,y,t,r=40,a=1.):
    c.drawCircle(x,y,r*2.4*(1+.08*math.sin(t*17)),pt('#ff7a1a',.33*a,blur=r));
    for i in range(9):
        f=(t*1.5+i*.137)%1;q=r*(.75*(1-f)+.08);c.drawCircle(x+math.sin(i*2.4+t*5)*r*.45*(1-f*.4),y-f*r*2.1,q,pt('#fff0a0' if f<.25 else '#ffb02e' if f<.55 else '#ec4b14',a*(1-f)*.85,blur=q*.35))
def fuegos_art(c,x,y,t,r=170,color='#ffd23f',sem=0):
    if t<0 or t>1.8:return
    R=rnd(120,sem);f=eo(t/1.2);al=(1-cl((t-.7)/1.1))
    for i in range(46):
        a=i/46*6.283*2;d=r*f*(.45+.55*R[i]) ;px,py=x+math.cos(a)*d,y+math.sin(a)*d+t*t*34;g=max(0,d-r*.16);c.drawLine(x+math.cos(a)*g,y+math.sin(a)*g+t*t*30,px,py,pt(color,al*.75,w=2.4));c.drawCircle(px,py,3.4,pt('#ffffff',al))
def onda(c,v,lon,lat,r_deg,color='#ff4433',a=.35,borde=.9,w=5):
    """círculo real en grados sobre el mapa (alcance, onda)"""
    if r_deg<=0:return
    t=np.linspace(0,6.2832,90);la=lat+np.sin(t)*r_deg;L=np.stack([lon+np.cos(t)*r_deg/np.maximum(.2,np.cos(np.radians(la))),np.clip(la,-84,84)],1);q=v.xyn(L);p=skia.Path();p.addPoly([skia.Point(float(x),float(y)) for x,y in q],True)
    if a:c.drawPath(p,pt(color,a))
    if borde:c.drawPath(p,pt(color,borde*.35,w=w*3));c.drawPath(p,pt(color,borde,w=w))
def particulas(c,v,L,t,n=60,vel=.12,color='#ffd23f',r=5,a=1.,anc=.35,sem=0,ini=None,fin=1.):
    """flujo de puntos por una ruta lon/lat. ini: 0..1 cuánto ha avanzado la cabeza"""
    q=v.xyn(L);d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];R=rnd(n*3,sem);k=v.W/2560
    f=(R[:n]+t*vel*(.7+.6*R[n:2*n]))%1;h=1. if ini is None else cl(ini);x=np.interp(f*d[-1],d,q[:,0]);y=np.interp(f*d[-1],d,q[:,1]);o=(R[2*n:]-.5)*anc*v.s*np.sin(np.clip(f,0.02,.98)*3.14)**.5
    for i in range(n):
        if f[i]>h:continue
        al=a*min(1,f[i]*12,(fin-f[i])*12+.0001)
        if al>0:X,Y_=float(x[i]+o[i]*.5),float(y[i]+o[i]);c.drawCircle(X,Y_,r*2.1*k,pt(color,.25*al));c.drawCircle(X,Y_,r*k,pt(color,al))
def puntos(c,v,P,f,color='#ffd98a',r=6,a=1.,t=0,luz=True):
    """nube de puntos lon/lat que se encienden (f 0..1)"""
    q=v.xyn(P);k=v.W/2560;n=int(len(P)*cl(f)*1.0001);
    for i in range(n):
        x,y=map(float,q[i])
        if -20<x<v.W+20 and -20<y<v.H+20:
            b=.75+.25*math.sin(t*3+i*1.7);g=eb(cl(len(P)*f-i)) if f<1 else 1
            if luz:c.drawCircle(x,y,r*3*k*g,pt(color,.22*a*b))
            c.drawCircle(x,y,r*k*g,pt(color,a*b))
def oscuro(c,W,H,a,color='#030912'):
    if a>0:c.drawRect(skia.Rect.MakeWH(W,H),pt(color,a))
_noche=None
def noche(c,v,a=1.,luces=1.):
    """noche con luces de ciudad reales"""
    if isinstance(v,Globo):return
    global _noche
    if a<=0:return
    c.drawRect(skia.Rect.MakeWH(v.W,v.H),pt('#0a1838',.80*a,bm=BM.kMultiply));c.drawRect(skia.Rect.MakeWH(v.W,v.H),pt('#020816',.45*a))
    if _noche is None:
        im=cv2.imread(D+'noche.jpg');h,w=im.shape[:2];H=round(215.2*w/360);ys=(-139.7+0) ;yy=np.linspace(Y(80),Y(-60),H);la=np.array([inv(z) for z in yy]);g=im.max(2).astype(np.float32);g=np.clip((g-34)*2.6,0,255)
        g=cv2.remap(g,np.tile(np.arange(w,dtype=np.float32),(H,1)),np.tile(((90-la)/180*h).astype(np.float32)[:,None],(1,w)),cv2.INTER_LINEAR);g/=255
        b=np.dstack([g*110,g*196,g*255,np.full_like(g,255)]).astype(np.uint8);_noche=skia.Image.fromarray(b,colorType=skia.kBGRA_8888_ColorType,copy=True).withDefaultMipmaps()
    c.save();c.concat(v.m);p=skia.Paint();p.setBlendMode(BM.kPlus);p.setAlphaf(cl(a*luces));c.drawImageRect(_noche,skia.Rect.MakeLTRB(-180,Y(80),180,Y(-60)),CUB if v.s>12 else LIN,p);c.restore()
_nb=None
def nubes(c,v,t,a=.4,vel=.25):
    """nubes que se mueven con su sombra"""
    if isinstance(v,Globo):return
    global _nb
    if a<=0:return
    if _nb is None:
        h=1024;n=np.zeros((h,h),np.float32);r=np.random.default_rng(5)
        for o in range(2,9):
            k=r.standard_normal((2**o,2**o)).astype(np.float32);k=np.pad(k,2,mode='wrap');z=cv2.resize(k,None,fx=h/2**o,fy=h/2**o,interpolation=cv2.INTER_CUBIC);q=2*h//2**o;n+=z[q:q+h,q:q+h]*.62**o*3
        n=(n-n.mean())/n.std();n=np.clip((n-.15)/2.6,0,1)**1.35;A=(n*255).astype(np.uint8);_nb=[skia.Image.fromarray(np.dstack([A*0+int(1)*0,A*0,A*0,A]) if z else np.dstack([A,A,A,A]),colorType=skia.kBGRA_8888_ColorType,copy=True).withDefaultMipmaps() for z in(0,1)]
    z=math.log2(max(v.w,.05));z0=math.floor(z);f=z-z0
    # tamaño fijo en el mundo, con dos escalas que se funden: al acercarse las nubes no patinan
    for w0,q in((2.**z0,1-ss(f)),(2.**(z0+1),ss(f))):
        if q<=.01:continue
        for im,off,al in((_nb[1],.014,.55),(_nb[0],0,1.25)):
            e=w0*1.5/1024;m=skia.Matrix();m.setScale(e,e);m.postTranslate(float(t*vel*w0*.012+off*w0),float(off*w0));s=im.makeShader(skia.TileMode.kRepeat,skia.TileMode.kRepeat,LIN,m);p=skia.Paint();p.setShader(s);p.setAlphaf(cl(a*al*q))
            c.save();c.concat(v.m);b=v.vb;c.drawRect(skia.Rect.MakeLTRB(*b),p);c.restore()
def vineta(c,W,H,a=.55):
    p=skia.Paint();p.setShader(skia.GradientShader.MakeRadial(skia.Point(W/2,H/2),math.hypot(W,H)*.56,[col('#000000',0),col('#000000',0),col('#00060c',a)],[0,.55,1]));c.drawRect(skia.Rect.MakeWH(W,H),p)
def destello(c,W,H,t,d=.35,color='#ffffff',a=.95):
    if 0<=t<d:c.drawRect(skia.Rect.MakeWH(W,H),pt(color,a*(1-t/d)**1.6))
def degrada(c,W,H,y0,y1,color='#02080f',a=.8,arriba=False):
    p=skia.Paint();p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,y0),skia.Point(0,y1)],[col(color,a if arriba else 0),col(color,0 if arriba else a)]));c.drawRect(skia.Rect.MakeLTRB(0,min(y0,y1),W,max(y0,y1)),p)
def filtro(sat=1.,brillo=1.,calor=0.):
    """filtro de color del suelo: sat 0 = blanco y negro; calor>0 sepia"""
    r,g,b=.2126,.7152,.0722;s=sat;k=brillo
    return skia.ColorFilters.Matrix([k*(r*(1-s)+s)*(1+calor*.12),k*g*(1-s),k*b*(1-s),0,0, k*r*(1-s),k*(g*(1-s)+s),k*b*(1-s),0,0, k*r*(1-s)*(1-calor*.3),k*g*(1-s)*(1-calor*.3),k*(b*(1-s)+s)*(1-calor*.3),0,0, 0,0,0,1,0])
# ---------- interfaz
def odometro(c,x,y,val,tam,color='#ffffff',n='A',al='l',a=1.,dig=None,sep=False):
    """número con cifras que ruedan"""
    F=fuente(n,tam);w=max(F.measureText(d) for d in '0123456789')*1.02;s=str(int(abs(val)));D_=max(len(s),dig or 1);X=x-(w*D_/2 if al=='c' else w*D_ if al=='r' else 0);fr=abs(val)-int(abs(val));c.save()
    for i in range(D_):
        p=10**(D_-1-i);q=abs(val)/p;d=int(q)%10;rest=(abs(val)%p)/p if p>1 else fr
        roll=max(0,(rest-(1-1/p))*p) if p>1 else fr
        if D_-i>len(s) and dig is None:continue
        X0=X+i*w;c.save();c.clipRect(skia.Rect.MakeXYWH(X0-4,y-tam*.98,w+8,tam*1.16));
        for z,dd in((0,d),(1,(d+1)%10)):texto(c,str(dd),X0+w/2,y+(z-roll)*tam*1.1,n,tam,color,a,sombra=False)
        c.restore()
    c.restore();return w*D_
def subtitulo(c,W,H,s,t,d,y=None,tam=None,clave='#ffd23f',maxw=.80,n='M8',a=1.):
    """frase que entra palabra a palabra; *palabra* va en color. t: s desde el inicio, d: duración"""
    k=W/2560;tam=(tam or 80)*k;y=y or H*.895;P=[];on=False
    for w in s.split():
        i=w.startswith('*');on=on or i;P.append((w.replace('*',''),on));on=on and not w.rstrip('.,!?:;’”"').endswith('*')
    sp=ancho(' ',n,tam)*1.05;L=[[]];x=0;TT=sum(ancho(w,n,tam)+sp for w,_ in P);maxw=min(maxw,TT/W/math.ceil(TT/(W*maxw))*1.12+.02) if TT>W*maxw else maxw
    for w,o in P:
        q=ancho(w,n,tam)
        if x+q>W*maxw and L[-1]:L.append([]);x=0
        L[-1].append((w,o,q));x+=q+sp
    N=len(P);dt=min(.16,d*.6/N);i=0;f=1-ei((t-d+.16)/.16) if d>.6 else 1
    for j,l in enumerate(L):
        T=sum(q for *_,q in l)+sp*(len(l)-1);X=(W-T)/2;yy=y+(j-(len(L)-1))*tam*1.22
        for w,o,q in l:
            g=cl((t-i*dt)/.18)
            if g>0:z=(1-eo(g))*tam*.5;texto(c,w,X,yy+z,n,tam,clave if o else '#ffffff',eo(g)*a*f,'l',borde='#06111d',bw=tam*.17)
            X+=q+sp;i+=1
def tarjeta(c,x,y,w,h,f,a=1.,color='#0c1c2e',borde='#ffd23f',rot=0):
    """ficha con sombra; devuelve True si hay que dibujar dentro (origen: centro, ya transformado). Cerrar con c.restore()"""
    if f<=0 or a<=0:return False
    g=eb(f);c.save();c.translate(x,y);c.rotate(rot*(2-g));c.scale(g,g);R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2,-h/2,w,h),w*.03+6,w*.03+6);c.save();c.translate(0,14);c.drawRRect(R,pt('#000000',.55*a,blur=22));c.restore();c.drawRRect(R,pt(color,.95*a));c.drawRRect(R,pt(borde,a,w=5));return True
def calendario(c,x,y,w,f,mes,dia,anio='',color='#d63a35'):
    if tarjeta(c,x,y,w,w*1.08,f,1,'#f7f3ea','#ffffff',-5):
        c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2,-w*.54,w,w*1.08),w*.03+6,w*.03+6),True);c.drawRect(skia.Rect.MakeXYWH(-w/2,-w*.54,w,w*.27),pt(color));c.restore()
        texto(c,mes,0,-w*.33,'M9',w*.15,'#ffffff',1,sombra=False);texto(c,str(dia),0,w*.29,'A',w*.55,'#1b2430',1,sombra=False)
        if anio:texto(c,str(anio),0,w*.46,'M9',w*.12,'#6b7280',1,sombra=False)
        c.restore()
def barrido(img,dx,dy=0):
    """desenfoque de movimiento de cámara (numpy BGRA)"""
    n=int(math.hypot(dx,dy))
    if n<6:return img
    n=min(n,90);r=4;s=cv2.resize(img,None,fx=1/r,fy=1/r,interpolation=cv2.INTER_AREA) if n>50 else img;m=n//r if n>50 else n;m=max(3,m|1);K=np.zeros((m,m),np.float32);an=math.atan2(dy,dx);h=m//2;cv2.line(K,(round(h-math.cos(an)*h),round(h-math.sin(an)*h)),(round(h+math.cos(an)*h),round(h+math.sin(an)*h)),1.);K/=K.sum();o=cv2.filter2D(s,-1,K);return cv2.resize(o,(img.shape[1],img.shape[0])) if n>50 else o
# ---------- globo
_eq=None
class Globo:
    """vista de globo: xy, xyn, senda; fondo con relieve, atmósfera y estrellas"""
    def __init__(s,W,H,lon,lat,R,dx=0,dy=0):s.W,s.H,s.lon,s.lat,s.R=W,H,lon,lat,R;s.X,s.Yc=W/2+dx,H/2+dy;s.w=60;s.s=R/57.3;s.tilt=0
    def rot(s,L):
        L=np.radians(np.asarray(L,float));lo=L[:,0]-math.radians(s.lon);la=L[:,1];p=math.radians(s.lat);x=np.cos(la)*np.sin(lo);y=math.cos(p)*np.sin(la)-math.sin(p)*np.cos(la)*np.cos(lo);z=math.sin(p)*np.sin(la)+math.cos(p)*np.cos(la)*np.cos(lo);return x,y,z
    def xyn(s,L):x,y,z=s.rot(L);return np.stack([s.X+x*s.R,s.Yc-y*s.R],1)
    def xy(s,lo,la):return tuple(map(float,s.xyn([(lo,la)])[0]))
    def ve(s,*a):return True
    def esc(s,lo=0,la=0):return s.R/57.3
    def cara(s,lo,la):return float(s.rot([(lo,la)])[2][0])
    def senda(s,G):
        p=skia.Path()
        for q in(G.g.geoms if hasattr(G.g,'geoms') else [G.g]):
            if q.area<.02:continue
            a=np.array(q.simplify(.05).segmentize(2.).exterior.coords)[:,:2];x,y,z=s.rot(a)
            if (z>0).sum()<3:continue
            n=np.hypot(x,y);m=z<0;x=np.where(m,x/np.maximum(n,1e-6),x);y=np.where(m,y/np.maximum(n,1e-6),y);p.addPoly([skia.Point(float(s.X+u*s.R),float(s.Yc-w*s.R)) for u,w in zip(x,y)],True)
        return p
    def relleno(s,c,G,color,a=.5,ab=.9,bw=2.):
        p=s.senda(G);c.drawPath(p,pt(color,.35*a/.5,bm=BM.kOverlay));c.drawPath(p,pt(color,a));c.drawPath(p,pt('#000000',.4*ab,w=bw*2.2));c.drawPath(p,pt('#ffffff',ab,w=bw))
    def fondo(s,c,t=0,luz=True):
        global _eq
        W,H=s.W,s.H;c.clear(col('#02060d'));R=rnd(900,3)
        for i in range(300):c.drawCircle(R[i]*W,R[i+300]*H,.8+R[i+600]*1.5,pt('#ffffff',.25+.6*R[i+600]*(.7+.3*math.sin(t*2+i))))
        if _eq is None:_eq=cv2.imread(D+'mundo.jpg',cv2.IMREAD_REDUCED_COLOR_2)
        e=2;x0,x1=max(0,int(s.X-s.R)),min(W,int(s.X+s.R)+1);y0,y1=max(0,int(s.Yc-s.R)),min(H,int(s.Yc+s.R)+1)
        for i,al in((5,.05),(4,.07),(3,.1),(2,.14),(1,.22)):c.drawCircle(s.X,s.Yc,s.R*(1+i*.011),pt('#58c8ff',al))
        if x1<=x0 or y1<=y0:return
        gx,gy=np.meshgrid((np.arange(x0,x1,e)+.5-s.X)/s.R,-(np.arange(y0,y1,e)+.5-s.Yc)/s.R);r2=gx*gx+gy*gy;z=np.sqrt(np.clip(1-r2,0,1));p=math.radians(s.lat)
        sl=np.clip(gy*math.cos(p)+z*math.sin(p),-1,1);la=np.arcsin(sl);lo=math.radians(s.lon)+np.arctan2(gx,z*math.cos(p)-gy*math.sin(p));h,w=_eq.shape[:2]
        mx=((np.degrees(lo)+180)%360)/360*w;my=(-np.degrees(np.log(np.tan(np.pi/4+np.clip(la,-1.45,1.45)/2)))-Y(80))/(Y(-60)-Y(80))*h
        o=cv2.remap(_eq,cv2.resize(mx.astype(np.float32),(x1-x0,y1-y0)) if False else mx.astype(np.float32),np.clip(my,0,h-1).astype(np.float32),cv2.INTER_LINEAR);ld=np.degrees(la);ic=np.clip(np.maximum((ld-77)/4,(-ld-62)/4),0,1)[...,None];o=o*(1-ic)+235*ic
        if luz:sh=np.clip(.42+.75*(gx*-.35+gy*.35+z*.85),.25,1.12);o=o*sh[...,None];fr=np.clip(1-z,0,1)**3;o=o*(1-fr[...,None]*.7)+np.array([255,190,90])*fr[...,None]*.62
        al=np.clip((1-np.sqrt(r2))*s.R/e+.5,0,1);b=np.dstack([np.clip(o,0,255)*al[...,None],al*255]).astype(np.uint8);im=skia.Image.fromarray(b,colorType=skia.kBGRA_8888_ColorType,copy=True);c.drawImageRect(im,skia.Rect.MakeXYWH(x0,y0,im.width()*e,im.height()*e),CUB,skia.Paint())
# ---------- salida
def lienzo(W,H):
    a=np.zeros((H,W,4),np.uint8);return a,skia.Surface(a,colorType=skia.kBGRA_8888_ColorType)
def camara(K,t):
    """K: lista [t,lon,lat,ancho_grados,tilt,rot] ordenada; interpola suave (zoom logarítmico y vuelo con arco)"""
    if t<=K[0][0]:k=K[0];return list(k[1:])
    for a,b in zip(K,K[1:]):
        if a[0]<=t<b[0]:
            d=b[0]-a[0];f=eio((t-a[0])/d) if len(b)<7 or b[6]!='l' else (t-a[0])/d
            if len(b)>6 and b[6]=='s':f=ss((t-a[0])/d)
            z0,z1=math.log(a[3]),math.log(b[3]);z=lerp(z0,z1,f);dist=math.hypot(b[1]-a[1],Y(b[2])-Y(a[2]));mx=max(a[3],b[3])
            if dist>mx*1.1:z+=math.sin(f*math.pi)*min(1.6,math.log(1+dist/mx)*.75) # sube para volar lejos
            # posición: compensa el zoom para que no patine
            e0,e1=a[3],b[3];g=f if abs(e1/e0-1)<.05 or dist>mx*1.1 else (math.exp(z)-e0)/(e1-e0);return [lerp(a[1],b[1],g),inv(lerp(Y(a[2]),Y(b[2]),g)),math.exp(z),lerp(a[4],b[4],f),lerp(a[5],b[5],f)]
    return list(K[-1][1:6])
class Video:
    """escribe mp4 por tubería. with Video('x.mp4',W,H,fps) as V: V.pon(array)"""
    def __init__(s,f,W,H,fps=60,crf=17,preset='veryfast'):
        import subprocess;s.p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(fps),'-i','-','-c:v','libx264','-preset',preset,'-crf',str(crf),'-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',f],stdin=subprocess.PIPE)
    def pon(s,a):s.p.stdin.write(a.tobytes())
    def __enter__(s):return s
    def __exit__(s,*a):s.p.stdin.close();s.p.wait()
