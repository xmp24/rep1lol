from arte import *
import bisect
VO=json.load(open('vo.json')); T=dict(b1=5.9,b2=9.15,c1=12.6,c2=16.85,c3=19.65,d1=30.2,d2=40.2,e1=46.6,e2=48.3,f1=58.2,f2=61.02,f3=63.7,f4=64.4,g1=72.6,g2=75.05,h1=80.6); ORD=sorted(T,key=T.get); FIN=84.5; SALTO=(60.95,62.55)
# t lon lat alt pitch heading base | dur hump | deriva por s de (lon,lat,log alt,pitch,heading)
CK=[(-1,20,-6,9.,0,0,0,.01,0,(-3,0,-.10,0,0)),(.2,-62,24,2.05,0,0,0,4.0,0,(-4.5,0,-.01,0,0)),(4.85,-106.2,39.7,.40,57,-10,0,1.6,0,(.9,.05,-.02,0,2.2)),(8.85,-100,56.5,.82,32,3,0,1.2,.08,(-.8,.1,-.015,0,.5)),
(11.35,6.2,45.2,.215,48,-5,0,1.65,.9,(.14,.02,-.02,0,.9)),(16.5,9.4,44.3,.185,44,7,0,.9,.03,(-.1,.04,-.012,0,.6)),(19.4,8.2,46.4,.125,50,16,0,.8,.05,(-.03,0,-.02,0,1.)),(21.15,7.70,46.02,.028,40,80,.0004,1.9,0,(0,0,-.1,0,12)),(22.55,7.6585,45.976,.0050,67,196,.00075,2.2,0,(0,0,-.03,0,15)),
(27.5,2,36,.95,20,360,0,1.5,0,(-4,-3,.05,0,0)),(28.35,-54,-8,1.0,14,360,0,1.9,.18,(-.5,.1,-.012,0,0)),(33.95,-30,12,1.72,0,0,0,1.3,0,(-1.2,-.4,-.01,0,0)),(36.5,-54,-9.5,.70,20,0,0,1.6,0,(.3,0,-.015,0,1.2)),(39.35,29.6,26.0,.40,42,-12,0,1.5,.6,(.2,.05,-.014,0,1.5)),
(43.65,84,40,1.05,34,14,0,1.5,.10,(10,0,-.02,0,3)),(45.5,137.6,36.4,.46,36,10,0,1.25,.05,(.2,0,-.03,0,1.5)),(47.85,98,57,1.12,18,0,0,1.3,.12,(-1.2,0,-.012,0,.6)),(52.3,93,19,1.42,40,-4,0,1.7,.05,(.5,.2,-.012,0,1.6)),
(57.1,-99,48.5,.98,34,0,0,1.6,.5,(0,.05,-.008,0,.4)),(63.2,-98,48,.86,30,2,0,.7,0,(0,.1,-.01,0,.4)),(65.9,-33,27,1.56,12,-3,0,1.6,.10,(1.2,.2,-.014,0,1.2)),(71.15,157,-30.5,.92,24,0,0,1.6,.6,(1.1,-.5,-.02,0,.5)),(74.4,172.6,-41.3,.30,40,-12,0,.95,0,(.15,0,-.02,0,2)),(77.55,-14,17,1.78,0,0,0,2.4,.7,(8,0,-.006,0,0))]
def cam_t(t):
    def base(i): k=CK[i]; d=max(0,t-k[0]); w=k[9]; return np.array([k[1]+w[0]*d,k[2]+w[1]*d,math.log(k[3])+w[2]*d,k[4]+w[3]*d,k[5]+w[4]*d,k[6]],float)
    def val(i):
        a=base(i); k=CK[i]
        if i==0 or t>=k[0]+k[7]: return a
        b=val(i-1); u=s5((t-k[0])/k[7]); dl=(a[0]-b[0]+180)%360-180; dh=(a[4]-b[4]+180)%360-180; b=b.copy(); b[0]=a[0]-dl; b[4]=a[4]-dh; r=b+(a-b)*u; r[2]+=k[8]*math.sin(math.pi*u); return r
    return val(max(0,bisect.bisect_right([k[0] for k in CK],t)-1))
# bandera de cada país: (entra, sale)
FL=dict(US=[(1.7,10.9),(57.7,66.3)],CA=[(8.9,11.6),(57.7,66.3)],FR=[(12.25,21.0)],IT=[(16.45,21.0)],CH=[(19.3,21.3)],BR=[(29.2,39.6)],EG=[(39.9,44.3)],JP=[(46.35,48.6)],RU=[(48.05,52.6)],AU=[(72.0,76.9)],NZ=[(74.25,78.2)])
VUE=dict(FR=(34.5,(-65,-5.4),0),ES=(34.95,(-45.4,-8.0),6),DE=(35.4,(-55.4,-4.6),-6),JP=(35.85,(-51.5,-13.6),-58),GB=(36.3,(-50.6,-21.4),4)); VD=1.45
POB=dict(BD=(53.3,175.7),PH=(53.5,116.8),ID=(53.85,285.7),CN=(54.25,1416.1),IN=(54.7,1463.9)); PF=57.0
OL=(1.5,4.75); TF=78.3
SK=[(0,-150,8),(1,-60,26),(11.5,-10,34),(20.5,60,30),(28,-40,20),(39.6,0,34),(44.5,120,24),(57.3,-120,26),(66,-50,28),(71.4,150,-8),(77.8,-30,24)]
def sol_t(t):
    if 47.9<t<52.9: q=ss((t-47.9)/.9)*(1-ss((t-52.1)/.8)); a=v3(120,24); b=v3(-86,-30); r=a*(1-q)+b*q; return r/np.linalg.norm(r)
    i=max(0,bisect.bisect_right([k[0] for k in SK],t)-1); a=v3(*SK[i][1:])
    if i: b=v3(*SK[i-1][1:]); r=slerp(b,a,ss((t-SK[i][0])/(2.6 if i==1 else 1.4))); return r/np.linalg.norm(r)
    return a
def habla(c,t):
    for i in ORD:
        v=VO[i]
        if v['c']==c and T[i]<=t<T[i]+v['d']: return i,t-T[i]
    return None,0
def boca(c,t):
    i,u=habla(c,t)
    if not i: return 0,.5
    e=VO[i]['env']; a=int(u*60); f=lambda j:e[min(max(j,0),len(e)-1)]; b=(f(a)+f(a+1)+f(a-1))/3; k=max(0,bisect.bisect_right(VO[i]['w'],u)-1); w=VO[i]['s'].split()[k].lower(); an=.95 if any(x in w for x in('ee','i','e','a')) else .45; an=.12 if any(x in w for x in('oo','ow','you','woah','who','oh','ou')) else an; return cl(b*1.05-.06),an
EXK=dict(IN=[(0,'alucina'),(56,'feliz')],CN=[(0,'listo')],ID=[(0,'sorpresa'),(55,'feliz')],BD=[(0,'miedo')],PH=[(0,'feliz')],US=[(0,'feliz'),(5.8,'alucina'),(9,'feliz'),(57,'listo'),(58.2,'feliz'),(60.7,'alucina'),(62.5,'miedo'),(63.6,'triste'),(64.4,'dientes')],CA=[(0,'duda'),(11,'feliz'),(57,'meh'),(59,'duda'),(60.6,'miedo'),(62.55,'sorpresa'),(63.2,'triste'),(64.3,'enfado')],FR=[(0,'feliz'),(12,'alucina'),(14.4,'listo'),(16.9,'sorpresa'),(18,'enfado'),(34,'sorpresa'),(36,'feliz'),(77,'listo')],IT=[(0,'enfado'),(77,'feliz')],CH=[(0,'meh')],BR=[(0,'alucina'),(32,'feliz'),(34.4,'sorpresa'),(37.5,'listo')],EG=[(0,'meh'),(41.6,'triste')],JP=[(0,'alucina'),(47.8,'feliz')],RU=[(0,'sueno'),(48.3,'enfado'),(49.4,'sueno'),(77,'meh')],NZ=[(0,'alucina')],AU=[(0,'duda'),(74,'sorpresa'),(77,'feliz')],ES=[(0,'miedo'),(36.3,'feliz')],DE=[(0,'dientes'),(37,'listo')],GB=[(0,'sorpresa'),(37.6,'meh')])
RE=['feliz','listo','meh','feliz','sorpresa','listo','alucina','sueno','duda']
def expr(c,t):
    K=EXK.get(c)
    if not K: return EX[RE[sum(map(ord,c))%len(RE)]]
    i=max(0,bisect.bisect_right([k[0] for k in K],t)-1); a=np.array(EX[K[i][1]],float)
    if i: a=np.array(EX[K[i-1][1]])*(1-eo((t-K[i][0])/.2))+a*eo((t-K[i][0])/.2)
    return tuple(a)
MIR=[(16.8,19.5,{'FR':'IT','IT':'FR'}),(19.5,21,{'FR':'CH','IT':'CH'}),(9.1,11,{'US':'CA'}),(58,60.9,{'US':'CA','CA':'US'}),(60.9,66.4,{'US':'CA','CA':'US'}),(72.4,74.5,{'AU':'NZ'}),(74.5,77,{'AU':'NZ'})]
def mira(c,t):
    h=sum(map(ord,c)); q=t*.8+h*.37; s=math.floor(q); r=lambda n,k:math.sin(n*12.9898+k*78.233+h)*43758.5453%1*2-1; f=eo((q-s)/.12); a=np.array([.6*(r(s-1,1)*(1-f)+r(s,1)*f),.32*(r(s-1,2)*(1-f)+r(s,2)*f)])
    for x,y,d in MIR:
        if x<=t<y and c in d: g,q=G[c]['c'],G[d[c]]['c']; v=np.array([(q[0]-g[0]+180)%360-180,-(q[1]-g[1])]); v=v/np.linalg.norm(v)*.95; u=eo((t-x)/.2); return tuple(a*(1-u)+v*u)
    return tuple(a)
def parp(c,t): p=(t+sum(map(ord,c))*.37)%3.3; return math.sin(cl(p/.16)*math.pi) if p<.16 else 0
OL_=v3(-98,39)
def onda_t(c,t):
    """radio de inundación, alfa, u desde la entrada"""
    r=None
    if OL[0]<t<OL[1]+.6: # ola inicial mundial
        d=math.acos(cl(float(v3(*G[c]['c'])@OL_),-1,1)); t0=OL[0]+d/math.pi*1.7; u=t-t0
        if u>0 and c!='US': return (9. if u>.7 else u*.9+.001),1-ss((t-OL[1]+.45*(1-d/math.pi))/.45),u
    if t>TF: d=math.acos(cl(float(v3(*G[c]['c'])@OL_),-1,1)); u=t-TF-d/math.pi*1.7; r=((9. if u>.7 else u*.9+.001),1,u) if u>0 else None
    for a,b in FL.get(c,()):
        if a<t<b+.45: u=t-a; return (9. if u>1.5 else u*(.15 if G[c]['r']<8 else .62)+.001),1-ss((t-b)/.4),u
    return r
def est(c,t,al):
    """lista de (estado) para dibujar el país"""
    s=dict(h=0.,esc=1.); w=onda_t(c,t); i,u=habla(c,t); act=w is not None
    if c in VUE and VUE[c][0]<t<39.7: # vuela a su tamaño real
        t0,dst,gi=VUE[c]; q=(t-t0)/VD; e=s5(q); org=G[c]['c']; X=slerp(v3(*org),v3(*dst),e); s['Rm']=rota(org,lonlat(X),gi*e+(1-e)*0+18*math.sin(math.pi*cl(q))*(1 if gi>=0 else -1)); s['h']=.012+.16*math.sin(math.pi*cl(q))+.010*(1-mue(t-t0-VD,2.2,5)) if q>1 else .012+.16*math.sin(math.pi*cl(q)); s['grosor']=.011; s['esc']=1+.10*math.sin(math.pi*cl(q)); s['onda']=9.; s['alfa']=ss((t-t0)/.2)*(1-ss((t-39.2)/.4)); s['halo']=(90,210,255,.9*math.exp(-max(0,t-t0-VD)*3)) if q>1 else (255,235,200,.35); s['amin']=.25; s['u']=t-t0+.4; s['vuela']=q<1.02; return s
    if c in POB and POB[c][0]<t<PF+.7:
        t0,v=POB[c]; q=mue(t-t0,1.5,3.4)*(1-ss((t-PF)/.55)); s['h']=.004+.17*v/1464*max(0,q); s['onda']=9.; s['alfa']=ss((t-t0)/.25)*(1-ss((t-PF-.4)/.25)); s['canto']=1; s['u']=t-t0; s['torre']=v; s['amin']=.12; s['halo']=(90,210,255,.55*math.exp(-(t-t0)*1.6)); return s
    if not act: return None
    s['onda'],s['alfa'],s['u']=w; q=w[2]
    if t<OL[1]+.6 or t>TF: s['h']=al*.010*mue(q-.1,2.4,4.5) if q<3 else al*.010
    else: s['h']=al*.030*mue(q-.12,2.4,4.2)*(1-.62*ss((q-1.5)/.6))
    if i: b=boca(c,t)[0]; s['h']+=al*.016*b; s['esc']=1+.012*b
    s['mtn']=1. if al<.6 else 0
    if c=='BR' and t>34.2: s['pcara']=(-41.6,-15.2); s['tcara']=1-.62*ss((t-34.2)/.3)
    if c=='EG': s['tcara']=.85
    if q<1.6: s['halo']=(120,225,255,(.9 if c in FL and not(t<OL[1] or t>TF) else .30)*(1-q/1.6)*ss(q/.15))
    for a,b,k in((31.4,33.8,'BR'),(9.2,11,'CA'),(20.0,21.0,'CH'),(41.4,43.6,'EG')):
        if c==k and a<t<b: s['halo']=((90,205,255) if k!='CH' else (255,250,245))+((.55+.35*math.sin((t-a)*6))*ss((t-a)/.25)*ss((b-t)/.25),)
    if c=='US' and t>57:
        a,b=SALTO; dla=0
        if a-.42<t<a: s['esc']*=1-.05*ss((t-a+.42)/.3); s['h']*=1-ss((t-a+.42)/.3)
        if a<=t<b: q=(t-a)/(b-a); s['h']=.012+.27*4*q*(1-q); dla=6.5*ss(q); s['esc']=1+.10*math.sin(math.pi*q)
        if b<=t<b+.85: q=(t-b)/.85; dla=6.5*(1-s5((q-.35)/.65)); s['h']=.012+.05*math.sin(math.pi*cl((q-.35)/.65)); s['esc']=1-.10*math.exp(-q*7)*math.cos(q*22)
        if a<=t<b+.85: g=G['US']['c']; s['Rm']=rota(g,(g[0],g[1]+dla),9*math.sin(math.pi*cl((t-a)/(b-a)))); s['grosor']=.03; s['sin']=50; s['alto']=1
    if c=='CA' and 0<t-SALTO[1]<1.6: q=t-SALTO[1]; s['esc']*=1-.08*math.exp(-q*3.2)*math.cos(q*20)
    if t>81.5: q=(t*2.1+sum(map(ord,c))*.13)%1; s['h']+=.012*abs(math.sin(q*math.pi))*ss((t-81.5)/.5)
    return s
# ---------- espacio
rng=np.random.RandomState(7); ST=rng.normal(size=(3200,3)); ST/=np.linalg.norm(ST,axis=1)[:,None]; SM=rng.random(3200)**3.2; PV=np.stack([rng.random(60)*W,rng.random(60)*H,rng.random(60)*4+1.4,rng.random(60)*6.28],1)
yy,xx=np.mgrid[0:H:8,0:W:8].astype(np.float32); xx/=Z; yy/=Z; hh_,ww_=xx.shape
VIG=1-.40*np.clip((np.hypot((xx-960)/1920,(yy-540)/1080)-.36)/.42,0,1)**1.5; VIG=cv2.merge([cv2.resize((VIG*255).astype(np.uint8),(W,H),interpolation=cv2.INTER_LINEAR)]*3)
def neb():
    r=np.random.RandomState(3); a=np.zeros((hh_,ww_,3),np.float32); a[:]=(30,13,9); n=sum(cv2.resize(r.random((3*2**k,5*2**k)).astype(np.float32),(ww_,hh_),interpolation=cv2.INTER_CUBIC)/1.7**k for k in range(5)); n=(n-n.min())/np.ptp(n); g=np.exp(-np.hypot((xx-80)/980,(yy+60)/680)**1.6); a+=g[...,None]*np.array([50,66,104],np.float32); a+=(np.clip(n-.45,0,1)*1.5*np.exp(-np.hypot((xx-1700)/900,(yy-700)/700)**2))[...,None]*np.array([95,34,52],np.float32); a+=(np.clip(n-.5,0,1)*1.1)[...,None]*np.array([70,38,24],np.float32); return cv2.resize(a.clip(0,255).astype(np.uint8),(W,H),interpolation=cv2.INTER_CUBIC)
NEB=neb()
def espacio(cam,t):
    F=NEB.copy(); z=ST@cam.f; ok=z>.2; s=np.stack([ST@cam.r/np.maximum(z,.1)*FOCO*.8+W/2,-(ST@cam.u)/np.maximum(z,.1)*FOCO*.8+H/2],1)
    for i in np.where(ok&(s[:,0]>0)&(s[:,0]<W)&(s[:,1]>0)&(s[:,1]<H))[0]:
        b=(.35+.65*SM[i])*(.78+.22*math.sin(t*3+i)); r=(.55+1.5*SM[i])*Z; c=((255,235,215),(255,255,255),(200,225,255))[i%3]; p=(int(s[i,0]*16),int(s[i,1]*16))
        if SM[i]>.55: cv2.circle(F,p,int(r*3.2*16),tuple(int(F[min(H-1,p[1]//16),min(W-1,p[0]//16)][k]*.7+c[k]*.13*b) for k in range(3)),-1,cv2.LINE_AA,4)
        cv2.circle(F,p,int(r*16),tuple(int(v*b) for v in c),-1,cv2.LINE_AA,4)
    return F
def rayos(t):
    a=np.arctan2(yy+140,xx+160); d=np.hypot(yy+140,xx+160); r=.5+.5*np.sin(a*23+t*.22)*np.sin(a*41-t*.31+1)*np.sin(a*11+t*.13); r=r**2*np.exp(-d/1150)*.34; return cv2.resize((r[...,None]*np.array([120,175,255])).clip(0,255).astype(np.uint8),(W,H),interpolation=cv2.INTER_LINEAR)
NIEB=[4.95,11.95,28.3,40.0,57.75,71.8]
def niebla(F,t):
    a=max([math.exp(-((t-c)/.20)**2) for c in NIEB]); 
    if a>.02: g=(np.exp(-np.hypot((xx-300)/1500,(yy-150)/1000)**2)*.75+.25)*a*.62; g=cv2.resize((g*255).astype(np.uint8),(W,H),interpolation=cv2.INTER_LINEAR); g3=cv2.merge([g]*3); F[:]=cv2.add(cv2.multiply(F,255-g3,scale=1/255),cv2.multiply(np.full_like(F,(168,196,226)),g3,scale=1/255))
def brillo_(F):
    q=cv2.resize(F,(W//4,H//4),interpolation=cv2.INTER_AREA); q=cv2.subtract(q,np.full_like(q,196)); b=cv2.addWeighted(cv2.GaussianBlur(q,(0,0),4*Z),.8,cv2.GaussianBlur(q,(0,0),14*Z),.7,0); F[:]=cv2.add(F,cv2.convertScaleAbs(cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR),alpha=.62))
# ---------- subtítulos
def subt(F,t):
    for n,i in enumerate(ORD):
        v=VO[i]; fin=min(T[i]+v['d']+.2,T[ORD[n+1]]-.04 if n+1<len(ORD) else 99)
        if T[i]-.05<=t<fin:
            w=v['s'].split(); tw=v['w']; cor=[0]; 
            for k in range(1,len(w)):
                if k-cor[-1]>=5 or (k-cor[-1]>=2 and w[k-1][-1] in '!?.' and len(w)>5): cor.append(k)
            cor.append(len(w)); u=t-T[i]; j=max(0,bisect.bisect_right([tw[c] for c in cor[:-1]],u+.08)-1); a,b=cor[j],cor[j+1]; ws=w[a:b]; tam=60; sp=17*Z; L_=[ancho(x,tam*Z) for x in ws]; x=W/2-(sum(L_)+sp*(len(ws)-1))/2; al=min(1,(fin-t)/.12); ini=u-tw[a]+.08; dy=14*(1-eo(ini/.16))*Z if j or 1 else 0
            for k,(s,l) in enumerate(zip(ws,L_)):
                q=u-tw[a+k]+.03; pon(F,rot(s,tam,'gris' if q<0 else 'blanco'),x+l/2,972*Z+dy,(1+.13*math.exp(-q*11)*math.cos(q*16) if q>0 else 1.),al*cl(ini/.1+.2)); x+=l+sp
# ---------- extras
def nieve(cx,t,a):
    r=np.random.RandomState(5)
    for i in range(230): d=r.random()**2*.9+.1; x=(r.random()*1.2*W+t*60*Z*(d*1.6)+40*Z*math.sin(t*1.3+i))%(1.1*W)-.05*W; y=(r.random()*H+t*(90+330*d)*Z)%(1.08*H)-.04*H; cx.arc(x,y,(1.2+6.2*d*d)*Z,0,7); cx.set_source_rgba(1,1,1,a*(.75-.45*d)); cx.fill()
def arena(cx,t,a):
    r=np.random.RandomState(6)
    for i in range(170): d=r.random()**1.6; x=(r.random()*1.4*W+t*(420+1300*d)*Z)%(1.4*W)-.2*W; y=r.random()*H+26*Z*math.sin(t*2+i+x/W*5); l=(40+220*d)*Z; cx.move_to(x,y); cx.curve_to(x-l*.3,y+5*Z*math.sin(i),x-l*.7,y-6*Z*math.sin(i*2),x-l,y+3*Z); cx.set_source(lg(x,0,x-l,0,(0,1,.88,.62,a*(.15+.5*d)),(1,1,.85,.55,0))); cx.set_line_width((1.2+3.6*d)*Z); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.stroke()
def piramide(cx,x,y,s,u):
    z=entra(u)
    if z<=.02: return
    cx.save(); cx.translate(x,y); cx.scale(s*Z*z,s*Z*z*(1+.12*math.exp(-u*5)*math.sin(u*22))); ink=(.16,.09,.05); cx.set_line_join(ca.LINE_JOIN_ROUND); cx.save(); cx.scale(1,.24); cx.arc(12,0,96,0,7); cx.restore(); cx.set_source_rgba(.1,.04,0,.32); cx.fill()
    a,b,c,p=(-84,0),(26,16),(84,-6),(0,-112)
    for A_,B_,g in((a,b,((0,1,.86,.52),(1,.88,.62,.30))),(b,c,((0,.72,.47,.22),(1,.50,.30,.14)))):
        cx.move_to(*A_); cx.line_to(*B_); cx.line_to(*p); cx.close_path(); cx.set_source(lg(0,-112,0,16,*g)); cx.fill_preserve(); cx.save(); cx.clip()
        for j in range(1,9):
            q=j/9; l=np.array(p)+(np.array(A_)-p)*q; m=np.array(p)+(np.array(B_)-p)*q; cx.move_to(*l); cx.line_to(*m); cx.set_source_rgba(.25,.12,.04,.42); cx.set_line_width(1.7); cx.stroke()
            for k in range(j+1): e=l+(m-l)*((k+.5*(j%2))/(j+.5)); cx.move_to(*e); cx.line_to(e[0],e[1]+11); cx.set_line_width(1.2); cx.stroke()
        cx.restore()
    cx.move_to(*a); cx.line_to(*b); cx.line_to(*c); cx.line_to(*p); cx.close_path(); cx.move_to(*b); cx.line_to(*p); cx.set_source_rgb(*ink); cx.set_line_width(4.6); cx.stroke(); cx.move_to(-13,-94); cx.line_to(4,-93); cx.line_to(12,-96); cx.line_to(*p); cx.close_path(); cx.set_source_rgb(1,.93,.62); cx.fill_preserve(); cx.set_source_rgb(*ink); cx.set_line_width(3); cx.stroke(); cx.restore()
def chispas(cx,x,y,u,n=40,sd=1,col=((1,.95,.6),(1,.7,.2),(1,1,1)),R=300):
    if not 0<u<1: return
    r=np.random.RandomState(sd); cx.save(); cx.set_line_cap(ca.LINE_CAP_ROUND)
    for i in range(n): a=r.random()*6.28; v=(.3+.7*r.random())*R*Z; d0,d1=v*eo(u),v*eo(max(0,u-.16)); g=90*Z*u*u; cx.move_to(x+math.cos(a)*d0,y+math.sin(a)*d0*.8+g); cx.line_to(x+math.cos(a)*d1,y+math.sin(a)*d1*.8+g*.8); cx.set_source_rgba(*col[i%len(col)],1-u); cx.set_line_width((2+5*r.random())*Z*(1-u)+.5); cx.stroke()
    if u<.3: q=u/.3; cx.arc(x,y,(30+120*q)*Z,0,7); cx.set_source(rg(x,y,0,(30+120*q)*Z,(0,1,1,.9,.9*(1-q)),(1,1,.8,.3,0))); cx.fill()
    cx.restore()
def polvo(cx,x,y,u,n=40,sd=1):
    if not 0<u<1: return
    r=np.random.RandomState(sd)
    for i in range(n): a=r.random()*6.28; d=(90+360*r.random())*Z*eo(u); q=(16+40*r.random())*Z*(1-u*.5); X,Y=x+math.cos(a)*d,y+math.sin(a)*d*.55-60*Z*u; k=.6*(1-u)*min(1,u*9); cx.arc(X,Y,q,0,7); cx.set_source(rg(X,Y,0,q,(0,.99,.96,.90,k),(.6,.93,.88,.80,k*.8),(1,.85,.80,.72,0),fx=X-q*.3,fy=Y-q*.3)); cx.fill()
def confeti(cx,x,y,u,sd=2):
    if not 0<u<2.4: return
    r=np.random.RandomState(sd); C_=[(1,.84,.2),(.36,.89,.5),(.95,.25,.30),(.35,.65,1),(1,1,1),(.75,.45,1)]
    for i in range(170): a=r.random()*6.28; v=(300+860*r.random())*Z; k=(1-math.exp(-2.4*u))/2; X=x+math.cos(a)*v*k; Y=y+math.sin(a)*v*k-170*Z*u+340*Z*u*u*.5; f=math.cos(u*(7+5*r.random())+i); cx.save(); cx.translate(X,Y); cx.rotate(a+u*(4+6*r.random())); cx.scale(1,abs(f)+.12); c=C_[i%6]; rr(cx,-9*Z,-5.5*Z,18*Z,11*Z,3*Z); cx.set_source_rgba(*[min(1,v_*(1.12 if f>0 else .72)) for v_ in c],cl((2.4-u)*1.6)); cx.fill(); cx.restore()
CI=[(37.6,55.75),(116.4,39.9),(77.2,28.6),(139.7,35.7),(55.3,25.2),(82.9,55),(103.8,1.35),(121.5,31.2),(30.5,50.45),(69.2,41.3),(135,48.4)]; AR=[(0,1),(1,3),(0,5),(5,10),(2,4),(2,6),(1,7),(8,0),(9,2),(0,9),(6,7),(4,0),(10,3)]
def luces(cam,t):
    s,cx=lienzo(); cx.set_line_cap(ca.LINE_CAP_ROUND)
    for i,(a,b) in enumerate(AR):
        u=(t-49.0-i*.12)/.8; al=ss(u*3)*(1-ss((t-52.0)/.4))
        if u<=0 or al<=0: continue
        C_=camino(v3(*CI[a]),v3(*CI[b]),64); d=math.acos(cl(float(C_[0]@C_[-1]),-1,1)); w=np.linspace(0,1,64); p,v=cam.pr(C_*(1+d*.55*4*w*(1-w)*.5+.002)[:,None]); n=int(cl(u)*63)+1; p,v=p[:n],v[:n]; p=p[v]
        if len(p)<3: continue
        c=((.35,.85,1),(1,.75,.30),(.75,.55,1))[i%3]
        for k,q in((13,.10),(7,.20),(3,.9)): linea(cx,p,k*Z,(*[x*q*al for x in c],1) if 0 else (*c,q*al))
        for j in range(3):
            k=((t*.65+j/3+i*.21)%1); m=int(k*(len(p)-1)); X,Y=p[m]; R=15*Z; cx.arc(X,Y,R,0,7); cx.set_source(rg(X,Y,0,R,(0,1,1,1,al),(.25,*c,.8*al),(1,*c,0))); cx.fill()
    for i,c in enumerate(CI):
        u=t-48.9-i*.07; al=ss(u/.2)*(1-ss((t-52.0)/.4)); (p,v)=cam.p1(v3(*c)*1.002)
        if u>0 and v: R=(20+5*math.sin(t*5+i))*Z; cx.arc(*p,R,0,7); cx.set_source(rg(*p,0,R,(0,1,1,1,al),(.22,1,.9,.6,al),(1,1,.6,.2,0))); cx.fill(); q=(t*.8+i*.3)%1; cx.arc(*p,40*Z*q,0,7); cx.set_source_rgba(1,.9,.6,al*(1-q)*.6); cx.set_line_width(2*Z); cx.stroke()
    return s
def hud(cx,cam,t):
    a=ss((t-21.3)/.3)*(1-ss((t-29.2)/.4))
    if a<=0: return
    km=(cam.d-1)*6371; x,y=70*Z,820*Z; cx.push_group(); rr(cx,x,y,372*Z,122*Z,20*Z); cx.set_source(lg(0,y,0,y+122*Z,(0,.13,.19,.42,.93),(1,.045,.07,.20,.93))); cx.fill_preserve(); cx.set_source_rgb(1,.80,.26); cx.set_line_width(3*Z); cx.stroke(); traza(cx,'ALTITUDE',x+26*Z,y+38*Z,25*Z,tr=2*Z); cx.set_source_rgb(1,.80,.26); cx.fill(); traza(cx,f'{km:,.0f} km' if km>=100 else f'{km:.1f} km',x+26*Z,y+94*Z,56*Z); cx.set_source_rgb(1,1,1); cx.fill(); q=cl((math.log(max(km,8))-math.log(8))/(math.log(12000)-math.log(8))); X=x+338*Z
    rr(cx,X-5*Z,y+18*Z,10*Z,86*Z,5*Z); cx.set_source_rgba(1,1,1,.22); cx.fill(); rr(cx,X-5*Z,y+18*Z+86*Z*(1-q),10*Z,86*Z*q+1,5*Z); cx.set_source(lg(0,y+18*Z,0,y+104*Z,(0,.45,.9,1),(1,1,.75,.2))); cx.fill(); cx.arc(X,y+18*Z+86*Z*(1-q),10*Z,0,7); cx.set_source_rgb(1,1,1); cx.fill(); cx.pop_group_to_source(); cx.paint_with_alpha(a)
    b=a*(1-ss((t-25)/.4)); L_=60*Z; m=40*Z+20*Z*math.sin(t*3)
    if b>0:
        cx.set_line_cap(ca.LINE_CAP_ROUND)
        for sx in(-1,1):
            for sy in(-1,1): X,Y=W/2+sx*(330*Z+m),H/2+sy*(215*Z+m); cx.move_to(X-sx*L_,Y); cx.line_to(X,Y); cx.line_to(X,Y-sy*L_)
        cx.set_source_rgba(0,.02,.08,.5*b); cx.set_line_width(9*Z); cx.stroke_preserve(); cx.set_source_rgba(1,1,1,.95*b); cx.set_line_width(5*Z); cx.stroke()
def cuadro(t):
    q=cam_t(t); sh=0
    for a,k in((SALTO[1],30),(18.45,12),(74.75,8),(0,0)):
        if 0<t-a<.6: sh+=k*(1-(t-a)/.6)**2
    cam=Cam(*q[:2],math.exp(q[2]),q[3],q[4],sh*math.sin(t*83),sh*math.cos(t*71),base=q[5]); al=cam.al
    k=cl((math.log(al)-math.log(.004))/(math.log(.4)-math.log(.004))); E.ex=(1.6+(7.6-1.6)*k*k)*(1-ss((al-.5)/.42))/6371000; E.ex=0 if E.ex*6371000<.05 else E.ex
    if 53<t<57.4 or 60.5<t<63.6: E.ex=0
    E.hm=8849. if not 11.8<t<27.9 else 4900.; E.sol=sol_t(t).astype(np.float32); E.rot=t*.0006; E.noche=ss((t-47.95)/.6)*(1-ss((t-52.2)/.7)); nub=.50*ss((al-.35)/.6)
    F=espacio(cam,t); globo(F,cam,nub); act=[]
    for c in G:
        s=est(c,t,al)
        if s: act.append((c,s))
    fronteras(F,cam,.62*(1-.5*E.noche))
    dim=.42*ss((t-31.2)/.4)*(1-ss((t-33.9)/.4))+.30*ss((t-9.2)/.3)*(1-ss((t-11.1)/.4))+.34*ss((t-53.2)/.4)*(1-ss((t-57)/.4))
    if dim>.01: F[:]=cv2.convertScaleAbs(F,alpha=1-dim)
    lej=lambda a:-float((v3(*G[a[0]]['c'])@cam.P)); bajo=[a for a in act if not a[1].get('alto') and not a[1].get('Rm') is not None or (a[1].get('Rm') is not None and not a[1].get('alto') and not a[1].get('vuela'))]; aire=[a for a in act if a not in bajo]
    bajo.sort(key=lambda a:((0 if a[1].get('Rm') is None else 1),-lej(a) if a[1].get('torre') else -99))
    if any(a[1].get('alto') for a in aire): bajo.insert(0,('US',dict(h=.004,onda=9.,solo=50,u=0,mudo=1)))
    def caras(L_,cx):
        for c,s in L_:
            u=s.get('u',9)-.42
            if u<=0 or s.get('mudo'): continue
            b,an=boca(c,t); z=mue(u,2.6,6) if u<1.5 else 1.; ap=1+.03*math.sin(t*2.2+sum(map(ord,c)))+.10*b
            if c=='CA' and 0<t-SALTO[1]<1.2: k_=t-SALTO[1]; ap*=1-.42*math.exp(-k_*4)*abs(math.cos(k_*16))
            ce=(b*.7*(.5+.5*math.sin(t*9)),b*.7) if b else (0,0); cara(cx,cam,c,expr(c,t),mira(c,t),b,an,parp(c,t),s,s.get('alfa',1),ap,max(.02,z),0.,ce)
    for c,s in bajo: som_pais(cam,c,s,.45)
    echa_sombra(F,2.6)
    for c,s in bajo: pais(F,cam,c,s)
    S,cx=lienzo(); caras(bajo,cx); mezcla(F,S)
    if E.noche>.3: mezcla(F,luces(cam,t),False)
    # flechas, rutas y objetos
    S,cx=lienzo(); S2,c2=lienzo(); p1=lambda lo,la,h=.0:cam.p1(v3(lo,la)*(1+h+E.ex*float(altura(lo,la)[0])))
    MB=v3(6.87,45.83); MBh=1+E.ex*4000+.006
    if 15.2<t<20.6:
        a=flecha(cx,cam,v3(.6,43.75),MB,eo((t-15.3)/.75)*(.93-.07*eo((t-18.45)/.2)),t,((.12,.25,.78),(1,1,1),(.93,.16,.22)),.017,.0098,s5((t-19.35)/.6))
        b=flecha(cx,cam,v3(12.4,41.9),MB,eo((t-17.7)/.75)*.93,t,((.05,.62,.30),(1,1,1),(.90,.18,.22)),.017,.0098,s5((t-19.35)/.6)) if t>17.6 else None
        X,_=cam.p1(MB*MBh); chispas(c2,*X,(t-18.45)/.8,54,3); onda(c2,*X,t-18.45,170,(1,.92,.6))
    if 7.1<t<9.2: X,v=p1(-106.445,39.118); cartel(c2,*X,X[0]-330*Z,X[1]-215*Z,t-7.2,'MOUNT ELBERT','4,401 m','US',1.85)
    if 9.3<t<12: nieve(c2,t,ss((t-9.4)/.5)*(1-ss((t-11.3)/.5)))
    if 24.9<t<28: X,v=p1(7.6585,45.9763); cartel(c2,*X,X[0]+340*Z,X[1]-170*Z,t-25.0,'MATTERHORN','4,478 m','CH',2.7)
    hud(c2,cam,t)
    if 40<t<44.6: arena(c2,t,ss((t-40.9)/.6)*(1-ss((t-43.8)/.6)))
    if 42.2<t<44.3:
        for i,(lo,la,s_) in enumerate(((31.6,30.4,.95),(30.1,30.6,.74),(32.9,29.4,.60))): X,v=p1(lo,la); piramide(cx,X[0],X[1],s_*1.05,(t-42.3-i*.13)*(1 if t<43.9 else max(0,1-(t-43.9)*3)) if t<43.9 else max(0,.25-(t-43.9)))
    if 43.3<t<48.4:
        A,B=v3(31.2,30.0),v3(139.7,35.7); u=s5((t-43.75)/2.55)*.985+.001; al_=1-ss((t-46.9)/.3)
        if t>43.7 and al_>0: p,a,v,g=ruta(cx,cam,A,B,u,t,(1,.80,.22),.055,7); av=(p,a,v,g)
        else: av=None
        X,v=p1(31.2,30.0); chincheta(cx,*X,t-43.4,'EG',.95,(.96,.70,.16),3.) if v else None; X,v=p1(139.7,35.7); (chincheta(c2,*X,t-45.6,'JP',1.05,(.94,.24,.26),1.1),onda(c2,*X,t-46.35,130)) if v and t>45.6 else None
        if av and t<46.75: p,a,v,g=av; sombra(np.array([[math.cos(a+k)*r*Z,math.sin(a+k)*r*Z*.8] for k,r in((0,60),(1.75,66),(3.14,60),(4.53,66))])*.9+g+[26*Z,34*Z],.42); avion(c2,p[0],p[1],a,1.45*(1-ss((t-46.45)/.3)),t,(.94,.24,.26),math.sin(t*1.7)*.6)
    if 61<t<65:
        X=v3(-98,55); onda3(cx,cam,X,(t-SALTO[1])/.9,34); p,_=cam.p1(X); polvo(cx,*p,(t-SALTO[1])/1.1,52); chispas(c2,*p,(t-SALTO[1])/.6,30,5,((1,1,1),(1,.9,.6)),420)
    if 66.2<t<72:
        k=1-ss((t-71.1)/.4); sal=s5((t-70.5)/.9)
        flecha(cx,cam,v3(-80,38),v3(1.5,46.5),eo((t-66.9)/1.1)*.97,t,((.16,.25,.62),(1,1,1),(.87,.16,.24)),.13,.034,sal)
        flecha(cx,cam,v3(-47,-12),v3(17,4),eo((t-67.6)/1.0)*.97,t,((.06,.62,.27),(1,.84,.10),(.06,.62,.27)),.10,.030,sal)
        flecha(cx,cam,v3(8,18),v3(-3.5,39),eo((t-68.4)/.8)*.96,t,((1,.60,.10),(1,.76,.20)),.09,.026,sal)
        if k>.02 and t>67.9: p,a,v,g=ruta(cx,cam,v3(-3.7,40.4),v3(-72,5),s5((t-68)/2.9)*.98+.002,t,(.45,.92,1),.10,6); avion(c2,*p,a,1.25*k*entra(t-68),t,(.20,.50,.95),math.sin(t*1.7)*.5); sombra(np.array([[math.cos(a+k_)*r*Z,math.sin(a+k_)*r*Z*.8] for k_,r in((0,60),(1.75,66),(3.14,60),(4.53,66))])*.8+g+[20*Z,26*Z],.36)
        if k>.02 and t>67.3: p,a,v,g=ruta(cx,cam,v3(-17.8,21),v3(-58,16),s5((t-67.3)/4.2)*.9+.05,t,(1,1,1),0,4); barco(c2,*g,a,.95*k*entra(t-67.4),t)
        for lo,la,c,t0,co in((-80,38,'US',66.8,(.30,.42,.95)),(1.5,46.5,'FR',67.9,(.94,.24,.26)),(17,4,None,68.5,(1,.70,.15))):
            X,v=p1(lo,la); chincheta(c2,*X,(t-t0),c or 'CM',.92,co,71.2-t0) if v and t>t0 else None; onda(c2,*X,t-t0-.1,90) if v else None
    if 74.9<t<78:
        X,v=p1(*G['NZ']['c']); k=np.linspace(0,1,90); a=-2.2+k*13.4; r=1+.035*np.sin(a*3)+k*.05; pt=np.stack([X[0]+(20+250*r*np.cos(a))*Z,X[1]+(-60+225*r*np.sin(a))*Z],1); u=ss((t-75.0)/.55); marcador(c2,pt,u,14) if t<77.5 else None
        if 75.5<t<77.5:
            q=6*math.sin(t*9)*Z; P=np.array([[X[0]+560*Z+q,X[1]+20*Z],[X[0]+500*Z+q,X[1]+135*Z],[X[0]+390*Z+q,X[1]+125*Z],[X[0]+300*Z+q,X[1]+5*Z]]); k=np.linspace(0,1,40)[:,None]; b=(1-k)**3*P[0]+3*(1-k)**2*k*P[1]+3*(1-k)*k*k*P[2]+k**3*P[3]; marcador(c2,b,ss((t-75.55)/.25),15); d=math.atan2(*(b[-1]-b[-4])[::-1])
            if t>75.8:
                for g in(2.5,-2.5): e=b[-1]+np.linspace(0,1,12)[:,None]*np.array([math.cos(d+g),math.sin(d+g)])*74*Z; marcador(c2,e,ss((t-75.8)/.12),15)
        confeti(c2,*X,t-75.15)
    echa_sombra(F,3.0); mezcla(F,S)
    if aire:
        for c,s in aire: som_pais(cam,c,s,.55)
        echa_sombra(F,5)
        for c,s in aire: pais(F,cam,c,s)
        S3,c3=lienzo(); caras(aire,c3); mezcla(F,S3)
    F[:]=cv2.add(F,cv2.convertScaleAbs(rayos(t),alpha=.35+.65*ss((al-.6)/.8))) if al>.25 else F
    brillo_(F); mezcla(F,S2)
    S4,c4=lienzo()
    for x,y,r,f in PV: X=(x+t*9*r/2+30*math.sin(t*.4+f))%W; Y=(y-t*6*r/2)%H; c4.arc(X,Y,r*Z*2,0,7); c4.set_source(rg(X,Y,0,r*Z*2,(0,1,.95,.88,.16+.08*math.sin(t*1.3+f)),(1,1,.93,.85,0))); c4.fill()
    mezcla(F,S4); F=cv2.multiply(F,VIG,scale=1/255); niebla(F,t)
    # números y rótulos
    if 50.0<t<52.3: pass
    if 48.9<t<52.2:
        p,_=cam.p1(v3(*G['RU']['c'])*1.05)
        for i in range(4):
            u=((t-48.9)*.45+i*.25)%1; z=.45+.75*u; a=min(1,u*6)*(1-u)*ss((t-49.6)/.3); pon(F,rot('Z',92,'hielo'),p[0]+(150+150*u+24*math.sin(u*9+i))*Z,p[1]-(70+240*u)*Z,z,a,.25*math.sin(u*7))
    if 37<t<39.7: u=t-37.1; pon(F,rot('2.03 < 8.51',118,'oro'),1500*Z,190*Z,entra(u,2.45)); pon(F,rot('million km²',58,'blanco'),1500*Z,284*Z,entra(u-.1,2.3))
    if 34.4<t<37.0: numero(F,t-34.5,2.03,1520,190,112,'oro',dec=2,dur=2.2,d=2.5,sub='million km²')
    if 43.9<t<48: numero(F,t-43.95,9562,960,150,96,'oro',suf=' km',dur=2.4,d=3.0,sub='CAIRO  →  TOKYO' if 0 else 'Cairo to Tokyo')
    if 53<t<57.4:
        texto(F,t-53.1,'WORLD',250,96,66,'blanco',4.0); texto(F,t-53.22,'POPULATION',250,168,66,'oro',3.88)
        for c,s in sorted([a for a in act if a[1].get('torre')],key=lambda a:-lej(a)):
            t0,v=POB[c]; g=v3(*(POS.get(c) or G[c]['c'])); p,vv=cam.p1(g*(1+s['h'])); u=t-t0-.35
            if vv and u>0: n=v*eo(u/.8); numero(F,u,v/1000 if v>1000 else v,p[0]/Z+(70 if c=='IN' else 0),p[1]/Z-(172 if v>1000 else 84),74 if v>1000 else 50,'oro' if v>1000 else 'blanco',suf='B' if v>1000 else 'M',dec=2 if v>1000 else 0,dur=.8,d=PF-t0-.4)
    if 0<t-T['f2']-1.50<1.0: p,_=cam.p1(v3(-98,60)); texto(F,t-T['f2']-1.50,'OW!',p[0]/Z+300,p[1]/Z-120,130,'rojo',.95,.18)
    if 7.4<t-68.2<0: pass
    if 75.4<t<77.5: X,v=cam.p1(v3(*G['NZ']['c'])); texto(F,t-75.4,'HERE!',X[0]/Z+640,X[1]/Z-60,120,'rojo',2.05,-.08)
    subt(F,t); return F
if __name__=='__main__':
    if sys.argv[1]=='f':
        import time; os.makedirs('/dev/shm/st',exist_ok=True)
        for a in sys.argv[2:]: z=time.time(); cv2.imwrite(f'/dev/shm/st/{float(a):06.2f}.jpg',cuadro(float(a)),[1,92]); print(a,round(time.time()-z,1),flush=True)
    else:
        import subprocess; a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','medium','-crf','16','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60',o],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(cuadro(i/60).tobytes()); (i%30==0) and print(i,flush=True)
        p.stdin.close(); p.wait()
