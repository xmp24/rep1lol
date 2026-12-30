import json,importlib
from comun import *
from scipy.interpolate import PchipInterpolator as PC
GU=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'guia.json')))
class Doc:
    """mismo montaje, con el tiempo doblado para seguir a la voz, y subtítulos palabra a palabra"""
    def __init__(s,k):
        g=GU[k];s.V=V=importlib.import_module(k).V;s.nom=V.nom;s.dur=g['dur'];s.N=round(s.dur*60);A=g['anc'];s.k=k;s.vuelo=k=='s5'
        # tramo por escena: entradas de escena en tiempo de salida
        e0=[e.t0 for e in V.E]+[V.dur];s.esc=[]
        def sal(x):  # origen->salida
            for p,q in zip(A,A[1:]):
                if p[2]-1e-6<=x<=q[1]+1e-6:return p[0]+(x-p[2])/(q[1]-p[2])*(q[0]-p[0])
                if q[1]<=x<=q[2]:return q[0]
            return A[-1][0]
        s.sal=sal
        for e,a,b in zip(V.E,e0,e0[1:]):
            o0,o1=sal(a),sal(b);P=[(o0,next((z[2] for z in A if abs(z[1]-a)<1e-6 and z[2]>z[1]),a))]+[(z[0],z[1]) for z in A if a+1e-6<z[1]<b-1e-6]+[(o1,b)]
            P=[p for i,p in enumerate(P) if i==0 or p[1]>P[0][1]+1e-3];s.esc.append((o0,o1,a,b,PC([p[0] for p in P],[p[1] for p in P]),e,P))
        W_=g['pal'];s.ch=[];c=[]
        fr=g['frase']
        for i,(w,t) in enumerate(W_):
            if c and (len(c)>=3 or fr[i]!=fr[i-1] or sum(len(z[0])+1 for z in c)+len(w)>17 or c[-1][0][-1] in '.,:?!'):s.ch.append(c);c=[]
            c.append((w,t))
        s.ch.append(c);s.M=None
    def en(s,t):
        for z in s.esc:
            if t<z[1]-1e-6:return z
        return s.esc[-1]
    def sub(s,c,t):
        for i,q in enumerate(s.ch):
            a=q[0][1]-.04;b=min(s.ch[i+1][0][1]-.04 if i+1<len(s.ch) else s.dur,q[-1][1]+1.1)
            if a<=t<b:
                tam=96;sp=ancho(' ','M9',tam)*1.1;w=[ancho(x,'M9',tam) for x,_ in q];T=sum(w)+sp*(len(q)-1);k=min(1,930/T);z=k*(.86+.14*eb(cl((t-a)/.13)));X=-T/2;c.save();c.translate(540,1478);c.scale(z,z)
                for j,(x,tt) in enumerate(q):
                    on=t>=tt-.04 and (j+1==len(q) or t<q[j+1][1]-.04);texto(c,x,X,0,'M9',tam,AM if on else BL,1,'l',borde='#06111d',bw=17,sombra=True);X+=w[j]+sp
                c.restore();return
    def cuadro(s,i,a,S):
        V=s.V
        if V.M is None:V.M=Mapa(W,H)
        c=S.getCanvas();t=i/FPS;o0,o1,a0,b0,f,e,_=s.en(t);tv=float(f(min(t,o1)));u=tv-a0;c.resetMatrix();v=None;c.save()
        if e.k is not None:
            tc=tv if s.vuelo else a0+(b0-a0)*(t-o0)/(o1-o0);v=Vi(V.cam(e,tc));V.M.fondo(c,v,e.fil(u) if e.fil else None);borde_mapa(c,v)
        elif e.fondo:v=e.fondo(c,u)
        else:c.clear(col('#050b14'))
        if v is not None and e.k is not None and 42<v.w<130:nubes(c,v,t,.13*cl((v.w-42)/25))
        if e.dib:e.dib(c,v,u,e.dur)
        c.restore();vineta(c,W,H,.42);degrada(c,W,H,1130,1920,a=.55);s.sub(c,t)
        S.flushAndSubmit() if hasattr(S,'flushAndSubmit') else None
        o=a
        for z in s.esc:
            if z[5].corte and abs(t-z[0])<.13:q=1-abs(t-z[0])/.13;o=barrido(a[...,:4].copy(),260*q*q+1)
        return o
    render=Vid.render;foto=Vid.foto
