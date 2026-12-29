import sys
from vivo import *
q=random.Random(6); ma=mat('#8f5a30',.45,co=.4,bump=.15,esc=7,var=.10); mo=mat('#e0b050',.3,me=.9); RJ=mat('#a3242f',.85,bump=.15,esc=30,var=.06); CR=mat('#f3e8d3',.7,bump=.05,esc=20)
# suelo de damero
for i in range(-9,10):
    for j in range(-8,11): caja(i*1.1,j*1.1,-.05,1.09,1.09,.1,mat('#efe4cf' if (i+j)%2 else '#7d3a3a',.16,co=.9,var=.04,esc=3),None,.008)
# pared curva con ventanas
R0=9.2
for i in range(25):
    a=math.pi*(-.06+1.12*i/24); x,y=R0*math.cos(a),R0*math.sin(a)-.5; w=vac(x,y,0); w.rotation_euler=(0,0,a-math.pi/2)
    if i%4==2:
        caja(0,.35,3.0,1.0,.05,3.3,mat('#bfe3ff',.5,em=2.6),w,0); [caja(s*.60,0,3.0,.22,.4,3.6,mo,w,.04) for s in(-1,1)]; caja(0,0,4.85,1.45,.42,.22,mo,w,.05); caja(0,0,1.25,1.45,.5,.18,mo,w,.05); caja(0,.1,3.0,.07,.1,3.3,mo,w,0); caja(0,.1,3.3,1.0,.1,.07,mo,w,0); caja(0,.1,.55,1.42,.3,1.2,ma,w,.03); caja(0,.1,6.0,1.42,.3,2.1,RJ,w,.02)
        for s in(-1,1): [esf(s*(.80+.09*k),-.12,3.1,1,mat('#c2303c',.8),w,(.085,.10,2.0),12) for k in range(4)]
    else: caja(0,.1,3.6,1.42,.3,7.2,RJ,w,.02); caja(0,-.02,.65,1.42,.24,1.3,ma,w,.03); caja(0,-.12,1.32,1.42,.14,.10,mo,w,.03); (torno([(.20,1.3),(.17,1.5),(.15,6.2),(.21,6.4)],CR,w,0,-.25,0,n=20) if i%2 else None)
# lámpara
LA=vac(0,1.0,5.6)
for rr,z,nn in((1.7,0,14),(1.0,.55,9)):
    tubo([(rr*math.cos(a),rr*math.sin(a),z) for a in [k*2*math.pi/28 for k in range(30)]],.05,mo,LA)
    for k in range(nn): a=k*2*math.pi/nn; torno([(.05,.02),(.05,.22)],mat('#fffaf0',.6),LA,rr*math.cos(a),rr*math.sin(a),z,n=10); esf(rr*math.cos(a),rr*math.sin(a),z+.29,.05,mat('#ffd98a',.4,em=22),LA,(1,1,1.6),10)
caja(0,0,2.2,.06,.06,4.4,mo,LA,0); punto(0,.8,4.9,330,(1,.82,.55),.8)
# mesa redonda y desayuno
torno([(.55,0),(.40,.12),(.30,.55),(.62,.74),(2.75,.78),(2.85,.82),(2.85,.90),(2.78,.93)],ma,None,0,1.0,0,n=72); torno([(2.5,.931),(2.5,.937)],mat('#fdf6e8',.8,bump=.05,esc=30),None,0,1.0,0,n=72); torno([(2.42,.938),(2.38,.940)],mo,None,0,1,0,n=72)
loza=mat('#ffffff',.2,co=.8); ZM=.94
def taza(x,y,c):
    v=vac(x,y,ZM); torno([(.16,0),(.19,.02)],loza,v,n=24); torno([(.055,.02),(.10,.08),(.105,.17),(.092,.17),(.085,.10)],mat(c,.25,co=.7),v,n=24); torno([(.09,.145),(.09,.15)],mat('#5a3018',.3),v,n=20); tubo([(.10,0,.14),(.16,0,.13),(.15,0,.07),(.09,0,.07)],.014,mat(c,.25,co=.7),v); return v
OB=[taza(1.0+.55*math.cos(a)*3.0-1.0,1.0+2.05*math.sin(a),c) for a,c in [(k*2*math.pi/9+.2,q.choice(['#e8604c','#4aa8c9','#ffd23f','#5fb04a','#ffffff'])) for k in range(9)]]
def plato(x,y): torno([(.20,0),(.30,.03),(.29,.045)],loza,None,x,y,ZM,n=36)
cr=mat('#d98f3a',.55,co=.3,bump=.2,esc=16,var=.12)
for x,y in((-.9,.15),(.85,.1),(-1.5,1.3),(1.6,1.5),(0,2.3)):
    plato(x,y)
    for k in range(3):
        for j in range(7): a=(j-3)*.36; esf(x+.10*k-.10+.13*math.sin(a),y-.06+.05*k-.10*math.cos(a)+.05,ZM+.09+.05*k,.055*(1-.17*abs(j-3)),cr,None,(1.15,1,1),12)
plato(.05,-.55); [torno([(.17,0),(.19,.02),(.17,.04)],mat('#e6b05a',.6,var=.1),None,.05,-.55,ZM+.03+.042*k,n=28) for k in range(6)]; caja(.05,-.55,ZM+.32,.10,.10,.05,mat('#ffe680',.4,co=.4),None,.015,rz=.4)
fr=vac(-.35,1.15,ZM); torno([(.18,0),(.10,.05),(.10,.10),(.42,.24),(.40,.25)],loza,fr,n=36); [esf(.22*math.cos(a)*u,.22*math.sin(a)*u,.31+.10*(1-u),.10,mat(c,.4,co=.4),fr,n=18) for a,u,c in((0,1,'#ff8a2a'),(1.3,1,'#e33b3b'),(2.6,1,'#ff8a2a'),(3.9,1,'#7ac142'),(5.2,1,'#ffd23f'),(0,0,'#e33b3b'))]
for x,y,c in((.55,1.25,'#ff9d2e'),(-1.15,.75,'#f7f2e6')): torno([(.10,0),(.13,.05),(.12,.24),(.08,.30),(.09,.34)],mat(c,.15,co=.9),None,x,y,ZM,n=28)
VA=[esf(0,0,-9,.05,mat('#ffffff',1,em=.4),None,n=10) for _ in range(0)]
# países sentados: (x,y,r)
def silla(x,y,g): v=vac(x,y,0); v.rotation_euler=(0,0,g); caja(0,0,.42,1.0,.9,.12,RJ,v,.05); caja(0,.46,1.15,1.05,.14,1.7,ma,v,.06); caja(0,.37,1.2,.82,.08,1.3,RJ,v,.05); [caja(a*.42,b*.38,.2,.1,.1,.4,ma,v,.02) for a in(-1,1) for b in(-1,1)]; [esf(s*.46,.46,2.05,.09,mo,v,n=14) for s in(-1,1)]
SITIO={}
L_=[('de',gafas),('es',None),('gb',chistera),('br',gorra()),('mx',None),('us',None),('it',None),('fr',boina),('ar',None)]
for k,(c,g) in enumerate(L_): a=math.pi*(-.02+1.04*k/8); x,y=3.85*math.cos(a),1.0+3.45*math.sin(a); SITIO[c]=(Pais(c,{'us':.92,'mx':.84,'br':.82}.get(c,.78),g),x,y,-(math.atan2(y+6.5,x*1.0)-math.pi/2)*.0+x*.10*0,k); silla(x,y+.1,a-math.pi/2)
# Suiza con libreta, delante a la derecha
CH_=Pais('ch',.60,None); silla(2.75,-1.75,-2.4) if 0 else None
LB=vac(); caja(0,0,0,.56,.05,.70,mat('#a3282d',.5,co=.3),LB,.02); caja(0,-.035,0,.50,.05,.64,mat('#fffdf4',.8),LB,.01); RG=[caja(-.02,-.064,.22-.085*k,.36,.006,.022,mat('#2b3a6b',.6),LB,0) for k in range(6)]
LP=vac(); m_=mat('#ffd23f',.4,co=.4); torno([(.032,0),(.032,.42)],m_,LP,n=6,liso=False); torno([(.002,-.09),(.032,0)],mat('#e9c79a',.6),LP,n=6); torno([(.034,.42),(.034,.50)],mat('#ff7fa6',.6),LP,n=12)
CRO=vac(); torno([(.50,-.06),(.54,-.04),(.54,.04),(.50,.06)],mo,CRO,n=48).rotation_euler=(math.pi/2,0,0); torno([(.47,-.05),(.47,.075)],loza,CRO,n=48).rotation_euler=(math.pi/2,0,0); torno([(.06,.54),(.06,.66),(.11,.67),(.11,.74)],mo,CRO,n=16); [caja(.40*math.sin(k*math.pi/6),-.088,.40*math.cos(k*math.pi/6),.03 if k%3 else .05,.01,.03 if k%3 else .07,mat('#17171f',.5),CRO,0) for k in range(12)]; AG=vac(0,-.10,0,CRO); caja(0,0,.17,.035,.012,.38,mat('#d8343c',.4),AG,0)
cielo('#9fd0ff','#fff0d8',.42); sol(.95,2.6,1.6,(1,.90,.72)); area(-4,-7,6,0,1,1,430,5,(1,.93,.84)); area(5,-5,4,0,1,1,190,4,(.80,.90,1))
ORD={'mx':0,'us':1,'ar':2,'br':3,'es':4,'it':5,'fr':6,'gb':7,'de':8}; YO=31.62
def vida(c,x,y,r,k,t):
    """cada uno con su manera de moverse, mirando a quien habla"""
    f=k*1.7; w=dict(salta=0,incl=0,sm=.7,cej=(.3,0),mira=(0,0),gira=x*.10*-1*0+(-x*.13),ojo=1.,op=None)
    if c=='mx': w['salta']=.13*abs(math.sin(t*4.2)) if t<31.3 else 0
    if c=='ar': w['incl']=.09*math.sin(t*2.2)
    if c=='br': w['incl']=.12*math.sin(t*4.4); w['salta']=.05*abs(math.sin(t*4.4))
    if c=='us': w['salta']=salto((t+.3)%2.4,.4,.35,.5)
    if c=='es': w['ojo']=.72; w['incl']=.04*math.sin(t*1.1)
    if c=='it': w['gira']+=.25*math.sin(t*3.6); w['op']=.4*max(0,math.sin(t*9)) if t<28.9 else None
    if c=='fr': w['cab']=-.12; w['ojo']=.8; w['cej']=(.5,.1)
    if c=='gb': w['cej']=(.4,-.1); w['cab']=-.06
    if c=='de': w['gira']+=.35*round(math.sin(t*1.3)); w['cej']=(-.1,.15); w['sm']=.1
    if 29.0<t<31.5 and c!='mx': w['mira']=(cl((0-x)*.4,-1,1),.15); w['op']=0
    if t>=YO-.02 and t<32.95:
        g=t-YO; w.update(op=None if c in('ar','us','it','fr','es','de','br') else .9*ss(g/.06)*(1-ss((g-.65)/.15)),salta=salto(g,.0+.02*(k%3),.75+.12*(k%3),.62)+salto(g,.68,.25,.35),cej=(.2,.45),ojo=1.12,sm=.3,incl=0,mira=(0,.1),gira=-x*.13)
    elif t>=32.95 and t<34.75: w.update(op=0,sm=-.5,cej=(-.5,.5),ojo=.85,mira=((-1 if k%2 else 1)*.9,0),salta=0,gira=-x*.13+(-.35 if k%2 else .35))
    elif 34.75<=t<37.3: w.update(op=0,sm=.0,cej=(.6,-.1),mira=(cl(1.0-x*.2,-1,1)*.8,-.35),salta=0)
    elif t>=37.3: w.update(op=0.55*max(0,math.sin(t*7+f))**2,sm=.1,cej=(-.2,.4),mira=((-1 if k%2 else 1)*.8,0),gira=-x*.13+.3*math.sin(t*2+f))
    return w
def pinta(t):
    for c,(p,x,y,_,k) in SITIO.items(): p.pon((x,y),t,z0=.50,fase=k,**vida(c,x,y,p.r,k,t))
    e=ss((t-34.6)/.45); hx,hy=2.05,-1.75
    if t<41.5: CH_.pon((hx,hy),t,z0=.0,fase=5,salta=salto(t,34.75,.20,.3)*1+.03*abs(math.sin(t*11))*(t>38),sm=.45,cej=(.55,-.25),gira=-.15 if t<37.3 else -.05,mira=(-.35,.25) if t<36.0 else (-.5,-.55) if t<39.2 else (0,.05),cab=.0 if t<37.3 else .06,op=None,w=.24) if t>28.0 else CH_.fuera()
    lx=1.20; LB.location=(lx,hy-.42,.62+.02*math.sin(t*2)) if t>28 else (0,0,-9); LB.rotation_euler=(-.25,.06,.25); esc=(t>37.6)
    n_=6*cl((t-37.6)/2.6) if esc else 0
    for i,o in enumerate(RG): u=cl(n_-i); o.scale=(max(.001,u),1,1); o.location.x=-.02-.18*(1-u)
    i=min(5,int(n_)); u=n_-i; LP.location=(lx-.19+.36*u*.95+.12,hy-.58,.80-.085*i+.02*math.sin(t*30)*esc) if t>28 else (0,0,-9); LP.rotation_euler=(.35,-.30,.0)
    g=t-32.95; CRO.location=(0,-2.6,1.55+.0) if 0<g<1.75 else (0,0,-9); CRO.scale=(max(.01,mue(g,2.2,7)),)*3; CRO.rotation_euler=(0,.10*math.exp(-3*max(0,g))*math.sin(g*30),0); AG.rotation_euler=(0,2*math.pi*(4*cl(g/1.0))/60*3.2,0)
    for i,v in enumerate(OB): v.location.z=ZM+(salto(t,YO+.05+.02*(i%4),.22,.34)+salto(t,YO+.42,.10,.25)); v.rotation_euler=(.12*math.sin(t*40+i)*(YO<t<YO+.8),0,0)
    sac=vib(t,[(YO+.02,.07),(YO+.62,.05)])
    if t<28.95: u=ss((t-23.6)/5.2); camara((-3.4+3.2*u,-7.9+1.1*u,4.0-1.8*u),(0,1.6,1.55-.10*u),25+2*u,t)
    elif t<31.55: u=(t-28.95)/2.6; camara((-.05,-1.15+.4*u,1.95),(0,4.2,1.45),31,t)
    elif t<32.95: camara((0,-6.6,2.0),(0,1.9,1.55),25,t,sac)
    elif t<34.72: u=(t-32.95)/1.8; camara((0,-6.3+.3*u,1.85),(0,0,1.5),30,t)
    elif t<37.32: u=(t-34.72)/2.6; camara((1.0,-6.0+.35*u,1.05),(1.35,-1.0,.92),30,t)
    else: u=ss((t-37.32)/3.9); camara((1.25-.10*u,-5.0+1.0*u,1.05),(1.60-.05*u,-1.6,.68),33,t)
if __name__=='__main__': corre(pinta)
