# objetos dibujados con cairo, en unidades de 1080 (x,y en px reales, s = ancho en px reales)
from arte import *
INK=(.09,.06,.10)
def st(cx,w=.03): cx.set_source_rgb(*INK); cx.set_line_width(w); cx.set_line_join(ca.LINE_JOIN_ROUND); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.stroke()
def caj(cx,x,y,w,h,r,a,b,k=.03): rr(cx,x,y,w,h,r); cx.set_source(lg(0,y,0,y+h,(0,*a),(1,*b))); cx.fill_preserve(); st(cx,k)
class en:
    def __init__(q,cx,x,y,s,a=0): q.v=(cx,x,y,max(s,.5),a)
    def __enter__(q): cx,x,y,s,a=q.v; cx.save(); cx.translate(x,y); cx.rotate(a); cx.scale(s,s); cx.new_path(); return cx
    def __exit__(q,*a): q.v[0].restore()
def som(cx,w=.5,y=0,h=.07): cx.save(); cx.translate(0,y); cx.scale(w,h); cx.arc(0,0,1,0,7); cx.restore(); cx.set_source_rgba(0,0,.05,.35); cx.fill()
def sofa(cx,x,y,s,t=0,sq=1.):
    with en(cx,x,y,s):
        cx.scale(1,sq); som(cx,.54,.02); a,b=(.96,.38,.34),(.74,.17,.20)
        for q in(-.40,.36): caj(cx,q,-.07,.05,.10,.01,(.5,.3,.16),(.32,.18,.09),.016)
        caj(cx,-.42,-.46,.84,.34,.09,a,b); [caj(cx,-.40+i*.27,-.42,.26,.27,.06,(1,.48,.43),(.84,.24,.25),.016) for i in range(3)]
        caj(cx,-.42,-.20,.84,.16,.05,a,b); [caj(cx,-.36+i*.24,-.23,.24,.10,.04,(1,.52,.47),(.88,.28,.28),.016) for i in range(3)]
        for q in(-.50,.38): caj(cx,q,-.32,.12,.28,.055,(1,.45,.40),(.76,.18,.20))
def arbol(cx,x,y,s,nieve=True,a=0):
    with en(cx,x,y,s,a):
        som(cx,.30,0,.08); caj(cx,-.06,-.22,.12,.22,.02,(.52,.32,.18),(.34,.20,.11),.035)
        for i,(w,yy) in enumerate(((.40,-.18),(.32,-.44),(.23,-.70))):
            cx.move_to(-w,yy); cx.line_to(0,yy-.42); cx.line_to(w,yy); cx.curve_to(w*.4,yy+.07,-w*.4,yy+.07,-w,yy); cx.close_path(); cx.set_source(lg(-w,0,w,0,(0,.22,.62,.36),(1,.08,.36,.22))); cx.fill_preserve(); st(cx,.04)
            if nieve: cx.move_to(-w*.42,yy-.24); cx.line_to(0,yy-.42); cx.line_to(w*.42,yy-.24); cx.curve_to(w*.2,yy-.16,.05,yy-.28,0,yy-.20); cx.curve_to(-.05,yy-.28,-w*.2,yy-.16,-w*.42,yy-.24); cx.close_path(); cx.set_source_rgb(.97,.99,1); cx.fill()
def oso(cx,x,y,s,t=0):
    with en(cx,x,y,s):
        cx.translate(0,-.02*abs(math.sin(t*4))); som(cx,.40,.02); a,b=(.62,.40,.24),(.42,.25,.14)
        def el(px,py,rx,ry,p=(a,b),k=.03): cx.save(); cx.translate(px,py); cx.scale(rx,ry); cx.arc(0,0,1,0,7); cx.restore(); cx.set_source(lg(0,py-ry,0,py+ry,(0,*p[0]),(1,*p[1]))); cx.fill_preserve(); st(cx,k)
        el(-.20,-.06,.13,.09); el(.20,-.06,.13,.09); el(0,-.30,.32,.30); el(0,-.27,.19,.20,((.86,.68,.48),(.74,.54,.36)),.001)
        q=.25*math.sin(t*5); cx.save(); cx.translate(.27,-.42); cx.rotate(-.9+q); el(.0,-.13,.08,.17); cx.restore(); el(-.28,-.27,.08,.16)
        for k in(-1,1): el(k*.21,-.86,.085,.085); el(k*.21,-.86,.04,.04,((.86,.62,.46),(.74,.5,.36)),.001)
        el(0,-.68,.29,.25); el(0,-.61,.13,.10,((.90,.74,.56),(.80,.62,.44)),.02)
        for k in(-1,1): cx.arc(k*.12,-.74,.062,0,7); cx.set_source_rgb(1,1,1); cx.fill_preserve(); st(cx,.018); cx.arc(k*.12+.012*math.sin(t*2),-.735,.032,0,7); cx.set_source_rgb(.05,.03,.04); cx.fill()
        cx.save(); cx.translate(0,-.655); cx.scale(.05,.034); cx.arc(0,0,1,0,7); cx.restore(); cx.set_source_rgb(.10,.05,.05); cx.fill(); cx.arc(0,-.625,.055,.3,math.pi-.3); st(cx,.022)
def lazo(cx,x,y,s,t=0):
    with en(cx,x,y,s):
        cx.rotate(.05*math.sin(t*3))
        for k in(-1,1): cx.move_to(0,0); cx.curve_to(k*.15,-.42,k*.62,-.40,k*.50,-.05); cx.curve_to(k*.45,.18,k*.12,.12,0,0); cx.close_path(); cx.set_source(lg(0,-.4,0,.15,(0,1,.35,.38),(1,.72,.06,.14))); cx.fill_preserve(); st(cx,.04); cx.move_to(0,0); cx.line_to(k*.34,.46); cx.line_to(k*.18,.42); cx.line_to(k*.10,.54); cx.close_path(); cx.set_source_rgb(.86,.13,.20); cx.fill_preserve(); st(cx,.035)
        cx.arc(0,0,.12,0,7); cx.set_source_rgb(1,.42,.42); cx.fill_preserve(); st(cx,.04)
def tren(cx,x,y,s,ang,t):
    f=math.cos(ang)<0
    with en(cx,x,y,s,ang+(math.pi if f else 0)):
        if f: cx.scale(-1,1)
        cx.move_to(-.5,.10); cx.line_to(-.5,-.13); cx.line_to(.18,-.13); cx.curve_to(.36,-.13,.46,.02,.52,.10); cx.close_path(); cx.set_source(lg(0,-.13,0,.1,(0,1,1,1),(1,.80,.86,.94))); cx.fill_preserve(); st(cx,.022); cx.rectangle(-.49,.0,.92,.035); cx.set_source_rgb(.10,.38,.86); cx.fill()
        for i in range(7): rr(cx,-.45+i*.088,-.085,.06,.055,.012); cx.set_source_rgb(.16,.26,.44); cx.fill()
        cx.move_to(.27,-.09); cx.line_to(.36,-.02); cx.line_to(.25,-.02); cx.close_path(); cx.set_source_rgb(.16,.26,.44); cx.fill()
        for i in range(4): cx.move_to(-.55-.12*i-.05*math.sin(t*20+i),-.08+.05*i); cx.line_to(-.72-.12*i,-.08+.05*i); cx.set_source_rgba(1,1,1,.7-.14*i); cx.set_line_width(.018); cx.stroke()
def auto(cx,x,y,s,ang,t):
    with en(cx,x,y-abs(math.sin(t*14))*s*.03,s):
        if math.cos(ang)<0: cx.scale(-1,1)
        som(cx,.5,.16,.05); 
        for i,c in enumerate(((.95,.75,.25),(.35,.65,.95),(.95,.45,.40))): caj(cx,-.26+i*.13,-.44+.02*i,.14,.15,.02,c,[v*.7 for v in c],.02)
        cx.move_to(-.36,-.10); cx.line_to(-.28,-.29); cx.line_to(.12,-.29); cx.line_to(.24,-.10); cx.close_path(); cx.set_source(lg(0,-.3,0,0,(0,.98,.36,.32),(1,.8,.16,.18))); cx.fill_preserve(); st(cx); caj(cx,-.48,-.12,.96,.22,.07,(.98,.34,.30),(.70,.12,.16))
        for q in((-.27,-.25,.16),(-.07,-.25,.18)): rr(cx,q[0],q[1],q[2],.13,.02); cx.set_source_rgb(.72,.90,1); cx.fill_preserve(); st(cx,.018)
        for q in(-.27,.27): cx.arc(q,.10,.105,0,7); cx.set_source_rgb(.14,.12,.16); cx.fill_preserve(); st(cx,.02); cx.arc(q,.10,.05,0,7); cx.set_source_rgb(.82,.84,.90); cx.fill(); a=t*12; cx.move_to(q,.10); cx.line_to(q+.05*math.cos(a),.10+.05*math.sin(a)); st(cx,.015)
        cx.arc(.45,-.02,.035,0,7); cx.set_source_rgb(1,.95,.6); cx.fill()
def molino(cx,x,y,s,t):
    with en(cx,x,y,s):
        som(cx,.26,0,.06); cx.move_to(-.20,0); cx.line_to(-.12,-.62); cx.line_to(.12,-.62); cx.line_to(.20,0); cx.close_path(); cx.set_source(lg(-.2,0,.2,0,(0,.98,.95,.88),(1,.76,.70,.62))); cx.fill_preserve(); st(cx); cx.move_to(-.16,-.60); cx.line_to(0,-.82); cx.line_to(.16,-.60); cx.close_path(); cx.set_source_rgb(.76,.22,.20); cx.fill_preserve(); st(cx); caj(cx,-.05,-.17,.10,.17,.03,(.45,.28,.18),(.3,.18,.1),.02)
        cx.translate(0,-.64)
        for i in range(4): cx.save(); cx.rotate(t*2.2+i*math.pi/2); caj(cx,-.015,-.52,.13,.44,.01,(1,1,1),(.86,.9,.96),.02); [ (cx.move_to(-.01,-.48+.1*j),cx.line_to(.11,-.48+.1*j),st(cx,.012)) for j in range(4)]; cx.move_to(0,0); cx.line_to(0,-.52); st(cx,.03); cx.restore()
        cx.arc(0,0,.05,0,7); cx.set_source_rgb(.95,.75,.25); cx.fill_preserve(); st(cx,.02)
def bici(cx,x,y,s,t):
    with en(cx,x,y,s):
        som(cx,.5,.18,.04)
        for q in(-.28,.28):
            cx.arc(q,0,.18,0,7); cx.set_source_rgba(.9,.93,1,.25); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(.065); cx.stroke_preserve(); cx.set_source_rgb(.93,.94,.98); cx.set_line_width(.028); cx.stroke(); [ (cx.move_to(q,0),cx.line_to(q+.16*math.cos(t*7+j*1.05),.16*math.sin(t*7+j*1.05)),st(cx,.008)) for j in range(6)]
        for w,c in((.07,INK),(.042,(1,.55,.12))):
            cx.move_to(-.28,0); cx.line_to(-.10,-.24); cx.line_to(.20,-.24); cx.line_to(-.02,.0); cx.close_path(); cx.move_to(-.28,0); cx.line_to(-.02,0); cx.move_to(-.10,-.24); cx.line_to(-.02,0); cx.move_to(.28,0); cx.line_to(.18,-.34); cx.line_to(.28,-.36); cx.move_to(-.10,-.24); cx.line_to(-.13,-.31); cx.set_source_rgb(*c); cx.set_line_width(w); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.set_line_join(ca.LINE_JOIN_ROUND); cx.stroke()
        caj(cx,-.22,-.36,.18,.06,.03,(.35,.2,.14),(.2,.1,.08),.02)
def megafono(cx,x,y,s,t,ang=-.5):
    with en(cx,x,y,s,ang+.05*math.sin(t*16)):
        caj(cx,-.30,-.08,.20,.16,.04,(.95,.95,1),(.7,.74,.84)); cx.move_to(-.10,-.09); cx.line_to(.34,-.27); cx.line_to(.34,.27); cx.line_to(-.10,.09); cx.close_path(); cx.set_source(lg(0,-.27,0,.27,(0,1,.42,.36),(1,.78,.12,.16))); cx.fill_preserve(); st(cx); cx.save(); cx.translate(.34,0); cx.scale(.09,.29); cx.arc(0,0,1,0,7); cx.restore(); cx.set_source_rgb(.98,.92,.82); cx.fill_preserve(); st(cx); caj(cx,-.14,.07,.08,.22,.03,(.3,.3,.36),(.15,.15,.2),.02)
def casa(cx,x,y,s):
    with en(cx,x,y,s):
        som(cx,.5); caj(cx,-.36,-.46,.72,.46,.02,(1,.90,.66),(.90,.70,.44)); cx.move_to(-.48,-.44); cx.line_to(0,-.84); cx.line_to(.48,-.44); cx.close_path(); cx.set_source(lg(0,-.84,0,-.44,(0,.95,.36,.30),(1,.74,.18,.18))); cx.fill_preserve(); st(cx); caj(cx,-.09,-.27,.18,.27,.03,(.40,.62,.95),(.22,.40,.76),.022)
        for q in(-.28,.16): caj(cx,q,-.35,.13,.13,.02,(.80,.94,1),(.6,.82,.96),.02)
def pir(cx,x,y,s):
    with en(cx,x,y,s): som(cx,.58,.01); cx.move_to(-.5,0); cx.line_to(0,-.66); cx.line_to(.14,0); cx.close_path(); cx.set_source(lg(-.5,0,.1,0,(0,1,.88,.52),(1,.95,.74,.36))); cx.fill(); cx.move_to(.14,0); cx.line_to(0,-.66); cx.line_to(.5,0); cx.close_path(); cx.set_source_rgb(.72,.50,.24); cx.fill(); [ (cx.move_to(-.5+.1*i*1.05,-.13*i),cx.line_to(.5-.1*i*1.05,-.13*i),cx.set_source_rgba(.35,.2,.08,.35),cx.set_line_width(.012),cx.stroke()) for i in range(1,5)]; cx.move_to(-.5,0); cx.line_to(0,-.66); cx.line_to(.5,0); cx.close_path(); st(cx,.035)
def sobre(cx,x,y,s,a):
    with en(cx,x,y,s,a): caj(cx,-.5,-.33,1,.66,.05,(1,1,1),(.88,.90,.96),.05); cx.move_to(-.5,-.3); cx.line_to(0,.08); cx.line_to(.5,-.3); st(cx,.045); cx.arc(0,.05,.10,0,7); cx.set_source_rgb(.88,.16,.22); cx.fill_preserve(); st(cx,.03)
def cuenco(cx,x,y,s,t):
    with en(cx,x,y,s):
        som(cx,.5,.22); r=np.random.RandomState(2)
        for i in range(12): a=-.36+.066*i; cx.move_to(a,-.02); cx.curve_to(a-.1,-.22-.1*r.rand(),a+.2,-.24-.1*r.rand(),a+.08,0); cx.set_source_rgb(.55,.33,.10); cx.set_line_width(.075); cx.stroke_preserve(); cx.set_source_rgb(1,.84,.42); cx.set_line_width(.045); cx.stroke()
        for px,py,q in((-.15,-.16,.13),(.03,-.24,.17),(.20,-.15,.12)): cx.arc(px,py,q,0,7); cx.set_source_rgb(.96,.98,1); cx.fill()
        cx.move_to(-.48,-.04); cx.line_to(.48,-.04); cx.curve_to(.42,.30,-.42,.30,-.48,-.04); cx.close_path(); cx.set_source(lg(0,0,0,.25,(0,.30,.62,.95),(1,.14,.36,.70))); cx.fill_preserve(); st(cx,.04)
def recibo(cx,x,y,s,u):
    n=int(3+min(1,u)*9); h=.16*n
    with en(cx,x,y,s): cx.move_to(-.3,0); [cx.line_to(-.3+.075*i,(.05 if i%2 else 0)+h) for i in range(9)]; cx.line_to(.3,0); cx.close_path(); cx.set_source_rgb(1,1,.98); cx.fill_preserve(); st(cx,.03); [ (cx.move_to(-.22,.1+.14*i),cx.line_to(.02+.06*((i*7)%3),.1+.14*i),cx.set_source_rgb(.55,.57,.65),cx.set_line_width(.035),cx.stroke(),traza(cx,'$',.14,.145+.14*i,.14),cx.set_source_rgb(.85,.15,.2),cx.fill()) for i in range(n-1)]
def luna(cx,x,y,R):
    cx.arc(x,y,R*1.35,0,7); cx.set_source(rg(x,y,R*.9,R*1.35,(0,.85,.9,1,.4),(1,.7,.8,1,0))); cx.fill(); cx.arc(x,y,R,0,7); cx.set_source(rg(x-R*.3,y-R*.35,R*.1,R*1.5,(0,.97,.97,.95),(.6,.78,.79,.82),(1,.42,.44,.54))); cx.fill()
    for a,b,q in((-.55,-.45,.17),(.55,-.55,.13),(.68,.15,.16),(-.68,.30,.14),(-.25,.72,.13),(.35,.66,.18),(.05,-.80,.10)): cx.arc(x+a*R,y+b*R,q*R,0,7); cx.set_source_rgba(.55,.56,.62,.65); cx.fill(); cx.arc(x+a*R+q*R*.14,y+b*R+q*R*.14,q*R*.82,0,7); cx.set_source_rgba(.72,.73,.77,.8); cx.fill()
    cx.arc(x,y,R,0,7); cx.set_source_rgb(*INK); cx.set_line_width(5*Z); cx.stroke()
def senal(cx,x,y,s):
    with en(cx,x,y,s): caj(cx,-.03,-.6,.06,.6,.01,(.8,.82,.88),(.5,.52,.6),.02); caj(cx,-.22,-1.0,.44,.44,.07,(.20,.48,.95),(.10,.30,.76),.035); traza(cx,'P',-.105,-.66,.36); cx.set_source_rgb(1,1,1); cx.fill()
