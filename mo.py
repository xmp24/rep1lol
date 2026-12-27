# base común: cámara, mapa, ojos y bocadillos
import math,sys,subprocess,functools,cv2,numpy as np
from mapa import *; from ui import *
FPS=60; CX,CY=960,570; Q=16
BL,AM,VE,RO,TI=(255,255,255),(255,214,51),(92,226,128),(255,86,86),(24,28,50)
cl=lambda x:max(0.,min(1.,x)); eo=lambda x:1-(1-cl(x))**3
def ss_(x): x=cl(x); return x*x*x*(x*(6*x-15)+10)
def bk(x): x=cl(x); return 1+2.2*(x-1)**3+1.2*(x-1)**2 if x>0 else 0
NM=lambda c:N.get(c,c)
KC=[k for k in C if due(k)]; NEU=[k for k in C if not due(k)]
def camara(S,total):
    n=int(total*FPS)+2; o=np.zeros((n,3)); cur=np.array([S[0][1],S[0][2],math.log(S[0][3])]); j=0; ini=cur.copy(); tk=0.
    for f in range(n):
        t=f/FPS
        while j<len(S) and S[j][0]<=t: ini=cur.copy(); tk=S[j][0]; j+=1
        s=S[max(0,j-1)]; z=math.log(s[3]); d=max(.02,s[4])*1.15; u=ss_((t-tk)/d); fin=np.array([s[1],s[2],z]); dist=math.hypot(fin[0]-ini[0],fin[1]-ini[1])*math.exp(min(ini[2],z)); arco=-min(.55,dist/2600)*math.sin(math.pi*u)
        k=u if abs(z-ini[2])<.05 else (math.exp(-ini[2])-math.exp(-(ini[2]+(z-ini[2])*u)))/(math.exp(-ini[2])-math.exp(-z)); k=.5*k+.5*u if abs(z-ini[2])<1.2 else k
        cur=np.array([ini[0]+(fin[0]-ini[0])*k,ini[1]+(fin[1]-ini[1])*k,ini[2]+(z-ini[2])*u+arco+.010*min(6,max(0,t-tk-d))]); o[f]=cur
    w=np.hanning(13); w/=w.sum(); p=np.pad(o,((6,6),(0,0)),mode='edge'); return np.stack([np.convolve(p[:,i],w,'valid') for i in range(3)],1)
def encaja(b,pad=1.35,zm=13,zi=.98,w=1500,h=720):
    x0,y0,x1,y1=b; z=max(zi,min(w/(max(x1-x0,1e-4)*pad),h/(max(y1-y0,1e-4)*pad),zm)); x,y=(x0+x1)/2,(y0+y1)/2
    if z<1.6: m=(z-.98)/.62; x=x*cl(m)+(0)*(1-cl(m)); y=y*cl(m)+(-95)*(1-cl(m))
    return float(x),float(y),float(z)
FL={}
def flag(c,w):
    lv=64 if w<80 else 160 if w<200 else 420 if w<620 else 1100
    if (c,lv) not in FL:
        im=cv2.imread(f'assets/flags/{c.lower()}.png'); h=max(8,int(lv*.667)); FL[c,lv]=cv2.resize(im,(lv,h),interpolation=cv2.INTER_AREA if im.shape[1]>lv else cv2.INTER_CUBIC)
    return FL[c,lv]
_g=np.linspace(0,1,H)[:,None]; _x=np.linspace(-1,1,W)[None]; _v=1-.30*(_x**2)-.22*((_g-.5)*2)**2; OC=np.clip(np.stack([_v*206,_v*(132+18*_g),_v*(34+10*_g)],-1),0,255).astype(np.uint8)
def oceano(cx,cy,z,t=0):
    F=OC.copy(); paso=15 if z<3 else 5 if z<8 else 2.5 if z<20 else .5 if z<120 else .1 if z<700 else .01
    if (W/z)/360*360/paso<400:
        a=((0-CX)/z+cx)/W*360+L0; b=((W-CX)/z+cx)/W*360+L0
        for lo in np.arange(math.floor(a/paso)*paso,b+paso,paso):
            x=(((lo-L0)/360*W)-cx)*z+CX; 
            if 0<=x<W: cv2.line(F,(int(x),0),(int(x),H),(222,156,66),1)
        if z<20:
            for la in np.arange(-60,85,paso):
                y=(pr([0,la])[1]-cy)*z+CY
                if 0<=y<H: cv2.line(F,(0,int(y)),(W,int(y)),(222,156,66),1)
    return F
def pinta(F,o,polys,fbx,clip=None,frente=0):
    x0=max(0,int(min(p[0][:,0].min() for p in polys))-2); y0=max(0,int(min(p[0][:,1].min() for p in polys))-2); x1=min(W,int(max(p[0][:,0].max() for p in polys))+3); y1=min(H,int(max(p[0][:,1].max() for p in polys))+3)
    if clip is not None: x,y,r=clip; x0=max(x0,int(x-r)-16); y0=max(y0,int(y-r)-16); x1=min(x1,int(x+r)+17); y1=min(y1,int(y+r)+17)
    if x1<=x0 or y1<=y0: return
    m=np.zeros((y1-y0,x1-x0),np.uint8); lim=lambda r:np.clip(np.round((r-[x0,y0])*Q),-6e7,6e7).astype(np.int32); ps=[lim(r) for p in polys for r in p]
    if len(ps)<60: cv2.fillPoly(m,ps,255,cv2.LINE_AA,4)
    else:
        for p in polys:
            q=np.zeros_like(m) if len(p)>1 else m; cv2.fillPoly(q,[lim(r) for r in p],255,cv2.LINE_AA,4)
            if q is not m: m=cv2.max(m,q)
    f2=None
    if clip is not None:
        c=np.zeros_like(m); R=int(max(.1,min(r,30000))*Q); ce=(int((x-x0)*Q),int((y-y0)*Q)); cv2.circle(c,ce,R,255,-1,cv2.LINE_AA,4)
        if frente>0 and r<9000:
            f3=np.zeros_like(m); cv2.circle(f3,ce,R+int(2*Q),255,int(11+5*frente),cv2.LINE_AA,4); f3=cv2.bitwise_and(f3,m); a3=cv2.merge([f3]*3); d=F[y0:y1,x0:x1]; f2=np.zeros_like(m); cv2.circle(f2,ce,R,255,int(5+5*frente),cv2.LINE_AA,4); f2=cv2.bitwise_and(f2,m)
        m=cv2.bitwise_and(m,c)
    bw,bh=fbx[2]-fbx[0],fbx[3]-fbx[1]; f=flag(o,bw); fh,fw=f.shape[:2]; k=max(bw/fw,bh/fh); mx,my=(fbx[0]+fbx[2])/2,(fbx[1]+fbx[3])/2
    M=np.float32([[1/k,0,fw/2+(x0-mx)/k],[0,1/k,fh/2+(y0-my)/k]]); g=cv2.warpAffine(f,M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REFLECT_101)
    d=F[y0:y1,x0:x1]; a=cv2.merge([m]*3); d[:]=cv2.add(cv2.multiply(d,255-a,scale=1/255),cv2.multiply(g,a,scale=1/255))
    if f2 is not None: d[:]=cv2.add(cv2.multiply(d,255-a3,scale=1/255),cv2.multiply(np.full_like(d,(70,34,20)),a3,scale=1/255)); a=cv2.merge([f2]*3); d[:]=cv2.add(cv2.multiply(d,255-a,scale=1/255),a)
def mapa_(F,cx,cy,z,relleno,realza=(),apaga=None,mundo=None):
    """relleno(k,due)->[(dueño,None|(x,y,r mundo),frente)], realza: países con borde blanco grueso; apaga(d)->0..1 aclarado"""
    lv=0 if z<1.9 else 1 if z<5 else 2 if z<14 else 3; vis=[]; tf=lambda r:(r-[cx,cy])*z+[CX,CY]
    for k in KC+NEU:
        q=C[k]; fb=q['fb0'] if 'fb0' in q else q['fb']
        if (fb[2]-cx)*z+CX<-5 or (fb[0]-cx)*z+CX>W+5 or (fb[3]-cy)*z+CY<-5 or (fb[1]-cy)*z+CY>H+5: continue
        ps=[]
        for i,p in q['lod'][lv]:
            b=q['bb'][i]
            if (b[2]-cx)*z+CX<-2 or (b[0]-cx)*z+CX>W+2 or (b[3]-cy)*z+CY<-2 or (b[1]-cy)*z+CY>H+2: continue
            ps.append((i,[tf(r) for r in p]))
        if ps: vis.append((k,ps))
    ii=lambda r:np.clip(np.round(r*Q),-6e7,6e7).astype(np.int32)
    for w,c in(((9+z*.5),(224,160,70)),((5+z*.3),(238,186,104))): 
        for k,ps in vis: cv2.polylines(F,[ii(p[0]) for i,p in ps],True,c,int(min(26,max(3,w))),cv2.LINE_AA,4)
    for k,ps in vis: cv2.polylines(F,[ii(p[0]+[0,2+min(z,12)*.4]) for i,p in ps],True,(110,60,14),max(2,int(2+min(z,14)*.3)),cv2.LINE_AA,4)
    sb=lambda b:((b[0]-cx)*z+CX,(b[1]-cy)*z+CY,(b[2]-cx)*z+CX,(b[3]-cy)*z+CY)
    for k,ps in vis:
        d=due(k); q=C[k]
        if d is None:
            for i,p in ps: cv2.fillPoly(F,[ii(r) for r in p],(214,214,214),cv2.LINE_AA,4)
            if mundo: 
                for i,p in ps: pinta(F,mundo,[p],sb(q['bb'][i]))
            continue
        gr={}
        for i,p in ps: gr.setdefault(i if q['big'][i] else q['m'],[]).append(p)
        al=apaga(d) if apaga else 0
        for i,pp in gr.items():
            bx=sb(q['bb'][i]); bx=(-260,-170,W+260,H+170) if bx[2]-bx[0]>22*W else bx
            for o,c,fr in relleno(k,d): pinta(F,o,pp,bx,None if c is None else ((c[0]-cx)*z+CX,(c[1]-cy)*z+CY,c[2]*z),fr)
        if al>.02:
            x0=max(0,int(min(p[0][:,0].min() for i,p in ps))-1); y0=max(0,int(min(p[0][:,1].min() for i,p in ps))-1); x1=min(W,int(max(p[0][:,0].max() for i,p in ps))+2); y1=min(H,int(max(p[0][:,1].max() for i,p in ps))+2)
            if x1>x0 and y1>y0:
                m=np.zeros((y1-y0,x1-x0),np.uint8); cv2.fillPoly(m,[np.clip(np.round((r-[x0,y0])*Q),-6e7,6e7).astype(np.int32) for i,p in ps for r in p],int(255*al),cv2.LINE_AA,4); a=cv2.merge([m]*3); d_=F[y0:y1,x0:x1]; d_[:]=cv2.add(cv2.multiply(d_,255-a,scale=1/255),cv2.multiply(np.full_like(d_,(236,226,214)),a,scale=1/255))
    g=1 if z<2.2 else 2 if z<8 else 3
    for k,ps in vis: cv2.polylines(F,[ii(r) for i,p in ps for r in p],True,(52,30,16),g,cv2.LINE_AA,4)
    for d0,col,w in realza:
        for k,ps in vis:
            if due(k)==d0: L=[ii(r) for i,p in ps for r in p]; cv2.polylines(F,L,True,(36,20,10),w+5,cv2.LINE_AA,4); cv2.polylines(F,L,True,col,w,cv2.LINE_AA,4)
def cab(c,cx,cy,z): p=C[c]['c']; return (p[0]-cx)*z+CX,(p[1]-cy)*z+CY,C[c]['r']*z
def cara(F,t,c,cx,cy,z,habla=None,mira=None,ca='n',mn=0,mxr=74,minr=5.5,al=1):
    x,y,r=cab(c,cx,cy,z); r=max(mn,min(r*.40,mxr))
    if r<minr or not(-60<x<W+60 and -60<y<H+60): return
    h=sum(map(ord,c))*.37; ab=0 if (t+h)%3.4<.11 else 1; mx,my=math.sin(t*.9+h)*.5,math.sin(t*.7+h*2)*.25
    if mira: dd=math.hypot(mira[0]-x,mira[1]-y)+1; mx,my=(mira[0]-x)/dd*.9,(mira[1]-y)/dd*.8
    bo=abs(math.sin((t-habla)*9))*r*.28*max(0,1-(t-habla)/1.3) if habla is not None else 0; te=math.sin(t*47+h)*r*.05 if ca=='m' else 0
    ojos(F,x+te,y-bo+math.sin(t*2.2+h)*r*.05,r,mx,my,ab,ca)
def bocadillo(F,t,q,cx,cy,z,top=215,izq=14,der=1906,bot=1000):
    u=t-q['t0']; a,b,R=cab(q['c'],cx,cy,z); 
    if q.get('xy'): a,b=(q['xy'][0]-cx)*z+CX,(q['xy'][1]-cy)*z+CY
    lado=1 if a<960 else -1; s,(px,py)=globo(q['s'],50 if len(q['s'])<28 else 42,lado); a=max(50,min(1870,a)); yb=b-min(R*.42,74)*1.35-4; X0=max(izq,min(der-s.shape[1],a-px)); Y0=max(top,min(bot-s.shape[0],yb-py)); k=bk(u/.2)*(1 if q['t1']-t>.1 else cl((q['t1']-t)/.1)); pega(F,s,X0+s.shape[1]/2,Y0+s.shape[0]/2,k)
@functools.lru_cache(40)
def sello(s,c,bg,tam=0): a=txt(s,tam or (120 if len(s)<8 else 78),c); o=caja(a.shape[1]+60,a.shape[0]+26,24,bg,borde=(255,255,255),bw=8).copy(); pega(o,a,o.shape[1]/2,o.shape[0]/2); return o
def rotulo(F,s,x,y,k=1,tam=54,bg=(24,32,66),col=BL,al=1,ang=0,borde=(14,20,44)):
    a=txt(s,tam,col,b=0 if col==TI else None,som=col!=TI); pega(F,caja(a.shape[1]+54,a.shape[0]+26,24,bg,borde=borde),x,y,k,al,ang); pega(F,a,x,y-1,k,al,ang)
def main(cuadro,cuantos):
    if sys.argv[1]=='f':
        import time,os; os.makedirs('/dev/shm/duos',exist_ok=True); [os.remove('/dev/shm/duos/'+f) for f in os.listdir('/dev/shm/duos')]
        for a in sys.argv[2:]: t0=time.time(); F=cuadro(float(a)); cv2.imwrite(f'/dev/shm/duos/{float(a):07.2f}.jpg',F,[1,88]); print(a,round(time.time()-t0,2),end=' ',flush=True)
    else:
        f0,f1,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','faster','-crf','18','-maxrate','12M','-bufsize','24M','-pix_fmt','yuv420p','-g','120','-bf','2',out],stdin=subprocess.PIPE)
        for f in range(f0,f1): p.stdin.write(cv2.cvtColor(cuadro(f/60),cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close(); sys.exit(p.wait())
