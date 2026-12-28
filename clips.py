import os,sys,random
from mo import *
C=os.environ.get('C','do'); SFX=[]
def fx(n,t,g): SFX.append((n,round(t,3),g))
def mir(p,q): d=np.array(q)-np.array(p); n=np.linalg.norm(d)+1e-6; return tuple(d/n)
def pista(K,t): # K: (t,[v..]) suavizado
    if t<=K[0][0]: return np.array(K[0][1],float)
    for (a,u),(b,v) in zip(K,K[1:]):
        if t<=b: return mix(np.array(u,float),np.array(v,float),s5((t-a)/(b-a)))
    return np.array(K[-1][1],float)
def pan(cam,X,Y): return (X-cam[0])*cam[2]+W/2+cam[3],(Y-cam[1])*cam[2]+H/2+cam[4]
def explosion(cx,x,y,u,r): 
    for k,(c,q) in enumerate((((1,.98,.8),1.),((1,.75,.2),.8),((1,.35,.1),.55))):
        z=eo(u*1.3)*r*q*(1-ss((u-.35)/.65)); 
        if z>3: cx.arc(x,y,z,0,7); cx.set_source_rgba(*c[::1],.9); cx.fill()
# ============================================================ 1 DOMINÓ
if C=='do':
    T=[.05,3.8,5.45,12.6,15.25,19.45,22.45,24.75,26.3]; FIN=27.9; V=Voz('do',T); MUS='Heroic Age'
    ORD=sorted('VA MC SM LI MT SG LU QA CY JM SI IL NL CH DK PT IE KR GR GB NZ IT PH PL DE JP SE ES TH FR TR CL EG CO PE ZA MX ID SA AR IN AU BR US CN CA RU'.split(),key=lambda c:PZ[c]['a']); N=len(ORD); aV=PZ['VA']['a']; S=[]; X=[]; x=0
    for i,c in enumerate(ORD):
        s=60*(PZ[c]['a']/aV)**.228; q=PZ[c]; e=s/math.sqrt(q['w']*q['h']); w,h=q['w']*e,q['h']*e; r=w>h; w,h=(h,w) if r else (w,h); S.append((e,w,h,s,r))
        if i: x+=.42*S[i-1][1]+.42*w+.16*S[i-1][2]
        X.append(x)
    dt=[mix(.52,.225,ss(i/9)) if i<9 else mix(.225,.36,ss((i-30)/16)) for i in range(N-1)]; k=(19.0-5.35)/sum(dt); TF=[5.35]
    for d in dt: TF.append(TF[-1]+d*k)
    TF[-1]=23.45
    def th(i,t):
        if i==N-1:
            u=t-TF[-2]-dt[-1]*k; w=rad(5.5)*math.exp(-1.7*max(0,u))*math.sin(max(0,u)*6.5) if u>0 and t<TF[-1] else 0; u=(t-TF[-1])/1.05; return w+rad(83)*(ei(u)**.8 if u<1 else 1-.05*math.exp(-6*(u-1))*abs(math.sin((u-1)*14))) if u>0 else w
        D=max(.34,dt[i]*k*1.55); u=(t-TF[i])/D; f=rad(66+9*hsh(i)); return 0 if u<=0 else f*(u**2.1) if u<1 else f*(1-.07*math.exp(-5*(u-1))*abs(math.sin((u-1)*9)))
    MP=None
    def suelo():
        global MP
        if MP is not None: return MP
        n=(2520,1500); F=cv2.resize(MAR,n); s=7.
        for c in sorted(PZ,key=lambda c:-PZ[c]['a']):
            im,A,w,h,w2,h2=warp(c,s/PZ[c]['k'],0); x,y=(PZ[c]['hx']+180)*s,(PZ[c]['hy']+105)*s; b=cv2.warpAffine(im,np.float32([[A[0,0],0,w2/2-A[0,0]*w/2],[0,A[1,1],h2/2-A[1,1]*h/2]]),(w2,h2)); [blit(F,b,int(x-w2/2)+o,int(y-h2/2)) for o in(0,-2520)]
        F=cv2.addWeighted(cv2.GaussianBlur(F,(0,0),2),.62,np.full_like(F,(150,104,44)),.38,0); MP=np.hstack([F]*3); return MP
    HOR=1010
    def fondo(cxw,s,t):
        F=np.zeros((H,W,3),np.uint8); g=np.linspace(0,1,HOR)[:,None]; F[:HOR]=(np.array([226,150,60])*(1-g)+np.array([255,236,196])*g).astype(np.uint8)[:,None]; M=suelo(); off=2520+(cxw*.10*min(1,1.))%2520
        wn,wf=700,2300; src=np.float32([[off-wf/2,250],[off+wf/2,250],[off+wn/2,1250],[off-wn/2,1250]]); dst=np.float32([[-60,HOR],[W+60,HOR],[W+60,H+30],[-60,H+30]]); q=cv2.warpPerspective(M,cv2.getPerspectiveTransform(src,dst),(W,H),flags=cv2.INTER_LINEAR); F[HOR:]=q[HOR:]; z=np.clip(1-(np.arange(HOR,H)-HOR)/260.,0,1)[:,None,None]; F[HOR:]=(F[HOR:]*(1-.75*z)+np.array([240,220,190])*.75*z).astype(np.uint8); return F
    KZ=[(0,0.),(.35,0.),(2.0,1.),(5.2,1.)]
    def camd(t):
        f=0.
        for i in range(N-1):
            if t>=TF[i]: f=i+cl((t-TF[i])/(TF[i+1]-TF[i] if i<N-2 else dt[-1]*k))
        g=min(N-1,f+.9); i=int(g); fr=g-i; j=min(N-1,i+1); s=math.exp(mix(math.log(S[i][2]),math.log(S[j][2]),fr)); x=mix(X[i],X[j],fr)+.1*s; z=520/s
        zf=900/(X[-1]+S[-1][1]*.5); z0=470/S[0][2]
        if t<5.4: u=s5((t+.10)/2.15); g=(1-u)*(N-1.6); i=int(g); fr=g-i; j=min(N-1,i+1); s=math.exp(mix(math.log(S[i][2]),math.log(S[j][2]),fr)); q=ss((g)/4); z=mix(z0,560/s,q); x=mix(X[0]+110/z0,mix(X[i],X[j],fr),q)
        elif t<6.6: u=s5((t-5.4)/1.2); z=math.exp(mix(math.log(z0),math.log(z),u)); x=mix(X[0]+110/z0,x,u)
        RX=X[-1]; RH=S[-1][2]
        if t>18.9: u=s5((t-18.9)/.9); z=math.exp(mix(math.log(z),math.log(880/RH),u)); x=mix(x,RX-.10*RH,u)
        if t>20.9: u=s5((t-20.9)/.7)*(1-s5((t-23.35)/.4)); z=math.exp(mix(math.log(z),math.log(880/RH*3.2),u)); x=mix(x,RX-S[-1][1]*.62,u)
        if t>23.4: u=s5((t-23.4)/.9); z*=mix(1,.86,u); x+=RH*.42*u
        return x,z
    for i in range(N-1): fx('k_chipsCollide1.wav' if i%2 else 'TOONBoing_BounceCartoony_0%d.wav'%(i%4+1),TF[i]+max(.3,dt[i]*k*1.4),.06+.10*i/N)
    fx('Swoosh_02.wav',.3,.2); fx('Swoosh_04.wav',20.8,.16); fx('Swoosh_05.wav',23.4,.2); fx('impact_big',24.45,.55); fx('k_powerUp2.wav',24.7,.12)
    def cuadro(t):
        cxw,z=camd(t); sh=0
        for i in range(8,N-1): u=t-TF[i]-dt[i]*k*1.5; sh+=(4+16*i/N)*math.exp(-9*u)*math.sin(u*70) if 0<u<.6 else 0
        u=t-TF[-1]-1.03; sh+=46*math.exp(-5*u)*math.sin(u*60) if u>0 else 0; F=fondo(cxw+t*30,z,t); GY=1390; L=[]; SB=[]
        for i in range(N-1,-1,-1):
            e,w,h,s,ro=S[i]; X_=(X[i]-cxw)*z+W/2
            if X_<-w*z*2-h*z-300 or X_>W+w*z+300 or s*z<5: continue
            a=th(i,t); px,py=.34*w,.5*h; ca_,sa=math.cos(a),math.sin(a); dx,dy=-px,-py; cx_,cy_=X_+px*z+(ca_*dx-sa*dy)*z,GY+(sa*dx+ca_*dy)*z+sh; falls=a>.02; ex='susto' if falls and a<rad(60) else 'mareo' if falls else ('miedo' if i<N-1 and t>TF[max(0,i-3)]-.2 else 'feliz'); b0=-math.pi/2 if ro else 0.
            if i==N-1: ex='listo' if t<TF[-1] and not .1<t-TF[-2]-dt[-1]*k<2 else 'meh' if t<TF[-1] else 'susto' if t<TF[-1]+1 else 'mareo'
            if i==0 and t<5.35: ex='listo'
            c=ORD[i]; wob=.035*math.sin(t*9+i)*(0 if falls or i==N-1 else 1)*(1 if t>TF[max(0,i-3)]-.2 else .4); SB.append((X_,w*z,1-cl(a*1.5))); L.append(P(c,cx_,cy_,e*z,b0+a+wob*.6,0,ex=ex,mir=(-.9,-.1) if not falls else (.3,.2),bo=V.boca(c,t),gr=cl(s*z*.035,2,26),fa=mix(wob*.6,(b0+a) if ro else a*.75,ss(a/rad(70)))))
        if t<5.7: # el Vaticano empuja
            q=[p for p in L if p.c=='VA']
            for p in q: p.x+=-26*abs(math.sin(t*5))*(t>2.2)
        if t>20.4: # Vaticano sobre Canadá, junto a Rusia
            v=X[-1]-S[-1][1]*.5-S[-1][1]*.35; j=abs(math.sin((t-20.4)*7))*(t<22.3 or t>24.6); es=t>T[6]+.62; VH=S[-1][2]*.115; q=P('VA',(v-cxw)*z+W/2+(VH*.3*z if es and t<T[6]+.9 else 0),GY-VH*z*.5-S[-1][2]*.0*z+sh-VH*.5*z*j-VH*.55*z,VH/PZ['VA']['h']*z,-.12*math.sin(t*3),0,ex='sorpresa' if t<T[6]+.6 and t>T[6] else 'enfado' if es and t<T[6]+1 else 'feliz',mir=(.9,-.2),bo=V.boca('VA',t),gr=6); L.append(q)
        S_,cx=lienzo()
        for X_,w_,k_ in SB: cx.save(); cx.translate(X_+w_*.1,GY+6+sh); cx.scale(w_*.62+4,w_*.13+4); cx.arc(0,0,1,0,7); cx.restore(); cx.set_source_rgba(0,.03,.10,.42*k_); cx.fill()
        mezcla(F,S_); pinta(F,[p for p in L],t,espuma=0,luz=(.2,.3)); caras(F,L,t,10,230); S_,cx=lienzo()
        for i in range(6,N-1): 
            u=(t-TF[i]-dt[i]*k*1.5)/.55
            if 0<u<1: polvo(cx,(X[i]+S[i][2]*.75-cxw)*z+W/2,GY+sh,u,14,S[i][3]*z*.7,i)
        u=(t-TF[-1]-1.03)/1.2
        if 0<u<1: polvo(cx,W/2,GY,u,40,900,5); polvo(cx,W/2+400,GY-60,u,26,700,9)
        if T[6]+.6<t<T[6]+1.1:
            q=L[-1]; u=(t-T[6]-.6)/.5
            for i in range(26): a=(hsh(i)-.5)*.7-.15; d=(100+520*hsh(i*3))*eo(u); cx.arc(q.x+70+math.cos(a)*d,q.y-20+math.sin(a)*d,(9+16*hsh(i*5))*(1-u),0,7); cx.set_source_rgba(.85,.97,1,.9); cx.fill()
        mezcla(F,S_); vin(F)
        if t<2.0: titulo(F,[('CAN THE VATICAN','blanco'),('KNOCK DOWN','oro'),('RUSSIA?','oro')],250,t,0,2.0,116)
        elif t<5.4: titulo(F,[('THE VATICAN','oro')],330,t,2.15,5.4,120); titulo(F,[('0.49 km²','blanco')],450,t,2.35,5.4,84)
        elif t<19.2:
            i=max(j for j in range(N) if TF[j]<=t); n=PZ[ORD[i+1]]['n'].upper().replace('UNITED STATES OF AMERICA','USA').replace("PEOPLE'S REPUBLIC OF ",''); a_=PZ[ORD[i+1]]['a']; S_,cx=lienzo(); caja_(cx,150,250,780,190,36); u=t-TF[i]; letra(cx,n,540,345,min(84,84*700/ancho(n,84)),(1,.86,.25),.16,0,1+.12*math.exp(-9*u)); letra(cx,f'{i+1} DOWN',540,418,48,(1,1,1),.16); mezcla(F,S_)
        elif t<22.2: titulo(F,[('RUSSIA','rojo'),('IS TOO BIG','blanco')],300,t,19.6,22.1,130)
        elif t>T[7]: titulo(F,[('THE VATICAN','oro'),('WINS!','oro')],300,t,T[7],99,140)
        V.sub(F,t,1600); return F
# ============================================================ 2 AGUJERO
elif C=='ho':
    T=[.05,2.55,7.1,10.75,12.6,15.75,18.75,22.5,25.95]; FIN=27.9; V=Voz('ho',T); HX,HY=-30.,-14.; HX0=HX
    Q=[(2.0,199),(4.5,172),(10.9,100),(13.4,52),(15.95,10),(17.0,5),(17.75,3),(18.45,1)]
    def tq(n): # instante en el que quedan n
        for (a,u),(b,v) in zip(Q,Q[1:]):
            if u>=n>=v: return a+(b-a)*(u-n)/(u-v)
        return 99
    D0={c:math.hypot((PZ[c]['hx']-HX),(PZ[c]['hy']-HY)*1.) for c in PZ}; O=sorted([c for c in PZ if c not in('NZ','US','RU','JP','AU')],key=lambda c:D0[c]+14*hsh(len(c)*7+ord(c[0])*3+ord(c[1]))); n0=len(PZ); O.insert(next(i for i in range(n0) if tq(n0-1-i)>10.1),'US'); O.insert(next(i for i in range(n0) if tq(n0-1-i)>14.9),'RU'); O+=['JP','AU']; TS={c:tq(max(1,n0-1-i)) for i,c in enumerate(O)}; TS={c:v for c,v in TS.items()}; NL=lambda t:1+sum(1 for v in TS.values() if v>t)
    yy,xx=np.mgrid[-1:1:900j,-1:1:900j]; rr=np.hypot(xx,yy); an=np.arctan2(yy,xx); br=.5+.5*np.sin(an*3+9*np.log(rr+.02)); a_=np.clip((1-rr)/.22,0,1); osc_=np.clip(1-(rr-.30)/.62,0,1); col=np.stack([90*(1-osc_)+br*110*(1-osc_)+12,60*(1-osc_)+br*100*(1-osc_)+6,20*(1-osc_)+br*90*(1-osc_)+10],-1); col[rr<.42]*=np.clip((rr[rr<.42]/.42),0,1)[:,None]**2; HOYO=np.dstack([col*a_[...,None],a_*255]).clip(0,255).astype(np.uint8)
    fx('sub_drop',0.05,.5); fx('Swoosh_01.wav',.05,.25); [fx('k_pepSound%d.wav'%(i%5+1),tq(n0-1-i),.05) for i in range(0,n0-10,5)]; [fx('Swoosh_0%d.wav'%(i%5+1),x,.09) for i,x in enumerate(np.arange(2.6,18,1.1))]; fx('Swoosh_05.wav',9.6,.25); fx('Swoosh_04.wav',14.5,.25); fx('k_powerUp2.wav',22.2,.12); fx('sub_drop',26.1,.4); fx('k_pepSound3.wav',27.2,.22)
    KC=[(0,(-28,-22,8.0)),(2.4,(-27,-22,6.8)),(10.5,(-20,-21,6.2)),(18.0,(-12,-17,6.4)),(19.6,(38,14,30)),(25.9,(38,14,34)),(27.9,(38,14,31))]
    NZP=(38.,14.)
    def pos(c,t):
        q=PZ[c]; dx,dy=q['hx']-HX,q['hy']-HY; r=math.hypot(dx,dy); f=math.atan2(dy,dx)
        if c=='NZ': u=ss((t-2.4)/14); return mix(q['hx'],NZP[0],u),mix(q['hy'],NZP[1],u),0.,1.,0
        te=TS[c]; D=1.7+.5*hsh(ord(c[1])); u=cl((t-te+D)/D); sh=ss((min(t,te-D)-2.4)/13.5)*max(0,r-62)*.86; r1=r-sh; r2=r1*(1-u**1.7); f2=f+2.7*u**1.6; return HX+math.cos(f2)*r2,HY+math.sin(f2)*r2,u**1.4*5.5,(1-.86*u**2.2),u
    def cuadro(t):
        c3=pista(KC,t); sh=5*math.sin(t*41)*(2.3<t<18.4)*.6+18*math.exp(-6*t)*math.sin(t*60); cam=(*c3,sh,sh*.7); F=mar(cam,t); hx,hy=pan(cam,HX,HY); R=150*back(t/.7)*(1+.05*math.sin(t*3))*(1+.35*ss((t-3)/8))*(1-ss((t-18.4)/.5)); 
        if t>26.0: hx,hy=pan(cam,*NZP); R=420*back((t-26.0)/.35)
        def hoyo(R,x,y):
            if R<6: return
            e=R*2/900*1.55; M=cv2.getRotationMatrix2D((450,450),math.degrees(t*4.2)%360,e); n=int(900*e)+4; M[:,2]+=n/2-450; b=cv2.warpAffine(HOYO,M,(n,n),flags=cv2.INTER_LINEAR) if n<2600 else None
            if b is not None: blit(F,b,int(x-n/2),int(y-n/2))
        hoyo(R,hx,hy); L=[]
        for c in PZ:
            if c!='NZ' and t>=TS[c]: continue
            x,y,a,s,u=pos(c,t); X,Y=pan(cam,x,y); 
            if c=='NZ' and t>26.05: v=cl((t-26.05)/1.0); s=(1-v)**1.2+.001; a=v**1.5*9
            if s<.01: continue
            tb=(1-u)*ss((t-2)/2)*(c!='NZ'); L.append((u,P(c,X+2.2*tb*math.sin(t*37+len(L)),Y+2.2*tb*math.cos(t*33+len(L)),s*cam[2]/PZ[c]['k'],a+.03*tb*math.sin(t*9+len(L)),70*math.sin(math.pi*min(1,u*1.15))*(u<.87),ex=('alucina' if t>22 else 'feliz') if c=='NZ' and t<26 else 'susto' if u>.02 or c=='NZ' else 'feliz' if t<.5 else 'miedo',mir=mir((X,Y),(hx,hy)) if c!='NZ' else (0,0),bo=V.boca(c,t),fx=88 if c=='NZ' and t>19.3 and s>.4 else None)))
        L.sort(key=lambda q:(q[1].h>=8,-PZ[q[1].c]['a'])); L=[p for _,p in L]; pinta(F,L,t); caras(F,L,t,10,210); S_,cx=lienzo()
        if 2.2<t<18.5:
            for i in range(26): u=(t*.9+hsh(i))%1; f=hsh(i*3)*6.28+u*1.4; d=R*(4.2-3.2*u); cx.arc(hx,hy,d,f,f+.32); cx.set_source_rgba(1,1,1,.42*math.sin(math.pi*u)); cx.set_line_width(5*(1-u)+1.5); cx.stroke()
        if t>2.3 and t<26:
            n=min(195,NL(t)); rj=n<=10; caja_(cx,270,190,540,200,36,(.45,.05,.08) if rj else (.07,.06,.20)); letra(cx,'COUNTRIES LEFT',540,258,50,(1,.86,.35),.16); letra(cx,str(n),540,365,116,(1,.4,.3) if rj else (1,1,1),.15,0,1+(.10*math.sin(t*30) if rj and n>1 else 0))
        mezcla(F,S_); vin(F)
        if t<2.3: titulo(F,[('WHO WILL BE','blanco'),('THE LAST ONE?','oro')],270,t,0,2.3,120)
        if 18.75+1.9<t<22.4: titulo(F,[('NEW ZEALAND!','oro')],520,t,18.75+1.9,22.4,130)
        V.sub(F,t,1580); return F
# ============================================================ 3 CAEN DEL CIELO
elif C=='sk':
    T=[.05,2.65,8.0,9.6,12.05,13.35,16.4]; FIN=19.3; V=Voz('sk',T); KC=[(0,(-92,-30,8.2)),(1.9,(-66,2,8.0)),(4.0,(10,-16,8.6)),(6.4,(100,-14,7.4)),(7.6,(0,-26,5.2)),(9.4,(-52,-24,6.0)),(11.7,(60,-26,6.2)),(12.4,(30,-27,17)),(15.6,(30,-27,18.5)),(16.6,(24,-26,6.0)),(19.3,(8,-26,5.6))]
    TL={}
    for c,q in PZ.items(): x=q['hx']; r=hsh(ord(c[0])*7+ord(c[1])); TL[c]=(-1.0+2.7*cl((x+130)/95) if x<-30 else 2.2+2.2*cl((x+28)/75) if x<48 else 4.3+2.2*cl((x-48)/110))+.55*r
    TL.update(EG=12.75,US=.10,CA=.36,MX=.22,BR=1.45,RU=5.0,AU=6.1); [fx('TOONBoing_BounceCartoony_0%d.wav'%(i%4+1),TL[c],.10) for i,c in enumerate(sorted(PZ,key=lambda c:TL[c])) if i%7==0 and c!='EG']; [fx('impact_punch',TL[c],.22) for c in 'US CA BR RU AU CN IN'.split()]; fx('impact_big',12.75,.5); fx('UIClick_CasualPopsBack_01.wav',9.7,.2); fx('UIClick_CasualPopsBack_01.wav',10.35,.2); fx('UIClick_CasualPopsBack_01.wav',11.0,.2); fx('k_powerUp2.wav',12.1,.12)
    def cuadro(t):
        c3=pista(KC,t); sh=sum((6+20*(PZ[c]['a']/1.7e7)**.4)*math.exp(-10*(t-TL[c]))*math.sin((t-TL[c])*75) for c in TL if 0<t-TL[c]<.5 and PZ[c]['a']>4e5)*.6; u=t-TL['EG']; sh+=44*math.exp(-6*u)*math.sin(u*62) if u>0 else 0; cam=(*c3,sh*.5,sh); F=mar(cam,t); L=[]; S_,cx=lienzo()
        for c,q in PZ.items():
            u=t-TL[c]; X,Y=pan(cam,q['hx'],q['hy']); D=.62 if c!='EG' else .5
            if u<-D: continue
            s=cam[2]/q['k']; h=0; sx=sy=1.; a=0
            if u<0: v=-u/D; h=1500*(1-(1-v)**2) if 0 else 1650*v*(1.6-.6*v); s*=1+h/2400; a=(.9*hsh(ord(c[1]))-.45)*v*1.6
            else: b=math.exp(-7*u)*abs(math.sin(u*13)); h=min(60,q['tam']*cam[2]*.5+14)*b; k=.22*math.exp(-9*u)*math.cos(u*24); sx=1+k*.6; sy=1-k
            e=t-TL['EG']; d=math.hypot(q['hx']-30,q['hy']+27)
            if c!='EG' and 0<e-d*.012<1.2: w=e-d*.012; h+=max(0,(95-d*.7))*math.exp(-4*w)*abs(math.sin(w*9)); a+=.10*math.sin(w*12)*math.exp(-4*w)*(hsh(ord(c[0]))-.5)
            L.append(P(c,X,Y,s,a,h,ex='alucina' if u<0 else 'susto' if 0<e<.8 and c!='EG' else 'triste' if c=='EG' and t>T[5] and t<15.4 else 'feliz',mir=(0,.5) if u<0 else mir((X,Y),pan(cam,30,-27)) if t>12 else (0,0),bo=V.boca(c,t),gr=None if u>=0 else 18))
            if 0<u<.45 and PZ[c]['a']>2e4: aro(cx,X,Y,u/.45,q['tam']*cam[2]*.75+40,w=13); (polvo(cx,X,Y+q['tam']*cam[2]*.2,u/.45,12,q['tam']*cam[2]*.7,ord(c[0])) if PZ[c]['a']>2e5 else None)
        e=t-TL['EG']
        L.sort(key=lambda p:(p.h>=8,p.h)); fr=F.copy(); mezcla(F,S_); pinta(F,L,t); caras(F,L,t,10,200); S_,cx=lienzo()
        if 0<e<.9: X,Y=pan(cam,30,-27); aro(cx,X,Y,e/.9,900,w=36); aro(cx,X,Y,(e-.12)/.9,700,(1,.85,.3),26); polvo(cx,X,Y,e/.9,40,620,3)
        if 7.7<t<12.05:
            lx,ly=540+260*math.sin(t*1.9),900+230*math.sin(t*1.3+1); cx.arc(lx,ly,170,0,7); cx.set_source_rgba(1,1,1,.13); cx.fill_preserve(); cx.set_source_rgb(.10,.08,.16); cx.set_line_width(30); cx.stroke_preserve(); cx.set_source_rgb(1,.80,.26); cx.set_line_width(16); cx.stroke(); cx.move_to(lx+125,ly+125); cx.line_to(lx+265,ly+265); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.set_source_rgb(.10,.08,.16); cx.set_line_width(54); cx.stroke_preserve(); cx.set_source_rgb(.80,.33,.16); cx.set_line_width(36); cx.stroke()
        if t>9.55 and t<11.9: 
            k=0 if t<10.2 else 1 if t<10.85 else 2; u=t-(9.55,10.2,10.85)[k]; letra(cx,'321'[k],540,560,330,(1,.86,.2),.16,0,1+.5*math.exp(-9*u))
        mezcla(F,S_); vin(F)
        if t<2.5: titulo(F,[('FIND THE','blanco'),('MISSING COUNTRY','oro')],270,t,0,2.5,124)
        elif t<9.4: titulo(F,[('ONE IS MISSING','oro')],270,t,2.7,9.4,118)
        elif 12.05<t<15.8: titulo(F,[('EGYPT!','oro')],330,t,12.05,15.8,190)
        elif t>16.3: titulo(F,[('DID YOU','blanco'),('SEE IT?','oro')],290,t,16.35,99,150)
        V.sub(F,t,1580); return F
# ============================================================ 4 BOLA DE NIEVE
elif C=='ba':
    T=[.05,2.5,6.35,10.2,13.0,20.9,24.15]; FIN=27.2; V=Voz('ba',T); q=PZ['MC']; X0=(q['hx'],q['hy'])
    h_=lambda c:(PZ[c]['hx'],PZ[c]['hy']); W_=[(0,X0),(2.2,X0),(2.9,(8.4,-47.0)),(3.6,(12.2,-46.2)),(4.4,(13.6,-49.2)),(5.2,(17.5,-50.5)),(6.2,(12.,-54.)),(6.9,(7.7,-52.8)),(7.7,(12.,-47.)),(8.7,(10.,-57.)),(9.5,(1.,-52.)),(10.1,(-5,-43.)),(10.9,(2,-26.)),(11.6,(18,-4.)),(12.3,(28,18.)),(13.1,(42,-26.)),(14.1,(76,-26.)),(15.0,(108,-14.)),(15.6,(132,20.)),(16.3,(118,-38.)),(17.0,(92,-72.)),(17.9,(40,-66.)),(18.7,(-40,-60.)),(19.4,(-96,-58.)),(20.0,(-80,-16.)),(20.7,(-58,12.)),(21.6,(-20,-20.)),(27.2,(0,-20.))]
    def ruta_(t):
        for (a,u),(b,v) in zip(W_,W_[1:]):
            if t<=b: k=(t-a)/(b-a); k=mix(k,ss(k),.5); return np.array(u)*(1-k)+np.array(v)*k
        return np.array(W_[-1][1],float)
    FZ=dict(CH=6.75,IT=7.35,DE=8.35,FR=9.2,RU=16.95,US=19.2,CA=19.05,BR=20.4,CN=15.2,AU=15.5,IN=13.9,GL=18.6); AT={}; R=2.3; EST=[]; ROT=np.eye(3); pp=ruta_(0)
    def giro(ax,a): x,y,z=ax; c,s=math.cos(a),math.sin(a); return np.array([[c+x*x*(1-c),x*y*(1-c)-z*s,x*z*(1-c)+y*s],[y*x*(1-c)+z*s,c+y*y*(1-c),y*z*(1-c)-x*s],[z*x*(1-c)-y*s,z*y*(1-c)+x*s,c+z*z*(1-c)]])
    AR2=R*R
    for i in range(int(FIN*60)+2):
        t=i/60; p=ruta_(t); d=p-pp; l=np.linalg.norm(d)
        if l>1e-6: ROT=giro(np.array([-d[1],d[0],0])/l,l/R)@ROT
        pp=p
        if t>2.2:
            for c,z in PZ.items():
                if c in AT or c=='MC': continue
                if c in FZ:
                    if t<FZ[c]: continue
                else:
                    di=math.hypot(z['hx']-p[0],z['hy']-p[1]); 
                    if not(di<R+.30*z['tam']+.2 and z['tam']<4.2*R) and not(t>20.6 and hsh(ord(c[0])*5+ord(c[1]))<(t-20.6)/.9): continue
                v=np.array([z['hx']-p[0],z['hy']-p[1],0.]); n=np.linalg.norm(v); v=v/n if n>1e-6 else np.array([1.,0,0]); v=v+np.array([0,0,.45]); v/=np.linalg.norm(v); AT[c]=(t,ROT.T@v,(z['hx'],z['hy']),R); AR2+=.085*(z['w']*z['h'])/z['k']**2
        R+=(math.sqrt(AR2)-R)*.10; EST.append((p.copy(),R,ROT.copy()))
    fx('TOONBoing_BounceCartoony_02.wav',2.2,.2); [fx('k_pepSound%d.wav'%(i%5+1),AT[c][0],.07) for i,c in enumerate(sorted(AT,key=lambda c:AT[c][0])) if i%4==0]; [fx('TOONBoing_BounceCartoony_0%d.wav'%(i%4+1),FZ[c],.18) for i,c in enumerate(FZ)]; [fx('Swoosh_0%d.wav'%(i%5+1),x,.10) for i,x in enumerate(np.arange(10,21,1.2))]; fx('impact_big',16.95,.35); fx('k_powerUp2.wav',20.8,.12)
    def zoom(t): R=EST[min(len(EST)-1,int(t*60))][1]; q=mix(150,235,ss((t-2)/8)); return q/R if t<20.8 else mix(q/R,310/R,s5((t-20.8)/.8))
    SZ=[]; z=math.log(150/2.3)
    for i in range(len(EST)): z+=(math.log(zoom(i/60))-z)*.09; SZ.append(z)
    def bmc(R): 
        n=int(2*R); return n
    def cuadro(t):
        i=min(len(EST)-1,int(t*60)); p,R,M=EST[i]; s=math.exp(SZ[i]); la=EST[min(len(EST)-1,i+14)][0]; q=p*.7+la*.3; sh=0
        for c in FZ: u=t-FZ[c]; sh+=(22 if c=='RU' else 9)*math.exp(-9*u)*math.sin(u*70) if 0<u<.6 else 0
        cam=(q[0],q[1]-40/s,s,sh,sh*.6); F=mar(cam,t); Rp=R*s; bx,by=pan(cam,*p); hop=abs(math.sin(t*6))*Rp*.10*(t>2.2 and t<20.8); L=[]; tr=[]
        for c,z_ in PZ.items():
            if c=='MC': continue
            X,Y=pan(cam,z_['hx'],z_['hy']); e=s/z_['k']; m=z_['tam']*s
            if c in AT and t>=AT[c][0]: continue
            if not(-m<X<W+m and -m<Y<H+m): continue
            d=math.hypot(X-bx,Y-by)/Rp; mi=d<3.4 and t>2.2; L.append(P(c,X+(2.5*math.sin(t*40+len(L)) if mi else 0),Y,e,.05*math.sin(t*11+len(L))*mi,0,ex='susto' if d<2.2 and t>2.2 else 'miedo' if mi else 'feliz' if c!='RU' else 'enfado',mir=mir((X,Y),(bx,by)),bo=V.boca(c,t)))
        pinta(F,L,t); caras(F,L,t,12,200); S_,cx=lienzo(); cx.save(); cx.translate(bx+Rp*.18,by+Rp*.55); cx.scale(1,.55); cx.arc(0,0,Rp*1.15,0,7); cx.restore(); cx.set_source_rgba(0,.02,.08,.42); cx.fill(); mezcla(F,S_); by-=hop
        A=[(c,)+AT[c] for c in AT if t>=AT[c][0]]; A.sort(key=lambda a:a[1]); A=A[-150:]; AT_=[]; BK=[]
        for c,t0,v,h0,Ra in A:
            w=M@v; z_=PZ[c]; u=cl((t-t0)/.35); ta=max(min(z_['tam'],Ra*1.9 if c!='RU' else Ra*2.6,R*1.3),R*.50); e=ta*s/max(z_['w'],z_['h']); k=1.02+.10*(ta/R); X,Y=bx+w[0]*Rp*k,by+w[1]*Rp*k; f=math.atan2(w[1],w[0]); g=.35+.65*abs(w[2]); 
            if u<1: X0,Y0=pan(cam,*h0); X,Y=mix(X0,X,ss(u)),mix(Y0,Y,ss(u))-60*math.sin(math.pi*u); e=mix(s/z_['k'],e,ss(u))
            q_=P(c,X,Y,e,.25*math.sin(ord(c[0])*3+f)+w[0]*.5,0,ex='mareo' if c!='RU' else 'susto',mir=(0,0),bo=V.boca(c,t),gr=cl(ta*s*.05,2,14),sx=mix(1,g,abs(w[0])),sy=mix(1,g,abs(w[1]))); (AT_ if w[2]>-.05 or u<1 else BK).append((w[2] if u>=1 else 2,q_))
        BK.sort(key=lambda a:a[0]); AT_.sort(key=lambda a:a[0]); pinta(F,[a for _,a in BK],t,espuma=0,sombra=.2); S_,cx=lienzo()
        # bola de Mónaco: mitad roja/blanca que rueda
        cx.arc(bx,by,Rp,0,7); cx.set_source_rgb(.08,.05,.10); cx.fill(); cx.arc(bx,by,Rp-5,0,7); cx.clip(); n_=M@np.array([0,-1.,0]); cx.set_source_rgb(.97,.97,.98); cx.paint(); a=math.atan2(n_[1],n_[0]); cx.save(); cx.translate(bx,by); cx.rotate(a); r_=Rp; cx.arc(0,0,r_,-math.pi/2,math.pi/2); cx.set_source_rgb(.84,.10,.16); cx.fill(); cx.save(); cx.scale(max(.001,abs(n_[2])),1); cx.arc(0,0,r_,0,7); cx.restore(); cx.set_source_rgb(*((.84,.10,.16) if n_[2]>0 else (.97,.97,.98))); cx.fill(); cx.restore(); cx.set_source(rg(bx-Rp*.35,by-Rp*.45,0,Rp*1.7,(0,1,1,1,.42),(.45,1,1,1,0),(1,0,0,.1,.55))); cx.paint(); mezcla(F,S_)
        pinta(F,[a for _,a in AT_],t,espuma=0,sombra=.32); caras(F,[a for _,a in AT_],t,14,120)
        rp=Rp*.42; f=face('MC','feliz' if t<2.2 else 'alucina' if t<20.8 else 'listo',(.3*math.sin(t*2),-.1),V.boca('MC',t),0,parp('MC',t),rp); S_,cx=lienzo(); cx.arc(bx,by-Rp*.02,rp*1.02,0,7); cx.set_source_rgba(.97,.97,.98,.96); cx.fill(); cx.arc(bx,by-Rp*.02,rp*1.02,math.pi,0); cx.close_path(); cx.set_source_rgba(.84,.10,.16,.96); cx.fill(); cx.arc(bx,by-Rp*.02,rp*1.02,0,7); cx.set_source_rgb(.08,.05,.10); cx.set_line_width(max(3,Rp*.028)); cx.stroke()
        u=t-16.95
        if 0<u<.8: aro(cx,bx,by,u/.8,800,w=34); polvo(cx,bx,by,u/.8,36,600,4)
        if t>2.4: n=min(195,sum(1 for c in AT if AT[c][0]<=t)); caja_(cx,250,200,580,190,36); letra(cx,'COUNTRIES STUCK',540,265,50,(1,.86,.35),.16); letra(cx,str(n),540,366,108,(1,1,1),.15,0,1+.08*math.sin(t*20)*(t<21))
        mezcla(F,S_); pon(F,f,bx,by,rp*2.6/f.shape[0]); 
        if t>21: S_,cx=lienzo(); [ (cx.arc(540+math.cos(k*.7+t*.5)*(420+60*(k%3)),900+math.sin(k*.7+t*.5)*(560+50*(k%4)),7+5*(k%3),0,7),cx.set_source_rgba(1,.86,.3,.6+.4*math.sin(t*5+k)),cx.fill()) for k in range(40)]; mezcla(F,S_)
        vin(F)
        if t<2.4: titulo(F,[('WHAT IF MONACO','blanco'),('STARTS ROLLING?','oro')],280,t,0,2.4,116)
        for c,n in(('CH','SWITZERLAND!'),('IT','ITALY!'),('DE','GERMANY!'),('FR','FRANCE!'),('IN','INDIA!'),('CN','CHINA!'),('RU','RUSSIA!!!'),('US','USA!')):
            if FZ[c]<=t<FZ[c]+.85: texto(F,t-FZ[c],n,540,1290,120,'rojo' if c=='RU' else 'oro',.85,-.05)
        V.sub(F,t,1580); return F
# ============================================================ 5 SALTAN TODOS
elif C=='ju':
    T=[.05,4.3,7.45,8.95,10.75,16.15,17.75,19.6,22.1]; FIN=24.4; V=Voz('ju',T); J1,A1=6.45,8.3; J2,A2=12.35,15.55; q=[c for c in sorted(PZ,key=lambda c:PZ[c]['tam']) if c not in('CA','BR','US','CN','RU','JP','KE','AU','IN','AR')]; DE={}
    r=random.Random(5); k=list(q)
    for i in range(0,len(q),9): g=q[i:i+9]; h=g[1:]+g[:1]; r.shuffle(h); DE.update(dict(zip(g,h)))
    DE.update(CA='BR',BR='CA',US='CN',CN='US',RU='AU',AU='RU',JP='KE',KE='JP',IN='AR',AR='IN'); GI={c:(hsh(ord(c[0])*3+ord(c[1])*7)*2-1)*(2.8 if c not in('CA','JP','US') else .5) for c in PZ}
    fx('Swoosh_01.wav',J1,.3); fx('impact_big',A1,.5); fx('rope_strain',8.9,.25); fx('Swoosh_05.wav',J2,.35); [fx('Swoosh_0%d.wav'%(i%5+1),J2+.5*i,.12) for i in range(1,6)]; fx('impact_big',A2,.6); [fx('TOONBoing_BounceCartoony_0%d.wav'%(i%4+1),.5+.55*i,.08) for i in range(8)]; [fx('TOONBoing_BounceCartoony_0%d.wav'%(i%4+1),A2+.1*i,.09) for i in range(6)]
    KC=[(0,(8,-36,8.6)),(4.0,(16,-34,7.4)),(6.4,(18,-33,6.4)),(7.3,(12,-50,5.0)),(8.3,(10,-36,5.6)),(9.2,(10,-34,6.0)),(12.2,(20,-34,6.6)),(13.6,(5,-52,4.4)),(15.4,(5,-36,4.8)),(17.0,(5,-34,5.4)),(17.8,(38,-1,16)),(19.3,(38,-1,17)),(20.1,(-52,10,8.2)),(21.8,(-52,10,8.8)),(22.8,(-6,-34,5.4)),(24.4,(14,-34,5.8))]
    gr_=[]; r=random.Random(2)
    for i in range(13):
        a=i/13*6.28+r.random()*.3; x,y=10,-22; L_=[(x,y)]
        for j in range(16): a+=r.uniform(-.5,.5); d=r.uniform(6,13); x+=math.cos(a)*d; y+=math.sin(a)*d; L_.append((x,y))
        gr_.append(L_)
    def grietas(cx,cam,u,al):
        for w,c in((26,(1,.45,.08,.35*al)),(15,(.03,.05,.12,.95*al)),(5,(1,.72,.2,.9*al))):
            for L_ in gr_:
                n=1+(len(L_)-1)*eo(u); q=[pan(cam,*p) for p in L_[:int(n)+1]]
                if len(q)<2: continue
                cx.move_to(*q[0]); [cx.line_to(*p) for p in q[1:]]; cx.set_line_width(w); cx.set_line_join(ca.LINE_JOIN_ROUND); cx.set_source_rgba(*c); cx.stroke()
    def cuadro(t):
        c3=pista(KC,t); u=t-A1; v=t-A2; sh=(60*math.exp(-5*u)*math.sin(u*60) if 0<u<1.2 else 0)+(85*math.exp(-4.5*v)*math.sin(v*58) if 0<v<1.4 else 0); cam=(*c3,sh*.5,sh); F=mar(cam,t); S_,cx=lienzo()
        if t>A1: grietas(cx,cam,(t-A1)/.8,1)
        for t0 in(A1,A2):
            for d in(0,.13,.26): aro(cx,W/2,H/2,(t-t0-d)/1.0,1500,w=40,ap=1.2)
        mezcla(F,S_); L=[]
        for c,q in PZ.items():
            k=hsh(ord(c[0])*7+ord(c[1])*13); x,y=q['hx'],q['hy']; a=0; h=0; sx=sy=1; e=1.; ex='feliz'
            if t<J1-.5: w=(t*1.8+k)%1; h=13*math.sin(math.pi*min(1,w/.6))*(w<.6); sy=1-.08*math.sin(w*6.28); 
            elif t<J1: w=ss((t-J1+.5)/.35); sy=1-.26*w; sx=1+.14*w; ex='listo'
            elif t<A1: w=(t-J1-.06*k)/(A1-J1-.06*k); w=cl(w); h=330*(.7+.6*k)*4*w*(1-w); e=1+h/900; ex='alucina' if w<.55 else 'susto'; a=.25*(k-.5)*math.sin(w*3.14); sy=1.1
            elif t<J2:
                z=t-A1; a=.34*(k-.5)*eo(z/.2); h=70*math.exp(-5*z)*abs(math.sin(z*11)); sy=1-.3*math.exp(-9*z)*math.cos(z*22); x+=1.6*(k-.5); y+=1.6*(hsh(k*99)-.5); ex='mareo' if z<1.6 else 'feliz'
                if t>J2-.5: w=ss((t-J2+.5)/.35); sy=1-.3*w; sx=1+.16*w; ex='listo'
            else:
                d=PZ[DE.get(c,c)]; x1,y1=d['hx'],d['hy']; w=cl((t-J2-.10*k)/(A2-J2-.10*k)); z=s5((w-.15)/.7); f=.34*(k-.5); g=math.sin(math.pi*z); cxx,cyy=10,-22; x=mix(x,x1,z); y=mix(y,y1,z); dx,dy=x-cxx,y-cyy; rt=1.9*g; x,y=cxx+math.cos(rt)*dx*(1-.35*g)-math.sin(rt)*dy*(1-.35*g),cyy+math.sin(rt)*dx*(1-.35*g)+math.cos(rt)*dy*(1-.35*g); h=(300+260*k)*4*w*(1-w); e=1+(.7+.7*k)*4*w*(1-w); a=mix(f,GI[c],z)+(6.28 if k>.5 else -6.28)*z*(c not in()); ex='susto'
                if t>A2: z=t-A2; a=GI[c]; h=90*math.exp(-4.5*z)*abs(math.sin(z*10+k)); sy=1-.32*math.exp(-9*z)*math.cos(z*22); ex='mareo' if z<1.3 else 'feliz' if k>.4 else 'duda'
            if c=='JP' and t>T[6]-.3: ex='duda'
            if c=='CA' and t>T[7]-.3: ex='triste'
            X,Y=pan(cam,x,y); L.append(P(c,X,Y,e*cam[2]/q['k'],a,h*(cam[2]/5 if t<J1-.5 else 1),ex=ex,mir=(0,-.7) if J1<t<A1 or J2<t<A2 else (0,0),bo=V.boca(c,t),sx=sx,sy=sy))
        L.sort(key=lambda p:(p.h>=8,p.h if p.h>=8 else -PZ[p.c]['a'])); pinta(F,L,t); caras(F,L,t,10,200); S_,cx=lienzo()
        for t0 in(A1,A2): polvo(cx,W/2,H/2,(t-t0)/1.1,60,1000,int(t0))
        if T[7]-.2<t<22: p=[q for q in L if q.c=='CA'][0]; [ (cx.arc(p.x-200+100*i+20*math.sin(t*3+i),p.y-120+((t*1.1+i*.37)%1)*330,9,0,7),cx.set_source_rgba(.65,.90,1,.9*(1-((t*1.1+i*.37)%1))),cx.fill()) for i in range(5)]
        if T[1]-.05<t<J1: k=0 if t<4.95 else 1 if t<5.6 else 2; letra(cx,'321'[k],540,560,330,(1,.86,.2),.16,0,1+.5*math.exp(-9*(t-(4.3,4.95,5.6)[k])))
        mezcla(F,S_); vin(F)
        if t<4.2: titulo(F,[('EVERY COUNTRY','blanco'),('JUMPS AT ONCE!','oro')],280,t,0,4.2,120)
        elif J1<=t<7.4: titulo(F,[('JUMP!','oro')],420,t,J1,7.4,260)
        elif 8.9<t<10.6: titulo(F,[('THE MAP','rojo'),('IS BROKEN!','rojo')],300,t,8.9,10.6,140)
        elif J2<=t<14.2: titulo(F,[('HIGHER!','oro')],380,t,J2,14.2,200)
        elif 16.1<t<17.5: titulo(F,[('PERFECT','blanco'),('LANDING','oro')],300,t,16.1,17.5,150)
        elif t>22.0: titulo(F,[('WHERE DID YOUR','blanco'),('COUNTRY LAND?','oro')],290,t,22.05,99,122)
        V.sub(F,t,1580); return F
if __name__=='__main__':
    m=sys.argv[1]
    if m=='f':
        import time; D=f'/dev/shm/pz_{C}'; os.makedirs(D,exist_ok=True)
        for a in sys.argv[2:]: z=time.time(); cv2.imwrite(f'{D}/{float(a):07.2f}.jpg',cuadro(float(a)),[1,88]); print(a,round(time.time()-z,2),end=' ',flush=True)
    elif m=='info': json.dump(dict(FIN=FIN,T=T,SFX=SFX),open(f'fx_{C}.json','w')); print(C,FIN,len(SFX))
    else:
        import subprocess; a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','medium','-crf','18','-maxrate','14M','-bufsize','24M','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60',o],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(cuadro(i/60).tobytes()); (i%60==0) and print(i,flush=True)
        p.stdin.close(); p.wait()
