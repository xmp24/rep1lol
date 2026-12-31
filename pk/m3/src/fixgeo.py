"""lakes: deep blue + real surface height; warmer greens. Runs once from pristine backups."""
import numpy as np,cv2,json,os,shutil,sys
sys.path.insert(0,'src'); import terra as T
D='data/'; L=[]
from shapely.geometry import shape
import shapely as S
for q in json.load(open('/home/claude/uscan/data/ne_10m_lakes.json'))['features']:
    g=shape(q['geometry'])
    if g.area>.004: L+= [(p,q['properties'].get('name')) for p in S.get_parts(g)]
def warm(a):
    for i in range(0,a.shape[0],600):
        b=a[i:i+600].astype(np.float32); B,G,R=b[...,0],b[...,1],b[...,2]; gr=np.clip((G-np.maximum(R,B))/40,0,1); wt=np.clip((B-R)/55,0,1)*np.clip((B-90)/50,0,1)
        B-=gr*16; R+=gr*11
        for k,c in enumerate((-10,-34,-46)): b[...,k]+=wt*c*np.clip((200-np.abs(R-120))/200,0,1)
        a[i:i+600]=np.clip(b,0,255)
    return a
def paint(a,box):
    lo0,lo1,la0,la1=box; h,w=a.shape[:2]; m=np.zeros((h,w),np.uint8); kx,ky=w/(lo1-lo0),h/(la1-la0)
    for p,_ in L:
        b=p.bounds
        if b[2]<lo0 or b[0]>lo1 or b[3]<la0 or b[1]>la1: continue
        f=lambda r:np.round(np.stack([(np.array(r.coords)[:,0]-lo0)*kx,(la1-np.array(r.coords)[:,1])*ky],1)*8).astype(np.int32); cv2.fillPoly(m,[f(p.exterior)]+[f(r) for r in p.interiors],255,cv2.LINE_AA,3)
    d=cv2.GaussianBlur(m,(0,0),2.2); ys=np.flatnonzero(m.max(1))
    for i in ys: k=m[i].astype(np.float32)[:,None]/255*.86; deep=(d[i].astype(np.float32)[:,None]/255)**2; c=np.array([176,120,44],np.float32)*(1-deep)+np.array([142,82,24],np.float32)*deep; a[i]=(a[i]*(1-k)+c*k).astype(np.uint8)
    return a
for n,box in [('G',(-180,180,-90,90))]+[('P_%s_c'%k,(v[0],v[1],v[2],v[3])) for k,v in T.REG.items()]:
    f=D+n+'.npy'; o=D+n+'.orig.npy'
    if not os.path.exists(o): shutil.move(f,o)
    np.save(f,paint(warm(np.load(o)),box))
for k,(a,b,c,d,_) in T.REG.items():
    f=D+f'P_{k}_h.npy'; o=f.replace('.npy','.orig.npy')
    if not os.path.exists(o): shutil.move(f,o)
    h=np.load(o); H,W=h.shape
    for p,n in L:
        x0,y0,x1,y1=p.bounds
        if x0<a+.2 or x1>b-.2 or y0<c+.2 or y1>d-.2: continue
        i0,i1,j0,j1=[int(v) for v in((x0-a)*60-8,(x1-a)*60+9,(d-y1)*60-8,(d-y0)*60+9)]
        m=np.zeros((j1-j0,i1-i0),np.uint8); q=np.array(p.exterior.coords); cv2.fillPoly(m,[np.round(np.stack([(q[:,0]-a)*60-i0,(d-q[:,1])*60-j0],1)).astype(np.int32)],1); s=h[j0:j1,i0:i1]; big=cv2.dilate(m,np.ones((5,5),np.uint8)); ring=cv2.dilate(big,np.ones((5,5),np.uint8))-big
        if ring.sum()<4: continue
        z=np.percentile(s[ring>0],12); sm=cv2.GaussianBlur(big.astype(np.float32),(0,0),1.); s[:]=np.where(big>0,np.maximum(s,z)*(1-sm)+z*sm,s)
        if n=='Lago Titicaca' or (n or '').startswith('Lake T'): print(n,z)
    np.save(f,h)
