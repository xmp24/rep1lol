from mates import *
VOZ=[('x0','JD',.2),('x1','US',3.05),('x2','MO',4.75),('x3','US',6.35),('x4','MO',8.35)]
CORTES=[2.98,4.55,6.25,8.2]; DUR=10.45; RV=-9; LX=(0.1,26.,12.6)
def cam(t):
    w=lambda k:.012*math.sin(t*1.3+k); i,q=corta(t,[(0,),(2.98,),(4.55,),(6.25,),(8.2,)])
    p,o,l=[((0+.05*q,-5.4+.12*q,.75),(0,2,2.55),29),((-1.35,-3.7+.12*q,.85),(-1.45,-1,.95),36),((0,-4.4,1.0),(.1,26,11.9),46),((-1.3,-3.5+.1*q,.9),(-1.42,-1,.88),39),((0,-5.4-.10*q,.80),(0,2,2.55),29)][i]
    return (p[0]+w(0),p[1],p[2]+w(2)),o,l
def CH(t):
    h=salto(t,3.05,.4)+salto(t,3.6,.3); k=1+.012*math.sin(t*1.5); return dict(US=(*bola(-1.45,-1.0,.74,t,0,0,h),0),JD=((1.45,-.95,.64),(.62,.62,.62),.03*math.sin(t*2.4)),MO=((LX[0],LX[1],LX[2]+.10*math.sin(t*1.2)),(4.4*k,)*3,.03*math.sin(t*1.1)))
def ve(c,t): return True
GES=dict(US=[(0,'listo'),(2.98,'alucina'),(4.55,'sorpresa'),(6.25,'miedo'),(7.0,'listo'),(8.2,'triste')],JD=[(0,'listo'),(4.55,'sorpresa'),(8.2,'meh')],MO=[(0,'sueno'),(3.35,'duda'),(4.55,'duda'),(5.2,'enfado'),(8.2,'meh'),(9.9,'sueno')])
def mira(c,t):
    if c=='US': return (.5,-.75) if t<2.9 or t>4.5 else (.3,-.8)
    if c=='JD': return (-.45,-.7)
    return (-.35,.7) if t>4.4 else (0,.4)
def ocl(t): return []
KR=dict(JD=.58,MO=.52)
