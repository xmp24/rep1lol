from mates import *
# salida: paz... y la casa vuelve a caer
VOZ=[('c6','IN',.25),('c7','PK',4.0),('c8','PK',6.25),('c9','IN',8.35)]
CAE=3.55; CORTES=[2.95,6.15,8.2]; DUR=9.75; DES=99
IX,IY=-2.0,-1.3; PX,PY=2.35,2.0
def ritmo(t): return abs(math.sin(t*math.pi*2.15))**3
def musica(t): return float(t>6.6)
def casa_z(t): return 30. if t<CAE-.62 else max(0,24*(1-((t-CAE+.62)/.62)**1.6)) if t<CAE else 0.
def cam(t):
    w=lambda k:.012*math.sin(t*1.3+k); i,q=corta(t,[(0,),(2.95,),(6.15,),(8.2,)]); s=.13*math.exp(-5*(t-CAE))*math.sin((t-CAE)*50) if t>CAE else 0
    p,o,l=[((IX+.5-.05*q,-5.1+.16*q,1.0),(IX+.05,IY,.88),36),((.1,-8.3+.12*q,1.7),(.35,0,1.45),32),((1.75,-3.4+.12*q,1.55),(PX-.1,PY-1.6,1.55),35),((IX+.3,-4.6+.75*q,1.0),(IX,IY,.92),37)][i]
    return (p[0]+w(0),p[1],p[2]+w(2)+s+.02*ritmo(t)*musica(t)),(o[0],o[1],o[2]+s),l
def CH(t):
    h=.55*salto(t,CAE,1.0,.5)+(.05*ritmo(t)*musica(t)); z=casa_z(t); return dict(IN=(*bola(IX,IY,.78,t,0,0,h),0),PK=((PX-.98,PY-1.62,1.62+z+.04*ritmo(t)*musica(t)),(.40,)*3,.10*math.sin(t*6.7)*(t>4)))
def ve(c,t): return c!='PK' or t>CAE-.1
GES=dict(IN=[(0,'sueno'),(1.6,'feliz'),(2.95,'feliz'),(3.3,'duda'),(3.55,'alucina'),(4.6,'miedo'),(6.15,'miedo'),(8.2,'triste')],PK=[(0,'feliz'),(6.15,'alucina')])
def mira(c,t):
    if c=='IN': return (0,-.2) if t<2.95 else (.6,-.9) if t<3.6 else (.85,-.35) if t<8.2 else (0,-.5)
    return (-.75,.35) if t<6.1 else (0,.1)
def ocl(t):
    z=casa_z(t)+.04*ritmo(t)*musica(t); return [((PX-.98-.62,PY-2.02,1.22+z),(PX-.98+.62,PY-2.02,1.22+z),.11,.11)] if t>CAE else []
