from mates import *
VOZ=[('m0','ES',.15),('m1','FR',2.0),('m2','ES',3.38),('m3','FR',4.32),('m4','ES',6.2),('m5','FR',7.85)]
CORTES=[1.93,3.3,4.25,6.08,7.78]; DUR=10.75; R0=.62; BUM=10.32
def rf(t): return R0*(1+.42*mue(t-2.76,2.1,4.5)+.70*mue(t-5.64,1.9,4.5)+(1.1*ss((t-9.6)/.72)))*(1+.012*math.sin(t*46)*(t>7.6)+.03*math.sin(t*60)*ss((t-9.6)/.5))
def cam(t):
    w=lambda k:.012*math.sin(t*1.3+k); i,q=corta(t,[(0,)]+[(c,) for c in CORTES]); s=.05*vib(t,[(2.8,.5),(5.68,1.)]) 
    p,o,l=[((-.15+.05*q,-4.9+.25*q,1.45),(-.15,.8,.92),35),((1.05,-2.95+.08*q,1.0),(1.28,.2,.82),36),((-1.45,-2.6+.15*q,.95),(-1.55,.0,.72),40),((1.0,-3.9+.05*q,1.0),(1.42,.3,1.05),29),((-.95-.05*q,-4.0+.1*q,1.0),(.12,.4,1.10),27),((.9,-4.9+.12*q,.75),(1.75,.6,1.42),29)][i]
    return (p[0]+w(0),p[1],p[2]+w(2)+s),o,l
def CH(t):
    r=rf(t); g=r-R0; q=1+.06*math.sin(t*3.2)*(r<1); emp=.35*ss((t-5.65)/.4)
    D={'ES':(*bola(-1.55-emp,0,.68,t,0,0,salto(t,6.12,.28,.4)+salto(t,.10,.08,.3)),.05*math.sin(t*2.4)-.06*(t>6))}
    if t<BUM: D['FR']=((1.25+.55*g,.2+.5*g,r/q**.5),(r*q**.5,r*q**.5,r/q),.04*math.sin(t*2.1)*(t<5.6)+.03*math.sin(t*9)*(t>7.6))
    return D
def ve(c,t): return True
GES=dict(ES=[(0,'enfado'),(3.3,'duda'),(6.08,'sorpresa'),(6.4,'miedo')],FR=[(0,'feliz'),(1.93,'feliz'),(2.76,'sorpresa'),(4.25,'miedo'),(5.64,'sorpresa'),(7.78,'triste'),(9.6,'alucina')])
def mira(c,t):
    if c=='ES': return (-.6,-.3) if t<.7 else (.85,0) if t<1.93 else (.7,.05) if t<6 else (.8,-.45)
    return (.8,-.3) if t<1.93 else (-.1,0) if t<2.76 else (0,.7) if t<4.25 else (-.75,.05) if t<5.64 else (0,.8) if t<6.1 else (-.7,.5) if t<7.78 else (0,.1)
def encima(cx,c,px,py,R,t,K):
    """nata y migas alrededor de la boca de Francia"""
    if c!='FR': return
    for a,b,r,w in((-.34,.36,.085,1),(-.27,.45,.06,1),(.33,.38,.075,1),(.27,.47,.05,1),(-.40,.27,.045,1),(.10,.53,.05,1),(-.05,.55,.04,0),(.41,.29,.04,0),(-.18,.52,.035,0)):
        x,y,q=px+a*R*.72,py+(b-.10)*R*.92,r*R*.85; cx.arc(x,y+q*.12,q*1.06,0,7); cx.set_source_rgba(.15,.05,.08,.28); cx.fill(); cx.arc(x,y,q,0,7); cx.set_source_rgb(*((1,.97,.90) if w else (.86,.36,.42))); cx.fill(); cx.arc(x-q*.25,y-q*.3,q*.35,0,7); cx.set_source_rgba(1,1,1,.7); cx.fill()
