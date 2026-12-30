import sys,importlib,time
from mot3 import *
import e1,e2,e3,e4,e5
E=dict(e1.E);K=list(e1.KA)
for q in(e2,e3,e4):E.update(q.E);K+=q.KA
K=[k for k in K];K.sort(key=lambda k:k[0])
SC=[]
for l in TL['L']:
    if l['sc'] not in[x[0] for x in SC]:SC.append((l['sc'],l['a']))
ENT=dict(o=0,a=.05);CO=[(k,0 if i==0 else t-ENT.get(k,.45)) for i,(k,t) in enumerate(SC)]
def alt_(w,la):return min(2.62,rad(w)*math.cos(rad(la))*.8167)
def cam(t):
    """viaja sobre la esfera: arco, subida de altura según la distancia y deriva constante"""
    if t<=K[0][0]:k=K[0];lo,la,w,ti,ro=k[1:6];al=alt_(w,la)
    else:
        for a,b in zip(K,K[1:]):
            if a[0]<=t<b[0]:break
        else:a=b=K[-1]
        f=eio((t-a[0])/(b[0]-a[0])) if b[0]>a[0] else 1;A,B=GG.v3(a[1],a[2]),GG.v3(b[1],b[2]);X=GG.slerp(A,B,f);lo,la=GG.lonlat(X);z0,z1=math.log(alt_(a[3],a[2])),math.log(alt_(b[3],b[2]));dd=math.acos(max(-1,min(1,float(A@B))));hu=cl(math.log(max(1,(dd+.02)*1.05/max(math.exp(z0),math.exp(z1)))),0,1.6);al=min(2.62,math.exp(lerp(z0,z1,f)+hu*math.sin(math.pi*f)));ti=lerp(a[4],b[4],f)
    pi=(7+ti*.85)*(1-ss((al-.75)/.6));he=(5*math.sin(t*.13))*(1-ss((al-1.2)/.6));q=0,0
    for t0,am in TB:
        x=t-t0
        if 0<x<.6:z=am*(1-x/.6)**2;q=q[0]+z*math.sin(t*83),q[1]+z*math.cos(t*71)
    al*=1+.012*math.sin(t*.45);w=math.degrees(al/.8167/max(.05,math.cos(rad(la))))
    return GG.Cam(lo+al*1.6*math.sin(t*.33),la-al*2.0*(al<.9)+al*1.0*math.sin(t*.27),al,pi,he,*q),lo,la,w
FU=dict(o='',a='CZ SK',b='CZ SK',c='EG SY',d='NO SE',e='MY SG',f='CO VE EC PA',g='GT HN SV NI CR',h='DE',i='AT HU CZ SK SI HR BA',j='IN PK BD',k='SI HR BA RS ME MK XK',l='SD SS IN PK BD KP KR',m='EE LV LT BY MD GE AM AZ TM UZ TJ KG KZ RU UA',n='')
FU={k:set(x.split()) for k,x in FU.items()};URS=FU['m']
def fuera(k,t):
    if k=='o':return URS if t<T0['x3']-.1 else {'EG','SY'} if t<T0['x4']-.1 else FU['i'] if t<T0['x6']-.05 else ()
    if k=='l':return FU['l'] if t<T0['l2'] else ({'IN','PK','BD'} if t<e4.TK-.2 else {'KP','KR'} if t<T0['l3']+.1 else {'SD','SS'})
    return FU[k]
SUST=('IN','PK','RU','UA');VEC=sorted([c for c in GG.G if len(c)==2 and c not in SUST and c!='AQ']+['x_'+k for k in SUST]+['x_KAS'],key=lambda c:-GG.G[c]['r']);[FLG.__setitem__('x_'+k,k) for k in SUST]
def vecinos(F,v,t,fu,color,mudos=()):
    """países que no actúan: apagados (o encendidos en los planos de todo el mundo) y con cara"""
    cam=v.cam;al=cam.al;J=[];FLG['x_KAS']='#8a93a0'
    for k in SUST:FLG['x_'+k]=k
    for c in VEC:
        g=GG.G[c];n=c[2:] if c[:2]=='x_' else c
        if n in fu:continue
        X=GG.v3(*g['c'])
        if float(X@cam.P)/cam.d<(1/cam.d)-.12-rad(g['r']) or (g['r']*.0175*cam.px<3.5*Z and al>.5):continue
        if al<.5:
            p,_=cam.p1(X);R_=rad(max(g['b'][2]-g['b'][0],g['b'][3]-g['b'][1]))*cam.px
            if not(-R_<p[0]<PW+R_ and -R_<p[1]<PH+R_):continue
        J.append((c,dict(h=al*.005,onda=9.,esc=1.,u=9,alfa=1.)))
    if not J:return
    F1=F.copy()
    for c,s_ in J:GG.pais(F1,cam,c,s_)
    if color<1:
        D_=(cv2.absdiff(F,F1).max(2)>0).astype(np.uint8);g_=cv2.convertScaleAbs(cv2.cvtColor(F1,cv2.COLOR_BGR2GRAY),alpha=.46,beta=16);K_=cv2.addWeighted(cv2.merge([cv2.convertScaleAbs(g_,alpha=1.16),g_,cv2.convertScaleAbs(g_,alpha=.95)]),.86,F1,.10,0);K_=cv2.addWeighted(K_,1-color,F1,color,0) if color>0 else K_;cv2.copyTo(K_,D_,F)
    else:F[:]=F1
    n=0
    with_=[]
    for c,s_ in J:
        g=GG.G[c];r=g['r']*.0175*cam.px
        if r<30*Z or n>=9 or c=='x_KAS' or c[-2:] in mudos:continue
        p,_=cam.p1(GG.v3(*(A3.POS.get(c) or g['c'])))
        if not(70*Z<p[0]<PW-70*Z and 60*Z<p[1]<PH-60*Z) or (p[0]<680*Z and p[1]<270*Z):continue
        with_.append(c);n+=1
    if with_:
        CA.mark_dirty()
        for c in with_:h=sum(map(ord,c));CX.save();A3.cara(CX,cam,c,A3.EX['duda' if color<1 else 'feliz'],(.5*math.sin(t*.8+h),.3*math.sin(t*.6+h)),0,.5,_p(h,t),dict(tcara=.8,u=9),.92);CX.restore()
        CA.flush();vuelca()
def _p(h,t):p=(t+h*.37)%3.3;return math.sin(cl(p/.16)*math.pi) if p<.16 else 0
def nk_(t):return e2.NK(t) if T0['h1']<=t<T0['i1'] else e4.NK(t) if t>=T0['m13'] else 0.
PV=GG
_v=open(R0+'/v.py').read();N3=dict(np=np,cv2=cv2,math=math,W=PW,H=PH,Z=Z,FOCO=GG.FOCO,L=GG.L)
_r=np.random.RandomState(7);ST=_r.normal(size=(3200,3));ST/=np.linalg.norm(ST,axis=1)[:,None];N3.update(ST=ST,SM=_r.random(3200)**3.2)
exec(_v[_v.index('yy,xx=np.mgrid'):_v.index('NIEB=[')],N3);exec(_v[_v.index('def brillo_(F):'):_v.index('# ---------- subt')],N3)
MUNDO={'l','n'}
def cuadro(t):
    k=[x for x,t0 in CO if t>=t0-1e-6][-1];ca_,lo,la,w=cam(t);v=V3(ca_,lo,la,w);Q.t=t;Q.cam=ca_;Q.v=v;al=ca_.al;OV[:]=0
    u=cl((math.log(al)-math.log(.004))/(math.log(.4)-math.log(.004)));E3.ex=(1.6+6*u*u)*(1-ss((al-.5)/.42))/6371000;E3.ex=0 if E3.ex*6371000<.05 else E3.ex;E3.hm=4900.;E3.rot=t*.0006
    nk=nk_(t);E3.noche=nk;sd=GG.v3(lo-38,la*.4+16);sn=-ca_.P/ca_.d;so=sd*(1-nk)+sn*nk;E3.sol=(so/np.linalg.norm(so)).astype(np.float32)
    F=N3['espacio'](ca_,t);GG.globo(F,ca_,.42*ss((al-.5)/.7)*(1-nk));GG.fronteras(F,ca_,.50);Q.F=F
    todo=ss((al-1.5)/.5) if k=='n' or (k=='o' and False) else 0
    vecinos(F,v,t,fuera(k,t),todo,URS|{'EG','SY'} if k in'on' or (k=='m' and t>T0['m13']) else ());F[:]=cv2.add(F,cv2.convertScaleAbs(N3['rayos'](t),alpha=.35+.5*ss((al-.6)/.8))) if al>.25 else F;N3['brillo_'](F)
    c=CV;c.resetMatrix();c.save();c.scale(Z,Z)
    E[k](_Esc(c),v,t)
    if k in e5.E:e5.E[k](_Esc(c),v,t)
    c.restore();vuelca();F=cv2.multiply(F,N3['VIG'],scale=1/255)
    if t>DUR-.3:F=cv2.convertScaleAbs(F,alpha=max(0,(DUR-t)/.3))
    return F
class _M:
    def __init__(s,m):s.m=m
    def getTranslateX(s):return s.m.getTranslateX()
def _Esc(c):return c
def foto(ts,o,cols=4,esc=.33):
    L=[]
    for t in ts:
        z=time.time();q=cv2.resize(cuadro(t),(int(1920*esc),int(1080*esc)),interpolation=cv2.INTER_AREA);cv2.putText(q,f'{t:.1f}',(4,q.shape[0]-6),0,.5,(0,255,255),1);L.append(q);print(round(t,1),round(time.time()-z,1),flush=True)
    while len(L)%cols:L.append(L[0]*0)
    cv2.imwrite(o,np.vstack([np.hstack(L[i:i+cols]) for i in range(0,len(L),cols)]),[1,90])
if __name__=='__main__':
    if sys.argv[1]=='foto':foto([float(x) for x in sys.argv[3:]],sys.argv[2])
    elif sys.argv[1]=='sfx':json.dump(sorted(SFX),open(R0+'/sfx.json','w'));print(len(SFX))
    else:
        import subprocess;a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{PW}x{PH}','-r','60','-i','-','-c:v','libx264','-preset','medium','-crf',os.environ.get('CRF','19'),'-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60',o],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(cuadro(i/60).tobytes());(i%60==0) and print(i,flush=True)
        p.stdin.close();sys.exit(p.wait())
