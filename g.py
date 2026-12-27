import ctypes as C,numpy as np,cv2,json,pickle,math,sys,os,functools
os.environ.setdefault('OPENCV_IO_MAX_IMAGE_PIXELS',str(2**40))
import cairocffi as ca
W,H=1920,1080; FPS=60; FOCO=1568.; rad=math.radians
fp=C.POINTER(C.c_float); up=C.POINTER(C.c_uint8)
class T3(C.Structure): _fields_=[('p',up),('w',C.c_int),('h',C.c_int)]
class Mun(C.Structure): _fields_=[('dia',T3*4),('noc',up),('nw',C.c_int),('nh',C.c_int),('nub',up),('cw',C.c_int),('ch',C.c_int),('alt',fp),('aw',C.c_int),('ah',C.c_int),('det',up*2),('dw',C.c_int*2),('dh',C.c_int*2),('db',(C.c_float*4)*2)]
L=C.CDLL('./globo.so'); u8=lambda a:a.ctypes.data_as(up); f4=lambda a:a.ctypes.data_as(fp)
TX=os.environ.get('TEX','tex'); K=[]
def carga():
    m=Mun(); d=cv2.imread(f'{TX}/dia.jpg'); 
    for i in range(4):
        d=np.ascontiguousarray(d); K.append(d); m.dia[i]=T3(u8(d),d.shape[1],d.shape[0]); d=cv2.resize(d,(d.shape[1]//2,d.shape[0]//2),interpolation=cv2.INTER_AREA)
    n=cv2.imread(f'{TX}/noche.jpg',0); K.append(n); m.noc,m.nw,m.nh=u8(n),n.shape[1],n.shape[0]
    n=cv2.imread(f'{TX}/nubes.jpg',0); K.append(n); m.nub,m.cw,m.ch=u8(n),n.shape[1],n.shape[0]
    a=cv2.imread(f'{TX}/alt.jpg',0).astype(np.float32)/255; a=cv2.GaussianBlur(cv2.resize(a,(5400,2700),interpolation=cv2.INTER_AREA),(0,0),.8); K.append(a); m.alt,m.aw,m.ah=f4(a),5400,2700
    for j,(f,b) in enumerate([('alpes',(0,22,38,54)),('rocosas',(-132,-98,32,56))]):
        if os.path.exists(f'{TX}/{f}.jpg'):
            n=cv2.imread(f'{TX}/{f}.jpg'); K.append(n); m.det[j]=u8(n); m.dw[j],m.dh[j]=n.shape[1],n.shape[0]
            for q in range(4): m.db[j][q]=b[q]
    return m,a
M,ALT=carga(); G=pickle.load(open('geo.pkl','rb'))
def alt_(lo,la):
    x=((np.asarray(lo)/360+.5)%1*5400).astype(np.float32); y=((.5-np.asarray(la)/180)*2700).astype(np.float32); return cv2.remap(ALT,x.reshape(-1,1),y.reshape(-1,1),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)[:,0]
def v3(lo,la): lo,la=np.radians(lo),np.radians(la); return np.stack([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)],-1)
cl=lambda x,a=0,b=1:min(b,max(a,x)); ss=lambda x:(lambda x:x*x*(3-2*x))(cl(x)); s5=lambda x:(lambda x:x**3*(x*(6*x-15)+10))(cl(x)); eo=lambda x:1-(1-cl(x))**3
def mue(x,f=2.2,k=5): return 0 if x<=0 else 1-math.exp(-k*x)*math.cos(2*math.pi*f*x) # muelle
class Cam:
    def __init__(s,lo,la,al,pi=0,he=0,ox=0,oy=0,ro=0):
        t=v3(lo,la); e=np.array([-math.sin(rad(lo)),math.cos(rad(lo)),0]); n=np.cross(t,e); h=n*math.cos(rad(he))+e*math.sin(rad(he)); r=e*math.cos(rad(he))-n*math.sin(rad(he)); p=rad(pi)
        s.f=-(t*math.cos(p))+h*math.sin(p); s.P=t+al*(t*math.cos(p)-h*math.sin(p)); s.u=np.cross(r,s.f); s.r=r
        if ro: a=rad(ro); s.r,s.u=s.r*math.cos(a)+s.u*math.sin(a),s.u*math.cos(a)-s.r*math.sin(a)
        s.ox,s.oy=W/2+ox,H/2+oy; s.d=np.linalg.norm(s.P); s.arr=np.concatenate([s.P,s.r,s.u,s.f]).astype(np.float32); s.al=al
    def pr(s,X,R=1.):
        """X vectores unitarios*R -> pantalla, visible"""
        X=np.asarray(X,float); n=np.linalg.norm(X,axis=-1,keepdims=True); N=X/n; c=(N@s.P)/s.d; lim=1/s.d if s.d>1 else 0; lim=lim*1.0; vis=c>lim-.0005
        if not vis.all():
            pd=s.P/s.d; T=N-(N@pd)[...,None]*pd; T/=np.linalg.norm(T,axis=-1,keepdims=True)+1e-9; Y=(pd*lim+T*math.sqrt(1-lim*lim))*n; X=np.where(vis[...,None],X,Y)
        q=X-s.P; z=np.maximum(q@s.f,1e-3); return np.stack([q@s.r/z*FOCO+s.ox,-(q@s.u)/z*FOCO+s.oy],-1),vis
def globo(F,cam,sol,rot,nub,vivo=1.,R0=0.,ex=0.,mask=None,roi=(0,0,W,H),ll=None,sh=None):
    L.globo(C.byref(M),f4(cam.arr),C.c_float(FOCO),C.c_float(cam.ox),C.c_float(cam.oy),C.c_float(R0),C.c_float(ex),f4(np.asarray(sol,np.float32)),C.c_float(rot),C.c_float(nub),C.c_float(vivo),W,H,*[int(v) for v in roi],u8(mask) if mask is not None else None,u8(F),f4(ll),f4(sh))
@functools.lru_cache(60)
def flag(c): return np.ascontiguousarray(cv2.resize(cv2.imread(f'assets/flags/{c.lower()}.png')[:,:,:3],(960,640),interpolation=cv2.INTER_AREA))
@functools.lru_cache(300)
def oscuro(c): return tuple(float(v) for v in flag(c).reshape(-1,3).mean(0)*.36)
Q=16
def poly(m,rs,val=255,roi=None): cv2.fillPoly(m,[np.clip(np.round(r*Q),-4e7,4e7).astype(np.int32) for r in rs],val,cv2.LINE_AA,4)
LLB=np.zeros((H,W,2),np.float32); SHB=np.zeros((H,W,3),np.float32); LL2=np.zeros((H,W,2),np.float32); SH2=np.zeros((H,W,3),np.float32)
def pais(F,cam,c,sol,rot,nub,ex,st):
    """st: onda (radio rad o 9), alza h, esc, dlo, dla, alfa, borde, halo"""
    g=G[c]; lc,lt=g['c']; h=st.get('h',0.); e=st.get('esc',1.); dlo,dla=st.get('dlo',0.),st.get('dla',0.); wr=st.get('onda',9.); px=FOCO/max(cam.al,.02); A=st.get('alfa',1.)
    if A<=0: return
    cc=v3(lc+dlo,lt+dla); 
    if (cc@cam.P)/cam.d<1/cam.d-.45: return
    pol=[]; fl=[]
    for rs in g['p']:
        if st.get('sin') and (rs[0][:,1].mean()>st['sin']): continue
        if st.get('solo') and (rs[0][:,1].mean()<=st['solo']): continue
        o=[];vi=False; big=0
        for r in rs:
            if len(r)>400 and cam.al>.9: r=r[::2] if len(r)<2500 else r[::4]
            a=np.stack([lc+(r[:,0]-lc)*e+dlo,lt+(r[:,1]-lt)*e+dla],1); X=v3(a[:,0],a[:,1]); 
            z=1+h+(ex*alt_(a[:,0],a[:,1]) if ex>0 else 0); s,v=cam.pr(X*(z[:,None] if ex>0 else z)); vi|=v.any(); o.append((X,z,s,v))
        if not vi: continue
        s=o[0][2]; w=np.ptp(s,0)
        if (w<1.2).all() or s[:,0].max()<-40 or s[:,0].min()>W+40 or s[:,1].max()<-40 or s[:,1].min()>H+40: continue
        pol.append(o)
    if not pol: return
    h0=max(0,h-st.get('grosor',9)); al=np.concatenate([o[0][2] for o in pol]+([cam.pr(o[0][0]*(1+h0))[0] for o in pol] if h>0 else [])); hp=h*px*1.2; hw=(h-h0)*px*1.2; x0=int(cl(al[:,0].min()-6,0,W-1)); x1=int(cl(al[:,0].max()+7,1,W)); y0=int(cl(al[:,1].min()-6,0,H-1)); y1=int(cl(al[:,1].max()+7,1,H)); m=np.zeros((H,W),np.uint8)
    if hp>1.5: # sombra y canto
        so=np.zeros((H//4,W//4),np.uint8); d=np.array([.35,-.5])*h*40
        for o in pol:
            for X,z,s,v in o[:1]:
                if v.mean()<.6: continue
                p,_=cam.pr(X); poly(so,[(p+[hp*.25,hp*.3])/4])
        so=cv2.GaussianBlur(so,(0,0),2+hp*.05); so=cv2.resize(so,(W,H),interpolation=cv2.INTER_LINEAR); so=cv2.convertScaleAbs(so,alpha=.55); F[:]=cv2.multiply(F,cv2.merge([255-so]*3),scale=1/255)
        n=int(min(60,max(3,hw/2))); dk=np.array(oscuro(c))
        for i in range(n):
            q=i/n; col=tuple(float(v) for v in dk*(.45+.75*q))
            for o in pol:
                X,z,s,v=o[0]
                if v.mean()<.6: continue
                p,_=cam.pr(X*(1+(z-1)*(h0/h+(1-h0/h)*q))[:,None] if ex>0 else X*(1+h0+(h-h0)*q)); poly(F,[p],col)
    for o in pol: poly(m,[r[2] for r in o])
    roi=(x0,y0,x1,y1)
    if hp>1.5 or e!=1 or dlo or dla: LL2[y0:y1,x0:x1]=9; globo(F,cam,sol,rot,nub*.35,1.,h,ex,m,roi,LL2,SH2); ll,sh=LL2,SH2
    else: ll,sh=LLB,SHB
    f=flag(c); b=g['b']; k=math.cos(rad(lt)); bw,bh=(b[2]-b[0])*k,(b[3]-b[1]); q=max(bw/960,bh/640); mx,my=(b[0]+b[2])/2,(b[1]+b[3])/2
    if c=='FR': q*=.92
    w3=v3(*st.get('ori',(lc,lt)))
    L.bandera(u8(m),f4(ll),f4(sh),None,u8(f),960,640,C.c_float(rad(lc+(mx-lc)*e+dlo)),C.c_float(rad(lt+(my-lt)*e+dla)),C.c_float(1/rad(960*q/k)),C.c_float(1/rad(640*q)),C.c_float(e),C.c_float(A),*[C.c_float(v) for v in w3],C.c_float(wr),0,C.byref(M),W,x0,y0,x1,y1,u8(F))
    if wr>.01:
        th=max(1,int(round(st.get('borde',3.4)*(1 if cam.al<1.3 else .62)))); col=(22,12,10); aa=cl(A*(1 if wr>8 else wr/.25))
        T=F if aa>.99 else F.copy()
        for o in pol:
            for X,z,s,v in o:
                i=np.round(s*Q).clip(-4e7,4e7).astype(np.int32)
                if v.all(): cv2.polylines(T,[i],True,col,th,cv2.LINE_AA,4)
                else:
                    ok=v&np.roll(v,-1); idx=np.where(ok)[0]; j=(idx+1)%len(i)
                    if len(idx): cv2.polylines(T,list(np.stack([i[idx],i[j]],1)),False,col,th,cv2.LINE_AA,4)
        if T is not F: F[:]=cv2.addWeighted(T,aa,F,1-aa,0)
# ------------ caras
EX=dict(meh=(.46,0,.0,0,.0),feliz=(.10,.18,.10,.9,0),enfado=(.30,-.10,-.42,-.55,0),sorpresa=(-.02,.42,.16,0,.35),triste=(.42,.10,.40,-.75,0),sueno=(.93,.02,.12,-.1,0),listo=(.52,.12,-.05,.75,0),miedo=(-.02,.34,.42,-.5,.12),alucina=(-.04,.5,.12,.6,.5),duda=(.28,.2,.22,-.25,0))
def cara(cx,cam,c,ex_,mir,boca,anc,bl,h=0.,esc=1.,dlo=0.,dla=0.,alfa=1.,apl=1.,exa=0.,tam=1.,pos=None):
    tam=tam*dict(JP=2.1,IT=1.25,NZ=2.0,CH=1.15,ID=1.5,GB=1.3,NO=1.6,VN=1.6,CL=1.8,PH=1.5).get(c,1.); g=G[c]; lo,la=(pos or dict(CA=(-107,62.3),EG=(29,27.6)).get(c) or g['c']); lo+=dlo; la+=dla; R=1+h+(exa*float(alt_([lo],[la])[0]) if exa>0 else 0)+.0005; X=v3(lo,la); nv=(cam.P-X*R); nv=nv@X/np.linalg.norm(nv)
    if nv<.12: return
    d=.01; k=math.cos(rad(la)); P,_=cam.pr(np.stack([X*R,v3(lo+math.degrees(d)/k,la)*R,v3(lo,la+math.degrees(d))*R])); e=(P[1]-P[0])/d; n=(P[2]-P[0])/d
    le,ln=np.linalg.norm(e),np.linalg.norm(n); mn=max(le,ln)*.72; e=e/le*max(le,mn); n=n/ln*max(ln,mn); r=rad(g['r'])*esc*tam*1.12
    rp=r*(np.linalg.norm(e)+np.linalg.norm(n))/2; tope=250
    if rp>tope: r*=tope/rp; rp=tope
    if rp<7: return
    if P[0][0]<-300 or P[0][0]>W+300 or P[0][1]<-300 or P[0][1]>H+300: return
    A=alfa*cl((nv-.12)/.15); cx.save(); cx.transform(ca.Matrix(e[0]*r,e[1]*r,-n[0]*r,-n[1]*r,P[0][0],P[0][1])); cx.scale(1/apl**.5,apl); cx.push_group()
    lid,bh,ba,so,mo=ex_; lw=max(.055,1.6/rp); ink=(.045,.04,.07); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.set_line_join(ca.LINE_JOIN_ROUND)
    lid=max(lid,bl); oy=-.26; rx,ry=.265,.375+max(0,-lid)*1.2
    for s in(-1,1):
        x=s*.36; cx.save(); cx.translate(x,oy); cx.scale(rx,ry); cx.arc(0,0,1,0,7); cx.restore(); cx.save(); cx.clip()
        yl=oy-ry+2*ry*cl(lid,0,1); 
        if lid<.9:
            cx.rectangle(x-1,yl,2,3); cx.set_source_rgb(.985,.985,1); cx.fill(); cx.rectangle(x-1,yl,2,.05); cx.set_source_rgba(.1,.1,.3,.16); cx.fill()
            cx.rectangle(x-1,yl,2,3); cx.clip(); px,py=x+mir[0]*.13,max(oy+mir[1]*.17,yl+.03)+(.05 if lid>.2 else 0); q=.128 if lid>-.03 else .098; cx.arc(px,py,q,0,7); cx.set_source_rgb(*ink); cx.fill(); cx.arc(px+q*.36,py-q*.38,q*.33,0,7); cx.set_source_rgb(1,1,1); cx.fill()
        cx.restore()
        if lid>.02: cx.save(); cx.translate(x,oy); cx.scale(rx,ry); cx.arc(0,0,1,0,7); cx.restore(); cx.save(); cx.clip(); cx.move_to(x-1,yl); cx.line_to(x+1,yl); cx.set_source_rgb(*ink); cx.set_line_width(lw*1.05); cx.stroke(); cx.restore()
        cx.save(); cx.translate(x,oy); cx.scale(rx,ry); cx.arc(0,0,1,0,7); cx.restore(); cx.set_source_rgba(1,1,1,.35); cx.set_line_width(lw*1.1+.05); cx.stroke_preserve(); cx.set_source_rgb(*ink); cx.set_line_width(lw*1.1); cx.stroke()
        by=oy-ry-.10-bh*.42; cx.move_to(x-.25,by-ba*.30*s); cx.curve_to(x-.1,by-.085-ba*.12*s,x+.1,by-.085+ba*.12*s,x+.25,by+ba*.30*s); cx.set_line_width(lw*1.55+.05); cx.set_source_rgba(1,1,1,.42); cx.stroke_preserve(); cx.set_source_rgb(*ink); cx.set_line_width(lw*1.55); cx.stroke()
    my=.42; bo=cl(max(boca,mo*.55)); 
    if bo<.07:
        w=.21+.07*abs(so); cx.move_to(-w,my-so*.075); cx.curve_to(-w*.45,my+so*.115,w*.45,my+so*.115,w,my-so*.075); cx.set_line_width(lw*1.3+.06); cx.set_source_rgba(1,1,1,.5); cx.stroke_preserve(); cx.set_line_width(lw*1.3); cx.set_source_rgb(*ink); cx.stroke()
    else:
        w=.13+.13*anc+.05*bo; hh=.05+.27*bo; t=-so*.05*cl(1-bo*.5); cx.move_to(-w,my+t); cx.curve_to(-w,my-hh*.75,w,my-hh*.75,w,my+t); cx.curve_to(w,my+hh*1.25,-w,my+hh*1.25,-w,my+t); cx.close_path(); p=cx.copy_path(); cx.save(); cx.clip(); cx.set_source_rgb(.25,.03,.06); cx.paint()
        cx.save(); cx.translate(0,my+hh*.98); cx.scale(w*.78,hh*.55); cx.arc(0,0,1,0,7); cx.restore(); cx.set_source_rgb(.95,.36,.42); cx.fill()
        if anc>.45 and bo>.25: cx.rectangle(-w*.8,my-hh*.9,w*1.6,hh*.52); cx.set_source_rgb(1,1,1); cx.fill()
        cx.restore(); cx.append_path(p); cx.set_line_width(lw*1.15); cx.set_source_rgb(*ink); cx.stroke()
    cx.pop_group_to_source(); cx.paint_with_alpha(A); cx.restore(); return P[0],rp
