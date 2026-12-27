# siluetas.py IN RU LU ... -> sp/src/shorts/siluetas.json (acumula): contorno en km (LAEA propia, y abajo, centrado en su caja), ancho W, alto H, y sitio para la cara
import json,math,sys,os,numpy as np,shapely
from shapely.geometry import shape,MultiPolygon,Polygon
from shapely.ops import unary_union
from shapely import transform as tf
F='/home/claude/p130/sp/src/shorts/siluetas.json';O=json.load(open(F)) if os.path.exists(F) else {};M=json.load(open('/home/claude/p130/geo/medidas.json'))
G=json.load(open('/mnt/attach/outputs/_archivo/dbl/ne/geojson/ne_10m_admin_0_countries.geojson'))
for H in sys.argv[1:]:
    ps=[]
    for f in G['features']:
        if f['properties']['ISO_A2_EH']==H and f['properties']['TYPE'] not in('Dependency','Lease'): g=shape(f['geometry']);ps+=list(g.geoms) if isinstance(g,MultiPolygon) else [g]
    m=M[H];lo,la=m['lo'],m['la']
    def lae(a):
        r=np.radians;l,f,f0=r(a[:,0]-lo),r(a[:,1]),math.radians(la);q=np.sqrt(2/np.maximum(.02,1+math.sin(f0)*np.sin(f)+math.cos(f0)*np.cos(f)*np.cos(l)))*6371
        return np.c_[q*np.cos(f)*np.sin(l),-q*(math.cos(f0)*np.sin(f)-math.sin(f0)*np.cos(f)*np.cos(l))]
    km=[tf(q,lae) for q in ps];mk=max(km,key=lambda q:q.area);bx=shapely.box(-m['ew']/2-20,-m['ns']/2-20,m['ew']/2+20,m['ns']/2+20)
    km=[q for q in km if q is mk or (q.area>max(1,mk.area*.0008) and q.within(bx))]
    tol=m['ew']*.004;R=[Polygon(q.exterior).simplify(tol) for q in km];c=shapely.maximum_inscribed_circle(R[km.index(mk)]).coords
    O[H.lower()]=dict(W=m['ew'],H=m['ns'],r=[[[round(x,1),round(y,1)] for x,y in q.exterior.coords] for q in R],c=[round(v,1) for v in c[0]],cr=round(math.dist(*c),1))
    print(H,m['ew'],m['ns'],sum(len(r) for r in O[H.lower()]['r']),O[H.lower()]['c'],O[H.lower()]['cr'])
json.dump(O,open(F,'w'),separators=(',',':'))
