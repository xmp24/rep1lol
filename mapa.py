import json,numpy as np,cv2,shapely
from shapely.geometry import Polygon
W,H=1920,1080; L0=11
def pr(a): a=np.asarray(a,float); la=np.clip(a[...,1],-60,84); return np.stack([(a[...,0]-L0)/360*W,-1.25*np.log(np.tan(np.pi/4+.4*np.radians(la)))/(2*np.pi)*W],-1)
G=json.load(open('paises.json')); SALE=json.load(open('precios.json')); P,N=SALE['P'],SALE['N']
DUE={'_HK':'CN','HK':'CN','MO':'CN','_MO':'CN'}
N.update(US='USA',GB='UK',CD='DR Congo',CN='China',AE='UAE',CF='Central Africa',PG='Papua New Guinea',TL='Timor-Leste',MM='Myanmar',CZ='Czechia',KN='St Kitts',VC='St Vincent',VA='Vatican City',ST='São Tomé',FM='Micronesia',BA='Bosnia',KR='South Korea',KP='North Korea',CI='Ivory Coast',CV='Cape Verde',LA='Laos',BS='Bahamas',GM='Gambia',NL='Netherlands')
C={}
for k,g in G.items():
    if k=='AQ': continue
    ps=[]
    for p in g['p']:
        rs=[np.array(r) for r in p]; o=360 if rs[0][:,0].mean()<L0-180 else 0; ps.append([pr(r+[o,0]) for r in rs])
    ar=[abs(Polygon(r[0]).area) for r in ps]; m=int(np.argmax(ar)); A=ar[m]; q=Polygon(ps[m][0]).buffer(0); rp=shapely.maximum_inscribed_circle(q,.05) if q.area>0 else None
    c=np.array(rp.coords[0]) if rp is not None else ps[m][0].mean(0); r=rp.length if rp is not None else .1
    b=lambda r:(*r.min(0),*r.max(0)); lod=[]
    for tol in(.22,.05,.012,0):
        z=[]
        for i,p in enumerate(ps):
            if tol and ar[i]<tol*tol*1.2 and i!=m: continue
            z.append([i,[cv2.approxPolyDP(r.astype(np.float32)[:,None],tol,True)[:,0] if tol else r.astype(np.float32) for r in p]])
        lod.append([(i,[r for r in p if len(r)>2]) for i,p in z if len(p[0])>2])
    C[k]=dict(lod=lod,bb=[b(p[0]) for p in ps],big=[ar[i]>.12*A for i in range(len(ps))],m=m,c=c,r=r,mb=b(ps[m][0]),fb=b(np.concatenate([p[0] for p in ps])))
C['US']['fb']=C['US']['mb']; C['FR']['fb']=C['FR']['mb']
# dependencias: siguen a un país
DEP=dict(GL='DK',FK='GB',HK='CN',MO='CN',GI='GB',SX='NL',CW='NL',AW='NL',JE='GB',GG='GB',IM='GB',AX='FI',IO='GB',EH=None,xCypru='CY',_PR='US',_NC='FR',_PF='FR')
def due(k):
    if k in P: return k
    if k[0]=='_' : return DEP.get(k) or {'_GL':'DK','_HK':'CN','_MO':'CN','_FO':'DK','_FK':'GB','_GU':'US','_MP':'US','_AS':'US','_VI':'US','_AW':'NL','_CW':'NL','_SX':'NL','_BM':'GB','_KY':'GB','_TC':'GB','_VG':'GB','_AI':'GB','_MS':'GB','_GF':'FR','_GP':'FR','_MQ':'FR','_RE':'FR','_YT':'FR'}.get(k)
    return DEP.get(k) or ('CY' if k=='xCyprus' else None)
