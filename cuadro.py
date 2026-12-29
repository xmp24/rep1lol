VAT=np.array([(0,-.10),(.10,-.42),(.34,-.60),(.60,-.52),(.78,-.62),(.98,-.36),(1.0,-.02),(.86,.10),(.62,.06),(.58,.30),(.30,.36),(.20,.62),(-.12,.70),(-.40,.60),(-.52,.38),(-.80,.34),(-1.,.10),(-.92,-.22),(-.60,-.30),(-.42,-.52),(-.16,-.44)])
def lupa(cx,cam,t,S,L_,zz,rp_,cara_,b):
    """el Vaticano no se ve en el mapa: lupa con su silueta de verdad pintada con el alma que tenga dentro"""
    P,vv=cam.p1(v3(*CEN['VA']))
    if not vv or zz<.02: return None
    R=215*Z*zz; X,Y=P[0]-370*Z,P[1]+120*Z; ang=math.atan2(P[1]-Y,P[0]-X)
    cx.move_to(X+R*math.cos(ang+1.2),Y+R*math.sin(ang+1.2)); cx.line_to(*P); cx.line_to(X+R*math.cos(ang-1.2),Y+R*math.sin(ang-1.2)); cx.close_path(); cx.set_source_rgba(1,.92,.62,.34*zz); cx.fill()
    cx.arc(P[0],P[1],9*Z,0,7); cx.set_source_rgb(1,.84,.25); cx.fill_preserve(); cx.set_source_rgb(.1,.06,.05); cx.set_line_width(3.5*Z); cx.stroke()
    cx.arc(X+7*Z,Y+12*Z,R*1.06,0,7); cx.set_source_rgba(0,0,.05,.40); cx.fill(); cx.arc(X,Y,R,0,7); cx.set_source(rg(X,Y,0,R,(0,.80,.72,.58),(1,.56,.48,.38))); cx.fill()
    cx.save(); cx.arc(X,Y,R,0,7); cx.clip(); q=R*.84
    def sil(): cx.new_path(); [cx.line_to(X+a*q,Y+c*q) for a,c in VAT]; cx.close_path()
    cx.translate(0,7*Z); sil(); cx.set_source_rgba(.16,.10,.08,.6); cx.fill(); cx.translate(0,-7*Z); sil(); cx.save(); cx.clip()
    if S:
        f=oscura(S,600,int(round(L_*8))) if L_<.99 else _fl(S,600); h,w=f.shape[:2]; bb=np.dstack([f,np.full((h,w),255,np.uint8)]).copy(); im=ca.ImageSurface.create_for_data(bytearray(bb.tobytes()),ca.FORMAT_ARGB32,w,h); sc=max(2*q/w,1.34*q/h); cx.translate(X-w*sc/2,Y-h*sc/2); cx.scale(sc,sc); cx.set_source_surface(im); cx.paint()
    else: cx.set_source_rgb(.22,.25,.30); cx.paint()
    cx.restore(); sil(); cx.set_line_join(ca.LINE_JOIN_ROUND); cx.set_source_rgb(*((.10,.06,.05) if L_<.5 else (1,.92,.55))); cx.set_line_width(5*Z); cx.stroke(); cx.restore()
    cx.arc(X,Y,R,0,7); cx.set_source_rgb(.10,.06,.08); cx.set_line_width(19*Z); cx.stroke(); cx.arc(X,Y,R,0,7); cx.set_source(lg(X-R,Y-R,X+R,Y+R,(0,1,.93,.60),(.5,.93,.68,.20),(1,.70,.45,.10))); cx.set_line_width(12*Z); cx.stroke()
    if S and cara_: cara_en(cx,S,X,Y+4*Z,rp_*zz,t,gesto(S,t),b)
    return X,Y,R
def cara_en(cx,c,x,y,R,t,ex,b=(0,.5),alfa=1.):
    X=v3(*CEN.get(c,(0,0))); e=np.array([-X[1],X[0],0]); e/=np.linalg.norm(e); n=np.cross(X,e)
    class Q_: P=X*50
    Q_.pr=staticmethod(lambda Y:(np.stack([x+(np.asarray(Y)@e)*1000,y-(np.asarray(Y)@n)*1000],-1),None)); POS[c]=CEN.get(c,(0,0)); cara(cx,Q_,c,ex,mira(c,t),b[0],b[1],parp(c,t),dict(rpx=R),alfa,1+.03*math.sin(t*2.3)+.08*b[0],1.,.06)
def placa(cx,x,y,S,X,a,s=1.):
    """nombre del alma y, si esta fuera de casa, donde vive ahora"""
    if a<=.02: return
    n=NOM.get(S,S); t1=34*Z*s; fu=S!=X; t2=23*Z*s; m='IN '+NOM.get(X,X) if fu else ''; w=max(ancho(n,t1),ancho(m,t2) if fu else 0)+34*Z*s; h=(82 if fu else 50)*Z*s; x=cl(x,w/2+14*Z,W-w/2-14*Z); y=min(y,H-h-14*Z)
    cx.push_group(); rr(cx,x-w/2,y,w,h,14*Z*s); cx.set_source_rgba(.04,.06,.17,.86); cx.fill_preserve(); cx.set_source_rgba(1,.80,.26,.95) if fu else cx.set_source_rgba(1,1,1,.55); cx.set_line_width(2.6*Z); cx.stroke(); traza(cx,n,x-ancho(n,t1)/2,y+37*Z*s,t1); cx.set_source_rgb(1,1,1); cx.fill()
    if fu: traza(cx,m,x-ancho(m,t2)/2,y+68*Z*s,t2); cx.set_source_rgb(1,.80,.26); cx.fill()
    cx.pop_group_to_source(); cx.paint_with_alpha(a)
def bolita(cx,c,x,y,R):
    S=bola(c,256); cx.arc(x,y,R+3.5*Z,0,7); cx.set_source_rgb(1,1,1); cx.fill(); cx.save(); cx.translate(x-R,y-R); cx.scale(2*R/256,2*R/256); cx.set_source_surface(S); cx.get_source().set_filter(ca.FILTER_BEST); cx.paint(); cx.restore()
def rotulo_viaje(cx,m,t):
    """los nombres de los sitios no se mueven; las bolas (almas) cruzan de uno a otro"""
    T,d=m['t'],m['d']; u=(t-T)/d; k=back((t-T+.30)/.3)*(1-ss((t-T-d-.55)/.25))
    if t<T-.3 or k<=.01: return
    a,b=NOM[m['a']],NOM[m['b']]; tam=44*Z; wa,wb=ancho(a,tam),ancho(b,tam); R=44*Z; g=150*Z; w=wa+wb+4*R+g+150*Z; x0=W/2-w/2; y=H-150*Z+(1-k)*230*Z; caja(cx,x0,y-64*Z,w,128*Z,28)
    xa=x0+34*Z+R; xb=x0+w-34*Z-R; q=s5((u-.10)/.70); traza(cx,a,xa+R+20*Z,y+16*Z,tam); cx.set_source_rgb(1,1,1); cx.fill(); traza(cx,b,xb-R-20*Z-wb,y+16*Z,tam); cx.set_source_rgb(1,1,1); cx.fill(); mx=xa+R+20*Z+wa+(xb-R-20*Z-wb-(xa+R+20*Z+wa))/2; cx.set_line_cap(ca.LINE_CAP_ROUND); cx.set_line_join(ca.LINE_JOIN_ROUND)
    for s_,yy in((1,-15),(-1,15)):
        L_=48*Z; Y=y+yy*Z; cx.move_to(mx-s_*L_,Y); cx.line_to(mx+s_*L_,Y); cx.move_to(mx+s_*(L_-15*Z),Y-12*Z); cx.line_to(mx+s_*L_,Y); cx.line_to(mx+s_*(L_-15*Z),Y+12*Z); cx.set_source_rgb(1,.80,.26); cx.set_line_width(7.5*Z); cx.stroke()
    ar=math.sin(math.pi*q)*84*Z; bolita(cx,m['a'],xa+(xb-xa)*q,y-ar,R); bolita(cx,m['b'],xb+(xa-xb)*q,y+ar*.35,R)
def alma_pos(f,u,cam,cl_=.0):
    k=cl((u-.10)/(AT-.10)); e=k*k*(3-2*k); A,B=v3(*sitio(f['de'])),v3(*sitio(f['a'])); w=math.acos(cl(float(A@B),-1,1)); X=slerp(A,B,e); d_=np.cross(A,B); n_=np.linalg.norm(d_); d_=d_/n_ if n_>1e-6 else np.array([0,0,1.]); la=rad(5 if w>.5 else 9*w)*math.sin(math.pi*e); X=X*math.cos(la)-d_*math.sin(la); h=(.10+.16*min(1,w))*math.sin(math.pi*e)*min(1.4,cam.al); return X*(1+h),k,e
def alma(cx,cam,f,t,lup):
    u=(t-f['t'])/f['d']
    if not 0<u<AT+.03: return
    c=f['s']; X,k,e=alma_pos(f,u,cam); p,v=cam.p1(X); gr=f['g']; R0=(100 if gr else 62)*Z*min(1.,.62+.38*cam.al)
    def en(u_):
        Y,k_,e_=alma_pos(f,u_,cam); q,v_=cam.p1(Y); q=np.array(q,float)
        if lup:
            if f['de']=='VA': q=q+(np.array(lup[:2])-q)*(1-ss(k_/.45))
            if f['a']=='VA': q=q+(np.array(lup[:2])-q)*ss((k_-.55)/.45)
        return q,v_
    p,v=en(u)
    if not v: return
    z=back(u/.13)*(1-.45*ss((u-AT+.10)/.10)); R=R0*z*(1+.16*math.sin(math.pi*k)); col=tres(c); N_=22; pts=[]
    for i in range(N_+1):
        u_=u-i*.0125
        if u_<.10: break
        q,w_=en(u_)
        if not w_: break
        pts.append(q)
    if len(pts)>2:
        P=np.array(pts); T_=np.gradient(P,axis=0); T_/=np.linalg.norm(T_,axis=1,keepdims=True)+1e-6; Nn=np.stack([-T_[:,1],T_[:,0]],1); an=R*.80*(1-np.linspace(0,1,len(P)))**.8
        for j,cc in enumerate(((1,1,1),*col)):
            a0,a1=((-1.12,1.12) if j==0 else (-1+(j-1)*2/3,-1+j*2/3)); A_=P+Nn*(an*a0)[:,None]; B_=P+Nn*(an*a1)[:,None]; cx.move_to(*A_[0]); [cx.line_to(*q) for q in A_[1:]]; [cx.line_to(*q) for q in B_[::-1]]; cx.close_path(); cx.set_source(lg(P[0][0],P[0][1],P[-1][0],P[-1][1],(0,*cc,.92 if j else .55),(1,*cc,0))); cx.fill()
        r=np.random.RandomState(sum(map(ord,c)))
        for i in range(18): q=P[r.randint(len(P))]+(r.rand(2)-.5)*R*2.2; s=(3+5*r.rand())*Z*(.6+.4*math.sin(t*20+i)); cx.arc(*q,s,0,7); cx.set_source_rgba(1,.97,.75,.85); cx.fill()
    cx.arc(*p,R*1.65,0,7); cx.set_source(rg(p[0],p[1],R*.8,R*1.65,(0,1,.95,.6,.55),(1,1,.9,.5,0))); cx.fill(); bola_cara(cx,c,p[0],p[1],R,t,tuple(EX['susto' if u<.2 else 'alucina']))
    if u<.42 and gr: x=(u*f['d'])/.6; polvo(cx,*en(.1)[0],x,24,4)
def mapa(t,q,kr,r,sh=0.,lado=None):
    cam=Cam(q[0],q[1],math.exp(q[2]),q[3],q[4],sh*math.sin(t*83),sh*math.cos(t*71)); al=cam.al; k=cl((math.log(al)-math.log(.004))/(math.log(.4)-math.log(.004))); E.ex=(1.6+6*k*k)*(1-ss((al-.5)/.42))/6371000; E.ex=0 if E.ex*6371000<.05 else E.ex; E.hm=4900.; E.sol=sol_t(q); E.rot=t*.0006; E.noche=0
    F=espacio(cam,t); globo(F,cam,.16*ss((al-.5)/.7)); l,uu=habla(t); l_ok=l and not l.get('mudo'); MODO.clear(); PZ=[]; pd=cam.P/cam.d; lim=math.acos(min(1,1/cam.d)); ES_={}
    for X in g.G:
        if X in('VA','MC','SM','LI'): continue
        cx_=v3(*g.G[X]['c'])
        if X in RAD and math.acos(cl(float(v3(*CEN[X])@pd),-1,1))-rad(RAD[X]*1.4)>lim: continue
        if X not in RAD and math.acos(cl(float(cx_@pd),-1,1))-rad(14)>lim: continue
        S,vac,fr,v=terr(X,t); L_=luz(X,S,t,kr); hab=l_ok and l['c']==S; s=dict(h=.0003 if al>.9 else 0.,onda=9.,alfa=1.,borde=1.5 if L_<.5 else 2.4)
        if hab: s['halo']=(120,225,255,.55*L_)
        elif v<1.6: s['halo']=(90,205,255,.8*math.exp(-v*1.5))
        PZ.append((L_,X,S,vac,fr,s)); ES_[X]=(S,vac,fr,L_)
    PZ.sort(key=lambda a:(a[0]>.3,a[0],-RAD.get(a[1],3)))
    for L_,X,S,vac,fr,s in PZ:
        n=int(round(L_*8))
        if vac<1 and fr>=1:
            MODO[X]=(S,n); pais(F,cam,X,s)
            if vac>0: MODO[X]=('hueco',); pais(F,cam,X,{**s,'alfa':vac})
        elif vac>=1: MODO[X]=('hueco',); pais(F,cam,X,s)
        else: MODO[X]=('hueco',); pais(F,cam,X,s); MODO[X]=(S,n); pais(F,cam,X,{**s,'onda':max(.002,s5(fr*.5+.02*fr)*2*rad(RAD.get(X,8)*2.1)),'ori':sitio(X,kr),'luz':(150,215,255)})
        MODO.pop(X)
    CS,cx=lienzo(); S2,c2=lienzo(); PL=[]; todos=r['c'][0]=='*' or t>TODOS-1
    for L_,X,S,vac,fr,s in PZ:
        away=S!=X; gente=S in GENTE[kr] or X in GENTE[kr] and away
        if not(gente or away or (todos and X in EVT)): continue
        if vac>.5 or fr<.35: continue
        lo,la=sitio(X,kr); P,vv=cam.p1(v3(lo,la)); 
        if not vv or not(-60*Z<P[0]<W+60*Z and -60*Z<P[1]<H+60*Z): continue
        rn=rad(RAD.get(X,4))*CAR.get(X,.42)*cam.px; ha=l_ok and l['c']==S; b=boca_(l,uu) if ha else (0,.5); rp=cl(rn,(46 if gente and S in GENTE[kr] else 22)*Z,165*Z)
        if not gente and rn<20*Z: continue
        rp*=(1+.10*b[0])*(back((fr-.35)/.4) if fr<1 else 1)*(1+.06*L_); MODO[X]=(S,8); al_=ss((fr-.35)/.2)*(1-vac*2 if vac<.5 else 0)
        cara_en(cx,S,P[0],P[1],rp,t,gesto(S,t,'feliz') if L_>.2 else gesto(S,t,'listo'),b,al_*(1. if gente or L_>.3 else .72))
        if S in GENTE[kr] and al<2.1 and al_>.5: PL.append((ha,P[0],P[1]+rp*.98+6*Z,S,X))
    MODO.clear(); lup=None
    if al<1.05 and lado is None: 
        zl=0.
        for i,q_ in enumerate(CH):
            if q_['c']=='VA' : zl=max(zl,ss((t-q_['t0']-.1)/.35)*(1-ss((t-q_['t1']+.35)/.3)))
        ult=I[-1]; zl=max(zl,ss((t-ult['t']+.1)/.4) if ult['c']=='RU' else 0)
        S,vac,fr,v=terr('VA',t); L_=luz('VA',S,t,kr); ha=l_ok and l['c']==S; b=boca_(l,uu) if ha else (0,.5); lup=lupa(c2,cam,t,None if vac>.5 else S,L_,zl,(100+10*b[0])*Z,vac<.5,b)
        if lup and zl>.9 and vac<.1 and v>.3: PL.append((True,lup[0],lup[1]+lup[2]+16*Z,S,'VA'))
    # leyendas de cada alma: primero quien habla, sin pisarse
    PL.sort(key=lambda a:-a[0]); ocup=[]; enviaje=any(f['t']-.2<t<f['t']+f['d']*AT+.5 for f in FLY)
    if not enviaje or True:
        for ha,x,y,S,X in PL:
            v=terr(X,t)[3]; a=ss((v-.6)/.3)*(1-ss((terr(X,t)[1])*3)); w=150*Z
            if any(abs(x-p)<290*Z and abs(y-q)<84*Z for p,q in ocup): continue
            ocup.append((x,y)); placa(c2,x,y,S,X,a*(1. if ha else .82),1. if ha else .84)
    for f in FLY:
        x=t-f['t']-f['d']*AT; y=t-f['t']
        if -.05<y<1.: P_,vv=cam.p1(v3(*sitio(f['de'],kr))); vv and f['g'] and onda3(cx,cam,v3(*sitio(f['de'],kr)),y/.9,max(3,RAD[f['de']]*1.3),(1,.9,.5))
        if 0<x<1.4:
            P_,vv=cam.p1(v3(*sitio(f['a'],kr)))
            if lup and f['a']=='VA': P_=np.array(lup[:2]); vv=True
            elif vv: onda3(cx,cam,v3(*sitio(f['a'],kr)),x/.9,max(3,RAD[f['a']]*1.7))
            if vv: chispas(c2,P_[0],P_[1],x/.65,26 if f['g'] else 12,5,tuple(tres(f['s']))+((1,1,1),),360 if f['g'] else 190)
    for f in FLY: alma(c2,cam,f,t,lup)
    mezcla(F,CS); 
    if al>.25: F[:]=cv2.add(F,cv2.convertScaleAbs(rayos(t),alpha=.22+.4*ss((al-.6)/.8)))
    brillo_(F)
    return F,S2,c2,cam
def cuadro(t):
    r=cap_en(t); kr=CH.index(r); sh=0
    for f in FLY:
        x=t-f['t']-f['d']*AT; sh+=(7 if f['g'] else 2.5)*(1-x/.3)**2 if 0<x<.3 else 0
    for a_,b_ in TIEMBLA: sh+=9*ss((t-a_)/.2)*(1-ss((t-b_)/.3))
    qp=0
    if r['h']=='THAT NIGHT':
        casa=next(l for l in I if l['a']=='casa'); qp=ss((t-r['t0']+.05)/.4)*(1-ss((t-casa['t']+.15)/.45))
    if qp>.001:
        # llamada: pantalla partida, camaras quietas
        A=mapa(t,fijo('IN',[],kr)+[0,0,-.003*(t-r['t0']),0,0],kr,r,0,0); mezcla(A[0],A[1]); B=mapa(t,fijo('NZ',[],kr)+[0,0,-.003*(t-r['t0']),0,0],kr,r,0,1); mezcla(B[0],B[1]); h=W//2; F=np.concatenate([A[0][:,W//4:W//4+h],B[0][:,W//4:W//4+h]],1)
        nk=.34; F=cv2.addWeighted(F,1-nk,cv2.merge([np.full((H,W),46,np.uint8),np.full((H,W),18,np.uint8),np.full((H,W),8,np.uint8)]),nk,0); cv2.line(F,(h+int(46*Z),0),(h-int(46*Z),H),(255,255,255),int(16*Z),cv2.LINE_AA); cv2.line(F,(h+int(46*Z),0),(h-int(46*Z),H),(66,204,255),int(8*Z),cv2.LINE_AA)
        if qp<1: N=mapa(t,cam_t(t),kr,r,sh); mezcla(N[0],N[1]); dy=int((1-qp)*H); G_=N[0]; G_[dy:]=F[:H-dy]; F=G_
        S2,c2=lienzo(); cam=None
    else: F,S2,c2,cam=mapa(t,cam_t(t),kr,r,sh)
    clima(c2,t)
    if cam and (ARA[0]-2.6<t<ARA[1]-.2 or any(l_['tx'].startswith('The spider has') and l_['t']-.3<t<l_['t']+l_['d']+.2 for l_ in I)):
        P_,ok=cam.p1(v3(*sitio(loc('GB',t),kr))); rG=rad(RAD['AU'])*cam.px
        if ok: arana(c2,P_[0]+rG*.42,P_[1]-rG*.50,min(120*Z,rG*.26)*back((t-(ARA[0]-2.6))/.3 if t<ARA[1] else 1),t)
    for m in MV:
        if m['t']-.35<t<m['t']+m['d']+.9: rotulo_viaje(c2,m,t)
    # contador
    MOVS=[m['t']+m['d']*AT for m in MV]; n=sum(1 for x in MOVS if t>x); ult=max([x for x in MOVS if t>x],default=-9); tit=next(z for z in I if z['a']=='titulo'); ta=tit['t']+tit['d']*.55; oc=1-ss((t-ta+.3)/.2)*(1-ss((t-tit['t']-tit['d']-.5)/.2))
    if n and t<TODOS+.3 and oc>.02:
        a=back((t-MOVS[0])/.3)*oc; w,h=330*Z,128*Z; x,y=W-w-36*Z,34*Z; c2.save(); c2.translate(x+w,y); c2.scale(a,a); c2.translate(-w,0); caja(c2,0,0,w,h); maleta(c2,72*Z,72*Z,80,0); traza(c2,'SWAPS',155*Z,40*Z,28*Z,tr=1*Z); c2.set_source_rgb(1,1,1); c2.fill(); pu=1+.25*math.exp(-(t-ult)*5); s=str(n); c2.translate(210*Z,86*Z); c2.scale(pu,pu); traza(c2,s,-ancho(s,70*Z)/2,25*Z,70*Z); c2.set_source_rgb(1,.80,.26); c2.fill(); c2.restore()
    mezcla(F,S2); F=cv2.multiply(F,VIG,scale=1/255)
    if kr and r['h']: s=r['h']; texto(F,t-r['t0']-.3,s,W/2/Z,132,min(112,1050/ancho(s,1.)),'oro',2.3,-.015)
    for z in I:
        if abs(z['t']-t)>12: continue
        if z['a']=='titulo': a=z['t']+z['d']*.55; texto(F,t-a,'WHAT IF WE ALL',W/2/Z,170,150,'blanco',z['t']+z['d']+.5-a,0); texto(F,t-a-.3,'SWAP PLACES?',W/2/Z,330,170,'oro',z['t']+z['d']+.2-a,-.02)
        if z['a'].startswith('dato'): s=z['a'][5:]; texto(F,t-z['t']-.1,'TRUE FACT',W/2/Z,130,84,'blanco',z['d']-.1); texto(F,t-z['t']-.35,s,W/2/Z,250,min(116,1080/ancho(s,1.)),'oro',z['d']-.1,-.02)
    return F
