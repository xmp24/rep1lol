"""LAYER 5 PEOPLE - stickers and acting. All colours BGR(A) uint8; every draw_* works in place on a BGR frame.
Everything is cached in assets/ (built on first use; `python3 people.py build` builds all)."""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont
from core import sprite, over, ease, outback, spring, clamp
from artkit import *
from flagchar import FlagChar, blit, _strip, _poly
import art_props as AP
AS='/home/claude/uscan/assets'
import numba as nb
@nb.njit(cache=True,fastmath=True,nogil=True)
def _screen(d,q,c):
    for y in range(d.shape[0]):
        for x in range(d.shape[1]):
            if q[y,x]>.002:
                for k in range(3): d[y,x,k]=int(d[y,x,k]+(255-d[y,x,k])*c[k]*min(1.,q[y,x])+.5)
def _save(fn,im): t=fn+f'.{os.getpid()}.png'; cv2.imwrite(t,im,[cv2.IMWRITE_PNG_COMPRESSION,4]); os.replace(t,fn)
def _cached(name,make):
    fn=f'{AS}/{name}.png'
    if not os.path.exists(fn): _save(fn,make())
    return cv2.imread(fn,-1)
def _fly(k):
    """winged invitation, wing phase k/16"""
    a=np.sin(2*np.pi*k/16); W,H=1100,760; C=np.zeros((H,W,4),np.float32); wg=paint(AP.wing(),340,300,1.25).astype(np.float32); en=paint(AP.envelope(),420,290,1.05).astype(np.float32); sl=paint(AP.seal(),140,140,.72).astype(np.float32)
    def put(im,rx,ry,px,py,rot,sx=1.,sy=1.,dim=1.):
        nonlocal C
        r=np.radians(rot); A_=np.array([[np.cos(r),-np.sin(r)],[np.sin(r),np.cos(r)]])@np.diag([sx,sy]); T=np.array([px,py])-A_@np.array([rx,ry]); p=im.copy(); p[...,:3]*=p[...,3:]/255*dim; q=cv2.warpAffine(p,np.hstack([A_,T[:,None]]),(W,H),flags=cv2.INTER_AREA); C=C*(1-q[...,3:]/255)+q
    rt=-34-34*a if False else -20-32*a; ys=.82+.22*a
    put(wg,38,294,700,360,rt,1.0,ys); put(wg,38,294,400,360,-rt,-1.0,ys)
    put(en,220,152,550,410+0*a,0); put(sl,50,50,550,432,0)
    return finish(np.dstack([np.clip(C[...,:3]/np.maximum(C[...,3:],1)*255,0,255),C[...,3]]).astype(np.uint8),outline=9)
def _rolled(w,h,seed):
    p=AP.parchment_tex(w,h,seed,rough=5); g,u=grad([(0,'#f8e8bd'),(.35,'#e6cb8e'),(.8,'#a97f45'),(1,'#6d4a22')],0,0,1,0); W,H=w+110,h+70; C=np.zeros((H,W,4),np.uint8); C[35:35+h,55:55+w]=p; c=C[...,:3].astype(np.float32); xx=np.arange(W,dtype=np.float32); c*= (1-.42*np.exp(-np.clip(xx-88,0,None)/26)-.42*np.exp(-np.clip(W-88-xx,0,None)/26))[None,:,None]; C[...,:3]=np.clip(c,0,255)
    ov=[]
    for x in(20,W-86): ov.append((g+P(f'M{x},{24} Q{x+33},{10} {x+66},{24} V{H-24} Q{x+33},{H-10} {x},{H-24}Z',u,'#5a3a18',4)+E(x+33,24,33,11,'#d9b878','#5a3a18',4)+E(x+33,24,17,5,'none','#8a6230',3)+L(f'M{x+14},60 V{H-70} M{x+48},90 V{H-50}','#9a7440',2,'opacity=".5"'),dict(bevel=12,k=.35,sh=.5)))
    o=paint(ov,W,H,1,tex=.05); a=o[...,3:]/255.; C[...,:3]=(C[...,:3]*(1-a)+o[...,:3]*a).astype(np.uint8); C[...,3]=np.maximum(C[...,3],o[...,3]); return C
_MK={'quill':lambda:paint(AP.quill(),360,420,2),'quill_s':lambda:finish(paint(AP.quill(),360,420,1.5)),'coin':lambda:finish(paint(AP.coin(),300,300,1.4,tex=.02)),'coin_flat':lambda:paint(AP.coin_flat(),300,150,1.2,tex=.015),
 'crown':lambda:finish(paint(AP.crown(),500,460,1.6,tex=.022)),'snowflake':lambda:finish(paint(AP.snowflake(),360,360,1.7,tex=.02)),'red_x':lambda:finish(AP.splash_x(),rim=False),'seal':lambda:finish(paint(AP.seal(),140,140,2)),
 'envelope':lambda:finish(paint(AP.envelope(),420,290,1.5)),'parchment':lambda:finish(_rolled(1240,330,21),outline=9),'parchment_tall':lambda:finish(AP.parchment_tex(760,900,33),outline=9),'leaf':lambda:AP.wood_leaf(),'stone':lambda:AP.stone_frame()[0],
 **{f'fly_{k}':(lambda k=k:_fly(k)) for k in range(16)}}
@lru_cache(None)
def img(name):
    """finished BGRA sprite: quill quill_s coin crown snowflake red_x seal envelope parchment parchment_tall fly_0..15"""
    return _cached('p_'+name,_MK[name])
# ------------------------------------------------------------------ frame banks (soldiers, civilians)
NW,NC=48,60
class _Bank:
    def __init__(s,name,n,make): s.f=f'{AS}/bank_{name}.npz'; s.n=n; s.mk=make; s.b=None
    def load(s):
        if s.b is None:
            if not os.path.exists(s.f):
                b=[cv2.imencode('.png',s.mk(i),[cv2.IMWRITE_PNG_COMPRESSION,3])[1].ravel() for i in range(s.n)]; t=s.f+f'.{os.getpid()}.npz'; np.savez(t,**{str(i):x for i,x in enumerate(b)}); os.replace(t,s.f)
            z=np.load(s.f); s.b=[z[str(i)] for i in range(s.n)]
        return s
    @lru_cache(400)
    def get(s,i,div=1):
        im=cv2.imdecode(s.load().b[i%s.n],-1); return cv2.resize(im,None,fx=1/div,fy=1/div,interpolation=cv2.INTER_AREA) if div>1 else im
def _mk_us(i): from art_soldiers import us_soldier; return finish(paint(us_soldier(2*np.pi*i/NW),300,498,.9),outline=7)
def _mk_civ(k): 
    def f(i): from art_people import civ; return finish(paint(civ(k,2*np.pi*i/NC),320,500,.9),outline=7)
    return f
_US=_Bank('us',NW,_mk_us); _CV=[_Bank(f'civ{k}',NC,_mk_civ(k)) for k in range(9)]
def _bank(frame,B,u,sx,foot,h,flip,a,rot,sq,natural,ftf):
    if h<6: return
    d=max(1,int(natural/max(h,1)/1.02)); im=B.get(int(np.floor(u*B.n))%B.n,d); sprite(frame,im,sx,foot,h*(im.shape[0]*d/natural),rot=rot,squash=sq,a=a,anchor=(.5,ftf),flip=flip)
def draw_soldier(frame,sx,foot_y,h,t,phase=0.,flip=False,hz=1.05,a=1.,rot=0.,squash=1.):
    """US 1812 infantryman marching; feet at (sx,foot_y), h = body height px (shako top to boots). flip=True faces left. Ground speed that avoids skating: soldier_speed(h,hz) px/s."""
    _bank(frame,_US,t*hz+phase,sx,foot_y,h,flip,a,rot,squash,410.,(478*.9+32)/(498*.9+64))
def soldier_speed(h,hz=1.05): return h*.62*hz
CIV=('farmer','doctor','builder','executive','kid','grandma','dancer','chef','coffee')
def draw_civilian(frame,k,sx,foot_y,h,t,a=1.,scale=1.,rot=0.,flip=False):
    """k 0..8 (see CIV). h = adult height px; every person has its own idle loop and tempo."""
    hz=(.42,.36,.95,.33,1.15,.45,1.0,.7,.38)[k]; _bank(frame,_CV[k],t*hz+k*.137,sx,foot_y,h*scale,flip,a,rot,1.,400.,(482*.9+32)/(500*.9+64))
# ------------------------------------------------------------------ redcoats
@lru_cache(None)
def redcoat_img(kind='torch',fire=True,outline=True,mir=False):
    """BGRA 560x1120 source (+pad); kind torch|musket; fire = orange light on the edges; outline=False = no white border"""
    from art_soldiers import redcoat,fire_rim
    def mk(): r=paint(redcoat(kind,mir),560,1120,1); r=fire_rim(r) if fire else r; return finish(r,outline=13 if outline else 0,shadow=outline)
    return _cached(f'red_{kind}_{int(fire)}{int(outline)}{int(mir)}',mk)
@lru_cache(4)
def _nz(seed): return [np.tile(noise(256,128,((22,1),),seed+i),(1,1)) for i in range(2)]
def flame(t,w=150,h=240,seed=0):
    """animated flame BGRA (straight alpha), base at the bottom centre"""
    A0,B0_=_nz(seed); yy,xx=np.mgrid[0:120,0:80].astype(np.float32); y=1-yy/120; 
    n=cv2.remap(A0,xx*1.0%127,(yy*1.1+t*190)%255,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)*.6+cv2.remap(B0_,(xx*1.7)%127,(yy*2+t*330)%255,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)*.35
    n=blur(n,1.2); X=(xx-40)/40+n*.20*y+.10*np.sin(t*7+y*4)*y; wd=np.interp(y,[0,.08,.25,.5,.8,1],[.30,.46,.56,.42,.17,.0]).astype(np.float32); f=1-(np.abs(X)/(wd+1e-3))**1.7+n*.20*y; f=np.clip(f,0,1)*np.clip(y/.05,0,1)
    st=np.array([0,.12,.35,.62,1]); c=np.dstack([np.interp(f,st,v) for v in([10,20,30,90,215],[20,60,140,215,250],[150,235,255,255,255])]); a=np.clip(f*6,0,1); im=np.dstack([c,a*255]).astype(np.float32); return np.clip(cv2.resize(im,(w,h),interpolation=cv2.INTER_CUBIC),0,255).astype(np.uint8)
def glow(frame,sx,sy,r,col=(60,150,255),a=.6):
    """additive round glow"""
    x0,y0,x1,y1=int(max(0,sx-r)),int(max(0,sy-r)),int(min(frame.shape[1],sx+r)),int(min(frame.shape[0],sy+r))
    if x1<=x0 or y1<=y0 or a<=0: return
    st=max(1,int(r/60)); X=(np.arange(x0,x1+st,st)-sx)/r; Y=(np.arange(y0,y1+st,st)-sy)/r; q=np.clip(1-X[None]**2-Y[:,None]**2,0,1)**3*a; q=cv2.warpAffine(q.astype(np.float32),np.float32([[st,0,0],[0,st,0]]),(x1-x0,y1-y0),flags=cv2.INTER_LINEAR); d=frame[y0:y1,x0:x1]; c=np.array(col,np.float32)/255
    if d.dtype==np.uint8: _screen(d,q,c)
    else: d[:]=d+(255-d)*c*q[...,None]
def draw_redcoat(frame,sx,foot_y,h,t,kind='torch',fire=True,outline=True,flip=False,a=1.):
    """standing redcoat seen from behind, breathing; the torch has a live flame. h = body height px (boots to plume), up to ~900"""
    im=redcoat_img(kind,fire,outline,flip); pad=(im.shape[0]-1120)//2; H=im.shape[0]*h/1067.; rot=.7*np.sin(t*1.3+(kind=='torch')); sq=1+.006*np.sin(t*2.6+(2 if flip else 0)); an=((250+pad)/im.shape[1],(1085+pad)/im.shape[0])
    if kind=='torch':
        k=h/1067.; r=np.radians(rot); vx,vy=(446-250)*k*(-1 if flip else 1),(138-1085)*k*sq**.5; tx,ty=sx+vx*np.cos(r)-vy*np.sin(r),foot_y+vx*np.sin(r)+vy*np.cos(r); fl=.9+.1*np.sin(t*23)*np.sin(t*9.7); glow(frame,tx,ty-60*k,330*k,a=.55*fl*a); f=flame(t,150,240,3 if flip else 0)
        sprite(frame,im,sx,foot_y,H,rot=rot,squash=sq,a=a,anchor=an,flip=flip); sprite(frame,f,tx,ty+16*k,270*k,rot=rot*2+3*np.sin(t*5),a=a,anchor=(.5,1)); glow(frame,tx,ty-90*k,120*k,(120,210,255),.35*fl*a)
    else: sprite(frame,im,sx,foot_y,H,rot=rot,squash=sq,a=a,anchor=an,flip=flip)
# ------------------------------------------------------------------ props
@lru_cache(4)
def _letter(kind):
    if kind=='jefferson': return AP.letter_layers()
    return AP.letter_layers(["York, Nov. 15. 1777","  Canada, acceding to this","confederation, shall be","admitted into, and entitled","to all the advantages of","this Union.","            Congress"],seed=15,size=50)
@lru_cache(80)
def _letter_img(kind,q): im,pen=AP.letter_at(_letter(kind),q/80.); return im,pen
def draw_letter(frame,sx,sy,h,prog=1.,rot=0.,kind='jefferson',a=1.,seal=0.):
    """parchment letter (640x760) written up to prog 0..1; returns the pen point on screen. kind jefferson|invite. seal 0..1 stamps the wax seal"""
    im,pen=_letter_img(kind,int(round(clamp(prog)*80))); k=h/im.shape[0]; sprite(frame,im,sx,sy,h,rot=rot,a=a); r=np.radians(rot); f=lambda x,y:(sx+(x-im.shape[1]/2)*k*np.cos(r)-(y-im.shape[0]/2)*k*np.sin(r),sy+(x-im.shape[1]/2)*k*np.sin(r)+(y-im.shape[0]/2)*k*np.cos(r))
    if seal>0: x,y=f(im.shape[1]*.77,im.shape[0]*.85); sprite(frame,img('seal'),x,y,h*.19*(1+1.2*(1-seal)),rot=rot+12,a=min(1,seal*2)*a)
    return f(*pen)
def draw_invite(frame,sx,sy,h,t,rot=0.,hz=2.6,a=1.,scale=1.):
    """winged sealed invitation; flaps and bobs. h = sprite height (envelope is ~.4 h)"""
    k=int(np.floor((t*hz%1)*16)); im=img(f'fly_{k}'); sprite(frame,im,sx,sy+.035*h*np.cos(2*np.pi*hz*t),h*scale,rot=rot,a=a)
def ribbon(frame,p0,p1,t,grow=1.,w=26.,sag=.18,col=(38,30,214),amp=.35,a=1.,shadow=True):
    """satin ribbon from p0 to p1 (screen px), unrolls with grow 0..1, swallow-tail end, waves with t; white die-cut edge"""
    if grow<=.01: return
    p0,p1=np.array(p0,float),np.array(p1,float); d=p1-p0; n_=np.hypot(*d)+1e-6; nn=np.array([-d[1],d[0]])/n_; nn=nn if nn[1]>0 else -nn; N=72; u=np.linspace(0,grow,N); ph=u*n_/w*.62-t*5.2; en=np.sin(np.pi*np.clip(u,0,1))**.7
    c=p0+d*u[:,None]+nn*((sag*n_*4*u*(1-u)+w*amp*np.sin(ph)*en))[:,None]; tw=np.cos(ph+.6); wd=w*(.80+.20*tw); x0,y0=np.floor(c.min(0)-w*2).astype(int); x1,y1=np.ceil(c.max(0)+w*2.6).astype(int); x0,y0,x1,y1=max(0,x0),max(0,y0),min(frame.shape[1],x1),min(frame.shape[0],y1)
    if x1<=x0 or y1<=y0: return
    C=np.zeros((y1-y0,x1-x0,4),np.uint8); q=c-[x0,y0]; T=np.gradient(q,axis=0); T/=np.hypot(T[:,0],T[:,1])[:,None]+1e-9; M_=np.stack([-T[:,1],T[:,0]],1); l,r=q+M_*wd[:,None]/2,q-M_*wd[:,None]/2; col=np.array(col,float)
    tl=[l[-1],l[-1]+T[-1]*w*.75,q[-1]+T[-1]*w*.22,r[-1]+T[-1]*w*.75,r[-1]]; _poly(C,np.vstack([_strip(q,wd+3)]),tuple(col*.35)); _poly(C,np.array(tl)+T[-1]*1.2,tuple(col*.35))
    for i in range(N-1):
        s=.80+.34*tw[i]; cc=np.clip(col*s+(max(0,tw[i]-.72)*230),0,255); _poly(C,[l[i],l[min(N-1,i+2)],r[min(N-1,i+2)],r[i]],tuple(cc))
    _poly(C,tl,tuple(np.clip(col*(.8+.34*tw[-1]),0,255)))
    for z in(.36,-.36): _poly(C,_strip(q+M_*(wd*z)[:,None],1.6),tuple(np.clip(col+90,0,255)*.95))
    blit(frame,C,x0,y0,3.2,9. if shadow else .5,a)
@lru_cache(None)
def _coinf(): return img('coin_flat')
def coin_tower(n,w=200):
    """finished sprite of a stack of n coins (w px wide), slightly uneven"""
    return finish(_tower(n,w,None),outline=max(3,w*.022))
def _tower(n,w,off):
    c=_coinf(); k=w/c.shape[1]; c=cv2.resize(c,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); dy=w*.112; r=np.random.default_rng(5); H=int(c.shape[0]+dy*(n+1.5)+(w*1.2 if off is not None else 0)); W=int(w*1.16); C=np.zeros((H,W,4),np.float32)
    for i in range(int(n)):
        z=0 if off is None else off[i]
        if z is None: continue
        x,y=(W-w)/2+r.uniform(-.035,.035)*w,H-c.shape[0]-i*dy-z; M_=np.float32([[1,0,x],[0,1,y]]); p=c.astype(np.float32); p[...,:3]*=p[...,3:]/255; b=cv2.warpAffine(p,M_,(W,H)); 
        if z<2 and i>0: C[...,:3]*=1-.38*np.clip(cv2.warpAffine(b[...,3:],np.float32([[1,0,2],[0,1,w*.05]]),(W,H))[...,None]/255,0,1)*(C[...,3:]>0)
        C=C*(1-b[...,3:]/255)+b
    return np.dstack([np.clip(C[...,:3]/np.maximum(C[...,3:],1)*255,0,255),C[...,3]]).astype(np.uint8)
@lru_cache(300)
def _tower_c(n,w,off): return finish(_tower(n,w,off),outline=max(3,w*.022))
def draw_coin_tower(frame,sx,base_y,n,w,t,t0,every=.06,a=1.):
    """coins drop one by one from t0 and squash into a tower; base centre at (sx,base_y)"""
    off=[]
    for i in range(n):
        x=t-t0-i*every
        if x<=0: break
        off.append(round(max(0,w*1.15*(1-x/.16)**1),0) if x<.16 else 0.)
    if not off: return
    im=_tower_c(len(off),int(w),tuple(off)); l=t-t0-(len(off)-1)*every-.16; sq=1-.05*np.exp(-max(0,l)*14)*np.cos(max(0,l)*40)*(l>0); pad=(im.shape[1]-int(w*1.16))//2; sprite(frame,im,sx,base_y,im.shape[0],squash=sq,a=a,anchor=(.5,1-pad/im.shape[0]))
# ------------------------------------------------------------------ door
_DM=300
@lru_cache(130)
def _door(k):
    o=k/120.; st=img('stone'); lf=img('leaf').astype(np.float32); hS,wS=st.shape[:2]; W,H=wS+2*_DM,hS+90; ox,oy=_DM,30; hx_,hy_=ox+130,oy+144; w,h=520,900; yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    la=np.zeros((H,W),np.float32); la[hy_:hy_+h,hx_:hx_+w]=lf[...,3]/255; cx,cy=hx_+w*.52,hy_+h*.50; r=np.hypot((xx-cx)/w,(yy-cy)/h); an=np.arctan2(yy-cy,xx-cx); ray=.5+.5*np.sin(an*13+1)*np.sin(an*7); g=np.clip(1.25-r*1.5,0,1); b=np.clip(.55+.75*o,0,1.2)
    lit=np.dstack([np.clip((70+185*g**1.2+30*ray*g)*b,0,255),np.clip((170+90*g+26*ray)*b,0,255),np.clip((236+30*g)*b,0,255)])
    jamb=np.clip((blur(1-la,9)-.02)*1.7,0,1)*la; lit*=1-jamb[...,None]*np.array([.62,.5,.32],np.float32)
    C=np.zeros((H,W,4),np.float32); p=lit; C[...,:3]=p*la[...,None]; C[...,3]=la
    s=np.zeros((H,W,4),np.float32); s[oy:oy+hS,ox:ox+wS]=st; sa=s[...,3:]/255; sc=s[...,:3]*(1+np.array([.25,.62,.95],np.float32)*o*.75*np.exp(-np.maximum(0,cv2.distanceTransform((la<.5).astype(np.uint8),cv2.DIST_L2,5))/26)[...,None]); C=C*(1-sa); C[...,:3]+=np.clip(sc,0,255)*sa; C[...,3:]+=sa
    # leaf: hinge on the left, swings towards the viewer
    th=np.radians(104*o); D=2100.; ex,ey=hx_+w*.62,hy_+h*.45
    def pr(x,y,z): q=D/(D-z); return ex+(x-ex)*q,ey+(y-ey)*q
    def quad(off): # off = depth of the slice behind the front face
        nx,nz=np.sin(th)*off*-1*-1,-np.cos(th)*off; c,s_=np.cos(th),np.sin(th); P_=[]
        for u,v in((0,0),(w,0),(w,h),(0,h)): P_.append(pr(hx_+u*c+nx,hy_+v,u*s_+nz+0))
        return np.float32(P_)
    src=np.float32([(0,0),(w,0),(w,h),(0,h)]); pm=lf.copy(); a_=pm[...,3:]/255; T=36; sd=pm.copy(); sd[...,:3]=np.array([22,46,84]); 
    cs=lambda im,q:cv2.warpPerspective(np.dstack([im[...,:3]*(im[...,3:]/255),im[...,3:]/255]),cv2.getPerspectiveTransform(src,q),(W,H),flags=cv2.INTER_AREA if o<.3 else cv2.INTER_LINEAR)
    def put(q): 
        nonlocal C; C=C*(1-q[...,3:]); C+=q
    if o>.005:
        f0=quad(0); sh=cs(np.dstack([np.zeros_like(lf[...,:3]),lf[...,3:]]),f0); sh=blur(cv2.warpAffine(sh[...,3],np.float32([[1,0,26*o],[0,1,20]]),(W,H)),12); C[...,:3]*=1-.5*sh[...,None]*np.clip(o*4,0,1)*(1-.8*la[...,None]*o)
        front_vis=(f0[1,0]-f0[0,0])>0; seq=np.linspace(T,0,13) if True else []
        # painter: far slices first. When the face has turned away the inner (lit) face is nearer
        if not front_vis: seq=seq[::-1]
        for j,of in enumerate(seq[:-1]): q=sd.copy(); q[...,:3]*=(1.+.45*o)*(.86+.22*(j%4==0)); put(cs(q,quad(of)))
        if front_vis: z=pm.copy(); z[...,:3]*=(1-.42*np.sin(th))*np.array([.92,.97,1.0],np.float32); put(cs(z,quad(0)))
        else: z=pm.copy(); z[...,:3]=np.clip(z[...,:3]*np.array([1.0,1.16,1.18]),0,255); put(cs(z,quad(T)))
    else: put(cs(pm,quad(0)))
    im=np.dstack([np.clip(C[...,:3]/np.maximum(C[...,3:],1e-3),0,255),np.clip(C[...,3],0,1)*255]).astype(np.uint8); return finish(im,outline=12)
DOOR_HOLE=(.5,.56)  # centre of the opening as a fraction of the sprite
def door(open_=0.):
    """stone-framed plank door, finished BGRA; open_ 0..1 swings the leaf (0-104 deg, true perspective) and floods gold light"""
    return _door(int(round(clamp(open_)*120)))
def draw_door(frame,sx,foot_y,h,open_=0.,t=0.,a=1.,rays=True):
    """door standing on (sx,foot_y), h = height of the stonework px. Adds moving god-rays and floor spill when open. returns screen centre of the opening"""
    im=door(open_); pad=(im.shape[0]-(img('stone').shape[0]+90))//2; full=img('stone').shape[0]-34; k=h/full; hx_,hy_=sx,foot_y-(50+450)*k; o=clamp(open_); q0=o**1.7
    if o>.02 and rays: glow(frame,hx_,hy_,h*(.55+.45*o),(70,190,255),.55*q0*a)
    sprite(frame,im,sx,foot_y,im.shape[0]*k,a=a,anchor=(.5,(pad+30+34+full)/im.shape[0]))
    if o>.02 and rays:
        r=h*1.05; x0,y0,x1,y1=[int(v) for v in(max(0,hx_-r),max(0,hy_-r),min(frame.shape[1],hx_+r),min(frame.shape[0],hy_+r))]
        if x1>x0 and y1>y0:
            q=4; X=(np.arange(x0,x1,q)-hx_)/r; Y=((np.arange(y0,y1,q)-hy_)/r)[:,None]; R_=np.hypot(X[None],Y); an=np.arctan2(Y,X[None]); z=np.clip(.5+.5*np.sin(an*9+t*.5)*np.sin(an*5-t*.33+1),0,1)**2*np.clip(1-R_,0,1)**1.5*np.clip(R_*4,0,1)*.50*q0*a+np.clip(1-R_*3.2,0,1)**1.5*.5*q0*q0*a; z=cv2.resize(z.astype(np.float32),(x1-x0,y1-y0),interpolation=cv2.INTER_LINEAR); d=frame[y0:y1,x0:x1]; c=np.array([.62,.90,1.],np.float32)
            if d.dtype==np.uint8: _screen(d,z,c)
            else: d[:]=d+(255-d)*c*np.minimum(1,z)[...,None]
    return hx_,hy_
# ------------------------------------------------------------------ text
FT={'anton':'Anton-Regular.ttf','slab':'alfa-slab-one.ttf','mont':'Montserrat[wght].ttf','ink':'im-fell-dw-pica.ttf','script':'kaushan-script.ttf','brush':'caveat-brush.ttf','fun':'lilita-one.ttf'}
@lru_cache(60)
def font(n,s):
    f=ImageFont.truetype(f'{AS}/fonts/{FT[n]}',int(s))
    if n=='mont': f.set_variation_by_axes([900])
    return f
def _mask(s,fn,size,sp=0,pad=0):
    f=font(fn,size); asc,desc=f.getmetrics(); w=int(sum(f.getlength(c)+sp for c in s) if sp else f.getlength(s)); im=Image.new('L',(w+2*pad+int(size*.2),asc+desc+2*pad),0); d=ImageDraw.Draw(im)
    if sp:
        x=pad+size*.1
        for c in s: d.text((x,pad),c,font=f,fill=255); x+=f.getlength(c)+sp
    else: d.text((pad+size*.1,pad),s,font=f,fill=255)
    a=np.array(im); ys=np.where(a.max(1)>8)[0]; xs=np.where(a.max(0)>8)[0]; return a[max(0,ys[0]-pad):ys[-1]+1+pad,max(0,xs[0]-pad):xs[-1]+1+pad]
def _hexb(c): return np.array(hx(c)[::-1],np.float32)
def _vg(h,w,top,bot): t=np.linspace(0,1,h,dtype=np.float32)[:,None,None]; return np.broadcast_to(_hexb(top)*(1-t)+_hexb(bot)*t,(h,w,3)).copy()
def _put(C,c,a,x,y): h,w=a.shape; d=C[y:y+h,x:x+w]; a=a[...,None]; d[...,:3]=d[...,:3]*(1-a)+c*a; d[...,3:]=d[...,3:]*(1-a)+255*a
def _roundrect(h,w,r): im=Image.new('L',(w*2,h*2),0); ImageDraw.Draw(im).rounded_rectangle((0,0,w*2-1,h*2-1),r*2,fill=255); return cv2.resize(np.array(im),(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255
def _plate(h,w,top,bot,r,edge=None):
    a=_roundrect(h,w,r); C=np.zeros((h,w,4),np.float32); c=_vg(h,w,top,bot)*(1+.02*noise(h,w,((2,.5),(9,.5)),3))[...,None]; s=bevel_shade(a,max(6,h*.07))[...,None]; c=c+(255-c)*np.clip(s,0,1)*.45; c*=1-np.clip(-s,0,1)*.5
    d=cv2.distanceTransform((a>.5).astype(np.uint8),cv2.DIST_L2,5); m=h*.075; ln=np.clip(1.4*h/160-np.abs(d-m),0,1)[...,None]; c=c*(1-ln)+(_hexb(edge) if edge else c*1.6+30)*ln; gl=np.linspace(1,0,h,dtype=np.float32)[:,None,None]; c+=26*(gl>.52)*gl; C[...,:3]=np.clip(c,0,255); C[...,3]=a*255; return C
def _extrude(m,depth,front=('#ffffff','#dfe6f2'),side=('#8fa3c4','#33456e'),ol='#101a36',olw=None,bev=.05):
    """m: uint8 glyph mask -> 3D word (straight down-right extrusion, bevelled face)"""
    h,w=m.shape; o=int(olw or h*.055); D=int(depth); P_=o+4; C=np.zeros((h+D+2*P_,w+D//2+2*P_,4),np.float32); a=m.astype(np.float32)/255; full=np.zeros(C.shape[:2],np.float32); lay=[]
    for i in range(D,-1,-1): x,y=P_+int(round(i*.45)),P_+i; full[y:y+h,x:x+w]=np.maximum(full[y:y+h,x:x+w],a)
    q=cv2.dilate((full*255).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*o+1,2*o+1))).astype(np.float32)/255; _put(C,_hexb(ol),blur(q,.6),0,0)
    for i in range(D,0,-1): t=i/D; g=np.linspace(1.06,.9,h,dtype=np.float32)[:,None,None]; _put(C,(_hexb(side[0])*(1-t)+_hexb(side[1])*t)*g*(1.0 if i%1==0 else .9),a,P_+int(round(i*.45)),P_+i)
    c=_vg(h,w,*front); s=bevel_shade(a,max(3,h*bev))[...,None]; c=c+(255-c)*np.clip(s,0,1)*.8; c*=1-np.clip(-s,0,1)*np.array([.22,.32,.42],np.float32); _put(C,c,a,P_,P_); return np.clip(C,0,255).astype(np.uint8)
@lru_cache(200)
def text(s,look='plate',size=120,color=None,tilt=0.,font_=None):
    """finished sprite, `size` = cap height px. look: 'plate' navy plate, white/yellow heavy letters ('*word*' = yellow) | 'word' big white 3D extruded letters | 'ink' brown ink (no plate, for parchment) | 'hand' ink handwriting"""
    if look in('ink','hand'):
        fn=font_ or ('ink' if look=='ink' else 'brush'); m=_mask(s,fn,size/.68,pad=6); m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*int(size*.022)+1,)*2)); a=m.astype(np.float32)/255; h,w=a.shape; n=noise(h,w,((3,.6),(14,.8)),len(s)); a=np.clip(blur(a,.8)*1.25-.02,0,1)*np.clip(.93+.07*n,.7,1); c=np.array([22,34,66],np.float32)*(1+.18*n)[...,None]; im=np.dstack([np.clip(c,0,255),a*255]).astype(np.uint8); return im
    fn=font_ or ('mont' if look=='plate' else 'fun'); fs=size/.70
    if look=='word':
        f=color or '#ffffff'; im=finish(_extrude(_mask(s,fn,fs,pad=2),size*.20,(f,mix(f,'#b9c6de' if f=='#ffffff' else '#a05a00',.30)),side=('#8fa3c4','#33456e') if f=='#ffffff' else (mix(f,'#7a3a00',.45),mix(f,'#4a1a00',.8))),outline=0)
    else:
        segs=[(p,i%2==1) for i,p in enumerate(s.split('*')) if p]; ms=[(_mask(p.strip() if len(segs)>1 else p,fn,fs,pad=2),y) for p,y in segs]; gap=int(size*.32); H=max(m.shape[0] for m,_ in ms); W=sum(m.shape[1] for m,_ in ms)+gap*(len(ms)-1); py,px=int(size*.42),int(size*.55); C=_plate(H+2*py,W+2*px,'#2a4684','#0f1c40',int(size*.26),'#5f86d6'); x=px
        for m,y in ms:
            a=m.astype(np.float32)/255; h,w=a.shape; o=C[py-6:py-6+0]; sh=blur(np.pad(a,14),4)[:, :]*.6; yy=py+H-h; _put(C,np.array([24,10,6],np.float32),sh,x-14+3,yy-14+int(size*.06)); c=_vg(h,w,*(('#ffe45c','#ffb30f') if (y or color=='yellow') else ('#ffffff','#e3eaf7'))); s_=bevel_shade(a,max(3,size*.06))[...,None]; c=c+(255-c)*np.clip(s_,0,1)*.7; c*=1-np.clip(-s_,0,1)*.25; _put(C,c,a,x,yy); x+=w+gap
        im=finish(np.clip(C,0,255).astype(np.uint8),outline=max(4,size*.065),rim=False)
    return _tilt(im,tilt)
def _tilt(im,tilt):
    if not tilt: return im
    h,w=im.shape[:2]; r=np.radians(tilt); W,H=int(w*abs(np.cos(r))+h*abs(np.sin(r)))+4,int(h*abs(np.cos(r))+w*abs(np.sin(r)))+4; C=np.zeros((H,W,3),np.uint8); C=np.zeros((H,W,4),np.float32); sprite4(C,im,W/2,H/2,tilt); return np.dstack([np.clip(C[...,:3]/np.maximum(C[...,3:],1)*255,0,255),C[...,3]]).astype(np.uint8)
def sprite4(C,im,x,y,rot=0.,sc=1.):
    """premultiplied-over onto a float BGRA canvas, centre at (x,y)"""
    h,w=im.shape[:2]; r=np.radians(rot); A_=np.array([[np.cos(r),-np.sin(r)],[np.sin(r),np.cos(r)]])*sc; T=np.array([x,y])-A_@[w/2,h/2]; p=im.astype(np.float32); p[...,:3]*=p[...,3:]/255; q=cv2.warpAffine(p,np.hstack([A_,T[:,None]]),(C.shape[1],C.shape[0]),flags=cv2.INTER_LINEAR); C*=1-q[...,3:]/255; C+=q
@lru_cache(40)
def label(s,size=70,col=('#1f8fc4','#0d5a8c'),tilt=0.):
    """country / ocean name plate, sea blue by default (pass two hex colours for others)"""
    m=_mask(s,'mont',size/.70,sp=size*.10,pad=2); h,w=m.shape; py,px=int(size*.40),int(size*.75); C=_plate(h+2*py,w+2*px,col[0],col[1],int(h*.9),'#bfeaff'); a=m.astype(np.float32)/255; _put(C,_hexb(dk(col[1],.6)),blur(np.pad(a,10),3)*.8,px-10+2,py-10+int(size*.07)); _put(C,_vg(h,w,'#ffffff','#e6f6ff'),a,px,py)
    for x in(int(px*.42),C.shape[1]-int(px*.42)): cv2.circle(C,(x,C.shape[0]//2),int(size*.085),(120,70,20,255),-1,cv2.LINE_AA); cv2.circle(C,(x-1,C.shape[0]//2-1),int(size*.065),(255,236,190,255),-1,cv2.LINE_AA)
    return _tilt(finish(np.clip(C,0,255).astype(np.uint8),outline=max(4,size*.08),rim=False),tilt)
@lru_cache(20)
def stamp(s='WHY?',size=260,col=('#f2402c','#a5140c'),face='#ffffff',tilt=-6.):
    """big slam plate: thick 3D slab with extruded letters ('WHY?', '?')"""
    w_=_extrude(_mask(s,'fun',size/.70,pad=2),size*.13,(face,mix(face,'#ffc46a',.35)),side=('#ffb64a','#8a2a08'),ol='#3a0806',olw=size*.05); h,w=w_.shape[:2]; py,px=int(size*.20),int(size*(.30 if len(s)>1 else .42)); H,W=h+2*py,max(w+2*px,h+2*py); D=int(size*.15); pl=_plate(H,W,col[0],col[1],int(size*.24),'#ffd7a0'); C=np.zeros((H+D,W+4,4),np.float32); a=pl[...,3]/255
    for i in range(D,0,-1): _put(C,_hexb(dk(col[1],.35+.3*i/D)),a,int(i*.0),i)
    q=C[:H,:W]; q[:]=q*(1-a[...,None])+pl*a[...,None]; q[...,3]=np.maximum(q[...,3],pl[...,3]); y,x=py+int(size*.02),(W-w)//2; sh=blur(np.pad(w_[...,3].astype(np.float32)/255,30),10)*.5; hh_,ww=sh.shape; ys,xs=max(0,y-30+14),max(0,x-30+6); cut=sh[ys-(y-30+14):,xs-(x-30+6):]; cut=cut[:H-ys,:W-xs]; _put(C,np.array([20,6,40],np.float32),cut*(C[ys:ys+cut.shape[0],xs:xs+cut.shape[1],3]/255),xs,ys); _put(C,w_[...,:3].astype(np.float32),w_[...,3].astype(np.float32)/255,x,y)
    return _tilt(finish(np.clip(C,0,255).astype(np.uint8),outline=size*.045,rim=False),tilt)
def qplate(size=220): return stamp('?',size,('#2f7fd8','#123f8c'),'#ffd93b',5.)
def draw_stamp(frame,im,sx,sy,h,t,t0,a=1.,rot=0.):
    """slam: falls from 2.6x in .13 s, squashes, shakes and settles. returns impact 0..1 (use it for camera shake)"""
    x=t-t0
    if x<=0: return 0.
    if x<.13: k=x/.13; sprite(frame,im,sx,sy,h*(2.6-1.6*k**2),rot=rot-10*(1-k),a=a*min(1,k*2.5)); return 0.
    e=np.exp(-(x-.13)*9); sprite(frame,im,sx+5*e*np.sin(x*95),sy+4*e*np.cos(x*80),h*(1-.07*e*np.cos((x-.13)*42)),rot=rot+2.2*e*np.sin(x*50),squash=1-.12*e*np.cos((x-.13)*38),a=a); return e
def draw_marching(frame,sx,sy,w,t,t0=4.0,times=None,lines=('A MERE','MATTER','OF MARCHING'),a=1.):
    """parchment banner unrolling at t0-.35 with the ink words landing one by one at `times`"""
    im=img('parchment'); k=w/im.shape[1]; g=ease(t,t0-.38,t0-.05)
    if g<=0: return
    W=im.shape[1]; c=int(W*(.07+.43*g)); L_=im[:,W//2-c:W//2+c].copy(); 
    if g<.999: # carry the rolled ends along
        e=150; L_[:,:e]=im[:,:e]; L_[:,-e:]=im[:,-e:]
    rot=-1.6+.5*np.sin(t*1.7); sprite(frame,L_,sx,sy,im.shape[0]*k,rot=rot,a=a); times=times or [t0,t0+.33,t0+.72]; ws=[text(s,'ink',98) for s in lines]; gp=58; rows=[list(range(len(ws)-1)),[len(ws)-1]] if len(ws)>1 else [[0]]; r=np.radians(rot)
    for ri,row in enumerate(rows):
        T=sum(ws[i].shape[1] for i in row)+gp*(len(row)-1); q=min(1.12,1030/T); x=-T*q/2; yy=((-66,66)[ri] if len(rows)>1 else 0)*k
        for i in row:
            z,u=ws[i],t-times[i]; cx=(x+z.shape[1]*q/2)*k; x+=(z.shape[1]+gp)*q
            if u>0: s=1+1.3*max(0,1-u/.12)**2-.06*np.exp(-u*12)*np.sin(u*45); sprite(frame,z,sx+cx*np.cos(r)-yy*np.sin(r),sy+cx*np.sin(r)+yy*np.cos(r),z.shape[0]*q*k*s,rot=rot,a=a*min(1,u/.07))
# ------------------------------------------------------------------ year reel + counter
@lru_cache(4)
def _digit_strip(ch,cw):
    """vertical strip 0-9,0 (11 cells) cream drum"""
    S=np.zeros((ch*11,cw,3),np.float32); S[:]=np.array([205,232,246]); S*=(1+.02*noise(ch*11,cw,((2,.5),(20,.6)),2))[...,None]
    for i in range(11):
        m=_mask(str(i%10),'anton',ch*.80/.86); h,w=m.shape; k=min(1,.84*cw/w); m=cv2.resize(m,(int(w*k),int(ch*.74)),interpolation=cv2.INTER_AREA); h,w=m.shape; a=m.astype(np.float32)[...,None]/255; y,x=i*ch+(ch-h)//2,(cw-w)//2; c=_vg(h,w,'#33406b','#141c3c'); S[y:y+h,x:x+w]=S[y:y+h,x:x+w]*(1-a)+c*a; S[i*ch:i*ch+2]*=.8
    return S
@lru_cache(4)
def _reel_body(n,ch,cw,g,m):
    H,W=ch+2*m,n*cw+(n-1)*g+2*m; C=_plate(H,W,'#c98f3a','#6e3f12',int(m*.9),'#ffe0a0'); 
    for i in range(n): x=m+i*(cw+g); a=_roundrect(ch+10,cw+10,14); _put(C,np.array([14,20,34],np.float32),a,x-5,m-5)
    for x,y in((m*.45,m*.45),(W-m*.45,m*.45),(m*.45,H-m*.45),(W-m*.45,H-m*.45)): cv2.circle(C,(int(x),int(y)),int(m*.17),(30,60,96,255),-1,cv2.LINE_AA); cv2.circle(C,(int(x-1),int(y-1)),int(m*.12),(170,220,250,255),-1,cv2.LINE_AA)
    im=finish(np.clip(C,0,255).astype(np.uint8),outline=9,rim=False).astype(np.float32); return im,(im.shape[0]-H)//2
def _reel_pos(d,x,i):
    """drum position (in digits) at x seconds before(-)/after(+) digit i stops"""
    if x>=0: return d+.16*np.exp(-x*16)*np.cos(x*46)*(1 if x>0 else 1)-.0
    return d-(9*(-x)+16*(-x)**1.5)-.0*i
def year_reel(frame,value,t,t0,sx,sy,size,a=1.,roll=.9,tilt=-2.):
    """brass odometer: pops in at t0-roll, digits roll with vertical motion blur, lock left to right and the whole thing slams at t0. size = height px. returns impact 0..1"""
    s=str(value); u=t-(t0-roll); pop=outback(t,t0-roll-.02,.26)
    if u<=0 or a<=0: return 0.
    ch,cw,g,m=230,158,12,46; C,o_=_reel_body(len(s),ch,cw,g,m); C=C.copy(); S=_digit_strip(ch,cw); drum=np.linspace(-1,1,ch,dtype=np.float32); lm=(1-.62*np.abs(drum)**2.6)[:,None,None]
    for i,c in enumerate(s):
        ts=t0-.16*(len(s)-1-i)*.75; ps=[]; x=t-ts; f=lambda y:_reel_pos(int(c),y,i)*1. ; p1,p0=f(x),f(x-1/60.) ; n=int(np.clip(abs(p1-p0)*ch/4,1,26)); ac=np.zeros((ch,cw,3),np.float32)
        for q in np.linspace(p0,p1,n) if n>1 else [p1]:
            y=((q%10)*ch); y0=int(y); fr=y-y0; idx=(np.arange(y0,y0+ch+1))%(10*ch); w_=S[idx]; ac+=w_[:-1]*(1-fr)+w_[1:]*fr
        ac=ac/n*lm; ac[int(ch*.06):int(ch*.16)]+=16; r=_roundrect(ch,cw,10); _put(C,np.clip(ac,0,255),r,o_+m+i*(cw+g),o_+m)
    im=np.clip(C,0,255).astype(np.uint8); e=np.exp(-max(0,t-t0)*10) if t>=t0 else 0.; k=size/(ch+2*m); sprite(frame,im,sx+(4*np.sin(t*70)*(t<t0)*.35+7*e*np.sin(t*90)),sy+6*e*np.cos(t*77),im.shape[0]*k*pop*(1+.17*e*np.cos((t-t0)*30)),rot=tilt+3*e*np.sin((t-t0)*40),a=a); return e
@lru_cache(8)
def _cbase(n,suffix,size):
    fs=size/.70; gl={}; cw=0
    for c in '0123456789,': gl[c]=_mask(c,'mont',fs,pad=0); cw=max(cw,gl[c].shape[1] if c!=',' else 0)
    sfx=_mask(suffix,'mont',fs*.62,pad=0) if suffix else None; cm=int(cw*.42); wt=sum(cm if c==',' else cw+int(size*.06) for c in n); W=wt+(sfx.shape[1]+int(size*.35) if suffix else 0); H=int(size); py,px=int(size*.42),int(size*.55); C=_plate(H+2*py,W+2*px,'#2a4684','#0f1c40',int(size*.26),'#5f86d6')
    if suffix: a=sfx.astype(np.float32)/255; _put(C,_vg(*a.shape,'#ffe45c','#ffb30f'),a,px+W-a.shape[1],py+H-a.shape[0])
    return finish(np.clip(C,0,255).astype(np.uint8),outline=max(4,size*.065),rim=False),gl,cw,cm,px,py,H
def counter(frame,value,t,t0,dur,sx,sy,h,suffix='KM²',v0=0,a=1.,tilt=-1.5):
    """navy plate counting v0 -> value between t0 and t0+dur (ease-out), pops in at t0-.1. h = plate height px"""
    size=130; fin=f'{int(value):,}'; im,gl,cw,cm,px,py,H=_cbase(fin,suffix,size); p=clamp((t-t0)/dur); p=1-(1-p)**3; s=f'{int(round(v0+(value-v0)*p)):,}'.rjust(len(fin)); C=im.copy(); o=(im.shape[0]-(H+2*py))//2; x=px+o
    for c,f in zip(s,fin):
        w=cm if f==',' else cw+int(size*.06)
        if c in gl:
            m=gl[c]; aa=m.astype(np.float32)[...,None]/255; y=py+o+H-m.shape[0]+(int(size*.16) if c==',' else 0); xx=x+(w-m.shape[1])//2; d=C[y:y+m.shape[0],xx:xx+m.shape[1],:3]; d[:]=(d*(1-aa)+_vg(*m.shape,'#ffffff','#e3eaf7')*aa).astype(np.uint8)
        x+=w
    e=np.exp(-max(0,t-t0-dur)*9)*(t>t0+dur); sprite(frame,C,sx,sy,h*im.shape[0]/(H+2*py)*outback(t,t0-.1,.3)*(1+.09*e*np.cos((t-t0-dur)*28)),rot=tilt,a=a)
def pop(frame,im,sx,sy,h,t,t0,t1=None,style='pop',rot=0.,a=1.,anchor=(.5,.5)):
    """generic entrance (and exit at t1). style: pop | drop | spin | slide | swing"""
    x=t-t0
    if x<=0 or (t1 and t>t1+.18): return
    k,dy,dx,r,sq=1.,0.,0.,rot,1.
    if style=='pop': k=outback(t,t0,.30); sq=1+.10*np.exp(-x*9)*np.sin(x*34)
    elif style=='drop': y=clamp(x/.20); dy=-(1-y*y)*h*1.9; e=np.exp(-max(0,x-.2)*9)*(x>.2); sq=1-.20*e*np.cos((x-.2)*32); dy-=abs(np.sin(max(0,x-.2)*13))*h*.10*e; a*=min(1,x/.06)
    elif style=='spin': k=outback(t,t0,.38); r=rot-200*(1-ease(t,t0,t0+.38))
    elif style=='slide': dx=-(1-outback(t,t0,.34))*h*2.2; a*=min(1,x/.08)
    elif style=='swing': k=outback(t,t0,.24); r=rot+22*np.exp(-x*4.5)*np.cos(x*15)
    if t1 and t>t1: q=clamp((t-t1)/.18); k*=1-q*q; a*=1-q*.6
    if k>.01: sprite(frame,im,sx+dx,sy+dy,h*k,rot=r,squash=sq,a=a,anchor=anchor)
def build(which='all'):
    import time; t0=time.time()
    for n in _MK: img(n)
    for c in('usa1812','usa','canada','britain'): FlagChar(c)
    for k in('torch','musket'): [redcoat_img(k,True,o,m) for o in(True,False) for m in(False,True)]
    print('props',round(time.time()-t0)); _US.load(); print('us',round(time.time()-t0),flush=True)
    for b in _CV: b.load()
    print('all',round(time.time()-t0))
if __name__=='__main__' and 'build' in sys.argv: build()
