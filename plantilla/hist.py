"""Pasa las fronteras históricas (Atlas of Historical County Boundaries, Newberry Library) a datos/hist.pkl"""
import rdata,warnings,pickle,numpy as np;warnings.filterwarnings('ignore')
from shapely.geometry import Polygon,MultiPolygon
d=rdata.conversion.convert(rdata.parser.parse_file('/home/claude/n1/src/states_historical_hires.rda'))['states_historical_hires']
def g2(o):
    P=[]
    for pol in o:
        R=[np.asarray(r,float).reshape(-1,2) if np.asarray(r).ndim==2 else np.asarray(r,float).reshape(2,-1).T for r in pol]
        p=Polygon(R[0][:,:2],[r[:,:2] for r in R[1:]]).buffer(0);P.append(p)
    return P
def fe(v):
    import datetime
    try:
        x=float(v);q=datetime.date(1970,1,1)+datetime.timedelta(days=int(x));return q.year*10000+q.month*100+q.day
    except Exception:return int(str(v).replace('-','')[:8])
L=[]
for _,r in d.iterrows():
    try:
        ge=r.geometry;q=ge if isinstance(ge,(list,tuple)) else list(ge)
        # POLYGON: lista de anillos; MULTIPOLYGON: lista de listas
        q=q if isinstance(q[0],(list,tuple)) else [q]
        ps=g2(q)
    except Exception as e:print('mal',r['name'],e);continue
    L.append(dict(n=r['full_name'],id=r['id'],tipo=r['terr_type'],a=fe(r.start_date),b=fe(r.end_date),area=r.area_sqmi,g=[p for p in ps if not p.is_empty],cam=str(r.change)[:200]))
pickle.dump(L,open('datos/hist.pkl','wb'));print(len(L));print(sorted({x['tipo'] for x in L}))
for f in(17760704,17900802,18030501,18210301,18480301,18610101,18900101,19590901):
    V=[x for x in L if x['a']<=f<=x['b']];print(f,len([x for x in V if x['tipo']=='State']),[(x['n'],x['tipo']) for x in V if x['tipo']!='State'])
