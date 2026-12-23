import json,numpy as np
from shapely.geometry import shape
from shapely import contains_xy, prepare
from scipy.spatial import cKDTree
F=json.load(open('/mnt/attach/outputs/_archivo/dbl/ne/geojson/ne_10m_admin_0_countries.geojson'))['features']
G={f['properties']['ADM0_A3']:shape(f['geometry']) for f in F};N={f['properties']['ADM0_A3']:f['properties']['NAME_ES'] for f in F}
R=6371.0088
v=lambda lo,la:np.stack([np.cos(np.radians(la))*np.cos(np.radians(lo)),np.cos(np.radians(la))*np.sin(np.radians(lo)),np.sin(np.radians(la))],-1)
py=G['PRY'].segmentize(.002);b=np.array(py.exterior.coords if py.geom_type=='Polygon' else max(py.geoms,key=lambda g:g.area).exterior.coords)
T=cKDTree(v(b[:,0],b[:,1]))
def D(lo,la): d,i=T.query(v(np.asarray(lo,float),np.asarray(la,float)));return 2*R*np.arcsin(d/2),i
P={'Itaipú (presa)':(-54.589,-25.408),'Cataratas Iguazú':(-54.437,-25.695),'Clorinda':(-57.72,-25.29),'Posadas':(-55.90,-27.37),'Formosa':(-58.18,-26.18),'Corrientes':(-58.83,-27.47),'Campo Grande':(-54.62,-20.45),'Santa Cruz':(-63.18,-17.78),'Tarija':(-64.73,-21.53),'Sucre':(-65.26,-19.04),'La Paz':(-68.13,-16.5),'Salta':(-65.41,-24.79),'Tucumán':(-65.22,-26.82),'Córdoba':(-64.18,-31.42),'Rosario':(-60.64,-32.95),'Buenos Aires':(-58.38,-34.60),'Montevideo':(-56.16,-34.90),'Curitiba':(-49.27,-25.43),'São Paulo':(-46.63,-23.55),'Rio':(-43.2,-22.9),'Brasilia':(-47.88,-15.79),'Santiago':(-70.65,-33.45),'Antofagasta':(-70.4,-23.65),'Lima':(-77.04,-12.05),'Quito':(-78.47,-.18),'Bogotá':(-74.07,4.71),'Caracas':(-66.9,10.48),'Ushuaia':(-68.3,-54.8),'Panamá':(-79.52,8.98),'CDMX':(-99.13,19.43),'La Habana':(-82.37,23.11),'Miami':(-80.2,25.8),'NY':(-74,40.7),'Madrid':(-3.7,40.4),'Dakar':(-17.4,14.7),'París':(2.35,48.86),'Tijuana':(-117.04,32.5),'Moscú':(37.6,55.75),'Delhi':(77.2,28.6),'Pekín':(116.4,39.9),'Tokio':(139.7,35.7),'Taipéi':(121.56,25.03),'Yakarta':(106.8,-6.2),'Sídney':(151.2,-33.9),'Polo Sur':(0,-90),'Galápagos':(-90.3,-.74),'Bariloche':(-71.3,-41.13),'Uyuni':(-67.5,-20.1),'Machu Picchu':(-72.545,-13.163)}
import math
nt=lambda d: math.ceil(math.log2(d*1000+1))
for k,(o,a) in sorted(P.items(),key=lambda x:D(*x[1])[0]): d=D(o,a)[0]; print(f'{k:18s}{d:9.1f} km  noche {nt(d)}')
# costa
L=[f for f in F]
from shapely.ops import unary_union
sa=unary_union([G[c].buffer(1e-6) for c in 'BRA ARG URY CHL BOL PER PRY COL VEN ECU GUY SUR GUF'.split() if c in G]);m=max(sa.geoms,key=lambda g:g.area);c=np.array(m.exterior.coords);d,_=D(c[:,0],c[:,1])
at=c[:,0]>-60;pa=(c[:,0]<-66)&(c[:,1]<0)
for nm,s in(('Atlántico',at),('Pacífico',pa)): i=np.argmin(np.where(s,d,1e9));print(nm,round(d[i],1),c[i])
# areas por país
st=.25;lo,la=np.meshgrid(np.arange(-180+st/2,180,st),np.arange(-90+st/2,90,st));dd,_=D(lo.ravel(),la.ravel());dd=dd.reshape(lo.shape)
A=(R*math.radians(st))**2*np.cos(np.radians(la));ins=contains_xy(G['PRY'],lo,la);dd[ins]=0
C={};land=np.zeros(lo.shape,bool)
for k,g in G.items():
    x0,y0,x1,y1=g.bounds;i0,i1=max(0,int((y0+90)/st)-1),int((y1+90)/st)+2;j0,j1=max(0,int((x0+180)/st)-1),int((x1+180)/st)+2
    prepare(g);s=(slice(i0,i1),slice(j0,j1));mm=contains_xy(g,lo[s],la[s])
    if mm.any(): C[k]=(dd[s][mm],A[s][mm]);land[s]|=mm
nn=[n for n in range(1,26)]
for n in range(10,26):
    r=(2**n-1)/1000;t=A[(dd<=r)].sum();l=A[(dd<=r)&land].sum();full=[N[k] for k,(x,y) in C.items() if x.max()<=r and k!='PRY'];part={N[k]:round(100*y[x<=r].sum()/y.sum()) for k,(x,y) in C.items() if x.min()<=r and k!='PRY'}
    print(n,round(r,3),'km | total',round(t),'tierra',round(l),'| enteros',len(full),(full if n<22 else full[-3:]),'|',(part if n<21 else len(part)))
print('max dist',dd.max(),lo.ravel()[dd.argmax()],la.ravel()[dd.argmax()]);q=(dd>(2**24-1)/1000);print('libres tras N24:',[ (N[k],round(100*y[x>16777].sum()/y.sum())) for k,(x,y) in C.items() if (x>16777).any()])
print('libres N23',len([1 for k,(x,y) in C.items() if (x<=8388).sum()==0]), [N[k] for k,(x,y) in C.items() if x.max()<=8388 and x.max()>5500][:60])
