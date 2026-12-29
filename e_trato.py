from mates import *
VOZ=[('ti00','US',.15),('ti01','MX',2.55),('ti02','US',5.15),('ti03','MX',8.5),('ti04','MX',11.0),('ti05','US',14.65),('ti06','JD',16.95),('ti07','MX',22.45),('ti08','US',27.15)]
RV=7.72; CORTES=[5.05,7.72,10.85,14.55,16.75,22.4,27.08]; DUR=28.7
TAG=[(8.35,1)]
def paso(t): return ss(t/4.9)
def X(c,t): u=paso(t); return (-4.0+2.45*u if c=='US' else -2.5+2.75*u)
def cam(t):
    w=lambda k:.012*math.sin(t*1.3+k); i,q=corta(t,[(0,),(5.05,),(7.72,),(10.85,),(14.55,),(16.75,),(22.4,),(27.08,)]); xm=(X('US',t)+X('MX',t))/2; ex=eo(q/.7)
    s=.05*math.exp(-6*(t-17.0))*math.sin((t-17)*50) if t>17 else 0
    p,o,l=[((xm+.35,-5.3+.1*q,1.05),(xm+.05,-1,.88),35),((-.55+.05*q,-4.2+.1*q,1.0),(-.62,-1,.86),36),((-.3,-6.0-2.1*ex,1.15+.35*ex),(-.1,0,1.15+.75*ex),32),((.70,-4.7+.15*q,1.12),(.27,-1,1.30),37),((-1.95,-3.6+.12*q,.95),(-1.5,-1,.84),38),((2.35,-3.6+.05*q,1.55),(2.75,1.0,1.45),36),((-.3+.05*q,-5.1+.12*q,1.10),(-.60,-1,1.16),35),((-1.75,-3.5+.55*q,.95),(-1.52,-1,.84),39)][i]
    return (p[0]+w(0),p[1],p[2]+w(2)+s),o,l
JZ=lambda t:-.9+1.95*mue(t-16.8,1.6,6) if t>16.8 else -1.4
def CH(t):
    h=.10*abs(math.sin(t*6.2))*(t<4.9); g=salto(t,RV+.05,.32)+salto(t,27.15,.30); D=dict(US=(*bola(X('US',t),-1.0,.74,t,0,0,h+g*(t<RV+1 or t>27)),0),MX=(*bola(X('MX',t),-1.05,.70,t,2,0,.09*abs(math.sin(t*6.6+1))*(t<4.9)+salto(t,RV+.25,.3)),.04*math.sin(t*3)*(t<4.9)))
    if t>16.7: D['JD']=((2.75,1.0,JZ(t)+.02*math.sin(t*3)),(.62,.62,.62),.04*math.sin(t*2.6))
    return D
def ve(c,t): return c!='JD' or JZ(t)>.6
GES=dict(US=[(0,'listo'),(5.05,'feliz'),(7.72,'alucina'),(10.0,'listo'),(14.55,'listo'),(22.4,'listo'),(25.2,'duda'),(27.08,'sorpresa')],MX=[(0,'feliz'),(5.05,'feliz'),(7.72,'sorpresa'),(8.5,'alucina'),(10.85,'miedo'),(14.55,'miedo'),(22.4,'duda'),(24.6,'listo')],JD=[(0,'meh'),(16.75,'enfado'),(18.4,'listo'),(20.6,'meh')])
def mira(c,t):
    if c=='US': return (.75,.05) if t<7.6 else (.5*math.sin(t*2),-.6) if t<10.8 else (.7,.05) if t<16.7 else (.85,-.1) if t<27.08 else (.85,.05)
    if c=='MX': return (-.4,0) if t<7.7 else (.8*math.sin((t-7.7)*3),-.6) if t<10.85 else (.1*math.sin(t*4),-1.) if t<14.5 else (.8,-.2) if t<22.4 else (.6,-.3) if t<24.6 else (-.9,.05)
    return (-.6,.25)
def ocl(t): return []
def encima(cx,c,px,py,R,t,K):
    """venda roja de México hasta que cae"""
    if c!='MX' or t>RV+.05: return
    import cairocffi as ca
    C_,S_,_=K['CH'][c]; X0,Y0=K['pr'](C_); Rb=K['foc']/K['dep'](C_)*S_[0]*1.0; y=py-R*.15; h=R*.30; cx.save(); cx.arc(X0,Y0,Rb,0,7); cx.clip()
    cx.move_to(X0-Rb*1.05,y-h*.75); cx.curve_to(X0-Rb*.5,y-h*1.15,X0+Rb*.5,y-h*1.15,X0+Rb*1.05,y-h*.75); cx.line_to(X0+Rb*1.05,y+h*.95); cx.curve_to(X0+Rb*.5,y+h*1.05,X0-Rb*.5,y+h*1.05,X0-Rb*1.05,y+h*.95); cx.close_path(); g=ca.LinearGradient(0,y-h,0,y+h); g.add_color_stop_rgb(0,.95,.25,.28); g.add_color_stop_rgb(1,.68,.08,.14); cx.set_source(g); cx.fill_preserve(); cx.set_source_rgb(.16,.05,.06); cx.set_line_width(R*.035); cx.stroke()
    for k in(-.05,.08): cx.move_to(px-R*.85,y+R*k); cx.curve_to(px-R*.4,y+R*(k-.06),px+R*.4,y+R*(k-.06),px+R*.85,y+R*k); cx.set_source_rgba(.4,.03,.08,.55); cx.set_line_width(R*.02); cx.stroke()
    cx.restore()
KR=dict(JD=.58)
