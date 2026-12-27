from mates import *
VOZ=[('e7','VA',.75),('e8','RU',2.85)]
CORTES=[2.75]; DUR=5.9; RS=1.30; FAR=(1.95,1.05)
def cam(t):
    w=lambda k:.012*math.sin(t*1.3+k); i,q=corta(t,[(0,),(2.75,)])
    p,o,l=[((2.65-.03*q,-4.2+.22*q,1.15),(2.95,.4,.98),35),((1.1+.05*q,-4.9+.08*q,1.2),(2.30,1.0,1.25),34)][i]
    return (p[0]+w(0),p[1],p[2]+w(2)),o,l
def CH(t):
    s=ss((t-.35)/.35)*(1-ss((t-4.95)/.22)); z=.30+.52*s+.05*math.sin(cl((t-.35)/.5)*math.pi)
    k=1+.02*math.sin(t*3); return dict(VA=((3.25,.15,z),(.34,.34,.34),.05*math.sin(t*3)),RU=((2.35,2.6,RS),(RS/k**.5,RS/k**.5,RS*k),0))
def ve(c,t): return c!='VA' or .55<t<5.05
GES=dict(VA=[(0,'duda'),(1.8,'miedo'),(2.75,'duda'),(4.0,'listo'),(4.7,'miedo')],RU=[(0,'meh'),(2.75,'enfado'),(3.5,'listo'),(4.95,'meh')])
def mira(c,t):
    if c=='VA': return (.8*math.sin(t*3.2),-.1) if t<2.7 else (-.8,-.35)
    return (.75,.35) if t<4.9 else (0,.1)
def ocl(t): return [((FAR[0],FAR[1],.0),(FAR[0],FAR[1],3.3),.066,.058),((3.25,-.30,.0),(3.25,-.30,.585),.40,.47)]
KR=dict(VA=.62)
