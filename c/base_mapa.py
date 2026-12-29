"""genera mapa.jpg (satélite proyectado), terr.npz (campos de llegada por territorio) y geo.json"""
import cv2,numpy as np,json,math
from shapely.geometry import Polygon,MultiPolygon
from shapely.ops import unary_union
RT=6371.0088;O,A=80,22;f0=math.radians(A);X0,Y0,WK,HK,K=-2700,-2050,5400,4200,.80;W,H=int(WK*K),int(HK*K)
def f(lo,la):
    l=np.radians(np.asarray(lo,float)-O);p=np.radians(np.asarray(la,float));d=1+math.sin(f0)*np.sin(p)+math.cos(f0)*np.cos(p)*np.cos(l);k=np.sqrt(2/np.maximum(d,.02))*RT;return k*np.cos(p)*np.sin(l),-k*(math.cos(f0)*np.sin(p)-math.sin(f0)*np.cos(p)*np.cos(l))
px=lambda lo,la:tuple(((np.array(f(lo,la)).T-[X0,Y0])*K).tolist())
def base():
    g=cv2.imread('/mnt/user-data/outputs/116_sim_india/tex2/g_asia.jpg');n=g.shape[0]
    xx,yy=np.meshgrid((X0+(np.arange(W,dtype=np.float32)+.5)/K),-(Y0+(np.arange(H,dtype=np.float32)+.5)/K));r=np.maximum(np.hypot(xx,yy),1e-3);c=2*np.arcsin(r/(2*RT));LA=np.degrees(np.arcsin(np.cos(c)*math.sin(f0)+yy*np.sin(c)*math.cos(f0)/r));LO=O+np.degrees(np.arctan2(xx*np.sin(c),r*math.cos(f0)*np.cos(c)-yy*math.sin(f0)*np.sin(c)))
    im=cv2.remap(g,((LO-50)/60*n).astype(np.float32),((54-LA)/60*n).astype(np.float32),cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);del g
    e=[cv2.imread(f'/dev/shm/alt/x/alt{q}.png',-1) for q in 'E'][0].astype(np.float32);h=cv2.remap(e,((LO)/360*12288-.5).astype(np.float32),((90-LA)/180*6144-.5).astype(np.float32),cv2.INTER_LINEAR);print('alt',h.min(),h.max(),np.median(h));return im,h,LO,LA
if __name__=='__main__':
    im,h,LO,LA=base();d=json.load(open('/home/claude/fro/data/geo_IN.json'))['c']
    land=np.zeros((H,W),np.uint8)
    for k,v in d.items():
        for p in v['p']: cv2.fillPoly(land,[((np.array(r)-[X0,Y0])*K*16).round().astype(np.int32) for r in p[:1]],255,cv2.LINE_AA,4)
    # relieve extra y color
    hh=cv2.GaussianBlur(h,(0,0),1.2);gx=cv2.Sobel(hh,cv2.CV_32F,1,0);gy=cv2.Sobel(hh,cv2.CV_32F,0,1);sh=np.clip(1-(gx*.7+gy*.7)*.0011,.55,1.5);sh=np.where(land>127,sh,1)
    b=im.astype(np.float32)*sh[...,None];hs=cv2.cvtColor(np.clip(b,0,255).astype(np.uint8),cv2.COLOR_BGR2HSV).astype(np.float32);hs[...,1]=np.clip(hs[...,1]*1.12,0,255);hs[...,2]=np.clip(hs[...,2]*1.10+6,0,255);b=cv2.cvtColor(hs.astype(np.uint8),cv2.COLOR_HSV2BGR)
    # halo de costa
    dd=cv2.distanceTransform(255-(land>127).astype(np.uint8)*255,cv2.DIST_L2,5);ha=np.exp(-dd/14)*(land<128);b=np.clip(b+ha[...,None]*np.array([95,80,30]),0,255).astype(np.uint8);cv2.imwrite('mapa.jpg',b,[1,92])
    L=lambda s:[tuple(map(float,q.split(','))) for q in s.split()]
    T=dict(
    indus=((71.5,28.5),'66.5,25.2 67.6,28 69,30.5 71,32.5 73.5,33.3 76.5,31 77.8,29.3 76,28 74,27.5 72.5,25 73.3,22.5 72.6,21.2 70.2,20.8 68.7,22.3 67.2,24.2'),
    ganga=((76,29.5),'74.5,31 77,31 81,28.6 85,27 88.3,26 88,24.3 84.5,24.6 80,25.2 77,26.2 75,28.5'),
    maha=((82,26),'70.5,34.3 73,34.2 77,30.5 81,28.4 87.5,26.3 87.5,24.2 83,23.8 79,22.5 75.5,19.3 74.2,20 75,24 76,27.5 72,31.5'),
    magadha=((85.1,25.6),'83.6,26.4 86.9,26.2 87.2,24.2 84.5,23.6 83.2,24.8'),
    maurya1=((85.1,25.6),'71.5,33.6 74.5,33 77.5,31 81,28.8 85,27.3 88.8,26.6 89,22 86.7,22 83,22.6 78,22 73.5,22.5 70,24.5 70.5,29'),
    maurya2=((85.1,25.6),'61.5,31.5 64,35 69,36.3 74,35.3 78,33 80.5,30.2 85,27.8 89.5,27 91,25 90.5,22 87.3,21.6 84.5,21.6 83.2,20.2 82.6,18.4 82.3,16.7 80.2,15.5 80,13.9 77.5,13.5 75,13.6 74,15 72.7,19 72.5,21 69,21.5 67,24.5 62,25 60.8,28.5'),
    kalinga=((85.2,20),'87.3,21.6 86.8,20 85.3,19.2 84.2,18 82.7,18.4 83.2,20.2 84.5,21.6'),
    satava=((75.5,19.5),'73,21.5 77,22 80.5,21 82,18.5 81.2,16 80,14.5 76,14.8 74,15.5 72.6,19'),
    kushan=((71.5,34),'64,37.5 70,38.5 74.5,36.5 78,32 82,28 83.5,25.5 80,24.8 75,26 71,27 68,28 65.5,32'),
    sur=((78,10),'76.8,12.6 80.4,13.6 80,10.3 78.5,9 77.5,7.9 76.0,9.8 75.0,12.2'),
    gupta=((82,25.5),'69,22 71.5,26 74.5,30.5 77.5,31 81,28.8 88.5,26.8 91.8,25.5 91.5,22.3 87,21.3 83,21 79,21.3 76,21.3 72.5,20.6'),
    pratihara=((76,26.5),'71,25.5 74,30 78,30.5 82.5,27.5 82.5,24.5 78,23.7 74,23.5'),pala=((87,24.5),'83,27 88.5,26.9 91.2,25 91,22.2 87,21.5 84,23.5'),rashtra=((75.2,19.8),'72.5,21.5 75,23.6 79,23 81,20 80.2,16 78,13.8 74.8,13.5 73,17'),
    chola=((79.1,10.8),'80.6,16 82.3,17 84.5,18.7 81.5,18.9 79,16 76.8,13.8 74.8,12.6 76,9.6 77.5,7.9 80,9.4 80.4,12.5'),chola2=((80.4,8.3),'79.6,9.9 80.4,9.9 81.5,8.5 82,7 81,6.3 80,6.0 79.6,7.4'),
    delhi=((77.2,28.6),'67,24.6 70.5,31 73.5,33.3 76.5,31.5 80.5,28.7 88.5,26.6 89.8,24 88,21.7 83,23.8 78,24.5 74,24.5 71,24.4'),
    tughluq=((77.2,28.6),'66.4,25 68.5,30 71.5,34 74.5,33 80.5,29 88.5,26.8 91,24.5 90.7,21.8 86.5,20.5 83,17.5 80.6,15.5 80.5,12.5 78,10 75,12 73.8,15 72.4,19 72.3,21 68.5,21.8'),
    vijaya=((76.5,15.3),'73.7,15.8 77,16.3 80.5,16 80.6,13.5 80,10.3 78.3,8.8 77.5,7.9 76,9.8 74.4,12.8'),deccan=((76.5,18),'72.6,20.2 77,21 80,19.5 80.5,17 77,16.4 73.4,16'),
    babur=((77,28.6),'66.5,33 69,36 72,34.5 76.5,31.5 80,29 87,26.5 86,24.5 80,25 76.5,25.5 74.5,28 71,30'),
    akbar=((77.6,27.6),'61.5,31 65,34 69.5,36 74.5,36 78,33 80.5,29.5 85,27.3 89,26.6 91.5,24 91.2,21.5 86.5,20 82,21 78,20 73.5,19.8 72.3,21 68.5,21.6 66.2,24.7 63,27.5'),
    aurang=((77.6,27.6),'62,31 65.5,34.5 69.5,36 74.5,36 78,33.3 80.5,29.5 85,27.3 89,26.8 92.5,25.8 92.4,21.5 87,20.8 82.8,16.3 80.6,13.5 79.9,11.5 77.5,12 75.5,13.8 73,16.5 72.3,19 72.3,21 68.5,21.5 66.2,24.7 63,27.5'),
    maratha=((74.2,18.2),'70,21 72.5,24.5 75,29.5 77.8,29.8 79.5,26 82,23.5 87,21.8 85.6,19.3 81,19.5 78.5,19.5 77,17 76,14.8 73.4,15.7 72.4,19.3'),
    bengal=((88.4,22.6),'83.8,27 88.7,26.8 92.2,25 92.5,21 89,21 87,21.4 84.5,24'),mysore=((76.6,12.3),'74.3,14.6 77.5,14.6 78.4,12.6 76.8,11.2 75,11.8'),carnat=((80.2,13.1),'82.8,16.6 80.8,16.6 79,14.5 78,12 77.4,7.9 80,10 80.7,13.5'),oudh=((81,26.8),'77.2,30.6 80.4,28.8 84,27.2 84.3,24.4 80,25.2 77.6,26.8'),
    centro=((75,19),'70,21.5 72,25.5 75,29.5 77.2,30.4 77.8,26.8 80.2,25 84.5,24.2 87,21.3 85.3,19 82.4,16.5 79,16.4 77,14.8 73.6,15.4 72.4,19'),punjab=((74,31.5),'69,28.5 70.5,34.5 74,35.8 78.5,34.5 79,31 76.8,30 73.5,28.6'),sind=((68.3,26),'66,25 68.5,28.6 73.4,28.6 72,25.4 70,22.5 67.5,23.4'),
    jk=((75.5,34),'73.6,32.7 73.4,34.4 72.6,36 74.6,37.1 77.8,35.6 80.2,35.5 79.6,32.6 78.4,32.4 76.8,33.1 75.6,32.4'),hyder=((78,17.6),'75.3,20.2 79.6,19.9 81,17.8 77.7,15.8 76,17'),rajpu=((74,26.5),'70,27.6 73.6,30 76.6,27.9 76.4,24.4 72.5,24.2'),kathia=((70.8,22),'68.6,22.5 71.2,24 72.6,22.3 71,20.6'),trava=((76.8,9.2),'76.0,10.6 77.2,10.4 77.6,7.9 76.4,8.6'),centri=((79,23.5),'76.8,24.4 80.5,25 82.5,23.4 78.5,22'))
    INF={}
    def add(n,orig,m):
        # llegada = distancia al origen + ruido suave, 0..1
        ox,oy=px(*orig);ys,xs=np.nonzero(m>8);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;m=m[y0:y1,x0:x1];yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32);r=np.random.default_rng(sum(map(ord,n)));no=cv2.resize(r.random((9,9)).astype(np.float32),(x1-x0,y1-y0),interpolation=cv2.INTER_CUBIC);d=np.hypot(xx-ox,yy-oy);d=d/d[m>8].max();d=np.clip(d*.82+no*.18,0,1)
        INF[n]=(int(x0),int(y0));out[n+'_m']=m;out[n+'_d']=(d*255).astype(np.uint8)
    out={}
    for n,(o,s) in T.items():
        P=np.array([px(*q) for q in L(s)]);
        # contorno suave (Chaikin)
        for _ in range(3): Q=np.roll(P,-1,0);P=np.stack([P*.75+Q*.25,P*.25+Q*.75],1).reshape(-1,2)
        m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[(P*16).round().astype(np.int32)],255,cv2.LINE_AA,4);add(n,o,cv2.min(m,land))
    def pais(ks):
        m=np.zeros((H,W),np.uint8)
        for k in ks:
            for p in d[k]['p']: cv2.fillPoly(m,[((np.array(r)-[X0,Y0])*K*16).round().astype(np.int32) for r in p[:1]],255,cv2.LINE_AA,4)
        return m
    ind=pais(['IND']);x0,y0=INF['jk'];jk=np.zeros((H,W),np.uint8);jm=out['jk_m'];jk[y0:y0+jm.shape[0],x0:x0+jm.shape[1]]=jm
    raj=cv2.morphologyEx(pais(['IND','PAK','BGD']),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8));add('raj',(88.4,22.6),raj);add('india',(77.2,28.6),cv2.min(ind,255-jk));add('pakw',(67,24.9),cv2.min(pais(['PAK']),255-jk));add('pake',(90.4,23.7),pais(['BGD']));add('jk',(75,34),cv2.min(jk,raj))
    np.savez_compressed('terr.npz',**out);json.dump(dict(inf=INF,W=W,H=H,X0=X0,Y0=Y0,K=K),open('geo.json','w'));print(len(INF),W,H)
