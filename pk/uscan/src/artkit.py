"""PEOPLE toolkit: layered SVG -> painted sprite (automatic bevel light, contact shadows, texture)."""
import numpy as np, cv2, subprocess, io, os
from PIL import Image
A='/home/claude/uscan/assets'
def hx(c): c=c.lstrip('#'); return np.array([int(c[i:i+2],16) for i in (0,2,4)],float)
def mix(a,b,t): v=hx(a)*(1-t)+hx(b)*t; return '#%02x%02x%02x'%tuple(int(round(x)) for x in np.clip(v,0,255))
def lt(c,t): return mix(c,'#fff6e0',t)
def dk(c,t): return mix(c,'#1a0f24',t)
def raster(svg):
    """svg text -> BGRA uint8"""
    p=subprocess.run(['/usr/bin/rsvg-convert','--unlimited'],input=svg.encode(),capture_output=True)
    if p.returncode or not p.stdout: raise RuntimeError(p.stderr.decode()[:500])
    return cv2.cvtColor(np.array(Image.open(io.BytesIO(p.stdout)).convert('RGBA')),cv2.COLOR_RGBA2BGRA)
_id=[0]
def uid(): _id[0]+=1; return 'g%d'%_id[0]
def P(d,fill,stroke=None,sw=2,extra=''):
    s=f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"' if stroke else ''
    return f'<path d="{d}" fill="{fill}"{s} {extra}/>'
def L(d,stroke,sw,extra=''): return P(d,'none',stroke,sw,extra)
def E(x,y,rx,ry,fill,stroke=None,sw=2,rot=0,extra=''):
    s=f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}"{s} transform="rotate({rot} {x} {y})" {extra}/>'
def grad(stops,x0=0,y0=0,x1=0,y1=1,units='objectBoundingBox'):
    i=uid(); st=''.join(f'<stop offset="{o}" stop-color="{c}"/>' if not isinstance(c,tuple) else f'<stop offset="{o}" stop-color="{c[0]}" stop-opacity="{c[1]}"/>' for o,c in stops)
    return f'<linearGradient id="{i}" gradientUnits="{units}" x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}">{st}</linearGradient>',f'url(#{i})'
def rgrad(stops,cx=.5,cy=.5,r=.5,fx=None,fy=None):
    i=uid(); st=''.join(f'<stop offset="{o}" stop-color="{c}"/>' if not isinstance(c,tuple) else f'<stop offset="{o}" stop-color="{c[0]}" stop-opacity="{c[1]}"/>' for o,c in stops)
    return f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}" fx="{fx if fx is not None else cx}" fy="{fy if fy is not None else cy}">{st}</radialGradient>',f'url(#{i})'
def cyl(p0,p1,r0,r1,col,ol=.62,sw=2.2,soft=.28):
    """tapered limb with cross-section gradient"""
    p0,p1=np.array(p0,float),np.array(p1,float); d=p1-p0; n=np.hypot(*d)+1e-6; d/=n; q=np.array([-d[1],d[0]])
    if q@np.array([-1,-1])<0: q=-q
    a,b,c,e=p0+q*r0,p1+q*r1,p1-q*r1,p0-q*r0; m=(p0+p1)/2; r=max(r0,r1); g0,g1=m+q*r,m-q*r
    g,u=grad([(0,lt(col,soft)),(.38,col),(1,dk(col,soft*1.35))],g0[0],g0[1],g1[0],g1[1],'userSpaceOnUse')
    s0=1 if (np.cross(np.append(d,0),np.append(q,0))[2]>0) else 0
    dd=f'M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f} A{r1:.1f},{r1:.1f} 0 0 {1-s0} {c[0]:.1f},{c[1]:.1f} L{e[0]:.1f},{e[1]:.1f} A{r0:.1f},{r0:.1f} 0 0 {1-s0} {a[0]:.1f},{a[1]:.1f}Z'
    return g+P(dd,u,dk(col,ol),sw)
def limb(p0,p1,p2,r0,r1,r2,col,**k):
    """two-bone limb: outline first, then fills without a seam at the joint"""
    ol=k.get('ol',.62); sw=k.get('sw',2.2)
    back=cyl(p0,p1,r0,r1,dk(col,ol),ol=ol,sw=sw*2)+cyl(p1,p2,r1,r2,dk(col,ol),ol=ol,sw=sw*2)
    def f(a,b,ra,rb):
        s=cyl(a,b,ra,rb,col,**{**k,'sw':.01}); return s
    return back+f(p0,p1,r0,r1)+f(p1,p2,r1,r2)
_rng=np.random.default_rng(4)
def noise(h,w,scales=((3,.5),(1,.3),(12,.6)),seed=1):
    r=np.random.default_rng(seed); o=np.zeros((h,w),np.float32)
    for s,a in scales:
        n=r.normal(size=(int(h/s)+3,int(w/s)+3)).astype(np.float32); o+=a*cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC)
    return o/np.std(o)
def blur(a,s): return cv2.GaussianBlur(a,(0,0),s) if s>.3 else a
def bevel_shade(a,r,light=(-.55,-.83)):
    d=cv2.distanceTransform((a>.5).astype(np.uint8),cv2.DIST_L2,5); d=np.minimum(d,r)/r; hgt=np.sqrt(np.maximum(0,1-(1-d)**2)); hgt=blur(hgt.astype(np.float32),max(1,r*.18))
    gx,gy=cv2.Sobel(hgt,cv2.CV_32F,1,0,ksize=3)/8*r,cv2.Sobel(hgt,cv2.CV_32F,0,1,ksize=3)/8*r
    return np.clip(-(gx*light[0]+gy*light[1]),-1,1)
def paint(layers,w,h,scale=1,tex=.035,light=(-.55,-.83)):
    """layers: list of (svg, opts) opts: bevel(px units) k(strength) sh(contact shadow 0..1) shr(radius) tex. -> BGRA uint8 (straight alpha)"""
    layers=[(l,{}) if isinstance(l,str) else l for l in layers]; n=len(layers); cols=min(n,6); rows=(n+cols-1)//cols
    s=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{cols*w*scale}" height="{rows*h*scale}" viewBox="0 0 {cols*w} {rows*h}">'
    for i,(l,_) in enumerate(layers): s+=f'<svg x="{i%cols*w}" y="{i//cols*h}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{l}</svg>'
    im=raster(s+'</svg>'); wh,ww=int(round(h*scale)),int(round(w*scale)); C=np.zeros((wh,ww,3),np.float32); AA=np.zeros((wh,ww),np.float32); N=noise(wh,ww)
    for i,(_,o) in enumerate(layers):
        y0,x0=int(round(i//cols*h*scale)),int(round(i%cols*w*scale)); p=im[y0:y0+wh,x0:x0+ww].astype(np.float32); a=p[...,3]/255; c=p[...,:3]
        if a.max()<=0: continue
        b=o.get('bevel',7)*scale; k=o.get('k',.34)
        if b>0:
            sh=bevel_shade(a,b,light)*k; hi=np.clip(sh,0,1)[...,None]; lo=np.clip(-sh,0,1)[...,None]
            c=c+(np.array([215,242,255],np.float32)-c)*hi*.8; c=c*(1-lo*np.array([.75,.95,.95],np.float32))
        c=c*(1+N*o.get('tex',tex))[...,None]
        sr=o.get('shr',6)*scale; q=blur(a,sr); M=np.float32([[1,0,sr*.45],[0,1,sr*.9]]); q=cv2.warpAffine(q,M,(ww,wh))*o.get('sh',.42)
        C*=1-q[...,None]*np.array([.78,.95,.98],np.float32)
        C=C*(1-a[...,None])+c*a[...,None]; AA=AA*(1-a)+a
    out=np.dstack([np.clip(C/np.maximum(AA,1e-3)[...,None],0,255),AA*255]); return out.round().astype(np.uint8)
def finish(rgba,outline=None,shadow=True,rim=True,col=(255,255,255)):
    """white die-cut outline + thin warm inner edge + baked soft shadow. outline px (default 1.6% of the height). Pads the canvas."""
    h,w=rgba.shape[:2]; r=outline if outline is not None else max(3,h*.016); pad=int(r*4+4); im=cv2.copyMakeBorder(rgba,pad,pad,pad,pad,cv2.BORDER_CONSTANT,value=(0,0,0,0)); a=im[...,3].astype(np.float32)/255; c=im[...,:3].astype(np.float32)
    if r>0:
        d=cv2.distanceTransform((a<.5).astype(np.uint8),cv2.DIST_L2,5); o=np.maximum(np.clip(r+.8-d,0,1),a); o=blur(o,.7)
    else: o=a
    if rim:
        e=np.clip(a-blur(a,r*.35+.5),0,1)*1.3; c=c*(1-e[...,None]*np.array([.75,.6,.45],np.float32))
    col=np.array(col,np.float32)
    # a hint of paper shading on the white border: lower-right side a little grey-warm
    g=cv2.warpAffine(o,np.float32([[1,0,-r*.5],[0,1,-r*.6]]),(im.shape[1],im.shape[0])); wb=col*(1-.13*np.clip(o-g,0,1))[...,None]
    C=wb*(o-a*o)[...,None]+c*(a*o)[...,None]; S=np.zeros_like(a)
    if shadow: S=cv2.warpAffine(blur(o,r*1.1),np.float32([[1,0,r*.9],[0,1,r*1.7]]),(im.shape[1],im.shape[0]))*.42
    AL=o+S*(1-o); B=C+np.array([34,20,18],np.float32)*(S*(1-o))[...,None]
    return np.dstack([np.clip(B/np.maximum(AL,1e-3)[...,None],0,255),AL*255]).round().astype(np.uint8)
def trim(im,m=2):
    ys,xs=np.where(im[...,3]>3); return im[max(0,ys.min()-m):ys.max()+m+1,max(0,xs.min()-m):xs.max()+m+1]
