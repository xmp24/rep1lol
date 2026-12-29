from mates import *

VOZF='/home/claude/cortos/vo.json'
VOZ=[('e0','N',.05),('e1','FR',2.45),('e2','US',4.85),('e3','BR',7.85),('e4','DE',10.25),('e5','IN',14.15),('e6','N',15.5),('e7','US',16.5),('e8','IN',19.05),('e9','DE',19.95)]
CORTES=[13.95,16.4,18.95]; DUR=23.6; CAIDA=22.25
TF,TU,TB,TD,TI=2.0,4.55,7.45,9.95,14.0
def cab(t):
    """altura de la cabina"""
    if t>=CAIDA: u=t-CAIDA; return -8.5*u*u-1.2*u if u<.95 else max(0,9*(1-eo((u-.95)/.40)))
    s=sum(-.07*mue(t-a,3.2,6) for a in(TF+.35,TU+.45,TB+.45,TD+.4)); s+=-.22*mue(t-19.35,2.6,5)*(t>19.35); return s+(.03*math.sin(t*61) if t>19.4 else 0)
def puerta(t):
    """0 abierta .. 1 cerrada"""
    a=.78*ss((t-17.0)/1.7) if t<19.05 else .78-.50*ss((t-19.05)/.25); 
    if t>CAIDA: a=max(0,.28*(1-ss((t-CAIDA)/.3)))
    return a
def cam(t):
    i,q=corta(t,[(0,)]+[(c,) for c in CORTES]); s=.05*vib(t,[(TU+.45,1),(TB+.45,.7),(TI+.5,.6),(CAIDA,2)])
    p,o,l=[((0,-9.2+.10*q,1.9),(0,1,1.95),74),((.35,-10.2+.15*q,1.75),(.52,0,1.85),62),((-.40,-6.4+.12*q,1.6),(-.12,1,1.45),66),((0,-9.6+.18*q,1.8),(0,1,1.80),72)][i]
    return (p[0],p[1],p[2]+s),(o[0],o[1],o[2]+s),l
def cae(t,t0,d=.42,h=1.): u=(t-t0)/d; return h*(1-u*u) if u<1 else 0
def CH(t):
    z=cab(t) if t<CAIDA+.95 else -30; ap=ss((t-TU-.3)/.3); D={}
    def b(r,t0,k=.20): s=1-k*math.exp(-7*max(0,t-t0))*math.cos((t-t0)*20)*(t>t0); return (r/s**.5,r/s**.5,r*s)
    fx=-3.4+(2.55-.0)*0
    u=ss((t-TF+.45)/.6); x=(1-u)*-3.0+u*(-.30-.62*ap); y=(1-u)*-1.2+u*1.05; h=salto(t,TF-.35,.5,.62); D['FR']=((x,y,.60+h+z*(u>=1)),b(.60,TF+.25),(1-u)*-2.2)
    u=ss((t-TU+.35)/.75); x=(1-u)*3.8+u*.52; y=(1-u)*-1.3+u*1.12; D['US']=((x,y,.82+salto(t,TU-.3,.35,.7)+z*(u>=1)),b(.82,TU+.42,.14),(1-u)*2.6)
    u=ss((t-TB+.35)/.72); x=(1-u)*-3.4+u*-.52; y=(1-u)*-1.4+u*1.15; D['BR']=((x,y,.72+u*1.18+1.5*4*u*(1-u)*.7+z*(u>=1)),b(.72,TB+.4,.18),(1-u)*-2.4+.05*math.sin(t*2)*(u>=1))
    u=ss((t-TD+.35)/.70); x=(1-u)*3.4+u*.66; y=(1-u)*-1.4+u*.98; D['DE']=((x,y,.52+u*1.62+1.4*4*u*(1-u)*.6+z*(u>=1)),b(.52,TD+.4,.18),(1-u)*2.4)
    i=eo((t-TI)/.75); e=ss((t-19.05)/.7); x=5.6*(1-i)+1.75*i-1.60*e; y=-2.6+2.55*e; r=1.42; s=1+.02*math.sin(t*3); fu=t-CAIDA
    D['IN']=((x,y,r*s+.18*abs(math.sin(t*7))*(19.05<t<19.7)+(z if e>=1 else 0)),(r/s**.5,r/s**.5,r*s),(1-i)*3.2)
    if e>0:
        k=e*(t<CAIDA+.95); 
        for c,dx,dz,sq in(('FR',-.10,0,.86),('US',.10,.0,.88),('BR',-.08,.32,.92),('DE',.10,.30,.9)): P,S_,ro=D[c]; D[c]=((P[0]+dx*k,P[1]+.35*k,P[2]+dz*k),(S_[0]*(1-(1-sq)*k),S_[1],S_[2]*(1+.10*k)),ro+.12*math.sin(t*23)*k*(c in('DE','BR')))
    if t>=CAIDA+.95: D={c:((0,0,-40),S_,0) for c,(P,S_,ro) in D.items()}
    return D
def ve(c,t):
    if t>CAIDA+.20: return False
    return t>dict(FR=TF-.45,US=TU-.35,BR=TB-.35,DE=TD-.35,IN=TI)[c]
GES=dict(FR=[(0,'feliz'),(TU+.3,'meh'),(TB+.4,'enfado'),(TI+.5,'sorpresa'),(16.4,'miedo'),(19.2,'susto')],US=[(0,'alucina'),(6.9,'listo'),(TI+.5,'sorpresa'),(16.4,'miedo'),(19.2,'susto')],BR=[(0,'alucina'),(10.0,'feliz'),(TI+.5,'sorpresa'),(16.4,'miedo'),(19.2,'susto')],DE=[(0,'miedo'),(12.4,'listo'),(TI+.5,'sorpresa'),(16.4,'miedo'),(19.2,'susto')],IN=[(0,'feliz'),(16.4,'feliz'),(19.05,'alucina')])
def mira(c,t):
    if c=='IN': return (-.35,-.1) if t<18.9 else (0,.1)
    if t<TI: return {'FR':(.8,0) if TU-.2<t<TU+2.6 else (.1,-.8) if TB<t<TB+2.4 else (0,0),'US':(0,0) if t<TB else (-.6,-.5) if t<TD else (.3,-.8),'BR':(0,0),'DE':(0,0)}[c]
    return (.35,.25) if c!='US' or t<16.4 else (.7,0)
def FRENTE(c,t): return (0,-1,0)
POB=[(TF+.3,68),(TU+.45,408),(TB+.45,621),(TD+.4,705),(19.4,2168)]
_I=[]
def despues(cx,K,t):
    import arte as A, hud3
    if not _I: _I.extend(hud3.lineas(VOZF,VOZ))
    v=0; tt=-9
    for a,n in POB:
        if t>=a and t<CAIDA+.95: u=eo((t-a)/.45); v=v+(n-v)*u; tt=a
    mal=v>1000; x,y=540,262; p=1+.10*math.exp(-7*(t-tt)); par=mal and int(t*6)%2
    cx.save(); cx.translate(x,y); w,h=900,250; r=36
    for q,co in((8,(.05,.04,.09)),(0,(.16,.10,.12) if not par else (.55,.05,.07))):
        cx.new_sub_path(); cx.arc(w/2-r+q,-h/2+r-q,r,-math.pi/2,0); cx.arc(w/2-r+q,h/2-r+q,r,0,math.pi/2); cx.arc(-w/2+r-q,h/2-r+q,r,math.pi/2,math.pi); cx.arc(-w/2+r-q,-h/2+r-q,r,math.pi,1.5*math.pi); cx.close_path(); cx.set_source_rgba(*co,.96 if q==0 else .8); cx.fill()
    cx.restore(); hud3.rotulo(cx,A,'MAX 1,000,000,000 PEOPLE',x,y-48,54,(1,.86,.35),1,.16); s=f'{int(round(v))*1000000:,}' if v>.5 else '0'; hud3.rotulo(cx,A,s,x,y+78,118 if v<1500 else 112,(1,.30,.25) if mal else (.45,1,.55),p,.14)
    if mal and t<CAIDA+.5: hud3.rotulo(cx,A,'OVERLOAD!',540,480,128,(1,.25,.22),1+.08*math.sin(t*18),.22)
    hud3.sub(cx,A,_I,t)
def ocl(t):
    a=puerta(t); return [] if a<.02 else [((s*(2.45-1.64*a),.30,-.1),(s*(2.45-1.64*a),.30,3.76),.82,.82) for s in(-1,1)]
