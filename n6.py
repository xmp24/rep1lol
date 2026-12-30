"""base común de los musicales"""
from vivo import *
import bisect,numpy as _np
def J(n): return json.load(open(f'mus/{n}.json'))
def ult(L,t):
    i=bisect.bisect_right(L,t+1e-4)-1; return (i,t-L[i]) if i>=0 else (-1,99.)
def pul(L,t,k=7.):
    """1 justo en el golpe y cae"""
    i,d=ult(L,t); return math.exp(-k*d) if i>=0 else 0.
def paso(b,ini=.45,fin=.98):
    """avance por pasos: llega justo en el tiempo entero"""
    k=math.floor(b+1e-6); u=(b-k-ini)/(fin-ini); return k+ss(u)
def emi(col,e): return mat(col,.4,em=e)
def emimat(col,e=1.):
    """material propio con emisión que se cambia por cuadro"""
    m=D.materials.new('em'); m.use_nodes=True; b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); c=(*lin(col),1); b.inputs['Base Color'].default_value=c; b.inputs['Roughness'].default_value=.35; b.inputs['Emission Color'].default_value=c; b.inputs['Emission Strength'].default_value=e; m['c']=col; return m,b
def bri(b,e,col=None):
    b.inputs['Emission Strength'].default_value=e
    if col: c=(*lin(col),1); b.inputs['Emission Color'].default_value=c; b.inputs['Base Color'].default_value=c
def lejos(o): o.location=(0,0,-900)
def expl(b,t,G=9.8):
    pass
class Conf:
    """confeti con física"""
    def __init__(s,n,cols,sd=1,tam=.09):
        r=random.Random(sd); s.P=[(caja(0,0,-90,tam,tam*.55,.012,mat(r.choice(cols),.5,em=.25),None,0),r) for _ in range(n)]; s.Q=[(r.uniform(0,6.28),r.uniform(.2,1),r.uniform(3,9),r.uniform(3,14),r.random()) for _ in range(n)]
    def pon(s,t,t0,O,fu=1.,ab=2.2,suelo=.02,dur=4):
        g=t-t0
        for (o,_),(a,r,vz,w,f) in zip(s.P,s.Q):
            if g<0 or g>dur: lejos(o); continue
            k=(1-math.exp(-1.6*g))/1.6; z=O[2]+vz*fu*k-1.9*max(0,g-k)*1.0-.5*g*g*.6; o.location=(O[0]+math.cos(a)*r*ab*k+.12*math.sin(g*4+f*9),O[1]+math.sin(a)*r*ab*k,max(suelo,z)); o.rotation_euler=(w*g*(z>suelo),w*.7*g*(z>suelo),a)
def pais(c,r,gorro=None,**k): return Pais(c,r,gorro,**k)
CO6=['#ff3d6e','#ffb52e','#ffe14a','#3ddc84','#35b6ff','#a45bff']
_ar=area
def area(*a,**k):
    o=_ar(*a,**k); o.visible_glossy=False; return o
ZOOM=[1.]
_ca=camara
def camara(p,o,l,t,sac=0,dof=None): _ca(p,o,l*ZOOM[0],t,sac,dof)
