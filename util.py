# escenarios: cada función construye un sitio; VAR: d (día) n (noche) s (amanecer/ocaso)
from base import *
VAR='d'; FG=[]
q0=random.Random(11)
def fg(*o):
    for a in o: FG.append(a)
    return o[0] if o else None
def ter(h,col,x=(-60,60),y=(-9,110),n=(110,100),bump=.6,esc=6,var=.15,ro=.95,sub=0,co=0):
    v=[(x[0]+(x[1]-x[0])*i/(n[0]-1),y[0]+(y[1]-y[0])*(j/(n[1]-1))**1.7) for j in range(n[1]) for i in range(n[0])]
    return malla([(a,b,h(a,b)) for a,b in v],[(j*n[0]+i,j*n[0]+i+1,(j+1)*n[0]+i+1,(j+1)*n[0]+i) for j in range(n[1]-1) for i in range(n[0]-1)],mat(col,ro,bump=bump,esc=esc,var=var,co=co),None,True,sub=sub)
def rui(x,y,s=1.,sd=0): return (math.sin(x*s+sd)*math.cos(y*s*1.3+sd*2)+.5*math.sin(x*s*2.3+1+sd)*math.cos(y*s*2.1+sd)+.25*math.sin(x*s*5.1+sd*3)*math.sin(y*s*4.7))/1.75
def llano(col,ini=14,alt=3,sd=0,**k): return ter(lambda x,y:.03*rui(x,y,.8,sd)+(alt*ss((y-ini)/30)*(1+.7*rui(x,y,.09,sd)) if y>ini else 0),col,**k)
def matnieve(col,nieve,h):
    k=('nz',col,nieve,round(h,1))
    if k in MT: return MT[k]
    m=D.materials.new('mz'); m.use_nodes=True; n=m.node_tree; b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED'); L=n.links.new; N=n.nodes.new; b.inputs['Base Color'].default_value=(*lin(col),1); b.inputs['Roughness'].default_value=.9
    g=N('ShaderNodeTexCoord'); t=N('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=.55; t.inputs['Detail'].default_value=6; L(g.outputs['Object'],t.inputs['Vector']); sp=N('ShaderNodeSeparateXYZ'); L(g.outputs['Object'],sp.inputs[0])
    a=N('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=h*.55; L(t.outputs[0],a.inputs[0]); L(sp.outputs[2],a.inputs[2]); r=N('ShaderNodeMapRange'); r.interpolation_type='SMOOTHSTEP'; r.inputs[1].default_value=h*.80; r.inputs[2].default_value=h*.84; L(a.outputs[0],r.inputs[0])
    x=N('ShaderNodeMix'); x.data_type='RGBA'; x.inputs[6].default_value=(*lin(col),1); x.inputs[7].default_value=(*lin(nieve),1); L(r.outputs[0],x.inputs[0]); L(x.outputs[2],b.inputs['Base Color'])
    t.name='nz'; m['nz']=(h*.545,h*.02,.55,h*.55); m['nc']=lin(nieve); MT[k]=m; return m
def monte(x,y,r,h,col,nieve=None,sd=0,n=110,pico=1.6,crater=0,p=None):
    """montaña con aristas"""
    v,f=[],[]
    for j in range(n):
        for i in range(n):
            u,w=-1+2*i/(n-1),-1+2*j/(n-1); d=math.hypot(u,w); a=math.atan2(w,u); z=max(0,1-d)**pico; z*=1+.35*rui(u*3,w*3,1.6,sd)+.10*math.sin(a*9+sd)*(1-z); 
            if crater and d<crater: z=min(z,(1-crater)**pico*.93-.12*(1-d/crater))
            v.append((x+u*r,y+w*r,h*z-.1))
    F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)]; o=malla(v,F,mat(col,.95,bump=.9,esc=1.4,var=.22),p,True)
    if nieve: o.data.materials.clear(); o.data.materials.append(matnieve(col,nieve,h))
    return o
def agua(col='#1d7fa8',z=0,y=(-9,120),ro=.08,bump=.35,esc=1.6,x=(-80,80)): return caja((x[0]+x[1])/2,(y[0]+y[1])/2,z-.05,x[1]-x[0],y[1]-y[0],.1,mat(col,ro,bump=bump,esc=esc,co=.4),None,0)
def luz(so=(.85,-.6),e=3.6,col=(1,.92,.80),arr='#3f9be8',aba='#ffe7c4',fu=.95):
    if VAR=='n': cielo('#0b1440','#2a2f6e',.55); sol(.7,.7,.55,(.55,.68,1),.1); area(-5,-11,6,0,0,1,260,6,(1,.72,.45))
    elif VAR=='s': cielo('#5a6fd0','#ff9a52',1.0); sol(1.35,-2.5,3.4,(1,.62,.32),.05); area(3,-12,5,0,0,1.5,520,7,(1,.78,.62))
    else: cielo(arr,aba,fu); sol(*so,e,col,.05); area(3,-12,5,0,0,1.5,420,6,(.75,.86,1))
E_=lambda c='#ffd98a',e=9: mat(c,.5,em=e if VAR=='n' else e*.12)
def bomb(P,n=16,col=('#ffd98a',),r=.07,cae=.5,p=None):
    """guirnalda de luces entre puntos"""
    for A,B in zip(P,P[1:]):
        Q=[tuple(A[k]+(B[k]-A[k])*i/12-(cae*4*(i/12)*(1-i/12) if k==2 else 0) for k in range(3)) for i in range(13)]; tubo(Q,.015,mat('#2a2230',.8),p)
        for i in range(n): u=(i+.5)/n; esf(*[A[k]+(B[k]-A[k])*u-((cae*4*u*(1-u)+.08) if k==2 else 0) for k in range(3)],r,mat(col[i%len(col)],.4,em=14 if VAR=='n' else 2.5),p,n=10)
def casa(x,y,w,d,h,col,vent=(3,2),te=None,p=None,balcon=False,marco='#f4efe4',puerta=True,toldo=None):
    g=vac(x,y,0,p); caja(0,0,h/2,w,d,h,mat(col,.85,bump=.18,esc=14,var=.06),g,.03); nx,nz=vent; q=random.Random(int(x*31+y*7+h*5)); fy=-d/2
    for i in range(nx):
        for j in range(nz):
            a=(i+.5)/nx*w-w/2; b=(j+.72)/(nz+.45)*h+(.35 if puerta else 0); ww,wh=min(.62,w/nx*.5),min(1.0,h/(nz+.4)*.56); on=q.random()<.65
            if b+wh/2>h-.1: b=h-.15-wh/2
            caja(a,fy-.02,b,ww+.16,.08,wh+.16,mat(marco,.6),g,.02); caja(a,fy-.045,b,ww,.06,wh,mat('#ffca70',.4,em=7) if VAR=='n' and on else mat('#2d4a66',.12,co=1),g,.01); caja(a,fy-.08,b,.04,.03,wh,mat(marco,.6),g,0)
            if balcon and j: caja(a,fy-.24,b-wh/2-.08,ww+.3,.46,.06,mat('#cfc6b6',.8),g,.01); [caja(a+(k-3)*ww*.2,fy-.44,b-wh/2+.18,.02,.02,.46,mat('#23232b',.4,me=.8),g,0) for k in range(7)]; caja(a,fy-.44,b-wh/2+.42,ww+.3,.03,.03,mat('#23232b',.4,me=.8),g,0)
    if te: malla([(-w/2-.2,-d/2-.2,h),(w/2+.2,-d/2-.2,h),(w/2+.2,d/2+.2,h),(-w/2-.2,d/2+.2,h),(-w/2-.1,0,h+min(1.1,d*.35)),(w/2+.1,0,h+min(1.1,d*.35))],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5),(3,2,1,0)],mat(te,.8,bump=.5,esc=11,var=.12),g)
    if toldo:
        for i in range(8): k=-w/2+(i+.5)*w/8; malla([(k-w/16,fy,1.95),(k+w/16,fy,1.95),(k+w/16,fy-.9,1.55),(k-w/16,fy-.9,1.55)],[(0,1,2,3)],mat(toldo if i%2 else '#fff4e2',.8),g)
    return g
def palmera(x,y,h,sd=1,p=None,z=0):
    q=random.Random(sd); g=vac(x,y,z,p); cv=q.uniform(-.8,.8); T=[(cv*(i/6)**2,0,h*i/6) for i in range(7)]; tubo(T,.10+.012*h,mat('#8a6a48',.9,bump=.9,esc=7,var=.15),g); X,Z=T[-1][0],h; m=mat(q.choice(['#3f9a3c','#4aa844','#2f8a3a']),.7,var=.15,esc=5)
    for i in range(11):
        a=i/11*6.283+q.uniform(-.2,.2); L=h*.36*q.uniform(.85,1.15); v,f=[],[]
        for k in range(9):
            u=k/8; r=L*u; zz=.32*L*math.sin(u*2.2)-.62*L*u*u; w=.16*L*math.sin(math.pi*min(1,u*.93+.07))**.7+.01
            for s in(-1,1): v.append((X+r*math.cos(a)-s*w*math.sin(a),r*math.sin(a)+s*w*math.cos(a),Z+zz-.35*w))
            v.append((X+r*math.cos(a),r*math.sin(a),Z+zz))
        for k in range(8): f+= [(3*k,3*k+2,3*k+5,3*k+3),(3*k+2,3*k+1,3*k+4,3*k+5)]
        malla(v,f,m,g,True)
    [esf(X+.16*math.cos(i*2.1),.16*math.sin(i*2.1),Z-.12,.13,mat('#6b4a2a',.7),g,n=12) for i in range(3)]; return g
def hojas(x,y,z,s,n=9,sd=1,col='#2f8a3a',p=None):
    """planta de hojas grandes"""
    q=random.Random(sd); g=vac(x,y,z,p)
    for i in range(n):
        a=i/n*6.283+q.uniform(-.3,.3); L=s*q.uniform(.75,1.2); m=mat(q.choice([col,'#3fa048','#257a3c']),.45,var=.12,esc=4,co=.3); v,f=[],[]
        for k in range(8):
            u=k/7; r=L*.75*u; zz=L*(1.15*u-.75*u*u); w=.20*L*math.sin(math.pi*(u*.92+.06))
            for t in(-1,0,1): v.append((r*math.cos(a)-t*w*math.sin(a),r*math.sin(a)+t*w*math.cos(a),zz+abs(t)*.05*L))
        for k in range(7): f+=[(3*k,3*k+1,3*k+4,3*k+3),(3*k+1,3*k+2,3*k+5,3*k+4)]
        malla(v,f,m,g,True)
    return g
def farola(x,y,h=3.4,p=None): g=vac(x,y,0,p); m=mat('#23262e',.4,me=.7); torno([(.16,0),(.14,.12),(.06,.3),(.045,h)],m,g,n=16); esf(0,0,h+.18,.2,mat('#ffe2a0',.4,em=22 if VAR=='n' else 1),g,n=16); torno([(.22,0),(.05,.16)],m,g,0,0,h+.33,n=16); (punto(x,y-.3,h+.1,160,(1,.75,.4)) if VAR=='n' else 0); return g
def losas(col,y=(-9,14),x=(-22,22),s=1.1,col2=None,sd=2,bis=.03):
    q=random.Random(sd); a=y[0]; k=0
    M=[mat(c,.7,bump=.2,esc=9,var=.12) for c in(col,col2 or col)]; ms=[([],[]),([],[])]
    while a<y[1]:
        b=x[0]+(k%2)*s*.5
        while b<x[1]:
            V,F=ms[q.random()<.4]; i=len(V); g=.03; h=.0+q.uniform(-.008,.008); V+=[(b+g,a+g,h),(b+s-g,a+g,h),(b+s-g,a+s-g,h),(b+g,a+s-g,h)]; F.append((i,i+1,i+2,i+3)); b+=s
        a+=s; k+=1
    for (V,F),m in zip(ms,M): malla(V,F,m)
    caja(0,(y[0]+y[1])/2,-.07,x[1]-x[0],y[1]-y[0],.1,mat('#4a4238',.95),None,0)
def piedra(x,y,r,col='#8d8a86',sd=1,p=None,z=0): return esf(x,y,z+r*.25,r,mat(col,.95,bump=.9,esc=3,var=.2),p,(1+.3*math.sin(sd),1,.62+.15*math.cos(sd*2)),20)
def nubes(y=60,z=16,n=7,s=3.4,sd=2): q=random.Random(sd); [nube(-42+i*84/n+q.uniform(-4,4),y+q.uniform(-6,10),z+q.uniform(-4,6),s*q.uniform(.6,1.3),None,i+sd) for i in range(n)]
def mesa(x,y,w=1.9,d=1.,h=.62,col='#8a5a34',mantel=None,p=None): g=vac(x,y,0,p); caja(0,0,h,w,d,.08,mat(col,.5,bump=.2,esc=6,var=.12),g,.03); [caja(a*(w/2-.1),b*(d/2-.1),h/2,.08,.08,h,mat(col,.6),g,.01) for a in(-1,1) for b in(-1,1)]; (caja(0,0,h+.045,w*.99,d*1.02,.02,mat(mantel,.9),g,.005) if mantel else 0); return g
def cartel3(s,x,y,z,tam,fondo='#b5322c',col='#fff2cf',an=None,p=None,lu=True): g=vac(x,y,z,p); w=an or len(s)*tam*.62+tam; caja(0,.05,0,w,.12,tam*1.55,mat(fondo,.5,co=.3),g,.05); texto3(s,0,-.03,0,tam,mat(col,.5,em=5 if VAR=='n' and lu else .1),g,.02); return g
def ola(x,y): return 0
# ---------------------------------------------------------------- sitios
