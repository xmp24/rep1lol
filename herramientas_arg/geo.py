import json,math,numpy as np
from shapely.geometry import shape,Polygon,MultiPolygon,Point
from shapely.ops import polylabel
from guion import A
R='/home/claude/r1/src/'; O=json.load(open(R+'emx_geo.json'))
F={f['properties']['iso_3166_2']:f for f in json.load(open('/home/claude/adm1.json'))['features'] if f['properties']['adm0_a3']=='ARG'}
RT=6371.0088;D=math.pi/180
def proj(lo,la,lo0,la0):
    a,b=la*D,la0*D;dl=(lo-lo0)*D
    k=math.sqrt(2/(1+math.sin(b)*math.sin(a)+math.cos(b)*math.cos(a)*math.cos(dl)))
    return RT*k*math.cos(a)*math.sin(dl),-RT*k*(math.cos(b)*math.sin(a)-math.sin(b)*math.cos(a)*math.cos(dl))
ST={}
for c,(n,iso,ar) in A.items():
    g=shape(F[iso]['geometry']); ps=list(g.geoms) if g.geom_type=='MultiPolygon' else [g]; ps.sort(key=lambda p:-p.area)
    ps=[p for p in ps if p.area>ps[0].area*.004]
    lo0,la0=ps[0].centroid.x,ps[0].centroid.y
    def cv(p): return Polygon([proj(x,y,lo0,la0) for x,y in p.exterior.coords])
    Q=[cv(p) for p in ps]; b=MultiPolygon(Q).bounds; cx,cy=(b[0]+b[2])/2,(b[1]+b[3])/2
    # centro geografico del recuadro
    lo,la=lo0,la0
    for _ in range(30):
        x,y=proj(lo,la,lo0,la0); la-=(cy-y)/111.2; lo+=(cx-x)/(111.2*math.cos(la*D))
    lo0,la0=lo,la; Q=[cv(p) for p in ps]; b=MultiPolygon(Q).bounds; w,h=b[2]-b[0],b[3]-b[1]; tol=max(w,h)/500
    dx,dy=(b[0]+b[2])/2,(b[1]+b[3])/2
    area=sum(q.area for q in Q)
    pl=polylabel(max(Q,key=lambda q:q.area),tol); r=pl.distance(max(Q,key=lambda q:q.area).exterior)
    k=math.sqrt(ar/area)  # mismo km2 que el dato oficial
    P=[[[round((x-dx)*k,2),round((y-dy)*k,2)] for x,y in q.simplify(tol).exterior.coords[:-1]] for q in Q]
    # geo para el mapa de casa (sentido horario para d3)
    gg=[]
    for p in ps:
        e=list(p.simplify(.004 if c=='cab' else .015).exterior.coords)
        if Polygon(e).exterior.is_ccw: e=e[::-1]
        gg.append([[round(x,4),round(y,4)] for x,y in e])
    from shapely.geometry import box
    big=max(Q,key=lambda q:q.area);tp=big.intersection(box(pl.x-r*.35,-9e3,pl.x+r*.35,9e3)).bounds[1]
    ST[c]=dict(tp=round((tp-dy)*k,1),n=n,a=ar,c=[round(lo0,4),round(la0,4)],w=round(w*k,1),h=round(h*k,1),f=[round((pl.x-dx)*k,1),round((pl.y-dy)*k,1),round(r*k,1)],p=P,g=gg)
    print(c,n,ST[c]['c'],ST[c]['w'],ST[c]['h'],ST[c]['f'],'k',round(k,3),len(P[0]))
json.dump(dict(P=O['P'],ST=ST),open(R+'arg_geo.json','w'),ensure_ascii=False,separators=(',',':'))
