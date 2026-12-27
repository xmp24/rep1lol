import sys; VUELVE='vuelve' in sys.argv
if VUELVE: sys.argv.remove('vuelve')
from base import *
import importlib
E=importlib.import_module('e_muda2' if VUELVE else 'e_muda'); bolas(list(E.CH(0))); J=jardin(cerca=False)
def casa(x,y,pared,techo,p=None,ventana=True):
    """casita de dibujos: 3,4 x 2,8, frente en y-1.4"""
    K_=vac(x,y,0,p); W_=mat('#fff8ea',.5,co=.2); m=mat(pared,.8,bump=.12,esc=30); caja(0,0,1.25,3.4,2.8,2.5,m,K_,.05); caja(0,0,.10,3.55,2.95,.2,mat('#9a8f86',.9,bump=.4,esc=12),K_,.03)
    for s in(-1,1): caja(s*1.02,0,3.02,2.42,3.3,.16,mat(techo,.7,bump=.3,esc=14,var=.12),K_,.05,ry=s*.62)
    malla([(-1.7,-1.4,2.48),(1.7,-1.4,2.48),(0,-1.4,3.66),(-1.7,1.4,2.48),(1.7,1.4,2.48),(0,1.4,3.66)],[(0,1,2),(5,4,3)],m,K_); caja(1.05,.5,3.55,.42,.42,1.0,mat('#b9543f',.85,bump=.5,esc=14,var=.12),K_,.03); caja(1.05,.5,4.08,.54,.54,.10,W_,K_,.03)
    caja(.85,-1.42,.98,.82,.08,1.62,mat('#7b3fa0' if pared!='#f7b267' else '#2f7fd6',.45,co=.4),K_,.03); [caja(.85+a,-1.45,b,c,.09,d,W_,K_,.02) for a,b,c,d in((-.46,.98,.10,1.75),(.46,.98,.10,1.75),(0,1.84,1.02,.10))]; esf(1.13,-1.50,.98,.045,mat('#f1c34a',.2,me=1),K_)
    # ventana grande abierta con hueco oscuro cálido
    caja(-.98,-1.40,1.62,1.16,.05,.92,mat('#3a2440',1,em=.25),K_,0); [caja(-.98+a,-1.47,1.62+b,c,.13,d,W_,K_,.02) for a,b,c,d in((-.62,0,.10,1.05),(.62,0,.10,1.05),(0,.50,1.34,.10))]; caja(-.98,-1.52,1.12,1.44,.28,.10,W_,K_,.02)
    for s in(-1,1): caja(-.98+s*.94,-1.45,1.62,.50,.06,1.04,mat(techo,.6),K_,.02)
    for i in range(7): esf(-.98-.55+i*.18,-1.62,1.20,.085,mat(['#ff5a6e','#ffd23f','#ffffff'][i%3],.6),K_,n=12)
    esf(0,-1.44,3.02,.20,mat('#ffe2a0',.5,em=2),K_,(1,.2,1)); return K_
CI=casa(-3.6,2.9,'#f7b267','#c8492f'); CP=casa(E.PX,E.PY,'#8fd0c0','#5b4a8f')
CP2=vac(0,0,0,CP)
# valla entre las dos casas
w=mat('#f4efe4',.55,co=.2)
for i in range(15): y=-2.6+i*.44; caja(-.25,y,.45,.07,.26,.88,w,None,.03); caja(-.25,y,.93,.07,.18,.18,w,None,.02,rx=math.pi/4)
for z in(.28,.68): caja(-.21,.5,z,.06,6.4,.11,w,None,.02)
for i in range(30): x=-14+i*.95; caja(x,7.6,.48,.55,.07,.95,w,None,.03)
# altavoces en el jardín de Pakistán
AV=[]
for x,y,s in((3.85,-.25,1.15),(.62,.05,.95),(3.95,-1.35,.7)):
    q=vac(x,y,0); k=vac(0,0,0,q); caja(0,0,.62*s,.72*s,.60*s,1.24*s,mat('#23262f',.45,co=.3),k,.04); co=[]
    for z,r in((.36,.27),(.88,.17)): torno([(r*s,0),(r*s*1.02,.05),(r*s*.9,.05)],mat('#c9ced8',.3,me=.8),k,0,-.30*s,z*s,n=32).rotation_euler=(math.pi/2,0,0); c=esf(0,-.31*s,z*s,r*s*.84,mat('#3a3f4c',.6),k,(1,.35,1),32); d=esf(0,-.40*s,z*s,r*s*.32,mat('#ff5a3c',.4,em=.8),k,(1,.5,1),24); co.append((c,d,-.31*s))
    AV.append((k,co))
flores(random.Random(9),(-5,5.5),(-3.4,-1.8),26); [copa(x,y,r*.5,r,'#4a9a3a',None,30+i,8) for i,(x,y,r) in enumerate(((-5.6,.4,.7),(5.6,.2,.8),(-1.2,3.6,.6)))]
FU_=[(esf(0,0,-9,.3,mat(['#ff7a18','#ffb52e','#fff0a0'][i%3],1,em=[1.6,2.4,3.2][i%3]),None,n=14),i) for i in range(36)]; PO=[(esf(0,0,-9,1,mat('#f3efe6',.95),None,n=20),random.Random(i).uniform(0,6.28),random.Random(i+99).uniform(.5,1)) for i in range(70)]
cielo('#3f9be8','#ffe7c4',.95); sol(.85,-.62,3.6,(1,.90,.74),.04); area(3,-10,4,0,0,1,260,5,(.75,.86,1)); [nube(x,48,z,s,None,k) for k,(x,z,s) in enumerate(((-17,16,2.6),(6,22,3.2),(22,15,2.4)))]
def pinta(t):
    z=E.casa_z(t); mus=E.musica(t) if hasattr(E,'musica') else float(t<E.DES); r=E.ritmo(t)*mus; u=t-E.DES if not VUELVE else -1; tem=.03*math.sin(t*80)*(E.DES-.9<t<E.DES+.3) if not VUELVE else 0
    k=1+.045*r-.12*math.exp(-6*max(0,t-getattr(E,'CAE',99)))*(t>getattr(E,'CAE',99)); CP.location=(E.PX+tem,E.PY,z+.04*r); CP.scale=(1/k**.5,1/k**.5,k); CP.rotation_euler=(0,.03*math.sin(t*6.7)*mus+(.10*math.sin(t*5) if z>.3 else 0),0)
    for i,(q,co) in enumerate(AV):
        b=E.ritmo(t+i*.03)*mus; q.location=(0,0,.09*b); q.scale=(1+.04*b,1,1-.02*b)
        for c,d,y in co: c.location.y=y-.07*b; d.location.y=y-.09-.09*b
    for o,i in FU_:
        q=(t*3+i*.137)%1; on=u>-.45 and z<14 and not VUELVE; o.location=(E.PX+(i%6-2.5)*.55+.1*math.sin(t*30+i),E.PY-.6+(i//6-2)*.35,z-.15-1.5*q*min(1,(u+.45)*2)) if on and u>0 else (0,0,-9); o.scale=(.30*(1-q)+.04,)*2+(.5*(1-q)+.05,)
    base=E.DES-.1 if not VUELVE else E.CAE
    for o,a,s in PO: q=t-base; e=eo(q/1.3); o.location=(E.PX+math.cos(a)*(1.4+4.5*e*s),E.PY-.3+math.sin(a)*(1+3.2*e*s),.25+.8*e*s) if 0<q<1.6 else (0,0,-9); o.scale=(s*.55*(.4+e)*(1-ss((q-.5)/1.1))+.001,)*3
if __name__=='__main__': corre(E,pinta)
