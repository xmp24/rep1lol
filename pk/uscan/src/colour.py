"""Layer 4 COLOUR: finished map plates, country tints and the final grade. All BGR uint8.
plate(name,style)            'full'/'east' x 'today'/'sepia' -> read-only memmap raster (use with core.warp)
ground(cam,style)            finished 1080p ground: picks full / east and blends them, no visible seam, no black corners
tint(frame,cam,name,bgr,..)  colours a country on a warped frame, in place
slab_top(cam,name,h_km,bgr)  1080p image for clay.slab(top=...)
grade(frame,style)           final look
Rebuild:  python3 src/colour.py --force
"""
import numpy as np, cv2, os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import ROOT,PLATES,W,H,plate_size,ll2w,w2ll,warp
C=ROOT+'/work/cache'
USA=(30,185,242); CANADA=BRITISH=(31,48,217)      # on-screen averages after grade (contract hues #FFC814 / #EB2A14, deepened)
_ALIAS={(20,200,255):USA,(20,42,235):CANADA}; STYLES=('today','sepia')
_c={}
def plate(name,style='today'):
    if (name,style) not in _c:
        f=f'{C}/col_{name}_{style}.npy'
        if not os.path.exists(f): _build(name)
        _c[name,style]=np.load(f,mmap_mode='r')
    return _c[name,style]

# ================================================================ land cover
# two tones (RGB) per biome, today
BIO=dict(decid=((44,100,40),(88,134,52)),boreal=((26,76,50),(56,104,62)),prairie=((142,158,70),(186,178,94)),crop=((92,138,54),(138,160,70)),
 desert=((218,166,100),(198,134,74)),red=((190,104,62),(210,146,92)),tundra=((122,130,98),(166,162,136)),ice=((238,245,250),(222,234,244)),
 lush=((36,116,44),(88,148,50)),sage=((170,146,92),(140,128,78)))
BN=list(BIO)
SEP=dict(decid=((128,116,70),(150,136,86)),boreal=((120,112,72),(142,130,86)),prairie=((184,164,110),(196,176,124)),crop=((160,146,92),(176,160,106)),
 desert=((202,172,116),(188,152,98)),red=((186,146,94),(196,162,110)),tundra=((176,164,126),(192,180,144)),ice=((226,216,190),(216,204,174)),
 lush=((126,116,68),(148,136,84)),sage=((178,154,102),(166,142,92)))
# lon, lat, biomes
_P="""-90 35 decid|-86 38 decid|-82 36 decid|-79 40 decid|-75 42 decid|-71 45 decid boreal|-68 46.5 boreal decid|-78 35 decid|-82 32.5 decid lush|-86 32 decid lush|-90 31.5 decid lush
-81 28 lush|-81 26 lush|-92.5 34.5 decid|-93 37 decid crop|-88 41 crop|-93 42 crop|-96 41 crop prairie|-84 40.5 crop decid|-90 44.5 decid crop|-85 44.5 decid|-88 46.5 boreal decid|-95 46 crop
-97 44 prairie crop|-97 38 prairie crop|-96 34 crop decid|-95 30.5 lush decid|-98 30 prairie crop|-98 27 prairie|-101 32 prairie sage|-102 36 prairie|-101 40 prairie|-102 44 prairie|-104 47 prairie|-98 48 prairie crop
-105 50.5 prairie|-110 51 prairie|-99 51 prairie crop|-113 53.5 crop boreal|-106 53.5 crop boreal|-112 48 prairie|-108 46 prairie sage|-107 43 sage prairie|-104 33 desert sage|-106 35.5 desert sage
-106 39 boreal sage|-110 38 red|-111 36 red|-109 34 sage boreal|-112 33 desert|-114 35 desert red|-115 37.5 desert sage|-117 39.5 sage desert|-117 35 desert|-116 33.5 desert|-119 43 sage|-114 43 sage|-112 40 sage desert|-120 47 sage prairie
-120 37 crop prairie|-121.5 39.5 crop prairie|-120 39 boreal|-122.5 41.5 boreal|-122.5 45 boreal lush|-124 48 boreal lush|-121 48.5 boreal|-114.5 46.5 boreal|-111 45 boreal|-118 34.3 sage
-122 52 boreal|-118 51 boreal|-127 54 boreal|-131 57 boreal|-126 58 boreal|-120 58 boreal|-112 58 boreal|-103 57 boreal|-95 54 boreal|-88 51 boreal|-82 50 boreal|-76 49 boreal|-70 50 boreal|-64 52 boreal|-57 49 boreal|-65 46 boreal decid|-63 45 decid
-120 63 boreal|-128 64 boreal tundra|-135 62 boreal|-140 65 boreal|-150 64 boreal|-158 62 boreal tundra|-164 61 tundra|-160 66 tundra|-150 69 tundra|-153 61 boreal tundra|-108 61 boreal tundra|-108 65 tundra|-98 61 tundra boreal|-98 66 tundra|-115 67 tundra|-92 58.5 tundra boreal
-72 56 boreal tundra|-73 60 tundra|-65 57 tundra boreal|-62 59 tundra|-110 71 tundra|-95 72 tundra|-120 73 tundra ice|-75 71 tundra ice|-70 67 tundra ice|-85 71 tundra ice|-80 75 ice tundra|-75 80 ice|-92 79 ice|-100 77 tundra ice|-115 76 tundra ice|-66 64 tundra
-40 75 ice|-45 65 ice|-35 70 ice|-50 70 ice|-55 77 ice|-25 77 ice|-40 81 ice|-51 64 ice tundra|-19 65 tundra decid|-17 64.4 ice
-112 29.5 desert|-114 28 desert|-111 25.5 desert|-106 30 desert|-104 27 desert sage|-102 24 desert sage|-106 24.5 sage decid|-103 20.5 sage crop|-99 19.5 sage crop|-98 23 crop lush|-96 18.5 lush|-93 16.5 lush|-89.5 19 lush|-89 15 lush|-85 13 lush|-84 10 lush|-80 9 lush|-78 21.5 lush|-71 19 lush|-66 18 lush
-75 8 lush|-73 3 lush|-68 8 crop lush|-63 6 lush|-60 2 lush|-54 4 lush|-155 20 lush sage|-157 21.5 lush|-8 53 crop decid|-2 53 crop decid|-4 57 decid tundra|3 47 crop decid|-4 40 sage prairie|10 50 crop decid|15 65 boreal|25 65 boreal|8 61 tundra boreal|-6 34 sage|-5 28 desert|100 70 tundra|140 65 boreal|160 65 boreal tundra|175 66 tundra|165 57 boreal|150 60 boreal|-172 65 tundra|60 70 tundra|40 60 boreal|10 43 crop decid|60 80 ice"""
GK=6.  # km/px of the coarse world fields (extent of 'full')
def _fields():
    """smooth world fields shared by both plates, so their colours match exactly"""
    if 'f' in _c: return _c['f']
    from shapes import mask; from clay import height_u16,HKM
    x0,y0,x1,y1,k=PLATES['full']; w,h=int((x1-x0)/GK),int((y1-y0)/GK); ar=lambda a:cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)
    G=lambda a,s:cv2.GaussianBlur(a,(0,0),s/GK,borderType=cv2.BORDER_REFLECT)
    land=np.minimum(255,ar(np.asarray(mask('full','land')))+ar(np.asarray(mask('full','lakes'))))/255; elev=ar(height_u16('full')[:].astype(np.float32))*(HKM/65535)
    X,Y=np.meshgrid(x0+(np.arange(w)+.5)*GK,y0+(np.arange(h)+.5)*GK); lo,la=w2ll(X,Y)
    # sea depth from the pale shelves of the shaded relief (heavily smoothed: only a hint, no JPEG blocks)
    s=cv2.resize(cv2.imread(ROOT+'/data/shadedrelief.jpg')[:3600],(5400,1800),interpolation=cv2.INTER_AREA)[...,2].astype(np.float32)
    s=cv2.copyMakeBorder(s,0,0,4,4,cv2.BORDER_WRAP); d=cv2.remap(s,(((lo+180)%360)*15-.5+4).astype(np.float32),((90-la)*15-.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    sw=(land<.02).astype(np.float32); d=np.clip((222-d)/(222-122),0,1)*sw; wd=G(d,300)/(G(sw,300)+1e-4); d=(G(d,16)+.02*wd)/(G(sw,16)+.02)
    pt=[]; wt=[]
    for q in _P.replace('\n','|').split('|'):
        a=q.split(); v=np.zeros(len(BN),np.float32); v[BN.index(a[2])]=1.
        if len(a)>3: v[BN.index(a[2])]=.55; v[BN.index(a[3])]=.45
        pt.append(ll2w(float(a[0]),float(a[1]))); wt.append(v)
    q=4; xs,ys=np.meshgrid(x0+(np.arange(w//q)+.5)*GK*q,y0+(np.arange(h//q)+.5)*GK*q); num=np.zeros((*xs.shape,len(BN)),np.float32); den=np.zeros(xs.shape,np.float32)
    for (px,py),v in zip(pt,wt): r=1/(((xs-px)**2+(ys-py)**2)/1e4+.9)**2.3; num+=(r[...,None]*v).astype(np.float32); den+=r.astype(np.float32)
    bio=(num/den[...,None]).astype(np.float32); bio=cv2.GaussianBlur(bio,(0,0),1.2)
    snow=np.interp(la,[10,20,33,38,44,49,55,60,64,68,74,80],[5.1,4.9,4.1,3.7,3.2,2.62,2.3,1.95,1.75,1.3,.8,.35]).astype(np.float32)
    f=np.stack([G(land,30),G(land,95),d,G(elev,70)/(G(land,70)+.02),snow,la.astype(np.float32)],-1).astype(np.float32); _c['f']=(np.ascontiguousarray(f),np.ascontiguousarray(bio)); return _c['f']

import numba as nb
from clay import _grad
@nb.njit(inline='always',fastmath=True)
def _fbm(x,y,l,lmin,s,g):
    v=0.; a=1.
    while l>=lmin: v+=a*_grad(x/l+s*1.7,y/l-s*2.3,s)[0]; a*=g; l*=.47; s+=1; x,y=.788*x-.616*y,.616*x+.788*y   # turn every octave: no lattice
    return v
@nb.njit(inline='always',fastmath=True)
def _ss(x,a,b):
    t=(x-a)/(b-a); t=0. if t<0 else 1. if t>1 else t; return t*t*(3-2*t)
@nb.njit(inline='always',fastmath=True)
def _bil(f,u,v,n):
    h,w=f.shape[:2]; u=min(max(u,0.),w-1.001); v=min(max(v,0.),h-1.001); i=int(u); j=int(v); a=u-i; b=v-j
    return (f[j,i,n]*(1-a)+f[j,i+1,n]*a)*(1-b)+(f[j+1,i,n]*(1-a)+f[j+1,i+1,n]*a)*b
@nb.njit(parallel=True,fastmath=True)
def _paint(X,Y,k,F,B,z,shd,M,L,near,lin,T,S,DR,SR,wx0,wy0,o1,o2):
    """one strip. X,Y km; z height km; shd shade; M land, L lakes 0..1; near = fine land blur; lin = lake inner blur; T,S palettes [bio,2,3] RGB"""
    hh,ww=z.shape; nbio=T.shape[0]; lm=k*2.4; cz=.13 if k<1 else 0.
    for r in nb.prange(hh):
        y=Y[r]; w=np.empty(nbio); a1=np.empty(3); a2=np.empty(3)
        for c in range(ww):
            x=X[c]; u=(x-wx0)/6.-.5; v=(y-wy0)/6.-.5; m=M[r,c]; lk=L[r,c]
            if m>0:
                e=z[r,c]; la=_bil(F,u,v,5); em=_bil(F,u,v,3)
                dx=_fbm(x,y,420.,40.,3,.55); dy=_fbm(x,y,420.,40.,9,.55); bu=(x+dx*150-wx0)/24.-.5; bv=(y+dy*150-wy0)/24.-.5
                n1=_fbm(x,y,120.,max(lm,3.),15,.62); n2=_fbm(x,y,34.,lm,24,.70); n3=_fbm(x,y,9.,lm,33,.75)
                an=e-em                                   # above / below the surrounding country
                t=0.
                for i in range(nbio): w[i]=_bil(B,bu,bv,i)
                dry=w[4]+w[5]+w[9]+.4*w[2]
                # mountains in dry country carry forest, basins are pale; canyons redder
                up=_ss(an+.22*n1+.12*n2,.12,.62)*_ss(e,1.0,2.0)*_ss(la,24.,33.)*min(1.,dry*1.5)
                for i in range(nbio): w[i]*=1-.78*up
                w[1]+=.78*up
                for i in range(nbio):
                    q=w[i]*(1+.95*_grad(x/88.+i*5.1,y/88.-i*3.7,50+i)[0]+.7*_grad(x/27.-i*2.1,y/27.+i*4.3,70+i)[0]+.45*_grad(x/8.+i,y/8.-i,90+i)[0]); q=max(q,0.); q=q**2.1; w[i]=q; t+=q
                tone=.5+.55*n1+.42*n2+.22*n3; tone=0. if tone<0 else 1. if tone>1 else tone
                for j in range(3):
                    p=0.; s=0.
                    for i in range(nbio): p+=w[i]*(T[i,0,j]*(1-tone)+T[i,1,j]*tone); s+=w[i]*(S[i,0,j]*(1-tone)+S[i,1,j]*tone)
                    a1[j]=p/t; a2[j]=s/t
                # valleys: moister and deeper; bare rock near the snow line; snow on the crests
                sn=_bil(F,u,v,4); ic=w[7]/t; q=e+.30*n2+.22*n3+.20*n1-(sn-.12); jag=.75*(shd[r,c]-1)
                rk=_ss(q,-.75,-.05)*(1-ic)*_ss(e,.35,.9); sw=_ss(q+jag*.35,.02,.42)*_ss(e,.35,.9)
                rk*=.72
                a1[0]+=(150-a1[0])*rk; a1[1]+=(136-a1[1])*rk; a1[2]+=(116-a1[2])*rk; a2[0]+=(176-a2[0])*rk; a2[1]+=(158-a2[1])*rk; a2[2]+=(118-a2[2])*rk
                a1[0]+=(240-a1[0])*sw; a1[1]+=(246-a1[1])*sw; a1[2]+=(252-a1[2])*sw; a2[0]+=(232-a2[0])*sw; a2[1]+=(222-a2[1])*sw; a2[2]+=(196-a2[2])*sw
                g=1+.07*n2+.06*n3+cz*(_fbm(x+.32,y+.32,4.2,lm,60,.8)-_fbm(x-.32,y-.32,4.2,lm,60,.8))
                for j in range(3): o1[r,c,j]=a1[j]*g*m; o2[r,c,j]=a2[j]*(1+.05*n2+.05*n3)*m
            else:
                for j in range(3): o1[r,c,j]=0.; o2[r,c,j]=0.
            if m<1:
                g1=_bil(F,u,v,0); g2=_bil(F,u,v,1); d=_bil(F,u,v,2); n1=_fbm(x,y,260.,20.,120,.55)
                # sea floor: ridges and basins, lit from the NW like the land, very soft
                l=210.; am=1.; gx=0.; gy=0.; hz=0.; xx=.82*x-.57*y; yy=.57*x+.82*y; ca=.82; sa=.57
                sc=150
                while l>max(lm*1.6,5.):
                    p,a,b=_grad(xx/l+.37*sc,yy/l-.21*sc,sc); t=-p/np.sqrt(p*p+.012); hz+=am*(.28-np.sqrt(p*p+.012)); gx+=am*t*(ca*a+sa*b); gy+=am*t*(ca*b-sa*a); am*=.66; l*=.52; sc+=1; xx,yy=.788*xx-.616*yy,.616*xx+.788*yy; ca,sa=.788*ca-.616*sa,.616*ca+.788*sa
                rel=(-(gx+gy))*.5; rel=rel/(1+.55*abs(rel))
                dd=d*(1+.10*n1)+.16*hz*d*(1-d*.55)+.05*n1; dd-=.55*g1+.20*g2*(1-d*.5); dd=0. if dd<0 else 1. if dd>1 else dd
                nr=near[r,c]; gl=.62*_ss(nr,.0,.62)+.50*_ss(g1,.02,.70); gl=min(1.,gl)
                rip=_fbm(x,y*1.6,14.,lm,140,.7)
                if lk>0:
                    # lakes: own depth, pale rim
                    b=1-lin[r,c]; dd=dd*(1-lk)+lk*(.60-.45*b); gl=gl*(1-lk)+lk*.34*_ss(b,.12,.95)
                p=dd*(DR.shape[0]-1.001); i=int(p); f=p-i; f=f*f*(3-2*f)*.5+f*.5; li=1+(.085*rel*(.25+.75*d)+.022*rip)*(1-lk*.8)
                for j in range(3):
                    q=(DR[i,j]*(1-f)+DR[i+1,j]*f)*li; q+=(DR[-1,j]*0+(150.,232.,232.)[j]-q)*gl*.80; o1[r,c,j]+=q*(1-m)
                    q=(SR[i,j]*(1-f)+SR[i+1,j]*f)*(1+(li-1)*.42); q+=((246.,236.,208.)[j]-q)*gl*.88; o2[r,c,j]+=q*(1-m)
# sea ramps shallow -> deep, RGB
SEA=np.array([(64,178,200),(28,140,184),(14,104,162),(10,82,146),(8,66,128),(7,52,108)],np.float64)
SEAS=np.array([(216,202,172),(200,186,158),(186,172,146),(176,160,138),(166,150,131),(157,141,124)],np.float64)

def _strip(name,a,n,step=1,c0=0,c1=None):
    from shapes import mask,rivers; from clay import height_u16,HKM; from sun import light,shade
    x0,y0,_,_,k=PLATES[name]; w,h=plate_size(name); c1=c1 or w; pad=int(26/k); A,Z=max(0,a-pad),min(h,a+n+pad); s=(slice(a,min(h,a+n),step),slice(c0,c1,step)); cut=lambda q:q[a-A:a-A+n:step,c0:c1:step]
    lm=np.asarray(mask(name,'land')[A:Z]); lk=np.asarray(mask(name,'lakes')[A:Z]); al=cv2.max(lm,lk)
    def blur(q,sg):                                       # wide blur at quarter size
        z=cv2.resize(q,(w//4,(Z-A)//4),interpolation=cv2.INTER_AREA).astype(np.float32)/255; return cv2.resize(cv2.GaussianBlur(z,(0,0),sg/k/4),(w,Z-A),interpolation=cv2.INTER_LINEAR)
    near=cut(blur(al,6.5)); lin=cut(blur(lk,5.)); f3=lambda q:np.ascontiguousarray(q)
    F,B=_fields(); M=lm[a-A:a-A+n:step,c0:c1:step].astype(np.float32)/255; L=lk[a-A:a-A+n:step,c0:c1:step].astype(np.float32)/255
    z=height_u16(name)[s].astype(np.float32)*(HKM/65535); sh=shade(name)[s].astype(np.float32)/128; X=x0+(np.arange(c0,c1,step)+.5)*k; Y=y0+(np.arange(a,min(h,a+n),step)+.5)*k
    o1=np.empty((*z.shape,3),np.float32); o2=np.empty_like(o1); pal=lambda d:np.array([d[b] for b in BN],np.float64)
    _paint(X,Y,float(k*step),F,B,z,sh,M,L,f3(near),f3(lin),pal(BIO),pal(SEP),SEA,SEAS,float(PLATES['full'][0]),float(PLATES['full'][1]),o1,o2)
    li=light(name)[s].astype(np.float32)[...,::-1]/128; gl=sh[...,None]; o1*=1+(li-1)*1.06; o2*=1+(gl-1)*np.array([1.0,1.06,1.16],np.float32)*1.12; del li
    rv=(rivers(name)[s].astype(np.float32)/255)[...,None]; o1+=(np.array([46,122,158],np.float32)-o1)*rv*.42; o2+=(np.array([118,100,70],np.float32)-o2)*rv*.38
    cf=(1-np.abs(2*np.minimum(1,M+L)-1))[...,None]*(1-L[...,None])                 # surf: hairline on the shore
    o1+=(np.array([226,248,244],np.float32)-o1)*cf*.45; o2+=(np.array([92,74,48],np.float32)-o2)*cf*.45
    wd=dict(full=(4,2),east=(5,3))[name]; big=np.zeros((Z-A,w),np.uint8)
    from shapes import poly
    cv2.fillPoly(big,[np.round(((q-(x0,y0))/k-.5-(0,A))*16).astype(np.int32) for q in poly('lakes',.7,5000.)],255,cv2.LINE_AA,4); dim=1-np.minimum(big,lk).astype(np.float32)/255   # no lines on the Great Lakes
    def ras(kind,t):
        from shapes import border_lines
        q=np.zeros((Z-A,w),np.uint8); P=[(l-(x0,y0))/k-.5-(0,A) for l in border_lines(kind)]
        cv2.polylines(q,[np.round(p*16).astype(np.int32) for p in P if p[:,1].max()>-20 and p[:,1].min()<Z-A+20],False,255,t,cv2.LINE_AA,4); return q.astype(np.float32)/255*dim
    o1+=(np.array([245,250,240],np.float32)-o1)*cut(ras('states',wd[1]))[...,None]*.24
    for kind,o,col,dark in(('today',o1,(255,255,255),(10,30,30)),('old',o2,(255,250,232),(70,46,20))):
        hv=ras(kind,wd[0])
        for sg,am,cl in((dict(full=4.,east=6.)[name],.30,dark),(dict(full=2.2,east=3.2)[name],.42,col)):
            g=cut(np.minimum(1,cv2.GaussianBlur(hv,(0,0),sg)*2.2))[...,None]; o+=(np.array(cl,np.float32)-o)*g*am
        o+=(np.array(col,np.float32)-o)*cut(hv)[...,None]*.96
    R=np.random.default_rng(a+7).random((*z.shape,1),np.float32)-.5                   # dither: smooth gradients never band
    return [np.clip(o[...,::-1]+R*1.6+.5,0,255).astype(np.uint8) for o in(o1,o2)]
def _build(name):
    w,h=plate_size(name); B=384; m=[np.lib.format.open_memmap(f'{C}/col_{name}_{s}.tmp.npy','w+',np.uint8,(h,w,3)) for s in STYLES]
    for a in range(0,h,B):
        for q,v in zip(m,_strip(name,a,B)): q[a:a+B]=v
    for s,q in zip(STYLES,m): q.flush(); os.replace(f'{C}/col_{name}_{s}.tmp.npy',f'{C}/col_{name}_{s}.npy')
    del m; _c.pop('f',None); print('colour',name,flush=True)

# ================================================================ warps
def _zone(cam):
    """screen quad of the 'east' plate and how much of it to use at this zoom"""
    return 0. if cam.w>3400 else min(1.,(3400-cam.w)/700.)
def _cover(cam,n,h=0.):
    """does the plate fill the whole frame?"""
    Q=np.linalg.inv(_H(cam,n,h)); w,hh=plate_size(n)
    for x,y in((0,0),(W,0),(0,H),(W,H)):
        p=Q@[x,y,1.]; 
        if p[2]*Q[2,2]<=0 and cam.fw[2]>-1e-6: return False
        u,v=p[0]/p[2],p[1]/p[2]
        if not(2<u<w-3 and 2<v<hh-3): return False
    return True
def _H(cam,n,h=0.):
    x0,y0,_,_,k=PLATES[n]; P=cam.P; return np.stack([P[:,0],P[:,1],P[:,3]+h*P[:,2]],1)@np.array([[k,0,x0+k/2],[0,k,y0+k/2],[0,0,1.]])
def ground(cam,style='today'):
    z=_zone(cam)
    if z>=1 and _cover(cam,'east'): return warp(cam,'east',plate('east',style),('col','east',style))
    f=warp(cam,'full',plate('full',style),('col','full',style))
    if z<=0: return f
    e=warp(cam,'east',plate('east',style),('col','east',style)); a=_feather(cam,z); return cv2.add(cv2.multiply(f,255-a,scale=1/255.),cv2.multiply(e,a,scale=1/255.))
def _feather(cam,z):
    w,h=plate_size('east'); q=np.zeros((h//40+1,w//40+1),np.uint8); q[4:-5,4:-5]=255; q=cv2.GaussianBlur(q,(0,0),1.6)
    a=cv2.warpPerspective(q,_H(cam,'east')@np.diag([40.,40.,1.]),(W,H),flags=cv2.INTER_LINEAR); return cv2.merge([cv2.convertScaleAbs(a,alpha=z)]*3)

_mp={}
def _pack(name,pl):
    """3-channel raster cropped to the country: mask (lakes open) / mask with small lakes closed / sun shade, + its mips"""
    if (name,pl) not in _mp:
        f=f'{C}/colpk3_{pl}_{name}.npy'; g=f[:-4]+'_o.npy'
        if not os.path.exists(g):
            from shapes import mask; from sun import shade
            m=np.asarray(mask(pl,name)); ys=np.flatnonzero(m.max(1)); xs=np.flatnonzero(m.max(0)); k=PLATES[pl][4]; p=32; h,w=m.shape
            y0,y1,x0,x1=max(0,ys[0]-p),min(h,ys[-1]+p),max(0,xs[0]-p),min(w,xs[-1]+p); m=np.ascontiguousarray(m[y0:y1,x0:x1]); r=2 if k>1 else 3; fill=cv2.morphologyEx(m,cv2.MORPH_CLOSE,_ell(r))      # the outline skips hair-thin fjords, then closes small lakes
            n,lb,st,_=cv2.connectedComponentsWithStats((fill<128).astype(np.uint8),connectivity=4); W1,H1=m.shape[1],m.shape[0]
            small=np.array([i>0 and s[4]*k*k<32000 and s[0]>0 and s[1]>0 and s[0]+s[2]<W1 and s[1]+s[3]<H1 for i,s in enumerate(st)]); small[0]=True; z=(~small[lb]).astype(np.uint8); del lb
            fill[cv2.dilate(z,np.ones((5,5),np.uint8))==0]=255; del z
            sh=np.asarray(shade(pl)[y0:y1,x0:x1]).astype(np.float32); al=cv2.cvtColor(np.ascontiguousarray(plate(pl,'today')[y0:y1,x0:x1]),cv2.COLOR_BGR2GRAY).astype(np.float32)
            sm=lambda q,sg:cv2.resize(cv2.GaussianBlur(cv2.resize(q,None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA),(0,0),sg/k/8),(W1,H1),interpolation=cv2.INTER_LINEAR)
            d=sh/128-1; loc=np.sqrt(sm(d*d,18.)); sh=128*(1+d*(1+1.6*np.exp(-loc/.07)))      # calm plains get more relief than the mountains
            al=cv2.GaussianBlur(np.where(m>200,al/np.maximum(sh,40)*128,105),(0,0),1.2/k); al=np.clip((al-105)/255,-.3,.3); al-=sm(al,500.)*.5
            sh*=(1+.42*al)*(.95+.12*sm(fill.astype(np.float32)/255,45.)**2)                   # land cover still whispers through; borders a touch deeper
            np.save(f+'.tmp.npy',np.dstack([m,fill,np.clip(sh+.5,0,255).astype(np.uint8)])); os.replace(f+'.tmp.npy',f); np.save(g,np.array([x0,y0])); del sh,al,d,loc
        a=np.load(f,mmap_mode='r'); L=[a]
        for _ in range(4): L.append(cv2.resize(L[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
        _mp[name,pl]=(L,np.load(g))
    return _mp[name,pl]
def _warp_pack(cam,name,h=0.):
    pl='east' if cam.w<2900 and _cover(cam,'east',h) else 'full'; L,o=_pack(name,pl); k=PLATES[pl][4]; lv=int(np.clip(np.floor(np.log2(max(1,cam.w/W/k*1.15))),0,4)); m=L[lv]
    S=np.array([[L[0].shape[1]/m.shape[1],0,o[0]],[0,L[0].shape[0]/m.shape[0],o[1]],[0,0,1.]])
    return cv2.split(cv2.warpPerspective(m,_H(cam,pl,h)@S,(W,H),flags=cv2.INTER_LINEAR,borderValue=(0,0,128)))
def _ungrade(bgr):
    """colour that comes out of grade() as the wanted country colour"""
    lut,M,_=_gr('today'); t=np.array([np.argmin(np.abs(lut[0,:,c].astype(int)-bgr[c])) for c in range(3)],float); return np.clip(np.linalg.solve(M,t),3,250)
_rp={}
def _ramp(bgr,relief,deep=1.):
    """shade 0..255 (128 = flat) -> colour. Shadows get richer (yellow goes amber, red goes wine), light goes to a warm pale tone, below clipping"""
    b=tuple(int(v) for v in bgr[:3]); b=_ALIAS.get(b,b); q=(b,round(relief,3),deep)
    if q not in _rp:
        c=(_ungrade(b)/255)[None]; l=1+relief*(np.arange(256)[:,None]/128.-1)*1.45
        dn=np.clip(l,.12,1); o=c**(1+(1-dn)*.55*deep)*dn**.92; up=np.clip((l-1)*.80,0,.45); o=o+(np.array([[.55,.88,.965]])-o)*up; _rp[q]=np.ascontiguousarray(np.clip(o*255+.5,0,248).astype(np.uint8))
    return _rp[q]
@nb.njit(parallel=True,fastmath=True,cache=True)
def _mix(fr,m,s,L,G,lut,a,rim,rc):
    H_,W_=m.shape; ri=np.int32(rim*256); A=np.int32(a); I=np.int32; c0,c1,c2=I(rc[0]),I(rc[1]),I(rc[2])
    for y in nb.prange(H_):
        F=fr[y]; mm=m[y]; ss=s[y]; LL=L[y]; GG=G[y]
        for x in range(W_):
            if mm[x]==0 and LL[x]==0 and GG[x]==0: continue
            e=(I(mm[x])*A*I(257)+I(32768))>>I(16); l=max((I(LL[x])*ri)>>I(8),I(GG[x])); l+=l>>I(7); q=ss[x]; e1=I(256)-e; l1=I(256)-l
            F[x,0]=((((I(F[x,0])*e1+I(lut[q,0])*e)>>I(4))*l1+((c0*l)<<I(4))+I(2048))>>I(12))
            F[x,1]=((((I(F[x,1])*e1+I(lut[q,1])*e)>>I(4))*l1+((c1*l)<<I(4))+I(2048))>>I(12))
            F[x,2]=((((I(F[x,2])*e1+I(lut[q,2])*e)>>I(4))*l1+((c2*l)<<I(4))+I(2048))>>I(12))
_ell=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*n+1,2*n+1))
def tint(frame,cam,name,bgr,a=1.0,relief=0.55,rim=1.0,rim_bgr=(255,255,255)):
    """a: opacity of the colour, rim: strength of the white outline (independent of a, so it can glow alone with a=0)"""
    if a<=0 and rim<=0: return frame
    m,f,s=_warp_pack(cam,name); L=G=np.zeros_like(m)
    if rim>0:
        g=cv2.resize(f,(W//4,H//4),interpolation=cv2.INTER_AREA); e=cv2.morphologyEx(g,cv2.MORPH_GRADIENT,_ell(1)); e=cv2.addWeighted(cv2.GaussianBlur(e,(0,0),1.4),.22*rim,cv2.GaussianBlur(e,(0,0),5.),.24*rim,0)
        G=cv2.resize(e,(W,H),interpolation=cv2.INTER_LINEAR); L=cv2.subtract(f,cv2.erode(f,np.ones((3,3),np.uint8),iterations=2 if cam.w<5500 else 1,borderValue=255))
    _mix(frame,m,s,L,G,_ramp(bgr,relief),int(256*max(0.,min(1.,a))),float(min(1.,rim)),np.array(rim_bgr,np.int64)); return frame
def slab_top(cam,name,h_km,bgr,relief=.7):
    """country colour with relief on the raised plane, lakes as darker glass of the same hue"""
    m,f,s=_warp_pack(cam,name,h_km); r=_ramp(bgr,relief); T=cv2.LUT(cv2.merge([s,s,s]),r[None]); z=np.zeros_like(m); lk=cv2.subtract(f,m)
    _mix(T,lk,s,z,z,np.repeat(_ramp(bgr,1.)[70:71],256,0),110,0.,np.zeros(3,np.int64)); return T

# ================================================================ grade
def _curve(c,lift=0.,gain=1.):
    x=np.linspace(0,1,256); s=x+(x*x*(3-2*x)-x)*c; return np.clip((lift+s*(gain-lift))*255+.5,0,255)
_GR={}
def _gr(style):
    if style not in _GR:
        t=style=='today'; c,sat=(.30,1.06) if t else (.28,1.04); lf=((.020,1.0),(.012,1.0),(.008,1.0)) if t else ((.034,.95),(.024,.985),(.022,1.0))
        lut=np.ascontiguousarray(np.stack([_curve(c,a,b) for a,b in lf],-1).astype(np.uint8)[None]); w=np.array([[.114,.587,.299]]); _GR[style]=(lut,np.eye(3)*sat+np.repeat(w,3,0)*(1-sat),.55 if t else .40)
    return _GR[style]
def grade(frame,style='today'):
    """contrast, colour and a gentle bloom of the pale parts only (country colours stay true); in place, also returned"""
    lut,M,b=_gr(style); s=cv2.resize(frame,(W//4,H//4),interpolation=cv2.INTER_AREA); mn=cv2.min(cv2.min(s[...,0],s[...,1]),s[...,2]); mn=cv2.convertScaleAbs(cv2.subtract(mn,110),alpha=1.75)
    s=cv2.multiply(s,cv2.merge([mn]*3),scale=1/255.); s=cv2.addWeighted(cv2.GaussianBlur(s,(0,0),2.5),.5,cv2.GaussianBlur(s,(0,0),13.),.6,0)
    k=1.06 if style=='today' else 1.04; g=cv2.cvtColor(cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR); cv2.addWeighted(frame,k,g,1-k,0,g); cv2.LUT(g,lut,g)
    B=cv2.resize(cv2.convertScaleAbs(s,alpha=b),(W,H),interpolation=cv2.INTER_LINEAR); cv2.add(g,cv2.multiply(cv2.bitwise_not(g),B,scale=1/255.),frame); return frame
if __name__=='__main__':
    for p in PLATES:
        if '--force' in sys.argv or not os.path.exists(f'{C}/col_{p}_sepia.npy'): _build(p)
