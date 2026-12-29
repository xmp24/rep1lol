# dibujo: bolas con volumen, caras, textos y efectos
import numpy as np,cv2,math,cairocffi as ca,functools,random
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
W,H=1280,720
cl=lambda x,a=0.,b=1.:min(b,max(a,x)); ss=lambda x:(lambda x:x*x*(3-2*x))(cl(x)); eo=lambda x:1-(1-cl(x))**3
def mue(x,f=2.,k=5.): return 0. if x<=0 else 1-math.exp(-k*x)*math.cos(2*math.pi*f*x)
FT={k:TTFont(k+'.ttf') for k in('fredoka','lilita')}
@functools.lru_cache(3000)
def glifo(f,ch):
    t=FT[f]; gs=t.getGlyphSet(); n=t.getBestCmap().get(ord(ch),'.notdef'); p=DecomposingRecordingPen(gs); gs[n].draw(p); return p.value,gs[n].width
def ancho(s,tam,f='lilita'): k=tam/FT[f]['head'].unitsPerEm; return sum(glifo(f,c)[1]*k for c in s)
def traza(cx,s,x,y,tam,f='lilita'):
    k=tam/FT[f]['head'].unitsPerEm
    for c in s:
        v,w=glifo(f,c); cu=(0,0)
        for op,a in v:
            P=[(x+p[0]*k,y-p[1]*k) for p in a if p is not None]
            if op=='moveTo': cx.move_to(*P[0]); cu=P[0]
            elif op=='lineTo': cx.line_to(*P[0]); cu=P[0]
            elif op=='curveTo': cx.curve_to(*P[0],*P[1],*P[2]); cu=P[2]
            elif op=='qCurveTo':
                for i in range(len(P)-1):
                    q=P[i]; e=P[i+1] if i==len(P)-2 else ((P[i][0]+P[i+1][0])/2,(P[i][1]+P[i+1][1])/2); cx.curve_to(cu[0]+2/3*(q[0]-cu[0]),cu[1]+2/3*(q[1]-cu[1]),e[0]+2/3*(q[0]-e[0]),e[1]+2/3*(q[1]-e[1]),*e); cu=e
            elif op=='closePath': cx.close_path()
        x+=w*k
COL=dict(oro=((1,.95,.55),(1,.72,.12)),blanco=((1,1,1),(.82,.90,1)),rojo=((1,.62,.55),(.95,.16,.16)),hielo=((1,1,1),(.45,.80,1)),verde=((.85,1,.65),(.25,.80,.30)))
def rotulo(cx,s,x,y,tam,col='oro',z=1.,ang=0.,al=1.,borde=.20,u=None):
    """texto con volumen; u: segundos desde que entra → letras que botan una a una"""
    if z<=.02 or al<=.01: return
    an=ancho(s,tam); cx.save(); cx.translate(x,y); cx.rotate(ang); cx.scale(z,z); cx.set_line_join(ca.LINE_JOIN_ROUND)
    if al<1: cx.push_group()
    def letras(f):
        X=-an/2
        for i,c in enumerate(s):
            w=ancho(c,tam); k=1. if u is None else mue(u-i*.035,2.4,7)
            if k>.02: cx.save(); cx.translate(X+w/2,-tam*.35); cx.scale(k,k); f(c,-w/2,tam*.35); cx.restore()
            X+=w
    def b(c,a,yy): traza(cx,c,a,yy+tam*.055,tam); cx.set_source_rgb(.06,.04,.14); cx.set_line_width(tam*borde*1.25); cx.stroke_preserve(); cx.fill()
    g=ca.LinearGradient(0,-tam*.35,0,tam*.35); g.add_color_stop_rgba(0,*COL[col][0],1); g.add_color_stop_rgba(1,*COL[col][1],1)
    def r(c,a,yy): traza(cx,c,a,yy,tam); cx.set_source(g); cx.fill()
    letras(b); letras(r)
    if al<1: cx.pop_group_to_source(); cx.paint_with_alpha(al)
    cx.restore()
def rr(cx,x,y,w,h,r): cx.new_sub_path(); cx.arc(x+w-r,y+r,r,-math.pi/2,0); cx.arc(x+w-r,y+h-r,r,0,math.pi/2); cx.arc(x+r,y+h-r,r,math.pi/2,math.pi); cx.arc(x+r,y+r,r,math.pi,1.5*math.pi); cx.close_path()
# ---------------- bola con volumen
@functools.lru_cache(40)
def tex(c):
    a=cv2.imread(f'fl/{c.lower()}.png',cv2.IMREAD_COLOR); h,w=a.shape[:2]; k=512/h; a=cv2.resize(a,(int(w*k),512),interpolation=cv2.INTER_AREA); return cv2.GaussianBlur(a,(0,0),.8).astype(np.float32)/255
@functools.lru_cache(24)
def malla(d):
    r=d/2; g=(np.arange(d,dtype=np.float32)+.5-r)/(r-1.2); x,y=np.meshgrid(g,-g); q=x*x+y*y; z=np.sqrt(np.maximum(0,1-q)); al=np.clip((1-np.sqrt(q))*(r-1.2)+.6,0,1); return x,y,z,al
def esfera(c,d,rot=0.,yaw=0.,luz=(-.45,.62,.64),amb=(1.,1.,1.),sol=(1.,1.,1.),tinte=None,oscuro=1.):
    """BGR premultiplicado + alfa. rot: giro en el plano (rueda); yaw: giro lateral"""
    d=max(8,int(d)); d+=d%2; x,y,z,al=malla(d); T=tex(c); th,tw=T.shape[:2]
    co,si=math.cos(rot),math.sin(rot); ox=x*co-y*si; oy=x*si+y*co
    if yaw: cy,sy=math.cos(yaw),math.sin(yaw); ox=ox*cy-z*sy
    esc=.5*(.92 if c=='us' else 1.); u=(.43 if c=='us' else .5)+ox*esc*th/tw; v=.5-oy*.5*.985
    F=cv2.remap(T,(u*tw).astype(np.float32),(v*th).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if tinte is not None: k,col=tinte; F=F*(1-k)+np.array(col[::-1],np.float32)*k*(.55+.45*F.mean(2,keepdims=True))
    nl=x*luz[0]+y*luz[1]+z*luz[2]; dif=np.clip((nl+.28)/1.28,0,1)**1.15; cielo=.5+.5*y; 
    am=(.30+.26*cielo)[...,None]*np.array(amb[::-1],np.float32); L=am+dif[...,None]*.86*np.array(sol[::-1],np.float32)
    hx,hy,hz=luz[0],luz[1],luz[2]+1; hn=math.sqrt(hx*hx+hy*hy+hz*hz); sp=np.clip((x*hx+y*hy+z*hz)/hn,0,1); fr=(1-z)**3
    O=F*L*oscuro+(sp**70*.55+sp**14*.07)[...,None]+(fr*.30*np.clip(y*.6+.5-x*.3,0,1))[...,None]*np.array(amb[::-1],np.float32)
    bo=np.clip((np.sqrt(x*x+y*y)-.955)/.022,0,1)[...,None]; O=O*(1-bo*.86)+bo*.86*np.array((.12,.06,.07),np.float32)
    return np.clip(O,0,1)*al[...,None],al
@functools.lru_cache(40)
def piel(c):
    if c=='us': return (.98,.82,.80)
    if c=='gb': return (.86,.88,.99)
    if c=='ru': return (.80,.88,1.)
    T=tex(c); h,w=T.shape[:2]; q=T[int(h*.36):int(h*.52),int(w/2-h*.32):int(w/2+h*.32)].reshape(-1,3); m=np.median(q,0) if c not in('us','gb') else np.array((.42,.24,.22)); m=m*.62+.38*np.array((.93,.90,.92)); return tuple(float(v) for v in m[::-1])
def pega(F,O,al,x,y,op=1.,mapa=None):
    """pega imagen premultiplicada centrada en x,y"""
    h,w=al.shape; X,Y=int(round(x-w/2)),int(round(y-h/2)); a,b=max(0,X),max(0,Y); c,d=min(F.shape[1],X+w),min(F.shape[0],Y+h)
    if a>=c or b>=d: return
    s=(slice(b-Y,d-Y),slice(a-X,c-X)); R=F[b:d,a:c]; A=al[s][...,None]*op; R*=1-A; R+=O[s]*op
def afin(O,al,sx,sy,ang=0.,ax=None):
    """escala y giro de una imagen premultiplicada; devuelve imagen centrada"""
    h,w=al.shape; co,si=abs(math.cos(ang)),abs(math.sin(ang)); w2,h2=int(w*abs(sx)*co+h*abs(sy)*si)+4,int(w*abs(sx)*si+h*abs(sy)*co)+4
    if w2<3 or h2<3 or w2*h2>9e6: return None
    c,s=math.cos(ang),math.sin(ang); M=np.array([[c*sx,-s*sy,0],[s*sx,c*sy,0]],np.float32); M[:,2]=np.array([w2/2,h2/2])-M[:,:2]@np.array([w/2,h/2]); I=cv2.INTER_AREA if abs(sx)<.6 else cv2.INTER_LINEAR
    if abs(sx)<.5: k=max(abs(sx),abs(sy),.02)*1.; O=cv2.resize(O,(max(1,int(w*k)),max(1,int(h*k))),interpolation=cv2.INTER_AREA); al=cv2.resize(al,(O.shape[1],O.shape[0]),interpolation=cv2.INTER_AREA); return afin(O,al,sx*w/O.shape[1],sy*h/O.shape[0],ang)
    return cv2.warpAffine(O,M,(w2,h2),flags=cv2.INTER_LINEAR),cv2.warpAffine(al,M,(w2,h2),flags=cv2.INTER_LINEAR)
@functools.lru_cache(160)
def sprite(n,f):
    a=cv2.imread(f'ob/{n}_{f}.png',cv2.IMREAD_UNCHANGED).astype(np.float32)/255; al=a[...,3]; return a[...,:3]*al[...,None],al
# ---------------- caras (unidad = radio de la bola)
# lid superior, lid inferior, tam ojo, pupila, ceja alto, ceja ángulo(+ enfado), boca curva, boca abierta base, extra
EM=dict(proud=(.18,.10,1.,1.,.06,.10,.8,0,''),smug=(.42,.16,1.,1.,.02,.16,.7,0,'lado'),panic=(-.05,-.05,1.22,.55,.26,-.42,-.7,.55,'dientes'),worry=(.05,0,1.05,.85,.14,-.36,-.55,0,''),deadpan=(.46,.06,.98,.95,-.04,0,0,0,''),shock=(-.05,-.05,1.25,.62,.30,-.08,0,.60,'o'),happy=(.0,.26,1.02,1.08,.14,-.05,1.,.12,''),love=(.0,.30,1.08,1.3,.16,-.20,1.,.10,'amor'),angry=(.26,.10,1.,.8,-.10,.55,-.7,.10,'dientes'),sad=(.34,0,1.02,1.1,.08,-.48,-.9,0,''),cry=(.30,.20,1.02,1.15,.12,-.55,-1.,.25,'llanto'),dizzy=(0,0,1.05,1.,.10,-.10,-.3,.18,'espiral'),sick=(.42,.18,1.,.8,.02,-.34,-.8,0,''),tired=(.55,.10,1.,.9,-.02,-.30,-.45,0,''),flat=(.62,.05,1.,.9,-.06,-.05,-.1,0,''),frozen=(.10,.18,1.08,.6,.12,-.40,-.3,.30,'castañea'),think=(.22,.08,1.,.95,.10,.05,-.2,0,'ceja'),innocent=(-.02,.04,1.14,1.25,.20,-.22,.5,0,''),sweat=(.02,.10,1.10,.66,.14,-.34,.2,.20,'dientes'),sour=(.70,.40,.95,.8,-.06,.42,-1.,0,''),splat=(.98,.0,1.,1.,.05,.1,-.3,0,''),neutral=(.08,.04,1.,1.,.06,0,.25,0,''),calm=(.30,.10,1.,1.,.02,-.04,.35,0,''))
INK=(.07,.045,.07)
def cara(cx,x,y,r,em,mir=(0,0),boca=0.,bl=0.,t=0.,sq=(1.,1.),ang=0.,em2=None,k2=0.,piel=(.75,.62,.60)):
    """mir: -1..1; boca 0..1; em2/k2 mezcla hacia otra emoción"""
    a=EM[em]; 
    if em2 and k2<1: b=EM[em2]; a=tuple(b[i]+(a[i]-b[i])*k2 for i in range(8))+(a[8] if k2>.5 else b[8],)
    lid,li,te,pu,ch,ca_,mc,mo,ex=a; lid=max(lid,bl); cx.save(); cx.translate(x,y); cx.rotate(ang); cx.scale(r*sq[0],r*sq[1]); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.set_line_join(ca.LINE_JOIN_ROUND)
    dx,dy=mir[0]*.17,mir[1]*.10; cx.scale(1.17,1.17); cx.translate(dx,dy); per=1-.10*abs(mir[0]); ey=-.16; sep=.275*per
    for s in(-1,1):
        ex_=s*sep; fo=1-.13*s*(-mir[0]) if s*mir[0]>0 else 1.; w,h=.205*te*(1-.16*max(0,s*mir[0])),.265*te; cx.save(); cx.translate(ex_,ey)
        def o(): cx.save(); cx.scale(w,h); cx.arc(0,0,1,0,7); cx.restore()
        o(); cx.set_source_rgb(1,1,1); cx.fill_preserve(); cx.save(); cx.clip()
        g=ca.LinearGradient(0,-h,0,h); g.add_color_stop_rgba(0,.55,.60,.75,.55); g.add_color_stop_rgba(.35,1,1,1,0); cx.set_source(g); cx.paint()
        px,py=mir[0]*w*.42,mir[1]*h*.45; q=.112*pu*te
        if ex=='espiral':
            cx.set_source_rgb(*INK); cx.set_line_width(.03); cx.new_path()
            for i in range(34): A=i*.42+t*7*s; R=.006*i; (cx.move_to if i==0 else cx.line_to)(R*math.cos(A),R*math.sin(A)*1.15)
            cx.stroke()
        elif ex=='amor' and boca<.02 and False: pass
        else:
            cx.arc(px,py,q,0,7); cx.set_source_rgb(*INK); cx.fill(); cx.arc(px-q*.34,py-q*.38,q*.36,0,7); cx.set_source_rgb(1,1,1); cx.fill(); cx.arc(px+q*.34,py+q*.36,q*.17,0,7); cx.set_source_rgba(1,1,1,.85); cx.fill()
        if ex=='llanto': cx.rectangle(-1,h*.35,2,1); cx.set_source_rgba(.45,.78,1,.75); cx.fill()
        for q_,up in((lid,1),(li,0)):
            if q_>.02:
                L=-h+2*h*cl(q_) if up else h-2*h*cl(q_); cx.rectangle(-1,-1 if up else L,2,(L+1) if up else 1); cx.set_source_rgb(*[v*(.80 if up else .92) for v in piel]); cx.fill(); cx.move_to(-w*1.1,L); cx.curve_to(-w*.4,L+(.03 if up else -.05),w*.4,L+(.03 if up else -.05),w*1.1,L); cx.set_source_rgb(*INK); cx.set_line_width(.045); cx.stroke()
        cx.restore(); o(); cx.set_source_rgb(*INK); cx.set_line_width(.050); cx.stroke(); cx.restore()
        # ceja
        cy=ey-.265*te-.115-ch*.42-(.10 if ex=='ceja' and s>0 else 0)-.035*math.sin(t*2.1+s)*(boca>.05); aa=-ca_*.62*s; cx.save(); cx.translate(ex_,cy); cx.rotate(aa); cx.move_to(-.17,.015); cx.curve_to(-.07,-.035,.07,-.035,.17,.015); cx.set_source_rgb(*INK); cx.set_line_width(.085); cx.stroke(); cx.restore()
        if ex=='llanto':
            for k in range(3): u=(t*1.6+k/3+(s>0)*.17)%1; cx.save(); cx.translate(ex_+s*.10*u,ey+.25+.55*u*u); cx.scale(.045,.065); cx.arc(0,0,1,0,7); cx.restore(); cx.set_source_rgba(.45,.80,1,.9*(1-u)); cx.fill()
    # boca
    my=.31; bo=cl(max(boca,mo*(1 if ex!='castañea' else .5+.5*(math.sin(t*46)>0)))); lx=.09 if ex=='lado' else 0
    if bo<.06:
        w=.19+.05*abs(mc); cx.move_to(-w+lx,my-mc*.06); cx.curve_to(-w*.45+lx,my+mc*.10,w*.45+lx,my+mc*.10,w+lx,my-mc*.075-(.03 if ex=='lado' else 0)); cx.set_source_rgb(*INK); cx.set_line_width(.055); cx.stroke()
    else:
        w=(.13+.11*(1-bo*.5)) if ex!='o' else .11+.03*bo; hh=.05+.20*bo
        if ex in('dientes','castañea'): w+=.05
        t_=-mc*.05
        def b_(): cx.move_to(-w+lx,my+t_); cx.curve_to(-w+lx,my-hh*(.75-.5*max(0,mc)),w+lx,my-hh*(.75-.5*max(0,mc)),w+lx,my+t_); cx.curve_to(w+lx,my+hh*(1.3-.6*max(0,-mc)),-w+lx,my+hh*(1.3-.6*max(0,-mc)),-w+lx,my+t_); cx.close_path()
        b_(); cx.save(); cx.clip(); cx.set_source_rgb(.36,.05,.10); cx.paint(); cx.save(); cx.translate(lx,my+hh*.95); cx.scale(w*.72,hh*.55); cx.arc(0,0,1,0,7); cx.restore(); cx.set_source_rgb(1,.45,.48); cx.fill()
        if ex in('dientes','castañea') or bo>.3: cx.rectangle(-w+lx,my-hh,2*w,hh*(.55 if ex!='o' else .3)); cx.set_source_rgb(1,1,1); cx.fill()
        if ex=='castañea': cx.rectangle(-w+lx,my-hh*.1,2*w,hh*1.4); cx.set_source_rgb(1,1,1); cx.fill(); cx.set_source_rgb(*INK); cx.set_line_width(.02); [cx.move_to(-w+lx+i*w*.33,my-hh) or cx.line_to(-w+lx+i*w*.33,my+hh*1.3) for i in range(1,6)]; cx.move_to(-w+lx,my+.02); cx.line_to(w+lx,my+.02); cx.stroke()
        cx.restore(); b_(); cx.set_source_rgb(*INK); cx.set_line_width(.045); cx.stroke()
    if ex in('amor',) or em in('happy','love'):
        for s in(-1,1): cx.save(); cx.translate(s*.47,.13); cx.scale(.10,.06); cx.arc(0,0,1,0,7); cx.restore(); cx.set_source_rgba(1,.35,.42,.38); cx.fill()
    cx.restore()
# ---------------- efectos en cairo
def gota(cx,x,y,r,al=1.): cx.move_to(x,y-r*1.7); cx.curve_to(x+r*.4,y-r*.7,x+r,y-r*.2,x+r,y+r*.2); cx.arc(x,y+r*.2,r,0,math.pi); cx.curve_to(x-r,y-r*.2,x-r*.4,y-r*.7,x,y-r*1.7); cx.close_path(); cx.set_source_rgba(.55,.85,1,.92*al); cx.fill_preserve(); cx.set_source_rgba(.08,.20,.42,.8*al); cx.set_line_width(max(1,r*.18)); cx.stroke()
def llama(cx,x,y,L,an,t,ang):
    cx.save(); cx.translate(x,y); cx.rotate(ang)
    for k,(col,e) in enumerate((((1,.28,.05),1.),((1,.60,.08),.72),((1,.92,.45),.42))):
        cx.move_to(0,-an*.18*e); n=9
        P=[(L*e*i/n,-an*e*(.18+.5*(i/n))*(1+.25*math.sin(t*31+i*1.9+k))) for i in range(1,n)]+[(L*e*(1.05+.08*math.sin(t*40+k)),0)]; P+=[(a,-b*(1+.2*math.sin(t*27+a))) for a,b in P[-2::-1]]
        for p in P: cx.line_to(*p)
        cx.line_to(0,an*.18*e); cx.close_path(); cx.set_source_rgba(*col,.93); cx.fill()
    cx.restore()
def lluvia(cx,t,n=170,al=.5,vi=.18):
    q=random.Random(3); cx.set_source_rgba(.80,.90,1,al); cx.set_line_width(1.6)
    for i in range(n): x0,v,l=q.uniform(-100,W+200),q.uniform(1.4,2.2),q.uniform(16,38); y=((q.random()+t*v)%1.15)*H*1.1-40; x=x0-y*vi; cx.move_to(x,y); cx.line_to(x+l*vi,y-l)
    cx.stroke()
def nieve(cx,t,n=130,vi=.0,al=.9):
    q=random.Random(5); 
    for i in range(n): x0,v,r,f=q.uniform(0,W),q.uniform(.10,.30)*(1+abs(vi)*1.3),q.uniform(1.2,4.6),q.uniform(0,6); y=((q.random()+t*v)%1.1)*H*1.05-20; x=(x0+22*math.sin(t*1.4+f)-vi*900*t*(.6+r/5))%(W+40)-20; cx.arc(x,y,r,0,7); cx.close_path(); cx.new_sub_path()
    cx.set_source_rgba(1,1,1,al); cx.fill()
def confeti(cx,t,u,n=110):
    q=random.Random(9); C=((1,.35,.45),(1,.82,.25),(.35,.85,.50),(.35,.68,1),(1,.55,.95))
    for i in range(n):
        x,v,f,s=q.uniform(0,W),q.uniform(110,260),q.uniform(0,6),q.uniform(6,12); y=-30-q.uniform(0,420)+v*u*1.5
        if y>H+20 or y<-20: 
            continue
        a=f+t*q.uniform(2,6); cx.save(); cx.translate(x+30*math.sin(t*2+f),y); cx.rotate(a); cx.scale(1,.35+.65*abs(math.sin(a*1.7))); cx.rectangle(-s/2,-s*.3,s,s*.6); cx.set_source_rgb(*C[i%5]); cx.fill(); cx.restore()
def vineta(F,k=.34):
    global _V
    try: V=_V
    except NameError: y,x=np.mgrid[0:H,0:W].astype(np.float32); V=_V=(1-k*np.clip(((x/W-.5)**2*2.2+(y/H-.5)**2*2.4)-.12,0,1)*1.6)[...,None]
    F*=V
