# escenarios reutilizables
from vivo import *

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
def monte(x,y,r,h,col,nieve=None,sd=0,n=70,pico=1.6,crater=0,p=None):
    """montaña con aristas"""
    v,f=[],[]
    for j in range(n):
        for i in range(n):
            u,w=-1+2*i/(n-1),-1+2*j/(n-1); d=math.hypot(u,w); a=math.atan2(w,u); z=max(0,1-d)**pico; z*=1+.35*rui(u*3,w*3,1.6,sd)+.10*math.sin(a*9+sd)*(1-z); 
            if crater and d<crater: z=min(z,(1-crater)**pico*.93-.12*(1-d/crater))
            v.append((x+u*r,y+w*r,h*z-.1))
    F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)]; o=malla(v,F,mat(col,.95,bump=.9,esc=1.4,var=.22),p,True)
    if nieve:
        o.data.materials.append(mat(nieve,.6,bump=.3,esc=2)); 
        for k,g in enumerate(o.data.polygons):
            z=sum(v[i][2] for i in F[k])/4; o.data.polygons[k].material_index=1 if z>h*(.50+.13*math.sin(k*.37)+.08*math.sin(k*1.9)) else 0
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
def studio():
    cielo('#16204e','#2c3a86',.5); caja(0,2,-.1,26,18,.2,mat('#23306e',.18,co=.6),None,.05); torno([(4.8,0),(4.75,.05),(4.6,.07)],mat('#e9ecff',.35,co=.5),None,0,.4,0,n=80); torno([(4.95,0),(4.95,.03)],mat('#ffc83a',.4,em=5),None,0,.4,0,n=80)
    # globo gigante y pantallas
    esf(0,7.6,3.4,2.6,mat('#2f7fe0',.35,co=.6),n=64); q=random.Random(5)
    for i in range(15): a,b=q.uniform(-1.4,1.4),q.uniform(-1.0,1.0); esf(2.45*math.cos(b)*math.sin(a),7.6-2.45*math.cos(b)*math.cos(a),3.4+2.45*math.sin(b),q.uniform(.35,.8),mat('#57b84e',.7,bump=.4,esc=5),None,(1,.45,1),20)
    torno([(3.1,-.03),(3.1,.03)],mat('#ffc83a',.3,me=.7),None,0,7.6,3.4,n=80).rotation_euler=(1.25,.35,0)
    for s in(-1,1):
        for j in range(2): g=vac(s*(5.6+j*3.4),6.2-j*1.1,0); g.rotation_euler=(0,0,-s*(.35+.25*j)); caja(0,0,2.9,3.1,.16,1.9,mat('#0e1230',.4),g,.08); caja(0,-.1,2.9,2.85,.04,1.65,mat(['#3fd06a','#ff7a3a','#4aa8ff','#ff5a8a'][(s+1)+j],.4,em=1.6),g,.03); caja(0,0,1.0,.14,.14,2.,mat('#0e1230',.4),g,.02); [caja(-1+.4*k,-.13,2.5+.2*q.random(),.22,.02,.35+.9*q.random(),mat('#ffffff',.4,em=1.5),g,0) for k in range(6)]
    for i in range(9): caja(-8+i*2,9.5,3.5,.16,.2,7.5,mat('#ffc83a' if i%2 else '#4aa8ff',.4,em=3.5),None,.03)
    bomb([(-9,3,6),(-3,2,6.2),(3,2,6.2),(9,3,6)],18,('#ffd98a','#ff8a6a','#8ad0ff'),.08,.6)
    area(-4,-7,7,0,0,1,620,4,(1,.88,.72)); area(5,-6,5,0,0,1,420,4,(.70,.80,1)); area(0,4,8,0,0,1,500,5,(.8,.7,1))
    for s in(-1,1): fg(caja(s*6.4,-4.6,.6,1.2,1.0,1.2,mat('#1a2356',.4,co=.4),None,.1),esf(s*6.4,-4.6,1.35,.28,mat('#ff5a5a',.4,em=4)))
def jungle():
    luz((.6,-.4),4.6,(1,.95,.78),'#7fd0b0','#e6ffd8',1.1); llano('#4b5a2a',12,2.5,bump=1.,esc=5,var=.25); q=random.Random(3)
    for i in range(46): x=q.uniform(-22,22); y=q.uniform(7,34); h=q.uniform(8,16); torno([(.42,0),(.26,h*.1),(.2,h)],mat(q.choice(['#5a4630','#6b5236','#4c3d2c']),.95,bump=.9,esc=5,var=.2),None,x,y,0,n=14); copa(x,y,h*q.uniform(.8,1),h*.26,q.choice(['#2f7a34','#3b8f3c','#256b3a']),None,i,6)
    for i in range(30): x=q.uniform(-10,10); hojas(x,q.uniform(3.6,8),0,q.uniform(1.1,2.3),9,i)
    for i in range(10): x=q.uniform(-9,9); y=q.uniform(5,10); tubo([(x,y,9),(x+.4,y-.3,6),(x-.3,y,3.6),(x+.1,y-.2,q.uniform(1.5,2.8))],.035,mat('#3f6a2c',.9))
    for i in range(9): x=q.uniform(-7,7); g=hojas(x,q.uniform(2.6,3.6),0,.55,7,60+i,'#57b84e'); esf(x,3.1,.42,.12,mat(q.choice(['#ff4f7a','#ffb52e','#ff6a2a']),.5),None,(1,1,.7),12)
    torno([(.34,0),(.30,3.2)],mat('#5f4a30',.95,bump=.9,esc=6),None,-4.6,3.4,.3,n=20).rotation_euler=(0,1.45,.2); [piedra(q.uniform(-7,7),q.uniform(1.6,3.2),q.uniform(.12,.4),'#6a7560',i) for i in range(14)]
    for s,x in((1,-6.4),(2,6.5),(3,5.2)): fg(hojas(x,-4.6,-.6,2.6,9,80+s,'#1f6a34'))
def river():
    luz((.7,-.5),4.4,(1,.93,.75),'#7fd0c0','#eaffd8',1.1); agua('#5b4a26',.0,(-9,16),.06,.25,1.1); ter(lambda x,y:-.6+1.4*ss((y-8+1.1*math.sin(x*.4))/3)+(2.5*ss((y-16)/20)),'#5a5a2c',y=(2,90),bump=1); q=random.Random(8)
    for i in range(46): x=q.uniform(-24,24); y=q.uniform(12,34); h=q.uniform(7,14); torno([(.4,0),(.2,h)],mat('#5a4630',.95,bump=.9,esc=5),None,x,y,.5,n=12); copa(x,y,h*.9,h*.3,q.choice(['#2f7a34','#3b8f3c','#256b3a','#4f9a3c']),None,i,6)
    for i in range(22): hojas(q.uniform(-11,11),q.uniform(9.6,11.5),.4,q.uniform(1.1,2.),8,i)
    caja(0,.4,-.02,9.5,3.6,.16,mat('#7a5532',.8,bump=.6,esc=5,var=.2),None,.05); [caja(-4.5+i*.62,.4,.07,.56,3.55,.05,mat('#8a6238',.85,bump=.6,esc=6,var=.2),None,.02) for i in range(16)]
    for x in(-4.6,4.6): [torno([(.13,-1),(.12,.9)],mat('#5f4228',.9,bump=.7),None,x,y,0,n=14) for y in(-1.2,2)]
    for i in range(9): x=q.uniform(-9,9); y=q.uniform(4,8); torno([(.65,0),(.68,.05),(.60,.05)],mat('#3f9a48',.5,co=.3),None,x,y,.02,n=28)
    for s,x in((1,-6.6),(2,6.6)): fg(hojas(x,-4.2,-.6,2.4,9,80+s,'#1f6a34'))
def beach():
    luz((.8,-.75),3.9,(1,.93,.78),'#2f9be8','#bfe9ff'); ter(lambda x,y:.05*rui(x,y,.9)-(.55*ss((y-6)/5)),'#f0d79c',y=(-9,22),bump=.5,esc=18,var=.08); agua('#1f9fc0',-.28,(7,140),.07,.5,.7); q=random.Random(4)
    for i in range(3): tubo([(x,8.6+i*2.2+.35*math.sin(x*.7+i),-.2) for x in range(-22,23,2)],.09,mat('#ffffff',.6,em=.3))
    monte(-14,52,11,15,'#4f7a46',sd=3,pico=.75); monte(3,60,8,9,'#5a8a4c',sd=5,pico=.9); monte(20,56,14,11,'#47704a',sd=8)
    for i,(x,y,h) in enumerate(((-7.6,4.8,5.4),(-5.6,6.2,6.2),(6.6,5,5.6),(8.4,6.4,6.6),(-9.6,7,5))): palmera(x,y,h,i+1)
    for i in range(5): x=-6.5+i*3.3+q.uniform(-.4,.4); y=4.6+q.uniform(-.4,.6); c=q.choice(['#ff4f5a','#ffc83a','#3fb8e0','#ff8a3a']); torno([(.04,0),(.04,1.9)],mat('#f4efe4',.5),None,x,y,0,n=10); torno([(1.15,1.65),(.7,1.98),(.03,2.18)],mat(c,.7),None,x,y,0,n=10,liso=False); caja(x+1.3,y-.3,.04,.7,1.7,.03,mat(q.choice(['#ff7ad0','#4aa8ff','#7ad06a']),.9),None,.02,rz=.3)
    for s in(-1,1): m=mat('#ffffff',.5); g=vac(s*8.6,2.2,0); g.rotation_euler=(0,0,-s*1.1); [caja(a,0,.75,.07,.07,1.5,m,g,.02) for a in(-1.3,1.3)]; caja(0,0,1.5,2.67,.07,.07,m,g,.02); [tubo([(-1.3+.26*i,.05,1.5),(-1.3+.26*i,.6,.05)],.008,m,g) for i in range(11)]
    if VAR=='n': bomb([(-8,3.5,4.2),(-3,3.4,4),(2.4,3.4,4),(7.4,3.5,4.2)],16,('#ff6a6a','#ffd23f','#6ad0ff','#8aff8a'),.09,.7); [punto(x,2.6,3,240,c) for x,c in((-5,(1,.4,.5)),(0,(1,.8,.3)),(5,(.4,.7,1)))]
    nubes(90,20,6,4)
    fg(palmera(-6.9,-3.6,5.2,31)); fg(hojas(6.6,-4.2,-.5,1.8,8,91,'#2f8a3a'))
def rivera(): pass
def market():
    luz((.8,-.5),3.6,arr='#3f9be8',aba='#ffe9c8'); losas('#c98f63',col2='#b97a50',s=.9); q=random.Random(6)
    for i,(x,c) in enumerate(((-10.6,'#e8a13a'),(-7,'#3f9ad0'),(-3.5,'#e0527a'),(0,'#f0c040'),(3.5,'#4fae7a'),(7,'#e06a3a'),(10.6,'#8a5ac0'))): casa(x,9.5+.3*(i%2),3.4,3,4.4+.9*(i*7%3),c,(2,2),balcon=True)
    for i,x in enumerate((-6.4,-2.2,2.2,6.4)):
        c=['#ff4f6a','#2fb0a0','#ffb52e','#7a5ae0'][i]; y=4.6; [caja(x+a,y+b,1.2,.08,.08,2.4,mat('#7a5532',.7),None,.02) for a in(-1.5,1.5) for b in(-.7,.7)]
        for k in range(10): a=x-1.65+(k+.5)*.33; malla([(a-.165,y+.9,2.75),(a+.165,y+.9,2.75),(a+.165,y-1.15,2.25),(a-.165,y-1.15,2.25)],[(0,1,2,3)],mat(c if k%2 else '#fff4e2',.8))
        caja(x,y,.45,3.0,1.2,.9,mat('#a8703f',.7,bump=.4,esc=6,var=.15),None,.03)
        for k in range(26): a=x+q.uniform(-1.35,1.35); b=y+q.uniform(-.45,.4); r=q.uniform(.10,.17); esf(a,b,.92+r*.8,r,mat(['#e03a2a','#ff9a2a','#5fae3c','#ffd23f'][(k+i)%4],.4,co=.4),None,(1,1,.9),14)
    for j in range(3):
        y=1.8+j*2.6; tubo([(-12,y,4.6),(-6,y,4.1),(0,y,4.4),(6,y,4.1),(12,y,4.6)],.015,mat('#4a3a2a',.8))
        for k in range(34): x=-11.4+k*.69; c=['#ff4f8a','#ffc83a','#3fd06a','#4aa8ff','#ff7a3a','#b56bff'][k%6]; malla([(x-.24,y,4.33),(x+.24,y,4.33),(x+.24,y+.05,3.85),(x,y+.05,3.72),(x-.24,y+.05,3.85)],[(0,1,2,3,4)],mat(c,.8,em=.15))
    for x in(-4.4,4.5): torno([(.30,0),(.42,.3),(.36,.62),(.40,.66)],mat('#c0623a',.8,bump=.2),None,x,2.7,0,n=24); [esf(x+.12*math.sin(i*2),2.7+.1*math.cos(i*2),1.1+.42*i,.26-.03*i,mat('#4a9a4c',.8,bump=.5,esc=14),None,(1,1,1.3),16) for i in range(3)]
    fg(torno([(.5,0),(.65,.4),(.55,.8),(.6,.85)],mat('#c0623a',.8,bump=.2),None,6.3,-4.3,-.4,n=24)); fg(hojas(6.3,-4.3,.4,1.3,9,7,'#3f8a4a'))
def volcano():
    luz((.95,-.9),3.2,(1,.86,.68),'#4a90d8','#ffd9b0'); llano('#8a9a4a',14,2,var=.22); monte(3.5,60,27,17,'#5a5a66','#f4f6ff',3,90,1.45,.10); monte(-26,66,18,12,'#5f6a5a',sd=6); q=random.Random(5)
    for i in range(5): esf(3.5+i*1.3,60,16.4+i*1.1,1.2+i*.5,mat('#d8d4d6',1,em=.10),None,(1.2,1,.85),24)
    for i in range(34): x=q.uniform(-22,22); y=q.uniform(12,30); casa(x,y,q.uniform(1.4,2.4),1.6,q.uniform(1.3,2.6),q.choice(['#e8a13a','#e0527a','#f4efe4','#4fae7a','#e06a3a','#5aa0d8']),(2,1),puerta=False)
    for i in range(18): g=vac(q.uniform(-9,9),q.uniform(4,9),0); s=q.uniform(.5,1.); [caja(.02,0,.5*s,.10*s,.4*s,1.*s,mat('#4a8a5a',.7,var=.1),g,.05,rz=k*.7,ry=.6) for k in range(9)]
    for x in(-6.6,7.2): torno([(.26,0),(.26,2.8)],mat('#3f8a4a',.8,bump=.6,esc=14),None,x,4.4,0,n=14); esf(x,4.4,2.8,.26,mat('#3f8a4a',.8,bump=.6,esc=14)); tubo([(x,4.4,1.3),(x+.8,4.4,1.35),(x+.85,4.4,2.2)],.17,mat('#3f8a4a',.8,bump=.6,esc=14))
    bomb([(-7,2.6,4),(-2.3,2.6,3.8),(2.3,2.6,3.8),(7,2.6,4)],16,('#ffd98a','#ff8a5a'),.08,.7); [caja(x,2.6,2,.12,.12,4,mat('#6b4526',.8),None,.02) for x in(-7,7)]; losas('#b98a62',(-9,3.4),s=.8,col2='#a87a52')
    fg(torno([(.4,0),(.55,.35),(.45,.7)],mat('#b0483a',.8),None,-6.2,-4.2,-.3,n=24)); fg(hojas(-6.2,-4.2,.4,1.2,8,5,'#4a8a5a'))
def pampa():
    luz((.8,-.7),3.7,arr='#4aa0ea',aba='#fff0cf'); llano('#b9a94c',22,1.5,bump=1,esc=9,var=.22); q=random.Random(9)
    vv,ff=[],[]
    for _ in range(9000): x,y=q.uniform(-20,20),q.uniform(2.6,24); h=q.uniform(.12,.4); k=len(vv); vv+=[(x-.02,y,0),(x+.02,y,0),(x+q.uniform(-.1,.1),y,h)]; ff.append((k,k+1,k+2))
    malla(vv,ff,mat('#d8c25a',.9,var=.2,esc=3)); casa(-7.4,8,5,3,2.6,'#f2e6d0',(3,1),'#b0503a'); torno([(.05,0),(.05,5)],mat('#8a8f98',.5,me=.6),None,7.4,11,0,n=8); [caja(7.4+.5*math.cos(i*.785),10.9,5+.5*math.sin(i*.785),1.,.03,.24,mat('#c9d0da',.4,me=.7),None,0,ry=-i*.785) for i in range(8)]
    for i in range(30): x=-14+i; caja(x,5.6,.5,.11,.11,1.,mat('#8a6238',.9,bump=.6),None,.02)
    for z in(.35,.62,.88): caja(.5,5.6,z,30,.03,.03,mat('#c9d0da',.4,me=.8),None,0)
    for i,(x,y) in enumerate(((-1.8,14),(3.4,17),(1.2,21),(-5,24),(9,19))): g=vac(x,y,0); m=mat('#6b3a22' if i%2 else '#f4efe4',.8); esf(0,0,.95,.62,m,g,(1.45,.75,.8),20); esf(.95,-.1,1.25,.3,m,g,(1.1,.8,.9),16); [caja(a,b,.32,.13,.13,.7,m,g,.03) for a in(-.55,.55) for b in(-.22,.22)]
    arbol(5.6,8.4,5.4,'#5f8a3a',None,3); arbol(-12,16,6,'#6a963c',None,5); nubes(80,17,7,4.2); torno([(.9,0),(.9,.9)],mat('#e3c25a',.95,bump=1,esc=9),None,3.2,4.4,.9,n=30).rotation_euler=(1.57,0,.3)
    fg(*[caja(-6.6+i*.0,-4.4,.2,.3,.3,1.6,mat('#7a5532',.9,bump=.6),None,.04) for i in range(1)]); fg(hojas(6.6,-4.4,-.4,1.1,14,3,'#c2ae4a'))
def glacier():
    luz((.7,-.9),2.8,(1,.96,.92),'#5a96d0','#dceeff',1.); agua('#5fa8b8',-.12,(3.4,60),.06,.4,1.2); ter(lambda x,y:.12*rui(x,y,1.1)-.7*ss((y-2.4)/1.4),'#6f6a66',y=(-9,6),bump=1,esc=4,var=.2); q=random.Random(12); M=[mat(c,.22,bump=.35,esc=2,co=.5,var=.06) for c in('#d9f2ff','#a9dcf6','#86c6ec','#f4fbff')]
    for i in range(230):
        x=q.uniform(-34,34); y=24+q.uniform(0,16)+2*math.sin(x*.3); h=(5.2+2.2*rui(x,y,.25)+.18*(y-24))*q.uniform(.75,1.15); w=q.uniform(1.2,2.6); caja(x,y,h/2-.3,w,w*1.1,h,M[q.randrange(4)],None,.16,rz=q.uniform(-.5,.5),rx=q.uniform(-.08,.08),ry=q.uniform(-.1,.1))
    for i in range(22): x=q.uniform(-16,16); y=q.uniform(7,20); esf(x,y,-.05,q.uniform(.3,1.1),M[q.randrange(4)],None,(1.4,1,.5),9)
    for x,r,h,s in((-26,20,20,1),(6,26,24,4),(32,20,17,7)): monte(x,86,r,h,'#5b6478','#ffffff',s)
    [piedra(q.uniform(-9,9),q.uniform(1.4,2.7),q.uniform(.12,.5),'#7d7a7a',i) for i in range(22)]; caja(0,2.35,.9,14,.05,.05,mat('#8a6238',.8),None,0); [caja(-7+i*2,2.35,.45,.1,.1,1.,mat('#8a6238',.8),None,.02) for i in range(8)]
    fg(piedra(-6.4,-4.4,1.1,'#66686e',3,None,-.6)); fg(piedra(6.6,-4.6,1.,'#66686e',5,None,-.6))
def _calle(mj=False):
    q=random.Random(21); caja(0,4.6,-.06,60,6.5,.1,mat('#45434a' if not mj else '#3a3c46',.9 if not mj else .12,bump=.3,esc=12,var=.12),None,0); caja(0,-3.8,-.02,60,10.4,.12,mat('#b7a58c',.85,bump=.3,esc=7,var=.1),None,.02); caja(0,9.2,.02,60,2.6,.2,mat('#b7a58c',.85,bump=.3,esc=7,var=.1),None,.02)
    for i in range(22): caja(-22+i*2.1,4.4,.0,1.1,.14,.012,mat('#f4efe4',.8),None,0)
    for i,(x,w,h,c) in enumerate(((-15.5,5,8,'#f0b45a'),(-10.4,5,6.6,'#5ab0b8'),(-5.4,4.8,8.6,'#e87a5a'),(-.6,4.6,7.2,'#f2dc9a'),(4.2,4.8,9,'#b87ac0'),(9.2,5,6.9,'#7ab86a'),(14.4,5,8.2,'#e8a0a0'))): casa(x,12.4,w,4,h,c,(3,3),balcon=True,toldo=['#c0392b','#2f7fe0','#2fa05a'][i%3])
    for i,(x,s,f) in enumerate(((-10.4,'CHAI','#c0392b'),(-5.4,'HOTEL','#2f5fc0'),(-.6,'SAREES','#c03a8a'),(4.2,'SPICES','#d0802a'),(9.2,'SWEETS','#2fa05a'))): cartel3(s,x,10.1,2.55,.62,f)
    for k in range(6): y=11; tubo([(-20,y,6.4+k*.16),(-7,y-.3,5.9+k*.13),(7,y-.2,6.1+k*.12),(20,y,6.5+k*.1)],.018,mat('#1c1c22',.8))
    for x in(-7.9,6.7): caja(x,10.4,3.4,.16,.16,6.8,mat('#6a5a48',.9),None,.02)
    return q
def street():
    luz((.8,-.55),3.5,(1,.9,.72),'#6ab0e0','#ffe2b0'); _calle(); fg(hojas(6.7,-4.6,-.5,1.7,9,4,'#3f9a48'))
def monsoon():
    cielo('#5a6a80','#9fb0c0',.75); sol(.6,-.4,.9,(.8,.88,1),.5); area(3,-12,5,0,0,1.5,420,6,(.75,.86,1)); _calle(True); caja(0,4.6,.0,60,6.4,.05,mat('#6f7a80',.04,bump=.4,esc=2.4,co=.6),None,0); fg(hojas(6.7,-4.6,-.5,1.7,9,4,'#3f9a48'))
def wedding():
    global VAR; v=VAR; VAR='n'; cielo('#1a1240','#4a2a6e',.6); losas('#a83a4a',col2='#8a2a3c',s=1.,sd=5); area(-4,-9,6,0,0,1,560,5,(1,.80,.55)); area(5,-8,5,0,0,1,300,5,(1,.6,.7)); O=mat('#e0b050',.25,me=1); q=random.Random(3)
    for s in(-1,1):
        for x in(2.2,4.4,6.6): torno([(.32,0),(.34,.15),(.18,.3),(.16,4.2),(.3,4.45),(.34,4.6)],O,None,s*x,6.2,0,n=20); [esf(s*x+.2*math.cos(i),6.2+.2*math.sin(i)-.02,.5+i*.17,.10,mat(['#ff8a1e','#ffc21e'][i%2],.8,bump=.6,esc=30),None,n=10) for i in range(22)]
    for a in range(-3,3): X0=a*2.2+(0 if a>=0 else 0); 
    for k,c in((0,'#ff5a8a'),(1,'#ffb52e'),(2,'#ff5a8a')):
        for i in range(12): x0=-6.6+i*1.1; malla([(x0+.1*j,6.0+.04*k,4.6-.35*k-(.5*math.sin(math.pi*j/11))) for j in range(12)]+[(x0+.1*j,6.0+.04*k,4.25-.35*k-(.5*math.sin(math.pi*j/11))) for j in range(12)],[(j,j+1,j+13,j+12) for j in range(11)],mat(c,.6),None,True)
    for i in range(60): x=q.uniform(-8,8); z=4.6-q.uniform(.6,2.2); 
    for i in range(26): x=-7.5+i*.6; [esf(x,6.6,4.4-j*.2,.09,mat(['#ff8a1e','#ffc21e','#ffffff'][(i+j)%3],.8),None,n=8) for j in range(3+(i*5)%7)]
    caja(0,8.2,1.9,15,.2,4.6,mat('#7a1f4a',.7),None,0); caja(0,6.4,.2,6,2.6,.4,mat('#c0392b',.7),None,.05); caja(0,7.2,1.1,3.2,.5,1.5,O,None,.2); caja(0,6.9,.75,3.,.9,.5,mat('#c02a4a',.6),None,.15)
    for j in range(3): bomb([(-10,1.5+j*2.4,6),(-3.4,1.5+j*2.4,5.6),(3.4,1.5+j*2.4,5.6),(10,1.5+j*2.4,6)],22,('#ffd98a','#ffb05a','#ff8aa0'),.07,.8)
    for x in(-6.9,6.9): mesa(x,2.6,2.4,1.1,.8,mantel='#ffd98a'); [torno([(.12,0),(.24,.1),(.22,.16)],O,None,x-.8+i*.4,2.6+.2*(i%2),.86,n=16) for i in range(5)]
    fg(torno([(.3,0),(.5,.4),(.3,.9),(.35,1.)],O,None,-6.3,-4.3,-.3,n=24)); [fg(esf(-6.3+.3*math.cos(i),-4.3+.3*math.sin(i),.85,.2,mat(['#ff8a1e','#ffc21e'][i%2],.8,bump=.6,esc=30),n=12)) for i in range(7)]; VAR=v
def train():
    # interior del vagón con ventanas y puerta abierta al paisaje
    if VAR=='s': cielo('#7a7fd0','#ffb070',1.2); sol(1.38,-2.75,4.6,(1,.66,.36),.05)
    else: cielo('#0e1648','#27306e',.7); sol(.7,.7,.4,(.55,.68,1),.1)
    ter(lambda x,y:-1.4+.05*rui(x,y,.6)+(2.*ss((y-50)/40)*(1+.6*rui(x,y,.06))),'#6f8a3a',y=(4,120),bump=1,var=.25); q=random.Random(2); [arbol(q.uniform(-40,40),q.uniform(22,60),q.uniform(3,6),'#4f7a34',None,i,-1.4) for i in range(26)]; [palmera(q.uniform(-22,22),q.uniform(14,30),q.uniform(5,7),i,None,-1.4) for i in range(9)]
    A=mat('#3f7ab8',.45,co=.4); B=mat('#dfe6ea',.5,co=.3); W=3.4
    caja(0,-3,-.05,26,14,.1,mat('#7a6250',.6,bump=.2,esc=10),None,0); caja(0,1,4.1,26,6,.2,B,None,0); caja(0,3.6,.65,26,.25,1.3,A,None,.02); caja(0,3.6,3.55,26,.25,.95,B,None,.02)
    for i in range(8): caja(-10.5+i*3,3.6,2.2,.5,.25,2.0,B,None,.04)
    for i in range(7): [caja(-9+i*3,3.62,1.55+k*.4,2.5,.04,.04,mat('#8a9098',.4,me=.8),None,0) for k in range(2)]
    for x in(-7,-3.6,3.6,7): caja(x,2.7,.5,2.2,.9,.2,mat('#2f5fa0',.6),None,.08); caja(x,3.2,1.15,2.2,.18,1.2,mat('#2f5fa0',.6),None,.08)
    caja(0,2.6,3.2,24,.9,.06,mat('#8a9098',.4,me=.8),None,0); [caja(-9+i*1.5+q.uniform(-.3,.3),2.6,3.45,q.uniform(.7,1.1),.6,.45,mat(q.choice(['#c0392b','#d08a3a','#4a7a4a','#7a5ac0','#3f7ab8']),.8),None,.1) for i in range(13)]
    for i in range(9): caja(-8+i*2,.6,3.86,.9,.2,.05,mat('#fff2d0',.4,em=5 if VAR!='s' else 1.5)); tubo([(-8+i*2,.2,4),(-8+i*2,.2,3.5)],.02,mat('#c9d0da',.4)); torno([(.16,-.02),(.16,.02)],mat('#c9d0da',.4,me=.5),None,-8+i*2,.2,3.36,n=20).rotation_euler=(1.57,0,0)
    area(0,-6,3.6,0,0,1,300 if VAR=='s' else 260,6,(1,.85,.68)); area(-6,-3,3.6,0,1,1,90,3,(1,.9,.7))
    fg(caja(-6.3,-4.,1.1,1.4,.9,2.4,mat('#2f5fa0',.6),None,.12)); fg(caja(6.5,-4.,1.1,1.4,.9,2.4,mat('#2f5fa0',.6),None,.12))
def boat():
    luz((.8,-.7),3.6,arr='#2f9be8',aba='#c8f0ff'); agua('#17a0b0',-.35,(-9,150),.05,.5,.8); q=random.Random(7)
    for i in range(12): x=q.uniform(-44,44); y=q.uniform(24,90); r=q.uniform(3,8); monte(x,y,r,r*q.uniform(.45,1.),q.choice(['#3f8a46','#4f9a4a','#357a44']),sd=i,n=36,pico=.8); [palmera(x+q.uniform(-.7,.7)*r,y-r*.72,q.uniform(2.4,3.6),i*5+k,None,-.2) for k in range(4)]; torno([(r*1.03,-.38),(r*.9,.02)],mat('#f3deaa',.9),None,x,y,0,n=30)
    m=mat('#a8703f',.6,bump=.4,esc=6,var=.15); N=26
    v=[]; f=[]
    for i in range(N):
        u=-1+2*i/(N-1); w=1.75*(1-abs(u)**3.2)+.05; X=u*6.4; lift=.9*abs(u)**4
        for a,z in((-w,.42+lift),(-w*.8,-.55+lift*.6),(0,-.8+lift*.5),(w*.8,-.55+lift*.6),(w,.42+lift)): v.append((X,.6+a,z))
    for i in range(N-1): f+=[(5*i+k,5*i+k+1,5*i+k+6,5*i+k+5) for k in range(4)]
    malla(v,f,mat('#e0483a',.5,co=.4),None,True); caja(0,.6,-.05,11.4,3.0,.1,m,None,0); [caja(-5.4+i*.6,.6,.01,.55,2.9,.05,m,None,.01) for i in range(19)]
    for y in(-1.25,2.45): tubo([(-6.2,y*.5+.3,1.2),(-4,y,.5),(0,y+.05*(1 if y>0 else -1),.42),(4,y,.5),(6.2,y*.5+.3,1.2)],.07,mat('#ffd23f',.5))
    for x in(-4,4): [caja(x,y,1.6,.08,.08,3.1,m,None,.02) for y in(-.0,2.2)]
    malla([(-4.6,2.7,3.0),(4.6,2.7,3.0),(4.6,-.4,3.3),(-4.6,-.4,3.3)],[(0,1,2,3)],mat('#fff4e2',.9)); [malla([(-4.6+i*1.02,2.7,3.01),(-4.1+i*1.02,2.7,3.01),(-4.1+i*1.02,-.4,3.31),(-4.6+i*1.02,-.4,3.31)],[(0,1,2,3)],mat('#ff6a4a',.9)) for i in range(9)]
    for y in(4.6,): tubo([(-5.5,y,-.15),(0,y,-.25),(5.5,y,-.15)],.13,mat('#f4efe4',.5)); [tubo([(x,2.4,.6),(x,3.6,.7),(x,4.6,-.1)],.05,m) for x in(-3,3)]
    nubes(110,22,6,5)
def monkey():
    luz((.6,-.4),3.2,(1,.93,.72),'#8ad8b0','#f0ffd8',.85); losas('#8d8f86',col2='#7c8074',s=1.2); q=random.Random(5); P=mat('#8a8c80',.95,bump=.9,esc=5,var=.22); V=mat('#5a7a4a',.95,bump=.8,esc=6)
    for i in range(28): x=q.uniform(-22,22); y=q.uniform(12,30); h=q.uniform(8,14); torno([(.6,0),(.3,h*.2),(.24,h)],mat('#5a4630',.95,bump=.9,esc=5),None,x,y,0,n=12); copa(x,y,h*.9,h*.32,q.choice(['#2f7a34','#3b8f3c','#4f9a3c']),None,i,6)
    # templo partido: puerta doble escalonada
    for s in(-1,1):
        for k in range(8): w=2.4-.24*k; caja(s*(1.25+w/2),8.4,.45+k*.8,w,1.8-.12*k,.8,P if k%3 else V,None,.06); caja(s*(1.25+w/2+.06),8.4,.85+k*.8,w+.16,2-.12*k,.12,P,None,.03)
    for i in range(5): caja(0,7-.38*i,.55-.11*i,2.6+.3*i,.4,.22,P,None,.03)
    for s in(-1,1): g=vac(s*4.6,4.8,0); caja(0,0,.4,1.3,1.3,.8,P,g,.08); esf(0,0,1.35,.6,P,g,(1,.9,1)); esf(0,-.1,2.1,.42,P,g); [esf(a*.17,-.47,2.2,.1,mat('#e8e4d0',.8),g,n=10) for a in(-1,1)]; caja(0,.0,2.5,.7,.6,.2,P,g,.08); malla([(-.62,-.62,.5),(.62,-.62,.5),(.62,-.62,1.2),(-.62,-.62,1.2)],[(0,1,2,3)],mat('#d8d8d0',.9),g); [caja(-.5+.2*i,-.63,.5+.2*j,.1,.01,.1,mat('#20222a',.9),g,0) for i in range(6) for j in range(4) if (i+j)%2]
    [hojas(q.uniform(-10,10),q.uniform(5.5,7.5),0,q.uniform(.7,1.4),9,i) for i in range(14)]; fg(hojas(-6.4,-4.4,-.5,2.2,9,5,'#1f6a34')); fg(hojas(6.6,-4.4,-.5,1.9,9,8,'#2f7a34'))
def komodo():
    luz((.8,-.6),3.8,(1,.9,.7),'#5ab0e8','#ffeec8'); llano('#b89a5a',9,4,2,bump=1,esc=6,var=.2); agua('#2f9fc0',-.02,(60,150)); q=random.Random(15)
    for x,y,r,h,s in((-16,40,14,10,2),(12,46,18,13,5),(34,52,16,9,8)): monte(x,y,r,h,'#a8924e',sd=s)
    for i in range(16): palmera(q.uniform(-20,20),q.uniform(8,22),q.uniform(4.5,8),i)
    [piedra(q.uniform(-10,10),q.uniform(2.4,7),q.uniform(.2,1.),'#a08a70',i) for i in range(20)]; vv,ff=[],[]
    for _ in range(4200): x,y=q.uniform(-14,14),q.uniform(2.2,13); h=q.uniform(.15,.5); k=len(vv); vv+=[(x-.02,y,0),(x+.02,y,0),(x+q.uniform(-.15,.15),y,h)]; ff.append((k,k+1,k+2))
    malla(vv,ff,mat('#d8b85a',.9,var=.2,esc=3)); [esf(-4.8+.3*math.sin(i*2),3.2+.2*math.cos(i),.08+.04*i,.12,mat('#efe6d0',.8),None,(2.6,.6,.6),10) for i in range(4)]; fg(hojas(-6.5,-4.4,-.4,1.4,14,3,'#c2a24a')); fg(piedra(6.6,-4.4,.9,'#8f7a62',4,None,-.4))
def crater():
    luz((.9,-.8),3.,arr='#2a3a80',aba='#c08a9a'); 
    if VAR=='d': cielo('#0a1238','#2c2f66',.55); sol(.7,.7,.5,(.55,.68,1),.1); area(-4,-11,5,0,0,1,240,6,(1,.75,.5))
    ter(lambda x,y:.10*rui(x,y,1.2)-(9*ss((y-3.2)/6)),'#4a4048',y=(-9,14),bump=1,esc=4,var=.25); q=random.Random(6)
    for i in range(150): x=q.uniform(-70,70); y=q.uniform(16,110); r=q.uniform(2.4,6); esf(x,y,-6.5+q.uniform(-.8,.6)-.0*y,r,mat('#ffffff' if VAR=='s' else '#8a90c0',1,em=.12),None,(1.5,1.1,.42),16)
    for x,y,r,h,s,c in((-15,44,16,15,3,.16),(8,64,22,21,6,.12),(34,58,17,12,9,.2)): monte(x,y,r,h,'#4a4658',sd=s,crater=c).location=(0,0,-6)
    for i in range(4): esf(8+i*1.6,64,14.5+i*1.9,1.3+i*.7,mat('#e8c8c0',1,em=.12),None,(1.2,1,.85),20)
    if VAR=='s': esf(-3,150,9,7,mat('#fff0b0',.5,em=26),n=40)
    [piedra(q.uniform(-10,10),q.uniform(1.6,3),q.uniform(.15,.6),'#5a4e56',i) for i in range(26)]; fg(piedra(-6.5,-4.4,1.1,'#3e363e',3,None,-.5)); fg(piedra(6.7,-4.5,.9,'#3e363e',5,None,-.5))
def plaza():
    luz((.55,-.35),4.4,(1,.92,.72),'#2f90e8','#fff0c8',1.05); losas('#e2c08a',col2='#d0a870',s=1.1); q=random.Random(3)
    for i,(x,w,h,c) in enumerate(((-13,4.4,5.6,'#fff6e4'),(-8.7,4.2,6.6,'#ffe2a8'),(-4.4,4.4,5.8,'#fff6e4'),(4.6,4.4,6.2,'#fff6e4'),(9,4.4,5.5,'#ffd9a0'),(13.3,4.2,6.4,'#fff6e4'))): casa(x,10,w,3.4,h,c,(3,2),'#c0603a',balcon=True,marco='#d08a3a'); [esf(x-w/2+.3+k*.35,8.05,2.9+.05*math.sin(k),.09,mat(q.choice(['#ff3b5a','#ff7ad0','#ffffff']),.7),None,n=8) for k in range(int(w/.35)-1)]
    casa(0,15,4.6,4,9,'#f0d8a8',(1,1),marco='#c08a4a'); caja(0,15,10.4,3,3,3.,mat('#f0d8a8',.85),None,.05); torno([(1.9,0),(.06,2.2)],mat('#c0603a',.8),None,0,15,11.9,n=4,liso=False).rotation_euler=(0,0,.785); caja(0,13.45,10.3,1.1,.1,1.7,mat('#2a2630',.8),None,.1); esf(0,13.3,10.2,.42,mat('#c08a3a',.3,me=1),None,(1,1,1.1),16); torno([(1.2,-.03),(1.2,.03)],mat('#fff6e4',.6),None,0,12.9,7,n=40).rotation_euler=(1.57,0,0); caja(0,12.85,7.3,.08,.04,.8,mat('#2a2630',.6)); caja(.3,12.84,7,.65,.04,.08,mat('#2a2630',.6))
    torno([(2.0,0),(2.05,.5),(1.85,.5),(1.8,.36)],mat('#e8dcc0',.7,bump=.2),None,0,5.6,0,n=48); torno([(1.8,.38),(.01,.38)],mat('#5fc0d8',.05,bump=.4,esc=4),None,0,5.6,0,n=48); torno([(.25,.3),(.2,1.3),(.9,1.5),(.95,1.6),(.1,1.55),(.12,2.2)],mat('#e8dcc0',.7),None,0,5.6,0,n=30)
    for x in(-6.8,-4.5,4.6,6.9): torno([(.32,0),(.4,.5),(.36,.52)],mat('#c0603a',.8),None,x,6.8,0,n=20); arbol(x,6.8,3.2,'#4f8a3a',None,int(x*3)+40); [esf(x+.8*math.cos(k*2.1),6.6+.5*math.sin(k*2.1),2.2+.35*math.sin(k*3),.12,mat('#ff9a1e',.5),None,n=10) for k in range(8)]
    for x in(-8.6,8.6): farola(x,5.2)
    if VAR=='n': bomb([(-9,3.6,4.6),(-3,3.6,4.2),(3,3.6,4.2),(9,3.6,4.6)],20,('#ffd98a',),.08,.7)
    fg(torno([(.42,0),(.55,.5),(.5,.55)],mat('#c0603a',.8),None,6.4,-4.4,-.5,n=20)); fg(copa(6.4,-4.4,.8,.8,'#3f8a3a',None,4) or vac())
def tomato():
    luz((.7,-.6),3.6,arr='#3f9be8',aba='#ffe9c8'); q=random.Random(9); caja(0,2,-.06,40,24,.1,mat('#c0392b',.25,bump=.7,esc=3,co=.6,var=.25),None,0)
    for s in(-1,1):
        for i,c in enumerate(('#fff2dc','#ffd9a0','#f6e2c2','#ffe9c8','#f2cfa0')): g=casa(s*8.2,3+i*5.4,5,3.4,7.4+(i*3%2),c,(3,2),'#c0603a',balcon=True,marco='#8a6238'); g.rotation_euler=(0,0,-s*1.45)
    casa(0,34,9,4,10,'#ffe2b0',(3,3),'#c0603a'); 
    for i in range(420): x=q.uniform(-7,7); y=q.uniform(2.2,24); r=q.uniform(.10,.2); esf(x,y,r*.6,r,mat(['#e0301e','#ff4a2a','#c8281a'][i%3],.25,co=.6),None,(1,1,.8),10)
    for i in range(60): torno([(q.uniform(.2,.5),0),(.05,.03)],mat('#e0301e',.2,co=.6),None,q.choice([-1,1])*q.uniform(5.2,5.9),q.uniform(3,24),q.uniform(.4,3),n=12)
    for j in range(4): y=5+j*5; tubo([(-6,y,5.6),(0,y,5),(6,y,5.6)],.015,mat('#4a3a2a',.8)); [malla([(-5.6+k*.8-.25,y,5.35),(-5.6+k*.8+.25,y,5.35),(-5.6+k*.8,y,4.75)],[(0,1,2)],mat(['#e0301e','#ffc83a'][k%2],.8)) for k in range(15)]
    [fg(esf(x,-4.4,r-.7,r,mat('#e0301e',.25,co=.6),n=24)) for x,r in((-6.6,.8),(-5.5,.5),(6.4,.7),(7.1,.9))]
def cafe():
    luz((.8,-.7),3.0,(1,.92,.80),'#7ab0e0','#fff0e0'); losas('#b8b4ac',col2='#a8a49c',s=.75); q=random.Random(2)
    for i in range(7): x=-15+i*5; g=casa(x,10.5,4.95,3.4,7.4,'#efe4cc',(3,3),balcon=True,marco='#fffaf0'); caja(x,10.6,8.1,4.95,3.2,1.5,mat('#5a6a80',.6,bump=.3,esc=10),None,.3); [caja(x-1.3+1.3*k,8.95,8.1,.6,.2,.9,mat('#fffaf0',.6),None,.03) for k in range(3)]
    g=vac(0,8.7,0); caja(0,.05,1.4,9,.3,2.8,mat('#1f5a44',.45,co=.4),g,.04); [caja(-3.6+1.8*i,-.12,1.5,1.4,.06,2,mat('#ffd9a0',.15,em=1.2,co=1),g,.03) for i in range(5)]; texto3('BOULANGERIE',0,-.16,2.95,.62,mat('#ffd98a',.3,me=.8,em=.3),g,.03)
    for i in range(12): k=-4.6+(i+.5)*.77; malla([(k-.385,8.6,3.5),(k+.385,8.6,3.5),(k+.385,7.0,2.9),(k-.385,7.0,2.9)],[(0,1,2,3)],mat('#1f7a54' if i%2 else '#fffaf0',.8))
    for x,y in((-6.2,5.2),(-3.6,6.0),(3.8,5.8),(6.4,5)): torno([(.5,.72),(.5,.76)],mat('#efe9dc',.4),None,x,y,0,n=30); torno([(.24,0),(.04,.05),(.04,.72)],mat('#23262e',.4,me=.7),None,x,y,0,n=16); [torno([(.24,.42),(.24,.47)],mat('#c0392b',.6),None,x+a,y,0,n=20) for a in(-.8,.8)]; [caja(x+a,y+.2,.7,.44,.04,.5,mat('#c0392b',.6),None,.02) for a in(-.8,.8)]; [caja(x+a,y,.2,.04,.04,.42,mat('#23262e',.4),None,0) for a in(-.8,.8)]
    farola(-8.4,4.2); farola(8.4,4.2); T_eiffel(-15,70,26)
    fg(copa(-6.5,-4.4,.1,.9,'#3f7a3a',None,3) or vac())
def T_eiffel(x,y,h,p=None,luces=False):
    m=mat('#8a6a4a' if not luces else '#e8a84a',.5,me=.4,em=1.6 if luces else 0); g=vac(x,y,0,p); s=h/10; w=lambda z:1.75*math.exp(-z*.34)+.10
    for a,b in((-1,-1),(1,-1),(1,1),(-1,1)):
        P=[(a*w(z)*s,b*w(z)*s,z*s) for z in(0,1,2,3,4,5,6,7.5,9)]; tubo(P,.07*s,m,g); Q=[(a*(w(z)-.42*max(0,1-z/3))*s,b*w(z)*s,z*s) for z in(0,1,2,3)]; tubo(Q,.05*s,m,g)
    for i in range(26): z=.3+i*.33; d=.33; W=w(z)*s; V=w(z+d)*s; [tubo([(-W,k*W,z*s),(V,k*V,(z+d)*s)],.022*s,m,g) or tubo([(W,k*W,z*s),(-V,k*V,(z+d)*s)],.022*s,m,g) for k in(-1,1)] if z>2 else None
    for z,t in((2.05,.22),(3.9,.16),(8.3,.12)): caja(0,0,z*s,2*w(z)*s*1.15,2*w(z)*s*1.15,t*s,m,g,.02*s)
    tubo([(w(0)*.62*s*math.cos(a),-w(1)*s,(.25+1.55*math.sin(a))*s) for a in [math.pi*i/10 for i in range(11)]],.05*s,m,g); torno([(.10*s,9*s),(.02*s,10*s)],m,g,n=8)
    if luces:
        q=random.Random(4); [esf(q.choice([-1,1])*w(z)*s*q.uniform(.2,1),-w(z)*s*1.02,z*s,.045*s,mat('#fff6d8',.4,em=40),g,n=6) for z in [q.uniform(.3,9) for _ in range(120)]]
    return g
def arc():
    luz((.8,-.6),3.4,arr='#5aa0e0',aba='#fff0d8'); caja(0,8,-.06,80,60,.1,mat('#7d7b80',.9,bump=.3,esc=10,var=.1),None,0); m=mat('#e6d8bc',.85,bump=.3,esc=7,var=.08); q=random.Random(4)
    g=vac(0,20,0); [caja(s*4.1,0,4,3.4,4.6,8,m,g,.06) for s in(-1,1)]; caja(0,0,9.6,11.6,4.8,3.4,m,g,.08); caja(0,0,11.6,12.2,5.2,.5,m,g,.05); caja(0,0,8.1,12,5,.35,m,g,.05); tubo([(2.4*math.cos(a),-2.38,5.6+2.4*math.sin(a)) for a in [math.pi*i/14 for i in range(15)]],.16,m,g); [caja(s*4.1,-2.4,3.4,2,.3,3,mat('#d8c8a8',.85,bump=.8,esc=4),g,.1) for s in(-1,1)]; caja(0,2.2,6.6,5,.3,2.6,mat('#cdbd9c',.9),g,0)
    for s in(-1,1):
        for i in range(6): g=casa(s*(11+i*3.4),26-i*2.6,4.6,3.6,8,'#efe4cc',(3,3),balcon=True,marco='#fffaf0'); g.rotation_euler=(0,0,-s*(.5+.1*i)); arbol(s*(8.5+i*2.4),22-i*2.4,3.6,'#5f9a44',None,i)
    for i in range(18): a=q.uniform(0,math.pi); r=q.uniform(9,13); x,y=r*math.cos(a)*1.1,20-r*math.sin(a)*.75+2; 
    for i,(x,y,c) in enumerate(((-6,9,'#c0392b'),(-1.6,10.5,'#f4efe4'),(3.2,9.6,'#2f5fc0'),(7.4,10.8,'#ffc83a'),(-9.6,11.4,'#3a3c46'),(.4,13,'#4a9a6a'))): coche(x,y,c,.35*math.sin(i*2))
    losas('#b8b4ac',(-9,-1.6),col2='#a8a49c',s=.75); fg(farola(-6.2,-4.2,3.6))
def coche(x,y,col,rz=0,p=None,s=1.):
    g=vac(x,y,0,p); g.rotation_euler=(0,0,rz); g.scale=(s,)*3; m=mat(col,.25,co=.9); caja(0,0,.62,3.2,1.4,.62,m,g,.18); caja(-.1,0,1.12,1.8,1.24,.62,mat('#1f2a38',.1,co=1),g,.2); caja(-.1,0,1.42,1.5,1.2,.1,m,g,.04)
    for a in(-1,1):
        for b in(-1,1): w=torno([(.30,-.1),(.34,-.08),(.34,.08),(.30,.1)],mat('#1c1c22',.8),g,a*1.02,b*.66,.34,n=20); w.rotation_euler=(1.57,0,0); w=torno([(.18,-.115),(.18,.115)],mat('#c9d0da',.3,me=.8),g,a*1.02,b*.66,.34,n=14); w.rotation_euler=(1.57,0,0)
    for b in(-1,1): esf(1.6,b*.45,.7,.13,mat('#fff6d8',.3,em=1.5),g,(.5,1,1),12); esf(-1.6,b*.45,.7,.11,mat('#ff3b3b',.3,em=1),g,(.5,1,1),12)
    return g
def tower():
    luz((1.0,-.9),2.8,(1,.84,.66),'#5a80c8','#ffc8a0'); 
    if VAR=='d': pass
    ter(lambda x,y:.0,'#5f9a44',bump=.8,esc=10); losas('#cfc4ae',(-9,3.2),col2='#c0b49c',s=.9); caja(0,18,.02,6,40,.04,mat('#d8cdb6',.9),None,0); T_eiffel(1.2,30,13,None,VAR=='n'); q=random.Random(3)
    for s in(-1,1):
        for i in range(7): arbol(s*(5.6+.7*i),5+i*4.4,4.2,'#4f8a3c',None,i+s*10+20)
        for i in range(5): casa(s*(24+i*2),30+i*9,8,4,9,'#efe4cc',(4,3),balcon=False,marco='#fffaf0')
        farola(s*4.4,4.4); caja(s*7,3.6,.55,2.2,.5,.1,mat('#2f6a4a',.6),None,.03); caja(s*7,3.85,.95,2.2,.08,.6,mat('#2f6a4a',.6),None,.03)
    fg(farola(-6.3,-4.,3.6))
def trattoria():
    luz((.8,-.6),3.4,(1,.9,.72),'#5aa8e8','#ffeccf'); losas('#b98a68',col2='#a87858',s=.7); q=random.Random(8)
    for i,(x,w,h,c) in enumerate(((-12,5,7,'#e8a05a'),(-6.6,5.6,8,'#f0c078'),(0,7.4,7.2,'#e8885a'),(6.8,5.8,8.2,'#f2cc8a'),(12.4,5,7,'#d87a50'))): casa(x,10,w,3.6,h,c,(3,2),'#b0503a',marco='#3f7a54',balcon=(i%2==0))
    cartel3('TRATTORIA',0,7.95,3.5,.72,'#2f6a44','#fff2cf'); [malla([(-3.6+(k+.5)*.72-.36,8.1,3.0),(-3.6+(k+.5)*.72+.36,8.1,3.0),(-3.6+(k+.5)*.72+.36,6.6,2.5),(-3.6+(k+.5)*.72-.36,6.6,2.5)],[(0,1,2,3)],mat(['#2fa05a','#fffaf0','#e0392b'][k%3],.8)) for k in range(10)]
    for x,y in((-6.4,5),(-3.6,5.8),(3.7,5.7),(6.5,5)): mesa(x,y,1.5,1.1,.75,mantel='#fffaf0'); [caja(x-.6+.24*i,y-.42+.24*j,.81,.12,.12,.006,mat('#e0392b',.8),None,0) for i in range(6) for j in range(4) if (i+j)%2]; torno([(.09,0),(.10,.28),(.035,.42),(.035,.55)],mat('#2f5a3a',.1,co=1),None,x+.3,y,.8,n=16); torno([(.12,0),(.1,.02),(.02,.04),(.02,.16),(.12,.22),(.13,.38)],mat('#e0f0ff',.05,co=1),None,x-.2,y+.1,.8,n=16)
    for j in range(2): y=3.4+j*2.6; tubo([(-12,y,6),(0,y,5.4),(12,y,6)],.015,mat('#4a3a2a',.8)); [caja(-10+k*1.15,y,5.3-.0*k,.55,.02,.75,mat(['#fffaf0','#e0392b','#4aa8ff','#ffd23f','#7ad06a'][k%5],.9),None,.02) for k in range(18)]
    for x in(-8.8,8.8): v=vac(x,4.4,0); g=mat('#6ab0c8',.3,co=.8); esf(0,0,.62,.4,g,v,(1.5,.6,.9),18); [torno([(.28,-.07),(.3,0),(.28,.07)],mat('#1c1c22',.8),v,a,0,.3,n=20) for a in(-.6,.65)]; 
    for o in S.objects:
        pass
    bomb([(-9,2.9,4.8),(-3,2.8,4.4),(3,2.8,4.4),(9,2.9,4.8)],18,('#ffd98a',),.07,.6); fg(torno([(.42,0),(.55,.5),(.5,.55)],mat('#c0603a',.8),None,-6.4,-4.4,-.5,n=20)); fg(copa(-6.4,-4.4,.7,.75,'#4f8a3a',None,4) or vac())
def ruins():
    luz((.8,-.6),3.7,(1,.9,.72),'#4aa0e8','#ffeccf'); llano('#b8a468',16,3,4,bump=1,esc=6,var=.2); M=mat('#e8dcc4',.85,bump=.4,esc=6,var=.1); q=random.Random(3)
    def col(x,y,h,rota=False): torno([(.6,0),(.6,.2),(.44,.3)],M,None,x,y,0,n=24); torno([(.42,.28),(.36,h)],M,None,x,y,0,n=24,on=lambda a,j:.05*math.sin(a*12)); (torno([(.36,h),(.6,h+.3),(.62,h+.45)],M,None,x,y,0,n=24) if not rota else 0)
    for i,x in enumerate((-7.5,-5,-2.5,0,2.5,5,7.5)): col(x,9,5.2 if i not in(2,5) else 2.4+.5*i,i in(2,5))
    caja(-6.25,9,5.9,3.8,1.3,.6,M,None,.05); caja(1.25,9,5.9,3.8,1.3,.6,M,None,.05); [caja(0,7.8-.4*i,.36-.12*i,18+i,.42,.24,M,None,.03) for i in range(3)]
    # anfiteatro
    for k in range(3):
        for i in range(22): a=math.pi*(1.02+.96*i/21); r=11; caja(6+r*math.cos(a),44+r*math.sin(a)*.8,1.4+k*2.6,.7,.8,2.6,M,None,.04,rz=a); caja(6+r*math.cos(a),44+r*math.sin(a)*.8,2.6+k*2.6,1.7,.9,.5,M,None,.03,rz=a+1.57)
    [piedra(q.uniform(-9,9),q.uniform(2.6,7),q.uniform(.2,.6),'#d8ccb4',i) for i in range(16)]; z=torno([(.36,0),(.36,3)],M,None,-5.6,3.8,.36,n=24,on=lambda a,j:.05*math.sin(a*12)); z.rotation_euler=(0,1.57,.3)
    for i in range(12): x=q.uniform(-20,20); y=q.uniform(16,34); torno([(.12,0),(.1,.6)],mat('#5a4630',.9),None,x,y,0,n=8); esf(x,y,3.2,1.,mat('#3f6a3a',.9,bump=.7,esc=7),None,(.6,.6,2.7),18)
    fg(torno([(.5,0),(.5,.3),(.4,.4),(.38,1.2)],M,None,6.5,-4.4,-.5,n=24))
def venice():
    luz((.9,-.8),3.3,(1,.88,.70),'#5aa0e0','#ffe0b8'); agua('#2f8a90',-.3,(-9,90),.05,.5,1.); q=random.Random(6)
    for s in(-1,1):
        for i,c in enumerate(('#e89a6a','#f0d09a','#d87a6a','#f2e0b8','#c86a50','#e8b87a')): g=casa(s*8.4,4+i*6,6,4.4,8+1.4*(i*5%3),c,(3,3),'#b0603a',balcon=(i%2==0),marco='#fff6e4'); g.rotation_euler=(0,0,-s*1.5); [torno([(.09,-1),(.09,1.7)],mat(['#e0392b','#fffaf0'][0],.6),None,s*5.3,3+i*6+k,0,n=10) for k in(-.8,.8)]
    # puente
    m=mat('#e8dcc4',.8,bump=.3,esc=8); 
    for k in range(15): u=-1+2*k/14; caja(u*5.6,17,1.7+1.6*(1-u*u),1.0,3,.4,m,None,.03,ry=-math.atan(-3.2*u/5.6)*-1); [caja(u*5.6,17+b,2.4+1.6*(1-u*u),.9,.16,.9,m,None,.03,ry=math.atan(3.2*u/5.6)) for b in(-1.4,1.4)]
    casa(0,60,8,6,12,'#f0d8b8',(3,2),marco='#fff6e4'); torno([(3.2,0),(3,1.6),(1.9,3),(.2,3.8)],mat('#8ab0b8',.5),None,0,60,12,n=30)
    # góndola bajo los personajes
    N=26; v,f=[],[]
    for i in range(N):
        u=-1+2*i/(N-1); w=1.2*(1-abs(u)**2.6)+.04; X=u*5.9; z=1.6*abs(u)**5
        for a,b in((-w,.16),(-w*.7,-.5),(w*.7,-.5),(w,.16)): v.append((X,.5+a,b+z))
    for i in range(N-1): f+=[(4*i+k,4*i+k+1,4*i+k+5,4*i+k+4) for k in range(3)]
    malla(v,f,mat('#16161c',.12,co=1),None,True); caja(0,.5,-.05,9,2.1,.1,mat('#8a2a34',.8),None,.02); [tubo([(-5.9,.5+b*.02,1.76),(-3,.5+b*1.1,.26),(0,.5+b*1.2,.18),(3,.5+b*1.1,.26),(5.9,.5+b*.02,1.76)],.05,mat('#e0b050',.25,me=1)) for b in(-1,1)]; [caja(5.95,.5,1.9+.18*i,.3-.02*i,.05,.10,mat('#c9d0da',.2,me=1),None,.01) for i in range(6)]
    nubes(100,18,5,4)
def station():
    cielo('#8ac0f0','#e8f4ff',1.); sol(.6,-.5,2.6,(1,.96,.9),.1); area(0,-10,7,0,0,1,700,7,(1,.97,.92)); caja(0,6,-.05,50,34,.1,mat('#dfe4ea',.12,co=.5,var=.03),None,0); [caja(-24+i*2,6,.0,.04,34,.01,mat('#b8c0ca',.4),None,0) for i in range(25)]
    B=mat('#f4f7fa',.4,co=.3); q=random.Random(3)
    for i in range(9): 
        x=-16+i*4; P=[(x-2,16,0),(x-1.2,14,4.5),(x,10,7.4),(x+.2,4,8.6)]; tubo(P,.16,B)
        for k in range(5): caja(x,14-k*2.5,8.6-.0*k,.12,.12,.12,B)
    for k in range(9): tubo([(-20,15-k*1.6,5.4+3.4*math.sin(k/9*1.9)),(20,15-k*1.6,5.4+3.4*math.sin(k/9*1.9))],.06,B)
    g=vac(0,9.4,0); m=mat('#ffffff',.18,co=1); R=[]; N=30; v,f=[],[]
    for i in range(N):
        u=i/(N-1); X=-16+u*25; k=1 if u<.72 else math.sqrt(max(0,1-((u-.72)/.28)**2)); 
        for a in range(17): b=math.pi*a/16; v.append((X,-1.5*math.cos(b)*(.25+.75*k) if 0 else -1.5*math.cos(b)*max(.06,k),.35+(2.9*math.sin(b)**.6)*max(.08,k**.8)))
    f=[(i*17+a,i*17+a+1,(i+1)*17+a+1,(i+1)*17+a) for i in range(N-1) for a in range(16)]; malla(v,f,m,g,True); caja(-7,-1.53,1.35,18,.05,.12,mat('#e0392b',.3,co=1),g,.01); [caja(-15+i*1.25,-1.46,2.15,.8,.08,.6,mat('#1f2a38',.08,co=1),g,.08) for i in range(13)]; caja(3.6,-.9,2.35,2.6,.7,.55,mat('#1f2a38',.08,co=1),g,.2,rz=.22,ry=.3)
    caja(0,7.4,.12,50,.35,.24,mat('#ffd23f',.6),None,.02)
    for x,s in((-6.5,'G1  BEIJING'),(6.5,'G2  XI AN')): cartel3(s,x,6,4.9,.5,'#14346a','#ffe08a',4.6); [caja(x+a,6,6.6,.05,.05,2.6,mat('#8a9098',.4,me=.8),None,0) for a in(-1.8,1.8)]
    for x in(-5.4,5.6): caja(x,5.2,.45,2.6,.7,.12,mat('#8a9098',.3,me=.8),None,.04); [caja(x+a,5.2,.2,.08,.6,.4,mat('#8a9098',.3,me=.8),None,.01) for a in(-1,1)]
    fg(caja(-6.6,-4.4,.6,.9,.9,1.9,mat('#e0392b',.4,co=.5),None,.1)); fg(caja(6.7,-4.4,.5,1.,.7,1.7,mat('#14346a',.4,co=.5),None,.1))
def bullet():
    cielo('#5aa8f0','#eaf6ff',1.1); sol(1.0,-2.6,2.6,(1,.95,.86),.06); ter(lambda x,y:-1.6+(3*ss((y-40)/40)*(1+.6*rui(x,y,.06))),'#6aa84a',y=(4,120),bump=1,var=.2); q=random.Random(5); [monte(-40+i*20,95,16,q.uniform(10,20),'#5f7a80',sd=i) for i in range(5)]; [casa(q.uniform(-40,40),q.uniform(30,60),3,2,3,'#f4efe4',(2,1),'#5a6a80') for i in range(14)]
    B=mat('#f2f5f8',.35,co=.5); caja(0,-3,-.05,26,14,.1,mat('#5a6880',.8,bump=.2,esc=12),None,0); caja(0,-1.2,.005,26,1.6,.012,mat('#8a98b0',.9),None,0); caja(0,1,4.,26,6,.2,B,None,0); caja(0,3.6,.6,26,.25,1.25,B,None,.02); caja(0,3.6,3.5,26,.25,1.0,B,None,.02); [caja(-12+i*3.4,3.6,2.1,.42,.25,2.2,B,None,.1) for i in range(8)]; caja(0,3.45,1.2,26,.05,.1,mat('#e0392b',.4),None,0)
    for x in(-7.2,-4.0,4.0,7.2): caja(x,2.5,.55,1.9,.9,.24,mat('#c0344a',.7),None,.1); caja(x,2.95,1.35,1.9,.24,1.6,mat('#c0344a',.7),None,.12); caja(x,2.8,2.0,.9,.14,.36,mat('#fffaf0',.8),None,.06)
    caja(0,2.9,3.35,26,.9,.08,mat('#c9d4de',.3,co=.6),None,.02); caja(0,.6,3.88,24,.3,.04,mat('#ffffff',.4,em=5)); cartel3('350 km/h',0,3.2,3.05,.34,'#101830','#7affa0',2.4); area(0,-6,3.8,0,0,1,430,6,(1,.97,.92)); fg(caja(-6.5,-4,1.,1.5,.9,2.6,mat('#c0344a',.7),None,.14)); fg(caja(6.6,-4,1.,1.5,.9,2.6,mat('#c0344a',.7),None,.14))
def wall():
    luz((.9,-.8),3.4,(1,.92,.78),'#5aa8e8','#f0f4e0'); H=lambda x,y:2.4*rui(x,y,.085,3)*ss((y-8)/14)+7*ss((y-26)/50)*(1+.5*rui(x,y,.06,1))-.0; ter(lambda x,y:H(x,y)-(1.3 if y<9 else 1.3*(1-ss((y-9)/8))),'#5a8a42',bump=1,esc=3,var=.28,n=(140,130)); q=random.Random(4); M=mat('#b8a488',.9,bump=.6,esc=4,var=.15)
    [copa(x,y,H(x,y)+.3,q.uniform(.7,1.6),q.choice(['#4a8a3c','#5f9a44','#3f7a3a']),None,i,4) for i,(x,y) in enumerate([(q.uniform(-34,34),q.uniform(12,60)) for _ in range(70)]) if abs(x-6*math.sin(y*.09))>3]
    losas('#c0ae92',(-9,4.6),(-14,14),.8,'#b09c80'); [caja(-13.5+i*1.1,4.9,.75,.72,.5,1.5,M,None,.04) for i in range(26)]; caja(0,4.9,.3,30,.5,.7,M,None,.03)
    X=lambda y:9*math.sin((y-10)*.075)-1
    for i in range(80):
        y=9+i*.95; x=X(y); dx=X(y+.95)-x; z=max(H(x,y),-.5)+1.1; a=math.atan2(dx,.95); caja(x,y,z-.9,2.0,1.25,2.6,M,None,.03,rz=-a); [caja(x+s*.9*math.cos(a),y-s*.9*math.sin(a),z+.62,.22,.6,.5,M,None,.02,rz=-a) for s in(-1,1)]
    for y in(14,30,48,68): x=X(y); z=max(H(x,y),-.5); caja(x,y,z+2.2,3.2,3.2,4.8,M,None,.05); caja(x,y,z+4.7,3.6,3.6,.5,M,None,.04); malla([(x-2.2,y-2.2,z+5.4),(x+2.2,y-2.2,z+5.4),(x+2.2,y+2.2,z+5.4),(x-2.2,y+2.2,z+5.4),(x,y,z+6.8)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(3,2,1,0)],mat('#6a5a50',.8)); [caja(x+a,y-1.62,z+3,.6,.06,.9,mat('#2a2420',.9),None,.02) for a in(-.8,.8)]
    fg(caja(-6.6,-4.4,.1,1.3,.8,1.6,M,None,.06)); fg(caja(6.7,-4.4,.1,1.3,.8,1.6,M,None,.06))
def _nieve(): return ter(lambda x,y:.12*rui(x,y,.7)+(1.6*ss((y-12)/26)*(1+.6*rui(x,y,.09))),'#eef4ff',bump=.35,esc=5,var=.04,ro=.6,sub=0)
def siberia():
    cielo('#6a86b8','#d8e2f2',.75); sol(1.2,-.9,1.5,(1,.90,.82),.15); area(3,-12,5,0,0,1.5,430,6,(.75,.86,1)); _nieve(); q=random.Random(14)
    for i in range(44): x=q.uniform(-26,26); y=q.uniform(11,40); pino(x,y,q.uniform(4,8),mat('#2f5a4a',.9,bump=.6,esc=8),None,mat('#f6faff',.6),i,z=.3+1.2*ss((y-12)/26))
    g=casa(-7.2,8.6,4.2,3.2,2.6,'#7a5236',(2,1),None,marco='#5a90c8'); [caja(-7.2,6.94,.25+.36*k,4.3,.12,.3,mat('#7a5236',.85,bump=.7,esc=5,var=.15),None,.1) for k in range(1)]; malla([(-9.7,6.6,2.6),(-4.7,6.6,2.6),(-4.7,10.6,2.6),(-9.7,10.6,2.6),(-9.6,8.6,4.2),(-4.8,8.6,4.2)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],mat('#f6faff',.6,bump=.2)); [esf(-6+.25*i,8.8,4.6+.75*i,.3+.2*i,mat('#ffffff',1,em=.2),None,(1.1,1,.9),16) for i in range(6)]
    for i in range(11): x=-1+i*1.1; caja(x,6.6,.5,.14,.12,1.1,mat('#7a5236',.9),None,.02); esf(x,6.6,1.08,.13,mat('#f6faff',.6),None,(1,1,.6),10)
    caja(5,6.6,.7,12,.06,.1,mat('#7a5236',.9),None,.01); g=vac(5.4,4.6,0); [caja(a,0,1.1,.12,.12,2.2,mat('#7a5236',.9),g,.02) for a in(-.9,.9)]; caja(0,-.05,1.75,2.5,.1,.95,mat('#2f5fa0',.6),g,.04); texto3('-50°',0,-.12,1.75,.62,mat('#ffffff',.5,em=.4),g,.02); caja(0,0,2.27,2.6,.3,.14,mat('#f6faff',.6),g,.06)
    [esf(q.uniform(-9,9),q.uniform(2.6,6),.05,q.uniform(.4,1.1),mat('#f6faff',.6),None,(1.4,1,.4),16) for i in range(14)]; fg(esf(-6.6,-4.4,-.2,1.2,mat('#f6faff',.6),None,(1.5,1,.7),28)); fg(pino(6.9,-4.,3.6,mat('#2f5a4a',.9,bump=.6,esc=8),None,mat('#f6faff',.6),77,z=-.5))
def cars():
    cielo('#4a5e90','#c0cce6',.7); sol(1.2,-.9,1.1,(1,.88,.80),.15); area(3,-12,5,0,0,1.5,430,6,(.75,.86,1)); _nieve(); q=random.Random(3)
    for i in range(6): casa(-15+i*6,14,5.4,4,6.6,['#8a94a8','#a0908a','#8aa0a0'][i%3],(4,3),marco='#d8e0ea',puerta=False); caja(-15+i*6,13.8,6.75,5.7,4.4,.35,mat('#f6faff',.6),None,.15)
    for i,(x,c) in enumerate(((-7.4,'#b0483a'),(-2.6,'#4a7ab0'),(2.4,'#c8b060'),(7.2,'#5a8a6a'))): coche(x,5.8,c,.05*i); caja(x-.1,5.8,1.56,1.7,1.3,.22,mat('#f6faff',.6),None,.1); caja(x+1.2,5.8,1.0,.9,1.4,.14,mat('#f6faff',.6),None,.06); [esf(x-1.9-.3*k,5.8,.45+.42*k,.2+.16*k,mat('#ffffff',1,em=.15),None,(1.2,1,.9),14) for k in range(5)]
    farola(-5,8.6,4); farola(5,8.6,4); [esf(q.uniform(-9,9),q.uniform(2.6,4),.05,q.uniform(.3,.9),mat('#f6faff',.6),None,(1.4,1,.4),16) for i in range(12)]; fg(esf(6.6,-4.4,-.2,1.2,mat('#f6faff',.6),None,(1.5,1,.7),28))
def banya():
    cielo('#1a1a28','#2a2430',.3); W=mat('#b5743f',.7,bump=.5,esc=4,var=.18); W2=mat('#a0632f',.7,bump=.5,esc=4,var=.18)
    for i in range(44): caja(-11+i*.5,1,-.05,.47,14,.1,W2 if i%2 else W,None,.02)
    for k in range(11): torno([(.24,-12),(.24,12)],W if k%2 else W2,None,0,6.6,.22+k*.46,n=20).rotation_euler=(0,1.57,0)
    for i in range(9): torno([(.16,-7),(.16,7)],W2,None,-10+i*2.5,2,5.2,n=14).rotation_euler=(1.57,0,0)
    for j in range(3): caja(-6,5.6-j*.9,1.7-.55*j,6.4,.9,.12,W,None,.03); caja(-6,5.2-j*.9,1.4-.55*j,6.3,.1,.5,W2,None,.02)
    g=vac(6,5,0); N=mat('#23262e',.5,me=.6,bump=.2); caja(0,0,.9,1.9,1.5,1.8,N,g,.12); caja(0,-.77,.8,1.0,.06,.7,mat('#ff7a1e',.5,em=11),g,.05); [caja(-.4+.2*i,-.82,.8,.05,.05,.75,N,g,.01) for i in range(5)]; torno([(.22,1.8),(.22,5)],N,g,.5,.2,0,n=16); [piedra(-.7+.3*(i%5),-.4+.3*(i//5),.22,'#6a6468',i,g,1.85) for i in range(15)]
    punto(6,3.6,.9,420,(1,.45,.15),.4); caja(0,6.3,2.9,2.0,.1,1.5,W2,None,.03); caja(0,6.24,2.9,1.7,.06,1.2,mat('#a8c8f0',.3,em=1.5)); caja(0,6.18,2.9,.08,.05,1.2,W2); caja(0,6.18,2.9,1.7,.05,.08,W2)
    for x in(3.1,3.9): torno([(.34,0),(.42,.6),(.38,.6)],W,None,x,4.6,0,n=24); [torno([(.4+.03*k,.12+.3*k),(.4+.03*k,.18+.3*k)],N,None,x,4.6,0,n=24) for k in range(2)]
    [hojas(-2.6+.9*i,6.2,3.1,.55,8,i,'#6a8a3a') for i in range(3)]; area(-4,-8,5,0,0,1,520,5,(1,.80,.55)); area(5,-7,4,0,0,1,260,4,(1,.7,.45)); farol=[esf(x,3,4.4,.2,mat('#ffd98a',.4,em=16),n=14) for x in(-4,3)]; [punto(x,2.4,4.2,150,(1,.75,.42)) for x in(-4,3)]
    fg(torno([(.5,0),(.62,.9),(.56,.9)],W,None,-6.4,-4.3,-.5,n=28))
def highway():
    luz((.7,-.6),4.0,(1,.90,.70),'#3a9af0','#ffe6bc'); llano('#c89058',26,2,3,bump=.9,esc=5,var=.18); caja(0,3.6,-.03,90,6.4,.1,mat('#4a474c',.9,bump=.3,esc=12,var=.1),None,0); [caja(-30+i*3,3.6,.025,1.6,.16,.012,mat('#ffd23f',.8),None,0) for i in range(21)]; [caja(0,y,.025,90,.12,.012,mat('#f4efe4',.8),None,0) for y in(.7,6.5)]; q=random.Random(7); R=mat('#c0623a',.95,bump=.6,esc=2.2,var=.2)
    for x,y,w,h in((-24,60,13,13),(-6,74,8,17),(12,66,15,11),(34,70,10,15)):
        for k in range(5): torno([(w*(.62-.03*k)+(k%2)*.6,h*k/5),(w*(.60-.03*k)+(k%2)*.6,h*(k+1)/5)],R if k%2 else mat('#a84e30',.95,bump=.6,esc=2.2,var=.2),None,x,y,0,n=26,on=lambda a,j,x=x:.10*math.sin(a*5+x)+.05*math.sin(a*11))
        monte(x,y-2,w*1.1,h*.35,'#b8683e',sd=int(x),n=40)
    for i in range(14): x=q.uniform(-20,20); y=q.uniform(8,24); h=q.uniform(1.6,3.2); m=mat('#4a8a4a',.8,bump=.6,esc=14); torno([(.22,0),(.22,h)],m,None,x,y,0,n=12); esf(x,y,h,.22,m); s=q.choice([-1,1]); tubo([(x,y,h*.45),(x+s*.7,y,h*.48),(x+s*.75,y,h*.85)],.14,m)
    g=vac(7.4,9.4,0); casa(0,0,5.6,3,2.7,'#f4efe4',(3,1),p=g,toldo='#e0392b'); cartel3('DINER',0,-1.3,3.6,1.,'#e0392b','#ffe08a',p=g); [caja(a,-1.2,3,.14,.14,1.2,mat('#c9d0da',.4,me=.8),g,.01) for a in(-1.2,1.2)]
    g=vac(-6.8,8.2,0); [caja(a,0,1.7,.14,.14,3.4,mat('#8a9098',.5,me=.6),g,.01) for a in(-1.4,1.4)]; caja(0,-.06,2.9,4.2,.1,1.7,mat('#1f7a4a',.5),g,.08); texto3('BREAKFAST',0,-.13,3.25,.5,mat('#ffffff',.6,em=.2),g,.01); texto3('12 MILES',0,-.13,2.6,.5,mat('#ffffff',.6,em=.2),g,.01)
    nubes(95,20,5,5); [piedra(q.uniform(-9,9),q.uniform(-1,.4)-1.2,q.uniform(.06,.16),'#a86a44',i) for i in range(14)]; fg(torno([(.4,-.5),(.4,1.5)],mat('#4a8a4a',.8,bump=.6,esc=14),None,-6.6,-4.2,0,n=14),esf(-6.6,-4.2,1.5,.4,mat('#4a8a4a',.8,bump=.6,esc=14)))
def motel():
    global VAR; v=VAR; VAR='n'; cielo('#0c1238','#3a2a66',.6); sol(.7,.7,.45,(.55,.68,1),.1); caja(0,4,-.06,80,40,.1,mat('#4a4650',.35,bump=.3,esc=10,co=.3),None,0); area(-4,-10,6,0,0,1,520,6,(1,.78,.55)); area(6,-8,4,0,0,1,220,4,(1,.45,.65)); q=random.Random(5)
    caja(0,10,1.5,24,4,3,mat('#d88a6a',.8,bump=.2,esc=10),None,.05); caja(0,9.4,3.1,25,5.4,.25,mat('#fff2e0',.6),None,.05); caja(0,6.75,3.1,25,.08,.2,mat('#ff5a9a',.4,em=9),None,.02)
    for i in range(7): x=-10+i*3.4; caja(x,7.96,1.1,1.0,.1,2.2,mat(['#2f8a90','#e0a03a'][i%2],.5),None,.03); caja(x+1.5,7.96,1.5,1.3,.1,1.1,mat('#ffca70',.4,em=5 if i%3 else .4),None,.03); esf(x,7.7,2.6,.12,mat('#ffe2a0',.4,em=20),n=10); punto(x,7.2,2.4,50,(1,.75,.42))
    for x in(-12,-4,4,12): caja(x,6.9,1.5,.14,.14,3,mat('#fff2e0',.6),None,.02)
    g=vac(8.4,6.2,0); caja(0,0,2.4,.3,.3,4.8,mat('#c9d0da',.4,me=.8),g,.02); caja(0,0,5.4,3.6,.4,1.7,mat('#1a1a3a',.5),g,.12); texto3('MOTEL',0,-.26,5.55,1.05,mat('#ff5a7a',.4,em=16),g,.03); texto3('VACANCY',0,-.26,4.82,.36,mat('#6affc0',.4,em=14),g,.02); punto(8.2,4.8,5,260,(1,.35,.5))
    coche(-7.6,4.8,'#3f8ab8',.1); [torno([(.2,0),(.2,q.uniform(2,3.2))],mat('#2f5a44',.8),None,x,15,0,n=10) for x in(-14,-9,15)]; [esf(q.uniform(-60,60),110,q.uniform(8,46),.16,mat('#ffffff',.4,em=30),n=6) for i in range(90)]; monte(-20,80,18,10,'#2a2448',sd=2); monte(16,84,24,12,'#2a2448',sd=5)
    bomb([(-9,3.4,4.4),(-3,3.4,4),(3,3.4,4),(7,3.4,4.4)],18,('#ffd98a',),.07,.6); fg(caja(-6.7,-4.2,.2,1.1,.8,1.4,mat('#e0392b',.4,co=.5),None,.1)); VAR=v
def patio():
    luz((.95,-.75),3.5,(1,.86,.66),'#4a9ae6','#bfe0f8',.95); jardin(True,3,'#62b23e'); q=random.Random(14)
    # casa de USA a la izquierda y casa de México detrás de la valla
    casa(-7.6,5.6,5.2,3.4,3.3,'#eef2f6',(3,1),'#3f5f8a',marco='#ffffff'); caja(-7.6,3.2,.10,5.4,1.7,.2,mat('#a8703f',.7,bump=.4,esc=6,var=.15),None,.03); caja(-7.6,3.15,2.75,5.6,1.9,.12,mat('#3f5f8a',.7),None,.03); [torno([(.09,0),(.08,2.7)],mat('#ffffff',.5),None,x,2.4,.1,n=14) for x in(-9.9,-8.,-5.2)]
    casa(6.9,11.2,5.6,3.2,3.9,'#f0628a',(3,1),'#c9683a',marco='#ffe9b0'); caja(6.9,9.3,2.95,5.9,.5,.14,mat('#c9683a',.8,bump=.5,esc=11),None,.03); casa(1.6,13.4,3.6,3,3.2,'#f4b43a',(2,1),'#b0503a',marco='#fff4e2')
    for s in(5.0,8.6): g=vac(s,8.9,0); torno([(.22,0),(.30,.28),(.26,.5)],mat('#c0623a',.8,bump=.2),g,n=20); hojas(0,0,.4,.9,8,int(s*3),'#3f9a48',g)
    [malla([(3.7+k*.46,8.7,3.55-.35*math.sin(math.pi*(k+.5)/15)),(4.1+k*.46,8.7,3.55-.35*math.sin(math.pi*(k+.5)/15)),(4.1+k*.46,8.7,3.12-.35*math.sin(math.pi*(k+.5)/15)),(3.9+k*.46,8.7,3.02-.35*math.sin(math.pi*(k+.5)/15)),(3.7+k*.46,8.7,3.12-.35*math.sin(math.pi*(k+.5)/15))],[(0,1,2,3,4)],mat(['#ff4f8a','#ffc83a','#3fd06a','#4aa8ff','#ff7a3a','#b56bff'][k%6],.8,em=.15)) for k in range(15)]
    # mesa con tacos
    mesa(.15,2.7,2.7,1.15,.78,'#b87a45',mantel='#e8453c'); [caja(.15+a*.45,2.7,.845,.2,1.18,.012,mat('#fff6ea',.9),None,0) for a in range(-2,3)]
    for x in(-.75,.95):
        torno([(.36,0),(.42,.05),(.02,.06)],mat('#ffffff',.3,co=.6),None,x,2.45,.855,n=36)
        for i in range(2):
            g=vac(x-.12+.24*i,2.45,.93); g.rotation_euler=(0,0,.15-.3*i); N=14; v=[]; [v.extend([(-.10*(1+.0),.27*math.cos(a),.27*math.sin(a)),(.0,.27*math.cos(a)*.98,-.03),(.10,.27*math.cos(a),.27*math.sin(a))]) for a in [math.pi*k/(N-1) for k in range(N)]]; malla(v,[(3*k,3*k+1,3*k+4,3*k+3) for k in range(N-1)]+[(3*k+1,3*k+2,3*k+5,3*k+4) for k in range(N-1)],mat('#ffc452',.6,bump=.3,esc=20),g,True)
            [esf(q.uniform(-.05,.05),q.uniform(-.17,.17),.10+q.uniform(0,.12),.055,mat(['#5fae3c','#e0392b','#7a3b1e'][j%3],.6),g,n=8) for j in range(12)]
    torno([(.12,0),(.16,.34),(.15,.34),(.11,.03)],mat('#e8f6ff',.05,co=1),None,.12,2.75,.855,n=24); torno([(.135,.02),(.14,.26),(.01,.27)],mat('#ff9a3a',.2,co=.5),None,.12,2.75,.857,n=24)
    # parrilla y hamaca de jardín
    g=vac(4.6,4.7,0); torno([(.62,.75),(.72,1.0),(.70,1.05),(.02,1.06)],mat('#26262c',.35,co=.6),g,n=36); torno([(.70,1.08),(.55,1.4),(.22,1.55),(.02,1.57)],mat('#c0302a',.3,co=.7),g,n=36); [tubo([(.42*math.cos(a),.42*math.sin(a),.8),(.6*math.cos(a),.6*math.sin(a),0)],.035,mat('#9aa0a8',.35,me=.8),g) for a in(.5,2.6,4.7)]; torno([(.07,1.55),(.07,1.66)],mat('#1a1a1e',.5),g,n=12)
    for x,c,rz in((-3.6,'#2f7fe0',.5),(3.0,'#ffb52e',-.4)): g=vac(x,3.9,0); g.rotation_euler=(0,0,rz); w=mat('#ffffff',.5); [caja(a,b,.32,.07,.07,.64,w,g,.01) for a in(-.4,.4) for b in(-.35,.35)]; caja(0,0,.55,.9,.8,.09,mat(c,.7),g,.03); caja(0,.42,1.02,.9,.09,.95,mat(c,.7),g,.03,rx=-.22)
    bomb([(-6.2,2.3,2.7),(-2.2,3.4,3.5),(2.4,4.2,3.6),(6.4,8.2,3.7)],15,('#ffe0a0',),.075,.45); [torno([(.06,0),(.05,3.6)],mat('#7a5532',.8),None,x,y,0,n=12) for x,y in((-2.2,3.4),(2.4,4.2))]
    flores(q,(-9,9),(7.0,7.9),70); nubes(80,17,6,4.2); arbol(10.6,6.6,5.6,'#4fa23c',None,8)
    fg(hojas(-6.4,-4.4,-.5,1.7,9,5,'#3f9a48')); fg(hojas(6.5,-4.5,-.5,1.5,9,9,'#4aa84a'))
def mapa():
    import ruta; cielo('#4fa4ea','#a9d8f8',1.0); sol(.62,-.55,3.2,(1,.93,.80),.04); W_,H_=190*ruta.G,138*ruta.G; x0,y0=ruta.XY(-178,-62)
    m=D.materials.new('mp'); m.use_nodes=True; n=m.node_tree; b=next(q for q in n.nodes if q.type=='BSDF_PRINCIPLED'); im=n.nodes.new('ShaderNodeTexImage'); im.image=D.images.load(os.path.abspath('mapa.jpg')); im.extension='EXTEND'; n.links.new(im.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.55; b.inputs['Coat Weight'].default_value=.15
    me=D.meshes.new('m'); me.from_pydata([(x0,y0,0),(x0+W_,y0,0),(x0+W_,y0+H_,0),(x0,y0+H_,0)],[],[(0,1,2,3)]); u=me.uv_layers.new(); [setattr(u.data[i],'uv',c) for i,c in enumerate(((0,0),(1,0),(1,1),(0,1)))]; me.materials.append(m); link(D.objects.new('m',me))
    q=random.Random(5); R_=[ruta.pos(ruta.K['TD']*i/44) for i in range(45)]
    for i in range(0,44,2): a,c=R_[i],R_[i+1]; caja((a[0]+c[0])/2,(a[1]+c[1])/2,.03,.23,.075,.03,mat('#ff3b3b',.5,em=.4),None,.01,rz=math.atan2(c[1]-a[1],c[0]-a[0]))
    for s,lo,la,k,c in(('USA',-97,39.5,.95,'#ffffff'),('MEXICO',-103,23.5,.50,'#ffffff'),('BRAZIL',-52,-9.5,1.0,'#ffe04a')): x,y=ruta.XY(lo,la); texto3(s,x+.03,y-.04,.012,k,mat('#1a1420',.8),None,.004,rx=0); texto3(s,x,y,.035,k,mat(c,.5,em=.35),None,.012,rx=0)
    for i in range(46):
        lo,la=q.uniform(-150,-8),q.uniform(-26,70); x,y=ruta.XY(lo,la)
        if min(math.hypot(x-a[0],y-a[1]) for a in R_)<1.5 : continue
        [esf(x+(j-1.5)*.26,y+q.uniform(-.1,.1),.75+q.uniform(-.05,.1),q.uniform(.16,.28),mat('#ffffff',1,em=.25),None,(1.2,1,.7),14) for j in range(4)]
    g=vac(); RO,BL,AZ=mat('#e8392f',.28,co=.8),mat('#f6f7fa',.3,co=.7),mat('#2f5fc0',.3,co=.7); torno([(.02,-1.55),(.10,-1.5),(.30,-.8),(.46,-.1),(.48,.55),(.40,1.0),(.30,1.15),(.02,1.2)],RO,g,n=40).rotation_euler=(0,math.pi/2,0)
    torno([(.44,.0),(.485,.02),(.49,.16),(.485,.18)],BL,g,.62,0,0,n=40).rotation_euler=(0,math.pi/2,0)
    for s in(-1,1): caja(.25,s*1.25,-.12,.78,2.0,.10,BL,g,.045); caja(.25,s*2.12,-.12,.78,.30,.105,RO,g,.045); caja(-1.35,s*.42,.10,.38,.72,.07,BL,g,.03); tubo([(.35,s*.25,-.35),(.42,s*.5,-.72)],.035,mat('#c9d0da',.3,me=.8),g); torno([(.17,-.06),(.19,0),(.17,.06)],mat('#2a2630',.6),g,.42,s*.5,-.76,n=20).rotation_euler=(1.57,0,0)
    caja(-1.38,0,.38,.42,.07,.66,AZ,g,.03); [torno([(r,.0),(r+.05,.03),(r,.07)],mat('#3a2a22',.6),g,x,0,z,n=36) for x,z,r in((.05,.40,.44),(-.80,.24,.30))]
    malla([(.52,-.36,.42),(.52,.36,.42),(.40,.32,.72),(.40,-.32,.72)],[(0,1,2,3)],mat('#cfeaff',.05,co=1),g,bis=0); torno([(.10,0),(.12,.10),(.02,.26)],mat('#ffd23f',.3,co=.6),g,1.18,0,0,n=20).rotation_euler=(0,math.pi/2,0)
    h=vac(1.27,0,0,g); caja(0,0,0,.03,.15,1.5,mat('#3a3a44',.4),h,.01); w_=mat('#e6eef6',.4); w_.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.22; torno([(.76,-.004),(.76,.004)],w_,h,n=40).rotation_euler=(0,math.pi/2,0)
    global AVION,HEL; AVION,HEL=g,h
