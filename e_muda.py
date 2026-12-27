from mates import *
# India en su jardín; la casa de Pakistán bota con la música y acaba despegando
VOZ=[('c0','IN',.25),('c1','PK',1.85),('c2','IN',2.85),('c3','PK',5.05),('c4','IN',6.05),('c5','IN',9.55)]
CORTES=[1.75,2.78,4.95,5.98,6.95,9.35]; DUR=11.6
DES=7.35   # despega
IX,IY=-2.0,-1.3; PX,PY=2.35,2.0
def ritmo(t): return abs(math.sin(t*math.pi*2.15))**3
def casa_z(t): u=t-DES; return 0 if u<=0 else .5*2.2*u+4.6*u*u
def cam(t):
    w=lambda k:.012*math.sin(t*1.3+k); i,q=corta(t,[(0,),(1.75,),(2.78,),(4.95,),(5.98,),(6.95,),(9.35,)]); z=casa_z(t)
    b=.02*ritmo(t)*(t<DES)
    p,o,l=[((.1+.06*q,-8.3+.18*q,1.75),(.35,0,1.45),32),((1.75,-3.3+.12*q,1.55),(PX,PY-1.6,1.60),36),((IX+.55,-5.0+.35*q,1.0),(IX,IY,.86),37),((1.85,-3.0+.12*q,1.55),(PX,PY-1.6,1.62),38),((IX+.4,-4.6+.2*q,1.0),(IX+.1,IY,.88),37),((.35,-8.6-.15*q,1.35),(.75,0,1.6+min(4.6,z*.62)),31),((IX+.35,-4.4+.12*q,1.0),(IX,IY,.90),38)][i]
    s=.05*(DES<t<9.35)*math.sin(t*70)*math.exp(-1.2*(t-DES)); return (p[0]+w(0),p[1],p[2]+w(2)+b+s),(o[0],o[1],o[2]+s),l
def CH(t):
    D={}; h=salto(t,.25,.12)+salto(t,2.9,.25)+salto(t,3.6,.2)+salto(t,6.05,.22); D['IN']=(*bola(IX,IY,.78,t,0,0,h),0)
    z=casa_z(t); a=ss((t-1.45)/.25)*(1-0*t); D['PK']=((PX-.98,PY-1.62,1.62+z+.04*ritmo(t)*(t<DES)),(.40,.40,.40),.10*math.sin(t*6.7)*(t<5))
    return D
def ve(c,t): return True
GES=dict(IN=[(0,'enfado'),(1.75,'enfado'),(4.95,'enfado'),(5.98,'miedo'),(6.95,'sorpresa'),(9.35,'duda'),(9.9,'listo'),(10.6,'feliz')],PK=[(0,'feliz'),(1.75,'alucina'),(2.78,'feliz'),(4.95,'sorpresa'),(5.7,'enfado')])
def mira(c,t):
    if c=='IN': return (.85,-.35) if t<6.95 else (.7,-min(.9,.2+casa_z(t)*.25)) if t<9.35 else (.4,-.85) if t<9.95 else (0,.05)
    return (-.75,.35) if t<5.9 else (-.5,.4)
def ocl(t):
    z=casa_z(t)+.04*ritmo(t)*(t<DES); return [((PX-.98-.62,PY-2.02,1.22+z),(PX-.98+.62,PY-2.02,1.22+z),.11,.11)]
