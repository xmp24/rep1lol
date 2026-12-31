"""Layer 6 AIR: atmosphere and effects. Everything is a pure function of time, draws in place on a BGR uint8 1920x1080 frame.
Colours are BGR. sx,sy = screen px. t = seconds. a = opacity 0..1. Assets are baked by air_bake.py."""
import sys; sys.path.insert(0,'/home/claude/uscan/src')
import numpy as np, cv2, os
from functools import lru_cache
from core import W,H,ROOT,clamp,ease,outback
A=ROOT+'/assets/'; HW,HH=W//2,H//2; TAU=2*np.pi
GOLD=(60,200,255); WARM=(105,218,255); ICE=(255,244,226); TAN=(150,190,216); BROWN=(70,98,128); WHITE=(255,255,255)
# ---------------------------------------------------------------- helpers
def _h(i,k=0,s=0):
    """hash -> 0..1, vectorised"""
    v=np.sin(np.asarray(i,float)*12.9898+np.asarray(k,float)*78.233+s*37.719+1.37)*43758.5453; return v-np.floor(v)
def _ss(x,a=0.,b=1.): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
def _layer(k=2): return np.zeros((H//k,W//k,4),np.uint8)
def _comp(frame,L,a=1.,off=(0,0)):
    """premultiplied BGRA uint8 layer (any scale of the frame, or a full-res patch at off) over the frame"""
    if a<=0: return
    x,y=off; full=L.shape[:2]==(H,W) or off!=(0,0)
    if not full:
        r=cv2.boundingRect(cv2.findNonZero(cv2.resize(L[...,3],(W//8,H//8),interpolation=cv2.INTER_AREA))) if L[...,3].any() else None   # touch only the area in use
        if r is None: return
        k=W//L.shape[1]; q=8//k if k<=8 else 1
        x0,y0,x1,y1=max(0,r[0]*8-16),max(0,r[1]*8-16),min(W,(r[0]+r[2])*8+16),min(H,(r[1]+r[3])*8+16)
        L=cv2.resize(L[y0//k:(y1+k-1)//k,x0//k:(x1+k-1)//k],None,fx=k,fy=k,interpolation=cv2.INTER_LINEAR); x,y=x0//k*k,y0//k*k
        if y+L.shape[0]>H: L=L[:H-y]
    d=frame[y:y+L.shape[0],x:x+L.shape[1]]; al=L[...,3]
    if a<1: L=cv2.convertScaleAbs(L,alpha=a); al=L[...,3]
    inv=cv2.bitwise_not(al); inv=cv2.merge([inv,inv,inv]); d[:]=cv2.add(cv2.multiply(d,inv,scale=1/255.),L[...,:3])
def _tint(frame,m,col,a=1.,mode='over'):
    """single-channel uint8 mask in one colour. mode over | add | screen"""
    if a<=0: return
    if m.shape!=(H,W): m=cv2.resize(m,(W,H),interpolation=cv2.INTER_LINEAR)
    L=cv2.merge([cv2.convertScaleAbs(m,alpha=a*c/255.) for c in col])
    if mode=='add': cv2.add(frame,L,dst=frame); return
    if mode=='screen': cv2.add(frame,cv2.multiply(cv2.bitwise_not(frame),L,scale=1/255.),dst=frame); return
    i=cv2.bitwise_not(cv2.convertScaleAbs(m,alpha=a)); cv2.add(cv2.multiply(frame,cv2.merge([i,i,i]),scale=1/255.),L,dst=frame)
def _light(frame,m,col,a=1.,body=.45):
    """glow that also reads on bright ground: screen light over a partly covering body of the same colour"""
    if m.shape!=(H,W): m=cv2.resize(m,(W,H),interpolation=cv2.INTER_LINEAR)
    _tint(frame,m,col,a*body); _tint(frame,m,col,a*(1-body*.4),'screen')
def _premul(im): o=im.copy(); o[...,:3]=cv2.multiply(im[...,:3],cv2.merge([im[...,3]]*3),scale=1/255.); return o
def _mips(im):
    m=[im]
    while min(m[-1].shape[:2])>24: m.append(cv2.resize(m[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    return m
def _blit(L,mips,x,y,h,rot=0.,a=1.,flip=False,sx=1.):
    """centre (x,y) and height h in layer px, premultiplied mip chain"""
    if a<=.004 or h<2: return
    lv=int(np.clip(np.floor(np.log2(max(1,mips[0].shape[0]/h))),0,len(mips)-1)); im=mips[lv]; ih,iw=im.shape[:2]; s=h/ih
    c,q=np.cos(np.radians(rot)),np.sin(np.radians(rot)); M=np.array([[c*s*sx*(-1 if flip else 1),-q*s],[q*s*sx*(-1 if flip else 1),c*s]])
    e=np.abs(M)@np.array([iw/2,ih/2]); x0,y0,x1,y1=int(max(0,np.floor(x-e[0]))),int(max(0,np.floor(y-e[1]))),int(min(L.shape[1],np.ceil(x+e[0])+1)),int(min(L.shape[0],np.ceil(y+e[1])+1))
    if x1<=x0 or y1<=y0: return
    o=np.array([x-x0,y-y0])-M@np.array([iw/2,ih/2]); p=cv2.warpAffine(im,np.hstack([M,o[:,None]]),(x1-x0,y1-y0),flags=cv2.INTER_LINEAR)
    if a<1: p=cv2.convertScaleAbs(p,alpha=a)
    d=L[y0:y1,x0:x1]; i=cv2.bitwise_not(p[...,3]); d[:]=cv2.add(cv2.multiply(d,cv2.merge([i,i,i,i]),scale=1/255.),p)
@lru_cache(None)
def _cloud(i,kind='day'):
    im=cv2.imread(A+f'cloud_{i}.png',-1)
    if kind=='shadow':
        al=cv2.GaussianBlur(cv2.copyMakeBorder(im[...,3],40,40,40,40,cv2.BORDER_CONSTANT),(0,0),17); im=np.zeros(al.shape+(4,),np.uint8); im[...,0]=al//7; im[...,3]=al; return _mips(im)
    if kind=='dark':
        g=im[...,1].astype(np.float32); g=np.clip((g-120)/135,0,1)[...,None]; im[...,:3]=np.array((26,22,24))*(1-g)+np.array((62,60,70))*g
    return _mips(_premul(im))
@lru_cache(64)
def _puff(i,sun,sky,low):
    z=np.load(A+f'puff_{i%8}.npz'); s=np.clip(z['S']/255.*1.6*.8,0,1)[...,None]; m=z['Am'][...,None]/255.; sh=np.array(low)*(1-m)+np.array(sky)*m
    return _mips(_premul(np.dstack([np.clip(sh*(1-s)+np.array(sun)*s,0,255),z['al']]).astype(np.uint8)))
SMOKE=((80,82,94),(44,42,48),(14,12,15)); DUST=((205,232,248),(150,184,210),(84,112,142)); POWDER=((255,255,255),(246,226,204),(214,180,150)); STEAM=((250,252,255),(226,220,214),(170,160,156))
def _polar_at(sx,sy,k=4):
    """angle index 0..4095 and radius px (full-res units) on a 1/k grid"""
    y,x=np.mgrid[0:H//k,0:W//k].astype(np.float32); m,an=cv2.cartToPolar(x*k-sx,y*k-sy); return np.minimum((an*(4096/TAU)).astype(np.int32),4095),m
def _tex(f):
    if f not in _T: _T[f]=_load(f)
    return _T[f]
_T={}
def _load(f): z=np.load(A+f); return z['order'],z['vein']
def _i4(p): return np.round(np.asarray(p)*16).astype(np.int32)
# ---------------------------------------------------------------- clouds
def clouds(frame,cam,t,density=.5,seed=0,a=1.,part='both',edge=.35,size=1.,wind=(26,-5),shadow=.35):
    """Drifting cumulus at altitude with parallax + ground shadows to the lower right. part 'shadow'|'cloud'|'both' (call shadow before the
    stickers and cloud after them). edge 0..1 thins clouds near the screen centre. Zoom-proof: cloud families cross-fade as cam.w changes."""
    L=_layer(); SH=_layer(4); lw=np.log2(max(60.,cam.w)/1900.); jobs=[]
    for lv in range(int(np.floor(lw)),int(np.floor(lw))+2):
        f=lw-lv; wt=1-_ss(abs(f)*1.,.45,1.)          # f in (-1,1): weight of this family
        cell=760*2.**lv; alt=cell*.36; 
        if wt<=.01: continue
        x0=cam.cx-wind[0]*t*2.**lv; y0=cam.cy-wind[1]*t*2.**lv; nx=int(np.ceil(cam.w*.95/cell))+1
        for j in range(int(y0//cell)-nx,int(y0//cell)+nx):
            for i in range(int(x0//cell)-nx,int(x0//cell)+nx+1):
                r=[float(_h(i+j*57.31,lv+seed*7.7,s)) for s in range(7)]
                if r[0]>density*.8: continue
                x=(i+.5+(r[1]-.5)*.8)*cell+wind[0]*t*2.**lv; y=(j+.5+(r[2]-.5)*.8)*cell+wind[1]*t*2.**lv; z=alt*(.75+.6*r[3])
                jobs.append((y,x,z,cell*(.30+.34*r[4])*size,int(r[5]*7)%7,r[6]>.5,_ss(wt-.62*float(_h(i*3.1+j,lv,9)),0,.22)*_ss(density*.8-r[0],0,.03),i+j))
    jobs.sort(key=lambda q:(q[0],q[1]))
    for y,x,z,hk,k,fl,wt,s in jobs:
        sx,sy,ppk=[float(v) for v in cam.project(x,y,z)]
        if ppk<=0: continue
        h=hk*ppk
        if sx<-h*1.2 or sx>W+h*1.2 or sy<-h or sy>H+h: continue
        c_=_ss(np.hypot((sx-W/2)/W,(sy-H/2)/H),.10,.50); q=_ss(c_-edge*1.5*float(_h(s,k,8))+.02,0,.16)*wt*a; h*=1-.3*edge*(1-c_)
        if part!='cloud':
            gx,gy,gp=[float(v) for v in cam.project(x+z*.62,y+z*.60,0)]
            _blit(SH,_cloud(k,'shadow'),gx/4,gy/4,hk*gp/4*1.27*.80,0,q*shadow,fl)
        if part!='shadow': _blit(L,_cloud(k),sx/2,sy/2,h/2*(1+.02*np.sin(t*.7+s)),2*np.sin(t*.4+s*1.7),q*.97,fl)
    if part!='cloud': _comp(frame,SH)
    if part!='shadow': _comp(frame,L)
def cloud_dive(frame,p,dark=False,seed=0,centre=(W/2,H/2)):
    """Fly through cloud: p 0 clear, .5 fully covered (cut there), 1 clear again. dark=True = black fire smoke."""
    p=clamp(p)
    if p<=0 or p>=1: return
    L=_layer(); cov=_ss(1-abs(p-.5)*2,.30,.86); cx,cy=centre[0]/2,centre[1]/2; fog=(34,31,35) if dark else (250,240,228)
    if cov>0: # inner fog fills last / opens first from the middle
        _,m=_polar_at(centre[0],centre[1],4); k=np.clip(cov*2.1-1.1*(1-np.clip(m/1050,0,1)),0,1)**1.25
        k=cv2.resize((k*255).astype(np.uint8),(HW,HH),interpolation=cv2.INTER_LINEAR); L[:]=cv2.merge([cv2.convertScaleAbs(k,alpha=c/255.) for c in fog]+[k])
    N=34
    for n in range(N-1,-1,-1):   # far (young) clouds first
        i=n; s0=(n+.5)/N*.72; q=(p-s0*.83+.01)/.42      # each cloud lives .42 of the move, staggered
        if not 0<q<1: continue
        an=TAU*(_h(i,seed,1)*.25+n*.382); z=1/(1.12-q)          # perspective approach
        r=(24+205*((n*.618)%1))*z*.62; h=(150+190*_h(i,seed,3)**1.5)*z*.80
        _blit(L,_cloud(n%7,'dark' if dark else 'day'),cx+r*np.cos(an)*1.5,cy+r*np.sin(an)*.95,h*1.25,(_h(i,seed,4)-.5)*26,_ss(q,0,.22)*(1-_ss(q,.68,1))*(1-_ss(p,.84,.99)),n%2==0)
    if p>.44 and p<.56: # hide any hole on the cut
        g=1-_ss(abs(p-.5),.02,.06); L[:]=cv2.addWeighted(L,1-g*.55,np.full_like(L,0)+np.array([*fog,255],np.uint8),g*.55,0); L[...,3]=np.maximum(L[...,3],int(255*g))
    _comp(frame,L)
# ---------------------------------------------------------------- snow and ice
def snow(frame,t,amount=1.,wind=.35,a=1.,seed=0):
    """3 depth layers with motion streaks. wind = sideways/fall ratio, keep it constant within a shot (gusts are built in)."""
    if amount<=0: return
    for d,(n,vy,r,ln,k,al) in enumerate(((900,230,1.3,.012,1,.8),(340,430,2.9,.016,1,.95),(40,860,9.,.02,4,.6))):
        n=int(n*amount); i=np.arange(n); vy_=vy*(.8+.4*_h(i,d,seed+3)); vx=vy_*wind; g=26*(d+1)
        x=(_h(i,d,seed+1)*(W+200)+vx*t+g*np.sin(t*1.3+i*.7)+g*1.4*np.sin(t*.9))%(W+200)-100; y=(_h(i,d,seed+2)*(H+120)+vy_*t)%(H+120)-60
        dx=(vx+g*1.3*np.cos(t*1.3+i*.7))*ln; dy=vy_*ln; m=np.zeros((H//k,W//k),np.uint8); rr=r*(.6+.8*_h(i,d,seed+4))
        P=_i4(np.stack([np.stack([x,y],1),np.stack([x-dx,y-dy],1)],1)/k); w=np.maximum(1,np.round(rr*2/k)).astype(int); br=(150+105*_h(i,d,seed+5)).astype(int)
        for lo in range(150,256,36):
            for ww in np.unique(w):
                s=(w==ww)&(br>=lo)&(br<lo+36)
                if s.any(): cv2.polylines(m,list(P[s]),False,min(255,lo+30),int(ww),cv2.LINE_AA,4)
        if d==1: m=cv2.GaussianBlur(m,(3,3),0)
        if d==2: m=cv2.GaussianBlur(m,(0,0),1.6)
        if d==1: _tint(frame,cv2.GaussianBlur(cv2.resize(m,(HW,HH),interpolation=cv2.INTER_AREA),(0,0),3),(120,80,50),al*a*.35)   # faint halo so white reads on pale land
        _tint(frame,m,(255,252,246),al*a)
def frost(frame,mask,amount,t=0.,cam=None,blow=0.,a=1.,origin=None,scale=1.):
    """Ice and snow grow over a uint8 screen mask. amount 0..1 growth, blow 0..1 strips it off left->right. Pass cam so the ice sticks to the map.
    origin (sx,sy): where the freeze starts (default: top of the mask)."""
    r=cv2.boundingRect(mask)
    if amount<=0 or blow>=1 or r[2]==0: return
    x,y,w,h=r; order,vein=_tex('frost.npz')
    if cam is not None:
        k=5200/2048*scale*.62; Hm=cam.P[:,[0,1,3]]@np.array([[k,0,-3000],[0,k,-3000],[0,0,1.]]); ppt=k*W/cam.w
    else: Hm=np.diag([.9*scale,.9*scale,1.]); ppt=.9*scale
    T=np.array([[1,0,-x],[0,1,-y],[0,0,1.]]); hh,hw=(h+1)//2,(w+1)//2; T2=np.diag([.5,.5,1])@T; fl=cv2.INTER_LINEAR
    lv=2 if ppt<.4 else 1 if ppt<.8 else 0
    if ('fm',lv) not in _T: _T[('fm',lv)]=tuple(cv2.resize(q,None,fx=.5**lv,fy=.5**lv,interpolation=cv2.INTER_AREA) for q in (order,vein))
    o_,v_=_T[('fm',lv)]; Sm=np.diag([2.**lv,2.**lv,1.])
    o=cv2.warpPerspective(o_,T@Hm@Sm,(w,h),flags=fl,borderMode=cv2.BORDER_WRAP).astype(np.float32)/255
    ve=cv2.warpPerspective(v_,T@Hm@Sm,(w,h),flags=fl,borderMode=cv2.BORDER_WRAP)
    yy,xx=np.ogrid[0:h,0:w]; yy=yy.astype(np.float32);xx=xx.astype(np.float32)
    if origin is None: g=yy/h*.8+.2*np.abs(xx/w-.5)*2
    else: g=np.sqrt((xx+x-origin[0])**2+((yy+y-origin[1])*1.2)**2)/np.hypot(w,h)
    th=(amount*1.62-.02)-(g*.85+o*.62)                       # ice thickness, >0 = frozen
    if blow>0:
        b=blow*1.5-.25-(xx/w+.16*np.sin(yy*.011+1)+.07*np.sin(yy*.031)); th=np.minimum(th,-(b-.0)-o*.22+.10)
    m=mask[y:y+h,x:x+w]; cover=np.clip(th*70.,0,1)
    thick=np.clip(th*4.5,0,1); thick=np.sqrt(thick)
    hgt=cv2.GaussianBlur(thick*1.0,(0,0),1.6)+ve.astype(np.float32)*(.0011*(1-.55*thick))
    edgeh=cv2.GaussianBlur(m,(0,0),3.5).astype(np.float32)/255; hgt+=edgeh*1.1        # pillowy snow at the coast
    dx=cv2.Sobel(hgt,cv2.CV_32F,1,0,ksize=3); dy=cv2.Sobel(hgt,cv2.CV_32F,0,1,ksize=3); lit=np.clip(.88+(dx+dy)*.60,.40,1.25)
    d=frame[y:y+h,x:x+w]; lum=cv2.cvtColor(d,cv2.COLOR_BGR2GRAY); lo=cv2.resize(cv2.blur(cv2.resize(lum,(max(1,w//8),max(1,h//8)),interpolation=cv2.INTER_AREA),(9,9)),(w,h)); rel=cv2.divide(lum,cv2.add(lo,6),scale=1.,dtype=cv2.CV_32F)
    lit*=np.clip(.42+.58*rel,.62,1.16)                                       # keep the relief of the map under the snow
    s=np.clip((lit-.42)/.58,0,1.25); C=[np.clip((q0+(255-q0)*s)*1.,0,255).astype(np.uint8) for q0 in (196,142,96)]
    al=(cover*(.80+.17*thick)*255*a).astype(np.uint8); al=cv2.multiply(al,m,scale=1/255.)
    # soft cold shadow just outside the ice front, then ice, then glitter
    rim=cv2.multiply((np.clip(1-np.abs(th*70.-.7)/1.5,0,1)*255).astype(np.uint8),m,scale=1/255.)
    fr=cv2.multiply((np.clip(1+th*9,0,1)*110*a).astype(np.uint8),m,scale=1/255.)
    for col,q in (((190,150,100),fr),):
        i=cv2.bitwise_not(q); d[:]=cv2.add(cv2.multiply(d,cv2.merge([i]*3),scale=1/255.),cv2.merge([cv2.convertScaleAbs(q,alpha=c/255.) for c in col]))
    i=cv2.bitwise_not(al); d[:]=cv2.add(cv2.multiply(d,cv2.merge([i]*3),scale=1/255.),cv2.merge([cv2.multiply(c,al,scale=1/255.) for c in C]))
    R=cv2.convertScaleAbs(rim,alpha=.6*a); d[:]=cv2.add(d,cv2.merge([R,R,R]))
    n=np.arange(150); px=(_h(n,3)*w).astype(int); py=(_h(n,4)*h).astype(int); tw=np.maximum(0,np.sin(t*(2+3*_h(n,5))+n*2.1))**10
    for q in np.flatnonzero((tw>.08)&(al[py,px]>150)): _star(frame,x+px[q],y+py[q],(5+12*_h(q,6))*tw[q],a)
def _star(frame,x,y,r,a=1.,col=(255,255,255)):
    x,y,r=float(x),float(y),float(r); 
    if r<1.5: return
    R=int(r*1.6)+3; x0,y0=int(x)-R,int(y)-R
    if x0<0 or y0<0 or x0+2*R>=W or y0+2*R>=H: return
    m=np.zeros((2*R,2*R),np.uint8); c=np.array([x-x0,y-y0]); 
    P=[c+np.array([np.cos(k*np.pi/4),np.sin(k*np.pi/4)])*(r*1.5 if k%2==0 else r*.2) for k in range(8)]; cv2.fillPoly(m,[_i4(P)],255,cv2.LINE_AA,4)
    m=cv2.max(m,cv2.GaussianBlur(m,(0,0),max(.8,r*.28))); d=frame[y0:y0+2*R,x0:x0+2*R]; d[:]=cv2.add(d,cv2.merge([cv2.convertScaleAbs(m,alpha=a*c_/255.) for c_ in col]))
def snow_blast(frame,t0,t,dur=.9,a=1.,seed=0,y0=60,y1=900):
    """A gust sweeping left->right that carries the snow away. Use with frost(blow=ease(t,t0,t0+dur*.8))."""
    p=(t-t0)/dur
    if not 0<p<1.25: return
    L=_layer(); env=1-_ss(p,.85,1.25); fx=(-.25+1.55*p)*W
    for i in range(34):
        r=[float(_h(i,seed,s)) for s in range(6)]; x=fx-(r[0]**1.4)*760+90*np.sin(p*9+i); y=y0+(y1-y0)*r[1]+46*np.sin(p*7+i*1.9)-60*p
        _blit(L,_puff(i,*POWDER),x/2,y/2,(120+230*r[2])*(.7+.7*p)/2,(r[3]-.5)*50+70*p,a*env*(.30+.45*r[4])*_ss(p,0,.12),i%2>0,sx=1.7)
    _comp(frame,L)
    n=np.arange(420); v=1.25+.9*_h(n,1,seed); x=(-.35+v*p*1.35-.42*_h(n,2,seed))*W; y=y0-40+(y1-y0+80)*_h(n,3,seed)+(50*np.sin(p*8+n))*_h(n,4,seed)-120*p*_h(n,5,seed)
    q=26+80*_h(n,6,seed); m=np.zeros((H,W),np.uint8); P=_i4(np.stack([np.stack([x,y],1),np.stack([x-q,y-q*.12*np.cos(p*8+n)],1)],1))
    for ww in (1,2,4): cv2.polylines(m,list(P[n%3==(0 if ww==1 else 1 if ww==2 else 2)]),False,(170,230,255)[ww//2],ww,cv2.LINE_AA,4)
    _tint(frame,cv2.GaussianBlur(m,(3,3),0),(255,252,246),a*env*.85)
# ---------------------------------------------------------------- fire and smoke
@lru_cache(None)
def _fire(i): return cv2.imread(A+f'fire_{i%24:02d}.png',-1)
def flame(t,seed=0,fps=26):
    """512x512 straight BGRA flame at time t (loops, base at the bottom edge). Different seeds start elsewhere and mirror."""
    k=t*fps+seed*7.37; i=int(np.floor(k)); f=k-i; im=cv2.addWeighted(_fire(i),1-f,_fire(i+1),f,0); return im[:,::-1].copy() if seed%2 else im
def draw_flame(frame,sx,sy,h,t,seed=0,a=1.,glow=.6):
    """flame billboard standing on (sx,sy) with its own light halo"""
    if glow>0: g=h*(1.05+.06*np.sin(t*23+seed)+.05*np.sin(t*37+seed*2)); _glowspot(frame,sx,sy-h*.36,g,(30,110,255),glow*a)
    L=_layer(2); _blit(L,_fmip(int(t*26+seed*7)%24),sx/2,(sy-h/2)/2,h/2,0,a,seed%2>0); _comp(frame,L)
@lru_cache(None)
def _fmip(i): return _mips(_premul(_fire(i)))
@lru_cache(None)
def _gauss(): 
    y,x=np.mgrid[-128:128,-128:128]/128.; r=np.hypot(x,y); return (np.clip(np.exp(-4.2*r*r)-.015,0,1)/.985*(1-_ss(r,.8,1))*255).astype(np.uint8)
def _glowspot(frame,sx,sy,r,col,a=1.,mode='screen',sy_=1.):
    r=max(2.,r); x0,y0,x1,y1=int(max(0,sx-r)),int(max(0,sy-r*sy_)),int(min(W,sx+r)),int(min(H,sy+r*sy_))
    if x1<=x0 or y1<=y0 or a<=0: return
    m=cv2.warpAffine(_gauss(),np.float32([[r/128,0,sx-r-x0],[0,r*sy_/128,sy-r*sy_-y0]]),(x1-x0,y1-y0)); d=frame[y0:y1,x0:x1]; L=cv2.merge([cv2.convertScaleAbs(m,alpha=a*c/255.) for c in col])
    d[:]=cv2.add(d,L) if mode=='add' else cv2.add(d,cv2.multiply(cv2.bitwise_not(d),L,scale=1/255.))
def embers(frame,t,a=1.,n=130,region=(0,0,W,H),wind=70,seed=0,rise=1.):
    """glowing sparks floating up inside region (x0,y0,x1,y1)"""
    x0,y0,x1,y1=region; i=np.arange(n); T=2.2+2.6*_h(i,1,seed); c=t/T+_h(i,2,seed); k=np.floor(c); q=c-k; hgt=(y1-y0)
    def pos(q): return x0+(x1-x0)*(_h(i,k,seed+3)*1.1-.05)+wind*q*T*.6+(18+34*_h(i,k,5))*np.sin(q*T*(2+2*_h(i,k,6))+i)*q**.5, y1+30-(hgt*(.55+.6*_h(i,k,4))+60)*rise*q**.85
    x,y=pos(q); X,Y=pos(np.maximum(0,q-.022/T*2)); env=np.sin(np.pi*q)**.6*(.65+.35*np.sin(t*17+i*3)); r=(.8+2.6*_h(i,k,7)**2.2)*(1-.45*q)
    m=np.zeros((H,W),np.uint8); g=np.zeros((HH//2,HW//2),np.uint8); P=_i4(np.stack([np.stack([x,y],1),np.stack([X,Y],1)],1))
    for j in np.flatnonzero(env>.05):
        v=int(255*env[j]); cv2.polylines(m,[P[j]],False,v,max(1,int(round(r[j]*1.7))),cv2.LINE_AA,4); cv2.circle(g,(int(x[j]*4),int(y[j]*4)),int(r[j]*1.6*16),v,-1,cv2.LINE_AA,4)
    g=cv2.convertScaleAbs(cv2.GaussianBlur(g,(0,0),3.2),alpha=1.7); _tint(frame,g,(10,80,255),a*.8,'screen'); _tint(frame,m,(20,130,255),a); _tint(frame,cv2.erode(m,np.ones((2,2),np.uint8)),(170,235,255),a*.95)
def smoke_plume(frame,sx,sy,h,t,a=1.,wind=.35,col=SMOKE,seed=0,n=30,fire_lit=.0):
    """billowing column rising h px from (sx,sy), leaning with wind. fire_lit adds an orange glow at its base."""
    L=_layer(); T=4.6; J=[]
    for i in range(n):
        c=t/T+i/n; k=np.floor(c); q=c-k; J.append((q,i,k))
    for q,i,k in sorted(J,reverse=True):
        r=[float(_h(i,k,s+seed*9)) for s in range(5)]; s=h*(.13+.36*q**.8)*(.8+.4*r[0]); y=sy-h*q**.86; x=sx+wind*h*q**1.6+(r[1]-.5)*h*(.07+.25*q)+h*.03*np.sin(q*7+t*.8)
        _blit(L,_puff(int(r[2]*8),*col),x/2,y/2,s/2*1.25,(r[3]-.5)*40+q*50*(1 if r[4]>.5 else -1),_ss(q,0,.07)*(1-_ss(q,.42,1))*.92,i%2>0)
    _comp(frame,L,a)
    if fire_lit>0: _glowspot(frame,sx,sy-h*.06,h*.34*(1+.05*np.sin(t*21)),(20,90,255),fire_lit*a)
def dust(frame,sx,sy,t0,t,scale=1.,col=DUST,a=1.,seed=0,flat=.42):
    """landing / slam cloud hugging the ground around (sx,sy). ~0.9 s, scale 1 = ~600 px wide"""
    p=(t-t0)/.95
    if not 0<=p<1: return
    L=_layer(); e=1-(1-p)**3.2; J=[]
    for i in range(26):
        r=[float(_h(i,seed,s+20)) for s in range(5)]; an=TAU*(i+.7*r[0])/26; d=(150+170*r[1])*e*scale
        J.append((sy+np.sin(an)*d*flat-(18+60*r[2])*scale*p**.7,sx+np.cos(an)*d,i,r))
    for y,x,i,r in sorted(J,key=lambda q:q[0]):
        s=(62+78*r[3])*scale*(.45+.95*e); _blit(L,_puff(i,*col),x/2,y/2,s/2*1.3,(r[4]-.5)*60+(x-sx)*.12*e,(1-_ss(p,.22+.25*r[1],.72+.28*r[1]))*.9,i%2>0)
    _comp(frame,L,a)
    n=np.arange(22); an=-np.pi*(_h(n,seed,30)*1.0); v=(330+420*_h(n,seed,31))*scale; tt=t-t0; x=sx+np.cos(an)*v*tt*1.1; y=sy+np.sin(an)*v*tt+1500*scale*tt*tt*.5
    for j in range(22): # flung grit
        if y[j]<sy+90*scale*flat and p<.7: cv2.circle(frame,(int(x[j]*16),int(y[j]*16)),int((1.2+2.4*_h(j,seed,32))*scale*16),tuple(int(c) for c in np.array(col[2])*(.8+.5*_h(j,seed,33))),-1,cv2.LINE_AA,4)
def _paint(frame,polys,cols,k=1):
    for P,c in zip(polys,cols): cv2.fillPoly(frame,[_i4(P)],tuple(int(np.clip(v,0,255)) for v in c),cv2.LINE_AA,4)
def crumble(frame,points,t0,t,col=(20,42,235),size=22,stagger=.35,floor=260,a=1.,seed=0,dusty=True):
    """debris falling off screen points Nx2 (e.g. arrow_points()): tumbling lit chunks with thickness + dust. Lasts stagger+1.1 s"""
    pts=np.asarray(points,float).reshape(-1,2); n=len(pts)
    if n==0 or t<t0 or t>t0+stagger+1.15: return
    if dusty:
        L=_layer()
        for i in range(0,n,max(1,n//24)):
            q=(t-t0-stagger*i/n)/.8
            if 0<q<1: _blit(L,_puff(i,*DUST),pts[i,0]/2,(pts[i,1]+40*q)/2,size*(2.2+4*q)/2,i*37%60,(1-q)**1.4*.6)
        _comp(frame,L,a)
    PO,CO=[],[]; c0=np.array(col,float); tgt=frame if a>=1 else frame.copy()
    for i in range(n):
        for j in range(3):
            u=t-t0-stagger*i/n-.05*j
            if u<0: continue
            r=[float(_h(i*3+j,seed,s+40)) for s in range(8)]; x=pts[i,0]+(r[0]-.5)*size*2+(r[1]-.5)*300*u; g=pts[i,1]+(r[2]-.5)*size*2-(60+190*r[3])*u+.5*1900*u*u; fl=pts[i,1]+floor*(.35+.65*r[4])
            fade=1.
            if g>fl: g=fl; fade=clamp(1-(u-np.sqrt(floor/950))/.4)
            s=size*(.35+.75*r[5])*fade*clamp(u/.05)
            if s<1.5: continue
            an=TAU*r[6]+(r[7]-.5)*16*min(u,.6); m=4+int(r[0]*3); th=np.arange(m)/m*TAU+an; R=s*(.72+.5*_h(np.arange(m),i*3+j,50)); sq=.62+.38*np.cos(an*1.7)**2
            P=np.stack([x+np.cos(th)*R,g+np.sin(th)*R*sq],1); PO+=[P+[s*.12,s*.34],P]; li=np.cos(an)**2; CO+=[c0*.42,c0*(.78+.22*li)+(255-c0)*.22*li]
    _paint(tgt,PO,CO)
    if a<1: cv2.addWeighted(tgt,a,frame,1-a,0,dst=frame)
def sparks(frame,sx,sy,t0,t,scale=1.,col=GOLD,n=46,a=1.,seed=0,up=.4,dur=.7):
    """burst of hot streaks (stamps, clashes)"""
    u=t-t0
    if not 0<u<dur: return
    i=np.arange(n); an=TAU*_h(i,seed,60); v=(380+900*_h(i,seed,61))*scale; D=.16
    def pos(q): e=D*(1-np.exp(-q/D)); return np.stack([sx+np.cos(an)*v*e*1.5,sy+(np.sin(an)-up)*v*e*1.5+520*scale*q*q],1)
    life=dur*(.45+.55*_h(i,seed,62)); al=np.clip(1-u/life,0,1); P=_i4(np.stack([pos(u),pos(max(0,u-.035-.02*scale))],1)); m=np.zeros((H,W),np.uint8)
    for j in np.flatnonzero(al>.02): cv2.polylines(m,[P[j]],False,int(255*al[j]**.6),max(1,int(round((1.5+3*_h(j,seed,63))*scale*(.4+.6*al[j])))),cv2.LINE_AA,4)
    g=cv2.convertScaleAbs(cv2.GaussianBlur(cv2.resize(m,(HW//2,HH//2),interpolation=cv2.INTER_AREA),(0,0),3),alpha=2.2)
    _tint(frame,g,tuple(int(c*q) for c,q in zip(col,(.3,.5,.95))),a*.8); _tint(frame,cv2.dilate(m,np.ones((3,3),np.uint8)),tuple(int(c*q) for c,q in zip(col,(.35,.66,1))),a); _tint(frame,m,tuple(int(c*.45+255*.55) for c in col),a); _glowspot(frame,sx,sy,260*scale*(.5+u*2),col,a*clamp(1-u/.22))
# ---------------------------------------------------------------- light
def rays(frame,sx,sy,t,color=WARM,a=.6,n=13,r=1300,inner=30,speed=.10,under=False):
    """two counter-rotating fans of soft light rays from (sx,sy), fading at r px"""
    if a<=0: return
    x=np.arange(4096)/4096; f=lambda k,ph,s:np.clip(np.sin(TAU*(k*(x+ph)))+.28*np.sin(TAU*(k*2+1)*(x+ph)+s),0,2)**1.3
    lut=(.72*f(n,speed*t*.5,1)+.42*f(n-4 if n>6 else n+2,-speed*t*.36,2)*(.7+.3*np.sin(TAU*3*x+t)))
    an,m=_polar_at(sx,sy); v=np.take(lut,an).astype(np.float32)*np.clip(1-m/r,0,1)**1.35*np.clip(m/max(1,inner)-.4,0,1); q=np.clip(v*270,0,255).astype(np.uint8); gap=np.clip((1-np.clip(v*1.6,0,1))*np.clip(1-m/r,0,1)**.8*np.clip(m/160,0,1)*255,0,255).astype(np.uint8)
    _tint(frame,cv2.GaussianBlur(gap,(3,3),0),tuple(int(c*.28) for c in color),a*.42)   # deepen the gaps so rays read on pale land
    q=cv2.resize(cv2.GaussianBlur(q,(3,3),0),(W,H),interpolation=cv2.INTER_LINEAR); _light(frame,q,color,a,.62)
def _strokes(frame,rings,color,width,a,closed=True,core=.75,wide=1.):
    """additive glow line: wide halo + mid glow + hot core. rings: list of Nx2"""
    if a<=0 or not rings: return
    P=[np.clip(np.asarray(q,float),-6000,8000) for q in rings if len(q)>1]
    if not P: return
    g=np.zeros((H//4,W//4),np.uint8); m=np.zeros((HH,HW),np.uint8); c=np.zeros((H,W),np.uint8)
    cv2.polylines(g,[_i4(q/4) for q in P],closed,255,max(1,int(round(width*1.7/4))),cv2.LINE_AA,4); cv2.polylines(m,[_i4(q/2) for q in P],closed,255,max(1,int(round(width*1.5/2))),cv2.LINE_AA,4)
    cv2.polylines(c,[_i4(q) for q in P],closed,255,max(1,int(round(width*.55))),cv2.LINE_AA,4)
    g=cv2.convertScaleAbs(cv2.GaussianBlur(g,(0,0),max(1.,width*.95*wide)),alpha=2.3); m=cv2.GaussianBlur(m,(0,0),max(.8,width*.28))
    _light(frame,g,color,a*.85,.35); _light(frame,m,color,a,.75); _tint(frame,c,tuple(int(v*(1-core)+255*core) for v in color),a)
def glow_path(frame,pts,color=WHITE,width=7,a=1.,closed=True,grow=1.,t=None):
    """Glowing outline. pts: Nx2 screen points or a list of rings. grow<1 draws it on; t adds a travelling highlight."""
    R=[pts] if isinstance(pts,np.ndarray) and pts.ndim==2 else list(pts); out=[]
    if grow<1:
        for q in R:
            q=np.asarray(q,float); q=np.vstack([q,q[:1]]) if closed else q; s=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; e=s[-1]*max(0,grow); k=np.searchsorted(s,e)
            if k>0: out.append(np.vstack([q[:k],[np.interp(e,s,q[:,0]),np.interp(e,s,q[:,1])]]))
        _strokes(frame,out,color,width,a,False)
        for q in out: 
            if len(q)>4: _glowspot(frame,q[-1,0],q[-1,1],width*6,color,a)
        return
    _strokes(frame,R,color,width,a,closed)
    if t is not None:
        q=np.asarray(max(R,key=len),float); n=len(q)
        for j in range(2): k=int(((t*.22+j*.5)%1)*n); _glowspot(frame,q[k,0],q[k,1],width*9,WHITE,a*.9)
def ring(frame,sx,sy,r,color=WHITE,width=10,a=1.,squash=1.):
    """glowing ring in screen space. Animate e.g. r=700*(1-(1-p)**3), a=1-p"""
    if r<2: return
    q=np.linspace(0,TAU,97)[:-1]; _strokes(frame,[np.stack([sx+r*np.cos(q),sy+r*squash*np.sin(q)],1)],color,width,a)
def _circ(cam,x,y,r,z=0,n=120,wob=0.,ph=0.):
    q=np.linspace(0,TAU,n,endpoint=False); rr=r*(1+wob*(np.sin(q*7+ph)*.5+np.sin(q*11-ph*1.6)*.35)); sx,sy,k=cam.project(x+rr*np.cos(q),y+rr*np.sin(q),z); return np.stack([sx,sy],1) if (k>0).all() else None
def ring_world(frame,cam,x,y,r_km,color=WHITE,width=10,a=1.,z=0):
    """same ring lying on the map (perspective ellipse)"""
    P=_circ(cam,x,y,r_km,z)
    if P is not None and r_km>0: _strokes(frame,[P],color,width,a)
def wave_rings(frame,cam,x,y,t,r_km=1500,n=5,color=(255,246,214),a=1.,speed=.28,width=9,sea_mask=None):
    """ocean ripples: wobbling crests with a dark trough behind, spreading on the water. sea_mask uint8 screen mask keeps them off the land"""
    lt=np.zeros((HH,HW),np.uint8); dk=lt.copy()
    for i in range(n):
        q=(t*speed+i/n)%1; P=_circ(cam,x,y,r_km*(.06+.94*q),0,160,.028,t*1.5+i*2); D=_circ(cam,x,y,r_km*(.06+.94*q)*.955,0,160,.028,t*1.5+i*2)
        if P is None: continue
        e=np.sin(np.pi*q**.8)**.8; w=width*(.55+.9*q); cv2.polylines(dk,[_i4(np.clip(D/2,-4000,6000))],True,int(150*e),max(1,int(w*.75)),cv2.LINE_AA,4); cv2.polylines(lt,[_i4(np.clip(P/2,-4000,6000))],True,int(255*e),max(1,int(w*.5)),cv2.LINE_AA,4)
    dk=cv2.GaussianBlur(dk,(0,0),3); gl=cv2.max(lt,cv2.convertScaleAbs(cv2.GaussianBlur(lt,(0,0),5),alpha=1.1))
    if sea_mask is not None: s=cv2.resize(sea_mask,(HW,HH),interpolation=cv2.INTER_AREA); dk=cv2.multiply(dk,s,scale=1/255.); gl=cv2.multiply(gl,s,scale=1/255.)
    _tint(frame,dk,(96,46,12),a*.7); _tint(frame,gl,color,a*.9)
def light_bloom(frame,sx,sy,a=1.,size=1.,t=0.,color=(120,205,255)):
    """golden light bursting out of the door. a may go above 1 to white the picture out"""
    if a<=0: return
    b=min(1.,a); _glowspot(frame,sx,sy,1500*size*(.5+.5*b),tuple(int(c*.8) for c in color),b*.75); rays(frame,sx,sy,t,color,b*.75,11,1500*size,60,.16)
    _glowspot(frame,sx,sy,620*size*(.6+.4*b),color,b); _glowspot(frame,sx,sy,1100*size,color,b*.6,sy_=.10); _glowspot(frame,sx,sy,300*size*(.6+.4*b),(235,250,255),b)
    if a>1: w=min(1.,a-1); cv2.addWeighted(frame,1-w,np.full_like(frame,(222,246,255)),w,0,dst=frame)
def speed_lines(frame,t,a=.7,sx=W/2,sy=H/2,inner=430,color=WHITE,seed=0,n=72):
    """radial comic speed lines from the edges toward (sx,sy); redrawn 24x per second"""
    if a<=0: return
    k=int(t*24); m=np.zeros((HH,HW),np.uint8); i=np.arange(n); an=TAU*(i+.9*_h(i,k,seed+70))/n; r0=inner*(1+.75*_h(i,k,seed+71)); wd=(.0035+.011*_h(i,k,seed+72)**2); R=2300; 
    P=np.stack([np.stack([sx+np.cos(an)*r0,sy+np.sin(an)*r0*.72],1),np.stack([sx+np.cos(an-wd)*R,sy+np.sin(an-wd)*R],1),np.stack([sx+np.cos(an+wd)*R,sy+np.sin(an+wd)*R],1)],1)/2
    for j in range(n): cv2.fillConvexPoly(m,_i4(P[j]),int(120+135*_h(j,k,73)),cv2.LINE_AA,4)
    _tint(frame,cv2.GaussianBlur(m,(3,3),0),color,a)
# ---------------------------------------------------------------- arrow
def _curve(pts,n=140):
    P=np.asarray(pts,float); 
    if len(P)==2: P=np.vstack([P[0],P.mean(0),P[1]])
    Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]
    for i in range(1,len(Q)-2):
        s=np.linspace(0,1,40,endpoint=False)[:,None]; a,b,c,d=Q[i-1:i+3]; o.append(.5*(2*b+(c-a)*s+(2*a-5*b+4*c-d)*s**2+(3*b-a-3*c+d)*s**3))
    o=np.vstack(o+[P[-1:]]); L=np.r_[0,np.cumsum(np.hypot(*np.diff(o,axis=0).T))]; q=np.linspace(0,L[-1],n); return np.stack([np.interp(q,L,o[:,0]),np.interp(q,L,o[:,1])],1),L[-1]
def _arrow_geo(pts,grow,bend,width,head,n=140):
    C,Lt=_curve(pts,n); Ln=Lt*clamp(grow,.02,1); s=np.linspace(0,Ln,n); full=np.linspace(0,Lt,n); C=np.stack([np.interp(s,full,C[:,i]) for i in (0,1)],1)
    if bend: # bend the front 55 % progressively: integrate a rotated heading
        d=np.diff(C,axis=0); q=np.clip((np.linspace(0,1,n-1)-.45)/.55,0,1); an=np.radians(bend)*q**1.4; c,z=np.cos(an),np.sin(an); d=np.stack([d[:,0]*c-d[:,1]*z,d[:,0]*z+d[:,1]*c],1); C=np.vstack([C[:1],C[:1]+np.cumsum(d,0)])
    T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; N=np.stack([-T[:,1],T[:,0]],1); hl=min(head*width*1.5,Ln*.62); hs=Ln-hl
    return C,T,N,s,Ln,hs,hl
def arrow(frame,cam,pts,grow=1.,bend=0.,a=1.,width=170,color=(16,196,255),t=0.,lift=70,thick=34,head=1.0,broken=0.,dash=True,outline=WHITE):
    """Thick bevelled ribbon arrow on the map. pts world km (tail->tip, smoothed). grow 0..1 length; bend deg curls the front (screen clockwise +);
    width km; lift km = height of its arch over the ground; thick km = side wall; broken 0..1 eats it away in chunks from the tip."""
    if a<=0 or grow<=0 or broken>=1: return
    C,T,N,s,Ln,hs,hl=_arrow_geo(pts,grow,bend,width,head); n=len(C); u=s/max(Ln,1e-6)
    b=np.searchsorted(s,hs); wd=width*.5*(.42+.58*_ss(u,0,.8)); wd[:2]*=.9; body=slice(0,max(2,b+1)); z=thick+lift*np.sin(np.pi*np.clip(u,0,1))**.8*(.6+.4*grow)
    hp=np.array([np.interp(hs-.13*hl,s,C[:,i]) for i in (0,1)]); h0=np.array([np.interp(hs,s,C[:,i]) for i in (0,1)]); hn=np.array([np.interp(hs,s,N[:,i]) for i in (0,1)]); hn/=np.linalg.norm(hn)+1e-9; hz=float(np.interp(hs,s,z)); hw=width*1.12*min(1,Ln/(width*1.2)+.2)
    tip=C[-1]+T[-1]*0
    k=b+max(1,(n-b)//2); mid=C[min(k,n-1)]; mz=z[min(k,n-1)]; mn=N[min(k,n-1)]
    XY=np.vstack([C[body]+N[body]*wd[body,None],[h0+hn*wd[min(b,n-1)]],[hp+hn*hw],[mid+mn*hw*.47],[tip],[mid-mn*hw*.47],[hp-hn*hw],[h0-hn*wd[min(b,n-1)]],(C[body]-N[body]*wd[body,None])[::-1]]); Z=np.r_[z[body],hz,hz,mz,z[-1],mz,hz,hz,z[body][::-1]]
    def pr(xy,zz): q=cam.project(xy[:,0],xy[:,1],zz); return np.stack([q[0],q[1]],1)
    top=pr(XY,Z); low=pr(XY,Z-thick); sh=pr(XY+np.c_[Z*.75+18,Z*.62+14],0*Z); allp=np.vstack([top,low,sh]); pad=26
    x0,y0=np.maximum(0,np.floor(allp.min(0)).astype(int)-pad); x1,y1=np.minimum([W,H],np.ceil(allp.max(0)).astype(int)+pad)
    if x1-x0<4 or y1-y0<4: return
    sz=(y1-y0,x1-x0); o=np.array([x0,y0]); fill=lambda P,m,v=255:cv2.fillPoly(m,[_i4(P-o)],v,cv2.LINE_AA,4); d=frame[y0:y1,x0:x1]
    ppk=float(cam.project(*C[n//2],0)[2]); wpx=max(4.,width*ppk)
    # ground shadow
    S=np.zeros(((sz[0]+3)//4,(sz[1]+3)//4),np.uint8); cv2.fillPoly(S,[_i4((sh-o)/4)],255,cv2.LINE_AA,4); S=cv2.resize(cv2.GaussianBlur(S,(0,0),max(1.,wpx*.028)),(S.shape[1]*4,S.shape[0]*4))[:sz[0],:sz[1]]
    M=np.zeros(sz,np.uint8); fill(top,M); wall=M.copy(); steps=max(2,int(np.abs(low-top).max()/1.5))
    for q in np.linspace(1,0,min(steps,24)): fill(top+(low-top)*q,wall)
    if broken>0: # voronoi chunks vanish from the tip backwards
        q=np.arange(130); r=np.random.default_rng(4); ii=(np.linspace(0,n-1,130)).astype(int); off=(r.random(130)-.5)[:,None]*N[ii]*width*1.5; pp=pr(C[ii]+off,z[ii])-o; key=np.zeros((sz[0]//2+1,sz[1]//2+1),np.uint8)+1
        pi=np.round(pp/2).astype(int); ok=(pi[:,0]>=0)&(pi[:,1]>=0)&(pi[:,0]<key.shape[1])&(pi[:,1]<key.shape[0]); key[pi[ok,1],pi[ok,0]]=0; _,lab=cv2.distanceTransformWithLabels(key,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
        L_=np.zeros(lab.max()+1,np.uint8); L_[lab[pi[ok,1],pi[ok,0]]]=np.where((1-u[ii][ok])*.75+.25*r.random(ok.sum())>broken*1.02,255,0); km=cv2.warpAffine(L_[lab],np.float32([[2,0,0],[0,2,0]]),(sz[1],sz[0]))
        km=np.where(cv2.GaussianBlur(km,(5,5),0)>127,255,0).astype(np.uint8); km=cv2.blur(km,(2,2)); M,wall=cv2.multiply(M,km,scale=1/255.),cv2.multiply(wall,km,scale=1/255.); S=cv2.multiply(S,km,scale=1/255.)
    def put(m,cols,al=1.):
        m=cv2.convertScaleAbs(m,alpha=al*a) if al*a<1 else m; i=cv2.bitwise_not(m); src=cols if isinstance(cols,np.ndarray) else cv2.merge([np.full(sz,int(c),np.uint8) for c in cols]); d[:]=cv2.add(cv2.multiply(d,cv2.merge([i]*3),scale=1/255.),cv2.multiply(src,cv2.merge([m]*3),scale=1/255.))
    put(S,(40,26,18),.55); c=np.array(color,float)
    ow=max(2,int(round(wpx*.035)))
    if outline is not None: put(cv2.dilate(wall,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*ow+1,2*ow+1))),outline)
    # wall gradient, darker toward the bottom right
    put(wall,tuple(c*np.array([.35,.40,.52])))
    # bevelled top face
    bw=max(3.,wpx*.095); D=cv2.distanceTransform((M>127).astype(np.uint8),cv2.DIST_L2,3); D=np.minimum(D,bw); D=np.sin(D/bw*np.pi/2,dtype=np.float32)*bw; D=cv2.GaussianBlur(D,(0,0),max(.8,bw*.16))
    lx=cv2.Sobel(D,cv2.CV_32F,1,0,ksize=3,scale=.125); ly=cv2.Sobel(D,cv2.CV_32F,0,1,ksize=3,scale=.125); li=lx*.62+ly*.78
    yy=np.linspace(1.07,.90,sz[0],dtype=np.float32)[:,None]; base=yy-.36*np.clip(-li,0,1); hi=np.clip(li,0,1)*.62
    F_=np.dstack([np.clip(np.clip(cc*base,0,255)*(1-hi)+255*hi,0,255).astype(np.uint8) for cc in c]); put(M,F_)
    if dash and Ln>width*.6: # sunken dashed centre line running toward the tip
        q=max(1.,wpx*.075); P=pr(C,z); st=width*.42; e=hs+hl*.42; k0=-((-t*.9)%1)*st if t else 0; DL=np.zeros(sz,np.uint8); g=k0
        while g<e:
            l0,l1=max(width*.18,g),min(e,g+st*.56)
            if l1-l0>st*.12: ss=np.linspace(l0,l1,6); cv2.polylines(DL,[_i4(np.stack([np.interp(ss,s,P[:,0]),np.interp(ss,s,P[:,1])],1)-o)],False,255,max(1,int(round(q))),cv2.LINE_AA,4)
            g+=st
        if broken>0: DL=cv2.min(DL,M)
        sh_=np.zeros_like(DL); e_=max(1,int(q*.28)); sh_[:-e_,:-e_]=DL[e_:,e_:]; put(sh_,tuple(c*.45),.7); put(DL,(255,255,255),.95)
def arrow_points(cam,pts,grow=1.,bend=0.,width=170,n=40,lift=70,thick=34,head=1.):
    """screen points along the same arrow, tip first, to feed crumble()"""
    C,T,N,s,Ln,hs,hl=_arrow_geo(pts,grow,bend,width,head); i=np.linspace(len(C)-1,0,n).astype(int); u=i/len(C); z=thick+lift*np.sin(np.pi*u)**.8; o=(_h(np.arange(n),9)-.5)[:,None]*N[i]*width*.8; q=cam.project(C[i,0]+o[:,0],C[i,1]+o[:,1],z); return np.stack([q[0],q[1]],1)
# ---------------------------------------------------------------- film
@lru_cache(None)
def _vig():
    y,x=np.mgrid[0:H,0:W].astype(np.float32); r=np.sqrt(((x-W/2)/(W/2))**2*.92+((y-H/2)/(H/2))**2*.80); n=np.random.default_rng(1).random((H,W),dtype=np.float32); v=_ss(r,.50,1.36); return v,n
@lru_cache(16)
def _vigm(q,tint): v,n=_vig(); return cv2.merge([np.clip(255-v*q/20*(255-c)+n-.5,0,255).astype(np.uint8) for c in tint])
def vignette(frame,a=.6,tint=(34,16,10)):
    """a in steps of .05 (cached). tint = colour the corners sink to"""
    q=int(round(clamp(a)*20))
    if q: cv2.multiply(frame,_vigm(q,tuple(tint)),dst=frame,scale=1/255.)
@lru_cache(None)
def _grain(i): r=np.random.default_rng(50+i); g=cv2.GaussianBlur(r.standard_normal((HH+64,HW+64)).astype(np.float32),(0,0),.7); g=cv2.resize(g/g.std()*9,None,fx=2,fy=2); return np.clip(g,0,60).astype(np.uint8),np.clip(-g,0,60).astype(np.uint8)
def film_dust(frame,t,a=1.,grain=.7):
    """old-film grain, specks, hairs, scratches and gate flicker, changing at 12 fps"""
    if a<=0: return
    k=int(t*12); r=np.random.default_rng(7000+k); p,n=_grain(k%4); x,y=r.integers(0,60,2); g=a*grain
    cv2.add(frame,cv2.merge([cv2.convertScaleAbs(p[y:y+H,x:x+W],alpha=g)]*3),dst=frame); cv2.subtract(frame,cv2.merge([cv2.convertScaleAbs(n[y:y+H,x:x+W],alpha=g)]*3),dst=frame)
    D=np.zeros((H,W),np.uint8); B=D.copy()
    for _ in range(r.poisson(9)):
        c=r.uniform((0,0),(W,H)); m=r.integers(5,9); th=np.sort(r.uniform(0,TAU,m)); R=r.uniform(1,4.5)*r.uniform(.5,1.2,m); cv2.fillPoly(D if r.random()<.65 else B,[_i4(np.stack([c[0]+R*np.cos(th),c[1]+R*np.sin(th)],1))],int(r.integers(120,230)),cv2.LINE_AA,4)
    if r.random()<.4: # hair
        c=r.uniform((0,0),(W,H)); an=r.uniform(0,TAU)+np.cumsum(r.normal(0,.05)+r.normal(0,.10,34)); cv2.polylines(D,[_i4(c+np.cumsum(np.stack([np.cos(an),np.sin(an)],1)*4.2,0))],False,150,1,cv2.LINE_AA,4)
    for j in range(2): # running scratches keep their place for ~0.7 s
        kk=k//8; 
        if _h(kk,j,80)<.45: X=_h(kk,j,81)*W+3*np.sin(k*1.7); cv2.line(B,(int(X*16),0),(int((X+4)*16),H*16),int(60+60*_h(k,j,82)),1,cv2.LINE_AA,4)
    _tint(frame,D,(26,36,48),a*.8); _tint(frame,B,(225,240,250),a*.75)
    f=1-.035*a*_h(k,0,83); cv2.convertScaleAbs(frame,dst=frame,alpha=f)
@lru_cache(None)
def _wn(): return cv2.imread(A+'wipe_noise.png',0).astype(np.float32)/255-.5
def wipe_mask(p,angle=-14,origin=None,rough=.30):
    """uint8 mask of the NEW picture and uint8 edge band. origin (sx,sy) = spreads like spilled paint from there instead of sweeping"""
    o=_order(angle,origin,rough); lo,hi=_ORD[(angle,origin,rough)]; th=lo-.05+(hi-lo+.10)*clamp(p); e=th-o   # >0 = painted
    return np.clip(e*16000,0,255).astype(np.uint8),(np.clip(1-np.abs(e-.004)/.011,0,1)**1.4*255).astype(np.uint8)
_ORD={}
@lru_cache(4)
def _order(angle,origin,rough):
    y,x=np.mgrid[0:H,0:W].astype(np.float32); n=_wn()
    if origin is None: c,s=np.cos(np.radians(angle)),np.sin(np.radians(angle)); o=(x*c+y*s)/W+n*rough*.9
    else: o=np.hypot(x-origin[0],(y-origin[1])*1.15)/W+cv2.GaussianBlur(n,(0,0),6)*rough*.9
    _ORD[(angle,origin,rough)]=(float(o.min()),float(o.max())); return o
def map_wipe(old,new,p,angle=-14,origin=None,rough=.30,glow=(150,232,255),a=1.):
    """-> new frame: `new` painted over `old` with a dry-brush edge, wet dark lip and glowing rim. p 0..1 (p=0 old, p=1 new)"""
    if p<=0: return old.copy()
    if p>=1: return new.copy()
    m,e=wipe_mask(p,angle,origin,rough); i=cv2.bitwise_not(m); sh=cv2.GaussianBlur(cv2.resize(m,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),4); o=old.copy(); _tint(o,sh,(20,30,46),.55)
    f=cv2.add(cv2.multiply(o,cv2.merge([i]*3),scale=1/255.),cv2.multiply(new,cv2.merge([m]*3),scale=1/255.))
    g=cv2.convertScaleAbs(cv2.GaussianBlur(cv2.resize(e,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),7),alpha=2.6); _light(f,g,glow,a*.9,.45); _tint(f,e,(236,252,255),a*.95); return f
