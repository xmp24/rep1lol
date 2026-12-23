# geo.py N1 <clave> | N2 <clave> -> mapas por país. N1: region.jpg (con el país) + sin.jpg (parche: mar donde estaba). N2: parche Mercator nítido sobre fondo_mundo.jpg
import json,math,sys,os
import numpy as np
R='/home/claude/pN/sp/';src=open(R+'herramientas/mapa_laea.py').read();src=src[:src.index('K,O0,A0,X0,X1,Y0,Y1')]
CFG=json.load(open('/home/claude/pN/plan/paises.json'));modo,k=sys.argv[1:3];c=CFG[modo][k]
sys.argv=['x',R+'datos/paises_mapa.json','/tmp','/tmp'];exec(src);c=CFG[modo][k]
D=R+f'public/shorts/{modo}_{k}';os.makedirs(D,exist_ok=True)
def simp(r,tol):
    if not r: return []
    o=[r[0]]
    for p in r[1:]:
        if math.hypot(p[0]-o[-1][0],p[1]-o[-1][1])>=tol:o.append(p)
    return o
def area(r): return abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:]+r[:1])))/2
if modo=='N1':
    O0,A0=c['C'];RT=6371.;f0=math.radians(A0);W=H=4800;q=8
    def km(o,a):
        l,f=math.radians(o-O0),math.radians(max(-89.9,min(89.9,a)));d=1+math.sin(f0)*math.sin(f)+math.cos(f0)*math.cos(f)*math.cos(l)
        if d<.12: return None
        s=math.sqrt(2/d)*RT;return s*math.cos(f)*math.sin(l),-s*(math.cos(f0)*math.sin(f)-math.sin(f0)*math.cos(f)*math.cos(l))
    if k=='ru': # Crimea no entra en la silueta (se queda como tierra firme)
        cr=[]
        for x in P:
            if x['n']=='Russia':
                cr=[pol for pol in x['p'] if 32<sum(o for o,_ in pol[0])/len(pol[0])<36.7 and 44<sum(a for _,a in pol[0])/len(pol[0])<46.3];x['p']=[pol for pol in x['p'] if pol not in cr]
        P.append({'n':'_resto','p':cr});print('crimea',len(cr))
    cj=c.get('caja');rr=[pol[0] for x in P if x['n']==c['n'] for pol in x['p']]
    def dentro(r): o=sum(o for o,_ in r)/len(r);a=sum(a for _,a in r)/len(r);return (not cj) or (cj[0]-2<=o<=cj[1]+2 and cj[2]-2<=a<=cj[3]+2)
    pp=[[z for z in (km(o,a) for o,a in r) if z] for r in rr if dentro(r)];pp=[r for r in pp if len(r)>3];mx_=max(area(r) for r in pp);pp=[r for r in pp if area(r)>mx_*(.004 if (c.get('todo') or cj) else .06)]
    x0,x1=min(z[0] for r in pp for z in r),max(z[0] for r in pp for z in r);y0,y1=min(z[1] for r in pp for z in r),max(z[1] for r in pp for z in r)
    E=.3 if k=='in' else min(900/(x1-x0),1000/(y1-y0));H0=5200 if k=='in' else 1560/E
    if H0>9000: H0=9000;E=1560/9000
    X0=Y0=-H0;K=4800/(2*H0)
    xx,yy=np.meshgrid(X0+(np.arange(W//q)+.5)*q/K,-(Y0+(np.arange(H//q)+.5)*q/K))
    r=np.maximum(np.hypot(xx,yy),1e-6);cc=2*np.arcsin(np.clip(r/(2*RT),0,1))
    LAT=np.degrees(np.arcsin(np.clip(np.cos(cc)*np.sin(f0)+yy*np.sin(cc)*np.cos(f0)/r,-1,1))).astype(np.float32)
    LON=(O0+np.degrees(np.arctan2(xx*np.sin(cc),r*np.cos(f0)*np.cos(cc)-yy*np.sin(f0)*np.sin(cc)))).astype(np.float32);LON=(LON+180)%360-180
    pr=lambda o,a:(lambda p:None if p is None else ((p[0]-X0)*K,(p[1]-Y0)*K))(km(o,a))
    rings=[pol[0] for x in P if x['n']==c['n'] for pol in x['p']]
    sil=[simp([[round((p[0]-X0)*E,1),round((p[1]-Y0)*E,1)] for p in (km(o,a) for o,a in r) if p],1.2) for r in rings];sil=[r for r in sil if len(r)>3 and area(r)>12]
    rng=np.random.default_rng(7);im=hacer(W,H,pr,LON,LAT,K*111 if k=='in' else min(K*111,55));im.save(D+'/region.jpg',quality=86)
    xs=[(x0-X0)*E,(x1-X0)*E];ys=[(y0-Y0)*E,(y1-Y0)*E];mg=90 if k=='in' else 200;b=[min(xs)-mg,min(ys)-mg,max(xs)+mg,max(ys)+mg]
    P[:]=[x for x in P if x['n']!=c['n'] and x['n'] not in c.get('tambien',[])]
    rng=np.random.default_rng(7);im=hacer(W,H,pr,LON,LAT,K*111 if k=='in' else min(K*111,55));f=K/E;L_=2*H0*E;b=[max(0,b[0]),max(0,b[1]),min(L_,b[2]),min(L_,b[3])];im.crop([int(v*f) for v in b]).save(D+'/sin.jpg',quality=88)
    b=[int(v*f)/f for v in b];json.dump({'C':c['C'],'rect':[X0,H0,Y0,H0],'E':E,'es':sil,'caja':[min(xs),min(ys),max(xs),max(ys)],'sin':b},open(R+f'src/shorts/N1_{k}_geo.json','w'),separators=(',',':'))
else:
    K0=28.;m66=math.degrees(math.log(math.tan(math.pi/4+math.radians(66)/2)));my=lambda a:(m66-math.degrees(math.log(math.tan(math.pi/4+math.radians(max(-84,min(84,a)))/2))))*K0;mx=lambda o:(o+132)*K0
    o1,o2,a1,a2=c['parche'];x0,x1,y0,y1=mx(o1),mx(o2),my(a2),my(a1);s=4200/max(x1-x0,y1-y0);W=int((x1-x0)*s)//8*8;H=int((y1-y0)*s)//8*8
    ii,jj=np.meshgrid((np.arange(W//8)+.5)*8,(np.arange(H//8)+.5)*8);LON=((x0+ii/s)/K0-132);MD=m66-(y0+jj/s)/K0;LAT=np.degrees(2*np.arctan(np.exp(np.radians(MD)))-np.pi/2).astype(np.float32);LON=((LON+180)%360-180).astype(np.float32)
    rings=[p[0] for x in P if x['n']==c['n'] for p in x['p']]
    hacer(W,H,lambda o,a:((mx(o)-x0)*s,(my(a)-y0)*s),LON,LAT,min(K0*s,62)).save(D+'/parche.jpg',quality=87)
    u=c.get('kU',1);sil=[simp([[round(mx(o if o<100 or c['n']!='United States of America' else o-360),3),round(my(a),3)] for o,a in r],2.2/u) for r in rings];sil=[r for r in sil if len(r)>3 and area(r)>30/u/u and x0-900/u<sum(q[0] for q in r)/len(r)<x1+900/u or c['n']=='United States of America' and len(r)>3 and area(r)>30]
    json.dump({'es':sil,'parche':[x0,y0,x1,y1]},open(R+f'src/shorts/N2_{k}_geo.json','w'),separators=(',',':'))
print(modo,k,W,H,round(E,3) if modo=='N1' else '',len(sil),sum(map(len,sil)))
