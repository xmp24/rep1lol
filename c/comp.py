"""comp.py f0 f1 salida.mp4 [AS=carpeta]   |   comp.py hoja salida.jpg f f f…  (prueba)"""
import os,sys,json,math,random,subprocess,functools,cv2,numpy as np,cairocffi as ca
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); os.chdir(os.path.dirname(os.path.abspath(__file__)))
from pers import *
from cara_mapa import *
AS=os.environ.get('AS','../as/s'); W,H=1280,720; RW,RH=2560,1440; GW,GH=1280,720; MG=.86; FPS=30
PL=json.load(open('plan.json')); ESC=PL['esc']; LIN=PL['lin']; ENV=PL['env']; N=PL['N']
cl=lambda x,a=0.,b=1.:min(b,max(a,x)); ss=lambda x:(lambda x:x*x*(3-2*x))(cl(x)); eo=lambda x:1-(1-cl(x))**3
def mue(x,f=2.2,k=6): return 0 if x<=0 else 1-math.exp(-k*x)*math.cos(2*math.pi*f*x)
FF=ca.ToyFontFace
def fuente(c,s): c.set_font_face(LIL); c.set_font_size(s)
subprocess.run('mkdir -p ~/.fonts && cp -n lilita.ttf ~/.fonts/ && fc-cache -f ~/.fonts',shell=True); LIL=ca.ToyFontFace('Lilita One')
def rr(c,x,y,w,h,r): c.new_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def texto(c,s,x,y,t,col='#ffffff',borde='#17131a',lw=.17,ali=.5):
    fuente(c,t); e=c.text_extents(s); X=x-e[2]*ali-e[0]; c.move_to(X,y); c.text_path(s); c.set_line_join(ca.LINE_JOIN_ROUND); c.set_source_rgb(*hx(borde)); c.set_line_width(t*lw); c.stroke_preserve(); c.set_source_rgb(*hx(col)); c.fill(); return e[2]
def ancho(s,t): c=ca.Context(ca.ImageSurface(ca.FORMAT_A8,1,1)); fuente(c,t); return c.text_extents(s)[2]
def pega(fr,sf,x0=0,y0=0,al=1.,vis=None,luz=None):
    a=npa(sf); h,w=a.shape[:2]; x0*=2; y0*=2; X0,Y0=max(0,x0),max(0,y0); X1,Y1=min(RW,x0+w),min(RH,y0+h)
    if X1<=X0 or Y1<=Y0: return
    a=a[Y0-y0:Y1-y0,X0-x0:X1-x0]; ys=np.flatnonzero(a[...,3].any(1)); 
    if not len(ys): return
    a=a[ys[0]:ys[-1]+1].astype(np.float32); Y0,Y1=Y0+ys[0],Y0+ys[-1]+1; q=fr[Y0:Y1,X0:X1]; k=al if vis is None else al*vis[Y0:Y1,X0:X1,None]; b=a[...,:3]
    if luz is not None: b=b*luz
    A=a[...,3:4]*(1/255.); q[:]=np.clip(q*(1-A*k)+b*k,0,255).astype(np.uint8)
# ---------- fuentes 3D
FUEGO=('camp','cave','fort','court','village','stars','office:night')
def fuego(im,z,key):
    if not key.startswith(FUEGO): return im
    P_=im.shape[0]>1500; ct=key.startswith('court'); e=im.shape[0]/846; Zb=cv2.resize(z,im.shape[1::-1],interpolation=cv2.INTER_NEAREST); b,g,r=[im[...,i].astype(np.int16) for i in range(3)]; m=((r>244)&(g>195)&(b>165)&(r-g>(3 if ct else 8))&(r-b>(7 if ct else 14))&(Zb<(16 if P_ else 42))).astype(np.uint8); m[:int(im.shape[0]*(.45 if ct else 0))]=0; m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); n,lb,st,_=cv2.connectedComponentsWithStats(m)
    im=im.astype(np.float32); gl=np.zeros(m.shape,np.float32)
    for i in range(1,n):
        x,y,w,h,a=st[i]
        if a<(88 if P_ else 24) or h<w*.9 or h<(14 if P_ else 6) or a<.42*w*h: continue
        q=(lb[y:y+h,x:x+w]==i).astype(np.uint8); kk=max(9,w//3)|1; qq=cv2.copyMakeBorder(q,kk,kk,kk,kk,cv2.BORDER_CONSTANT); q=cv2.dilate(cv2.morphologyEx(qq,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(kk,kk)))[kk:-kk,kk:-kk],np.ones((5,5)))>0; v=np.linspace(0,1,h)[:,None]*np.ones((1,w)); col=np.stack([30+60*v,120+105*v,250+5*v],-1); im[y:y+h,x:x+w][q]=col[q]; gl[y:y+h,x:x+w]=np.maximum(gl[y:y+h,x:x+w],q)
    if gl.max()>0: k=cv2.GaussianBlur(cv2.resize(gl,None,fx=.25,fy=.25,interpolation=3),(0,0),7*e); k=cv2.resize(k,im.shape[1::-1]); im+=k[...,None]*np.array([20,90,190],np.float32)*1.3
    return np.clip(im,0,255).astype(np.uint8)
@functools.lru_cache(10)
def placa(key,cam):
    import glob as gl_; f=key.replace(':','_'); J={}; [J.update(json.load(open(q))) for q in gl_.glob(f'{AS}/{f}.j*')]; assert cam in J or 'W' in J,(key,cam); cam=cam if cam in J else 'W'; im=cv2.imread(f'{AS}/{f}_{cam}.jpg'); z=np.load(f'{AS}/{f}_{cam}.npz')['z'].astype(np.float32); j=J[cam]; im=fuego(im,z,key); return im,z,np.array(j['p'],float),mira_(j['p'],j['o']),j['l']
def mira_(p,o):
    f=np.array(o,float)-np.array(p,float); f/=np.linalg.norm(f); r=np.cross(f,[0,0,1]); r/=np.linalg.norm(r); return np.stack([r,-np.cross(r,f),f])   # filas: derecha, abajo, delante
UG,VG=np.meshgrid((np.arange(GW)+.5)*W/GW,(np.arange(GH)+.5)*H/GH); UG=UG.astype(np.float32); VG=VG.astype(np.float32)
AGUA=dict(river=(-.42,3,99,1.),port=(-.55,-20,130,1.2),sea=(-1.9,-20,130,1.5),beach=(-.16,6.4,150,1.1),rocket=(-.5,32,170,1.),taj=(.06,1.8,27,.5))
class Cam: pass
@functools.lru_cache(6)
def clave(nm,k):
    im=cv2.imread(f'{AS}/{nm}_{k:04d}.jpg'); z=np.load(f'{AS}/{nm}_{k:04d}.npz'); im=im if im.shape[1]==RW else cv2.resize(im,(RW,RH),interpolation=cv2.INTER_CUBIC); zz=z['z'].astype(np.float32); zz=zz if zz.shape==(GH,GW) else cv2.resize(zz,(GW,GH),interpolation=cv2.INTER_NEAREST)
    im=fuego(im,zz,nm.replace('_',':')); return im,zz
@functools.lru_cache(6)
def limpio(nm,k):
    # 0 en el fondo pegado a una silueta (ahí la imagen lleva color del objeto y dejaría un halo)
    z=clave(nm,k)[1]; e=z>1.05*cv2.erode(z,np.ones((7,7),np.uint8)); return 1-cv2.dilate(e.astype(np.uint8),np.ones((3,3),np.uint8)).astype(np.float32)*.995
@functools.lru_cache(8)
def camv(nm): return json.load(open(f'{AS}/{nm}_cam.js'))
def _cv(nm,g):
    J=camv(nm); i=min(int(g),len(J)-1); a,b=J[i],J[min(i+1,len(J)-1)]; u=g-int(g); r_=np.array(a['r'])*(1-u)+np.array(b['r'])*u; r_/=np.linalg.norm(r_,axis=0); return np.array(a['p'])*(1-u)+np.array(b['p'])*u,np.stack([r_[:,0],-r_[:,1],-r_[:,2]]),(a['l']*(1-u)+b['l']*u)/36*W
def _rep(nm,k,D):
    # lleva el fotograma clave k a la cámara D usando su profundidad; devuelve imagen, profundidad y confianza
    im,zs_=clave(nm,k); p,R,fx=_cv(nm,k); dx=(UG-W/2)/D.fx; dy=(VG-H/2)/D.fx; Q_=(R@D.R.T).astype(np.float32); o=(R@(D.p-p)).astype(np.float32); a_=[Q_[j,0]*dx+Q_[j,1]*dy+Q_[j,2] for j in range(3)]; best=None
    for ini_ in(0,1):
        Zp=zs_.copy() if not ini_ else cv2.erode(zs_,np.ones((25,25),np.uint8))
        for _ in range(8):
            v2=np.maximum(a_[2]*Zp+o[2],.05); sx=(a_[0]*Zp+o[0])/v2*fx+W/2; sy=(a_[1]*Zp+o[1])/v2*fx+H/2; zz=cv2.remap(zs_,sx*GW/W-.5,sy*GH/H-.5,cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE); dz=zz-v2; Zp=np.clip(Zp+dz,.1,600)
        er=np.abs(dz)/np.maximum(v2,.3); fu=np.maximum(0,np.maximum(np.maximum(-sx,sx-W),np.maximum(-sy,sy-H))); er=er+fu*.05
        if best is None: best=[sx,sy,Zp,er]
        else:
            m=((best[3]>.03)&(er<best[3]))|((er<.03)&(Zp<best[2]*.97)); best=[np.where(m,x,y) for x,y in zip((sx,sy,Zp,er),best)]
    sx,sy,Zp,er=[x.astype(np.float32) for x in best]
    return cv2.remap(im,cv2.resize(sx,(RW,RH))*2-.5,cv2.resize(sy,(RW,RH))*2-.5,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),Zp,np.exp(-er/.02)*cv2.remap(limpio(nm,k),sx*GW/W-.5,sy*GH/H-.5,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def vuelo_(nm,g):
    D=Cam(); D.X=None; D.p,D.R,D.fx=_cv(nm,g); a=int(g)//3*3; b=min(77,a+3); u=(g-a)/(b-a) if b>a else 0
    if u<1e-6 or g>=77: k=77 if g>=77 else a; im,z=clave(nm,k); D.Z=z.copy(); return im.copy(),D
    A,za,ca_=_rep(nm,a,D); B,zb,cb_=_rep(nm,b,D); wa=(1-u)*(ca_+1e-5); wb=u*(cb_+1e-5); dif=np.abs(za-zb)/np.minimum(za,zb)>.06
    s=wb/(wa+wb); ce=dif&(np.minimum(ca_,cb_)>.4); s=np.where(ce,(zb<za).astype(np.float32),s).astype(np.float32); D.Z=np.where(s>.5,zb,za).astype(np.float32); s=cv2.resize(cv2.GaussianBlur(s,(0,0),.8),(RW,RH))[...,None]; return np.clip(A*(1-s)+B*s,0,255).astype(np.uint8),D
FLU={'moon-aluniza':352,'sea-flota':120,'camp-elef':105,'rocket-lanza':120}
@functools.lru_cache(3)
def flujo(nm,a,b):
    A,za=clave(nm,a); B,zb=clave(nm,b); g=[cv2.cvtColor(cv2.resize(x,(GW,GH),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY) for x in(A,B)]; o=cv2.DISOpticalFlow_create(2); o.setFinestScale(1); f=o.calc(g[0],g[1],None); r=o.calc(g[1],g[0],None); return cv2.GaussianBlur(f,(0,0),1.2),cv2.GaussianBlur(r,(0,0),1.2)
_YY,_XX=np.mgrid[0:GH,0:GW].astype(np.float32)
def mezcla_(nm,a,b,u):
    # fotograma intermedio de una toma con objetos en marcha: flujo óptico en los dos sentidos
    A,_=clave(nm,a); B,_=clave(nm,b); f,r=flujo(nm,a,b); s=RW/GW
    # flujo llevado al instante u
    fa=cv2.remap(f,_XX-u*f[...,0],_YY-u*f[...,1],1,borderMode=1); rb=cv2.remap(r,_XX-(1-u)*r[...,0],_YY-(1-u)*r[...,1],1,borderMode=1)
    def w(I,d,k): X=cv2.resize(_XX-k*d[...,0],(RW,RH)); Y=cv2.resize(_YY-k*d[...,1],(RW,RH)); return cv2.remap(I,(X+.5)*s-.5,(Y+.5)*s-.5,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    P=w(A,fa,u); Q=w(B,rb,1-u); return np.clip(P*(1-u)+Q*u,0,255).astype(np.uint8)
def fondo3d(sh,f,t):
    ini,tp,key,_,_,fin=sh[:6]; C=Cam(); q=(f-ini)/FPS
    if tp=='V' and os.path.exists(f"{AS}/{key.replace(':','_')}_cam.js"):
        g0=f-ini
        if g0<78: return vuelo_(key.replace(':','_'),min(77,g0))
    if tp in'VA':
        nm=key.replace(':','_'); g0=f-(sh[6] if len(sh)>6 else ini); i=int(g0); fr_=g0-i
        fl=FLU.get(nm); sg=1
        if fl: i=min(i,fl-1); k0=min(i//2*2,fl-1); sg=max(1,min(k0+2,fl-1)-k0); fr_=min(1,(g0-k0)/sg); i=k0; i,fr_=(i+sg,0) if fr_>=1 else (i,fr_)
        while i>0 and not os.path.exists(f'{AS}/{nm}_{i:04d}.jpg'): i-=1; fr_=0
        if os.path.exists(f'{AS}/{nm}_{i:04d}.jpg'):
            im=cv2.imread(f'{AS}/{nm}_{i:04d}.jpg'); im=im if im.shape[1]==RW else cv2.resize(im,(RW,RH),interpolation=cv2.INTER_CUBIC); lee_=lambda k:np.load(f'{AS}/{nm}_{k:04d}.npz') if os.path.exists(f'{AS}/{nm}_{k:04d}.npz') else None; z=lee_(i)
            if z is None: C.p=None; return im,C
            ej=lambda z:(z['p'].astype(float),np.stack([z['r'][:,0],-z['r'][:,1],-z['r'][:,2]]).astype(float),float(z['l'])/36*W)
            C.p,C.R,C.fx=ej(z); im=fuego(im,z['z'].astype(np.float32),key.split('-')[0]); zs_=cv2.resize(z['z'].astype(np.float32),(GW,GH),interpolation=cv2.INTER_NEAREST); C.Z=zs_; C.X=None; n1=lee_(i+sg) if fr_ else None
            if n1 is not None:
                p1,R1,f1=ej(n1); p,R,fx=C.p,C.R,C.fx; Rm=R*(1-fr_)+R1*fr_; Rm/=np.linalg.norm(Rm,axis=1)[:,None]; D_=C; D_.p=p*(1-fr_)+p1*fr_; D_.R=Rm; D_.fx=fx*(1-fr_)+f1*fr_; dx=(UG-W/2)/D_.fx; dy=(VG-H/2)/D_.fx; Q_=(R@Rm.T).astype(np.float32); o=(R@(D_.p-p)).astype(np.float32); a_=[Q_[k,0]*dx+Q_[k,1]*dy+Q_[k,2] for k in range(3)]; Zp=zs_.copy()
                for _ in range(4): v=[a_[k]*Zp+o[k] for k in range(3)]; v[2]=np.maximum(v[2],.05); sx=v[0]/v[2]*fx+W/2; sy=v[1]/v[2]*fx+H/2; zz=cv2.remap(zs_,sx*GW/W-.5,sy*GH/H-.5,cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE); Zp=np.maximum(.1,Zp+zz-v[2])
                D_.Z=Zp
                if fl: return mezcla_(nm,i,i+sg,fr_),C
                im=cv2.remap(im,cv2.resize(sx,(RW,RH))*2-.5,cv2.resize(sy,(RW,RH))*2-.5,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
            return im,C
        tp='W'; key=key.split('-')[0]
    im,z,p,R,l=placa(key,tp); ph,pw=im.shape[:2]; dur=max(.8,(fin-ini)/FPS); u=q/max(dur,2.2); h=(ini*7919)%97/97; m=0 if len(sh)>6 else int(h*4); wo=min(1,q); d0=np.median(z[z.shape[0]*2//3:]); d0=min(d0,9.); 
    if tp=='T': d0=6.; z=np.full_like(z,6.)   # plano contrapicado: solo paneo, sin paralaje (duplicaba el capitel contra el cielo)
    A=.055*d0; mv=[(0,0,(u)*1.5*A,1),((u-.5)*1.5*A,0,.3*A*u,1),((.5-u)*1.5*A,0,.3*A*u,1),(0,(.4-u)*.5*A,A*u,1)][m]; ox,oy,oz=mv[:3]; ox+=wo*.010*d0*math.sin(t*.9); oy+=wo*.006*d0*math.sin(t*1.3+1)
    C.R=R; C.p=p+ox*R[0]+oy*R[1]+oz*R[2]; C.fx=l/36*W; fp=l*MG/36*pw; dx=(UG-W/2)/C.fx; dy=(VG-H/2)/C.fx; zh,zw=z.shape; k=zw/pw; Zp=np.full((GH,GW),max(2.,d0),np.float32)
    for it in range(5):
        zz=Zp+oz; sx=(dx*Zp+ox)/zz*fp+pw/2; sy=(dy*Zp+oy)/zz*fp+ph/2; zs=cv2.remap(z,sx*k-.5,sy*k-.5,0,borderMode=cv2.BORDER_REPLICATE); Zp=np.maximum(.3,zs-oz)
    zz=Zp+oz; sx=(dx*Zp+ox)/zz*fp+pw/2; sy=(dy*Zp+oy)/zz*fp+ph/2; C.Z=Zp; C.X=None
    if tp=='S': sx=sx+(u-.5)*70*pw/1504; sy=sy+(.5-u)*24*pw/1504
    ag=AGUA.get(key.split(':')[0])
    if ag:
        mundo(C); zw_,y0,y1,am=ag; tol=1.6 if key=='sea' else .13; M=((np.abs(C.X[...,2]-zw_)<tol)&(C.X[...,1]>y0)&(C.X[...,1]<y1)&(Zp<220)).astype(np.float32); M=cv2.blur(M,(9,9)); a=am*5.2*np.minimum(1,9/Zp)**.6*M; X=C.X; sy=sy+a*np.sin(X[...,1]*2.1+X[...,0]*.7-t*3.1)+a*.6*np.sin(X[...,0]*1.9-X[...,1]*.9+t*2.3); sx=sx+a*.8*np.sin(X[...,1]*1.3+t*1.9+X[...,0]*.4)
    mx=cv2.resize(sx,(RW,RH),interpolation=cv2.INTER_LINEAR); my=cv2.resize(sy,(RW,RH),interpolation=cv2.INTER_LINEAR); fr=cv2.remap(im,mx-.5,my-.5,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); return fr,C
def mundo(C):
    if C.X is None: dx=(UG-W/2)/C.fx*C.Z; dy=(VG-H/2)/C.fx*C.Z; C.X=(C.p.astype(np.float32)+dx[...,None]*C.R[0].astype(np.float32)+dy[...,None]*C.R[1].astype(np.float32)+C.Z[...,None]*C.R[2].astype(np.float32))
def pr(C,P): v=C.R@(np.array(P,float)-C.p); return (v[0]/v[2]*C.fx+W/2,v[1]/v[2]*C.fx+H/2,v[2]) if v[2]>.05 else None
# ---------- personajes
def acts(e,k,f,who=None): return [a for a in e['act'] if a[1]==k and a[0]<=f and (who is None or a[2]==who or a[2].startswith(who+'='))]
def linea(f): 
    for l in LIN_E.get(f//300,()):
        if l['a']<=f<l['b']: return l
LIN_E={}
for l in LIN:
    for k in range(l['a']//300,l['b']//300+1): LIN_E.setdefault(k,[]).append(l)
def cara_de(e,who,f):
    c=[x for x in e['caras'] if x[1]==who and x[0]<=f]; c=sorted(c,key=lambda x:x[0])
    if not c: return EX['feliz']
    a=c[-1][2]; b=c[-2][2] if len(c)>1 else a; return mez(b,a,ss((f-c[-1][0])/5)) if a!=b else EX[a]
def pest(t,s): p=(t+s*1.7)%(2.9+s%1.3); return 1-abs(p-.07)/.07 if p<.14 else 0
def estado(e,f):
    t=f/FPS; F0=f; l=linea(f); hab=l['c'] if l and l['e']==e['i'] else None; out=[]; fu=[a for a in e['act'] if a[1]=='fuera' and a[0]<=f]; fuera=fu[-1][2].split(',') if fu else []; ser=bool([a for a in e['act'] if a[1]=='serio' and a[0]<=f<a[3]])
    for n,(who,r) in enumerate(e['rep'].items()):
        if who in fuera: continue
        k,x,y,z=r; s=n*1.37; R=.62 if who not in('ma',) else .36; q=dict(who=who,k=k,x=x,y=y,z=z,R=R,rot=0.,sx=1.,sy=1.,ex=cara_de(e,who,f),hab=0.,cie=cl(pest(t,s)),extra=[],t=t)
        ap=[a for a in fu if who in a[2].split(',')]; 
        if ap:   # primera aparición
            t0=ap[-1][3]; u=(f-t0)/FPS
            if who=='ma': d=1-eo(u/.8); q['x']+=3.6*d; q['z']+=1.9*d
            else: d=1-eo(u/.75); q['x']+=4.2*d; q['rot']+=-4.2*d/R*.5
        for a in acts(e,'sale',f,who): d=ss((f-a[0])/FPS/1.6); q['x']+=5.5*d; q['rot']+=5.5*d/R*.6
        if who=='ma': q['z']+=.07*math.sin(t*2.6)+R*.2; q['x']+=.04*math.sin(t*1.7); q['rot']+=.05*math.sin(t*2.1)
        else: b=1+.018*math.sin(t*3+s); q['sy']*=b; q['sx']/=b**.5
        for a in acts(e,'cuerpo',f): 
            w,_,nu=a[2].partition('=')
            if w==who: q['k']=nu; u=(f-a[0])/FPS; q['rot']+=(1-eo(u/.45))*-6.28; b=1+.28*math.exp(-7*u)*math.cos(u*22); q['sx']*=b; q['sy']*=2-b if b<1.3 else .75
        for a in acts(e,'salto',f,who):
            u=(f-a[0])/FPS
            for j in range(2):
                v=(u-j*.42)/.42
                if 0<v<1: h=4*v*(1-v)*(.42-.2*j); q['z']+=h; q['sy']*=1+.10*math.sin(v*3.14); q['sx']*=1-.06*math.sin(v*3.14)
        for a in acts(e,'tiembla',f,who):
            if f<a[3]: q['x']+=.022*math.sin(f*2.4); q['rot']+=.02*math.sin(f*1.9)
        for a in acts(e,'gira',f,who):
            if f<a[3]: q['rot']+=.35*math.sin((f-a[0])*.32)
        for a in acts(e,'lanza',f,who):
            u=(f-a[0])/FPS
            if f<a[3]+8: q['x']=.2+.8*u; q['y']=-1+8*u; q['z']=.9+10.5*u-4.2*u*u; q['rot']+=u*9
        if hab==who: i=f-l['a']; v=ENV[l['id']]; v=float(np.interp(i,range(len(v)),v)) if i<len(v) else 0; q['hab']=v; q['sy']*=1+.045*v; q['sx']*=1-.02*v; q['rot']+=.035*math.sin(t*7)*(1-.8*ser)
        # mirada
        if hab and hab!=who and hab in e['rep']: d=e['rep'][hab][1]-x; q['mira']=(.75*(1 if d>0 else -1),-.1 if hab=='ma' else 0)
        elif hab==who and len(e['rep'])>1 and int(f//75)%3==1: o=[v for w,v in e['rep'].items() if w!=who][0]; q['mira']=(.55*(1 if o[1]>x else -1),0)
        else: a=int(f//54+n)%4; q['mira']=((0,.35,0,-.35)[a],(0,-.25,.05,0)[a])
        if e['n']=='moon': q['extra'].append(escaf)
        if e['n'] in('vote',) and who=='mi': q['extra'].append(flor)
        out.append(q)
    return out,hab
def gente(e,key,f):
    if key.split(':')[0]!=e['n']: return []
    t=f/FPS; out=[]; g=[a for a in e['act'] if a[1]=='gente' and a[0]<=f]
    for n,(x,y,k,R) in enumerate(e['gente']):
        s=n*2.3; h=.10*abs(math.sin(t*3.2+s))*(1 if n%2 else .4); rot=.05*math.sin(t*2+s); vx=0
        if g:
            u=(f-g[0][0])/FPS
            if g[0][2]=='va': vx=u*(.75+.08*n); x+=vx; h=.14*abs(math.sin(t*6+s)); rot=.12*math.sin(t*6+s)
            if g[0][2]=='viene': d=1-eo(u/2.6); x+=(-1 if x<0 else 1)*7*d; h=.14*abs(math.sin(t*6+s))*(.3+d)
        ex='triste' if (g and g[0][2]=='va') else ('euforia' if e['n'] in('stadium','vote','today') and (f//40+n)%3==0 else 'feliz'); out.append(dict(who=f'x{n}',k=k,x=x,y=y,z=h,R=R,rot=rot,sx=1,sy=1+.02*math.sin(t*3+s),ex=EX[ex],hab=0,cie=cl(pest(t,s)),mira=(.6 if vx else .5*math.sin(t*.7+s),0),extra=[],t=t))
    return out
def dibuja(fr,C,Q,luz):
    if C.p is None: return
    mundo(C); D=[]
    for q in Q:
        zc=q['z']+q['R']*((q['sy'] if q['who']!='ma' else 1)-(.21 if q['k']=='ladr' else 0)); s=pr(C,(q['x'],q['y'],zc))
        if s is None or s[2]<.9: continue
        D.append((s[2],s,q))
    D.sort(key=lambda a:-a[0]); L=np.array(luz[::-1],np.float32)
    # sombras de contacto
    for zc,s,q in D:
        R=q['R']; b=pr(C,(q['x'],q['y'],0))
        if b is None: continue
        rp=int(C.fx*R*2.3/b[2])+3; x0,x1=max(0,int(b[0]-rp)),min(GW,int(b[0]+rp)); y0,y1=max(0,int(b[1]-rp)),min(GH,int(b[1]+rp))
        if x1-x0<2 or y1-y0<2: continue
        X=C.X[y0:y1,x0:x1]; al=max(0,q['z']); r=R*(1+.35*al); k=.62/(1+1.3*al); d1=((X[...,0]-q['x'])**2+(X[...,1]-q['y'])**2)/r**2; d2=((X[...,0]-q['x']-.35*R)**2+(X[...,1]-q['y']-.30*R)**2)/(1.35*r)**2; g_=np.exp(-((X[...,2])/.55)**2); m=1-g_*(k*np.exp(-d1*1.5)+.30*k*np.exp(-d2*1.6)); m=cv2.resize(m.astype(np.float32),((x1-x0)*2,(y1-y0)*2)); a=fr[y0*2:y1*2,x0*2:x1*2]; a[:]=(a*m[...,None]).astype(np.uint8)
    for zc,s,q in D:
        R=q['R']; rp=C.fx*R/zc; 
        if rp<2.5: continue
        hw=int(rp*2.0)+4; up=int(rp*2.45)+4; dn=int(rp*1.45)+4; x0,y0=int(s[0])-hw,int(s[1])-up; w,h=2*hw,up+dn
        if x0>W or y0>H or x0+w<0 or y0+h<0: continue
        sf,c=sup(w,h); X,Y=s[0]-x0,s[1]-y0
        if q['k']=='ma': maina(c,X,Y,rp,q['rot'],q['ex'],q['mira'],q['hab'],q['cie'],q['t'],1,q['extra'])
        else: dib(c,q['k'],rp,X,Y,q['sx'],q['sy'],q['rot'],q['ex'],q['mira'],q['hab'],q['cie'],q['extra'])
        X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h); gx0,gy0,gx1,gy1=X0,Y0,min(GW,X1+1),min(GH,Y1+1); zz=C.Z[gy0:gy1,gx0:gx1]
        if not zz.size: continue
        v=((zz>zc-(.8 if escaf not in q['extra'] else 2.6)*R)).astype(np.float32); vis=None
        if v.min()<.5: vf=np.ones((RH,RW),np.float32); big=cv2.resize(v,((gx1-gx0)*2,(gy1-gy0)*2),interpolation=cv2.INTER_LINEAR); vf[gy0*2:gy1*2,gx0*2:gx1*2]=big; vis=vf
        pega(fr,sf,x0,y0,1.,vis,L)
# ---------- extras de escena
def quad(fr,C,sf,P,al=1.,suma=False):
    p=[pr(C,x) for x in P]
    if any(x is None for x in p): return
    a=npa(sf); h,w=a.shape[:2]; M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32([(x[0]*2,x[1]*2) for x in p])); b=cv2.warpPerspective(a,M,(RW,RH),flags=cv2.INTER_AREA); zq=cv2.resize(C.Z,(RW,RH)); d=np.mean([x[2] for x in p]); v=(zq>d-.6).astype(np.float32)[...,None]*al; A=b[...,3:4].astype(np.float32)/255; 
    fr[:]=np.clip(fr*(1-A*v)+b[...,:3]*v,0,255).astype(np.uint8)
def cine(fr,C,f,e):
    sf,c=sup(705,420); t=f/FPS; c.set_source_rgb(.90,.86,.76); c.paint(); u=(f-e['ini'])/FPS; s=random.Random(int(f//2))
    if acts(e,'serio',f): c.set_source_rgb(.30,.27,.24); c.paint()
    elif u<6.6:
        n=3-int(max(0,u-2.6)/1.34)%3; c.set_source_rgb(.18,.15,.13); c.set_line_width(5); c.arc(352,210,130,0,7); c.stroke(); c.arc(352,210,150,0,7); c.stroke(); c.move_to(0,210); c.line_to(705,210); c.move_to(352,0); c.line_to(352,420); c.set_line_width(2); c.stroke(); a=(u%1.34)/1.34*6.28; c.move_to(352,210); c.arc(352,210,240,-1.57,-1.57+a); c.close_path(); c.set_source_rgba(.2,.17,.15,.28); c.fill(); texto(c,str(n),352,268,170,'#2a2320','#e6dcc4',.05)
    else:
        c.rectangle(24,20,657,380); c.set_source_rgb(.16,.13,.12); c.fill_preserve(); c.set_source_rgb(.85,.80,.68); c.set_line_width(5); c.stroke(); texto(c,'RAJA HARISHCHANDRA',352,185,54,'#efe6cf','#241d1a',.05); texto(c,'BOMBAY · 1913',352,262,40,'#d9cba6','#241d1a',.05); texto(c,'a silent picture',352,330,30,'#b8aa8a','#241d1a',.05)
    for _ in range(3): x=s.uniform(0,705); c.move_to(x,0); c.line_to(x+s.uniform(-6,6),420); c.set_source_rgba(.2,.15,.1,.35); c.set_line_width(1.2); c.stroke()
    for _ in range(8): c.arc(s.uniform(0,705),s.uniform(0,420),s.uniform(1,3.5),0,7); c.set_source_rgba(.15,.1,.08,.5); c.fill()
    quad(fr,C,sf,[(-4.7,8.45,6.7),(4.7,8.45,6.7),(4.7,8.45,1.1),(-4.7,8.45,1.1)],.93+.07*s.random())
LR=json.load(open('radcliffe.json')) if os.path.exists('radcliffe.json') else []
def linea_mesa(fr,C,u):
    sf,c=sup(W,H); k=.00102
    for L_ in LR:
        n=max(2,int(len(L_)*cl(u))); P=[pr(C,((a+300)*k,2.62-(b+200)*k,.735)) for a,b in L_[:n]]; P=[p for p in P if p]
        if len(P)<2: continue
        for w,col in((9,(.25,.02,.02,.35)),(5.,(.86,.12,.12,1))): c.move_to(*P[0][:2]); [c.line_to(*p[:2]) for p in P[1:]]; c.set_line_width(w); c.set_line_join(ca.LINE_JOIN_ROUND); c.set_line_cap(ca.LINE_CAP_ROUND); c.set_source_rgba(*col); c.stroke()
    pega(fr,sf,0,0,1.)
def motas(fr,C,e,t):
    if C.p is None or e['n'] in('moon',): return
    s=random.Random(e['i']); col=(200,235,255); x0=C.p
    for i in range(26):
        P=C.p+C.R[2]*s.uniform(2,8)+C.R[0]*((s.uniform(-3,3)+t*s.uniform(-.15,.15)+3)%6-3)+C.R[1]*((s.uniform(-2,2)-t*s.uniform(.03,.14)+2)%4-2); p=pr(C,P); k=s.uniform(.5,1)*(.6+.4*math.sin(t*2+i)); r=s.uniform(.006,.016)
        if p and 14<p[0]<W-14 and 14<p[1]<H-14: rr_=max(2.4,2*C.fx*r/p[2]); x,y=int(p[0]*2),int(p[1]*2); n=int(rr_*2)+1; yy,xx=np.mgrid[-n:n+1,-n:n+1]; g_=np.exp(-(xx*xx+yy*yy)/(rr_*rr_))[...,None]; a=fr[y-n:y+n+1,x-n:x+n+1]; (a.__setitem__(slice(None),np.clip(a+np.array(col)*.30*k*g_,0,255).astype(np.uint8)) if a.shape[:2]==g_.shape[:2] else 0)
def confeti(fr,f,f0):
    sf,c=sup(W,H); s=random.Random(8); t=(f-f0)/FPS
    for i in range(130):
        x=s.uniform(0,W)+30*math.sin(t*2+i); v=s.uniform(170,330); y=-40-s.uniform(0,500)+v*t; 
        if y>H+20: y=(y+40)%(H+60)-40
        c.save(); c.translate(x,y); c.rotate(t*s.uniform(-5,5)+i); c.scale(1,abs(math.cos(t*s.uniform(3,7)+i))+.1); c.rectangle(-7,-4,14,8); c.set_source_rgb(*hx(s.choice(['#ff9a33','#ffffff','#1a8a46','#ffd23a','#2f7fe8']))); c.fill(); c.restore()
    pega(fr,sf)
def fuegos(fr,C,f):
    t=f/FPS; sf,c=sup(W,H); s=random.Random(5); lejos=cv2.resize((C.Z>200).astype(np.float32),(RW,RH))
    for i in range(11):
        t0=i*.42-1.1; u=(t%4.6)-t0
        x,y,R=s.uniform(80,W-80),s.uniform(60,230),s.uniform(70,130); col=hx(s.choice(['#ff6a8a','#ffd25a','#6ad6ff','#b08aff','#7dff9a','#ffffff'])); ph=s.uniform(0,6)
        if not 0<u<1.7: continue
        k=1-math.exp(-4.2*u); o=max(0,1-u/1.7)
        for j in range(34):
            a=ph+j*2*math.pi/34*1.0; q=.62+.38*((j*7)%5)/4; X=x+R*q*k*math.cos(a); Y=y+R*q*k*math.sin(a)+26*u*u; c.arc(X,Y,1.5+2.2*o,0,7); c.set_source_rgba(*col,o); c.fill(); c.move_to(x+R*q*k*.72*math.cos(a),y+R*q*k*.72*math.sin(a)+20*u*u); c.line_to(X,Y); c.set_line_width(1.4); c.set_source_rgba(*col,.45*o); c.stroke()
    a=npa(sf).astype(np.float32); fr[:]=np.clip(fr+a[...,:3]*lejos[...,None],0,255).astype(np.uint8)
def espadas(c,x,y,s,al=1.):
    c.save(); c.translate(x,y)
    for q in(-1,1):
        c.save(); c.rotate(q*.72); c.move_to(-.07*s,.5*s); c.line_to(-.07*s,-.62*s); c.line_to(0,-.85*s); c.line_to(.07*s,-.62*s); c.line_to(.07*s,.5*s); c.close_path(); c.set_source_rgba(.90,.93,.97,al); c.fill_preserve(); c.set_source_rgba(.08,.06,.09,al); c.set_line_width(.06*s); c.stroke(); c.rectangle(-.24*s,.42*s,.48*s,.11*s); c.set_source_rgba(1,.72,.2,al); c.fill_preserve(); c.set_source_rgba(.08,.06,.09,al); c.stroke(); c.rectangle(-.065*s,.53*s,.13*s,.30*s); c.set_source_rgba(.45,.22,.12,al); c.fill_preserve(); c.set_source_rgba(.08,.06,.09,al); c.stroke(); c.restore()
    c.restore()
def hay_bat(e,f): return any(b[0]-4<=f<max(b[2],b[1]+42)+9 for b in e.get('ba',()))
def batalla(c,e,f):
    if NH[0]: return
    ar=e['k']=='set'
    for t0,tr,t1,tit,fe,A,B,gana in e.get('ba',()):
        t1=max(t1,tr+42)
        if not t0<=f<t1+9: continue
        u=(f-t0)/FPS; a=mue(u,1.7,7); o=cl((t1+9-f)/9); y=516+(1-a)*260 if not ar else 0; w=1090; x0=W/2-w/2; h=170; c.push_group()
        if ar: c.save(); c.translate(W/2+30,50-(1-a)*260); c.scale(.76,.76); c.translate(-W/2,0)
        rr(c,x0,y,w,h,22); c.set_source_rgba(.07,.05,.09,.88); c.fill_preserve(); c.set_source_rgb(*hx('#ffb52e')); c.set_line_width(3.5); c.stroke()
        tt=34; wt=ancho(tit+'  ·  '+fe,tt); rr(c,W/2-wt/2-26,y-26,wt+52,50,14); c.set_source_rgb(*hx('#a3201c')); c.fill_preserve(); c.set_source_rgb(*hx('#ffd98a')); c.set_line_width(3); c.stroke(); texto(c,tit+'  ·  '+fe,W/2,y+11,tt,'#ffffff','#17131a',.12)
        r_=cl((f-tr)/12); ch=0 if r_ else max(0,math.sin((f-t0)*.33))**6
        for n,(k,nom,num) in enumerate((A,B)):
            sg=-1 if n==0 else 1; g=(gana==n); X=W/2+sg*(w/2-86-26*ch); Y=y+92; R=44; ex=mez('orgullo' if g else 'triste','enfado',1-r_) if r_ else EX['enfado']; rot=(0 if g else sg*.30*r_)+(-sg*.10*ch)
            if g and r_: G=ca.RadialGradient(X,Y,10,X,Y,86); G.add_color_stop_rgba(0,1,.85,.35,.75*r_); G.add_color_stop_rgba(1,1,.8,.3,0); c.arc(X,Y,86,0,7); c.set_source(G); c.fill()
            dib(c,k,R,X,Y+(0 if g else 7*r_),1,1,rot,ex,(-sg*.6,0),0,0)
            xt=W/2+sg*(w/2-86-26*ch)-sg*62; s1=33; m=w/2-86-62-78; s1*=min(1,m/ancho(nom,s1)); al=0 if n==0 else 1; yy=y+(84 if num else 102); texto(c,nom,xt,yy,s1,'#ffd23a' if (g and r_) else '#ffffff','#17131a',.14,al)
            if num: s2=24*min(1,m/ancho(num,24)); texto(c,num,xt,yy+32,s2,'#d8d2e6','#17131a',.14,al)
            if g and r_: k_=mue((f-tr)/FPS,2.2,8); c.save(); c.translate(xt+sg*-1*44,yy+(60 if num else 44)); c.scale(k_,k_); rr(c,-46,-19,92,30,9); c.set_source_rgb(*hx('#1f9a4a')); c.fill(); texto(c,'WINS',0,4,21,'#ffffff','#0f3a1c',.10); c.restore()
        espadas(c,W/2,y+94+3*math.sin(u*5),56*(1+.18*ch)); (c.restore() if ar else None); c.pop_group_to_source(); c.paint_with_alpha(o)
def rebob(e,f):
    L=e['cl']; d=(e['fin']-e['ini'])/len(L); u=(f-e['ini'])/d; i=min(len(L)-1,int(u)); v=u-i; b=L[i][0]; NH[0]=1; fr=cuadro(b+(1-v)*34,True).copy(); NH[0]=0; t=f-e['ini']; g=random.Random(int(f*2)); n=RH
    # bandas, desvío de color, líneas y grano
    y=np.arange(n); dx=(9*np.sin(y*.013+t*1.3)*(.5+.5*np.sin(y*.004-t*.7))).astype(np.float32); by=int((t*47)%(n+260))-130; dx+=70*np.exp(-((y-by)/46.)**2)*(1 if g.random()<.9 else -1); 
    if v<.16: dx+=160*(1-v/.16)*np.sin(y*.05+i)
    X,Y=np.meshgrid(np.arange(RW,dtype=np.float32),y.astype(np.float32)); out=np.empty_like(fr)
    for ch,k in((0,-7),(1,0),(2,7)): out[...,ch]=cv2.remap(fr[...,ch],X+dx[:,None].astype(np.float32)+k,Y,1,borderMode=cv2.BORDER_REFLECT_101)
    q=out.astype(np.float32); gr=q.mean(2,keepdims=True); q=q*.80+gr*.20; q*=(1-.13*((y//3)%2))[:,None,None]; q+=95*np.exp(-((y-by)/20.)**2)[:,None,None]*np.random.default_rng(int(f*2)).random((n,RW//8,1)).repeat(8,1).astype(np.float32); fr=np.clip(q,0,255).astype(np.uint8)
    sf,c=sup(W,H); a=L[i-1][1] if i else 2026; b_=L[i][1]; yv=a+(b_-a)*ss(v/.55); n_=f'{int(round(yv))}' if yv>0 else f'{int(round(-yv)):,} BC'; tw=118; w=ancho(n_,tw); rr(c,W/2-max(w,330)/2-40,H-196,max(w,330)+80,142,26); c.set_source_rgba(.06,.04,.08,.80); c.fill(); texto(c,n_,W/2,H-84,tw,'#ffd23a','#17131a',.08)
    if int(t/7)%4!=3: texto(c,'REWIND',150,84,54,'#ffffff','#17131a',.14,0); [(c.move_to(88-j*42,42),c.line_to(88-j*42,88),c.line_to(50-j*42,65),c.close_path(),c.set_source_rgb(1,1,1),c.fill_preserve(),c.set_source_rgb(*hx('#17131a')),c.set_line_width(4),c.stroke()) for j in(-1,0)]
    pega(fr,sf); return fr
# ---------- rótulos
NH=[0]
HU=dict(h6='AD 628',h7='AD 499',h10='AD 500',h11='AD 600s',l5='1565',o9='1857',s2='1950',s3='1951–52',s6='TODAY',i7='AD 760',j2='AD 1025')
def hud(c,e,f):
    if NH[0]: return
    q=[l['id'] for l in LIN if l['e']==e['i'] and l['a']-4<=f and l['id'] in HU]
    if q: e=dict(e,an=HU[q[-1]])
    if not e.get('an'): return
    u=(f-e['ini'])/FPS-.55; a=mue(u,1.6,7) if u>0 else 0; 
    if a<=0: return
    w1=ancho(e['an'],38); w2=ancho(e['lu'],23) if e['lu'] else 0; w=max(w1,w2)+44; x=26-(1-a)*(w+60); h=92 if e['lu'] else 62; rr(c,x,24,w,h,18); c.set_source_rgba(.07,.05,.09,.78); c.fill(); rr(c,x,24,8,h,4); c.set_source_rgb(*hx('#ff9a2e')); c.fill(); texto(c,e['an'],x+24,65,38,'#ffd23a','#17131a',.10,0); 
    if e['lu']: texto(c,e['lu'],x+24,99,23,'#ffffff','#17131a',.10,0)
@functools.lru_cache(400)
def tapa(ei,pi_,w):
    e=ESC[ei]; sh=e['planos'][pi_]; tp='W' if sh[1]=='V' else sh[1]
    if tp!='W' or sh[1]=='A': return False
    try: _,_,p,R,l=placa(sh[2],'W')
    except Exception: return False
    C=Cam(); C.p=p; C.R=R; C.fx=l/36*W
    for who,r in e['rep'].items():
        s=pr(C,(r[1],r[2],r[3]+.55)); 
        if s and abs(s[0]-W/2)<w/2+C.fx*.62/s[2]*.8 and s[1]+C.fx*.62/s[2]*.35>612: return True
    return False
def rotulos(c,e,f,y=668):
    if NH[0]: return
    A=[r for r in e['rot'] if r[0]<=f<r[1]+6]
    if not A: return
    r=A[-1]; u=(f-r[0])/FPS; o=cl((r[1]+6-f)/6); k=(.55+.45*mue(u,2.4,8))*(.8+.2*o); s=r[2]; t=60 if len(s)<16 else 50; w=ancho(s,t); t*=min(1,1130/w)
    if e['k']=='set' and tapa(ESC.index(e) if e in ESC else [x['i'] for x in ESC].index(e['i']),max([k_ for k_,p_ in enumerate(e['planos']) if p_[0]<=f] or [0]),min(w,1130)): y=128
    c.save(); c.translate(W/2,y-t*.35); c.scale(k,k); c.push_group(); texto(c,s,0,t*.35,t,'#ffd23a' if r[0]//7%2 else '#ffffff','#17131a',.20); c.pop_group_to_source(); c.paint_with_alpha(min(1,u*9)*o); c.restore()
def altura(c,e,f):
    if NH[0]: return
    t=(f-e['planos'][0][0])/FPS; v=[x for x in LIN if x['id']=='v2'][0]; 
    if f>=[x for x in LIN if x['id']=='v4'][0]['a']: return
    k=[(0,800),((v['a']-e['ini'])/FPS,52),((v['a']-e['ini'])/FPS+1.3,20),((v['b']-e['ini'])/FPS-.3,9),((v['b']-e['ini'])/FPS+.9,0)]; h=np.interp(t,[a for a,_ in k],[math.log(b+1) for _,b in k]); h=max(0,math.exp(h)-1); rr(c,W-300,24,274,92,18); c.set_source_rgba(.07,.05,.09,.78); c.fill(); texto(c,'ALTITUDE',W-163,54,22,'#9fd0ff','#17131a',.1); texto(c,f'{h:,.0f} m',W-163,100,42,'#ffffff','#17131a',.1)
# ---------- cuadro de escenario
def set3d(e,f):
    t=f/FPS; P=e['planos']; i=max([k for k,p in enumerate(P) if p[0]<=f] or [0]); sh=list(P[i])
    if sh[1]=='A':
        j=i
        while j>0 and P[j][4] and P[j-1][1]=='A': j-=1
        sh=sh[:6]+[P[j][0]]
    if sh[1]=='V' and f-sh[0]>=78: sh=[sh[0]+78,'W',sh[2],0,False,sh[5],1]
    fr,C=fondo3d(sh,f,t); L=e['luz']; key=sh[2]
    if sh[3] and f-sh[0]<16 and i>0: g_,_=fondo3d(P[i-1],f,t); a=ss((f-sh[0]+1)/16); fr=cv2.addWeighted(fr,a,g_,1-a,0)
    if acts(e,'cine',f) and C.p is not None and not acts(e,'nada',f): cine(fr,C,f,e)
    li=[a for a in e['act'] if a[1]=='linea']
    if li and f>=li[0][0] and sh[1] in('D','W','L','R'): linea_mesa(fr,C,(f-li[0][0]-20)/(li[-1][3]-li[0][0]-50))
    Q,hab=estado(e,f); 
    if (sh[1]=='A' and e['n']!='metro') or (e['n']=='beach' and sh[1]=='F'): Q=[]; G=[]
    else: G=gente(e,key,f)
    if sh[1] in 'DTSPJB' and C.p is not None:
        def cabe(q):
            s=pr(C,(q['x'],q['y'],q['z']+q['R']))
            if s is None: return False
            r=C.fx*q['R']/s[2]; return r<125 and r*1.05<s[0]<W-r*1.05 and s[1]+r*.75<H and s[1]-r>0
        Q=[q for q in Q if cabe(q) or acts(e,'lanza',f,q['who'])]
    if sh[1]=='R' and len(e['rep'])>2 and hab!='ma': Q=[q for q in Q if q['who']!='ma']
    if sh[1]=='F': Q=[]
    dibuja(fr,C,Q+G,L); motas(fr,C,e,t)
    # parpadeo de fuego
    if e['n'] in('cave','stars','desk') or 'night' in key: fr=cv2.convertScaleAbs(fr,alpha=1+.025*math.sin(t*9.1)+.02*math.sin(t*14.7),beta=0)
    a=acts(e,'confeti',f); 
    if a: confeti(fr,f,a[0][0])
    if acts(e,'fuegos',f) and C.p is not None: fuegos(fr,C,f)
    sf,c=sup(W,H); hud(c,dict(e,an='1981',lu='India') if key=='rocket:cart' else e,f); rotulos(c,e,f); 
    if e['n']=='moon' and e['an']!='2023': altura(c,e,f)
    batalla(c,e,f)
    pega(fr,sf); return fr
VIG=None
def esc_(e,f): return set3d(e,f) if e['k']=='set' else rebob(e,f) if e['k']=='rew' else mapa(e,f)
def cuadro(f,lim=False):
    global VIG
    i=max([k for k,e in enumerate(ESC) if e["ini"]<=f] or [0]); e=ESC[i]; fr=esc_(e,f)
    if lim: return fr
    d=f-e['ini']
    if i>0 and d<(10 if e['k']!='rew' else 3):
        p=ESC[i-1]; g_=esc_(p,min(f,p['fin']-.5) if p['k']=='rew' else f); a=ss((d+1)/11); fr=cv2.addWeighted(fr,a,g_,1-a,0)
        if p['k']=='map' and p['sale']=='baja': fr=cv2.addWeighted(fr,1,np.full_like(fr,255),.16*(1-a),0)
    if VIG is None: y,x=np.mgrid[0:RH,0:RW]; r=((x-RW/2)/(RW*.62))**2+((y-RH/2)/(RH*.66))**2; VIG=(1-.30*np.clip(r-.45,0,1.2)).astype(np.float32)[...,None]
    fr=(fr*VIG).astype(np.uint8)
    if f>N-14: fr=(fr*cl((N-1-f)/14)).astype(np.uint8)
    return fr
from mapa_v import mapa,_enlaza; _enlaza(globals())
if __name__=='__main__':
    if sys.argv[1]=='hoja':
        F=list(map(float,sys.argv[3:])); R=[]
        for f in F:
            a=cv2.resize(cuadro(f),(640,360),interpolation=cv2.INTER_AREA); cv2.putText(a,str(int(f)),(4,355),0,.4,(0,255,255),1); R.append(a)
        while len(R)%4: R.append(np.zeros_like(R[0]))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(R[i:i+4]) for i in range(0,len(R),4)]),[1,88]); sys.exit()
    f0,f1=int(sys.argv[1]),min(N,int(sys.argv[2])); import time; z=time.time(); p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{RW}x{RH}','-r','60','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-crf',os.environ.get('CRF','19'),'-profile:v','high','-level','5.2','-pix_fmt','yuv420p','-g','120','-bf','2','-flags','+cgop','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-video_track_timescale','15360',sys.argv[3]],stdin=subprocess.PIPE)
    from concurrent.futures import ProcessPoolExecutor
    def una(k):
        cv2.setNumThreads(1); q=cv2.imencode('.png',cuadro(k/2),[cv2.IMWRITE_PNG_COMPRESSION,1])[1]; return q
    import multiprocessing as mp; ctx=mp.get_context('fork')
    with ctx.Pool(int(os.environ.get('NP','4'))) as po:
        for j,q in enumerate(po.imap(una,range(f0*2,f1*2),chunksize=4)):
            p.stdin.write(cv2.imdecode(q,1).tobytes())
            if j%100==0: print('C',f0+j/2,round((time.time()-z)/(j+1),3),flush=True)
    p.stdin.close(); assert p.wait()==0; print('HECHO',f0,f1,round(time.time()-z,1))
