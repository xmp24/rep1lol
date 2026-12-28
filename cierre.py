import casa
from casa import *
import tiempo_c as K
FV=bandera('fva.png'); VAT=esf(0,0,0,1,FV,n=96)
IND.location; anima(casa.B+2.4)   # casa ya destrozada
TJ.location=(.45,1.9,.05); TJ.rotation_euler=(.05,.16,.10); TK.scale=(.98,)*3
for o_,*_ in ta: pass
r=random.Random(12)
for i,(o_,a,b_,vr,vz,w) in enumerate(ta):  # tablones por la nieve
    q=r.uniform(-4.6,4.6); y=r.uniform(-1.9,1.2); o_.location=(q,y,.12); o_.rotation_euler=(r.uniform(-.2,.2),r.uniform(-.25,.25),r.uniform(0,3))
for o_,*_ in PO: o_.location=(0,0,-9)
SO.location=(0,0,-9); PW['f'][1].location=(0,0,-9)  # sin ventanas brillando en primer plano
# regalo
Q0=vac(1.7,-4.4,0,EX); Q0.rotation_euler=(0,0,.18); m1,m2=mat('#d9303a',.4,co=.3),mat('#ffd76a',.35,co=.4); W_b=.62
for sx,sy,a,b in((0,-1,W_b,.04),(0,1,W_b,.04),(-1,0,.04,W_b),(1,0,.04,W_b)): caja(sx*W_b/2,sy*W_b/2,.25,a,b,.50,m1,Q0,.01); 
caja(0,0,.02,W_b,W_b,.04,m1,Q0,.01)
for sx,sy,a,b in((0,-1,.11,.05),(0,1,.11,.05),(-1,0,.05,.11),(1,0,.05,.11)): caja(sx*(W_b/2+.004),sy*(W_b/2+.004),.25,a,b,.505,m2,Q0,.006)
TA=vac(0,0,.52,Q0); caja(0,0,0,W_b*1.10,W_b*1.10,.11,m1,TA,.02); caja(0,0,.004,.11,W_b*1.115,.115,m2,TA,.006); caja(0,0,.004,W_b*1.115,.11,.115,m2,TA,.006)
for s in(-1,1): z=esf(s*.10,0,.13,.115,m2,TA,(1.15,.55,.62)); z.rotation_euler=(0,s*-.5,0)
esf(0,0,.10,.05,m2,TA)
LU=area(-1.5,-13.5,5.2,.1,-5,2.2,200,4,(1,.90,.78),EX)
CONF=[(esf(0,0,-9,.030,mat(CO[i%5],.5,em=1.2),EX,(1,1,.35),8),r.uniform(0,6.28),r.uniform(.6,2.4),r.uniform(2.4,5.2)) for i in range(60)]
TRO=[(caja(0,0,-9,r.uniform(.12,.3),.03,r.uniform(.12,.3),m1 if i%3 else m2,EX,.005),r.uniform(0,6.28),r.uniform(1.5,4),r.uniform(2,5),r.uniform(-9,9)) for i in range(16)]
def pinta(t):
    p,o,l=K.cam(t); p,o=Vector(p),Vector(o); CAM.location=p; CAM.rotation_euler=(o-p).to_track_quat('-Z','Y').to_euler(); cd.lens=l
    (x,y,z),a=K.ind(t); h=.045*abs(math.sin(t*3.2)) if t<6.9 else 0; k=1+.02*math.sin(t*3.2); IND.location=(x,y,z+h*.4); IND.scale=(.80/k**.5,.80/k**.5,.80*k); IND.rotation_euler=(0,a,0)
    (x,y,z),a=K.usa(t); tem=.02*math.sin(t*60)*(5.5<t<7.46); USA.location=(x+tem,y,z); USA.scale=(.64,)*3; USA.rotation_euler=(0,a,0)
    (x,y,z),r_,v=K.vat(t); VAT.location=(x,y,z) if v else (101.7,-4.4,.18); VAT.scale=(r_,)*3; q=t-K.TAP
    s=sum(math.exp(-9*(t-b))*math.sin((t-b)*46) for b in(3.0,3.38) if 0<t-b<.5); Q0.rotation_euler=(.10*s,.16*s,.18); Q0.location=(1.7,-4.4,.05*abs(s)) if t<K.GR[0][0]+.03 else (0,0,-9)
    TA.location=(0,0,.52) if q<=0 else (.9*q,.35*q,max(.0,.52+4.2*q-5.6*q*q)); TA.rotation_euler=(0,0,0) if q<=0 else (3*min(q,.86),6*min(q,.86),0)
    for o_,a,vr,vz in CONF: o_.location=(1.7+math.cos(a)*vr*q*.7,-4.4+math.sin(a)*vr*q*.5,.6+vz*q-3.6*q*q) if 0<q<1.45 else (0,0,-9); o_.rotation_euler=(q*9,a+q*7,0)
    u=t-K.GR[0][0]
    for o_,a,vr,vz,w in TRO: o_.location=(1.7+math.cos(a)*vr*u,-4.4+math.sin(a)*vr*u*.6,max(.05,.4+vz*u-5*u*u)) if 0<u<1.6 else (0,0,-9); o_.rotation_euler=(w*u,w*u*.7,0)
    for i,(o_,cx,cy,cz,vv,ph) in enumerate(COP): o_.location=(cx+.4*math.sin(t*1.4+ph),cy if cy<9 and not(-6<cy-0<-3) else cy,(cz-t*vv*.7)%11)
    LU.data.energy=220+330*ss((r_-1)/2.6); LC.energy=40; bg.inputs[1].default_value=.60
    C.view_layer.update()
if __name__=='__main__':
    import time; W,H,sp=map(int,sys.argv[1].split('x')); prep(W,H,sp); out=sys.argv[2]; os.makedirs(out,exist_ok=True)
    fr=[float(a) for a in sys.argv[4:]] if sys.argv[3]=='f' else [i/60 for i in range(int(sys.argv[4]),int(sys.argv[5]),int(os.environ.get('PASO','1')))]
    for t in fr: z=time.time(); pinta(t); S.render.filepath=os.path.abspath(f'{out}/{round(t*60):05d}.jpg'); bpy.ops.render.render(write_still=True); print('CUADRO',round(t,2),round(time.time()-z,1),flush=True)
