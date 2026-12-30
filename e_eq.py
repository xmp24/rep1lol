from n6 import *
U=J('eq'); B=U['B']; EV=U['ev']; q=random.Random(5)
Kk=[t for t,a,_ in EV if a=='k']; Sn=[t for t,a,_ in EV if a in('s','r')]; Ro=[t for t,a,_ in EV if a=='r']; Cb=sorted({(t,p) for t,a,p in EV if a=='c'}); med=69
Ca=[t for t,p in Cb if p<68]; Cc=[t for t,p in Cb if p>=68]
EVC=[Ca,Kk,Sn,Cc]; XS=[-2.72,-1.36,0,1.36,2.72]; CC=['us','br','jp','de']; HM=[7.5,9.5,10.5,8.5]; SG=.50; COL=['#ff2f6d','#ff9a1f','#29e0ff','#b04dff','#ffe23d']
def venta(c1,c2,esc=2.2,den=.55,e=2.2,base='#0d1030'):
    m=D.materials.new('v'); m.use_nodes=True; n=m.node_tree; b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED'); L=n.links.new; N=n.nodes.new
    g=N('ShaderNodeNewGeometry'); s=N('ShaderNodeVectorMath'); s.operation='SCALE'; s.inputs['Scale'].default_value=esc; L(g.outputs['Position'],s.inputs[0]); sp=N('ShaderNodeSeparateXYZ'); L(s.outputs[0],sp.inputs[0])
    def M(op,a,b_=None):
        k=N('ShaderNodeMath'); k.operation=op; L(a,k.inputs[0]) if hasattr(a,'links') else setattr(k.inputs[0],'default_value',a)
        if b_ is not None: L(b_,k.inputs[1]) if hasattr(b_,'links') else setattr(k.inputs[1],'default_value',b_)
        return k.outputs[0]
    x=M('ADD',sp.outputs[0],M('MULTIPLY',sp.outputs[1],.77)); z=M('MULTIPLY',sp.outputs[2],.8); fx,fz=M('FRACT',x),M('FRACT',z); ma=M('MULTIPLY',M('MULTIPLY',M('GREATER_THAN',fx,.28),M('LESS_THAN',fx,.78)),M('MULTIPLY',M('GREATER_THAN',fz,.25),M('LESS_THAN',fz,.75)))
    cb=N('ShaderNodeCombineXYZ'); L(M('FLOOR',x),cb.inputs[0]); L(M('FLOOR',z),cb.inputs[1]); w=N('ShaderNodeTexWhiteNoise'); L(cb.outputs[0],w.inputs['Vector']); on=M('LESS_THAN',w.outputs['Value'],den); mx=N('ShaderNodeMix'); mx.data_type='RGBA'; 
    cs=[i for i in mx.inputs if i.type=='RGBA']; cs[0].default_value=(*lin(c1),1); cs[1].default_value=(*lin(c2),1); L(M('GREATER_THAN',M('FRACT',M('MULTIPLY',w.outputs['Value'],17.3)),.5),mx.inputs[0]); L([o for o in mx.outputs if o.type=='RGBA'][0],b.inputs['Emission Color']); st=M('MULTIPLY',M('MULTIPLY',ma,on),e); L(st,b.inputs['Emission Strength']); b.inputs['Base Color'].default_value=(*lin(base),1); b.inputs['Roughness'].default_value=.5; m['st']=1; return m
cielo('#1a0f4a','#5a1f7a',.55)
v1=venta('#ffd27a','#6fe0ff',2.4,.5,2.4); v2=venta('#ff7ad0','#8f7bff',1.7,.45,1.6,'#120b34')
for i in range(26):
    x=-15+i*1.2+q.uniform(-.3,.3); h=q.uniform(4,10.5)*(1 if abs(x)>3.5 else .72); y=q.uniform(8,11); caja(x,y,h/2-1,q.uniform(1.1,1.9),1.6,h,v1 if i%2 else v2,None,.03)
    if i%3==0: caja(x,y,h-1+.5,.05,.05,1.,mat('#222244',.5),None,0); esf(x,y,h-.0+.0,.09,emi('#ff3355',9),None,n=10)
for i in range(16): x=-24+i*3.2; h=q.uniform(8,15)*(1 if abs(x)>5 else .6); caja(x,20,h/2-1,2.7,2,h,v2,None,.03)
LU=esf(2.4,44,25,10.5,mat('#fff1cf',.9,em=.72,bump=.6,esc=.35,var=.30),None,n=64)
st=[esf(q.uniform(-34,34),52,q.uniform(8,64),q.uniform(.06,.15),emi('#ffffff',5),None,n=6) for _ in range(120)]
caja(0,-6,-.12,40,32,.2,mat('#141034',.13,co=1.),None,.02)                        # azotea mojada
for y in(-1.5,-3.2,-4.9,-6.6,-8.3,-10): caja(0,y,-.012,26,.03,.012,emi('#8a3dff',2.5),None,0)
for x in range(-6,7): caja(x*1.36+.68,-6.0,-.012,.03,16,.012,emi('#8a3dff',1.2),None,0)
# columnas
SEG=[];GA=mat('#1d1840',.3,co=.8)
for i in range(5):
    S_=[]
    for k in range(28): m,b=emimat(COL[i],1.); S_.append((caja(XS[i],0,k*SG+SG/2,1.08,1.0,SG*.80,m,None,.07),b))
    SEG.append(S_); caja(XS[i],0,-.0,1.24,1.2,.12,GA,None,.05)
r=.56; PA=[pais(c,r) for c in CC]; VA=pais('va',.44,gafas)
for o in [VA.gorro]+list(VA.gorro.children): o['g']=1
FA=[]                                                                                # focos móviles
for i,c in enumerate(('#ff2f9a','#35d6ff','#ffd23f','#9a5bff')):
    m,b=emimat(c,3.); m.blend_method='BLEND' if hasattr(m,'blend_method') else None; b.inputs['Alpha'].default_value=.10; g=vac(-5.4+3.6*i,6.2,0); torno([(.05,0),(2.6,62)],m,g,n=24,tapa=False); FA.append((g,b))
FU=[]                                                                                # fuegos artificiales
for k in range(9): m,b=emimat(['#ff4d7d','#ffd84a','#5be7ff','#b98bff','#7dff9a'][k%5],8.); FU.append(([esf(0,0,-90,.085,m,None,n=8) for _ in range(34)],b,[(lambda a,z:(math.sqrt(1-z*z)*math.cos(a),.4*math.sqrt(1-z*z)*math.sin(a),z))(j*2.399,1-2*(j+.5)/34) for j in range(34)],q.uniform(-5,5),q.uniform(-1.5,2.5)))
CF=Conf(130,CO6,4); lz=area(-3.5,-7,6,0,0,3,620,5,(1,.86,.92)); l2=area(5,-4,3,0,0,3,300,3,(.55,.75,1)); l3=area(0,5,8,0,0,2.5,500,5,(1,.4,.9)); FO=area(2.72,-3.2,5.2,2.72,0,.8,0,1.1,(1,.97,.9))
G=26.
def niv(i,t):
    """altura de la columna i y altura de la bola encima (en segmentos)"""
    b=t/B
    if 40<=b<48: a=niv(i,40*B-1e-3)[0]; g=t-40*B; h=max(.25,a-13*g); return h,h
    if b>=56:
        k,d=ult(EVC[i],t); g=eo((b-56)/2.6); h0=(4+19*g if b<64 else 23); d=d if b<64 else t-64*B; h=h0+(2.6-.35*i)*math.exp(-5*max(0,d-.03))*cl(d/.03); v=4.6; z=h0+2.6-.35*i+(v*(d-.03)-G/2*(d-.03)**2)/SG if d>.03 else h; return h,max(h,z)
    L=EVC[i]; k,d=ult(L,t); e=1. if 8<=b<40 or b>=48 else .55; e*=1.12 if 48<=b else 1; F=1.6
    H=lambda n: (HM[i]*(.72+.28*abs(math.sin(n*2.4+i))))*e
    if k<0: return F,F
    pr=ult(L,L[k]-.001)[1]; ho=F+(H(k-1)-F)*math.exp(-3.6*pr) if k else F; su=cl(d/.05); h=F+(H(k)-F)*math.exp(-3.6*max(0,d-.05)); h=ho+(h-ho)*su if d<.05 else h
    v=6.4*e; z=H(k)+(v*(d-.05)-G/2*(d-.05)**2)/SG if d>.05 else h; return h,max(h,z)
def col_va(t):
    b=t/B
    if b<48: 
        if b>=44: i,d=ult(Ro,t); return 1+.10*(i+1)+.5*math.exp(-9*d)*(1+i*.1)
        return 1+(.9*pul([26*B,28*B,30*B],t,5) if 24<=b<32 else 0)
    if b<64: return min(26,1.9+24.1*eo((t-48*B)/1.25))
    return max(1,26-46*(t-64*B)**1.7)
CORTE=[0,8,12,16,20,24,28,32,36,40,44,48,56,64]
def pinta(t):
    b=t/B; p=pul(Kk,t,8); ps=pul(Sn,t,9); osc=40<=b<48; lv=col_va(t); vz=lv*SG
    en=(1 if b>=8 else .6) if not osc else .12
    zt=[]
    for i in range(4):
        h,z=niv(i,t); zt.append(z*SG)
        for k,(o,m) in enumerate(SEG[i]): f=cl(h-k); o.scale=(1,1,max(.001,f)); o.location.z=k*SG+SG*.5*f if f>.01 else -80; bri(m,(1.0+1.5*(k/12)+2.2*pul(EVC[i],t,7))*(.25 if osc else 1),COL[(i+int(b//8))%5] if 24<=b<40 or b>=56 else COL[i])
    for k,(o,m) in enumerate(SEG[4]): f=cl(lv-k); o.scale=(1,1,max(.001,f)); o.location.z=k*SG+SG*.5*f if f>.01 else -80; bri(m,1.2+2.5*(pul(Ro,t,8) if osc else p),COL[4])
    for i,P in enumerate(PA):
        ev=EVC[i]; d=ult(ev,t)[1]; up=zt[i]-niv(i,t)[0]*SG; mi=(0,0); sm=.95; op=.75 if up>.12 else .25; cej=(.6,0); ojo=1.08; inc=.13*math.sin(math.pi*b+i)
        if osc: mi=((2.72-XS[i])*.3,-.35 if b<44 else .1); sm=-.25; op=0 if b<44 else .35; cej=(.7,-.3); inc=.03*math.sin(t*20)*(b>44); ojo=1.1
        elif b>=64: mi=(cl((2.72-XS[i])*.3),-1); sm=-.2; op=.8; cej=(1,0); ojo=1.3
        elif 48<=b<56: mi=(.6,1); sm=.0; op=.7; cej=(1,-.2); ojo=1.25
        P.pon((XS[i],0),t,z0=zt[i]-up,salta=up,fase=i*2,incl=inc if up>.05 or osc else inc*.6,apl=.22*math.exp(-13*d) if not osc else 0,mira=mi,sm=sm,op=op,cej=cej,ojo=ojo,gira=.30*(XS[i]<2)*osc)
    # el pequeño
    gl=b>=48.; x=2.72; sal=.05*abs(math.sin(math.pi*b)); kw=dict(mira=(-.5,.9),sm=-.7,cej=(.3,.45),op=0,ojo=1.)
    if 16<=b<20: u=(b-17)/1.2; x=2.72-.62*math.sin(math.pi*cl(u)); sal=1.15*4*cl(u)*(1-cl(u)) if u<1 else .05; kw=dict(mira=(-.9,.7),sm=.3 if b<18.2 else -.9,cej=(.3,-.4) if b<18.2 else (.2,.5),op=.3 if 0<u<1 else 0,ojo=1.1)
    elif 24<=b<32: d=min((ult([26*B,28*B,30*B],t)[1]),9); an=1-cl(((math.ceil(b/2)*2)-b)/.7) if 25.2<b<30 else 0; sal=.75*math.sin(math.pi*an); kw=dict(mira=(0,-.9),sm=-.1,cej=(.0,-.5),op=.2,ojo=.95)
    elif 40<=b<44: kw=dict(mira=(-.6 if int(b)%2==0 else .5,.1),sm=-.2,cej=(.8,.3),op=.0,ojo=1.2); sal=0
    elif 44<=b<48: kw=dict(mira=(0,-1),sm=.2,cej=(1,.0),op=.35+.4*pul(Ro,t,8),ojo=1.3); sal=.12*pul(Ro,t,6)
    elif gl and b<64: kw=dict(mira=(0,0),sm=1.,cej=(.5,-.1),op=.8*(b<50 or int(b)%4==3),ojo=1.05); sal=.34*abs(math.sin(math.pi*b)) if b>50.7 else 0
    elif b>=64: kw=dict(mira=(0,-1),sm=-.8,cej=(1,.2),op=1,ojo=1.35); sal=.9*cl((t-64*B)/.2)*(1-cl((t-64*B-.60)/.10))
    VA.pon((x,0),t,z0=vz,salta=sal,fase=1,incl=(.20*math.sin(math.pi*b) if gl else 0),gira=(.35*math.sin(math.pi*b/2) if gl else 0),apl=(.35*math.exp(-6*(t-48*B)) if 48<=b<50 else .4*math.exp(-6*max(0,t-64*B-.72))*(t>64*B+.72) if b>=64 else .20*pul([26*B,28*B,30*B],t,9)),**kw)
    for o in [VA.gorro]+list(VA.gorro.children): o.hide_render=not(gl and b<64.6)
    for i,(g,m) in enumerate(FA): g.rotation_euler=(-.12,.42*math.sin(math.pi*b/4+i*1.6),0); bri(m,(.6+2.6*(ps if i%2 else p))*(0 if osc or b<8 else 1))
    ga=ss((b-48)/1.5)*(1-ss((b-64)/1.5)); lz.location=(-3.5+3*ga,-7,6+SG*20*ga); lz.data.energy=((620+240*p) if not osc else 70)*(1+.5*ga); l2.data.energy=300*en+160*ps*en; l3.data.energy=300+700*p*en; FO.data.energy=520 if osc else 0
    for k,(O,m,V,x0,z0) in enumerate(FU):
        t0=(48.5+k*1.0 if k<7 else 56+2*(k-7)); t0=(49+k*1.5+ (0 if k<5 else 1.))*B; g=t-t0
        for o,v in zip(O,V):
            if 0<g<1.3: s=2.9*(1-math.exp(-3.4*g)); o.location=(x0+v[0]*s,9+v[1]*s,14.6+z0+v[2]*s-1.1*g*g); o.scale=(.085*(1-g/1.3)*1.3,)*3
            else: lejos(o)
        if 0<g<1.3: bri(m,11*(1-g/1.3)+1)
    CF.pon(t,58.5*B,(0,0,13.2),1.0,3.2,suelo=-5)
    sac=vib(t,[(8*B,.10),(24*B,.08),(48*B,.22),(56*B,.12)])+.028*p*(b>=8 and not osc)
    v=lambda a,z:(b-a)/(z-a)
    if b<8: u=v(0,8); camara((.0,-12.2+1.2*u,2.4),(0,0,1.75),60,t,sac)
    elif b<12: camara((-1.6+2.8*v(8,12),-10.6,1.0),(0,0,2.9),47,t,sac)
    elif b<16: u=v(12,16); camara((-2.6+1.8*u,-8.6,3.4),(-1.6+1.4*u,0,3.3),50,t,sac)
    elif b<20: u=v(16,20); camara((2.6,-7.3,1.5),(2.15,0,1.35),56,t)
    elif b<24: u=v(20,24); camara((3.6-7.2*ss(u),-10.6,.7),(0,0,2.9),46,t,sac)
    elif b<28: camara((2.72,-5.6+.4*v(24,28),1.35),(2.72,0,.98),50,t)
    elif b<32: camara((1.7,-9.6,2.2),(1.36,0,2.6),53,t,sac)
    elif b<36: u=v(32,36); camara((-1.0+2.*u,-8.6,4.6),(-.7+1.4*u,0,3.5),50,t,sac)
    elif b<40: camara((0,-12.5,6.4-2*v(36,40)),(0,0,2.9),55,t,sac)
    elif b<44: camara((0,-12.0+.8*v(40,44),1.9),(0,0,1.15),60,t)
    elif b<48: u=v(44,48); camara((2.72,-6.6+2.*u,1.25),(2.72,0,.95),50+6*u,t,.012*math.sin(t*60)*u)
    elif b<56: k=48*B; zc=.70+24.1*SG*eo((t-k-.10)/1.25); u=eo((t-k)/1.6); camara((2.72-.5*u+1.2*math.sin((t-k)*.55)*u,-4.6-1.4*u,zc+.45),(2.72,0,zc+.10),44-2*u,t,sac)
    elif b<60: u=ss(v(56,58.5)); camara((2.2-1.4*u,-6.0-7.6*u,13.6),(2.72*(1-u),0,13.1-.2*u),42+16*u,t,sac)
    elif b<64: u=v(60,64); camara((-2.6+5.2*ss(u),-11.6,11.9),(0,0,12.9),50,t,sac)
    else: g=t-64*B; zc=vz+.45; u=ss(g/.35); camara((2.6*(1-u)+2.72*u,-11.6+4.6*u,11.9*(1-u)+(zc+.35)*u),(0*(1-u)+2.72*u-.35*u,0,12.9*(1-u)+zc*u),50,t,vib(t,[(64*B+.68,.12)]))
if __name__=='__main__': corre(pinta)
