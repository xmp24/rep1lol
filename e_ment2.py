from mates import *
from e_ment import encima
VOZ=[('m6','FR',.35),('m7','ES',2.38),('m8','FR',4.0)]
CORTES=[2.3,3.92]; DUR=5.3; R0=.62; BUM=99
def rf(t): return R0*(1+1.15*(1-mue(t-1.66,1.6,4.6)) if t>1.66 else 2.15) if t<4.72 else R0*(1+3.6*ss((t-4.72)/.62))
def cam(t):
    w=lambda k:.012*math.sin(t*1.3+k); i,q=corta(t,[(0,)]+[(c,) for c in CORTES])
    p,o,l=[((-.1,-4.7+.12*q,1.15),(.10,.6,1.05),28),((-1.45,-2.6+.15*q,.95),(-1.55,.0,.72),40),((1.1,-3.25+.05*q,.95),(1.27,.2,.80),36)][i]
    return (p[0]+w(0),p[1],p[2]+w(2)),o,l
def CH(t):
    r=rf(t); g=min(r,1.4)-R0; g=max(g,-.1); f=ss((t-4.72)/.5); return {'ES':(*bola(-1.55-.25*(1-ss((t-1.7)/.4)),0,.68,t,0,0,0),.05*math.sin(t*2.4)),'FR':((1.25+.55*g*(1-f),.2+.5*g*(1-f),r*(1-f)+(.62+.35*(r-.62))*f),(r,r,r),.05*math.sin(t*2.1))}
def ve(c,t): return True
GES=dict(ES=[(0,'meh'),(2.3,'duda'),(3.1,'listo')],FR=[(0,'triste'),(1.7,'feliz'),(3.92,'feliz'),(4.72,'sorpresa'),(4.95,'alucina')])
def mira(c,t):
    if c=='ES': return (.8,-.3) if t<1.7 else (.8,0) if t<2.3 else (.75,0)
    return (-.3,.55) if t<1.6 else (-.7,0) if t<3.92 else (-.65,.1) if t<4.72 else (0,.4)
