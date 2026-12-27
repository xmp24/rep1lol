INK=(.09,.07,.14)
def ev(n,t,ex=0.,pre=0.):
    for a,b,g in EV.get(n,[]):
        if a-pre<=t<b+ex: return t-a,b-a+ex,g
    return None
def sale(u,d,k=.22): return cl((d-u)/k)
def esn(x,dec=0): s=f'{x:,.{dec}f}'; return s.replace(',','·').replace('.',',').replace('·','.')
def P1(cam,lo,la,h=.0): return cam.p1(v3(lo,la)*(1+h+E.ex*float(altura(lo,la)[0])))
def caja(cx,x,y,w,h,r=20,col=(1,.80,.26),a=1.):
    for g,k in((22,.10),(13,.14),(6,.18)): rr(cx,x-g*.3*Z,y+6*Z-g*.3*Z,w+g*.6*Z,h+g*.6*Z,(r+3)*Z); cx.set_source_rgba(0,.01,.06,k*a); cx.fill()
    rr(cx,x,y,w,h,r*Z); cx.set_source(lg(0,y,0,y+h,(0,.13,.19,.42,.95*a),(1,.045,.07,.20,.95*a))); cx.fill_preserve(); cx.set_source(lg(x,0,x+w,0,(0,*col,a),(.5,1,1,1,a),(1,*col,a))); cx.set_line_width(3.4*Z); cx.stroke(); rr(cx,x+5*Z,y+5*Z,w-10*Z,h*.40,(r-5)*Z); cx.set_source(lg(0,y,0,y+h*.45,(0,1,1,1,.18*a),(1,1,1,1,.01))); cx.fill()
def disco_(cx,c,x,y,r,borde=(1,1,1)): S=bola(c,144); cx.arc(x,y,r+2.6*Z,0,7); cx.set_source_rgb(*borde); cx.fill(); cx.save(); cx.translate(x-r,y-r); cx.scale(2*r/144,2*r/144); cx.set_source_surface(S); cx.get_source().set_filter(ca.FILTER_BEST); cx.paint(); cx.restore()
# ---- goma de borrar
def goma(cx,x,y,ang,s,gasto=0.,ap=0.):
    """goma rosa y azul en 3D con funda de cartón"""
    s=max(s,.02); cx.save(); cx.translate(x,y); cx.save(); cx.scale(1,.45); cx.arc(6*Z,30*Z,74*s*Z,0,7); cx.set_source(rg(6*Z,30*Z,0,74*s*Z,(0,0,0,.05,.42),(1,0,0,.05,0))); cx.fill(); cx.restore(); cx.rotate(ang); cx.scale(s*Z,s*Z*(1-.06*ap)); cx.set_line_join(ca.LINE_JOIN_ROUND); L=172*(1-.55*gasto); h=70; dz=np.array([20,-24.]); x0=-14
    def q(a,b,c,d,col,g=None): cx.move_to(*a); cx.line_to(*b); cx.line_to(*c); cx.line_to(*d); cx.close_path(); cx.set_source(g) if g else cx.set_source_rgb(*col); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(5); cx.stroke()
    def cuerpo_(a,b,cl_,cd,cu):
        A,B,C_,D_=(a,-h),(b,-h),(b,0),(a,0); q(A,B,C_,D_,cl_,lg(0,-h,0,0,(0,*[min(1,v*1.12+.04) for v in cl_]),(1,*[v*.86 for v in cl_]))); q(A,B,(b+dz[0],-h+dz[1]),(a+dz[0],-h+dz[1]),cu); q((b,-h),(b+dz[0],-h+dz[1]),(b+dz[0],dz[1]),(b,0),cd)
    cuerpo_(x0+L*.72,x0+L,(.30,.52,.92),(.18,.34,.70),(.52,.70,1)); 
    cuerpo_(x0,x0+L*.40,(1,.52,.62),(.80,.32,.44),(1,.72,.78)); cuerpo_(x0+L*.26,x0+L*.76,(.99,.97,.92),(.8,.78,.74),(1,1,1)); cx.rectangle(x0+L*.26+3,-h+8,L*.50-6,10); cx.rectangle(x0+L*.26+3,-18,L*.50-6,10); cx.set_source_rgb(.98,.75,.14); cx.fill()
    if gasto<.45: tz=min(27,L*.155); an=ancho('GOMA',tz); traza(cx,'GOMA',x0+L*.51-an/2,-26,tz); cx.set_source_rgb(.13,.22,.52); cx.fill()
    cx.move_to(x0,-h+8); cx.curve_to(x0-9,-h+20,x0-9,-20,x0,-6); cx.line_to(x0+10,-2); cx.line_to(x0+10,-h+4); cx.close_path(); cx.set_source_rgb(.86,.38,.50); cx.fill(); cx.move_to(x0+8,-h+9); cx.line_to(x0+L*.24,-h+9); cx.set_source_rgba(1,1,1,.7); cx.set_line_width(5); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.stroke(); cx.restore()
def virutas(cx,pts,uu,t,sd,s=1.):
    r=np.random.RandomState(sd); n=len(pts)
    for i in range(46):
        k=i/46; a=uu-k*.9
        if not 0<a<.9: continue
        p=pts[int(k*(n-1))]; an=r.random()*6.28; v=(40+120*r.random())*s; X=p[0]+math.cos(an)*v*Z*eo(a/.7); Y=p[1]+math.sin(an)*v*.6*Z*eo(a/.7)-90*s*Z*a+240*s*Z*a*a; cx.save(); cx.translate(X,Y); cx.rotate(an+a*9); rr(cx,-9*s*Z,-3.4*s*Z,18*s*Z,6.8*s*Z,3.3*s*Z); cx.set_source_rgba(*((1,.60,.68),(.93,.42,.54),(1,.78,.82))[i%3],cl((.9-a)*4)); cx.fill_preserve(); cx.set_source_rgba(*INK,.55*cl((.9-a)*4)); cx.set_line_width(1.6*Z); cx.stroke(); cx.restore()
def frontera_pts(cam,f,h,n=160): b=BO_[f]; X=v3(b[:,0],b[:,1]); return cam.pr(X*(1+h+(E.ex*altX(X)) )[:,None])
def dorada(cx,p,a,t,w=1.):
    if len(p)<3 or a<=.01: return
    cx.save(); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.set_line_join(ca.LINE_JOIN_ROUND)
    for q,k in((26,.10),(17,.16),(10,.30)): linea(cx,p,q*w*Z,(1,.72,.12,k*a))
    linea(cx,p,9*w*Z,(.30,.12,.02,.9*a)); linea(cx,p,5.4*w*Z,(1,.86,.30,a)); cx.set_dash([12*Z,16*Z],-t*60*Z); linea(cx,p,2.6*w*Z,(1,1,1,.95*a)); cx.set_dash([]); cx.restore()
def dib_fusion(cx,c2,cam,t,al):
    for k,l in enumerate(FU):
        u=t-l['t']; T=l['imp']-l['t']; f=l['fus']
        if not -.05<u<T+1.6: continue
        p,v=frontera_pts(cam,f,al*.0085); p=p[v] if v.sum()>8 else p; r0,r1=.12,T-.34; q=s5((u-r0)/(r1-r0)); n=len(p); L_=np.linalg.norm(np.diff(p,axis=0),axis=1).sum(); w=cl(L_/(420*Z),.6,1.25); fin=1-ss((u-(T-.30))/.18)
        if u<T: 
            i=int(q*(n-1)); dorada(cx,p[i:],ss(u/.12)*fin,t,w)
            if i>2: # rastro borrado
                cx.save(); cx.set_line_cap(ca.LINE_CAP_ROUND); linea(cx,p[:i+1],20*w*Z,(1,1,1,.26*fin)); linea(cx,p[:i+1],9*w*Z,(1,1,1,.42*fin)); cx.restore()
            virutas(c2,p,(u-r0)/(r1-r0),t,k+3,w)
            i=min(n-1,i); jit=math.sin(u*52)*24*w*Z*(0<q<1); d=p[min(n-1,i+4)]-p[max(0,i-4)]; d=d/(np.linalg.norm(d)+1e-6); g=.92*(k-1)/18 if f!='Z' else .97; tam=(1.95 if f=='S1' else 1.10 if f!='Z' else 1.0)*(1-.32*g*(f!='S1')); e=entra(u+.02)*(1-ss((u-(T-.34))/.16)); goma(c2,p[i][0]+d[0]*jit+10*Z,p[i][1]+d[1]*jit-6*Z,-.42+.10*math.sin(u*26),tam*e,min(.9,g*.95) if f!='S1' else 0,abs(math.sin(u*26))) if u<T-.18 else None
        x=u-T
        if 0<=x<1.5:
            m=p[n//2]; big=1.5 if f in('Z','H1','S1') else 1.
            for j,fr in enumerate((.5,.2,.8,.05,.95)):
                m_=p[int(fr*(n-1))]; polvo(cx,*m_,(x-.03*j)/.95,20,k*7+j); chispas(c2,*m_,(x-.02*j)/.55,24 if j else 44,k*5+j,((1,.95,.6),(1,.7,.2),(1,1,1)),(210 if j else 340)*big)
            onda3(cx,cam,v3(*mitad(f)),x/.9,deg(al)*.42)
            if x<.16: c2.rectangle(0,0,W,H); c2.set_source_rgba(1,1,1,.42*(1-x/.16)*big); c2.fill()
def rotulo(F,t):
    for l in FU:
        u=t-l['imp']-.10; d=2.9 if l['fus']!='Z' else 4.0
        if 0<u<d:
            s=l['nom']; tam=min(118,1480/ancho(s,1.)); pon(F,rot(s,round(tam),'oro'),W/2,212*Z,entra(u,d)); q=l['hab']*eo((u-.15)/.8); pon(F,rot(f'{esn(q,1)} millones de habitantes',46,'blanco'),W/2,(212+tam*.86)*Z,entra(u-.15,d-.15))
# ---- marcador
ANC=EV['contador'][0][0]
def hud(cx,t):
    u=t-ANC; a=ss(u/.3)
    if a<=0: return
    rt=t-ROT; n=20 if rt>=0 else 20-sum(1 for l in FU if t>=l['imp']); uk=min([t-l['imp'] for l in FU if t>=l['imp']]+[9, rt if rt>=0 else 9]+[u]); x,y=44*Z,34*Z; sal=1-ss((t-EV['pregunta'][0][0]+.1)/.25) if t>EV['pregunta'][0][0]-.1 else 1
    if sal<=0: return
    cx.save(); cx.translate(0,-150*Z*(1-a*sal)); caja(cx,x,y,226*Z,92*Z,22); traza(cx,'PAÍSES',x+22*Z,y+57*Z,29*Z,tr=1.2*Z); cx.set_source_rgb(1,.80,.26); cx.fill(); z=1+.45*math.exp(-uk*6)*math.cos(uk*14); s=str(n); w=ancho(s,74*Z); cx.save(); cx.translate(x+176*Z,y+46*Z); cx.scale(z,z); traza(cx,s,-w/2,26*Z,74*Z); cx.set_source_rgb(1,1,1); cx.fill(); cx.restore()
    # fila de banderas que se van juntando
    X=[]; px=0
    for i,c in enumerate(LAT):
        g=0.
        if i:
            for l in FU:
                if c in MB[l['fus']] and LAT[i-1] in MB[l['fus']]: q=s5((t-l['imp']+.15)/.4); g=max(g,q if rt<0 else 1-ss(rt/.3)); break
        px+=(61-34*g) if i else 0; X.append(px)
    x0=W/2/Z+60-px/2; R=22.
    B={}
    for i,c in enumerate(LAT): B.setdefault(cuerpo(c,t),[]).append(i)
    for b,ii in B.items():
        if len(ii)>1: u_=t-NAC.get(b,-9); xa,xb=x0+X[ii[0]],x0+X[ii[-1]]; rr(cx,(xa-R-9)*Z,(80-R-9)*Z,(xb-xa+2*R+18)*Z,(2*R+18)*Z,(R+9)*Z); cx.set_source_rgba(.05,.08,.22,.78); cx.fill_preserve(); br=math.exp(-u_*2.4); cx.set_source_rgb(1,.80+.2*br,.26+.7*br); cx.set_line_width((3+5*br)*Z); cx.stroke()
    for i,c in enumerate(LAT): e=entra(u-.03*i-.1); (disco_(cx,c,(x0+X[i])*Z,80*Z-30*Z*(1-min(1,e)),R*Z*max(.05,e)) if e>.05 else None)
    cx.restore()
# ---- objetos de cada escena
def palomita(cx,x,y,r,a,sd,al=1.):
    if r<.3: return
    q=np.random.RandomState(sd); cx.save(); cx.translate(x,y); cx.rotate(a); cx.scale(r,r)
    P=[(math.cos(k*1.257+q.random()*.5)*.55,math.sin(k*1.257+q.random()*.5)*.5,.42+.18*q.random()) for k in range(5)]+[(0,0,.6)]
    for o in(1,0):
        for (a_,b_,c_) in P: cx.arc(a_,b_,c_+(.10 if o else 0),0,7); (cx.set_source_rgba(.42,.24,.06,al) if o else cx.set_source(rg(a_-.12,b_-.16,0,c_*1.25,(0,1,1,.97,al),(.65,1,.95,.78,al),(1,.96,.80,.48,al)))); cx.fill()
    cx.arc(.1,.12,.13,0,7); cx.set_source_rgba(.85,.52,.12,.8*al); cx.fill(); cx.restore()
def cubo(cx,x,y,s,u,t):
    if s<.02: return
    z=entra(u)
    if z<=.03: return
    cx.save(); cx.translate(x,y); cx.scale(s*Z*z,s*Z*z); cx.rotate(.05*math.sin(t*2.2)); cx.set_line_join(ca.LINE_JOIN_ROUND)
    for i in range(26): q=np.random.RandomState(i); a=(i%9-4)*22+q.random()*8; b=-118-(i//9)*22-14*math.cos((i%9-4)/4*1.5)-4*abs(math.sin(t*3+i)); palomita(cx,a*(1-.10*(i//9)),b,19+4*q.random(),i*1.3,i)
    def cu(): cx.move_to(-100,-112); cx.line_to(100,-112); cx.line_to(76,96); cx.curve_to(40,108,-40,108,-76,96); cx.close_path()
    cu(); cx.set_source_rgb(1,1,1); cx.fill(); cx.save(); cu(); cx.clip()
    for k in range(-3,4,1):
        if k%2: continue
        f=lambda e:(-100+200*(k+3+e)/7,-112),
        a0,a1=(k+3)/7,(k+4)/7; cx.move_to(-100+200*a0,-114); cx.line_to(-100+200*a1,-114); cx.line_to(-76+152*a1,112); cx.line_to(-76+152*a0,112); cx.close_path(); cx.set_source_rgb(.88,.14,.18); cx.fill()
    cx.rectangle(-110,-114,220,230); cx.set_source(lg(-100,0,100,0,(0,0,0,.05,.22),(.25,1,1,1,.16),(.6,0,0,0,0),(1,0,0,.05,.34))); cx.fill(); cx.restore(); cu(); cx.set_source_rgb(*INK); cx.set_line_width(7); cx.stroke()
    for k in range(9): palomita(cx,-92+k*23,-114-3*abs(math.sin(t*4+k)),15,k*2.,40+k)
    cx.restore()
def lluvia(cx,t,u,n,sd,x,y,R=900):
    r=np.random.RandomState(sd)
    for i in range(n):
        d=r.random()*.35; a=-math.pi/2+(r.random()-.5)*2.6; v=(500+900*r.random())*Z*R/900; q=u-d; e=11+13*r.random(); k=r.random()*6
        if 0<q<2.6: palomita(cx,x+math.cos(a)*v*q*.8,y+math.sin(a)*v*q+720*Z*q*q,e*Z,k+q*6,i,cl((2.6-q)*3))
def volcancito(): pass
def casa_flot(cx,x,y,s,u,t):
    z=entra(u)
    if z<=.03: return
    cx.save(); cx.translate(x,y+5*Z*math.sin(t*2)); cx.scale(s*Z*z,s*Z*z); cx.rotate(.018*math.sin(t*1.7)); cx.set_line_join(ca.LINE_JOIN_ROUND)
    for i in range(3): cx.save(); cx.scale(1,.26); cx.arc(0,190,150+((t*50+i*36)%108),0,7); cx.restore(); cx.set_source_rgba(1,1,1,.5*(1-((t*50+i*36)%108)/108)); cx.set_line_width(4); cx.stroke()
    def bl(a,b,w,h,c,n): cx.rectangle(a,b-h,w,h); cx.set_source(lg(a,0,a+w,0,(0,*[min(1,v*1.15) for v in c]),(1,*[v*.72 for v in c]))); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(4); cx.stroke(); [ (cx.rectangle(a+w*(.18+.36*(j%2)),b-h+10+18*(j//2),w*.22,9),cx.set_source_rgb(*((1,.92,.55) if (j*7+int(a))%3 else (.45,.65,.85))),cx.fill()) for j in range(n)]
    for a,b,w,h,c,n in((-104,20,38,74,(.95,.62,.45),6),(-62,20,34,116,(.55,.75,.95),10),(-24,20,40,150,(.98,.86,.55),14),(20,20,34,98,(.80,.62,.92),8),(58,20,42,66,(.60,.86,.70),6)): bl(a,b,w,h,c,n)
    cx.move_to(-6,-130); cx.line_to(0,-196); cx.line_to(6,-130); cx.close_path(); cx.set_source_rgb(.97,.97,1); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(4); cx.stroke()
    cx.move_to(-134,14); cx.line_to(134,14); cx.line_to(108,56); cx.line_to(-108,56); cx.close_path(); cx.set_source(lg(0,14,0,56,(0,.80,.52,.28),(1,.52,.30,.14))); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(5); cx.stroke()
    for k in range(-3,4): cx.arc(k*34,42,9,0,7); cx.set_source_rgb(.16,.16,.22); cx.fill()
    if u>1.7: # la parrilla
        e=entra(u-1.7); cx.save(); cx.translate(118,14); cx.scale(e,e); cx.rectangle(-24,-34,48,20); cx.set_source_rgb(.22,.22,.28); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(4); cx.stroke(); cx.rectangle(-22,-38,44,5); cx.set_source_rgb(1,.45,.12); cx.fill(); [(cx.save(),cx.translate(j*14,-42),cx.scale(7,4),cx.arc(0,0,1,0,7),cx.restore(),cx.set_source_rgb(.62,.22,.14),cx.fill()) for j in(-1,0,1)]
        for j in range(4): q=(t*.55+j*.25)%1; cx.arc(math.sin(q*6+j)*12,-50-q*90,7+16*q,0,7); cx.set_source_rgba(.95,.95,.97,.55*(1-q)); cx.fill()
        cx.restore()
    cx.restore()
def cascada(cx,x,y,s,u,t):
    z=entra(u)
    if z<=.03: return
    cx.save(); cx.translate(x,y); cx.scale(s*Z*z,s*Z*z); cx.set_line_join(ca.LINE_JOIN_ROUND)
    def r(): cx.move_to(-92,40); cx.line_to(-84,-118); cx.curve_to(-50,-140,44,-140,82,-116); cx.line_to(92,40); cx.close_path()
    r(); cx.set_source(lg(-90,0,90,0,(0,.72,.46,.32),(.5,.58,.35,.24),(1,.36,.20,.16))); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(5); cx.stroke(); cx.move_to(-88,-112); cx.curve_to(-50,-146,44,-146,86,-110); cx.curve_to(50,-96,-40,-94,-88,-112); cx.set_source_rgb(.25,.66,.30); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(4); cx.stroke()
    for k in range(4): cx.move_to(-70+k*46,-92); cx.line_to(-66+k*44,26); cx.set_source_rgba(.2,.1,.08,.35); cx.set_line_width(4); cx.stroke()
    cx.rectangle(-17,-112,34,152); cx.set_source(lg(-17,0,17,0,(0,.70,.90,1),(.5,1,1,1),(1,.62,.85,1))); cx.fill(); cx.set_dash([22,14],-t*170); [ (cx.move_to(j*9,-110),cx.line_to(j*9,36),cx.set_source_rgba(.35,.68,.95,.75),cx.set_line_width(3.4),cx.stroke()) for j in(-1,0,1)]; cx.set_dash([])
    for j in range(9): q=(t*1.1+j*.11)%1; cx.arc(math.sin(j*2.1)*46*(.4+q),44-10*q,(9+15*q),0,7); cx.set_source_rgba(1,1,1,.62*(1-q)); cx.fill()
    cx.restore()
def ola(cx,x,y,s,f,a):
    cx.save(); cx.translate(x,y); cx.scale(s*Z,s*Z*(.55+.45*math.sin(math.pi*f))); cx.move_to(-90,30); cx.curve_to(-60,-20,-30,-66,22,-64); cx.curve_to(66,-62,72,-20,42,-14); cx.curve_to(54,-36,26,-48,8,-30); cx.curve_to(-12,-8,10,22,90,30); cx.close_path(); cx.set_source(lg(0,-64,0,30,(0,.62,.90,1,a),(1,.07,.42,.86,a))); cx.fill_preserve(); cx.set_source_rgba(.02,.13,.40,a); cx.set_line_width(5); cx.stroke(); cx.move_to(-62,-6); cx.curve_to(-40,-44,-12,-60,24,-58); cx.set_source_rgba(1,1,1,.95*a); cx.set_line_width(7); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.stroke(); cx.restore()
def mazorca(cx,x,y,s,u,t):
    z=entra(u)
    if z<=.03: return
    cx.save(); cx.translate(x,y); cx.scale(s*Z*z,s*Z*z); cx.rotate(.22+.05*math.sin(t*2))
    for i in range(14): a=i/14*6.283+t*.3; cx.move_to(0,0); cx.line_to(210*math.cos(a-.09),210*math.sin(a-.09)); cx.line_to(210*math.cos(a+.09),210*math.sin(a+.09)); cx.set_source(rg(0,0,30,210,(0,1,.88,.35,.55),(1,1,.88,.35,0))); cx.fill()
    def m(): cx.move_to(0,-142); cx.curve_to(52,-110,52,46,30,96); cx.line_to(-30,96); cx.curve_to(-52,46,-52,-110,0,-142); cx.close_path()
    m(); cx.set_source_rgb(.93,.62,.08); cx.fill(); cx.save(); m(); cx.clip()
    for j in range(17):
        for k in range(-3,4): X,Y=k*14+(7 if j%2 else 0),-134+j*14.5; cx.save(); cx.translate(X,Y); cx.scale(7.4,6.8); cx.arc(0,0,1,0,7); cx.restore(); cx.set_source(rg(X-2,Y-2,0,9,(0,1,.96,.55),(1,.99,.74,.14))); cx.fill()
    cx.rectangle(-60,-150,120,260); cx.set_source(lg(-50,0,50,0,(0,1,1,1,.12),(.6,0,0,0,0),(1,.4,.15,0,.40))); cx.fill(); cx.restore(); m(); cx.set_source_rgb(*INK); cx.set_line_width(6); cx.stroke()
    for k in(-1,1): cx.move_to(0,132); cx.curve_to(k*30,120,k*74,30,k*56,-44); cx.curve_to(k*34,0,k*14,44,0,70); cx.close_path(); cx.set_source(lg(0,-40,0,130,(0,.52,.84,.32),(1,.16,.52,.20))); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(6); cx.stroke()
    cx.restore()
def corcho(cx,x,y,s,u,t,sal=0):
    z=entra(u)*(1-sal)
    if z<=.03: return
    cx.save(); cx.translate(x,y-130*Z*sal); cx.scale(s*Z*z,s*Z*z); cx.rotate(-.10+.03*math.sin(t*3)); cx.set_line_join(ca.LINE_JOIN_ROUND); cx.save(); cx.scale(1,.35); cx.arc(8,210,92,0,7); cx.restore(); cx.set_source_rgba(0,.02,.03,.35); cx.fill()
    def c(): cx.move_to(-66,-70); cx.line_to(-52,62); cx.curve_to(-40,84,40,84,52,62); cx.line_to(66,-70); cx.close_path()
    c(); cx.set_source(lg(-66,0,66,0,(0,.90,.70,.46),(.4,.84,.62,.38),(1,.55,.36,.19))); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(6); cx.stroke(); r=np.random.RandomState(8)
    for i in range(24): X,Y=(r.random()-.5)*100,-52+r.random()*112; cx.save(); cx.translate(X,Y); cx.scale(2+5*r.random(),2+2*r.random()); cx.arc(0,0,1,0,7); cx.restore(); cx.set_source_rgba(.40,.24,.10,.6); cx.fill()
    cx.save(); cx.translate(0,-70); cx.scale(66,21); cx.arc(0,0,1,0,7); cx.restore(); cx.set_source_rgb(.96,.80,.56); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(6); cx.stroke(); cx.restore()
def arbolito(cx,x,y,s,i,t):
    cx.save(); cx.translate(x,y); cx.scale(s*Z,s*Z); cx.rotate(.05*math.sin(t*2+i)); cx.rectangle(-4,-8,8,24); cx.set_source_rgb(.40,.24,.12); cx.fill()
    for a,b,r in((-13,-20,15),(13,-20,15),(0,-34,18)): cx.arc(a,b,r+2.5,0,7); cx.set_source_rgb(.02,.16,.08); cx.fill()
    for a,b,r in((-13,-20,15),(13,-20,15),(0,-34,18)): cx.arc(a,b,r,0,7); cx.set_source(rg(a-4,b-5,0,r*1.2,(0,.46,.84,.34),(1,.08,.46,.20))); cx.fill()
    cx.restore()
def carretera(cx,cam,pts,u,t,w=30):
    X=v3(np.array([p[0] for p in pts]),np.array([p[1] for p in pts])); s=np.linspace(0,len(pts)-1,120); X=np.stack([np.interp(s,range(len(pts)),X[:,k]) for k in range(3)],1); k=np.ones(23)/23; X=np.stack([np.convolve(np.pad(X[:,j],11,'edge'),k,'valid') for j in range(3)],1); X/=np.linalg.norm(X,axis=1,keepdims=True); p,v=cam.pr(X*(1+E.ex*altX(X)+.0004)[:,None]); n=max(2,int(119*cl(u))+1); p=p[:n]; cx.save(); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.set_line_join(ca.LINE_JOIN_ROUND)
    linea(cx,p+[3*Z,7*Z],w*1.35*Z,(0,0,.04,.35)); linea(cx,p,w*1.30*Z,(.95,.93,.86,1)); linea(cx,p,w*Z,(.20,.21,.28,1)); cx.set_dash([15*Z,14*Z]); linea(cx,p,w*.12*Z,(1,.85,.25,1)); cx.set_dash([]); cx.restore(); return p
def bus(cx,x,y,a,s,col=(.98,.72,.12)):
    fl=-1 if math.cos(a)<0 else 1; cx.save(); cx.translate(x,y); cx.scale(s*Z*fl,s*Z); cx.set_line_join(ca.LINE_JOIN_ROUND); rr(cx,-54,-50,108,42,9); cx.set_source(lg(0,-50,0,-8,(0,*[min(1,v+.12) for v in col]),(1,*[v*.82 for v in col]))); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(4.5); cx.stroke(); cx.rectangle(-54,-24,108,6); cx.set_source_rgb(.12,.45,.85); cx.fill()
    for i in range(5): rr(cx,-46+i*19,-44,15,15,3); cx.set_source(lg(0,-44,0,-29,(0,.85,.96,1),(1,.45,.72,.92))); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(2.5); cx.stroke()
    for i in(-30,30): cx.arc(i,-7,10,0,7); cx.set_source_rgb(.10,.10,.15); cx.fill(); cx.arc(i,-7,4.5,0,7); cx.set_source_rgb(.8,.82,.88); cx.fill()
    cx.restore()
def puente(cx,c2,cam,A,B,u,t,d):
    a,_=P1(cam,*A,.0006); b,_=P1(cam,*B,.0006); a,b=np.array(a),np.array(b); n=60; s=np.linspace(0,1,n); L_=np.linalg.norm(b-a); dk=a+(b-a)*s[:,None]; dk[:,1]-=.045*L_*4*s*(1-s); k=max(2,int(cl(u/1.1)*n)); p=dk[:k]; cx.save(); cx.set_line_cap(ca.LINE_CAP_ROUND); h=.24*L_; linea(cx,p+[8*Z,26*Z],12*Z,(0,.03,.12,.30))
    tw=[i for i in(int(n*.25),int(n*.75)) if i<k]; col=(.93,.25,.20)
    for i in tw: q=eo((u-1.1*i/n)/.3); X,Y=dk[i]; [linea(cx,[(X+o*Z,Y+.10*L_*q),(X+o*Z,Y-h*q)],13*Z,(*INK,1)) or linea(cx,[(X+o*Z,Y+.10*L_*q),(X+o*Z,Y-h*q)],7.5*Z,(*col,1)) for o in(-9,9)]; [linea(cx,[(X-9*Z,Y-h*q*f),(X+9*Z,Y-h*q*f)],6*Z,(*col,1)) for f in(.95,.55,.2)]
    linea(cx,p,20*Z,(*INK,1)); linea(cx,p,13*Z,(.72,.74,.82,1)); cx.set_dash([10*Z,10*Z]); linea(cx,p,2.4*Z,(1,1,1,.95)); cx.set_dash([])
    if u>.95:
        q=eo((u-.95)/.35); T_=[dk[0],dk[int(n*.25)]-[0,h],dk[int(n*.75)]-[0,h],dk[-1]]
        for i in range(3):
            g=np.linspace(0,1,24)[:,None]; c=T_[i]*(1-g)+T_[i+1]*g; c[:,1]+=(4*g*(1-g))[:,0]*h*(.78 if i==1 else .18); c=c[:max(2,int(24*q))]; linea(cx,c,6.5*Z,(*INK,1)); linea(cx,c,3.4*Z,(1,.55,.45,1))
            for j in range(2,len(c)-2,3): f=np.interp(c[j][0],dk[:,0] if dk[-1,0]>dk[0,0] else dk[::-1,0],dk[:,1] if dk[-1,0]>dk[0,0] else dk[::-1,1]); linea(cx,[c[j],(c[j][0],f)],1.8*Z,(1,.85,.8,.85))
    if u>1.7: q=cl((u-1.7)/2.2); i=int(q*(n-1)); d_=dk[min(n-1,i+1)]-dk[max(0,i-1)]; bus(c2,dk[i][0],dk[i][1]-4*Z,0,1.35) if q<1 else None
    cx.restore()
def copa(cx,x,y,s,u,t):
    z=entra(u)
    if z<=.03: return
    cx.save(); cx.translate(x,y); cx.scale(s*Z*z,s*Z*z); cx.set_line_join(ca.LINE_JOIN_ROUND); g=lg(-34,0,34,0,(0,1,.93,.55),(.4,1,.80,.24),(1,.80,.46,.06))
    for k in(-1,1): cx.move_to(k*26,-58); cx.curve_to(k*62,-60,k*56,-16,k*16,-16); cx.set_source_rgb(*INK); cx.set_line_width(14); cx.stroke_preserve(); cx.set_source_rgb(.96,.70,.16); cx.set_line_width(7); cx.stroke()
    cx.move_to(-34,-70); cx.line_to(34,-70); cx.curve_to(32,-22,18,-6,7,-2); cx.line_to(8,16); cx.line_to(24,28); cx.line_to(-24,28); cx.line_to(-8,16); cx.line_to(-7,-2); cx.curve_to(-18,-6,-32,-22,-34,-70); cx.close_path(); cx.set_source(g); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(5); cx.stroke(); cx.rectangle(-28,28,56,16); cx.set_source_rgb(.16,.40,.26); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.stroke(); cx.move_to(-22,-60); cx.curve_to(-20,-36,-14,-22,-8,-14); cx.set_source_rgba(1,1,1,.8); cx.set_line_width(5); cx.stroke()
    for i in range(10): q=13 if i%2==0 else 5.5; a=-math.pi/2+i*math.pi/5; (cx.move_to if i==0 else cx.line_to)(q*math.cos(a),-44+q*math.sin(a))
    cx.close_path(); cx.set_source_rgb(1,1,1); cx.fill(); cx.restore()
def tarjeta(cx,u,d,a1,a2,y=250,tag=None,x=W/2/Z):
    """cartel central con sello"""
    z=entra(u,d)
    if z<=.03: return
    w=max(ancho(a1,40),ancho(a2,62))+110; h=168; cx.save(); cx.translate(x*Z,y*Z); cx.scale(z,z); caja(cx,-w/2*Z,-h/2*Z,w*Z,h*Z,26); traza(cx,a1,-ancho(a1,40*Z)/2,-22*Z,40*Z); cx.set_source_rgb(1,.80,.26); cx.fill(); traza(cx,a2,-ancho(a2,62*Z)/2,46*Z,62*Z); cx.set_source_rgb(1,1,1); cx.fill()
    if tag and u>.45:
        q=1+1.4*max(0,1-(u-.45)/.14); a=cl((u-.45)/.10); cx.save(); cx.translate(w/2*Z-34*Z,-h/2*Z+4*Z); cx.rotate(.16); cx.scale(q,q); wt=ancho(tag,30*Z)+34*Z; rr(cx,-wt/2,-25*Z,wt,50*Z,10*Z); cx.set_source_rgba(.86,.12,.16,a); cx.fill_preserve(); cx.set_source_rgba(1,1,1,a); cx.set_line_width(3.4*Z); cx.stroke(); traza(cx,tag,-wt/2+17*Z,11*Z,30*Z); cx.set_source_rgba(1,1,1,a); cx.fill(); cx.restore()
    cx.restore()
def barras(cx,F,u,d,tit,R,fmt,t):
    """panel de barras: R=[(bandera,nombre,valor)]"""
    a=ss(u/.3)*sale(u,d,.25)
    if a<=0: return
    x,y,w,h=96*Z,250*Z,800*Z,(112+len(R)*108)*Z; cx.save(); cx.translate(-140*Z*(1-a),0); caja(cx,x,y,w,h,28,a=a); traza(cx,tit,x+36*Z,y+66*Z,42*Z); cx.set_source_rgba(1,.80,.26,a); cx.fill(); M=max(r[2] for r in R)
    for i,(c,n,v) in enumerate(R):
        q=u-.25-i*.16; e=eo(q/.75); Y=y+(104+i*108)*Z; 
        if q<=0: continue
        disco_(cx,c,x+66*Z,Y+44*Z,34*Z*min(1,entra(q))) ; B=(w-300*Z)*v/M*e+20*Z; z=c=='Z'; rr(cx,x+122*Z,Y+44*Z,B,34*Z,12*Z); cx.set_source(lg(x,0,x+w,0,(0,*((1,.80,.22) if z else (.30,.55,.95)),a),(1,*((1,.50,.12) if z else (.45,.80,1)),a))); cx.fill_preserve(); cx.set_source_rgba(1,1,1,.85*a); cx.set_line_width(2.4*Z); cx.stroke(); traza(cx,n,x+122*Z,Y+32*Z,32*Z); cx.set_source_rgba(1,1,1,a); cx.fill(); traza(cx,fmt(v*e),x+134*Z+B,Y+73*Z,34*Z); cx.set_source_rgba(1,.90,.55,a); cx.fill()
    cx.restore()
_BF={}
def tela(F,u,d,t):
    """bandera ondeando en su mástil, con estrellas que se encienden"""
    z=entra(u,d)
    if z<=.03: return
    if 'f' not in _BF:
        import banderas as b; S=ca.ImageSurface(ca.FORMAT_ARGB32,900,560); cx=ca.Context(S); b.rayos(cx,450,280,1200,['ve','am','az','bl','ro','ce'],36); b.disco(cx,450,280,176,'mar'); b.sol(cx,450,280,54); S.flush(); _BF['f']=np.frombuffer(S.get_data(),np.uint8).reshape(560,900,4).copy()
    b=_BF['f'].copy(); S=ca.ImageSurface.create_for_data(bytearray(b.tobytes()),ca.FORMAT_ARGB32,900,560); cx=ca.Context(S); import banderas as bb
    for i in range(20):
        e=entra(u-.45-i*.085)
        if e>.05: a=i/20*6.283-1.57; bb.est(cx,450+138*math.cos(a),280+138*math.sin(a),19*e,'bl')
    S.flush(); b=np.frombuffer(S.get_data(),np.uint8).reshape(560,900,4); w,h=int(800*Z*z),int(498*Z*z); g=np.arange(w,dtype=np.float32)/w; yy_=np.arange(h+60,dtype=np.float32); A_=26*Z*z; of=A_*(np.sin(g*7.5-t*5)*g**.6); mx=np.tile(g*899,(h+60,1)).astype(np.float32); my=((yy_[:,None]-30-of[None])/h*559).astype(np.float32); o=cv2.remap(b,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0); sh=(1+.24*np.cos(g*7.5-t*5)*g**.4)[None,:,None]; o[...,:3]=np.minimum(np.clip(o[...,:3]*sh,0,255),o[...,3:]).astype(np.uint8); X,Y=130*Z,545*Z
    s,cx=lienzo(); linea(cx,[(X-8*Z,Y-300*Z*z),(X-8*Z,Y+520*Z)],24*Z,(*INK,1)); linea(cx,[(X-8*Z,Y-300*Z*z),(X-8*Z,Y+520*Z)],15*Z,(.82,.84,.90,1)); linea(cx,[(X-12*Z,Y-300*Z*z),(X-12*Z,Y+520*Z)],4*Z,(1,1,1,.9)); cx.arc(X-8*Z,Y-306*Z*z,19*Z,0,7); cx.set_source_rgb(1,.80,.25); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(4*Z); cx.stroke(); mezcla(F,s); sb=o.copy(); sb[...,:3]=0; pon(F,sb,X+w/2+12*Z,Y+18*Z,1.,.30); pon(F,o,X+w/2,Y)
_ct=cartel
def cartel(cx,px,py,x,y,*a,**k): _ct(cx,px,py,cl(x,300*Z,W-300*Z),cl(y,215*Z,800*Z),*a,**k)
def subt(F,t,A):
    v=[l for l in LI if l['t']-.04<=t<l['t']+l['d']+.16 and l['q']!='x']
    if not v: return
    l=v[-1]; 
    if t>=ROT-3 and l.get('pal') and l['t']>TZ: return
    i=LI.index(l); fin=min(l['t']+l['d']+.16,LI[i+1]['t']-.03 if i+1<len(LI) else 1e9); 
    if t>=fin or i==len(LI)-1: return
    w=l.get('t2',l['s']).split(); d=l['d']; o=VO.get(str(l['i'])); tw=o['w'] if o and len(o['w'])==len(w) else [d*sum(len(x)+1 for x in w[:k])/sum(len(x)+1 for x in w) for k in range(len(w))]; cor=[0]
    for k in range(1,len(w)):
        if sum(len(x)+1 for x in w[cor[-1]:k+1])>31 or (k-cor[-1]>=2 and w[k-1][-1] in '!?.…:' and sum(len(x)+1 for x in w[k:])>6 and sum(len(x)+1 for x in w[cor[-1]:k])>12): cor.append(k)
    cor.append(len(w)); u=t-l['t']; j=max(0,bisect.bisect_right([tw[c] for c in cor[:-1]],u+.06)-1); a,b=cor[j],cor[j+1]; ws=w[a:b]; tam=60; sp=16*Z; L_=[ancho(x,tam*Z) for x in ws]; q=l['q'] in P_; tot=sum(L_)+sp*(len(ws)-1)+(92*Z if q else 0); x=W/2-tot/2; al=min(1,(fin-t)/.08); ini=u-tw[a]+.06; dy=12*(1-eo(ini/.14))*Z
    if q: S,cx=lienzo(); disco_(cx,l['q'],x+34*Z,978*Z+dy,33*Z*(1+.10*boca(l['q'],t,A)[0])); mezcla(F,S); x+=92*Z
    for k,(s,m) in enumerate(zip(ws,L_)): z=u-tw[a+k]+.03; pon(F,rot(s,tam,'gris' if z<0 else 'oro' if (z<(tw[a+k+1]-tw[a+k] if a+k+1<len(w) else 9)) and not q else 'blanco'),x+m/2,972*Z+dy,(1+.10*math.exp(-z*11)*math.cos(z*16) if z>0 else 1.),al); x+=m+sp
EXTRA=dict(GT='POPOROPOS',PY='PORORÓ',EC='CANGUIL',BO='PIPOCAS',CU='ROSITAS',PA='MILLO',DO='COCALECA')
def palabras(F,cam,t):
    H0=[l for l in LI if l.get('pal') and l['t']<20]; fin=[l for l in LI if l['q']=='N'][1]['t']; L_=[(l['q'],l['pal'],l['t']-.03,fin,62) for l in H0]+[(c,p,H0[-1]['t']+.55+k*.17,fin,44) for k,(c,p) in enumerate(EXTRA.items())]+[(l['q'],l['pal'],l['t'],ROT+1.0,66) for l in LI if l.get('pal') and l['t']>TZ]
    for i,(c,p,a,b,s) in enumerate(L_):
        u=t-a
        if 0<u<b-a:
            X,v=cam.p1(v3(*P_[c][:2])*1.02); r=rad(P_[c][2])*cam.px; dx={'MX':-250,'AR':205,'CL':-190,'PE':-230,'EC':-250,'CO':-150,'VE':200,'BR':140,'BO':0,'PY':170,'PA':-215,'CU':60,'GT':-190,'DO':190}.get(c,0); dy={'MX':10,'PE':10,'EC':0,'CL':20,'AR':-10,'PY':20,'PA':62,'GT':20,'DO':0,'VE':-10,'CO':-70,'BO':-60}.get(c,-1.0*r/Z-34); pon(F,rot(p,s,'oro' if i%2 else 'blanco'),cl(X[0]+dx*Z,190*Z,W-190*Z),max(200*Z if t>TZ else 60*Z,X[1]+dy*Z),entra(u,b-a)*(1+.03*math.sin(t*6+i)),1,.05*math.sin(t*5+i*2))
def eventos(F,cx,c2,cam,t,al,D_,j,ru):
    g=ev('ciudad',t,5.2)
    if g: X,_=P1(cam,-57.0,-35.2); casa_flot(cx,X[0],X[1],1.3,g[0]-1.3,t) if g[0]<g[1]-.25 else None
    g=ev('salto',t,1.2)
    if g and g[0]>2.4: X,v=P1(cam,-62.53,5.0); cascada(c2,X[0],X[1],.95*cl((g[1]-g[0])/.2),g[0]-2.5,t); cartel(c2,X[0]+40*Z,X[1]-60*Z,X[0]+330*Z,X[1]-170*Z,g[0]-2.8,'SALTO ÁNGEL','979 m','VE',g[1]-2.8)
    g=ev('olas',t,3.0)
    if g:
        for i in range(9): f=(t*.55+i*.31)%1; X,_=P1(cam,-77.4+i%3*.9+.95*(i//3)-2.6*(1-f)+(i//3)*.8,-12.6-1.55*(i//3)-.55*(i%3)); ola(cx,X[0],X[1],.62+.2*(i%3==1),f,math.sin(math.pi*f)*ss(g[0]/.3)*sale(g[0],g[1]))
    g=ev('costa',t,.3)
    if g and g[0]>3.0: 
        a=[p for p in _COS]; u=g[0]-3.0; p,v=cam.pr(v3(np.array([z[0] for z in a]),np.array([z[1] for z in a]))*1.0045); dorada(c2,p[:max(3,int(len(p)*eo(u/1.3)))],sale(g[0],g[1]),t,1.1); numero(F,u,4000,380,640,110,'oro',suf='',dur=1.0,d=g[1]-3.0) if 0 else None
    g=ev('hist',t,.12)
    if g: tarjeta(c2,g[0]-.35,g[1]-.35,g[2][0],g[2][1],262,'ES REAL')
    g=ev('cartel',t,1.3)
    if g: tarjeta(c2,g[0]-.2,g[1]-.2,g[2][0],g[2][1],262,'APROBADO')
    if cam.al<.45 and abs(cam.lo+69.5)<6 and abs(cam.la+16)<5 and t<EV['olas'][0][0]:
        q_=[(-70.02,-15.28),(-69.75,-15.25),(-69.45,-15.5),(-69.2,-15.8),(-68.85,-16.05),(-68.62,-16.35),(-68.75,-16.58),(-69.05,-16.45),(-69.2,-16.2),(-69.5,-16.22),(-69.75,-15.95),(-70.05,-15.85),(-70.0,-15.6)]; X_=np.array([P1(cam,*z)[0] for z in q_]); n_=len(X_); al_=ss((.45-cam.al)/.2); cx.new_path(); cx.move_to(*((X_[-1]+X_[0])/2))
        for i in range(n_): A_,B_=X_[i],(X_[i]+X_[(i+1)%n_])/2; C_=(X_[i-1]+X_[i])/2; cx.curve_to(*(C_+(A_-C_)*2/3),*(B_+(A_-B_)*2/3),*B_)
        cx.close_path(); cx.set_source_rgba(.25,.56,.82,al_); cx.fill_preserve(); cx.set_source_rgba(.75,.94,1,.8*al_); cx.set_line_width(9*Z); cx.stroke_preserve(); cx.set_source_rgba(*O,al_); cx.set_line_width(3.4*Z); cx.stroke()
        for i,(lo,la) in enumerate(((-69.75,-15.6),(-69.4,-15.85),(-69.0,-16.2),(-69.6,-15.95))): p_,_=P1(cam,lo,la); w_=(16+5*math.sin(t*1.6+i*2))*Z; cx.move_to(p_[0]-w_,p_[1]); cx.curve_to(p_[0]-w_*.6,p_[1]-7*Z,p_[0]-w_*.3,p_[1]-7*Z,*p_); cx.curve_to(p_[0]+w_*.3,p_[1]-7*Z,p_[0]+w_*.6,p_[1]-7*Z,p_[0]+w_,p_[1]); cx.set_source_rgba(1,1,1,.6*al_); cx.set_line_width(3.4*Z); cx.stroke()
    if CK[bisect.bisect_right(CT,t)-1]['s']==ESP['titicaca']: X,v=P1(cam,-69.4,-15.8); u=t-CK[bisect.bisect_right(CT,t)-1]['t']-1.2; cartel(c2,*X,X[0]+390*Z,X[1]-190*Z,u,'LAGO TITICACA','3.812 m de altitud','PE') if u>0 else None
    g=ev('pr',t,1.2)
    if g and g[0]>.9: X,v=P1(cam,-66.45,18.22); chincheta(c2,*X,g[0]-.9,'PR',1.15,(.93,.24,.26),g[1]-.9); onda(cx,*X,g[0]-1.1,120); texto(F,g[0]-1.3,'SILLA DE HONOR',X[0]/Z,X[1]/Z+58,48,'oro',g[1]-1.3)
    g=ev('cuba_va',t,2.6)
    if g:
        s=D_.get('CU')
        if s and g[0]<3.2: X=v3(-81.5,22.6); X=s['Rm']@X if s.get('Rm') is not None else X; o,_=cam.p1(X); [ (cx.arc(o[0]-(20+i*26+(t*60)%26)*Z,o[1]+math.sin(i*1.7+t*6)*16*Z,(7+i*3.4)*Z,0,7),cx.set_source_rgba(1,1,1,.55*(1-i/9)*ss(g[0]/.3)*(1-ss((g[0]-2.8)/.4))),cx.fill()) for i in range(9)]
    g=ev('maiz',t,.9)
    if g: X,v=P1(cam,-97.5,18.4); mazorca(c2,W/2+560*Z,500*Z,1.35*cl((g[1]-g[0])/.2),g[0]-.3,t); texto(F,g[0]-1.2,'9.000 AÑOS',W/2/Z+560,715,58,'oro',g[1]-1.2)
    g=ev('puente',t,4.2)
    if g: puente(cx,c2,cam,(-87.0,21.35),(-84.75,21.85),g[0]-.35,t,g[1]) if g[0]>.35 else None
    g=ev('gomon',t,.2)
    if g: u=g[0]-.35; goma(c2,W/2+(620*(1-eo(u/.5)))*Z,430*Z-26*Z*abs(math.sin(u*5))*math.exp(-u*2),-.32+.05*math.sin(t*3),3.3*entra(u,g[1]-.35),0) if u>0 else None
    # Darién
    t0=EV['tapon'][0][0]; t1=EV['carretera'][0][0]; fd=[l for l in FU if l['fus']=='H1'][0]['t']
    if t0-.3<t<fd-3.4:
        a=ss((t-t0+.3)/.3)
        if al<.6:
            r=np.random.RandomState(4); T_=sorted([(-78.05+1.25*r.random(),7.45+1.05*r.random()) for _ in range(46)],key=lambda z:-z[1]); d1=[(-79.5,9.02),(-78.9,9.12),(-78.4,8.85),(-78.0,8.45),(-77.72,8.16)]; d2=[(-76.73,8.09),(-76.66,7.6),(-76.4,7.2),(-75.9,6.8)]; carretera(cx,cam,d1,1,t); carretera(cx,cam,d2,1,t); u=t-t1
            for i,(lo,la) in enumerate(T_): X,v=P1(cam,lo,la); g_=eo((t-t0-.2-i*.02)/.3)*(1-.75*ss((u-.3-i*.012)/.3)*(abs(la-8.12)<.28)); arbolito(cx,*X,1.05*g_,i,t) if g_>.05 and v else None
            if u>.2: p=carretera(c2,cam,[(-77.72,8.16),(-77.4,8.22),(-77.05,8.05),(-76.73,8.09)],(u-.35)/1.2,t); chispas(c2,*p[-1],((u-.35)/1.2)%.33/.33,16,3,R=110) if .35<u<1.6 else None
            X,v=P1(cam,-77.35,8.05); corcho(c2,X[0],X[1]-36*Z,1.05,t-t0-1.5,t,ei((u-.1)/.4)); 
            if t0+2.6<t<t1: cartel(c2,X[0]+50*Z,X[1]-70*Z,X[0]+420*Z,X[1]-200*Z,t-t0-2.6,'TAPÓN DEL DARIÉN','unos 100 km sin carretera',None,t1-t0-2.6)
    # jefe final
    if j: u=j[0]; texto(F,u-.5,'BRASIL',W/2/Z,236,170,'rojo',j[1]-.5); texto(F,u-.75,'212,8 millones',W/2/Z,350,56,'blanco',j[1]-.75)
    g=[(a,n[0]) for a,b,n in EV['copas'] if t>=a]
    if g and t<EV['copas'][-1][1]+3.0:
        fn=EV['copas'][-1][1]+3.0; K_=[int(n) for a,n in g]; done='10' in [n for a,n in g]; i=0; col=['BR','AR','UY']
        for k,(a,n) in enumerate(g[:3]):
            for m_ in range(int(n)): fin_=1-ei((t-fn+.25)/.25); copa(c2,(W/2/Z-4.5*132+i*132)*Z,(292-16*math.exp(-max(0,t-a-m_*.07)*4)*abs(math.sin(max(0,t-a-m_*.07)*9)))*Z,.98*fin_,t-a-m_*.07,t); i+=1
            if t<g[-1][0] or not done: pass
        if done: texto(F,t-EV['copas'][-1][0]-.05,'10 COPAS DEL MUNDO',W/2/Z,412,66,'oro',fn-EV['copas'][-1][0]-.05)
    g=ev('ultima',t,.1)
    if g:
        n=(g[1]-.1); q=[g[1]-1.95,g[1]-1.25,g[1]-.55]; [texto(F,g[0]-q[i],str(3-i),W/2/Z,440,300,'oro',.62) for i in range(3)]
_COS=[(-70.4,-18.4),(-70.1,-20),(-70.2,-22),(-70.5,-24),(-70.6,-26),(-71.2,-28),(-71.4,-30),(-71.6,-32),(-71.8,-34),(-72.8,-36),(-73.4,-38),(-73.7,-40),(-74,-42),(-75,-44),(-75.4,-46),(-75.6,-48),(-75.4,-50),(-74.8,-52),(-72,-54)]
