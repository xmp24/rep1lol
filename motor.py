"""motor por capas: decorado fijo (1 vez por plano) + personajes y objetos animados con sombras reales"""
import json,os,sys,time
from sit import *
import sit
TM=json.load(open('tl.json')); LS={l['id']:l for l in TM['L']}; SC={s['k']:s for s in TM['S']}
T0=lambda i:LS[i]['t']; T1=lambda i:LS[i]['t']+LS[i]['d']
en=lambda t,a,b=None:T0(a)-.02<=t<(T1(b or a)+.25)
desde=lambda t,i,d=0:t-T0(i)-d
ANT=set()
def fin_decorado():
    """todo lo creado hasta aquí es fijo"""
    ANT.update(o.name for o in S.objects)
GO_={'br':gorra(),'gb':chistera,'fr':boina,'de':gafas}
R_={'us':.94,'mx':.86,'br':.84,'ar':.84,'ch':.66,'uy':.50,'ru':1.12,'cn':.92,'jp':.74,'in':.86,'it':.80,'fr':.80,'es':.82,'de':.84,'gb':.80,'co':.82,'cl':.80,'tr':.82,'tie':6.}
MO=dict(h=dict(sm=.95,cej=(.35,-.05),ojo=1.0),l=dict(sm=1.1,cej=(.5,-.1),ojo=.62),a=dict(sm=-.55,cej=(-.45,.48),ojo=.88),s=dict(sm=-.75,cej=(.45,-.42),ojo=.84),w=dict(sm=-.05,cej=(.95,-.05),ojo=1.20),d=dict(sm=.12,cej=(.05,.05),ojo=.86),p=dict(sm=.72,cej=(.25,.26),ojo=.74),f=dict(sm=-.62,cej=(.8,-.42),ojo=1.14))
MATP={}
class Actor:
    def __init__(s,c,x=0,y=0,z0=0,r=None,gorro=0,gira=0,cc=None):
        s.c,s.x,s.y,s.z0,s.g0=c,x,y,z0,gira; s.r=r or R_.get(c,.8); s.p=Pais(cc or c,s.r,GO_.get(c) if gorro==0 else gorro,m=MATP.get(c)); s.p.c=c; s.f=(ord(c[0])*7+ord(c[1])*3)%17*.37; s.xt=(x,y)
ACT={}
def reparto(**k):
    """c=(x,y[,z0[,gira]])"""
    for c,v in k.items(): c=c.rstrip('_'); ACT[c]=Actor(c,*v[:2],z0=v[2] if len(v)>2 else 0,gira=v[3] if len(v)>3 else 0,r=v[4] if len(v)>4 else None)
def propio(c,t,w,habla,r):
    """cada uno se mueve a su manera"""
    f=(sum(map(ord,c))%17)*.4; e=1. if habla else .45
    if c=='mx': w['salta']+=.12*e*abs(math.sin(t*4.4+f)); w['incl']+=.04*math.sin(t*4.4+f)
    elif c=='ar': w['incl']+=.10*e*math.sin(t*2.3+f)
    elif c=='br': w['incl']+=.13*e*math.sin(t*4.7+f); w['salta']+=.05*e*abs(math.sin(t*4.7+f)); w['gira']+=.12*e*math.sin(t*2.35)
    elif c=='us': w['salta']+=salto((t+f)%2.6,.3,.30*e,.5)
    elif c=='es': w['incl']+=.05*math.sin(t*1.2+f); w['ojo']*=.93
    elif c=='it': w['gira']+=.22*e*math.sin(t*4.1+f); w['incl']+=.09*e*math.sin(t*6.2); w['salta']+=.04*e*abs(math.sin(t*6.2))
    elif c=='fr': w['cab']+=-.10+.04*math.sin(t*1.5); w['incl']+=.05*math.sin(t*1.5+f)
    elif c=='gb': w['cab']+=-.04; w['x']+=.10*e*math.sin(t*1.1+f)
    elif c=='de': w['gira']+=.16*round(math.sin(t*1.5+f)); w['cab']+=.05*round(math.sin(t*.9))
    elif c=='ch': w['salta']+=.05*e*abs(math.sin(t*9+f))
    elif c=='jp': w['cab']+=.10*max(0,math.sin(t*1.1+f))**6
    elif c=='cn': w['incl']+=.05*math.sin(t*.9+f)
    elif c=='in': w['salta']+=.10*e*abs(math.sin(t*3.4+f)); w['incl']+=.09*e*math.sin(t*3.4+f)
    elif c=='co': w['incl']+=.09*e*math.sin(t*3.1+f)
    elif c=='cl': w['incl']+=.07*e*math.sin(t*2.6+f); w['salta']+=.04*e*abs(math.sin(t*5.2))
    elif c=='uy': w['salta']+=.16*e*abs(math.sin(t*6.5+f))
    elif c=='ru': w['incl']+=.05*e*math.sin(t*1.3+f)
    elif c=='tr': w['incl']+=.06*e*math.sin(t*1.8+f); w['cab']+=.03*math.sin(t*2)
MIRON=[True]
def encara(A,w):
    """la cara nunca se va del lado que ve la cámara"""
    if not MIRON[0]: return
    x,y=A.x+w['x'],A.y+w['y']; g=math.atan2(CAM.location.x-x,max(.3,y-CAM.location.y)); g=cl(g,-1.,1.); l=.60 if w['incl']<.8 else .3; w['gira']=min(max(w['gira'],g-l),g+l)
    if abs(w['incl'])<.8: w['incl']=cl(w['incl'],-.42,.42)
    w['cab']=cl(w['cab'],-.16,.20)
def anda(c,t,A,w,h,FX):
    """si se desplaza por el suelo, bota y se inclina: nada de resbalar"""
    if not FX: return
    v=dict(x=0,y=0,z=0,salta=0,incl=0,gira=A.g0,cab=0,mira=(0,0),op=None,sm=.55,cej=(.15,0),ojo=.96,w=.33,apl=0,tl=0,lado=0,oculto=False,r=1); propio(c,t-1/15,v,h,A.r); 
    try: FX(c,t-1/15,v)
    except Exception: return
    if v.get('oculto') or w.get('oculto'): return
    dx,dy=(w['x']-v['x'])*15,(w['y']-v['y'])*15; s=math.hypot(dx,dy)
    if not .5<s<30: return
    k=min(1,(s-.5)/1.5); w['incl']+=.16*k*cl(dx/3,-1,1); w['salta']=max(w['salta'],.20*k*abs(math.sin(t*9.5+A.f)))
CUR=[None,None]
def hablante(t,L):
    """quién habla ahora y quién habló antes"""
    a=b=None
    for l in L:
        if l['t']-.05<=t: 
            if l['c']!='na': b=a if a and a['c']!=l['c'] else b; a=l
    ac=a if a and t<a['t']+a['d']+.12 else None
    return ac,a
def actua(t,k,FX=None,quietos=(),foco=None):
    """coloca a todo el reparto. FX(c,t,w) retoca la pose; w['x'],['y'] se suman"""
    L=SC[k]['L']; ac,ul=hablante(t,L); 
    for c,A in ACT.items():
        h=ac is not None and ac['c']==c; w=dict(x=0,y=0,z=0,salta=0,incl=0,gira=A.g0,cab=0,mira=(0,0),op=None,sm=.55,cej=(.15,0),ojo=.96,w=.33,apl=0,tl=0,lado=0,oculto=False,r=1)
        if h: w.update({q:v for q,v in MO[ac['m']].items()}); g=t-ac['t']; w['salta']+=salto(g,-.02,.16,.32); w['mira']=(.25*math.sin(t*1.7+A.f),.05); w['gira']+=.10*math.sin(t*1.9+A.f)
        else:
            q=ul if ul and ul['c']!=c and ul['c'] in ACT else None
            if q and t<q['t']+q['d']+1.0: d=ACT[q['c']].x+0-A.x; w['mira']=(cl(d*.45,-1,1),.05); w['gira']+=cl(d*.10,-.42,.42); 
            else: w['mira']=(.7*math.sin(t*.7+A.f*2),.15*math.sin(t*.9+A.f)); w['gira']+=.12*math.sin(t*.6+A.f)
            if ul and ul['c']==c and t<ul['t']+ul['d']+1.2: w.update(sm=MO[ul['m']]['sm']*.7,cej=MO[ul['m']]['cej'])
            if q and q['m'] in 'as' : w['cej']=(.4,-.15)
            if q and q['m']=='h': w['sm']=.7
            w['op']=0
        propio(c,t,w,h,A.r)
        if FX: FX(c,t,w)
        anda(c,t,A,w,h,FX)
        encara(A,w)
        if w.pop('oculto'): A.p.fuera(); continue
        x,y,z=A.x+w.pop('x'),A.y+w.pop('y'),A.z0+w.pop('z'); A.xt=(x,y); rr=w.pop('r'); A.p.r=A.r*rr
        A.p.pon((x,y),t,z0=z,fase=A.f,**w)
# ---------- cámaras
def cerca(c,off=.35,dist=5.2,alto=.25,lens=46,t=None):
    A=ACT[c]; z=A.z0+A.r*1.02; return ((A.x+off*A.r*2,A.y-dist*A.r/.8,z+alto),(A.x+off*.35,A.y,z+.05),lens)
def dos(a,b,lens=40,d=None,alto=.35):
    A,B=ACT[a],ACT[b]; mx,my=(A.x+B.x)/2,(A.y+B.y)/2; an=abs(A.x-B.x)+A.r+B.r+.8; z=max(A.z0+A.r,B.z0+B.r); D_=d or max(4.4,an*lens/36*1.02); return ((mx+.12*an,min(A.y,B.y)-D_,z+alto),(mx,my,z+.05),lens)
# ---------- planos
def planos(k,CAM,W,def_n=None):
    """devuelve [(t0,t1,(p,o,l),mov)] del tramo k. CAM[id]= spec o lista de (frac,spec); spec: 'w0' | 'c' | ('d',a,b) | (p,o,l)"""
    s=SC[k]; L=s['L']; R=[]; n=0; ult=None; FXC=json.load(open(f'fix/{k}.json')) if os.path.exists(f'fix/{k}.json') and not os.environ.get('SINFIX') else {}
    for i_,v_ in FXC.items(): CAM[i_]=tuple(tuple(q) if isinstance(q,list) else q for q in v_)
    for i,l in enumerate(L):
        a=s['t0'] if i==0 else l['t']-.10; b=s['t1'] if i==len(L)-1 else L[i+1]['t']-.10; q=CAM.get(l['id'])
        if q is None: q='w%d'%(n%len(W)) if l['c']=='na' or l['c'] not in ACT else 'c'
        if l['c']=='na': n+=1
        if not isinstance(q,list): q=[(0,q)]
        for j,(f,c) in enumerate(q):
            x=a+(b-a)*f; y=a+(b-a)*(q[j+1][0] if j+1<len(q) else 1)
            if c=='c' or (isinstance(c,tuple) and c[0]=='c'): v=(c[1] if isinstance(c,tuple) else None) or l['c']; kw=c[2] if isinstance(c,tuple) and len(c)>2 else {}; kw={'off':(.42 if (i%2) else -.42),**kw}; c=cerca(v,**kw)
            elif isinstance(c,str): c=W[int(c[1:])%len(W)]
            elif c[0]=='d': c=dos(*c[1:])
            if R and ult==c and j==0: R[-1][1]=y
            else: R.append([x,y,c])
            ult=c
    return [(x,y,c,('in','out','izq','der')[(int(x*3)+m)%4]) for m,(x,y,c) in enumerate(R)]
W_,H_=2080,1170
def prep2(sp,W=W_,H=H_):
    prep(W,H,sp); S.cycles.adaptive_threshold=.03; S.cycles.max_bounces=4
def capa(o,modo):
    o.is_shadow_catcher=modo=='s'; o.is_holdout=modo=='h'
def suelo(o):
    try: bb=[o.matrix_world@Vector(v) for v in o.bound_box]
    except Exception: return False
    x0,x1=min(b.x for b in bb),max(b.x for b in bb); y0,y1=min(b.y for b in bb),max(b.y for b in bb); z0,z1=min(b.z for b in bb),max(b.z for b in bb)
    return o.type=='MESH' and y0<6 and y1>-6 and x0<7 and x1>-7 and (x1-x0)*(y1-y0)>.35
def dof(c,t,on=True):
    p,o,l=c; cd.dof.use_dof=on; cd.dof.focus_distance=(Vector(o)-Vector(p)).length; cd.dof.aperture_fstop=2.0 if l>43 else 3.4
def ponc(c): p,o,l=c; p,o=Vector(p),Vector(o); CAM.location=p; CAM.rotation_euler=(o-p).to_track_quat('-Z','Y').to_euler(); cd.lens=l
def corre2(PL,pinta,ESC=None):
    """modos:  f WxHxSP t…  (fotogramas enteros)  |  v f0 f1 (trozo final, capas + codificado)  |  p WxHxSP (uno por plano)"""
    m=sys.argv[2]
    if m=='q':   # ¿algo del decorado fijo se mueve?
        fi=[o for o in S.objects if o.name in ANT]; mal={}
        for p in PL:
            z=None
            for u in (.05,.35,.65,.95):
                pinta(p[0]+(p[1]-p[0])*u); C.view_layer.update(); q=[(tuple(round(v,3) for r in o.matrix_world for v in r),o.hide_render) for o in fi]
                if z:
                    for o,a,b in zip(fi,z,q):
                        if a!=b and not(a[0][11]<-15 and b[0][11]<-15): mal.setdefault(round(p[0],1),set()).add(o.name)
                z=q
        print('QUIETO',ESC,{k:(len(v),sorted(v)[:4]) for k,v in mal.items()}); return
    if m=='c': import revisa; revisa.main(ESC,PL,pinta); return
    din=[o for o in S.objects if o.name not in ANT]; fij=[o for o in S.objects if o.name in ANT and o.type in('MESH','CURVE','FONT')]
    def plano(t): return next((p for p in PL if p[0]-1e-6<=t<p[1]),PL[-1])
    if m=='n':
        for p in PL: pinta(p[0]+.01); pinta((p[0]+p[1])/2); ponc(p[2])
        print('BIEN',ESC,len(PL),'planos',len(fij),'fijos',len(din),'moviles'); return
    if m in('f','p') and 1:
        W,H,sp=map(int,sys.argv[3].split('x')); prep2(sp,W,H); os.makedirs('fr',exist_ok=True); TT=[float(a) for a in sys.argv[4:]] if m=='f' else [p[0]+(p[1]-p[0])*.62 for p in PL]
        for t in TT: z=time.time(); pinta(t); p=plano(t); ponc(p[2]); dof(p[2],t); C.view_layer.update(); S.render.filepath=os.path.abspath(f'fr/{ESC}_{t:08.2f}.jpg'); bpy.ops.render.render(write_still=True); print('CUADRO',round(t,2),round(time.time()-z,1),flush=True)
        return
    final(m,PL,pinta,ESC,din,fij,plano)
ESPEJO=None   # (fuerza, altura del suelo, desenfoque) en suelos brillantes
def final(m,PL,pinta,ESC,din,fij,plano):
    """v f0 f1 → v.mp4 · g [t…] → fotogramas fr/K_t.jpg (uno por plano si no se dan)"""
    import numpy as np,cv2,subprocess,gl
    RAP=float(os.environ.get('TAM','1')) if m=='g' else 1.; RW,RH=int(W_*RAP),int(H_*RAP); SPB=int(os.environ.get('SPB','40')); I=S.render.image_settings; G=None; placas={}
    luces=[o for o in din if o.type=='LIGHT']; dv=[o for o in din if o.type in('MESH','CURVE','FONT')]
    def cerca_(o):
        bb=[o.matrix_world@Vector(v) for v in o.bound_box]; x0,x1=min(b.x for b in bb),max(b.x for b in bb); y0=min(b.y for b in bb); z1=max(b.z for b in bb); y1=max(b.y for b in bb)
        return x1>-14 and x0<14 and y0<LEJOS and y1>-14 and z1>-3
    def placa(p,t):
        ponc(p[2]); dof(p[2],t); g=[(o,o.hide_render) for o in dv]
        for o in dv: o.hide_render=True
        prep(RW,RH,SPB); S.cycles.adaptive_threshold=.045; S.cycles.denoising_quality='HIGH'; S.cycles.max_bounces=4; S.cycles.sample_clamp_indirect=4; I.file_format='PNG'; I.color_mode='RGB'; I.color_depth='16'; I.compression=5; C.view_layer.update(); S.render.filepath=os.path.abspath('_b.png'); z=time.time(); bpy.ops.render.render(write_still=True)
        for o,h in g: o.hide_render=h
        print('FONDO',round(t,2),round(time.time()-z,1),flush=True); return cv2.imread('_b.png',cv2.IMREAD_UNCHANGED)[:,:,:3].astype(np.float32)/65535
    def guarda(p,t,e):
        import hashlib
        q=hashlib.md5(repr((ESC,[round(float(v),3) for v in (*p[2][0],*p[2][1],p[2][2])],e,RW)).encode()).hexdigest()[:10]; f=f'bg/{ESC}_{q}.jpg'; os.makedirs('bg',exist_ok=True)
        if os.path.exists(f): print('FONDO guardado',f,flush=True); return cv2.imread(f,cv2.IMREAD_UNCHANGED)[:,:,:3].astype(np.float32)/255
        B=placa(p,t); cv2.imwrite(f,np.clip(B*255+.5,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,98,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444]); return B
    def raiz(o):
        while o.parent: o=o.parent
        return o
    def capa_gl(B,p,t):
        nonlocal G
        C.view_layer.update()
        if G is None:
            R=[o for o in fij if cerca_(o)]; print('GL',len(dv),'vivos',len(R),'de',len(fij),'fijos',flush=True)
            for o in R:
                bb=[o.matrix_world@Vector(v) for v in o.bound_box]; z1=max(b.z for b in bb)
                if ESPEJO and abs(z1-ESPEJO[1])<.06: o['c']='suelo'
            G=gl.GL(RW,RH,dv,R,None,None)
        b=B[int(RH*.72):].reshape(-1,3).mean(0)[::-1]**2.2; G.luces(tuple(np.clip(b+.02,0,1)),(0,.5,1),.07)
        vis=[]
        for r in G.V:
            o=r['o']
            if o.hide_render: continue
            q=raiz(o); mw=o.matrix_world
            if q.location.z<-15 or mw.translation.z<-15 or max(mw.to_scale())<.004: continue
            vis.append(r)
        E=[(*A.p.g.location,A.p.r*.96) for A in ACT.values() if A.p.g.location.z>-10]; po,ob,l=p[2]; d=min(math.dist(po,ob),14); cen=(ob[0],ob[1],max(0,min(ob[2],2))); R_=max(3.6,min(11,d*.95))
        im,RF=G.pinta(CAM.matrix_world,cd.lens,vis,E,cen,R_,False,(ESPEJO[1],1) if ESPEJO else None)
        if RF is not None: r=cv2.GaussianBlur(RF[0].astype(np.float32)/255,(0,0),ESPEJO[2]*RAP); k=cv2.GaussianBlur(RF[1],(3,3),0).astype(np.float32)/255*ESPEJO[0]; r=cv2.resize(r*k[...,None],(RW,RH)); B=B*(1-r[:,:,3:4])+r[:,:,2::-1]
        a=im[:,:,3:4].astype(np.float32)/255; return im[:,:,2::-1].astype(np.float32)/255+B*(1-a)
    def cuadro(t):
        p=plano(t); ponc(p[2]); pinta(t); k=(p[0],ESTADO(t))
        if k not in placas: placas.clear(); placas[k]=guarda(p,t,k[1])
        ponc(p[2]); cd.dof.use_dof=False; im=capa_gl(placas[k],p,t)
        u=(t-p[0])/max(.5,p[1]-p[0]); u=.5-.5*math.cos(math.pi*cl(u)); D_=p[1]-p[0]; am=min(1,D_/3.2); mv=p[3]; e0=1920/W_; k,dx,dy=e0,0,0
        if mv=='in': k=1-(1-e0)*am*u
        elif mv=='out': k=e0+(1-e0)*am*u
        else: k=e0; dx=(W_-1920)/2*(1 if mv=='der' else -1)*(2*u-1)*am
        sk=vibra(t); cw,ch=W_*k,H_*k; x0=(W_-cw)/2+dx+sk[0]; y0=(H_-ch)/2+sk[1]; x0=min(max(0,x0),W_-cw); y0=min(max(0,y0),H_-ch); w,h=int(1920*RAP),int(1080*RAP); M=np.array([[w/(cw*RAP),0,-x0*w/cw],[0,h/(ch*RAP),-y0*h/ch]],np.float32); im=cv2.warpAffine(im,M,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
        return np.clip(im*255+(np.random.default_rng(int(t*30)).random(im.shape,np.float32)-.5)*.9,0,255).astype(np.uint8)
    if m=='g':
        os.makedirs('fr',exist_ok=True)
        for t in ([float(a) for a in sys.argv[3:]] or [p[0]+(p[1]-p[0])*.62 for p in PL]): z=time.time(); cv2.imwrite(f'fr/{ESC}_{t:08.2f}.jpg',cuadro(t),[1,93]); print('CUADRO',round(t,2),round(time.time()-z,2),flush=True)
        return
    f0,f1=int(sys.argv[3]),int(sys.argv[4])
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-g','30','-bf','2','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','v.mp4'],stdin=subprocess.PIPE)
    for f in range(f0,f1): z=time.time(); ff.stdin.write(cuadro(f/30).tobytes()); print('CUADRO',f,round(time.time()-z,2),flush=True)
    ff.stdin.close(); ff.wait()
LEJOS=14.
ESTADO=lambda t:0
from bpy_extras.object_utils import world_to_camera_view as _wcv
def franja(din):
    """alto de la imagen que ocupan los objetos móviles (con margen para sombras)"""
    a,b=1.,0.
    for o in din:
        if o.type not in('MESH','CURVE','FONT') or o.hide_render: continue
        m=o.matrix_world; 
        if m.translation.z<-15: continue
        for v in o.bound_box:
            u=_wcv(S,CAM,m@Vector(v))
            if u.z<=0: return 0.,1.
            if -.3<u.x<1.3: a=min(a,u.y); b=max(b,u.y)
    if b<=a: return 0.,.05
    return max(0.,min(.95,round(a-.10,2))),min(1.,max(.05,round(b+.05,2)))
SAC=[]   # (t,fuerza px)
def vibra(t):
    s=[0,0]
    for a,f in SAC:
        g=t-a
        if 0<g<1.2: e=f*math.exp(-4.5*g); s[0]+=e*math.sin(g*47); s[1]+=e*math.cos(g*55)
    return s
# ---------- objetos sencillos
def lejos(o): o.location=(0,0,-90)
def pop(o,t,t0,P,esc=1.,t1=None,rot=None):
    """aparece con rebote en t0 (y se va en t1)"""
    g=t-t0
    if g<=0 or (t1 and t>t1+.25): lejos(o); return
    k=esc*mue(g,2.1,7); 
    if t1 and t>t1: k*=max(.01,1-(t-t1)/.25)
    o.location=P; o.scale=(max(.01,k),)*3
    if rot is not None: o.rotation_euler=rot
_g={}
def grupo(f,*a,**k): g=vac(0,0,-90); f(g,*a,**k); return g
def rot3(s,tam,col,ex=.12): return texto3(s,0,0,-90,tam,mat(col,.35,co=.5,em=.25),None,ex)
