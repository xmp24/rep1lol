"""mapa animado: satélite inclinado, territorios que se extienden, contador de años"""
import json,math,random,numpy as np,cv2
from pers import *
def _enlaza(g): globals().update({k:v for k,v in g.items() if k in('W','H','RW','RH','batalla','hay_bat','espadas','GW','GH','FPS','ESC','texto','ancho','rr','pega','cl','ss','eo','mue','rotulos','LIN','linea')})
MAPA=cv2.imread('mapa.jpg'); GEO=json.load(open('geo.json')); INF=GEO['inf']; import os as _os;
_ZP={}
class _Z:
    def __getitem__(s,k):
        q=_os.getpid(); _ZP.setdefault(q,None)
        if _ZP[q] is None: _ZP[q]=np.load('terr.npz')
        return _ZP[q][k]
    def __contains__(s,k): return k in np.load('terr.npz').files
Z=_Z(); X0,Y0,K=GEO['X0'],GEO['Y0'],GEO['K']; CW,CH=GEO['W'],GEO['H']; _T={}
def px(lo,la,O=80,A=22):
    l,p=math.radians(lo-O),math.radians(la); a=math.radians(A); k=math.sqrt(2/(1+math.sin(a)*math.sin(p)+math.cos(a)*math.cos(p)*math.cos(l))); x=6371*k*math.cos(p)*math.sin(l); y=6371*k*(math.cos(a)*math.sin(p)-math.sin(a)*math.cos(p)*math.cos(l)); return (x-X0)*K,(-y-Y0)*K
def terr(n):
    if n not in _T:
        m=cv2.copyMakeBorder(Z[n+'_m'],12,12,12,12,cv2.BORDER_CONSTANT); d=cv2.copyMakeBorder(Z[n+'_d'],12,12,12,12,cv2.BORDER_REPLICATE); e=cv2.getStructuringElement(2,(7,7)); de=cv2.subtract(m,cv2.erode(m,e)); fu=cv2.subtract(cv2.GaussianBlur(cv2.dilate(m,e),(0,0),2.2),m); lej=cv2.distanceTransform((m>127).astype(np.uint8),2,5); y,x=np.unravel_index(cv2.GaussianBlur(lej,(0,0),9).argmax(),lej.shape); ys,xs=np.where(m[::8,::8]>127); cx,cy=xs.mean()*8,ys.mean()*8; c=(x*.55+cx*.45,y*.55+cy*.45); c=c if m[int(c[1]),int(c[0])]>127 else (x,y)
        _T[n]=dict(I=np.dstack([m,d,de,fu]),x=INF[n][0]-12,y=INF[n][1]-12,c=(c[0]+INF[n][0]-12,c[1]+INF[n][1]-12),r=float(lej.max()))
    return _T[n]
def cam(e,f):
    C=e['cam']; i=max([k for k,c in enumerate(C) if c[0]<=f] or [0]); c=C[i]; w=[*px(c[1],c[2]),math.log(c[3]),c[4]]
    if i>0:
        b=C[i-1]; v=[*px(b[1],b[2]),math.log(b[3]*.94),b[4]]; d=max(24,min(42,(C[i+1][0] if i+1<len(C) else e['fin'])-c[0])); u=(f-c[0])/d; u=cl(u); u=u*u*u*(u*(u*6-15)+10); w=[x+(y-x)*u for x,y in zip(v,w)]
    q=cl((f-c[0])/max(60,(C[i+1][0] if i+1<len(C) else e['fin'])-c[0])); w[2]+=math.log(1-.06*q)
    if e['sale']=='baja':
        u=cl((f-(e['fin']-17))/27); w[2]+=math.log(1-.80*u*u*(3-2*u)); w[3]=w[3]+(.75-w[3])*u*u
    if e['sale']=='sube': u=cl((f-(e['fin']-26))/36); w[2]+=.5*u*u
    x,y,l,a=w; W_=min(math.exp(l),5300)*K; return x,y,W_,a
def homo(x,y,w,a):
    F=1150.; D=F*w/W; ca_,sa=math.cos(a),math.sin(a); return F,D,x,y,ca_,sa
def inv(h):
    F,D,x,y,c,s=h; u=UG_-W/2; v=VG_-H/2; rz=-c*F-s*v; t=D*c/-rz; return (x+t*u).astype(np.float32),(y+D*s+t*(-s*F+c*v)).astype(np.float32)
def dir_(h,X,Y):
    F,D,x,y,c,s=h; px_,py_,pz=X-x,Y-(y+D*s),-D*c; z=py_*-s+pz*-c; return (px_/z*F+W/2,(py_*c-pz*s)/z*F+H/2,z)
UG_,VG_=np.meshgrid((np.arange(640)+.5)*2,(np.arange(360)+.5)*2); UG_=UG_.astype(np.float32); VG_=VG_.astype(np.float32)
def fecha(y):
    if y<-20000: return f'{int(round((2000-y)/1000.))*1000:,}','YEARS AGO'
    y=int(round(y)); y=y if y else 1
    if y<-3000: y=int(round(y/50.)*50)
    return (f'{-y:,}' if y<-9999 else str(-y),'BC') if y<0 else (str(y),'AD' if y<1000 else '')
def anio(e,f):
    A=e['an']; i=max([k for k,a in enumerate(A) if a[0]<=f] or [0])
    if i+1>=len(A): return A[-1][1]
    (a,y),(b,z)=A[i],A[i+1]; w=max(1,b-a) if y<1000 else max(1,min(b-a,42)); return y+(z-y)*cl((f-(b-w))/w)
def contador(c,e,f):
    y=anio(e,f); n,s=fecha(y); 
    if len(set(a[1] for a in e['an']))==1 and y==1947: n,s='15 AUG 1947',''
    t=62; w=ancho('0'*len(n) if n.isdigit() else n,t)+(ancho(s,34)+16 if s else 0); w0=max(w+70,250); x=W/2-w0/2; rr(c,x,18,w0,96,24); c.set_source_rgba(.07,.05,.09,.80); c.fill()
    X=W/2-w/2; texto(c,n,X,80,t,'#ffd23a','#17131a',.08,0); 
    if s: texto(c,s,W/2+w/2,80,34,'#ffffff','#17131a',.08,1)
    c.save(); rr(c,x+14,90,w0-28,16,4); c.clip(); p=9.; q=y/10. if abs(y)<20000 else y/400.
    for i in range(-22,23): k=math.floor(q)+i; xx=W/2+(k-q)*p; c.rectangle(xx-1,92 if k%5 else 88,2,10 if k%5 else 16); c.set_source_rgba(1,1,1,.75 if k%5==0 else .4); c.fill()
    c.move_to(W/2-6,106); c.line_to(W/2+6,106); c.line_to(W/2,95); c.close_path(); c.set_source_rgb(*hx('#ff5a2e')); c.fill(); c.restore()
def curva(P,n=90):
    P=[np.array(p) for p in P]; Q=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; o=[]
    for i in range(1,len(Q)-2):
        for j in range(max(2,n//(len(P)-1))): t=j/max(2,n//(len(P)-1)); a,b,c,d=Q[i-1:i+3]; o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    o.append(P[-1]); return o
_ant={}
def mapa(e,f):
    t=f/FPS; h=homo(*cam(e,f)); gx,gy=inv(h); mx=cv2.resize(gx,(RW,RH)); my=cv2.resize(gy,(RW,RH)); fr=cv2.remap(MAPA,mx*2-.5,my*2-.5,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101); lum=None; som=e['mus']=='somber'
    ev=[x for x in e['te'] if x[0]<=f]; act=[]
    for n,x in enumerate(ev):
        k=x[1]
        if k[0]=='+': [a.__setitem__(4,x[0]+34) for a in act if a[0]==k[1:] and a[4] is None and not a[5]]; act.append([k[1:],x[2],x[3],x[0],None,False])
        elif k.startswith('rayas:'): act.append([k[6:],x[2],x[3],x[0],None,True])
        elif k.startswith('linea:'): act.append([k[6:],x[2],x[3],x[0],None,'l'])
        elif k[0]=='-': [a.__setitem__(4,x[0]) for a in act if a[0]==k[1:] and a[4] is None]
    CONT=dict(babur='akbar',magadha='maurya1',maurya1='maurya2',delhi='tughluq',bengal='raj',carnat='raj',mysore='raj',centro='raj',maratha='raj',oudh='raj',punjab='raj',sind='raj',hyder='raj',rajpu='raj')
    for a in act:
        g=[b for b in act if b[0]==CONT.get(a[0]) and b[3]>a[3]]
        if g and a[4] is None: a[4]=g[0][3]+30
    act=[a if not(a[4] is not None and a[1] and any(b[0]==a[0] and b[3]>a[3] and b[2] for b in act)) else [a[0],a[1],'',*a[3:]] for a in act]
    fs=fr.astype(np.float32); LAB=[]; RE=[]; vis_={}
    for nom,col,lab,a0,b0,ray in act:
        T=terr(nom); al=1. if b0 is None else 1-ss((f-b0)/18)
        if al<=0: continue
        S=cv2.remap(T['I'],mx-T['x']-.5,my-T['y']-.5,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0).astype(np.float32); p=eo((f-a0)/40) if a0>e['ini']+3 else 1.; fr_=np.clip((p*275-S[...,1])/12,0,1) if p<1 else 1.; m=S[...,0]/255*fr_*al
        if m.max()<.02: continue
        if lum is None: lum=.62+.75*fr.max(2).astype(np.float32)/255
        B=np.array(hx(col)[::-1],np.float32)*255
        if ray=='l': C_=B*lum[...,None]; a=m[...,None]*0; ed=S[...,2]/255*al*((np.floor((mx-my)/7)%2)==0)
        elif ray:
            q=((np.floor((mx+my)/9)%2)==0).astype(np.float32); C_=np.where(q[...,None]>0,B,np.array([245,245,245],np.float32))*lum[...,None]; a=m[...,None]*.80; ed=S[...,2]/255*fr_*al*((np.floor((mx-my)/11)%2)==0)
        else: C_=B*lum[...,None]; a=m[...,None]*.60; ed=S[...,2]/255*fr_*al
        fs=fs*(1-a)+C_*a; fu=(S[...,3]/255*al*(fr_ if p<1 else 1))[...,None]*.55; fs=fs*(1-fu); ed=ed[...,None]*.92; fs=fs*(1-ed)+np.array([250,250,255],np.float32)*ed
        if p<1: g_=(np.clip(1-np.abs(p*275-S[...,1]-6)/16,0,1)*S[...,0]/255)[...,None]*.6; fs=fs+g_*(255-fs)
        if lab: LAB.append((nom,lab,col,T,a0,al))
        elif not ray: vis_[nom]=1
    # nubes suaves
    fr=np.clip(fs,0,255).astype(np.uint8); sf,c=sup(W,H)
    for r in e['ru']:
        if f<r[0]: continue
        u=(f-r[0])/FPS
        if r[1]=='gente':
            A,B=[np.array(px(*p)) for p in r[2]]; s=random.Random(int(A[0]))
            for i in range(46):
                q=u/2.6-i*.12+s.uniform(-.1,.1); w=s.uniform(-1,1)*34; 
                if q<0: continue
                q=q%1.6
                if q>1: continue
                D=A+(B-A)*q+np.array([-(B-A)[1],(B-A)[0]])/np.linalg.norm(B-A)*w; x,y,z=dir_(h,*D); rr_=max(2.2,900/z*3.4); c.arc(x,y,rr_+1.5,0,7); c.set_source_rgba(.1,.06,.05,.8*math.sin(q*3.14)); c.fill(); c.arc(x,y,rr_,0,7); c.set_source_rgba(1,.90,.66,math.sin(q*3.14)); c.fill()
            continue
        if r[1]=='luces':
            T=terr(r[2]); s=random.Random(4); M=T['I'][...,0]; n=0
            while n<150:
                y,x=s.randrange(M.shape[0]),s.randrange(M.shape[1])
                if M[y,x]<200: continue
                n+=1; q=u/r[3]*150-n
                if q<0: continue
                X,Y,z=dir_(h,x+T['x'],y+T['y']); k=min(1,q/8); R=1100/z*(3+6*math.exp(-q*.12)); g_=ca.RadialGradient(X,Y,0,X,Y,R*2.4); g_.add_color_stop_rgba(0,1,.98,.8,k); g_.add_color_stop_rgba(.35,1,.85,.3,.8*k); g_.add_color_stop_rgba(1,1,.6,.1,0); c.arc(X,Y,R*2.4,0,7); c.set_source(g_); c.fill()
            continue
        P=[dir_(h,*p) for p in curva([px(*p) for p in r[1]])]; q=ss(u/r[3]); n=max(2,int(len(P)*q)); o=cl(1-(u-r[3]-2.6)/.5); 
        if o<=0: continue
        L_=P[:n]; 
        for w,col in((13,(.08,.05,.08,.55*o)),(7.5,(*hx(r[2]),o))):
            c.move_to(*L_[0][:2]); [c.line_to(*p[:2]) for p in L_[1:]]; c.set_line_width(w); c.set_line_cap(ca.LINE_CAP_ROUND); c.set_dash([16,15] if w<10 else [16,15],-t*46); c.set_source_rgba(*col); c.stroke()
        c.set_dash([]); a,b=L_[-1],L_[max(0,len(L_)-5)]; an=math.atan2(a[1]-b[1],a[0]-b[0])
        if len(r)>4: dib(c,r[4],30,a[0],a[1]-20-6*abs(math.sin(t*7)),1,1,.08*math.sin(t*7),EX['listo'],(.6 if a[0]>b[0] else -.6,0),0,0)
        else: c.save(); c.translate(*a[:2]); c.rotate(an); c.move_to(20,0); c.line_to(-9,-15); c.line_to(-3,0); c.line_to(-9,15); c.close_path(); c.set_source_rgba(*hx(r[2]),o); c.fill_preserve(); c.set_source_rgba(.08,.05,.08,o); c.set_line_width(3); c.stroke(); c.restore()
    for x in ev:
        if x[1]=='grieta':
            u=eo((f-x[0])/36); T=terr('aurang'); s=random.Random(3)
            for i in range(9):
                a=i*.7+.2; X,Y=T['c']; pts=[(X,Y)]
                for j in range(11): a+=s.uniform(-.45,.45); d=s.uniform(38,72); X+=d*math.cos(a); Y+=d*math.sin(a); pts.append((X,Y))
                n=max(2,int(len(pts)*u)); pts=[p for p in pts[:n] if 0<=int(p[1]-T['y'])<T['I'].shape[0] and 0<=int(p[0]-T['x'])<T['I'].shape[1] and T['I'][int(p[1]-T['y']),int(p[0]-T['x']),0]>120]
                if len(pts)<2: continue
                for w,col in((9,(1,.95,.8,.55)),(5,(.10,.05,.06,1))): c.move_to(*dir_(h,*pts[0])[:2]); [c.line_to(*dir_(h,*p)[:2]) for p in pts[1:]]; c.set_line_width(w); c.set_line_join(ca.LINE_JOIN_MITER); c.set_source_rgba(*col); c.stroke()
    L_=[]; EV=[]; PP=[]
    for p in e['pi']:
        if p[0]<=f and p[4]!='t' and p[3]: x,y,z=dir_(h,*px(p[1],p[2])); L_.append((x,y-12 if p[4]!='d' else y+38,ancho(p[3],30),62)); PP.append((x,y))
    for nom,lab,col,T,a0,al in LAB:
        u=(f-a0)/FPS-.35; k=mue(u,1.8,7) if a0>e['ini']+3 else 1
        if k<=.01: continue
        x,y,z=dir_(h,*T['c']); R=T['r']*h[0]/z; gr=cl(R*1.05,17,46) if nom!='jk' else 25; w=ancho(lab,gr); 
        if not(-60<x<W+60 and 90<y<H+40): continue
        car=not som and R>62 and nom not in('jk','pakw','pake','india','raj','bengal') ; car=car and not any(abs(a-x)<120 and -130<b-y<40 for a,b in PP); yy=y+(gr*1.25 if car else gr*.35); car=car and yy>232; x=cl(x,w/2+14,W-w/2-14); yy=cl(yy,150,(462 if hay_bat(e,f) else H-22))
        for a,b,ww,gg in L_:
            if abs(a-x)<(w+ww)/2 and abs(b-yy)<(gr+gg)*.62: yy=b+(gr+gg)*.62*(1 if yy>=b else -1)
        L_.append((x,yy,w,gr)); al>.99 and abs(k-1)<.02 and RE.append((lab,x,yy,gr)); EV.append((x,yy,w,al*min(1,k),car)); c.save(); c.translate(x,yy); c.scale(k,k); c.push_group(); 
        if car: c.save(); r_=cl(R*.62,34,78); c.translate(0,-gr*1.0-r_*.62); c.scale(r_,r_); cara(c,EX['susto' if any(v[1]=='grieta' and v[0]<=f for v in ev) else ('orgullo' if int(f//90)%2 else 'listo')],(.4*math.sin(t*.8),0),0,cl(1-abs((t%3.1)-.08)/.08),hx(col)); c.restore()
        texto(c,lab,0,0,gr,'#ffffff','#17131a',.20); c.pop_group_to_source(); c.paint_with_alpha(al); c.restore()
    for p in e['pi']:
        if f<p[0]: continue
        u=(f-p[0])/FPS; x,y,z=dir_(h,*px(p[1],p[2])); k=max(.02,mue(u,2,8)); w_=ancho(p[3],30)/2+12
        if p[4]!='t' and (x<w_ or x>W-w_ or y<158): continue
        
        if not(-40<x<W+40 and -40<y<H+40): continue
        if p[4]=='t' and e['n'] not in('m0','m2'):
            o_=cl((105-(f-p[0]))/9)
            if o_<=0: continue
            k*=.6+.4*o_
        if p[4]=='t': tt=36 if len(p[3])<16 else 31; w=ancho(p[3],tt); x=cl(x,w/2+16,W-w/2-16); c.save(); c.translate(x,cl(y,150,H-20)); c.scale(k,k); texto(c,p[3],0,0,tt,'#ffe9a8','#17131a',.20); c.restore(); continue
        g_=(t*1.1+p[1])%1
        c.arc(x,y,8+22*g_,0,7); c.set_source_rgba(1,1,1,.7*(1-g_)); c.set_line_width(3); c.stroke()
        if p[4]=='x': espadas(c,x,y-4,30*k*(1+.06*math.sin(t*6))); texto(c,p[3],x,y-40,30,'#ffffff','#17131a',.22); continue
        if p[4]=='l': G=ca.RadialGradient(x,y,0,x,y,46*k+.1); G.add_color_stop_rgba(0,1,.95,.7,.95); G.add_color_stop_rgba(1,1,.8,.3,0); c.arc(x,y,46*k+.1,0,7); c.set_source(G); c.fill()
        c.arc(x,y,8*k+.1,0,7); c.set_source_rgb(*hx('#ff4a2e' if p[4] in 'pd' else '#fff6d0')); c.fill_preserve(); c.set_source_rgb(1,1,1); c.set_line_width(3); c.stroke(); c.save(); c.translate(x,y-20); c.scale(k,k); texto(c,p[3],0,66 if p[4]=='d' else 0,30,'#ffffff','#17131a',.22); c.restore()
    # Mitti y Maina viajan de un sitio al siguiente
    i=e['i']; M_=[x for x in ESC if x['k']=='map']; n=[x['i'] for x in M_].index(i); B=np.array(px(*e['cam'][-1][1:3])); A=np.array(px(*M_[n-1]['cam'][-1][1:3])) if n else np.array(px(70,27)); D=e['fin']-e['ini']; u=ss((f-e['ini']-.35*D)/(.45*D)); d=np.linalg.norm(B-A)
    if not som and e['n']!='m18' and e['n']!='m0' and not hay_bat(e,f):
        P=A+(B-A)*u; x,y,z=dir_(h,*P); y+=46*cl(1000/z); ho=abs(math.sin(u*math.pi*max(2,round(d/170)))) if 0<u<1 else 0; y=y+26-ho*34; R=27*cl(1000/z*1.2+.25,.8,1.5)
        for a_,b_,w_,k_,c_ in EV: s_=ss((w_/2+100-abs(x-a_))/75)*ss((y-(b_-(215 if c_ else 95)))/55)*k_; y+=max(0,b_+34+R-y)*s_
        if -40<x<W+40 and 120<y<H+40: c.save(); c.translate(x,y+R); c.scale(1,.35); c.arc(0,0,R*.9,0,7); c.restore(); c.set_source_rgba(0,0,0,.35); c.fill(); dib(c,'mi',R,x,y,1,1,(B[0]-A[0])/40*u if 0<u<1 else 0,EX['feliz'],(.5 if B[0]>A[0] else -.5,0),0,cl(1-abs((t%3.7)-.08)/.08)); maina(c,x-R*1.9+6*math.sin(t*2),y-R*2.0+5*math.sin(t*2.7),R*.62,0,EX['feliz'],(1 if B[0]>=A[0] else -1,0),0,0,t,1)
    [texto(c,l_,x_,y_,g_,'#ffffff','#17131a',.20) for l_,x_,y_,g_ in RE]
    batalla(c,e,f); contador(c,e,f); pega(fr,sf)
    if e['sale']=='baja': 
        u=cl((f-(e['fin']-9))/9)
        if u: fr=cv2.addWeighted(fr,1-.30*u,np.full_like(fr,255),.30*u,0)
    if e['sale']=='sube':
        u=cl((f-(e['fin']-20))/20); fr=(fr*(1-u)).astype(np.uint8) if u else fr
    return fr
