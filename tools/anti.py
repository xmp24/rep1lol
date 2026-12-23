# antípodas exactas con Natural Earth 10m. anti(lat,lon) -> (país o None, distancia km a tierra, tierra más cercana)
import json,math,sys,warnings;warnings.filterwarnings('ignore')
from shapely.geometry import shape,Point
from shapely.ops import unary_union,transform,nearest_points
from shapely.affinity import translate
from shapely.strtree import STRtree
F=json.load(open('/home/claude/ag/tmp/ne10.json'))['features']
P=[]
for f in F:
    g=shape(f['geometry']).buffer(0);n=f['properties']['ADMIN']
    for q in (g.geoms if hasattr(g,'geoms') else [g]): P.append((n,q))
C={};[C.setdefault(n,[]).append(q) for n,q in P]
def hv(a,b,c,d):
    a,b,c,d=map(math.radians,(a,b,c,d));return 2*6371.0*math.asin(math.sqrt(math.sin((c-a)/2)**2+math.cos(a)*math.cos(c)*math.sin((d-b)/2)**2))
W=lambda x:(x+180)%360-180
def anti(la,lo): return -la,W(lo+180)
T=STRtree([q for _,q in P])
def en(la,lo):
    p=Point(lo,la);h=[P[i][0] for i in T.query(p) if P[i][1].contains(p)];return h[0] if h else None
def cerca(la,lo,k=3):
    R=[];co=math.cos(math.radians(la))
    for n,q in P:
        if q.distance(Point(lo,la))>25/co and q.distance(Point(lo-360 if lo>0 else lo+360,la))>25/co: continue
        for dx in (0,-360,360):
            if q.distance(Point(lo-dx,la))>25/co: continue
            s=transform(lambda x,y,z=None:(x*co,y),q);a=nearest_points(s,Point((lo-dx)*co,la))[0];R.append((round(hv(la,lo,a.y,a.x/co)),n,round(a.y,2),round(a.x/co,2)))
    R.sort();o=[];v=set()
    for r in R:
        if (r[1],round(r[2]/3)) in v: continue
        v.add((r[1],round(r[2]/3)));o.append(r)
    return o[:k]
if __name__=='__main__':
    N={'Mexico':1,'Colombia':1,'Brazil':1,'Venezuela':1,'Ecuador':1,'Bolivia':1,'Guatemala':1,'Dominican Republic':1,'Cuba':1,'Honduras':1,'Paraguay':1,'Uruguay':1,'El Salvador':1,'Nicaragua':1,'Costa Rica':1,'Panama':1}
    ANT=[(n,transform(lambda x,y,z=None:(x+180,-y),q)) for n,q in P]
    ANT+=[(n,translate(q,-360)) for n,q in ANT];TA=STRtree([q for _,q in ANT])
    R2=6371.0**2
    def ar(g): # área esférica aproximada
        if g.is_empty: return 0
        c=g.centroid.y;return g.area*(math.pi/180)**2*R2*math.cos(math.radians(c))
    for n in N:
        tot=sum(ar(q) for q in C[n]);d={}
        for q in C[n]:
            for i in TA.query(q):
                x=ANT[i][1].intersection(q)
                if x.area>0:
                    e=d.setdefault(ANT[i][0],[0,None,0]);e[0]+=ar(x)
                    for y in (x.geoms if hasattr(x,'geoms') else [x]):
                        if y.area>e[2] and y.geom_type=='Polygon': e[2]=y.area;r=y.representative_point();e[1]=(round(r.y,2),round(r.x,2))
        print(n,round(tot),'tierra %.1f%%'%(100*sum(v[0] for v in d.values())/tot),{k:(round(100*v[0]/tot,2),round(v[0]),v[1]) for k,v in sorted(d.items(),key=lambda z:-z[1][0])})
