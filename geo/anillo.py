# anillo.py IN PK CN ... -> datos del short "rodear" para cualquier país: sp/src/shorts/rod_<cod>.json + mapa sp/public/shorts/rod_<cod>/{region,fondo}.jpg
# Anillo: contorno de la masa principal (LAEA centrada en el país), cierre de bahías CL, separación GAP y suavizado SM (mismos valores que el vídeo largo: 330/70/60 km en India), escalados por tamaño.
import json,math,sys,subprocess,os,numpy as np
from shapely.geometry import shape,MultiPolygon,Polygon
from shapely.ops import unary_union
from shapely import transform as tf
W='/home/claude/p130';H=sys.argv[1];OT=sys.argv[2:]
G=json.load(open('/mnt/attach/outputs/_archivo/dbl/ne/geojson/ne_10m_admin_0_countries.geojson'))
ps=[]
for f in G['features']:
    if f['properties']['ISO_A2_EH']==H and f['properties']['TYPE'] not in('Dependency','Lease'):
        g=shape(f['geometry']);ps+=list(g.geoms) if isinstance(g,MultiPolygon) else [g]
del G
M=json.load(open(W+'/geo/medidas.json'))[H];lo,la=M['lo'],M['la']
def lae(a):
    r=np.radians;l,f,f0=r(a[:,0]-lo),r(a[:,1]),math.radians(la);q=np.sqrt(2/np.maximum(.02,1+math.sin(f0)*np.sin(f)+math.cos(f0)*np.cos(f)*np.cos(l)))*6371
    return np.c_[q*np.cos(f)*np.sin(l),-q*(math.cos(f0)*np.sin(f)-math.sin(f0)*np.cos(f)*np.cos(l))]
main=max(ps,key=lambda q:q.area)
if H=='RU': ps=[q for q in ps if q.centroid.x>0]
km=[tf(q,lae) for q in ps];mk=max(km,key=lambda q:q.area) # y hacia abajo
k=min(1.6,max(.25,math.sqrt((1.9e6 if H=='ID' else mk.area)/3.14e6)));CL,GAP,SM=330*k,70*k,60*k
TODO=H in('ID','GB','CA','AU','ES') # países de varias islas: el anillo abraza todas las cercanas
base=unary_union([Polygon(q.exterior).simplify(1) for q in km if q.area>30*k and abs(q.centroid.x)<M['ew']/2+50 and abs(q.centroid.y)<M['ns']/2+50]) if TODO else Polygon(mk.exterior).simplify(1)
if H=='ID': CL=520;GAP=90
if H=='GB': CL=160
env=base.buffer(CL,quad_segs=24).buffer(-CL+GAP,quad_segs=24)
if isinstance(env,MultiPolygon): env=max(env.geoms,key=lambda q:q.area)
def rem(xy,st):
    p=np.r_[xy,xy[:1]];d=np.hypot(*np.diff(p,axis=0).T);c=np.r_[0,np.cumsum(d)];u=np.linspace(0,c[-1],int(c[-1]/st),endpoint=False);return np.c_[np.interp(u,c,p[:,0]),np.interp(u,c,p[:,1])],c[-1]
xy,_=rem(np.array(env.exterior.coords)[:-1],5.);s=SM/5;n=int(3*s);ker=np.exp(-.5*(np.arange(-n,n+1)/s)**2);ker/=ker.sum()
xy=np.c_[tuple(np.convolve(np.r_[xy[-n:,i],xy[:,i],xy[:n,i]],ker,'valid') for i in(0,1))]
if .5*np.sum(xy[:,0]*np.roll(xy[:,1],-1)-np.roll(xy[:,0],-1)*xy[:,1])<0: xy=xy[::-1] # horario en pantalla
ini=os.environ.get('INI') # lon,lat hacia donde queda el hueco final (p. ej. el país que cierra); sin ella, arriba
i0=int(np.argmin(np.hypot(*(xy-lae(np.array([[float(v) for v in ini.split(',')]]))[0]).T))) if ini else int(np.argmin(xy[:,1]+.3*xy[:,0]))
xy=np.roll(xy,-i0,0)
_,L=rem(xy,2.);_b=base.bounds;ANC=max(220*k,.07*max(_b[2]-_b[0],.8*(_b[3]-_b[1])));N=round(L/(ANC/6));P,_=rem(xy,L/N+1e-9);P=P[:N] if len(P)>=N else np.r_[P,P[-1:]]
t=np.roll(P,-1,0)-np.roll(P,1,0);t/=np.hypot(*t.T)[:,None];nn=np.c_[t[:,1],-t[:,0]]
REV=H=='ES' # sentido contrario: cada vecino en su lado real
if REV: P,nn=P[::-1],nn[::-1]
# mapa
b=base.bounds;w=b[2]-b[0]+2*ANC+300*k;h=b[3]-b[1]+2*ANC+300*k;R=max(w*1.5,h*1.15);X0,X1,Y0,Y1=-R,R,-R*1.15,R*1.15;E=4200/(X1-X0)
f=lambda a:[[round((x-X0)*E,1),round((y-Y0)*E,1)] for x,y in a]
isl=[Polygon(q.exterior).simplify(1.5) for q in km if q is mk or q.area>60*k]
S=json.load(open('/home/claude/p130/geo/sil.json'));pais={}
for c in OT:
    o=S[c];a=math.radians(o['ang']);ca,sa=math.cos(a),math.sin(a);pr=[];cx,cy=(o['b'][0]+o['b'][2])/2,(o['b'][1]+o['b'][3])/2
    for r in o['rings']: q=np.array(r,float)-[cx,cy];pr.append(np.c_[q[:,0]*ca-q[:,1]*sa,-(q[:,0]*sa+q[:,1]*ca)])
    A=np.vstack(pr);m0,m1=A.min(0),A.max(0);sc=max(m1-m0);pr=[(q-(m0+m1)/2)/sc for q in pr];u=unary_union([Polygon(q).buffer(0) for q in pr if len(q)>3])
    # puntos interiores en rejilla (de ahí salen los píxeles)
    g=[];st=.03
    from shapely import contains_xy
    X,Y=np.meshgrid(np.arange(-.5,.5,st),np.arange(-.5,.5,st));ok=contains_xy(u,X,Y);g=[[round(x,3),round(y,3)] for x,y in zip(X[ok],Y[ok])] or [[0,0]]
    pais[c]=dict(L=o['L'],w=round((m1-m0)[0]/sc,3),h=round((m1-m0)[1]/sc,3),r=[[[round(x,4),round(y,4)] for x,y in q] for q in pr],g=g)
import shapely
ic=shapely.maximum_inscribed_circle(Polygon(mk.exterior).simplify(5)).coords
O=dict(**({'rev':1} if REV else {}),cod=H,cara=f([ic[0]])[0],cr=round(math.dist(*ic)*E,1),C=[lo,la],rect=[round(v,1) for v in(X0,X1,Y0,Y1)],E=round(E,5),L=round(L,1),N=N,anc=round(ANC*E,2),gap=round(GAP*E,2),P=f(P),n=[[round(x,4),round(y,4)] for x,y in nn],host=[f(q.exterior.coords) for q in isl],caja=f([(b[0],b[1]),(b[2],b[3])]),pais=pais)
json.dump(O,open(f'{W}/sp/src/shorts/rod_{H.lower()}.json','w'),separators=(',',':'))
print(H,'anillo km',round(L),'celdas',N,'k',round(k,2),'E',round(E,4),{c:p['L'] for c,p in pais.items()},'suma',round(sum(p['L'] for p in pais.values())),os.path.getsize(f'{W}/sp/src/shorts/rod_{H.lower()}.json'))
if os.environ.get('MAPA','1')=='1':
    D=f'{W}/sp/public/shorts/rod_{H.lower()}';os.makedirs(D,exist_ok=True);P12='/home/claude/p120/sp'
    subprocess.run(['python3',P12+'/herramientas/mapa_laea.py',P12+'/datos/paises_mapa.json',D,W+'/tmp',str(E),str(lo),str(la),*map(str,(X0,X1,Y0,Y1))],check=True)

    FO=W+'/tmp/fondo_'+H;os.makedirs(FO,exist_ok=True);K2=3600/(X1-X0+12000)
    subprocess.run(['python3',P12+'/herramientas/mapa_laea.py',P12+'/datos/paises_mapa.json',FO,W+'/tmp',str(K2),str(lo),str(la),*map(str,(X0-6000,X1+6000,Y0-6000,Y1+6000))],check=True)
    os.replace(FO+'/region.jpg',D+'/fondo.jpg')
