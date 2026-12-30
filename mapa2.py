# motor de mapas «¿Y si X duplicara su tamaño cada noche?» guiado por datos (tl_<vid>.json)
import sys,os,re,bisect
from arte import *
from nom import NOM
VID=os.environ['VID']; TL=json.load(open(f'tl_{VID}.json')); HE=TL['H']; I=TL['I']; S_=TL['S']; FIN=TL['FIN']; IT=[l['t'] for l in I]
AREA=dict(MX=1964375,ES=505990,GT=108889,PT=92212); TIERRA=148.94e6; PLAN=510.07e6; RO=dict(MX=12.5,ES=5.2,GT=3.2,PT=3.); CEN=dict(MX=(-102,24),ES=(-3.6,40.2),GT=(-90.3,15.6),PT=(-8,39.6)); PEQ=(); CONT={}; CON={}
_d=open('doble.py').read(); _m=open('mapa.py').read(); _v=open('v.py').read()
def saca(a,b,t=_d): i=t.index(a); exec(t[i:t.index(b,i)],globals())
saca("LAND=cv2.imread('tierra.png',0)","CON=dict("); saca('@functools.lru_cache(4)\ndef campo','BM=np.zeros'); saca('def mira(','# ---------- espacio'); saca('def back(','def mil('); saca('def chispas(','def polvo(',_v)
saca('# contornos TrueType','FL=os.environ',_m); FL=os.environ.get('FL','/home/claude/mx/fl'); saca('class Tx(','TG=capa',_m)
TG=capa('G',-180,90,12288/360); TR=[capa('R',-128,54,110),capa('E',-30,64,100)]
saca('NAVY=','def it(id)',_m); saca('# ---------- letras y cajas','AMAR=',_m); saca('def bola(cx,c','def dialogo',_m); saca('_r=np.random.RandomState(5)','FMX=',_m)
NAME={k:re.compile(r'(?<!\w)'+re.escape({'DO':'República Dominicana','US':'Estados Unidos'}.get(k,v))+r'(?!\w)') for k,v in NOM.items()}
for s in S_: s['L']=[l for l in I if l['sc']==s['i']]; s['A'],s['B']=s['a']/60,s['b']/60
SA=[s['A'] for s in S_]
def esc(t): return S_[max(0,min(len(S_)-1,bisect.bisect_right(SA,t+1e-6)-1))]
def pw(l,x,df=.4):  # instante en que se nombra algo
    i=l['x'].lower().find(x.lower())
    return l['t']+(l['w'][len(l['x'][:i].split())] if i>=0 else l['d']*df)
# ---------- crecimiento: (t, e0, e1, dur, escena)
EV=[]; ini={}
for s in S_:
    p=s['p']; g=[l for l in s['L'] if 'g' in l['o']]; v=[l for l in s['L'] if 'inv' in l['o']]; e=0 if p.get('hook') or 'fin' in p else (g[0]['o']['g']-1 if g else p.get('n',0))
    if s['ty'] in('cuarto','cocina') or p.get('h')=='23:59': e=max(0,p.get('n',1)-1) if 'fin' not in p else 0
    ini[s['i']]=e
    for l in g:
        n=l['o']['g']; k=max(1,n-e)
        for j in range(k):
            t0=l['t']+(l['d']*.30 if k==1 else l['d']*(.18+.52*j/k)) ; EV.append((t0,e+j,e+j+1,1.35 if k==1 else .9,s['i']))
        e=n
    for l in s['L']:
        if 'r' in l['o'] and p.get('hook'): EV.append((l['t']-.45,e,0,.55,s['i'])); e=0
    for l in v: EV.append((l['t']+.25,e,l['o']['inv'],max(1.2,l['d']*.7),s['i'])); e=l['o']['inv']
    for l in s['L']:
        if l['o'].get('gt'): EV.append((l['t']+l['w'][-1]+.25,0,1,1.1,s['i']))
        if l['o'].get('q'): EV.append((l['t']+.5,1,2,1.1,s['i'])); EV.append((l['t']+2.0,2,3,1.1,s['i']))
EV.sort()
def expo(t):
    s=esc(t); e=ini[s['i']]; br=0
    for a,x,y,d,i in EV:
        if i!=s['i'] or t<a: continue
        u=t-a; q=s5(u/d); e=x+(y-x)*q
        if y>x and u>d*.8: z=u-d*.8; e+=.045*math.exp(-z*4.5)*math.sin(z*17)
        if y>x: br=max(br,ss(u/.2)*math.exp(-max(0,u-d*.8)*1.5))
    return max(0,e),br
def heroe(t): return esc(t)['p'].get('fin',HE)
TAG_=next(l['t']+l['d']*.35 for l in I if l['o'].get('s')=='¡AL AGUA!')
def tierra_(c,e,t=1e9): A=AREA[c]*2**e; return min(A,TIERRA),max(0,A-TIERRA)*(s5((t-TAG_)/1.6) if c==HE else 1)
_sea=None
def rmar(c,A):
    global _sea
    if A<=0: return 0.
    if _sea is None: d=campo(c)[0]; o=np.argsort(d[~L2]); _sea=(d[~L2][o],np.cumsum(A2[~L2][o]))
    s,a=_sea; return float(np.interp(min(A*a[-1]/(PLAN-TIERRA),a[-1]),a,s))+(400 if A>=(PLAN-TIERRA)*.985 else 0)
def rad_e(c,e): return radio(c,2**e) if e>.004 else 0.
NMAX=dict(mx=7,es=9)[VID]; RN=[rad_e(HE,n) for n in range(1,NMAX+1)]; RN[-1]=3e4
BC=[(255,226,92),(255,176,66),(255,122,72),(240,78,108),(190,62,158),(118,74,196),(62,92,214),(38,152,226),(40,196,178)][:NMAX]; BCA=np.array([c[::-1] for c in BC],np.uint8).copy()
def ciclo(c):
    f=f'/dev/shm/trg_{c}.json'
    if os.path.exists(f):
        try: return json.load(open(f))
        except Exception: pass
    d=campo(c)[0]; o={}
    for i,k in enumerate(KID):
        m=I2==i+1
        if k==c: continue
        o[k]=[float(np.percentile(d[m],98.5)),float(np.percentile(d[m],88))] if m.any() else [float(d[int((90-G[k]['c'][1])/180*DH),int((G[k]['c'][0]+180)/360*DW)%DW])]*2
    json.dump(o,open(f,'w')); return o
REG=[c for c in G if len(c)==2 and c in NOM]; TRG={k:v for k,v in ciclo(HE).items() if k!='MC'}
@functools.lru_cache(8)
def DG(c): d=campo(c)[0]; return {k:float(d[int((90-(POS.get(k) or G[k]['c'])[1])/180*DH),int(((POS.get(k) or G[k]['c'])[0]+180)/360*DW)%DW]) for k in REG}
# ---------- cámara
CK=[]
for q,s in enumerate(S_):
    if s['ty']!='M': continue
    pv=q>0 and S_[q-1]['ty']=='M'; z=1
    for j,l in enumerate(s['L']):
        if 'c' not in l['o']: continue
        c=[float(x) for x in l['o']['c'].split(',')]; ox=c[3] if len(c)>3 else 0; z=-z; al=c[2]; dr=(.5*z if al>1.6 else .12*z,0,-.022 if al<1.6 else -.010,0,(.9 if al<1.2 else 0)*z)
        if s['p'].get('hook') and j==0: dr=(2.2,.0,-.02,0,0)
        t=l['t']-.28 if j or pv else s['A']; pi=(10 if al<.6 else 6) if al<1.15 else 0
        if not CK or (not j and not pv): CK.append((s['A']-.02,c[0]-2.5*z*al,c[1]-1.5*al,al*(1.35 if al<1.8 else 1.10),pi,0,.01,(0,0,0,0,0),ox)); t=s['A']-.01
        CK.append((t,c[0],c[1],al,pi,3*z if al<1.2 else 0,1.25 if al<1.6 else 1.6,dr,ox))
CK.sort(key=lambda k:k[0]); CT=[k[0] for k in CK]
def cam_t(t):
    def base(i): k=CK[i]; d=min(9,max(0,t-k[0])); w=k[7]; return np.array([k[1]+w[0]*d,k[2]+w[1]*d,math.log(k[3])+w[2]*d,k[4],k[5]+w[4]*d,k[8]],float)
    def val(i,n=0):
        a=base(i); k=CK[i]
        if i==0 or t>=k[0]+k[6] or n>3: return a
        b=val(i-1,n+1); u=s5((t-k[0])/k[6]); dl=(a[0]-b[0]+180)%360-180; b=b.copy(); b[0]=a[0]-dl; r=b+(a-b)*u; dd=math.acos(cl(float(v3(a[0],a[1])@v3(b[0],b[1])),-1,1)); r[2]+=cl(math.log(max(1,(dd*1.15+.02)/max(math.exp(a[2]),math.exp(b[2])))),0,1.5)*math.sin(math.pi*u); return r
    r=val(max(0,bisect.bisect_right(CT,t)-1)); r[2]=cl(r[2],math.log(.045),math.log(2.95)); return r
# ---------- voz y caras
def habla(t):
    i=bisect.bisect_right(IT,t)-1
    if i<0: return None,0
    l=I[i]; u=t-l['t']; return (l,u) if u<l['d'] and not l.get('mudo') else (None,0)
def boca_(l,u): e=l['env']; return cl(e[min(len(e)-1,int(u*60))]*.95-.05),.30+.65*(.5+.5*math.sin(u*9.3))
EXL=dict(g='sorpresa',m='miedo',a='enfado',t='triste',r='feliz',d='sueno',f='feliz',e='listo',n='duda'); EXL['']='feliz'
def ronca(t): p=(t%3.2)/3.2; return ss(p/.45)*(1-ss((p-.5)/.45))
def dormida(cx,x,y,R,rn):
    ink=TIN; cx.save(); cx.translate(x,y); cx.scale(R,R); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.set_line_join(ca.LINE_JOIN_ROUND)
    for s in(-1,1):
        q=s*.36; el=lambda:(cx.save(),cx.translate(q,-.05),cx.scale(.30,.36),cx.arc(0,0,1,0,7),cx.restore()); el(); cx.set_source(lg(0,-.41,0,.31,(0,.52,.48,.68),(.6,.68,.64,.82),(1,.76,.72,.88))); cx.fill_preserve(); cx.set_source_rgb(*ink); cx.set_line_width(.065); cx.stroke()
        cx.move_to(q-.27,.075); cx.curve_to(q-.14,.20,q+.14,.20,q+.27,.075); cx.set_line_width(.075); cx.stroke(); cx.move_to(q+s*.25,.09); cx.line_to(q+s*.37,.15); cx.set_line_width(.06); cx.stroke()
        y_=-.55-.04*rn; cx.move_to(q-.20,y_+.04); cx.curve_to(q-.1,y_-.05,q+.1,y_-.05,q+.20,y_+.04); cx.set_line_width(.09); cx.stroke(); cx.save(); cx.translate(s*.68,.28); cx.scale(.14,.085); cx.arc(0,0,1,0,7); cx.restore(); cx.set_source_rgba(1,.45,.52,.75); cx.fill()
    w,h=.085+.05*rn,.045+.11*rn; cx.save(); cx.translate(.0,.46); cx.scale(w,h); cx.arc(0,0,1,0,7); cx.restore(); cx.set_source_rgb(.45,.07,.12); cx.fill_preserve(); cx.set_source_rgb(*ink); cx.set_line_width(.06); cx.stroke(); cx.restore()
NUMW=set('doble doce uno dos tres cuatro cinco seis siete ocho nueve diez once quince diecisiete veintidós veinticuatro dieciséis treinta cuarenta cincuenta sesenta ochenta cien ciento quinientos quinientas setecientos setecientas seiscientos trescientos doscientos mil millones millón noche porcentaje'.split())
@functools.lru_cache(400)
def amar(x):
    w=x.split(); o=[]; pos=[]; n=0
    for q in w: i=x.index(q,n); pos.append((i,i+len(q))); n=i+len(q)
    sp=[m.span() for r in NAME.values() for m in r.finditer(x)]
    for q,(a,b) in zip(w,pos): k=re.sub(r'[^\wáéíóúñ]','',q.lower()); o.append(k in NUMW or any(a<e and b>s for s,e in sp))
    return o
def subt(cx,t):
    for n,l in enumerate(I):
        fin=min(l['t']+l['d']+.25,I[n+1]['t']-.03 if n+1<len(I) else 1e9,esc(l['t'])['B'])
        if l['c']!='N' or l['o'].get('q') or not l['t']-.05<=t<fin: continue
        w=l['x'].split(); am=amar(l['x']); T=42; sp=11; L_=[ancho(x,T*Z)/Z for x in w]; tot=sum(L_)+sp*(len(w)-1); lim=tot+60 if tot<=(1560 if esc(l['t'])['ty']=='cosmos' else 1080) else tot/2+20
        while True:
            fil=[[]]; s=0
            for i,x in enumerate(L_):
                if fil[-1] and s+x>lim: fil.append([]); s=0
                fil[-1].append(i); s+=x+sp
            if len(fil)<=2: break
            lim+=40
        W_=max(sum(L_[i] for i in f)+sp*(len(f)-1) for f in fil)+64; h=len(fil)*54+26; al=min(1,(t-l['t']+.05)/.10,(fin-t)/.10); y=1040-h; cx.push_group(); caja(cx,960-W_/2,y,W_,h,16,NAVY,.93)
        for k,f in enumerate(fil):
            x=960-(sum(L_[i] for i in f)+sp*(len(f)-1))/2
            for i in f:
                q=t-l['t']-l['w'][i]; on=q>=-.04; z=1+.10*math.exp(-q*11)*(q>0); c=AMA if am[i] else BLA; cx.save(); cx.translate((x+L_[i]/2)*Z,(y+52+k*54)*Z); cx.scale(z,z); traza(cx,w[i],-L_[i]/2*Z,0,T*Z); cx.set_source_rgba(*c,1 if on else .42); cx.fill(); cx.restore(); x+=L_[i]+sp
        cx.pop_group_to_source(); cx.paint_with_alpha(al)
def dialogo(cx,t,s):
    for l in s['L']:
        nx=next((q['t'] for q in I if q['t']>l['t']),1e9); fin=min(l['t']+l['d']+.24,nx-.10)
        if l['c']=='N' or not l['t']-.10<=t<fin: continue
        u=t-l['t']+.10; z=back(u/.22)*(1-ss((t-fin+.10)/.10)); b=boca_(l,t-l['t']) if l['t']<=t<l['t']+l['d'] and not l.get('mudo') else (0,.5)
        if z<.05: continue
        T=48; w=l['x'].split(); L_=[ancho(x,T*Z)/Z for x in w]; tot=sum(L_)+13*(len(w)-1); fil=[list(range(len(w)))]
        if tot>1180:
            fil=[[]]; q=0
            for i,x in enumerate(L_):
                if q+x>tot/2+50 and len(fil)<2: fil.append([]); q=0
                fil[-1].append(i); q+=x+13
        W_=max(sum(L_[i] for i in f)+13*(len(f)-1) for f in fil)+72; h=len(fil)*58+36; Y=948-h; cx.save(); cx.translate(290*Z,905*Z); cx.scale(z,z); cx.translate(-290*Z,-905*Z); caja(cx,290,Y,W_,h,20,(1,1,1),1,TIN,6); cx.move_to(304*Z,880*Z); cx.line_to(256*Z,912*Z); cx.line_to(304*Z,920*Z); cx.set_source_rgb(1,1,1); cx.fill_preserve(); cx.set_source_rgb(*TIN); cx.set_line_width(6*Z); cx.set_line_join(ca.LINE_JOIN_ROUND); cx.stroke(); cx.rectangle(295*Z,876*Z,14*Z,48*Z); cx.set_source_rgb(1,1,1); cx.fill()
        for k,f in enumerate(fil): traza(cx,' '.join(w[i] for i in f),326*Z,(Y+58+k*58)*Z,T*Z); cx.set_source_rgb(*TIN); cx.fill()
        cx.restore(); bola(cx,l['c'],150,900-10*abs(math.sin(t*9))*b[0],104*z,t,EX[EXL[l['e']]],b)
def fmt(v): return (f'{v:.2f}' if v<10 else f'{v:.1f}' if v<100 else f'{v:.0f}').replace('.',',')
def hud(cx,t,s,e,a,H_):
    if a<=.02: return
    p=s['p']; A,M=tierra_(H_,e,t); AT=A+M; nn=p.get('n',0); act=[q for q in EV if q[4]==s['i']]; Dk=rad_e(H_,e)
    cx.save(); cx.translate(0,-(1-a)*330*Z); s1='HOY' if nn==0 else f'NOCHE {nn}'
    if p.get('inv'): s1=f'NOCHE {max(0,round(e))}'
    s2=p.get('h','')
    if s2=='00:00' and act and t<act[0][0]: s2='00:00'
    if s2.startswith('DÍA'): s1,s2=s2,'POR LA MAÑANA'
    if 'fin' in p: s1='DÍA '+str(dict(mx=17,es=21)[VID]); s2='00:00' if act and t>=act[0][0] else '23:59'
    if p.get('h','').startswith('EL MAPA'): s1,s2='¿QUÉ NOCHE?',p['h']
    if p.get('inv'): s2='CUENTA ATRÁS'
    w1=ancho(s1,40*Z,'lilita')/Z+34; w2=ancho(s2,40*Z,'lilita')/Z+36; caja(cx,28,24,w1+w2,60,12,NAVY,.96); rr(cx,28*Z,24*Z,w1*Z,60*Z,12*Z); cx.set_source_rgb(*AMA); cx.fill(); letra(cx,s1,28+w1/2,69,40,TIN,.5,0); letra(cx,s2,28+w1+w2/2,69,40,BLA,.5,0)
    x,y,w,h=1470,24,424,238; hot=any(q[0]<=t<q[0]+1.6 for q in act); caja(cx,x,y,w,h,18,NAVY,.96,AMA if hot else None); letra(cx,'TAMAÑO DE '+NOM[H_].upper(),x+w/2,y+38,27,CEL,.5,0); sg=fmt(AT/1e6); a1=ancho(sg,84*Z,'lilita')/Z; a2=ancho('MILL. km²',34*Z,'lilita')/Z; x0=x+w/2-(a1+a2+14)/2; letra(cx,sg,x0,y+116,84,BLA,0,0); letra(cx,'MILL. km²',x0+a1+14,y+116,34,AMA,0,0)
    pl=M>0; f=AT/PLAN if pl else A/TIERRA; rr(cx,(x+26)*Z,(y+134)*Z,(w-52)*Z,18*Z,9*Z); cx.set_source_rgba(1,1,1,.16); cx.fill(); rr(cx,(x+26)*Z,(y+134)*Z,max(18,(w-52)*min(1,f))*Z,18*Z,9*Z); cx.set_source(lg(x*Z,0,(x+w)*Z,0,(0,.35,.85,.45),(.5,1,.80,.25),(1,1,.32,.26))); cx.fill()
    tr=[c for c,d in TRG.items() if d[0]<=Dk+1] if H_==HE and Dk>1 else []; pct=(f'{f*100:.1f}' if f<.0995 or (pl and f<1.02) else f'{f*100:.0f}').replace('.',',')+' %'
    for k,(q,z,c) in enumerate((('DEL PLANETA ENTERO' if pl else 'DE LA TIERRA FIRME',pct,AMA),('PAÍSES TRAGADOS',str(min(195,len(tr))),(1,.45,.45) if tr else BLA))): letra(cx,q,x+26,y+186+k*34,24,BLA,0,0); letra(cx,z,x+w-26,y+186+k*34,28,c,1,0)
    if tr and s['p'].get('b') is None and not any(l['o'].get('b') for l in s['L']):
        tr=[c for c in tr if c in NOM]; tr.sort(key=lambda c:-TRG[c][0]); n_=4
        for k,c in enumerate(tr[:n_]):
            Y=y+h+14+k*50; caja(cx,x,Y,w,42,10,NAVY,.93); bandera(cx,c,x+14,Y+8,40); traza(cx,NOM[c],(x+68)*Z,(Y+30)*Z,26*Z); cx.set_source_rgb(1,1,1); cx.fill(); cx.new_path(); cx.arc((x+w-26)*Z,(Y+21)*Z,13*Z,0,7); cx.set_source_rgb(*ROJ); cx.fill(); [linea(cx,[((x+w-26+a_*5)*Z,(Y+16)*Z),((x+w-26-a_*5)*Z,(Y+26)*Z)],4*Z,(1,1,1,1)) for a_ in(-1,1)]
        if len(tr)>n_: letra(cx,f'… y {len(tr)-n_} más',x+w/2,y+h+14+n_*50+30,32,AMA,.5,.14)
    cx.restore()
def ficha(cx,t,l):
    """tarjeta de dato grande"""
    a,b=l['o']['d']; t0=l['t']+l['d']*.28; nx=next((q['t'] for q in esc(l['t'])['L'] if q['t']>l['t'] and ('d' in q['o'] or q['c']!='N' or 'c' in q['o'] and 'd' not in q['o'])),esc(l['t'])['B']); fin=min(nx-.05,l['t']+l['d']+3.2)
    if not t0<=t<fin: return
    z=back((t-t0)/.26)*(1-ss((t-fin+.18)/.18)); T=92; w=max(ancho(a,T*Z,'lilita'),ancho(b,32*Z,'lilita'))/Z+70
    if w>620: T*=.8; w=max(ancho(a,T*Z,'lilita'),ancho(b,32*Z,'lilita'))/Z+70
    if z<.03: return
    x,y=48,640; cx.save(); cx.translate((x+w/2)*Z,(y+90)*Z); cx.scale(z,z); cx.translate(-(x+w/2)*Z,-(y+90)*Z); caja(cx,x,y,w,180,20,NAVY,.96,AMA,5); letra(cx,a,x+w/2,y+104,T,AMA,.5,0); letra(cx,b,x+w/2,y+152,32,BLA,.5,0); cx.restore()
def lineas_(cx,t,q,ts):
    """rótulos grandes repartidos en líneas"""
def pin(cx,x,y,s,u,T=58):
    z=back(u/.25)
    if z<.03: return
    cx.new_path(); cx.arc(x,y,13*Z*z,0,7); cx.set_source_rgb(*ROJ); cx.fill_preserve(); cx.set_source_rgb(*TIN); cx.set_line_width(6*Z); cx.stroke(); letra(cx,s,x/Z,y/Z-28,T,BLA,.5,.18,z=z)
@functools.lru_cache(200)
def ancla(H_,r,lo,la):
    d=campo(H_)[0][::4,::4]; X=XG[::4,::4]; m=np.abs(d-r)<60; k=(X@v3(lo,la).astype(np.float32))*m-2*(~m); i=int(np.argmax(k)); j,i=divmod(i,d.shape[1]); return X[j,i].astype(float)
def cubre(c,q,Dk,Dm):
    d=campo(c)[0]; n=0
    for a,b in((0,0),(-9,0),(9,0),(0,8),(0,-8)):
        j=int((90-cl(q[1]+b,-89,89))/180*DH); i=int((q[0]+a+180)%360/360*DW)%DW; n+=d[j,i]<=(Dk if L2[j,i] else Dm)
    return 1. if n>=3 else 0.
CIU=[(-96.8,32.8),(-100.4,28.3)]
def cuadro(t):
    s=esc(t); p=s['p']; q=cam_t(t); e,br=expo(t); H_=heroe(t); A,M=tierra_(H_,e,t); hook=p.get('hook'); L_S=s['L']; sh=0
    for a,x,y,d,i in EV:
        if i==s['i'] and y>x: u=t-a-d*.75; sh+=(4 if hook else 8)*(1-u/.4)**2 if 0<u<.4 else 0
    alt=math.exp(q[2]); cam=Cam(q[0],q[1],alt,q[3],q[4],q[5]+sh*math.sin(t*83),sh*math.cos(t*71)); al=cam.al
    dia=p.get('dia'); no=0. if dia else .88; tx=999.
    if hook: tx=q[0]+100-235*s5((t-.15)/2.6); tx=tx if t<2.9 else 999.
    if p.get('inv'): no=.44+.44*math.cos((e%1)*2*math.pi) if e%1>.01 else 0.
    if 'fin' in p: no=.88
    Dk=rad_e(H_,e); todo=A>=TIERRA*.985
    if todo: Dk=3e4
    Dm=rmar(H_,M) if H_==HE else 0.; gx=min(Dk,17000)/111.2; sc_=dict(MX=(-102.4,23.6,16.2,9.3),ES=(-2.98,39.9,6.6,4.0),GT=(-90.2,15.8,2.1,2.1),PT=(-8,39.55,1.45,2.7))[H_]; asp=1.75 if H_ in('MX',) else 1.5
    k=ss(gx/25); fc=np.array([sc_[0],sc_[1]+min(8,gx*.10),sc_[2]+gx*1.02,sc_[3]+gx*(.93 if H_=='MX' else .85)],np.float32)
    # líneas de noches futuras
    gs=np.zeros(8,np.float32); ga=np.zeros(8,np.float32); ng=0; FG=[]
    for l in L_S:
        if 'f' in l['o'] and t>=l['t']:
            nl_=next((z['t'] for z in L_S if z['t']>l['t'] and 'f' not in z['o']),s['B'])
            for i,n in enumerate(l['o']['f']):
                t0=l['t'] if l['o'].get('ya') else pw(l,'noche '+{2:'dos',3:'tres',4:'cuatro'}[n]) if n<4 else pw(l,'la cuatro')
                if t>=t0 and l is [z for z in L_S if 'f' in z['o'] and z['t']<=t][-1]: u=1 if l['o'].get('ya') else eo((t-t0)/.8); gs[i]=rad_e(H_,n-1+u); ga[i]=(.60,.45,.32)[i]*min(1,u*3)*(1-ss((t-nl_+.2)/.2)); ng=max(ng,i+1); FG.append((n,gs[i],u if not l['o'].get('ya') else 9))
    km=next((l for l in L_S if l['o'].get('km')),None)
    if km and t<km['t']+km['d']+.75: gs[0]=9.; ga[0]=1.; ng=1
    ba=0.; bl=next((l for l in L_S if l['o'].get('b')),None); bn=np.array(RN,np.float32); nb=0
    if bl and t>=bl['t']-.1:
        u=t-bl['t']; f_=NMAX*cl((u-(.1 if bl['o']['b']==1 else 0))/(1.9 if bl['o']['b']==1 else 1.5)); nb=min(NMAX,int(math.ceil(f_))); ba=1.; e_=0
        if nb and f_<NMAX: r0=RN[nb-2] if nb>1 else 0; r1=RN[nb-1] if nb<NMAX else 20000; bn[nb-1]=r0+(r1-r0)*(f_-nb+1)
        nxl=next((z['t'] for z in L_S if z['t']>bl['t']),None)
        if nxl: ba*=1-ss((t-nxl+.45)/.4)
    no*=1-.80*ba
    bg=fondo(t,no if tx>900 else .5); F=np.empty((H,W,3),np.uint8); D_=campo(H_)[0]; RT=TR[1] if -45<((q[0]+180)%360-180)<62 else TR[0]; FMX=fl_(H_)
    Lf.globo(C.byref(TG),C.byref(RT),f8(cam.arr),cf(FOCO),cf(cam.ox),cf(cam.oy),f4(D_),DW,DH,cf(Dk),f4(gs),f4(ga),ng,u8(FMX),FMX.shape[1],FMX.shape[0],f4(fc),cf(no),cf(tx),cf(br),cf(Dm),u8(LUZ),LUZ.shape[1],LUZ.shape[0],f4(bn),nb,cf(ba),u8(BCA),cf(t),SS,W,H,u8(bg),u8(F))
    l,uu=habla(t); caras=[]; r=ronca(t); S,cx=lienzo(); desp=any(z['o'].get('despierto') and z['t']-.2<=t for z in L_S) or p.get('inv') or 'fin' in p and H_!=HE and False
    dg=DG(H_); prim=[a for a in EV if a[4]==s['i']]; antes=not prim or t<prim[0][0]
    if ba<.5:
        for c in REG:
            if c==H_ or dg[c]<=Dk+45: continue
            X=v3(*(POS.get(c) or G[c]['c']))
            if float(X@cam.P)/cam.d<(1/cam.d)+.05: continue
            caras.append((c,{}))
    caras.sort(key=lambda a:-G[a[0]]['r']); br0=dict(MX=6.,ES=3.3,GT=1.35,PT=1.15)[H_]; lla=(CEN[H_][0],CEN[H_][1]+min(7,gx*.28)); rp=rad(br0)*cam.px*(1+.42*min(e,6)); pl=todo or gx>70
    if pl: lla=lonlat(cam.T); ck=np.mean([cubre(H_,cam_t(t-j*.06),Dk,Dm) for j in range(6)]); rp=190*Z*back(ck) if ck>.02 else 0
    if ba<.5 and (not pl or rp>30*Z): caras.append((H_,dict(pcara=lla,rpx=cl(rp,30*Z,190*Z))))
    ZZ=None; bot=250 if any(z['c']!='N' and z['t']-.1<=t<z['t']+z['d']+.2 for z in L_S) else 190
    for c,st in caras:
        y=l and l['c']==c; b=boca_(l,uu) if y else (0,.5); P_,vi=cam.p1(v3(*(st.get('pcara') or POS.get(c) or G[c]['c']))); px=G[c]['r']*cam.px*.0175; he=c==H_
        if not vi or not y and not he and px<27*Z: continue
        if P_[1]>H-(bot if not he else bot-30)*Z or P_[1]<50*Z: 
            if not y: continue
        if not y and not he and ((P_[0]>1440*Z and P_[1]<500*Z and not hook) or (P_[0]<560*Z and P_[1]<110*Z)): continue
        if he: ex='sueno' if not desp and not (y and l['e']!='d') and 'fin' not in p else (EXL[l['e']] if y else 'feliz' if p.get('inv') and e<4 else 'duda')
        elif y: ex=EXL[l['e']]
        else: ex='duda' if dia else 'sueno' if antes and not hook else 'miedo'
        if hook: ex='sueno' if he and t>1.7 else ('feliz' if t<1.7 else EXL[l['e']] if y else 'miedo' if e>.3 else 'duda')
        if 'fin' in p and he: k0=next((z for z in L_S if z['c']==H_),None); ex=('feliz' if t<k0['t'] else 'sueno') if k0 else 'sueno'
        if p.get('inv') and not he: ex='feliz'
        st['tcara']=1.35 if y and not he else 1.
        if ex=='sueno':
            R_=cara(cx,cam,c,EX[ex],(0,0),0,.5,0,st,0.,1.)
            if R_ is not None:
                dormida(cx,R_[0][0],R_[0][1],R_[1]*1.02,r if he else .25+.25*math.sin(t*2+ord(c[0])))
                if he: ZZ=(*R_[0],R_[1])
            continue
        bk=parp(c,t)
        if he and pl: c0=(P_[0],P_[1]); cx.new_path(); cx.arc(*c0,st['rpx']*1.55,0,7); cx.set_source(rg(*c0,0,st['rpx']*1.55,(0,1,.98,.92,.95),(.62,1,.98,.92,.80),(1,1,.98,.92,0))); cx.fill()
        if he and hook: bk=max(bk,ss((t-1.1)/.6))
        cara(cx,cam,c,EX[ex],mira(c,t),b[0],b[1],bk,st,1.,1+.03*math.sin(t*2.2+ord(c[0]))+.10*b[0],1.,0.,(b[0]*.6,b[0]*.6))
    if ZZ:
        for k in range(3): u=((t/3.2+k/3)%1); R=max(55*Z,min(ZZ[2],150*Z)); a=ss(u/.15)*(1-ss((u-.75)/.25)); letra(cx,'Z',(ZZ[0]+R*(.8+.9*u))/Z+math.sin(u*9+k)*12,(ZZ[1]-R*(.45+1.3*u))/Z,40+52*u,CEL,.5,.2,z=a,ang=.25*math.sin(u*7))
    # rótulos de noches futuras
    for n,r_,u in FG:
        X=ancla(H_,rad_e(H_,n),q[0]-math.degrees(alt)*.27,q[1]+math.degrees(alt)*(.02+.07*n)); P_,vi=cam.p1(X)
        if vi and 60*Z<P_[0]<1430*Z: etiqueta(cx,f'NOCHE {n}',P_[0]/Z,P_[1]/Z,46,[(.95,.62,.13),(.93,.40,.20),ROJ][n-2],back((u if u<9 else 9)*1.6),-.05)
    # países tachados y ciudades
    TE=[]
    def choca(x,y,w,h):
        for _ in range(8):
            c=next(((a,b,c_,d) for a,b,c_,d in TE if abs(a-x)<(c_+w)/2+8 and abs(b-y)<(d+h)/2+2),None)
            if c is None: break
            y=c[1]+(c[3]+h)/2+4 if y>=c[1] else c[1]-(c[3]+h)/2-4
        TE.append((x,y,w,h)); return y
    for z in L_S:
        o=z['o']; nx=next((k['t'] for k in L_S if k['t']>z['t'] and 'c' in k['o']),s['B']); fin=min(max(nx-.1,z['t']+z['d']),z['t']+z['d']+2.6)
        if 'x' in o and z['t']<=t<fin:
            for c in sorted((c for c,g in NAME.items() if c!=H_ and g.search(z['x'])),key=lambda c:NAME[c].search(z['x']).start()):
                P_,vi=cam.p1(v3(*G[c]['c'])); u=t-pw(z,NAME[c].search(z['x']).group())
                if not vi or not(40*Z<P_[0]<1880*Z) or not(90*Z<P_[1]<900*Z): continue
                T=54; nm=NOM[c].upper(); w=ancho(nm,T*Z,'lilita')/Z; peq=G[c]['r']*cam.px*.0175<70*Z; x_,y_=P_[0]/Z,P_[1]/Z
                if peq: x_+=(-1 if x_<960 else 1)*(w/2+50); y_+=-22
                x_=min(x_,1455-w/2) if y_<560 else min(x_,1890-w/2); y_=choca(x_,y_,w,T)
                if u<0: continue
                zz=back(u/.24)*(1-ss((t-fin+.15)/.15))
                if zz<.03: continue
                if peq or abs(y_-P_[1]/Z)>40: linea(cx,[P_,(x_*Z,y_*Z)],10*Z,(*TIN,1)); linea(cx,[P_,(x_*Z,y_*Z)],4*Z,(1,1,1,1))
                chispas(cx,*P_,u/.5,12,5,((1,1,1),(1,.9,.5),(1,.75,.2)),140); letra(cx,nm,x_,y_+18,T,BLA,.5,.18,z=zz)
                if u>.30 and (TRG[c][1]<=Dk+1 if H_==HE else 0): k_=eo((u-.30)/.16); linea(cx,[((x_-w/2-10)*Z,(y_+6)*Z),((x_-w/2-10+(w+20)*k_)*Z,(y_-6)*Z)],11*Z,(*ROJ,zz))
        if 'p' in o and z['t']<=t<fin+(.3 if nx>=s['B'] else 0):
            it_=o['p'].split(';')
            for i,x in enumerate(it_):
                a,b,nm=x.split(','); P_,vi=cam.p1(v3(float(a),float(b))); u=t-(pw(z,nm.title() if nm!='LOS ÁNGELES' else 'Los Ángeles') if nm.lower() in z['x'].lower() else z['t']+z['d']*(.25+.3*i/len(it_)))
                if vi and u>0: pin(cx,P_[0],P_[1],nm,u)
        if 's' in o:
            t0=z['t']+z['d']*(.5 if z['d']>1.3 else .1); u=t-t0; f_=min(z['t']+z['d']+1.9,s['B'])
            if 0<u and t<f_: etiqueta(cx,o['s'],960 if q[5]==0 else 1000,215,70 if len(o['s'])<16 else 60,ROJ,back(u/.24)*(1-ss((t-f_+.15)/.15)),-.035)
        if 'd' in o: ficha(cx,t,z)
        if 'tres' in o:
            u=t-z['t']-z['d']-.05
            if 0<u<2.4: k_=int(u/.8); v=u-k_*.8; zz=back(v/.2)*(1-ss((v-.68)/.12)); cx.new_path(); cx.arc(960*Z,300*Z,112*Z*zz,0,7); cx.set_source_rgb(*ROJ); cx.fill_preserve(); cx.set_source_rgb(*TIN); cx.set_line_width(9*Z); cx.stroke(); letra(cx,str(3-k_),960,350,150,BLA,.5,0,z=zz)
        if 'q' in o and t>=z['t']: u=t-z['t']; letra(cx,'¿QUÉ PAÍS NO DEBERÍA',760,190,92,BLA,.5,.17,z=back(u/.25),ang=-.02); letra(cx,'DORMIRSE NUNCA?',760,315,124,AMA,.5,.17,z=back((u-.35)/.25) if u>.35 else 0,ang=-.02)
    if km and t<(next((z['t'] for z in L_S if z['t']>km['t']+km['d']+1.5),s['B'])):
        a_,b_=v3(*CIU[0]),v3(*CIU[1]); T0=km['t']+km['w'][1]; Tf=km['t']+km['d']+.35; u=eo((t-T0)/.5); k_=ei((t-Tf)/.22) if t>Tf else 0; P=slerp(b_,a_,np.linspace(0,1,40)); s_,_=cam.pr(P*1.002); i0,i1=int(39*k_),max(2,int(39*u))
        if u>.02 and i1-i0>1: linea(cx,s_[i0:i1+1],20*Z,(*TIN,1)); linea(cx,s_[i0:i1+1],10*Z,(*AMA,1))
        pa,_=cam.p1(a_); pb,_=cam.p1(b_); pin(cx,pa[0],pa[1],'DALLAS',9); mi=(pa+pb)/2/Z
        if t<Tf: etiqueta(cx,'500 km',mi[0]+165,mi[1]+20,62,AMA,back((t-pw(km,'quinientos'))/.24) if t>pw(km,'quinientos') else 0,-.05,TIN)
        else: etiqueta(cx,'0 km',mi[0]+165,mi[1]+20,84,ROJ,back((t-Tf-.12)/.24) if t>Tf+.12 else 0)
    if hook: gancho(cx,t,s,e)
    elif bl and t>=bl['t']:
        u=t-bl['t']
        for i,(x,c,T) in enumerate((('BUSCA',BLA,96),('TU PAÍS',AMA,132))): letra(cx,x,1610,350+i*118,T,c,.5,.17,z=back((u-.1-.2*i)/.25) if u>.1+.2*i else 0,ang=-.03)
        leyenda(cx,1610,560,u,38)
    hud(cx,t,s,e,0 if hook else 1. if 'fin' not in p else ss((t-prim[0][0])/.3) if prim else 0,H_); subt(cx,t); dialogo(cx,t,s); mezcla(F,S)
    q_=S_.index(s); f1=max(0,1-(t-s['A'])/.13) if q_ and S_[q_-1]['ty']!='M' else 0
    return cv2.addWeighted(F,1-.8*f1,np.full_like(F,255),.8*f1,0) if f1>0 else F
def leyenda(cx,x,y,u,T):
    n=NMAX; co=5 if n>7 else 4
    for i in range(n):
        z=back((u-.15-.17*i)/.22) if u>.15+.17*i else 0
        if z<.03: continue
        f,c=divmod(i,co); m=min(co,n-f*co); X=x+(c-(m-1)/2)*(T*2.25); Y=y+f*T*2.35; cx.save(); cx.translate(X*Z,Y*Z); cx.scale(z,z); rr(cx,-T*Z,-T*Z,2*T*Z,2*T*Z,T*.45*Z); cx.set_source_rgb(*[v/255 for v in BC[i]]); cx.fill_preserve(); cx.set_source_rgb(*TIN); cx.set_line_width(6*Z); cx.stroke(); letra(cx,str(i+1),0,T*.42,T*1.2,TIN if i<4 else BLA,.5,0); cx.restore()
def gancho(cx,t,s,e):
    L_=s['L']; t1=L_[1]['t']; t3=L_[3]['t']; x=1500; f=1-ss((t-t1+.30)/.25); nm=NOM[HE].upper()
    for i,(q,c,T,Y,d) in enumerate(((f'¿Y SI {nm}',BLA,92,300,.0),('DUPLICARA',AMA,128,425,.22),('SU TAMAÑO',BLA,96,535,.44),('CADA NOCHE?',CEL,108,655,.70))):
        z=back((t-.15-d)/.28)*f if t>.15+d else 0; letra(cx,q,x,Y,T,c,.5,.16,z=z,ang=-.03)
    if t1<=t<t3-.1:
        ev=[a for a in EV if a[4]==s['i'] and a[0]<=t]
        f=1-ss((t-t3+.35)/.25)
        if ev: n=ev[-1][2]; u=t-ev[-1][0]; z=back(u/.24)*f; letra(cx,f'NOCHE {n}',x,390,96,BLA,.5,.16,z=z,ang=-.03); letra(cx,f'×{2**n}',x,640,270,AMA,.5,.13,z=z*(1+.05*math.exp(-u*5)*math.sin(u*20)),ang=-.03)
        else: letra(cx,'00:00',x,520,190,CEL,.5,.14,z=back((t-t1-.05)/.25)*f if t>t1+.05 else 0,ang=-.03)
    t4=L_[4]['t']; f=1-ss((t-t4+.3)/.25); u=t-pw(L_[3],'qué noche')
    if u>0 and t<t4: letra(cx,'¿QUÉ NOCHE',x,330,112,BLA,.5,.16,z=back(u/.26)*f,ang=-.03); letra(cx,'TE TOCA A TI?',x,460,118,AMA,.5,.16,z=back((u-.3)/.26)*f if u>.3 else 0,ang=-.03); leyenda(cx,x,590,u+.05 if f>.9 else -1,40)
@functools.lru_cache(4)
def fl_(c): return flag(c,2400)
LUZ=np.ascontiguousarray(cv2.imread('noche.jpg',0))
# ---------- espacio: Júpiter y el Sol
def cosmos(t):
    s=esc(t); LJ,LS=[l for l in s['L'] if l['o'].get('e')]; F=fondo(t,1.); F=(F*.45).astype(np.uint8); S,cx=lienzo(); tj=LJ['t']; ts=LS['t']-.15; k=s5((t-ts)/1.3)
    nj,ns=dict(mx=(15,22),es=(17,24))[VID]; esj=lambda n:math.sqrt(AREA[HE]*2**n/6.142e10); ess=lambda n:math.sqrt(AREA[HE]*2**n/6.09e12)
    n0=dict(mx=8,es=10)[VID]; tg=tj+LJ['d']*.35; n=n0+(nj-n0)*s5((t-tg)/2.2) if t<ts else nj+(ns-nj)*s5((t-ts-1.0)/2.2)
    RJ=318*(1-k)+30*k; RH=RJ*esj(n) if k<1 else 330*ess(n); RH=(318*(1-k)+318/9.9*k*1.0)*esj(n) if t<ts+1.3 else max(33*esj(nj),0)*0+330*ess(n)*1.0
    xj,yj=1380-(180)*k,520-330*k; xs=1390+(1-k)*1500
    if k>.01: # Sol
        R=330; X,Y=xs*Z,520*Z
        for w,a in((1.9,.10),(1.55,.16),(1.28,.26)): cx.new_path(); cx.arc(X,Y,R*w*Z*(1+.02*math.sin(t*3+w*9)),0,7); cx.set_source(rg(X,Y,R*Z*.8,R*w*Z,(0,1,.78,.25,a*2.2),(1,1,.45,.10,0))); cx.fill()
        for i in range(16): a=i*math.pi/8+t*.12; cx.move_to(X+math.cos(a-.10)*R*1.06*Z,Y+math.sin(a-.10)*R*1.06*Z); q=1.26+.05*math.sin(t*4+i*2); cx.line_to(X+math.cos(a)*R*q*Z,Y+math.sin(a)*R*q*Z); cx.line_to(X+math.cos(a+.10)*R*1.06*Z,Y+math.sin(a+.10)*R*1.06*Z); cx.close_path(); cx.set_source_rgb(1,.72,.16); cx.fill_preserve(); cx.set_source_rgb(*TIN); cx.set_line_width(5*Z); cx.stroke()
        cx.arc(X,Y,R*Z,0,7); cx.set_source(rg(X,Y,0,R*Z,(0,1,.95,.55),(.7,1,.82,.25),(1,1,.62,.12))); cx.fill_preserve(); cx.set_source_rgb(*TIN); cx.set_line_width(8*Z); cx.stroke(); cuco(cx,xs,520,R*.62,t,'miedo' if n>ns-1.2 else 'listo',HE)
        letra(cx,'EL SOL',xs,948,56,AMA,.5,.17)
    # Júpiter
    X,Y,R=xj*Z,yj*Z,RJ*Z; cx.save(); cx.new_path(); cx.arc(X,Y,R,0,7); cx.clip(); cx.set_source_rgb(.90,.76,.58); cx.paint()
    for a,b,c in((-.92,.16,(.72,.52,.38)),(-.60,.13,(.97,.88,.74)),(-.34,.20,(.76,.50,.34)),(.02,.12,(.98,.90,.78)),(.24,.18,(.70,.46,.32)),(.55,.12,(.95,.84,.68)),(.78,.25,(.74,.56,.44))):
        cx.move_to(X-R,Y+a*R); [cx.line_to(X-R+2*R*i/24,Y+a*R+math.sin(i*.9+t*1.3+a*9)*R*.018) for i in range(25)]; [cx.line_to(X+R-2*R*i/24,Y+(a+b)*R+math.sin(i*.8-t*1.1+a*7)*R*.018) for i in range(25)]; cx.close_path(); cx.set_source_rgb(*c); cx.fill()
    cx.save(); cx.translate(X+R*.42,Y+R*.42); cx.scale(R*.20,R*.11); cx.arc(0,0,1,0,7); cx.restore(); cx.set_source_rgb(.82,.32,.22); cx.fill(); cx.arc(X,Y,R,0,7); cx.set_source(rg(X-R*.3,Y-R*.35,0,R*1.4,(0,1,1,1,.18),(.6,1,1,1,0),(1,0,0,.1,.40))); cx.fill(); cx.restore(); cx.arc(X,Y,R,0,7); cx.set_source_rgb(*TIN); cx.set_line_width(max(3,8*(1-k))*Z); cx.stroke()
    if k<.5: cuco(cx,xj,yj-20,RJ*.62,t,'miedo' if n>nj-1.2 else 'listo',HE); letra(cx,'JÚPITER',xj,948,56,BLA,.5,.17)
    # héroe dormido
    RH=(RJ*esj(n)) if t<ts+1.0 else (330*ess(n) if n>nj+3 else max(30*esj(nj),330*ess(n))); xh=(560-(0 if t<ts else 20*k)); yh=505; bola2(cx,HE,xh,yh,max(5,RH),t); letra(cx,NOM[HE].upper(),xh,948,56,AMA,.5,.17)
    na=int(round(n)); letra(cx,f'NOCHE {na}',xh,120,96,BLA,.5,.16)
    subt(cx,t); [ficha2(cx,t,l) for l in (LJ,LS)]; mezcla(F,S); f1=max(0,1-(t-s['A'])/.13); return cv2.addWeighted(F,1-.8*f1,np.full_like(F,255),.8*f1,0) if f1>0 else F
def ficha2(cx,t,l):
    a,b=l['o']['d']; t0=l['t']+l['d']*.72; fin=l['t']+l['d']+2.2; 
    if l['o']['e']=='J': fin=min(fin,[z for z in esc(l['t'])['L'] if z['o'].get('e')][1]['t']-.2)
    if t0<=t<fin: etiqueta(cx,b,960,235,64,ROJ,back((t-t0)/.24)*(1-ss((t-fin+.15)/.15)),-.03)
def cuco(cx,x,y,R,t,ex,c0):
    class Q_: P=v3(*G['MX']['c'])*50
    g=G['MX']; X=v3(*g['c']); e=np.array([-X[1],X[0],0]); e/=np.linalg.norm(e); n=np.cross(X,e); Q_.pr=staticmethod(lambda Y:(np.stack([x*Z+(np.asarray(Y)@e)*1000,y*Z-(np.asarray(Y)@n)*1000],-1),None)); cara(cx,Q_,'MX',EX[ex],(-.6,.05),0,.5,parp('J'+c0,t),dict(rpx=R*Z),1.,1+.03*math.sin(t*2.3),1.,.0)
def bola2(cx,c,x,y,R,t):
    f=fl_(c); w=int(min(1400,max(8,R*3.1*Z))); S=ban2(c); cx.save(); cx.new_path(); cx.arc(x*Z,y*Z,R*Z,0,7); cx.clip(); k=R*2.08*Z/S.get_height(); cx.translate(x*Z,y*Z); cx.scale(k,k); cx.set_source_surface(S,-S.get_width()/2,-S.get_height()/2); cx.get_source().set_filter(ca.FILTER_GOOD); cx.paint(); cx.restore(); cx.new_path(); cx.arc(x*Z,y*Z,R*Z,0,7); cx.set_source(rg((x-R*.3)*Z,(y-R*.35)*Z,0,R*1.45*Z,(0,1,1,1,.16),(.55,1,1,1,0),(1,0,0,.1,.35))); cx.fill_preserve(); cx.set_source_rgb(*TIN); cx.set_line_width(max(2,min(8,R*.05))*Z); cx.stroke()
    if R>16: dormida(cx,x*Z,y*Z,R*.66*Z,ronca(t))
    if R>40:
        for k in range(3): u=((t/3.2+k/3)%1); a=ss(u/.15)*(1-ss((u-.75)/.25)); letra(cx,'Z',x+R*(.62+.5*u),y-R*(.75+.5*u),36+50*u,CEL,.5,.2,z=a)
@functools.lru_cache(4)
def ban2(c): i=fl_(c); a=np.dstack([i,np.full(i.shape[:2],255,np.uint8)]).copy(); return ca.ImageSurface(ca.FORMAT_ARGB32,i.shape[1],i.shape[0],bytearray(a.tobytes()),i.shape[1]*4)
def foto(t): return cosmos(t) if esc(t)['ty']=='cosmos' else cuadro(t)
if __name__=='__main__':
    if sys.argv[1]=='f':
        import time; o=os.environ.get('SAL','/home/claude/mx/w/f_'+VID); os.makedirs(o,exist_ok=True); A=sys.argv[2:]
        if A[0]=='todo': k=int(A[1]); n=int(A[2]); A=[l['t']+l['d']*.85+(.3 if l['o'] else 0) for l in I if esc(l['t'])['ty'] in('M','cosmos')]; A=A[k*n:(k+1)*n]
        for a in A: z=time.time(); cv2.imwrite(f'{o}/{float(a):06.2f}.jpg',foto(min(float(a),esc(float(a))['B']+9)),[1,88])
        print('ok',len(A),round(time.time()-z,2))
    elif sys.argv[1]=='ev': json.dump([list(e) for e in EV],open(f'/home/claude/mx/w/{VID}/ev.json','w')); print(len(EV))
    else:
        import subprocess; a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','medium','-crf',os.environ.get('CRF','17'),'-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60',o],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(foto(i/60+1e-4).tobytes()); (i%60==0) and print(i,flush=True)
        p.stdin.close(); p.wait()
