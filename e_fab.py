from n6 import *
U=J('fab'); B=U['B']; q=random.Random(7); SP=1.75; r=.62
OR='es br jp us fr it de mx kr ar ca gb in se gr za tr ch ng au co fi ke pt nl cl eg no be pe th nz hu ie ph dk'.split()
# puestos: 0 cae, 2 prensa, 4 cara, 7 salida. bola i en puesto m-i
def reloj(b): return b if b<36 else 36. if b<44 else min(52.,36+2*(b-44))
SEC=[]; ot=[c for c in OR]; I0=-9
for i in range(I0,47): SEC.append({30:'pl',31:'mc',32:'id'}.get(i) or ot[(i-I0)%len(ot)])
esq=lambda s:5.2-s*SP
cielo('#bfeaff','#fff3da',.75)
am,ro_,az,cr,vi=mat('#ffc52e',.35,co=.6),mat('#ff5a5f',.35,co=.6),mat('#39b7e8',.35,co=.6),mat('#fff6e6',.45,co=.4),mat('#8a6cff',.35,co=.6); gris=mat('#3a4258',.4,me=.3,co=.3); goma=mat('#2f3547',.7,bump=.2,esc=20); plata=mat('#dfe6ee',.22,me=.85)
for i in range(-8,9):
    for j in range(-10,8): caja(i*1.6,j*1.6,-1.0,1.58,1.58,.2,mat('#ffe3c2' if (i+j)%2 else '#ffd0b0',.35,co=.5),None,.03)
caja(0,11,11,40,.4,26,mat('#7fd3e8',.8),None,.02); [caja(s*13,0,11,.4,34,26,mat('#86d6ea',.8),None,.02) for s in(-1,1)]; [caja(s*12.7,y,11,.2,.5,26,mat('#92def0',.8),None,.02) for s in(-1,1) for y in range(-9,11,2)];
[caja(x,10.75,11,.5,.2,26,mat('#92def0',.8),None,.02) for x in range(-18,19,2)]
for o_ in list(S.collection.objects):
    if o_.type=='MESH' and abs(o_.location.z-11)<.01: o_.visible_shadow=False; o_.visible_diffuse=False
def eng(x,y,z,R,m,p=None,n=10):
    v=vac(x,y,z,p); k=vac(0,0,0,v); o=torno([(R,-.12),(R,.12)],m,k,n=n*6,on=lambda a,j:.16*(1 if math.sin(a*n)>0 else 0)); o2=torno([(R*.55,-.16),(R*.55,.16)],cr,k,n=30); esf(0,0,.16,R*.2,m,k,n=16); v.rotation_euler=(math.pi/2,0,0); return k
EN=[(eng(-3.4,10.4,8.2,1.7,am),1),(eng(-1.1,10.4,9.9,1.1,ro_),-1.5),(eng(3.5,10.4,8.8,1.9,vi),-1),(eng(1.0,10.4,6.7,1.0,az),1.6)]
for s in(-1,1):
    for k in range(3): tubo([(s*(3.2+k*.5),10.2,-1),(s*(3.2+k*.5),10.2,3.+k),(s*(4.4+k*.5),9.8,4.2+k),(s*9,9.8,4.2+k)],.17,(am,ro_,az)[k],None)
# cinta
caja(0,-1.2,-.36,1.75,20,.42,az,None,.08); LIS=[caja(0,0,0,1.5,.10,.05,mat('#4a5470',.6),None,.01) for _ in range(24)]; caja(0,-1.2,-.15,1.52,20,.10,goma,None,.02)
for s in(-1,1): caja(s*.86,-1.2,-.06,.16,20,.26,cr,None,.05); BO_=[esf(s*.86,y*.875-10,.09,.055,emi('#ffd84a',2.5),None,n=10) for y in range(23)]
PO=vac(0,0,0)
def portico(y,m,alto=3.3):
    for s in(-1,1): caja(s*1.28,y,alto/2-.5,.34,.6,alto+1,m,PO,.1); esf(s*1.28,y,alto+.12,.24,am,PO,n=18)
    caja(0,y,alto-.1,3.0,.7,.62,m,PO,.12); [caja(-1.1+.55*k,y-.36,alto-.1,.26,.03,.40,mat('#2b2f3f' if k%2 else '#ffd84a',.5),PO,.01) for k in range(5)]
portico(esq(2),ro_); portico(esq(4),vi)
def cab(y,f): g=vac(0,y,0); torno([(.17,0),(.17,4.2)],plata,g,0,0,.42,n=24); f(g); return g
def pren(g): torno([(.52,.02),(.80,.10),(.84,.30),(.60,.46),(.25,.50)],am,g,n=48); torno([(.30,0),(.50,.0),(.52,.03)],goma,g,n=40)
def campa(g): torno([(.82,-1.30),(.86,-1.26),(.84,-.55),(.64,-.12),(.25,.05),(.2,.42)],mat('#5fe0c0',.25,co=.9),g,n=48,tapa=False); torno([(.87,-1.30),(.90,-1.22),(.87,-1.14)],am,g,n=48,tapa=False); texto3('?',0,-.86,-.72,.62,cr,g,.04)
PR,CA=cab(esq(2),pren),cab(esq(4),campa)
TU=vac(0,esq(0),0); torno([(.86,2.0),(.90,2.1),(.86,2.2),(.80,2.2),(.80,7.5)],mat('#7fe08a',.3,co=.8),TU,n=48,tapa=False); torno([(.94,1.96),(.98,2.1),(.94,2.24)],cr,TU,n=48,tapa=False)
SA=vac(0,esq(7),0); caja(0,0,-.06,1.3,1.2,.10,ro_,SA,.05); LAM=[]                       # trampolín
for s in(-1,1): m,b=emimat('#ff2a2a',1.); esf(s*1.28,esq(4)-.1,3.78,.20,m,PO,n=20); LAM.append(b)
BLA_=mat('#ffffff',.3,co=.7); BLK=[esf(0,0,-90,1,BLA_,None,n=64) for _ in range(9)]
# gradas y sitios
SI=[]
for fila in range(4):
    for j in range(5):
        for s in(-1,1): SI.append((s*(2.3+fila*1.22),-6.6+j*1.55+.4*(fila%2),-.90+fila*.55))
q.shuffle(SI); SI.sort(key=lambda p:abs(p[0])+.02*q.random())
for s in(-1,1): [caja(s*(2.3+f*1.22),-3.4,-.88+f*.275,1.22,8.6,.10+f*.55,(cr,az,cr,ro_)[f],None,.05) for f in range(4)]
PS={}; F_={}
for i in range(I0,47): PS[i]=pais(SEC[i-I0],r)
for i,p in PS.items(): 
    if p: p.fuera()
def sal(i): m=i+7; return (m if m<=36 else 44+(m-36)/2)                                  # tiempo de salida
CH=[Conf(26,CO6,k,.07) for k in range(3)]; CG=Conf(170,CO6,9,.12)
# planeta final
GI=vac(0,0,-60); mt=D.materials.new('tierra'); mt.use_nodes=True; n_=mt.node_tree; bs=next(x for x in n_.nodes if x.type=='BSDF_PRINCIPLED'); nz=n_.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=1.35; nz.inputs['Detail'].default_value=4; tc=n_.nodes.new('ShaderNodeTexCoord'); n_.links.new(tc.outputs['Object'],nz.inputs['Vector']); cr_=n_.nodes.new('ShaderNodeValToRGB'); e=cr_.color_ramp.elements; e[0].position=.52; e[0].color=(*lin('#2a8fe8'),1); e[1].position=.55; e[1].color=(*lin('#4fc55a'),1); n_.links.new(nz.outputs[0],cr_.inputs[0]); n_.links.new(cr_.outputs[0],bs.inputs['Base Color']); bs.inputs['Roughness'].default_value=.35; bs.inputs['Coat Weight'].default_value=.5
TI=Pais('us',1.9,None,m=mt); GB_=esf(0,0,-90,1.9,BLA_,None,n=96); GP=vac(0,0,-90); torno([(1.5,0),(2.2,.25),(2.3,.8),(1.6,1.2),(.5,1.3)],am,GP,n=64); torno([(.5,1.2),(.5,12)],plata,GP,n=32)
area(-5,-8,9,0,-1,.5,900,6,(1,.95,.88)); area(6,-3,7,0,0,.5,420,5,(.85,.93,1)); LR=area(0,-6,7,0,0,1,0,4,(1,.15,.1))
FL={'pl':1,'mc':1,'id':1}
def pinta(t):
    b=t/B; m=reloj(b); f=.42 if 44<=b<52 else 1; k0=math.floor(m+1e-6); S_=k0+ss((m-k0-.42)/.5) if m<52 and not 36<=b<44 else m
    mv=m-k0; fin=b>=54; bb=b-math.floor(b)
    # prensas: abajo justo en el tiempo
    def ba(x): return max(math.exp(-((1-x)/.10)**2) if x>.6 else 0,math.exp(-(max(0,x-.10)/.16)**2) if x<=.6 else 0)
    par=36<=b<44; d=ba(mv) if not par else (0 if b<40 else ba((b*2)%1)*.8); d=d if b<52 else 0
    if b<.35: d=1-cl(b/.35)
    PR.location.z=2.55-(2.55-r*2+.05)*d; CA.location.z=2.75-(2.75-r*2-.05)*(d if not par else 0)
    if 36.0<=b<36.3: CA.location.z=2.75-(2.75-r*2-.05)*(1-cl((b-36)/.3))
    for j,o in enumerate(LIS): o.location=(0,8.4-((j*.8+S_*SP)%19.2),-.09)
    for (g,v) in EN: g.rotation_euler=(0,0,(paso(b,.0,.35))*v*.42)
    for x in LAM: bri(x,8*(int(b*4)%2==0) if 40<=b<52 else .3)
    LR.data.energy=900*(int(b*4)%2==0) if 40<=b<52 else 0
    for o in BLK: lejos(o)
    nb=0
    for i in range(I0,47):
        s=S_-i; k=m-i; P=PS[i]
        if s<-.98: 
            if P: P.fuera()
            else: lejos(F_[i])
            continue
        apl=0
        if s<0:   # cae del tubo
            u=cl((s+1)); y,z=esq(0),(1-((u-.55)/.45)**2)*0+(4.2*(1-((u-.5)/.5)**2) if u>.5 else 4.2)
            if u<.5: z=4.2
        else: y,z=esq(min(s,7)),0
        tp=math.floor(k+1e-6); e=(k-tp)*B*(.5 if b>=44 else 1)
        if tp in(0,2,4) and k>=tp and not(par and tp!=4): apl=.30*math.exp(-9*e)*math.cos(e*24)
        if k<4-1e-6 or P is None:
            o=None
            if k<2-1e-6:
                if nb<9: o=BLK[nb]; nb+=1
                if P is None: lejos(F_[i])
            else:
                if P: o=None; P.fuera(); P.g.location=(0,y,z+r*(1-apl)); P.g.scale=(r*(1+apl*.5),)*2+(r*(1-apl),); P.cara.location=(0,0,-80); P.g.rotation_euler=(0,0,0); P.h.rotation_euler=(0,0,0)
                else: o=F_[i]
            if o and P is None and k>=7: 
                u=(b-sal(i))/1.2; o.location=(math.sin(i*2.1)*5*u,esq(7)-1*u,.6+9*u-4*u*u) if 0<=u<1 else (0,0,-90); o.scale=(r,)*3; continue
            if o: o.location=(0,y,z+r*(1-apl)); o.scale=(r*(1+apl*.5),)*2+(r*(1-apl),)
            continue
        P.cara.location=(0,0,0); c=SEC[i-I0]; ts=sal(i); fa=i*1.7
        if b>=ts-1e-6 and k>=7-1e-6:
            u=(b-ts)/1.0; idx=(i-I0); X=SI[idx%len(SI)]
            if idx>=len(SI): 
                X=(math.sin(i*2.1)*7,-3,-3); 
                if u>=1: P.fuera(); continue
            if u<1: P.pon((X[0]*u,esq(7)+(X[1]-esq(7))*u),t,z0=0+(X[2])*u,salta=2.6*4*u*(1-u),gira=0,incl=6.283*u*(1 if X[0]>0 else -1),op=.9,sm=.9,cej=(.9,0),ojo=1.2)
            else:
                h=abs(math.sin(math.pi*b)); gr=(i%2==int(b)%2) or b>=64; ho=(.55 if fin else .28)*h*(gr if b<64 else 1)
                if 40<=b<52: P.pon(X[:2],t,z0=X[2],salta=.05*abs(math.sin(t*20+i)),gira=-.9 if X[0]>0 else .9,mira=(0,0),op=.4,sm=-.6,cej=(1,.4),ojo=1.25,fase=fa,incl=.05*math.sin(t*26+i))
                else: P.pon(X[:2],t,z0=X[2],salta=ho,apl=.16*max(0,1-h*5)*gr,gira=(-.25 if X[0]>0 else .25) if fin else (-.7 if X[0]>0 else .7),mira=(0,.4 if b>=56 else 0),op=.7*(ho>.15) if fin else .2,sm=1,cej=(.7,0),ojo=1.1,fase=fa,incl=.16*math.sin(math.pi*b+i))
            continue
        # en la cinta, con cara
        kw=dict(gira=.5*math.sin(fa)*(k>4.6),mira=(.5*math.sin(t*2+i),0),sm=.8,op=.55*math.exp(-3*max(0,k-4.1)),cej=(.6+.4*math.exp(-3*(k-4)),0),ojo=1.05+.2*math.exp(-4*(k-4)))
        sl=0
        if par and c in FL:
            g=b-36; tu=int(g)
            if c=='pl': G_=[0,.9,.9,0,.9,.9,.9,.9]; kw=dict(gira=0,sm=.5,op=0,cej=(.3,0),ojo=1.)
            kw=dict(mira=(0,0),sm=-.1,op=0,cej=(.5,0),ojo=1.05)
            if g>=1: kw.update(gira={'pl':2.6*0+.0,'mc':0,'id':0}[c],mira={'pl':(0,1),'mc':(0,-.6) if tu%2 else (0,1),'id':(0,-1)}[c],cej=(1.,0),ojo=1.25,sm=-.2)
            if g>=2: kw.update(op=.0 if tu<3 else .8,sm=-.5,cej=(1,.25),ojo=1.35); sl=.35*abs(math.sin(math.pi*g)) if tu>=3 else 0
        P.pon((0,y),t,z0=z,salta=sl,apl=apl,fase=fa,**kw)
    kk=math.floor(m+1e-6)
    for j,st_ in enumerate((2,4)): CH[j].pon(t,(kk*B if b<36 else (36*B if b<44 else (44+(kk-36)/2)*B)) if b<52 else -9,(0,esq(st_)-.3,.9),.42,.9,dur=.9)
    CH[2].pon(t,-9,(0,0,0))
    # final: el planeta
    if b>=52:
        PR.location.z=CA.location.z=2.7+9*ss((b-52)/2); PO.location.z=-7*ss((b-52.2)/2.4); PR.location.z+=(90 if b>54 else 0); CA.location.z+=(90 if b>54 else 0)
    YG=1.2
    if b>=56:
        g=(t-56*B); z=max(0,7*(1-((t-55.0*B)/(1.0*B))**2)) if b<56 else 0; ap=.22*math.exp(-6*g)*math.cos(g*18)
        if b<64: GB_.location=(0,YG,.0+1.9*(1-ap)); GB_.scale=(1.9*(1+ap*.5),)*2+(1.9*(1-ap),); TI.fuera()
        else: g=t-64*B; ap=.34*math.exp(-6*g)*math.cos(g*17); lejos(GB_); TI.pon((0,YG),t,z0=0,salta=.5*abs(math.sin(math.pi*(b)))*(b>65),apl=ap,sm=1,op=.9,cej=(.8,0),ojo=1.15,gira=.12*math.sin(math.pi*b))
        zs=[7.4,6.7,6.0,5.3,4.6]; kk=int(cl(b-59,0,4)); z=zs[kk]+(.12*math.exp(-9*(b-60-max(0,kk-1)))*math.sin(b*60) if b>60 else 0)
        if b>63.4: z=mix_(z,3.55,cl((b-63.72)/.28)**2) if b<64 else 3.55+4.5*ss((b-64.25)/1.2)
        GP.location=(0,YG,z)
    elif b>=55: u=b-55; GB_.location=(0,YG,1.9+8*(1-u*u)); GB_.scale=(1.9,)*3; lejos(GP); TI.fuera()
    else: lejos(GB_); lejos(GP); TI.fuera()
    CG.pon(t,64*B,(0,YG,4),.9,3.4,suelo=-.85)
    sac=.045*(pul([k*B for k in range(0,37)],t,11) if b<37 else 0)+vib(t,[(56*B,.14),(64*B,.30)])+(.03*math.sin(t*50) if 44<=b<52 else 0)
    v=lambda a,z:(b-a)/(z-a); y2,y4=esq(2),esq(4)
    if b<8: u=v(0,8); camara((3.9-.5*u,y2-3.0,2.0),(0,y2+.05,.95),36+3*u,t,sac)
    elif b<16: u=v(8,16); camara((3.4-1.8*u,-12.4,5.2),(0,-.6,.75),46,t,sac)
    elif b<24: u=v(16,24); camara((.5-.9*u,y4-4.7,3.0),(0,y4+.1,.95),40,t,sac)
    elif b<32: u=v(24,32); camara((-2.4+4.8*u,-16.4,4.0),(0,-3.6,.9),50,t,sac)
    elif b<34: camara((3.6,y2-3.0,2.0),(0,y2+.05,.95),40,t,sac)
    elif b<36: camara((.4,y4-4.7,3.0),(0,y4+.1,.95),40,t,sac)
    elif b<40: u=v(36,40); camara((2.9-.5*u,esq(5)-4.3,3.7),(.05,esq(5)+.1,.62),43,t)
    elif b<44: u=v(40,44); camara((3.7,y2-3.4+.6*u,2.5),(0,y2,1.35),33,t,.02*math.sin(t*44))
    elif b<52: u=v(44,52); camara((-2.4+4.6*u,-14.6-1.5*u,5.6+1.0*u),(0,-1.4,.7),46,t,sac)
    elif b<56: u=v(52,56); camara((-1+2*u,-15.2,4.4),(0,-2.4,.9),49,t,sac)
    elif b<60: u=v(56,60); camara((1.2-1.2*u,-15.2,3.6),(0,0,2.1),47,t,sac)
    else: u=v(60,68); camara((0,-15.2+1.6*ss(u),3.6),(0,0,2.1),47,t,sac)
def mix_(a,b,u): return a+(b-a)*u
if __name__=='__main__': corre(pinta)
