import json,numpy as np,cv2,shapely
from shapely.geometry import Polygon
W,H=1920,1080; L0=11
def pr(a): a=np.asarray(a,float); la=np.clip(a[...,1],-60,84); return np.stack([(a[...,0]-L0)/360*W,-1.25*np.log(np.tan(np.pi/4+.4*np.radians(la)))/(2*np.pi)*W],-1)
G=json.load(open('paises.json')); _V=[[12.4457,41.9017],[12.4468,41.9023],[12.4475,41.9035],[12.4490,41.9044],[12.4497,41.9062],[12.4505,41.9068],[12.4531,41.9074],[12.4543,41.9071],[12.4546,41.9058],[12.4575,41.9040],[12.4584,41.9028],[12.4580,41.9014],[12.4560,41.9012],[12.4550,41.9016],[12.4535,41.9008],[12.4510,41.9003],[12.4490,41.9001],[12.4470,41.9002],[12.4458,41.9008]]; G['VA']['p']=[[_V]]
for _p in G['IT']['p']: _p[1:]=[_V if abs(r[0][0]-12.45)<.02 and abs(r[0][1]-41.9)<.02 else r for r in _p[1:]]
SALE=json.load(open('precios.json')); P,N=SALE['P'],SALE['N']
DUE={'_HK':'CN','HK':'CN','MO':'CN','_MO':'CN'}
N.update(US='USA',GB='UK',CD='DR Congo',CN='China',AE='UAE',CF='Central Africa',PG='Papua New Guinea',TL='Timor-Leste',MM='Myanmar',CZ='Czechia',KN='St Kitts',VC='St Vincent',VA='Vatican City',ST='São Tomé',FM='Micronesia',BA='Bosnia',KR='South Korea',KP='North Korea',CI='Ivory Coast',CV='Cape Verde',LA='Laos',BS='Bahamas',GM='Gambia',NL='Netherlands')
C={}
for k,g in G.items():
    if k=='AQ': continue
    ps=[]
    for p in g['p']:
        rs=[np.array(r) for r in p]; o=360 if rs[0][:,0].mean()<L0-180 else 0; ps.append([pr(r+[o,0]) for r in rs])
    ar=[abs(Polygon(r[0]).area) for r in ps]; m=int(np.argmax(ar)); A=ar[m]; q=Polygon(ps[m][0]).buffer(0); rp=shapely.maximum_inscribed_circle(q,min(.05,max(1e-4,A**.5*.02))) if q.area>0 else None
    c=np.array(rp.coords[0]) if rp is not None else ps[m][0].mean(0); r=rp.length if rp is not None else .1
    b=lambda r:(*r.min(0),*r.max(0)); lod=[]
    for tol in(.22,.05,.012,0):
        z=[]
        for i,p in enumerate(ps):
            if tol and ar[i]<tol*tol*1.2 and i!=m: continue
            z.append([i,[cv2.approxPolyDP(r.astype(np.float32)[:,None],tol,True)[:,0] if tol else r.astype(np.float32) for r in p]])
        lod.append([(i,[r for r in p if len(r)>2]) for i,p in z if len(p[0])>2])
    C[k]=dict(lod=lod,bb=[b(p[0]) for p in ps],big=[ar[i]>.12*A for i in range(len(ps))],m=m,c=c,r=r,mb=b(ps[m][0]),fb=b(np.concatenate([p[0] for p in ps])))
for _q in C.values(): _q['fb0']=_q['fb']
C['FR']['big']=[True if (b[2]-b[0])>9 or i==C['FR']['m'] else C['FR']['big'][i] for i,b in enumerate(C['FR']['bb'])]
C['US']['fb']=C['US']['mb']; C['FR']['fb']=C['FR']['mb']
# dependencias: siguen a un país
DEP=dict(GL='DK',FK='GB',HK='CN',MO='CN',GI='GB',SX='NL',CW='NL',AW='NL',JE='GB',GG='GB',IM='GB',AX='FI',IO='GB',EH=None,xCypru='CY',_PR='US',_NC='FR',_PF='FR')
def due(k):
    if k in('_MF','_BL','_PM','_WF'): return 'FR'
    if k in('_CK','_NU'): return 'NZ'
    if k=='EH': return None
    if k in P: return k
    if k[0]=='_' : return DEP.get(k) or {'_GL':'DK','_HK':'CN','_MO':'CN','_FO':'DK','_FK':'GB','_GU':'US','_MP':'US','_AS':'US','_VI':'US','_AW':'NL','_CW':'NL','_SX':'NL','_BM':'GB','_KY':'GB','_TC':'GB','_VG':'GB','_AI':'GB','_MS':'GB','_GF':'FR','_GP':'FR','_MQ':'FR','_RE':'FR','_YT':'FR'}.get(k)
    return DEP.get(k) or ('CY' if k=='xCyprus' else None)
