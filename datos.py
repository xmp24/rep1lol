import json,math
from shapely.geometry import shape,box,MultiPolygon,Polygon,Point
from shapely.ops import unary_union,polylabel,transform
from shapely.affinity import rotate,translate
g=json.load(open('/home/claude/ef/ne/ne_10m_admin_0_countries.geojson'))['features']
my=lambda l:math.log(math.tan(math.pi/4+l*math.pi/360))*180/math.pi
G={}
def add(c,s):G[c]=unary_union([G[c],s]) if c in G else s
NOM={'Somaliland':'so','N. Cyprus':'cy','Cyprus U.N. Buffer Zone':'cy','Dhekelia':'cy','Akrotiri':'cy','Siachen Glacier':'in','Kosovo':'xk','Southern Patagonian Ice Field':'ar','USNB Guantanamo Bay':'cu','Baikonur':'kz','Taiwan':'tw','Åland':'fi','Aland':'fi','Hong Kong':'cn','Macao':'cn'}
for f in g:
    p=f['properties'];c=NOM.get(p['NAME']) or p['ISO_A2_EH']
    if c in('-99',None):continue
    add(c.lower(),shape(f['geometry']).buffer(0))
# Crimea: fronteras reconocidas por la ONU
cr=box(32.3,44.2,36.66,46.15)
if G['ru'].intersects(cr):
    k=G['ru'].intersection(cr);print('crimea en ru',k.area);G['ru']=G['ru'].difference(cr);G['ua']=unary_union([G['ua'],k]).buffer(.01).buffer(-.01)
print('in',G['in'].bounds,'cn',G['cn'].bounds,'pk',G['pk'].bounds)
EU='is no se fi ee lv lt by ua md ro bg gr al mk xk me rs ba hr si at ch li it sm va mt fr mc ad es pt gb ie im je gg fo be nl lu de dk pl cz sk hu ru cy'.split()
LA='mx gt hn sv ni cr pa cu do ht pr co ve ec pe br bo py uy ar cl'.split()
AS='ru kz uz tm kg tj af pk in np bt bd lk mv mm th la kh vn my sg id bn tl ph cn mn kp kr jp tw ir iq sa om ae qa bh kw ye az am ge tr sy jo lb il ps'.split()
# zona: caja lon/lat visible amplia, escala px/grado, centro (lon, merc), y pantalla
Z={'eu':dict(l=EU,z=16.0,cx=8.5,cy=69.5,sy=985,tol=.022,box=(-40,-8,62,79),mini='ad mc sm va li mt lu'.split()),
 'la':dict(l=LA,z=12.0,cx=-75.5,cy=-16.5,sy=1000,tol=.03,box=(-135,-66,-18,62),mini=[]),
 'as':dict(l=AS,z=12.0,cx=104,cy=27.5,sy=930,tol=.03,box=(46,-52,162,81),mini=['sg','mv','bn'])}
def polys(s):return [q for q in (s.geoms if hasattr(s,'geoms') else [s]) if q.geom_type=='Polygon']
for n,z in Z.items():
    B=box(*z['box']);out=[];gris=[];px=1/z['z']
    for c,s in G.items():
        if c=='aq':continue
        s=s.intersection(B)
        if s.is_empty:continue
        s=transform(lambda x,y:(x,[-my(v) for v in y]) if hasattr(y,'__len__') else (x,-my(y)),s)
        P=[q for q in polys(s) if q.area>(1.7*px)**2*(1 if c in z['l'] else 2)]
        if not P and c in z['l']:P=polys(s)
        P=[(q.buffer(.13).buffer(-.13) if c in('no','cl','gr','hr','is','gb','ca','ph','fi','se','ee') and q.area>.3 else q).simplify(z['tol']*1.3) for q in P];P=[q for q in P if q.area>0]
        R=[[round(v,3) for xy in r.coords[:-1] for v in xy] for q in P for r in [q.exterior,*[h for h in q.interiors if Polygon(h).area>.02]]]
        if c not in z['l']:gris+=R;continue
        P.sort(key=lambda q:-q.area);K=[]   # grupos con bandera propia
        for q in P:
            for k in K:
                b=k['b'];d=5 if c in('id','ph','jp','ru','cl') else 3.0
                if c=='my':d=1
                if c=='ru' and q.bounds[2]<24 and n=='eu':continue
                if box(b[0]-d,b[1]-d,b[2]+d,b[3]+d).intersects(box(*q.bounds)):
                    u=q.bounds;k['b']=[min(b[0],u[0]),min(b[1],u[1]),max(b[2],u[2]),max(b[3],u[3])];k['P'].append(q);break
            else:K.append(dict(b=list(q.bounds),P=[q]))
        gr=[]
        for k in K:gr.append(dict(b=[round(v,3) for v in k['b']],R=[[round(v,3) for xy in r.coords[:-1] for v in xy] for q in k['P'] for r in [q.exterior,*[h for h in q.interiors if Polygon(h).area>.02]]]))
        m=P[0];pt=polylabel(m,.05);r=pt.distance(m.exterior)
        al=unary_union(P);o=dict(c=c,g=gr,p=[round(pt.x,3),round(pt.y,3)],r=round(r,3),b=[round(v,3) for v in al.bounds])
        # giro 180: desplazamiento que mas tapa su hueco
        M=MultiPolygon([q for q in K[0]['P']]).buffer(0);bb=K[0]['b'];ce=((bb[0]+bb[2])/2,(bb[1]+bb[3])/2);rt=rotate(M,180,origin=ce);best=(0,0,0);w=max(bb[2]-bb[0],bb[3]-bb[1])
        if c in('it','es','fr','gb','ar','mx','th','jp','kz'):
            for st in(.06,.015):
                x0,y0=best[1:]
                for i in range(-5,6):
                    for j in range(-5,6):
                        a=x0+i*st*w,y0+j*st*w;v=translate(rt,*a).intersection(M).area/M.area
                        if v>best[0]:best=(v,*a)
            o['giro']=[round(ce[0],3),round(ce[1],3),round(best[1],3),round(best[2],3)];print(n,c,'solape',round(best[0],2),best[1:])
        out.append(o)
    lk=[]
    for f in json.load(open('/home/claude/n1/src/ne_10m_lakes.geojson'))['features']:
        s=shape(f['geometry']).buffer(0)
        if not s.intersects(B):continue
        s=transform(lambda x,y:(x,[-my(v) for v in y]),s.intersection(B))
        for q in polys(s):
            if q.area*z['z']**2>60:lk.append([round(v,3) for xy in q.simplify(z['tol']).exterior.coords[:-1] for v in xy])
    falt=[c for c in z['l'] if c not in[o['c'] for o in out]];print(n,len(out),'faltan',falt,'lagos',len(lk))
    json.dump(dict(z=z['z'],cx=z['cx'],cy=-z['cy'],sy=z['sy'],mini=z['mini'],P=out,gris=gris,lagos=lk),open(f'datos/{n}.json','w'))
