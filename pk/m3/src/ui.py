"""shared drawing helpers: easing, sprites, text, particles"""
import sys,os,numpy as np,cv2
sys.path+=['/home/claude/uscan/src']
import people as pp
from core import over,sprite,ease,outback,spring,clamp
from functools import lru_cache
W,H=1920,1080; EM='/home/claude/microsoft/fluentui-emoji/assets/'; EM2='/home/claude/m3/emoji/'
mix=lambda a,b,k:a+(b-a)*k
@lru_cache(400)
def ic(n):
    p=EM2+n+'.png'
    if not os.path.exists(p):
        import glob; q=(glob.glob(EM+n+'/3D/*.png')+glob.glob(EM+n+'/Default/3D/*.png'))[0]; os.makedirs(EM2,exist_ok=True); im=cv2.imread(q,-1); im=cv2.copyMakeBorder(im,24,24,24,24,cv2.BORDER_CONSTANT,value=(0,0,0,0)); im=cv2.resize(im,None,fx=1.7,fy=1.7,interpolation=cv2.INTER_CUBIC); cv2.imwrite(p,im)
    return cv2.imread(p,-1)
def shadow(f,x,y,w,h,a=.35):
    x0,y0,x1,y1=[int(v) for v in(max(0,x-w),max(0,y-h),min(W,x+w),min(H,y+h))]
    if x1<=x0 or y1<=y0: return
    yy,xx=np.ogrid[y0:y1,x0:x1]; m=np.clip(1-((xx-x)/w)**2-((yy-y)/h)**2,0,1)[...,None]*a; d=f[y0:y1,x0:x1]; d[:]=(d*(1-m)).astype(np.uint8)
def icon(f,n,x,y,h,t=9.,t0=0.,t1=None,rot=0.,a=1.,sh=True,flip=False,bob=0.):
    s=outback(t,t0,.34)*(1-(ease(t,t1,t1+.22) if t1 else 0))
    if s<.03: return
    y+=bob*np.sin(t*2.3+x*.01)
    if sh: shadow(f,x,y+h*.47,h*.42*s,h*.10,.36*a)
    sprite(f,ic(n),x,y,h*1.18*s,rot=rot+(1-min(1,s))*-18,a=a,flip=flip)
def word(f,s,x,y,h,t=9.,t0=0.,t1=None,color=None,look='word',a=1.,rot=0.,mw=None):
    if t<t0: return
    if t1 and t>t1+.2: return
    im=pp.text(s,look,int(max(40,min(200,h*.8))),color); k=outback(t,t0,.3)*(1-(ease(t,t1,t1+.2) if t1 else 0))
    hh=h*im.shape[0]/pp.text(s,look,int(max(40,min(200,h*.8))),color).shape[0]
    mw=mw or W*.94; w=im.shape[1]*hh/im.shape[0]
    if w>mw: hh*=mw/w; w=mw
    x=clamp(x,w/2+14,W-w/2-14) if a else x
    if k>.02: sprite(f,im,x,y,hh*k,rot=rot,a=a)
def plate(f,s,x,y,h,t=9.,t0=0.,t1=None,**k): word(f,s,x,y,h,t,t0,t1,look='plate',**k)
def stamp(f,s,x,y,h,t,t0,col=('#f2402c','#a5140c')):
    if t<t0: return 0.
    im=pp.stamp(s,200,col); hh=h; w=im.shape[1]*hh/im.shape[0]
    if w>W*.86: hh*=W*.86/w
    return pp.draw_stamp(f,im,x,y,hh,t,t0)
def rrect(f,x0,y0,x1,y1,r,col,a=1.,edge=None,ew=3):
    x0,y0,x1,y1=int(x0),int(y0),int(x1),int(y1)
    if x1-x0<4 or y1-y0<4: return
    r=int(min(r,(x1-x0)//2-1,(y1-y0)//2-1)); X0,Y0,X1,Y1=max(0,x0-8),max(0,y0-8),min(W,x1+8),min(H,y1+8)
    if X1<=X0 or Y1<=Y0: return
    m=np.zeros((Y1-Y0,X1-X0),np.uint8); P=lambda q:tuple(int(v*8) for v in q); q=[]
    for cx,cy,s in((x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180),(x1-r,y0+r,270)): an=np.radians(np.linspace(s,s+90,14)); q.append(np.stack([cx+r*np.cos(an)-X0,cy+r*np.sin(an)-Y0],1))
    q=np.round(np.concatenate(q)*8).astype(np.int32); cv2.fillPoly(m,[q],255,cv2.LINE_AA,3); d=f[Y0:Y1,X0:X1]; al=(m.astype(np.float32)/255*a)[...,None]
    if isinstance(col,tuple) and len(col)==2: g=np.linspace(0,1,Y1-Y0,dtype=np.float32)[:,None,None]; c=np.array(col[0],np.float32)*(1-g)+np.array(col[1],np.float32)*g
    else: c=np.array(col,np.float32)
    d[:]=(d*(1-al)+c*al).astype(np.uint8)
    if edge is not None: o=d.copy(); cv2.polylines(o,[q],True,edge,ew,cv2.LINE_AA,3); d[:]=cv2.addWeighted(o,a,d,1-a,0)
def line(f,P,col,w,grow=1.,a=1.,glow=0,dash=0,t=0.):
    P=np.asarray(P,float); u=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; L=u[-1]*clamp(grow)
    if L<2: return P[0]
    k=u<L; Q=np.vstack([P[k],[np.interp(L,u,P[:,0]),np.interp(L,u,P[:,1])]]); I=[np.round(Q*8).astype(np.int32)]
    if dash:
        s=np.arange(-(t*60%dash)-dash,L,dash); I=[]
        for q in s:
            v=np.linspace(max(0,q),min(L,q+dash*.55),5)
            if v[-1]>v[0]: I.append(np.round(np.stack([np.interp(v,u,P[:,0]),np.interp(v,u,P[:,1])],1)*8).astype(np.int32))
    if glow: 
        x0,y0=np.maximum(0,Q.min(0).astype(int)-60); x1,y1=np.minimum([W,H],Q.max(0).astype(int)+60)
        if x1>x0 and y1>y0:
            m=np.zeros(((y1-y0)//2+1,(x1-x0)//2+1),np.uint8); cv2.polylines(m,[np.round((q/8-[x0,y0])/2*8).astype(np.int32) for q in I],False,255,max(1,int(w*.9)),cv2.LINE_AA,3); m=cv2.GaussianBlur(m,(0,0),w*.8+2); m=cv2.resize(m,(x1-x0,y1-y0)).astype(np.float32)[...,None]/255*a*glow; d=f[y0:y1,x0:x1]; d[:]=np.clip(d+(np.array(col,np.float32)*1.0)*m,0,255).astype(np.uint8)
    o=f if a>=1 else f.copy(); cv2.polylines(o,I,False,tuple(int(c*.35) for c in col),int(w+4),cv2.LINE_AA,3); cv2.polylines(o,I,False,col,int(w),cv2.LINE_AA,3)
    if a<1: cv2.addWeighted(o,a,f,1-a,0,f)
    return Q[-1]
def glowdot(f,x,y,r,col,a=1.):
    x0,y0,x1,y1=[int(v) for v in(max(0,x-r),max(0,y-r),min(W,x+r),min(H,y+r))]
    if x1<=x0 or y1<=y0: return
    yy,xx=np.ogrid[y0:y1,x0:x1]; m=np.clip(1-np.hypot(xx-x,yy-y)/r,0,1)[...,None]**2*a; d=f[y0:y1,x0:x1]; d[:]=np.clip(d+(np.array(col,np.float32)-d*.35)*m,0,255).astype(np.uint8)
def h1(i,s=0): v=np.sin(i*127.1+s*311.7)*43758.5453; return v-np.floor(v)
def fx(f,kind,t,a=1.):
    """moving air in front of a picture: snow rain embers haze smoke sunny night"""
    if not kind: return f
    if kind in('snow','rain','embers','sunny','night'):
        n=dict(snow=230,rain=260,embers=90,sunny=46,night=60)[kind]; i=np.arange(n); z=.35+.65*h1(i,3); L=np.zeros((H//2,W//2),np.uint8)
        if kind=='snow': x=(h1(i)*1.3*W+(-90*t+40*np.sin(t*.9+i))*z*2)%(W+80)-40; y=(h1(i,1)*H+t*230*z)%(H+40)-20; r=1.2+3.4*z**2; col=(255,252,248); al=.85
        elif kind=='rain': x=(h1(i)*1.3*W-190*t*z)%(W+80)-40; y=(h1(i,1)*H+t*1500*z)%(H+80)-40; r=z; col=(235,220,205); al=.42
        elif kind=='embers': p=(h1(i,1)+t*(.10+.16*z))%1; x=(h1(i)*W+90*np.sin(t*1.3+i)*z+60*t*z)%W; y=H*(1.05-1.1*p); r=(1.2+2.6*z)*(1-p)**.4; col=(70,165,255); al=.95
        else: p=(h1(i,1)+t*.02*(1+z))%1; x=(h1(i)*W+46*np.sin(t*.4+i*2))%W; y=H*p; r=1.4+3.*z; col=(190,235,255); al=.40*(.6+.4*np.sin(t*1.5)); 
        if kind=='rain':
            for q,w,s in zip(x,y,z): cv2.line(L,(int(q/2),int(w/2)),(int(q/2-3*s),int(w/2+24*s)),int(255*s),1,cv2.LINE_AA)
        else:
            tw=.55+.45*np.sin(t*(3+4*h1(i,5))+i) if kind!='snow' else np.ones(n)
            for q,w,s,b in zip(x,y,r,tw): cv2.circle(L,(int(q*4),int(w*4)),max(4,int(s*4)),int(255*b),-1,cv2.LINE_AA,3)
        L=cv2.resize(cv2.GaussianBlur(L,(0,0),.7),(W,H)); m=(L.astype(np.float32)*(al*a/255))[...,None]; f[:]=(f*(1-m)+np.array(col,np.float32)*m).astype(np.uint8)
    if kind in('haze','smoke'):
        N=_nz(); s=int(t*26)%1024; q=np.hstack([N,N])[:,s:s+480]; s2=int(t*41+300)%1024; q=q*.6+np.hstack([N,N])[::-1,s2:s2+480]*.4; g=np.linspace(.25,1,270,dtype=np.float32)[:,None] if kind=='haze' else np.linspace(1,.35,270,dtype=np.float32)[:,None]; m=cv2.resize(np.clip(q*g,0,1),(W,H))[...,None]*(.34 if kind=='haze' else .40)*a; c=(206,222,236) if kind=='haze' else (52,56,66); f[:]=(f*(1-m)+np.array(c,np.float32)*m).astype(np.uint8)
    return f
@lru_cache(1)
def _nz():
    r=np.random.default_rng(5); o=np.zeros((270,1024),np.float32)
    for s,a in((90,1),(40,.6),(18,.35)): n=r.standard_normal((270//s+3,1024//s+1)).astype(np.float32); n=np.hstack([n,n[:,:2]]); o+=a*cv2.resize(n,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)[:270,:1024]
    k=np.linspace(0,1,120,dtype=np.float32); o[:,-120:]=o[:,-120:]*(1-k)+o[:,:120][:, ::-1]*k*0+k*o[:,:1]; return np.clip(o*.35+.45,0,1)
@lru_cache(4)
def _vg(k): y,x=np.mgrid[0:H,0:W].astype(np.float32); d=((x/W-.5)/.72)**2+((y/H-.5)/.72)**2; return cv2.merge([(255*(1-np.clip(d-.25,0,1)*k/10)).astype(np.uint8)]*3)
def finish(f,k=5): return cv2.multiply(f,_vg(k),scale=1/255.)
def shake(f,a,t):
    if a<.03: return f
    z=1+.02*a; return cv2.warpAffine(f,np.float32([[z,0,8*a*np.sin(t*83)+(1-z)*W/2],[0,z,10*a*np.sin(t*97+1)+(1-z)*H/2]]),(W,H),borderMode=cv2.BORDER_REFLECT)
def counter(f,v,unit,x,y,h,pre='',color=None,a=1.):
    s=pre+(f'{v:,.0f}' if abs(v)>=20 or float(v).is_integer() else f'{v:.1f}'); im=_num(s,color); sprite(f,im,x,y,h*im.shape[0]/_num('0',color).shape[0],a=a)
    if unit: im2=pp.text(unit,'plate',60); sprite(f,im2,x,y+h*.78,h*.46,a=a)
@lru_cache(900)
def _glyph(c,color): return pp.text(c,'word',150,color)
@lru_cache(300)
def _num(s,color=None): return pp.text(s,'word',150,color,font_='anton')
