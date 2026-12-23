# geo5.py: datos de 24-31 -> s26_geo.json (Borneo por países, espacio del mapa id), s25_geo.json (Bali grande), s27_geo.json (Java lon/lat), posiciones del 24
import json,math
R='/home/claude/p120/sp/src/shorts/';M={c['n']:c['p'] for c in json.load(open('/home/claude/p120/sp/datos/paises_mapa.json'))}
def laea(o,a,o0,a0):
    r=math.radians;l,f,f0=r(o-o0),r(a),r(a0);k=math.sqrt(2/max(.02,1+math.sin(f0)*math.sin(f)+math.cos(f0)*math.cos(f)*math.cos(l)))*6371
    return k*math.cos(f)*math.sin(l),-k*(math.cos(f0)*math.sin(f)-math.sin(f0)*math.cos(f)*math.cos(l))
g=json.load(open(R+'s3_geo.json'));E=g['E'];X0,_,Y0,_=g['rect'];P=lambda o,a:(lambda p:((p[0]-X0)*E,(p[1]-Y0)*E))(laea(o,a,*g['C']))
ar=lambda q:abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(q,q[1:]+q[:1])))/2
o={'id':[M['Indonesia'][27][0]],'my':[p[0] for p in M['Malaysia'] if min(v[0] for v in p[0])>109],'bn':[p[0] for p in M['Brunei']]}
z={k:[[[round(c,2) for c in P(*w)] for w in q] for q in v] for k,v in o.items()}
km={k:sum(ar(q) for q in v)/E/E for k,v in z.items()};S=sum(km.values());print('Borneo km2',{k:(round(v),round(100*v/S,1)) for k,v in km.items()})
json.dump(z,open(R+'s26_geo.json','w'),separators=(',',':'))
b=M['Indonesia'][3][0];cx=(114.4685+115.7034)/2;cy=(min(v[1] for v in b)+max(v[1] for v in b))/2;print('Bali lat',cy,len(b),'agujeros',len(M['Indonesia'][27]))
json.dump({'b':[[round((v[0]-cx)*111.3*math.cos(math.radians(cy)),2),round(-(v[1]-cy)*110.6,2)] for v in b]},open(R+'s25_geo.json','w'),separators=(',',':'))
json.dump({'j':[[round(v[0],2),round(v[1],2)] for v in M['Indonesia'][26][0]]},open(R+'s27_geo.json','w'),separators=(',',':'))
a=json.load(open(R+'geo_am.json'));EA=a['E'];A=lambda o,l:(lambda p:((p[0]-a['rect'][0])*EA,(p[1]-a['rect'][2])*EA))(laea(o,l,*a['C']))
f=json.load(open(R+'formas.json'))['id'];pt=[p for q in f for p in q];w=min(pt);e=max(pt);print('forma id oeste',w,'este',e,'largo km',math.dist(w,e)/EA)
s,m,cu=A(-122.33,47.6),A(-80.2,25.76),A(-79,22);print('Seattle',s,'Miami',m,'plano km',math.dist(s,m)/EA,'ang',math.degrees(math.atan2(m[1]-s[1],m[0]-s[0])),'cuba',cu,'ang id',math.degrees(math.atan2(e[1]-w[1],e[0]-w[0])))
gc=lambda a,b,c,d:6371*math.acos(math.sin(math.radians(b))*math.sin(math.radians(d))+math.cos(math.radians(b))*math.cos(math.radians(d))*math.cos(math.radians(a-c)))
print('Sabang-Merauke',gc(95.32,5.89,140.4,-8.5),'Seattle-Miami',gc(-122.33,47.6,-80.2,25.76),'Java-Perth',24.4*111.2)
r=math.atan2(m[1]-s[1],m[0]-s[0])-math.atan2(e[1]-w[1],e[0]-w[0]);print('giro',math.degrees(r),'cola en',s[0]+math.dist(w,e)*math.cos(math.atan2(m[1]-s[1],m[0]-s[0])),s[1]+math.dist(w,e)*math.sin(math.atan2(m[1]-s[1],m[0]-s[0])))
