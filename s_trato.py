import sys; LUNA='luna' in sys.argv
if LUNA: sys.argv.remove('luna')
from base import *
import importlib
E=importlib.import_module('e_trato2' if LUNA else 'e_trato'); bolas(['US','MX','JD']+(['MO'] if LUNA else [])); PEL=peluca(.62)
# plaza empedrada
q=random.Random(2); CO_=['#6d7391','#626885','#777d9b','#585e7a']
caja(0,2,-.12,40,26,.1,mat('#3c415a',.95),None,0)
for j in range(26):
    for i in range(26):
        x=-10.4+i*.82+(.41 if j%2 else 0); y=-8+j*.52
        if y<6 and abs(x)<9.5-.0*j: caja(x,y,-.05,.78,.48,.14,mat(q.choice(CO_),.55,bump=.3,esc=9,var=.10,co=.15),None,.05)
# tienda
TI=vac(0,4.2,0); W_=mat('#fff4dc',.5,co=.2); caja(0,.55,1.9,8.6,.3,3.8,mat('#7a2f4f',.75,bump=.1,esc=20),TI,.04); caja(0,.30,.32,8.8,.5,.64,mat('#5a2039',.6,co=.2),TI,.04)
for s in(-1,1): caja(s*4.25,.2,1.95,.34,.6,3.9,mat('#e9b04a',.4,co=.4),TI,.05)
est=mat('#c98a4b',.5,co=.3,bump=.15,esc=8); LB=[]; BA_=['br','jp','de','gb','cn','fr','it','es','ca','au','za','kr','eg','gr','ar','tr','se','ch','in','ru','pk']
for f in range(3):
    z=.86+f*.80; caja(0,.12,z,7.9,.62,.08,est,TI,.02)
    for i in range(7):
        x=-3.35+i*1.115; c=BA_[f*7+i]; o=esf(x,.06,z+.31,.27,bandera(f'fl/{c}.png'),TI,n=40); e=etiqueta(q.choice(['$9','$25','$49','$99','$5']),.34,TI); e.location=(x+.02,-.24,z+.0); LB.append((o,x,z+.31,f,i))
# toldo de rayas
for i in range(16): caja(-4.0+i*.533,-.32,3.36,.534,1.35,.07,mat('#e0393e' if i%2 else '#fff6e6',.7),TI,.01,rx=.38); torno([(.267,0),(.24,-.13),(.12,-.25),(.01,-.27)],mat('#e0393e' if i%2 else '#fff6e6',.7),TI,-4.0+i*.533,-.96,3.10,n=16).scale=(1,.25,1)
# cartel
CAR=vac(0,-.15,4.55,TI); caja(0,.10,0,7.4,.22,1.35,mat('#23305e',.4,co=.4),CAR,.10); caja(0,.19,0,7.65,.16,1.58,mat('#e9b04a',.35,co=.5,me=.3),CAR,.10)
def lum(h,e):
    m=D.materials.new('lz'); m.use_nodes=True; b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); c=(*lin(h),1); b.inputs['Base Color'].default_value=c; b.inputs['Emission Color'].default_value=c; b.inputs['Emission Strength'].default_value=e; return m,b.inputs['Emission Strength']
mL,eL=lum('#ffd76a',0); mB=[lum('#fff0b8',0) for _ in range(2)]; texto3('SEE YOU SOON' if LUNA else 'BUY ANY COUNTRY',0,-.10,-.02,.82 if not LUNA else .90,mL,CAR,.07)
for k in range(46):
    u=k/46*2*(7.3+1.24); a=(-3.65+u,.62) if u<7.3 else (3.65,.62-(u-7.3)) if u<8.54 else (3.65-(u-8.54),-.62) if u<15.84 else (-3.65,-.62+(u-15.84)); esf(a[0],-.08,a[1],.055,mB[k%2][0],CAR,n=12)
# mostrador del juez
MO_=vac(2.75,.25,0); caja(0,0,.42,1.7,.55,.84,mat('#8a4b25',.45,co=.35,bump=.2,esc=7,var=.1),MO_,.04); caja(0,0,.87,1.9,.72,.09,mat('#a9632f',.35,co=.5),MO_,.03); [caja(s*.42,-.29,.42,.62,.04,.56,mat('#a9632f',.4,co=.4),MO_,.02) for s in(-1,1)]; torno([(.17,0),(.17,.05)],mat('#5a3018',.4,co=.4),MO_,-.62,-.05,.915,n=28); MZ=mazo(MO_)
# farolillos y puestos laterales
LU=[]
for s in(-1,1):
    fa=vac(s*5.6,.4); me_=mat('#2b3345',.35,me=.75); torno([(.2,0),(.13,.16),(.06,.34),(.05,3.2)],me_,fa,n=20); torno([(.12,3.2),(.24,3.32),(.27,3.7),(.14,3.78)],mat('#ffe2a0',.4,em=8),fa,n=6,liso=False); torno([(.34,3.76),(.1,3.98),(.02,4.06)],me_,fa,n=6,liso=False); punto(s*5.6,.25,3.4,60,(1,.72,.40),.2)
for y0,z0 in((-.6,4.3),(2.2,4.9)):
    for i in range(41): u=i/40; w=(u*4)%1; esf(-6.5+13*u,y0,z0-.55*(4*w*(1-w)),.05,mat(CO[i%5],.4,em=6),None,n=10)
    tubo([(-6.5+13*i/80,y0,z0+.05-.55*(4*((i/20)%1)*(1-(i/20)%1))) for i in range(81)],.008,mat('#20263a',.8))
for i in range(9): x=-20+i*5; h=q.uniform(4,7.5); caja(x,14+q.uniform(-1,1),h/2,4.6,3,h,mat(q.choice(['#2b3566','#33407a','#27305c']),.9),None,.05); [caja(x-1.5+a*1.0,12.4,1.4+b*1.2,.42,.06,.6,mat('#ffcf6b',.6,em=1.6 if q.random()<.6 else .05),None,.01) for a in range(4) for b in range(int((h-1.6)/1.2))]
ETQ=etiqueta('$99',.62); ETM=etiqueta('$1',4.6)
cielo('#0a1238','#3a3f86',.75); area(-5,-9,7,0,0,1,300,4,(.62,.72,1)); FOCO=area(-.6,-6.5,5.2,-.6,-1,.6,170,1.4,(1,.86,.66)); 
if LUNA: TI.location.x=-9.5; TI.rotation_euler=(0,0,.35); MO_.location.x=-20
T1_=area(0,-1.5,4.2,0,4.4,1.4,0,4.0,(1,.80,.52)); T2_=area(0,-7.5,4.5,0,0,.9,0,5,(1,.84,.62)); r=random.Random(6); [esf(r.uniform(-55,55),60,r.uniform(9,60),r.uniform(.05,.14),mat('#ffffff',1,em=4),None,n=6) for _ in range(260)]
CONF=[(esf(0,0,-9,.035,mat(CO[i%5],.5,em=.8),None,(1,1,.35),8),r.uniform(-4,4),r.uniform(-1.5,1.5),r.uniform(1.0,2.0),r.uniform(0,6)) for i in range(110)]
if LUNA: area(-3,4,12,E.LX[0],E.LX[1],E.LX[2],2600,5,(1,.95,.82)); area(0,-7,6,0,0,1,240,4,(.80,.86,1))
def pinta(t):
    u=t-E.RV; on=float(u>0)*(1-.55*(.05<u<.10)-.5*(.16<u<.20)); 
    if LUNA: on=.10
    eL.default_value=.02+3.2*on; 
    for k in range(2): mB[k][1].default_value=.02+on*(7 if (int(t*5)+k)%2 else 2.2)
    T1_.data.energy=420*on+(30 if LUNA else 6); T2_.data.energy=230*on; FOCO.data.energy=170*(1-.6*on)
    for o,x,z,f,i in LB: o.location.z=z+(.05*abs(math.sin(t*5+i*.8+f)) if on>.5 else 0)
    j=E.CH(t).get('JD'); PEL.location=j[0] if j else (0,0,-9); PEL.rotation_euler=(0,j[2] if j else 0,0)
    g=t-16.95 if not LUNA else 9; a=-.95 if not LUNA else -1.45
    if 0<=t-16.6<1.3 and not LUNA: a=min([-.95+1.0*math.sin(cl((t-b+.16)/.16)*math.pi/2)*(t<b+.05)*(t>b-.16) if t<b+.05 else 9 for b in(16.98,17.28,17.58)] or [9]); a=-.95 if a>8 else a; a=-.95+1.5*max(0,1-abs(t-17.0)/.12)+1.5*max(0,1-abs(t-17.3)/.12)
    MZ.location=(-.42,-.12,.95+.10*max(0,a+.95)); MZ.rotation_euler=(0,-1.35-(a+.95)*-.75 if 0 else -1.45+.8*max(0,a+.95),0)
    if LUNA:
        ETQ.location=(0,0,-9); q=t-3.45; k=mue(q,1.8,5) if q>0 else 0; ETM.location=(E.LX[0]+3.1,E.LX[1]-3.6,E.LX[2]+1.6+.1*math.sin(t*1.2)) if q>0 else (0,0,-9); ETM.scale=(max(.01,k),)*3; ETM.rotation_euler=(0,.10*math.sin(t*2.2),0)
    else:
        q=t-8.35; X_=E.X('MX',t); z=1.52+3.2*(1-cl(q/.35))**2+.03*math.sin(t*3); ETQ.location=(X_+.02,-1.62,z+.52) if q>0 else (0,0,-9); ETQ.rotation_euler=(0,.45*math.exp(-1.4*max(0,q-.35))*math.sin(max(0,q-.35)*7)+.10*math.sin(t*2.6),0)
    for o,x,y,v,p in CONF: q=u-.1; o.location=(x+.3*math.sin(t*2+p),y,4.6-v*q) if 0<q<4 and not LUNA and 4.6-v*q>.03 else (0,0,-9); o.rotation_euler=(t*6+p,t*4,0)
if __name__=='__main__': corre(E,pinta)
