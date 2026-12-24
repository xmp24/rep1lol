"""Mapache, perro y gato 2D con la misma tinta que las personas."""
import math,numpy as np,random
import chars
from chars import *
ESP=dict(map=dict(fur='#8f8a8c',dk='#5e595d',bel='#cfc8c0',mask='#2b2529',ear='#4a4448',paw='#2b2529'),
 per=dict(fur='#d79a55',dk='#a86d30',bel='#f6e3c4',mask=None,ear='#8a5526',paw='#f6e3c4'),per2=dict(fur='#efe9de',dk='#c9beae',bel='#ffffff',mask=None,ear='#4a3a34',paw='#ffffff'),
 gat=dict(fur='#e88f3c',dk='#c06a20',bel='#fbe8cc',mask=None,ear='#e88f3c',paw='#fbe8cc'),gat2=dict(fur='#5a5a66',dk='#3e3e4a',bel='#c9c9d2',mask=None,ear='#5a5a66',paw='#c9c9d2'))
def zig(P,n,a,seed=1):
    """contorno con mechones"""
    r=random.Random(seed);o=[];m=len(P)
    L=[math.hypot(P[(i+1)%m][0]-P[i][0],P[(i+1)%m][1]-P[i][1]) for i in range(m)]
    for i in range(m):
        x0,y0=P[i];x1,y1=P[(i+1)%m];k=max(1,int(round(L[i]*n)));nx,ny=(y1-y0),-(x1-x0);l=math.hypot(nx,ny)+1e-9
        for j in range(k):
            t=j/k;o.append((x0+(x1-x0)*t,y0+(y1-y0)*t));t2=(j+.62)/k;h=a*(.6+.8*r.random());o.append((x0+(x1-x0)*t2-nx/l*h*-1,y0+(y1-y0)*t2-ny/l*h*-1))
    return o
def eyes(d,E,p,cx,y,sc=1):
    g=d.g;ey=p.get('eye','n');lx,ly=p.get('look',(0,0));t=p.get('turn',0);sq=1-abs(t)*.2;br=p.get('brow',0);bul=p.get('bulge',0);dkm=E['mask'] is not None;LN=(.98,.96,.93) if dkm else INK
    if p.get('blink') and ey not in('squeeze','happy','spiral','closed'): ey='closed'
    for s in(-1,1):
        x=cx+s*.062*sq*sc;R=.036*sc
        if ey=='closed': d.line([(x-.026,y+.004),(x,y-.008),(x+.026,y+.004)],.0125,LN,True)
        elif ey=='happy': d.line([(x-.028,y-.010),(x-.012,y+.014),(x+.012,y+.014),(x+.028,y-.010)],.0140,LN,True)
        elif ey=='squeeze': d.line([(x+s*.027,y+.022),(x-s*.018,y),(x+s*.027,y-.022)],.0140,LN)
        elif ey=='spiral':
            d.ell(x,y,R*1.15,R*1.15);d.fs((1,1,.98),.009);P=[(x+.030*(q/26)*math.cos(q*.62+p.get('sp',0)*6*s),y+.030*(q/26)*math.sin(q*.62+p.get('sp',0)*6*s)) for q in range(27)];d.line(P,.0065,INK,True)
        elif ey=='star':
            d.ell(x,y,R*1.25,R*1.25);d.fs((1,1,.98),.009);d.poly([(x+R*(1.0 if i%2==0 else .45)*math.cos(i*pi/5+pi/2),y+R*(1.0 if i%2==0 else .45)*math.sin(i*pi/5+pi/2)) for i in range(10)],False);d.fs(hx('#f5b82e'),.006)
        else:
            k=dict(n=1,half=.52,sly=.45,wide=1.18,bulge=1.45,sick=.5).get(ey,1)+.3*bul*(ey=='bulge');r=R*(k if k>1 else 1);d.ell(x,y,r*.92,r*1.04);d.fs((1,1,.98),.0095)
            pr=(.017 if ey in('n','half','sly','sick') else .0115)*sc;g.save();d.ell(x,y,r*.86,r*.98);g.clip();d.ell(x+lx*r*.45,y+ly*r*.45,pr,pr*1.1);d.fs(INK,0);d.ell(x+lx*r*.45+pr*.35,y+ly*r*.45+pr*.4,pr*.35,pr*.38);d.fs((1,1,1),0)
            if k<1: g.rectangle(x-r*1.2,y+r*(2*k-1),r*2.4,r*2);d.fs(hx(E['mask'] or E['fur']),0)
            g.restore();g.new_path()
            if k<1: d.line([(x-r,y+r*(2*k-1)+.004*s*br),(x+r,y+r*(2*k-1)-.004*s*br)],.0105)
        if dkm or br or ey in('wide','bulge'):
            h=y+.054*sc+(.022 if ey in('wide','bulge','star') else 0)+p.get('bh',0)*.018*(1 if s>0 or not p.get('one') else -.8);wedge(d,x+s*.004,h,.066*sc,-s*(-.30*br)-s*.10,.022,s,(.97,.95,.91) if dkm else INK)
            if dkm: wd=.004
def cabeza(d,esp,p):
    E=ESP[esp];g=d.g;t=p.get('turn',0);cx=t*.075;red,blu,grn=[min(1,max(0,p.get(k,0))) for k in('red','blue','green')]
    def tn(c,k=1):
        c=hx(c) if isinstance(c,str) else c
        for v,q in((red,(.93,.22,.16)),(blu,(.55,.72,.98)),(grn,(.58,.80,.36))): c=mixc(c,q,v*.72*k)
        return c
    gato=esp[:3]=='gat';per=esp[:3]=='per'
    for s in(-1,1): # orejas
        ew=p.get('ear',0)
        if per: d.poly([(s*.10,.125),(s*.165,.135),(s*(.225+.02*ew),.04+.05*ew),(s*(.215+.03*ew),-.075+.10*ew),(s*.165,-.06+.06*ew),(s*.135,.04)]);d.fs(tn(E['ear'],.5),.019)
        else:
            P=[(s*.055,.125),(s*(.088+.02*(not gato)),.215+.01*gato+.02*ew),(s*.150,.225+.03*gato),(s*.178,.150),(s*.165,.070)] if not gato else [(s*.045,.13),(s*.105,.255+.02*ew),(s*.170,.09)];d.poly(P,not gato);d.fs(tn(E['ear'],.5),.020);cX,cY=np.mean([q[0] for q in P]),np.mean([q[1] for q in P]);d.poly([(cX+(x-cX)*.52,cY+(y-cY)*.52-.006) for x,y in P],not gato);d.fs(hx('#e6a8a0') if not esp=='map' else (.86,.80,.77),.006)
    base=[(0,.158),(.095,.142),(.160,.075),(.205,-.030),(.165,-.095),(.080,-.140),(0,-.152),(-.080,-.140),(-.165,-.095),(-.205,-.030),(-.160,.075),(-.095,.142)]
    if per: base=[(x*.90,y*1.02) for x,y in base]
    H=zig(base,18,.013,5) if not per else base
    f=tn(E['fur']);d.poly(H,per);d.fs(grad(0,.16,0,-.15,(0,mixc(f,(1,1,.95),.18)),(.5,f),(1,mixc(f,INK,.18))),0);g.save();d.poly(H,per);g.clip()
    w=tn((.95,.92,.87),.8)
    if esp=='map':
        for s in(-1,1):
            d.poly([(cx*.6+s*.012,.075),(cx+s*.055,.100),(cx+s*.120,.088),(s*.200,.018),(s*.215,-.055),(s*.150,-.040),(cx+s*.070,-.045)]);d.fs(w,0)
            d.poly([(cx+s*.008,.030),(cx+s*.050,.066),(cx+s*.108,.056),(s*.180,-.012),(s*.200,-.070),(s*.125,-.058),(cx+s*.045,-.048)]);d.fs(hx(E['mask']),0)
        d.poly([(cx-.014,.16),(cx+.014,.16),(cx+.020,.05),(cx+.012,-.03),(cx-.012,-.03),(cx-.020,.05)]);d.fs(tn(E['dk']),0)
        for s in(-1,1): [d.line([(s*(.15-.02*q),.12-.02*q),(s*(.165-.02*q),.095-.02*q)],.005,mixc(f,INK,.5)) for q in range(3)]
    if gato: [d.line([(cx*.5+q,.150),(cx*.7+q*.8,.085)],.013,tn(E['dk'])) for q in(-.045,0,.045)];[d.line([(s*.20,-.02-.03*q),(s*.145,-.028-.022*q)],.010,tn(E['dk'])) for s in(-1,1) for q in range(2)]
    if per: d.poly([(cx+.02,.14),(cx+.10,.11),(cx+.125,.02),(cx+.07,-.03),(cx+.01,.03)]);d.fs(tn(E['ear'],.5) if esp=='per2' else tn(E['bel']),0)
    d.ell(cx*1.15,-.082,.078,.058);d.fs(w if esp=='map' else tn(E['bel']),0) # hocico
    pe=C.RadialGradient(-.05,.05,.06,0,0,.215);pe.add_color_stop_rgba(0,.2,.1,.2,0);pe.add_color_stop_rgba(.65,.2,.1,.2,0);pe.add_color_stop_rgba(1,.2,.1,.2,.40);g.set_source(pe);g.paint();g.restore();g.new_path();d.poly(H,per);d.fs(None,.0215)
    eyes(d,E,p,cx,.012)
    q=dict(p);q['eye']='none';q['mx']=0;L=dict(LOOK['so2'],freck=0,hat=None)
    g.save();g.translate(cx*.1,-.034);g.scale(.92,.92);face(d,L,q);g.restore();g.new_path()
    if p.get('lengua'): X=cx*1.2+.022;d.poly([(X-.018,-.118),(X+.020,-.118),(X+.024,-.165),(X+.002,-.185),(X-.018,-.165)]);d.fs(hx('#ec7d84'),.009);d.line([(X+.002,-.125),(X+.003,-.160)],.004,hx('#a8434c'))
    d.poly([(cx*1.25-.030,-.036),(cx*1.25,-.028),(cx*1.25+.030,-.036),(cx*1.25+.012,-.066),(cx*1.25-.012,-.066)]);d.fs(INK,.006);d.ell(cx*1.25-.010,-.040,.008,.005);d.fs((.75,.7,.72),0)
    for s in(-1,1): [d.line([(cx*1.1+s*.070,-.075-.012*k),(s*.235+cx*.3,-.055-.030*k+.02)],.0036,(.96,.94,.9) if esp=='map' else INK) for k in range(3)]
def cola(d,esp,p,hip,t):
    E=ESP[esp];s=-1 if p.get('turn',0)>=0 else 1;a=.10*math.sin(t*2.2)+p.get('cola',0);P=[(0,.02),(s*.10,-.02),(s*.20,.05+a*.3),(s*.265,.17+a*.6),(s*(.27+.05*a),.31+a*.7)];w=.078 if esp=='map' else .036
    from chars import INK
    Q=[];n=22
    for i in range(n+1):
        u=i/n*(len(P)-1);j=min(int(u),len(P)-2);f=u-j;A,B_,C_,D_=P[max(j-1,0)],P[j],P[j+1],P[min(j+2,len(P)-1)];Q.append(tuple(.5*((2*b)+(-a_+c)*f+(2*a_-5*b+4*c-e)*f*f+(-a_+3*b-3*c+e)*f**3) for a_,b,c,e in zip(A,B_,C_,D_)))
    g=d.g;wf=lambda i:w*(.62+.75*math.sin(pi*min(1,.10+.86*i/n))**.8) if esp=='map' else w
    for i in range(n): g.move_to(*Q[i]);g.line_to(*Q[i+1]);g.set_source_rgb(*INK);g.set_line_width(wf(i)+.036);g.stroke()
    for i in range(n): g.move_to(*Q[i]);g.line_to(*Q[i+1]);g.set_source_rgb(*hx(E['mask'] if esp=='map' and (i//3)%2 else E['fur']));g.set_line_width(wf(i));g.stroke()
def draw_ani(esp,p,S=560,fl=1):
    W=int(S*1.7);Hh=int(S*1.62);d=D(W,Hh,W/2,Hh-.10*S,S);g=d.g;E=ESP[esp]
    if fl<0: g.scale(-1,1)
    sq=p.get('sq',1);g.scale(1/math.sqrt(sq),sq);hip=.115 if p.get('legs')=='sit' else p.get('hip',.24);lean=p.get('lean',0);legs=p.get('legs','stand');ph=p.get('ph',0);g.translate(0,p.get('dy',0));t=p.get('t',0)
    if p.get('rot'): g.translate(0,.48);g.rotate(p['rot']);g.translate(0,-.48)
    cola_=lambda:(g.save(),g.translate(0,hip),cola(d,esp,p,hip,t),g.restore())
    cola_();HP=[(-.055,hip),(.055,hip)];lw=.046;pw=hx(E['paw'])
    if legs=='stand': F=[(-.075,.018),(.075,.018)];B_=[.01,-.01]
    elif legs=='wide': F=[(-.17,.03),(.17,.03)];B_=[.03,-.03]
    elif legs=='hang': F=[(-.07+.03*math.sin(ph),.02),(.07+.03*math.sin(ph+1),.01)];B_=[.0,.0]
    elif legs=='sit': F=[(-.215,.030),(.215,.030)];B_=[-.03,.03]
    elif legs=='kick': F=[(-.09,.06),(.40,.36)];B_=[.02,.02]
    elif legs=='fly': F=[(-.20,.10+.05*math.sin(ph)),(.20,.08+.05*math.cos(ph))];B_=[.05,-.05]
    else:
        am=.22 if legs=='run' else .13;F=[];B_=[]
        for q in(0,pi): a=ph+q;F.append((am*math.cos(a),.018+max(0,math.sin(a))*.10));B_.append(.03)
    def pata(b,s): d.ell(b[0]+s*.014,b[1]+.004,.050,.028);d.fs(pw,.014)
    for i in(0,1): limb(d,HP[i],F[i],B_[i],lw,0);pata(F[i],-1 if (i==0 and legs in('stand','wide','sit','hang','fly')) else 1)
    g.save();g.translate(0,hip-.02);g.rotate(-lean);b=.018
    P=[(-.105,.0),(-.135,.08),(-.122,.18),(-.090,.270),(0,.300),(.090,.270),(.122,.18),(.135,.08),(.105,.0),(0,-.030)];Z=zig(P,16,.010,2) if esp!='per' and esp!='per2' else P;f=hx(E['fur']);d.poly(Z,esp[:3]=='per');d.fs(grad(-.12,0,.12,0,(0,mixc(f,(1,1,.95),.15)),(.5,f),(1,mixc(f,INK,.28))),.021);d.ell(0,.10,.078,.105);d.fs(hx(E['bel']),0)
    [d.line([(q,.05+.05*k),(q+.006,.03+.05*k)],.004,mixc(hx(E['bel']),INK,.35)) for k,q in((0,-.02),(1,.025),(2,-.01),(1.5,-.04))]
    if p.get('cinturon'): g.rectangle(-.14,.055,.28,.036);d.fs((.10,.09,.12),.008);d.poly([(-.0,.07),(-.05,-.03),(-.02,-.04),(.012,.06)]);d.fs((.12,.11,.14),.007);d.poly([(.01,.07),(.055,-.02),(.032,-.035),(.0,.06)]);d.fs((.12,.11,.14),.007)
    if p.get('camiseta'):
        d.poly([(-.095,.275),(-.150,.20),(-.128,.165),(-.112,.19),(-.118,.03),(.118,.03),(.112,.19),(.128,.165),(.150,.20),(.095,.275),(.04,.290),(0,.265),(-.04,.290)]);d.fs(hx(p['camiseta']),.013);d.ell(0,.140,.030,.026);d.fs(hx(E['fur']) if p['camiseta']!='#4a7a52' else (.96,.94,.88),.005);d.line([(-.020,.146),(.020,.146)],.012)
    if p.get('manta'): d.poly([(-.18,.18),(-.24,-.10),(-.20,-.24),(.20,-.24),(.24,-.10),(.18,.18),(0,.215)]);d.fs(grad(0,.2,0,-.2,(0,hx('#7fb0d8')),(1,hx('#4a7fae'))),.017);[d.line([(-.2,y),(.2,y)],.010,(.95,.95,.9)) for y in(-.12,.02)]
    sh=.215;aL=p.get('aL',(-.17,.04));aR=p.get('aR',(.17,.04));bL=p.get('bL',.04);bR=p.get('bR',-.04)
    def arms():
        for s,(a,bb,pr,pa) in((-1,(aL,bL,p.get('pL'),p.get('paL',0))),(1,(aR,bR,p.get('pR'),p.get('paR',0)))):
            if pr: prop(d,pr,a[0],a[1],pa)
            g.move_to(s*.092,sh);limb(d,(s*.092,sh),a,bb,.044,.036)
            [d.line([(a[0]+.016*k,a[1]+.030),(a[0]+.024*k,a[1]+.046)],.012) for k in(-1,0,1)]
    if not p.get('armsfront'): arms()
    g.save();g.translate(p.get('hx',0),.405);g.rotate(-p.get('tilt',0));g.scale(*p.get('hs',(1,1)));cabeza(d,esp,p)
    if p.get('gafas'):
        cx=p.get('turn',0)*.075
        for s in(-1,1): d.poly([(cx+s*.012,.050),(cx+s*.115,.055),(cx+s*.110,-.005),(cx+s*.060,-.032),(cx+s*.020,-.010)]);d.fs(grad(0,.05,0,-.03,(0,(.30,.30,.38)),(1,(.04,.04,.07))),.010);d.line([(cx+s*.035,.036),(cx+s*.060,.010)],.007,(.85,.9,1))
        d.line([(cx-.02,.040),(cx+.02,.040)],.012)
    if p.get('banda'): d.poly([(-.170,.070),(-.172,.112),(0,.128),(.172,.112),(.170,.070),(0,.084)]);d.fs((.97,.96,.93),.011);d.ell(p.get('turn',0)*.03,.100,.016,.016);d.fs(hx('#c92f2a'),0)
    if p.get('gorra'): g.translate(0,.030);hat(d,dict(hat='cap',hatc='#33503a'),False,p.get('turn',0))
    if p.get('hielo'): d.poly([(-.10,.12),(-.12,.20),(-.05,.255),(.05,.255),(.11,.20),(.09,.12),(0,.105)]);d.fs(hx('#8fc6ea'),.015);g.rectangle(-.035,.235,.07,.035);d.fs((.93,.93,.95),.010);d.line([(-.07,.19),(-.03,.225)],.010,(1,1,1))
    g.restore()
    if p.get('armsfront'): arms()
    g.restore();return fin(d,W,Hh)
def fin(d,W,Hh):
    a=np.frombuffer(d.sf.get_data(),np.uint8).reshape(Hh,d.sf.get_stride()//4,4)[:,:W].copy();al=a[...,3:4].astype(np.uint16);rgb=np.where(al>0,np.minimum(255,a[...,:3].astype(np.uint16)*255//np.maximum(al,1)),30).astype(np.uint8);return np.dstack([rgb[...,2],rgb[...,1],rgb[...,0],a[...,3]])
def draw_sploot(p,S=560,fl=1):
    """dormido boca abajo, patas abiertas, burbuja y zetas"""
    W=int(S*1.7);Hh=int(S*1.62);d=D(W,Hh,W/2,Hh-.10*S,S);g=d.g;E=ESP['map'];t=p.get('t',0);br=.012*math.sin(t*2.4)
    if fl<0: g.scale(-1,1)
    g.save();g.translate(.27,.16);g.rotate(-.55);cola(d,'map',dict(turn=-1,cola=-.25+.05*math.sin(t*1.5)),0,t);g.restore()
    for a,b,q in(((.20,.12),(.50,.030),.04),((-.18,.12),(-.44,.028),-.04)): limb(d,a,b,q,.052,0);d.ell(b[0]+.03*(1 if b[0]>0 else -1),b[1]+.006,.055,.030);d.fs(hx(E['paw']),.014)
    P=[(-.27,.015),(-.31,.10),(-.24,.21+br),(-.06,.265+br),(.14,.250+br),(.28,.17+br),(.315,.07),(.27,.012)];Z=zig(P,15,.012,4);f=hx(E['fur']);d.poly(Z,False);d.fs(grad(0,.26,0,.0,(0,mixc(f,(1,1,.95),.12)),(1,mixc(f,INK,.30))),.021)
    limb(d,(-.13,.08),(-.40,.115),.03,.046,.036)
    g.save();g.translate(-.02,.158+br*.5);g.rotate(p.get('tilt',.20));g.scale(1.04,.95);q=dict(eye='closed',mouth=p.get('mouth','o'),pink=p.get('pink',.9),turn=-.15,brow=0,lengua=0);q.update({k:v for k,v in p.items() if k in('eye','mouth','look','blink','red','ear','lengua')});cabeza(d,'map',q);g.restore()
    if p.get('bot',1): g.save();g.translate(.36,.065);g.rotate(1.45);prop(d,'bot',0,0,0);g.restore()
    limb(d,(.13,.09),(.33,.085),-.03,.046,.036)
    if p.get('zzz',1):
        u=(t*.55)%1;r=.018+.045*(.5+.5*math.sin(t*2.4));d.ell(-.115,.135,r,r);g.set_source_rgba(.75,.92,1,.55);g.fill_preserve();g.set_source_rgb(*INK);g.set_line_width(.008);g.stroke();d.ell(-.115-r*.35,.135+r*.35,r*.2,r*.2);d.fs((1,1,1),0)
        for k in range(3):
            v=(t*.42+k/3)%1;x=.10+.20*v+.03*math.sin(v*8);y=.36+.62*v;z=.035+.05*v;al=min(1,4*v)*min(1,3*(1-v));P=[(x-z,y+z),(x+z,y+z),(x-z,y-z),(x+z,y-z)];g.move_to(*P[0]);[g.line_to(*q_) for q_ in P[1:]];g.set_source_rgba(*INK,al);g.set_line_width(.036);g.stroke();g.move_to(*P[0]);[g.line_to(*q_) for q_ in P[1:]];g.set_source_rgba(1,1,1,al);g.set_line_width(.016);g.stroke()
    return fin(d,W,Hh)
if __name__=='__main__':
    import cv2
    T=[('map',dict(eye='n',mouth='smile')),('map',dict(eye='bulge',mouth='scream',legs='fly',aL=(-.25,.40),aR=(.25,.42),blue=.6,hs=(.95,1.1))),('map',dict(eye='star',mouth='grin',pR='bot',aR=(.18,.22),turn=.4)),('map',dict(eye='spiral',mouth='wob',pink=1,red=.35,pL='bot',pR='bot',aL=(-.22,.2),aR=(.22,.3),lengua=1,tilt=.25,legs='walk',ph=1)),('map',dict(eye='squeeze',mouth='rage',red=.5,banda=1,cinturon=1,legs='kick',aL=(-.2,.3),aR=(.12,.28),lean=-.4)),('map',dict(eye='sly',mouth='smirk',pL='chips',aL=(-.1,.17),armsfront=1,turn=-.3)),('SPL',dict(t=1.2)),
     ('map',dict(gafas=1,mouth='smirk',camiseta='#c23a55',aR=(.2,.36))),('map',dict(gorra=1,camiseta='#4a7a52',eye='happy',mouth='laugh',aL=(-.2,.4))),('map',dict(eye='sick',mouth='sad',hielo=1,green=.5,manta=1)),('per',dict(eye='happy',mouth='laugh',lengua=1,aL=(-.2,.4),aR=(.2,.4))),('gat',dict(eye='n',mouth='smile')),('gat2',dict(eye='wide',mouth='O')),('per2',dict(eye='star',mouth='grin'))]
    o=[]
    for l,p in T:
        a=draw_sploot(p,330) if l=='SPL' else draw_ani(l,p,330);k=a[...,3:]/255.;o.append((a[...,2::-1]*k+np.array([190,205,190])*(1-k)).astype('u1'))
    for l,p in(('agt',dict(eye='bulge',mouth='O',pR='torch',aR=(.2,.25),blue=.4)),('sen',dict(eye='bulge',mouth='scream',blue=.5)),('ka1',dict(eye='wide',mouth='O')),('fun',dict(eye='half',mouth='flat')),('q1',dict(eye='half',mouth='flat')),('q3',dict(eye='happy',mouth='laugh',pR='phone',aR=(.2,.3))),('dep',dict(eye='happy',mouth='smile'))):
        a=chars.draw(l,p,330);k=a[...,3:]/255.;o.append((a[...,2::-1]*k+np.array([190,205,190])*(1-k)).astype('u1'))
    cv2.imwrite('/home/claude/w/o/m.png',np.vstack([np.hstack(o[:7]),np.hstack(o[7:14]),np.hstack(o[14:])]))
