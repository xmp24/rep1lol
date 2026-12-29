import cairocffi as ca,math,numpy as np,cv2,random
INK=(.13,.08,.07)
hx=lambda h:tuple(int(h[i:i+2],16)/255 for i in(1,3,5))
SC=2
def sup1(w,h): s=ca.ImageSurface(ca.FORMAT_ARGB32,w,h); return s,ca.Context(s)
def sup(w,h): s=ca.ImageSurface(ca.FORMAT_ARGB32,w*SC,h*SC); c=ca.Context(s); c.scale(SC,SC); return s,c
def npa(s): s.flush(); return np.frombuffer(s.get_data(),np.uint8).reshape(s.get_height(),s.get_stride()//4,4).copy()
def desde(a): a=np.ascontiguousarray(a); s=ca.ImageSurface.create_for_data(bytearray(a.tobytes()),ca.FORMAT_ARGB32,a.shape[1],a.shape[0],a.shape[1]*4); return s
N=1120; R0=524
def cuerpo(pinta,mate=0.,forma='bola',sd=1):
    s,c=sup1(N,N); c.translate(N/2,N/2); c.scale(R0,R0); pinta(c); a=npa(s)[...,:3].astype(np.float32)
    yy,xx=np.mgrid[0:N,0:N].astype(np.float32); x=(xx-N/2+.5)/R0; y=(yy-N/2+.5)/R0
    if forma=='bola': r=np.hypot(x,y); q=np.minimum(r,.9999); k=np.where(q>1e-3,np.arcsin(q)/np.maximum(q,1e-3)*2/math.pi,2/math.pi)*1.0; a=cv2.remap(a,(x*k*1.0*R0+N/2-.5).astype(np.float32),(y*k*R0+N/2-.5).astype(np.float32),1); nz=np.sqrt(np.maximum(0,1-r*r)); al=np.clip((1-r)*R0+.5,0,1); nx,ny=x,y
    else:   # ladrillo redondeado
        d=.86; e=.16; qx=np.abs(x)-(d-e); qy=np.abs(y)-(d*.92-e); o=np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-e; al=np.clip(-o*R0+.5,0,1); b=np.clip((o+.16)/.16,0,1); nx=np.sign(x)*b*(np.maximum(qx,0)/(e)); ny=np.sign(y)*b*(np.maximum(qy,0)/e); nx=np.clip(nx,-.95,.95); ny=np.clip(ny,-.95,.95); nz=np.sqrt(np.maximum(.05,1-nx*nx-ny*ny)); r=np.clip(1+o,0,1)
    if mate:
        g=np.random.default_rng(sd); n=cv2.GaussianBlur(g.normal(0,1,(N,N)).astype(np.float32),(0,0),10)*16; gx=cv2.Sobel(n,cv2.CV_32F,1,0)*mate*2; gy=cv2.Sobel(n,cv2.CV_32F,0,1)*mate*2; nx=nx+gx; ny=ny+gy; m=np.sqrt(nx**2+ny**2+nz**2)+1e-4; nx,ny,nz2=nx/m,ny/m,nz/m
    else: nz2=nz
    L=np.array([-.42,-.62,.66]); d=np.clip(nx*L[0]+ny*L[1]+nz2*L[2],0,1); sh=(.40+.74*d)*(.70+.30*np.sqrt(nz)); b=np.clip(ny*.9-.25,0,1)*(1-nz)*.35
    hz=np.clip(2*d*nz2-L[2],0,1); sp=(hz**38*.55+hz**8*.10)*(1-.8*min(1,mate*3))
    a=a*sh[...,None]+a*b[...,None]+255*sp[...,None]; a=np.clip(a,0,255)
    lw=18; ed=np.clip((r-(1-lw/R0))*R0/6,0,1)*.92 if forma=='bola' else np.clip((o*R0+lw)/6,0,1)*.92; a=a*(1-ed[...,None])+np.array([INK[2],INK[1],INK[0]])*255*ed[...,None]
    out=np.zeros((N,N,4),np.uint8); out[...,:3]=np.clip(a*al[...,None],0,255); out[...,3]=al*255; return desde(out)
def fondo(c,h): c.set_source_rgb(*hx(h)); c.paint()
def rayas(c,H,vert=False,pesos=None):
    n=len(H); p=pesos or [1]*n; t=sum(p); y=-1
    for h,q in zip(H,p): d=2*q/t; c.set_source_rgb(*hx(h)); (c.rectangle(y,-1,d+.01,2) if vert else c.rectangle(-1,y,2,d+.01)); c.fill(); y+=d
def barro(c,h='#b9683c',sd=3):
    fondo(c,h); q=random.Random(sd)
    for i in range(26): c.set_source_rgba(*hx('#8a4526'),.16); x,y=q.uniform(-1,1),q.uniform(-1,1); c.save(); c.translate(x,y); c.rotate(q.uniform(0,3)); c.scale(1,.35); c.arc(0,0,q.uniform(.05,.2),0,7); c.restore(); c.fill()
    c.set_line_width(.022); c.set_source_rgba(*hx('#7a3a1e'),.40)
    for r in(.08,.15,.22,.29): c.arc(.42,.60,r,.4,5.4); c.stroke()
def P_ladr(c):
    fondo(c,'#d8b48c'); 
    for j in range(7):
        for i in range(-1,5): c.set_source_rgb(*hx('#c2643a' if (i+j)%3 else '#ad5530')); c.rectangle(-1.1+i*.56+(.28 if j%2 else 0),-1+j*.29,.53,.262); c.fill()
def P_mesop(c):
    fondo(c,'#24479a'); 
    for y in(-.62,.62): c.set_source_rgb(*hx('#e3b34d')); c.rectangle(-1,y-.09,2,.18); c.fill(); [ (c.set_source_rgb(*hx('#24479a')),c.arc(-1+.2*i,y,.045,0,7),c.fill()) for i in range(11)]
def P_greco(c):
    fondo(c,'#f4f1e6'); c.set_source_rgb(*hx('#2b62b0')); c.rectangle(-1,.42,2,.34); c.fill(); c.set_source_rgb(*hx('#f4f1e6')); c.set_line_width(.04)
    for i in range(9): x=-1+i*.24; c.move_to(x,.70); c.line_to(x,.48); c.line_to(x+.16,.48); c.line_to(x+.16,.62); c.line_to(x+.08,.62); c.stroke()
def P_plano(a,b,y=.45,g='#e3b34d'):
    def f(c): fondo(c,a); c.set_source_rgb(*hx(b)); c.rectangle(-1,y,2,.6); c.fill(); c.set_source_rgb(*hx(g)); c.rectangle(-1,y-.05,2,.08); c.fill(); [(c.move_to(-1+.25*i,y+.16),c.line_to(-.93+.25*i,y+.26),c.line_to(-1+.25*i,y+.36),c.line_to(-1.07+.25*i,y+.26),c.close_path(),c.fill()) for i in range(9)]
    return f
def P_estre(c):
    fondo(c,'#2a2f7a'); q=random.Random(5); c.set_source_rgb(*hx('#ffe59a')); [(c.arc(q.uniform(-1,1),q.uniform(-1,1),q.uniform(.012,.035),0,7),c.fill()) for _ in range(46)]
def P_portu(c):
    fondo(c,'#f6f3ea'); c.set_source_rgb(*hx('#c22b34')); 
    for a in range(4): c.save(); c.rotate(a*math.pi/2); c.move_to(-.10,0); c.line_to(-.22,-.95); c.line_to(.22,-.95); c.line_to(.10,0); c.close_path(); c.fill(); c.restore()
def P_uk(c):
    fondo(c,'#1b2f7a'); 
    for w,h in((.36,'#ffffff'),(.13,'#c8202f')): c.set_source_rgb(*hx(h)); c.set_line_width(w); [ (c.move_to(-1.2*s,-1.0),c.line_to(1.2*s,1.0),c.stroke()) for s in(-1,1)]
    for w,h in((.56,'#ffffff'),(.32,'#c8202f')): c.set_source_rgb(*hx(h)); c.rectangle(-w/2,-1,w,2); c.fill(); c.rectangle(-1,-w/2,2,w); c.fill()
def P_comp(c):
    rayas(c,['#c8202f','#ffffff']*5+['#c8202f']); c.save(); c.rectangle(-1,-1,1.05,.98); c.clip(); fondo(c,'#ffffff'); c.set_source_rgb(*hx('#c8202f')); c.rectangle(-.60,-1,.16,1); c.fill(); c.rectangle(-1,-.62,1.1,.16); c.fill(); c.restore()
def P_cient(c): rayas(c,['#ff9a33','#ffffff','#1a8a46']); c.set_source_rgb(*hx('#12357a')); c.set_line_width(.02); c.arc(0,.0,.2,0,7); c.stroke()
def P_india(c):
    for y,h in((-1,'#ff9933'),(-.34,'#ffffff'),(.34,'#138808')): c.set_source_rgb(*hx(h)); c.rectangle(-1,y,2,.70); c.fill()
    c.set_source_rgb(*hx('#0a1f7a')); c.set_line_width(.032); c.arc(0,0,.285,0,7); c.stroke(); c.arc(0,0,.05,0,7); c.fill(); c.set_line_width(.014)
    for i in range(24): c.move_to(0,0); c.line_to(.285*math.cos(i*math.pi/12),.285*math.sin(i*math.pi/12)); c.stroke()
def P_moneda(c):
    fondo(c,'#c8743a'); c.set_source_rgb(*hx('#a3551f')); c.set_line_width(.05); c.arc(0,0,.93,0,7); c.stroke(); [ (c.arc(.86*math.cos(a*.262),.86*math.sin(a*.262),.022,0,7),c.fill()) for a in range(24)]
def P_cricket(c):
    fondo(c,'#b3202c'); c.set_source_rgb(*hx('#f3ead8')); c.set_line_width(.03)
    for s in(-1,1): c.arc(s*1.55,0,1.0 if 1 else 1,0,7); c.stroke(); [ (c.move_to(s*1.55-s*.96*math.cos(a),.96*math.sin(a)),c.line_to(s*1.55-s*1.06*math.cos(a),1.06*math.sin(a)),c.stroke()) for a in [-.9+.14*i for i in range(14)]]
def P_capas(c): rayas(c,['#b9683c','#c2643a','#e9d6ae','#c8743a','#d9cfc4','#f7efe8','#1f6a4a','#f6f3ee','#ff9a33','#ffffff','#1a8a46'])
def P_liso(h,b=None):
    def f(c): fondo(c,h); (c.set_source_rgb(*hx(b)),c.rectangle(-1,.35,2,.7),c.fill()) if b else 0
    return f
CU=dict(mi=(barro,.26,'bola'),ladr=(P_ladr,.12,'ladr'),moneda=(P_moneda,.05,'bola'),cricket=(P_cricket,0,'bola'),capas=(P_capas,.15,'bola'),marmol=(P_liso('#f3ece4'),.04,'bola'),me=(P_mesop,0,'bola'),gr=(P_greco,0,'bola'),ro=(P_plano('#9c1f2c','#7a1420'),0,'bola'),ar=(P_estre,0,'bola'),ch=(P_plano('#f0b429','#b8242c',.38,'#fff0c0'),0,'bola'),sl=(P_plano('#1f8a6a','#f2ead2'),0,'bola'),pt=(P_portu,0,'bola'),ak=(P_plano('#1f7a4a','#a3233a'),0,'bola'),mr=(P_plano('#f08a24','#c8202f',.5),0,'bola'),co=(P_comp,0,'bola'),gb=(P_uk,0,'bola'),sc=(P_cient,0,'bola'))
CU['in']=(P_india,0,'bola')
for k_,a_,b_,y_ in(('por','#7a3fb0','#e3b34d',.4),('kal','#2f7fe8','#f2ead2',.4),('pri','#f0762a','#7a1420',.45),('gho','#d9cdb0','#2a6a5a',.45),('vij','#ff9a2e','#a3233a',.45),('dec','#2f9a5a','#f2ead2',.45),('bab','#10b8a6','#f2ead2',.45),('lod','#a3233a','#e8c98a',.45),('dur','#2a5a3a','#d9b45a',.45),('ben','#e85a9a','#fff0c0',.45),('tri','#8a4fd0','#ffd23a',.45)): CU[k_]=(P_plano(a_,b_,y_),0,'bola')
CU['as']=(P_plano('#e6c27a','#8a2f3a',.42),0,'bola')
G_=['#d9a066','#c97b63','#8aa86a','#6f9bb8','#e0b84f','#b07aa8','#d8d0c0','#a0522d','#7a8f5a','#c9564a']
for i,h in enumerate(G_): CU[f'g{i}']=(P_plano(h,G_[(i+4)%10],.40,'#f4e6c4'),0,'bola')
CAC={}
def cu(k):
    if k not in CAC: p,m,f=CU[k]; CAC[k]=cuerpo(p,m,f)
    return CAC[k]
# ------- cara
EX=dict(feliz=(0.92,0,.18,.05,.05,1.,1.05,.85,.10,.36,0,1),euforia=(1.1,0,.1,.13,.10,1.08,1.05,1.,.55,.42,0,1),listo=(0.682,.1,.12,.04,-.18,1.,1.,.55,.02,.32,.35,0),meh=(0.639,0,.05,-.02,0,1.,.95,-.12,0,.26,0,0),plano=(0.704,0,0,.02,0,1.,.9,0,0,.22,0,0),duda=(0.8,.05,.10,.06,-.30,1.,.85,-.25,0,.24,.3,0),enfado=(0.725,-.38,.16,-.05,-.42,1.,.85,-.65,.05,.32,0,1),sorpresa=(1.18,0,0,.20,.12,1.14,.70,-.1,.42,.20,0,0),miedo=(1.12,.22,0,.15,.38,1.1,.55,-.55,.2,.34,0,1),susto=(1.22,.1,0,.24,.25,1.24,.42,-.35,.85,.34,0,1),verguenza=(0.757,.25,.10,.08,.36,1.,.9,-.15,.04,.24,.2,1),ternura=(1.05,.1,.12,.12,.22,1.12,1.25,.6,.06,.26,0,0),triste=(0.746,.28,.08,.06,.42,1.,1.,-.55,0,.24,0,0),mareo=(0.725,.12,.12,.06,.2,1.05,.6,-.3,.12,.28,.3,0),orgullo=(0.693,-.05,.18,.08,-.05,1.,1.,.75,.05,.36,.1,1))
mez=lambda a,b,u:tuple(x+(y-x)*u for x,y in zip(EX[a],EX[b]))
def ojo(c,x,y,rx,ry,ex,sg,mira,cierra,piel,lw=.035):
    op,inc,lo=ex[0]*(1-cierra),ex[1],ex[2]; pp=ex[6]; c.save(); c.translate(x,y); el=lambda a,b:(c.save(),c.scale(a,b),c.new_path(),c.arc(0,0,1,0,7),c.restore()); el(rx,ry); c.set_source_rgb(1,1,1); c.fill_preserve(); c.save(); c.clip()
    px,py=max(-1,min(1,mira[0]))*rx*.42,max(-1,min(1,mira[1]))*ry*.42; c.save(); c.translate(px,py); el(rx*.56*pp,ry*.56*pp); c.set_source_rgb(.07,.05,.06); c.fill(); c.set_source_rgb(1,1,1); c.arc(rx*.18*pp,-ry*.20*pp,rx*.17,0,7); c.fill(); c.arc(-rx*.16*pp,ry*.20*pp,rx*.08,0,7); c.fill(); c.restore()
    c.set_source_rgb(*piel); 
    if op<1.12: yy=-ry+(1-min(1.12,op)/1.12)*ry*2.02; c.save(); c.rotate(sg*inc); c.rectangle(-rx*1.6,-ry*2.4,rx*3.2,ry*2.4+yy); c.fill_preserve(); c.restore(); c.new_path(); c.save(); c.rotate(sg*inc); c.move_to(-rx*1.5,yy); c.line_to(rx*1.5,yy); c.restore(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    if lo>.02: c.set_source_rgb(*piel); yy=ry-lo*ry*1.1; c.move_to(-rx*1.2,ry*1.2); c.line_to(-rx*1.2,yy+.03); c.curve_to(-rx*.5,yy-.05,rx*.5,yy-.05,rx*1.2,yy+.03); c.line_to(rx*1.2,ry*1.2); c.fill()
    c.restore(); el(rx,ry); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke(); c.restore()
def cara(c,ex,mira=(0,0),habla=0.,cierra=0.,piel=(.72,.42,.25),dx=0.,boca=True,sep=.285):
    op,inc,lo,ch,ci,to,pp,so,ab,an,tor,die=ex; c.save(); c.scale(1.17,1.17); c.translate(dx+mira[0]*.07,mira[1]*.05+.02); c.set_line_cap(ca.LINE_CAP_ROUND); c.set_line_join(ca.LINE_JOIN_ROUND)
    for sg in(-1,1):
        ojo(c,sg*sep,-.17,.185*to**.5,.235*to,ex,sg,mira,cierra,piel)
        c.save(); c.translate(sg*sep,-.17-.235*to-.085-ch*.8); c.rotate(-sg*ci*-1.0); c.move_to(-.17,.035); c.curve_to(-.08,-.05,.08,-.05,.17,.035); c.set_source_rgb(*INK); c.set_line_width(.085); c.stroke(); c.restore()
    if boca:
        ab=max(ab,habla*.66) if habla>.03 else (ab*.5 if ab<.3 else ab); w=an*(1-.10*habla)*.92; y=.30; m=lambda u:y+so*.13*(1-u*u)-so*.05+tor*.12*u*-1
        if ab<.05:
            c.move_to(-w,m(-1)); c.curve_to(-w*.45,m(-.35)+so*.035,w*.45,m(.35)+so*.035,w,m(1)); c.set_source_rgb(*INK); c.set_line_width(.055); c.stroke()
        else:
            h=.12+.42*ab; t=[(u,m(u)) for u in [i/10*2-1 for i in range(11)]]; c.move_to(-w,m(-1)); [c.line_to(u*w,v-.03*(1-u*u)) for u,v in t]; c.curve_to(w*.95,m(1)+h*.75,w*.45,m(0)+h,0,m(0)+h); c.curve_to(-w*.45,m(0)+h,-w*.95,m(-1)+h*.75,-w,m(-1)); c.close_path(); c.set_source_rgb(.34,.06,.09); c.fill_preserve(); c.save(); c.clip_preserve(); 
            if ab>.14: c.new_path(); c.save(); c.translate(0,m(0)+h*1.02); c.scale(w*.62,h*.42); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(.92,.38,.42); c.fill()
            if die: c.new_path(); c.move_to(-w,m(-1)-.1); [c.line_to(u*w,v-.03*(1-u*u)+min(.09,h*.32)) for u,v in t]; c.line_to(w,m(1)-.1); c.close_path(); c.set_source_rgb(1,1,.97); c.fill()
            c.restore(); c.set_source_rgb(*INK); c.set_line_width(.045); c.move_to(-w,m(-1)); [c.line_to(u*w,v-.03*(1-u*u)) for u,v in t]; c.curve_to(w*.95,m(1)+h*.75,w*.45,m(0)+h,0,m(0)+h); c.curve_to(-w*.45,m(0)+h,-w*.95,m(-1)+h*.75,-w,m(-1)); c.close_path(); c.stroke()
    c.restore()
# ------- tocados (unidad = radio, y hacia abajo)
def tr(c,h,lw=.035): c.set_source_rgb(*hx(h)) if isinstance(h,str) else c.set_source(h); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
def gr(y0,y1,a,b): g=ca.LinearGradient(0,y0,0,y1); g.add_color_stop_rgb(0,*hx(a)); g.add_color_stop_rgb(1,*hx(b)); return g
ORO=lambda y0=-1.6,y1=-.7:gr(y0,y1,'#ffe48a','#c98a1f')
def turb(a,b,joya='#d8233a',pluma=True,s=1.):
    def f(c):
        if pluma: c.move_to(.05,-1.35*s); c.curve_to(.35,-1.7*s,.25,-2.0*s,.02,-2.1*s); c.curve_to(-.05,-1.8*s,-.10,-1.6*s,-.08,-1.3*s); c.close_path(); tr(c,'#f6f3ea')
        c.move_to(-.92,-.58); c.curve_to(-1.25*s,-1.0*s,-.85*s,-1.62*s,0,-1.62*s); c.curve_to(.85*s,-1.62*s,1.25*s,-1.0*s,.92,-.58); c.curve_to(.5,-.80,-.5,-.80,-.92,-.58); c.close_path(); tr(c,gr(-1.6*s,-.6,a,b),.04)
        c.set_source_rgba(*INK,.55); c.set_line_width(.03); 
        for k in(-.55,-.2,.2,.55): c.move_to(k*1.55,-.68); c.curve_to(k*1.3,-1.1*s,k*.3,-1.45*s,-k*.5,-1.55*s); c.stroke()
        c.arc(0,-1.02*s,.15,0,7); tr(c,ORO(-1.2,-.85)); c.arc(0,-1.02*s,.085,0,7); tr(c,joya,.02)
    return f
def coro(c):
    c.move_to(-.72,-.66); c.line_to(-.86,-1.40); c.line_to(-.45,-1.12); c.line_to(-.22,-1.62); c.line_to(0,-1.18); c.line_to(.22,-1.62); c.line_to(.45,-1.12); c.line_to(.86,-1.40); c.line_to(.72,-.66); c.curve_to(.3,-.82,-.3,-.82,-.72,-.66); c.close_path(); tr(c,ORO(),.04)
    for x,y,h in((-.86,-1.42,'#d8233a'),(-.22,-1.65,'#2f66d8'),(.22,-1.65,'#2f66d8'),(.86,-1.42,'#d8233a'),(0,-.96,'#1fa36b')): c.arc(x,y,.075,0,7); tr(c,h,.02)
def coro_alta(c):
    c.move_to(-.62,-.72); c.curve_to(-.66,-1.2,-.34,-1.7,-.16,-1.95); c.curve_to(-.12,-2.2,.12,-2.2,.16,-1.95); c.curve_to(.34,-1.7,.66,-1.2,.62,-.72); c.curve_to(.3,-.86,-.3,-.86,-.62,-.72); c.close_path(); tr(c,ORO(-2.1,-.7),.04); c.set_source_rgba(*INK,.6); c.set_line_width(.03)
    for y,w in((-1.05,.58),(-1.38,.46),(-1.68,.30)): c.move_to(-w,y); c.curve_to(-w*.4,y-.08,w*.4,y-.08,w,y); c.stroke()
    c.arc(0,-1.2,.09,0,7); tr(c,'#d8233a',.02); c.arc(0,-2.12,.08,0,7); tr(c,'#1fa36b',.02)
def casco(c):
    c.move_to(-.35,-1.25); c.curve_to(-.95,-2.0,.95,-2.0,1.0,-.9); c.curve_to(.7,-1.25,.4,-1.3,.2,-1.12); c.close_path(); tr(c,gr(-1.9,-1,'#e0343a','#8a1620'),.04)
    c.move_to(-1.03,-.20); c.curve_to(-1.15,-1.45,1.15,-1.45,1.03,-.20); c.curve_to(.8,-.52,.5,-.60,.0,-.62); c.curve_to(-.5,-.60,-.8,-.52,-1.03,-.20); c.close_path(); tr(c,gr(-1.3,-.2,'#f3c56a','#a86a1f'),.04); c.move_to(-.07,-.62); c.line_to(-.05,-.10); c.line_to(.05,-.10); c.line_to(.07,-.62); c.close_path(); tr(c,'#c98a2f',.03)
def laurel(c):
    for s in(-1,1):
        for i in range(8): a=-math.pi/2+s*(.22+i*.17); c.save(); c.translate(1.0*math.cos(a),1.0*math.sin(a)); c.rotate(a+math.pi/2+s*.5-(0 if s>0 else 0)); c.scale(.17,.08); c.arc(0,0,1,0,7); c.restore(); tr(c,'#5fa040' if i%2 else '#7fc050',.025)
def cono(c):
    c.move_to(-.66,-.70); c.line_to(-.20,-1.85); c.curve_to(-.1,-2.0,.1,-2.0,.20,-1.85); c.line_to(.66,-.70); c.curve_to(.3,-.88,-.3,-.88,-.66,-.70); c.close_path(); tr(c,gr(-1.9,-.7,'#d9a03c','#8a2f2a'),.04)
    for y,w in((-1.0,.54),(-1.3,.42),(-1.6,.30)): c.move_to(-w,y); c.curve_to(-w*.4,y-.1,w*.4,y-.1,w,y); c.set_source_rgb(*hx('#ffe48a')); c.set_line_width(.06); c.stroke()
def barba(h='#2a1d18',rizos=True,l=1.):
    def f(c):
        for j in range(3 if rizos else 1):
            for i in range(-3+j,4-j): c.arc(i*.20,.62+j*.17*l,.125,0,7); tr(c,h,.025)
        if not rizos: c.new_path(); c.move_to(-.52,.40); c.curve_to(-.55,1.0*l,-.2,1.35*l,0,1.45*l); c.curve_to(.2,1.35*l,.55,1.0*l,.52,.40); c.curve_to(.3,.62,.2,.60,0,.60); c.curve_to(-.2,.60,-.3,.62,-.52,.40); c.close_path(); tr(c,h)
    return f
def bigo(h='#2a1d18',w=.42,y=.20):
    def f(c):
        for s in(-1,1): c.move_to(0,y); c.curve_to(s*w*.4,y-.10,s*w*.8,y+.02,s*w*1.15,y-.16); c.curve_to(s*w*1.05,y+.12,s*w*.5,y+.14,0,y+.05); c.close_path(); tr(c,h,.025)
    return f
def copa_(c): c.rectangle(-.55,-1.95,1.1,1.2); tr(c,gr(-1.9,-.7,'#4a4f60','#1b1d26'),.04); c.rectangle(-.55,-1.05,1.1,.18); tr(c,'#a3233a',.03); c.save(); c.translate(0,-.78); c.scale(1.0,.17); c.arc(0,0,1,0,7); c.restore(); tr(c,'#22252e',.04)
def mono(c): c.arc(.335,-.18,.34,0,7); c.set_source_rgb(*hx('#e3b34d')); c.set_line_width(.05); c.stroke(); c.move_to(.55,-.02); c.curve_to(.75,.3,.7,.6,.6,.8); c.set_line_width(.025); c.stroke()
def gorra(c): c.move_to(-.78,-.72); c.curve_to(-.95,-1.35,.95,-1.35,.78,-.72); c.close_path(); tr(c,'#1b2f5a',.04); c.move_to(-.80,-.74); c.curve_to(-.3,-.92,.3,-.92,.80,-.74); c.curve_to(.6,-.52,-.6,-.52,-.80,-.74); c.close_path(); tr(c,'#14161e',.04); c.arc(0,-1.0,.11,0,7); tr(c,ORO(-1.1,-.9),.02)
def sombp(c): c.save(); c.translate(0,-.80); c.scale(1.15,.24); c.arc(0,0,1,0,7); c.restore(); tr(c,'#7d2230',.04); c.move_to(-.62,-.84); c.curve_to(-.6,-1.6,.6,-1.6,.62,-.84); c.close_path(); tr(c,'#9c2a3c',.04); c.move_to(.45,-1.2); c.curve_to(.9,-1.7,1.4,-1.6,1.5,-1.3); c.curve_to(1.2,-1.35,.9,-1.2,.55,-.95); c.close_path(); tr(c,'#f6f3ea',.03)
def gafas(c):
    for s in(-1,1): c.arc(s*.335,-.18,.31,0,7); c.set_source_rgb(*hx('#22252e')); c.set_line_width(.05); c.stroke()
    c.move_to(-.04,-.17); c.line_to(.04,-.17); c.stroke()
def pagdi(c):
    c.move_to(-.95,-.52); c.curve_to(-1.1,-1.2,-.4,-1.55,.35,-1.45); c.curve_to(1.1,-1.35,1.25,-.8,.95,-.52); c.curve_to(.5,-.78,-.5,-.78,-.95,-.52); c.close_path(); tr(c,gr(-1.5,-.5,'#e8402f','#a01f1f'),.04); c.move_to(.35,-1.45); c.curve_to(.5,-1.9,.9,-1.95,1.0,-1.6); c.curve_to(.9,-1.4,.7,-1.35,.5,-1.35); c.close_path(); tr(c,'#f0b429',.03); c.set_source_rgba(*INK,.5); c.set_line_width(.03); [ (c.move_to(-.9,-.6-.0*k),c.curve_to(-.4,-1.0-.14*k,.4,-1.1-.14*k,1.0,-.75-.1*k),c.stroke()) for k in range(3)]; c.arc(-.25,-1.05,.11,0,7); tr(c,ORO(-1.2,-.9),.02)
def escaf(c):
    g=ca.RadialGradient(-.35,-.5,.1,0,0,1.32); g.add_color_stop_rgba(0,1,1,1,.30); g.add_color_stop_rgba(.7,.7,.9,1,.06); g.add_color_stop_rgba(.95,.7,.9,1,.28); g.add_color_stop_rgba(1,.85,.97,1,.75); c.arc(0,0,1.32,0,7); c.set_source(g); c.fill_preserve(); c.set_source_rgba(.88,.97,1,.9); c.set_line_width(.035); c.stroke(); c.arc(0,0,1.16,3.7,4.5); c.set_source_rgba(1,1,1,.85); c.set_line_width(.08); c.set_line_cap(ca.LINE_CAP_ROUND); c.stroke()
def cascob(c): c.move_to(-.98,-.42); c.curve_to(-1.0,-1.35,1.0,-1.35,.98,-.42); c.curve_to(.5,-.68,-.5,-.68,-.98,-.42); c.close_path(); tr(c,'#f6f6f2',.04); c.rectangle(-.07,-1.12,.14,.5); tr(c,'#ff9a33',.02)
def flor(c): [ (c.arc(.62+.13*math.cos(a),-.72+.13*math.sin(a),.09,0,7),tr(c,'#ff9a33',.02)) for a in [i*1.257 for i in range(5)]]; c.arc(.62,-.72,.07,0,7); tr(c,'#ffe48a',.02)
SO=dict(me=[barba(),cono],gr=[casco],ro=[laurel],ar=[barba('#f4f2ee',False),bigo('#f4f2ee',.36),turb('#ffb14a','#d9701f','#2f66d8',False,.92)],ch=[coro_alta,bigo()],sl=[turb('#fff6e0','#d8c9a0','#1fa36b',True,1.12),bigo('#3a2a20',.36)],pt=[bigo('#5a3a22',.34),sombp],ak=[turb('#ffe9b0','#d9a03c','#d8233a',True,.95),bigo()],mr=[pagdi,bigo('#2a1d18',.48)],co=[copa_,mono],gb=[gorra,bigo('#8a5a30',.40)],sc=[gafas])
for k_,a_ in(('por',[coro_alta,bigo()]),('kal',[coro,bigo()]),('pri',[pagdi,bigo('#2a1d18',.48)]),('gho',[barba(),casco]),('vij',[coro_alta,bigo()]),('dec',[turb('#e8f6ea','#a8d0b0','#2f7fe8',True,1.),bigo()]),('bab',[barba('#2a1d18',False),turb('#fff6e0','#bfe8e0','#d8233a',True,1.)]),('lod',[turb('#ffd9a0','#c98a3c','#1fa36b',True,1.05),bigo()]),('dur',[barba('#2a1d18',False),turb('#d8d8c8','#8a9a8a','#d8233a',True,1.05)]),('ben',[turb('#ffe0ee','#d88ab0','#ffd23a',True,1.),bigo()]),('tri',[coro,bigo()])): SO[k_]=a_
SO['as']=[coro,bigo('#3a2a20',.34)]
PI=dict(mi='#a65c34',ladr='#b65c36',moneda='#b8662f',cricket='#a01d28',capas='#b8a088',marmol='#e2d8cc',me='#1f3d86',gr='#dedacb',ro='#86192a',ar='#23276a',ch='#d89a1f',sl='#1a7559',pt='#dedbd0',ak='#19663d',mr='#d8761b',co='#e0d8d8',gb='#17286a',sc='#e0dcd6'); PI['as']='#cfa95f'; PI.update({'in':'#d8ccc0','por':'#5f3090','kal':'#2566c0','pri':'#c85f20','gho':'#b8ab8a','vij':'#d87f20','dec':'#257c48','bab':'#0d9486','lod':'#821c2e','dur':'#21482e','ben':'#c04a80','tri':'#6f3fa8'})
def dib(c,k,R,x,y,sx,sy,rot,ex,mira,habla,cierra,extra=()):
    """bola k en (x,y) con radio R (px)"""
    s=cu(k if k in CU else 'mi'); c.save(); c.translate(x,y); c.rotate(rot); c.scale(sx*R/R0,sy*R/R0); p=ca.SurfacePattern(s); p.set_filter(ca.FILTER_GOOD); c.translate(-N/2,-N/2); c.set_source(p); c.paint(); c.restore()
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(sx*R,sy*R); so=SO.get(k,[]); [f(c) or c.new_path() for f in so if f.__qualname__.startswith('barba')]; pi=hx(PI[k]) if k in PI else hx(G_[int(k[1:])]) ; cara(c,ex,mira,habla,cierra,pi); [f(c) or c.new_path() for f in list(so)+list(extra) if not f.__qualname__.startswith('barba')]; c.restore()
def maina(c,x,y,R,rot,ex,mira,habla,cierra,t,vuela,extra=()):
    """pájaro: mira hacia el signo de mira[0]"""
    sg=1 if mira[0]>=0 else -1; c.save(); c.translate(x,y); c.rotate(rot); c.scale(R*sg,R); al=math.sin(t*(26 if vuela else 5)); f=al*(.95 if vuela else .10)
    # cola, ala trasera
    c.move_to(-.55,.25); c.line_to(-1.55,.62); c.line_to(-1.42,.92); c.line_to(-.45,.62); c.close_path(); tr(c,'#2a1d1b',.045); c.move_to(-1.50,.66); c.line_to(-1.40,.90); c.line_to(-1.18,.84); c.close_path(); tr(c,'#f2efe8',.02)
    def ala(dy,h):
        c.save(); c.translate(-.12,dy); c.rotate(max(-.35,-f*.9-.15) if h=='#543a32' else -f*.9-.15); c.move_to(.30,-.05); c.curve_to(.1,-.35-.35*vuela,-.7,-.55*(.6+.6*vuela),-1.15,-.18-.25*vuela); c.curve_to(-.9,.10,-.5,.34,.15,.30); c.close_path(); tr(c,h,.045); c.move_to(-.80,-.16); c.curve_to(-.7,.05,-.5,.18,-.3,.22); c.set_source_rgb(*hx('#f2efe8')); c.set_line_width(.09); c.stroke(); c.restore()
    if vuela: ala(.05,'#3b2925')
    if not vuela: [ (c.move_to(q,.80),c.line_to(q+.03,1.12),c.move_to(q-.1,1.14),c.line_to(q+.17,1.14),c.set_source_rgb(*hx('#f0a81f')),c.set_line_width(.075),c.stroke()) for q in(-.12,.20)]
    g=ca.RadialGradient(-.25,-.35,.1,0,0,1.05); g.add_color_stop_rgb(0,*hx('#7a5648')); g.add_color_stop_rgb(1,*hx('#3f2b26')); c.save(); c.translate(0,.12); c.scale(.86,.80); c.arc(0,0,1,0,7); c.restore(); tr(c,g,.045); g=ca.RadialGradient(.05,-.75,.05,.2,-.45,.8); g.add_color_stop_rgb(0,*hx('#4a4044')); g.add_color_stop_rgb(1,*hx('#17131a')); c.arc(.22,-.42,.66,0,7); tr(c,g,.045)
    [ (c.move_to(.05+.12*i,-1.02),c.curve_to(.0+.12*i,-1.25,-.12+.12*i,-1.35,-.18+.10*i,-1.42-.03*i),c.set_source_rgb(*hx('#17131a')),c.set_line_width(.07),c.set_line_cap(ca.LINE_CAP_ROUND),c.stroke()) for i in range(3)]
    c.move_to(.30,-.55); c.curve_to(.55,-.95,.95,-.70,.90,-.35); c.curve_to(.7,-.18,.4,-.25,.30,-.55); c.close_path(); tr(c,'#ffc62e',.03)
    ab=max(habla*.5,.55*(ex[8]>.35)); 
    for q,h in((ab*.75,'#d98a1f'),(-ab*.35,'#ffb52e')): c.save(); c.translate(.80,-.36); c.rotate(q); c.move_to(-.02,-.13 if q<=0 else -.02); c.curve_to(.3,-.14 if q<=0 else 0,.5,-.02,.62,.04); c.curve_to(.35,.09,.1,.10,-.02,.07); c.close_path(); tr(c,h,.035); c.restore()
    for q,s_ in((.62,.8),(.24,1.)): ojo(c,q,-.52,.17*s_,.21*s_*ex[5],ex,1 if q>.4 else -1,(abs(mira[0]),mira[1]),cierra,hx('#17131a') if q<.4 else hx('#ffc62e'),.035); c.save(); c.translate(q,-.52-.30*s_-ex[3]*.6); c.rotate((1 if q>.4 else -1)*ex[4]*.8); c.move_to(-.14*s_,.03); c.curve_to(-.05,-.04,.05,-.04,.14*s_,.03); c.set_source_rgb(*hx('#ffe9b0') if q<.4 else INK); c.set_line_width(.07); c.stroke(); c.restore()
    ala(.05,'#543a32'); [f_(c) for f_ in extra]; c.restore()
if __name__=='__main__':
    s,c=sup(1500,1050); c.set_source_rgb(.55,.72,.85); c.paint(); L=['mi','ladr','moneda','cricket','capas','marmol','me','gr','as','ro','ar','ch','sl','pt','ak','mr','co','gb','sc','g1','g3']; E=list(EX)
    for i,k in enumerate(L): dib(c,k,72,110+(i%7)*205,170+(i//7)*250,1,1,0,EX[E[i%len(E)]],((i%3-1)*.5,0),(i%2)*.7,0,(escaf,) if k=='mi' and 0 else ())
    for i in range(7): maina(c,110+i*205,920,62,0,EX[E[(i*2)%len(E)]],((-1)**i*.5,0),(i%3)*.4,0,.3*i,i%2)
    s.write_to_png('/tmp/pers.png')
