from mates import *
VOZ=[('b6','MX',.30),('b7','UY',3.0),('b8','MX',4.75)]
CORTES=[1.95,4.45]; DUR=6.25; RM,RA=.62,.60; MX0=(-1.2,2.05,1.36); COME=[2.15,2.42,2.69]; PLATO=(.45,2.15,.98)
def cam(t):
    w=lambda k:.012*math.sin(t*1.3+k); i,q=corta(t,[(0,)]+[(c,) for c in CORTES])
    p,o,l=[((-.75+.03*q,-2.2+.14*q,1.75),(-.75,2.0,1.28),36),((.85,-1.35+.05*q,1.5),(.95,1.9,.95),39),((-.2,-2.7+.12*q,1.8),(-.15,2.0,1.22),34)][i]
    return (p[0]+w(0),p[1],p[2]+w(2)),o,l
def CH(t):
    k=1+.03*math.sin(t*3)+.14*math.exp(-5*max(0,t-4.75))*math.sin((t-4.75)*18)*(t>4.75); z=MX0[2]+.10+salto(t,4.62,.28,.42)
    u=eo((t-1.15)/.65); f=ss((t-5.45)/.5); xu=4.6-3.18*u+3.4*f; m=1+.05*math.sin(t*22)*(2.2<t<2.95)
    return dict(MX=((MX0[0],MX0[1],z),(RM/k**.5,RM/k**.5,RM*k),.04*math.sin(t*2.5)),UY=((xu,2.05,RA*m+salto(t,5.33,.12,.3)),(RA/m**.5,RA/m**.5,RA*m),(xu-1.42)/RA*.9-.04))
def ve(c,t): return c!='UY' or t<5.6
GES=dict(MX=[(0,'listo'),(1.95,'listo'),(4.45,'sorpresa'),(4.8,'enfado')],UY=[(0,'listo'),(2.1,'alucina'),(2.85,'feliz'),(4.45,'feliz'),(5.3,'miedo')])
def mira(c,t):
    if c=='MX': return (.75*math.sin(t*2.6),0) if t<1.95 else (0,0) if t<4.45 else (.95,-.05)
    return (-.75,.15) if t<2.8 else (-.1,0) if t<4.7 else (-.9,-.1)
