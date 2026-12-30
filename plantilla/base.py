"""base.py: crea las imágenes de satélite (Mercator, mundo en grados: x=lon, y=-merc(lat)).
python3 base.py mundo|atl|usa|parche NOMBRE LON LAT GRADOS [PX]"""
import numpy as np,cv2,sys,json,os
from PIL import Image;Image.MAX_IMAGE_PIXELS=None
S='/home/claude/n1/src/';D=os.path.dirname(os.path.abspath(__file__))+'/datos/'
M=lambda la:np.degrees(np.log(np.tan(np.pi/4+np.radians(np.clip(la,-85,85))/2)))
IM=lambda m:np.degrees(2*np.arctan(np.exp(np.radians(m)))-np.pi/2)
_c={}
def img(f):
    if f not in _c:_c[f]=cv2.imread(S+f,cv2.IMREAD_COLOR)
    return _c[f]
def equi(f,X,Y,interp=cv2.INTER_CUBIC):
    im=img(f);h,w=im.shape[:2]
    mx=((X+180)/360*w-.5).astype(np.float32);my=((90-IM(Y))/180*h-.5).astype(np.float32)
    return cv2.remap(im,np.tile(mx,(len(Y),1)),np.tile(my[:,None],(1,len(X))),interp,borderMode=cv2.BORDER_WRAP)
def nasa(X,Y):
    im=img('nasa/sat_merc.jpg');mx=((X+130)*60-.5).astype(np.float32);my=((M(62)-Y)*60-.5).astype(np.float32)
    return cv2.remap(im,np.tile(mx,(len(Y),1)),np.tile(my[:,None],(1,len(X))),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
base0=lambda f:60. if f=='nasa' else 15.
def anillos(res,box):
    """polígonos tierra y agua dentro de la caja"""
    from shapely.geometry import shape,box as B
    b=B(*box);T=[];A=[]
    if res=='f':
        me=[l.split() for l in open(S+'gshhsmeta_f.dat')];raw=np.memmap(S+'gshhs_f.dat',dtype='<f4',mode='r')
        for m in me:
            niv=int(m[0]);n=int(m[2]);la0,la1=float(m[3]),float(m[4]);off=int(m[5])//4
            if la1<box[1] or la0>box[3]:continue
            a=np.array(raw[off:off+2*n]).reshape(-1,2).astype(float)
            for k in(0,-360):
                q=a[:,0]+k
                if q.max()<box[0] or q.min()>box[2]:continue
                (T if niv in(1,3) else A).append(np.stack([q,a[:,1]],1))
        return T,A
    for f,o in(('/mnt/user-data/outputs/_archivo/dbl/ne/geojson/ne_10m_land.geojson',T),(S+'ne_10m_lakes.geojson',A)):
        for x in json.load(open(f))['features']:
            s=shape(x['geometry'])
            if s.is_empty or not s.intersects(b):continue
            for p in(s.geoms if hasattr(s,'geoms') else[s]):
                if p.intersects(b):T.append(np.array(p.exterior.coords)[:,:2]) if o is T else A.append(np.array(p.exterior.coords)[:,:2])
    return T,A
def rios(box,esc):
    L=[]
    for f in('ne_10m_rivers_lake_centerlines','ne_10m_rivers_north_america'):
        for x in json.load(open(S+f+'.geojson'))['features']:
            g=x['geometry'];r=x['properties'].get('scalerank',9) or 0
            if not g:continue
            for c in(g['coordinates'] if g['type'][0]=='M' else[g['coordinates']]):
                a=np.array(c)[:,:2]
                if a[:,0].max()<box[0] or a[:,0].min()>box[2] or a[:,1].max()<box[1] or a[:,1].min()>box[3]:continue
                L.append((a,r))
    return L
def ruido(h,w,ond,sem,cr=False):
    r=np.random.default_rng(sem);k=r.standard_normal((int(h/ond)+4,int(w/ond)+4)).astype(np.float32)
    n=cv2.resize(k,None,fx=ond,fy=ond,interpolation=cv2.INTER_CUBIC)[int(ond):int(ond)+h,int(ond):int(ond)+w]
    return 1-2*np.abs(n) if cr else n
def hace(nom,x0,x1,la0,la1,ppd,fuente,costa='n',q=91):
    W=round((x1-x0)*ppd);y1,y0=M(la1),M(la0);H=round((y1-y0)*ppd)
    X=x0+(np.arange(W)+.5)/ppd;T,A=anillos(costa,(x0,la0,x1,la1))
    # máscara tierra (antialias x2 en ancho de banda de 8 bits)
    mk=np.zeros((H,W),np.uint8);P=lambda a:np.round(np.stack([(a[:,0]-x0)*ppd,(y1-M(a[:,1]))*ppd],1)*16).astype(np.int32)
    for a in T:cv2.fillPoly(mk,[P(a)],255,cv2.LINE_AA,4)
    ag=np.zeros((H,W),np.uint8)
    for a in A:cv2.fillPoly(ag,[P(a)],255,cv2.LINE_AA,4)
    mk=np.minimum(mk,255-ag);del ag
    ds=max(1,int(round(ppd/30)));sm=cv2.resize(mk,(W//ds,H//ds),interpolation=cv2.INTER_AREA)
    dc=cv2.distanceTransform((sm<128).astype(np.uint8),cv2.DIST_L2,5)*(ds/ppd) # grados a la costa
    rio=np.zeros((H,W),np.uint8)
    if ppd>=50:
        for a,r in rios((x0,la0,x1,la1),ppd):
            gr=max(1,(7-min(r,6.5))*ppd/60*.42*(1 if ppd<300 else .42));cv2.polylines(rio,[P(a)],False,int(np.clip(60+gr*70,60,235)),max(1,round(gr)),cv2.LINE_AA,4)
    if ppd>=300:
        a=np.array([(-74.025,40.70),(-74.005,40.76),(-73.95,40.85),(-73.905,40.95),(-73.89,41.1),(-73.93,41.2),(-73.98,41.32),(-73.95,41.5),(-73.94,41.9),(-73.8,42.4),(-73.75,42.65)])
        t=np.linspace(0,1,len(a));tt=np.linspace(0,1,200);a=np.stack([np.interp(tt,t,a[:,0]),np.interp(tt,t,a[:,1])],1);cv2.polylines(mk,[P(a)],False,0,max(1,round(.017*ppd)),cv2.LINE_AA,4)
    out=np.zeros((H,W,3),np.uint8);B=360 if W>9500 else 700;PAD=int(max(24,ppd*.25))
    for r0 in range(0,H,B):
        a,b=max(0,r0-PAD),min(H,r0+B+PAD);Y=y1-(np.arange(a,b)+.5)/ppd
        # todo lo suave se calcula a baja resolución y se amplía (rápido en parches)
        r=max(1,int(ppd//120));Xl=X[:len(X)//r*r].reshape(-1,r).mean(1);Yl=Y[:len(Y)//r*r].reshape(-1,r).mean(1)
        def sube(z):
            if r==1:return z
            mx=((np.arange(W)+.5)/r-.5).astype(np.float32);my=((np.arange(b-a)+.5)/r-.5).astype(np.float32)
            return cv2.remap(z,np.tile(mx,(b-a,1)),np.tile(my[:,None],(1,W)),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        c=(nasa(Xl,Yl) if fuente=='nasa' else equi('bmng.jpg',Xl,Yl)).astype(np.float32)/255
        # color de tierra limpio junto a la costa (sin píxeles de mar)
        ml=cv2.resize(mk[a:b],(c.shape[1],c.shape[0]),interpolation=cv2.INTER_AREA).astype(np.float32)/255;pr=ppd/r/base0(fuente)
        kk=2*max(1,int(round(pr*1.6)))+1;w1=cv2.erode((ml>.97).astype(np.uint8),np.ones((kk,kk),np.uint8)).astype(np.float32);w1*=1-np.clip((c[...,0]-np.maximum(c[...,1],c[...,2])-.02)*30,0,1)
        nu,de=np.zeros_like(c),np.zeros_like(ml)
        for qq,z in((1.5,1.),(5,.02),(14,.0004)):nu+=cv2.GaussianBlur(c*w1[...,None],(0,0),pr*qq)*z;de+=cv2.GaussianBlur(w1,(0,0),pr*qq)*z
        lim=np.where(de[...,None]>1e-7,nu/np.maximum(de,1e-7)[...,None],np.array([.16,.30,.27],np.float32));ct=c*w1[...,None]+lim*(1-w1[...,None])
        cm=equi('bmng.jpg',Xl,Yl).astype(np.float32)/255 if fuente=='nasa' else c
        sr=cv2.cvtColor(equi('shadedrelief.jpg',Xl,Yl),cv2.COLOR_BGR2GRAY).astype(np.float32)/255
        sg=max(1.,ppd/r*.12);hp=sr-cv2.GaussianBlur(sr,(0,0),sg);rg=np.sqrt(cv2.GaussianBlur(hp*hp,(0,0),sg*2.2))
        LU=cv2.GaussianBlur(cm.mean(2),(0,0),max(1.,ppd/r/15*.8));LD=(LU-cv2.GaussianBlur(LU,(0,0),max(2.,ppd/r*.2)))
        c,hp,rg,LU,LD=[sube(z) for z in(ct,hp*np.clip(w1+.25,0,1),rg,LU,LD)]
        m=mk[a:b].astype(np.float32)/255;hh=b-a
        # --- tierra
        t=np.power(np.clip(c,0,1),.70);l=t.mean(2,keepdims=True);t=l+(t-l)*1.32;t*=np.array([.98,1.04,1.05],np.float32)
        base=60. if fuente=='nasa' else 15.
        t*=1+np.clip(hp,-.25,.25)[...,None]*(1.5 if fuente=='nasa' else 1.9)
        # detalle fino por debajo de la resolución real, según lo abrupto del terreno
        ond=ppd/base*2.6;am=.045 if nom=='usa' else .085;k=0;N0=ond
        while ond>=1.8 and ppd>base*1.2:
            # semillas por coordenada global para que no haya costuras entre tiras
            n=RU(nom,H,W,ond,k)[a:b]
            hs=cv2.Sobel(n,cv2.CV_32F,1,0,ksize=3)+cv2.Sobel(n,cv2.CV_32F,0,1,ksize=3)
            t*=(1+np.clip(hs*am*(ond/N0)**.55*(np.clip(rg*15-.12,.05 if fuente=='nasa' else .45,1.25)),-.30,.34))[...,None]
            t*=(1+n*.034*(ond/N0)**.4)[...,None];ond/=2;k+=1
        rr=rio[a:b,:,None].astype(np.float32)/255*.85;t=t*(1-rr)+np.array([.50,.40,.16],np.float32)*rr
        # --- mar turquesa
        lum=np.where(m>.5,.25,LU)
        d=cv2.resize(dc,(W,H),interpolation=cv2.INTER_LINEAR)[a:b] if H*W<3e7 else np.stack([np.interp(np.arange(W)/ds,np.arange(dc.shape[1]),dc[min(len(dc)-1,yy//ds)]) for yy in range(a,b)]).astype(np.float32)
        z=np.clip(lum/.30,0,1)*.62+np.exp(-d/.55)*.38+np.exp(-d/.10)*.12
        z=cv2.blur(z.astype(np.float32),(2*int(max(1,ppd*.03))+1,)*2);pts=[0,.3,.6,.85,1.12]
        col=np.array([[60,38,8],[92,66,14],[134,112,26],[166,152,52],[196,190,96]],np.float32)/255
        s=np.stack([np.interp(z,pts,col[:,i]) for i in range(3)],2).astype(np.float32)
        s*=(1+np.where(m>.02,0,LD)*1.6)[...,None]
        o=t*m[...,None]+s*(1-m[...,None])
        # sombra fina de costa
        o*=1-.32*np.exp(-d/.025)[...,None]*(1-m[...,None])
        out[r0:min(H,r0+B)]=(np.clip(o[r0-a:r0-a+min(B,H-r0)],0,1)*255+.5).astype(np.uint8)
    cv2.imwrite(D+nom+'.jpg',out,[cv2.IMWRITE_JPEG_QUALITY,q,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])
    p=D+'capas.json';J=json.load(open(p)) if os.path.exists(p) else {}
    J[nom]=dict(x0=x0,x1=x1,y0=-y1,y1=-y0,ppd=ppd,w=W,h=H);json.dump(J,open(p,'w'),indent=0);print(nom,W,H,os.path.getsize(D+nom+'.jpg')//1000,'KB')
_r={}
def RU(nom,H,W,ond,k):
    if (nom,k) not in _r:_r[nom,k]=ruido(H,W,ond,abs(hash_(nom))%9999+k,cr=True).astype(np.float16)
    return _r[nom,k].astype(np.float32)
def hash_(s):
    v=7
    for ch in s:v=(v*31+ord(ch))%1000003
    return v
if __name__=='__main__':
    q=sys.argv[1]
    if q=='mundo':hace('mundo',-180,180,-60,80,30,'bmng')
    if q=='atl':hace('atl',-130,20,7,61,60,'nasa')
    if q=='usa':hace('usa',-128,-64,23,51.5,110,'nasa','f')
    if q=='parche':
        n,lo,la,g=sys.argv[2],*map(float,sys.argv[3:6]);px=int(sys.argv[6]) if len(sys.argv)>6 else 3600
        dl=g*.62*np.cos(np.radians(la))/2;us=-129<lo<19 and 8<la<60
        hace(n,lo-g/2,lo+g/2,la-dl,la+dl,px/g,'nasa' if us else 'bmng','f')
