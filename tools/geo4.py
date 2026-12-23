# geo4.py: Sundaland en casillas (s17_geo.json) y países sueltos para pintar en el globo (paises_globo.json)
import json,math
R='/home/claude/p120/sp/src/shorts/';M={c['n']:c['p'] for c in json.load(open('/home/claude/p120/sp/datos/paises_mapa.json'))}
def laea(o,a,o0,a0):
    r=math.radians;l,f,f0=r(o-o0),r(a),r(a0);k=math.sqrt(2/max(.02,1+math.sin(f0)*math.sin(f)+math.cos(f0)*math.cos(f)*math.cos(l)))*6371
    return k*math.cos(f)*math.sin(l),-k*(math.cos(f0)*math.sin(f)-math.sin(f0)*math.cos(f)*math.cos(l))
g=json.load(open(R+'s3_geo.json'));E=g['E'];X0,_,Y0,_=g['rect'];P=lambda o,a:(lambda p:((p[0]-X0)*E,(p[1]-Y0)*E))(laea(o,a,*g['C']))
def den(x,y,q):
    d=False;j=len(q)-1
    for i in range(len(q)):
        if (q[i][1]>y)!=(q[j][1]>y) and x<(q[j][0]-q[i][0])*(y-q[i][1])/(q[j][1]-q[i][1])+q[i][0]: d=not d
        j=i
    return d
# borde aproximado de la plataforma de la Sonda (~120 m)
S=[P(*p) for p in [(95,6),(97.5,6.7),(98,8),(98.3,10),(99,13.5),(101,13.5),(105,10.5),(109.3,11.5),(109.6,10),(109.4,7.8),(110,6.2),(112,5.6),(113.5,5.6),(115.5,6.9),(117,7.7),(118.4,7),(119.3,5.3),(118.4,4),(118.2,2.3),(119.2,1),(117.9,-.5),(117,-1.8),(116.9,-3.4),(116.8,-4.4),(117,-6),(116,-7),(116,-8.3),(115.3,-9),(111,-8.6),(106.5,-7.8),(105,-7.1),(102,-4.8),(100,-2.4),(98.4,-.2),(96.9,1.9),(94.9,5)]]
T=[];LA=[]
for n in('Indonesia','Malaysia','Thailand','Vietnam','Cambodia','Brunei','Singapore','Myanmar'):
    for p in M.get(n,[]):
        q=[P(*v) for v in p[0]];xs=[v[0] for v in q];ys=[v[1] for v in q]
        if max(xs)<1050 or min(xs)>1480: continue
        T.append((min(xs),max(xs),min(ys),max(ys),q));LA+=q
tierra=lambda x,y:any(a<=x<=b and c<=y<=d and den(x,y,q) for a,b,c,d,q in T)
s=5.6;H=[];j=0;y=min(v[1] for v in S)
while y<max(v[1] for v in S):
    x=min(v[0] for v in S)+(s*math.sqrt(3)/2 if j%2 else 0)
    while x<max(v[0] for v in S):
        if den(x,y,S) and not tierra(x,y): H.append((x,y,min((x-a)**2+(y-b)**2 for a,b in LA)**.5))
        x+=s*math.sqrt(3)
    y+=1.5*s;j+=1
m=max(h[2] for h in H);print('casillas mar',len(H),'km²',round(len(H)*3*math.sqrt(3)/2*s*s/E/E))
json.dump({'s':s,'h':[[round(x,1),round(y,1),round(d/m,3)] for x,y,d in H]},open(R+'s17_geo.json','w'),separators=(',',':'))
ar=lambda q:abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(q,q[1:]+q[:1])))/2;o={}
for k,n in dict(ec='Ecuador',br='Brazil',cd='Dem. Rep. Congo',ke='Kenya',co='Colombia',ga='Gabon',us='United States of America',fr='France').items():
    v=[]
    for p in M[n]:
        q=p[0]
        if ar(q)<(.4 if k!='fr' else .3): continue
        z=[q[0]]
        for w in q[1:]:
            if math.hypot(w[0]-z[-1][0],w[1]-z[-1][1])>.5: z.append(w)
        v.append([[round(a,1),round(b,1)] for a,b in z])
    o[k]=v
json.dump(o,open(R+'paises_globo.json','w'),separators=(',',':'));print({k:sum(map(len,v)) for k,v in o.items()})
