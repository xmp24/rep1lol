"""Offline baker for AIR assets (volumetric cloud/puff sprites, looping flames, frost + wipe textures). Run once: python3 src/air_bake.py [cloud|puff|fire|tex]"""
import numpy as np, cv2, os, sys
A='/home/claude/uscan/assets/'
def noise3(rng,shape,cell):
    """isotropic smooth noise, unit variance"""
    from scipy.ndimage import gaussian_filter
    st=max(1.,cell/3.2); n=[int(np.ceil(q/st))+4 for q in shape]; out=gaussian_filter(rng.standard_normal(n).astype(np.float32),1.35); out/=out.std()
    if st>1:
        for ax in range(3):
            x=np.arange(shape[ax],dtype=np.float32)/st+1; i=x.astype(int); f=(x-i).reshape([-1 if k==ax else 1 for k in range(3)])
            out=np.take(out,i,ax)*(1-f)+np.take(out,i+1,ax)*f
    return out[:shape[0],:shape[1],:shape[2]]
def grow(rng,balls,base=None):
    """cauliflower: children balls budding on the surface of their parents"""
    out=list(balls); lvl=list(balls)
    for n,q in ((11,.46),(6,.48)):
        nx=[]
        for x,y,z,r in lvl:
            for _ in range(n):
                v=rng.standard_normal(3); v[1]=-abs(v[1])*.9+.25*rng.standard_normal(); v[2]=abs(v[2])*.9; v/=np.linalg.norm(v)+1e-6; c=r*q*rng.uniform(.65,1.15)
                nx.append((x+v[0]*r*.86,y+v[1]*r*.86,z+v[2]*r*.86,c))
        out+=nx; lvl=nx
    return out
def volume(seed,balls,shape,amp,soft=5.,k=.085,base=None,crisp=1.):
    """balls [(x,y,z,r)] px; axes (y,x,z), z toward viewer. -> straight BGRA uint8"""
    rng=np.random.default_rng(seed); H,W,D=shape
    Y,X,Z=np.ogrid[:H,:W,:D]; Y=Y.astype(np.float32);X=X.astype(np.float32);Z=Z.astype(np.float32)
    s=np.full(shape,40.,np.float32)
    for x,y,z,r in balls:
        q=r+40; sl=tuple(slice(max(0,int(c-q)),max(0,int(c+q)+1)) for c in (y,x,z)); yy,xx,zz=Y[sl[0]],X[:,sl[1]],Z[:,:,sl[2]]
        if min(yy.size,xx.size,zz.size)==0: continue
        np.minimum(s[sl],np.sqrt((xx-x)**2+(yy-y)**2+(zz-z)**2)-r,out=s[sl])
    for c,a in ((34,.55),(15,.38),(7,.24),(3.2,.13)): s-=amp*a*(1.7*np.abs(noise3(rng,shape,c))-.9)   # round bulges, creases inward
    if base is not None: s=np.maximum(s,(Y-base)*.4+3*noise3(rng,shape,34)) # flattened underside
    dens=np.clip(-s/soft,0,1)*crisp; del s
    # light from upper left and toward viewer: march down in y with a shear
    tau=np.zeros((W,D),np.float32); M=np.float32([[1,0,-.55],[0,1,.62]])   # z shift -, x shift +
    lit=np.zeros(shape,np.float32)
    for y in range(H):
        tau=cv2.warpAffine(tau,M,(D,W)); lit[y]=tau; tau=tau*.997+dens[y]*1.3
    sun=np.exp(-lit*k*1.25)+.42*np.exp(-lit*k*.22)
    # ambient occlusion from the front/top
    T=np.ones((H,W),np.float32); S=np.zeros((H,W),np.float32); Am=np.zeros((H,W),np.float32)
    for z in range(D-1,-1,-1):
        al=1-np.exp(-dens[:,:,z]*k*2.4); S+=T*al*sun[:,:,z]; Am+=T*al*np.exp(-lit[:,:,z]*k*.12); T*=1-al
    al=1-T; q=np.maximum(al,1e-3); return al,S/q,Am/q
def colour(al,S,Am,sunc,skyc,lowc,gain=1.):
    s=np.clip(S*.80*gain,0,1)[...,None]; m=np.clip(Am,0,1)[...,None]
    shade=np.array(lowc,np.float32)*(1-m)+np.array(skyc,np.float32)*m
    c=shade*(1-s)+np.array(sunc,np.float32)*s
    return np.dstack([np.clip(c,0,255),np.clip(al*1.04-.02,0,1)*255]).astype(np.uint8)
CL=[ # hand-composed cumulus silhouettes: x,y,z,r in a 480x300x200 box
 [(110,190,95,42),(165,150,95,56),(235,120,95,70),(310,150,100,58),(370,190,95,42),(240,185,125,62),(170,195,130,44),(310,195,130,46)],
 [(90,200,95,34),(140,175,95,48),(205,165,100,54),(275,125,95,66),(340,140,95,56),(395,190,100,38),(250,195,130,52),(330,195,130,46)],
 [(130,185,95,50),(200,150,95,62),(265,160,120,56),(330,185,95,46),(390,205,95,26),(210,200,130,46)],
 [(75,205,95,26),(125,185,95,42),(180,150,95,52),(225,105,95,54),(285,145,95,58),(350,170,100,50),(405,200,95,30),(230,190,130,56),(300,195,130,48)],
 [(170,190,95,44),(235,165,95,60),(300,185,100,46),(240,200,125,46)],
 [(80,195,95,36),(140,170,95,46),(200,185,120,44),(265,170,95,52),(325,150,95,54),(385,185,95,42),(330,200,125,40)],
 [(150,170,95,56),(215,125,95,56),(270,165,110,64),(335,150,95,50),(370,195,95,36),(190,200,125,46)]]
def clouds():
    for i,b in enumerate(CL):
        r=volume(10+i,grow(np.random.default_rng(40+i),[(x,y+12,z-20,q*.86) for x,y,z,q in b]),(300,480,200),9.,soft=6,k=.075,base=238)
        cv2.imwrite(A+f'cloud_{i}.png',colour(*r,(250,254,255),(238,208,178),(178,132,96)))
def puffs():
    for i in range(8):
        rng=np.random.default_rng(70+i); b=[(128,128,90,46)]
        for _ in range(8):
            a,q=rng.uniform(0,6.28),rng.uniform(24,46); b.append((128+q*np.cos(a),128+q*.9*np.sin(a),90+rng.uniform(-18,26),rng.uniform(22,38)))
        al,S,Am=volume(200+i,grow(rng,b)[:120],(256,256,180),12.,soft=13,k=.045)
        np.savez_compressed(A+f'puff_{i}.npz',al=(al*255).astype(np.uint8),S=(np.clip(S,0,1.6)/1.6*255).astype(np.uint8),Am=(np.clip(Am,0,1)*255).astype(np.uint8))
# ---------- fire
def pnoise(rng,w,h,nx,ny):
    """value noise tile, periodic in both axes"""
    g=rng.random((ny,nx)).astype(np.float32); g=np.pad(g,((2,2),(2,2)),mode='wrap')
    u=cv2.resize(g,(int(w/nx*(nx+4)),int(h/ny*(ny+4))),interpolation=cv2.INTER_CUBIC); ox,oy=int(2*w/nx),int(2*h/ny); return u[oy:oy+h,ox:ox+w]
def fire(N=24,S=768):
    rng=np.random.default_rng(5); y,x=np.mgrid[0:S,0:S].astype(np.float32); u=(x/S-.5)*2; v=1-y/S   # v 0 base .. 1 top
    big=pnoise(rng,S,S,4,3); mid=pnoise(rng,S,S,7,5); fin=pnoise(rng,S,S,15,9); sway=pnoise(rng,S,S,2,2)
    def smp(n,dx,dy): return cv2.remap(n,(x+dx)%S,(y+dy)%S,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    # tongues: x centre, height, half width, phase, cycles per loop
    TG=[(-.50,.40,.17,.10,1),(-.30,.62,.20,.55,1),(-.06,.90,.25,.0,1),(.20,.70,.21,.35,1),(.42,.50,.18,.75,1),(.58,.30,.13,.2,1),(-.66,.24,.12,.8,1),(.06,.66,.20,.6,1)]
    ram=np.array([[0,(10,10,70),0],[.10,(8,22,150),.55],[.22,(8,48,222),.95],[.42,(10,105,252),1],[.62,(30,175,255),1],[.80,(95,228,255),1],[1.0,(215,252,255),1]],dtype=object)
    for f in range(N):
        p=f/N
        w1=(smp(sway,0,S*p)-.5)*.34*v**.8+(smp(big,60,S*p)-.5)*.30*v+(smp(mid,0,S*p*2)-.5)*.20*(v+.22)+(smp(fin,0,S*p*2)-.5)*.05
        uu=u+w1; heat=np.zeros((S,S),np.float32)
        for cx,h,w,ph,c in TG:
            q=(p*c+ph)*2*np.pi; hh=h*(1+.17*np.sin(q)+.05*np.sin(2*q+1)); cc=cx*(1-.35*v)+.035*np.sin(q+2)*v
            r=np.clip(v/hh,0,1); prof=w*(1-r)**.72*(.62+1.5*r*(1-r)+.38*np.minimum(1,r*4))   # belly then sharp tip
            d=(prof-np.abs(uu-cc))/w; heat=np.maximum(heat,0)+0; heat=np.log1p(np.exp(np.clip(np.stack([heat*9,d*9*(1-.35*r)]),-40,40)).sum(0)-1)/9 if False else np.maximum(heat,d*(1.15-.55*r))
        # carve rising holes and detach tips
        n=smp(big,0,S*p)*.45+smp(mid,200,S*p*2)*.35+smp(fin,90,S*p*2)*.2
        heat=heat*1.15-(n-.40)*(.35+1.25*v)
        env=np.clip((1.02-np.abs(uu)/(.80-.52*v)-np.clip(v-.8,0,1)*1.2)*1.7,-1,1); heat=np.minimum(heat,env); heat=np.where(heat>0,heat,0); heat=cv2.GaussianBlur(heat,(0,0),2.2)
        base=np.clip(v/.05,0,1); heat*=base*.5+.5
        k=np.clip(heat*(1.02-.10*v)-.16*(n-.45)*(v<2),0,1)*(heat>0)*(.30+.70*np.clip((v-.015)/.13,0,1)**.7); pos=ram[:,0].astype(float); c=np.dstack([np.interp(k,pos,[q[1][j] for q in ram]) for j in range(3)]); al=np.interp(k,pos,ram[:,2].astype(float))
        al*=np.clip((v-.01-.05*np.abs(u)**2)/.05,0,1)*np.clip((1-np.abs(u))/.08,0,1)
        o=np.dstack([c*al[...,None],al*255]).astype(np.float32); o=cv2.resize(o,(512,512),interpolation=cv2.INTER_AREA)
        # sparks riding the draught (loop exactly)
        for i in range(9):
            h=np.random.default_rng(900+i); pp=(p+h.random())%1; X=256+(h.uniform(-.5,.5)*(1-.3*pp)+.06*np.sin(6.28*(pp*2+h.random())))*380; Y=330-pp*320; r=h.uniform(1.6,3.2)*(1-pp*.6); a=np.sin(np.pi*pp)
            l=np.zeros((512,512),np.float32); cv2.ellipse(l,(int(X*16),int(Y*16)),(int(r*16),int(r*26)),0,0,360,1.,-1,cv2.LINE_AA,4); l=cv2.GaussianBlur(l,(0,0),.8)*a
            o=o*(1-l[...,None])+np.dstack([l*70,l*190,l*255,l*255])
        a=o[...,3:]; o[...,:3]=o[...,:3]/np.maximum(a,1)*255; cv2.imwrite(A+f'fire_{f:02d}.png',np.clip(o,0,255).astype(np.uint8))
# ---------- frost crystals and paint wipe
def tex():
    rng=np.random.default_rng(3); S=2048; root=np.full((S,S),255,np.uint8); tm=np.zeros((S,S),np.float32)
    def branch(x,y,a,L,t,dep):
        n=max(2,int(L/19)); 
        for i in range(n):
            x2,y2=x+np.cos(a)*L/n,y+np.sin(a)*L/n; t2=t+L/n
            for ox in (-S,0,S):
                for oy in (-S,0,S):
                    if -20<x+ox<S+20 and -20<y+oy<S+20:
                        p,q=(int(x+ox),int(y+oy)),(int(x2+ox),int(y2+oy)); cv2.line(root,p,q,0,1); cv2.line(tm,p,q,float(t2),2)
            x,y,t=x2,y2,t2; a+=rng.normal(0,.045)
            if dep<2:
                l=L*(1-(i+1)/n)*.55+6
                if l>13: branch(x,y,a+1.05,l*rng.uniform(.7,1),t,dep+1); branch(x,y,a-1.05,l*rng.uniform(.7,1),t,dep+1)
    for q in range(81):
        x,y,a0=(q%9+rng.uniform(.1,.9))*S/9,(q//9+rng.uniform(.1,.9))*S/9,rng.uniform(0,6.28); L=rng.uniform(95,215)
        for k in range(6): branch(x,y,a0+k*np.pi/3,L*rng.uniform(.6,1),0,0)
    pr=np.pad(root,64,mode='wrap'); d,lab=cv2.distanceTransformWithLabels(pr,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
    pt=np.pad(tm,64,mode='wrap'); zero=pr==0; lut=np.zeros(lab.max()+1,np.float32); lut[lab[zero]]=pt[zero]
    o=(lut[lab]+d*3.2)[64:-64,64:-64]; o=o/np.percentile(o,99.5); d=d[64:-64,64:-64]
    np.savez_compressed(A+'frost.npz',order=np.clip(o*255,0,255).astype(np.uint8),vein=np.clip(255*np.exp(-(d/2.6)**1.3),0,255).astype(np.uint8))
    # wipe: long dry-brush streaks along x + blotches
    h,w=1080,1920; r=lambda nx,ny:pnoise(rng,w,h,nx,ny)
    st=.5*r(3,40)+.28*r(6,120)+.22*r(14,270); g=lambda q:(lambda n:n/n.std()*.2+.5)(cv2.resize(cv2.GaussianBlur(rng.standard_normal((270,480)).astype(np.float32),(0,0),q/4),(w,h),interpolation=cv2.INTER_CUBIC)); bl=.6*g(150)+.3*g(60)+.1*g(22)
    o=(st-.5)*.20+(bl-.5)*1.0; cv2.imwrite(A+'wipe_noise.png',np.clip((o+.5)*255,0,255).astype(np.uint8))
if __name__=='__main__':
    import time
    for n,f in dict(cloud=clouds,puff=puffs,fire=fire,tex=tex).items():
        if len(sys.argv)<2 or n in sys.argv[1:]: q=time.time(); f(); print(n,round(time.time()-q,1),'s',flush=True)
