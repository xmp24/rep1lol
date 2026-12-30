import sys,os,json,math
AQ=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,AQ+'/pm');sys.path.insert(0,AQ);os.chdir(AQ)
import g as GG,arte as A3,cairocffi as ca
import motor as MT
from motor import *
PW,PH,Z=GG.W,GG.H,GG.Z;W,H,FPS=1920,1080,60;E3=GG.E;rad=math.radians
AM='#ffd23f';RO='#ff3b46';BL='#ffffff';VE='#2fd27a';NG='#0b0f14';TIN='#141a34'
MT._T['Fre']=skia.Typeface.MakeFromFile(MT.D+'fuentes/fredoka.ttf');_ESC={'A':.86,'B':.9,'M9':.98,'M8':.98,'M6':.96}
_CM=A3.FT['fredoka'].getBestCmap()
def fuente(n,tam):
    k=('Fre',n,round(tam*4))
    if k not in MT._F:f=skia.Font(MT._T['Fre'],tam*_ESC.get(n,.95));f.setSubpixel(True);f.setEdging(skia.Font.Edging.kAntiAlias);MT._F[k]=f
    return MT._F[k]
def _lim(s):
    s=str(s);return s.replace('−','-').replace('·','-').replace('×','x').replace('–','-') if any(ord(q) not in _CM for q in s if q!=' ') else s
def ancho(s,n,tam):return fuente(n,tam).measureText(_lim(s))
def texto(c,s,x,y,n='M8',tam=40,color='#ffffff',a=1.,al='c',borde=None,bw=None,sombra=True,extr=0,extc=None):
    if a<=0:return 0
    s=_lim(s);f=fuente(n,tam);w=f.measureText(s);x0=x-(w/2 if al=='c' else w if al=='r' else 0);b=skia.TextBlob.MakeFromString(s,f)
    if not b:return 0
    if borde:c.drawTextBlob(b,x0,y+tam*.05,pt(TIN,a,w=tam*.2));c.drawTextBlob(b,x0,y,pt(TIN,a,w=tam*.2))
    c.drawTextBlob(b,x0,y,pt(color,a));return w
MT.fuente,MT.ancho,MT.texto=fuente,ancho,texto
from shapely.ops import unary_union
LIN1=skia.SamplingOptions(skia.FilterMode.kLinear)
_im={}
def _dec(b):
    a=cv2.imdecode(np.frombuffer(b,np.uint8),cv2.IMREAD_UNCHANGED)
    if a.ndim==2:a=cv2.cvtColor(a,cv2.COLOR_GRAY2BGRA)
    if a.shape[2]==3:a=np.dstack([a,np.full(a.shape[:2],255,np.uint8)])
    return ski(a)
def ski(a,pre=True):
    a=a.astype(np.float32)
    if pre:a[...,:3]*=a[...,3:]/255
    return skia.Image.fromarray(np.ascontiguousarray(a.round().astype(np.uint8)),colorType=skia.kBGRA_8888_ColorType,copy=True).withDefaultMipmaps()
def _nepal():
    import cairosvg
    F=cv2.imdecode(np.frombuffer(cairosvg.svg2png(url=MT.D+'banderas/np.svg',output_height=700),np.uint8),cv2.IMREAD_UNCHANGED).astype(np.float32);h,w=F.shape[:2]
    o=np.empty((700,1100,3),np.float32);o[:]=(60,20,220);x=(1100-w)//2;al=F[...,3:]/255 if F.shape[2]==4 else np.ones((h,w,1));o[:,x:x+w]=o[:,x:x+w]*(1-al)+F[...,:3]*al;return o.astype(np.uint8)
def bandera(cc,px=640):
    if ('b',cc) not in _im:
        import cairosvg
        if cc=='np':_im['b',cc]=skia.Image.fromarray(np.ascontiguousarray(np.dstack([_nepal(),np.full((700,1100),255,np.uint8)])),colorType=skia.kBGRA_8888_ColorType,copy=True).withDefaultMipmaps()
        else:_im['b',cc]=_dec(cairosvg.svg2png(url=MT.D+f'banderas/{cc}.svg',output_width=960))
    return _im['b',cc]
def icono(n,color='#ffffff',px=256):
    if (n,color) not in _im:
        import cairosvg
        if MT._IC is None:MT._IC=json.load(open(MT.D+'iconos.json'))['icons']
        _im[n,color]=_dec(cairosvg.svg2png(bytestring=('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">'+MT._IC[n]['body'].replace('currentColor',color)+'</svg>').encode(),output_width=256,output_height=256))
    return _im[n,color]
MT.bandera=bandera;MT.icono=icono
# ---------- bola: bandera envuelta en esfera con luz, borde y brillo
def bola_img(cc):
    if ('o',cc) in _im:return _im['o',cc]
    n=1000;f=os.path.join(AQ,'cache',cc+'.png')
    if os.path.exists(f):o=cv2.imread(f,cv2.IMREAD_UNCHANGED)
    else:
        import cairosvg
        F=cv2.imdecode(np.frombuffer(cairosvg.svg2png(url=MT.D+f'banderas/{cc}.svg',output_width=1200),np.uint8),cv2.IMREAD_UNCHANGED)
        if F.ndim==2:F=cv2.cvtColor(F,cv2.COLOR_GRAY2BGRA)
        if F.shape[2]==4:F=(F[...,:3]*(F[...,3:]/255.)+255*(1-F[...,3:]/255.))
        if cc=='np':F=_nepal()
        if cc=='sa':F=np.full((600,900,3),(56,108,22),np.uint8)
        F=F.astype(np.float32);h,w=F.shape[:2]
        y,x=np.mgrid[0:n,0:n].astype(np.float32);x=(x-n/2+.5)/(n/2-8);y=(y-n/2+.5)/(n/2-8);r=np.sqrt(x*x+y*y);z=np.sqrt(np.clip(1-r*r,0,1))
        lo=np.arctan2(x,z+1e-6);la=np.arcsin(np.clip(y,-1,1));cx=.36 if cc=='us' else .5
        u=cx*w+lo/np.pi*h*1.12;v=h/2+la/np.pi*h*1.0
        T=cv2.remap(F,u.astype(np.float32),v.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        L=np.array([-.45,-.62,.64]);d=np.clip(x*L[0]+y*L[1]+z*L[2],0,1);am=.50+.62*d;rim=np.clip(1-z,0,1)**3
        T=T*am[...,None];T+=np.array([255,190,120])*(.30*rim*np.clip(.3+y,0,1))[...,None]
        sp=np.clip(x*-.33+y*-.52+z*.79,0,1)**38;T+=255*.42*sp[...,None];T*=(1-.35*np.clip((y-.35)/.65,0,1)**2)[...,None]
        A=np.clip((1-r)*(n/2-8)+1,0,1);bo=np.clip((r-.956)*(n/2-8)/1.8,0,1);T=T*(1-bo[...,None])+np.array([24,14,12])*bo[...,None]
        o=np.dstack([np.clip(T,0,255),A*255]).astype(np.uint8);os.makedirs(AQ+'/cache',exist_ok=True);cv2.imwrite(f,o)
    _im['o',cc]=ski(o);return _im['o',cc]
LIN=MT.LIN if hasattr(MT,'LIN') else skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
EXM=dict(feliz='feliz',risa='feliz',guau='alucina',grito='sorpresa',susto='miedo',triste='triste',enfado='enfado',listo='listo',orgullo='feliz',cansado='meh',dientes='dientes',duda='duda',meh='meh')
def ojos(c,r,t,ex,hab=0.,red=0.,mira=(0,0),sem=0,cejas=True,sep=.36,ey=-.10,tam=1.,ciego=False,cc='IN',dy=.06):
    """cara con párpados y boca de «Doubled in Size», centrada en 0,0"""
    R=r*.82*tam*Z*1.2;n=int(R*4.4)//2*2
    if R<8.2*Z:return
    S=ca.ImageSurface(ca.FORMAT_ARGB32,n,n);cx=ca.Context(S);K=cc.upper();K=K if K in GG.G else 'IN';g=GG.G[K];X=GG.v3(*(A3.POS.get(K) or g['c']));e=np.array([-X[1],X[0],0]);e/=np.linalg.norm(e);m=np.cross(X,e)
    class Q_:P=X*50
    Q_.pr=staticmethod(lambda Y:(np.stack([n/2+(np.asarray(Y)@e)*1000,n/2-(np.asarray(Y)@m)*1000],-1),None))
    q=(t*.83+sem*.71)%3.1;bl=math.sin(cl(q/.16)*math.pi) if q<.16 else 0;b=cl(hab*1.1);mx=mira[0]+.12*math.sin(t*1.1+sem);my=mira[1]+.10*math.sin(t*.9+sem*2)
    if ex=='risa' and b<.12:b=.30+.14*math.sin(t*9+sem)
    A3.cara(cx,Q_,K,A3.EX[EXM.get(ex,'feliz')],(cl(mx,-1,1),cl(my,-1,1)),b,cl(.9-.75*red,.1,1),0 if ciego else bl,dict(rpx=R),1.,1+.03*math.sin(t*2.3+sem)+.06*b,1.,dy,(b*.5,b*.5) if hab else (0,0));S.flush()
    im=skia.Image.fromarray(np.ascontiguousarray(np.frombuffer(S.get_data(),np.uint8).reshape(n,S.get_stride()//4,4)[:,:n]),colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType,copy=True);w=n/Z/1.2;c.drawImageRect(im,skia.Rect.MakeXYWH(-w/2,-w/2,w,w),LIN1,skia.Paint(AntiAlias=True))
def flor(c,x,y,r,col1='#ffcf2b',col2='#8a4a10',n=9,rot=0):
    c.save();c.translate(x,y);c.rotate(rot)
    for i in range(n):c.save();c.rotate(i*360/n);R=skia.Rect.MakeXYWH(-r*.24,-r,r*.48,r*.9);c.drawOval(R,pt(col1));c.drawOval(R,pt('#00000055' if 0 else '#b06a00',.5,w=max(1,r*.05)));c.restore()
    c.drawCircle(0,0,r*.34,pt(col2));c.restore()
def acces(c,a,r,t):
    if a=='flor':flor(c,r*.52,-r*.80,r*.26,rot=12*math.sin(t*2))
    elif a=='guirnalda':
        for i in range(15):
            u=i/14;an=math.radians(18+u*144);x,y=math.cos(an)*r*.93,r*.10+math.sin(an)*r*.84;c.drawCircle(x,y,r*.105,pt('#7a2c00'));c.drawCircle(x,y,r*.09,pt('#ff9a1f' if i%2 else '#ffc52e'));c.drawCircle(x-r*.02,y-r*.03,r*.035,pt('#ffe48a',.8))
    elif a=='cinta':
        p=skia.Path();p.moveTo(-r*.87,-r*.50);p.quadTo(0,-r*.74,r*.87,-r*.50);p.lineTo(r*.94,-r*.33);p.quadTo(0,-r*.56,-r*.94,-r*.33);p.close();c.drawPath(p,pt(NG,w=r*.05));c.drawPath(p,pt('#ffffff'));c.drawCircle(0,-r*.545,r*.075,pt('#d7263d'))
        for k in(-1,1):q=skia.Path();q.moveTo(r*.88,-r*.42);q.quadTo(r*1.18,-r*(.45+.1*k),r*1.30,-r*(.32-.16*k)+r*.05*math.sin(t*6+k));b=pt(NG,w=r*.11);c.drawPath(q,b);c.drawPath(q,pt('#ffffff',w=r*.075))
    elif a=='topi':
        p=skia.Path();p.moveTo(-r*.55,-r*.72);p.lineTo(-r*.40,-r*1.17);p.quadTo(r*.05,-r*1.34,r*.46,-r*1.08);p.lineTo(r*.55,-r*.72);p.quadTo(0,-r*.90,-r*.55,-r*.72);p.close();c.drawPath(p,pt(NG,w=r*.055));c.drawPath(p,pt('#b3263a'));c.save();c.clipPath(p,skia.ClipOp.kIntersect,True)
        for i in range(9):
            for j in range(5):q=skia.Path();X=(-.6+i*.16)*r;Y0=(-1.28+j*.15)*r+(i%2)*r*.07;q.addPoly([skia.Point(X,Y0-r*.05),skia.Point(X+r*.05,Y0),skia.Point(X,Y0+r*.05),skia.Point(X-r*.05,Y0)],True);c.drawPath(q,pt(['#ffd23f','#2a7de1','#ffffff'][(i+j)%3]))
        c.restore()
    elif a=='gafas':
        for s in(-1,1):
            R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(s*r*.37-r*.30,-r*.32,r*.60,r*.42),r*.15,r*.15);c.drawRRect(R,pt('#12121a'));c.drawLine(s*r*.37-r*.16,-r*.03,s*r*.37+r*.02,-r*.25,pt('#ffffff',.65,w=r*.045))
        c.drawLine(-r*.95,-r*.24,r*.95,-r*.24,pt('#12121a',w=r*.07))
    elif a=='gorro':
        p=skia.Path();p.moveTo(-r*.80,-r*.55);p.quadTo(-r*.68,-r*1.30,0,-r*1.32);p.quadTo(r*.68,-r*1.30,r*.80,-r*.55);p.quadTo(0,-r*.86,-r*.80,-r*.55);p.close();c.drawPath(p,pt(NG,w=r*.06));c.drawPath(p,pt('#1f6fd6'));q=skia.Path();q.moveTo(-r*.80,-r*.58);q.quadTo(0,-r*.90,r*.80,-r*.58);c.drawPath(q,pt('#ffffff',w=r*.13));c.drawCircle(0,-r*1.34,r*.13,pt(NG));c.drawCircle(0,-r*1.34,r*.10,pt('#ffffff'))
def ball(c,cc,x,y,r,t,ex='feliz',hab=0.,red=0.,mira=(0,0),rot=0,sq=0.,acc=(),sem=0,suelo=None,a=1.,luz=1.,somb=.42):
    """y = punto de apoyo (suelo). sq>0 aplasta. suelo: y de la sombra"""
    if a<=0 or r<2:return
    gy=y if suelo is None else suelo;al=max(0,gy-y);k=1/(1+al/r*.9)
    c.drawOval(skia.Rect.MakeXYWH(x-r*.92*(.6+.4*k),gy-r*.13,r*1.84*(.6+.4*k),r*.27),pt('#05060c',somb*k*a,blur=r*.09))
    c.drawOval(skia.Rect.MakeXYWH(x-r*.5,gy-r*.07,r,r*.13),pt('#05060c',somb*k*a,blur=r*.04))
    c.save();c.translate(x,y);bre=.012*math.sin(t*2.4+sem);sx,sy=1+sq*.55-bre,1-sq+bre;c.scale(sx,sy);c.translate(0,-r);c.rotate(rot)
    p=skia.Paint(AntiAlias=True);p.setAlphaf(a)
    if luz!=1:p.setColorFilter(skia.ColorFilters.Matrix([luz,0,0,0,0,0,luz,0,0,0,0,0,luz,0,0,0,0,0,1,0]))
    c.drawImageRect(bola_img(cc),skia.Rect.MakeXYWH(-r,-r,2*r,2*r),LIN,p)
    for q in acc:
        if q=='guirnalda':acces(c,q,r,t)
    c.save();c.translate(mira[0]*r*.10,mira[1]*r*.06);ojos(c,r,t,ex,hab,red,mira,sem,ciego='gafas' in acc,cc=cc);c.restore()
    for q in acc:
        if q!='guirnalda':acces(c,q,r,t)
    c.restore()
# ---------- escenario
HZ={57:.80,56:.78,55:.60,53:.66,51:.55,50:.55,49:.72,47:.68,44:.66,45:.66,42:.66,41:.60,40:.66,39:.62,37:.72,35:.72,33:.62,31:.58,29:.72,6:.64,26:.70,25:.62,23:.60,20:.58,19:.62,17:.58,12:.66,11:.68,9:.62,14:.82}
_fo={}
def _fondo(n):
    """imagen algo mayor que el lienzo y capa de luces cálidas (lámparas, velas, sol)"""
    if n not in _fo:
        if len(_fo)>3:_fo.pop(next(iter(_fo)))
        a=cv2.imread(f'{AQ}/flow/{n:02d}.png');w=int(PW*1.12);h=int(PH*1.12);a=cv2.resize(a,(w,h),interpolation=cv2.INTER_LANCZOS4);b=cv2.GaussianBlur(a,(0,0),1.5*Z);a=cv2.addWeighted(a,1.55,b,-.55,0)
        s=cv2.resize(a,(PW//4,PH//4),interpolation=cv2.INTER_AREA);lu=np.clip(s.max(2).astype(np.float32)-205,0,50)/50;ca_=np.clip((s[...,2].astype(np.float32)-s[...,0])/90,0,1);g=(s*(lu*(.35+.65*ca_))[...,None]).astype(np.uint8);g=cv2.addWeighted(cv2.GaussianBlur(g,(0,0),5*Z),1.1,cv2.GaussianBlur(g,(0,0),17*Z),1.4,0);g=cv2.convertScaleAbs(g,alpha=min(1.,11./max(1.,float(g.mean()))));_fo[n]=(a,g)
    return _fo[n]
_ym,_xm=np.mgrid[0:PH,0:PW].astype(np.float32);_ym=(_ym+.5)/PH;_xm=(_xm+.5)/PW
_pr={}
def _prof(n):
    """0 lejos .. 1 cerca: suelo que se acerca y laterales"""
    if n not in _pr:
        if len(_pr)>2:_pr.pop(next(iter(_pr)))
        h=HZ.get(n,.64);d=np.clip((_ym-h)/(1-h),0,1);d=d*d*(3-2*d);l=np.clip(np.abs(_xm-.5)*2-.35,0,1)/.65;l=l**1.6*.8;_pr[n]=cv2.GaussianBlur(np.maximum(d,l),(0,0),30*Z)
    return _pr[n]
def lamina(n,cam,t,dof=0.):
    """fondo con profundidad: lo cercano se mueve más que lo lejano; las luces titilan"""
    a,g=_fondo(n);D=_prof(n);z=1.02+(cam.z-1)*.72+.010*math.sin(t*.37);dx=(cam.cx-960)/1920+.0045*math.sin(t*.42);dy=(cam.cy-540)/1080+.003*math.sin(t*.5);K=.55+.55*D;q=1/(z*(1+(z-1)*.35*D+.010*D*math.sin(t*.37)))
    r=math.radians(cam.rot);X=_xm-.5;Y_=_ym-.5;xs=.5+dx*K+(X+Y_*r*.5625)*q;ys=.5+dy*K+(Y_-X*r*1.7778)*q;h,w=a.shape[:2];F=cv2.remap(a,(xs*w-.5).astype(np.float32),(ys*h-.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    gh,gw=g.shape[:2];s=4;G_=cv2.remap(g,(xs[::s,::s]*gw-.5).astype(np.float32),(ys[::s,::s]*gh-.5).astype(np.float32),cv2.INTER_LINEAR);fl=.30+.16*math.sin(t*3.1)+.10*math.sin(t*7.7+1)+.06*math.sin(t*13.3);F=cv2.add(F,cv2.convertScaleAbs(cv2.resize(G_,(PW,PH),interpolation=cv2.INTER_LINEAR),alpha=max(0,fl)))
    if dof>.03:
        k=cv2.resize(cv2.GaussianBlur(cv2.resize(F,(PW//2,PH//2),interpolation=cv2.INTER_AREA),(0,0),(1.2+4.2*dof)*Z/2),(PW,PH),interpolation=cv2.INTER_LINEAR);F=cv2.addWeighted(k,min(1,dof*1.6),F,1-min(1,dof*1.6),0)
    return F
BGT={}   # nombre de plato -> [(desde, número de imagen)]
def _im_bgr(F):return skia.Image.fromarray(cv2.cvtColor(F,cv2.COLOR_BGR2BGRA),colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kOpaque_AlphaType,copy=True)
TNOW=[0.]
class Cam:
    """encuadre sobre un plano de 1920x1080: centro cx,cy, zoom z"""
    def __init__(s,cx=960,cy=540,z=1.,rot=0,dof=0.):s.cx,s.cy,s.z,s.rot,s.dof=cx,cy,z,rot,dof
    def aplica(s,c,par=1.):
        z=1+(s.z-1)*par;c.translate(960,540);c.rotate(s.rot);c.scale(z,z);c.translate(-(960+(s.cx-960)*par),-(540+(s.cy-540)*par))
    def lim(s):
        m=960/s.z,540/s.z;s.cx=min(max(s.cx,m[0]),1920-m[0]);s.cy=min(max(s.cy,m[1]),1080-m[1]);return s
def plato(c,n,cam,luz=1.,ext=.04,mz=None):
    t=TNOW[0];cam=Cam(cam.cx,cam.cy,cam.z,cam.rot,cam.dof*.55);L=BGT[n];i=max([k for k,x in enumerate(L) if x[0]<=t] or [0]);q=L[i][1];u=(t-L[i][0])/.36 if i else 2;F=lamina(q,cam,t,cam.dof)
    if mz:F=cv2.addWeighted(lamina(mz[0],cam,t,cam.dof),mz[1],F,1-mz[1],0) if 0<mz[1]<1 else lamina(mz[0],cam,t,cam.dof) if mz[1]>=1 else F
    if u<1:   # cambio de plano: barrido con destello
        A_=lamina(L[i-1][1],cam,t,cam.dof);f=eio(u);x=int(PW*f);B_=np.empty_like(F);B_[:,:PW-x]=A_[:,x:] if x else A_
        if x:B_[:,PW-x:]=F[:,:x]
        k=int(60*Z*math.sin(math.pi*u))
        F=cv2.blur(B_,(k,1)) if k>2 else B_
    if luz<.995:F=cv2.convertScaleAbs(F,alpha=luz)
    c.drawImageRect(_im_bgr(F),skia.Rect.MakeWH(1920,1080),LIN1,skia.Paint())
def objeto(n):
    if ('p',n) not in _im:_im['p',n]=ski(cv2.imread(f'{AQ}/obj/{n}.png',cv2.IMREAD_UNCHANGED))
    return _im['p',n]
def obj(c,n,x,y,h,rot=0,a=1.,ancla='b',flip=False,sombra=0.,sx=1.,sy=1.):
    """objeto recortado; ancla b=base, c=centro, t=arriba"""
    im=objeto(n);w=h*im.width()/im.height()
    if sombra:c.drawOval(skia.Rect.MakeXYWH(x-w*.46,y-h*.035,w*.92,h*.08),pt('#05060c',sombra*a,blur=h*.02))
    c.save();c.translate(x,y);c.rotate(rot);c.scale(-sx if flip else sx,sy);o={'b':-h,'c':-h/2,'t':0}[ancla];p=skia.Paint(AntiAlias=True);p.setAlphaf(cl(a));c.drawImageRect(im,skia.Rect.MakeXYWH(-w/2,o,w,h),LIN,p);c.restore()
# ---------- rótulos
_COL={AM:'oro',BL:'blanco',RO:'rojo',VE:'verde','#7fe0ff':'hielo','#cfe3ff':'hielo','#5be08a':'verde'};_sp={}
def sprite(s,tam,colr):
    k=(s,round(tam),colr)
    if k not in _sp:
        if len(_sp)>400:_sp.clear()
        _sp[k]=skia.Image.fromarray(np.ascontiguousarray(A3.rot(s,round(tam),colr)),colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType,copy=True)
    return _sp[k]
def pon_s(c,im,x,y,a=1.):
    w,h=im.width()/Z,im.height()/Z;p=skia.Paint(AntiAlias=True);p.setAlphaf(cl(a));c.drawImageRect(im,skia.Rect.MakeXYWH(x-w/2,y-h/2,w,h),LIN1,p)
def cartel(c,s,x,y,tam,f=1.,color=AM,a=1.,rot=0,sub=None,z2=0,fuera=0.):
    """cifras y rótulos dorados con volumen"""
    if f<=0 or a<=0:return
    s=_lim(s);tm=tam*.90;w=A3.ancho(s,tm);tm=min(tm,tm*1680/max(w,1));z=eb(f);c.save();c.translate(x,y-fuera*40);c.rotate(rot);c.scale(z,z);pon_s(c,sprite(s,tm,_COL.get(color,'oro')),0,0,a*min(1,f*3))
    if sub:pon_s(c,sprite(_lim(sub),tam*.34,'blanco'),0,tam*.70,a)
    c.restore()
def panel(c,R,r=22,a=1.,crema=None):
    q=skia.RRect.MakeRectXY(R,r,r)
    for g,k in((18,.10),(11,.14),(5,.18)):c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(R.left()-g*.3,R.top()+6-g*.3,R.right()+g*.3,R.bottom()+6+g*.3),r+2,r+2),pt('#00020f',k*a))
    p=pt('#ffffff',a);p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,R.top()),skia.Point(0,R.bottom())],[col('#21306b' if not crema else crema,.96),col('#0b1233' if not crema else '#efe3c4',.96)]));p.setAlphaf(a);c.drawRRect(q,p)
    p=pt('#ffffff',a,w=4.4);p.setShader(skia.GradientShader.MakeLinear([skia.Point(R.left(),0),skia.Point(R.right(),0)],[col('#ffcc42'),col('#fff6d8'),col('#ffcc42')]));p.setAlphaf(a);c.drawRRect(q,p)
def redonda(c,cc,x,y,R):
    im=bola_img(cc);c.drawCircle(x,y,R+4,pt(BL));c.drawImageRect(im,skia.Rect.MakeXYWH(x-R*1.02,y-R*1.02,R*2.04,R*2.04),LIN,skia.Paint(AntiAlias=True))
NOMP=dict(IN='INDIA',ET='ETHIOPIA',JP='JAPAN',TW='TAIWAN',IR='IRAN',NP='NEPAL',TH='THAILAND',IL='ISRAEL',SA='SAUDI ARABIA')
def anio(c,cc,val,t,f=1.,x=40,y=36,a=1.,dig=None,tam=104,golpe=0.):
    """panel de «Doubled»: bandera redonda, país, año que rueda y barra frente a 2027"""
    if f<=0 or a<=0:return
    w,h=560,176;c.save();c.translate(x-(1-eo(f))*660,y);z=1+.06*golpe;c.scale(z,z);panel(c,skia.Rect.MakeWH(w,h),24,a);redonda(c,cc,66,62,43);n=NOMP.get(cc.upper(),cc);q=min(46,46*400/ancho(n,'M9',46));texto(c,n,128,52,'M9',q,BL,a,'l')
    texto(c,'YEAR',128,102,'M9',34,'#cfe3ff',a,'l');v=max(0,val);D=len(str(max(1,int(round(v)))));tm=58;wd=ancho('0','A',tm)*1.04;x0=128+ancho('YEAR ','M9',34)+10;c.save();c.clipRect(skia.Rect.MakeXYWH(x0-4,56,wd*D+12,58))
    for i in range(D):
        e=10**(D-1-i);q=v/e;fr=q%10
        if e>1:r=(v%e)/e;lim=1-1/e;fr=math.floor(q)%10+(max(0,(r-lim)/(1-lim)) if lim<1 else 0)
        k=math.floor(fr);u=fr-k
        for j,o in((k,-u),(k+1,1-u)):
            if abs(o)<.999:texto(c,str(int(j)%10),x0+wd*(i+.5),104+o*58,'A',tm,'#ffcc42',a)
    c.restore();R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(24,122,w-170,28),14,14);c.drawRRect(R,pt(BL,.16*a));p_=v/5787;B=(w-170)*p_;c.save();c.clipRRect(R,skia.ClipOp.kIntersect,True);p=skia.Paint();p.setShader(skia.GradientShader.MakeLinear([skia.Point(24,0),skia.Point(w-146,0)],[col('#5ce38c'),col('#ffd640'),col('#ff5c42')],[0,.6,1]));p.setAlphaf(a);c.drawRect(skia.Rect.MakeXYWH(24,122,B,28),p);c.restore();X=24+(w-170)*2027/5787;c.drawRect(skia.Rect.MakeXYWH(X-2,116,4,40),pt(BL,a))
    d=int(round(v))-2027;texto(c,f'{d:+d}' if d else '0',w-20,148,'M9',34,BL,a,'r');c.restore()
def ref2027(c,t,f=1.,y=214,x=70,a=1.):
    if f>0:texto(c,'REST OF THE WORLD: 2027',x-4-(1-eo(f))*660,y+34,'M9',30,BL,a,'l',borde=TIN)
def globo_txt(c,s,x,y,f,punta=(0,60),tam=44,a=1.,col_='#ffffff',tx=TIN):
    if f<=0 or a<=0:return
    s=_lim(s);z=eb(f);w=ancho(s,'M9',tam)+tam*1.3;h=tam*1.75;c.save();c.translate(x,y);c.scale(z,z);p=skia.Path();p.addRoundRect(skia.Rect.MakeXYWH(-w/2,-h/2,w,h),h*.42,h*.42);q=skia.Path();q.moveTo(-tam*.35,h*.30);q.lineTo(punta[0],punta[1]);q.lineTo(tam*.35,h*.30);q.close();o=skia.Op(p,q,skia.PathOp.kUnion_PathOp) or p;c.save();c.translate(0,8);c.drawPath(o,pt('#00020f',.4*a,blur=10));c.restore();c.drawPath(o,pt(col_,a));c.drawPath(o,pt(TIN,a,w=6));texto(c,s,0,tam*.34,'M9',tam,tx,a);c.restore()
def rayo_punt(c,P,t,color,r,a=1.):
    for x,y in P:c.drawCircle(x,y,r*2.4,pt(color,.22*a,blur=r));c.drawCircle(x,y,r,pt(color,a))
_R={}
def alea(n,m=4,s=0):
    if (n,m,s) not in _R:_R[n,m,s]=np.random.default_rng(s).random((n,m))
    return _R[n,m,s]
def petalos(c,t,n=60,cols=('#ff9a1f','#ffc52e','#ff5f7a'),v=110,a=1.,s=1,tam=9,w=1920,h=1080,viento=40):
    for i,(x,y,z,q) in enumerate(alea(n,4,s)):
        Y=(y*1300+t*v*(.6+.8*z))%1300-110;X=(x*(w+300)+math.sin(t*1.3+q*9)*50+t*viento*(.5+z))%(w+300)-150;r=tam*(.6+.8*z);c.save();c.translate(X,Y);c.rotate(q*360+t*140*(q-.5));c.scale(1,.35+.65*abs(math.sin(t*2.2+q*7)));c.drawOval(skia.Rect.MakeXYWH(-r,-r*.6,2*r,1.2*r),pt(cols[i%len(cols)],a*.95));c.restore()
def nieve(c,t,n=130,a=.9,s=3,v=85):
    for x,y,z,q in alea(n,4,s):c.drawCircle((x*2100+math.sin(t*.9+q*8)*36+t*18)%2100-90,(y*1200+t*v*(.5+z))%1200-60,1.6+4.4*z*z,pt('#ffffff',a*(.45+.55*z)))
def motas(c,t,n=50,color='#ffe9a8',a=.6,s=5,y0=0,y1=900):
    for x,y,z,q in alea(n,4,s):c.drawCircle((x*1960+math.sin(t*.5+q*9)*60)%1960-20,y0+(y*(y1-y0)-t*22*(.4+z))%(y1-y0),1.5+3.2*z,pt(color,a*(.3+.7*abs(math.sin(t*1.7+q*20))),blur=1.2))
def agua_ch(c,x0,y0,x1,y1,u,n=34,s=7,ab=70,color='#9be4ff',arco=160):
    """chorro de agua de (x0,y0) a (x1,y1); u=segundos desde que empieza"""
    if u<0:return
    for x,y,z,q in alea(n,4,s):
        f=(u*1.5+x)%1
        if f>u*1.5:continue
        X=lerp(x0,x1,f)+(y-.5)*ab*f;Y_=lerp(y0,y1,f)-math.sin(f*3.1416)*arco+(q-.5)*ab*f;r=5+11*z*(.4+f);c.drawCircle(X,Y_,r,pt(color,.75*(1-f*.35)));c.drawCircle(X-r*.3,Y_-r*.3,r*.35,pt('#ffffff',.9))
def salpica(c,x,y,u,n=26,s=9,R=170,color='#aeeaff'):
    if not 0<=u<.7:return
    for a_,b,z,q in alea(n,4,s):
        an=-math.pi*(.08+.84*a_);d=R*(.4+.9*b)*eo(u/.7);X=x+math.cos(an)*d;Y_=y+math.sin(an)*d+420*u*u;c.drawCircle(X,Y_,(4+9*z)*(1-u/.8),pt(color,.9*(1-u/.7)))
def confeti(c,t0,n=120,s=4,cols=('#ffd23f','#ff4d5e','#36c2ff','#5be08a','#ffffff')):
    if t0<0:return
    for i,(x,y,z,q) in enumerate(alea(n,4,s)):
        X=x*1920+math.sin(t0*2+q*9)*40;Y_=-80-y*700+t0*(330+260*z)
        if -30<Y_<1110:c.save();c.translate(X,Y_);c.rotate(q*360+t0*300*(q-.5));c.scale(1,math.cos(t0*6+q*9));c.drawRect(skia.Rect.MakeXYWH(-8,-5,16,10),pt(cols[i%len(cols)]));c.restore()
# ---------- mapa: el globo de «Doubled in Size» detrás de la misma interfaz
CEN=dict(IN=(80.0,22.6,3.3),NP=(84.3,28.15,.72),TH=(101.3,15.9,1.1),JP=(138.2,36.25,.8),BD=(89.9,24.25,.62),MM=(95.9,21.4,.85),KE=(37.9,.7,1.15),ET=(39.4,8.7,1.5),KR=(128.0,36.35,.55),KP=(127.0,40.1,.55),CN=(103,34.6,3.4),TW=(120.95,23.75,.26),PH=(121.1,16.6,.46),IR=(54.4,32.6,2.0),TR=(35.2,39.0,1.35),SA=(44.6,24.2,2.0),LA=(103.1,18.9,.62),EG=(29.6,26.4,1.5),IL=(34.93,31.25,.115))
class V3:
    """vista en 1920x1080 sobre la cámara 3D"""
    def __init__(s,cam,lon,lat,w):s.cam=cam;s.lon,s.lat,s.w=lon,lat,w;s.W,s.H=W,H;s.s=cam.px*rad(1)*math.cos(rad(lat))/Z
    def xy(s,lon,lat):p,_=s.cam.pr(GG.v3(lon,lat)[None]);return float(p[0][0]/Z),float(p[0][1]/Z)
def senda_pais(v,k):
    g=GG.G[k];p=skia.Path()
    for R,cc,r,ll,ar in g['L'][min(1,GG.lod(v.cam))]:
        for X in R:
            s,vi=v.cam.pr(X)
            if vi.mean()>.3:p.addPoly([skia.Point(float(a),float(b)) for a,b in s/Z],True)
    p.setFillType(skia.PathFillType.kEvenOdd);return p
def a_lienzo(c,F):c.drawImageRect(_im_bgr(F),skia.Rect.MakeWH(1920,1080),LIN1,skia.Paint())
_fl0=GG.flag;_verde=np.full((60,100,3),(56,108,22),np.uint8)
def _flag(cd,w=600):return _verde if cd=='SA' else _fl0(cd,w)
GG.flag=A3.flag=_flag;GG.tono=A3.tono=lambda cd:_flag(cd,300).reshape(-1,3).mean(0)
_v=open(AQ+'/v.py').read();N3=dict(np=np,cv2=cv2,math=math,W=PW,H=PH,Z=Z,FOCO=GG.FOCO,L=GG.L)
_r=np.random.RandomState(7);ST=_r.normal(size=(3200,3));ST/=np.linalg.norm(ST,axis=1)[:,None];N3.update(ST=ST,SM=_r.random(3200)**3.2)
exec(_v[_v.index('yy,xx=np.mgrid'):_v.index('NIEB=[')],N3);exec(_v[_v.index('def brillo_(F):'):_v.index('# ---------- subt')],N3)
def alt_(w,la):return min(2.62,rad(w)*math.cos(rad(la))*.8167)
VEC=sorted([k for k in GG.G if len(k)==2 and k!='AQ'],key=lambda k:-GG.G[k]['r'])
_CAS=ca.ImageSurface(ca.FORMAT_ARGB32,PW,PH)
def _limpia():
    cx=ca.Context(_CAS);cx.set_operator(ca.OPERATOR_CLEAR);cx.paint();return ca.Context(_CAS)
def mejor(a,b):return a if a>b else b
def pinta_globo(t,cam,act,vivo=0.,caras=True,sol=None,mudos=(),dim=0.):
    """planeta real, vecinos apagados en gris, protagonistas encendidos con halo y cara. act: {iso: dict(st, ex, h, r, mira, a, rmin)}"""
    al=cam.al;lo,la=GG.lonlat(cam.T);u=cl((math.log(al)-math.log(.004))/(math.log(.4)-math.log(.004)));E3.ex=(1.6+6*u*u)*(1-ss((al-.5)/.42))/6371000;E3.ex=0 if E3.ex*6371000<.05 else E3.ex;E3.hm=4900.;E3.rot=t*.0006;E3.noche=0;E3.sol=(GG.v3(lo-38,la*.4+16) if sol is None else np.asarray(sol)).astype(np.float32)
    F=N3['espacio'](cam,t);GG.globo(F,cam,.42*ss((al-.5)/.7));GG.fronteras(F,cam,.50);J=[]
    for k in VEC:
        g=GG.G[k]
        if k in act and act[k]['a']>.98 and act[k]['st'].get('onda',9)>8:continue
        X=GG.v3(*g['c'])
        if float(X@cam.P)/cam.d<(1/cam.d)-.12-rad(g['r']) or (g['r']*.0175*cam.px<3.5*Z and al>.5):continue
        if al<.5:
            p,_=cam.p1(X);R_=rad(max(g['b'][2]-g['b'][0],g['b'][3]-g['b'][1]))*cam.px
            if not(-R_<p[0]<PW+R_ and -R_<p[1]<PH+R_):continue
        J.append(k)
    if J:
        F1=F.copy();[GG.pais(F1,cam,k,dict(h=al*.005,onda=9.,esc=1.,u=9,alfa=1.)) for k in J];D_=(cv2.absdiff(F,F1).max(2)>0).astype(np.uint8);g_=cv2.convertScaleAbs(cv2.cvtColor(F1,cv2.COLOR_BGR2GRAY),alpha=.46,beta=16);K_=cv2.addWeighted(cv2.merge([cv2.convertScaleAbs(g_,alpha=1.16),g_,cv2.convertScaleAbs(g_,alpha=.95)]),.86,F1,.10,0);K_=cv2.addWeighted(K_,1-vivo,F1,vivo,0) if vivo>0 else K_;cv2.copyTo(K_,D_,F)
    L=sorted(act,key=lambda k:-GG.G[k]['r'])
    for k in L:GG.som_pais(cam,k,act[k]['st'],.5)
    GG.echa_sombra(F,3.)
    for k in L:GG.pais(F,cam,k,act[k]['st'])
    if al>.25:F[:]=cv2.add(F,cv2.convertScaleAbs(N3['rayos'](t),alpha=.35+.5*ss((al-.6)/.8)))
    N3['brillo_'](F);cx=_limpia();n=0;occ=[]
    for k in L:
        q=act[k];g=GG.G[k];p,vi=cam.p1(GG.v3(*(A3.POS.get(k) or g['c'])))
        if vi:occ.append((p,q))
    for k in VEC if caras else ():
        g=GG.G[k];r=g['r']*.0175*cam.px
        if k in act or k in mudos or r<30*Z or n>=9:continue
        p,vi=cam.p1(GG.v3(*(A3.POS.get(k) or g['c'])))
        if not vi or not(70*Z<p[0]<PW-70*Z and 60*Z<p[1]<PH-60*Z) or (p[0]<640*Z and p[1]<270*Z):continue
        h=sum(map(ord,k));n+=1;pq=(t+h*.37)%3.3;cx.save();A3.cara(cx,cam,k,A3.EX[('duda','meh','sorpresa','listo')[h%4]],(.5*math.sin(t*.8+h),.3*math.sin(t*.6+h)),0,.5,math.sin(cl(pq/.16)*math.pi) if pq<.16 else 0,dict(tcara=.8,u=9),.92);cx.restore()
    for k in L if caras else ():
        q=act[k];h=sum(map(ord,k));u=q.get('u',9)-.25
        if u<=0:continue
        g=GG.G[k];st={x:y for x,y in q['st'].items() if x in('h','Rm','esc')};nat=rad(g['r'])*A3.TAM.get(k,1.)*1.1*cam.px;rp=min(210*Z,max(nat,q.get('rmin',0)*Z));st['rpx']=rp;pq=(t*.9+h*.37)%3.3;b=cl(q['h']*1.12);cx.save()
        A3.cara(cx,cam,k,A3.EX[EXM.get(q['ex'],'feliz')],q['mira'],b,cl(.9-.75*q['r'],.1,1),math.sin(cl(pq/.16)*math.pi) if pq<.16 else 0,st,q['a'],1+.03*math.sin(t*2.2+h)+.09*b,max(.02,GG.mue(u,2.6,6)) if u<1.5 else 1.,0.,(b*.6,b*.6));cx.restore();q['rp']=rp/Z
    GG.mezcla(F,_CAS);return cv2.multiply(F,N3['VIG'],scale=1/255) if dim<=0 else cv2.convertScaleAbs(cv2.multiply(F,N3['VIG'],scale=1/255),alpha=1-dim)
