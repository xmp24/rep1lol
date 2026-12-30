# «¿Y si México duplicara su tamaño cada noche?» — mapas en estilo globo plano de banderas (como «¿Cuántas veces puede tu país rodear la Tierra?»)
import sys,os
from arte import *
import bisect
TL=json.load(open('tl_mx.json')); I=TL['I']; S_=TL['S']; FIN=TL['FIN']; IT=[l['t'] for l in I]
AREA=dict(MX=1964375); TIERRA=148.94e6; RO=dict(MX=12.5); CEN=dict(MX=(-102,24)); PEQ=(); CONT={}; CON={}
_d=open('doble.py').read()
def saca(a,b,t=_d): i=t.index(a); exec(t[i:t.index(b,i)],globals())
saca("LAND=cv2.imread('tierra.png',0)","CON=dict("); saca('@functools.lru_cache(4)\ndef campo','BM=np.zeros'); saca('def mira(','# ---------- espacio'); saca('def back(','def mil(')
_v=open('v.py').read(); saca('def chispas(','def polvo(',_v)
# contornos TrueType sin punto de apoyo (C, O, D, 0...) que salían cortados
_gl=glifo
@functools.lru_cache(2000)
def glifo(f,ch):
    v,w=_gl(f,ch); o=[]
    for op,a in v:
        if op=='qCurveTo' and a and a[-1] is None: p=[q for q in a if q is not None]; m=((p[-1][0]+p[0][0])/2,(p[-1][1]+p[0][1])/2); o+=[('moveTo',(m,)),('qCurveTo',tuple(p)+(m,))]
        else: o.append((op,a))
    return o,w
import arte; arte.glifo=glifo
FL=os.environ.get('FL','/home/claude/mx/fl')
class Tx(C.Structure): _fields_=[('p',up*8),('w',C.c_int*8),('h',C.c_int*8),('n',C.c_int),('x0',cf),('y1',cf),('k',cf)]
Lf=C.CDLL(FL+'/f.so')
def capa(n,x0,y1,k):
    t=Tx(); a=np.load(f'{FL}/{n}.npy'); t.x0,t.y1,t.k=x0,y1,k; q=0
    while q<8 and min(a.shape[:2])>40: a=np.ascontiguousarray(a); K.append(a); t.p[q]=u8(a); t.w[q],t.h[q]=a.shape[1],a.shape[0]; a=cv2.resize(a,(a.shape[1]//2,a.shape[0]//2),interpolation=cv2.INTER_AREA); q+=1
    t.n=q; return t
TG=capa('G',-180,90,12288/360); TR=capa('R',-128,54,110)
NAVY=(.047,.118,.208); AMA=(1,.82,.25); CEL=(.50,.78,1); ROJ=(.90,.24,.28); BLA=(1,1,1); TIN=(.055,.09,.17)
def it(id): return next(l for l in I if l['id']==id)
def pal(id,k): l=it(id); return l['t']+l['w'][k]
seg={s['s']:(s['a']/60,s['b']/60) for s in S_}
# ---------- tamaño de México
HK=pal('h2',1); NO=[]
for i,q in enumerate((HK+.05,HK+.85,HK+1.65)): NO.append((q,2**i,2**(i+1),i+1,.55))
q=it('h3')['t']; NO+=[(q+.15,8,16,4,.6),(q+1.0,16,32,5,.7)]
RE=it('h4')['t']-.30; CR=pal('n4',7)+.1
def mult(t):
    m=1.
    for a,x,y,n,d in NO:
        if t>=a: u=mue(t-a,1.1/d*.8,5./d*.8) if t-a<1.6 else 1; m=math.exp(math.log(x)*(1-u)+math.log(y)*u)
    if t>RE: m=math.exp(math.log(32)*(1-s5((t-RE)/.42)))
    if t>=CR: v=t-CR; u=s5(v/1.2); m=2**u*(1+(.04*math.exp(-(v-1.05)*4)*math.sin((v-1.05)*16) if v>1.05 else 0))
    return max(1.,m)
def noche_n(t):
    n=0
    if t<RE:
        for a,x,y,k,d in NO:
            if t>=a: n=k
    elif t>=it('n1')['t']-.1: n=1
    return n
# ---------- cámara (t, lon, lat, alt, pitch, rumbo, dur, deriva, desplazamiento x)
CK=[]
def pc(t,lo,la,al,pi=0,he=0,du=1.,dr=(0,0,-.02,0,0),ox=0): CK.append((t,lo,la,al,pi,he,du,dr,ox))
A,B=seg['M1']; pc(-1,-96,20,1.62,0,0,.01,(-2.2,.4,-.045,0,0),-330); pc(HK-.30,-99,25,1.30,0,0,.9,(0,0,.10,0,0),-130); pc(HK+1.35,-97,24,1.75,0,0,1.1,(-1,.2,.05,0,0),-130); pc(it('h3')['t']+.05,-90,16,2.55,0,0,1.2,(7,-.6,.02,0,0),-130); pc(RE-.05,-90.6,15.6,.36,14,5,.62,(0,0,-.06,0,-2),0); pc(it('n1')['t']-.25,-101,24.5,.82,8,-3,1.1,(0,0,-.06,0,1.2),0); pc(B-.36,-99.5,20.5,.06,0,3,.38,(0,0,0,0,0),0)
A,B=seg['M2']; pc(A-.02,-99.5,21,.20,0,-4,.01,(0,0,0,0,0),0); pc(A+.02,-101,24,.78,10,3,.9,(0,0,-.04,0,-1.4),0); pc(CR-.3,-99.5,25,1.02,4,-2,1.3,(0,0,-.03,0,1.2),0); pc(it('n5')['t']-.25,-88.6,15.4,.36,14,-6,1.05,(.25,-.05,-.045,0,2.2),0); pc(B-.34,-86.8,14.6,.05,0,-3,.36,(0,0,0,0,0),0)
A,B=seg['M3']; pc(A-.02,-90,17,.55,8,-4,.01,(0,0,0,0,0),0); pc(A+.05,-98.0,31.2,.42,14,4,1.3,(.1,.05,-.07,0,-2.),0); pc(B-.34,-96.8,32.7,.05,0,2,.36,(0,0,0,0,0),0)
A,B=seg['M4']; pc(A-.02,-97,33,.34,0,3,.01,(0,0,0,0,0),0); pc(A+.02,-98.8,32.6,.58,6,-3,.9,(0,0,-.05,0,1.6),0); pc(it('t4')['t']-.12,-100.5,29.8,.62,4,2,.8,(0,0,-.05,0,-1),0); pc(it('c1')['t']-.2,-97,26,1.75,0,0,1.4,(1.6,-.2,-.012,0,0),-130); pc(it('c2')['t']-.3,-99,56,.98,8,4,1.1,(0,0,-.05,0,-1.2),0); pc(it('c3')['t']-.2,-98,37,1.62,0,0,1.1,(.8,.5,-.03,0,0),-130); pc(it('c4')['t']-.25,-99,57,.78,8,-4,.6,(0,0,-.10,0,1.2),0)
CK.sort(key=lambda k:k[0]); CT=[k[0] for k in CK]
def cam_t(t):
    def base(i): k=CK[i]; d=max(0,t-k[0]); w=k[7]; return np.array([k[1]+w[0]*d,k[2]+w[1]*d,math.log(k[3])+w[2]*d,k[4],k[5]+w[4]*d,k[8]],float)
    def val(i,n=0):
        a=base(i); k=CK[i]
        if i==0 or t>=k[0]+k[6] or n>3: return a
        b=val(i-1,n+1); return b+(a-b)*s5((t-k[0])/k[6])
    r=val(max(0,bisect.bisect_right(CT,t)-1)); r[2]=cl(r[2],math.log(.045),math.log(2.9)); return r
def habla(t):
    i=bisect.bisect_right(IT,t)-1
    if i<0: return None,0
    l=I[i]; u=t-l['t']; return (l,u) if u<l['d'] else (None,0)
def boca_(l,u): e=l['env']; return cl(e[min(len(e)-1,int(u*60))]*.95-.05),.30+.65*(.5+.5*math.sin(u*9.3))
ROS=dict(h4='miedo',t3='sorpresa',t4='listo',c2='duda',c4='alucina')
REG=[c for c in G if len(c)==2 and c!='AQ']
NOM=dict(US='EE. UU.',CA='Canadá',GT='Guatemala',BZ='Belice',SV='El Salvador',HN='Honduras',NI='Nicaragua',CU='Cuba',MX='México',CO='Colombia',CR='Costa Rica',PA='Panamá',JM='Jamaica',HT='Haití',DO='R. Dominicana',BS='Bahamas',EC='Ecuador',VE='Venezuela',PE='Perú',GY='Guyana',SR='Surinam',TT='Trinidad y T.',CL='Chile',BO='Bolivia',PY='Paraguay',AR='Argentina',UY='Uruguay',BR='Brasil',ES='España',PT='Portugal',FR='Francia',GB='Reino Unido',IE='Irlanda',IS='Islandia',MA='Marruecos',SN='Senegal',DE='Alemania',FI='Finlandia',CH='Suiza',DK='Dinamarca',NO='Noruega',SE='Suecia',BE='Bélgica',NL='Países Bajos',LU='Luxemburgo',AD='Andorra',LI='Liechtenstein',MR='Mauritania',GM='Gambia',GW='Guinea-Bisáu',GN='Guinea',SL='Sierra Leona',LR='Liberia',CI='C. de Marfil',CV='Cabo Verde',FJ='Fiyi',KI='Kiribati',TV='Tuvalu',TO='Tonga',WS='Samoa',MH='I. Marshall',NR='Nauru',AG='Antigua y B.',KN='S. Cristóbal',DM='Dominica',LC='Santa Lucía',VC='San Vicente',BB='Barbados',GD='Granada',GL='Groenlandia',PR='Puerto Rico',MC='Mónaco',VA='Vaticano',SM='San Marino',EH='Sáhara Occ.',FM='Micronesia',PW='Palaos',NZ='N. Zelanda',VU='Vanuatu',SB='I. Salomón',CZ='Chequia',AT='Austria',PL='Polonia',EE='Estonia',LV='Letonia',LT='Lituania',DZ='Argelia',ML='Malí',BF='Burkina Faso')
def dist(lo,la): d=campo('MX')[0]; return float(d[int((90-la)/180*DH),int((lo+180)/360*DW)%DW])
DG={c:dist(*G[c]['c']) for c in REG}
# distancia a la que cada país queda tragado entero
def _tr():
    f='/dev/shm/tragados.json'
    if os.path.exists(f): return json.load(open(f))
    d=campo('MX')[0]; o={}
    for i,c in enumerate(KID):
        m=I2==i+1
        if c in REG and c!='MX' and m.sum()>1: o[c]=float(np.percentile(d[m],98.5))
        elif c in REG and c!='MX': o[c]=DG[c]
    json.dump(o,open(f,'w')); return o
TRG=_tr()
_dd=campo('MX')[0]; _j,_i=np.where(_dd<=0); _X=XG[_j,_i]; _q=int(np.argmax(_X@v3(-96.8,32.8).astype(np.float32))); CER=(-180+(_i[_q]+.5)*360/DW,90-(_j[_q]+.5)*180/DH)
def ronca(t): p=(t%2.5)/2.5; return ss(p/.45)*(1-ss((p-.5)/.45))
# ---------- letras y cajas
def letra(cx,s,x,y,tam,col=BLA,an=.5,b=.16,f='lilita',tin=TIN,z=1.,ang=0,som=1):
    if z<=.02: return
    T=tam*Z; w=ancho(s,T,f); cx.save(); cx.translate(x*Z,y*Z); cx.rotate(ang); cx.scale(z,z); cx.set_line_join(ca.LINE_JOIN_ROUND); X=-w*an
    if b:
        if som: traza(cx,s,X,T*.07,T,f); cx.set_source_rgba(*tin,.55); cx.set_line_width(T*b*1.9); cx.stroke()
        traza(cx,s,X,0,T,f); cx.set_source_rgb(*tin); cx.set_line_width(T*b*1.7); cx.stroke()
    traza(cx,s,X,0,T,f); cx.set_source_rgb(*col); cx.fill(); cx.restore(); return w/Z
def caja(cx,x,y,w,h,r=14,c=NAVY,a=.95,b=None,g=4):
    rr(cx,x*Z,(y+7)*Z,w*Z,h*Z,r*Z); cx.set_source_rgba(0,.02,.08,.30*a); cx.fill(); rr(cx,x*Z,y*Z,w*Z,h*Z,r*Z); cx.set_source_rgba(*c,a); cx.fill_preserve()
    if b: cx.set_source_rgba(*b,a); cx.set_line_width(g*Z); cx.stroke()
    else: cx.new_path()
def etiqueta(cx,s,x,y,tam,c=ROJ,z=1.,ang=-.07,col=BLA):
    if z<=.02: return
    w=ancho(s,tam*Z,'lilita')/Z+tam*.7; h=tam*1.35; cx.save(); cx.translate(x*Z,y*Z); cx.rotate(ang); cx.scale(z,z); caja(cx,-w/2,-h/2,w,h,tam*.2,c,1,TIN,5); letra(cx,s,0,tam*.35,tam,col,.5,0); cx.restore()
@functools.lru_cache(400)
def ban(c,w):
    i=flag(c,240); h=int(w*.66); f=i.shape[1]/i.shape[0]; 
    if f>1.5: k=int(i.shape[0]*1.5); o=(i.shape[1]-k)//2; i=i[:,o:o+k]
    i=cv2.resize(i,(w,h),interpolation=cv2.INTER_AREA); a=np.dstack([i,np.full(i.shape[:2],255,np.uint8)]).copy(); return ca.ImageSurface(ca.FORMAT_ARGB32,w,h,bytearray(a.tobytes()),w*4) if True else None
def bandera(cx,c,x,y,w): S=ban(c,int(w*Z)); cx.set_source_surface(S,x*Z,y*Z); cx.paint(); cx.rectangle(x*Z,y*Z,int(w*Z),int(int(w*Z)*.66)); cx.set_source_rgb(*TIN); cx.set_line_width(2*Z); cx.stroke()
AMAR={'duplica','dobla','doce','Guatemala,','Belice,','Salvador','Honduras.','Dallas.','México','Canadá...','noches.','cuatro!','crece.','dos','millones'}
def subt(cx,t):
    for n,l in enumerate(I):
        fin=min(l['t']+l['d']+.25,I[n+1]['t']-.03 if n+1<len(I) else 1e9)
        if l['c']!='N' or not l['t']-.05<=t<fin: continue
        w=l['x'].split(); T=42; sp=11; L_=[ancho(x,T*Z)/Z for x in w]; tot=sum(L_)+sp*(len(w)-1); fil=[[]]
        lim=tot+60 if tot<=1080 else tot/2+20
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
                q=t-l['t']-l['w'][i]; on=q>=-.04; z=1+.10*math.exp(-q*11)*(q>0); c=AMA if w[i] in AMAR else BLA; cx.save(); X=(x+L_[i]/2)*Z; Y=(y+52+k*54)*Z; cx.translate(X,Y); cx.scale(z,z); traza(cx,w[i],-L_[i]/2*Z,0,T*Z); cx.set_source_rgba(*c,1 if on else .42); cx.fill(); cx.restore(); x+=L_[i]+sp
        cx.pop_group_to_source(); cx.paint_with_alpha(al)
def bola(cx,c,x,y,R,t,ex,b):
    S=ban(c,int(R*3.1*Z)); cx.save(); cx.arc(x*Z+4*Z,y*Z+8*Z,R*Z,0,7); cx.set_source_rgba(0,.02,.08,.4); cx.fill(); cx.arc(x*Z,y*Z,R*Z,0,7); cx.clip(); cx.set_source_surface(S,x*Z-S.get_width()/2,y*Z-S.get_height()/2); cx.paint(); cx.arc((x-R*.25)*Z,(y-R*.3)*Z,R*1.5*Z,0,7); cx.set_source(rg((x-R*.3)*Z,(y-R*.4)*Z,0,R*1.7*Z,(0,1,1,1,.16),(.55,1,1,1,0),(1,0,0,.1,.35))); cx.paint(); cx.restore(); cx.new_path(); cx.arc(x*Z,y*Z,R*Z,0,7); cx.set_source_rgb(*TIN); cx.set_line_width(7*Z); cx.stroke()
    g=G[c]; X=v3(*(POS.get(c) or g['c'])); e=np.array([-X[1],X[0],0]); e/=np.linalg.norm(e); n=np.cross(X,e)
    class Q_: P=X*50
    Q_.pr=staticmethod(lambda Y:(np.stack([x*Z+(np.asarray(Y)@e)*1000,y*Z-(np.asarray(Y)@n)*1000],-1),None)); cara(cx,Q_,c,ex,(.5,-.1),b[0],b[1],parp(c,t),dict(rpx=R*.72*Z),1.,1+.03*math.sin(t*2.3)+.08*b[0],1.,.06)
def dialogo(cx,t):
    """tarjeta de quien habla: bola y bocadillo, abajo a la izquierda"""
    for l in I:
        if l['c']=='N' or l['s'] in('cuarto','cocina','rancho') or not l['t']-.12<=t<l['t']+l['d']+.28: continue
        u=t-l['t']+.12; z=back(u/.24)*(1-ss((t-l['t']-l['d']-.13)/.14)); b=boca_(l,t-l['t']) if l['t']<=t<l['t']+l['d'] else (0,.5); R=104*z
        if z<.05: continue
        T=50; w=ancho(l['x'],T*Z)/Z+70; cx.save(); cx.translate(290*Z,905*Z); cx.scale(z,z); cx.translate(-290*Z,-905*Z); cx.move_to(300*Z,880*Z); cx.line_to(250*Z,915*Z); cx.line_to(300*Z,925*Z); cx.close_path(); cx.set_source_rgb(1,1,1); cx.fill(); caja(cx,290,856,w,92,20,(1,1,1),1,TIN,6); cx.move_to(302*Z,884*Z); cx.line_to(256*Z,914*Z); cx.line_to(302*Z,922*Z); cx.close_path(); cx.set_source_rgb(1,1,1); cx.fill(); traza(cx,l['x'],325*Z,919*Z,T*Z); cx.set_source_rgb(*TIN); cx.fill(); cx.restore()
        bola(cx,l['c'],150,900-10*abs(math.sin(t*9))*b[0],R,t,EX[ROS.get(l['id'],'feliz')],b)
ETI={0:'EL TAMAÑO DE HOY'}
def hud(cx,t,m,n,Dk,a):
    if a<=.02: return
    if n: m=min(m,2**n) if t<RE else min(m,2)
    AR=min(TIERRA,AREA['MX']*m); cx.save(); cx.translate(0,-(1-a)*330*Z)
    s1=f'NOCHE {n}' if n else 'HOY'; s2=('00:00' if (t>=CR or t<RE) else '23:59') if n and t<seg['M3'][0] else 'A LA MAÑANA SIGUIENTE' if n else 'TODO NORMAL'
    if t<RE and n: s2='MÉXICO DUERME'
    w1=ancho(s1,40*Z,'lilita')/Z+34; w2=ancho(s2,40*Z,'lilita')/Z+36; caja(cx,28,24,w1+w2,60,12,NAVY,.96); rr(cx,28*Z,24*Z,w1*Z,60*Z,12*Z); cx.set_source_rgb(*AMA); cx.fill(); letra(cx,s1,28+w1/2,69,40,TIN,.5,0); letra(cx,s2,28+w1+w2/2,69,40,BLA,.5,0)
    x,y,w,h=1470,24,424,238; caja(cx,x,y,w,h,18,NAVY,.96,AMA if t>=CR-0 and t<CR+1.6 else None); letra(cx,'TAMAÑO DE MÉXICO',x+w/2,y+38,27,CEL,.5,0); v=AR/1e6; s=(f'{v:.2f}' if v<10 else f'{v:.1f}').replace('.',','); a1=ancho(s,84*Z,'lilita')/Z; a2=ancho('MILL. km²',34*Z,'lilita')/Z; x0=x+w/2-(a1+a2+14)/2; letra(cx,s,x0,y+116,84,BLA,0,0); letra(cx,'MILL. km²',x0+a1+14,y+116,34,AMA,0,0)
    p=AR/TIERRA; rr(cx,(x+26)*Z,(y+134)*Z,(w-52)*Z,18*Z,9*Z); cx.set_source_rgba(1,1,1,.16); cx.fill(); rr(cx,(x+26)*Z,(y+134)*Z,max(18,(w-52)*p)*Z,18*Z,9*Z); cx.set_source(lg(x*Z,0,(x+w)*Z,0,(0,.35,.85,.45),(.5,1,.80,.25),(1,1,.32,.26))); cx.fill()
    tr=[c for c,d in TRG.items() if d<=Dk+1 and c in NOM]; pct=(f'{p*100:.1f}' if p<.0995 else f'{p*100:.0f}').replace('.',',')+' %'
    for k,(q,z,c) in enumerate((('DE LA TIERRA FIRME',pct,AMA),('PAÍSES TRAGADOS',str(len(tr)) if Dk>5 else '0',(1,.45,.45) if tr and Dk>5 else BLA))): letra(cx,q,x+26,y+186+k*34,24,BLA,0,0); letra(cx,z,x+w-26,y+186+k*34,28,c,1,0)
    if Dk>5:
        tr.sort(key=lambda c:-TRG[c]); 
        if seg['M2'][0]<=t<seg['M2'][1]: tr=[c for c,k in(('HN',7),('SV',5),('BZ',3),('GT',2)) if t>=pal('n5',k)]
        for k,c in enumerate(tr[:4]):
            Y=y+h+14+k*50; caja(cx,x,Y,w,42,10,NAVY,.93); bandera(cx,c,x+14,Y+8,40); traza(cx,NOM.get(c,c),(x+68)*Z,(Y+30)*Z,26*Z); cx.set_source_rgb(1,1,1); cx.fill(); cx.arc((x+w-26)*Z,(Y+21)*Z,13*Z,0,7); cx.set_source_rgb(*ROJ); cx.fill(); [linea(cx,[((x+w-26+a_*5)*Z,(Y+16)*Z),((x+w-26-a_*5)*Z,(Y+26)*Z)],4*Z,(1,1,1,1)) for a_ in(-1,1)]
        if len(tr)>4: letra(cx,f'… y {len(tr)-4} más',x+w/2,y+h+14+4*50+30,32,AMA,.5,.14)
    cx.restore()
def dormida(cx,x,y,R,rn):
    ink=TIN; cx.save(); cx.translate(x,y); cx.scale(R,R); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.set_line_join(ca.LINE_JOIN_ROUND)
    for s in(-1,1):
        q=s*.355; cx.save(); cx.translate(q,-.06); cx.scale(.30,.37); cx.arc(0,0,1,0,7); cx.restore(); cx.set_source(lg(0,-.43,0,.31,(0,.72,.55,.46),(.6,.93,.76,.64),(1,.84,.66,.54))); cx.fill_preserve(); cx.set_source_rgb(*ink); cx.set_line_width(.07); cx.stroke(); cx.move_to(q-.24,.06); cx.curve_to(q-.13,.21,q+.13,.21,q+.24,.06)
        for a,b,e,f in((-.13,.145,-.165,.225),(0,.175,0,.265),(.13,.145,.165,.225)): cx.move_to(q+a,b); cx.line_to(q+e,f)
        cx.set_line_width(.06); cx.stroke(); y_=-.56-.05*rn; cx.move_to(q-.22,y_+.05); cx.curve_to(q-.1,y_-.05,q+.1,y_-.05,q+.22,y_+.05); cx.set_line_width(.10); cx.stroke(); cx.save(); cx.translate(s*.70,.26); cx.scale(.15,.09); cx.arc(0,0,1,0,7); cx.restore(); cx.set_source_rgba(1,.45,.52,.75); cx.fill()
    w,h=.12+.08*rn,.06+.21*rn; cx.save(); cx.translate(.0,.50); cx.scale(w,h); cx.arc(0,0,1,0,7); cx.restore(); cx.set_source_rgb(.45,.07,.12); cx.fill_preserve(); cx.set_source_rgb(*ink); cx.set_line_width(.07); cx.stroke(); cx.restore()
_r=np.random.RandomState(5); EST=np.stack([_r.random(170)*W,_r.random(170)*H,_r.random(170)**2*2.2+.8,_r.random(170)*6.28],1)
def fondo(t,no):
    y=np.linspace(0,1,H,dtype=np.float32)[:,None]; a=np.array([178,96,28],np.float32)*(1-.38*no); b=np.array([98,52,18],np.float32)*(1-.42*no); F=np.repeat((a*(1-y)+b*y)[:,None],W,1).astype(np.uint8)
    for x,yy,r,f in EST: v=.45+.55*abs(math.sin(t*1.1+f)); cv2.circle(F,(int(((x-t*5*Z)%W)*16),int(yy*16)),int(r*Z*16),tuple(int(F[int(yy)%H,0][k]*(1-v)+(255,240,225)[k]*v) for k in range(3)),-1,cv2.LINE_AA,4)
    return F
FMX=flag('MX',2400)
def titulo(cx,t):
    fin=HK-.12
    if t>fin+.25: return
    f=1-ss((t-fin)/.25)
    for k,(s,c,T,q) in enumerate((('¿Y SI MÉXICO',BLA,112,.05),('DUPLICARA',AMA,150,.35),('SU TAMAÑO',BLA,118,.65),('CADA NOCHE?',CEL,128,1.0))):
        z=back((t-q)/.26)*f if t>q else 0; letra(cx,s,1405,(300,440,565,700)[k],T,c,.5,.17,z=z*(1+.012*math.sin(t*3+k)),ang=-.035)
def cuadro(t):
    q=cam_t(t); m=mult(t); n=noche_n(t); sc=next(k for k,(a,b) in seg.items() if a<=t<b or k=='M4'); sh=0
    for a in [z[0] for z in NO]+[CR+.55]:
        x=t-a-.12; sh+=9*(1-x/.4)**2 if 0<x<.4 else 0
    cam=Cam(q[0],q[1],math.exp(q[2]),q[3],q[4],q[5]+sh*math.sin(t*83),sh*math.cos(t*71)); al=cam.al; no=1. if sc in('M1','M2') else 0.
    Dk=radio('MX',m) if m>1.004 else 0.; gx=Dk/111.2; fc=np.array([-102.4+min(14,gx*.05),23.6+min(8,gx*.10),16.2+gx*1.02,9.3+gx*.93],np.float32); gs=np.zeros(2,np.float32); ga=np.zeros(2,np.float32); ng=0
    if sc=='M4':
        for z,(mm,t0) in enumerate(((4,pal('c3',1)-.1),(8,pal('c3',3)+.25))):
            u=eo((t-t0)/.7)
            if u>.01: gs[z]=radio('MX',math.exp(math.log(2 if mm==4 else 4)*(1-u)+math.log(mm)*u)); ga[z]=(.62,.42)[z]*cl(u*3); ng=z+1
        if t<it('t4')['t']+.35: gs[0]=9.; ga[0]=1.; ng=1
    bg=fondo(t,no); F=np.empty((H,W,3),np.uint8); D_=campo('MX')[0]
    Lf.globo(C.byref(TG),C.byref(TR),f8(cam.arr),cf(FOCO),cf(cam.ox),cf(cam.oy),f4(D_),DW,DH,cf(Dk),f4(gs),f4(ga),ng,u8(FMX),FMX.shape[1],FMX.shape[0],f4(fc),cf(no*.85),cf(t),SS,W,H,u8(bg),u8(F))
    l,uu=habla(t); caras=[]; r=ronca(t); S,cx=lienzo()
    for c in sorted(REG,key=lambda c:-G[c]['r']):
        if c=='MX' or DG[c]<=Dk+60: continue
        X=v3(*(POS.get(c) or G[c]['c']))
        if float(X@cam.P)/cam.d<(1/cam.d)+.05: continue
        caras.append((c,{}))
    caras.append(('MX',dict(pcara=(-102.2,24.2) if m<1.02 else (-102+min(3,gx*.1),24.2+min(7,gx*.28)),rpx=cl(rad(6.0)*cam.px*(1+.42*math.log2(m)),38*Z,185*Z))))
    ZZ=None
    for c,s in caras:
        y=l and l['c']==c; b=boca_(l,uu) if y else (0,.5); p,_=cam.p1(v3(*(s.get('pcara') or POS.get(c) or G[c]['c']))); px=G[c]['r']*cam.px*.0175
        if not y and c!='MX' and px<27*Z: continue
        if not y and (p[1]>H-(200 if c!='MX' else 390 if sc=='M4' and t<it('t4')['t']-.3 else 130)*Z or p[1]<60*Z or (p[0]>1420*Z and p[1]<330*Z and sc!='M1') or (p[0]<560*Z and p[1]<120*Z)): continue
        desp=c=='MX' and sc=='M4' and it('t4')['t']-.25<t<it('t4')['t']+1.1
        ex=ROS.get(l['id'],'feliz') if y else ('listo' if desp else 'sueno' if c=='MX' or (no and n==0) or (sc=='M1' and t>RE) or(sc=='M2' and t<CR+.2) else 'miedo'); s['tcara']=1.35 if y and c!='MX' else 1.
        if ex=='sueno':
            R_=cara(cx,cam,c,EX[ex],(0,0),0,.5,0,s,0.,1.)
            if R_ is not None:
                dormida(cx,R_[0][0],R_[0][1],R_[1]*1.02,r if c=='MX' else .25+.25*math.sin(t*2+ord(c[0])))
                if c=='MX': ZZ=(*R_[0],R_[1])
            continue
        cara(cx,cam,c,EX[ex],mira(c,t),b[0],b[1],parp(c,t),s,1.,1+.03*math.sin(t*2.2+ord(c[0]))+.10*b[0],1.,0.,(b[0]*.6,b[0]*.6))
    if ZZ:
        for k in range(3): u=((t/2.5+k/3)%1); R=max(55*Z,ZZ[2]); a=ss(u/.15)*(1-ss((u-.75)/.25)); letra(cx,'Z',(ZZ[0]+R*(.8+.9*u))/Z+math.sin(u*9+k)*12,(ZZ[1]-R*(.45+1.3*u))/Z,46+64*u,CEL,.5,.2,z=a,ang=.25*math.sin(u*7))
    for a in [z[0] for z in NO if t<RE]+[CR+.5]:
        z=t-a-.05
        if 0<z<1. and (m<12 or t>RE): onda3(cx,cam,v3(-100,25),z/.85,min(75,math.degrees(radio('MX',max(1.05,m))/6371)*1.5+14),(1,.86,.35))
    if sc=='M2':
        for c,k in(('GT',2),('BZ',3),('SV',5),('HN',7)):
            u=t-pal('n5',k)
            if u<0 or t>seg['M2'][1]-.3: continue
            p,_=cam.p1(v3(*G[c]['c'])); dx,dy=dict(GT=(-185,-10),BZ=(165,-85),SV=(-150,125),HN=(170,20))[c]; X_,Y_=p[0]/Z+dx,p[1]/Z+dy; linea(cx,[p,(X_*Z,Y_*Z)],10*Z,(*TIN,1)); linea(cx,[p,(X_*Z,Y_*Z)],4*Z,(1,1,1,1)); chispas(cx,*p,u/.5,14,5,((1,1,1),(1,.9,.5),(1,.75,.2)),150); s=NOM[c].upper(); z=back(u/.24); w=letra(cx,s,X_,Y_+18,58,BLA,.5,.18,z=z)
            if u>.30 and w: k_=eo((u-.30)/.16); linea(cx,[((X_-w/2-10)*Z,(Y_+6)*Z),((X_-w/2-10+(w+20)*k_)*Z,(Y_-6)*Z)],11*Z,(*ROJ,1))
    if sc=='M3':
        u=t-pal('n7',len(it('n7')['w'])-1)+.12
        if u>0:
            p,_=cam.p1(v3(-96.8,32.8)); j=(1-eo(u/.22))*260*Z; Y=p[1]-j; cx.move_to(p[0],Y); cx.curve_to(p[0]-16*Z,Y-46*Z,p[0]-46*Z,Y-62*Z,p[0]-46*Z,Y-104*Z); cx.arc(p[0],Y-104*Z,46*Z,math.pi,0); cx.curve_to(p[0]+46*Z,Y-62*Z,p[0]+16*Z,Y-46*Z,p[0],Y); cx.close_path(); cx.set_source_rgb(*ROJ); cx.fill_preserve(); cx.set_source_rgb(*TIN); cx.set_line_width(8*Z); cx.stroke(); cx.arc(p[0],Y-104*Z,18*Z,0,7); cx.set_source_rgb(1,1,1); cx.fill(); chispas(cx,p[0],p[1],(u-.2)/.5,24,5,((1,1,1),(1,.9,.5),(1,.75,.2)),260); letra(cx,'DALLAS',p[0]/Z,(p[1]-j)/Z-180,96,AMA,.5,.17,z=back(u/.26))
    if sc=='M4' and t<it('c1')['t']-.1:
        # línea de los 500 km que ya no existen
        a_,b_=v3(-96.8,32.8),v3(*CER); T0=pal('t3',1); Tf=it('t4')['t']; u=eo((t-T0)/.5); k=ei((t-Tf)/.22) if t>Tf else 0
        P=slerp(b_,a_,np.linspace(0,1,40)); s_,_=cam.pr(P*1.002); i0,i1=int(39*k),max(2,int(39*u))
        if u>.02 and i1-i0>1: linea(cx,s_[i0:i1+1],20*Z,(*TIN,1)); linea(cx,s_[i0:i1+1],10*Z,(*AMA,1))
        pa,_=cam.p1(a_); pb,_=cam.p1(b_)
        for p_,s in((pa,'DALLAS'),):
            cx.arc(*p_,15*Z,0,7); cx.set_source_rgb(*ROJ); cx.fill_preserve(); cx.set_source_rgb(*TIN); cx.set_line_width(6*Z); cx.stroke(); letra(cx,s,p_[0]/Z,p_[1]/Z-30,58,BLA,.5,.18)
        mi=(pa+pb)/2/Z
        if u>.02 and t<Tf: etiqueta(cx,'500 km',mi[0]+165,mi[1]+20,62,AMA,back((t-pal('t3',5))/.24) if t>pal('t3',5) else 0,-.05,TIN)
        elif t>Tf: etiqueta(cx,'0 km',mi[0]+165,mi[1]+20,84,ROJ,back((t-Tf-.12)/.24) if t>Tf+.12 else 0)
    if sc=='M4':
        for mm,t0,la in((4,pal('c3',1)-.1,36.5),(8,pal('c3',3)+.25,50)):
            u=t-t0
            if u>0 and t<it('c4')['t']-.1: p,_=cam.p1(v3(-137,la)); etiqueta(cx,f'NOCHE {int(math.log2(mm))}',p[0]/Z,p[1]/Z,58,ROJ if mm==8 else (.95,.55,.13),back(u/.24))
    titulo(cx,t); hud(cx,t,m,n,Dk,ss((t-HK+.1)/.3) if sc=='M1' else 1); subt(cx,t); dialogo(cx,t)
    for a,x,y,k,d in NO:
        nx=next((z[0] for z in NO if z[0]>a),RE)
        if a<=t<nx: letra(cx,f'NOCHE {k}',1490,730,150,AMA if k<5 else (1,.45,.35),.5,.17,z=back((t-a)/.2),ang=-.05)
    if CR<=t and sc=='M2' and t<it('n5')['t']-.1: letra(cx,'×2',1560,600,300,AMA,.5,.15,z=back((t-CR-.1)/.26)*(1-ss((t-it('n5')['t']+.3)/.18)) if t>CR+.1 else 0,ang=-.08)
    mezcla(F,S); z=max(0,1-(t-seg[sc][0])/.14) if sc!='M1' else 0
    return cv2.addWeighted(F,1-.85*z,np.full_like(F,255),.85*z,0) if z>0 else F
if __name__=='__main__':
    if sys.argv[1]=='f':
        import time; o=os.environ.get('SAL','/home/claude/mx/p/v1'); os.makedirs(o,exist_ok=True)
        for a in sys.argv[2:]: z=time.time(); cv2.imwrite(f'{o}/{float(a):06.2f}.jpg',cuadro(float(a)),[1,90]); print(a,round(time.time()-z,2),flush=True)
    else:
        import subprocess; a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','medium','-crf',os.environ.get('CRF','16'),'-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60',o],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(cuadro(i/60).tobytes()); (i%60==0) and print(i,flush=True)
        p.stdin.close(); p.wait()
