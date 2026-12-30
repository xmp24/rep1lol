"""guion de un capítulo: todo por tiempos"""
class Cap:
    def __init__(s,n,tit,dur,left): s.n,s.tit,s.dur=n,tit,dur; s.C=[]; s.M={}; s.B=[]; s.X=[]; s.G=[]; s.Z=[(-9,'n',.01)]; s.N=[(-9,left)]; s.T=[]; s.P=[]; s.F=[]; s.O=[]; s.S=[]; s.V=[]; s.mus=[]; s.flags={}; s.sitio=[(0,'sala')]
    def cam(s,t,*a,**k): s.C.append((t,a,k)); return s
    def pon(s,**k):
        for c,p in k.items(): s.M.setdefault(c,[]).append((0,'pos',*p))
        return s
    def mv(s,t,c,q,*a): s.M.setdefault(c,[]).append((t,q,*a)); return s
    def ca(s,t,cs,e): [s.X.append((t,c,e)) for c in cs.split()]; return s
    def mi(s,t,cs,a): [s.G.append((t,c,a)) for c in cs.split()]; return s
    def di(s,t,d,c,tx,ex=None,k='n',dy=0,dx=0): s.B.append((t,d,c,tx,k,dx,dy)); (s.ca(t-.06,c,ex) if ex else 0); return s
    def luz(s,t,e,d=.12): s.Z.append((t,e,d)); return s
    def left(s,t,n): s.N.append((t,n)); return s
    def timer(s,t0,t1,v,vel=1.): s.T.append((t0,t1,v,vel)); return s
    def press(s,t,b='r',g=1): s.P.append((t,b)); s.sfx(t,'click',0); (s.sfx(t,'boom',-3) if g else s.sfx(t+.1,'fallo',0)); s.vib(t,1. if g else .3); return s
    def fuera(s,t,c): s.F.append((t,c)); s.mv(t,c,'sube'); s.sfx(t,'rayo',-2); return s
    def ob(s,o,*K): s.O.append((o,list(K))); return s
    def big(s,t,d,tx,col='a',y=520,tam=150): s.V.append((t,d,tx,col,y,tam)); return s
    def sfx(s,t,n,g=0): s.S.append((t,n,g)); return s
    def vib(s,t,k): s.flags.setdefault('vib',[]).append((t,k*20)); return s
    def fin(s):
        for q in(s.C,s.X,s.G,s.Z,s.N,s.T,s.P,s.F): q.sort(key=lambda a:a[0])
        [m.sort(key=lambda a:a[0]) for m in s.M.values()]; return s
