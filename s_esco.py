import sys; NOCHE='noche' in sys.argv; 
if NOCHE: sys.argv.remove('noche')
from base import *
import importlib
E=importlib.import_module('e_esco2' if NOCHE else 'e_esco'); bolas(list(E.CH(0))); J=jardin(); FX,FY=1.95,1.05
# árbol de contar
torno([(.62,0),(.46,.18),(.40,.7),(.37,1.6),(.34,2.6),(.30,3.4)],mat('#7a4f2c',.9,bump=1.,esc=7,var=.2),None,-2.75,-.95,0,n=40,on=lambda a,j:.05*math.sin(9*a)+.03*math.sin(17*a+j)); copa(-2.75,-.6,4.1,1.75,'#3f9a3c',None,4,14)
for a in(.3,1.6,3.3,4.6): tubo([(-2.75+.42*math.cos(a),-.95+.42*math.sin(a),.12),(-2.75+.75*math.cos(a),-.95+.75*math.sin(a),.05),(-2.75+1.05*math.cos(a),-.95+1.05*math.sin(a),-.05)],.10,mat('#7a4f2c',.9,bump=1.,esc=7,var=.2))
# farola
me_=mat('#2b3345',.35,me=.75); fa=vac(FX,FY); torno([(.20,0),(.20,.08),(.13,.16),(.075,.26),(.052,.40),(.048,3.2),(.085,3.24),(.06,3.3)],me_,fa,n=24); torno([(.12,3.3),(.24,3.42),(.27,3.80),(.14,3.88)],mat('#ffe2a0',.4,em=11 if NOCHE else 1.6),fa,n=6,liso=False); torno([(.34,3.86),(.10,4.08),(.02,4.16)],me_,fa,n=6,liso=False)
# maceta
MA=vac(3.25,.15); torno([(.30,0),(.40,.44),(.46,.45),(.46,.58),(.38,.58),(.36,.48),(.05,.46)],mat('#c8643a',.7,bump=.15,esc=30,var=.08),MA,n=40)
q=random.Random(4); [tubo([(.22*math.cos(a),.22*math.sin(a),.45),(.36*math.cos(a),.36*math.sin(a),.80+.1*math.sin(a*3)),(.55*math.cos(a),.55*math.sin(a),.78)],.022,mat('#3f9a3c',.8),MA) for a in [i*.7+.2 for i in range(9)] if math.sin(a)>-.35]
# banco y papelera
BA=vac(.2,3.6); w=mat('#b5753f',.55,bump=.2,esc=9,var=.1); [caja(0,-.25+i*.16,.50,1.9,.13,.06,w,BA,.02) for i in range(4)]; [caja(0,.36,.72+i*.19,1.9,.06,.14,w,BA,.02,rx=-.12) for i in range(3)]; [caja(s*.8,.0,.25,.08,.6,.5,me_,BA,.02) for s in(-1,1)]
flores(random.Random(9),(-5,5.5),(-3.2,3.4),46,evita=lambda x,y:abs(y+1.2)<.9 and -2.6<x<0)
for i,(x,y,r) in enumerate(((-5,2.6,.8),(4.9,2.4,.9),(6.2,.6,.75),(-6,.2,.7))): copa(x,y,r*.55,r,'#4a9a3a',None,20+i,9)
PIE_=mat('#d9cbb2',.9,bump=.4,esc=12,var=.1); [torno([(.36,0),(.38,.03),(.33,.05)],PIE_,None,.1+i*.62,-2.6+.22*math.sin(i*1.3),0,n=9) for i in range(-9,11)]
if NOCHE:
    cielo('#0a1238','#2c3f86',.85); area(-6,-8,8,0,0,1,1050,5,(.55,.68,1)); punto(FX,FY-.12,3.45,330,(1,.70,.36),.2); area(3,-6,2.2,1.5,1,1,60,2.5,(1,.76,.5)); esf(-9,40,17,2.2,mat('#fff2c8',1,em=3)); r=random.Random(6); [esf(r.uniform(-50,50),60,r.uniform(9,55),r.uniform(.05,.14),mat('#ffffff',1,em=4),None,n=6) for _ in range(260)]
else:
    cielo('#3f9be8','#ffe7c4',.95); sol(.85,-.62,3.6,(1,.90,.74),.04); area(3,-9,4,0,0,1,240,5,(.75,.86,1)); [nube(x,48,z,s,None,k) for k,(x,z,s) in enumerate(((-17,16,2.6),(4,20,3.2),(21,15,2.4)))]
def pinta(t): pass
if __name__=='__main__': corre(E,pinta)
