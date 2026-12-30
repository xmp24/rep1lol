"""Motor del mapa de "What If Every Country DOUBLED in Size?" (dbd2k) con una capa encima (skia y cairo sobre la misma memoria).
Las escenas dibujan en 1920x1080 sobre `c` (skia); pieza()/C()/fantasma() usan los países 3D, las banderas y las caras de Doubled.
Uso: ver escena.py -> cuadro(t). FLG[clave]=bandera o '#color' para pintar cualquier territorio de geo3.pkl."""
import sys,os,json,pickle,math
R0=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,R0+'/pm')
import g as GG,arte as A3,cairocffi as ca
import motor as MT
from motor import *
PW,PH,Z=GG.W,GG.H,GG.Z;W,H,FPS=1920,1080,60;E3=GG.E;rad=math.radians
AM='#ffd23f';RO='#ff3b46';BL='#ffffff';VE='#2fd27a';AZ='#3aa0ff';FA='#bfe6ff';OS='#0b1a2b';TIN='#150c0a'
# ---------- letra Fredoka para todo
MT._T['Fre']=skia.Typeface.MakeFromFile(D+'fuentes/fredoka.ttf');_f0=MT.fuente
_ESC={'A':.86,'B':.9,'M9':.98,'M8':.98,'M6':.96}
_CM=A3.FT['fredoka'].getBestCmap()
def _ok(s):return all(ord(q) in _CM for q in s if q!=' ')
def _fu(n,tam,s=None):
    if n not in _ESC or (s is not None and not _ok(s)):return _f0('M9' if n in _ESC else n,tam)
    k=('Fre',n,round(tam*4))
    if k not in MT._F:f=skia.Font(MT._T['Fre'],tam*_ESC[n]);f.setSubpixel(True);f.setEdging(skia.Font.Edging.kAntiAlias);MT._F[k]=f
    return MT._F[k]
def fuente(n,tam):return _fu(n,tam)
def ancho(s,n,tam):return _fu(n,tam,s).measureText(s)
_tx0=MT.texto
def texto(c,s,x,y,n='M8',tam=40,color='#ffffff',a=1.,al='c',borde=None,bw=None,sombra=True,extr=0,extc='#10243c'):
    if a<=0:return 0
    f=_fu(n,tam,s);w=f.measureText(s);x0=x-(w/2 if al=='c' else w if al=='r' else 0);b=skia.TextBlob.MakeFromString(s,f)
    if not b:return 0
    if borde:c.drawTextBlob(b,x0,y+tam*.05,pt('#141a34',a,w=tam*.2));c.drawTextBlob(b,x0,y,pt('#141a34',a,w=tam*.2))
    c.drawTextBlob(b,x0,y,pt(color,a));return w
MT.fuente,MT.ancho,MT.texto=fuente,ancho,texto
# ---------- tiempos y voces
TL=json.load(open(R0+'/tl.json'));T0={l['id']:l['a'] for l in TL['L']};T1={l['id']:l['b'] for l in TL['L']};DUR=TL['total'];ENV={k:{int(i):x for i,x in v.items()} for k,v in TL['ENV'].items()}
_t,FR=pickle.load(open(R0+'/terr.pkl','rb'));G={k:Geo(z,k) for k,z in _t.items()}
G['NO'].c=(9.6,61.3);G['SE'].c=(15.2,62.2);G['MY'].c=(102.4,4.3);G['HR'].c=(16.3,45.4);G['CR'].c=(-84.0,10.0);G['PA'].c=(-80.4,8.6);G['HU'].c=(19.2,47.1);G['AT'].c=(14.2,47.5);G['UR'].c=(30,27);G['EG'].c=(29.6,26.6);G['SY'].c=(38.4,35.);G['GC'].c=(-70,5.5);G['VE'].c=(-65.5,7.3);G['CA'].c=(-86.5,13.4);G['RU'].c=(95,62);G['SU'].c=(80,60);G['BI'].c=(78,22);G['PK'].c=(68.8,29.3);G['BD'].c=(90.2,24.1);G['SM'].c=(20.8,43.9);G['GE'].c=(43.8,42.1);G['AZ'].c=(48,40.4);G['UZ'].c=(63.5,41.8);G['HN'].c=(-86.6,14.8);G['BA'].c=(17.8,44.2);G['SK'].c=(19.5,48.75);G['EC'].c=(-78.4,-1.4);G['DW'].c=(9.3,50.4);G['DD'].c=(12.6,52.3);G['DE'].c=(10.4,51.0);G['AH'].c=(18.4,47.3);G['YU'].c=(19.0,44.1);G['CS'].c=(17.4,49.3);G['KO'].c=(127.6,38.);G['RX'].c=(20.9,44.0);G['IN'].c=(77.6,25.8);G['RS'].c=(20.7,44.2);G['MK'].c=(21.6,41.6);G['SI'].c=(14.8,46.1);G['XK'].c=(20.9,42.6);G['NI'].c=(-85.1,12.9);G['GT'].c=(-90.3,15.4);G['SV'].c=(-88.9,13.7);G['ME'].c=(19.25,42.8)
g3=GG.G
for k in G:
    if 'x_'+k in g3:g3['x_'+k]['c']=tuple(map(float,G[k].c))
# ---------- banderas: las de Doubled más las históricas (banderas.py)
FLG={};_IM={}
from banderas import HI
def fl(k):
    if k not in _IM:
        z=HI.get(k,k.lower());_IM[k]=bandera(z) if isinstance(z,str) else _sup(1200,750,z)
    return _IM[k]
def _sup(w,h,f):
    a=np.zeros((h,w,4),np.uint8);S=skia.Surface(a,colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType);f(S.getCanvas(),w,h);return skia.Image.fromarray(a.copy(),colorType=skia.kBGRA_8888_ColorType,copy=True).withDefaultMipmaps()
_fn={}
def _npf(f,w):
    k=(f,w)
    if k not in _fn:
        if f[0]=='#':r,g,b=[int(f[i:i+2],16) for i in(1,3,5)];_fn[k]=np.full((40,60,3),(b,g,r),np.uint8)
        else:
            im=fl(f);h=int(round(w*im.height()/im.width()));a=np.zeros((h,w,4),np.uint8);S=skia.Surface(a,colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType);S.getCanvas().clear(skia.ColorWHITE);S.getCanvas().drawImageRect(im,skia.Rect.MakeWH(w,h),LIN,skia.Paint(AntiAlias=True));_fn[k]=np.ascontiguousarray(a[...,:3].copy())
    return _fn[k]
_fl0,_to0=GG.flag,GG.tono
def flag(c,w=600):
    if c in FLG:return _npf(FLG[c],min(w,1200))
    if c[:2] in('f_','x_'):return _npf(c[2:],min(w,1200))
    return _fl0(c,w)
_tc={}
def tono(c):
    k=FLG.get(c) or (c[2:] if c[:2] in('f_','x_') else None)
    if not k:return _to0(c)
    if k not in _tc:_tc[k]=_npf(k,300).reshape(-1,3).mean(0)
    return _tc[k]
GG.flag=A3.flag=flag;GG.tono=A3.tono=tono
# ---------- lienzos: F imagen (BGR), OV capa encima compartida por skia y cairo
OV=np.zeros((PH,PW,4),np.uint8);SK=skia.Surface(OV,colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType);CV=SK.getCanvas();CA=ca.ImageSurface.create_for_data(memoryview(OV).cast('B'),ca.FORMAT_ARGB32,PW,PH,PW*4);CX=ca.Context(CA)
class St:pass
Q=St();Q.F=None;Q.t=0.;Q.cam=None
def vuelca():
    """pasa la capa a la imagen y la limpia"""
    if hasattr(SK,'flushAndSubmit'):SK.flushAndSubmit()
    CA.flush();a=OV[:,:,3];ys=np.flatnonzero(a.max(1))
    if not len(ys):return
    y,z=ys[0],ys[-1]+1;xs=np.flatnonzero(a[y:z].max(0));x,q=xs[0],xs[-1]+1;B=OV[y:z,x:q];D_=Q.F[y:z,x:q];al=255-B[:,:,3];D_[:]=cv2.add(cv2.multiply(D_,cv2.merge([al]*3),scale=1/255),B[:,:,:3].copy());B[:]=0;CA.mark_dirty()
class V3:
    """vista: misma interfaz que la de motor.py, sobre la cámara 3D. px en 1920x1080"""
    def __init__(s,cam,lon,lat,w):s.cam=cam;s.lon,s.lat,s.w=lon,lat,w;s.W,s.H=W,H;s.s=cam.px*rad(1)*math.cos(rad(lat))/Z;s.tilt=0
    def xy(s,lon,lat):p,_=s.cam.pr(GG.v3(lon,lat)[None]);return float(p[0][0]/Z),float(p[0][1]/Z)
    def xyn(s,L):L=np.asarray(L,float);p,_=s.cam.pr(GG.v3(L[:,0],L[:,1]));return p/Z
    def vis(s,L):L=np.asarray(L,float);return s.cam.pr(GG.v3(L[:,0],L[:,1]))[1]
    def ve(s,b,m=0):return True
    def bola(s,x,y):
        """punto de la esfera bajo un píxel (o el más cercano del borde)"""
        q=s.cam;d=q.f+(x*Z-q.ox)/GG.FOCO*q.r-(y*Z-q.oy)/GG.FOCO*q.u;d=d/np.linalg.norm(d);b=float(q.P@d);h=b*b-(float(q.P@q.P)-1);t=-b-math.sqrt(h) if h>0 else -b;X=q.P+d*t;return X/np.linalg.norm(X)
def senda_px(k,v,lod=None):
    g=g3['x_'+k];p=skia.Path()
    for R,cc,r,ll,ar in g['L'][GG.lod(v.cam) if lod is None else lod]:
        for X in R:
            s,vi=v.cam.pr(X)
            if vi.mean()>.3:p.addPoly([skia.Point(float(a),float(b)) for a,b in s/Z],True)
    p.setFillType(skia.PathFillType.kEvenOdd);return p
# ---------- piezas
def hab(k,t):
    e=ENV.get(k)
    if not e:return 0.
    i=int(t*60);return (e.get(i,0)+e.get(i+1,0)+e.get(i-1,0)+e.get(i-2,0))/4
def _caja_ll(b):return b
_VZ={'DE':'de','DW':'de','CA':'ca'}
def _hb(k):
    q=_VZ.get(k,k[2:] if k.startswith('ah') else k).lower();return hab(q,Q.t) if q in ENV else 0
def cont(g):return g3['x_'+g.n]['b']
HAL=(255,225,120)
def pieza(c,v,k,f=None,color=None,a=1.,dx=0,dy=0,rot=0,e=1.,alt=0,al=1,borde=None,bw=0,gris=0.,fant=0.,mapa=None,clip=None,caja=None,onda=None,ori=None,halo=None):
    if a<=.01:return
    if not isinstance(k,str):return pieza2d(c,v,k,f,a,dx,dy,rot,e,caja)
    vuelca();F=Q.F;cam=v.cam;K='x_'+k;g=g3[K];FLG[K]=f or color or '#8a93a0';h_=_hb(k) if alt>0 and not fant else 0
    if caja:g['b'],b0=caja,g['b']
    st=dict(h=max(cam.al*.005,(alt+9*h_)*Z/cam.px),esc=e*(1+.02*h_),alfa=a,u=9,canto=1 if alt>20 else 0)
    if abs(dx)+abs(dy)>.5 or abs(rot)>.2:
        x,y=v.xy(*g['c']);t=GG.lonlat(v.bola(x+dx,y+dy));st['Rm']=GG.rota(g['c'],t,-rot)
    if onda is not None:st['onda']=onda;st['ori']=ori or g['c']
    if fant>0:st.update(halo=(*HAL,1.0),h=max(st['h'],.02*cam.al))
    elif alt>0:st['halo']=(*HAL,(.30 if halo is None else halo)*a+.35*h_)
    if alt>14 and not fant and a>.6:GG.som_pais(cam,K,st,.45);GG.echa_sombra(F,3.)
    if fant>0:
        F1=F.copy();GG.pais(F1,cam,K,st);m=cv2.absdiff(F,F1).max(2);y=np.flatnonzero(m.max(1));
        if len(y):
            y0,y1=y[0],y[-1]+1;A_=F[y0:y1];B_=F1[y0:y1];T_=cv2.addWeighted(B_,.70,np.full_like(B_,(236,176,96)),.30,0);k_=cv2.convertScaleAbs(m[y0:y1],alpha=6*.74*a);k_=np.minimum(k_,int(255*.74*a));k_=cv2.merge([k_]*3);F[y0:y1]=cv2.add(cv2.multiply(A_,255-k_,scale=1/255),cv2.multiply(T_,k_,scale=1/255))
    elif gris>0:
        F1=F.copy();GG.pais(F1,cam,K,st);m=(cv2.absdiff(F,F1).max(2)>0).astype(np.uint8);q=cv2.cvtColor(F1,cv2.COLOR_BGR2GRAY);q=cv2.merge([cv2.convertScaleAbs(q,alpha=.66,beta=8)]*3);cv2.copyTo(cv2.addWeighted(q,gris,F1,1-gris,0),m,F)
    else:GG.pais(F,cam,K,st)
    if caja:g['b']=b0
def pieza2d(c,v,g,f,a,dx,dy,rot,e,caja):
    """trozo suelto (cristal) con su parte de la bandera"""
    z=g.g;z=max(z.geoms,key=lambda q:q.area) if hasattr(z,'geoms') else z;s=v.xyn(list(z.exterior.coords));q=skia.Path();q.addPoly([skia.Point(float(x),float(y)) for x,y in s],True);cx,cy=v.xy(*g.c);b=caja;P=v.xyn([(b[0],b[3]),(b[2],b[3]),(b[2],b[1]),(b[0],b[1])]);x0,y0,x1,y1=map(float,(*P.min(0),*P.max(0)))
    c.save();c.translate(cx+dx,cy+dy);c.rotate(rot);c.scale(e,e);c.translate(-cx,-cy);c.save();c.translate(8,14);c.drawPath(q,pt('#000000',.4*a,blur=8));c.restore()
    for i in range(10,0,-3):c.save();c.translate(0,i);c.drawPath(q,pt('#2a1512',a));c.restore()
    c.save();c.clipPath(q,skia.ClipOp.kIntersect,True);im=fl(f);w,h=x1-x0,y1-y0;r=im.width()/im.height();Wf,Hf=(w,w/r) if w/h>r else(h*r,h);p=skia.Paint(AntiAlias=True);p.setAlphaf(a);c.drawImageRect(im,skia.Rect.MakeXYWH((x0+x1-Wf)/2,(y0+y1-Hf)/2,Wf,Hf),LIN,p);c.restore();c.drawPath(q,pt('#1a0f0c',a,w=5/e));c.drawPath(q,pt('#eaf7ff',.8*a,w=1.6/e));c.restore()
def gris_(c,a):
    if a<=0:return
    vuelca();q=cv2.cvtColor(Q.F,cv2.COLOR_BGR2GRAY);cv2.addWeighted(cv2.merge([q]*3),min(1,a),Q.F,1-min(1,a),0,Q.F)
def noche(c,v,a=1.,luces=1.):pass # la hace el globo (E.noche), con luces reales
EXM=dict(normal='feliz',feliz='feliz',guau='sorpresa',triste='triste',enfado='enfado',picaro='listo',serio='meh',dormido='sueno')
class _Cap:
    def __enter__(s):CA.mark_dirty();return CX
    def __exit__(s,*a):CA.flush()
def _parp(k,t):
    if t<1.2:return 0
    p=(t+k*.37)%3.3;return math.sin(cl(p/.16)*math.pi) if p<.16 else 0
def cara_(v,K,x,y,r,t,ex,h,mira,sem,a):
    """cara de Doubled: r = medio ancho en px 1080"""
    if a<=.02 or r<7:return
    if hasattr(SK,'flushAndSubmit'):SK.flushAndSubmit()
    X=v.bola(x,y);lo,la=GG.lonlat(X);mx,my=mira;mx+=.22*math.sin(t*.9+sem);my+=.10*math.sin(t*1.3+sem*2);b=cl(h*1.15-.05);e=A3.EX[EXM.get(ex,'feliz')]
    with _Cap() as cx:cx.save();A3.cara(cx,v.cam,K,e,(cl(mx,-1,1),cl(my,-1,1)),b,.30+.65*(.5+.5*math.sin(t*9.3)),1. if ex=='dormido' else _parp(sem,t),dict(pcara=(lo,la),rpx=r*1.62*Z,u=9),a,1+.03*math.sin(t*2.3+sem)+.08*b,1.,0.,(b*.6,b*.6));cx.restore()
def cara(c,x,y,r,t,ex='normal',h=0.,mira=(0,0),sem=0,a=1.,K='x_CS'):cara_(Q.v,K,x,y,r,t,ex,h,mira,sem,a)
def C(c,v,k,r,t,ex='normal',quien=None,dx=0,dy=0,mira=(0,0),a=1.,pos=None):
    x,y=v.xy(*(pos or G[k].c));q=quien or k.lower();cara_(v,'x_'+k,x+dx,y+dy,r*1.42,t,ex,hab(q,t),mira,sum(map(ord,k))%7,a)
def fantasma(c,v,k,f,t,a=1.,esc=1.,ex='triste',dx=0,dy=0,r=60,quien=None,cara_e=None,cara_=True):
    if a<=0:return
    y=-70+math.sin(t*1.8)*12+dy;x=math.sin(t*1.1)*10+dx;pieza(c,v,k,f,a=a,dx=x,dy=y,e=esc,fant=1.)
    if cara_:X,Y_=v.xy(*G[k].c);cara(c,X+x,Y_+y,r,t,ex,hab(quien or k.lower(),t),a=a,K='x_'+k)
def hueco(c,v,k,a=1.,color='#0a1024'):
    if a<=0:return
    p=senda_px(k,v);c.drawPath(p,pt(color,.60*a));B=pt('#9fd8ff',.7*a,w=2.4);B.setPathEffect(skia.DashPathEffect.Make([12,9],-Q.t*14));c.drawPath(p,B)
def fronteras(c,v,a=.3):pass
# ---------- interfaz de Doubled: cifras con volumen, paneles azul noche con borde dorado
_COL={AM:'oro',BL:'blanco',RO:'rojo',VE:'verde',FA:'hielo'};_sp={}
def sprite(s,tam,colr):
    k=(s,round(tam),colr)
    if k not in _sp:
        if len(_sp)>500:_sp.clear()
        a=A3.rot(s,round(tam),colr);_sp[k]=skia.Image.fromarray(np.ascontiguousarray(a),colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType,copy=True)
    return _sp[k]
def pon_s(c,im,x,y,z=1.,a=1.,rot=0,al='c'):
    w,h=im.width()/Z,im.height()/Z;c.save();c.translate(x,y);c.rotate(rot);c.scale(z,z);p=skia.Paint(AntiAlias=True);p.setAlphaf(cl(a));x0=-w/2 if al=='c' else -w+w*.02 if al=='r' else 0;c.drawImageRect(im,skia.Rect.MakeXYWH(x0,-h/2,w,h),LIN,p);c.restore()
def tit(c,s,x,y,tam,f=1.,color=BL,a=1.,rot=0,borde='#071320',al='c'):
    if f<=0 or a<=0:return
    s=s.replace('→','>');tam*=.84;w=A3.ancho(s,tam)+tam*.5
    if al=='c' and c.getTotalMatrix().getTranslateX()==0:
        if w>1840:tam*=1840/w;w=1840
        x=max(w/2+26,min(W-w/2-26,x))
    pon_s(c,sprite(s,tam,_COL.get(color,'oro')),x,y,eb(f),a*min(1,f*3),rot,al)
def panel(c,R,r=20,a=1.):
    q=skia.RRect.MakeRectXY(R,r,r)
    for g,k in((16,.10),(9,.14),(4,.18)):c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(R.left()-g*.3,R.top()+5-g*.3,R.right()+g*.3,R.bottom()+5+g*.3),r+2,r+2),pt('#00020f',k*a))
    p=pt('#ffffff',a);p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,R.top()),skia.Point(0,R.bottom())],[col('#21306b',.95),col('#0b1233',.95)]));p.setAlphaf(a);c.drawRRect(q,p)
    p=pt('#ffffff',a,w=3.4);p.setShader(skia.GradientShader.MakeLinear([skia.Point(R.left(),0),skia.Point(R.right(),0)],[col('#ffcc42'),col('#ffffff'),col('#ffcc42')]));p.setAlphaf(a);c.drawRRect(q,p)
def caja(c,s,x,y,tam,f=1.,color=BL,fondo=OS,borde=AM,a=1.,rot=0,ic=None,bn=None,n='M9'):
    if f<=0 or a<=0:return
    z=eb(f);ex=tam*1.5 if ic or bn else 0;w=ancho(s,n,tam)+tam*1.1+ex;h=tam*1.6
    if c.getTotalMatrix().getTranslateX()==0:x=max(w/2+20,min(W-w/2-20,x))
    c.save();c.translate(x,y);c.rotate(rot);c.scale(z,z);panel(c,skia.Rect.MakeXYWH(-w/2,-h/2,w,h),h*.30,a)
    if ic:imagen(c,icono(ic,borde),-w/2+tam*1.15,0,tam*1.2,a)
    if bn:ban(c,bn,-w/2+tam*1.2,0,tam*1.35)
    texto(c,s,ex/2,tam*.35,n,tam,{RO:'#ff7a7a',VE:'#7dffb0'}.get(color,color),a);c.restore()
def redonda(c,k,x,y,R):
    im=fl(k);h=2*R;w=h*im.width()/im.height();c.drawCircle(x,y,R+4,pt(BL));c.save();p=skia.Path();p.addCircle(x,y,R);c.clipPath(p,skia.ClipOp.kIntersect,True);c.drawImageRect(im,skia.Rect.MakeXYWH(x-w/2,y-R,w,h),LIN,skia.Paint(AntiAlias=True));q=skia.Paint(AntiAlias=True);q.setShader(skia.GradientShader.MakeRadial(skia.Point(x-R*.35,y-R*.45),R*1.7,[col('#ffffff',.35),col('#ffffff',0),col('#000014',.45)],[0,.45,1]));c.drawCircle(x,y,R,q);c.restore()
_LF={1:'CS',2:'UR',3:'SEU',4:'SG',5:'GC',6:'CA',7:'DD',8:'AH',9:'PK',10:'YU',11:'SU'}
def lapida(c,n,años,t,num,a=1.):
    if t<0 or a<=0:return
    z=eb(cl(t/.3));wn=max(ancho(n,'M9',48),ancho(años,'M9',36));w=max(560,wn+170);h=176;c.save();c.translate(40,36);c.scale(z,z);panel(c,skia.Rect.MakeWH(w,h),24,a);redonda(c,_LF[num],66,62,43)
    texto(c,n,128,57,'M9',48,BL,a,'l');texto(c,años,128,100,'M9',36,'#ffcc42',a,'l');R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(24,122,w-150,28),14,14);c.drawRRect(R,pt(BL,.16*a));B=(w-150)*(num-1+eo(t/1.2))/11
    c.save();c.clipRRect(R,skia.ClipOp.kIntersect,True);p=skia.Paint();p.setShader(skia.GradientShader.MakeLinear([skia.Point(24,0),skia.Point(w-126,0)],[col('#5ce38c'),col('#ffd640'),col('#ff5c42')],[0,.6,1]));p.setAlphaf(a);c.drawRect(skia.Rect.MakeXYWH(24,122,B,28),p);c.restore();texto(c,f'{num}/11',w-112,148,'M9',34,BL,a,'l')
    imagen(c,icono('ghost','#bfe6ff'),40,h+27+math.sin(t*3)*3,34,a);texto(c,'GHOST COUNTRY',64,h+36,'M9',23,BL,a,'l',borde=TIN);c.restore()
def año(c,s,t=1.,a=1.,color=BL,x=1880,y=128,tam=120):
    if a>0:pon_s(c,sprite(str(s),tam*.86,_COL.get(color,'blanco')),x+14,y-32,1,a,0,'r')
def sello(c,s,x,y,tam,t,color=RO,rot=-8):
    if t<0:return
    f=cl(t/.12);z=lerp(2.4,1,ei(f));a=cl(t/.07);w=ancho(s,'A',tam);c.save();c.translate(x,y);c.rotate(rot);c.scale(z,z);R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2-tam*.35,-tam*.66,w+tam*.7,tam*1.3),tam*.22,tam*.22);c.save();c.translate(4,8);c.drawRRect(R,pt('#00020f',.4*a,blur=8));c.restore();c.drawRRect(R,pt('#fff8e6',a));c.drawRRect(R,pt(color,a,w=tam*.1));texto(c,s,0,tam*.32,'A',tam,color,a);c.restore()
def ban(c,k,x,y,w,f=1.,a=1.,rot=0,onda_=0,t=0):
    if f<=0 or a<=0:return
    z=eb(f);im=fl(k);h=w*im.height()/im.width();c.save();c.translate(x,y);c.rotate(rot);c.scale(z,z);R=skia.Rect.MakeXYWH(-w/2,-h/2,w,h);q=skia.RRect.MakeRectXY(R,w*.045,w*.045);c.save();c.translate(3,8);c.drawRRect(q,pt('#00020f',.5*a,blur=9));c.restore();c.save();c.clipRRect(q,skia.ClipOp.kIntersect,True);p=skia.Paint(AntiAlias=True);p.setAlphaf(a);c.drawImageRect(im,R,LIN,p)
    p=skia.Paint();u=w*(.5*math.sin(Q.t*2));p.setShader(skia.GradientShader.MakeLinear([skia.Point(-w/2+u*.1,0),skia.Point(w/2+u*.1,h*.3)],[col('#ffffff',.20*a),col('#000000',.16*a),col('#ffffff',.14*a),col('#000000',.18*a)]));c.drawRect(R,p);c.restore();c.drawRRect(q,pt('#ffcc42',a,w=max(3,w*.018)+2));c.drawRRect(q,pt(BL,a,w=max(1.5,w*.008)));c.restore()
def ico(c,n,x,y,w,f=1.,color=BL,rot=0,flip=False,a=1.):
    if f<=0 or a<=0:return
    z=eb(f);imagen(c,icono(n,'#00020f'),x+3,y+7,w*z*1.02,a*.45,rot,flip)
    for dx,dy in((-3,0),(3,0),(0,-3),(0,4),(-2,-2),(2,2),(2,-2),(-2,3)):imagen(c,icono(n,'#1a1030'),x+dx,y+dy,w*z,a,rot,flip)
    imagen(c,icono(n,color),x,y,w*z,a,rot,flip)
def chincheta(c,v,lon,lat,s,f=1.,color='#ffd23f',sub=None,dx=0,dy=-120,tam=44,a=1.,ic=None):
    if f<=0 or a<=0:return
    k=.8;x,y=v.xy(lon,lat);g=eb(f);tx,ty=x+dx*k*g,y+dy*k*g
    for q,w_ in((TIN,9),(BL,4)):c.drawLine(x,y,tx,ty,pt(q,a,w=w_))
    c.drawCircle(x,y,10,pt(TIN,a));c.drawCircle(x,y,7,pt('#ffcc42',a));caja(c,s,tx,ty-tam*.5*k,tam*k*1.02,min(1,f),a=a)
def rot3(c,s,y=1010,f=1.,a=1.,tam=38):caja(c,s,W/2,y,tam,f,a=a)
def rc(c,x,y,w,h,k):c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),pt(k))
def est(c,x,y,r,k,rot=0):
    p=skia.Path();p.addPoly([skia.Point(x+math.sin(math.radians(rot)+i*math.pi/5)*(r if i%2==0 else r*.4),y-math.cos(math.radians(rot)+i*math.pi/5)*(r if i%2==0 else r*.4)) for i in range(10)],True);c.drawPath(p,pt('#1a1030',w=6));c.drawPath(p,pt(k))
SFX=[];TB=[]
def S(t,n,db=-14):SFX.append((round(t,3),n,db))
s=lambda i,o=0:T0[i]+o
e=lambda i,o=0:T1[i]+o
F=lambda t,a,d=.5:cl((t-a)/d)
def W_(i,n):
    for l in TL['L']:
        if l['id']==i:return l['w'][n]
def res(x):x=cl(x);return 1-math.cos(x*7.5)*math.exp(-5*x) if x<1 else 1.
def temb(t,t0,d=.5,k=14):
    f=1-F(t,t0,d);return (math.sin(t*91)*k*f*f,math.cos(t*77)*k*f*f) if t>=t0 and f>0 else (0,0)
def polvo(c,x,y,t,r=60,sem=0,color='#d9d2c4'):
    if 0<=t<.9:
        R=rnd(24,sem);f=eo(t/.9)
        for i in range(12):a=R[i]*6.28;d=r*(.4+R[i+12])*f;c.drawCircle(x+math.cos(a)*d,y+math.sin(a)*d*.6,r*.18*(1+f),pt(color,.5*(1-f),blur=r*.08))
def onda_choque(v,lon,lat,u,mx=20):
    if 0<u<1.3:
        with _Cap() as cx:A3.onda3(cx,v.cam,GG.v3(lon,lat),u,mx)
