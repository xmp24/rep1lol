# «¿Y si México duplicara su tamaño cada noche?» — planos de mapa/globo
import sys,os
sys.argv0=sys.argv
from arte import *
import bisect
TL=json.load(open('tl_mx.json')); I=TL['I']; S_=TL['S']; FIN=TL['FIN']; IT=[l['t'] for l in I]
AREA=dict(MX=1964375); TIERRA=148.94e6; RO=dict(MX=12.5); CEN=dict(MX=(-102,24)); PEQ=(); CONT={}; CON={}
_d=open('doble.py').read()
def saca(a,b,t=_d): i=t.index(a); exec(t[i:t.index(b,i)],globals())
saca("LAND=cv2.imread('tierra.png',0)","CON=dict("); saca('@functools.lru_cache(4)\ndef campo','# ---------- historia'); saca('def mira(','# ---------- espacio'); saca('rng=np.random.RandomState(7)','for n_,m_'); 
for a,b in(('def chispas(','def polvo('),('def polvo(','def confeti(')): saca(a,b,_v)
saca('def back(','def mil(')
def it(id): return next(l for l in I if l['id']==id)
def pal(id,k): l=it(id); return l['t']+l['w'][k]   # instante en que se dice la palabra k
# ---------- tamaño de México en cada instante
HK=pal('h2',1); NO=[]     # ráfaga del gancho: (t, de, a, noche)
for i,q in enumerate((HK+.05,HK+.85,HK+1.65)): NO.append((q,2**i,2**(i+1),i+1,.55))
q=it('h3')['t']; NO+=[(q+.15,8,16,4,.6),(q+1.0,16,32,5,.7)]
RE=it('h4')['t']-.28       # rebobinado
CR=pal('n4',7)+.1
def mult(t):
    m=1.
    for a,x,y,n,d in NO:
        if t>=a: u=mue(t-a,1.25/d*.8,4.2/d*.8) if t-a<1.6 else 1; m=math.exp(math.log(x)*(1-u)+math.log(y)*u)
    if t>RE: m=math.exp(math.log(32)*(1-s5((t-RE)/.42)))
    if t>=CR: u=s5((t-CR)/1.25); m=2**u*(1+.035*math.exp(-(t-CR-1.1)*4)*math.sin((t-CR-1.1)*16) if t>CR+1.1 else 1)
    return max(1.,m)
def noche_n(t):
    n=0
    if t<RE:
        for a,x,y,k,d in NO:
            if t>=a: n=k
    elif t>=CR: n=1
    return n
# ---------- cámara (t, lon, lat, alt, pitch, rumbo, dur, deriva)
CK=[]
def pc(t,lo,la,al,pi=0,he=0,du=1.,dr=(0,0,-.02,0,0)): CK.append((t,lo,la,al,pi,he,du,dr))
seg={s['s']:(s['a']/60,s['b']/60) for s in S_}
pc(-1,-102,22.5,.72,22,-7,.01,(0,0,-.05,0,1.6)); pc(HK-.25,-100,25,1.05,10,3,1.0,(0,0,.10,0,-.8)); pc(HK+1.35,-98,27,1.75,0,0,1.1,(-1,.3,.05,0,0)); pc(it('h3')['t']+.05,-92,22,2.55,0,0,1.2,(6,-.6,.03,0,0)); pc(RE-.05,-91.2,16.6,.30,26,8,.62,(0,0,-.05,0,-2))
a,b=seg['M2']; pc(a-.02,-102,22.8,.60,16,6,.01,(0,0,-.05,0,-2)); pc(CR-.25,-100,23.5,.98,10,-3,1.3,(0,0,-.03,0,1.5)); pc(it('n5')['t']-.25,-89.0,15.3,.36,24,-8,1.05,(.25,-.05,-.045,0,2.4)); pc(b-.32,-86.8,14.6,.05,10,-4,.34,(0,0,0,0,0))
a,b=seg['M3']; pc(a-.02,-88,17,.55,18,-6,.01,(0,0,0,0,0)); pc(a+.05,-98.2,31.6,.40,28,5,1.35,(.1,.05,-.07,0,-2.5)); pc(b-.32,-96.8,32.7,.05,10,2,.34,(0,0,0,0,0))
a,b=seg['M4']; pc(a-.02,-99,27,.75,14,-5,.01,(0,0,0,0,0)); pc(a+.05,-97,28,1.72,0,0,1.5,(1.4,-.2,-.012,0,0)); pc(it('c2')['t']-.3,-99,55,.92,14,5,1.1,(0,0,-.05,0,-1.5)); pc(it('c3')['t']-.2,-98,36,1.75,0,0,1.1,(.8,.5,-.02,0,0)); pc(it('c4')['t']-.25,-99,56.5,.70,16,-5,.7,(0,0,-.10,0,1.5))
CK.sort(key=lambda k:k[0]); CT=[k[0] for k in CK]; CORTE=[seg['M2'][0],seg['M3'][0],seg['M4'][0]]
def cam_t(t):
    def base(i): k=CK[i]; d=max(0,t-k[0]); w=k[7]; return np.array([k[1]+w[0]*d,k[2]+w[1]*d,math.log(k[3])+w[2]*d,k[4]+w[3]*d,k[5]+w[4]*d],float)
    def val(i,n=0):
        a=base(i); k=CK[i]
        if i==0 or t>=k[0]+k[6] or n>3: return a
        b=val(i-1,n+1); u=s5((t-k[0])/k[6]); return b+(a-b)*u
    r=val(max(0,bisect.bisect_right(CT,t)-1)); r[2]=cl(r[2],math.log(.045),math.log(2.9)); return r
# ---------- voz
def habla(t):
    i=bisect.bisect_right(IT,t)-1
    if i<0: return None,0
    l=I[i]; u=t-l['t']; return (l,u) if u<l['d'] else (None,0)
def boca_(l,u): e=l['env']; a=min(len(e)-1,int(u*60)); return cl(e[a]*.95-.05),.30+.65*(.5+.5*math.sin(u*9.3))
ROS=dict(h4='miedo',c2='duda',c4='alucina')
REG='CA US GL CU BR CO VE PE EC GT NI HN CR PA BZ SV DO HT JM BS GY SR BO PY CL AR UY ES PT FR GB IS MA'.split()
NOM=dict(US='ESTADOS UNIDOS',CA='CANADÁ',GT='GUATEMALA',BZ='BELICE',SV='EL SALVADOR',HN='HONDURAS',NI='NICARAGUA',CU='CUBA',MX='MÉXICO',CO='COLOMBIA',CR='COSTA RICA',PA='PANAMÁ')
def dist(lo,la): d=campo('MX')[0]; return float(d[int((90-la)/180*DH),int((lo+180)/360*DW)%DW])
DG={c:dist(*G[c]['c']) for c in REG if c in G}
def miles(v): return f'{v:,.0f}'.replace(',','.')
def ronca(t): p=(t%2.5)/2.5; return ss(p/.45)*(1-ss((p-.5)/.45))  # 0..1 inspira/suelta
def zetas(c2,x,y,R,t,F):
    for k in range(3):
        u=((t/2.5+k/3)%1); a=ss(u/.15)*(1-ss((u-.7)/.3)); pon(F,rot('Z',int(46+54*u),'hielo'),x+R*(.75+.9*u)+math.sin(u*9+k)*12*Z,y-R*(.35+1.25*u),.35+.65*u,a,.25*math.sin(u*7))
def dormida(cx,x,y,R,rn,c):
    """ojos cerrados, cejas relajadas, boca que ronca"""
    ink=(.12,.06,.06); cx.save(); cx.translate(x,y); cx.scale(R,R); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.set_line_join(ca.LINE_JOIN_ROUND)
    for s in(-1,1):
        q=s*.355
        for w_,a_ in((.24,.06),(.16,.10)): cx.save(); cx.translate(q,-.06); cx.scale(.30,.37); cx.arc(0,0,1,0,7); cx.restore(); cx.set_source_rgba(.05,.02,.04,a_); cx.set_line_width(w_); cx.stroke()
        cx.save(); cx.translate(q,-.06); cx.scale(.30,.37); cx.arc(0,0,1,0,7); cx.restore(); cx.set_source(lg(0,-.43,0,.31,(0,.66,.50,.40),(.5,.90,.75,.62),(1,.80,.64,.52))); cx.fill_preserve(); cx.set_source_rgb(*ink); cx.set_line_width(.065); cx.stroke()
        cx.move_to(q-.24,.06); cx.curve_to(q-.13,.21,q+.13,.21,q+.24,.06)
        for a,b,e,f in((-.13,.145,-.165,.225),(0,.175,0,.265),(.13,.145,.165,.225)): cx.move_to(q+a,b); cx.line_to(q+e,f)
        cx.set_line_width(.06); cx.stroke(); y_=-.56-.05*rn; cx.move_to(q-.22,y_+.05); cx.curve_to(q-.1,y_-.05,q+.1,y_-.05,q+.22,y_+.05); cx.set_line_width(.10); cx.stroke()
    w,h=.13+.07*rn,.07+.20*rn; cx.save(); cx.translate(.02,.50); cx.scale(w,h); cx.arc(0,0,1,0,7); cx.restore(); cx.set_source_rgb(*ink); cx.set_line_width(.09); cx.stroke_preserve(); cx.set_source_rgb(.45,.07,.12); cx.fill(); cx.restore()
def panel(cx,F,t,m,n,fijo=0):
    if n: m=min(m,2**n)
    A=min(TIERRA,AREA['MX']*m); w,h=590*Z,168*Z; x,y=38*Z,34*Z
    for g,k in((20,.10),(12,.14),(5,.18)): rr(cx,x-g*.3*Z,y+6*Z-g*.3*Z,w+g*.6*Z,h+g*.6*Z,26*Z); cx.set_source_rgba(0,.01,.06,k); cx.fill()
    rr(cx,x,y,w,h,24*Z); cx.set_source(lg(0,y,0,y+h,(0,.13,.19,.42,.94),(1,.045,.07,.20,.94))); cx.fill_preserve(); cx.set_source_rgb(1,.80,.26); cx.set_line_width(3.4*Z); cx.stroke()
    s=f'NOCHE {n}' if n else 'HOY'; traza(cx,s,x+26*Z,y+50*Z,42*Z); cx.set_source_rgb(1,.80,.26); cx.fill(); s=miles(A)+' km²'; traza(cx,s,x+26*Z,y+107*Z,54*Z); cx.set_source_rgb(1,1,1); cx.fill()
    p=A/TIERRA; bw=w-170*Z; rr(cx,x+26*Z,y+126*Z,bw,22*Z,11*Z); cx.set_source_rgba(1,1,1,.17); cx.fill(); cx.save(); rr(cx,x+26*Z,y+126*Z,bw,22*Z,11*Z); cx.clip(); cx.rectangle(x+26*Z,y+126*Z,max(10*Z,bw*p),22*Z); cx.set_source(lg(x,0,x+bw,0,(0,.25,.80,.45),(.5,1,.84,.25),(1,1,.36,.26))); cx.fill(); cx.restore()
    s=(f'{p*100:.1f}' if p<.0995 else f'{p*100:.0f}').replace('.',',')+' %'; traza(cx,s,x+bw+42*Z,y+147*Z,32*Z); cx.set_source_rgb(1,1,1); cx.fill(); traza(cx,'DE TODA LA TIERRA FIRME',x+20*Z,y+h+28*Z,21*Z,tr=1.2*Z); cx.set_source_rgba(0,0,.05,.6); cx.set_line_width(5*Z); cx.stroke_preserve(); cx.set_source_rgba(1,1,1,.92); cx.fill()
def subt(F,t):
    for n,l in enumerate(I):
        fin=min(l['t']+l['d']+.2,I[n+1]['t']-.04 if n+1<len(I) else 1e9)
        if not l['t']-.05<=t<fin: continue
        w=l['x'].split(); tw=l['w']; cor=[0]
        for k in range(1,len(w)):
            if k-cor[-1]>=5 or (k-cor[-1]>=2 and w[k-1][-1] in '!?.' and len(w)>5): cor.append(k)
        if len(w)-cor[-1]==1 and len(cor)>1: cor.pop()
        cor.append(len(w)); u=t-l['t']; j=max(0,bisect.bisect_right([tw[c] for c in cor[:-1]],u+.08)-1); a,b=cor[j],cor[j+1]; ws=w[a:b]; tam=60; sp=17*Z; L_=[ancho(x,tam*Z) for x in ws]; x=W/2-(sum(L_)+sp*(len(ws)-1))/2; al=min(1,(fin-t)/.12); ini=u-tw[a]+.08; dy=14*(1-eo(ini/.16))*Z
        for k,(s,q_) in enumerate(zip(ws,L_)):
            q=u-tw[a+k]+.03; pon(F,rot(s,tam,'gris' if q<0 else ('blanco' if l['c']=='N' else 'oro')),x+q_/2,980*Z+dy,(1+.13*math.exp(-q*11)*math.cos(q*16) if q>0 else 1.),al*cl(ini/.1+.2)); x+=q_+sp
def cuadro(t):
    q=cam_t(t); m=mult(t); n=noche_n(t); sc=next(k for k,(a,b) in seg.items() if a<=t<b or k=='M4'); sh=0
    for a,*_ in [(z[0],) for z in NO]+[(CR+.55,)]:
        x=t-a-.12; sh+=9*(1-x/.4)**2 if 0<x<.4 else 0
    cam=Cam(q[0],q[1],math.exp(q[2]),q[3],q[4],sh*math.sin(t*83),sh*math.cos(t*71)); al=cam.al; k=cl((math.log(al)-math.log(.004))/(math.log(.4)-math.log(.004))); E.ex=(1.6+6*k*k)*(1-ss((al-.5)/.42))/6371000; E.hm=4900.; E.rot=t*.0006
    noc=1. if sc in('M1','M2') else 0.; 
    E.noche=.42*noc; E.sol=(v3(q[0]+(150 if noc else -72),q[1]*.4+16)).astype(np.float32)
    F=espacio(cam,t); globo(F,cam,.36*ss((al-.5)/.7)); fronteras(F,cam,.45); F0=F.copy(); l,uu=habla(t); Dk=radio('MX',m) if m>1.012 else 0; caras=[]
    ord_=[c for c in REG if c in G]; ord_.sort(key=lambda c:-G[c]['r'])
    for c in ord_:
        X=v3(*G[c]['c'])
        if float(X@cam.P)/cam.d<(1/cam.d)-.12-rad(G[c]['r']): continue
        y=l and l['c']==c; s=dict(h=al*.004,onda=9.,alfa=.93,esc=1.)
        if y: b=boca_(l,uu)[0]; s['h']=al*(.03+.012*b); s['canto']=1; s['halo']=(120,225,255,.75); s['alfa']=1.
        pais(F,cam,c,s)
        if DG[c]>Dk+60: caras.append((c,s))
    E.sol2=0
    # México
    r=ronca(t); X=v3(*CEN['MX'])
    if m<=1.012:
        e=1+.018*r; w=t-pal('h1',len(it('h1')['w'])-1)
        if w>0 and t<HK: e+=.09*mue(w,2.2,4)*(1-ss((t-HK+.2)/.2))
        s=dict(h=al*(.012+.012*r),onda=9.,esc=e,alfa=1.,halo=(120,225,255,.55),canto=1); som_pais(cam,'MX',s,.5); echa_sombra(F,3.); pais(F,cam,'MX',s); caras.append(('MX',s))
    else:
        r_=math.acos(cl(1-AREA['MX']*m/(2*math.pi*6371**2),-1,1)); 
        if sc=='M4' and t>it('c3')['t']+.1:
            for z,(mm,t0) in enumerate(((8,pal('c3',3)+.25),(4,pal('c3',1)-.1))):
                u=eo((t-t0)/.6)
                if u>.01: mr=math.exp(math.log(4 if mm==8 else 2)*(1-u)+math.log(mm)*u); mancha(F,'MX',radio('MX',mr),1.5,(.34 if mm==8 else .50)); canto(F,t)
        BM[:]=0; mancha(F0,'MX',Dk,cl(r_*1.45,.26,2.3),1.); k_=cv2.merge([BM]*3); F[:]=cv2.add(cv2.multiply(F,255-k_,scale=1/255),cv2.multiply(F0,k_,scale=1/255)); canto(F,t); fronteras(F,cam,.22)
        rp=Dk/6371*cam.px; caras.append(('MX',dict(pcara=(-102,24.5) if m<4 else (-100,30),rpx=cl(rad(9)*cam.px*(1+.35*math.log2(m)),40*Z,190*Z),h=.004)))
    S,cx=lienzo(); S2,c2=lienzo()
    for c,s in caras:
        y=l and l['c']==c; b=boca_(l,uu) if y else (0,.5)
        if not y:
            p_,_=cam.p1(v3(*(s.get('pcara') or POS.get(c) or G[c]['c'])))
            if p_[1]>H-(215 if c!='MX' else 170)*Z or (p_[0]<690*Z and p_[1]<290*Z and c!='MX'): continue
        if c=='MX': b=(.10+.42*r,.05); ex='sueno'; s['tcara']=1.
        else:
            if not y and (G[c]['r']*cam.px*.0175<30*Z or c in('GL','BR','AR','CL')and al<1): continue
            ex=ROS.get(l['id'],'feliz') if y else ('sueno' if noc and n==0 else 'miedo' if n>=1 and t<RE or sc in('M2','M3','M4') else 'sueno'); s['tcara']=1.25 if y else .95
        if ex=='sueno':
            R_=cara(cx,cam,c,EX[ex],(0,0),0,.5,0,s,0.,1.)
            if R_ is not None:
                dormida(cx,R_[0][0],R_[0][1],R_[1]*.98,r if c=='MX' else .25+.25*math.sin(t*2+ord(c[0])),c)
                if c=='MX': ZZ=(*R_[0],R_[1])
            continue
        R_=cara(cx,cam,c,EX[ex],(0,-.1) if c=='MX' else mira(c,t),b[0],b[1],0 if ex=='sueno' else parp(c,t),s,1.,1+.03*math.sin(t*2.2+ord(c[0]))+.10*b[0],1.,0.,(b[0]*.6,b[0]*.6))
        if c=='MX' and R_ is not None: ZZ=(*R_[0],R_[1])
    mezcla(F,S); brillo_(F)
    if 'ZZ' in dir(): zetas(c2,ZZ[0],ZZ[1],max(60*Z,ZZ[2]),t,F)
    # golpes al crecer
    for a in [z[0] for z in NO if t<RE]+[CR+.5]:
        z=t-a-.05
        if 0<z<1.2: onda3(c2,cam,v3(-100,25),z/.9,col=(1,.86,.45),mx=min(80,math.degrees(radio('MX',max(1.05,m))/6371)*1.6+14))
    if sc in('M1','M2'):
        for i,p in enumerate(PV[:26]): pass
    # nombres tragados
    if sc=='M2':
        for c,k in(('GT',2),('BZ',3),('SV',5),('HN',7)):
            u=t-pal('n5',k)
            if u<0: continue
            p,v=cam.p1(v3(*G[c]['c'])); dx,dy=dict(GT=(-150,-20),BZ=(150,-70),SV=(-150,110),HN=(190,40))[c]; z=entra(u); X_,Y_=p[0]+dx*Z,p[1]+dy*Z
            linea(c2,[(p[0],p[1]),(X_,Y_)],7*Z,(.05,.04,.1,.9)); linea(c2,[(p[0],p[1]),(X_,Y_)],3*Z,(1,1,1,1)); chispas(c2,*p,u/.5,14,5,((1,1,1),(1,.9,.5),(1,.75,.2)),150)
            pon(F,rot(NOM[c],54,'blanco'),X_,Y_,z); bola_=0
            if u>.32: w=ancho(NOM[c],54*Z); k_=eo((u-.32)/.18); linea(c2,[(X_-w/2-8*Z,Y_+4*Z),(X_-w/2-8*Z+(w+16*Z)*k_,Y_-6*Z)],10*Z,(.86,.12,.16,1))
    if sc=='M3' or (sc=='M4' and t<seg['M4'][0]+.3):
        u=t-pal('n7',len(it('n7')['w'])-1)+.12
        if u>0 and sc=='M3':
            p,_=cam.p1(v3(-96.8,32.8)*(1+E.ex*float(altura(-96.8,32.8)[0]))); j=(1-eo(u/.22))*260*Z; Y=p[1]-j; c2.save(); c2.move_to(p[0],Y); c2.curve_to(p[0]-16*Z,Y-46*Z,p[0]-46*Z,Y-62*Z,p[0]-46*Z,Y-104*Z); c2.arc(p[0],Y-104*Z,46*Z,math.pi,0); c2.curve_to(p[0]+46*Z,Y-62*Z,p[0]+16*Z,Y-46*Z,p[0],Y); c2.close_path(); c2.set_source_rgb(.90,.20,.24); c2.fill_preserve(); c2.set_source_rgb(.10,.05,.12); c2.set_line_width(6*Z); c2.stroke(); c2.arc(p[0],Y-104*Z,18*Z,0,7); c2.set_source_rgb(1,1,1); c2.fill(); c2.restore(); chispas(c2,p[0],p[1],(u-.2)/.5,24,5,((1,1,1),(1,.9,.5),(1,.75,.2)),260); pon(F,rot('DALLAS',84,'oro'),p[0],p[1]-205*Z-j,entra(u))
    panel(c2,F,t,m,n); mezcla(F,S2)
    # rótulos grandes
    for a,x,y,k,d in NO:
        nx=next((z[0] for z in NO if z[0]>a),RE)
        if a<=t<nx: texto(F,t-a,f'NOCHE {k}',1090,150,128,'oro',nx-a,-.02)
    if CR<=t and sc=='M2' and t<it('n5')['t']-.1: texto(F,t-CR-.1,'×2',1620,260,250,'oro',it('n5')['t']-.1-CR,-.06)
    if sc=='M4':
        for mm,t0,la in((4,pal('c3',1)-.1,37),(8,pal('c3',3)+.25,49)):
            u=t-t0
            if u>0 and t<it('c4')['t']-.1: p,_=cam.p1(v3(-139,la)); pon(F,rot(f'NOCHE {int(math.log2(mm))}',74,'oro'),p[0],p[1],entra(u,it('c4')['t']-.1-t0))
    subt(F,t); F=cv2.multiply(F,VIG,scale=1/255)
    # entrada/salida de planos: destello
    for a,b in seg.values():
        pass
    z=max(0,1-(t-seg['M3'][0])/.14) if sc=='M3' else max(0,1-(t-seg['M4'][0])/.16) if sc=='M4' else max(0,1-(t-seg['M2'][0])/.14) if sc=='M2' else 0
    return cv2.addWeighted(F,1-.85*z,np.full_like(F,255),.85*z,0) if z>0 else F
if __name__=='__main__':
    if sys.argv[1]=='f':
        import time; os.makedirs(''+os.environ.get('SAL','/home/claude/mx/p/st')+'',exist_ok=True)
        for a in sys.argv[2:]: z=time.time(); cv2.imwrite(f''+os.environ.get('SAL','/home/claude/mx/p/st')+f'/{float(a):06.2f}.jpg',cuadro(float(a)),[1,90]); print(a,round(time.time()-z,1),flush=True)
    else:
        import subprocess; a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','medium','-crf',os.environ.get('CRF','17'),'-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60',o],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(cuadro(i/60).tobytes()); (i%30==0) and print(i,flush=True)
        p.stdin.close(); p.wait()
