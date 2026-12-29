# ---------- ALMAS: los territorios no se mueven; viaja el alma (bandera, cara y nombre) y pinta el sitio nuevo
import arte as _ar
MV=TL['MV'];VU=TL['VU'];TODOS=next(q['todos'] for q in CH if q.get('todos'))
NOM.update({k:v for k,v in NOMB.items()})
EVT={}
for m in MV: EVT.setdefault(m['a'],[]).append((m['t'],m['d'],m['a'],m['b']));EVT.setdefault(m['b'],[]).append((m['t'],m['d'],m['b'],m['a']))
for m in VU: EVT[m['X']].append((m['t'],m['d'],m['b'],m['a'])) if 0 else None
for m in VU: # en X estaba m.b' (vuelve a Y)
    EVT[m['X']].append((m['t'],m['d'],m['a'],m['X']));EVT[m['Y']].append((m['t'],m['d'],m['b'],m['Y']))
FLY=[dict(s=m['a'],de=m['a'],a=m['b'],t=m['t'],d=m['d'],g=1) for m in MV]+[dict(s=m['b'],de=m['b'],a=m['a'],t=m['t'],d=m['d'],g=1) for m in MV]+[dict(s=m['a'],de=m['X'],a=m['Y'],t=m['t'],d=m['d'],g=0) for m in VU]+[dict(s=m['b'],de=m['Y'],a=m['X'],t=m['t'],d=m['d'],g=0) for m in VU]
AT=.80 # momento del aterrizaje dentro del viaje
def terr(X,t):
    """(alma, vacio 0..1, frente 0..1, segundos desde que llego)"""
    r=(X,0.,1.,99.)
    for T,d,o,n in EVT.get(X,()):
        if t<T: break
        u=(t-T)/d
        if u<AT: r=(o,ss(u/.16),1.,99.)
        else: v=t-T-d*AT; r=(n,0.,cl(v/.75),v)
    return r
LOC_={}
def loc(S,t):
    p=S
    for f in FLY:
        if f['s']==S and t>=f['t']+f['d']*AT and f['t']+f['d']*AT>=LOC_.get(S,-1): p=f['a']
    return p
FLY.sort(key=lambda f:f['t'])
def volando(S,t): return any(f['s']==S and f['t']+f['d']*.10<=t<f['t']+f['d']*AT for f in FLY)
CARAEN={(3,'RU'):(63,58.5),(15,'RU'):(38,59),(8,'CN'):(104,35),(3,'US'):(-95,37),(14,'US'):(-99,38),(2,'US'):(-99,41),(2,'CA'):(-101,56),(12,'BR'):(-58,-10),(8,'AU'):(134,-24)}
def sitio(X,k=None): return CARAEN.get((k,X)) or POSC.get(X) or CEN[X]
@functools.lru_cache(700)
def oscura(S,n,L_):
    f=_fl(S,n)
    if L_>=8: return f
    q=L_/8; f=f.astype(np.float32); gr=f.mean(2,keepdims=True); return np.ascontiguousarray(((f*(1-.22*(1-q))+gr*.22*(1-q))*(.36+.64*q)).clip(0,255).astype(np.uint8))
MODO={}
def flag_(c,n=600):
    m=MODO.get(c)
    if m is None: return _fl(c,n)
    if m[0]=='hueco': return np.full((40,60,3),(74,62,54),np.uint8)
    return oscura(m[0],300 if n<=300 else 600 if n<=600 else 1200,m[1])
g.flag=flag_
_tn=functools.lru_cache(300)(lambda c:_fl(c,300).reshape(-1,3).mean(0)); g.tono=lambda c:_tn(MODO[c][0]) if c in MODO and MODO[c][0]!='hueco' else _tn(c); _ar.tono=lambda c:np.array(np.minimum(255,g.tono(c)*1.42),float)
@functools.lru_cache(200)
def tres(c):
    f=cv2.resize(_fl(c,300),(60,40),interpolation=cv2.INTER_AREA).reshape(-1,3).astype(np.float32); cv2.setRNGSeed(3); _,l,k=cv2.kmeans(f,3,None,(3,20,1.),2,cv2.KMEANS_PP_CENTERS); o=np.argsort(-np.bincount(l.ravel(),minlength=3)); return [tuple(float(v) for v in k[i][::-1]/255) for i in o]
GENTE=[]
for k,r in enumerate(CH):
    q=dict.fromkeys(l['c'] for l in I if l['r']==k and l['c']!='N')
    for z in(r['c'],r['c2']):
        if z and z[0]!='*': q[z]=None
    GENTE.append(list(q))
MUNDO=[(l['t']-.3,l['t']+l['d']+.35) for l in I if l['a']=='mundo']
def luz(X,S,t,kr):
    """cuanto brilla un territorio: solo quien habla, o el que acaba de mudarse, o los dos que nombra el narrador"""
    a=0.
    for l in I:
        if l['t']-.3>t: break
        if t>l['t']+l['d']+.5: continue
        w=ss((t-l['t']+.18)/.18)*(1-ss((t-l['t']-l['d']-.08)/.3))
        if l['c']==S: a=max(a,w)
        elif l['c']=='N' and l['a'].startswith('sw') and S in l['a'].split()[1:3]: a=max(a,.8*w)
    for T,d,o,n in EVT.get(X,()):
        if T-.3<t<T+d*AT+2.2: a=max(a,ss((t-T+.3)/.3)*(1-ss((t-T-d*AT-1.2)/.9)))
    for p,q in MUNDO:
        if S!=X: a=max(a,.72*ss((t-p)/.5)*(1-ss((t-q)/.4)))
    if t>TODOS-.3 and X in EVT: a=max(a,ss((t-TODOS+.3)/.4)*(1-ss((t-TODOS-4.)/1.)))
    return a
# ---------- camara: solo se mueve en los viajes; mientras hablan, quieta (empuje minimo)
CK=[]
QU=(0,0,-.006,0,0)
def pon_cam(t,lo,la,al,pi,he,du=1.1,dr=QU):
    if CK and t-CK[-1][0]<.2: CK.pop()
    CK.append((t,lo,la,cl(al,.10,2.95),pi*(1-ss((al-.75)/.6)),he*(1-ss((al-1.2)/.6)),du,dr))
def encuadre(X0,otros,k):
    """camara que mete a todos los que hablan en el plano, con el protagonista mas al centro"""
    if X0=='VA': return 9.3,41.6,.52
    P=[]
    for X in dict.fromkeys([X0,*otros]):
        lo,la=sitio(X,k); m=RAD.get(X,4)*(.62 if X==X0 else .30)
        if X=='VA': m=1.
        P.append((lo,la,min(m,13)))
    l0=P[0][0]; dl=[((p[0]-l0+180)%360-180,p[1],p[2]/max(.35,math.cos(rad(p[1]))),p[2]) for p in P]
    x0=min(a-c for a,b,c,d in dl);x1=max(a+c for a,b,c,d in dl);y0=min(b-d for a,b,c,d in dl);y1=max(b+d for a,b,c,d in dl)
    cy=(y0+y1)/2;ax=rad(x1-x0)/2*math.cos(rad(cy));ay=rad(y1-y0)/2;al=max(ax/.47,ay/.27)
    if al>1.: al=1.+(al-1.)*1.15
    return l0+(x0+x1)/2,cy-min(4,deg(al)*.035),cl(al,.17,2.0)
def mid(X,Y,u): return lonlat(slerp(v3(*CEN[X]),v3(*CEN[Y]),u))
def hablan(k,j,t):
    q=[]
    ls=[l for l in I if l['r']==k]
    for l in ls[j:]:
        w=l['a'].split()
        if l is not ls[j] and w and w[0] in('cam','sw','casa','mundo'): break
        if l['c']!='N': q.append(loc(l['c'],l['t']+.05))
    return q
NOCHE=next(i for i,q in enumerate(CH) if q['h']=='THAT NIGHT')
for k,r in enumerate(CH):
    ls=[l for l in I if l['r']==k]
    if r['c'][0]!='*' and not ls[0]['a'].startswith('cam') and k!=NOCHE:
        X=loc(r['c'],r['t0'])
        if k==0: pon_cam(-1,*encuadre('PK',['IN'],0),12,3,.01)
        elif X=='VA': pon_cam(r['t0']-.3,*encuadre('VA',[],k),10,0,1.2)
        else: a,b,al=encuadre(X,[],k); pon_cam(r['t0']-.3,a,b,al*1.12,12,3,1.2)
    for j,l in enumerate(ls):
        w=l['a'].split()
        if w and w[0]=='cam' and k!=NOCHE:
            X=loc(w[1],l['t']+.1); a,b,al=encuadre(X,hablan(k,j,l['t']),k); pon_cam(l['t']-.35,a,b,al,12,-3 if j%2 else 3,1.15)
        elif w and w[0]=='sw':
            m=next(m for m in MV if m['a']==w[1] and m['b']==w[2]); T,d=m['t'],m['d']; dd=math.acos(cl(float(v3(*CEN[w[1]])@v3(*CEN[w[2]])),-1,1)); al=cl(dd/2*1.75+.30,.45,2.05)
            if deg(dd)<95: a,b=mid(w[1],w[2],.5); pon_cam(T-.42,a,b-2,al,8,0,.85)
            else: a,b=mid(w[1],w[2],.27); pon_cam(T-.42,a,b,2.0,0,0,.8); a,b=mid(w[1],w[2],.74); pon_cam(T+.26*d,a,b,2.0,0,0,.42*d)
            a,b,al=encuadre(w[2],hablan(k,j+1,T),k); pon_cam(T+.70*d,a,b,al,12,3,1.15)
        elif w and w[0]=='mundo': pon_cam(l['t']-.3,20 if j else -20,25,2.3,0,0,1.5,(12 if j else 9,0,-.004,0,0))
        elif w and w[0]=='casa': pon_cam(l['t']-.3,35,25,2.35,0,0,1.5,(-7,0,-.004,0,0))
CK.sort(key=lambda k:k[0]); CT=[k[0] for k in CK]
def fijo(X,otros,k): a,b,al=encuadre(X,otros,k); return np.array([a,b,math.log(al),12*(1-ss((al-.75)/.6)),0.])
for f in FLY: suena('salta',f['t']); suena('golpe',f['t']+f['d']*AT,.5 if f['t']>TODOS-1 else 1.)
