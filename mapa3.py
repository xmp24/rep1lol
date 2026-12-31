# «¿Y si cada país tuviera su edad real?» — mapa que se enciende año a año, colores por edad, carnets y caras que envejecen
import sys,os,re,bisect
from arte import *
from nom import NOM
from nac import NAC,EDAD,frac
TL=json.load(open('tl_edad.json')); I=TL['I']; S_=TL['S']; FIN=TL['FIN']; IT=[l['t'] for l in I]; NOM['PS']='Palestina'
_d=open('doble.py').read(); _m=open('mapa.py').read(); _v=open('v.py').read(); _2=open('mapa2.py').read()
def saca(a,b,t=_d): i=t.index(a); exec(t[i:t.index(b,i)],globals())
saca('def mira(','# ---------- espacio'); saca('def back(','def mil('); saca('def chispas(','def polvo(',_v)
saca('# contornos TrueType','FL=os.environ',_m); FL=os.environ.get('FL','/home/claude/edad/fl'); saca('class Tx(','Lf=C.CDLL',_m)
Lf=C.CDLL(FL+'/f3.so')
def mips(n,x0,y1,k):
    t=Tx(); a=np.load(f'{FL}/{n}.npy'); t.x0,t.y1,t.k=x0,y1,k; q=0; lin=n[0]=='i'; KP=[]
    while q<8 and min(a.shape[:2])>40:
        a=np.ascontiguousarray(a); KP.append(a); t.p[q]=u8(a); t.w[q],t.h[q]=a.shape[1],a.shape[0]
        if lin: H2,W2=a.shape[0]//2,a.shape[1]//2; b=np.empty((H2,W2,2),np.uint8); b[...,0]=a[1:2*H2:2,1:2*W2:2,0]; b[...,1]=cv2.resize(a[...,1],(W2,H2),interpolation=cv2.INTER_AREA); a=b
        else: a=cv2.resize(a,(a.shape[1]//2,a.shape[0]//2),interpolation=cv2.INTER_AREA)
        q+=1
    t.n=q; t.KP=KP; return t
REGI=dict(R=(-128,54,110),E=(-30,64,100),A=(-20,38,100),S=(54,57,80)); CAJ=dict(R=(-120,-52,-50,46),E=(-24,40,32,62),A=(-16,-33,52,33),S=(60,-10,154,52))
@functools.lru_cache(2)
def reg(n): return mips(n,*REGI[n]),mips('i'+n,*REGI[n])
TG=mips('G',-180,90,12288/360); IG=mips('iG',-180,90,12288/360); KI=['']+sorted(c for c in G if len(c)==2); IX={c:i for i,c in enumerate(KI)}
saca('NAVY=','def it(id)',_m); saca('# ---------- letras y cajas','AMAR=',_m); saca('def bola(cx,c','def dialogo',_m); saca('_r=np.random.RandomState(5)','FMX=',_m)
ALI=dict(DO='República Dominicana',US='Estados Unidos',CD='El Congo',KR='Corea del Sur',AE='Emiratos Árabes',ML='Mali',CG='Congo-B',SD='Sudán-N',GN='Guinea-C',IL='Isr-',PS='Pal-')
NAME={k:re.compile(r'(?<!\w)'+re.escape(ALI.get(k,v))+r'(?!\w)') for k,v in NOM.items()}
for s in S_: s['L']=[l for l in I if l['sc']==s['i']]; s['A'],s['B']=s['a']/60,s['b']/60
SA=[s['A'] for s in S_]
for s in S_:
    for j,l in enumerate(s['L']): # sitio para el bocadillo: el que habla, un poco más arriba
        if 'c' in l['o'] and (l['c']!='N' or j+1<len(s['L']) and s['L'][j+1]['c']!='N' and 'c' not in s['L'][j+1]['o']):
            q=[float(x) for x in l['o']['c'].split(',')]
            if q[2]<1.3: q[1]-=3.4*q[2]; l['o']['c']=','.join(map(str,q))
saca('def esc(t)','# ---------- crecimiento',_2); HE='XX'; saca('CK=[]','# ---------- voz',_2); saca('def habla(t)','EXL=dict',_2)
EXL=dict(g='sorpresa',m='miedo',a='enfado',t='triste',r='feliz',d='sueno',f='feliz',e='listo',n='duda'); EXL['']='feliz'
saca('def dormida(','NUMW=',_2)
NUMW=set('uno dos tres cuatro cinco seis ocho diez doce quince dieciséis diecisiete diecinueve veinte treinta cuarenta cincuenta sesenta setenta ochenta noventa ciento cien doscientos quinientos seiscientos setecientos ochocientos novecientos mil millones veinticinco veintidós veintiuno veinticuatro trescientos cuarenta edad'.split())
saca('@functools.lru_cache(400)\ndef amar','def subt',_2)
_s=_2[_2.index('def subt('):_2.index('def fmt(')].replace("esc(l['t'])['ty']=='cosmos'","esc(l['t'])['ty']=='reloj'"); exec(_s,globals())
_f=_2[_2.index('def ficha('):_2.index('def lineas_(')]; exec(_f,globals()); saca('def pin(','@functools',_2)
REG=[c for c in KI if c]; R195=[c for c in REG if c in NAC]; AN={c:frac(c) for c in R195}; AN['XK']=2008.13; AN['TW']=1949.95; ORD=sorted(R195,key=lambda c:AN[c])
def nombrados(l): return sorted((c for c,g in NAME.items() if g.search(l['x']) and c in G),key=lambda c:NAME[c].search(l['x']).start())
def tn(l,c): return pw(l,NAME[c].search(l['x']).group())
# ---------- el año corre: puntos (t, año)
PT={}; NTB={}
for s in S_:
    y=s['p'].get('y')
    if y is None: continue
    P=[(s['A'],y)]
    for l in s['L']:
        if 'y' not in l['o']: continue
        y1=l['o']['y']; P.append((l['t'],y)); z=y
        if l['o'].get('n'):
            for c in nombrados(l):
                if y-1<=AN[c]<=y1+.02: q=tn(l,c); z=max(z,AN[c]); P.append((q+.02,z)); NTB[(s['i'],c)]=q
        P.append((max(P[-1][0]+.25,l['t']+l['d']*(.93 if not l['o'].get('tres') else .55)),y1)); y=y1
    PT[s['i']]=(np.array([a for a,_ in P]),np.array([b for _,b in P],float))
def anio(t,s):
    if s['i'] not in PT: return None
    return float(np.interp(t,*PT[s['i']]))
def tb(s,c):
    """instante en que nace c en la escena (o -1e9 / 1e9)"""
    if (s['i'],c) in NTB: return NTB[(s['i'],c)]
    T,Y=PT[s['i']]; a=AN[c]
    if a<=Y[0]: return -1e9
    if a>Y[-1]: return 1e9
    k=int(np.searchsorted(Y,a)); u=(a-Y[k-1])/max(1e-9,Y[k]-Y[k-1]); return float(T[k-1]+u*(T[k]-T[k-1]))
TB={s['i']:{c:tb(s,c) for c in AN} for s in S_ if s['i'] in PT}
# ---------- colores
TR=[(20,'-20',(255,244,150)),(40,'20-39',(255,206,84)),(60,'40-59',(255,150,66)),(80,'60-79',(244,96,84)),(120,'80-119',(214,64,132)),(250,'120-249',(150,70,196)),(500,'250-499',(84,82,214)),(9999,'+500',(38,48,120))]
def ctr(e): return next(c for a,_,c in TR if e<a)
URSS15='RU UA BY KZ UZ GE AM AZ TM KG TJ MD EE LV LT'.split(); PAP=(150,166,176); GRIS=(120,104,92)
def viva(c,t,s):
    # antes del apagón: 1 encendido .. 0 apagado
    l=next((z for z in s['L'] if 'Apagamos' in z['x']),None)
    if not l: return 0.
    q=pw(l,'Apagamos')+.1; lo=((G[c]['c'][0]+130)%360)/360; return 1-ss((t-q-1.1*lo)/.35)
def estado(t,s):
    st=np.zeros((256,5),np.float32); y=anio(t,s); L=s['L']
    if y is not None:
        for c,q in TB[s['i']].items():
            u=t-q; i=IX[c]
            if u<0: st[i]=(*PAP,1-viva(c,t,s),0)
            else: st[i]=(*PAP,1-eo(u/.35),.85*math.exp(-u*4.2) if u<2 else 0)
        for c in URSS15:
            a=ss((y-(1922.9 if c not in('EE','LV','LT') else 1940.5))/.8); q=TB[s['i']][c] if c not in('EE','LV','LT') else TB[s['i']].get('UA',1e9)+.12*('EE LV LT'.split().index(c)+1)
            if y>1991.95 and s['p']['y']>1991.95: a=0
            if a>0 and (t<q+.35): v=1-eo((t-q)/.35) if t>q else 1; st[IX[c]]=(58,48,206,max(a*v,0) if t>q or c in('EE','LV','LT') else 1,.85*math.exp(-(t-q)*4) if t>q else 0) if a>=1 or c in('EE','LV','LT') else (*(np.array(PAP)*(1-a)+np.array((58,48,206))*a),1,0)
    for l in L:
        o=l['o']
        if o.get('b') and t>=l['t']-.1:
            u=t-l['t']; nx=next((z['t'] for z in L if z['t']>l['t']),1e9); f=1-ss((t-nx+.4)/.4)
            for c in REG:
                if c not in EDAD: st[IX[c]]=(*PAP,eo((u-.2)/.4)*f,0); continue
                k=next(i for i,(a,_,_) in enumerate(TR) if EDAD[c]<a); q=u-.12-.21*k; st[IX[c]]=(*ctr(EDAD[c])[::-1],eo(q/.3)*f if q>0 else 0,.55*math.exp(-q*5) if 0<q<2 else 0)
            if u<.12: pass
    ms=[l for l in L if 'm' in l['o'] and t>=l['t']]
    if ms:
        l=ms[-1]; pv=ms[-2]['o']['m'] if len(ms)>1 else 0; m=l['o']['m']; q0=l['t']+l['d']*.42; ap=ss((t-ms[0]['t'])/.4); C_=[c for c in R195 if pv<=EDAD[c]<m]; C_.sort(key=lambda c:EDAD[c])
        for c in REG:
            if c not in EDAD or EDAD[c]>=m: st[IX[c]]=(*GRIS,.88*ap,0)
            elif EDAD[c]>=pv: q=t-q0-.6*C_.index(c)/max(1,len(C_)); st[IX[c]]=(*GRIS,.88*ap*(1-eo(q/.3)) if q>0 else .88*ap,.8*math.exp(-q*4) if 0<q<2 else 0)
    return st,y
def cuantos(t,s):
    ms=[l for l in s['L'] if 'm' in l['o'] and t>=l['t']]
    if not ms: return None
    l=ms[-1]; pv=ms[-2]['o']['m'] if len(ms)>1 else 0; q0=l['t']+l['d']*.42; n0=sum(e<pv for e in EDAD.values()); n1=sum(e<l['o']['m'] for e in EDAD.values()); u=cl((t-q0)/.6); return l['o']['m'],int(round(n0+(n1-n0)*u)),l,t-q0
# ---------- accesorios de edad. R = medio tamaño de cara; a = 0..1 aparición
def curva(cx,P,cer=True):
    cx.move_to(*P[0]); n=len(P)
    for i in range(1,n,3): cx.curve_to(*P[i],*P[i+1],*P[i+2])
    if cer: cx.close_path()
def vejez(cx,x,y,R,e,c,t,a=1.,boca=0.,hab=False):
    if a<=.03 or R<13*Z: return
    lw=max(.045,1.6*Z/R); h=sum(map(ord,c)); ink=(.135,.075,.055); BL=(.985,.98,.965); GR=(.84,.86,.89) if e<500 else BL; so=(.74,.78,.85); cx.save(); cx.translate(x,y); cx.scale(R,R); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.set_line_join(ca.LINE_JOIN_ROUND)
    def pinta(col,w=1.5): cx.set_source_rgb(*col); cx.fill_preserve(); cx.set_source_rgb(*ink); cx.set_line_width(lw*w); cx.stroke()
    if e<20: # el pequeño: gorra de hélice, pecas y aparato
        cx.save(); cx.translate(0,-.72); cx.scale(a,a); cx.move_to(-.50,.04); cx.curve_to(-.48,-.52,.48,-.52,.50,.04); cx.close_path(); pinta((.95,.30,.34)); cx.move_to(-.17,.04); cx.curve_to(-.15,-.36,.15,-.36,.17,.04); cx.close_path(); pinta((1,.82,.25)); cx.move_to(.40,.05); cx.curve_to(.6,-.06,.86,-.02,.88,.10); cx.line_to(.40,.10); cx.close_path(); pinta((.25,.55,.95)); cx.move_to(0,-.38); cx.line_to(0,-.54); cx.set_source_rgb(*ink); cx.set_line_width(lw*1.6); cx.stroke(); w=.34*abs(math.cos(t*9))+.05
        for s in(-1,1): cx.save(); cx.translate(s*w*.55,-.55); cx.scale(w*.55,.07); cx.arc(0,0,1,0,7); cx.restore(); pinta((.35,.85,.55),1.2)
        cx.restore()
        for s in(-1,1):
            for q,z in((.50,.16),(.62,.10),(.60,.24)): cx.new_path(); cx.arc(s*q,z,.028*a,0,7); cx.set_source_rgb(.72,.36,.22); cx.fill()
        if boca<.10: # aparato
            cx.move_to(-.27,.32); cx.curve_to(-.15,.40,.15,.40,.27,.32); cx.curve_to(.24,.60,-.24,.60,-.27,.32); cx.close_path(); pinta((1,1,1),1.3); cx.move_to(-.22,.445); cx.curve_to(-.1,.49,.1,.49,.22,.445); cx.set_source_rgb(.45,.55,.68); cx.set_line_width(.03); cx.stroke()
            for q in(-.14,-.05,.05,.14): cx.rectangle(q-.025,.435,.05,.055); cx.set_source_rgb(.62,.70,.80); cx.fill()
    elif e<40: pass
    elif e<65:
        if h%2: # gafas
            for s in(-1,1): cx.new_path(); cx.arc(s*.355,-.25,.36*a,0,7); cx.set_source_rgb(*ink); cx.set_line_width(lw*1.7); cx.stroke()
        else: # bigote castaño
            for s in(-1,1): cx.move_to(0,.24); cx.curve_to(s*.12*a,.14,s*.32*a,.16,s*.40*a,.32); cx.curve_to(s*.28*a,.33,s*.12*a,.34,0,.27); cx.close_path(); pinta((.42,.27,.18),1.1)
    if e>=65:
        k=min(1.,(e-55)/200); 
        for s in(-1,1): # arrugas y cejas pobladas
            for q in(0,1,2) if e>=100 else (0,1): cx.move_to(s*.70,-.30+q*.10); cx.line_to(s*(.79+.03*(q==1)),-.36+q*.13); 
            cx.set_source_rgba(*ink,.75*a); cx.set_line_width(lw*.9); cx.stroke(); cx.move_to(s*.22,.13); cx.curve_to(s*.30,.18,s*.42,.18,s*.50,.12); cx.set_source_rgba(*ink,.55*a); cx.stroke()
            u=.8+.5*k; cx.save(); cx.translate(s*.36,-.76); cx.scale(a*u,a*u); cx.rotate(s*(.10+.12*k)); curva(cx,[(-.26,.05),(-.22,-.10),(-.05,-.15),(.05,-.12),(.18,-.12),(.27,-.06),(.28,.05),(.22,.12),(.12,.05),(.02,.07),(-.08,.05),(-.18,.13),(-.26,.05)]); pinta(GR,1.25); cx.restore()
    if 65<=e<100 and h%3!=0:
        for s in(-1,1): cx.new_path(); cx.arc(s*.355,-.24,.35*a,0,7); cx.set_source_rgba(.75,.9,1,.18); cx.fill_preserve(); cx.set_source_rgb(.30,.24,.30); cx.set_line_width(lw*1.5); cx.stroke()
        cx.move_to(-.03,-.26); cx.line_to(.03,-.26); cx.stroke()
    if e>=100: # barba: crece con los siglos
        L=.30+.55*min(1.,(e-100)/200)+.75*min(1.,max(0,e-300)/900)+.65*min(1.,max(0,e-1200)/1500); L*=a; w=.44+.24*min(1,(e-100)/500); sw=math.sin(t*1.7+h)*.05*L; hy=.44+.13*boca; hw=.22+.05*boca; hh=.09+.20*boca
        def bar():
            cx.new_path(); cx.move_to(-w*a,.10); cx.curve_to(-w*1.18,.40,-w*1.05,.62,-w*.72+sw*.3,.62+L*.55); cx.curve_to(-w*.45+sw*.7,.66+L*.80,-w*.18+sw,.62+L*.92,sw*1.4,.62+L*1.12); cx.curve_to(w*.18+sw,.62+L*.92,w*.45+sw*.7,.66+L*.80,w*.72+sw*.3,.62+L*.55); cx.curve_to(w*1.05,.62,w*1.18,.40,w*a,.10); cx.curve_to(w*.70,.24,w*.45,.30,hw,.30); cx.curve_to(hw*.6,.26,-hw*.6,.26,-hw,.30); cx.curve_to(-w*.45,.30,-w*.70,.24,-w*a,.10); cx.close_path()
        def hoyo(): cx.new_sub_path(); cx.save(); cx.translate(0,hy); cx.scale(hw,hh); cx.arc(0,0,1,0,2*math.pi); cx.restore(); cx.close_path()
        cx.set_fill_rule(ca.FILL_RULE_EVEN_ODD); bar(); hoyo(); cx.set_source(lg(0,.2,0,.7+L,(0,*BL),(1,*so))); cx.fill(); bar(); cx.set_source_rgb(*ink); cx.set_line_width(lw*1.35); cx.stroke(); cx.set_fill_rule(ca.FILL_RULE_WINDING)
        for q in(-.5,-.17,.2,.52): cx.move_to(q*w,.70); cx.curve_to(q*w*.95+sw*.4,.66+L*.35,q*w*.7+sw*.6,.64+L*.5,q*w*.55+sw,.60+L*.72)
        cx.set_source_rgba(.52,.58,.68,.9); cx.set_line_width(lw*.85); cx.stroke()
        for s in(-1,1): # bigote
            z=1+.35*min(1,(e-100)/600); cx.move_to(0,.20); cx.curve_to(s*.12*z*a,.08,s*.36*z*a,.10,s*.50*z*a,.36+.05*math.sin(t*2+h)*a); cx.curve_to(s*.34*z*a,.36,s*.14*z*a,.36,0,.25); cx.close_path(); pinta(BL,1.2)
    cx.restore()
def vj(c,t,s):
    """cuánto se nota ya su edad (0..1)"""
    p=s['p']; L=s['L']
    if c not in EDAD: return 0.
    ola=next((l for l in L if l['o'].get('ola')),None); q=cam_t(t); 
    def on():
        if not ola: return 0.
        X=v3(*(POS.get(c) or G[c]['c'])); lo=G[c]['c'][0]; d=((q[0]+75-lo)%360)/150; u=t-(ola['t']+ola['d']*(.35 if not p.get('vuelta') else .30)+.9*min(1.5,d)); return cl(u/.35)
    if p.get('vuelta'): 
        a=1-ss(on()); b=next((l for l in L if l['o'].get('barba')==c),None)
        if b and t>b['t']+b['d']-.05: a=back((t-b['t']-b['d']+.05)/.3)
        return a
    if p.get('joven'):
        jv=next((l['t'] for l in L if l['o'].get('joven')==c),1e9); v=next((l for l in L if l['o'].get('v')==c),None)
        if c=='SS' and p.get('hook'): return 1.
        if v: return back((t-v['t']-.05)/.35) if t>=v['t']+.05 else 0.
        u=on(); return back(u) if u>0 else 0.
    return 1.
# ---------- carnet
MES='ENE FEB MAR ABR MAY JUN JUL AGO SEP OCT NOV DIC'.split()
def nacio(c):
    y,m,d=NAC[c]
    if c=='JP': return '660 a. C. (leyenda)'
    if c in('DK','ET','TH','MC','IR','OM','ES','JP'): return str(y)
    return f'{d} {MES[m-1]} {y}'
def carnet(cx,t,l,s):
    c=l['o']['k']; k0=l['t']+min(l['d']*.22,.6) if not s['p'].get('hook') else l['t']+.10; q0=TB.get(s['i'],{}).get(c,-1); k0=max(k0,q0+.12) if q0<1e8 else k0; nx=next((z['t'] for z in s['L'] if z['t']>l['t'] and ('c' in z['o'] or 'k' in z['o'] or 'y' in z['o'])),s['B']); fin=min(nx-.02,l['t']+l['d']+4.5); u=t-k0
    if u<0 or t>=fin: return
    ho=s['p'].get('hook'); x,y=(1130,235) if ho else (1356,300); w,h=(700,470) if ho else (536,360); e=w/700; z=back(u/.3)*(1-ss((t-fin+.16)/.16))
    if z<.03: return
    cx.save(); cx.translate((x+w/2)*Z,(y+h/2)*Z); cx.rotate(-.035+.012*math.sin(t*1.4)); cx.scale(z*e,z*e); cx.translate(-350*Z,-235*Z)
    caja(cx,0,0,700,470,30,(.985,.965,.90),1,TIN,8); rr(cx,4*Z,4*Z,692*Z,84*Z,26*Z); cx.set_source_rgb(*ROJ); cx.fill(); cx.rectangle(4*Z,50*Z,692*Z,40*Z); cx.fill(); letra(cx,'CARNET DE PAÍS',350,66,54,BLA,.5,0)
    caja(cx,34,118,236,236,18,(.70,.86,.98),1,TIN,6); cx.save(); rr(cx,37*Z,121*Z,230*Z,230*Z,16*Z); cx.clip(); ag=vj(c,t,s) if ho else 1.; bolae(cx,c,152,232,84,t,'listo' if u<1.1 or c!='SS' else 'feliz',(0,.5),ag); cx.restore()
    letra(cx,'NOMBRE',300,146,26,(.45,.42,.55),0,0); T=50; nm=NOM[c].upper()
    while ancho(nm,T*Z,'lilita')/Z>370: T-=2
    letra(cx,nm,300,196,T,TIN,0,0); letra(cx,'NACIÓ',300,238,26,(.45,.42,.55),0,0); T=44; nm=nacio(c)
    while ancho(nm,T*Z,'lilita')/Z>370: T-=2
    letra(cx,nm,300,284,T,TIN,0,0); letra(cx,'FIRMA',300,322,22,(.45,.42,.55),0,0); cx.move_to(376*Z,322*Z); [cx.line_to((376+i*7)*Z,(316+math.sin(i*1.3+ord(c[0]))*11-i*.3)*Z) for i in range(int(34*cl((u-.2)/.5)))]; cx.set_source_rgb(.16,.26,.62); cx.set_line_width(5*Z); cx.stroke()
    v=u-(.55 if not s['p'].get('hook') else .30); caja(cx,34,372,632,74,16,NAVY,1); letra(cx,'EDAD REAL',58,424,40,CEL,0,0)
    if v>0: n=int(round(EDAD[c]*eo(v/.45))); letra(cx,f'{n:,}'.replace(',','.')+' AÑOS',642,429,56,AMA,1,0,z=1); 
    cx.restore()
    if 0<v-.45<.5: chispas(cx,(x+w*.7)*Z,(y+h*.85)*Z,(v-.45)/.5,16,6,((1,1,1),(1,.9,.5),(1,.75,.2)),200)
def bolae(cx,c,x,y,R,t,ex,b,ag):
    bola(cx,c,x,y,R,t,EX[ex],b); vejez(cx,x*Z,y*Z,R*.72*Z*TAM_(c),EDAD.get(c,30),c,t,ag,b[0])
def TAM_(c): return 1.
_dl=_s[_s.index('def dialogo('):].replace("bola(cx,l['c'],150,900-10*abs(math.sin(t*9))*b[0],104*z,t,EX[EXL[l['e']]],b)","bolae(cx,l['c'],150,900-10*abs(math.sin(t*9))*b[0],104*z,t,EXL[l['e']],b,vj(l['c'],t,s))"); exec(_dl,globals())
# ---------- paneles
def fy(y): return (f'{int(math.ceil(-y))} a. C.' if y<0 else str(int(y+1e-3)))
def panel(cx,t,s,y):
    p=s['p']; h=p.get('h')
    if h and not p.get('hook'):
        s1,s2='EDAD REAL',h
        if p.get('noche'): s1='ESTA NOCHE'; s2='00:00' if p.get('fin') or any(l['o'].get('s')=='00:00' and t>l['t'] for l in s['L']) else '23:59'
        w1=ancho(s1,40*Z,'lilita')/Z+34; w2=ancho(s2,40*Z,'lilita')/Z+36; caja(cx,28,24,w1+w2,60,12,NAVY,.96); rr(cx,28*Z,24*Z,w1*Z,60*Z,12*Z); cx.set_source_rgb(*AMA); cx.fill(); letra(cx,s1,28+w1/2,69,40,TIN,.5,0); letra(cx,s2,28+w1+w2/2,69,40,BLA,.5,0)
    if y is not None and not viva('US',t,s)>0:
        x,yy,w,H_=1470,24,424,238; Q=TB[s['i']]; na=[c for c in R195 if Q[c]<=t]; hot=any(0<t-Q[c]<.5 for c in R195); caja(cx,x,yy,w,H_,18,NAVY,.96,AMA if hot else None); T,Y=PT[s['i']]; k=min(len(T)-1,max(1,int(np.searchsorted(T,t)))); lento=(1960<=y<1961 or 1991<=y<1992); tt=fy(y); letra(cx,(MES[min(11,int((y%1)*12+1e-6))]+' DE') if lento else 'AÑO',x+w/2,yy+40,30,CEL,.5,0); T_=112
        while ancho(tt,T_*Z,'lilita')/Z>w-40: T_-=4
        letra(cx,tt,x+w/2,yy+132,T_,BLA,.5,0); n=len(na); rr(cx,(x+26)*Z,(yy+154)*Z,(w-52)*Z,18*Z,9*Z); cx.set_source_rgba(1,1,1,.16); cx.fill()
        if n: rr(cx,(x+26)*Z,(yy+154)*Z,max(18,(w-52)*n/195)*Z,18*Z,9*Z); cx.set_source_rgb(*AMA); cx.fill()
        letra(cx,'PAÍSES',x+26,yy+216,30,BLA,0,0); letra(cx,f'{n} DE 195',x+w-26,yy+216,34,AMA,1,0)
        if not any('k' in l['o'] and l['t']-.1<=t<l['t']+l['d']+4.6 and not any(z['t']>l['t'] and z['t']<=t and ('c' in z['o'] or 'y' in z['o']) for z in s['L']) for l in s['L']):
            na=sorted((c for c in na if Q[c]>-1e8),key=lambda c:-Q[c])
            for k,c in enumerate(na[:5]):
                u=back((t-Q[c])/.25) if k==0 else 1; Y=yy+H_+14+k*50; X=x+(1-u)*460; caja(cx,X,Y,w,42,10,NAVY,.93); bandera(cx,c,X+14,Y+8,40); traza(cx,NOM[c],(X+68)*Z,(Y+30)*Z,26*Z); cx.set_source_rgb(1,1,1); cx.fill(); letra(cx,f'{EDAD[c]:,}'.replace(',','.')+' años',X+w-16,Y+31,28,AMA,1,0)
    q=cuantos(t,s)
    if q:
        m,n,l,u=q; u0=t-[z for z in s['L'] if 'm' in z['o']][0]['t']; x,yy,w,H_=1450,24,444,400; cx.save(); cx.translate((1-back(u0/.3))*520*Z,0); caja(cx,x,yy,w,H_,20,NAVY,.96,AMA if 0<u<1 else None); mm=min(m,67); z=1+.10*math.exp(-max(0,t-l['t'])*6); letra(cx,'SI TIENES',x+w/2,yy+46,34,CEL,.5,0); letra(cx,f'{m} AÑOS',x+w/2,yy+124,80,BLA,.5,0,z=z); letra(cx,'ERES MAYOR QUE',x+w/2,yy+182,34,CEL,.5,0); letra(cx,str(n) if u>0 else '?',x+w/2,yy+318,150,AMA if u>0 else BLA,.5,0,z=1+(.08*math.sin(t*9) if u<=0 else 0)+.08*math.exp(-max(0,u-.6)*6)*(u>.6)); letra(cx,'PAÍS' if n==1 and u>0 else 'PAÍSES',x+w/2,yy+376,46,BLA,.5,0); cx.restore()
def leyenda(cx,x,y,u,T=30):
    for i,(a,nm,c) in enumerate(TR):
        z=back((u-.12-.21*i)/.24) if u>.12+.21*i else 0
        if z<.03: continue
        Y=y+i*T*2.05; cx.save(); cx.translate(x*Z,Y*Z); cx.scale(z,z); caja(cx,-150,-T*.92,300,T*1.84,T*.5,tuple(v/255 for v in c),1,TIN,5); letra(cx,nm+(' años' if i in(0,) else ''),0,T*.40,T*1.15,TIN if i<3 else BLA,.5,0); cx.restore()
def titulo(cx,t,s):
    l=next(z for z in s['L'] if z['o'].get('tit')); nx=next(z['t'] for z in s['L'] if z['t']>l['t']); f=1-ss((t-nx+.25)/.22)
    if not l['t']<=t<nx: return
    for i,(q,c,T,Y) in enumerate((('¿Y SI',BLA,104,250),('CADA PAÍS',AMA,136,385),('TUVIERA SU',BLA,100,500),('EDAD REAL?',CEL,140,640))): u=t-l['t']-.05-.26*i; letra(cx,q,1490,Y,T,c,.5,.16,z=back(u/.28)*f if u>0 else 0,ang=-.03)
# ---------- cuadro
def cuadro(t):
    s=esc(t); p=s['p']; q=cam_t(t); L_S=s['L']; hook=p.get('hook'); st,y=estado(t,s); sh=0; TE=[]
    if y is not None:
        for c,z in TB[s['i']].items(): u=t-z; sh+=2.2*(1-u/.25)**2 if 0<u<.25 and c in NAC else 0
        sh=min(sh,6)
    alt=math.exp(q[2]); cam=Cam(q[0],q[1],alt,q[3],q[4],q[5]+sh*math.sin(t*83),sh*math.cos(t*71)); no=.88 if p.get('noche') else .34 if hook else .20 if y is not None else 0.
    if p.get('fin'): no=.60
    if any(l['o'].get('b') for l in L_S) and no: bl=next(l for l in L_S if l['o'].get('b')); no*=1-ss((t-bl['t'])/.4)
    lo=(q[0]+180)%360-180; rn='E'; fuera=1
    if alt<1.35:
        for n,(a,b,c_,d) in CAJ.items():
            if a<=lo<=c_ and b<=q[1]<=d: rn=n; fuera=0; break
    if fuera: rn='A' if -20<lo<54 and q[1]<34 else 'R' if lo<-30 else 'S' if lo>54 else 'E'
    if p.get('S'): rn=p['S']
    RT,IR=reg(rn); bg=fondo(t,no); F=np.empty((H,W,3),np.uint8); lk=0. if any(l['o'].get('b') for l in L_S) else 1.
    Lf.mundo(C.byref(TG),C.byref(RT),C.byref(IG),C.byref(IR),f8(cam.arr),cf(FOCO),cf(cam.ox),cf(cam.oy),f4(np.ascontiguousarray(st)),cf(no),cf(999.),u8(LUZ),LUZ.shape[1],LUZ.shape[0],cf(lk),cf(t),SS,W,H,u8(bg),u8(F))
    l,uu=habla(t); S,cx=lienzo(); Q=TB.get(s['i']); bcol=any(z['o'].get('b') and t>z['t']+.1 for z in L_S); mm=cuantos(t,s); bot=250 if any(z['c']!='N' and z['t']-.1<=t<z['t']+z['d']+.2 for z in L_S) else 190; kc=any('k' in z['o'] and z['t']<=t<z['t']+z['d']+4.4 for z in L_S)
    # caras, de grande a pequeña
    for c in sorted(R195,key=lambda c:-G[c]['r']):
        if bcol: break
        if Q and Q[c]>t and viva(c,t,s)<.6: continue
        if mm and EDAD[c]>=mm[0]: continue
        X=v3(*(POS.get(c) or G[c]['c']))
        if float(X@cam.P)/cam.d<(1/cam.d)+.05: continue
        yo=l and l['c']==c; b=boca_(l,uu) if yo else (0,.5); P_,vi=cam.p1(X); px=G[c]['r']*cam.px*.0175; foco=yo or any((z['o'].get('k')==c or z['o'].get('cf')==c) and z['t']-.3<=t for z in L_S); mi=(27 if not Q else 24)*Z
        if not vi or not foco and px<mi: continue
        if not foco and (P_[1]>H-bot*Z or P_[1]<50*Z or P_[0]>1420*Z and P_[1]<(530 if Q or mm else 90)*Z and not hook or P_[0]<560*Z and P_[1]<110*Z or kc and P_[0]>1330*Z and P_[1]<690*Z and not hook): continue
        ag=vj(c,t,s); e=EDAD[c]; ex=EXL[l['e']] if yo else ('sueno' if p.get('dorm') else 'feliz' if e<40 and not p.get('noche') or hook and t<S_[0]['L'][2]['t'] else 'duda' if ag<.5 else 'meh' if e>=100 and (sum(map(ord,c))+int(t/2.3))%3 else 'duda'); st_=dict(tcara=1.25 if yo else 1.); nac=1.
        if Q and t-Q[c]<.5 and Q[c]>-1e8: nac=back((t-Q[c])/.35); ex='sorpresa' if not yo else ex
        if foco and px<70*Z: st_['rpx']=(70 if c!='SM' else 78)*Z*nac
        elif nac<1: st_['rpx']=max(9*Z,min(px*1.1*TAM.get(c,1)*nac*(1.25 if yo else 1),235*Z))
        if ex=='sueno':
            R_=cara(cx,cam,c,EX[ex],(0,0),0,.5,0,st_,0.,1.)
            if R_ is not None: dormida(cx,R_[0][0],R_[0][1],R_[1]*1.02,.25+.25*math.sin(t*2+ord(c[0]))); (R_[1]>70*Z) and [letra(cx,'Z',(R_[0][0]+R_[1]*(.8+.9*u))/Z,(R_[0][1]-R_[1]*(.45+1.1*u))/Z,34+40*u,CEL,.5,.2,z=ss(u/.15)*(1-ss((u-.75)/.25))) for u in [((t/3.2+k/3+ord(c[0])*.1)%1) for k in range(3)]]
            continue
        R_=cara(cx,cam,c,EX[ex],mira(c,t),b[0],b[1],parp(c,t),st_,1.,1+.03*math.sin(t*2.2+ord(c[0]))+.08*b[0],1.,0.,(b[0]*.6,b[0]*.6) if e<65 or ag<.5 else (-.4,-.4))
        if R_ is not None and ag>.03: vejez(cx,R_[0][0],R_[0][1],R_[1],e,c,t,ag,b[0],yo)
    if y is not None and 1945<y<1991.95 and p['y']<1991.9: P_,vi=cam.p1(v3(92,62)); a=(1-ss((y-1991.2)/.3)); vi and P_[1]>90*Z and letra(cx,'URSS',P_[0]/Z,P_[1]/Z,min(120,95/alt*1.4),AMA,.5,.15,z=a)
    def choca(x,y,w,h):
        for d in (0,.6,-.6,1.2,-1.2,1.8,-1.8,2.4,-2.4,3.0,-3.0,3.6,-3.6,4.2,4.8,5.4):
            Y=y+d*h
            if all(abs(a-x)>=(c_+w)/2+8 or abs(b-Y)>=(e+h)/2+2 for a,b,c_,e in TE) and 100<Y<900: break
        TE.append((x,Y,w,h)); return Y
    for z in L_S:
        o=z['o']; nx=next((k['t'] for k in L_S if k['t']>z['t'] and 'c' in k['o']),s['B']); fin=min(max(nx-.1,z['t']+z['d']),z['t']+z['d']+2.6)
        if ('n' in o or 'e' in o) and z['t']-.1<=t<fin:
            for c in nombrados(z):
                if 'n' in o and (s['i'],c) not in NTB or 'e' in o and c not in o['e'].split(): continue
                P_,vi=cam.p1(v3(*(POS.get(c) or G[c]['c']))); u=t-tn(z,c)
                if not vi or not(40*Z<P_[0]<1880*Z) or not(90*Z<P_[1]<900*Z): continue
                T=50; nm=NOM[c].upper(); ed=f'{EDAD[c]:,}'.replace(',','.'); w=ancho(nm,T*Z,'lilita')/Z; w2=ancho(ed,T*Z,'lilita')/Z+34; rp=G[c]['r']*cam.px*.0175/Z; x_,y_=P_[0]/Z,P_[1]/Z+max(34,min(rp*1.25,150)); wt=w+w2+10
                if o.get('k')==c: continue
                x_=min(x_,1455-wt/2) if y_<560 else min(x_,1890-wt/2); x_=max(x_,wt/2+30); y_=choca(x_,y_,wt,T)
                if u<0: continue
                zz=back(u/.24)*(1-ss((t-fin+.15)/.15))
                if zz<.03: continue
                if abs(y_-P_[1]/Z)>70 and rp<60: linea(cx,[P_,(x_*Z,y_*Z)],10*Z,(*TIN,1)); linea(cx,[P_,(x_*Z,y_*Z)],4*Z,(1,1,1,1))
                chispas(cx,*P_,u/.5,14,5,((1,1,1),(1,.9,.5),(1,.75,.2)),150); cx.save(); cx.translate(x_*Z,y_*Z); cx.scale(zz,zz); letra(cx,nm,-wt/2+w/2,18,T,BLA,.5,.18); caja(cx,wt/2-w2,-T*.52,w2,T*1.08,12,AMA,1,TIN,4); letra(cx,ed,wt/2-w2/2,17,T*.92,TIN,.5,0); cx.restore()
        if 'p' in o and z['t']<=t<fin+(.3 if nx>=s['B'] else 0):
            it_=o['p'].split(';')
            for i,x in enumerate(it_):
                a,b,nm=x.split(','); P_,vi=cam.p1(v3(float(a),float(b))); u=t-(pw(z,nm.title()) if nm.lower() in z['x'].lower() else z['t']+z['d']*(.15+.3*i/len(it_)))
                if vi and u>0 and nm=='BOUGAINVILLE': [(cx.new_path(),cx.arc(P_[0],P_[1],(20+90*w_)*Z,0,7),cx.set_source_rgba(1,.82,.25,1-w_),cx.set_line_width(9*Z),cx.stroke()) for w_ in((t*.7)%1,(t*.7+.5)%1)]
                if vi and u>0: pin(cx,P_[0],P_[1]-(0 if nm!='SAN MARINO' else 150*Z),nm,u)
        if 's' in o:
            t0=z['t']+z['d']*(.5 if z['d']>1.3 else .1); u=t-t0; f_=min(z['t']+z['d']+1.9,s['B'])
            if 0<u and t<f_: etiqueta(cx,o['s'],930,215,76 if len(o['s'])<16 else 62,ROJ,back(u/.24)*(1-ss((t-f_+.15)/.15)),-.035)
        if 'd' in o: ficha(cx,t,z)
        if 'k' in o: carnet(cx,t,z,s)
        if 'tres' in o:
            u=t-z['t']-z['d']-.05
            if 0<u<2.4: k_=int(u/.8); v=u-k_*.8; zz=back(v/.2)*(1-ss((v-.68)/.12)); cx.new_path(); cx.arc(830*Z,300*Z,112*Z*zz,0,7); cx.set_source_rgb(*ROJ); cx.fill_preserve(); cx.set_source_rgb(*TIN); cx.set_line_width(9*Z); cx.stroke(); letra(cx,str(3-k_),830,350,150,BLA,.5,0,z=zz)
        if 'q' in o and t>=z['t']: u=t-z['t']; letra(cx,'¿DE CUÁNTOS PAÍSES',960,200,92,BLA,.5,.17,z=back(u/.25),ang=-.02); letra(cx,'ERES MAYOR TÚ?',960,325,124,AMA,.5,.17,z=back((u-.35)/.25) if u>.35 else 0,ang=-.02)
        if 'b' in o and t>=z['t']: u=t-z['t']; leyenda(cx,1700,150 if o['b']==2 else 190,u,38 if o['b']==2 else 36); o['b']==2 and [letra(cx,x,250,300+i*110,T,c_,.5,.17,z=back((u-.1-.2*i)/.25) if u>.1+.2*i else 0,ang=-.03) for i,(x,c_,T) in enumerate((('BUSCA',BLA,96),('TU PAÍS',AMA,116)))]
        if 'b' in o and o['b']==1 and t>=z['t']+1.0:
            for x,c_,T,Y,w_ in(('¿EL ABUELO?',BLA,74,250,'abuelo'),('¿EL PEQUEÑO?',CEL,74,370,'pequeño'),('¿Y TÚ?',AMA,150,540,'cuántos')): u=t-pw(z,w_); letra(cx,x,1262,Y,T,c_,.5,.17,z=back(u/.25) if u>0 else 0,ang=-.03)
    if hook: titulo(cx,t,s)
    panel(cx,t,s,y); subt(cx,t); dialogo(cx,t,s); mezcla(F,S); q_=S_.index(s); f1=max(0,1-(t-s['A'])/.13) if q_ and S_[q_-1]['ty']!='M' else 0
    if s['i']==5 or 1: pass
    return cv2.addWeighted(F,1-.8*f1,np.full_like(F,255),.8*f1,0) if f1>0 else F
LUZ=np.ascontiguousarray(cv2.imread('noche.jpg',0))
# ---------- la historia humana en 24 horas
HUM=300000.; SEG={c:min(86399.,86400*(1-EDAD[c]/HUM)) for c in R195}
def reloj(t):
    s=esc(t); L=s['L']; F=fondo(t,1.); F=(F*.62).astype(np.uint8); S,cx=lienzo(); T=[l['t'] for l in L]; u0=t-s['A']; 
    P=[(s['A'],0),(T[1]+.5,0),(T[1]+L[1]['d']*.97,83000),(T[2]+.2,84800),(pw(L[2],'once'),SEG['JP']),(T[3]+.1,SEG['JP']+60),(pw(L[3],'setenta'),SEG['US']),(T[4]+.1,SEG['US']+6),(pw(L[4],'diecinueve')-.5,86381),(T[5]-.05,86394),(pw(L[5],'cuatro'),SEG['SS']),(T[6],SEG['SS']+.8),(T[6]+1.2,86400)]
    x=float(np.interp(t,[a for a,_ in P],[b for _,b in P])); k=ss((t-T[2]+.35)/.6); X,Y,R=960-(480)*k,500,345-45*k; z0=back(u0/.35)
    cx.save(); cx.translate(X*Z,Y*Z); cx.scale(z0,z0); cx.new_path(); cx.arc(0,10*Z,(R+34)*Z,0,7); cx.set_source_rgba(0,0,.06,.4); cx.fill(); cx.arc(0,0,(R+30)*Z,0,7); cx.set_source_rgb(*AMA); cx.fill_preserve(); cx.set_source_rgb(*TIN); cx.set_line_width(9*Z); cx.stroke(); cx.arc(0,0,R*Z,0,7); cx.set_source(rg(0,0,0,R*Z,(0,.13,.22,.42),(1,.06,.11,.24))); cx.fill_preserve(); cx.set_source_rgb(*TIN); cx.set_line_width(6*Z); cx.stroke()
    A=x/86400*2*math.pi; cx.move_to(0,0); cx.arc(0,0,(R-8)*Z,-math.pi/2,-math.pi/2+A); cx.close_path(); cx.set_source(rg(0,0,0,R*Z,(0,1,.80,.34),(1,.97,.52,.20))); cx.fill()
    for h in range(24): a=h/24*2*math.pi; r1=R-(34 if h%6==0 else 18); cx.move_to(math.sin(a)*r1*Z,-math.cos(a)*r1*Z); cx.line_to(math.sin(a)*(R-6)*Z,-math.cos(a)*(R-6)*Z); cx.set_source_rgb(1,1,1); cx.set_line_width((9 if h%6==0 else 4)*Z); cx.stroke(); (h%6==0) and letra(cx,str(h) if h else '24',math.sin(a)*(R-70),-math.cos(a)*(R-70)+18,54,BLA,.5,.18)
    cx.move_to(0,0); cx.line_to(math.sin(A)*(R-46)*Z,-math.cos(A)*(R-46)*Z); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.set_source_rgb(*TIN); cx.set_line_width(22*Z); cx.stroke_preserve(); cx.set_source_rgb(*ROJ); cx.set_line_width(12*Z); cx.stroke(); cx.new_path(); cx.arc(0,0,20*Z,0,7); cx.set_source_rgb(*AMA); cx.fill_preserve(); cx.set_source_rgb(*TIN); cx.set_line_width(6*Z); cx.stroke()
    m=int(x); d=f'{m//3600%24:02d}:{m//60%60:02d}:{m%60:02d}'; caja(cx,-170,84,340,92,16,NAVY,1,AMA,5); letra(cx,d,0,152,66,BLA,.5,0); cx.restore()
    if t<T[1]+.6: # sol y luna dan vueltas
        f_=back((u0-.35)/.4)*(1-ss((t-T[1]-.2)/.35))
        if f_>.03:
            for k_,a0 in enumerate((0,math.pi)):
                a_=a0+u0*1.15-1.2; sx,sy=(960+math.sin(a_)*560)*Z,(500-math.cos(a_)*400)*Z; R_=(74+4*math.sin(t*5))*Z*f_
                if not k_:
                    for i in range(12): b_=i*math.pi/6+t*.8; cx.move_to(sx+math.cos(b_-.16)*R_*1.1,sy+math.sin(b_-.16)*R_*1.1); cx.line_to(sx+math.cos(b_)*R_*1.5,sy+math.sin(b_)*R_*1.5); cx.line_to(sx+math.cos(b_+.16)*R_*1.1,sy+math.sin(b_+.16)*R_*1.1); cx.close_path(); cx.set_source_rgb(1,.72,.16); cx.fill_preserve(); cx.set_source_rgb(*TIN); cx.set_line_width(4*Z); cx.stroke()
                cx.new_path(); cx.arc(sx,sy,R_,0,7); cx.set_source_rgb(*((1,.85,.32) if not k_ else (.93,.93,.84))); cx.fill_preserve(); cx.set_source_rgb(*TIN); cx.set_line_width(7*Z); cx.stroke()
                if k_:
                    for p_,q_,r_ in((-.3,-.35,.2),(.35,.1,.26),(-.2,.42,.14)): cx.new_path(); cx.arc(sx+p_*R_,sy+q_*R_,r_*R_,0,7); cx.set_source_rgb(.80,.79,.68); cx.fill()
    w=ancho('300.000 AÑOS EN UN DÍA',54*Z,'lilita')/Z
    letra(cx,'300.000 AÑOS EN UN DÍA',960 if k<.02 else 960,80,54,CEL,.5,.17,z=back((t-T[0]-L[0]['d']*.6)/.3) if t>T[0]+L[0]['d']*.6 else 0)
    if T[0]+L[0]['d']<=t<T[2]-.2: # la vida pasando
        for n,(h0,nm) in enumerate(((0,'APARECEMOS'),(6.5,'CAZAMOS MAMUTS'),(13,'PINTAMOS CUEVAS'),(19,'SEGUIMOS IGUAL'))):
            u=t-(T[1]+.1 if n==0 else float(np.interp(h0*3600,[b for _,b in P[1:3]],[a for a,_ in P[1:3]]))); a=-.0; xx,yy=((1600,330),(1610,690),(330,690),(322,330))[n]; letra(cx,nm,xx,yy,54 if n else 62,BLA,.5,.17,z=back(u/.28) if u>0 else 0,ang=-.03)
        letra(cx,'PAÍSES: 0',960,960,0,AMA)
    if k>.02:
        v=float(np.interp(t,[T[2],T[3]-.1,T[3]+1.0,T[4]-.1,T[4]+1.0,T[5]-.1,T[5]+.9,T[6]+.2,T[6]+1.6],[800,800,92,92,24,24,6,6,800])) ; x0,x1,yb=900,1850,760; a=k
        caja(cx,x0-40,190,x1-x0+80,650,24,NAVY,.80*a); un=(f'ÚLTIMOS {v/60:.0f} MINUTOS' if v>=120 else 'ÚLTIMO MINUTO Y MEDIO' if v>=60 else f'ÚLTIMOS {v:.0f} SEGUNDOS'); letra(cx,un,(x0+x1)/2,250,50,AMA,.5,0,z=a); linea(cx,[(x0*Z,yb*Z),(x1*Z,yb*Z)],14*Z,(1,1,1,a)); letra(cx,'MEDIANOCHE',x1-90,yb+58,34,CEL,.5,0,z=a)
        vis=sum(SEG[c]<=x+.5 for c in R195); letra(cx,f'{vis} DE 195 PAÍSES',(x0+x1)/2-60,yb+60,42,BLA,.5,0,z=a)
        for n,c in enumerate(ORD):
            q=86400-SEG[c]
            if SEG[c]>x+.6 or q>v*1.02: continue
            X_=x1-(x1-x0)*q/v; ln=n%5; es=c in('JP','US','SS','SM','ES','FR'); r=(46 if es else 24); r=max(r,46 if v<30 and n%7==0 else r); Y_=yb-60-ln*78; u=1.
            linea(cx,[(X_*Z,yb*Z),(X_*Z,Y_*Z)],3*Z,(1,1,1,.30*a)); S2=ban(c,int(r*3.1*Z)); cx.save(); cx.new_path(); cx.arc(X_*Z,Y_*Z,r*Z,0,7); cx.clip(); cx.set_source_surface(S2,X_*Z-S2.get_width()/2,Y_*Z-S2.get_height()/2); cx.paint_with_alpha(a); cx.restore(); cx.new_path(); cx.arc(X_*Z,Y_*Z,r*Z,0,7); cx.set_source_rgba(*TIN,a); cx.set_line_width(5*Z); cx.stroke()
        foc='JP' if t<T[3] else 'US' if t<T[4] else None if t<T[5] else 'SS' if t<T[6] else None
        if foc and x>=SEG[foc]-1: n=ORD.index(foc); X_=x1-(x1-x0)*(86400-SEG[foc])/v; Y_=yb-60-3*78; linea(cx,[(X_*Z,yb*Z),(X_*Z,Y_*Z)],5*Z,(*AMA,1)); bolae(cx,foc,X_+(60 if foc=='JP' else 0),Y_,100,t,'feliz' if foc=='SS' else 'listo',(0,.5),1.); tw=t-pw(L[{'JP':2,'US':3,'SS':5}[foc]],{'JP':'once','US':'setenta','SS':'cuatro'}[foc]); etiqueta(cx,{'JP':'23:47','US':'72 SEGUNDOS','SS':'4 SEGUNDOS'}[foc],min(1660,max(1110,X_)),Y_-165,58,ROJ,back(tw/.25) if tw>0 else 0,-.04)
        if T[4]<=t<T[5]: tw=t-pw(L[4],'diecinueve'); etiqueta(cx,'LA MITAD DEL MUNDO',1375,350,62,ROJ,back(tw/.25) if tw>0 else 0,-.04)
        if t>T[6]+1: etiqueta(cx,'ACABAMOS DE LLEGAR',1375,340,66,ROJ,back((t-T[6]-1)/.25),-.03)
    subt(cx,t); mezcla(F,S); f1=max(0,1-(t-s['A'])/.13); return cv2.addWeighted(F,1-.8*f1,np.full_like(F,255),.8*f1,0) if f1>0 else F
def foto(t): return reloj(t) if esc(t)['ty']=='reloj' else cuadro(t)
if __name__=='__main__':
    if sys.argv[1]=='f':
        o=os.environ.get('SAL','/home/claude/edad/w/f'); os.makedirs(o,exist_ok=True); A=sys.argv[2:]
        if A[0]=='todo': k=int(A[1]); n=int(A[2]); A=[l['t']+l['d']*.85+(.3 if l['o'] else 0) for l in I if esc(l['t'])['ty'] in('M','reloj')]; A=A[k*n:(k+1)*n]
        for a in A: cv2.imwrite(f'{o}/{float(a):06.2f}.jpg',foto(min(float(a),esc(float(a))['B']+9)),[1,88])
        print('ok',len(A))
    elif sys.argv[1]=='ev': json.dump({str(k):sorted([round(q,3),c] for c,q in v.items() if 0<q<1e8 and c in NAC) for k,v in TB.items()},open('/home/claude/edad/w/ev.json','w')); print({k:sum(0<q<1e8 for q in v.values()) for k,v in TB.items()})
    else:
        import subprocess; a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','medium','-crf',os.environ.get('CRF','17'),'-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60',o],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(foto(i/60+1e-4).tobytes()); (i%60==0) and print(i,flush=True)
        p.stdin.close(); p.wait()
