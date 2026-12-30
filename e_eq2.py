from n6 import *
from vivo import _DU,_DV,_FD,_np
"""ecualizador v2: India, Indonesia, Argentina y USA se suman; Brasil espera y revienta la canción"""
U=J('eq2'); B=U['B']; EV=U['ev']; SPE=U['sp']; q=random.Random(5); NM=['in','id','ar','us','br']; INI=[0,8,16,24,40]
XS=[-2.72,-1.36,0,1.36,2.72]; SG=.50; COL=['#ff9a1f','#ff2f55','#2fc8ff','#7a5cff','#3dff6a']; VEN=[]
E_=[[(e[0],e[1]) for e in EV[k] if e[1]>=.44] for k in NM]; ON=[[t for t,_ in L] for L in E_]; FZ=[[f for _,f in L] for L in E_]
Kk=[t for t,g in EV['k']]; Sn=[t for t,g in EV['s']]; Ro=[t for t,g in EV['r'] if t/B>=35.9]; GAM=[[] for _ in range(6)]
for t,f,n in EV['id'][:]+[] if all(len(e)==3 for e in EV['id']) else [tuple(e)+(0,)*(3-len(e)) for e in EV['id']]: GAM[n].append(t)
def venta(c1,c2,esc=2.2,den=.55,e=2.2,base='#0d1030'):
    m=D.materials.new('v'); m.use_nodes=True; n=m.node_tree; b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED'); L=n.links.new; N=n.nodes.new
    g=N('ShaderNodeNewGeometry'); s=N('ShaderNodeVectorMath'); s.operation='SCALE'; s.inputs['Scale'].default_value=esc; L(g.outputs['Position'],s.inputs[0]); sp=N('ShaderNodeSeparateXYZ'); L(s.outputs[0],sp.inputs[0])
    def M(op,a,b_=None):
        k=N('ShaderNodeMath'); k.operation=op; L(a,k.inputs[0]) if hasattr(a,'links') else setattr(k.inputs[0],'default_value',a)
        if b_ is not None: L(b_,k.inputs[1]) if hasattr(b_,'links') else setattr(k.inputs[1],'default_value',b_)
        return k.outputs[0]
    x=M('ADD',sp.outputs[0],M('MULTIPLY',sp.outputs[1],.77)); z=M('MULTIPLY',sp.outputs[2],.8); fx,fz=M('FRACT',x),M('FRACT',z); ma=M('MULTIPLY',M('MULTIPLY',M('GREATER_THAN',fx,.28),M('LESS_THAN',fx,.78)),M('MULTIPLY',M('GREATER_THAN',fz,.25),M('LESS_THAN',fz,.75)))
    cb=N('ShaderNodeCombineXYZ'); L(M('FLOOR',x),cb.inputs[0]); L(M('FLOOR',z),cb.inputs[1]); w=N('ShaderNodeTexWhiteNoise'); L(cb.outputs[0],w.inputs['Vector']); on=M('LESS_THAN',w.outputs['Value'],den); mx=N('ShaderNodeMix'); mx.data_type='RGBA'; 
    cs=[i for i in mx.inputs if i.type=='RGBA']; cs[0].default_value=(*lin(c1),1); cs[1].default_value=(*lin(c2),1); L(M('GREATER_THAN',M('FRACT',M('MULTIPLY',w.outputs['Value'],17.3)),.5),mx.inputs[0]); L([o for o in mx.outputs if o.type=='RGBA'][0],b.inputs['Emission Color']); st=M('MULTIPLY',M('MULTIPLY',ma,on),e); VEN.append((st.node.inputs[1],e)); L(st,b.inputs['Emission Strength']); b.inputs['Base Color'].default_value=(*lin(base),1); b.inputs['Roughness'].default_value=.5; m['st']=1; return m
cielo('#1a0f4a','#5a1f7a',.55)
v1=venta('#ffd27a','#6fe0ff',2.4,.5,2.4); v2=venta('#ff7ad0','#8f7bff',1.7,.45,1.6,'#120b34')
for i in range(26):
    x=-15+i*1.2+q.uniform(-.3,.3); h=q.uniform(4,10.5)*(1 if abs(x)>3.5 else .72); y=q.uniform(8,11); caja(x,y,h/2-1,q.uniform(1.1,1.9),1.6,h,v1 if i%2 else v2,None,.03)
    if i%3==0: caja(x,y,h-1+.5,.05,.05,1.,mat('#222244',.5),None,0); esf(x,y,h-.0+.0,.09,emi('#ff3355',9),None,n=10)
for i in range(16): x=-24+i*3.2; h=q.uniform(8,15)*(1 if abs(x)>5 else .6); caja(x,20,h/2-1,2.7,2,h,v2,None,.03)
LUN=mat('#ffe9c4',.95,em=0.,bump=.9,esc=.0,var=.0) if 0 else D.materials.new('luna'); LUN.use_nodes=True; n9=LUN.node_tree; b9=next(x for x in n9.nodes if x.type=='BSDF_PRINCIPLED'); t9=n9.nodes.new('ShaderNodeTexNoise'); t9.inputs['Scale'].default_value=1.7; t9.inputs['Detail'].default_value=3; c9=n9.nodes.new('ShaderNodeTexCoord'); n9.links.new(c9.outputs['Object'],t9.inputs['Vector']); r9=n9.nodes.new('ShaderNodeValToRGB'); e9=r9.color_ramp.elements; e9[0].position=.40; e9[0].color=(*lin('#c9a98a'),1); e9[1].position=.60; e9[1].color=(*lin('#fff3d6'),1); n9.links.new(t9.outputs[0],r9.inputs[0]); n9.links.new(r9.outputs[0],b9.inputs['Emission Color']); b9.inputs['Emission Strength'].default_value=.80; b9.inputs['Base Color'].default_value=(0,0,0,1)
LU=esf(2.4,44,25,10.5,LUN,None,n=64)
st=[esf(q.uniform(-34,34),52,q.uniform(8,64),q.uniform(.06,.15),emi('#ffffff',5),None,n=6) for _ in range(120)]

sue=mat('#141034',.10,co=1.,bump=.05,esc=1.6); caja(0,-6,-.12,40,32,.2,sue,None,.02)
for y in(-2.4,-4.1,-5.8,-7.5,-9.2): caja(0,y,-.012,26,.03,.012,emi('#8a3dff',2.5),None,0)
for x in range(-6,7): caja(x*1.36+.68,-6.0,-.012,.03,16,.012,emi('#8a3dff',1.2),None,0)
# ecualizador del fondo: espectro real de la canción
FON=[]
for i in range(22):
    c=['#ff2f8a','#ff6a3d','#ffc53d','#4dffa0','#35d6ff','#8a5cff'][min(5,i*6//22)]; m,b=emimat(c,1.); FON.append((caja(-8.4+i*.8,5.4,0,.56,.4,1.,m,None,.0),b,c))
# columnas
SEG=[];GA=mat('#1d1840',.25,co=.9); ORO=mat('#ffc53a',.22,me=.85,co=.4)
for i in range(5):
    S_=[]
    for k in range(28): m,b=emimat(COL[i],1.); S_.append((caja(XS[i],-.16,k*SG+SG/2,1.10,1.44,SG*.82,m,None,.07),b))
    SEG.append(S_); caja(XS[i],-.16,0,1.24,1.62,.16,GA,None,.05); m,b=emimat(COL[i],2.); caja(XS[i],-1.05,.0,1.26,.10,.20,GA,None,.03)
    n=['INDIA','INDONESIA','ARGENTINA','USA','BRAZIL'][i]; texto3(n,XS[i],-1.12,.03,.20 if len(n)>6 else .24,m,None,.02); S_.append(b)
r=.56
def fedora(p): q_=vac(0,.05,.04,p); m=mat('#1b1b24',.7,co=.2); torno([(1.18,.74),(1.24,.79),(1.18,.82),(.72,.82),(.66,1.25),(.50,1.36),(.02,1.28)],m,q_,n=56,on=lambda a,j:.05*math.cos(2*a)*(j<3)); torno([(.735,.83),(.715,.98)],mat('#6fd0ff',.5),q_,n=56,tapa=False); q_.rotation_euler=(-.10,.12,0); return q_
def vaquero(p):
    q_=vac(0,.06,.04,p); m=mat('#8a5a30',.75,bump=.2,esc=14); torno([(.70,.80),(.68,1.20),(.52,1.42),(.02,1.30)],m,q_,n=56); torno([(.715,.82),(.705,.96)],mat('#3a2414',.6),q_,n=56,tapa=False)
    n=56; v=[];
    for R_ in(.66,.95,1.22,1.38):
        for k in range(n): a=2*math.pi*k/n; v.append((R_*math.cos(a),R_*.86*math.sin(a),.80+.30*(max(0,R_-.7)/.68)**2*math.cos(a)**2*1.3-.05*(R_-.66)*abs(math.sin(a))))
    o_=malla(v,[(j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k) for j in range(3) for k in range(n)],m,q_,True); s_=o_.modifiers.new('s','SOLIDIFY'); s_.thickness=.06; q_.rotation_euler=(-.12,0,0); return q_
PA=[pais('in',r),pais('id',r),pais('ar',r,fedora),pais('us',r,vaquero),pais('br',r)]
TOP=[vac(XS[i],0,0) for i in range(5)]                                               # encima de cada columna
# ---- instrumentos: van en una repisa delante, más baja, para que se vea siempre la cara
REP=[]
for i in range(5): g=vac(0,-.98,-.30,TOP[i]); caja(0,.0,-.04,1.04,.52,.08,GA,g,.03); caja(0,-.27,-.04,.98,.02,.035,ORO,g,.005); g2=vac(0,0,0,g); g2.scale=(.86,)*3; REP.append(g2)
def tambor(p,x,z,R,h,cu,aro,n2=None):
    g=vac(x,0,z,p); g.rotation_euler=(.42,0,0); k=vac(0,0,0,g); torno([(R*.72,0),(R*1.06,h*.35),(R*1.0,h*.88),(R*.96,h)],cu,k,n=40); torno([(R*1.06,h*.84),(R*1.10,h*.92),(R*1.04,h*1.02),(R*.92,h*1.02)],aro,k,n=40,tapa=False); torno([(R*.95,h*.99),(R*.93,h*1.01),(.002,h*1.015)],mat('#fff4e2',.5),k,n=40)
    if n2: torno([(R*.42,h*1.012),(R*.40,h*1.03),(.002,h*1.035)],mat('#15131c',.35,co=.4),k,n=30)
    return k
AC_=mat('#d9dde8',.16,me=.95); MAD=mat('#7a3b1c',.4,co=.6,bump=.1,esc=10)
T1=tambor(REP[0],.24,.02,.20,.40,MAD,mat('#f0c890',.6),1); T2=tambor(REP[0],-.22,.02,.27,.36,AC_,mat('#c23b3b',.5),1)
BO_=vac(0,0,0,REP[1]); caja(0,0,.13,1.06,.34,.20,mat('#9c1f2b',.35,co=.7),BO_,.04); [caja(0,-.18,z,1.08,.03,.03,ORO,BO_,.01) for z in(.06,.21)]; KET=[]
for k in range(5): g=vac(-.42+.21*k,0,.23,BO_); torno([(.07,0),(.105,.03),(.10,.09),(.045,.115),(.04,.15),(.002,.165)],ORO,g,n=28); KET.append(g)
GO=vac(0,.62,0,TOP[1]); [caja(s*.62,0,.95,.09,.12,1.9,mat('#9c1f2b',.35,co=.7),GO,.03) for s in(-1,1)]; caja(0,0,1.92,1.5,.14,.12,mat('#9c1f2b',.35,co=.7),GO,.04); [esf(s*.75,0,1.98,.08,ORO,GO,n=14) for s in(-1,1)]; GD=vac(0,-.02,1.86,GO); x_=vac(0,0,-.50,GD); x_.rotation_euler=(math.pi/2,0,0); torno([(.50,-.05),(.52,0),(.46,.05),(.16,.05),(.13,.10),(.002,.12)],ORO,x_,n=56); [tubo([(s*.2,0,0),(s*.2,0,-.12)],.012,mat('#e8d8b0',.8),GD) for s in(-1,1)]
BN=vac(0,0,.24,REP[2]); NE_=mat('#14141c',.18,co=1.); LA=[vac(0,0,0,BN) for _ in(0,1)]
for s,g in zip((-1,1),LA): caja(0,0,0,.17,.30,.42,NE_,g,.03); [esf(s*.095,-.10+.10*a,-.13+.09*c,.022,mat('#fffbe8',.2,co=1),g,n=10) for a in range(3) for c in range(4)]; [caja(0,-.155,z,.14,.012,.02,ORO,g,0) for z in(-.17,.17)]
FUE=[caja(0,0,0,.022,.27 if k%2 else .23,.40 if k%2 else .34,mat('#d3203a' if k%2 else '#ffe9c8',.5),BN,.0) for k in range(17)]
GU=vac(0,0,.27,REP[3]); GU2=vac(0,0,0,GU); GU2.rotation_euler=(0,-.30,0)
n_=48; co=[(1+.0) for _ in range(n_)]; pt=[]
for k in range(n_): a=2*math.pi*k/n_; R_=.235*(1+.18*math.cos(2*a)+.10*math.cos(3*a+.4)-.05*math.cos(a)); pt.append((-.26+R_*1.15*math.cos(a),R_*math.sin(a)))
malla([(x,-.05,z) for x,z in pt]+[(x,.05,z) for x,z in pt],[tuple(range(n_))[::1],tuple(range(n_,2*n_))[::-1]]+[(k,k+n_,(k+1)%n_+n_,(k+1)%n_) for k in range(n_)],mat('#e6202e',.12,co=1.),GU2,bis=.02); caja(-.22,-.062,.0,.20,.012,.20,mat('#fff8ee',.3,co=.6),GU2,.004); [caja(x,-.074,0,.035,.02,.15,NE_,GU2,.005) for x in(-.30,-.20,-.10)]; caja(.27,-.045,0,.62,.04,.065,MAD,GU2,.008); caja(.64,-.045,.01,.17,.04,.12,MAD,GU2,.01); [esf(.58+.045*k,-.045,.075*s,.016,AC_,GU2,n=8) for k in range(3) for s in(-1,1)]; [caja(.13,-.07,-.02+.013*k,.86,.004,.004,AC_,GU2,0) for k in range(4)]
SU=tambor(REP[4],0,.02,.30,.40,mat('#0d9b4a',.25,co=.9),mat('#ffd21f',.25,co=.9))
AP=vac(0,-1.10,-.33,PA[4].h); mA=mat('#ffe01f',.15,co=1.); k_=torno([(.17,-.10),(.17,.10)],mA,AP,0,-.10,0,n=30); k_.rotation_euler=(0,math.pi/2,0); caja(0,.02,.07,.16,.26,.13,mA,AP,.02); esf(0,-.12,.0,.05,mat('#141018',.3),AP,n=10)
GS=vac(0,0,0,PA[4].h)                                                                   # gafas de sol
for k in(-1,1):
    P_=pega(base_ojo(k),_DU*(EW+.045),_DV*(EH*.86)+.01,.055); malla([tuple(map(float,v)) for v in P_],_FD,mat('#07070c',.05,co=1.),GS,True); an=_np.arange(41)*2*math.pi/40; P_=pega(base_ojo(k),(EW+.05)*_np.cos(an),(EH*.86+.005)*_np.sin(an)+.01,.06); tubo([tuple(map(float,v)) for v in P_],.022,ORO,GS)
tubo([(-.07,-1.045,.21),(0,-1.06,.24),(.07,-1.045,.21)],.026,ORO,GS)
def altavoz(s):
    g=vac(s*.98,.10,0,TOP[4]); caja(0,0,.60,.74,.6,1.2,mat('#15131f',.35,co=.7),g,.05); C_=[]
    for z,R in((.40,.29),(.92,.17)): c=vac(0,-.31,z,g); c.rotation_euler=(math.pi/2,0,0); m,b=emimat('#ffe14a',3.); torno([(R,0),(R*1.08,.03),(R,.05)],m,c,n=36,tapa=False); d=vac(0,0,0,c); torno([(R*.95,.02),(R*.5,-.05),(R*.4,-.02),(.002,.03)],mat('#2b2838',.5),d,n=36); C_.append((d,b))
    return g,C_
AL=[altavoz(s) for s in(-1,1)]
AN=[]
for k in range(5): m,b=emimat('#eaff5a',5.); AN.append((torno([(.985,-.006),(1.012,-.006),(1.012,.006),(.985,.006)],m,None,n=72,tapa=False),b))
GOT=[esf(0,0,-900,.05,mat('#8fe0ff',.08,co=1.,em=.4),None,(.7,.7,1.2),12) for _ in range(5)]
FA=[]
for i,c in enumerate(('#ff2f9a','#35d6ff','#ffd23f','#9a5bff','#3dff8a')): m,b=emimat(c,3.); b.inputs['Alpha'].default_value=.085; g=vac(-6+3*i,7.0,0); torno([(.05,0),(2.4,62)],m,g,n=24,tapa=False); FA.append((g,b))
LSR=[]
for i in range(10): m,b=emimat(['#3dffb0','#ff4fd0'][i%2],9.); g=vac((-1)**i*4.4,7.2,0); torno([(.018,0),(.018,60)],m,g,n=8,tapa=False); LSR.append((g,b,i))
FU=[]
for k in range(10): m,b=emimat(['#ff4d7d','#ffd84a','#5be7ff','#b98bff','#7dff9a'][k%5],8.); FU.append(([esf(0,0,-90,.085,m,None,n=8) for _ in range(44)],b,[(lambda a,z:(math.sqrt(1-z*z)*math.cos(a),.4*math.sqrt(1-z*z)*math.sin(a),z))(j*2.399,1-2*(j+.5)/44) for j in range(44)],(-1)**k*q.uniform(1.6,4.6),q.uniform(-1.,2.5)))
CF=Conf(150,CO6,4); lz=area(-3.5,-7,6,0,0,2,620,5,(1,.88,.92)); l2=area(5,-4,3,0,0,3,300,3,(.55,.75,1)); l3=area(0,5,8,0,0,2.5,500,5,(1,.4,.9)); FO=area(2.72,-3.0,5.0,2.72,0,.8,0,.9,(1,.97,.9)); FO.data.spread=.9
for g,_ in FA: 
    for o in g.children: o.visible_diffuse=False; o.visible_shadow=False
FIN=64
def amp(i,b): return 2.7 if b<8 and i==0 else 4.2-.2*i if b<32 else (1.6 if b<48 else 3.0)
def base(i,b):
    if i==4: return 1.3
    return 2.6 if b<32 else 1.3 if b<48 else 1.3+11.5*eo((b-48-.35*i)/2.4)
def alt(i,t):
    """altura de la columna i (segmentos)"""
    b=t/B
    if b>=FIN:
        H0=alt(i,FIN*B-1e-4); g=t-FIN*B-.10; Hm=H0+.8*math.sin(math.pi*cl((g+.10)/.2)); z=Hm-(9.5*g*g/SG if g>0 else 0); tc=math.sqrt(max(0,(H0-1.3))*SG/9.5); 
        return z if g<tc else 1.3+.9*abs(math.sin((g-tc)*11))*math.exp(-6*(g-tc))
    if i==4:
        if b<32: 
            u=[x for x in(6.4,14.4,22.4) if x<=b<x+1.6]; return 1.3+(1.5*mue((b-u[0])/1.3,1.2,3)*(1-ss((b-u[0]-1.35)/.2)) if u else 0)
        if b<36: return 1.3-.15*math.exp(-9*pul_(t,33.5*B))
        if b<39: k,d=ult(Ro,t); return 1.3+.12*(k+1)+.45*math.exp(-10*d)
        if b<40: return 2.8-1.7*ss((b-39.1)/.75)                                           # se agacha antes de salir disparado
        top=1.1+20.9*eo((t-40*B)/1.05)-5.5*ss((b-47.6)/2.); k,d=ult(ON[4],t); return top+(1.1*FZ[4][k]*math.exp(-7*d) if k>=0 and b>42 else 0)
    if b<INI[i]: return 1.3+.10*pul(Kk or [0],t)*(b>24)
    F=base(i,b); 
    if 32<=b<48: g=t-32*B; H0=alt(i,32*B-1e-4); a=max(1.3,H0-9.5*g*g/SG); return a+(.35*pul(Kk,t,8) if b>=40 else 0)
    k,d=ult(ON[i],t)
    if k<0: return F
    A=amp(i,b); H=lambda n:A*FZ[i][n]*(.75+.25*abs(math.sin(n*2.4+i))) if n>=0 else 0
    pr=ult(ON[i],ON[i][k]-.001)[1]; ho=H(k-1)*math.exp(-4.2*pr) if k else 0; pk=max(H(k),ho); su=cl(d/.045); h=pk*math.exp(-4.2*max(0,d-.045)); return F+(ho+(h-ho)*su if d<.045 else h)
def pul_(t,a): return t-a if t>=a else 9
def fresco(i,t,k=9.): n,d=ult(ON[i],t); return FZ[i][n]*math.exp(-k*d) if n>=0 else 0
def hit(L,t,k=14.): return pul(L,t,k)
def pinta(t):
    b=t/B; p=pul(Kk,t,8); ps=pul(Sn,t,9); caos=b>=48 and b<FIN; osc=32<=b<40; drop=40<=b<FIN; fin=b>=FIN; apag=ss((b-FIN)/2.)
    lvl=(.30 if b<8 else .45 if b<16 else .60 if b<24 else .85) if b<32 else .07 if osc else 1.25 if not fin else 1.25-.95*apag
    H=[alt(i,t) for i in range(5)]; Z=[h*SG for h in H]; act=[(INI[i]<=b<32) or (caos if i<4 else drop) for i in range(5)]
    for i in range(5):
        fr=fresco(i,t) if act[i] else 0; e0=(.52+1.0*fr) if act[i] else (.13 if not(i==4 and (osc or b<32)) else .34)
        if fin: e0=(.6*(1-apag)+.13+1.2*math.exp(-6*(t-FIN*B)))
        if i==4 and 36<=b<40: e0=.30+1.1*pul(Ro,t,8)+(1.6*ss((b-39)/.9))
        c=COL[i] if not caos or b<56 else COL[(i+int(b))%5]
        for k in range(28): o,m=SEG[i][k]; f=cl(H[i]-k); o.scale=(1,1,max(.001,f)); o.location.z=k*SG+SG*.5*f if f>.01 else -80; bri(m,e0*(.55+.75*(k/max(3,H[i]))**1.5),c)
        bri(SEG[i][28],(3.+4*fr) if act[i] or (i==4 and osc) else .5,COL[i]); TOP[i].location.z=Z[i]
    # los cinco
    quien=0 if b<8 else 1 if b<10 else 0 if b<13 else 2 if b<18 else 1 if b<21 else 3
    for i in range(4):
        P=PA[i]; fr=fresco(i,t,10); k,d=ult(ON[i],t); mi=(0,-.1); sm=.95; op=.65 if fr>.45 else .15; cej=(.6,0); ojo=1.06; inc=.14*math.sin(math.pi*b/1+i); sal=.16*fr*(FZ[i][k] if k>=0 else 0)*2.0*math.sin(math.pi*cl(d/.16)) if d<.16 else 0; gi=0; ap=.20*math.exp(-13*d) if k>=0 else 0
        if i==3 and act[3]: gi=.25*math.sin(math.pi*b/2); cej=(.3,-.35); sm=.8; tl=0
        if i==2 and act[2]: inc=.24*math.sin(math.pi*b/2); cej=(.8,.25) if int(b/4)%2 else (.5,-.1); op=.5 if fr>.6 else .1
        if not act[i]:
            dx=XS[quien]-XS[i]; mi=(cl(dx*.4),0); gi=cl(dx*.22,-.55,.55); sm=.7; op=0; cej=(.4,0); inc=.05*math.sin(math.pi*b); sal=0; ap=.05*abs(math.sin(math.pi*b))
            if b<32 and INI[i]-1.2<b: gi*=.2; mi=(0,0); cej=(.9,-.2); ap=.22*ss((b-INI[i]+1.2)/1.0); sm=1
        if osc: dx=XS[4]-XS[i]; mi=(1,0); gi=.62-.06*i; sm=-.1 if b<36 else .1; op=0 if b<36 else .3; cej=(.8,-.1); inc=0; sal=0; ap=0; ojo=1.12
        if osc and 33.5<=b<34.4: sm=-.5; cej=(.1,-.5); ojo=.8
        if 40<=b<48: mi=(.7,1); gi=.45; sm=.3; op=.9 if b<43 else .4; cej=(1,.1); ojo=1.3; sal=.10*p; ap=.12*p; inc=.1*math.sin(math.pi*b)
        if fin: mi=(.9,0) if b>65.3 else (0,-1); gi=.5*ss((b-65.3)/.5)*(1 if i<4 else 0); sm=.9 if b>65.3 else -.1; op=.8*(1-ss((b-65)/.5)); cej=(1,0); ojo=1.25-.2*ss((b-65)/1); sal=.0; ap=.3*math.exp(-9*max(0,b-65.6)) if b>65.6 else 0; inc=0
        if fin and b>66.6: u=ss((b-66.6)/1.2); gi=gi*(1-u)+(0 if i==0 else cl((XS[0]-XS[i])*.22,-.55,.55))*u; mi=((mi[0])*(1-u)+(0 if i==0 else -1)*u,mi[1])
        P.pon((XS[i],.16),t,z0=Z[i],salta=sal,fase=i*2,incl=inc,apl=ap,mira=mi,sm=sm,op=op,cej=cej,ojo=ojo,gira=gi)
    # BRASIL
    P=PA[4]; nerv=.03*math.sin(t*46); kw=dict(mira=(-1,.1),sm=.35,cej=(.6,.15),op=0,ojo=1.05,gira=-.42); inc=.05*math.sin(math.pi*b); sal=0; ap=.05*abs(math.sin(math.pi*b)); esc=1.; gaf=0; api=0
    if 2.2<b<4: kw=dict(mira=(0,0),sm=1,cej=(.9,0),op=.5*pul(ON[0],t,8)+.1,ojo=1.18,gira=-.1); sal=.10*abs(math.sin(2*math.pi*b)); inc=.10*math.sin(2*math.pi*b)
    for x in(6.4,14.4,22.4):
        if x<=b<x+1.6:
            u=b-x; ap=.25*math.sin(math.pi*cl(u/.35)) if u<.35 else 0; kw=dict(mira=(0,0),sm=1,cej=(1,0),op=cl((u-.3)/.2),ojo=1.25,gira=0); sal=.45*math.sin(math.pi*cl((u-.35)/1.15)); inc=0
        if x+1.6<=b<x+3.6: u=b-x-1.6; kw=dict(mira=(-1,.3) if u<.7 else (0,.9),sm=-.8,cej=(.9,.45) if u<.7 else (.1,.5),op=.3 if u<.3 else 0,ojo=1.2 if u<.7 else .85,gira=-.4 if u<.7 else 0); ap=.18*ss(u/.4)*(1-ss((u-1.6)/.4)); inc=.06*math.sin(9*u)*math.exp(-3*u)
    if osc:
        lado=[-1,1,-.6,0][int((b-32)*1.0)%4]; kw=dict(mira=(lado,.1),sm=-.35,cej=(.9,.45),op=0,ojo=1.28,gira=.3*lado); inc=nerv*.8; ap=.03+.03*math.sin(t*30)
        if 33.35<=b<34.5: api=ss((b-33.35)/.12)*(1-ss((b-34.3)/.2)); kw=dict(mira=(0,-.4) if b<33.7 else (-1,.2),sm=0,cej=(.9,.4),op=0,ojo=1.1 if b<33.7 else 1.3,gira=0); ap=.15*math.exp(-6*(b-33.5)) if b>33.5 else -.08
        if 36<=b<39: u=(b-36)/3; kw=dict(mira=(0,-.2*u),sm=.2+.6*u,cej=(1,.2-.6*u),op=.15*pul(Ro,t,8),ojo=1.3-.1*u,gira=0); inc=nerv*(1+2*u); ap=.12*pul(Ro,t,10)
        if b>=38.6: api=ss((b-38.6)/.25)
        if 39<=b: u=(b-39.); kw=dict(mira=(0,0),sm=.5,cej=(.2,-.6),op=0,ojo=1.1,gira=0); ap=-.14*(1-ss((u-.55)/.2))*math.sin(math.pi*cl(u/.55)*.5)+.30*ss((u-.55)/.35); inc=.05*math.sin(t*90)
    if drop:
        u=t-40*B; fr=fresco(4,t,9); gaf=mue(u/.45-1.2,1.6,5) if u>.54 else 0; kw=dict(mira=(0,0),sm=1,cej=(.7,-.2),op=.9 if b<41.2 or fr>.7 else .25,ojo=1.1,gira=.32*math.sin(math.pi*b/2)*(b>42)); inc=.22*math.sin(math.pi*b)*(b>41.6); sal=.32*abs(math.sin(math.pi*b))*(b>=42); ap=-.22*math.exp(-3*u) if b<42 else .14*max(0,1-6*abs(math.sin(math.pi*b)))
        esc=1+.18*mue(u/.4,1.6,5)
        for x in(47,55,63):
            if x<=b<x+.95: api=ss((b-x)/.1)*(1-ss((b-x-.8)/.15)); kw['gira']=0; kw['op']=0
        if b<40.3: api=1-ss((b-40)/.3)
    if fin: u=t-FIN*B; esc=1.18-.18*ss(u/.6); gaf=1 if u<.45 else 0; kw=dict(mira=(0,-1) if b<65.6 else (0,0),sm=-.2 if b<65.6 else 1,cej=(1,0),op=1 if b<65.6 else .4*(1-ss((b-66)/1)),ojo=1.3-.2*ss((b-65.6)/1),gira=-.42*ss((b-66.8)/1)); inc=0; ap=.32*math.exp(-8*max(0,b-65.8)) if b>65.8 else 0; 
    if fin and b>66.8: u=ss((b-66.8)/1.1); kw['mira']=(-u,.1*u); kw['sm']=1-.65*u; ap+=.05*abs(math.sin(math.pi*b))*u
    P.r=r*esc; P.pon((XS[4],.16+.04*(esc-1)),t,z0=Z[4],salta=sal,fase=1,incl=inc,apl=ap,**kw)
    GS.scale=(max(.0001,min(1.15,gaf)),)*3 if gaf>.01 else (.0001,)*3; GS.location=(0,0,(1-min(1,gaf))*1.6 if gaf>0 else 0); AP.scale=(max(.0001,1.35*api),)*3
    # instrumentos
    n=lambda f_:[e[0] for e in EV['in'] if f_(e[1])]
    for g,L in((T1,N1),(T2,N2)): h=hit(L,t,20) if act[0] or fin else 0; g.scale=(1+.10*h,1+.10*h,1-.24*h)
    T1.parent.location.z=.02+.05*hit(N1,t,16)*(act[0]); T2.parent.location.z=.02+.05*hit(N2,t,16)*(act[0])
    for k,g in enumerate(KET): h=hit(GAM[k],t,13)*act[1]; g.location.z=.23+.10*h; g.scale=(1+.25*h,1+.25*h,1-.2*h)
    dg=ult(GAM[5],t)[1]; GD.rotation_euler=(.38*math.exp(-1.6*dg)*math.sin(dg*13)*(b<32 or caos),0,0)
    k,d=ult(ON[2],t); w=.23+(.17*(.5+.5*math.sin(math.pi*b-1.2))+.05*math.exp(-10*d) if act[2] else .02*math.sin(t*2)); 
    for s,g in zip((-1,1),LA): g.location=(s*(w+.09),0,.05*abs(s)*(w-.23)*2); g.rotation_euler=(0,-s*.9*(w-.23),0)
    for j,o in enumerate(FUE): u=(j-8)/8.5; o.location=(u*w,0,.10*(w-.2)*(u*u)); o.rotation_euler=(0,-u*.9*(w-.23),0)
    d=ult(ON[3],t)[1] if act[3] else 9; GU2.rotation_euler=(.0,-.30+.16*math.exp(-9*d)*math.cos(d*40)-.10*math.exp(-5*d),0); GU.location.z=.27+.05*math.exp(-9*d)
    h=hit([x*B for x in ()]+SURD,t,11)*drop; SU.scale=(1+.12*h,1+.12*h,1-.26*h)
    ab=mue((b-40.5)/1.4,1.3,4) if 40.5<b<FIN else (1-ss((b-FIN)/.5) if fin else 0)
    for g,C_ in AL:
        g.scale=(max(.0001,ab),)*3; 
        for c,m in C_: c.location.z=.05*p; c.scale=(1+.10*p,)*2+(1,); bri(m,2+9*p,COL[4] if int(b)%2 else '#ffe14a')
    for j,(o,m) in enumerate(AN):
        ks=[x for x in ANT if x<=t][-5:]; lejos(o)
        if j<len(ks) and drop: g=(t-ks[-1-j]); v=.9; R=.6+(9.5 if ks[-1-j]<40.1*B else 5.)*eo(g/v)*.9
        else: continue
        if g<v: o.location=(XS[4],1.0,Z[4]+.6); o.rotation_euler=(1.45,0,0); o.scale=(R,R,1+2*(1-g/v)); bri(m,6*(1-g/v)**1.5,'#eaff5a' if j%2 else '#5affb0')
    for j,o in enumerate(GOT):
        f=(t*1.7+j*.21)%1.05; a=[-.75,.75,-.45,.5,.0][j]
        if 32.6<=b<39: o.location=(XS[4]+a*r*1.05+a*.35*f,-.18,Z[4]+r*1.75+.35*f-1.1*f*f); o.scale=(.042*(1-f*.5),.042*(1-f*.5),.07*(1-f*.5))
        else: lejos(o)
    # fondo y luces
    fi=min(len(SPE)-1,int(round(t*60))); sp=SPE[fi]
    for (o,m,c),v in zip(FON,sp): h=.15+(6.2 if drop else 4.0)*v**1.5*(1 if not osc else .5); o.scale=(1,1,h); o.location.z=h/2-.1; bri(m,(.25+.9*v)*(.55+.5*min(1,lvl))*(1 if not osc else .45),c)
    for inp,e in VEN: inp.default_value=e*(.55+.35*min(1,lvl)+.35*ps*(b>=24)) if not osc else e*.28
    for i,(g,m) in enumerate(FA): g.rotation_euler=(-.10,.46*math.sin(math.pi*b/4+i*1.3),0); bri(m,(.5+2.8*(ps if i%2 else p)) if (24<=b<32 or drop) else 0); g.scale=(1,1,1) if (24<=b<32 or drop) else (.001,)*3
    for g,m,i in LSR: v=drop; g.scale=(1,1,1) if v else (.001,)*3; k=(-1)**i; g.rotation_euler=(-.04,-k*((i//2-2)*.17*(.45+.55*abs(math.sin(math.pi*b/4)))+.22),0); bri(m,1.5+7*(p if int(b)%2==0 else ps),['#3dffb0','#ff4fd0','#ffe14a','#4fb8ff'][(i+int(b//2))%4])
    zz=Z[4]*(1 if 40<=b<48 else .8 if drop else 0)*1.; zz=zz if drop else (Z[4]*.8 if fin else 0); lz.location=(-3.2+2*(zz>3),-7,6+zz); lz.data.energy=620*(.35+.75*lvl)*(1 if not osc else .35)+260*p*(b>=24); l2.location.z=3+zz; l2.data.energy=300*lvl+170*ps; l3.location.z=8+zz; l3.data.energy=(260+600*p)*lvl
    FO.data.energy=150 if osc and b<39.95 else 0
    for k,(O,m,V,x0,z0) in enumerate(FU):
        t0=(41.+k*.0+[0,1.5,3,4.5,6,8,10.5,13,16,20][k])*B; g=t-t0
        for o,v in zip(O,V):
            if 0<g<1.4: s=3.2*(1-math.exp(-3.4*g)); o.location=(x0+v[0]*s,9+v[1]*s,(15 if k<5 else 12.)+z0+v[2]*s-1.1*g*g); o.scale=(.10*(1-g/1.4),)*3
            else: lejos(o)
        if 0<g<1.4: bri(m,12*(1-g/1.4)+1)
    CF.pon(t,(40.1 if b<48 else 48.2)*B,(XS[4],0,11.6) if b<48 else (0,0,7.5),1.,2.2 if b<48 else 3.2,suelo=-5)
    # cámara
    sac=vib(t,[(8*B,.07),(16*B,.07),(24*B,.10),(40*B,.26),(48*B,.14),(56*B,.10),(FIN*B,.14),(65.7*B,.10)])+.022*p*(24<=b<32 or drop)
    v=lambda a,z:cl((b-a)/(z-a)); z4=Z[4]+.62; IA=((-2.35,-4.0,2.0),(-2.66,-.1,1.75),40); LE=lambda a,c,u:tuple(x+(y-x)*u for x,y in zip(a,c)); br=((2.35,-4.5,1.6),(2.72,-.1,1.28),42)
    def mez(A,C_,u): return LE(A[0],C_[0],u),LE(A[1],C_[1],u),A[2]+(C_[2]-A[2])*u
    zi=(Z[0]-1.9)*.45
    if b<2.1: K=mez(IA,((-2.95,-3.45,1.95),(-2.70,-.1,1.85),40),v(0,2.1)); K=(LE(K[0],(0,0,zi),0),(K[1][0],K[1][1],K[1][2]+zi),K[2])
    elif b<2.6: K=mez(((-2.95,-3.45,1.95),(-2.70,-.1,1.85),40),br,ss(v(2.1,2.6)))
    elif b<4: K=mez(br,((2.55,-4.0,1.5),(2.72,-.1,1.3),42),v(2.6,4))
    elif b<6.4: K=((0,-12.3+.7*v(4,6.4),2.3),(0,0,2.0),56)
    elif b<8: K=((2.2,-4.7,1.45),(2.72,-.1,1.65),42)
    elif b<10.2: u=ss(v(8,8.5)); K=((-1.36+.9*(1-u)+.5*v(8,10.2),-6.4+2.0*u,1.2),(-1.36,-.05,2.0+.25*(Z[1]-2)),42)
    elif b<14.4: u=v(10.2,14.4); K=((-3.4+2.4*ss(u),-7.0,2.2),(-2.04,0,2.05),50)
    elif b<16: K=((3.1,-4.7,1.45),(2.72,-.1,1.65),42)
    elif b<18.2: u=ss(v(16,16.5)); K=((-.9*(1-u)-.35+.5*v(16,18.2),-6.4+1.9*u,1.0),(0,-.05,2.0+.25*(Z[2]-2)),42)
    elif b<22.4: u=v(18.2,22.4); K=((.4-2.6*ss(u),-8.8,2.6),(-1.36,0,2.15),52)
    elif b<24: K=((2.72,-4.3,1.2),(2.72,-.1,1.65),42)
    elif b<26: u=ss(v(24,24.5)); K=((1.36+.9*(1-u)-.4*v(24,26),-6.4+1.9*u,1.1),(1.36,-.05,2.0+.25*(Z[3]-2)),42)
    elif b<29: u=v(26,29); K=((-3.6+4.6*ss(u),-10.4,.8),(-.6,0,2.55),54)
    elif b<32: u=v(29,32); K=((2.6-3.2*u,-11.6,4.9),(0,0,2.1),55)
    elif b<34.6: K=mez(((.0,-12.4,2.2),(0,0,1.75),59),((.5,-10.6,2.0),(.6,0,1.6),59),ss(v(32,34.6)))
    elif b<40: u=v(34.6,40); K=mez(((2.0,-6.0,1.7),(2.72,-.1,1.25),44),((2.72,-3.0,1.55),(2.72,-.1,1.35),46),u*u*(3-2*u)); K=(K[0],(K[1][0],K[1][1],K[1][2]+.7*(Z[4]-.65)),K[2])
    elif b<44: u=eo((t-40*B)/1.5); K=((2.72-1.3*u+.5*(b-41)*u*.4,-3.6-2.9*u,z4+.10-1.2*u*(1-v(41,44))+.3*v(41,44)),(2.72,-.1,z4+.05),46-2*u)
    elif b<48: u=v(44,48); K=((5.3-4.4*ss(u),-6.2+.5*u,z4+.9),(2.72,0,z4-.05),44)
    elif b<50.5: u=ss(v(48,50.3)); K=mez(((.9,-5.7,z4+.9),(2.72,0,z4-.05),44),((-.8,-12.4,8.6),(.25,0,7.9),53),u)
    elif b<56: u=v(50.5,56); K=((-.8+3.6*ss(u),-12.4+.4*u,8.6-1.8*u),(.25,0,7.9),53)
    elif b<58: K=((1.7-.7*v(56,58),-5.9,7.2),(.68,0,7.65),42)
    elif b<60: K=((-3.0+.8*v(58,60),-5.9,7.2),(-2.04,0,7.75),44)
    elif b<64: u=v(60,64); K=((2.6-5.0*ss(u),-12.0,6.4+3.2*u),(.25,0,7.9),53)
    elif b<66.6: u=ss((b-64.4)/1.5); K=mez(((-2.4,-12.0,9.6),(.25,0,7.9),53),((-.4,-11.8,2.4),(.0,0,1.9),58),u)
    else: K=mez(((-.4,-11.8,2.4),(.0,0,1.9),58),IA,ss(v(66.6,68)))
    camara(*K,t,sac)
SURD=[x*B for x in ([40+k for k in range(24)])]; ANT=[x*B for x in(40,40.75,41.5,44,48,56,60)]
N1=[e[0] for e in EV['in'] if e[1]!=.6]; N2=[e[0] for e in EV['in'] if e[1]>.5]
for L in(N1,N2): L.sort()
if __name__=='__main__': corre(pinta)
