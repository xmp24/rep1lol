import sys
from vivo import *
DIA='dia' in sys.argv
if DIA: sys.argv.remove('dia')
q=random.Random(5); YL=.55
# valle
n=90; v=[]
def hg(x,y): 
    k=ss((abs(x)-3.2)/3.5)*ss((y+9)/6) if y<30 else 1
    return k*(.16*math.sin(x*.8+1)*math.cos(y*.6)+.10)+ss((y-10)/18)*(2.6+1.5*math.sin(x*.16+.6))*(.35+.65*ss((abs(x)-2.2)/7))-.03
for j in range(n):
    for i in range(n): x,y=-36+72*i/(n-1),-9+52*j/(n-1); v.append((x,y,hg(x,y)))
malla(v,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],mat('#5aa93c',.95,bump=.9,esc=9,var=.20),None,True,sub=1)
vv,ff=[],[]
for _ in range(9000):
    x,y=q.uniform(-10,10),q.uniform(-7,10)
    if abs(x)<3.0: continue
    a=q.uniform(0,3.14); h=q.uniform(.07,.17); k=len(vv); z=hg(x,y); dx,dy=math.cos(a)*.013,math.sin(a)*.013; vv+=[(x-dx,y-dy,z),(x+dx,y+dy,z),(x+q.uniform(-.05,.05),y+q.uniform(-.05,.05),z+h)]; ff.append((k,k+1,k+2))
malla(vv,ff,mat('#74c848',.9,var=.25,esc=3))
# carretera
caja(0,14,-.06,5.6,48,.12,mat('#4d5160',.85,bump=.35,esc=40,var=.10),None,.02)
for s in(-1,1): caja(s*2.62,14,.003,.10,48,.012,mat('#f3efe2',.7),None,0)
for i in range(16): 
    if abs(-8+i*2.4-YL)>.9: caja(0,-8+i*2.4,.003,.12,1.1,.012,mat('#ffd23f',.7),None,0)
for i in range(30): x=q.choice([-1,1])*q.uniform(4.6,17); y=q.uniform(5,20); arbol(x,y,q.uniform(2.4,4.6),q.choice(['#3f8f3a','#4fa23c','#2f7d44','#6aa83a']),None,i,hg(x,y)-.1)
for i in range(9): h=q.uniform(7,13); x=-34+i*8.5; torno([(h*.95,0),(h*.62,h*.34),(h*.30,h*.70),(0.05,h)],mat(q.choice(['#6d7fa8','#5f7199','#7c8db3']),.95,bump=.5,esc=1.2,var=.12),None,x,46,-1,n=11,liso=False); torno([(h*.33,h*.68),(h*.17,h*.86),(.04,h*1.012)],mat('#f4f7ff',.8),None,x,46,-1,n=11,liso=False)
flores(q,(3.1,8),(-3,6),60); flores(q,(-8,-3.1),(-3,6),60)
# línea blanca por trozos
LI=[(caja(-8+i*.25,YL,.012,.255,.44,.024,mat('#fbfaf3',.7,var=.05,esc=20),None,0),-8+i*.25) for i in range(65)]
# caseta
CS=vac(3.75,1.35,0); W_=mat('#f6efe0',.55,co=.2); RJ=mat('#d8343c',.5,co=.3)
caja(0,0,.06,1.9,1.7,.12,mat('#8d93a3',.8),CS); caja(0,0,.62,1.62,1.4,1.0,mat('#2f77c9',.5,co=.3),CS,.05); caja(0,.62,1.65,1.62,.12,1.1,W_,CS,.03)
for s in(-1,1): caja(s*.76,0,1.65,.10,1.4,1.1,W_,CS,.02); caja(s*.76,-.62,1.65,.14,.14,1.1,W_,CS,.02)
caja(0,-.72,1.13,1.75,.34,.07,mat('#b9773f',.45,co=.4,bump=.15,esc=8),CS,.02)
for i in range(7): caja(-.90+i*.30,-.05,2.30,.30,2.0,.14,RJ if i%2 else W_,CS,.03,rx=-.06)
FA=caja(0,-.05,2.12,.34,.34,.05,mat('#ffe9b8',.5,em=0 if DIA else 9),CS,.02); 
CT=vac(0,-1.02,2.62,CS); caja(0,0,0,1.5,.10,.40,mat('#24407a',.45,co=.4),CT,.06); texto3('FRONTERA',0,-.07,0,.27,mat('#ffffff',.6),CT,.015); [caja(s*.5,.05,-.25,.05,.05,.2,mat('#555b6b',.4,me=.7),CT,.01) for s in(-1,1)]
# barrera
PO=vac(2.35,YL-.55,0); caja(0,0,.55,.30,.30,1.1,mat('#e7e9ef',.45,co=.4),PO,.05); caja(0,0,1.13,.36,.36,.08,RJ,PO,.03)
BA=vac(); [caja(-.30-i*.52,0,0,.52,.13,.17,RJ if i%2 else W_,BA,.02) for i in range(9)]; esf(-4.9,0,0,.13,mat('#ffb52e',.3,em=0 if DIA else 5),BA)
# silla y bártulos
SI=vac(2.15,-1.35,0); ma=mat('#a9632f',.5,co=.3,bump=.2,esc=8); caja(0,0,.40,.95,.80,.08,ma,SI,.03); caja(0,.38,.80,.95,.07,.80,ma,SI,.04); [caja(a*.40,b*.33,.19,.08,.08,.40,ma,SI,.01) for a in(-1,1) for b in(-1,1)]
TE=vac(3.05,-1.25,0); caja(0,0,.30,.6,.6,.60,ma,TE,.03); torno([(.10,.60),(.13,.62),(.13,.80),(.11,.80)],mat('#f4f4f4',.3,co=.5),TE,n=24)
q2=random.Random(9)
# goma: rosa y, por el otro lado, blanca
GO=vac(); ro=mat('#ff7fa6',.62,co=.15,bump=.12,esc=26,var=.05); caja(-.62,0,0,1.9,1.25,.95,ro,GO,.20); caja(1.02,0,0,1.42,1.27,.97,mat('#f7f7f2',.85,bump=.12,esc=30),GO,.14); caja(.25,0,0,.95,1.30,1.0,mat('#3c74d8',.45,co=.4),GO,.05)
MI=[]; mr=[mat(c,.7) for c in('#ff7fa6','#ff97b8','#f0668f')]
for i in range(170): x=q2.uniform(-6.2,6.4); MI.append((esf(0,0,-9,q2.uniform(.028,.075),q2.choice(mr),None,(1.7,.75,.7),12),x,YL+q2.gauss(0,.42),q2.uniform(0,6.28),q2.uniform(.2,.9)))
BR=Pais('br',.78,gorra()); AR=Pais('ar',.82); MA=maleta('#7b4fc9'); MA.location=(0,0,-20)
CO_=Pais('co',.78); FI=[(Pais(c,r,g),maleta(k)) for c,r,g,k in(('it',.74,None,'#c8323c'),('jp',.70,None,'#3b7f6a'),('es',.76,None,'#d9a02c'),('fr',.74,boina,'#4b63c4'))] if DIA else []
if DIA:
    SI.location=(0,0,-20); TE.location=(4.6,-1.9,0); cielo('#4f9be8','#ffe2bd',.85); sol(.95,-.75,3.6,(1,.90,.74)); area(-5,-8,6,0,0,1,330,5,(1,.95,.88))
    ME=vac(1.15,-1.15,0); caja(0,0,.66,1.7,.80,.08,ma,ME,.03); [caja(a*.72,b*.30,.32,.09,.09,.64,ma,ME,.01) for a in(-1,1) for b in(-1,1)]; caja(0,-.36,.48,1.6,.05,.34,ma,ME,.02)
    SE=vac(); torno([(.20,0),(.20,.07),(.15,.10),(.06,.16),(.055,.34),(.11,.42),(.10,.52),(.02,.56)],mat('#8a2f2a',.35,co=.6),SE,n=32)
    PL=vac(.95,-1.28,.705); torno([(.30,0),(.36,.03),(.34,.04)],mat('#ffffff',.25,co=.7),PL,n=40); pa=mat('#d9964a',.7,bump=.3,esc=14,var=.15); caja(0,0,.10,.42,.36,.10,pa,PL,.05); caja(0,0,.165,.44,.38,.03,mat('#ffd23f',.5),PL,.01,rz=.12); caja(0,0,.195,.46,.39,.04,mat('#5fb04a',.7),PL,.01,rz=-.1); caja(0,0,.265,.42,.36,.11,pa,PL,.05); OK=texto3('OK',0,-.02,.325,.20,mat('#c01e2e',.6),PL,.004,rx=0); OK.rotation_euler=(0,0,.2)
    PS=[caja(.35+q.uniform(-.15,.15),-1.0+q.uniform(-.1,.1),.72+i*.035,.24,.32,.032,mat(q.choice(['#7a1f2b','#23407a','#2c6b45','#2a2a33']),.6),None,.008,rz=q.uniform(-.5,.5)) for i in range(9)]
else:
    cielo('#0c1a4a','#4a5fb0',.85); sol(.75,-.9,1.5,(.62,.74,1)); area(-5,-7,5.5,0,0,1,260,4,(.70,.80,1)); punto(3.75,.95,2.0,70,(1,.74,.40),.2); punto(2.7,-1.9,2.9,110,(1,.78,.5),.5); LU=esf(-11,55,24,2.5,mat('#fff6d8',1,em=2.4),None,n=40); r=random.Random(3); [esf(r.uniform(-50,50),58,r.uniform(13,48),r.uniform(.05,.13),mat('#ffffff',1,em=5),None,n=6) for _ in range(200)]
# tiempos de la goma
T0,T1=.0,2.95
def avance(t): return -7.4+15.2*ss(.10+.90*cl((t-T0)/(T1-T0)))
def hasta(t): return 99 if DIA or t>=T1 else avance(t)+.55
TB=next((k/60 for k in range(400) if avance(k/60)>-2.6),1)
def pinta(t):
    H=hasta(t)
    for o,x in LI: o.location.z=.012 if x>H else -.5
    if not DIA and t<4.0:
        s=math.sin(t*15); x=avance(t)+.55*s; u=cl((t-T1)/.8); GO.location=(x,YL,1.22+.10*abs(math.cos(t*15))+9*u*u); GO.rotation_euler=(.12*s,.34+.16*s,.10*math.sin(t*7)); GO.scale=(1.25,)*3
    else: GO.location=(0,0,-20)
    for i,(o,x,y,a,h) in enumerate(MI):
        if DIA: o.location=(x,y,.03)
        else: 
            tc=(x+7.4)/15.2*(T1-T0); u=(t-tc)/.5; o.location=(x-.9*(1-cl(u))*0+.0,y,.03+(h*4*u*(1-u) if 0<u<1 else 0)) if u>0 else (0,0,-9)
        o.rotation_euler=(0,0,a)
    if DIA: BA.location=(-3.3,2.2,.35); BA.rotation_euler=(.2,.62,2.5); BA.location=(-4.1,2.6,.12); BA.rotation_euler=(0,.05,2.6)
    else:
        u=t-TB
        if u<0: BA.location=(2.35,YL-.55,1.13); BA.rotation_euler=(0,.01*math.sin(t*15),0)
        elif t<7.75: BA.location=(2.35+3.0*u,YL-.55+3.2*u,1.13+8.6*u-3.4*u*u if u<2.2 else 40); BA.rotation_euler=(u*3,-u*9,u*5)
        else: w=t-7.75; z=7*max(0,1-w/.22); BA.location=(.05,1.7,4.95+z); BA.rotation_euler=(0,-math.pi/2+.10+.12*math.exp(-3*w)*math.sin(w*26),0)
    sac=0
    if not DIA:
        sac=.028*math.sin(t*15*2)*(t<T1)+vib(t,[(TB,.06),(7.97,.07)]); D_=2.05
        if t<D_: BR.pon((2.15,-1.42),t,z0=.44,op=.20+.16*math.sin(t*3.2),w=.16,ojo=.05,sm=.1,cej=(-.6,0),incl=.12,cab=.10,gira=-.15)
        elif t<3.30: g=salto(t,D_,1.05,.62); BR.pon((2.15-.35*cl((t-D_)/.6),-1.42-.35*cl((t-D_)/.6)),t,z0=.44*(1-cl((t-D_)/.6)),salta=g,op=.85,ojo=1.25,cej=(1,.1),sm=-.2,gira=-.35,mira=(-.8,.3))
        elif t<5.95: k=t-3.45; BR.pon((1.8,-1.77),t,salta=salto(t,4.55,.18,.3)+salto(t,4.9,.14,.3),sm=-.4,cej=(.9,-.35),ojo=1.15,gira=-.30+.55*ss((t-4.3)/.4),cab=.30*(1-ss((t-4.3)/.35)),mira=(-.5+1.0*ss((t-4.3)/.3),-.9+.9*ss((t-4.4)/.3)))
        else: BR.pon((1.35,-1.55),t,sm=-.2,cej=(.7,-.2),gira=-.55,mira=(-.8,.1),ojo=1.05+.25*(7.9<t<8.6),op=.5 if 7.95<t<8.5 else 0,salta=salto(t,7.97,.22,.3))
        if t>4.4: x=-1.9+.75*ss((t-5.0)/1.0); AR.pon((x,-.75),t,fase=2,incl=.07*math.sin(t*3.4),sm=-.05+.35*(t>8.6),cej=(.6,-.30*(t<8)),gira=.50*math.cos((t-6.1)*2.0)*(t<7.4)+.55*(t>=7.4),mira=(.7*math.cos((t-6.1)*2.4),.1) if t<7.6 else (.7,.35 if t<8.6 else .05),ojo=1.0+.2*(7.95<t<8.6),salta=salto(t,7.97,.28,.32)); MA.location=(x-1.05,-1.0,0); MA.rotation_euler=(0,.05*math.sin(t*3.4),.2)
        else: AR.fuera(); MA.location=(0,0,-20)
        if t<3.18: u=ss(t/3.1); camara((-3.1+3.1*u,-6.1-.5*u,1.25+.25*u),(-1.9+2.9*u,.4,1.05-.05*u),27,t,sac)
        elif t<5.95: u=(t-3.18)/2.7; camara((1.15,-4.75+.25*u,.95),(1.62,-1.5,.84),31,t,0,(1.8,-2.5,.8))
        else: u=(t-5.95)/3.3; camara((-.10-.12*u,-6.6+.35*u,1.30),(-.12,-.8,.95),33,t,sac)
    else:
        # aduana de día
        for k,(p,m) in enumerate(FI):
            i0=[41.2,42.0,42.9,44.0][k]; di=1 if k%2 else -1; x=di*(-6.2+1.9*(t-i0+1.2)); y=3.15+.32*k; h=[.20*abs(math.sin(t*6+k)),.04*abs(math.sin(t*9)),.12*abs(math.sin(t*5)),.09*abs(math.sin(t*7+1))][k]
            p.pon((x,y),t,fase=k,salta=h,gira=di*.75,mira=(di*.5,.1),sm=.8,incl=di*.10,op=.25*max(0,math.sin(t*5+k)) if k!=1 else 0); m.location=(x-di*1.0,y-.1,h*.5)
        BX,BY=(1.15,-.22); u=cl((t-54.18)/.16); 
        an=(.9,-.55) if t<53.95 else (.2,.1)
        BR.pon((BX,BY),t,z0=.36,sm=-.8+1.7*ss((t-54.4)/.5),cej=(.35+.4*(t>54.4),-.55*(t<54.3)),ojo=.88+.12*(t>54.3),gira=-.10+.35*math.sin((t-45)*.8)*(45<t<50.6)-.55*(50.75<t<53.9),cab=.16*(t<48.6)+.05,mira=(-.2,-.7) if t<47.0 else (.1,.0) if t<50.7 else (-.8,.15) if t<53.9 else (-.1,-.9) if t<54.9 else (-.5,.1),salta=salto(t,54.45,.16,.3)+salto(t,57.0,.20,.36))
        # sello: en el aire, dudando, y golpe
        g=t-53.95; z=1.02+.05*math.sin(t*2.6)+(.55*ss(g/.18) if g>0 else 0); x_=.36+.07*math.sin(t*1.7)
        if g>0: x_=.36+.59*ss(g/.18)+.95*ss((g-.55)/.5)
        if g>.22: z=1.02+1.57*0+max(.0,(1.57-1.02)*(1-((g-.22)/.09))) if g<.31 else 1.02+.42*ss((g-.42)/.18)-.70*ss((g-.85)/.35)
        SE.location=(x_,-1.34,z); SE.rotation_euler=(.10*math.sin(t*2),.20*math.sin(t*1.9)*(g<0),0); OK.location.z=.325 if g>.31 else -.2
        ap=ss((t-51.6)/.5) if t<54 else 1; PL.location=(-.95+1.9*ap if t>50.7 else -9,-1.34+.0*ap,.705+.25*math.sin(math.pi*ap)*(ap<1)); 
        X=-3.6+2.35*ss((t-49.9)/1.0); CO_.pon((X,-.75),t,fase=3,salta=.16*abs(math.sin((t-49.9)*7))*(t<50.9)+salto(t,53.1,.12,.3),sm=.9,cej=(.5,-.15),gira=.55,mira=(.7,.0 if t<51.5 else -.4),incl=.05*math.sin(t*2.6)); 
        if t<49.7: CO_.fuera()
        sac=vib(t,[(54.26,.05)])
        if t<44.95: u=(t-41.4)/3.5; camara((-3.4+1.1*u,-8.6+.6*u,2.4),(.55,.2,1.05),28,t)
        elif t<50.62: u=ss((t-45)/5.6); camara((.70,-5.15+.95*u,1.32),(1.0,-.4,1.12),36,t,0,(1.15,-1.1,.9))
        elif t<53.90: u=(t-50.62)/3.3; camara((-.9,-6.0+.25*u,1.45),(-.10,-.7,.92),36,t)
        elif t<54.92: camara((1.30,-3.55,1.62),(.98,-1.1,1.02),37,t,sac)
        elif t<58.05: u=(t-54.92)/3.1; camara((.55,-4.5+.25*u,1.18),(1.10,-.4,1.10),36,t,sac)
        else:
            u=ss((t-58.05)/2.3); camara((-1.15+.25*u,-3.0+1.75*u,1.25-.72*u),(-.95+.10*u,.45,.05),42,t)
            for i,(o,x,y,a,h) in enumerate(MI[:6]): o.location=(-1.25+.16*i,.32+.09*(i%3),.05+(.30*abs(math.sin((t-59.0)*6))*math.exp(-2.2*(t-59.0)) if i==2 and t>59 else 0)); o.scale=(.105*1.5,.105*.8,.105*.75)
            BR.pon((BX,BY),t,z0=.36,sm=.6); CO_.fuera(); [(p.fuera(),setattr(m,'location',(0,0,-20))) for p,m in FI]
if __name__=='__main__': corre(pinta)
