import json,math,numpy as np
from shapely.geometry import Polygon,MultiPolygon,box
from shapely.ops import unary_union
from shapely import affinity
M={c['c']:c for c in json.load(open('/home/claude/usa2/mapa.json'))}
def g(c,bb=None):
    P=[]
    for r in M[c]['R']:
        q=[(r[i],r[i+1]) for i in range(0,len(r),2)]
        if len(q)>3:
            p=Polygon(q).buffer(0)
            if bb is not None:p=p.intersection(bb)
            if p.area>.3:P.append(p)
    return unary_union(P)
my=lambda l:math.log(math.tan(math.pi/4+l*math.pi/360))*180/math.pi
B=box(-13,-80,30,-20);C={c:g(c,B) for c in['pt','es','fr','gb','ie','ma','be','nl']};E=unary_union(list(C.values())+[g('dz',B)])
U=g('us').simplify(.03);UX,UY=-96,-my(39)
def put(dx,dy,a):return affinity.translate(affinity.rotate(U,math.degrees(a),origin=(UX,UY)),dx,dy)
CN={c:C[c].boundary.simplify(.05) for c in C}
def sc(dx,dy,a,full=False):
    u=put(dx,dy,a);ov=u.intersection(E).area;ub=u.boundary
    L={c:ub.intersection(C[c].buffer(.45)).length for c in C}
    s=sum(min(v,4) for v in L.values())+2.2*sum(v>.8 for v in L.values())-ov*1.6
    return (s,ov,L) if full else s
rng=np.random.default_rng(1);best=[]
for _ in range(2600):
    p=(rng.uniform(50,70),rng.uniform(-14,10),rng.uniform(-.7,.7));best.append((sc(*p),p))
best.sort(reverse=True);res=[]
for s,p in best[:14]:
    st=np.array([1.2,1.2,.07])
    for k in range(260):
        q=tuple(np.array(p)+rng.normal(size=3)*st);z=sc(*q)
        if z>s:s,p=z,q
        st*=.985
    res.append((s,p))
res.sort(reverse=True)
for s,p in res[:7]:
    _,ov,L=sc(*p,full=True);print(round(s,1),[round(v,3) for v in p],'solape',round(ov,2),{k:round(v,1) for k,v in L.items() if v>.3})
