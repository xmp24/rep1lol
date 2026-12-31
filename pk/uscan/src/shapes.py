"""Layer 1 SHAPES: geometry in world km -> cached rings and antialiased plate rasters.
poly(name,tol=.7,min_area=None,holes=True) -> list of Nx2 float32 rings (open, first point not repeated).
    Outer rings have shoelace(x,y)>0, lake holes <0 (y points SOUTH), so on screen the outside of a wall is always on the same hand.
    cv2.fillPoly with ALL the rings in one call leaves the holes open (even-odd). Rings are sorted by |area|, biggest first.
mask(plate,name) / borders(plate,kind) / rivers(plate) -> uint8 read-only memmaps, 255 = inside.
Rebuild:  python3 src/shapes.py [--force]
"""
import numpy as np, cv2, json, os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import ROOT,PLATES,plate_size,ll2w
NAMES=('canada','usa','usa_lower48','usa_1812','bna_1812','land','lakes','continent')
C=ROOT+'/work/cache'; TOLS=(.7,3.,8.); MINA={.7:4.,3.:150.,8.:1500.}
_r={}; _m={}
def _shoe(r): x,y=r[:,0].astype(float),r[:,1].astype(float); return .5*float(np.sum(x*np.roll(y,-1)-np.roll(x,-1)*y))
def _load(key):
    if key not in _r:
        with np.load(f'{C}/shp_{key}.npz') as z: _r[key]=[a for a in np.split(z['p'],z['i'])]
    return _r[key]
def poly(name,tol=.7,min_area=None,holes=True):
    """tol km: snapped down to the nearest cached level (0.7 / 3 / 8). min_area km2 drops small islands AND small lakes (default 4 / 150 / 1500)."""
    if name not in NAMES: raise KeyError(f'{name}: choose from {NAMES}')
    t=max([q for q in TOLS if q<=tol+1e-6] or [TOLS[0]]); a=MINA[t] if min_area is None else min_area
    k=('sel',name,t,a,holes)
    if k not in _r: _r[k]=[r for r in _load(f'{name}_{t:g}') if abs(s:=_shoe(r))>=a and (holes or s>0)]
    return _r[k]
def border_lines(kind='today'):
    """polylines (Nx2 km). kind: 'today' (countries), 'states', 'old' (1812 inland borders), 'usa_canada' (today, one front line), 'old_front' (USA 1812 / British), 'coast' (continent)."""
    return _load('line_'+kind)
def _ras(key):
    if key not in _m: _m[key]=np.load(f'{C}/{key}.npy',mmap_mode='r')
    return _m[key]
def mask(plate,name): return np.asarray(_ras(f'mask_{plate}_{name}'))
def borders(plate,kind='today'):
    """'today': country lines 255 + states/provinces ~95. 'old': 1812 inland borders. Half strength where they cross a lake."""
    return np.asarray(_ras(f'border_{plate}_{kind}'))
def rivers(plate): return np.asarray(_ras(f'river_{plate}'))

# ---------------------------------------------------------------- build
def _build():
    import shapely as S
    from shapely.geometry import shape,Polygon,LineString,box
    from shapely.ops import unary_union,linemerge
    os.makedirs(C,exist_ok=True); D=ROOT+'/data/ne_10m_'
    rd=lambda f:json.load(open(D+f+'.json'))['features']
    VIEW=box(-6300,-4600,6300,4600)
    def proj(g):
        g=S.segmentize(g,.1); g=S.transform(g,lambda p:np.stack(ll2w(p[:,0],p[:,1]),1)); return g
    fix=lambda g:S.make_valid(g) if not g.is_valid else g
    def polys(g): return [p for p in S.get_parts(S.get_parts(g) if g.geom_type=='GeometryCollection' else g) if p.geom_type=='Polygon']
    def P(g): return unary_union([fix(p) for p in polys(fix(proj(g)))])
    log=lambda *a:print(*a,flush=True)
    st={}
    for f in rd('admin_1_states_provinces'):
        p=f['properties']
        if p['adm0_a3'] in('USA','CAN') and p['name']!='Hawaii': st[p['name']]=(p['adm0_a3'],fix(shape(f['geometry'])))
    log('states',len(st))
    lk=[(shape(f['geometry']),f['properties']) for f in rd('lakes')]
    lk=[(P(g),p) for g,p in lk if -172<g.centroid.x<-50 and g.centroid.y>7]
    lakes=unary_union([g for g,p in lk if g.area>25]).intersection(VIEW); biglk=unary_union([g for g,p in lk if g.area>250])
    log('lakes')
    sp={k:P(v[1]) for k,v in st.items()}
    close=lambda g:g.buffer(.06,join_style='mitre').buffer(-.06,join_style='mitre')
    U=lambda ks:close(unary_union([sp[k] for k in ks]))
    can=U([k for k in st if st[k][0]=='CAN']); usa=U([k for k in st if st[k][0]=='USA']); l48=U([k for k in st if st[k][0]=='USA' and k!='Alaska'])
    # --- 1812
    WEST=['Washington','Oregon','California','Nevada','Idaho','Utah','Arizona','New Mexico','Texas','Alaska','Florida','Montana','Wyoming','Colorado','Oklahoma']
    ll=lambda pts:P(Polygon(pts))
    # continental divide (Montana -> Colorado), then the Arkansas river and the 100th meridian
    div=[(-114.1,49.2),(-113.4,48.4),(-112.9,47.6),(-112.4,46.6),(-113.0,45.9),(-113.9,45.65),(-113.0,44.6),(-111.6,44.6),(-110.7,44.3),(-110.0,43.4),(-108.9,42.5),(-107.4,41.6),(-106.8,40.7),(-105.8,40.3),(-106.0,39.5),(-106.4,39.1),(-105.9,38.5),(-105.0,38.3),(-104.0,38.1),(-102.8,38.1),(-101.6,37.95),(-100.6,37.75),(-100.0,37.7)]
    lou=ll(div+[(-100.0,33.0),(-90,33.0),(-90,50),(-114.1,50)])
    u12=U([k for k in st if st[k][0]=='USA' and k not in WEST])
    ks=sp['Kansas'].intersection(lou); u12=unary_union([u12.difference(sp['Kansas']),ks]+[sp[k].intersection(lou) for k in('Montana','Wyoming','Colorado','Oklahoma')]); u12=close(u12)
    # Upper + Lower Canada: north edge = height of land towards Hudson Bay
    hol=[(-91.0,47.0),(-91.0,48.1),(-90.7,48.7),(-90.2,49.5),(-90.0,50.4),(-88.9,51.0),(-87.6,50.6),(-86.6,50.0),(-85.4,49.4),(-84.2,48.7),(-83.0,48.0),(-81.8,47.8),(-80.6,48.0),(-79.5,48.3),(-78.2,48.2),(-76.8,48.5),(-75.6,49.1),(-74.6,49.8),(-73.4,50.7),(-71.8,51.6),(-70.2,52.0),(-68.4,52.0),(-66.6,52.2),(-64.6,51.9),(-62.6,51.95),(-60.5,51.95),(-57.0,51.95)]
    c=np.array(hol[1:]); s=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]; q=np.linspace(0,s[-1],700); rng=np.random.default_rng(4)
    w=[np.interp(q,s,c[:,i]) for i in(0,1)]
    for i in(0,1):  # river-basin like wiggle, no ruler-straight cut
        for lam,a in((1.3,.10),(.5,.05),(.2,.022)): 
            n=int(s[-1]/lam)+2; w[i]=w[i]+a*np.interp(q,np.linspace(0,s[-1],n),rng.normal(size=n))
    up=ll([hol[0]]+list(zip(*w))+[(-57,44),(-68,40),(-91,40)])
    nf=unary_union([p for p in polys(sp['Newfoundland and Labrador']) if p.centroid.distance(S.Point(*ll2w(-56.2,48.7)))<390 and p.intersection(S.Point(*ll2w(-60.5,53.5)).buffer(60)).is_empty])
    nf=nf.difference(ll([(-59,51.4),(-57.5,51.38),(-56.6,51.62),(-55.9,51.85),(-55,52.2),(-55,54),(-60,54)]))
    b12=close(unary_union([U(['Ontario','Québec']).intersection(up),sp['New Brunswick'],sp['Nova Scotia'],sp['Prince Edward Island'],nf]))
    log('1812')
    landp=[]
    for f in rd('land'):
        for p in S.get_parts(fix(shape(f['geometry']))):
            if p.geom_type!='Polygon' or p.bounds[3]<-20: continue
            landp.append(P(p).buffer(.05))
    land=fix(unary_union(landp)).intersection(VIEW)
    A3={'MEX','GTM','BLZ','HND','SLV','NIC','CRI','PAN'}; ctry={}
    for f in rd('admin_0_countries'):
        p=f['properties']; g=shape(f['geometry']); b=g.bounds
        if b[1]>5 and (p['ADM0_A3'] in A3): ctry[p['ADM0_A3']]=P(g)
    cont=close(unary_union([can,usa]+list(ctry.values())).buffer(.1)).intersection(VIEW)
    raw=dict(canada=can,usa=usa,usa_lower48=l48,usa_1812=u12,bna_1812=b12)
    geo={k:v.intersection(VIEW).difference(lakes) for k,v in raw.items()}; geo.update(land=land.difference(lakes),lakes=lakes,continent=cont)
    log('geo',{k:round(sum(p.area for p in polys(g))/1e6,3) for k,g in geo.items()})
    def save(key,rs):
        rs=[np.asarray(r,np.float32) for r in rs]; np.savez(f'{C}/shp_{key}.npz',p=np.concatenate(rs),i=np.cumsum([len(r) for r in rs])[:-1])
    def rings(g,a=0):
        o=[]
        for p in polys(g):
            for j,r in enumerate([p.exterior,*p.interiors]):
                c=np.asarray(r.coords)[:-1]; A=_shoe(c)
                if len(c)<3 or abs(A)<a: continue
                o.append((abs(A),c if (A>0)==(j==0) else c[::-1]))
        return [c for _,c in sorted(o,key=lambda q:-q[0])]
    for k,g in geo.items():
        for t in TOLS: save(f'{k}_{t:g}',rings(S.simplify(g,t),1.))
    # --- lines
    coast=land.boundary
    def lines(g):
        g=linemerge([l for l in S.get_parts(g) if l.geom_type=='LineString' and l.length>0]) if g.geom_type!='LineString' else g
        return [l for l in S.get_parts(g) if l.length>3]
    shared=lambda a,b:a.boundary.intersection(b.buffer(.3))
    nocoast=coast.buffer(1.5)
    L={}
    L['usa_canada']=lines(shared(usa,can))
    pairs=[('MEX','GTM'),('MEX','BLZ'),('GTM','BLZ'),('GTM','HND'),('GTM','SLV'),('HND','SLV'),('HND','NIC'),('NIC','CRI'),('CRI','PAN')]
    L['today']=L['usa_canada']+lines(shared(l48,ctry['MEX']))+[l for a,b in pairs for l in lines(shared(ctry[a],ctry[b]))]
    L['states']=lines(unary_union([sp[k].boundary for k in sp]).difference(unary_union([can.boundary,usa.boundary]).buffer(.4)))
    L['old_front']=lines(shared(u12,b12))
    L['old']=lines(unary_union([u12.boundary.difference(nocoast),b12.boundary.difference(nocoast).difference(u12.buffer(.5))]))
    L['coast']=[S.LineString(np.r_[r,r[:1]]) for r in rings(S.simplify(cont,.7),30)]
    for k,v in L.items(): save('line_'+k,[np.asarray(S.simplify(l,.4).coords) for l in v])
    log('lines',{k:len(v) for k,v in L.items()})
    def raster(plate,rs,out,gain=None,ss=4):
        w,h=plate_size(plate); x0,y0,_,_,k=PLATES[plate]; res=np.zeros((h,w),np.uint8)
        rs=[(np.asarray(r,np.float64)-(x0,y0))/k*ss-.5 for r in rs]; bb=[(r[:,1].min(),r[:,1].max()) for r in rs]; B=512
        for y in range(0,h,B):
            hh=min(B,h-y); t=np.zeros((hh*ss,w*ss),np.uint8); off=y*ss
            sel=[np.round((r-(0,off))*16).astype(np.int32) for r,b in zip(rs,bb) if b[1]>=off-2 and b[0]<=off+hh*ss+2]
            if sel: cv2.fillPoly(t,sel,255,shift=4)
            res[y:y+hh]=cv2.resize(t,(w,hh),interpolation=cv2.INTER_AREA)
        if out: np.save(f'{C}/{out}.npy',res)
        return res
    rv=[(shape(f['geometry']),f['properties']) for f in rd('rivers_lake_centerlines') if f['geometry']]
    rv=[(proj(g),p) for g,p in rv if g.length>0 and g.bounds[0]<-50 and g.bounds[2]>-170 and g.bounds[3]>7]
    for plate in PLATES:
        x0,y0,x1,y1,k=PLATES[plate]; bx=box(x0-30,y0-30,x1+30,y1+30)
        for n,g in geo.items(): raster(plate,rings(S.simplify(g.intersection(bx),k*.2)),f'mask_{plate}_{n}')
        log('masks',plate); lm=np.load(f'{C}/mask_{plate}_lakes.npy')
        fat=dict(full=(6.,2.6,1.1),east=(3.0,1.3,.55))[plate]
        rl=lambda ls,wd:raster(plate,rings(unary_union([S.simplify(l,k*.3) for l in ls if l.intersects(bx)]).buffer(wd/2).intersection(bx)),None)
        co,sa,ol=rl(L['today'],fat[0]),rl(L['states'],fat[1]),rl(L['old'],fat[0]); dim=1-.5*(lm/255.).astype(np.float32)
        np.save(f'{C}/border_{plate}_today.npy',(np.maximum(co,sa*.37)*dim).astype(np.uint8)); np.save(f'{C}/border_{plate}_old.npy',(ol*dim).astype(np.uint8)); del dim
        rb=[]
        for g,p in rv:
            if p.get('featurecla')=='Lake Centerline' or not g.intersects(bx): continue
            sr=p.get('scalerank',9); 
            if plate=='full' and sr>7: continue
            rb.append(S.simplify(g,k*.3).buffer(fat[2]*(.55+2.2*max(0,1-sr/9)**1.3)/2+k*.12))
        r=raster(plate,rings(unary_union(rb).intersection(bx)),None); r=(r*(1-lm/255.)*(np.load(f'{C}/mask_{plate}_land.npy')/255.)).astype(np.uint8)
        np.save(f'{C}/river_{plate}.npy',r); log('lines',plate)
    open(C+'/shapes.ok','w').write('1')
if not os.path.exists(C+'/shapes.ok') and __name__!='__main__':
    raise RuntimeError('run: python3 src/shapes.py  (builds work/cache, a few minutes)')
if __name__=='__main__':
    if '--force' in sys.argv or not os.path.exists(C+'/shapes.ok'): _build()
    print('shapes cache ready')
