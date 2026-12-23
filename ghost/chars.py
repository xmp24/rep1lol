"""Personajes 2D dibujados en cada fotograma. Unidades: 1 = altura hasta la coronilla. Origen en los pies."""
import cairocffi as C, numpy as np, math
pi=math.pi;INK=(.115,.085,.085)
def hx(h): h=h.lstrip('#');return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
def mixc(a,b,t): return tuple(x+(y-x)*t for x,y in zip(a,b))
OL='#7a7a3a'
LOOK=dict(
 al=dict(coat=OL,hat='m1',hair='#5b3a20',kind='gi'), bo=dict(coat='#868443',hat='m1',hair='#2b2422',kind='gi',mous='thin'),
 cy=dict(coat='#6d6f36',hat='m1',hair='#b0622a',kind='gi',freck=1), di=dict(coat='#7d7640',hat='m1',hair='#2b2422',kind='gi',glasses=1),
 pint=dict(coat='#8a8748',hat='beret',hatc='#5d6330',hair='#6b4326',kind='gi',splat=1,mous='curl'), arte=dict(coat='#d9cda8',hat=None,hair='#8a4a22',style='messy',kind='apron',splat=1),
 dise=dict(coat='#4f5f86',hat=None,hair='#26222a',style='slick',kind='vest',glasses=1), son=dict(coat='#74753a',hat='phones',hair='#4a3020',style='slick',kind='gi'),
 fr1=dict(coat='#f3efe4',hat='beret',hatc='#2b3350',hair='#3a2a22',kind='stripe',mous='curl'), fr2=dict(coat='#8f4a3a',hat='flat',hatc='#8c7b5c',hair='#c9c6c4',kind='vest',mous='walrus'),
 ge1=dict(coat='#6f7a86',hat='stahl',hair='#b98a4a',kind='ge'), ge2=dict(coat='#66707d',hat='stahl',hair='#4a3526',kind='ge',glasses=1), ofi=dict(coat='#5f6877',hat='peak',hatc='#565f6e',hair='#77757a',kind='ofi',mous='walrus',mc='#8b8a90'),
 doz=dict(coat='#80803f',hat='m1',hair='#2b2422',kind='gi'))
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
def limb(d,a,b,bend,w=.026,ball=.031,foot=0):
    ax,ay=a;bx,by=b;L=math.hypot(bx-ax,by-ay)+1e-6;nx,ny=-(by-ay)/L,(bx-ax)/L;m=((ax+bx)/2+nx*bend,(ay+by)/2+ny*bend);g=d.g
    g.move_to(ax,ay);g.curve_to((ax+2*m[0])/3+nx*bend*.35,(ay+2*m[1])/3+ny*bend*.35,(bx+2*m[0])/3+nx*bend*.35,(by+2*m[1])/3+ny*bend*.35,bx,by);g.set_source_rgb(*INK);g.set_line_width(w);g.stroke()
    if ball: d.ell(bx,by,ball,ball);d.fs(INK,0)
    if foot: g.move_to(bx,by);g.line_to(bx+foot,by-.004);g.set_line_width(w*1.15);g.stroke()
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
        d.fs(grad(-.14,.2,.16,.03,(0,mixc(c,(1,1,.85),.32)),(.45,c),(1,mixc(c,(.1,.08,.25),.42))),.014)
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
    c=hx(L['hair']);st=L.get('style');cap=L['hat'] not in(None,'phones')
    if cap:
        if back: return
        for s in (-1,1):
            d.poly([(s*.168,.06),(s*.172,-.0),(s*.152,-.045),(s*.143,-.0),(s*.14,.06)]);d.fs(c,.009)
        return
    if back: return
    if st=='messy':
        d.poly([(-.172,-.01),(-.19,.07),(-.15,.15),(-.16,.19),(-.09,.185),(-.05,.23),(0,.19),(.06,.225),(.09,.18),(.16,.18),(.15,.13),(.19,.06),(.17,-.01),(.145,.05),(.1,.085),(.05,.06),(0,.1),(-.06,.07),(-.11,.09),(-.15,.045)]);d.fs(grad(0,.2,0,.0,(0,mixc(c,(1,.9,.6),.3)),(1,c)),.013)
        for q in(-.1,-.03,.05,.11): d.line([(q,.16),(q*1.1+.01,.1)],.005,mixc(c,INK,.5))
    else:
        d.poly([(-.17,-.01),(-.178,.07),(-.13,.155),(-.03,.19),(.09,.175),(.165,.09),(.17,-.01),(.15,.045),(.115,.095),(.0,.075),(-.08,.105),(-.145,.06)]);d.fs(grad(-.1,.19,.1,.05,(0,mixc(c,(1,1,1),.25)),(1,c)),.013)
        d.line([(-.08,.12),(.02,.145),(.11,.12)],.005,mixc(c,(1,1,1),.35),True)
def face(d,L,p):
    g=d.g;t=p.get('turn',0);lx,ly=p.get('look',(0,0));ey=p.get('eye','n');br=p.get('brow',0);mo=p.get('mouth','flat');cx=t*.075;sq=1-abs(t)*.16;y=-.012-(.022 if L['hat'] in('m1','stahl') else .010 if L['hat']=='peak' else 0)
    if p.get('blink'): ey='closed'
    if p.get('cheek'):
        for s in(-1,1): d.ell(cx+s*.095*sq,y-.045,.026,.015);g.set_source_rgba(.95,.45,.4,.45);g.fill()
    if L.get('freck'):
        for s in(-1,1):
            for q in((0,0),(.018,.008),(.01,-.012)): d.ell(cx+s*.085*sq+q[0],y-.03+q[1],.0035,.0035);d.fs(hx('#c98a5a'),0)
    for s in(-1,1):
        x=cx+s*.056*sq;yy=y+.012
        if ey=='wide':
            d.ell(x,yy,.036,.038);d.fs((1,1,1),.009);d.ell(x+lx*.013,yy+ly*.013,.0125,.0135);d.fs(INK,0);d.ell(x+lx*.013+.004,yy+ly*.013+.005,.004,.004);d.fs((1,1,1),0)
        elif ey=='closed': d.line([(x-.024,yy),(x,yy-.004),(x+.024,yy)],.011,INK,True)
        elif ey=='happy': d.line([(x-.024,yy-.008),(x,yy+.014),(x+.024,yy-.008)],.012,INK,True)
        elif ey=='squeeze': d.line([(x-s*.022,yy+.016),(x+s*.014*-1,yy),(x-s*.022,yy-.016)] if 0 else [(x+s*.022,yy+.018),(x-s*.016,yy),(x+s*.022,yy-.018)],.012,INK)
        else:
            q=dict(n=1,half=.55,sly=.42).get(ey,1);g.save();g.rectangle(x-.05,yy-.05,.1,.05+.024*(2*q-1));g.clip();d.ell(x+lx*.01,yy+ly*.008,.0165,.0245);d.fs(INK,0);d.ell(x+lx*.01+.005,yy+ly*.008+.007*q,.0048,.006);d.fs((1,1,1),0);g.restore()
            if q<1: d.line([(x-.027,yy+.024*(2*q-1)),(x+.027,yy+.024*(2*q-1))],.009)
        # cejas: br>0 enfadado, <0 preocupado
        h=yy+.058+(.02 if ey=='wide' else 0)+p.get('bh',0)*.02*(1 if s>0 or not p.get('one') else -.6);a=br*.022;d.line([(x-s*.026,h-a),(x+s*.030,h+a*.7)],.0145,mixc(INK,hx(L['hair']),.12))
    if L.get('glasses'):
        for s in(-1,1): d.ell(cx+s*.058*sq,y+.012,.043,.041);d.fs(None,.009)
        d.line([(cx-.016,y+.016),(cx+.016,y+.016)],.008);[d.line([(cx+s*.1*sq,y+.018),(s*.155,y+.03)],.007) for s in(-1,1)]
    mx=cx*1.12;my=y-.068;lip=INK;m=L.get('mous')
    if m: my-=.012
    if mo=='flat': d.line([(mx-.02,my),(mx+.02,my)],.011)
    elif mo=='smirk': d.line([(mx-.026,my-.003),(mx,my-.009),(mx+.03,my+.010)],.011,INK,True)
    elif mo=='smile': d.line([(mx-.036,my+.010),(mx,my-.013),(mx+.036,my+.010)],.012,INK,True)
    elif mo=='sad': d.line([(mx-.028,my-.010),(mx,my+.007),(mx+.028,my-.010)],.011,INK,True)
    elif mo=='wob': d.line([(mx-.032,my-.004),(mx-.016,my+.007),(mx,my-.004),(mx+.016,my+.007),(mx+.032,my-.004)],.0105,INK,True)
    elif mo in('o','O'):
        k=1.0 if mo=='o' else 1.9;d.ell(mx,my-.004*k,.0165*k,.02*k);d.fs(hx('#54161a'),.010)
        if k>1: d.ell(mx,my-.027,.018,.011);d.fs(hx('#e0605a'),0)
    elif mo in('grin','grit'):
        w,h=(.05,.026) if mo=='grin' else(.040,.019);g.new_path()
        if mo=='grin': g.move_to(mx-w,my+.014);g.curve_to(mx-w*.5,my+.004,mx+w*.5,my+.004,mx+w,my+.014);g.curve_to(mx+w*.8,my-h*1.5,mx-w*.8,my-h*1.5,mx-w,my+.014)
        else: d.poly([(mx-w,my-h*.7),(mx-w*.9,my+h*.8),(mx,my+h),(mx+w*.9,my+h*.8),(mx+w,my-h*.7),(mx,my-h)])
        g.close_path();d.fs((1,1,1),.0105);g.new_path()
        for q in(-.5,0,.5): d.line([(mx+q*w,my+(.006 if mo=='grin' else h*.85)),(mx+q*w,my-(h*.75 if mo=='grin' else h*.85))],.0045)
        if mo=='grit': d.line([(mx-w*.9,my),(mx+w*.9,my)],.0045)
    elif mo in('a','e'):
        w,h=(.032,.032) if mo=='a' else(.036,.018);g.new_path();g.move_to(mx-w,my+.012);g.curve_to(mx-w*.4,my+.008,mx+w*.4,my+.008,mx+w,my+.012);g.curve_to(mx+w*.8,my-h*1.3,mx-w*.8,my-h*1.3,mx-w,my+.012);g.close_path();d.fs(hx('#54161a'),.0105);d.line([(mx-w*.7,my+.005),(mx+w*.7,my+.005)],.008,(1,1,1))
    if m:
        c=hx(L.get('mc',L['hair']));q=my+.026
        if m=='thin': d.line([(mx-.03,q-.004),(mx-.004,q+.004)],.008,c);d.line([(mx+.03,q-.004),(mx+.004,q+.004)],.008,c)
        else:
            for s in(-1,1):
                P=[(mx,q+.008),(mx+s*.03,q+.014),(mx+s*.058,q-.002),(mx+s*.078,q+(.022 if m=='curl' else -.022)),(mx+s*.05,q-.014),(mx+s*.015,q-.012)];d.poly(P);d.fs(c,.008)
    if p.get('sweat'):
        for k in range(int(p['sweat'])):
            x=.115-.24*k;yy=.045+.02*k-.05*((p.get('sp',0)+.5*k)%1);g.new_path();g.move_to(x,yy+.03);g.curve_to(x+.022,yy,x+.014,yy-.016,x,yy-.016);g.curve_to(x-.014,yy-.016,x-.022,yy,x,yy+.03);d.fs(hx('#9ad6f5'),.007)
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
    elif k=='stripe':
        for i in range(9): d.line([(-.12,.02+i*.032),(0,.012+i*.032),(.12,.02+i*.032)],.013,hx('#2d4a86'),True)
        d.poly([(-.06,.262),(0,.235),(.06,.262),(.05,.292),(-.05,.292)]);d.fs(hx('#d8372c'),.009);d.poly([(.03,.25),(.055,.2),(.075,.215)]);d.fs(hx('#d8372c'),.008)
        g.rectangle(-.12,-.02,.24,.062);d.fs(hx('#3d4766'),.008)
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
    g.restore();g.new_path();d.poly(P);d.fs(None,.0135)
def prop(d,k,x,y,a=0,t=0):
    g=d.g;g.save();g.translate(x,y);g.rotate(a)
    if k=='brush': g.move_to(-.05,0);g.line_to(.11,0);g.set_source_rgb(*INK);g.set_line_width(.022);g.stroke();g.move_to(-.05,0);g.line_to(.11,0);g.set_source_rgb(*hx('#d08a3c'));g.set_line_width(.01);g.stroke();g.rectangle(.11,-.014,.022,.028);d.fs((.8,.82,.86),.006);d.poly([(.132,-.014),(.165,-.01),(.185,.0),(.165,.012),(.132,.014)]);d.fs((.97,.95,.9),.007)
    elif k=='palette':
        d.poly([(-.07,0),(-.05,.05),(.02,.065),(.09,.04),(.1,-.01),(.05,-.045),(-.03,-.04)]);d.fs(hx('#c98d4e'),.010);[(d.ell(q,w,.013,.011),d.fs(hx(z),.004)) for q,w,z in((-.03,.03,'#e0452f'),(.015,.045,'#f3efe2'),(.055,.03,'#6f7434'),(.07,-.002,'#4aa0d0'))]
    elif k=='plan': g.rectangle(-.09,-.06,.18,.13);d.fs(hx('#3e78b8'),.010);[d.line([(-.07,q),(.07,q)],.003,(.8,.9,1)) for q in(-.035,0,.035)];d.poly([(-.05,-.02),(-.03,.01),(.03,.01),(.05,-.02)],False);d.fs(None,.006,(1,1,1));d.line([(.0,.02),(.06,.03)],.007,(1,1,1))
    elif k=='bino':
        for s in(-1,1): d.poly([(s*.012,-.028),(s*.012,.03),(s*.062,.036),(s*.062,-.034)]);d.fs(grad(0,.04,0,-.03,(0,(.34,.34,.4)),(1,(.1,.1,.13))),.010);d.ell(s*.038,.0,.021,.021);d.fs(hx('#6fb6d8'),.007);d.ell(s*.038-.006,.007,.006,.006);d.fs((1,1,1),0)
    elif k=='rod': d.line([(-.05,-.02),(.35,.3)],.013);d.line([(.35,.3),(.42,-.34)],.004,(.9,.9,.95));d.ell(.42,-.35,.012,.02);d.fs(hx('#e0452f'),.006)
    elif k=='mug': g.rectangle(-.03,-.03,.055,.065);d.fs(hx('#e9e6da'),.009);d.ell(.036,.0,.014,.02);d.fs(None,.009)
    elif k=='paper': g.rectangle(-.045,-.055,.09,.12);d.fs((.97,.95,.88),.008);[d.line([(-.03,q),(.03,q)],.004) for q in(-.03,-.01,.01,.03)]
    elif k=='valve': d.lathe=None;d.ell(0,0,.026,.026);d.fs(hx('#d8321f'),.010);d.ell(-.007,.008,.007,.006);d.fs((1,.8,.75),0)
    g.restore()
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
    elif legs=='split': F=[(-.17,.012),(.13,.012)];B_=[.03,.05]
    else:
        F=[];B_=[]
        for q in(0,pi):
            a=ph+q;F.append((.15*math.cos(a),.012+max(0,math.sin(a))*.085));B_.append(.045+.05*max(0,math.sin(a)))
    ft=.05
    for i in(1,0) if legs in('sit','pedal','walk') else(0,1): limb(d,HP[i],F[i],B_[i],.025,0,ft if legs not in('stand','wide','hang') else(ft if i else -ft)*(1 if legs!='hang' else .6))
    g.save();g.translate(0,hip-.012);g.rotate(-lean)
    sh=.215;aL=p.get('aL',(-.17,.02));aR=p.get('aR',(.17,.02));bL=p.get('bL',.05);bR=p.get('bR',-.05)
    if p.get('Lback'): limb(d,(-.082,sh),aL,bL)
    if p.get('Rback'): limb(d,(.082,sh),aR,bR)
    torso(d,L,p);g.new_path()
    def arms():
        for k,(a,bb,pr,pa,x) in dict(L=(aL,bL,p.get('pL'),p.get('paL',0),-.082),R=(aR,bR,p.get('pR'),p.get('paR',0),.082)).items():
            if pr: prop(d,pr,a[0],a[1],pa)
            if not p.get(k+'back'): limb(d,(x,sh),a,bb)
            elif pr: d.ell(a[0],a[1],.031,.031);d.fs(INK,0)
    if not p.get('armsfront'): arms()
    g.save();g.translate(p.get('hx',0),.428);g.rotate(-p.get('tilt',0));hair(d,L,True,p.get('turn',0))
    ps=C.RadialGradient(-.04,.05,.04,0,0,.18);tone=p.get('skin',SK);ps.add_color_stop_rgb(0,*tone);ps.add_color_stop_rgb(.72,*tone);ps.add_color_stop_rgb(1,*mixc(tone,(.62,.58,.82),.42))
    d.ell(0,0,.163,.158);d.fs(ps,.0145)
    if p.get('back'):
        d.ell(0,0,.163,.158);g.save();g.clip();d.poly([(-.22,-.09),(-.22,.2),(.22,.2),(.22,-.09),(.07,-.128),(-.07,-.128)]);d.fs(hx(L['hair']),.012);[d.line([(q,.05),(q*.9,-.06)],.005,mixc(hx(L['hair']),INK,.5)) for q in(-.1,-.05,0,.05,.1)];g.restore();g.new_path();d.ell(0,0,.163,.158);d.fs(None,.0145)
    else: face(d,L,p)
    g.new_path();hair(d,L,False,p.get('turn',0));g.save();g.translate(0,p.get('hatup',0));g.rotate(p.get('hatr',0));hat(d,L,False,p.get('turn',0));g.restore();g.restore()
    if p.get('armsfront'): arms()
    g.restore()
    a=np.frombuffer(d.sf.get_data(),np.uint8).reshape(Hh,d.sf.get_stride()//4,4)[:,:W].copy();al=a[...,3:4].astype(np.uint16);rgb=np.where(al>0,np.minimum(255,a[...,:3].astype(np.uint16)*255//np.maximum(al,1)),30).astype(np.uint8)
    return np.dstack([rgb[...,2],rgb[...,1],rgb[...,0],a[...,3]])
if __name__=='__main__':
    import cv2
    T=[('al',dict(aL=(-.12,.62),aR=(.12,.62),bL=.1,bR=-.1,eye='squeeze',mouth='grit',brow=1,sweat=2,legs='wide',armsfront=1)),('bo',dict(aL=(-.2,.2),aR=(.2,.2),bL=-.08,bR=.08,eye='half',mouth='smirk',bh=1,one=1)),('cy',dict(ph=1,legs='walk',eye='happy',mouth='grin')),('di',dict(eye='wide',mouth='O')),
     ('pint',dict(pR='brush',aR=(.2,.3),pL='palette',aL=(-.16,.12),eye='sly',mouth='smile',turn=.6)),('arte',dict(pR='brush',aR=(.22,.35),paR=.6,mouth='smile')),('dise',dict(pL='plan',aL=(-.15,.15),mouth='a',turn=-.4)),('son',dict(eye='closed',mouth='smile',aL=(-.15,.42),bL=-.1)),
     ('fr1',dict(legs='pedal',eye='wide',mouth='O',turn=.5)),('fr2',dict(legs='stand',eye='wide',mouth='wob',bh=1)),('ge1',dict(aR=(.17,.44),bR=.1,eye='half',mouth='o',turn=.5)),('ge2',dict(sweat=1,eye='wide',mouth='sad',brow=-1)),('ofi',dict(brow=1.2,mouth='grit',aR=(.25,.3),bR=.05)),('ofi',dict(pR='bino',aR=(.0,.43),bR=-.14,armsfront=1,aL=(-.03,.42),bL=.14,mouth='flat'))]
    ims=[]
    for l,p in T:
        a=draw(l,p,330).astype(np.float32);k=a[...,3:]/255;ims.append((a[...,2::-1]*k+np.array([190,175,150])*(1-k)).astype(np.uint8))
    cv2.imwrite('/home/claude/w/o/chars.png',np.vstack([np.hstack(ims[:7]),np.hstack(ims[7:])]))
