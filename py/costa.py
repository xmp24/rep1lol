import re
src=open('py/calc_py.py').read().split("P={'Itaip")[0];exec(src)
import shapely
def seg(k): 
    o=[]
    for g in getattr(G[k],'geoms',[G[k]]): o.append(np.array(g.exterior.segmentize(.01).coords))
    return np.concatenate(o)
br=seg('BRA')
# costa abierta de Brasil: excluir lagunas (lon < línea de costa abierta)
for nm,box in {'Paraná/SC costa':(-49.2,-48,-27.5,-24.8),'Torres-Laguna':(-50,-48.4,-29.6,-27.5),'Santos':(-47.5,-46,-24.9,-23.8),'litoral RS abierto':(-50.6,-49.6,-31.5,-29.5),'Guaíba/Patos':(-51.6,-50.8,-31.3,-29.8)}.items():
    s=(br[:,0]>box[0])&(br[:,0]<box[1])&(br[:,1]>box[2])&(br[:,1]<box[3]);q=br[s]
    if len(q): d,_=D(q[:,0],q[:,1]);i=d.argmin();print(nm,round(d[i],1),q[i])
print('Porto Alegre centro',D(-51.23,-30.033)[0]); 
for n,o,a in(('Paranaguá playa Pontal',-48.35,-25.67),('Guaratuba',-48.56,-25.88),('S.Francisco do Sul',-48.5,-26.23),('Barra Velha',-48.68,-26.63),('Balneário Camboriú',-48.63,-26.99)):print(n,round(float(D(o,a)[0]),1))
for k in('URY','BOL','CHL','PER','ARG','COL','VEN','BRA','PAN','CRI','AUS','ZAF'):
    q=seg(k);d,_=D(q[:,0],q[:,1]);print(k,'min',round(d.min(),1),'max',round(d.max(),1),q[d.argmax()])
