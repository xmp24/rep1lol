# geometria proyectada (LAEA, km, y hacia abajo) para dos proyecciones: P (Paraguay) y L (LATAM)
import json,math,numpy as np,shapely
from shapely.geometry import shape,box,Polygon,MultiPolygon
from shapely.ops import transform
F=json.load(open('/mnt/attach/outputs/_archivo/dbl/ne/geojson/ne_10m_admin_0_countries.geojson'))['features']
RT=6371.0088
def laea(O,A):
    f0=math.radians(A)
    def f(lo,la,z=None):
        l=np.radians(np.asarray(lo)-O);p=np.radians(np.asarray(la));d=1+math.sin(f0)*np.sin(p)+math.cos(f0)*np.cos(p)*np.cos(l);k=np.sqrt(2/np.maximum(d,.02))*RT
        return k*np.cos(p)*np.sin(l),-k*(math.cos(f0)*np.sin(p)-math.sin(f0)*np.cos(p)*np.cos(l))
    return f
CAP=(180-100) 
for nm,(O,A) in {'P':(-60,-20),'L':(-80,-2)}.items():
    f=laea(O,A);out={}
    names=[];geoms=[]
    def cosd(lo,la): return math.sin(math.radians(A))*np.sin(np.radians(la))+math.cos(math.radians(A))*np.cos(np.radians(la))*np.cos(np.radians(lo-O))
    for x in F:
        g=shape(x['geometry']);ps=[]
        for p in getattr(g,'geoms',[g]):
            p=p.segmentize(1.);c=np.array(p.exterior.coords)
            if cosd(c[:,0],c[:,1]).min()<math.cos(math.radians(125)): continue
            q=transform(f,p).buffer(0)
            if q.area>30 or x['properties']['ADM0_A3'] in('BRB','GRD','LCA','VCT','ATG','KNA','DMA','TTO','MLT'): ps+=[r for r in getattr(q,'geoms',[q])]
        if ps: names.append(x['properties']['ADM0_A3']);geoms.append(MultiPolygon(ps))
    near=[i for i,g in enumerate(geoms) if g.distance(shapely.Point(0,0))<7000]
    S=list(shapely.coverage_simplify(geoms,1.3))
    for i,k in enumerate(names):
        g=S[i];g=g if g.area>0 else geoms[i];r=[]
        for p in getattr(g,'geoms',[g]):
            if p.is_empty: continue
            r.append([[[round(a,1),round(b,1)] for a,b in h.coords] for h in [p.exterior]+[h for h in p.interiors if Polygon(h).area>40]])
        r.sort(key=lambda h:-Polygon(h[0]).area);big=Polygon(r[0][0]);c=shapely.maximum_inscribed_circle(big,tolerance=5);cx,cy=c.coords[0];rad=c.length
        out[k]=dict(p=r,c=[round(cx,1),round(cy,1)],r=round(rad,1),b=[round(v,1) for v in big.bounds])
    json.dump(dict(O=O,A=A,c=out),open(f'data/geo_{nm}.json','w'),separators=(',',':'));print(nm,len(out),sum(len(h) for c in out.values() for p in c['p'] for h in p))
# Paraguay fino
P=[x for x in F if x['properties']['ADM0_A3'] in('PRY','ARG','BRA','BOL')];f=laea(-60,-20);o={}
bx=box(-66,-30,-51,-17)
for x in P:
    g=transform(f,shape(x['geometry']).intersection(bx)).simplify(.15);o[x['properties']['ADM0_A3']]=[[[round(a,2),round(b,2)] for a,b in p.exterior.coords] for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon']
json.dump(o,open('data/geo_fino.json','w'),separators=(',',':'))
# mundo para el globo (lon/lat, simplificado)
W=[]
S=shapely.coverage_simplify([shape(x['geometry']) for x in F],.12)
for x,g in zip(F,S): W.append(dict(type='Feature',id=x['properties']['ADM0_A3'],properties={},geometry=json.loads(shapely.to_geojson(shapely.set_precision(g,.01)))))
json.dump(dict(type='FeatureCollection',features=W),open('data/globo.json','w'),separators=(',',':'))
json.dump({x['properties']['ADM0_A3']:[x['properties']['ISO_A2_EH'].lower(),x['properties']['NAME_ES']] for x in F},open('data/iso.json','w'),ensure_ascii=False)
