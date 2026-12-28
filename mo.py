# mo.py : motor de piezas (cada país es una pieza recortada que se mueve, gira, salta y cae sobre el mapa)
import json,math,os,functools,numpy as np,cv2,cairocffi as ca
cv2.setNumThreads(1); W,H=1080,1920; Z=1.0; rad=math.radians
cl=lambda x,a=0.,b=1.: a if x<a else b if x>b else x
ss=lambda x:(lambda x:x*x*(3-2*x))(cl(x)); eo=lambda x:1-(1-cl(x))**3; ei=lambda x:cl(x)**3; mix=lambda a,b,u:a+(b-a)*u
mue=lambda t,f=2.,k=6.: 1-math.exp(-k*max(0,t))*math.cos(2*math.pi*f*max(0,t)) if t>0 else 0.
s5=lambda x:(lambda x:x*x*x*(x*(6*x-15)+10))(cl(x))
hsh=lambda n:(math.sin(n*127.1+311.7)*43758.5453)%1
def back(u): u=cl(u); c=1.7; return 1+(c+1)*(u-1)**3+c*(u-1)**2
G={}; POS={}
_s=open('arte_src.py').read(); from fontTools.ttLib import TTFont; from fontTools.pens.recordingPen import DecomposingRecordingPen
FT={k:TTFont(f'assets/{k}.ttf') for k in('fredoka','lilita')}
exec(_s[_s.index('def lg('):_s.index('# ---------------- caras')])
exec(_s[_s.index('EX=dict('):_s.index('TAM=dict(')]); EX.update(dormido=(1.,.0,.05,.3,.12),susto=(-.04,.45,.30,-.2,.3),mareo=(.30,.1,.2,-.3,.4))
_l=_s.split('\n'); _i0=next(i for i,l in enumerate(_l) if l.startswith('def cara(')); _i1=next(i for i in range(_i0,len(_l)) if 'def halo(' in _l[i]); _i2=next(i for i in range(_i1,len(_l)) if 'cx.pop_group_to_source()' in _l[i])
exec('def _cara(cx,c,ex_,mir,boca,anc,bl,rp,Z,ce=(0,0)):\n    lid,bh,ba,so,mo=ex_; lw=max(.052,1.7*Z/rp); ink=(.135,.075,.055); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.set_line_join(ca.LINE_JOIN_ROUND); lid=max(lid,bl); oy=-.27; rx,ry=.285,.355+max(0,-lid)*1.1\n'+'\n'.join(_l[_i1:_i2]),globals())
PZ=json.load(open('pz.json')); IMG={}; TONO={}
for c,i in PZ.items():
    a=cv2.imread(f'pz/{c}.png',-1); m=[a]
    while min(m[-1].shape[:2])>14 and max(m[-1].shape[:2])>40: q=m[-1]; m.append(cv2.resize(q,((q.shape[1]+1)//2,(q.shape[0]+1)//2),interpolation=cv2.INTER_AREA))
    IMG[c]=m; s=a[a[...,3]>200][:,:3]; TONO[c]=s.mean(0) if len(s) else np.array([150,150,150.]); i['hx']=i['x']+i['w']/2/i['k']; i['hy']=i['y']+i['h']/2/i['k']; i['tam']=max(i['w'],i['h'])/i['k']
tono=lambda c:TONO.get(c,np.array([180,190,200.]))
def lienzo(): a=np.zeros((H,W,4),np.uint8); S=ca.ImageSurface.create_for_data(memoryview(a).cast('B'),ca.FORMAT_ARGB32,W,H); return (S,a),ca.Context(S)
def mezcla(F,S): S[0].flush(); a=S[1]; F[:]=cv2.add(cv2.multiply(F,cv2.merge([255-a[...,3]]*3),scale=1/255),a[...,:3].copy())
@functools.lru_cache(4000)
def _face(c,ex,mx,my,bo,an,bl,n):
    a=np.zeros((n,n,4),np.uint8); S=ca.ImageSurface.create_for_data(memoryview(a).cast('B'),ca.FORMAT_ARGB32,n,n); cx=ca.Context(S); cx.translate(n/2,n/2+n*.03); cx.scale(n/2.6,n/2.6); _cara(cx,c,EX[ex],(mx/2,my/2),bo/6,.35+an*.2,bl/2,n/2.6,1.); S.flush(); return a
def face(c,ex,mir=(0,0),boca=0,anc=0,bl=0,rp=60): n=64 if rp<26 else 128 if rp<56 else 256 if rp<120 else 512; return _face(c,ex,int(round(cl(mir[0],-1,1)*2)),int(round(cl(mir[1],-1,1)*2)),int(round(cl(boca)*6)),int(round(anc)),int(round(bl*2)),n)
def parp(c,t): p=(t+sum(map(ord,c))*.37)%3.3; return math.sin(cl(p/.16)*math.pi) if p<.16 else 0
def blit(F,a,x0,y0,al=1.):
    h,w=a.shape[:2]; X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(F.shape[1],x0+w),min(F.shape[0],y0+h)
    if X1<=X0 or Y1<=Y0: return
    a=a[Y0-y0:Y1-y0,X0-x0:X1-x0]; a=cv2.convertScaleAbs(a,alpha=al) if al<1 else a; D=F[Y0:Y1,X0:X1]; D[:]=cv2.add(cv2.multiply(D,cv2.merge([255-a[...,3]]*3),scale=1/255),a[...,:3])
class P: # pieza: x,y px pantalla del centro ; s px por px de la imagen base ; a ángulo ; h altura px ; sx,sy aplaste
    __slots__='c x y s a h al ex mir bo an gr sx sy cara fx fa'.split()
    def __init__(p,c,x,y,s,a=0.,h=0.,al=1.,ex='feliz',mir=(0,0),bo=0.,an=0,gr=None,sx=1.,sy=1.,cara=True,fx=None,fa=None): p.fa=fa; p.c,p.x,p.y,p.s,p.a,p.h,p.al,p.ex,p.mir,p.bo,p.an,p.gr,p.sx,p.sy,p.cara,p.fx=c,x,y,s,a,h,al,ex,mir,bo,an,gr,sx,sy,cara,fx
def warp(c,s,a,sx=1.,sy=1.,lim=1500):
    m=IMG[c]; k=0; e=s
    while e<.5 and k+1<len(m): k+=1; e*=2
    im=m[k]; h,w=im.shape[:2]; e=s*IMG[c][0].shape[1]/w; co,si=math.cos(a),math.sin(a); A=np.array([[co*e*sx,-si*e*sy],[si*e*sx,co*e*sy]]); w2=int(abs(A[0,0])*w+abs(A[0,1])*h)+4; h2=int(abs(A[1,0])*w+abs(A[1,1])*h)+4; return im,A,w,h,w2,h2
def cuerpo(p,t,vis=(W,H)):
    im,A,w,h,w2,h2=warp(p.c,p.s,p.a,p.sx,p.sy); X,Y=p.x-w2/2,p.y-p.h-h2/2
    if X>vis[0] or Y>vis[1] or X+w2<0 or Y+h2<-80 or w2<2 or h2<2: return None
    # recorta a pantalla para piezas enormes
    x0,y0=math.floor(X),math.floor(Y); cx0,cy0=max(0,-x0-4),max(0,-y0-4); ww=min(w2,vis[0]+4-x0)-cx0; hh=min(h2,vis[1]+4-y0)-cy0
    T=np.float32([[A[0,0],A[0,1],w2/2+X-x0-(A[0,0]*w+A[0,1]*h)/2-cx0],[A[1,0],A[1,1],h2/2+Y-y0-(A[1,0]*w+A[1,1]*h)/2-cy0]]); b=cv2.warpAffine(im,T,(int(ww)+1,int(hh)+1),flags=cv2.INTER_LINEAR); return b,x0+cx0,y0+cy0
def grosor(b,g,c):
    g=int(cl(round(g),1,60)); al=cv2.copyMakeBorder(b[...,3],0,g,0,0,cv2.BORDER_CONSTANT,value=0); e=cv2.dilate(al,np.ones((g+1,1),np.uint8),anchor=(0,g)); q=np.clip(tono(c)*.42,0,255); return cv2.merge([cv2.convertScaleAbs(e,alpha=float(v)/255) for v in q]+[e])
def pinta(F,L,t,sombra=.45,espuma=1.,luz=(.45,.62)):
    """L lista de P ordenada de abajo a arriba"""
    q=4; h,w=H//q,W//q; esp=np.zeros((h,w),np.uint8); so1=np.zeros((h,w),np.uint8); so2=np.zeros((h,w),np.uint8); V=[]
    for p in L:
        r=cuerpo(p,t)
        if r is None: V.append(None); continue
        b,x,y=r; V.append(r); a=b[...,3]
        if a.shape[0]<6 or a.shape[1]<6: continue
        m=cv2.resize(a,(max(1,a.shape[1]//q),max(1,a.shape[0]//q)),interpolation=cv2.INTER_AREA); m=cv2.convertScaleAbs(m,alpha=p.al) if p.al<1 else m
        def mete(B,X,Y):
            X,Y=int(X)//q,int(Y)//q; X0,Y0,X1,Y1=max(0,X),max(0,Y),min(w,X+m.shape[1]),min(h,Y+m.shape[0])
            if X1>X0 and Y1>Y0: B[Y0:Y1,X0:X1]=np.maximum(B[Y0:Y1,X0:X1],m[Y0-Y:Y1-Y,X0-X:X1-X])
        if p.h<8: mete(esp,x,y+p.h+3); mete(so1,x+7,y+p.h+15)
        else: mete(so2,x+p.h*luz[0]+8,y+p.h+p.h*luz[1]*.35+16)
    if espuma: e=cv2.GaussianBlur(esp,(0,0),7); e=cv2.resize(e,(W,H)); F[:]=cv2.add(F,cv2.merge([cv2.convertScaleAbs(e,alpha=v*espuma) for v in(.30,.34,.26)]))
    def osc(B,k,g): 
        if B.any(): b=cv2.resize(cv2.GaussianBlur(B,(0,0),g),(W,H)); m=cv2.convertScaleAbs(b,alpha=-k,beta=0); m=255-m; F[:]=cv2.multiply(F,cv2.merge([m]*3),scale=1/255)
    osc(so1,sombra,2.2); hecho=False
    for p,r in zip(L,V):
        if r is None: continue
        if p.h>=8 and not hecho: osc(so2,sombra,5.); hecho=True
        b,x,y=r; g=p.gr if p.gr is not None else cl(p.s*22,2,26); blit(F,grosor(b,g,p.c),x,y,p.al); blit(F,b,x,y,p.al)
    return V
def caras(F,L,t,mn=11,mx=190):
    for p in L:
        i=PZ[p.c]
        if not p.cara: continue
        rp=(p.fx or min(i['fr']*p.s*1.05,mx))
        if rp<mn: continue
        dx,dy=(i['fx']-i['w']/2)*p.s*p.sx,(i['fy']-i['h']/2)*p.s*p.sy; co,si=math.cos(p.a),math.sin(p.a); X,Y=p.x+co*dx-si*dy,p.y-p.h+si*dx+co*dy
        if not(-rp<X<W+rp and -rp<Y<H+rp): continue
        f=face(p.c,p.ex,p.mir,p.bo,p.an,parp(p.c,t) if p.ex not in('susto','alucina') else 0,rp); n=f.shape[0]; z=rp*2.6/n; pon(F,f,X,Y,z,p.al,p.a if p.fa is None else p.fa)
# ---------- mar
def _mar():
    f='mar.npy'
    if os.path.exists(f): return np.load(f)
    r=np.random.RandomState(3); n=1024; a=np.zeros((n,n),np.float32)
    for k,g in((8,1.),(16,.6),(40,.35),(90,.16)): q=r.rand(k,k).astype(np.float32); q=np.tile(q,(3,3)); q=cv2.resize(q,(3*n,3*n),interpolation=cv2.INTER_CUBIC)[n:2*n,n:2*n]; a+=q*g
    a=(a-a.min())/(a.max()-a.min()); ri=np.clip(1-np.abs(a*7%1-.5)*9,0,1); ri=np.maximum(ri,0)*.5; b=np.stack([150+34*(a-.5)+30*ri,96+34*(a-.5)+30*ri,30+24*(a-.5)+22*ri],-1); b=cv2.GaussianBlur(b.astype(np.float32),(0,0),1.); np.save(f,b.clip(0,255).astype(np.uint8)); return np.load(f)
MAR=_mar()
def mar(cam,t,k=.10): # cam=(x,y,s,ang)
    x,y,s=cam[:3]; e=max(.55,min(2.2,s*k)); T=np.float32([[1/e,0,((x*s-W/2)/e+t*9)%1024],[0,1/e,((y*s-H/2)/e+t*5)%1024]]); F=cv2.warpAffine(MAR,T,(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_WRAP); return F
_y,_x=np.mgrid[0:H:4,0:W:4]; _d=np.hypot((_x-W/2)/700,(_y-H/2)/1150); VIG=cv2.merge([cv2.resize((255*(1-.55*np.clip(_d-.55,0,1))).astype(np.uint8),(W,H))]*3)
def vin(F): F[:]=cv2.multiply(F,VIG,scale=1/255)
# ---------- texto e iconos
def letra(cx,s,x,y,tam,col=(1,1,1),b=.2,ang=0,z=1.):
    if z<=.02: return
    an=ancho(s,tam); cx.save(); cx.translate(x,y); cx.rotate(ang); cx.scale(z,z); cx.set_line_join(ca.LINE_JOIN_ROUND); traza(cx,s,-an/2,0,tam); cx.set_source_rgb(.05,.04,.09); cx.set_line_width(tam*b); cx.stroke(); traza(cx,s,-an/2,0,tam); cx.set_source_rgb(*col); cx.fill(); cx.restore()
def caja_(cx,x,y,w,h,r=30,co=(.07,.06,.16),a=.92):
    for q,k in((7,(1,.80,.26)),(0,co)): rr_(cx,x-q,y-q,w+2*q,h+2*q,r+q); cx.set_source_rgba(*k,a); cx.fill()
def rr_(cx,x,y,w,h,r): cx.new_sub_path(); cx.arc(x+w-r,y+r,r,-math.pi/2,0); cx.arc(x+w-r,y+h-r,r,0,math.pi/2); cx.arc(x+r,y+h-r,r,math.pi/2,math.pi); cx.arc(x+r,y+r,r,math.pi,1.5*math.pi); cx.close_path()
def titulo(F,L_,y,t,t0,t1,tam=104):
    for i,(s,c) in enumerate(L_): e=.6 if t0<=0 else 0; texto(F,t-t0+e-.07*i,s,540,y+i*tam*1.08,min(tam,tam*960/ancho(s,tam)),c,t1-t0+e)
class Voz:
    def __init__(v,k,T):
        pass
        v.I=[]
        for i,l in enumerate(json.load(open('todo.json'))[k]): q=dict(l,t=T[i],d=l['d']); v.I.append(q)
    def habla(v,t):
        for l in v.I:
            if l['t']<=t<l['t']+l['d']: return l,t-l['t']
        return None,0
    def boca(v,c,t):
        l,u=v.habla(t)
        if not l or l['c']!=c: return 0.
        e=l['env']; a=int(u*60); return cl(sum(e[min(max(a+j,0),len(e)-1)] for j in(-1,0,1))/3*1.1-.05)
    def sub(v,F,t,y=1500):
        l=next((z for z in v.I[::-1] if z['t']-.02<=t<z['t']+z['d']+.10),None)
        if not l: return
        w=l['tx'].split(); L_=[len(x)+1.5+(3 if x[-1] in '.!?…,' else 0) for x in w]; tot=sum(L_); u=cl((t-l['t'])/l['d'],0,.999)*tot; a=0
        for k,x in enumerate(L_):
            if a+x>u: break
            a+=x
        G_=[]; cur=[]
        for i,x in enumerate(w):
            if cur and sum(ancho(w[j].upper(),88)+22 for j in cur+[i])>900: G_.append(cur); cur=[]
            cur.append(i)
        G_.append(cur); g_=next(q for q in G_ if k in q); tam=88; esp=22; wt=sum(ancho(w[j].upper(),tam) for j in g_)+esp*(len(g_)-1); x=(W-wt)/2; S,cx=lienzo(); cx.set_line_join(ca.LINE_JOIN_ROUND)
        for j in g_:
            s=w[j].upper(); an=ancho(s,tam); z=1+.14*(j==k)*math.exp(-7*max(0,(u-a)/tot*l['d'])); cx.save(); cx.translate(x+an/2,y); cx.scale(z,z); traza(cx,s,-an/2,0,tam); cx.set_source_rgb(.05,.04,.09); cx.set_line_width(24); cx.stroke(); traza(cx,s,-an/2,0,tam); cx.set_source_rgb(*((1,.86,.18) if j==k else (1,1,1))); cx.fill(); cx.restore(); x+=an+esp
        mezcla(F,S)
def polvo(cx,x,y,u,n,r,sd=0,col=(.93,.90,.82)):
    if not 0<u<1: return
    n=int(n*1.6)
    for i in range(n): a=hsh(i+sd)*6.28; d=r*(.4+.8*hsh(i*3+sd))*eo(u); q=r*.10*(.4+hsh(i*7+sd))*(1-u)**.5; X_,Y_=x+math.cos(a)*d,y+math.sin(a)*d*.62-20*u; cx.arc(X_,Y_,q,0,7); cx.set_source(rg(X_-q*.3,Y_-q*.3,0,q,(0,1,1,1,.8*(1-u)),(.6,*col,.65*(1-u)),(1,*col,0))); cx.fill()
def aro(cx,x,y,u,r,col=(1,1,1),w=16,ap=.8):
    if not 0<u<1: return
    cx.save(); cx.translate(x,y); cx.scale(1,ap); cx.arc(0,0,r*eo(u),0,7); cx.restore(); cx.set_source_rgba(*col,.85*(1-u)); cx.set_line_width(w*(1-u)+2); cx.stroke()
