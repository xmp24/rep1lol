# diseños: tipografía con volumen, caras, flechas 3D, rutas, avión, barco, chinchetas, carteles
from g import *
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
FT={k:TTFont(f'assets/{k}.ttf') for k in('fredoka','lilita','lucky','rubik')}
def lg(x0,y0,x1,y1,*st):
    g=ca.LinearGradient(x0,y0,x1,y1); [g.add_color_stop_rgba(*(s if len(s)==5 else (*s,1))) for s in st]; return g
def rg(x,y,r0,r1,*st,fx=None,fy=None):
    g=ca.RadialGradient(fx if fx is not None else x,fy if fy is not None else y,r0,x,y,r1); [g.add_color_stop_rgba(*(s if len(s)==5 else (*s,1))) for s in st]; return g
@functools.lru_cache(2000)
def glifo(f,ch):
    t=FT[f]; gs=t.getGlyphSet(); n=t.getBestCmap().get(ord(ch),'.notdef'); p=DecomposingRecordingPen(gs); gs[n].draw(p); return p.value,gs[n].width
def ancho(s,tam,f='fredoka',tr=0): k=tam/FT[f]['head'].unitsPerEm; return sum(glifo(f,c)[1]*k+tr for c in s)-tr
def traza(cx,s,x,y,tam,f='fredoka',tr=0):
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
        x+=w*k+tr
PAL=dict(oro=((1,.97,.72),(1,.82,.28),(.93,.60,.10),(.34,.17,.02)),blanco=((1,1,1),(.95,.97,1),(.74,.80,.90),(.10,.13,.26)),rojo=((1,.80,.76),(1,.36,.34),(.80,.10,.16),(.28,.02,.06)),hielo=((1,1,1),(.72,.93,1),(.36,.70,.98),(.03,.16,.40)),verde=((.92,1,.82),(.45,.93,.42),(.12,.66,.30),(.02,.22,.10)),gris=((.80,.82,.88),(.70,.73,.80),(.58,.62,.70),(.08,.10,.20)))
@functools.lru_cache(700)
def rot(s,tam,col='oro',f='fredoka',tr=0):
    """texto con canto 3D, degradado, filo de luz y sombra blanda -> RGBA premultiplicada"""
    t=tam*Z; m=int(t*.42)+4; w=int(ancho(s,t,f,tr*Z)+2*m); h=int(t*1.25+2*m); S=ca.ImageSurface(ca.FORMAT_ARGB32,w,h); cx=ca.Context(S); cx.set_line_join(ca.LINE_JOIN_ROUND); x,y=m,m+t*.92; a,b,c,d=PAL[col]; e=t*.085
    cx.translate(e*.2,e*2.0)
    for q,k in((.34,.10),(.26,.13),(.18,.16)): traza(cx,s,x,y,t,f,tr*Z); cx.set_source_rgba(0,.01,.05,k); cx.set_line_width(t*q); cx.stroke()
    cx.identity_matrix(); n=max(3,int(e))
    for i in range(n,-1,-1): traza(cx,s,x,y+e*i/n*1.15,t,f,tr*Z); cx.set_source_rgb(*[v*(.55+.45*(1-i/n)) for v in d]); cx.set_line_width(t*.17); cx.stroke()
    traza(cx,s,x,y,t,f,tr*Z); cx.set_source_rgb(*[min(1,v*1.5+.03) for v in d]); cx.set_line_width(t*.15); cx.stroke()
    traza(cx,s,x,y,t,f,tr*Z); cx.set_source(lg(0,y-t*.78,0,y+t*.08,(0,*a),(.34,*b),(.52,*[v*.96 for v in b]),(1,*c))); cx.fill()
    cx.save(); traza(cx,s,x,y,t,f,tr*Z); cx.clip(); traza(cx,s,x,y+t*.030,t,f,tr*Z); cx.set_source_rgba(1,1,1,.75); cx.set_line_width(t*.022); cx.stroke(); cx.rectangle(0,y-t*.80,w,t*.36); cx.set_source(lg(0,y-t*.8,0,y-t*.42,(0,1,1,1,.38),(1,1,1,1,.05))); cx.fill(); cx.restore()
    S.flush(); return np.frombuffer(S.get_data(),np.uint8).reshape(h,S.get_stride()//4,4).copy()
def pon(F,a,x,y,z=1.,al=1.,ang=0):
    """sprite premultiplicado centrado en x,y (px reales)"""
    if z<=.02 or al<=.01: return
    h,w=a.shape[:2]
    if ang or z!=1:
        c,s=math.cos(ang)*z,math.sin(ang)*z; w2,h2=int(abs(c)*w+abs(s)*h)+3,int(abs(s)*w+abs(c)*h)+3; X,Y=x-w2/2,y-h2/2; fx,fy=X-math.floor(X),Y-math.floor(Y); A=np.float32([[c,-s,w2/2+fx-c*w/2+s*h/2],[s,c,h2/2+fy-s*w/2-c*h/2]]); a=cv2.warpAffine(a,A,(w2+1,h2+1),flags=cv2.INTER_LINEAR if z>.6 else cv2.INTER_AREA); x0,y0=math.floor(X),math.floor(Y); h,w=a.shape[:2]
    else: x0,y0=int(round(x-w/2)),int(round(y-h/2))
    X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h)
    if X1<=X0 or Y1<=Y0: return
    a=a[Y0-y0:Y1-y0,X0-x0:X1-x0]; a=cv2.convertScaleAbs(a,alpha=al) if al<1 else a; D=F[Y0:Y1,X0:X1]; D[:]=cv2.add(cv2.multiply(D,cv2.merge([255-a[:,:,3]]*3),scale=1/255),a[:,:,:3].copy())
def entra(u,d=None,k=9):
    """escala con rebote al entrar y encogido al salir. d duración total"""
    z=mue(u,2.1,k*.75) if u<1.4 else 1.
    if d is not None and u>d-.18: z*=max(0,(d-u)/.18)
    return z
def numero(F,u,val,x,y,tam=92,col='oro',pre='',suf='',dec=0,dur=.9,d=None,sub=None,cs='blanco'):
    if u<0 or (d and u>d): return
    v=val*eo(u/dur); s=pre+(f'{v:,.{dec}f}')+suf; z=entra(u,d)*(1+.05*math.sin(cl((u-dur)/.25)*math.pi)); a=rot(s,tam,col); pon(F,a,x*Z,y*Z,z)
    if sub: pon(F,rot(sub,tam*.52,cs),x*Z,(y+tam*.80)*Z,entra(u-.1,d-.1 if d else None))
def texto(F,u,s,x,y,tam=80,col='oro',d=None,ang=0,f='fredoka'):
    if u<0 or (d and u>d): return
    pon(F,rot(s,tam,col,f),x*Z,y*Z,entra(u,d),1,ang)
# ---------------- caras
EX=dict(meh=(.42,0,.0,0,.0),feliz=(.0,.18,.10,.9,0),enfado=(.30,-.12,-.55,-.6,0),sorpresa=(-.02,.42,.16,0,.35),triste=(.40,.10,.48,-.75,0),sueno=(.95,.02,.14,-.1,0),listo=(.48,.12,-.10,.75,0),miedo=(-.02,.34,.50,-.5,.16),alucina=(-.04,.5,.12,.6,.5),duda=(.24,.2,.30,-.25,0),dientes=(.10,.05,.25,0,-1))
TAM=dict(JP=2.0,IT=1.25,NZ=1.9,CH=1.05,ID=1.5,GB=1.4,NO=1.6,VN=1.6,CL=1.8,PH=1.5); POS=dict(CA=(-107,61.5),EG=(28.1,26.2))
def cara(cx,cam,c,ex_,mir,boca,anc,bl,st={},alfa=1.,apl=1.,tam=1.,dy=0.,ce=None):
    """ce: cejas extra (izq,der) ; st: h Rm esc del país"""
    g=G[st.get('cb',c)]; tam=tam*TAM.get(c,1.)*st.get('esc',1.)*st.get('tcara',1); lo,la=st.get('pcara') or POS.get(c,g['c']); h=st.get('h',0); X=v3(lo,la); Rm=st.get('Rm')
    if st.get('esc',1.)!=1: q=v3(*g['c']); X=q+(X-q)*st['esc']; X/=np.linalg.norm(X)
    if Rm is not None: X=Rm@X
    R=1+h+(E.ex*float(altX(X[None])[0]) if E.ex>0 and h<=.03 and Rm is None else 0)+.0006; nv=cam.P-X*R; nv=float(nv@X/np.linalg.norm(nv))
    if nv<.12: return
    e_=np.array([-X[1],X[0],0]); e_/=np.linalg.norm(e_); n_=np.cross(X,e_)
    if Rm is not None: n0=marco(*g['c'])[:,1]; n_=Rm@n0; e_=np.cross(n_,X)
    P,_=cam.pr(np.stack([X*R,(X+.01*e_)*R,(X+.01*n_)*R])); e,n=(P[1]-P[0])/.01,(P[2]-P[0])/.01; le,ln=np.linalg.norm(e),np.linalg.norm(n); mn=max(le,ln)*.74; e=e/le*max(le,mn); n=n/ln*max(ln,mn); r=(rad(st['rcara'])*st.get('esc',1.) if 'rcara' in st else rad(g['r'])*tam*1.10); rp=r*(np.linalg.norm(e)+np.linalg.norm(n))/2; tope=235*Z*st.get('tcara',1)
    if rp>tope: r*=tope/rp; rp=tope
    if rp<8*Z or not(-300<P[0][0]<W+300 and -300<P[0][1]<H+300): return
    A=alfa*cl((nv-.12)/.15); cx.save(); cx.transform(ca.Matrix(e[0]*r,e[1]*r,-n[0]*r,-n[1]*r,P[0][0],P[0][1])); cx.translate(0,dy); cx.scale(1/apl**.5,apl); cx.push_group(); lid,bh,ba,so,mo=ex_; lw=max(.052,1.7*Z/rp); ink=(.135,.075,.055); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.set_line_join(ca.LINE_JOIN_ROUND); lid=max(lid,bl); oy=-.27; rx,ry=.285,.355+max(0,-lid)*1.1; ce=ce or (0,0)
    def halo(k=1.):
        for w,a in((.30,.03),(.21,.05),(.13,.10)): cx.set_source_rgba(.10,.05,.04,a*k); cx.set_line_width(lw+w); cx.stroke_preserve()
    def ojo(s): cx.save(); cx.translate(s*.355,oy); cx.scale(rx,ry); cx.arc(0,0,1,0,7); cx.restore()
    for s in(-1,1):
        x=s*.355; ojo(s); halo(); cx.new_path(); ojo(s); cx.save(); cx.clip(); yl=oy-ry+2*ry*cl(lid,0,1)
        cx.rectangle(x-1,oy-1,2,2); cx.set_source(rg(x-.05,oy+.02,0,ry*1.15,(0,1,.99,.95),(.62,.98,.96,.90),(1,.80,.74,.68))); cx.fill()
        px,py=x+mir[0]*.135,oy+mir[1]*.17+(.05 if lid>.2 else 0); py=max(py,yl+.045) if lid>.05 else py; q=.142 if lid>-.03 else .112
        cx.arc(px,py,q,0,7); cx.set_source(rg(px,py+q*.35,0,q*1.1,(0,.46,.26,.15),(.5,.22,.115,.07),(1,.07,.035,.03))); cx.fill(); cx.arc(px,py,q*.52,0,7); cx.set_source_rgb(.03,.015,.02); cx.fill(); cx.arc(px-q*.32,py-q*.40,q*.32,0,7); cx.set_source_rgb(1,1,1); cx.fill(); cx.arc(px+q*.36,py+q*.36,q*.14,0,7); cx.set_source_rgba(1,1,1,.7); cx.fill()
        cx.rectangle(x-1,oy-ry-.1,2,yl-(oy-ry)+.1+.13); cx.set_source(lg(0,yl,0,yl+.13,(0,.10,.04,.04,.42),(1,.1,.04,.04,0))); cx.fill()
        if lid>.02: cx.rectangle(x-1,oy-ry-.1,2,yl-(oy-ry)+.1); cv=tono(c)[::-1]/255*.62; cx.set_source(lg(0,oy-ry,0,yl,(0,*cv*.75),(1,*cv))); cx.fill(); cx.move_to(x-rx*1.1,yl); cx.curve_to(x-.1,yl+.035,x+.1,yl+.035,x+rx*1.1,yl); cx.set_source_rgb(*ink); cx.set_line_width(lw*1.2); cx.stroke()
        cx.restore(); ojo(s); cx.set_source_rgb(*ink); cx.set_line_width(lw*1.25); cx.stroke()
        by=oy-ry-.135-bh*.40-ce[0 if s<0 else 1]*.22; y1,y2=by-ba*.27*s,by+ba*.27*s; cx.move_to(x-.23,y1); cx.curve_to(x-.09,(2*y1+y2)/3-.075,x+.09,(y1+2*y2)/3-.075,x+.23,y2); halo(.9); cx.set_source_rgb(*ink); cx.set_line_width(lw*2.35); cx.stroke_preserve(); cx.set_source_rgba(.42,.25,.18,.75); cx.set_line_width(lw*.75); cx.stroke()
    my=.40; bo=cl(max(boca,mo*.55)); 
    if mo<0 and boca<.07:
        cx.move_to(-.17,my); cx.line_to(.17,my); halo(); cx.set_source_rgb(*ink); cx.set_line_width(.20); cx.stroke_preserve(); cx.set_source_rgb(.97,.95,.90); cx.set_line_width(.115); cx.stroke_preserve(); cx.set_source_rgb(*ink); cx.set_line_width(.018); cx.stroke()
    elif bo<.07:
        w=.20+.08*abs(so); cx.move_to(-w,my-so*.085); cx.curve_to(-w*.45,my+so*.125,w*.45,my+so*.125,w,my-so*.085); halo(); cx.set_line_width(lw*1.5); cx.set_source_rgb(*ink); cx.stroke()
    else:
        w=.125+.15*anc+.05*bo; hh=.05+.28*bo; t=-so*.05*cl(1-bo*.5)
        def b_(): cx.move_to(-w,my+t); cx.curve_to(-w,my-hh*.75,w,my-hh*.75,w,my+t); cx.curve_to(w,my+hh*1.25,-w,my+hh*1.25,-w,my+t); cx.close_path()
        b_(); halo(); cx.new_path(); b_(); cx.save(); cx.clip(); cx.set_source(rg(0,my+hh*.1,0,w*1.5,(0,.20,.02,.05),(1,.42,.06,.10))); cx.paint(); cx.save(); cx.translate(0,my+hh*1.02); cx.scale(w*.80,hh*.60); cx.arc(0,0,1,0,7); cx.restore(); cx.set_source(lg(0,my+hh*.4,0,my+hh*1.2,(0,1,.52,.52),(1,.86,.26,.34))); cx.fill()
        if bo>.22 and anc>.25: cx.rectangle(-w*.86,my-hh*.95,w*1.72,hh*.56); cx.set_source(lg(0,my-hh*.8,0,my-hh*.38,(0,.82,.80,.80),(1,1,1,.98))); cx.fill()
        cx.restore(); b_(); cx.set_line_width(lw*1.35); cx.set_source_rgb(*ink); cx.stroke()
    cx.pop_group_to_source(); cx.paint_with_alpha(A); cx.restore(); return P[0],rp
# ---------------- flechas
def camino(A,B,n=80): A,B=np.asarray(A,float),np.asarray(B,float); return slerp(A/np.linalg.norm(A),B/np.linalg.norm(B),np.linspace(0,1,n))
def cinta(P,hs,an):
    """P n×3 unit, hs altura, an semiancho (rad) -> izquierda, derecha en 3D"""
    Y=P*(1+hs)[:,None]; T=np.gradient(Y,axis=0); S=np.cross(T,P); S/=np.linalg.norm(S,axis=1,keepdims=True)+1e-12; return Y-S*an[:,None],Y+S*an[:,None]
def ruta_poli(cx,A,B): cx.move_to(*A[0]); [cx.line_to(*p) for p in A[1:]]; [cx.line_to(*p) for p in B[::-1]]; cx.close_path()
def flecha(cx,cam,A,B,u,t,bandas=((.95,.28,.22),),alto=.10,an=.030,sal=0,oscura=None,sombra_=True,chev=True,brillo=1.):
    """flecha 3D con volumen: u progreso 0..1, sal 0..1 cola que se recoge. bandas: colores a lo ancho"""
    if u<=.02: return None
    C=camino(A,B,120); u=min(u,1); an=an*ss((u*(1-sal))/.35); 
    if an*cam.px<2: return None
    s0,s1=sal*u,u; L_=math.acos(cl(float(C[0]@C[-1]),-1,1)); lc=min(an*2.7/L_,.6*(s1-s0)); sc=max(s0+.004,s1-lc); N=60; s=np.linspace(s0,sc,N); f=lambda s:np.stack([np.interp(s,np.linspace(0,1,120),C[:,k]) for k in range(3)],1); H_=lambda s:alto*4*s*(1-s)*.92+.012+.0*s; P=f(s); P/=np.linalg.norm(P,axis=1,keepdims=True)
    w=an*(.42+.58*((s-s0)/max(1e-6,s1-s0))); hs=H_(s); Lf,Rt=cinta(P,hs,w); pf=f(np.array([sc,s1])); pf/=np.linalg.norm(pf,axis=1,keepdims=True); hh=H_(np.array([sc,s1])); Y0,Y1=pf[0]*(1+hh[0]),pf[1]*(1+hh[1]); T=Y1-Y0; S=np.cross(T,pf[0]); S/=np.linalg.norm(S)+1e-12; at=Y0-T*.10; bl,br=at-S*an*2.15,at+S*an*2.15
    pl,v=cam.pr(Lf); pr_,v2=cam.pr(Rt)
    if v.mean()<.5: return None
    (pa,pb,pc),_=cam.pr(np.stack([bl,Y1,br])); (m0,),_=cam.pr(Y0[None]); th=np.array([0,1.])*max(3.2*Z,an*cam.px*.26)
    cont=np.concatenate([pl,[pa],[pb],[pc],pr_[::-1]])
    if sombra_: gd=P*1.0008; Lg,Rg=cinta(P,np.full(N,.001),w); gl,_=cam.pr(Lg); gr,_=cam.pr(Rg); tr=np.stack([bl,Y1,br]); tr=tr/np.linalg.norm(tr,axis=1,keepdims=True)*1.001; tg,_=cam.pr(tr); d=np.array([10,14.])*Z; sombra(np.concatenate([gl,tg,gr[::-1]])+d,.62)
    M_=np.array(bandas[len(bandas)//2]); dk=np.array(oscura) if oscura is not None else np.array(bandas).mean(0)*.38+[.01,.01,.05]
    def cam_(o=0): cx.move_to(*(cont[0]+th*o)); [cx.line_to(*(p+th*o)) for p in cont[1:]]; cx.close_path()
    cx.save(); cx.set_line_join(ca.LINE_JOIN_ROUND); g=np.array(bandas).mean(0)*.6+.4
    for q,a in((26,.05),(17,.08),(10,.12)): cam_(.5); cx.set_source_rgba(*g,a*brillo); cx.set_line_width(q*Z); cx.stroke()
    for i in range(10,-1,-1): cam_(i/10); cx.set_source_rgb(*(dk*(.55+.55*(1-i/10)))); cx.fill_preserve(); cx.set_line_width(4.6*Z); cx.set_source_rgb(.05,.05,.13); cx.stroke() if i in(10,) else cx.new_path()
    cam_(0); cx.set_source_rgb(.05,.05,.13); cx.set_line_width(4.6*Z); cx.stroke()
    n=len(bandas); q0,q1=pl[0]*.5+pr_[0]*.5,m0
    for i,c in enumerate(bandas):
        a,b=i/n,(i+1)/n; ruta_poli(cx,pl+(pr_-pl)*a,pl+(pr_-pl)*b); cx.set_source_rgb(*c); cx.fill_preserve(); cx.set_line_width(.8); cx.stroke()
    cx.save(); ruta_poli(cx,pl,pr_); cx.clip(); cx.set_source(lg(*q0,*q1,(0,.02,.02,.10,.62),(.45,.02,.02,.1,.12),(1,1,1,1,.10))); cx.paint()
    if chev:
        px=np.linalg.norm(np.diff((pl+pr_)/2,axis=0),axis=1).sum(); k=max(2,int(px/max(74*Z,2.1*np.linalg.norm(pr_[N//2]-pl[N//2]))))
        for j in range(k+1):
            z=((j+(t*1.5)%1)/k); 
            if z>1: continue
            i=z*(N-1); a0=int(min(N-2,i)); fr=i-a0; I=lambda A_:A_[a0]*(1-fr)+A_[a0+1]*fr; l,r=I(pl),I(pr_); c=(l+r)/2; tg=(pl[a0+1]+pr_[a0+1]-pl[a0]-pr_[a0])/2; tg=tg/(np.linalg.norm(tg)+1e-9); an_=np.linalg.norm(r-l)/2; l,r=c+(l-c)*.60,c+(r-c)*.60; cx.move_to(*(l-tg*an_*.30)); cx.line_to(*(c+tg*an_*.34)); cx.line_to(*(r-tg*an_*.30)); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.set_line_width(an_*.34); cx.set_source_rgba(1,1,1,.88*ss(z*3)*ss((1-z)*6+.2)); cx.stroke()
    ruta_poli(cx,pl+(pr_-pl)*.05,pl+(pr_-pl)*.17); cx.set_source_rgba(1,1,1,.42); cx.fill(); ruta_poli(cx,pl+(pr_-pl)*.84,pr_); cx.set_source_rgba(0,0,.05,.24); cx.fill(); cx.restore()
    c=np.array(bandas[n//2]) if n!=3 else np.array(bandas[-1] if sum(bandas[-1])<2.6 else bandas[0]); cl_,cr=np.clip(c*1.0+.22,0,1),c*.74
    for A_,B_,C_,k in((pa,pb,m0,cl_),(pc,pb,m0,cr)): cx.move_to(*A_); cx.line_to(*B_); cx.line_to(*(C_*1.0)); cx.close_path(); cx.set_source_rgb(*np.clip(k,0,1)); cx.fill_preserve(); cx.set_line_width(.8); cx.stroke()
    cc=(pa+pb+pc)/3
    cx.move_to(*(pa+(cc-pa)*.16)); cx.line_to(*(pb+(cc-pb)*.16)); cx.set_source_rgba(1,1,1,.65); cx.set_line_width(3*Z); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.stroke()
    z=(t*.55)%1.6 # reflejo que recorre
    if z<1: i=int(z*(N-9)); ruta_poli(cx,pl[i:i+8],pr_[i:i+8]); cx.set_source_rgba(1,1,1,.30*math.sin(z*math.pi)); cx.fill()
    cx.restore(); return pb
def linea(cx,p,w,c): cx.move_to(*p[0]); [cx.line_to(*q) for q in p[1:]]; cx.set_line_width(w); cx.set_source_rgba(*c); cx.stroke()
def ruta(cx,cam,A,B,u,t,col=(1,.84,.25),alto=.05,ancho_=6,cola=1.,futuro=True):
    """ruta de puntos que avanza; devuelve punto, ángulo y escala para el vehículo"""
    C=camino(A,B,160); s=np.linspace(0,1,160); Y=C*(1+alto*4*s*(1-s)+.004)[:,None]; p,v=cam.pr(Y); n=max(2,int(cl(u)*159)+1); cx.save(); cx.set_line_cap(ca.LINE_CAP_ROUND)
    if futuro: ok=v[n-1:]; q=p[n-1:][ok]; cx.set_dash([1,14*Z]); linea(cx,q,ancho_*.6*Z,(1,1,1,.55)) if len(q)>2 else None; cx.set_dash([])
    q=p[:n][v[:n]]
    if len(q)>2:
        for w,a in((3.6,.10),(2.3,.16)): linea(cx,q,ancho_*w*Z,(*col,a))
        linea(cx,q+[2*Z,4*Z],ancho_*1.7*Z,(.03,.04,.12,.75)); linea(cx,q,ancho_*1.6*Z,(.10,.08,.12,1)); linea(cx,q,ancho_*Z,(*col,1)); cx.set_dash([10*Z,22*Z],-t*70*Z); linea(cx,q,ancho_*.45*Z,(1,1,1,.95)); cx.set_dash([])
    cx.restore(); i=min(n,157); d=p[min(i+2,159)]-p[max(i-3,0)]; g=cam.pr(C[i][None])[0][0]; return p[i],math.atan2(d[1],d[0]),v[i],g
def avion(cx,x,y,ang,s,t,col=(.92,.22,.24),alab=0.):
    """avión visto desde arriba, morro hacia +x"""
    cx.save(); cx.translate(x,y); cx.rotate(ang); s=max(s,.02); cx.scale(s*Z,s*Z*(1-.25*abs(alab))); ink=(.07,.09,.19); cx.set_line_join(ca.LINE_JOIN_ROUND)
    for k in(-1,1):  # estelas de motor
        cx.move_to(-10,k*17); cx.line_to(-150,k*17); cx.set_source(lg(-10,0,-150,0,(0,1,1,1,.55),(1,1,1,1,0))); cx.set_line_width(7); cx.stroke()
    def ala(k): cx.move_to(16,k*5); cx.line_to(-12,k*58); cx.curve_to(-14,k*62,-24,k*62,-24,k*57); cx.line_to(-12,k*5); cx.close_path()
    for k in(-1,1):
        for g in((8,k*19),(-3,k*35)): # motores
            cx.save(); cx.translate(*g); cx.scale(9,4.4); cx.arc(0,0,1,0,7); cx.restore(); cx.set_source(lg(0,g[1]-4,0,g[1]+4,(0,.98,.98,1),(1,.52,.56,.68))); cx.fill_preserve(); cx.set_source_rgb(*ink); cx.set_line_width(2.4); cx.stroke()
        ala(k); cx.set_source(lg(0,0,0,k*60,(0,.97,.98,1),(1,.70,.76,.88))); cx.fill_preserve(); cx.set_source_rgb(*ink); cx.set_line_width(3); cx.stroke(); cx.save(); ala(k); cx.clip(); cx.move_to(-2,k*46); cx.line_to(-40,k*46); cx.line_to(-40,k*70); cx.line_to(0,k*70); cx.set_source_rgb(*col); cx.fill(); cx.move_to(10,k*8); cx.line_to(-16,k*55); cx.set_source_rgba(1,1,1,.8); cx.set_line_width(1.6); cx.stroke(); cx.move_to(-14,k*8); cx.line_to(-22,k*50); cx.set_source_rgba(.3,.35,.5,.6); cx.set_line_width(1.2); cx.stroke(); cx.restore()
        cx.move_to(-46,k*3); cx.line_to(-60,k*23); cx.line_to(-67,k*23); cx.line_to(-62,k*3); cx.close_path(); cx.set_source_rgb(*col); cx.fill_preserve(); cx.set_source_rgb(*ink); cx.set_line_width(2.6); cx.stroke()
    def cu(): cx.move_to(62,0); cx.curve_to(60,-7,46,-9.5,34,-9.5); cx.line_to(-34,-8.5); cx.curve_to(-52,-7,-66,-3,-70,0); cx.curve_to(-66,3,-52,7,-34,8.5); cx.line_to(34,9.5); cx.curve_to(46,9.5,60,7,62,0); cx.close_path()
    cu(); cx.set_source(lg(0,-9.5,0,9.5,(0,.86,.90,.98),(.36,1,1,1),(1,.62,.68,.80))); cx.fill_preserve(); cx.set_source_rgb(*ink); cx.set_line_width(3.2); cx.stroke(); cx.save(); cu(); cx.clip(); cx.rectangle(-80,-1.6,120,3.2); cx.set_source_rgb(*col); cx.fill()
    for i in range(24): cx.new_sub_path(); cx.arc(28-(i//2)*5.4,-5.4 if i%2 else 5.4,1.2,0,7)
    cx.set_source_rgb(.20,.35,.60); cx.fill(); cx.move_to(51,-6.6); cx.curve_to(56,-4,56,4,51,6.6); cx.line_to(45,7.4); cx.curve_to(48,3,48,-3,45,-7.4); cx.close_path(); cx.set_source_rgb(.13,.25,.45); cx.fill(); cx.restore()
    cx.move_to(-42,0); cx.line_to(-72,0); cx.set_source_rgb(*ink); cx.set_line_width(7); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.stroke_preserve(); cx.move_to(-42,0); cx.line_to(-72,0); cx.set_source_rgb(*col); cx.set_line_width(3.4); cx.stroke(); cx.restore()
def barco(cx,x,y,ang,s,t):
    """carguero desde arriba con estela"""
    cx.save(); cx.translate(x,y); cx.rotate(ang); s=max(s,.02); cx.scale(s*Z,s*Z); ink=(.07,.09,.19); cx.set_line_cap(ca.LINE_CAP_ROUND)
    for k in(-1,1):
        for j in range(3): cx.move_to(44-j*22,k*(9+j*2)); cx.curve_to(0-j*20,k*(20+j*6),-60-j*18,k*(34+j*9),-120-j*20,k*(46+j*12)); cx.set_source(lg(40,0,-140,0,(0,1,1,1,.75-j*.18),(1,1,1,1,0))); cx.set_line_width(4.4-j); cx.stroke()
    cx.rectangle(-150,-9,110,18); cx.set_source(lg(-40,0,-150,0,(0,1,1,1,.55),(1,1,1,1,0))); cx.fill()
    def c(k=0): cx.move_to(66-k*2,0); cx.curve_to(54,-10+k,44,-14+k,34,-14+k); cx.line_to(-52+k,-14+k); cx.curve_to(-58+k,-14+k,-60+k,-9,-60+k,0); cx.curve_to(-60+k,9,-58+k,14-k,-52+k,14-k); cx.line_to(34,14-k); cx.curve_to(44,14-k,54,10-k,66-k*2,0); cx.close_path()
    c(); cx.set_source(lg(0,-14,0,14,(0,.95,.32,.26),(1,.62,.12,.14))); cx.fill_preserve(); cx.set_source_rgb(*ink); cx.set_line_width(3.4); cx.stroke(); c(3.4); cx.set_source_rgb(.78,.80,.86); cx.fill()
    Cs=[(.98,.74,.20),(.22,.60,.95),(.95,.35,.30),(.30,.78,.48),(.95,.95,.98),(.60,.42,.90)]
    for i in range(6):
        for j in range(3): a=(-34+i*11.6,-9.6+j*6.6); cx.rectangle(*a,10.4,5.8); k=Cs[(i*2+j*5)%6]; cx.set_source(lg(0,a[1],0,a[1]+6,(0,*[min(1,v+.14) for v in k]),(1,*[v*.78 for v in k]))); cx.fill_preserve(); cx.set_source_rgba(*ink,.75); cx.set_line_width(1); cx.stroke()
    cx.rectangle(-52,-10,13,20); cx.set_source(lg(0,-10,0,10,(0,1,1,1),(1,.76,.80,.90))); cx.fill_preserve(); cx.set_source_rgb(*ink); cx.set_line_width(2.2); cx.stroke(); cx.rectangle(-42,-8,2.6,16); cx.set_source_rgb(.18,.42,.72); cx.fill(); cx.arc(-48,0,3.2,0,7); cx.set_source_rgb(.95,.35,.25); cx.fill_preserve(); cx.set_source_rgb(*ink); cx.set_line_width(1.6); cx.stroke(); cx.restore()
@functools.lru_cache(60)
def bola(c,d):
    """bandera en disco con brillo"""
    r=d//2; f=flag(c,900); h,w=f.shape[:2]; q=min(h,w); x=0 if c in('US','CN') else (w-q)//2; f=cv2.resize(f[(h-q)//2:(h-q)//2+q,x:x+q],(d,d),interpolation=cv2.INTER_AREA); S=ca.ImageSurface(ca.FORMAT_ARGB32,d,d); b=np.dstack([f,np.full((d,d),255,np.uint8)]).copy(); im=ca.ImageSurface.create_for_data(bytearray(b.tobytes()),ca.FORMAT_ARGB32,d,d); cx=ca.Context(S); cx.arc(r,r,r-.5,0,7); cx.clip(); cx.set_source_surface(im); cx.paint(); cx.set_source(rg(r*.7,r*.55,0,r*1.5,(0,1,1,1,.38),(.45,1,1,1,.02),(1,0,0,.08,.42))); cx.paint(); S.flush(); return S
def chincheta(cx,x,y,u,c=None,s=1.,col=(.94,.24,.26),d=None):
    z=entra(u,d)
    if z<=.02: return
    k=1+.10*math.exp(-u*5)*math.sin(u*24); cx.save(); cx.translate(x,y); cx.save(); cx.scale(1,.42); cx.arc(0,0,19*s*Z*z,0,7); cx.set_source_rgba(0,0,.05,.38); cx.fill(); cx.restore(); cx.translate(0,-70*Z*s*(1-min(1,z))-6*Z*abs(math.sin(u*2.4))*math.exp(-u*.6)); cx.scale(s*Z*z*k,s*Z*z/k); ink=(.07,.07,.17)
    def p(): cx.move_to(0,0); cx.curve_to(-9,-26,-37,-44,-37,-76); cx.arc(0,-76,37,math.pi,0); cx.curve_to(37,-44,9,-26,0,0); cx.close_path()
    p(); cx.set_source(lg(-37,0,37,0,(0,*[min(1,v+.20) for v in col]),(.45,*col),(1,*[v*.58 for v in col]))); cx.fill_preserve(); cx.set_source_rgb(*ink); cx.set_line_width(5.5); cx.set_line_join(ca.LINE_JOIN_ROUND); cx.stroke(); cx.arc(0,-76,26,0,7); cx.set_source_rgb(1,1,1); cx.fill_preserve(); cx.set_source_rgb(*ink); cx.set_line_width(3.5); cx.stroke()
    if c: S=bola(c,144); cx.save(); cx.translate(-23,-99); cx.scale(46/144,46/144); cx.set_source_surface(S); cx.get_source().set_filter(ca.FILTER_BEST); cx.paint(); cx.restore()
    cx.arc(0,-76,31.5,math.pi*1.12,math.pi*1.62); cx.set_source_rgba(1,1,1,.75); cx.set_line_width(4.4); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.stroke(); cx.restore()
def onda(cx,x,y,u,r=80,col=(1,1,1),n=3,ap=.45):
    for i in range(n):
        q=u*1.25-i*.17
        if 0<q<1: cx.save(); cx.translate(x,y); cx.scale(1,ap); cx.arc(0,0,r*Z*eo(q),0,7); cx.restore(); cx.set_source_rgba(*col,(1-q)*.9); cx.set_line_width((9*(1-q)+1.5)*Z); cx.stroke()
def onda3(cx,cam,X,u,mx,col=(1,1,1)):
    e=np.cross([0,0,1],X); e/=np.linalg.norm(e); n=np.cross(X,e); a=np.linspace(0,2*np.pi,100)
    for i in range(3):
        q=u-i*.12
        if not 0<q<1: continue
        r=rad(mx)*eo(q); P=np.cos(r)*X+np.sin(r)*(np.cos(a)[:,None]*e+np.sin(a)[:,None]*n); s,v=cam.pr(P*1.003); s=s[v]
        if len(s)>3: linea(cx,s,(15*(1-q)+2)*Z,(*col,(1-q)*(.9-.25*i)))
def rr(cx,x,y,w,h,r): cx.new_sub_path(); cx.arc(x+w-r,y+r,r,-math.pi/2,0); cx.arc(x+w-r,y+h-r,r,0,math.pi/2); cx.arc(x+r,y+h-r,r,math.pi/2,math.pi); cx.arc(x+r,y+r,r,math.pi,1.5*math.pi); cx.close_path()
def cartel(cx,px,py,x,y,u,tit,sub=None,c=None,d=None,col=(1,.80,.26)):
    """panel de cristal con línea guía desde (px,py); x,y centro del panel en px reales"""
    if u<0 or (d and u>d): return
    f=1 if not d else cl((d-u)/.2); a=ss(u/.28)*f; q=eo((u-.18)/.34)*f; w=max(ancho(tit,46*Z),ancho(sub,29*Z) if sub else 0)+(118 if c else 56)*Z; h=(112 if sub else 80)*Z; lado=-1 if x>px else 1; bx=x+lado*w/2; m=np.array([bx+lado*46*Z,y])
    cx.save(); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.set_line_join(ca.LINE_JOIN_ROUND); P=[np.array([px,py]),m,np.array([bx,y])]; l=[np.linalg.norm(P[1]-P[0]),np.linalg.norm(P[2]-P[1])]; r=a*sum(l); pt=[P[0],P[0]+(P[1]-P[0])*min(1,r/l[0])]+([P[1]+(P[2]-P[1])*min(1,(r-l[0])/l[1])] if r>l[0] else [])
    linea(cx,[p+[2*Z,3*Z] for p in pt],7*Z,(0,.01,.06,.55)); linea(cx,pt,4*Z,(1,1,1,.97)); cx.arc(px,py,(7+3*math.sin(u*6))*Z*2,0,7); cx.set_source_rgba(*col,.35); cx.fill(); cx.arc(px,py,7*Z,0,7); cx.set_source_rgb(*col); cx.fill_preserve(); cx.set_source_rgb(1,1,1); cx.set_line_width(2.6*Z); cx.stroke()
    if q>.02:
        cx.save(); cx.rectangle(bx-(w*1.1*q if lado>0 else 60),y-h*1.2,w*1.1*q+60,h*2.4); cx.clip(); X=x-w/2
        for g,k in((22,.10),(13,.14),(6,.18)): rr(cx,X-g*.3*Z,y-h/2+6*Z-g*.3*Z,w+g*.6*Z,h+g*.6*Z,22*Z); cx.set_source_rgba(0,.01,.06,k); cx.fill()
        rr(cx,X,y-h/2,w,h,20*Z); cx.set_source(lg(0,y-h/2,0,y+h/2,(0,.13,.19,.42,.95),(1,.045,.07,.20,.95))); cx.fill_preserve(); cx.set_source(lg(X,0,X+w,0,(0,*col),(.5,1,1,1),(1,*col))); cx.set_line_width(3.2*Z); cx.stroke(); rr(cx,X+5*Z,y-h/2+5*Z,w-10*Z,h*.42,15*Z); cx.set_source(lg(0,y-h/2,0,y,(0,1,1,1,.20),(1,1,1,1,.02))); cx.fill()
        tx=X+28*Z
        if c: S=bola(c,144); R=33*Z; cx.arc(X+52*Z,y,R+3.5*Z,0,7); cx.set_source_rgb(1,1,1); cx.fill(); cx.save(); cx.translate(X+52*Z-R,y-R); cx.scale(2*R/144,2*R/144); cx.set_source_surface(S); cx.get_source().set_filter(ca.FILTER_BEST); cx.paint(); cx.restore(); tx=X+100*Z
        traza(cx,tit,tx,y+(-2 if sub else 16)*Z,46*Z); cx.set_source_rgb(1,1,1); cx.fill()
        if sub: traza(cx,sub,tx,y+36*Z,29*Z); cx.set_source_rgb(*col); cx.fill()
        z=(u*.45)%1.5; cx.save(); rr(cx,X,y-h/2,w,h,20*Z); cx.clip(); xx=X+w*z*1.3-w*.15; cx.move_to(xx,y-h); cx.line_to(xx+50*Z,y-h); cx.line_to(xx-10*Z,y+h); cx.line_to(xx-60*Z,y+h); cx.close_path(); cx.set_source_rgba(1,1,1,.13); cx.fill(); cx.restore(); cx.restore()
    cx.restore()
def marcador(cx,pts,u,w=13,col=(1,.18,.20)):
    """trazo de rotulador que se dibuja: ancho variable y textura"""
    n=max(2,int(len(pts)*cl(u))); p=np.asarray(pts,float)[:n]; r=np.random.RandomState(4); cx.save(); cx.set_line_cap(ca.LINE_CAP_ROUND)
    for of,cc,k in((np.array([3,5])*Z,(.05,.02,.08,.45),1.12),(np.zeros(2),(.36,.02,.05,1),1.28),(np.zeros(2),(*col,1),1.),(np.array([-1.6,-2.2])*Z,(1,.62,.58,.65),.28)):
        for i in range(n-1): a=i/len(pts); q=w*Z*k*(.72+.36*math.sin(a*9+1)+.16*math.sin(a*31))*min(1,.35+i*.06); cx.move_to(*(p[i]+of)); cx.line_to(*(p[i+1]+of)); cx.set_line_width(max(1,q)); cx.set_source_rgba(*cc); cx.stroke()
    cx.restore()
