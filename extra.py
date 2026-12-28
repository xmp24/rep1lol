import json,math,os,sys,numpy as np,cv2
from shapely.geometry import shape
F=json.load(open('/mnt/user-data/outputs/_archivo/dbl/ne/geojson/ne_10m_admin_0_countries.geojson'))['features']; K=14.
mil=lambda la: math.degrees(1.25*math.log(math.tan(math.pi/4+.4*math.radians(la))))
alt=cv2.GaussianBlur(np.hstack([cv2.imread(f'/dev/shm/alt/x/alt{q}.png',-1).astype(np.float32) for q in 'WE']),(0,0),1.2); I=json.load(open('pz.json'))
print([(f['properties']['ISO_A2_EH'],f['properties']['TYPE']) for f in F if f['properties']['ISO_A2_EH'] not in I and os.path.exists('/home/claude/rec/dbser2/assets/fl/'+f['properties']['ISO_A2_EH'].lower()+'.png')])
def rings(g): return [[np.array(p.exterior.coords)]+[np.array(i.coords) for i in p.interiors] for p in getattr(g,'geoms',[g])]
MIC=[c for c in I if max(I[c]['w'],I[c]['h'])<140 or I[c]['k']>=399]; print(MIC)
for c,lim in [(m,None) for m in MIC]:
    f=[x for x in F if x['properties']['ISO_A2_EH']==c][0]; fn=f'/home/claude/rec/dbser2/assets/fl/{c.lower()}.png'; P=[]
    for r in rings(shape(f['geometry'])):
        e=r[0][:,:2]
        if lim and not(lim[0]<e[:,0].mean()<lim[1] and lim[2]<e[:,1].mean()<lim[3] and e[:,0].max()<0): continue
        P.append([np.stack([q[:,0],[-mil(v) for v in q[:,1]]],1) for q in r])
    A=np.vstack([q[0] for q in P]); x0,y0=A.min(0); x1,y1=A.max(0); k=170/max(x1-x0,y1-y0); m=10; w,h=int((x1-x0)*k)+2*m,int((y1-y0)*k)+2*m; M=np.zeros((h,w),np.uint8); cv2.fillPoly(M,[np.round(((q-[x0,y0])*k+m)*16).astype(np.int32) for p_ in P for q in p_],255,cv2.LINE_AA,4)
    xs=x0+(np.arange(w)-m)/k; ys=y0+(np.arange(h)-m)/k; la=np.degrees(2.5*np.arctan(np.exp(.8*np.radians(-ys)))-.625*math.pi); E=cv2.remap(alt,np.tile((((xs+180)%360)/360*12288-.5).astype(np.float32),(h,1)),np.tile(((90-la)/180*6144-.5).astype(np.float32)[:,None],(1,w)),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    sh=np.clip(1-(cv2.Sobel(E,cv2.CV_32F,1,0)+cv2.Sobel(E,cv2.CV_32F,0,1))/8*0,.62,1.32); fl=cv2.imread(fn)[:,:,:3]; big=max(P,key=lambda r:cv2.contourArea(r[0].astype(np.float32)))[0]; a=(big.min(0)-[x0,y0])*k+m; b=(big.max(0)-[x0,y0])*k+m
    if c=='US': b=(big.max(0)-[x0,y0])*k+m; a=(np.array([-125,-mil(49.4)])-[x0,y0])*k+m; b=(np.array([-66.9,-mil(24.5)])-[x0,y0])*k+m
    fw,fh=b-a; fh_,fw_=fl.shape[:2]; C=cv2.warpAffine(cv2.GaussianBlur(fl,(0,0),max(.01,.4*fw_/fw)) if fw<fw_ else fl,np.float32([[fw_/fw,0,-a[0]*fw_/fw],[0,fh_/fh,-a[1]*fh_/fh]]),(w,h),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    mf=M/255.; bl=cv2.GaussianBlur(mf,(0,0),2.2); lu=np.clip((np.roll(bl,(-3,-3),(0,1))-bl)*1.6,-.35,.35); C=np.clip(C*sh[...,None]*.96+8-lu[...,None]*150,0,255); er=cv2.erode(M,np.ones((3,3)),iterations=2)/255.; C=C*(.35+.65*er[...,None]); cv2.imwrite(f'pz/{c}.png',np.dstack([C*mf[...,None],M]).clip(0,255).astype(np.uint8))
    di=cv2.GaussianBlur(cv2.distanceTransform((M>128).astype(np.uint8),cv2.DIST_L2,5),(0,0),3); 
    if c=='US': di[:int(a[1])]=0
    _,r_,_,(px,py)=cv2.minMaxLoc(di); I[c]=dict(k=round(k,3),w=w,h=h,x=float(x0-m/k),y=float(y0-m/k),fx=int(px),fy=int(py),fr=float(r_),n=f['properties']['NAME_EN'],a=I[c]['a'] if c not in('VA','MC','NR','TV') else dict(VA=.49,MC=2.0,NR=21,TV=26)[c])
json.dump(I,open('pz.json','w')); print(len(I))
