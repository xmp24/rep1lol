from arte import *
import bisect
# ---------- espacio
rng=np.random.RandomState(7); ST=rng.normal(size=(3200,3)); ST/=np.linalg.norm(ST,axis=1)[:,None]; SM=rng.random(3200)**3.2; PV=np.stack([rng.random(60)*W,rng.random(60)*H,rng.random(60)*4+1.4,rng.random(60)*6.28],1)
yy,xx=np.mgrid[0:H:8,0:W:8].astype(np.float32); xx/=Z; yy/=Z; hh_,ww_=xx.shape
VIG=1-.40*np.clip((np.hypot((xx-960)/1920,(yy-540)/1080)-.36)/.42,0,1)**1.5; VIG=cv2.merge([cv2.resize((VIG*255).astype(np.uint8),(W,H),interpolation=cv2.INTER_LINEAR)]*3)
def neb():
    r=np.random.RandomState(3); a=np.zeros((hh_,ww_,3),np.float32); a[:]=(30,13,9); n=sum(cv2.resize(r.random((3*2**k,5*2**k)).astype(np.float32),(ww_,hh_),interpolation=cv2.INTER_CUBIC)/1.7**k for k in range(5)); n=(n-n.min())/np.ptp(n); g=np.exp(-np.hypot((xx-80)/980,(yy+60)/680)**1.6); a+=g[...,None]*np.array([50,66,104],np.float32); a+=(np.clip(n-.45,0,1)*1.5*np.exp(-np.hypot((xx-1700)/900,(yy-700)/700)**2))[...,None]*np.array([95,34,52],np.float32); a+=(np.clip(n-.5,0,1)*1.1)[...,None]*np.array([70,38,24],np.float32); return cv2.resize(a.clip(0,255).astype(np.uint8),(W,H),interpolation=cv2.INTER_CUBIC)
NEB=neb()
def espacio(cam,t):
    F=NEB.copy(); z=ST@cam.f; ok=z>.2; s=np.stack([ST@cam.r/np.maximum(z,.1)*FOCO*.8+W/2,-(ST@cam.u)/np.maximum(z,.1)*FOCO*.8+H/2],1)
    for i in np.where(ok&(s[:,0]>0)&(s[:,0]<W)&(s[:,1]>0)&(s[:,1]<H))[0]:
        b=(.35+.65*SM[i])*(.78+.22*math.sin(t*3+i)); r=(.55+1.5*SM[i])*Z; c=((255,235,215),(255,255,255),(200,225,255))[i%3]; p=(int(s[i,0]*16),int(s[i,1]*16))
        if SM[i]>.55: cv2.circle(F,p,int(r*3.2*16),tuple(int(F[min(H-1,p[1]//16),min(W-1,p[0]//16)][k]*.7+c[k]*.13*b) for k in range(3)),-1,cv2.LINE_AA,4)
        cv2.circle(F,p,int(r*16),tuple(int(v*b) for v in c),-1,cv2.LINE_AA,4)
    return F
def rayos(t):
    a=np.arctan2(yy+140,xx+160); d=np.hypot(yy+140,xx+160); r=.5+.5*np.sin(a*23+t*.22)*np.sin(a*41-t*.31+1)*np.sin(a*11+t*.13); r=r**2*np.exp(-d/1150)*.34; return cv2.resize((r[...,None]*np.array([120,175,255])).clip(0,255).astype(np.uint8),(W,H),interpolation=cv2.INTER_LINEAR)
def brillo_(F):
    q=cv2.resize(F,(W//4,H//4),interpolation=cv2.INTER_AREA); q=cv2.subtract(q,np.full_like(q,196)); b=cv2.addWeighted(cv2.GaussianBlur(q,(0,0),4*Z),.8,cv2.GaussianBlur(q,(0,0),14*Z),.7,0); F[:]=cv2.add(F,cv2.convertScaleAbs(cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR),alpha=.62))
def chispas(cx,x,y,u,n=40,sd=1,col=((1,.95,.6),(1,.7,.2),(1,1,1)),R=300):
    if not 0<u<1: return
    r=np.random.RandomState(sd); cx.save(); cx.set_line_cap(ca.LINE_CAP_ROUND)
    for i in range(n): a=r.random()*6.28; v=(.3+.7*r.random())*R*Z; d0,d1=v*eo(u),v*eo(max(0,u-.16)); g=90*Z*u*u; cx.move_to(x+math.cos(a)*d0,y+math.sin(a)*d0*.8+g); cx.line_to(x+math.cos(a)*d1,y+math.sin(a)*d1*.8+g*.8); cx.set_source_rgba(*col[i%len(col)],1-u); cx.set_line_width((2+5*r.random())*Z*(1-u)+.5); cx.stroke()
    if u<.3: q=u/.3; cx.arc(x,y,(30+120*q)*Z,0,7); cx.set_source(rg(x,y,0,(30+120*q)*Z,(0,1,1,.9,.9*(1-q)),(1,1,.8,.3,0))); cx.fill()
    cx.restore()
def polvo(cx,x,y,u,n=40,sd=1):
    if not 0<u<1: return
    r=np.random.RandomState(sd)
    for i in range(n): a=r.random()*6.28; d=(90+360*r.random())*Z*eo(u); q=(16+40*r.random())*Z*(1-u*.5); X,Y=x+math.cos(a)*d,y+math.sin(a)*d*.55-60*Z*u; k=.6*(1-u)*min(1,u*9); cx.arc(X,Y,q,0,7); cx.set_source(rg(X,Y,0,q,(0,.99,.96,.90,k),(.6,.93,.88,.80,k*.8),(1,.85,.80,.72,0),fx=X-q*.3,fy=Y-q*.3)); cx.fill()
def confeti(cx,x,y,u,sd=2):
    if not 0<u<2.4: return
    r=np.random.RandomState(sd); C_=[(1,.84,.2),(.36,.89,.5),(.95,.25,.30),(.35,.65,1),(1,1,1),(.75,.45,1)]
    for i in range(170): a=r.random()*6.28; v=(300+860*r.random())*Z; k=(1-math.exp(-2.4*u))/2; X=x+math.cos(a)*v*k; Y=y+math.sin(a)*v*k-170*Z*u+340*Z*u*u*.5; f=math.cos(u*(7+5*r.random())+i); cx.save(); cx.translate(X,Y); cx.rotate(a+u*(4+6*r.random())); cx.scale(1,abs(f)+.12); c=C_[i%6]; rr(cx,-9*Z,-5.5*Z,18*Z,11*Z,3*Z); cx.set_source_rgba(*[min(1,v_*(1.12 if f>0 else .72)) for v_ in c],cl((2.4-u)*1.6)); cx.fill(); cx.restore()
