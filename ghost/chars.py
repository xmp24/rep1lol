"""Personajes 2D dibujados en cada fotograma. Unidades: 1 = altura hasta la coronilla. Origen en los pies."""
import cairocffi as C, numpy as np, math
pi=math.pi;INK=(.125,.078,.082)
def hx(h): h=h.lstrip('#');return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
def mixc(a,b,t): return tuple(x+(y-x)*t for x,y in zip(a,b))
OL='#7a7a3a'
LOOK=dict(
 al=dict(shape='sq',coat=OL,hat='m1',hair='#5b3a20',kind='gi'), bo=dict(shape='egg',coat='#868443',hat='m1',hair='#2b2422',kind='gi',mous='thin'),
 cy=dict(shape='pear',coat='#6d6f36',hat='m1',hair='#b0622a',kind='gi',freck=1), di=dict(shape='long',coat='#7d7640',hat='m1',hair='#2b2422',kind='gi',glasses=1),
 pint=dict(shape='pear',coat='#8a8748',hat='beret',hatc='#5d6330',hair='#6b4326',kind='gi',splat=1,mous='curl'), arte=dict(shape='egg',coat='#d9cda8',hat=None,hair='#8a4a22',style='messy',kind='apron',splat=1),
 dise=dict(shape='long',coat='#4f5f86',hat=None,hair='#26222a',style='slick',kind='vest',glasses=1), son=dict(shape='sq',coat='#74753a',hat='phones',hair='#4a3020',style='slick',kind='gi'),
 fr1=dict(shape='pear',coat='#f3efe4',hat='beret',hatc='#2b3350',hair='#3a2a22',kind='stripe',mous='curl'), fr2=dict(shape='long',coat='#8f4a3a',hat='flat',hatc='#8c7b5c',hair='#c9c6c4',kind='vest',mous='walrus'),
 ge1=dict(shape='egg',coat='#6f7a86',hat='stahl',hair='#b98a4a',kind='ge'), ge2=dict(shape='pear',coat='#66707d',hat='stahl',hair='#4a3526',kind='ge',glasses=1), ofi=dict(shape='sq',coat='#5f6877',hat='peak',hatc='#565f6e',hair='#77757a',kind='ofi',mous='walrus',mc='#8b8a90'),
 so1=dict(shape='long',coat='#75783c',hat='m1',hair='#7a4a22',kind='gi',mous='walrus'), so2=dict(shape='egg',coat='#8b8a4a',hat=None,hair='#c08a3a',style='messy',kind='gi',freck=1), so3=dict(shape='pear',coat='#6b7038',hat='m1',hair='#1f1a1c',kind='gi',glasses=1,mous='thin'), so4=dict(shape='sq',coat='#7f7c40',hat=None,hair='#2a2224',style='slick',kind='gi',mous='thin'), ge3=dict(shape='long',coat='#737d88',hat='stahl',hair='#2b2422',kind='ge',mous='walrus'), ge4=dict(shape='sq',coat='#5f6a76',hat='stahl',hair='#a5512a',kind='ge',freck=1),
 nap=dict(shape='sq',coat='#2f4468',hat='bic',hatc='#1d1c22',hair='#2a1d1a',kind='nap'), ber=dict(shape='pear',coat='#35549a',hat=None,hair='#8d8379',style='messy',kind='off',gala=1),
 of1=dict(shape='long',coat='#35549a',hat='bic2',hatc='#23242e',hair='#6b4326',kind='off',mous='walrus'), of2=dict(shape='egg',coat='#35549a',hat='shako',hatc='#23242e',hair='#2b2422',kind='off',mous='curl'), of3=dict(shape='pear',coat='#3f6b4a',hat='shako',hatc='#2a3a2e',hair='#a5512a',kind='off',freck=1), of4=dict(shape='sq',coat='#35549a',hat='bic2',hatc='#23242e',hair='#c9c6c4',kind='off',glasses=1),
 gen=dict(shape='long',coat='#7a2f33',hat=None,hair='#b9b4ac',style='slick',kind='off',mous='thin',glasses=1,gala=1), coc=dict(shape='egg',coat='#5a4632',hat='top',hatc='#2b2422',hair='#8a5a30',kind='vest',mous='walrus'), gra=dict(shape='pear',coat='#c9b58c',hat='straw',hatc='#d9b45e',hair='#b98a4a',kind='apron',freck=1),
 agt=dict(shape='egg',coat='#5c7a4e',hat='cap',hatc='#33503a',hair='#7a4326',style='cola',kind='agt'), dep=dict(shape='pear',coat='#8a3b34',hat=None,hair='#3a2a22',style='slick',kind='vest',mous='walrus'),
 sen=dict(shape='sq',coat='#f4f1ea',hat='band',hatc='#c92f2a',hair='#2a2224',style='slick',kind='kim',mous='thin'), ka1=dict(shape='pear',coat='#f4f1ea',hat=None,hair='#c08a3a',style='messy',kind='kim',freck=1), ka2=dict(shape='egg',coat='#f4f1ea',hat=None,hair='#2b2422',style='messy',kind='kim',glasses=1),
 fun=dict(shape='long',coat='#7d8fa8',hat=None,hair='#b9b4ac',style='messy',kind='vest',glasses=1), q1=dict(shape='sq',coat='#c9793a',hat=None,hair='#4a3020',style='slick',kind='apron2',mous='walrus'), q2=dict(shape='egg',coat='#7a4f8a',hat='flat',hatc='#5a5f78',hair='#8a5a30',kind='vest'), q3=dict(shape='long',coat='#3f8a86',hat=None,hair='#1f1a1c',style='messy',kind='apron2'),
 doz=dict(shape='sq',coat='#80803f',hat='m1',hair='#2b2422',kind='gi'))
SK=(1,.965,.915)
class D:
    def __init__(s,W,Hh,x0,y0,S):
        s.sf=C.ImageSurface(C.FORMAT_ARGB32,W,Hh);g=s.g=C.Context(s.sf);g.translate(x0,y0);g.scale(S,-S);g.set_line_join(C.LINE_JOIN_ROUND);g.set_line_cap(C.LINE_CAP_ROUND)
    def fs(s,fill,w=.013,ink=INK):
        g=s.g
        if fill is not None:
            if isinstance(fill,tuple): g.set_source_rgb(*fill)
            else: g.set_source(fill)
            g.fill_preserve()
        if w: g.set_source_rgb(*ink);g.set_line_width(w);g.stroke()
        else: g.new_path()
    def ell(s,x,y,a,b,r=0):
        g=s.g;g.new_sub_path();g.save();g.translate(x,y);g.rotate(r);g.scale(a,b);g.arc(0,0,1,0,2*pi);g.restore();g.close_path()
    def line(s,p,w=.006,ink=INK,smooth=False):
        g=s.g;g.move_to(*p[0])
        if smooth:
            for i in range(len(p)-1):
                a=p[max(i-1,0)];b=p[i];c=p[i+1];d=p[min(i+2,len(p)-1)];g.curve_to(b[0]+(c[0]-a[0])/6,b[1]+(c[1]-a[1])/6,c[0]-(d[0]-b[0])/6,c[1]-(d[1]-b[1])/6,*c)
        else:
            for q in p[1:]: g.line_to(*q)
        g.set_source_rgb(*ink);g.set_line_width(w);g.stroke()
    def poly(s,p,smooth=True):
        g=s.g;n=len(p);g.move_to(*p[0])
        for i in range(n):
            a,b,c,d=p[i-1],p[i],p[(i+1)%n],p[(i+2)%n]
            if smooth: g.curve_to(b[0]+(c[0]-a[0])/6,b[1]+(c[1]-a[1])/6,c[0]-(d[0]-b[0])/6,c[1]-(d[1]-b[1])/6,*c)
            else: g.line_to(*c)
        g.close_path()
def grad(x0,y0,x1,y1,*st):
    p=C.LinearGradient(x0,y0,x1,y1);[p.add_color_stop_rgb(t,*c) for t,c in st];return p
def limb(d,a,b,bend,w=.031,ball=.036,foot=0):
    ax,ay=a;bx,by=b;L=math.hypot(bx-ax,by-ay)+1e-6;nx,ny=-(by-ay)/L,(bx-ax)/L;bend=max(-.30*L-.01,min(.30*L+.01,bend));m=((ax+bx)/2+nx*bend*1.25,(ay+by)/2+ny*bend*1.25);g=d.g
    def seg(col,ww):
        g.move_to(ax,ay);g.curve_to((ax+2*m[0])/3,(ay+2*m[1])/3,(bx+2*m[0])/3,(by+2*m[1])/3,bx,by);g.set_source_rgb(*col);g.set_line_width(ww);g.stroke()
    seg(INK,w);g.save();g.translate(-w*.16,w*.10);seg(mixc(INK,(.75,.62,.60),.30),w*.18);g.restore()
    if ball:
        d.ell(bx,by,ball,ball*.94);d.fs(INK,0);d.ell(bx-ball*.32,by+ball*.36,ball*.30,ball*.17,.6);d.fs(mixc(INK,(.8,.7,.7),.38),0)
    if foot:
        q=1 if foot>0 else -1;f=abs(foot);g.move_to(bx-q*w*.45,by-.012);g.line_to(bx-q*w*.45,by+.016);g.curve_to(bx+q*f*.5,by+.026,bx+q*f*1.35,by+.016,bx+q*f*1.4,by-.012);g.close_path();d.fs(INK,.006)
def hat(d,L,back,turn):
    g=d.g;k=L['hat'];sh=turn*.02
    if k in('m1','stahl'):
        c=hx('#6f7238' if k=='m1' else '#69727e')
        if back: return
        r=.188 if k=='m1' else .196
        g.new_path()
        if k=='m1':
            g.move_to(-r,.045);g.curve_to(-r*1.0,.22,-.10,.232,sh,.232);g.curve_to(.10,.232,r,.22,r,.045);g.curve_to(r*1.12,.028,r*1.10,.012,r*.95,.022);g.curve_to(.08,.052,-.08,.052,-r*.95,.022);g.curve_to(-r*1.1,.012,-r*1.12,.028,-r,.045);g.close_path()
        else:
            g.move_to(-r*.93,.07);g.curve_to(-r*.95,.22,-.10,.226,sh,.226);g.curve_to(.10,.226,r*.95,.22,r*.93,.07);g.curve_to(r*.98,.01,r*1.16,-.03,r*1.10,-.045);g.curve_to(r*.95,-.045,r*.86,.03,r*.66,.05);g.curve_to(.06,.062,-.06,.062,-r*.66,.05);g.curve_to(-r*.86,.03,-r*.95,-.045,-r*1.10,-.045);g.curve_to(-r*1.16,-.03,-r*.98,.01,-r*.93,.07);g.close_path()
        d.fs(grad(-.14,.2,.16,.03,(0,mixc(c,(1,1,.85),.36)),(.42,c),(1,mixc(c,(.1,.08,.25),.50))),.020)
        import random as _R;_q=_R.Random(4)
        for _ in range(46):
            u=_q.uniform(-1,1);v=_q.uniform(.07,.21);
            if abs(u)*.17<.17*math.sqrt(max(0,1-(v/.232)**2)): d.ell(u*.165,v,.0022+_q.random()*.0025,.0018);d.fs(mixc(c,(INK if _%2 else (1,1,.9)),.30),0)
        g.new_path();g.move_to(-r*.97,.040);g.curve_to(-.09,.066,.09,.066,r*.97,.040);g.curve_to(.09,.034,-.09,.034,-r*.97,.040);g.close_path();d.fs(mixc(c,INK,.72),.007)
        d.line([(-r*.9,.075),(-.09,.093),(.09,.093),(r*.9,.075)],.006,mixc(c,INK,.7),True)
        if k=='m1':
            for q in (-.12,-.06,0,.06,.12): d.line([(q*1.1,.095),(q*.85+sh,.2)],.0032,mixc(c,INK,.45),True)
            for z in (.125,.165,.2): d.line([(-.17*math.sqrt(max(0,1-(z/.235)**2))-.004,z-.012),(0,z+.006),(.17*math.sqrt(max(0,1-(z/.235)**2))+.004,z-.012)],.0032,mixc(c,INK,.45),True)
            for s in (-1,1): d.line([(s*.168,.03),(s*.163,-.05),(s*.135,-.1)],.008,mixc(hx('#8a6a3a'),INK,.35),True)
        else: d.ell(-.15,.11,.01,.01);d.fs(mixc(c,INK,.3),.005)
        d.line([(-.11,.17),(-.06,.2)],.012,mixc(c,(1,1,1),.55),True)
    elif k=='beret' and not back:
        c=hx(L['hatc']);d.poly([(-.165,.075),(-.205,.12),(-.15,.2),(.0,.225),(.15,.205),(.235,.14),(.2,.085),(.1,.1),(0,.108),(-.1,.1)]);d.fs(grad(-.1,.22,.1,.06,(0,mixc(c,(1,1,1),.25)),(1,mixc(c,INK,.35))),.013);d.line([(.0,.223),(.012,.252)],.014)
        d.line([(-.165,.075),(-.08,.1),(.08,.1),(.18,.08)],.012,INK,True)
    elif k in('bic','bic2') and not back:
        c=hx(L['hatc']);w=.262 if k=='bic' else .235;d.poly([(-w,.075),(-w*.97,.115),(-.13,.165),(-.07,.225),(.0,.247),(.07,.225),(.13,.165),(w*.97,.115),(w,.075),(.13,.066),(0,.058),(-.13,.066)]);d.fs(grad(-.1,.25,.1,.05,(0,mixc(c,(.75,.8,1),.30)),(.5,mixc(c,(.6,.6,.8),.08)),(1,mixc(c,(0,0,0),.4))),.019)
        d.line([(-w*.93,.106),(-.13,.152),(-.07,.208),(0,.229),(.07,.208),(.13,.152),(w*.93,.106)],.010,hx('#c99a3a') if k=='bic2' else mixc(c,(.7,.7,.8),.32),True);d.line([(-w*.9,.083),(-.10,.078),(.10,.078),(w*.9,.083)],.005,mixc(c,(1,1,1),.25),True)
        x=.085+sh;[(d.ell(x,.135,r,r*1.05),d.fs(hx(q),.007 if r>.03 else 0)) for r,q in((.033,'#d8372c'),(.023,'#f3efe4'),(.013,'#2d5aa8'))];d.line([(x,.103),(x+.012,.072)],.011,hx('#d8b04a'))
        if k=='bic2': d.poly([(x-.01,.165),(x-.03,.225),(x,.275),(x+.028,.225),(x+.012,.165)]);d.fs(grad(0,.27,0,.17,(0,hx('#d8372c')),(1,hx('#f3efe4'))),.010)
    elif k=='shako' and not back:
        c=hx(L['hatc']);d.poly([(-.148,.065),(-.152,.11),(-.178,.255),(-.09,.272),(.09,.272),(.178,.255),(.152,.11),(.148,.065),(0,.075)]);d.fs(grad(-.15,0,.15,0,(0,mixc(c,(1,1,1),.22)),(.4,c),(1,mixc(c,(0,0,0),.45))),.019);d.line([(-.168,.232),(0,.247),(.168,.232)],.012,hx('#d8b04a'),True)
        d.poly([(-.14,.075),(0,.088),(.14,.075),(.13,.040),(0,.048),(-.13,.040)]);d.fs(hx('#101014'),.010);d.poly([(sh-.035,.14),(sh,.125),(sh+.035,.14),(sh+.030,.185),(sh,.21),(sh-.030,.185)]);d.fs(hx('#d8b04a'),.008);d.line([(-.15,.11),(-.05,.155),(sh,.135)],.007,hx('#efe9d8'),True)
        d.poly([(sh-.016,.262),(sh-.030,.33),(sh,.378),(sh+.030,.33),(sh+.016,.262)]);d.fs(grad(0,.38,0,.26,(0,hx('#e0452f')),(1,hx('#a11f1a'))),.011)
    elif k=='top' and not back:
        c=hx(L['hatc']);d.poly([(-.12,.09),(-.135,.27),(-.05,.285),(.05,.285),(.135,.27),(.12,.09),(0,.082)]);d.fs(grad(-.13,0,.13,0,(0,mixc(c,(1,1,1),.28)),(.45,c),(1,mixc(c,(0,0,0),.4))),.018);d.poly([(-.123,.095),(-.127,.128),(0,.122),(.127,.128),(.123,.095),(0,.088)]);d.fs(hx('#8a2f28'),.008);d.poly([(-.225,.085),(-.12,.108),(0,.098),(.12,.108),(.225,.085),(.12,.062),(0,.056),(-.12,.062)]);d.fs(mixc(c,(1,1,1),.08),.015)
    elif k=='straw' and not back:
        c=hx(L['hatc']);d.poly([(-.125,.08),(-.11,.20),(0,.235),(.11,.20),(.125,.08)]);d.fs(grad(-.1,.2,.1,.05,(0,mixc(c,(1,1,1),.35)),(1,mixc(c,INK,.25))),.017);d.line([(-.12,.112),(0,.105),(.12,.112)],.020,hx('#a8402c'),True);d.poly([(-.27,.065),(-.13,.105),(0,.092),(.13,.105),(.27,.065),(.13,.050),(0,.044),(-.13,.050)]);d.fs(grad(0,.1,0,.04,(0,mixc(c,(1,1,1),.2)),(1,mixc(c,INK,.25))),.016)
        [d.line([(q,.098-.02*abs(q)/.2),(q*1.15,.058)],.0035,mixc(c,INK,.45)) for q in(-.2,-.15,-.1,-.05,0,.05,.1,.15,.2)];d.line([(.12,.09),(.16,.16),(.15,.20)],.006,mixc(c,INK,.3),True)
    elif k=='cap' and not back:
        c=hx(L['hatc']);d.poly([(-.158,.070),(-.165,.125),(-.12,.195),(0,.222),(.12,.195),(.165,.125),(.158,.070),(0,.085)]);d.fs(grad(-.12,.2,.12,.06,(0,mixc(c,(1,1,1),.30)),(1,mixc(c,INK,.3))),.019);d.line([(0,.222),(sh,.16),(sh,.09)],.006,mixc(c,INK,.5),True)
        d.poly([(sh-.13,.078),(sh,.098),(sh+.13,.078),(sh+.165,.040),(sh,.052),(sh-.165,.040)]);d.fs(grad(0,.1,0,.04,(0,mixc(c,(1,1,1),.12)),(1,mixc(c,INK,.45))),.015);d.ell(sh,.140,.030,.030);d.fs((.97,.95,.88),.007);d.ell(sh,.133,.012,.010);d.fs(c,0);[(d.ell(sh+q,.133+.016-abs(q)*.35,.005,.006),d.fs(c,0)) for q in(-.016,-.006,.006,.016)]
    elif k=='band' and not back:
        d.poly([(-.172,.060),(-.176,.105),(0,.118),(.176,.105),(.172,.060),(0,.072)]);d.fs((.97,.96,.93),.012);d.ell(sh,.092,.018,.018);d.fs(hx(L['hatc']),0);d.poly([(.17,.085),(.235,.115),(.245,.080),(.18,.070)]);d.fs((.97,.96,.93),.010);d.poly([(.17,.075),(.240,.055),(.225,.020),(.175,.062)]);d.fs((.97,.96,.93),.010)
    elif k=='flat' and not back:
        c=hx(L['hatc']);d.poly([(-.17,.07),(-.18,.13),(-.1,.2),(.06,.21),(.17,.15),(.18,.085),(.06,.105),(-.07,.105)]);d.fs(grad(-.1,.2,.1,.05,(0,mixc(c,(1,1,1),.25)),(1,mixc(c,INK,.3))),.013)
        d.poly([(-.03+sh,.105),(.06+sh,.118),(.17,.1),(.235,.065),(.2,.055),(.09,.075)]);d.fs(mixc(c,INK,.3),.011);[d.line([(q,.115),(q*.8,.195)],.004,mixc(c,INK,.5)) for q in(-.1,-.04,.03,.1)]
    elif k=='peak' and not back:
        c=hx(L['hatc']);d.poly([(-.16,.1),(-.215,.17),(-.13,.215),(0,.25),(.13,.215),(.215,.17),(.16,.1)]);d.fs(grad(0,.25,0,.09,(0,mixc(c,(1,1,1),.25)),(1,mixc(c,INK,.3))),.013)
        d.poly([(-.165,.055),(-.163,.105),(0,.125),(.163,.105),(.165,.055),(0,.075)]);d.fs(hx('#2d3340'),.011);d.poly([(-.14,.06),(0,.078),(.14,.06),(.13,.02),(0,.03),(-.13,.02)]);d.fs(grad(0,.08,0,.02,(0,(.3,.3,.36)),(1,(.07,.07,.1))),.011);d.line([(-.13,.066),(0,.085),(.13,.066)],.007,hx('#d8b04a'),True);d.ell(0,.1,.013,.013);d.fs(hx('#d8b04a'),.005)
    elif k=='phones' and not back:
        g.new_sub_path();g.arc(0,.02,.175,.1,pi-.1);g.set_source_rgb(*INK);g.set_line_width(.03);g.stroke();g.arc(0,.02,.175,.25,pi-.25);g.set_source_rgb(.45,.45,.5);g.set_line_width(.01);g.stroke()
        for s in (-1,1): d.ell(s*.172,-.005,.032,.055);d.fs((.2,.2,.24),.012);d.ell(s*.18,.0,.012,.03);d.fs((.5,.5,.56),0)
def hair(d,L,back,turn):
    c=hx(L['hair']);st=L.get('style');cap=L['hat'] not in(None,'phones','band');sd=-1 if turn>=0 else 1
    if back:
        if st=='cola': s=1 if turn<0 else -1;d.poly([(s*.10,.10),(s*.20,.13),(s*.275,.06),(s*.285,-.06),(s*.245,-.17),(s*.225,-.06),(s*.17,.0)]);d.fs(grad(0,.1,0,-.15,(0,mixc(c,(1,.95,.8),.25)),(1,c)),.018);d.line([(s*.19,.08),(s*.245,.0),(s*.25,-.10)],.005,mixc(c,INK,.4),True);d.ell(s*.165,.085,.022,.030,s*.5);d.fs(hx('#d8372c'),.009)
        return
    hi=mixc(c,(1,.95,.8),.30)
    if cap:
        for s in (-1,1):
            k=(1.25 if s==sd else .75)*(1.5 if L['kind']=='nap' else 1);d.poly([(s*.166,.07),(s*.178,.0),(s*.160,-.055*k),(s*(.150-.02*k),-.030*k),(s*(.142-.022*k),.012),(s*.128,.07)]);d.fs(grad(0,.07,0,-.05,(0,mixc(c,INK,.25)),(1,c)),.012)
        if L['kind']=='nap': d.poly([(-.075,.072),(-.050,.022),(-.018,.030),(-.030,.046),(.006,.036),(.016,.052),(.05,.072)]);d.fs(c,.010)
        return
    if st=='messy': P=[(-.176,-.035),(-.196,.05),(-.172,.12),(-.19,.165),(-.125,.165),(-.115,.215),(-.055,.195),(-.02,.245),(.035,.2),(.085,.235),(.10,.185),(.165,.185),(.158,.13),(.196,.075),(.176,-.02),(.150,.02),(.142,.066),(.095,.095),(.070,.062),(.02,.105),(-.03,.066),(-.075,.10),(-.115,.055),(-.142,.05),(-.150,-.02)]
    else: P=[(-.178,-.045),(-.190,.05),(-.150,.145),(-.05,.196),(.07,.192),(.155,.128),(.188,.04),(.174,-.03),(.152,-.005),(.140,.052),(.085,.088),(.02,.118),(-.045,.108),(-.10,.062),(-.145,.022),(-.152,-.03)]
    if sd>0: P=[(-x,y) for x,y in P][::-1]
    d.poly(P);d.fs(grad(-.1,.2,.12,.03,(0,hi),(.4,c),(1,mixc(c,INK,.30))),.019)
    for q in range(6): x=-.105+.042*q;d.line([(x,.175-.25*abs(x)),(x*1.08+.02,.13),(x*1.15+.03,.095)],.0045,mixc(c,INK if q%2 else (1,.95,.8),.42),True)
def wedge(d,x,y,w,ang,th,s,col):
    """ceja en cuña: gruesa por dentro, fina por fuera"""
    g=d.g;g.save();g.translate(x,y);g.rotate(ang);d.poly([(-s*w*.5,-th*.52),(-s*w*.52,th*.45),(0,th*.62),(s*w*.52,th*.12),(s*w*.56,-th*.12),(0,-th*.32)]);d.fs(col,.004);g.restore()
def teeth(d,x0,x1,yt,yb,n):
    for i in range(1,n): x=x0+(x1-x0)*i/n;d.line([(x,yt),(x,yb)],.0042)
def face(d,L,p):
    g=d.g;t=p.get('turn',0);lx,ly=p.get('look',(0,0));ey=p.get('eye','n');br=p.get('brow',0);mo=p.get('mouth','flat');cx=t*.082;sq=1-abs(t)*.20
    y=-.004-(.008 if L['hat'] in('m1','stahl') else .004 if L['hat'] in('peak','beret','flat','bic','bic2','shako','top','straw') else 0)+p.get('fy',0)
    if p.get('blink') and ey not in('squeeze','happy'): ey='closed'
    red,blu,pnk=p.get('red',0),p.get('blue',0),p.get('pink',0)+(.8 if p.get('cheek') else 0)
    if pnk>.05 or red>.35:
        for s in(-1,1):
            x=cx+s*.098*sq;d.ell(x,y-.048,.034,.021);g.set_source_rgba(.93,.30,.26,min(.62,.55*max(pnk,red*.8)));g.fill()
            for q in(-.014,0,.014): g.move_to(x+q+.005,y-.040);g.line_to(x+q-.005,y-.056);g.set_source_rgba(.70,.16,.16,min(.8,.75*max(pnk,red*.7)));g.set_line_width(.0042);g.stroke()
    if blu>.45: # rayas de susto en la frente
        for q in range(5): x=cx*.4-.085+.024*q+(.06 if t<0 else 0);g.move_to(x,.080);g.line_to(x,.080-.034-.012*(q%2));g.set_source_rgba(.22,.30,.55,min(1,(blu-.45)*2)*.8);g.set_line_width(.0052);g.stroke()
    if L.get('freck'):
        for s in(-1,1):
            for q in((0,0),(.018,.008),(.01,-.012)): d.ell(cx+s*.085*sq+q[0],y-.03+q[1],.0038,.0038);d.fs(hx('#c98a5a'),0)
    bul=p.get('bulge',0)
    for s in(() if ey=='none' else(-1,1)):
        near=1+.12*(s*t);x=cx+s*.054*sq;yy=y+.014
        if ey in('wide','bulge'):
            R=(.040+.016*bul+(.012 if ey=='bulge' else 0))*near;x=cx+s*(.046+.010*bul)*sq*(1.06 if ey=='bulge' else 1);d.ell(x,yy+.004,R*.94,R*1.05);d.fs((1,1,.99),.0115)
            if ey=='bulge':
                for q in(-.6,.2,.9): d.line([(x+s*R*.86*math.cos(q),yy+R*.86*math.sin(q)),(x+s*R*.5*math.cos(q+.1),yy+R*.5*math.sin(q+.1))],.0032,(.85,.25,.22))
            k=.0105 if ey=='wide' else .0085;d.ell(x+lx*R*.42,yy+.004+ly*R*.42,k,k*1.08);d.fs(INK,0)
        elif ey=='closed': d.line([(x-.026,yy+.002),(x,yy-.005),(x+.026,yy+.002)],.0125,INK,True)
        elif ey=='happy': d.line([(x-.028,yy-.011),(x-.012,yy+.013),(x+.012,yy+.013),(x+.028,yy-.011)],.0145,INK,True)
        elif ey=='squeeze': d.line([(x+s*.027,yy+.022),(x-s*.018,yy),(x+s*.027,yy-.022)],.0145,INK)
        elif ey=='sick':
            d.line([(x-.026,yy+.004),(x+.026,yy+.004)],.011);d.line([(x-.018,yy-.012),(x+.018,yy-.012)],.006)
        else:
            q=dict(n=1,half=.56,sly=.44).get(ey,1);A,Bv=.0205*near,.0300;g.save();g.rectangle(x-.06,yy-.06,.12,.06+Bv*(2*q-1));g.clip();d.ell(x+lx*.012,yy+ly*.010,A,Bv);d.fs(INK,0);d.ell(x+lx*.012+.0065,yy+ly*.010+.010*q,.0062,.0078);d.fs((1,1,1),0);g.restore()
            if q<1: d.line([(x-.034,yy+Bv*(2*q-1)+(.004*s*br)),(x+.034,yy+Bv*(2*q-1)-(.004*s*br))],.0115)
        one=p.get('one');h=yy+.062+(.024 if ey in('wide','bulge') else 0)+.012*bul+p.get('bh',0)*.022*(1 if s>0 or not one else -.75);h-=max(0,br)*.010
        wedge(d,x+s*.004,h,.064,-s*(-.30*br)+(0 if br else s*-.10),.021,s,mixc(INK,hx(L['hair']),.15))
    if red>.72: # vena de enfado
        X,Y=cx-.112*(1 if t>=0 else -1),.052
        for a in range(4): g.save();g.translate(X,Y);g.rotate(a*pi/2+.3);d.line([(.005,.022),(.006,.006),(.022,.005)],.0072,(.72,.08,.08),True);g.restore()
    if L.get('glasses'):
        for s in(-1,1): d.ell(cx+s*.056*sq,y+.014,.047+.010*bul,.045+.010*bul);d.fs(None,.0105);d.line([(cx+s*.056*sq-.022,y+.034),(cx+s*.056*sq-.008,y+.045)],.005,(1,1,1))
        d.line([(cx-.012,y+.020),(cx+.012,y+.020)],.009);[d.line([(cx+s*.102*sq,y+.022),(s*.158,y+.036)],.0085) for s in(-1,1)]
    mx=cx*1.18+p.get('mx',.010*(1 if t>=0 else -1));my=y-.072;m=L.get('mous');DK=hx('#4a1016');TG=hx('#e2625c')
    if m: my-=.014
    def mouth(P,fill=DK,w=.0125): d.poly(P);d.fs(fill,w)
    if mo=='flat': d.line([(mx-.024,my),(mx+.022,my+.003)],.0125)
    elif mo=='tiny': d.ell(mx,my,.010,.007);d.fs(DK,.007)
    elif mo=='smirk': d.line([(mx-.030,my-.006),(mx-.004,my-.013),(mx+.026,my+.002),(mx+.044,my+.019)],.0125,INK,True);d.line([(mx+.038,my+.026),(mx+.053,my+.013)],.008,INK)
    elif mo=='smile': d.line([(mx-.046,my+.012),(mx-.018,my-.012),(mx+.018,my-.012),(mx+.046,my+.012)],.0135,INK,True)
    elif mo=='sad': d.line([(mx-.036,my-.016),(mx-.010,my+.006),(mx+.010,my+.006),(mx+.036,my-.016)],.0130,INK,True)
    elif mo in('wob','zig'): d.line([(mx-.042,my-.008),(mx-.024,my+.010),(mx-.006,my-.008),(mx+.010,my+.009),(mx+.026,my-.008),(mx+.044,my+.006)],.0125,INK,True)
    elif mo=='puff': # aguantando aire
        d.line([(mx-.012,my+.006),(mx,my),(mx+.012,my+.006)],.0115,INK,True);[d.line([(cx+s*.066,y-.030),(cx+s*.088,y-.062),(cx+s*.064,y-.096)],.0085,INK,True) for s in(-1,1)]
    elif mo=='o': d.ell(mx,my-.006,.022,.026);d.fs(DK,.0125)
    elif mo=='O': d.ell(mx,my-.020,.034,.044);d.fs(DK,.0135);g.save();d.ell(mx,my-.020,.029,.039);g.clip();d.ell(mx,my-.060,.030,.022);d.fs(TG,0);g.restore();g.new_path()
    elif mo in('scream','rage'):
        k=1 if mo=='scream' else .86;W_,Ht=.066*k,.074*k;yt=my+.026;P=[(mx-W_*.80,yt-.004),(mx,yt+.008),(mx+W_*.80,yt-.004),(mx+W_,yt-Ht*.62),(mx+W_*.55,yt-Ht*1.12),(mx-W_*.55,yt-Ht*1.12),(mx-W_,yt-Ht*.62)];mouth(P,DK,.0145);g.save();d.poly(P);g.clip()
        d.ell(mx,yt-Ht*1.12,W_*.66,.026);d.fs(TG,.005);g.rectangle(mx-W_,yt-.018,W_*2,.04);d.fs((1,1,.97),.006);teeth(d,mx-W_*.8,mx+W_*.8,yt+.01,yt-.018,6)
        if mo=='rage': g.rectangle(mx-W_,yt-Ht*1.2,W_*2,.022);d.fs((1,1,.97),.006);teeth(d,mx-W_*.8,mx+W_*.8,yt-Ht*1.2,yt-Ht*1.2+.022,6)
        g.restore();g.new_path();d.poly(P);d.fs(None,.0145)
    elif mo in('grin','laugh'):
        W_=.066;H_=.044 if mo=='grin' else .078;P=[(mx-W_,my+.022),(mx-W_*.4,my+.012),(mx+W_*.4,my+.012),(mx+W_,my+.022),(mx+W_*.72,my+.012-H_*.70),(mx,my+.012-H_),(mx-W_*.72,my+.012-H_*.70)]
        mouth(P,(1,1,.97) if mo=='grin' else DK,.0135);g.save();d.poly(P);g.clip()
        if mo=='grin': teeth(d,mx-W_,mx+W_,my+.03,my-.05,7);d.line([(mx-W_,my-.006),(mx,my-.012),(mx+W_,my-.006)],.0042,INK,True)
        else: g.rectangle(mx-W_,my-.004,W_*2,.04);d.fs((1,1,.97),.006);d.ell(mx,my-.062,.036,.024);d.fs(TG,.005)
        g.restore();g.new_path();d.poly(P);d.fs(None,.0135);[d.line([(mx+s*(W_+.004),my+.030),(mx+s*(W_-.001),my+.014)],.009) for s in(-1,1)]
    elif mo=='grit':
        W_,H_=.054,.026;P=[(mx-W_,my-H_*.6),(mx-W_*.96,my+H_*.7),(mx,my+H_*1.05),(mx+W_*.96,my+H_*.7),(mx+W_,my-H_*.6),(mx,my-H_*1.05)];mouth(P,(1,1,.97),.0140);teeth(d,mx-W_,mx+W_,my+H_*.85,my-H_*.85,6);d.line([(mx-W_*.96,my),(mx+W_*.96,my)],.0046)
    elif mo in('a','e'):
        W_,H_=(.042,.046) if mo=='a' else(.048,.024);P=[(mx-W_,my+.014),(mx,my+.012),(mx+W_,my+.014),(mx+W_*.7,my-H_*.8),(mx,my-H_),(mx-W_*.7,my-H_*.8)];mouth(P);g.save();d.poly(P);g.clip();g.rectangle(mx-W_,my+.003,W_*2,.03);d.fs((1,1,.97),.004);d.ell(mx,my-H_,W_*.6,.014);d.fs(TG,0);g.restore();g.new_path();d.poly(P);d.fs(None,.0125)
    if m:
        c=hx(L.get('mc',L['hair']));q=my+(.034 if mo in('scream','rage','laugh','O') else .026)
        if m=='thin':
            for s in(-1,1): d.poly([(mx+s*.004,q+.001),(mx+s*.020,q+.010),(mx+s*.046,q-.006),(mx+s*.018,q-.003)]);d.fs(c,.004)
        else:
            for s in(-1,1):
                P=[(mx,q+.010),(mx+s*.034,q+.018),(mx+s*.066,q-.002),(mx+s*.088,q+(.028 if m=='curl' else -.030)),(mx+s*.056,q-.018),(mx+s*.016,q-.014)];d.poly(P);d.fs(grad(0,q+.02,0,q-.03,(0,mixc(c,(1,1,1),.18)),(1,c)),.010)
    if p.get('sweat'):
        for k in range(int(p['sweat'])):
            s=(1,-1)[k%2]*(-1 if t>0 else 1);f=(p.get('sp',0)*1.3+.5*k)%1;x=cx*.3+s*(.118+.012*k);yy=.040-.085*f;r=.019;g.new_path();g.move_to(x,yy+r*2.0);g.curve_to(x+r*1.3,yy+r*.2,x+r*1.05,yy-r,x,yy-r);g.curve_to(x-r*1.05,yy-r,x-r*1.3,yy+r*.2,x,yy+r*2.0);d.fs(hx('#8fd0f4'),.0075);d.ell(x-r*.35,yy-r*.1,r*.22,r*.4);d.fs((1,1,1),0)
    if p.get('tears'):
        for s in(-1,1): d.poly([(cx+s*.054*sq-.012,y-.01),(cx+s*.054*sq+.012,y-.01),(cx+s*.075*sq+.014,y-.12),(cx+s*.075*sq-.014,y-.12)]);d.fs(hx('#9ad6f5'),.006)
SHAPE=dict( # huevos irregulares, sentido horario desde arriba
 egg=[(-.012,.156),(.092,.136),(.154,.062),(.172,-.030),(.136,-.112),(.040,-.156),(-.066,-.150),(-.148,-.098),(-.172,-.012),(-.146,.076),(-.088,.136)],
 pear=[(.010,.160),(.090,.130),(.136,.058),(.172,-.044),(.156,-.112),(.060,-.152),(-.060,-.154),(-.160,-.108),(-.168,-.036),(-.128,.066),(-.072,.138)],
 sq=[(-.020,.152),(.108,.140),(.160,.070),(.168,-.030),(.150,-.110),(.050,-.150),(-.070,-.156),(-.152,-.112),(-.164,-.020),(-.156,.080),(-.110,.140)],
 long=[(.004,.170),(.088,.146),(.140,.070),(.156,-.030),(.130,-.122),(.040,-.172),(-.050,-.170),(-.132,-.116),(-.154,-.020),(-.138,.080),(-.080,.148)])
def headpath(d,L,p):
    P=SHAPE[L.get('shape','egg')];t=p.get('turn',0);jaw=dict(scream=.026,rage=.016,O=.016,laugh=.014,a=.006).get(p.get('mouth'),0);puf=.016 if p.get('mouth')=='puff' else 0;o=[]
    for x,y in P:
        if t<0: x=-x
        lo=max(0,-y/.156);x*=1+puf*5*lo*(1-lo)+.02*lo;y-=jaw*lo;x+=.014*t*(y/.156)*-1+(.006*t);o.append((x,y))
    if t<0:o=o[::-1]
    d.poly(o)
def torso(d,L,p):
    g=d.g;c=hx(L['coat']);k=L['kind'];b=p.get('belly',0)
    P=[(-.078,.0),(-.098-b,.07),(-.092,.17),(-.075,.262),(0,.288),(.075,.262),(.092,.17),(.098+b,.07),(.078,.0),(0,-.014)]
    d.poly(P);d.fs(grad(-.1,0,.1,0,(0,mixc(c,(1,1,.9),.18)),(.25,mixc(c,(1,1,.9),.05)),(.62,c),(1,mixc(c,(.12,.08,.28),.36))),0)
    d.poly(P);g.save();g.clip();I=mixc(c,INK,.78);t=p.get('turn',0)*.03
    if k in('gi','ge'):
        belt=hx('#a98d4d') if k=='gi' else hx('#26262c')
        d.line([(t,.29),(t,.0)],.006,I);[(d.ell(t+.012,y,.0065,.0065),d.fs(mixc(c,(1,1,1),.3),.004)) for y in(.235,.19,.15)]
        for s in(-1,1): d.poly([(t+s*.02,.215),(t+s*.068,.215),(t+s*.068,.158),(t+s*.02,.158)],False);d.fs(mixc(c,(1,1,1),.07),.006,I);d.line([(t+s*.02,.198),(t+s*.044,.188),(t+s*.068,.198)],.005,I)
        d.poly([(t-.0,.255),(t-.05,.285),(t-.055,.24)],False);d.fs(mixc(c,(0,0,0),.12),.006,I);d.poly([(t+.0,.255),(t+.05,.285),(t+.055,.24)],False);d.fs(mixc(c,(0,0,0),.12),.006,I)
        g.rectangle(-.14,.085,.28,.034);d.fs(belt,.007,INK)
        for s in(-.075,-.043,.045,.077): g.rectangle(t+s-.013,.066,.027,.046);d.fs(mixc(belt,(1,1,1),.08),.006,INK);d.line([(t+s-.013,.094),(t+s+.014,.094)],.004)
        g.rectangle(t-.016,.083,.034,.038);d.fs(hx('#d9c37a') if k=='gi' else hx('#c9ced6'),.006)
        for s in(-1,1): d.line([(s*.06+t,.12),(s*.055+t,.28)],.012,mixc(belt,INK,.25))
    elif k in('nap','off'):
        W_=hx('#f4efe2') if k=='nap' else hx('#efe7d2');d.poly([(-.040+t,.29),(-.046+t,.15),(-.060+t,-.02),(.060+t,-.02),(.046+t,.15),(.040+t,.29)]);d.fs(W_,.007,I);[(d.ell(t,y,.0065,.0065),d.fs(hx('#d8b04a'),.004)) for y in(.225,.19,.155,.12,.085)];d.line([(t-.05,.055),(t-.018,.050)],.005,I);d.line([(t+.018,.050),(t+.05,.055)],.005,I)
        rc=hx('#c23a2c');
        for s in(-1,1): d.poly([(t+s*.045,.292),(t+s*.082,.245),(t+s*.060,.165),(t+s*.048,.235)]);d.fs(rc if k=='off' else mixc(c,(1,1,1),.12),.007,I);[(d.ell(t+s*.078,y,.0065,.0065),d.fs(hx('#d8b04a'),.004)) for y in(.21,.165,.12,.075)]
        d.poly([(-.052,.268),(0,.250),(.052,.268),(.050,.305),(-.050,.305)]);d.fs(rc,.008);d.poly([(-.022,.275),(0,.225),(.022,.275)]);d.fs((1,1,.98),.006)
        if k=='nap': d.line([(-.07,.27),(.075,.03)],.026,hx('#c23a2c'));d.line([(-.07,.27),(.075,.03)],.009,hx('#e9574a'));d.poly([(-.066+.017*(1 if i%2 else .45)*math.cos(i*pi/5)+0*t,.175+.017*(1 if i%2 else .45)*math.sin(i*pi/5)) for i in range(10)],False);d.fs(hx('#e2c56a'),.005)
        else: d.line([(-.085,.25),(.07,.05)],.020,W_);d.line([(-.085,.25),(.07,.05)],.004,mixc(W_,INK,.4))
        if L.get('gala'): g.rectangle(-.14,.018,.28,.036);d.fs(hx('#d8b04a'),.007);d.line([(-.12,.036),(.12,.036)],.006,rc);[d.line([(s*.04,.265),(s*.066,.18)],.006,hx('#e2c56a')) for s in(-1,1)]
    elif k=='stripe':
        for i in range(9): d.line([(-.12,.02+i*.032),(0,.012+i*.032),(.12,.02+i*.032)],.013,hx('#2d4a86'),True)
        d.poly([(-.06,.262),(0,.235),(.06,.262),(.05,.292),(-.05,.292)]);d.fs(hx('#d8372c'),.009);d.poly([(.03,.25),(.055,.2),(.075,.215)]);d.fs(hx('#d8372c'),.008)
        g.rectangle(-.12,-.02,.24,.062);d.fs(hx('#3d4766'),.008)
    elif k=='agt':
        d.poly([(-.05,.262),(0,.215),(.05,.262),(.045,.30),(-.045,.30)]);d.fs(mixc(c,(1,1,1),.25),.008);d.line([(t,.22),(t,0)],.006,I);[(d.ell(t+.011,y,.006,.006),d.fs((.95,.9,.75),.004)) for y in(.18,.14,.10)]
        for s in(-1,1): d.poly([(t+s*.022,.185),(t+s*.070,.185),(t+s*.068,.125),(t+s*.024,.125)],False);d.fs(mixc(c,(1,1,1),.10),.006,I)
        d.poly([(t+.046+.022*(1 if i%2 else .5)*math.cos(i*pi/5+pi/2),.212+.022*(1 if i%2 else .5)*math.sin(i*pi/5+pi/2)) for i in range(10)],False);d.fs(hx('#e8b93a'),.006);g.rectangle(-.14,.055,.28,.034);d.fs(hx('#3a2a20'),.007);g.rectangle(t-.016,.053,.034,.038);d.fs(hx('#d8b04a'),.006);g.rectangle(t+.052,.030,.030,.050);d.fs((.15,.15,.18),.006)
    elif k=='kim':
        d.poly([(-.05,.30),(t+.012,.12),(.05,.30)]);d.fs(hx('#e8c9a8'),.0,I);[d.line([(-.055*s,.30),(t+.020*-s,.10),(t-.02*s,-.02)],.020,mixc(c,INK,.16)) for s in(-1,1)];[d.line([(-.055*s,.30),(t+.020*-s,.10),(t-.02*s,-.02)],.005,I) for s in(-1,1)];g.rectangle(-.14,.070,.28,.032);d.fs((.12,.11,.14),.007);d.poly([(t-.01,.085),(t-.05,-.0),(t-.028,-.01),(t+.0,.075)]);d.fs((.12,.11,.14),.006);d.poly([(t+.01,.085),(t+.045,.005),(t+.025,-.01),(t,.075)]);d.fs((.14,.13,.16),.006);d.ell(t,.086,.016,.014);d.fs((.12,.11,.14),.006)
    elif k=='apron2': d.line([(t,.29),(t,0)],.006,I);d.poly([(-.05,.262),(0,.235),(.05,.262),(.045,.30),(-.045,.30)]);d.fs(mixc(c,(1,1,1),.3),.008);[d.line([(-.12,y),(.12,y)],.012,mixc(c,(1,1,1),.35)) for y in(.06,.13)]
    elif k=='vest':
        d.poly([(-.045,.3),(0,.13),(.045,.3)],False);d.fs(hx('#f4efe2'),.007,I);d.poly([(t-.012,.27),(t+.012,.27),(t+.016,.18),(t,.15),(t-.016,.18)],False);d.fs(hx('#b4472f'),.006)
        d.line([(t,.13),(t,0)],.006,I);[(d.ell(t+.013,y,.006,.006),d.fs(hx('#e2c56a'),.004)) for y in(.105,.065,.03)];[d.line([(s*.035,.07),(s*.072,.075)],.007,I) for s in(-1,1)]
    elif k=='apron':
        d.poly([(-.052,.225),(.052,.225),(.075,.13),(.082,-.03),(-.082,-.03),(-.075,.13)]);d.fs(hx('#6f89a8'),.008,I);[d.line([(s*.05,.225),(s*.035,.3)],.009,hx('#4a6280')) for s in(-1,1)];d.poly([(-.045,.1),(.045,.1),(.04,.045),(-.04,.045)],False);d.fs(hx('#7f98b6'),.006,I)
    elif k=='ofi':
        for s in(-1,1):
            for y in(.2,.15,.1,.05): d.ell(s*.035+t,y,.0085,.0085);d.fs(hx('#d8b04a'),.004)
        d.line([(t-.0,.29),(t,.0)],.006,I);d.poly([(-.06,.262),(0,.24),(.06,.262),(.05,.3),(-.05,.3)]);d.fs(hx('#3a4150'),.008);d.line([(-.09,.24),(.09,.09)],.018,hx('#5a3b22'));g.rectangle(-.14,.066,.28,.028);d.fs(hx('#5a3b22'),.007);g.rectangle(-.014,.062,.03,.036);d.fs(hx('#d8b04a'),.006)
    if L.get('splat'):
        for x,y,r,q in((-.05,.14,.012,'#f3efe2'),(.03,.06,.015,'#e0452f'),(.05,.17,.009,'#4aa0d0'),(-.03,.04,.008,'#f0c030'),(.0,.1,.007,'#f3efe2')): d.ell(x,y,r,r*.85);d.fs(hx(q),0)
    d.line([(-.078,.05),(-.08,.12),(-.068,.2)],.010,mixc(c,(1,1,.95),.55),True)
    g.restore();g.new_path();d.poly(P);d.fs(None,.0205)
    if k in('nap','off'):
        for s in(-1,1):
            for q in range(5): x=s*(.070+.013*q);d.line([(x,.262-.006*q),(x+s*.006,.226-.006*q)],.0095,INK);d.line([(x,.262-.006*q),(x+s*.005,.230-.006*q)],.0052,hx('#e2c56a'))
            d.poly([(s*.052,.272),(s*.090,.283),(s*.132,.262),(s*.128,.246),(s*.085,.258)]);d.fs(hx('#d8b04a'),.009)
def prop(d,k,x,y,a=0,t=0):
    g=d.g;g.save();g.translate(x,y);g.rotate(a)
    if k=='brush': g.move_to(-.05,0);g.line_to(.11,0);g.set_source_rgb(*INK);g.set_line_width(.026);g.stroke();g.move_to(-.05,0);g.line_to(.11,0);g.set_source_rgb(*hx('#d08a3c'));g.set_line_width(.01);g.stroke();g.rectangle(.11,-.014,.022,.028);d.fs((.8,.82,.86),.006);d.poly([(.132,-.014),(.165,-.01),(.185,.0),(.165,.012),(.132,.014)]);d.fs((.97,.95,.9),.007)
    elif k=='palette':
        d.poly([(-.07,0),(-.05,.05),(.02,.065),(.09,.04),(.1,-.01),(.05,-.045),(-.03,-.04)]);d.fs(hx('#c98d4e'),.010);[(d.ell(q,w,.013,.011),d.fs(hx(z),.004)) for q,w,z in((-.03,.03,'#e0452f'),(.015,.045,'#f3efe2'),(.055,.03,'#6f7434'),(.07,-.002,'#4aa0d0'))]
    elif k=='plan': g.rectangle(-.09,-.06,.18,.13);d.fs(hx('#3e78b8'),.010);[d.line([(-.07,q),(.07,q)],.003,(.8,.9,1)) for q in(-.035,0,.035)];d.poly([(-.05,-.02),(-.03,.01),(.03,.01),(.05,-.02)],False);d.fs(None,.006,(1,1,1));d.line([(.0,.02),(.06,.03)],.007,(1,1,1))
    elif k=='bino':
        for s in(-1,1): d.poly([(s*.012,-.028),(s*.012,.03),(s*.062,.036),(s*.062,-.034)]);d.fs(grad(0,.04,0,-.03,(0,(.34,.34,.4)),(1,(.1,.1,.13))),.010);d.ell(s*.038,.0,.021,.021);d.fs(hx('#6fb6d8'),.007);d.ell(s*.038-.006,.007,.006,.006);d.fs((1,1,1),0)
    elif k=='rod': d.line([(-.05,-.02),(.35,.3)],.013);d.line([(.35,.3),(.42,-.34)],.004,(.9,.9,.95));d.ell(.42,-.35,.012,.02);d.fs(hx('#e0452f'),.006)
    elif k=='farol':
        d.line([(0,0),(0,-.06)],.006);g.save();g.translate(0,-.13);rg=C.RadialGradient(0,0,0,0,0,.13);rg.add_color_stop_rgba(0,1,.75,.3,.75);rg.add_color_stop_rgba(1,1,.6,.2,0);g.set_source(rg);g.arc(0,0,.13,0,6.3);g.fill();g.rectangle(-.032,-.045,.064,.085);d.fs((1,.86,.45),.009);g.rectangle(-.038,.036,.076,.016);d.fs((.25,.22,.2),.006);g.rectangle(-.038,-.058,.076,.016);d.fs((.25,.22,.2),.006);g.restore()
    elif k=='gun':
        d.poly([(-.26,-.050),(-.25,.012),(-.13,.020),(.02,.016),(.02,-.012),(-.10,-.018),(-.16,-.040)]);d.fs(grad(0,.02,0,-.05,(0,hx('#a8703c')),(1,hx('#6b4020'))),.011);g.rectangle(.0,-.012,.42,.016);d.fs(hx('#8a5a30'),.009);g.rectangle(.0,.002,.50,.017);d.fs(grad(0,.02,0,0,(0,(.75,.77,.82)),(1,(.35,.36,.42))),.009);[(g.rectangle(x,-.014,.012,.036),d.fs(hx('#d8b04a'),.006)) for x in(.12,.26,.38)];d.poly([(-.05,.014),(-.055,.045),(-.030,.050),(-.018,.016)]);d.fs((.55,.56,.6),.008);d.ell(-.02,-.024,.020,.016);d.fs(None,.008)
    elif k=='stick': d.line([(-.05,-.01),(.30,.05)],.030);d.line([(-.05,-.01),(.30,.05)],.016,hx('#a8703c'))
    elif k=='whip':
        d.line([(-.05,0),(.14,.03)],.026);d.line([(-.05,0),(.14,.03)],.013,hx('#7a3a26'));P=[(.14+.055*i,.03+.10*math.sin(i*.75+t)*(1+.15*i)*.6+.012*i) for i in range(9)];d.line(P,.012,INK,True);d.line(P,.0045,hx('#8a5a40'),True)
    elif k=='quill': d.poly([(0,0),(.018,.05),(.05,.15),(.10,.21),(.085,.12),(.045,.04)]);d.fs((.97,.96,.92),.008);d.line([(0,0),(.09,.19)],.004)
    elif k=='book': d.poly([(-.12,-.05),(-.13,.05),(-.02,.035),(0,.02),(.02,.035),(.13,.05),(.12,-.05),(0,-.075)],False);d.fs((.97,.94,.85),.011);d.line([(0,.02),(0,-.075)],.006);[d.line([(s*.03,q-.004),(s*.105,q+.008)],.004,hx('#5a4a40')) for s in(-1,1) for q in(.012,-.008,-.028)]
    elif k=='glass': d.line([(0,-.03),(0,.03)],.008);d.poly([(-.022,.03),(-.030,.10),(.030,.10),(.022,.03)],False);d.fs(hx('#f1d27a'),.007);d.line([(-.02,-.032),(.02,-.032)],.008);d.ell(.0,.075,.005,.005);d.fs((1,1,1),0)
    elif k=='list':
        d.poly([(-.06,.10),(.06,.10),(.055,-.16),(.02,-.19),(-.055,-.17)],False);d.fs((.97,.94,.85),.010);[d.line([(-.042,q),(.04-.02*(i%3),q)],.005,hx('#5a4a40')) for i,q in enumerate((.07,.045,.02,-.005,-.03,-.055,-.08,-.105,-.13))];d.ell(.02,-.155,.014,.014);d.fs(hx('#c23a2c'),.005)
    elif k=='torch':
        d.poly([(-.07,-.020),(-.07,.020),(.05,.020),(.085,.036),(.105,.036),(.105,-.036),(.085,-.036),(.05,-.020)],False);d.fs(grad(0,.03,0,-.03,(0,(.42,.42,.48)),(1,(.10,.10,.13))),.010);d.ell(.107,0,.010,.034);d.fs((1,.97,.75),.007);g.rectangle(-.02,.010,.03,.012);d.fs(hx('#d8372c'),.004)
    elif k=='bot':
        d.poly([(-.036,-.10),(-.036,.045),(-.014,.085),(-.014,.135),(.014,.135),(.014,.085),(.036,.045),(.036,-.10)],False);d.fs(grad(-.03,0,.03,0,(0,hx('#e0913a')),(.5,hx('#b5601c')),(1,hx('#7a3a10'))),.011);g.rectangle(-.030,-.065,.060,.075);d.fs((.97,.93,.80),.006);d.line([(-.018,-.01),(.018,-.01)],.007,hx('#7a2a1c'));d.line([(-.014,-.035),(.014,-.035)],.004);g.rectangle(-.017,.128,.034,.026);d.fs(hx('#2a2024'),.007);d.line([(-.024,-.08),(-.024,.03)],.006,(1,.9,.7))
    elif k=='chips':
        d.poly([(-.06,-.09),(-.066,.0),(-.058,.095),(.058,.095),(.066,0),(.06,-.09)],False);d.fs(grad(-.05,0,.05,0,(0,hx('#f7c93a')),(1,hx('#e08a1c'))),.011);d.line([(-.058,.078),(.058,.078)],.005);d.line([(-.06,-.074),(.06,-.074)],.005);d.ell(0,.0,.036,.026);d.fs(hx('#d8372c'),.006);d.ell(0,.0,.022,.013);d.fs((1,.95,.8),.004)
    elif k=='phone':
        g.rectangle(-.045,-.08,.09,.165);d.fs((.12,.12,.15),.010);g.rectangle(-.037,-.066,.074,.135);d.fs(hx('#9fd4ee'),.004);d.ell(.0,-.0,.022,.02);d.fs((.6,.6,.63),.005);d.line([(-.016,.004),(.016,.004)],.010)
    elif k=='clip':
        g.rectangle(-.07,-.10,.14,.19);d.fs(hx('#a8703c'),.010);g.rectangle(-.058,-.088,.116,.160);d.fs((.98,.96,.9),.005);[d.line([(-.042,q),(.036,q)],.005,hx('#5a4a40')) for q in(.045,.02,-.005,-.03,-.055)];g.rectangle(-.024,.072,.048,.026);d.fs((.7,.72,.76),.006)
    elif k=='mug': g.rectangle(-.03,-.03,.055,.065);d.fs(hx('#e9e6da'),.009);d.ell(.036,.0,.014,.02);d.fs(None,.009)
    elif k=='paper': g.rectangle(-.045,-.055,.09,.12);d.fs((.97,.95,.88),.008);[d.line([(-.03,q),(.03,q)],.004) for q in(-.03,-.01,.01,.03)]
    elif k=='valve': d.lathe=None;d.ell(0,0,.026,.026);d.fs(hx('#d8321f'),.010);d.ell(-.007,.008,.007,.006);d.fs((1,.8,.75),0)
    g.restore()
def _sh():
    q=C.LinearGradient(0,.108,0,.022);q.add_color_stop_rgba(0,.20,.10,.28,.62);q.add_color_stop_rgba(.55,.20,.10,.28,.30);q.add_color_stop_rgba(1,.20,.10,.28,0);return q
def loc(q,dy,hip,lean):
    x,y=q[0],q[1]-dy-(hip-.012);c,s=math.cos(lean),math.sin(lean);return (x*c-y*s,x*s+y*c)
def draw(look,p,S=560,fl=1):
    """Devuelve RGBA uint8 (H,W,4), alfa recto. Lienzo 1.7 x 1.62 unidades; pies en (0.85,0.10)."""
    W=int(S*1.7);Hh=int(S*1.62);d=D(W,Hh,W/2,Hh-.10*S,S);g=d.g;L=LOOK[look]
    if fl<0: g.scale(-1,1)
    sq=p.get('sq',1);g.scale(1/math.sqrt(sq),sq);hip=p.get('hip',.345);lean=p.get('lean',0);legs=p.get('legs','stand');dy=p.get('dy',0);ph=p.get('ph',0)
    g.translate(0,dy);HP=[(-.042,hip),(.042,hip)]
    if legs=='stand': F=[(-.062,.012),(.062,.012)];B_=[.018,-.018]
    elif legs=='wide': F=[(-.15,.012),(.15,.012)];B_=[.05,-.05]
    elif legs=='sit': F=[(.17,hip-.2),(.24,hip-.16)];B_=[.12,.12]
    elif legs=='hang': F=[(-.05+.05*math.sin(ph),.03),(.05+.05*math.sin(ph+1),.02)];B_=[.03,-.03]
    elif legs=='pedal': F=[(.10+.07*math.cos(ph),.17+.07*math.sin(ph)),(.10-.07*math.cos(ph),.17-.07*math.sin(ph))];B_=[.08,.08]
    elif legs=='run':
        F=[];B_=[]
        for q in(0,pi): a=ph+q;F.append((.26*math.cos(a)-.02,.014+max(0,math.sin(a))*.17));B_.append(.06+.09*max(0,math.sin(a)))
    elif legs=='split': F=[(-.17,.012),(.13,.012)];B_=[.03,.05]
    else:
        F=[];B_=[]
        for q in(0,pi):
            a=ph+q;F.append((.15*math.cos(a),.012+max(0,math.sin(a))*.085));B_.append(.045+.05*max(0,math.sin(a)))
    ft=.05
    if p.get('FL'): F=[p['FL'],p['FR']]
    if fl<0 and p.get('FL'): F=[(-x,y) for x,y in F]
    for i in () if legs=='none' else (1,0) if legs in('sit','pedal','walk','run') else(0,1): limb(d,HP[i],F[i],B_[i],.030,0,ft if legs not in('stand','wide','hang') else(ft if i else -ft)*(1 if legs!='hang' else .6))
    g.save();g.translate(0,hip-.012);g.rotate(-lean)
    sh=.215;aL=p.get('aL',(-.17,.02));aR=p.get('aR',(.17,.02));bL=p.get('bL',.05);bR=p.get('bR',-.05)
    for k,g_ in(('AL','gL'),('AR','gR')):
        if p.get(k):
            q=loc((p[k][0]*fl,p[k][1]),dy,hip,lean);w_=p.get(g_,1);z_=aL if k=='AL' else aR;q=tuple(u+(v-u)*w_ for u,v in zip(z_,q))
            if k=='AL': aL=q
            else: aR=q
    if p.get('Lback'): limb(d,(-.082,sh),aL,bL)
    if p.get('Rback'): limb(d,(.082,sh),aR,bR)
    car=p.get('carrot',0)
    if not car: torso(d,L,p)
    g.new_path()
    def arms():
        for k,(a,bb,pr,pa,x) in dict(L=(aL,bL,p.get('pL'),p.get('paL',0),-.082),R=(aR,bR,p.get('pR'),p.get('paR',0),.082)).items():
            if pr: prop(d,pr,a[0],a[1],pa)
            if not p.get(k+'back'): limb(d,(x,sh),a,bb)
            elif pr: d.ell(a[0],a[1],.031,.031);d.fs(INK,0)
    if not p.get('armsfront'): arms()
    g.save();g.translate(p.get('hx',0),.428);g.rotate(-p.get('tilt',0));hair(d,L,True,p.get('turn',0))
    hs=p.get('hs',(1,1));g.scale(*hs);tone=p.get('skin',SK);red,blu,grn,pur=[min(1,max(0,p.get(k,0))) for k in('red','blue','green','purple')]
    CR,CB,CG,CP=(.90,.17,.11),(.55,.72,.97),(.60,.80,.36),(.60,.30,.66)
    lo_=tone;hi_=tone
    for k,cc,wl in((red,CR,.62),(blu,CB,.30),(grn,CG,.80),(pur,CP,.85)): hi_=mixc(hi_,cc,k*.92);lo_=mixc(lo_,cc,k*wl)
    ps=grad(0,.15,0,-.16,(0,hi_),(.45,mixc(hi_,lo_,.6)),(1,lo_));pe=C.RadialGradient(-.045,.045,.05,0,0,.185);sc_=mixc((.80,.52,.52),mixc(hi_,(.35,.25,.45),.55),.55);pe.add_color_stop_rgba(0,*sc_,0);pe.add_color_stop_rgba(.62,*sc_,0);pe.add_color_stop_rgba(1,*sc_,.52)
    headpath(d,L,p);d.fs(ps,0);headpath(d,L,p);g.save();g.clip();g.set_source(pe);g.paint()
    if L['hat'] in('m1','stahl','peak','beret','flat','bic','bic2','shako','top','straw') and not p.get('back'): g.set_source(_sh());g.paint()
    if red>.85 or blu>.8 or 1: g.new_path();g.move_to(-.125,.07);g.curve_to(-.14,.03,-.142,-.01,-.132,-.04);g.set_source_rgba(1,1,.97,.55*(1-.5*blu));g.set_line_width(.010);g.stroke()
    g.restore();g.new_path();headpath(d,L,p);d.fs(None,.0225)
    if p.get('back'):
        c_=hx(L['hair']);headpath(d,L,p);g.save();g.clip();d.poly([(-.23,-.085),(-.23,.22),(.23,.22),(.23,-.085),(.11,-.118),(.03,-.100),(-.05,-.122),(-.13,-.096)]);d.fs(grad(-.12,.1,.14,-.1,(0,mixc(c_,(1,1,.9),.22)),(1,mixc(c_,INK,.35))),.012)
        for q in range(9): x=-.14+.035*q;d.line([(x*.8,.06),(x*1.02,-.02),(x*1.0,-.085-.02*(q%2))],.0042,mixc(c_,INK,.35),True)
        g.restore();g.new_path();headpath(d,L,p);d.fs(None,.0225)
    else: face(d,L,p)
    g.new_path();hair(d,L,False,p.get('turn',0));g.save();g.translate(0,p.get('hatup',0)+(.040 if L['hat'] in('m1','stahl') else .026 if L['hat'] in('peak','beret','flat','bic','bic2','shako','top','straw') else 0));g.rotate(p.get('hatr',0)+.035*p.get('turn',0));(p.get('nohat') or hat(d,L,False,p.get('turn',0)));g.restore();g.restore()
    if p.get('armsfront'): arms()
    g.restore()
    a=np.frombuffer(d.sf.get_data(),np.uint8).reshape(Hh,d.sf.get_stride()//4,4)[:,:W].copy();al=a[...,3:4].astype(np.uint16);rgb=np.where(al>0,np.minimum(255,a[...,:3].astype(np.uint16)*255//np.maximum(al,1)),30).astype(np.uint8)
    return np.dstack([rgb[...,2],rgb[...,1],rgb[...,0],a[...,3]])
def draw_carrot(p,S=560,fl=1):
    W=int(S*1.7);Hh=int(S*1.62);d=D(W,Hh,W/2,Hh-.10*S,S);g=d.g;sq=p.get('sq',1);g.scale(1/math.sqrt(sq),sq);g.translate(0,p.get('dy',0));O=hx('#f08a24')
    for s in(-1,1): limb(d,(s*.05,.20),(s*.085,.012),s*-.02,.030,0,s*.05)
    P=[(0,.125),(-.055,.20),(-.10,.36),(-.150,.56),(-.172,.70),(-.130,.80),(0,.825),(.130,.80),(.172,.70),(.150,.56),(.10,.36),(.055,.20)]
    d.poly(P);d.fs(grad(-.17,0,.17,0,(0,mixc(O,(1,1,.7),.35)),(.45,O),(1,mixc(O,(.6,.12,.05),.45))),.024);r=__import__('random').Random(3)
    for i in range(15): y=.22+.035*i;w=np.interp(y,[.125,.36,.56,.72],[.02,.10,.15,.165]);x=r.uniform(-1,.5)*w;d.line([(x,y),(x+.045,y-.006)],.007,mixc(O,(.5,.15,.05),.6),True)
    d.line([(-.135,.60),(-.145,.68),(-.120,.76)],.012,mixc(O,(1,1,.9),.6),True)
    for k,s in(('aL',-1),('aR',1)): limb(d,(s*.135,.50),p[k],s*-.05)
    L=dict(LOOK['nap'],hair='#7a3210')
    g.save();g.translate(p.get('hx',0),.655);g.rotate(-p.get('tilt',0));face(d,L,p);g.restore();g.new_path()
    for a,l,q in((-.62,.17,0),(-.30,.22,1),(0,.25,0),(.32,.22,1),(.62,.17,0)):
        g.save();g.translate(a*.08,.955);g.rotate(-a);d.poly([(-.012,0),(-.035,l*.4),(-.022,l*.55),(-.032,l*.75),(0,l),(.032,l*.75),(.022,l*.55),(.035,l*.4),(.012,0)]);d.fs(hx(('#5fae3a','#4a9430')[q]),.014);d.line([(0,.01),(0,l*.8)],.006,hx('#2f6a20'));g.restore()
    g.save();g.translate(0,.775);hat(d,L,False,p.get('turn',0));g.restore()
    a=np.frombuffer(d.sf.get_data(),np.uint8).reshape(Hh,d.sf.get_stride()//4,4)[:,:W].copy();al=a[...,3:4].astype(np.uint16);rgb=np.where(al>0,np.minimum(255,a[...,:3].astype(np.uint16)*255//np.maximum(al,1)),30).astype(np.uint8)
    return np.dstack([rgb[...,2],rgb[...,1],rgb[...,0],a[...,3]])
if __name__=='__main__':
    import cv2
    U=dict(aL=(-.235,.50),aR=(.235,.50),bL=.10,bR=-.10,legs='wide')
    T=[('al',dict(U,eye='squeeze',mouth='grit',brow=1.2,sweat=2,red=1,hs=(1.07,.93),turn=.3)),('bo',dict(aL=(-.22,.22),aR=(.22,.22),bL=-.08,bR=.08,eye='half',mouth='smirk',bh=1,one=1,pink=.8,turn=-.5,tilt=.12)),('cy',dict(U,mouth='puff',eye='wide',purple=.9,hs=(1.1,.98),sweat=1)),('di',dict(eye='bulge',mouth='scream',blue=.9,hs=(.94,1.12),bulge=.5,bh=1)),
     ('fr1',dict(eye='bulge',mouth='scream',blue=.4,hs=(.93,1.13),turn=.4,bulge=.6,bh=1)),('fr2',dict(eye='wide',mouth='wob',blue=.8,bh=1,turn=-.5)),('ofi',dict(eye='n',mouth='rage',red=1,brow=1.6,hs=(1.08,1.0),turn=.4,aR=(.27,.36))),('ofi',dict(pR='bino',aR=(.0,.43),bR=-.14,armsfront=1,aL=(-.03,.42),bL=.14,mouth='flat')),
     ('ge1',dict(eye='wide',mouth='O',blue=.5,aL=(-.21,.40),turn=.5)),('ge2',dict(sweat=2,eye='wide',mouth='wob',blue=1,brow=-1.2,turn=-.4)),('arte',dict(pR='brush',aR=(.22,.35),paR=.6,mouth='laugh',eye='happy',pink=.6,turn=.4)),('dise',dict(pL='plan',aL=(-.17,.15),mouth='grin',eye='n',brow=.8,turn=-.6)),
     ('son',dict(eye='closed',mouth='smile',pink=.5,tilt=.15,turn=.4)),('pint',dict(pR='brush',aR=(.2,.3),pL='palette',aL=(-.18,.12),eye='sly',mouth='smirk',turn=.7)),('so1',dict(mouth='laugh',eye='happy',turn=-.4)),('so2',dict(mouth='grin',eye='n',brow=.4,turn=.5)),('so3',dict(eye='sick',green=.8,mouth='wob')),('so4',dict(eye='half',mouth='tiny',turn=.8)),('ge3',dict(eye='sly',mouth='flat',turn=-.7)),('fr2',dict(back=1)),('ge4',dict(back=1))]
    ims=[]
    for l,p in T:
        a=draw(l,p,330).astype(np.float32);k=a[...,3:]/255;ims.append((a[...,2::-1]*k+np.array([190,175,150])*(1-k)).astype(np.uint8)[:,70:-70])
    while len(ims)%7: ims.append(ims[-1]*0)
    cv2.imwrite('/home/claude/w/o/chars2.png',np.vstack([np.hstack(ims[i:i+7]) for i in range(0,len(ims),7)]))
