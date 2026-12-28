from tiempo import cl,ss,eo,mue
import math
FC=10.4; CA,CB_=2.95,5.30; TAP=3.75
VOZ=dict(z5=.75,z6=1.85,z7=4.35,z8=5.50,z9=8.0)
GR=[(5.35,.30),(5.9,.50),(6.4,.80),(6.9,1.25),(7.4,1.9),(7.9,2.8),(8.45,4.2)]
def rv(t):
    r=.17
    for (b,v) in GR: r+=(v-([.17]+[x[1] for x in GR])[[x[0] for x in GR].index(b)])*mue(t-b,1.5,6)
    return r*(1+.008*math.sin(t*4))
CY=-10.3
def cam(t):
    w=lambda k:.012*math.sin(t*1.3+k); s=sum(.05*(i+1)/4*math.exp(-6*(t-b))*math.sin((t-b)*52) for i,(b,_) in enumerate(GR) if 0<t-b<1)
    if t<CA: u=t/CA; p,o,l=(100.0+.1*u,CY-.2+.55*u,1.35),(99.95,0,1.25),37
    elif t<CB_: u=(t-CA)/(CB_-CA); p,o,l=(101.35-.1*u,-7.35+.45*u,1.05),(101.62,-4.4,.50+.10*u),36
    else: u=ss((t-7.3)/1.5); p,o,l=(100.1,CY,1.40+2.4*u),(100.1,0,1.45+2.45*u),34
    return (p[0]+w(0)+s*.5,p[1],p[2]+w(2)+s),(o[0]+s*.3,o[1],o[2]+s*.5),l
def vat(t):
    r=rv(t); sal=ss((t-TAP-.05)/.35)+.18*math.sin(cl((t-TAP-.05)/.55)*math.pi)
    if t<GR[0][0]: return (101.7,-4.4,.12+.56*sal),r,sal>.25
    k=ss((r-.3)/2.); return (101.7-1.6*k,max(-4.4,CY+.95+r) if r>1 else -4.4,max(r*.97,.68-1.2*(t-5.35))),r,True
def vuelo(t,t0,x,y,z,vx,vz):
    q=t-t0
    return ((x+vx*q,y+.6*q,max(z,z+vz*q-5.5*q*q)),-q*7.) if q>0 else ((x,y,z),0.)
def ind(t): return vuelo(t,6.95,99.95,-3.3,.80,-4.6,7.5)
def usa(t): return vuelo(t,7.46,98.45,-3.7,.64,-4.2,8.)
