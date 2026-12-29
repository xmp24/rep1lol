# geometría: países en lon/lat (Natural Earth 10m) por partes, estados y piezas en km (proyección equivalente en su centro) y parches de relieve real
import json,math,pickle,numpy as np,shapely,cv2
from shapely.geometry import shape,Polygon,MultiPolygon
from shapely import transform as tf
G=json.load(open('/mnt/user-data/outputs/_archivo/dbl/ne/geojson/ne_10m_admin_0_countries.geojson')); P=pickle.load(open('/home/claude/rec/sh_estado/geo2.pkl','rb')); KM=6371.0072
FO=dict(gr=(22.9,38.9),cr=(-84.1,9.9),ch=(8.2,46.8),cu=(-79.4,21.6),mx=(-106.0,28.0))
def dist(a,b): 
    la1,la2=math.radians(a[1]),math.radians(b[1]); return math.degrees(math.acos(max(-1,min(1,math.sin(la1)*math.sin(la2)+math.cos(la1)*math.cos(la2)*math.cos(math.radians(a[0]-b[0]))))))
def lae(c):
    f0=math.radians(c[1])
    def f(a):
        l,p=np.radians(a[:,0]-c[0]),np.radians(a[:,1]); q=np.sqrt(2/np.maximum(.02,1+math.sin(f0)*np.sin(p)+math.cos(f0)*np.cos(p)*np.cos(l)))*KM
        return np.c_[q*np.cos(p)*np.sin(l),-q*(math.cos(f0)*np.sin(p)-math.sin(f0)*np.cos(p)*np.cos(l))]
    return f
out={}; n=0
for f in G['features']:
    p=f['properties']; c=p['ISO_A2_EH']; c='XK' if p['ADMIN']=='Kosovo' else c
    if c in('AQ',) : continue
    c=c.lower() if len(c)==2 and c!='-9' else 'zz'+str(n)
    g=shape(f['geometry']); L=[]
    for q in sorted(g.geoms if g.geom_type=='MultiPolygon' else [g],key=lambda q:-q.area):
        e=q.exterior; ce=(q.centroid.x,q.centroid.y); far=min(dist(ce,z) for z in FO.values())-math.sqrt(q.area/3.14); rel=q.area*math.cos(math.radians(ce[1]))
        if rel<(.004 if far<14 else .25): continue
        def r_(ring): 
            s=Polygon(ring).simplify(.012 if far<9 else .035 if far<22 else .12); return [[round(x,3),round(y,3)] for x,y in s.exterior.coords][:-1] if s.geom_type=='Polygon' else None
        r=r_(e)
        if not r or len(r)<3: continue
        pts=np.array(r); R=max(dist(ce,z) for z in r[::max(1,len(r)//60)]); L.append(dict(p=r,c=[round(ce[0],2),round(ce[1],2)],R=round(R,2)))
        for h in q.interiors:
            if Polygon(h).area>.002: pass
    if not L: continue
    m=max(g.geoms,key=lambda q:q.area) if g.geom_type=='MultiPolygon' else g; ce=(m.centroid.x,m.centroid.y); k=tf(Polygon(m.exterior),lae(ce)); k=k if k.is_valid else k.buffer(0); b=k.bounds; mc=shapely.maximum_inscribed_circle(k if k.geom_type=='Polygon' else max(k.geoms,key=lambda z:z.area)).coords
    out[c]=dict(L=L,o=[round(ce[0],3),round(ce[1],3)],b=[round(v) for v in b],f=[round(v) for v in mc[0]],r=round(math.dist(*mc))); n+=1
pie={}
def local(k,c,solo=False,s=1.2):
    R=[]
    for rs,*_,ar in sorted(P[k]['L'][0],key=lambda z:-z[4]):
        X=rs[0]; ll=np.c_[np.degrees(np.arctan2(X[:,1],X[:,0])),np.degrees(np.arcsin(X[:,2]))]; q=Polygon(lae(c)(ll)); 
        if solo and R: break
        if q.area<60 and R: continue
        R.append(q)
    m=R[0]; mc=shapely.maximum_inscribed_circle(m).coords; b=[min(q.bounds[0] for q in R),min(q.bounds[1] for q in R),max(q.bounds[2] for q in R),max(q.bounds[3] for q in R)]
    return dict(r=[[[round(x,1),round(y,1)] for x,y in q.simplify(s).exterior.coords][:-1] for q in R],b=[round(v) for v in b],f=[round(v) for v in mc[0]],r0=round(math.dist(*mc)),a=round(sum(q.area for q in R)))
for k in('M_COA','M_SIN','M_YUC','M_DUR','M_CHH'): pie[k[2:].lower()]=dict(local(k,tuple(map(float,P[k]['c']))),c=[round(float(v),3) for v in P[k]['c']])
for k in('CH','BE','CR','SV'): pie['p_'+k.lower()]=local(k,tuple(map(float,P[k]['c'])),True)
v=json.load(open('/home/claude/rec/sh_estado/pack.json')); pie['pack']={k.lower():[round(v['v'][3*i]*100,1),round(-v['v'][3*i+1]*100,1),round(-v['v'][3*i+2]*50,1)] for i,k in enumerate(v['K'])}; pie['cara']=[round(v['v'][12]*100),round(-v['v'][13]*100)]
json.dump(out,open('src/shorts/mundo_ll.json','w'),separators=(',',':')); json.dump(pie,open('src/shorts/piezas.json','w'),separators=(',',':'))
A=np.hstack([cv2.imread(f'/dev/shm/alt_she/alt{k}.png',-1) for k in 'WE']).astype(np.float32)-12000; H,W=A.shape; K=.5
for k,(lo,la) in FO.items():
    w,h=(3600,4200); xx,yy=np.meshgrid((np.arange(int(w*K))+.5)/K-w/2,-((np.arange(int(h*K))+.5)/K-h/2)); r=np.maximum(np.hypot(xx,yy),1e-6); c=2*np.arcsin(np.clip(r/(2*KM),0,1)); f0=math.radians(la)
    LA=np.arcsin(np.clip(np.cos(c)*math.sin(f0)+yy*np.sin(c)*math.cos(f0)/r,-1,1)); LO=math.radians(lo)+np.arctan2(xx*np.sin(c),r*math.cos(f0)*np.cos(c)-yy*math.sin(f0)*np.sin(c)); u=((np.degrees(LO)+180)%360)/360*W; q=(90-np.degrees(LA))/180*H
    z=cv2.remap(A,u.astype(np.float32),q.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); t=np.maximum(z,0); t=cv2.GaussianBlur(t,(0,0),.7); gx=cv2.Sobel(t,cv2.CV_32F,1,0,scale=.125); gy=cv2.Sobel(t,cv2.CV_32F,0,1,scale=.125); s=(gx+gy)*-1
    s=np.tanh(s/260)*.5; m=cv2.GaussianBlur((z>0).astype(np.float32),(0,0),1); o=np.where(s<0,s*.62,s*.18); I=(235+o*200*m); I=I*m+255*(1-m); X=np.minimum(np.arange(I.shape[1]),np.arange(I.shape[1])[::-1])[None]; Y=np.minimum(np.arange(I.shape[0]),np.arange(I.shape[0])[::-1])[:,None]; e=np.clip(np.minimum(X,Y)/120,0,1); I=I*e+255*(1-e)
    cv2.imwrite(f'public/shorts/evs/r_{k}.jpg',I.clip(0,255).astype(np.uint8),[1,88]); print(k,I.shape,I.min().round(),I.mean().round())
import os; print(len(out),os.path.getsize('src/shorts/mundo_ll.json')//1024,'KB',{k:(v['b'],v['f'],v['r0'],v['a']) for k,v in pie.items() if isinstance(v,dict) and 'r0' in v}); print(pie['pack'],pie['cara'],{k:out[k]['b'] for k in('gr','cr','ch','cu')})
