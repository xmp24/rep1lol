"""mapa.jpg a 1,6 px/km por franjas (poca memoria)"""
import cv2,numpy as np,json,math
RT=6371.0088;O,A=80,22;f0=math.radians(A);X0,Y0,K=-2700,-2050,1.6;W,H=8640,6720;PAD=40
g=cv2.imread('/mnt/user-data/outputs/116_sim_india/tex2/g_asia.jpg');n=g.shape[0]
COLS=json.load(open('/tmp/cols.json')) if __import__('os').path.exists('/tmp/cols.json') else []
for cc in COLS:
    R=170;a=g[:,cc-6:cc+1].astype(np.float32).mean(1);b=g[:,cc+1:cc+8].astype(np.float32).mean(1);D=cv2.GaussianBlur((b-a)[:,None],(1,0) if 0 else (1,601),0)[:,0];w=np.linspace(0,.5,R);g[:,cc+1-R:cc+1]=np.clip(g[:,cc+1-R:cc+1]+D[:,None]*w[None,:,None],0,255);g[:,cc+1:cc+1+R]=np.clip(g[:,cc+1:cc+1+R]-D[:,None]*w[::-1][None,:,None],0,255)
for cc in (2252,4186):
    R=170;a=g[cc-6:cc+1].astype(np.float32).mean(0);b=g[cc+1:cc+8].astype(np.float32).mean(0);D=cv2.GaussianBlur((b-a)[None],(601,1),0)[0];w=np.linspace(0,.5,R);g[cc+1-R:cc+1]=np.clip(g[cc+1-R:cc+1]+D[None]*w[:,None,None],0,255);g[cc+1:cc+1+R]=np.clip(g[cc+1:cc+1+R]-D[None]*w[::-1][:,None,None],0,255)
e=cv2.imread('/home/claude/p3d/india2/a/altE.png',-1).astype(np.float32);eh,ew=e.shape[:2];med=0
d=json.load(open('/home/claude/fro/data/geo_IN.json'))['c'];land=np.zeros((H,W),np.uint8)
for v in d.values():
    for p in v['p']: cv2.fillPoly(land,[((np.array(r)-[X0,Y0])*K*16).round().astype(np.int32) for r in p[:1]],255,cv2.LINE_AA,4)
dd=cv2.distanceTransform(255-(land>127).astype(np.uint8)*255,cv2.DIST_L2,5);out=np.zeros((H,W,3),np.uint8)
for y0 in range(0,H,560):
    a,b=max(0,y0-PAD),min(H,y0+560+PAD);xx,yy=np.meshgrid((X0+(np.arange(W,dtype=np.float32)+.5)/K),-(Y0+(np.arange(a,b,dtype=np.float32)+.5)/K));r=np.maximum(np.hypot(xx,yy),1e-3);c=2*np.arcsin(r/(2*RT));LA=np.degrees(np.arcsin(np.cos(c)*math.sin(f0)+yy*np.sin(c)*math.cos(f0)/r));LO=O+np.degrees(np.arctan2(xx*np.sin(c),r*math.cos(f0)*np.cos(c)-yy*math.sin(f0)*np.sin(c)))
    im=cv2.remap(g,((LO-50)/60*n).astype(np.float32),((54-LA)/60*n).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);h=cv2.remap(e,(LO/360*ew-.5).astype(np.float32),((90-LA)/180*eh-.5).astype(np.float32),cv2.INTER_CUBIC);la=land[a:b]
    hh=cv2.GaussianBlur(h,(0,0),2.);gx=cv2.Sobel(hh,cv2.CV_32F,1,0);gy=cv2.Sobel(hh,cv2.CV_32F,0,1);sh=np.clip(1-(gx*.7+gy*.7)*.0020,.55,1.5);sh=np.where(la>127,sh,1)
    q=im.astype(np.float32)*sh[...,None];hs=cv2.cvtColor(np.clip(q,0,255).astype(np.uint8),cv2.COLOR_BGR2HSV).astype(np.float32);hs[...,1]=np.clip(hs[...,1]*1.12,0,255);hs[...,2]=np.clip(hs[...,2]*1.10+6,0,255);q=cv2.cvtColor(hs.astype(np.uint8),cv2.COLOR_HSV2BGR)
    ha=np.exp(-dd[a:b]/28)*(la<128);q=np.clip(q+ha[...,None]*np.array([95,80,30],np.float32),0,255).astype(np.uint8);out[y0:min(H,y0+560)]=q[y0-a:y0-a+min(H,y0+560)-y0]
cv2.imwrite('mapa.jpg',out,[1,90])
