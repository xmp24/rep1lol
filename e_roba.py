from mates import *
VOZ=[('b0','AR',.62),('b1','MX',2.35),('b2','AR',5.75),('b3','MX',9.35),('b4','AR',11.95),('b5','MX',14.10)]
CORTES=[2.25,4.6,9.2,11.85,14.0,15.05]; DUR=16.3; RM,RA=.62,.66; MX0=(-1.2,2.05,1.36)
COME=[5.35,None,None]; PLATO=(.45,2.15,.98)
def cam(t):
    w=lambda k:.012*math.sin(t*1.3+k); i,q=corta(t,[(0,)]+[(c,) for c in CORTES])
    p,o,l=[((.35-.05*q,-3.9+.18*q,2.05),(.35,2.0,1.10),30),((-1.05,-1.35+.12*q,1.75),(-1.2,2.0,1.30),40),((1.05+.02*q,-1.85+.05*q,1.5),(1.05,1.7,.92),36),((-1.0,-1.5+.12*q,1.7),(-1.1,2.0,1.28),40),((1.35,-1.55+.22*q,1.2),(1.55,1.35,.80),40),((-1.0,-1.35+.1*q,1.7),(-1.2,2.0,1.32),40),((.45,-3.6+.1*q,2.0),(.55,2.0,1.05),30)][i]
    return (p[0]+w(0),p[1],p[2]+w(2)),o,l
def xa(t):
    if t<.5: u=t/.5; return 2.42-.05*u,2.75-1.35*u,1.95-1.29*u*u+.25*4*u*(1-u)*.5
    x,y=2.37,1.40
    for a,d in((.72,.24),(1.14,.24),(1.56,.24)):
        k=ss((t-a)/.30); x-=d*k; 
    z=RA+sum(salto(t,a,.10,.30) for a in(.72,1.14,1.56))
    if t>15.1:
        for j in range(3): k=ss((t-15.15-j*.36)/.32); x+=.62*k; z+=salto(t,15.15+j*.36,.20,.32)
        if t>16: pass
    return x,y,z
def CH(t):
    x,y,z=xa(t); m=.03*math.sin(t*20)*(5.4<t<8.9); s=1-.16*math.exp(-9*max(0,t-.5))*math.cos((t-.5)*22)*(t>.5); s*=1+m
    D={'AR':((x,y,z-RA*(1-s)),(RA/s**.5,RA/s**.5,RA*s),.05*math.sin(t*5)*(t<2)-.10*(2<=t<4.6)+.02*math.sin(t*40)*(9.3<t<12))}
    k=1+.035*math.sin(t*2.6); desp=ss((t-9.25)/.25)*(1-ss((t-14.75)/.35)); D['MX']=((MX0[0],MX0[1],MX0[2]+.05*desp),(RM/k**.5,RM/k**.5,RM*k),-.20*(1-desp)); return D
def ve(c,t): return True
GES=dict(AR=[(0,'listo'),(1.9,'miedo'),(4.6,'listo'),(5.35,'alucina'),(6.0,'listo'),(9.2,'miedo'),(11.85,'miedo'),(12.9,'listo'),(14.0,'listo')],MX=[(0,'sueno'),(9.2,'sueno'),(9.55,'duda'),(14.0,'duda'),(14.75,'sueno')])
def mira(c,t):
    if c=='AR': return (-.8,.05) if t<1.9 else (-.9,.3) if t<4.6 else (-.75,.2) if t<5.35 else (-.2+.6*math.sin(t*2.2),0) if t<9.2 else (0,0) if t<15.05 else (.9,0)
    return (.85,-.1) if 9.6<t<14.75 else (0,0)
