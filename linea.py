"""línea de tiempo pura (sin Blender): posiciones, cámara y sucesos"""
import json,math,random
from guiones import G as GU
from mates import cl,ss,eo,mue
FPS=30; Z0=2.2; CU=1.7; XH,XG,XT=0.,3.2,-3.25
PASO=3/7   # 140 pulsos por minuto: la música del ejemplo
NB={1:2,2:3,3:4,4:6}
class L:
    def __init__(s,k):
        g=s.g=GU[k]; s.k=k; b=0; s.D=[]; s.cam=[]; s.bad=[]; s.ok=[]; s.cur=[]; s.exH=[(0,'susto')]; s.exG=[(0,'feliz')]; s.reg=None; s.cta=None; s.swap=1e9; s.suel=1e9; ci=-1; s.pr=[]
        T=lambda b:round(b*PASO*FPS)/FPS
        for e in g['g']:
            e=list(e); j={'S':3,'K':1,'B':1,'R':1,'Q':2}.get(e[0])
            if j: e[j]=NB[e[j]]+(0 if e[0]!='S' else max(0,math.ceil((.42+len(e[2])/20.)/PASO-NB[e[j]])))
            o=e[0]; t=T(b)
            if o=='S':
                _,w,tx,n,ex,cam,*r=e; t2=T(b+n); s.D.append(dict(t=t,e=t2,w=w,s=tx,ex=ex)); s.cam.append((t,cam)); (s.exH if w=='H' else s.exG).append((t,ex)); b+=n
                if r: s.pr+= [(t,t2,p,w) for p in r[0].split('+')]
                ot=s.exG if w=='H' else s.exH; re=dict(euforia='miedo' if w=='G' else 'duda',susto='sorpresa',enfado='sorpresa',ilusion='duda',listo='duda',orgullo='meh').get(ex,'duda'); ot.append((t+.25,re))
            elif o=='R': s.reg=(t,T(b+e[1])); s.cam.append((t,'W')); s.exH.append((t,'miedo')); s.exG.append((t,'decidido')); b+=e[1]
            elif o=='Q': ci=e[1]; s.cur.append((t,ci)); s.cam.append((t,'T')); b+=e[2]
            elif o=='B': s.bad.append((t,T(b+e[1]),e[2] if len(e)>2 else g['mal'])); s.cam.append((t,'W')); s.exH.append((t,'susto')); s.exG.append((t+.1,'verguenza')); b+=e[1]
            elif o=='K': s.ok.append((t,T(b+e[1]),e[2] if len(e)>2 else g['bien'],ci)); s.cam.append((t,'W')); s.exH.append((t,'euforia')); s.exG.append((t,'euforia')); b+=e[1]
            elif o=='C': s.cta=[T(b+i) for i in range(e[1]+1)]; s.cam.append((t,'C')); s.exH.append((t,'susto')); s.exG.append((t,'miedo')); b+=e[1]
            elif o=='X':
                if e[1]=='cambio': s.swap=t
                else: s.suel=t
        s.fin=T(b); s.N=round(s.fin*FPS); s.b=b
        for q in(s.exH,s.exG): q.sort(key=lambda a:a[0])
        s.paso=6.6/len(s.bad)
    # alturas ---------------------------------------------------------------
    def zh(s,t):
        """altura del centro de quien cuelga"""
        if t>=s.swap: u=t-s.swap; return 14-9.0*cl(u/.62)**2-(.5*math.exp(-5*(u-.62))*math.sin((u-.62)*16) if u>.62 else 0)
        z=14.5-5.5*cl(t/.62)**2-(.55*math.exp(-5*(t-.62))*math.sin((t-.62)*16) if t>.62 else 0)
        for a,*_ in s.bad:
            u=t-a-.12
            if u>0: z-=s.paso*cl(u/.24)**2+(.45*math.exp(-5.5*(u-.24))*math.sin((u-.24)*17) if u>.24 else 0)
        a=s.ok[-1][0]; u=t-a-.15
        if u>0: z+=5.2*ss(u/.9)
        if t>s.suel: u=t-s.suel; z-=.5*15*u*u
        return z
    def sw(s,t): return .07*math.sin(t*1.9)+sum(.16*math.exp(-1.8*(t-a))*math.sin((t-a)*6.5) for a in [0.]+[b[0]+.12 for b in s.bad]+[s.swap] if t>a)
    def n(s,t): return sum(1 for a,*_ in s.ok if t>=a+.30)
    def zg(s,t):
        """centro de quien adivina (radio 1), con salto al acertar"""
        z=Z0+1
        for a,_,_,i in s.ok:
            h=CU if i<4 else 1.45; u=(t-a)/.62
            if u>=1: z+=h
            elif u>0: z+=h*ss(u)+1.5*4*u*(1-u)
        for d in s.D:
            if d['w']=='G' and d['ex'] in('euforia','enfado') and d['t']<=t<d['e'] and t<s.swap: v=((t-d['t'])/.32); z+=.42*4*(v%1)*(1-v%1) if v<3 else 0
        return z
    def talla(s,t):
        k=1.
        for a,*_ in s.ok:
            u=t-a-.62
            if 0<u<.7: k-=.22*math.exp(-6*u)*math.cos(u*20)
        return k
    # cámara -----------------------------------------------------------------
    def _c(s,c,t,t0):
        """(cx, cz, ancho visible); el sujeto queda en el 42 % de la altura"""
        h,g=s.zh(t),s.zg(t); q=1-.035*min(3,t-t0)
        if c=='cae': return .1,h-1.2,5.0*q+1.4*math.exp(-3*(t-t0))
        if c=='caeya': return 0,s.zh(s.suel)-1.6-3.2*ss((t-t0)/.8),8.0
        if c=='H': return .06,h-.95,4.5*q
        if c=='G': return XG-.12,g-.95,4.5*q
        if c=='C': return .0,h-.95,(4.6-.25*((t-t0)/.65))
        if c=='T':
            i=[i for a,i in s.cur if a<=t+1e-6][-1]; z=Z0+CU*i+(.85 if i<4 else .72); return XT,z-.35,(3.5 if i<4 else 5.0)*q
        lo,hi=min(h,g)-1.6,max(h,g)+2.6; al=max(17.2,(hi-lo)*1.12); return 0,(lo+hi)/2-.4,al*9/16*q
    def camara(s,t):
        i=max(k for k,(a,_) in enumerate(s.cam) if a<=t+1e-6); a,c=s.cam[i]; p=s._c(c,t,a)
        if i and a not in(s.swap,s.suel):
            u=(t-a)/.26
            if u<1 and s.cam[i-1][1]!=c: o=s._c(s.cam[i-1][1],t,s.cam[i-1][0]); u=1-(1-cl(u))**3; p=tuple(x+(y-x)*u for x,y in zip(o,p))
        x,z,w=p; j=sum(.22*math.exp(-6*(t-a))*math.sin((t-a)*48) for a in [b[0]+.36 for b in s.bad]+[.62,s.swap+.62]+[k[0]+.62 for k in s.ok] if t>a)
        return x+.05*math.sin(t*.9)*w/8,z+.05*math.sin(t*1.3)*w/8+j*w/9,w
    LEN=50.; SENS=36.
    def cam3(s,t):
        x,z,w=s.camara(t); d=w*s.LEN/s.SENS; return (x+.10*w,-d,z+.06*w),(x,0,z)
    def proy(s,p,t):
        """punto 3D → píxel 1080x1920"""
        (cx,cy,cz),(ox,oy,oz)=s.cam3(t); f=[ox-cx,oy-cy,oz-cz]; n=math.sqrt(sum(a*a for a in f)); f=[a/n for a in f]; r=[f[1],-f[0],0]; m=math.hypot(*r[:2]); r=[a/m for a in r]; u=[r[1]*f[2]-r[2]*f[1],r[2]*f[0]-r[0]*f[2],r[0]*f[1]-r[1]*f[0]]; v=[p[0]-cx,p[1]-cy,p[2]-cz]; D=sum(a*b for a,b in zip(v,f)); k=1080*s.LEN/s.SENS; return 540+k*sum(a*b for a,b in zip(v,r))/D,960-k*sum(a*b for a,b in zip(v,u))/D,k/D
    def cual(s,w,t): return ('cuelga' if w=='H' else 'torre') if t<s.swap else ('torre' if w=='H' else 'cuelga')
    def cen(s,w,t):
        if s.cual(w,t)=='cuelga': return (XH+math.sin(s.sw(t))*4.,0,s.zh(t))
        return (XG,0,s.zg(t))
    def habla(s,w,t):
        for d in s.D:
            if d['w']==w and d['t']<=t<d['e']:
                u=t-d['t']; n=len(d['s'])/17
                return 1. if d['ex']=='susto' else (.45+.55*abs(math.sin(u*13)))*(1 if u<max(.7,n) else 0)
        return 0.
if __name__=='__main__':
    for k in GU: l=L(k); print(k,l.b,'pulsos',round(l.fin,2),'s',l.N,'errores',len(l.bad))
