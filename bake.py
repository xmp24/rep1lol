import pickle,json,cv2,numpy as np,sys,math,os
from scipy.spatial import cKDTree
D='/home/claude/l1/v3/';RK=dict(pluto=1188.3,europa=1560.8,moon=1737.4,mercury=2439.7,titan=2574.7,mars=3389.5,earth=6371.0)
def dirs(y,x,W,H):
    lo=((x+.5)/W-.5)*2*math.pi;la=(.5-(y+.5)/H)*math.pi;c=np.cos(la);return np.stack([c*np.cos(lo),c*np.sin(lo),np.sin(la)],-1)
def loc(X,B):
    v=X@B;s=np.hypot(v[...,0],v[...,1]);q=np.arctan2(s,v[...,2])/np.maximum(s,1e-12);return v[...,0]*q,v[...,1]*q
def marco(c):
    e=np.array([-c[1],c[0],0]);e/=np.linalg.norm(e)+1e-12;return np.stack([e,np.cross(c,e),c],-1)
def main(n):
    tierra=n=='tierra'
    if tierra:
        ID=cv2.imread(D+'mo/earth_f_id.png',-1);E=json.load(open(D+'mo/earth_f.json'));P=[dict(k=k,id=i+1,B=None) for i,k in enumerate(E)];mu='earth'
    else:
        d=pickle.load(open(D+f'hor2/{n}_m.pkl','rb'));ID=cv2.imread(D+f'hor2/{n}_id.png',-1);P=d['P'];mu=d['m']
    H,W=ID.shape;R=RK[mu];cv2.imwrite(f'dat/{n}_id.png',ID,[cv2.IMWRITE_PNG_COMPRESSION,9])
    b=(ID!=np.roll(ID,1,1));b[1:]|=ID[1:]!=ID[:-1];y,x=np.nonzero(b);X=dirs(y-.25,x-.25,W,H);T=cKDTree(X[::1])
    h,w=H//2,W//2;o=np.full((h,w),255,np.uint8);g=cv2.dilate(b.astype(np.uint8),np.ones((3,3)))[::2,::2]
    yy,xx=np.mgrid[0:h,0:w];near=np.zeros((h,w),bool)
    # banda candidata: por filas ensanchada con la latitud
    dt=cv2.distanceTransform(1-g,cv2.DIST_L2,3);near=(dt*np.maximum(.02,np.cos((.5-(yy+.5)/h)*math.pi))*360/w)<5.3
    yy,xx=yy[near],xx[near]
    for a in range(0,len(yy),1000000):
        q=dirs(yy[a:a+1000000],xx[a:a+1000000],w,h);dd=T.query(q,distance_upper_bound=.1,workers=2)[0];o[yy[a:a+1000000],xx[a:a+1000000]]=np.clip(np.degrees(np.minimum(dd,.1))/.02,0,255)
    cv2.imwrite(f'dat/{n}_d.png',o,[cv2.IMWRITE_PNG_COMPRESSION,9])
    s=ID[::4,::4];yy,xx=np.mgrid[0:s.shape[0],0:s.shape[1]];Q=dirs(yy*4+1.5,xx*4+1.5,W,H);wt=np.cos((.5-(yy+.5)/s.shape[0])*math.pi);ds=o[::2,::2]
    J=[]
    for p in P:
        m=s==p['id'];c=dict(k=p['k'],id=int(p['id']))
        if m.sum()<3:
            if p.get('cen') is None:
                m2=np.argwhere(ID==p['id'])
                if not len(m2):print('sin',p['k']);continue
                cen=dirs(m2[:,0],m2[:,1],W,H).mean(0)
            else:cen=np.array(p['cen'])
            cen=cen/np.linalg.norm(cen);B=p['B'] if p.get('B') is not None else marco(cen);r=math.sqrt(p.get('a',400)/math.pi)/R;c.update(bb=[-r*1.3,-r*1.3,r*1.3,r*1.3],ca=cen.tolist(),rc=r*.7,ce=cen.tolist());B=marco(cen)
        else:
            q=Q[m];ww=wt[m][:,None];cen=(q*ww).sum(0);cen/=np.linalg.norm(cen);B=np.array(p['B']) if p.get('B') is not None else marco(cen);u,v=loc(q,B);dm=ds[m].astype(float);i=dm.argmax()
            if p.get('cara') is not None:ca=np.array(p['cara']);rc=p['rc']/R
            else:
                # centro del mayor circulo inscrito
                k=np.argsort(-dm)[:400];X2=dirs(y[::3],x[::3],W,H);
                if not hasattr(main,'t') or main.n!=n:main.t=cKDTree(X);main.n=n
                i=np.arange(len(q)) if len(q)<4000 else np.random.RandomState(0).choice(len(q),4000,False);dd=main.t.query(q[i])[0];j=dd.argmax();ca=q[i][j];rc=float(dd[j])
            c.update(bb=[float(np.percentile(u,.2)),float(np.percentile(v,.2)),float(np.percentile(u,99.8)),float(np.percentile(v,99.8))],ca=(ca/np.linalg.norm(ca)).tolist(),rc=float(rc),ce=cen.tolist())
        c['B']=np.array(B).T.ravel().round(6).tolist();c['bb']=[round(z,5) for z in c['bb']];c['rc']=round(c['rc'],5);J.append(c)
    json.dump(dict(m=mu,R=R,P=J),open(f'dat/{n}.json','w'));print(n,len(J),os.path.getsize(f'dat/{n}_d.png')//1000,'KB',flush=True)
if sys.argv[1]=='sil':
    S=pickle.load(open(D+'cr/sil.pkl','rb'));O={}
    for k,s in S.items():
        f=cv2.resize(s['f'].astype(np.float32),(1200,1200),interpolation=cv2.INTER_CUBIC);h=s['half'];C,_=cv2.findContours((f<0).astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);A=max(cv2.contourArea(c) for c in C);r=[]
        for c in C:
            if cv2.contourArea(c)<max(6,A*.0015):continue
            c=cv2.approxPolyDP(c,1.1,True)[:,0];r.append([round(float(z)) if h>600 else round(float(z),1) if h>20 else round(float(z),3) for p in c for z in((p[0]+.5)/600*h-h,-((p[1]+.5)/600*h-h))])
        m=(f<0).astype(np.uint8);dt=cv2.distanceTransform(m,cv2.DIST_L2,5);_,mx,_,(px,py)=cv2.minMaxLoc(dt);O[k]=dict(a=s['a'],h=h,r=r,c=[(px+.5)/600*h-h,-((py+.5)/600*h-h),mx/600*h],con=s['con'],ll=s['ll'])
    json.dump(O,open('dat/sil.json','w'),separators=(',',':'));print('sil',len(O),os.path.getsize('dat/sil.json')//1000)
else:
    for n in sys.argv[1:]:main(n)
