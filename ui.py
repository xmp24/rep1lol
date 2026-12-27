import cv2,numpy as np,functools
from PIL import Image,ImageDraw,ImageFont
FT='assets/lilita.ttf'
@functools.lru_cache(400)
def fnt(s): return ImageFont.truetype(FT,s)
@functools.lru_cache(600)
def txt(s,tam,col=(255,255,255),b=None,bc=(14,20,44),som=True):
    b=max(3,tam//9) if b is None else b; f=fnt(tam); x0,y0,x1,y1=f.getbbox(s,stroke_width=b); p=8+(tam//12 if som else 0); im=Image.new('RGBA',(x1-x0+2*p,y1-y0+2*p),(0,0,0,0)); d=ImageDraw.Draw(im)
    if som: d.text((p-x0,p-y0+max(3,tam//14)),s,font=f,fill=bc+(255,),stroke_width=b,stroke_fill=bc+(255,))
    d.text((p-x0,p-y0),s,font=f,fill=col+(255,),stroke_width=b,stroke_fill=bc+(255,)); return pm(np.array(im))
def pm(a): # RGBA -> BGRA premultiplicado
    a=a.astype(np.uint16); o=a.copy(); al=a[...,3:4]; o[...,:3]=a[...,2::-1]*al//255; return o.astype(np.uint8)
@functools.lru_cache(300)
def caja(w,h,r,col,borde=(14,20,44),bw=6,al=255):
    s=2; im=Image.new('RGBA',(w*s,h*s),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,w*s-1,h*s-1),r*s,fill=borde+(al if al<255 else 255,)); d.rounded_rectangle((bw*s,bw*s,(w-bw)*s-1,(h-bw)*s-1),max(1,(r-bw)*s),fill=col+(al,)); return pm(np.array(im.resize((w,h),Image.LANCZOS)))
@functools.lru_cache(300)
def bandera(c,w,h,r=10,bw=4):
    im=Image.open(f'assets/flags/{c.lower()}.png').convert('RGB').resize((w,h),Image.LANCZOS); m=Image.new('L',(w*2,h*2),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w*2-1,h*2-1),r*2,fill=255); m=m.resize((w,h),Image.LANCZOS); im.putalpha(m); o=caja(w+2*bw,h+2*bw,r+bw,(255,255,255),bw=0).copy(); pega(o,pm(np.array(im)),w//2+bw,h//2+bw); return o
@functools.lru_cache(200)
def globo(s,tam,lado):
    t=txt(s,tam,(20,26,52),b=0,som=False); h,w=t.shape[:2]; W,H=w+44,h+34; S=2; im=Image.new('RGBA',((W+8)*S,(H+44)*S),(0,0,0,0)); d=ImageDraw.Draw(im); cx=(W*.28 if lado>0 else W*.72)*S
    for e,c in((0,(14,20,44,255)),(5,(255,255,255,255))):
        d.rounded_rectangle((e*S,e*S,(W-e)*S,(H-e)*S),(26-e)*S,fill=c); k=e*1.3; tx=cx-(40*lado)*S; d.polygon([(cx-(18-k)*S,(H-e-3)*S),(cx+(18-k)*S,(H-e-3)*S),(tx+(k*lado*1.2)*S,(H+36-k*1.9)*S)],fill=c)
    o=pm(np.array(im.resize((W+8,H+44),Image.LANCZOS))); pega(o,t,W/2,H/2); return o,((cx-(40*lado)*S)/S,H+36)
def pega(F,s,x,y,z=1.,al=1.,ang=0.,ax=.5,ay=.5):
    """centra s (BGRA premult) en x,y sobre F (BGR o BGRA)"""
    if al<=.01 or z<=.02: return
    if abs(z-1)>.004 or abs(ang)>.05:
        h,w=s.shape[:2]; c,sn=np.cos(np.radians(ang))*z,np.sin(np.radians(ang))*z; W=int(abs(w*c)+abs(h*sn))+4; H=int(abs(h*c)+abs(w*sn))+4; fx=x-(W/2)-(ax-.5)*w*z; fy=y-H/2-(ay-.5)*h*z; ix,iy=int(np.floor(fx)),int(np.floor(fy))
        M=np.float32([[c,sn,W/2-c*w/2-sn*h/2+fx-ix],[-sn,c,H/2+sn*w/2-c*h/2+fy-iy]]); s=cv2.warpAffine(s,M,(W+1,H+1),flags=cv2.INTER_AREA if z<.6 else cv2.INTER_LINEAR); 
    else: h,w=s.shape[:2]; ix,iy=int(round(x-w*ax)),int(round(y-h*ay))
    h,w=s.shape[:2]; X0,Y0=max(0,ix),max(0,iy); X1,Y1=min(F.shape[1],ix+w),min(F.shape[0],iy+h)
    if X1<=X0 or Y1<=Y0: return
    s=s[Y0-iy:Y1-iy,X0-ix:X1-ix]; 
    if al<.99: s=cv2.convertScaleAbs(s,alpha=al)
    d=F[Y0:Y1,X0:X1]; a=255-s[...,3]; a3=cv2.merge([a]*d.shape[2]); d[:]=cv2.add(cv2.multiply(d,a3,scale=1/255),s[...,:d.shape[2]])
def ojos(F,x,y,r,mx=0,my=0,abre=1.,cara='n',al=1.):
    """dos ojos; r=radio de cada uno; mira hacia mx,my (-1..1)"""
    sh=4; q=1<<sh; P=lambda a:int(round(a*q)); D=(26,16,10)
    for s in(-1,1):
        X=x+s*r*.98; rx,ry=r*.95,r*1.16*max(.06,abre)
        cv2.ellipse(F,(P(X),P(y)),(P(rx+max(1.5,r*.14)),P(ry+max(1.5,r*.14))),0,0,360,D,-1,cv2.LINE_AA,sh); cv2.ellipse(F,(P(X),P(y)),(P(rx),P(ry)),0,0,360,(255,255,255),-1,cv2.LINE_AA,sh)
        if abre>.3:
            pr=r*(.30 if cara=='m' else .5); px,py=X+mx*(rx-pr)*.75,y+my*(ry-pr)*.7
            cv2.circle(F,(P(px),P(py)),P(pr),D,-1,cv2.LINE_AA,sh); cv2.circle(F,(P(px-pr*.32),P(py-pr*.36)),P(pr*.3),(255,255,255),-1,cv2.LINE_AA,sh)
        if cara=='c' and r>5: # cejas decididas
            a=np.array([[X-s*r*1.0,y-r*.62],[X+s*r*1.05,y-r*1.28]]); cv2.line(F,(P(a[0,0]),P(a[0,1])),(P(a[1,0]),P(a[1,1])),D,max(2,int(r*.36)),cv2.LINE_AA,sh)
        if cara=='m' and r>9: cv2.ellipse(F,(P(X),P(y-r*1.55)),(P(r*.55),P(r*.22)),s*14,180,360,D,max(2,int(r*.2)),cv2.LINE_AA,sh)
