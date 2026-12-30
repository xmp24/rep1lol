from mot3 import *
E={};KA=[]
def esc(k):
    def d(f):E[k]=f;return f
    return d
# ================= L tres que no van aquí
TK=W_('l2',8)
KA+=[[s('l1',.1),80,24,124,0,0],[e('l1'),80,24,119,0,0],[s('l2',.3),80,23,62,4,0],[TK-.35,80,23,58,4,0],[TK+.45,127.5,38.2,25,4,0],[e('l2'),127.5,38.2,22,4,0],[s('l3',.35),30,14.5,46,4,0],[s('l4'),30,14.5,41,4,0],[e('l5',.4),30,13.2,38,4,0]]
S(s('l1',-.4),'whoosh_heavy',-15);S(W_('l1',2),'pop_in',-15);S(W_('l2',4),'impact_punch',-12);S(TK-.35,'whoosh_fast',-15);S(W_('l2',11),'impact_punch',-12);S(s('l3'),'whoosh_fast',-15);S(s('l4'),'boing',-16);S(W_('l5',10),'trophy_shine',-18)
@esc('l')
def l_(c,v,t):
    fronteras(c,v,.28)
    if t<TK+.1:
        pieza(c,v,'BI',color='#f0b429',al=.80,alt=12);x,y=v.xy(78.5,22)
        if t>=s('l2'):sello(c,'COLONY',x,y,170,t-W_('l2',4))
    if t<s('l2'):
        pieza(c,v,'KO',color='#f0b429',al=.80,alt=12);pieza(c,v,'SD','SD',alt=10);pieza(c,v,'SS','SS',alt=10)
        for i,(n,k) in enumerate((('BRITISH INDIA','BI'),('KOREA','KO'),('SUDAN','SD'))):x,y=v.xy(*G[k].c);tit(c,n,min(1700,max(200,x)),y+(0 if i==0 else -110),70,F(t,W_('l1',2)+i*.25,.35))
        x,y=960,900;tit(c,'NOT GHOSTS',x,y,150,F(t,W_('l1',9),.35),RO)
    if t>=TK-.4 and t<s('l3',.4):
        d=26*eo(F(t,W_('l2',11),.5));n=t>=W_('l2',11)
        pieza(c,v,'KP',color='#e8edf2',al=.8,alt=12,dy=-d);pieza(c,v,'KR',color='#e8edf2',al=.8,alt=12,dy=d)
        if n:frontera(c,v,FR['KPKR'][0],F(t,W_('l2',10),.3),RO,8,.5)
        C(c,v,'KP',30,t,'normal',quien='x',dy=-d,mira=(0,.7));C(c,v,'KR',30,t,'normal',quien='x',dy=d,mira=(0,-.7))
        if n and t<s('l3',-.05):sello(c,'DIVIDED, NOT GONE',W/2,930,100,t-W_('l2',12))
    if t>=s('l3',-.1):
        z=1+.10*math.sin(3.14*F(t,s('l4'),.4));k=eo(F(t,W_('l5',4),.6))
        pieza(c,v,'SD','SD',alt=14,e=z);pieza(c,v,'SS','SS',alt=12+20*math.sin(k*3.14),dy=22*k);C(c,v,'SD',72,t,'enfado' if s('l4')<=t<s('l5') else 'serio' if t<s('l4') else 'feliz',mira=(0,.1));C(c,v,'SS',34,t,'feliz',dy=22*k)
        año(c,2011,a=F(t,W_('l5',5),.3))
        if t>=W_('l5',9):sello(c,'ALIVE',1500,300,170,t-W_('l5',11),VE,8)
# ================= M la URSS
ORD=['LT','EE','UA','GE','MD','AM','AZ','LV','BY','UZ','TJ','KG','TM','RU']
XM={'LT':s('m5',.05),'EE':s('m6',.05),'UA':s('m7',.05),'GE':W_('m8',1),'MD':W_('m8',2),'AM':W_('m8',3)}
for i,k in enumerate(ORD[6:]):XM[k]=W_('m8',4)+.25+i*.36
XM['KZ']=s('m11',-.5);XK=s('m9')
KA+=[[s('m1',.1),78,56,205,0,0],[s('m2'),78,57,188,4,0],[s('m4'),78,57,180,4,0],[s('m5',-.1),32,54.5,62,4,0],[s('m7',.6),32,52.5,56,4,0],[W_('m8',2),40,47,62,4,0],[W_('m8',4),42,45,66,2,0],[W_('m8',4)+1.6,78,55,185,2,0],[XK-.1,70,50,120,4,0],[XK+.9,67,48.5,62,4,0],[s('m10',2.5),67,48.5,58,4,0],[s('m11',-.1),67,48.5,60,2,0],[s('m11',1.2),60,30,250,0,0],[e('m12'),75,32,245,0,0],[s('m13',.9),78,56,190,2,0],[W_('m13',7),78,56,186,2,0],[e('m14',.6),76,55,180,2,0]]
S(s('m1',-.6),'whoosh_heavy',-11);S(s('m1',.8),'sub_drop',-9);S(W_('m1',5),'riser',-20);S(s('m2'),'impact_big',-11);S(s('m3',1.5),'slowmo_whoosh',-18);S(W_('m4',7) if False else s('m4',1.2),'rope_strain',-16)
for k in ORD:S(XM[k],'pop_in' if k!='RU' else 'impact_big',-13);S(XM[k]+.03,'whoosh_fast',-19)
S(XK,'record_scratch',-15);S(s('m11',-.1),'slowmo_whoosh',-15);[S(s('m11',2+i*1.5),'radar',-26) for i in range(5)];S(s('m13'),'whoosh_heavy',-16);S(XM['KZ'],'pop_in',-13);[S(s('m13',.4)+i*.08,'pop_in',-21) for i in range(15)];S(W_('m13',7),'sub_drop',-17);S(s('m14'),'pop_in',-15)
def sale(k,t):
    f=F(t,XM[k],.75);return math.sin(f*3.14)
def pantalla(t0,t,a=.55):pass
@esc('m')
def m_(c,v,t):
    orb=env(t,s('m11'),s('m13',.2),1.0,.8);fronteras(c,v,.24);casa=t>=s('m13')
    q=temb(t,s('m4',1.2),1.2,10) if t<s('m5') else(0,0);c.save();c.translate(*q)
    ap=F(t,s('m1',.6),1.6)
    if t<XM['LT']:
        pieza(c,v,'SU','SU',alt=14,a=ap);rs=t>=s('m2')
        C(c,v,'SU',118,t,'serio' if t<s('m4') else 'enfado',a=F(t,s('m1',1.6),.5),mira=(-.5,.1) if t>=s('m4') else(0,0))
        if t>=s('m4'):
            for i,k in enumerate(('LT','EE','LV')):x,y=v.xy(*G[k].c);pulso(c,v,*G[k].c,t+i*.3,AM,46)
    else:
        rest=[k for k in XM if t<XM[k]]
        for k in('RU','KZ','UA','BY','UZ','TM','KG','TJ','LT','LV','EE','MD','GE','AZ','AM'):
            if t<XM[k]:pieza(c,v,k,'SU',alt=14,caja=cont(G['SU']) if k!='KZ' or t<XK else None)
        for k in('RU','UA','BY','UZ','TM','KG','TJ','LT','LV','EE','MD','GE','AZ','AM','KZ'):
            if t>=XM[k]:
                h=sale(k,t);pieza(c,v,k,k,alt=6+(46 if k!='RU' else 20)*h,e=1+(.22 if k!='RU' else .03)*h)
                if k in('LT','EE','UA') and t<s('m8',1):C(c,v,k,30 if k!='UA' else 52,t,'feliz' if k!='EE' else 'serio')
        if t>=XM['LT'] and 'RU' in rest and t<s('m9'):C(c,v,'SU',72 if t<W_('m8',4)+.9 else 90,t,'triste' if t>s('m8') else 'enfado',pos=(49,56.2 if t<s('m8') else 52.6) if t<W_('m8',4)+.9 else(90,62),mira=(-.8,.2))
        if XK<=t<s('m11',.6):C(c,v,'KZ',88,t,'guau' if t<s('m10') else 'feliz',mira=(math.sin(t*3)*.9,0) if t<e('m9') else(0,-.2))
        for k in ORD:
            a_=env(t,XM[k]+.05,XM[k]+(1.7 if k in('LT','EE','UA') else .95),.12,.25)
            if a_ and t<s('m9'):x,y=v.xy(*G[k].c);caja(c,G_N[k],x,y-(118 if k!='RU' else 150),42 if k in('LT','EE','UA') else 34,F(t,XM[k]+.05,.2),a=a_)
    c.restore()
    f=env(t,s('m2',.2),s('m3',.2),.3,.3)
    if f:tit(c,'1/6 OF ALL LAND',W/2,940,150,f,AM)
    # la noche barre once husos
    a_=env(t,s('m3',.2),s('m4',.2),.5,.4)
    if a_:
        g=F(t,s('m3'),e('m3')-s('m3'));X=lerp(W+500,350,eio(g));p=skia.Paint();p.setShader(skia.GradientShader.MakeLinear([skia.Point(X-420,0),skia.Point(X+260,0)],[col('#020814',0),col('#020814',.80*a_)]));c.drawRect(skia.Rect.MakeWH(W,H),p)
        for i in range(11):
            x,y=v.xy(28+i*13.6,74.5 if False else 49);n=x>X;R=52;g2=F(t,s('m3',.1)+i*.09,.3)*a_
            if g2>0:
                x=130+i*166;n=x>X;y=930;z=eb(g2);c.save();c.translate(x,y);c.scale(z,z);c.drawCircle(0,6,R+4,pt('#000000',.5,blur=8));c.drawCircle(0,0,R,pt('#16233a' if n else '#fff6da'));c.drawCircle(0,0,R,pt(AM if not n else '#8fb6ff',w=7));h=(8+i+g*8);
                for L_,an,w_ in((R*.5,h*30,8),(R*.78,h*360,5)):an=math.radians(an-90);c.drawLine(0,0,math.cos(an)*L_,math.sin(an)*L_,pt('#ffffff' if n else '#1a2230',w=w_))
                c.restore()
        tit(c,'11 TIME ZONES',W/2,800,90,F(t,s('m3',.2),.3)*a_)
    if s('m10')<=t<s('m11',.4):
        a_=1-F(t,XM['KZ']-.35,.3);tit(c,'THE ENTIRE SOVIET UNION',W/2,930,120,F(t,W_('m10',10),.35),AM,a=a_)
        for i in range(4):
            g=F(t,W_('m10',9)+i*.22,.3)*a_
            if g>0:z=eb(g);c.save();c.translate(690+i*180,240);c.scale(z,z);R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-74,-74,148,148),16,16);c.drawRRect(R,pt('#f7f3ea'));c.drawRect(skia.Rect.MakeXYWH(-74,-74,148,38),pt('#d63a35'));texto(c,'DEC 1991',0,-46,'M9',24,BL,sombra=False);texto(c,str(12+i),0,50,'A',84,'#1a1a1a',sombra=False);c.drawRRect(R,pt('#23272d',w=5));c.restore()
    if orb:
        oscuro(c,W,H,.30*orb)
        def tr(x,f):lo=-25+x*2.2*1.;return lo,51.6*math.sin(math.radians(x*3.0+f+20))
        for f_,al_ in((0,.9),(120,.3),(240,.3)):
            L=np.array([tr(i,f_) for i in range(0,80)]);q=v.xyn(L);ok=v.vis(L);q=q[ok];len(q)>2 and linea(c,q,1,AM if f_==0 else FA,4,.3,al_*orb,2.2)
        g=((t-s('m11'))/ (s('m13')-s('m11')));u=4+70*g;lo,la=tr(u,0);l2,b2=tr(u+.6,0);x,y=v.xy(lo,la);x2,y2=v.xy(l2,b2);an=math.degrees(math.atan2(y2-y,x2-x));c.drawCircle(x,y,70,pt(AM,.22*orb,blur=22));ico(c,'satellite' ,x,y,150,orb,BL,rot=an+45);ico(c,'space-suit' if False else 'astronaut-helmet',x+92,y-92,92,F(t,W_('m11',4),.4)*orb,FA,rot=6*math.sin(t*2))
        if t>=s('m12'):n=min(311,int(311*F(t,s('m12',.2),2.6)));caja(c,f'day {n}',x,y+120,46,F(t,s('m12'),.3)*orb)
        f=env(t,W_('m12',7),s('m13'),.3,.3);tit(c,'COUNTRY NOT FOUND',W/2,930,140,f,RO)
    if casa:
        x0=W_('m13',7);no=F(t,x0-.2,1.4)
        for i,k in enumerate(('EE','LV','LT','BY','UA','MD','GE','AM','AZ','KZ','UZ','TM','KG','TJ','RU')):ban(c,k,168+i*113,960+5*math.sin(t*2+i),96,F(t,s('m13',.4)+i*.08,.3)*(1-F(t,x0-.3,.4)))
        f=env(t,W_('m13',3),x0-.2,.3,.3);tit(c,'1 → 15',W/2,800,150,f,AM)
        if no>0:
            x,y=v.xy(37.6,55.75);k=.85+.15*math.sin(t*9);c.drawCircle(x,y,120,pt(AM,.30*no*k,blur=50));ico(c,'light-bulb',x,y,120,F(t,x0+.5,.4),AM)
            fantasma(c,v,'SU','SU',t,a=.55*no,dy=20,ex='picaro',r=130)
            g=eo(F(t,s('m14',-.1),.5))
            if g>0:
                c.save();c.translate(W/2,lerp(1250,900,g));R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-560,-72,1120,144),72,72);c.save();c.translate(0,10);c.drawRRect(R,pt('#000000',.6,blur=16));c.restore();c.drawRRect(R,pt('#f4f7fb'));c.drawRRect(R,pt('#8fd3f5',w=6));imagen(c,icono('padlock','#3a7d4f'),-488,-4,62);S_='www.• • • • •'
                n=int(len(S_)*F(t,s('m14'),1.0));texto(c,S_[:n],-430,28,'M8',74,'#2a3544',al='l',sombra=False);w=ancho(S_,'M8',74)
                if n>=len(S_):texto(c,'.su',-430+w,28,'M9',74+18*math.sin(3.14*F(t,s('m14',1.05),.4)),RO,al='l',sombra=False)
                c.restore()
    lapida(c,'SOVIET UNION','1922 – 1991',t-s('m1',1.6),11)
    if s('m4')<=t<s('m11'):año(c,1990 if t<s('m6',-.1) else 1991,a=F(t,s('m4',.2),.3))
G_N=dict(LT='LITHUANIA',EE='ESTONIA',UA='UKRAINE',GE='GEORGIA',MD='MOLDOVA',AM='ARMENIA',AZ='AZERBAIJAN',LV='LATVIA',BY='BELARUS',UZ='UZBEKISTAN',TJ='TAJIKISTAN',KG='KYRGYZSTAN',TM='TURKMENISTAN',RU='RUSSIA')
# ================= N la pregunta
KA+=[[s('n1',.1),18,33,240,0,0],[s('n2',.4),18,31,220,0,0],[DUR,18,30,205,0,0]]
S(s('n1',-.5),'whoosh_heavy',-15);[S(s('n1',.3)+i*.16,'pop_in',-20) for i in range(9)];S(W_('n2',0),'riser',-22);S(W_('n2',13),'impact_big',-11)
FN=[('CS','CS'),('UR','UR'),('SE','SEU'),('NO','NOU'),('GC','GC'),('CA','CA'),('DD','DD'),('AH','AH'),('YU','YU'),('SU','SU')]
@esc('n')
def n_(c,v,t):
    oscuro(c,W,H,.30)
    f2=F(t,s('n2'),1.0);fronteras(c,v,.25+.75*f2)
    for i,(k,f) in enumerate(FN):
        g=F(t,s('n1',.3)+i*.16,.5)*(1-F(t,s('n2',-.1)+i*.05,.6))
        if g>0:fantasma(c,v,k,f,t+i,a=g,dy=60-6*math.sin(t*2+i)-120*F(t,s('n2',-.1)+i*.05,.6),cara_=k in('SU','GC'),r=74 if k=='SU' else 34,ex='triste')
    if f2>0:
        # un foco recorre el mapa de hoy sin señalar a ningún país
        u=t-s('n2');x=W*(.5+.36*math.sin(u*1.15+.4));y=H*(.46+.16*math.sin(u*1.9));p=skia.Paint();p.setShader(skia.GradientShader.MakeRadial(skia.Point(x,y),330,[col('#fff3c4',.36*f2),col('#ffd23f',.10*f2),col('#ffd23f',0)],[0,.6,1]));p.setBlendMode(BM.kPlus);c.drawRect(skia.Rect.MakeWH(W,H),p);c.drawCircle(x,y,200,pt(AM,.9*f2,w=8));c.drawLine(x+142,y+142,x+250,y+250,pt(AM,.95*f2,w=24))
    tit(c,'2100?',W/2,900,230,F(t,W_('n2',13),.35),AM)

def NK(t):return .8*F(t,W_('m13',7)-.2,1.4)*(1-F(t,s('n1',-.35),.6))
