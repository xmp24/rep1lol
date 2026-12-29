from base import *
import e_asc as E
bolas(['FR','US','BR','DE','IN'])
MA=mat('#d8c4a0',.35,co=.5,bump=.05,esc=4,var=.05); OR=mat('#e6b04a',.22,me=1); OS=mat('#3a2a30',.5); PA=mat('#b0483f',.85,bump=.15,esc=30,var=.05); AC=mat('#c9d0da',.28,me=.9); IN_=mat('#8d5a3a',.35,co=.6,bump=.1,esc=6,var=.10); FO=mat('#0b0c14',.9)
# vestíbulo: suelo de mármol en damero, pared con hueco 3,3 x 3,75
q=random.Random(3)
for i in range(-7,8):
    for j in range(-9,1): caja(i*.8,-.35+j*.8,-.05,.79,.79,.1,mat('#efe6d6' if (i+j)%2 else '#8f4a44',.12,co=1.,var=.04,esc=3),None,.01)
W0,H0=1.66,3.72
for s in(-1,1): caja(s*(W0+2.05),.12,4.5,4.1,.24,9.2,PA,None,.0)
caja(0,.12,H0+3.0,3.4,.24,6.0,PA,None,.0)
for s in(-1,1):
    for k in(0,1): caja(s*(2.35+k*1.25),-.02,2.9,1.0,.05,4.2,mat('#9c3b36',.8,bump=.15,esc=30),None,.03)
caja(0,-.03,5.35,8.4,.12,.16,OR,None,.03)
for s in(-1,1): caja(s*(W0+.06),-.04,H0/2,.24,.30,H0,OR,None,.04); caja(s*3.1,-.03,.18,2.2,.10,.36,MA,None,.02)
caja(0,-.04,H0+.08,3.70,.32,.28,OR,None,.05)
# media luna indicadora
torno([(.52,0),(.52,.05),(.44,.07)],OR,None,0,-.16,H0+.62,n=48).rotation_euler=(math.pi/2,0,0); torno([(.44,.055),(.02,.06)],mat('#fff6df',.5,em=.5),None,0,-.17,H0+.62,n=40).rotation_euler=(math.pi/2,0,0); AG=caja(0,-.25,H0+.62,.05,.02,.38,mat('#c8202a',.4),None,.01)
# botón de llamada y maceta
caja(2.28,-.05,1.35,.26,.06,.5,OR,None,.03); BT=esf(2.28,-.09,1.42,.065,mat('#ffb52e',.3,em=5),None,(1,.5,1)); esf(2.28,-.09,1.25,.065,mat('#fff4d8',.3),None,(1,.5,1))
for s in(-1,1):
    k=vac(s*2.55,-.75,0); torno([(.26,0),(.32,.40),(.36,.42),(.35,.50),(.28,.48),(.05,.44)],OR,k,n=36)
    for i in range(13): a=i*.483; tubo([(.05*math.cos(a),.05*math.sin(a),.42),(.20*math.cos(a),.20*math.sin(a),.95+.12*(i%3)),(.46*math.cos(a),.46*math.sin(a),.98+.10*(i%4))],.022,mat('#3f9a3c',.75),k)
# hueco oscuro y cable
caja(0,3.2,2,3.6,.1,14,FO,None,0); [caja(s*1.78,1.7,2,.1,3.1,14,FO,None,0) for s in(-1,1)]; CB=[tubo([(x,1.5,3.8),(x,1.5,12)],.03,AC) for x in(-.12,.12)]
# cabina
CA=vac(); caja(0,1.42,-.06,3.26,2.6,.12,mat('#6a2a3a',.9,bump=.6,esc=40),CA,.01); caja(0,2.72,1.86,3.26,.08,3.7,IN_,CA,0); [caja(s*1.62,1.42,1.86,.08,2.6,3.7,IN_,CA,0) for s in(-1,1)]; caja(0,1.42,3.70,3.26,2.6,.10,BL_:=mat('#fff4e0',.6),CA,.01)
for x in(-1.08,0,1.08): caja(x,2.66,2.35,.96,.03,2.2,mat('#a9704a',.25,co=.8,bump=.08,esc=5,var=.1),CA,.03)
tubo([(-1.5,2.55,1.05),(0,2.55,1.05),(1.5,2.55,1.05)],.035,OR,CA); [torno([(.20,0),(.18,-.03)],mat('#fff2cc',.4,em=14),CA,x,1.3,3.64,n=24) for x in(-.85,.85)]
L1=punto(0,1.2,3.3,95,(1,.86,.62),.35,CA)
# puertas
PU=[]
for s in(-1,1): k=vac(); caja(0,.32,1.86,1.62,.06,3.70,AC,k,.01); caja(0,.285,1.86,1.30,.02,3.2,mat('#aeb7c4',.22,me=.95),k,.02); caja(-s*.78,.27,1.86,.05,.05,3.7,OR,k,.01); PU.append((k,s))
cielo('#3a2f3a','#6a5550',.35); area(0,-9,7,0,0,1.8,620,5,(1,.93,.82)); area(-5,-5,3,0,0,1.5,170,3,(1,.75,.55)); area(5,-6,3,0,0,1.5,150,3,(.70,.80,1))
def pinta(t):
    z=E.cab(t); CA.location=(0,0,z); a=E.puerta(t)
    for k,s in PU: k.location=(s*(2.45-1.64*a),0,0)
    AG.rotation_euler=(0,-1.1+2.2*cl((t-1.5)/12)+(.25*math.sin(t*40) if t>19.4 else 0),0); AG.location=(0,-.25,H0+.62)
    L1.data.energy=95*(1 if t<19.4 or t>E.CAIDA+.9 else .45+.55*(math.sin(t*47)>-.2))
if __name__=='__main__': corre(E,pinta)
