# geo2.py: datos de la tanda 2: Brasil/Australia en casillas (dentro_geo.json), Rusia en casillas de una Java y puntos de gente (s9_geo.json), tierra simplificada para el globo (globo.json)
import json,math,random
R='/home/claude/p120/sp/';M={c['n']:c['p'] for c in json.load(open(R+'datos/paises_mapa.json'))};ID=1904569
def laea(o,a,o0,a0):
    r=math.radians;l,f,f0=r(o-o0),r(a),r(a0);k=math.sqrt(2/max(.02,1+math.sin(f0)*math.sin(f)+math.cos(f0)*math.cos(f)*math.cos(l)))*6371
    return k*math.cos(f)*math.sin(l),-k*(math.cos(f0)*math.sin(f)-math.sin(f0)*math.cos(f)*math.cos(l))
def den(x,y,q):
    d=False;j=len(q)-1
    for i in range(len(q)):
        if (q[i][1]>y)!=(q[j][1]>y) and x<(q[j][0]-q[i][0])*(y-q[i][1])/(q[j][1]-q[i][1])+q[i][0]: d=not d
        j=i
    return d
area=lambda q:abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(q,q[1:]+q[:1])))/2
def hexes(Q,s,ox=0,oy=0):
    xs=[p[0] for q in Q for p in q];ys=[p[1] for q in Q for p in q];o=[];j=0;y=min(ys)+oy
    while y<max(ys)+s:
        x=min(xs)+ox+(s*math.sqrt(3)/2 if j%2 else 0)
        while x<max(xs)+s:
            if any(den(x,y,q) for q in Q): o.append((x,y))
            x+=s*math.sqrt(3)
        y+=1.5*s;j+=1
    return o
sal={}
for k,n,c,km in(('br','Brazil',(-53,-12),8510346),('au','Australia',(134,-26),7741220)):
    Q=[[laea(o,a,*c) for o,a in p[0]] for p in M[n]];mx=max(map(area,Q));Q=[q for q in Q if area(q)>mx*.002];E=.2;Q=[[(round(x*E,1),round(y*E,1)) for x,y in q] for q in Q];s=13;H=sorted(hexes(Q,s),key=lambda p:p[0]+p[1]*.15);t=km/ID
    sal[k]={'r':Q,'h':[[round(x,1),round(y,1),int(i/len(H)*t)] for i,(x,y) in enumerate(H)],'s':s,'n':round(t,2)};print(k,len(H),t)
json.dump(sal,open(R+'src/shorts/dentro_geo.json','w'),separators=(',',':'))
# Rusia: una casilla = una Java (128.297 km²)
g=json.load(open(R+'src/shorts/geo_asia.json'));E=g['E'];Q=[q for q in g['s']['Russia']];J=128297*E*E;s=math.sqrt(J*2/(3*math.sqrt(3)));best=None
for a in range(8):
    for b in range(8):
        H=hexes(Q,s,s*math.sqrt(3)*a/8-s,s*1.5*b/8-s)
        if best is None or abs(len(H)-133)<abs(len(best)-133): best=H
best.sort(key=lambda p:p[0]);print('rusia/java casillas',len(best),17098246/128297,'área mapa',sum(map(area,Q))/E/E)
random.seed(4);g0=lambda o,a:(lambda p:((p[0]-g['rect'][0])*E,(p[1]-g['rect'][2])*E))(laea(o,a,*g['C']))
ja=g0(110,-7.3);jq=min((q for q in g['s']['Indonesia'] if area(q)>50),key=lambda q:math.hypot(sum(p[0] for p in q)/len(q)-ja[0],sum(p[1] for p in q)/len(q)-ja[1]));print('java',area(jq)/E/E)
def puntos(Q,n,d):
    xs=[p[0] for q in Q for p in q];ys=[p[1] for q in Q for p in q];o=[];t=0
    while len(o)<n:
        x,y=random.uniform(min(xs),max(xs)),random.uniform(min(ys),max(ys));t+=1
        if t%4000==0: d*=.9
        if any(den(x,y,q) for q in Q) and all(math.hypot(x-u,y-v)>d for u,v in o): o.append((round(x,1),round(y,1)))
    return o
json.dump({'hex':[[round(x,1),round(y,1)] for x,y in best],'s':round(s,2),'java':jq,'pj':puntos([jq],158,4),'pr':puntos(Q,143,18)},open(R+'src/shorts/s9_geo.json','w'),separators=(',',':'))
o=[]
for n,P in M.items():
    if n=='Antarctica': pass
    for p in P:
        q=p[0]
        if area(q)<1.2: continue
        z=[q[0]]
        for v in q[1:]:
            if math.hypot(v[0]-z[-1][0],v[1]-z[-1][1])>1.1: z.append(v)
        if len(z)>3: o.append([1 if n=='Indonesia' else 0,[[round(a,1),round(b,1)] for a,b in z]])
# islas de Indonesia menores también
for p in M['Indonesia']:
    if .05<area(p[0])<1.2: o.append([1,[[round(a,1),round(b,1)] for a,b in p[0][::3]]])
json.dump(o,open(R+'src/shorts/globo.json','w'),separators=(',',':'));print('globo',len(o),sum(len(q) for _,q in o))
