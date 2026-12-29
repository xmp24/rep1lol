import os,sys,random
from mo import *
import json as _j
_P=_j.load(open('pzh.json'))
for c,i in _P.items():
    a=cv2.imread(f'pzh/{c}.png',-1); m=[a]
    while min(m[-1].shape[:2])>14 and max(m[-1].shape[:2])>40: q=m[-1]; m.append(cv2.resize(q,((q.shape[1]+1)//2,(q.shape[0]+1)//2),interpolation=cv2.INTER_AREA))
    IMG[c]=m; s=a[a[...,3]>200][:,:3]; TONO[c]=s.mean(0); PZ[c]=dict(i,hx=0,hy=0,tam=max(i['w'],i['h']))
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

OFF=5.72; T=[-9.,OFF+.05,OFF+1.75,12.6,15.25,19.45,22.45,24.75,26.3]; FIN=27.9
ORD=sorted('VA MC SM MT SG LU QA CY IL NL CH DK PT IE GR GB NZ IT PH PL DE JP SE ES TH FR TR EG CO ZA MX ID SA AR IN AU BR US CN CA RU'.split(),key=lambda c:PZ[c]['a']); N=len(ORD); aV=PZ['VA']['a']; S=[]; X=[]; x=0
for i,c in enumerate(ORD):
    s=60*(PZ[c]['a']/aV)**.228; q=PZ[c]; e=s/math.sqrt(q['w']*q['h']); w,h=q['w']*e,q['h']*e; r=w>h; w,h=(h,w) if r else (w,h); S.append((e,w,h,s,r))
    if i: x+=.42*S[i-1][1]+.42*w+.16*S[i-1][2]
    X.append(x)
dt=[mix(.46,.225,ss(i/7)) if i<7 else mix(.225,.55,ss((i-29)/7)) for i in range(N-1)]; k=(19.0-5.35)/sum(dt); TF=[5.35]
for d in dt: TF.append(TF[-1]+d*k)
TF[-1]=23.45; T+=[0]*5
for i_,c_ in((3,'IT'),(4,'ES'),(9,'FR'),(10,'AU'),(11,'US'),(12,'CN'),(13,'CA')): T[i_]=TF[ORD.index(c_)]+.06
T[4]=max(T[4],T[3]+.75); T[9]=T[12]=-99.; T[11]=TF[ORD.index('US')]+.06; T[13]=max(TF[ORD.index('CA')]+.06,T[11]+1.02); T[5]=max(T[5],T[13]+.78); V=Voz('do',T); print([(ORD[i],round(TF[i],2)) for i in range(N)],T,file=sys.stderr)
def th(i,t):
    if i==N-1:
        u=t-TF[-2]-dt[-1]*k; w=rad(5.5)*math.exp(-1.7*max(0,u))*math.sin(max(0,u)*6.5) if u>0 and t<TF[-1] else 0; u=(t-TF[-1])/1.05; return w+rad(83)*(ei(u)**.8 if u<1 else 1-.05*math.exp(-6*(u-1))*abs(math.sin((u-1)*14))) if u>0 else w
    D=max(.34,dt[i]*k*1.55); u=(t-TF[i])/D; f=rad(66+9*hsh(i)); return 0 if u<=0 else f*(u**2.1) if u<1 else f*(1-.07*math.exp(-5*(u-1))*abs(math.sin((u-1)*9)))
# la cámara va clavada a la ficha que está cayendo: su centro real, ficha a ficha
def centro(i,t): e,w,h,s,ro=S[i]; a=th(i,t); return X[i]+.34*w+math.sin(a)*.5*h-math.cos(a)*.34*w
KT=[]
for i in range(N-1): D=max(.34,dt[i]*k*1.55); tc=TF[i]+D*.68; KT.append((tc,centro(i,tc),math.log(640/S[i][2])))
KT.append((TF[-2]+dt[-1]*k*1.8,X[-1]-.2*S[-1][2],math.log(640/S[-1][2]))); a_=[q[0] for q in KT]; tt=np.arange(int(FIN*60)+2)/60; gx=np.interp(tt,a_,[q[1] for q in KT]); gz=np.interp(tt,a_,[q[2] for q in KT]); kk=np.exp(-np.arange(-15,16)**2/2/4.**2); kk/=kk.sum(); k2=np.exp(-np.arange(-40,41)**2/2/13.**2); k2/=k2.sum(); gx=np.convolve(np.pad(gx,15,'edge'),kk,'valid'); gz=np.convolve(np.pad(gz,40,'edge'),k2,'valid'); TR_=np.stack([gx,gz],1)
HOR=1010
def _fbm(w,h,ks,sd):
    r=np.random.RandomState(sd); a=np.zeros((h,w),np.float32)
    for k,g in ks: q=r.rand(max(2,int(k*h/w)),k).astype(np.float32); q=np.tile(q,(3,3)); q=cv2.resize(q,(3*w,3*h),interpolation=cv2.INTER_CUBIC)[h:2*h,w:2*w]; a+=q*g
    return (a-a.min())/(a.max()-a.min())
SOL=(760,520)
def _cielo():
    w=2048; g=np.linspace(0,1,HOR)[:,None]; K=[(0,(150,74,22)),(.45,(214,140,54)),(.8,(246,206,150)),(1,(244,218,176))]; C=np.stack([np.interp(g[:,0],[a for a,_ in K],[c[i] for _,c in K]) for i in range(3)],-1).astype(np.float32); C=np.repeat(C[:,None],w,1)
    n=_fbm(w,HOR,[(4,1.),(8,.62),(18,.30),(38,.15),(80,.07),(160,.03)],21); d=np.clip((n-(.66-.20*g))/.16,0,1); d=d*d*(3-2*d); M=np.float32([[1,0,18],[0,1,-44]]); l=cv2.warpAffine(cv2.GaussianBlur(d,(0,0),22),M,(w,HOR),borderMode=cv2.BORDER_WRAP); li=np.clip(.93+.30*(d-l)+.06*(n-.6),.80,1.05)[...,None]; col=np.array([255,250,246.])*li*np.array([1.,.985,.97]); col=col+np.clip(.95-li,0,.2)*np.array([90,20,-10.]); a=(d*.93*(1-.35*g))[...,None]; return np.clip(C*(1-a)+col*a,0,255).astype(np.uint8)
def _olas(sd,ks,n=1024):
    h=_fbm(n,n,ks,sd); h=1-np.abs(2*h-1); h=cv2.GaussianBlur(h,(0,0),1.2); p=np.pad(h,1,'wrap'); return np.dstack([(p[1:-1,2:]-p[1:-1,:-2])*n/40,(p[2:,1:-1]-p[:-2,1:-1])*n/40,h]).astype(np.float32)
CI=_cielo(); O1=_olas(4,[(7,1.),(15,.6),(33,.35),(70,.2),(140,.1)]); O2=_olas(9,[(11,1.),(24,.6),(52,.4),(110,.2)]); O1[...,:2]/=O1[...,:2].std(); O2[...,:2]/=O2[...,:2].std()
_yy,_xx=np.mgrid[HOR:H,0:W].astype(np.float32); _d=(_yy-HOR+3)/(H-HOR); _dg=(1390-HOR)/(H-HOR); _z=_dg/_d; _lej=np.clip((_d-.0)/.42,0,1)[...,None]
_so=np.exp(-((_xx-SOL[0])/(70+430*_d))**2)
_CX=None
def despl(t):
    global _CX
    if _CX is None: q=[camd(OFF+i/60) for i in range(int(22.2*60))]; d=[0.]+[(b[0]-a[0])*(a[1]*b[1])**.5 for a,b in zip(q,q[1:])]; _CX=np.cumsum(d)
    return float(np.interp((t-OFF)*60,np.arange(len(_CX)),_CX))
NOR=None
def tile(a,x,y): return cv2.remap(a,np.mod(x,1024).astype(np.float32),np.mod(y,1024).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def fondo(cxw,s,t):
    global NOR
    px=despl(t); F=np.empty((H,W,3),np.uint8); x0=(px*.035+t*7+300)%2048; i=int(x0); ix=(np.arange(W)+i)%2048; F[:HOR]=CI[:,ix]; gl=np.exp(-(((np.arange(W)-SOL[0])/330.)**2)[None]-(((np.arange(HOR)-SOL[1])/300.)**2)[:,None]).astype(np.float32); S=F[:HOR].astype(np.float32); S+=gl[...,None]*np.array([42,66,84.],np.float32); F[:HOR]=np.clip(S,0,255)
    u=(_xx-W/2)*_z+px; v=_z*760.
    a=tile(O1,u*.62+t*26,v*1.25+t*34); b=tile(O2,u*1.5-t*38,v*2.9+t*52); f=np.clip(_d*3.2,.10,1)[...,None]; n=(a[...,:2]*.62+b[...,:2]*.46)*f; NOR=n
    h=np.clip(.5+.17*n[...,1]+.05*n[...,0],0,1)[...,None]; deep=np.array([104,50,6.],np.float32); mid=np.array([196,124,22.],np.float32); C=deep+(mid-deep)*(h*.95+.12*_lej); ry=np.clip(HOR-6-(_yy-HOR)*.9-n[...,1]*46,0,HOR-1); rx=np.mod(_xx+x0+n[...,0]*34,2048); R=cv2.remap(cv2.GaussianBlur(CI,(0,0),5),rx.astype(np.float32),ry.astype(np.float32),cv2.INTER_LINEAR).astype(np.float32); fr=(np.clip(.78-.62*_d**.55-.075*n[...,1],.10,.92))[...,None]; C=C*(1-fr)+R*fr
    sp=np.clip(n[...,1]*.55+n[...,0]*.25-1.12,0,1)*(.35+1.5*_so)*np.clip(_d*7,.2,1); C+=sp[...,None]*np.array([215,240,255.],np.float32)*1.15
    es=np.clip((a[...,2]*.6+b[...,2]*.4-.86)*9,0,1)*np.clip(_d*1.6,0,1)*.42; C=C*(1-es[...,None])+np.array([255,250,238.],np.float32)*es[...,None]
    k=np.exp(-(_yy-HOR)/26.)[...,None]*.75; C=C*(1-k)+np.array([240,214,174.],np.float32)*k; F[HOR:]=np.clip(C,0,255); return F
def monta(F,L,SB,t,z,cxw,GY,sh):
    A=F.copy(); pinta(A,L,t,sombra=0,espuma=0); caras(A,L,t,10,230)
    y0=GY; n=H-y0; D=cv2.absdiff(A,F); m=(np.max(D,2)>7).astype(np.uint8)*255; m=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)),(0,0),1.3)
    NN=NOR[y0-HOR:]; yy,xx=np.mgrid[0:n,0:W].astype(np.float32); my=np.clip(y0+4-yy*1.12-NN[...,1]*(2+yy*.030),0,H-1); mx=np.clip(xx+NN[...,0]*(2.5+yy*.034),0,W-1); rf=cv2.remap(A,mx,my,cv2.INTER_LINEAR).astype(np.float32); rm=cv2.remap(m,mx,my,cv2.INTER_LINEAR).astype(np.float32)/255; rm=cv2.GaussianBlur(rm,(0,0),2)*(.62*np.exp(-yy/330.)+.04); rf=rf*np.array([.86,.80,.70],np.float32)+np.array([30,14,2.],np.float32); B=F.copy(); B[y0:]=np.clip(B[y0:]*(1-rm[...,None])+rf*rm[...,None],0,255)
    S_,cx=lienzo()
    for X_,w_,k_ in SB:
        for q,al in((1.0,.20),(.72,.24)): cx.save(); cx.translate(X_+w_*.05,GY+7+sh); cx.scale(w_*.66*q+4,w_*.075*q+4); cx.arc(0,0,1,0,7); cx.restore(); cx.set_source_rgba(0,.05,.14,al*(.35+.65*k_)); cx.fill()
    mezcla(B,S_)
    # espuma donde tocan el agua
    S_,cx=lienzo(); cx.set_line_cap(ca.LINE_CAP_ROUND)
    for j,(X_,w_,k_) in enumerate(SB):
        r=w_*.60+8
        if r<9: continue
        for q in range(2):
            u=(t*.55+q/2+j*.17)%1; cx.save(); cx.translate(X_,GY+9+sh); cx.scale(1,.15); cx.arc(0,0,r*(1.+.55*u),0,7); cx.restore(); cx.set_source_rgba(1,1,1,.34*(1-u)*min(1,u*5)); cx.set_line_width(cl(w_*.022,2,6)*(1-.5*u)); cx.stroke()
    mezcla(B,S_); a=(m.astype(np.float32)/255)[...,None]; F=np.clip(B*(1-a)+A*a,0,255).astype(np.uint8)
    # salpicaduras, espuma y chispas al caer
    S_,cx=lienzo(); tt=[(i,TF[i]+max(.34,dt[i]*k*1.55)*.96,X[i]+S[i][2]*.80,S[i][3]*z,X[i]+S[i][2]*.2) for i in range(N-1)]+[(N-1,TF[-1]+1.03,X[-1]+S[-1][2]*.62,S[-1][3]*z*1.5,X[-1]+S[-1][2]*.1)]
    for i,t0,xw,q,xi in tt:
        u=t-t0; r=cl(q,24,620); x=(xw-cxw)*z+W/2; xm=(xi-cxw)*z+W/2; T_=.62+.25*(i==N-1)
        if not 0<u<1.1 or x<-500 or x>W+500: continue
        for e in(0,.10,.2):
            v=(u-e)/.8
            if 0<v<1: cx.save(); cx.translate((x+xm)/2,GY+12+sh*.3); cx.scale(1,.17); cx.arc(0,0,r*(.5+.9*eo(v)),0,7); cx.restore(); cx.set_source_rgba(1,1,1,.52*(1-v)**1.4); cx.set_line_width(cl(r*.040,2,14)*(1-v)+1); cx.stroke()
        v=u/T_
        if v<1:
            for j in range(46 if i<N-1 else 130):
                g=hsh(j*3+i*11); f=hsh(j*7+i*5); d0=.12*hsh(j*17+i); w0=(u-d0)/(T_*(.55+.45*g))
                if not 0<w0<1: continue
                b_=mix(xm,x,hsh(j+i*3)); hh=r*(.16+.95*g*g); X_=b_+(f-.5)*r*1.1*w0; Y_=GY+8-4*hh*w0*(1-w0); s=cl(r*.021,2.2,11)*(.35+1.2*hsh(j*13+i))*(1-.5*w0); an=math.atan2(-4*hh*(1-2*w0),(f-.5)*r*1.1+1e-3); cx.save(); cx.translate(X_,Y_); cx.rotate(an); cx.scale(1+1.3*abs(1-2*w0),1); cx.arc(0,0,s,0,7); cx.restore(); cx.set_source_rgba(.93,.985,1,.95 if j%3 else .70); cx.fill()
            for j in range(9): # velo de espuma
                w0=u/(T_*.8)
                if w0<1: b_=mix(xm,x,(j+.5)/9); s=r*(.05+.07*hsh(j*5+i))*(.5+eo(w0)); yq=GY+4-r*.30*math.sin(math.pi*w0)*(.5+hsh(j*3+i)); cx.arc(b_,yq,s,0,7); cx.set_source(rg(b_,yq,0,s,(0,1,1,1,.55*(1-w0)),(1,1,1,1,0))); cx.fill()
    for i in range(N-1): # chispas del golpe contra la siguiente
        u=(t-TF[i+1])/.34; e,w,h,s_,ro=S[i+1]; x=(X[i+1]-.40*w-cxw)*z+W/2; y=GY-h*z*.62
        if i==N-2: u=9
        if 0<u<1 and -60<x<W+60:
            r=cl(s_*z*.34,16,190)
            for j in range(11): a=j*.571+hsh(i)*6; r0=r*(.25+.75*eo(u)); r1=r0+r*.42*(1-u); cx.move_to(x+math.cos(a)*r0,y+math.sin(a)*r0); cx.line_to(x+math.cos(a)*r1,y+math.sin(a)*r1); cx.set_source_rgba(1,.90 if j%2 else .72,.35 if j%2 else .1,1-u*u); cx.set_line_width(cl(r*.075,3,12)*(1-u)+1); cx.stroke()
            cx.arc(x,y,r*.55*(1-u),0,7); cx.set_source(rg(x,y,0,r*.55*(1-u)+1,(0,1,1,.85,.9),(1,1,.8,.3,0))); cx.fill()
    mezcla(F,S_); return F
def luces(F,t):
    q=cv2.resize(F,(W//6,H//6),interpolation=cv2.INTER_AREA); b=cv2.subtract(q,np.full_like(q,196)); b=cv2.GaussianBlur(b,(0,0),7); F[:]=cv2.add(F,cv2.convertScaleAbs(cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR),alpha=.85)); L_=F.astype(np.int16); g=cv2.cvtColor(F,cv2.COLOR_BGR2GRAY)[...,None].astype(np.int16); F[:]=np.clip(g+((L_-g)*37>>5),0,255)
AGUA=[]

def grosor(b,g,c):
    g=int(cl(round(g),1,60)); q=cv2.copyMakeBorder(b,0,g,0,0,cv2.BORDER_CONSTANT,value=0); e=cv2.dilate(q,np.ones((g+1,1),np.uint8),anchor=(0,g)); f=cv2.convertScaleAbs(e[...,:3],alpha=.50); return cv2.merge([f[...,0],f[...,1],f[...,2],e[...,3]])
import mo as _mo; _mo.grosor=grosor

KZ=[(0,0.),(.35,0.),(2.0,1.),(5.2,1.)]
def camd(t):
    q=min(len(TR_)-1,max(0,t*60)); i=int(q); j=min(len(TR_)-1,i+1); x=mix(TR_[i][0],TR_[j][0],q-i); z=math.exp(mix(TR_[i][1],TR_[j][1],q-i))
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
fx('impact_punch',OFF+.12,.3); fx('Swoosh_02.wav',OFF,.25)
def cuadro(t):
    cxw,z=camd(t); sh=0
    for i in range(8,N-1): u=t-TF[i]-dt[i]*k*1.5; sh+=(4+16*i/N)*math.exp(-9*u)*math.sin(u*70) if 0<u<.6 else 0
    u=t-TF[-1]-1.03; sh+=46*math.exp(-5*u)*math.sin(u*60) if u>0 else 0; F=fondo(cxw,z,t); GY=1390; L=[]; SB=[]
    for i in range(N-1,-1,-1):
        e,w,h,s,ro=S[i]; X_=(X[i]-cxw)*z+W/2
        if X_<-w*z*2-h*z-300 or X_>W+w*z+300 or s*z<5: continue
        a=th(i,t); px,py=.34*w,.5*h; ca_,sa=math.cos(a),math.sin(a); dx,dy=-px,-py; cx_,cy_=X_+px*z+(ca_*dx-sa*dy)*z,GY+(sa*dx+ca_*dy)*z+sh; falls=a>.02; ex='susto' if falls and a<rad(60) else 'mareo' if falls else ('miedo' if i<N-1 and t>TF[max(0,i-3)]-.2 else 'feliz'); b0=-math.pi/2 if ro else 0.
        if i==N-1: ex='listo' if t<TF[-1] and not .1<t-TF[-2]-dt[-1]*k<2 else 'meh' if t<TF[-1] else 'susto' if t<TF[-1]+1 else 'mareo'
        if i==0 and t<5.35: ex='listo'
        c=ORD[i]; wob=.035*math.sin(t*9+i)*(0 if falls or i==N-1 else 1)*(1 if t>TF[max(0,i-3)]-.2 else .4); SB.append((X_,w*z,1-cl(a*1.5))); L.append(P(c,cx_,cy_,e*z,b0+a+wob*.6,0,ex=ex,mir=(-.9,-.1) if not falls else (.3,.2),bo=V.boca(c,t),gr=cl(s*z*.045,3,34),fa=mix(wob*.6,(b0+a) if ro else a*.75,ss(a/rad(70)))))
    if t<5.7: # el Vaticano empuja
        q=[p for p in L if p.c=='VA']
        for p in q: p.x+=-26*abs(math.sin(t*5))*(t>2.2)
    if t>20.4: # Vaticano sobre Canadá, junto a Rusia
        v=X[-1]-S[-1][1]*.5-S[-1][1]*.35; j=abs(math.sin((t-20.4)*7))*(t<22.3 or t>24.6); es=t>T[6]+.62; VH=S[-1][2]*.115; q=P('VA',(v-cxw)*z+W/2+(VH*.3*z if es and t<T[6]+.9 else 0),GY-VH*z*.5-S[-1][2]*.0*z+sh-VH*.5*z*j-VH*.55*z,VH/PZ['VA']['h']*z,-.12*math.sin(t*3),0,ex='sorpresa' if t<T[6]+.6 and t>T[6] else 'enfado' if es and t<T[6]+1 else 'feliz',mir=(.9,-.2),bo=V.boca('VA',t),gr=9); uh=s5((t-24.85)/.75); hx=X[-1]+S[-1][2]*.44; q.x=mix(q.x,(hx-cxw)*z+W/2,uh); q.y=mix(q.y,GY-S[-1][1]*.66*z-VH*z*.5-VH*.45*z*abs(math.sin((t-24.6)*7))*(uh>.98),uh)-VH*2.2*z*math.sin(math.pi*uh); q.s*=1+.75*uh; L.append(q)
    F=monta(F,L,SB,t,z,cxw,GY,sh)
    S_,cx=lienzo()
    if T[6]+.6<t<T[6]+1.1:
        q=L[-1]; u=(t-T[6]-.6)/.5
        for i in range(26): a=(hsh(i)-.5)*.7-.15; d=(100+520*hsh(i*3))*eo(u); cx.arc(q.x+70+math.cos(a)*d,q.y-20+math.sin(a)*d,(9+16*hsh(i*5))*(1-u),0,7); cx.set_source_rgba(.85,.97,1,.9); cx.fill()
    mezcla(F,S_); luces(F,t); vin(F)
    if t<OFF+1.7: titulo(F,[('CAN THE VATICAN','blanco'),('KNOCK DOWN','oro'),('RUSSIA?','oro')],250,t-OFF,0,1.7,116)
    elif t<19.2:
        i=max([0]+[j for j in range(N-1) if TF[j]+max(.34,dt[j]*k*1.55)*.30<=t]); i-=1; n=PZ[ORD[i+1]]['n'].upper().replace('UNITED STATES OF AMERICA','USA').replace("PEOPLE'S REPUBLIC OF ",''); a_=PZ[ORD[i+1]]['a']; S_,cx=lienzo(); caja_(cx,150,250,780,190,36); u=t-TF[i+1]-.12; letra(cx,n,540,345,min(84,84*700/ancho(n,84)),(1,.86,.25),.16,0,1+.12*math.exp(-9*u)); letra(cx,f'{i+2} DOWN',540,418,48,(1,1,1),.16); mezcla(F,S_)
    elif t<22.2: titulo(F,[('RUSSIA','rojo'),('IS TOO BIG','blanco')],300,t,19.6,22.1,130)
    elif t>T[7]: titulo(F,[('THE VATICAN','oro'),('WINS!','oro')],300,t,T[7],99,122)
    V.sub(F,t,1600); return F
# arranca ya con el Vaticano cayendo: se corta la presentación
_c0=cuadro; cuadro=lambda t:_c0(t+OFF); FIN=21.8; TX=[round(x-OFF,3) for x in T]; SFX=[(n,round(x-OFF,3),g) for n,x,g in SFX if x>=OFF-.01]+AGUA
if __name__=='__main__':
    m=sys.argv[1]
    if m=='f':
        import time; D=f'/dev/shm/pz_{C}'; os.makedirs(D,exist_ok=True)
        for a in sys.argv[2:]: z=time.time(); cv2.imwrite(f'{D}/{float(a):07.2f}.jpg',cuadro(float(a)),[1,88]); print(a,round(time.time()-z,2),end=' ',flush=True)
    elif m=='info': json.dump(dict(FIN=FIN,T=globals().get('TX',T),SFX=SFX),open(f'fx_{C}.json','w')); print(C,FIN,len(SFX))
    else:
        import subprocess; a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','medium','-crf','18','-maxrate','14M','-bufsize','24M','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60',o],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(cuadro(i/60).tobytes()); (i%60==0) and print(i,flush=True)
        p.stdin.close(); p.wait()
