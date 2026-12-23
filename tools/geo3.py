# geo3.py: islas en casillas y su continente inventado (s13_geo.json), México e Indonesia centradas (formas.json)
import json,math,random,numpy as np
from scipy.optimize import linear_sum_assignment
R='/home/claude/p120/sp/src/shorts/';M={c['n']:c['p'] for c in json.load(open('/home/claude/p120/sp/datos/paises_mapa.json'))}
def laea(o,a,o0,a0):
    r=math.radians;l,f,f0=r(o-o0),r(a),r(a0);k=math.sqrt(2/max(.02,1+math.sin(f0)*math.sin(f)+math.cos(f0)*math.cos(f)*math.cos(l)))*6371
    return k*math.cos(f)*math.sin(l),-k*(math.cos(f0)*math.sin(f)-math.sin(f0)*math.cos(f)*math.cos(l))
g=json.load(open(R+'s3_geo.json'));E=g['E'];s=g['s'];C=g['C'];X0,_,Y0,_=g['rect']
P=lambda o,a:(lambda p:((p[0]-X0)*E,(p[1]-Y0)*E))(laea(o,a,*C))
H=[(q[2],q[3]) for v in g['t'].values() for q in v]+[tuple(x) for x in g['libre']]
def lon(x,y): # inversa aproximada por búsqueda en rejilla
    return min(GR,key=lambda z:(z[0]-x)**2+(z[1]-y)**2)[2:]
GR=[(*P(o/2,a/2),o/2,a/2) for o in range(188,284) for a in range(-23,14)]
def grupo(x,y):
    o,a=lon(x,y)
    if o<106.2 and a>-6 : return 0
    if a<-5.6 and o<114.7: return 1
    if 108.5<o<119.2 and a>-4.4: return 2
    if 118.7<o<125.3 and a>-6: return 3
    if o>129.5 and a<1 : return 5
    return 4
G=[grupo(*h) for h in H];n=len(H);print('casillas',n,[G.count(k) for k in range(6)])
cx,cy=1431,1172;dx=s*math.sqrt(3);T=[]
for j in range(-30,31):
    for i in range(-30,31):
        x=cx+(i+(j%2)/2)*dx;y=cy+j*1.5*s;a=math.atan2(y-cy,x-cx);r=math.hypot((x-cx)/1.35,y-cy)/(1+.10*math.sin(3*a+1)+.07*math.sin(5*a)+.05*math.sin(9*a+2));T.append((r,x,y))
T=[(x,y) for r,x,y in sorted(T)[:n]]
S=np.array([[cx+(h[0]-cx)*.34,cy+(h[1]-cy)*.62] for h in H]);U=np.array(T);c=((S[:,None]-U[None])**2).sum(2);a,b=linear_sum_assignment(c)
json.dump({'s':s,'h':[[round(H[i][0],1),round(H[i][1],1),round(T[j][0],1),round(T[j][1],1),G[i]] for i,j in zip(a,b)]},open(R+'s13_geo.json','w'),separators=(',',':'))
ar=lambda q:abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(q,q[1:]+q[:1])))/2
f={}
Q=[[laea(o,a,-102,24) for o,a in p[0]] for p in M['Mexico']];m=max(map(ar,Q));f['mx']=[[[round(x*E,1),round(y*E,1)] for x,y in q] for q in Q if ar(q)>m*.0005]
f['id']=[[[round(x-1431.4,1),round(y-1172.4,1)] for x,y in q] for q in g['es']]
json.dump(f,open(R+'formas.json','w'),separators=(',',':'));print({k:len(v) for k,v in f.items()})
