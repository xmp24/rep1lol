# lo que pasa en cada capítulo (se ejecuta dentro de tierra.py)
GEN=dict(h='IN RU GB FR',**{'in':'IN DE NP LK'},bd='BD NL RU IN',ru='RU KZ BD MN CN',g1='RU BD IN',sg='SG ID RU MY',va='IT RU FR',uk='GB FR IE',nl='NL DE BE',jp='JP KR',us='US CA MX',au='AU RU NZ',eg='EG SA LY SD',lo='ID PA CL CR MY',av='US CA ID MY RU',gr='US FR DE IN AU',re='RU BD IN ID MY',no='IN NP FR GB LK',vo='',fi='FR GB JP CL US CA IN LK RU AU IT KR MX BD'); GEN['sg']='SG ID RU'; GEN={k:set(v.split()) for k,v in GEN.items()}
CRE_H={'in':['IN'],'bd':['BD'],'ru':['RU'],'uk':['GB'],'nl':['NL'],'jp':['JP'],'us':['US'],'au':['AU'],'eg':['EG'],'lo':['ID','PA','CL']}
AREA=dict(IN=3287263,BD=147570,RU=17098246,VA=.44,GB=243610,NL=41543,JP=377975,US=9833517,AU=7692024,EG=1002450,ID=1904569,PA=75417,CL=756102,SG=736.3)
CRE['SGp']=(T('sg1')+.7,9e8,9e8)
PINES=[('SG',CT0['sg']+.2,T('sg4')-.1,96),('SG',X_('sg4')+.6,CT1['sg'],96),('MC',T('va2')-.1,T('va4')-.1,96),('MC',X_('va4')+.6,T('va6')-.1,96),('SG',CT0['av']+.2,CT1['av'],80),('MC',T('re2')-.2,T('re3')-.1,92),('SG',T('re3')-.1,CT1['re'],76),('SG',T('g14')-.1,T('g15')-.2,1)]
LUPA=[(CT0['va']+.5,T('va2')-.4),(T('va3')-.05,T('va4')-.25),(T('va6')-.05,T('va7')-.4),(T('vo1')+.05,T('vo2')-.3),(T('fi8')-.05,T('fi9')-.7)]
SOF=(79.2,13.2); JPR=((139.7,35.7),(137.0,35.15),(135.5,34.7)); NYLA=((-74,40.7),(-118.2,34.05))
SUR=[0.]
def curva(A,B,s):
    X=slerp(v3(*A),v3(*B),s)
    if SUR[0]: k=np.asarray(rad(SUR[0])*np.sin(np.pi*np.asarray(s))); X=X-np.array([0,0,1.])*k[...,None]; X=X/np.linalg.norm(X,axis=-1,keepdims=True)
    return X
def camp(cam,A,B,u,al=0.): X=curva(A,B,u)*(1+al*4*u*(1-u)); return cam.p1(X)
def en_ruta(cam,A,B,u,al=0.):
    p,v=camp(cam,A,B,cl(u),al); q,_=camp(cam,A,B,cl(u+.012),al); r,_=camp(cam,A,B,cl(u-.012),al); d=np.array(q)-np.array(r); return p,math.atan2(d[1],d[0]),v
def linruta(cx,cam,A,B,u0,u1,al=0.,col=(1,.84,.26),w=8,dash=None):
    s=np.linspace(u0,u1,60); X=curva(A,B,s)*(1+al*4*s*(1-s))[:,None]; p,v=cam.pr(X); p=p[v]
    if len(p)<2: return
    cx.set_line_cap(ca.LINE_CAP_ROUND); linea(cx,p,(w+7)*Z,(.05,.04,.12,.7))
    if dash: cx.set_dash([d*Z for d in dash])
    linea(cx,p,w*Z,(*col,1)); cx.set_dash([])
AVU=lambda t: ss((t-T('av1')-.8)/(X_('av2')+1.05-T('av1')-.8))*.83
NIL=np.array([(32.9,22.2),(32.9,24.1),(32.75,25.1),(32.7,26.0),(31.9,26.5),(31.2,27.2),(30.8,28.4),(31.2,29.6),(31.2,30.2),(31.4,31.4)])
def nilo(cx,cam,u,a):
    q=np.linspace(0,len(NIL)-1,120); P=np.stack([np.interp(q,range(len(NIL)),NIL[:,k]) for k in(0,1)],1); p,_=cam.pr(v3(P[:,0],P[:,1])); p=liso2(p)[:max(2,int(120*u))]; cx.set_line_cap(ca.LINE_CAP_ROUND); cx.set_line_join(ca.LINE_JOIN_ROUND); linea(cx,p,40*Z,(.45,1,.5,.35*a)); linea(cx,p,20*Z,(.04,.05,.14,.8*a)); linea(cx,p,12*Z,(.35,.85,1,a))
def liso2(p): k=np.ones(9)/9; q=np.pad(p,((4,4),(0,0)),'edge'); return np.stack([np.convolve(q[:,j],k,'valid') for j in(0,1)],1)
def ondas(cx,x,y,t,a,n=4,R=420,col=(1,1,1),dentro=False):
    for i in range(n):
        q=((t*.75+i/n)%1); q=1-q if dentro else q; cx.arc(x,y,(70+R*q)*Z,0,7); cx.set_source_rgba(*col,a*(1-q)*.8); cx.set_line_width((12*(1-q)+2)*Z); cx.stroke()
def globito(cx,s,x,y,tam,a,ang=0,alfa=1):
    if a<=.02: return
    cx.save(); cx.translate(x,y); cx.rotate(ang); cx.scale(a,a); w=ancho(s,tam*Z); traza(cx,s,-w/2,tam*.35*Z,tam*Z); cx.set_source_rgba(.06,.05,.14,alfa); cx.set_line_width(tam*.22*Z); cx.set_line_join(ca.LINE_JOIN_ROUND); cx.stroke_preserve(); cx.set_source_rgba(1,1,1,alfa); cx.fill(); cx.restore()
def cosas(F,cx,c2,cam,t,h,PD,bajo):
    dg=lambda d:rad(d)*cam.px; BAJO[0]=bajo
    if bajo:
        for c,(tc,a,b) in CRE.items():
            if c in('SGp','SG','VA','ID','GB','PA','CL','JP') or not a<=t<=b: continue
            fantasma(cx,cam,c,suav(t,tc-.05,min(b-.2,tc+7.5),.25,.5))
        if h=='h' and t<X_('h1'): pass
        # sofa de la India: siempre en el mapa
        t0=X_('in4')+.05
        if t>t0:
            p,v=pt(cam,*SOF); w=4.6*back((t-t0)/.4); w+=(9.0-4.6)*mue(t-X_('in7')-.05,1.5,4.) if t>X_('in7')+.05 else 0
            lon=SOF
            if h=='fi': w=16.5 if t>TS else w; p,v=pt(cam,80.2,8.6)
            if v and dg(w)<1500*Z: sofa(cx,p[0],p[1],dg(w),t,1-.10*(h=='gr')*ss((t-T('gr0'))/.8))
        if h=='uk': regla(F,cx,cam,t,(1.36,51.14),(1.60,50.87),33,47,CRE['GB'][0],T('uk0')+1.0,T('uk1')-.1,dy=-120,tam=120,dx=170)
        if h=='nl':
            for i,(lo,la) in enumerate(((4.72,52.80),(6.75,52.15),(6.35,53.08))):
                z=ven(t,T('nl0')+1.6+.45*i,CT1['nl']); p,v=pt(cam,lo,la)
                if z>.02 and v: molino(cx,p[0],p[1],min(170*Z,dg(.80))*z,t*(1+.3*i)+(4*(t-T('nl4')) if t>T('nl4') else 0))
        if h=='eg':
            for i,(lo,la) in enumerate(((25.9,23.7),(28.0,22.9),(30.2,23.6))):
                e0=CRE['EG'][0]; z=ven(t,CT0['eg']+.6+.15*i,CT1['eg']+.3); p,v=pt(cam,lo,la)
                if v and z>.02: pir(cx,p[0],p[1],(165,205,150)[i]*Z*z*(1. if t<e0 else 1-.42*ss((t-e0)/1.0)))
            n=suav(t,T('eg0')+1.2,T('eg1')-.1)
            if n>.02: nilo(cx,cam,cl((t-T('eg0')-1.2)/1.3),n)
        c2=NULO
    else: cx=NULO
    # ------- por encima de los paises
    if h=='h':
        if T('h5')-.2<t<T('h6')-.2: # contorno de la Tierra de antes
            a=suav(t,T('h5')+.6,T('h6')-.6); R=FOCO/math.sqrt(cam.d**2-1)*ES; c2.arc(W/2,H/2,R,0,7); c2.set_dash([26*Z,16*Z]); c2.set_source_rgba(.05,.04,.1,.8*a); c2.set_line_width(13*Z); c2.stroke_preserve(); c2.set_source_rgba(1,.84,.26,a); c2.set_line_width(7*Z); c2.stroke(); c2.set_dash([]); etiqueta(c2,'BEFORE',W/2,H/2+R,34,a)
            cuadroinfo(c2,t,T('h5')+.7,T('h6')-.4,'SURFACE OF THE EARTH',f'{510.1*(1+eo((t-T("h5")-1.5)/1.2) if t>T("h5")+1.5 else 1):,.0f} M km²','LAND ×2 · SEA ×2',y=190,w=500)
        a,b=T('h6')-.1,T('h7')-.3; z=ven(t,a,b)
        if z>.02:
            A,B=(2.35,48.86),(-74,40.7); u=ss((t-a-.2)/(b-a-.3)); linruta(cx,cam,A,B,0,1,.07,(1,1,1),4,(1,16)); linruta(cx,cam,A,B,0,max(.01,u),.07); p,an,v=en_ruta(cam,A,B,u,.07); avion(c2,p[0],p[1],an,1.35*z,t); cuadroinfo(c2,t,a+.1,b,'PARIS - NEW YORK',f'{5840+(8260-5840)*eo((t-a-1.)/1.0) if t>a+1. else 5840:,.0f} km','EVERY TRIP +41%',y=190,w=470)
        a,b=T('h7')+.1,T('h8')-.3
        for i,(f,x,d) in enumerate(((lambda x,y,s:casa(c2,x,y,s),560,.75),(lambda x,y,s:sofa(c2,x,y,s,t),1390,1.55))):
            z=ven(t,a+d,b); 
            if z>.02: f(x*Z,900*Z,250*Z*z); etiqueta(c2,'SAME SIZE',x*Z,960*Z,32,z)
    if h=='in':
        panel(c2,'IN',t,CT0['in']+.9,T('in3')-.2,AREA['IN'],CRE['IN'][0]); km2(c2,t,T('in0')+.8,T('in3')-.15,488,244,CRE['IN'][0]+.5)
    if h=='bd':
        panel(c2,'BD',t,CT0['bd']+.7,T('bd3')-.2,AREA['BD'],CRE['BD'][0]); km2(c2,t,T('bd0')+1.0,T('bd3')-.15,1333,667,CRE['BD'][0]+.35); cuadroinfo(c2,t,T('bd2')+1.7,T('bd3')-.15,'NETHERLANDS TODAY','534 / km²',x=300,y=270,w=400)
    if h=='ru':
        panel(c2,'RU',t,CT0['ru']+.7,T('ru2')-.2,AREA['RU'],CRE['RU'][0]); cuadroinfo(c2,t,T('ru0')+4.0,T('ru1')-.1,'AFRICA TODAY','30.4 M km²','RUSSIA ×2: 34.2 M',w=430)
        p,v=pt(cam,108,51.6); z=ven(t,T('ru3')-.2,T('ru5')-.1)
        if z>.02: p,v=pt(cam,71,60.5); arbol(c2,p[0],p[1],dg(10)*z,True,.07*math.sin(t*2.4)*(1 if t>T('ru4') else .4))
        z=ven(t,T('ru2')+.2,T('ru3')-.35)
        if z>.02: p,v=pt(cam,107.8,53.4); ondas(c2,*p,t,.6*z,3,260,(.5,.9,1)); globito(c2,'?',p[0],p[1]-130*Z,150,z,.1*math.sin(t*4))
        z=ven(t,T('ru10')+.9,CT1['ru']-.1)
        if z>.02: lazo(c2,W/2,560*Z,330*Z*z,t)
    # pedazos: arbolitos, oso y lazo de regalo
    for k,ce,al_,r,v,vu in PD:
        X=v3(*ce)*(1+al_); p,vv=cam.p1(X)
        if not vv or r<7*Z: continue
        r=min(r,300*Z); suelto=v<90 or vu
        if k in('R1','R2'):
            z=1.; oso(c2,p[0]-r*.20,p[1]+r*.35,r*1.02*z,t)
            lz=1-ss((v-.9)/.4) if v<90 else 1.
            if t<T('g13')-.2 or k=='R2' and t<T('sg5')+.4: lazo(c2,p[0]+(r*.55),p[1]-r*.25,r*.95,t)
            else: arbol(c2,p[0]+r*.62,p[1]+r*.12,r*.66,True,.04*math.sin(t*2))
        else:
            for dx,dy,s in(((-.5,.0,.95),(.1,-.15,1.1),(.55,.15,.9),(-.1,.45,1.)) if k=='R3' else ((0,.3,1.5),)): arbol(c2,p[0]+dx*r,p[1]+dy*r+r*.25,r*s*.9,True,.05*math.sin(t*2+dx*5))
            if vu or t<LEG[k][0][0]: lazo(c2,p[0],p[1]-r*.9,r*1.0,t)
    if h=='g1':
        if T('g11')<t: nieve(c2,t,.75*suav(t,T('g11'),CT1['g1'],.6,.4))
    if h=='sg':
        tc=CRE['SGp'][0]; cuadroinfo(c2,t,T('sg0')+.8,T('sg2')-.1,'SINGAPORE',f'{736*(1+eo((t-tc)/.9)) if t>tc else 736:,.0f} km²','+22% SINCE 1965' if t<tc else '+100% TODAY',x=310,y=130,w=480)
        # arena
        p,v=pt(cam,103.82,1.36)
        if t<T('sg3')-.1:
            r_=np.random.RandomState(6); D=sorted([(r_.rand()**.8*.9*(.4+.6*abs(math.sin(k*1.7))),r_.rand()*6.28,r_.rand()) for k in range(24)],key=lambda d:math.sin(d[1])*d[0])
            for k,(rd_,an_,q_) in enumerate(D):
                hh=(44+46*q_)*(1.25-.5*rd_)*Z*ss((t-T('sg0')-1.0-.07*((k*7)%24))/.4)*(1+.35*ss((t-tc)/.6)); x=p[0]+math.cos(an_)*rd_*430*Z; y=p[1]+(172+math.sin(an_)*rd_*80)*Z
                if hh>2: c2.move_to(x-hh*1.7,y+hh*.5); c2.curve_to(x-hh*.6,y+hh*.2,x-hh*.45,y-hh*.75,x,y-hh*.8); c2.curve_to(x+hh*.45,y-hh*.75,x+hh*.6,y+hh*.2,x+hh*1.7,y+hh*.5); c2.close_path(); c2.set_source(lg(x-hh,0,x+hh,0,(0,1,.92,.62),(.55,.96,.78,.42),(1,.76,.54,.24))); c2.fill_preserve(); c2.set_source_rgba(.32,.19,.07,.85); c2.set_line_width(3*Z); c2.stroke()
    if h=='va':
        tc=CRE['VA'][0]; z=T('va2')-.4; cuadroinfo(c2,t,CT0['va']+.9,z,'THE VATICAN',f'{.44*(1+eo((t-tc)/.9)) if t>tc else .44:.2f} km²','×2 AND STILL THE SMALLEST' if t>tc+.6 else None,x=310,y=130,w=500); cuadroinfo(c2,t,T('va2')+.1,T('va3')-.2,'MONACO','4.16 km²','YESTERDAY: 2.08 km²',x=310,y=130,w=460)
        z=ven(t,T('va7')+.1,CT1['va'])
        if z>.02: p,v=pt(cam,11.0,38.9); cuenco(c2,p[0]-dg(2.4),p[1],250*Z*z,t); nieve(c2,t,.7*z)
    if h=='uk':
        fr,_=pt(cam,2.4,46.9); gb,_=pt(cam,-1.5,52.9)
        for id in('uk2','uk4'):
            if T(id)<t<X_(id)+.3: a=suav(t,T(id),X_(id),.1,.2); ondas(cx,fr[0],fr[1],t*1.6,a,4,520,(1,.9,.6)); 
        z=ven(t,T('uk6')+.7,CT1['uk']+.2)
        if z>.02: megafono(c2,fr[0]-150*Z,fr[1]-110*Z,250*Z*z,t,-1.1)
    if h=='nl':
        z=ven(t,T('nl1')+1.6,T('nl3')-.1)
        if z>.02: c2.save(); globito(c2,'FREE',400*Z,360*Z,150,z*(1+.05*math.sin(t*9)),-.10); c2.restore()
        z=ven(t,T('nl3')+1.4,CT1['nl']); p,v=pt(cam,5.6,51.0)
        if z>.02: u=t-T('nl3'); viento=1 if t>T('nl4') else 0; x=(520+140*u-(260*(t-T('nl4')) if viento else 0)); bici(c2,max(430,x)*Z,(880-6*abs(math.sin(t*6)))*Z,270*Z*z,t*(1-.6*viento))
        w=suav(t,T('nl4'),CT1['nl'],.4,.3)
        if w>.02:
            for i in range(16): q=(t*.9+i*.173)%1.2; x=(1.1-q*1.1)*W; y=(.12+.055*i)*H+16*Z*math.sin(t*3+i); c2.move_to(x,y); c2.curve_to(x+90*Z,y-26*Z,x+170*Z,y+26*Z,x+290*Z,y); c2.set_source_rgba(1,1,1,.55*w); c2.set_line_width(6*Z); c2.set_line_cap(ca.LINE_CAP_ROUND); c2.stroke()
    if h=='jp':
        A,B=JPR[0],JPR[2]; b=T('jp2')-.35; z=ven(t,CT0['jp']+.7,b)
        if z>.02 and t<b+.1:
            linruta(cx,cam,A,B,0,1,0,(1,1,1),7); u0=(t-T('jp0'))/(T('jp1')-T('jp0')+.2); tc=T('jp1')+.9; u=ss(u0) if t<tc else cl((t-tc)/(b-tc))*.72; p,an,v=en_ruta(cam,A,B,u); tren(c2,p[0],p[1]-24*Z,300*Z*z,an,t)
            for q,n,dy in((A,'TOKYO',-60),(B,'OSAKA',64)): r,_=pt(cam,*q); c2.arc(r[0],r[1],15*Z,0,7); c2.set_source_rgb(1,.84,.26); c2.fill_preserve(); c2.set_source_rgb(.08,.05,.12); c2.set_line_width(5*Z); c2.stroke(); etiqueta(c2,n,r[0],r[1]+dy*Z,32,z)
            f=eo((t-T('jp1')-1.4)/1.4) if t>T('jp1')+1.4 else 0; m=int(round(141+58*f)); cuadroinfo(c2,t,T('jp0')+1.2,b,'TOKYO - OSAKA',f'{m//60} h {m%60:02d} min','515 km' if t<CRE['JP'][0]+.4 else '728 km',x=1590,y=180,col=(1,.80,.26) if f<.5 else (1,.42,.38))
        z=t-T('jp4')-.9
        if z>0:
            r=np.random.RandomState(3)
            for i in range(90):
                q=z-i*.075
                if q<0: break
                x=(r.rand()*1.05-.02)*W; yb=H-(20+((i*37)%7)*26+i*1.6)*Z; y=yb-(1-eo(q/.7))*H*.9; sobre(c2,x,y,(110+30*r.rand())*Z,(r.rand()-.5)*.9+(1-eo(q/.7))*2)
    if h=='us':
        SUR[0]=6.5; A,B=NYLA; b=CT1['us']; z=ven(t,T('us0')+.3,b)
        if z>.02:
            linruta(cx,cam,A,B,0,1,0,(1,1,1),6,(26,18)); u=.02+.40*ss((t-T('us1')+.3)/(b-T('us1'))) ; linruta(cx,cam,A,B,0,u+.002,0,(1,.84,.26),9); p,an,v=en_ruta(cam,A,B,u); auto(c2,p[0],p[1]-30*Z,170*Z*z,an,t)
            for q,n in((A,'NEW YORK'),(B,'LOS ANGELES')): r,_=pt(cam,*q); c2.arc(r[0],r[1],13*Z,0,7); c2.set_source_rgb(1,.84,.26); c2.fill_preserve(); c2.set_source_rgb(.08,.05,.12); c2.set_line_width(5*Z); c2.stroke(); etiqueta(c2,n,r[0],r[1]+52*Z,28,z)
            tc=CRE['US'][0]; cuadroinfo(c2,t,T('us0')+1.0,T('us2')-.2,'COAST TO COAST',f'{4500+1860*eo((t-tc)/1.) if t>tc else 4500:,.0f} km','BY CAR',x=310,y=130)
        SUR[0]=0.
        z=ven(t,T('us5')-.1,T('us7')-.4)
        if z>.02: recibo(c2,1600*Z,290*Z,330*Z*z,(t-T('us5'))/2.6)
    if h=='au':
        panel(c2,'AU',t,CT0['au']+.9,T('au1')-.2,AREA['AU'],CRE['AU'][0]); km2(c2,t,T('au0')+1.4,T('au1')-.15,4,2,CRE['AU'][0]+.4); p,v=pt(cam,134,-25)
        a=suav(t,T('au1'),T('au2')-.1,.1,.3); a>.02 and ondas(cx,p[0],p[1],t,a,4,620)
        for i in range(3):
            q=(t-T('au1')-.25*i)/1.5
            if 0<q<1.2: globito(c2,'HELLO?',p[0]+(260+520*q)*Z,p[1]-(200+230*q)*Z,70-14*i,back(q*4)*(1-ss((q-.8)/.35)),-.2,.9-.25*i)
        z=ven(t,T('au3')-.1,T('au4')-.2)
        if z>.02:
            A,B=(160,-28),(-60,-10); u=.05+.5*(t-T('au3')+.1)/(T('au4')-T('au3')); q,v=pt(cam,*lonlat(slerp(v3(134,-25),v3(150,40),u))); globito(c2,'HELLO?',q[0],q[1]-20*Z,84,z,.06*math.sin(t*5)); ondas(cx,q[0],q[1],t,.5*z,3,150)
        z=ven(t,T('au7')+.1,CT1['au'])
        if z>.02: oso(c2,1560*Z,930*Z,400*Z*z,t); globito(c2,'?',1690*Z,420*Z,120,z,.1*math.sin(t*4))
    if h=='eg':
        panel(c2,'EG',t,CT0['eg']+.9,T('eg2')-.2,AREA['EG'],CRE['EG'][0]); cuadroinfo(c2,t,T('eg0')+2.2,T('eg1')-.15,'PEOPLE LIVE ON','5% OF EGYPT',y=190); a=suav(t,CRE['EG'][0]+.3,T('eg3')-.3,.5,.4); a>.02 and arena(c2,t,.55*a)
        if t>T('eg6'): z=ven(t,T('eg6')+.5,T('eg7')-.1); cuadroinfo(c2,t,T('eg6')+.4,T('eg7')-.1,'PYRAMIDS','SAME SIZE',y=190)
    if h=='lo':
        b=T('lo2')-.5; u=ss((t-T('lo0')-.2)/(b-T('lo0')))
        if t<b+.2:
            z=ven(t,CT0['lo']+.6,b)
            for i,(A,B,k) in enumerate((((101.5,-8.6),(114.5,-11),.85),((117,1.8),(125.5,2.2),.7),((128.5,-4.5),(137,-6.5),.6))): linruta(cx,cam,A,B,0,1,0,(1,1,1),4,(1,14)); p,an,v=en_ruta(cam,A,B,u*k); barco(c2,p[0],p[1],an,1.7*z,t)
        cuadroinfo(c2,t,T('lo2')+.5,T('lo3')-.1,'PANAMA CANAL',f'{82+34*eo((t-CRE["PA"][0])/.9) if t>CRE["PA"][0] else 82:,.0f} km',x=1610,y=190)
        z=ven(t,T('lo2')+.1,T('lo4')-.6)
        if z>.02:
            A,B=(-79.92,9.36),(-79.53,8.92); linruta(cx,cam,A,B,0,1,0,(.35,.85,1),11)
            for i in range(3): u=((t-T('lo2'))*.10+.33*i)%1; p,an,v=en_ruta(cam,(-80.3,9.75),(-79.2,8.5),u); barco(c2,p[0],p[1],an,(1.5 if cam.al<.3 else .8)*z,t)
        if t>T('lo4')-.5:
            tc=CRE['CL'][0]; regla(F,cx,cam,t,(-78,-17.6),(-78,-55.6),4270,6040,tc,T('lo4')+.3,T('lo7')-.1,dy=0,dx=-250,tam=92)
    if h=='av':
        A,B=(103.99,1.36),(-73.8,40.65); u=AVU(t); a=suav(t,T('av1')-.2,CT1['av'],.4,.3)
        if a>.02:
            linruta(cx,cam,A,B,0,1,.0,(1,1,1),4,(1,16)); linruta(cx,cam,A,B,0,max(.004,u),.0); p,an,v=en_ruta(cam,A,B,max(.004,u))
            fin=t>X_('av2')+1.05
            if v and t>T('av1')+.75: avion(c2,p[0],p[1]+(5*Z*math.sin(t*3) if not fin else 0),an+(.5*ss((t-X_('av2')-1.05)/.3) if fin else 0),(1.25 if cam.al>.8 else 1.7)*(1+.12*math.sin(math.pi*u/.83)),t)
            if v and fin: k=t-X_('av2')-1.05; k<1.3 and polvo(cx,p[0],p[1],k/1.2,40,3)
            f=cl(1-u/.83); tc=CRE['SG'][0]; b=T('av3')-.2; cuadroinfo(c2,t,T('av1')+1.2,b,'SINGAPORE - NEW YORK',f'{15350+6350*eo((t-tc)/1.2) if t>tc else 15350:,.0f} km',x=310,y=150,w=520)
            z=ven(t,T('av2')-.2,b)
            if z>.02: # deposito
                c2.save(); c2.translate(310*Z,350*Z); c2.scale(z,z); caja(c2,-260*Z,-80*Z,520*Z,160*Z); s='FUEL: 18,000 km'; traza(c2,s,-ancho(s,38*Z)/2,-24*Z,38*Z); c2.set_source_rgb(1,1,1); c2.fill(); rr(c2,-220*Z,6*Z,440*Z,44*Z,20*Z); c2.set_source_rgba(1,1,1,.18); c2.fill(); w=440*Z*f; w>8*Z and (rr(c2,-220*Z,6*Z,w,44*Z,min(20*Z,w/2)),c2.set_source_rgb(*((.40,.86,.45) if f>.4 else (1,.36,.30))),c2.fill()); c2.restore()
    if h=='gr':
        a,b=T('gr1')-.1,T('gr2')-.3; z=ven(t,a,b)
        if z>.02: # bascula
            f=eo((t-a-1.5)/1.3) if t>a+1.5 else 0; c2.save(); c2.translate(W/2,840*Z); c2.scale(z,z); caja(c2,-330*Z,-150*Z,660*Z,300*Z,50); rr(c2,-210*Z,-105*Z,420*Z,150*Z,26*Z); c2.set_source_rgb(.05,.09,.10); c2.fill_preserve(); c2.set_source_rgba(1,1,1,.4); c2.set_line_width(4*Z); c2.stroke(); s=f'{70+29*f:.0f} kg'; traza(c2,s,-ancho(s,120*Z)/2,14*Z,120*Z); c2.set_source_rgb(*((.45,1,.55) if f<.5 else (1,.45,.36))); c2.fill(); s='SAME PERSON'; traza(c2,s,-ancho(s,38*Z)/2,108*Z,38*Z); c2.set_source_rgb(1,1,1); c2.fill(); c2.restore()
        a=suav(t,T('gr0')+1.8,T('gr1')-.2)
        if a>.02:
            for i in range(9): x=(200+190*i)*Z; y=(170+((t*1.5+i*.37)%1)*260)*Z; q=a*(1-((t*1.5+i*.37)%1)); c2.move_to(x,y); c2.line_to(x,y+80*Z); c2.move_to(x-30*Z,y+52*Z); c2.line_to(x,y+86*Z); c2.line_to(x+30*Z,y+52*Z); c2.set_source_rgba(1,.84,.26,q); c2.set_line_width(13*Z); c2.set_line_cap(ca.LINE_CAP_ROUND); c2.stroke()
        a=T('gr7')-.2
        if t>a: # la Luna corre
            u=t-a; w=2*math.pi/(4.6 if t<T('gr7')+3.2 else 2.7); fa=2*math.pi/4.6*min(u,T('gr7')+3.2-a)+(2*math.pi/2.7*(u-(T('gr7')+3.2-a)) if t>T('gr7')+3.2 else 0)+2.6
            if t>T('gr8')-.1: fa_=1-0; x,y=W/2+520*Z+18*Z*math.sin(t*11),H/2-120*Z+22*Z*abs(math.sin(t*11)); g_=ss((t-T('gr8')+.1)/.35)
            else: x=y=0; g_=0
            X,Y=W/2+math.cos(fa)*760*Z,H/2+math.sin(fa)*250*Z; R=92*Z*(1+.22*math.sin(fa)); X=X*(1-g_)+x*g_; Y=Y*(1-g_)+y*g_; R=R*(1-g_)+175*Z*g_; Rt=FOCO/math.sqrt(max(.1,cam.d**2-1))
            detras=math.sin(fa)<0 and math.hypot(X-W/2,Y-H/2)<Rt+R and g_<.5
            for i in range(1,9):
                q=fa-i*.07
                if g_<.1 and not detras: c2.arc(W/2+math.cos(q)*760*Z,H/2+math.sin(q)*250*Z,R*(1-i*.09),0,7); c2.set_source_rgba(.9,.94,1,.10); c2.fill()
            if not detras:
                luna(c2,X,Y,R*back(u/.4)); l_,u_=habla(t); bo=boca_(l_,u_) if l_ and l_['c']=='LU' else (0,.5); G['LU'] and cara_en(c2,'LU',X,Y,R*.66,t,EX['miedo' if t>T('gr7')+3.2 else 'duda'],bo); g_>.5 and etiqueta(c2,'THE MOON',X,Y+R+44*Z,34,g_)
            cuadroinfo(c2,t,a+1.0,CT1['gr'],'ONE LAP OF THE MOON',f'{27-11*eo((t-T("gr7")-3.0)/1.0) if t>T("gr7")+3. else 27:.0f} DAYS',x=310,y=140,w=480)
    if h=='re':
        z=ven(t,T('re3')+.2,T('re4')-.3); p,v=pt(cam,105.15,1.95)
        if z>.02: senal(c2,p[0]+230*Z,p[1]+60*Z,230*Z*z)
    if h in('no',):
        fr,_=pt(cam,2.4,46.9); z=ven(t,T('no3')-.1,T('no4')-.35)
        if z>.02: megafono(c2,fr[0]-dg(3.6),fr[1]-dg(2.4),dg(4.6)*z,t*.1,-1.1)
        z=ven(t,T('no2')+.2,T('no3')-.4)
        if z>.02: A,B=(83.9,28.2),(79.4,14.5); linruta(cx,cam,A,B,0,.05+.2*(t-T('no2'))/3,0,(1,1,1),5,(1,14))
    if h=='vo':
        a=T('vo0')+1.6; n=int(194*eo((t-a)/1.6)) if t>a else 0; z=ven(t,T('vo0')+.6,T('vo1')-.2)+ven(t,T('vo2')-.1,T('vo2')+2.6)
        if z>.02:
            c2.save(); c2.translate(W/2,H-150*Z); c2.scale(z,z); caja(c2,-520*Z,-86*Z,1040*Z,172*Z,30); t2=t>T('vo1')
            for x,s,v_,co in((-262,'OLD EARTH','194' if t2 else str(n),(.45,1,.55)),(262,'BIG EARTH','1' if t2 else '0',(1,.55,.45))): traza(c2,s,x*Z-ancho(s,38*Z)/2,-28*Z,38*Z); c2.set_source_rgb(1,1,1); c2.fill(); traza(c2,v_,x*Z-ancho(v_,92*Z)/2,62*Z,92*Z); c2.set_source_rgb(*co); c2.fill()
            c2.rectangle(-2*Z,-60*Z,4*Z,120*Z); c2.set_source_rgba(1,1,1,.4); c2.fill(); c2.restore()
    if h=='fi':
        z=ven(t,T('fi2')-.1,T('fi3')-.5); p,v=pt(cam,138,33)
        if z>.02: linruta(cx,cam,JPR[0],JPR[2],0,1,0,(1,1,1),6); u=.5+.5*math.sin((t-T('fi2'))*1.3-1.2); q,an,v=en_ruta(cam,JPR[0],JPR[2],u); tren(c2,q[0],q[1]-20*Z,190*Z*z,.0,t); cuadroinfo(c2,t,T('fi2')+.1,T('fi3')-.5,'TOKYO - OSAKA','2 h 21 min',x=1600,y=180,col=(.45,1,.55))
        z=ven(t,T('fi4')-.3,T('fi5')-.4)
        if z>.02: SUR[0]=6.5; linruta(cx,cam,*NYLA,0,1,0,(1,.84,.26),8); q,an,v=en_ruta(cam,*NYLA,.42+.57*ss((t-T('fi4')+.3)/.9)); auto(c2,q[0],q[1]-24*Z,160*Z*z,an,t); SUR[0]=0.
        a=T('fi9')-.75; p,v=pt(cam,134,-25)
        if a<t<X_('fi9')+.4:
            for i in range(3):
                q=(t-a-.22*i)/1.1
                if 0<q<1: globito(c2,'HELLO?',p[0]+(900-800*s5(q))*Z,p[1]-(420-330*s5(q))*Z,74-12*i,back(q*4)*(1-ss((q-.82)/.18)),-.15,1-.25*i)
            ondas(cx,p[0],p[1],t,.8*suav(t,a,X_('fi9'),.2,.3),4,520,dentro=True)
    # contador de regalos
    ats=[LEG['R1'][0][0]+2.1,LEG['R2'][0][0]+1.7,LEG['R3'][0][0]+1.6,LEG['R4'][0][0]+1.6]; n=sum(t>x for x in ats)
    if n and h in('g1','sg','va') or h=='re':
        z=ven(t,ats[0],CT1['va']-.3)+ven(t,CT0['re']+.6,CT1['re']-.2); ul=max([x for x in ats if t>x]+[-9])
        if z>.02 and not(h=='re' and T('re2')-.2<t<T('re2')-.21): c2.save(); c2.translate(W-36*Z,34*Z); c2.scale(z,z); c2.translate(-330*Z,0); caja(c2,0,0,330*Z,128*Z); lazo(c2,74*Z,62*Z,88*Z,t); traza(c2,'GIFTS',150*Z,42*Z,30*Z); c2.set_source_rgb(1,1,1); c2.fill(); pu=1+.25*math.exp(-(t-ul)*5); c2.translate(196*Z,88*Z); c2.scale(pu,pu); s=str(n); traza(c2,s,-ancho(s,68*Z)/2,24*Z,68*Z); c2.set_source_rgb(1,.80,.26); c2.fill(); c2.restore()
def titulos(F,t):
    texto(F,t-.02,'WHAT IF EARTH',W/2/Z,120,112,'blanco',X_('h0')-.05,0); texto(F,t-.75,'DOUBLED IN SIZE?',W/2/Z,960,138,'oro',X_('h0')-.75,-.015)
    a=T('h5'); texto(F,t-a-.75,'×2 SURFACE',W/2/Z,960,140,'oro',X_('h5')-a-.5,-.015)
    a=T('ru10')+.7; texto(F,t-a,'THE GREAT RUSSIAN GIVEAWAY',W/2/Z,930,92,'oro',CT1['ru']-a-.1,-.012)
    a=T('gr0')+1.7; texto(F,t-a,'GRAVITY +41%',W/2/Z,930,130,'oro',T('gr1')-a-.2,-.012)
    a=T('av4')+.9; texto(F,t-a,'3,700 km TOO EARLY',W/2/Z,930,96,'oro',T('av5')-a-.3,-.012)
    d=ID_['vo2']['d']
    for i,s in enumerate('321'):
        a=CUENTA[i]; texto(F,t-a,s,W/2/Z,430,330,'oro',(CUENTA+[TS])[i+1]-a-.02)
    texto(F,t-TS-.02,'POP!',W/2/Z,430,240,'blanco',1.0,-.06)
    a=T('fi10'); texto(F,t-a-.5,'TWICE THE LAND',W/2/Z,150,120,'oro',None,-.01); texto(F,t-a-1.35,'OR CLOSE NEIGHBOURS?',W/2/Z,955,108,'blanco',None,.0)
_w=json.load(open('voz/cortes.json'))['vo2']['w']; CUENTA=[T('vo2')+x for x in _w[-3:]]
for x in CUENTA: suena(x,'tick',.8)
