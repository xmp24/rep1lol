import math
# tiempos (s) de la intro
T1,T2,T3,T4=3.27,4.41,8.02,9.45     # cortes
FIN=11.75; B=T4+.28                  # B: revienta
cl=lambda x,a=0,b=1:min(b,max(a,x)); ss=lambda x:(lambda x:x*x*(3-2*x))(cl(x)); eo=lambda x:1-(1-cl(x))**3
def mue(x,f=2.0,k=5): return 0 if x<=0 else 1-math.exp(-k*x)*math.cos(2*math.pi*f*x)
RK=[(0,.62),(2.05,.76),(3.35,.92),(3.95,1.05),(4.72,1.26),(5.88,1.52),(7.18,1.98),(7.65,2.4),(8.15,3.1),(8.7,3.6)]
def rad(t):
    r=RK[0][1]
    for (a,_),(b,v) in zip(RK,RK[1:]): r+=(v-_)*mue((t-b),1.7,5.5)
    return r*(1+.012*math.sin(t*5))
TE=1.68
def india(t):
    """centro x,y,z y semiejes"""
    r=rad(t); sz=r if r<TE*.94 else TE*(.94+.06*math.tanh((r-TE*.94)/.2)); sx=r*(r/sz)**.55; sy=min(r*(r/sz)**.3,2.15); x=.35+.40*ss((r-.62)/1.2)-.35*ss((r-2.1)/.9); y=1.7+.35*ss((r-.8)/1.2)
    ha=.045*abs(math.sin(t*7.5))*(1 if t<7 else .3); return x,y,sz+ha*(r<1.5),sx,sy,sz
def usa(t):
    x,y,z,sx,sy,sz=india(t); r=.62; X=-1.42; Y=1.55-.5*ss((t-7.4)/.6); bor=x-sx*math.sqrt(max(.05,1-((Y-y)/sy)**2))*.985; X=min(X,bor-r*.96); pared=-3.86; q=1.
    if X-r<pared: hw=max(.40,(bor-pared)/2); X=pared+hw; q=hw/r
    v=q**-.55; b=.05*abs(math.sin(t*9+1))*(t<8); return X,Y,r*v+b,r*q,r*min(1.05,v),r*v
SH=[]   # sacudidas (t, fuerza)
for b,_ in RK[4:]: SH.append((b,.05))
