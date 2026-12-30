from esc import *
from esc import _n
import eng as EN
S0=dict(SC)
def sc(n):return S0[n]
def fin_sc(n):
    k=[s for s,_ in SC].index(n);return SC[k+1][1] if k+1<len(SC) else FIN
TR=.42
def Z_(iso,w,dx=0,dy=0):lo,la,_=CEN[iso];return [lo+dx,la+dy,w,0,0]
K=[]
def ir(t,d,z,m=''):
    """llegar a z en t+d saliendo en t"""
    if K and t>K[-1][0]+.02:K.append([t]+K[-1][1:6])
    K.append([t+d]+z+([m] if m else []))
def deriva(t,f):
    k=K[-1];K.append([t,k[1],k[2],k[3]*f,k[4],k[5],'l'])
def entra(n,iso,w):
    """acercamiento final antes de pasar al escenario n; se queda ahí durante el escenario"""
    s=sc(n);ir(s-.75,.75+TR,Z_(iso,w))
K.append([0]+[62,24,200,0,0]);deriva(T('h2')-.35,.94)
ir(T('h2')-.35,.6,[82.5,27.2,54,0,0]);ir(T('h4')-.35,.55,[84,25.5,40,0,0]);ir(T('h5')-.35,.5,[92,21,46,0,0]);ir(T('h6')-.5,.7,[116,27,82,0,0]);ir(T('h7')-.1,1.5,[95,20,150,0,0]);deriva(T('i1')-.35,.97)
ir(T('i1')-.35,1.0,[86,21,50,0,0]);deriva(T('i2')-.3,.95);ir(T('i2')-.3,.5,[88,23,30,0,0]);ir(T('i3')-.3,.5,[92.5,21.5,34,0,0]);ir(T('i4')-.3,.5,[84,24.5,34,0,0]);entra('s_in','IN',14)
a=sc('m_et');ir(a+.3,1.9,[42,9,52,0,0]);ir(T('e2')-.2,.5,[40.5,7.4,38,0,0]);deriva(T('e5')-.1,.9);ir(T('e5')-.1,.4,[40,8.4,33,0,0]);entra('s_et','ET',8)
a=sc('m_jp');ir(a+.3,2.1,[131,36,52,0,0]);ir(T('j2')-.2,.5,[134,36,30,0,0]);ir(T('j4')-.35,.55,[121,35.5,58,0,0]);entra('s_jp','JP',4.5)
a=sc('m_tw');ir(a+.3,1.5,[124,25,40,0,0]);ir(T('t1')+3.2,.8,[121.5,21,24,0,0]);entra('s_tw','TW',1.7)
a=sc('m_kp');ir(a+.3,1.3,[127.5,37.5,26,0,0]);deriva(fin_sc('m_kp')-.1,.80)
ir(fin_sc('m_kp')-.1,1.9,[51,33,54,0,0]);ir(T('r2')-.25,.5,[46,35,46,0,0]);ir(T('r4')-.1,.6,[54,31.5,40,0,0]);entra('s_ir','IR',10)
a=sc('m_sa');ir(a+.3,1.3,[49,27,44,0,0]);ir(T('a2')-.25,.6,[47,23.5,36,0,0]);deriva(fin_sc('m_sa')-.1,.86)
ir(fin_sc('m_sa')-.1,1.6,[82,26,44,0,0]);ir(T('n2')-.2,.6,[83,26,28,0,0]);ir(T('n3')-.2,.4,[84,27.8,19,0,0]);ir(T('n4')-.1,1.2,[84.1,28.0,13.5,0,0]);deriva(T('n5')-1.6,.84);entra('s_np','NP',3.6)
a=sc('m_th');ir(a+.3,1.7,[100,17,38,0,0]);ir(T('b2')-.2,.4,[101,17,26,0,0]);deriva(T('b5')-1.6,.93);entra('s_th','TH',5)
a=sc('m_il');ir(a+.3,1.7,[33,29,24,0,0]);ir(T('l3')-.25,.4,[33.4,30.2,14,0,0]);entra('s_il','IL',2.4)
a=sc('m_fin');ir(a+.3,1.7,[87,23,130,0,0]);ir(T('f2')-.6,.95,[62,16,200,0,0]);ir(T('f3')-.6,.7,[87,23,118,0,0]);deriva(FIN+1,.95)
ANIOS=dict(IN='1948',ET='2019',JP='9',TW='116',IR='1405',SA='1448',NP='2083',TH='2570',IL='5787',BD='1433',MM='1388')
# desde cuándo está encendido cada país en el mapa
ON=dict(IN=T('h2')-.25,NP=T('h4')-.25,TH=T('h5')-.2,JP=T('h6')-.2,BD=T('i2')-.3,MM=T('i3')-.3,ET=T('e1')+.7,KE=T('e2')-.35,KR=T('j2')-.3,CN=T('j4')-.3,TW=T('t1')+1.4,PH=T('t2')-.3,KP=T('t7')+.1,IR=T('r1')+1.0,TR=T('r2')-.3,SA=T('a1')+.6,LA=T('b2')-.3,EG=T('l2')-.3,IL=T('l1')+1.3)
OFF=dict(BD=sc('m_et'),MM=sc('m_et'),KE=sc('m_jp'),KR=sc('m_tw'),CN=sc('m_tw'),PH=sc('m_kp'),KP=sc('m_ir')+1.2,TR=sc('m_sa'),LA=sc('m_il'),EG=sc('m_fin'))
ON2=dict(IN=T('n2')-.3,MM=T('b4')-.3)
EXP={  # (desde, gesto)
 'IN':[(0,'enfado'),(T('h3'),'listo'),(T('h4'),'guau'),(T('h7'),'feliz'),(T('i2'),'guau'),(T('i4'),'orgullo'),(sc('s_in'),'feliz'),(T('n2'),'guau'),(T('n3'),'triste'),(sc('s_np'),'feliz')],
 'NP':[(0,'guau'),(T('h5'),'listo'),(T('h7'),'feliz'),(T('i4'),'risa'),(sc('m_et'),'feliz'),(T('n3'),'listo')],'TH':[(0,'listo'),(T('h7'),'feliz'),(T('b3'),'listo'),(T('b4'),'orgullo')],'JP':[(0,'feliz'),(T('j3'),'listo'),(T('j4'),'cansado'),(sc('s_jp'),'feliz')],
 'BD':[(0,'grito'),(T('i3'),'guau')],'MM':[(0,'cansado'),(T('b4'),'enfado')],'ET':[(0,'feliz'),(T('e2'),'guau'),(T('e3'),'listo'),(T('e4'),'guau'),(T('e5'),'grito'),(sc('s_et'),'feliz')],
 'KE':[(0,'risa'),(T('e3'),'guau'),(T('e4'),'listo'),(T('e5'),'risa')],'KR':[(0,'guau'),(T('j3'),'enfado'),(T('j4'),'risa')],'CN':[(0,'orgullo')],'TW':[(0,'feliz'),(T('t2'),'orgullo')],'PH':[(0,'guau')],'KP':[(0,'listo')],
 'IR':[(0,'orgullo'),(T('r2'),'feliz'),(T('r3'),'listo')],'TR':[(0,'guau'),(T('r3'),'guau')],'SA':[(0,'feliz'),(T('a3'),'listo')],'LA':[(0,'guau'),(T('b3'),'susto')],'EG':[(0,'orgullo'),(T('l3'),'guau'),(T('l4'),'susto')],'IL':[(0,'listo')]}
def gesto(iso,t):
    e='feliz'
    for a,g in EXP.get(iso,()):
        if t>=a:e=g
    return e
ORD=['CN','IN','SA','IR','ET','KE','EG','TR','MM','TH','KP','KR','JP','PH','LA','BD','NP','TW','IL']
def encendido(iso,t):
    a=ON[iso];b=OFF.get(iso,1e9)
    if a<=t<b+.4:return a,min(1,(b+.4-t)/.4)
    if iso in ON2 and t>=ON2[iso] and iso in OFF:return ON2[iso],min(1,(sc('m_il')+.4-t)/.4) if t<sc('m_il')+.4 else 0
    return a,0
def etiq2(c,v,iso,s,f,tam=54,col_=AM,dy=0):
    if f<=0:return
    lo,la,r=CEN[iso];x,y=v.xy(lo,la)
    if not(-80<x<W+80 and -60<y<H+60):return
    R=RCARA.get(iso,40);tam=max(96,tam*1.38);Y1=y+(R*1.35+tam*.45 if iso not in('NP','ET') else -R*1.45-tam*.42)+dy;Y1=lerp(Y1,min(Y1,975),1) if y<1000 else Y1;Y1=max(Y1,75) if y>60 else Y1;cartel(c,s,min(max(x,150),1770) if 60<x<1860 else x,Y1,tam*(1+.25*math.exp(-f*5)*(f<1)),f,col_)
RCARA={}
def rueda(c,t):
    a=T('a2')-.1;b=T('a3')-.25
    if a<t<b+.3:   # el año lunar se desliza por las estaciones
        f=eb(f_(t,a+.2))*(1-ei(f_(t,b,.3)));c.save();c.translate(1440,520);c.scale(max(.001,f),max(.001,f));R=300
        for i,(cc,n_) in enumerate((('#6fb7ff','snowflake-1'),('#5bd16a','flowers'),('#ffc93c','sun'),('#e8873a','oak-leaf'))):
            c.drawArc(skia.Rect.MakeXYWH(-R-70,-R-70,2*R+140,2*R+140),-90+i*90+1,88,True,pt(cc));an=math.radians(-45+i*90);ico(c,n_ if n_ in IC() else 'sun',math.cos(an)*(R+22),math.sin(an)*(R+22),76,1,'#ffffff')
        c.drawCircle(0,0,R-26,pt('#0c1829'));c.drawCircle(0,0,R-26,pt('#ffffff',w=5));gi=-(t-P('a2','eleven'))*26 if t>P('a2','eleven') else 0
        for i in range(12):an=math.radians(gi+i*30-90);luna(c,math.cos(an)*(R-78),math.sin(an)*(R-78),33 if i else 44,(i/12)%1)
        an=math.radians(gi-90);c.drawCircle(math.cos(an)*(R-78),math.sin(an)*(R-78),52,pt(AM,w=7));texto(c,'−11',0,10,'A',120,AM,1,sombra=False);texto(c,'DAYS A YEAR',0,58,'M9',32,'#cfe3ff',1,sombra=False);c.restore()

def reloj_dig(c,x,y,s,f,tam=150):
    if f<=0:return
    c.save()
    if tarjeta2(c,x,y,ancho('00:00:00','A',tam)+90,tam*1.5,f,1,'#0b0f1c','#5be08a'):
        w=ancho('0','A',tam)*1.02;n=len(s);X=-(sum(w if q!=':' else w*.55 for q in s))/2
        for q in s:
            d=w if q!=':' else w*.55;texto(c,q,X+d/2,tam*.36,'A',tam,'#5be08a',1,sombra=False);X+=d
    c.restore()
def et_anios(c,v,t,L,tam=54):
    for iso,ti in L:etiq2(c,v,iso,ANIOS[iso],f_(t,ti),tam)
def m_extra(c,v,t,s):
    q=lambda n:t-sc(n)
    if s=='m_hook':
        g=P('h3','1948');k=T('h2')-.3
        et_anios(c,v,t,[('IN',g+.35),('NP',P('h4','2083')),('TH',P('h5','2570')),('JP',P('h6','nine'))],72 if t<T('h7')-.1 else 72)
        if t>T('h7'):
            for w_,s_,x in(('planet','SAME PLANET',480),('day','SAME DAY',1440)):cartel(c,s_,x,150,96,f_(t,P('h7',w_)-.05),BL)
            for i in range(3):
                cc=[(300,900),(960,960),(1620,900)][i];cartel(c,'?',cc[0],cc[1],170,f_(t,P('h7','why')+i*.12),AM,1,12*math.sin(t*4+i*2))
    elif s=='m_in':
        et_anios(c,v,t,[('IN',0),('NP',0),('TH',0),('BD',P('i2','1433')),('MM',P('i3','1388'))],54)
        a=P('i1','gazette')-.25;b=T('i2')-.35
        if a<t<b+.3:
            f=f_(t,a)*(1-ei(f_(t,b,.3)));c.save()
            if tarjeta2(c,1430,560,680,760,max(.001,f),1,'#fbf7ee','#8a7a5a'):
                texto(c,'OFFICIAL GAZETTE',0,-285,'M9',50,'#16202e',1,sombra=False);c.drawLine(-290,-255,290,-255,pt('#16202e',w=5))
                for i in range(7):c.drawRect(skia.Rect.MakeXYWH(-290,150+i*28,[580,560,580,520,575,580,340][i],10),pt('#cfc7b4'))
                for n_,y0,s1,s2,ti,cc in((0,-170,'JANUARY 1','2027',P('i1','two')-.1,'#2a7de1'),(1,10,'PAUSHA 11','1948',P('i1','this')-.1,'#e2612d')):
                    z=f_(t,ti)
                    if z>0:
                        e=eb(z);c.save();c.translate(0,y0);c.scale(e,e);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-290,-70,580,150),18,18),pt(cc,.13));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-290,-70,580,150),18,18),pt(cc,w=5));texto(c,s1,-262,22,'M9',42,'#16202e',1,'l',sombra=False);texto(c,s2,262,42,'A',112,cc,1,'r',sombra=False);c.restore()
            c.restore()
    elif s=='m_et':
        et_anios(c,v,t,[('ET',P('e3','2019'))],80)
        if t<T('e2')-.2:cartel(c,'7 YEARS LATE',960,170,120,f_(t,P('e1','seven')-.1),AM)
        k=dentro(t,T('e4'),T('e5')+.9);
        if k>0:x,y=v.xy(37.9,.7);globo_txt(c,'2020 . . .',x+330,y-60,f_(t,P('e4','2020')-.1)*(t<T('e5')),(-190,60),70)
        if t>T('e5')-.05:cartel(c,'NO SPOILERS!',960,175,130,f_(t,P('e5','no')-.15 if any(_n(w[2])=='no' for w in LN['e5']['w']) else T('e5')+.4),RO,1,-4+2*math.sin(t*30)*cl(1-(t-T('e5'))))
    elif s=='m_jp':
        a=P('j1','nine')-.08;et_anios(c,v,t,[('JP',a)],130)
        if t>T('j2'):
            x,y=v.xy(*CEN['KR'][:2])
            for i in range(3):cartel(c,'?',x-150-i*70,y-90-60*i+10*math.sin(t*6+i),90+20*i,f_(t,T('j2')+.1+i*.13)*(t<T('j3')+.2),AM,1,15*math.sin(t*5+i))
        if t>T('j4')-.2:obj(c,'tetera',560,900,300*eb(f_(t,P('j4','teapot')-.35)),6*math.sin(t*5),1,'b',sombra=.4) if P('j4','teapot')-.35<t else None
    elif s=='m_tw':
        et_anios(c,v,t,[('JP',0)],70);x,y=v.xy(120.95,23.75);cartel(c,'YEAR 116',x+max(230,.9*v.s*2.2),y,92,f_(t,P('t1','one')),AM)
    elif s=='m_kp':
        a=P('t7','birth')-.2;b=P('t7','stopped')-.1;k=P('t7','same')-.1;x,y=v.xy(127,40.1);cartel(c,'116?',1500,330,150,f_(t,k)*(t<a),BL,1,0,'IF IT WERE STILL RUNNING' if 0 else None)
        if t>a:ficha(c,1500,430,330,'1912','YEAR 1',f_(t,a),'#5b6472',1,2*math.sin(t*2))
        sello(c,'STOPPED · OCT 2024',560,880,86,t-b)
    elif s=='m_ir':
        a=P('r1','seconds')-1.1
        if t<T('r2')-.15 and t>a:
            u=max(0,t-a);z=23*3600+54*60+max(0,min(59,40+u*6));z=int(z);reloj_dig(c,960,160,f'{z//3600:02d}:{z//60%60:02d}:{z%60:02d}',f_(t,a))
        if T('r3')<t<T('r4')-.1:reloj_dig(c,1130,150,'23:54:54',f_(t,P('r3','eleven')))
        et_anios(c,v,t,[('IR',P('r4','1405')-.05)],110)
        if t>P('r4','exact')-.2:   # la línea de luz: primavera
            cartel(c,'SPRING = NEW YEAR',960,170,110,f_(t,P('r4','exact')-.1),AM);petalos(c,t,46,('#ffd0dc','#ffb3c7','#ffffff'),110,cl((t-P('r4','exact'))*2))
    elif s=='m_sa':
        et_anios(c,v,t,[('IR',0),('SA',P('a1','1448')-.05)],84)
        if t<T('a2')-.2:cartel(c,'SAME START: 622',480,945,96,f_(t,P('a1','same')-.1),BL)
        if t>T('a3')-.1:ficha(c,1440,430,300,'DEADLINES','2027',f_(t,P('a3','official')-.1),'#2a7de1',1,2*math.sin(t*2));cartel(c,'SINCE NOV 2023',1440,720,72,f_(t,P('a3','2023')),BL)
    elif s=='m_np':
        et_anios(c,v,t,[('IN',0)],70);etiq2(c,v,'NP','2083',f_(t,T('n1')+1.7),110 if t<T('n2') else 100)
        if t<T('n2')-.2:cartel(c,'THE FUTURE',960,170,130,f_(t,P('n1','future')-.1),AM)
        if T('n4')<t:
            for i,(w_,n_,cc) in enumerate((('newspapers','newspaper','#5b6472'),('schools','graduate-cap','#2a7de1'),('taxes','coins','#1fa35b'))):
                f=f_(t,P('n4',w_)-.08);ico(c,n_ if n_ in IC() else 'papers',480+i*480,800,150,f,'#ffffff',4*math.sin(t*3+i),1,cc);cartel(c,'2083',480+i*480,965,70,f,AM)
    elif s=='m_th':
        et_anios(c,v,t,[('NP',0),('IN',0)],60);etiq2(c,v,'TH','2570',f_(t,P('b3','2570')-.05),120)
        if t<T('b2')-.1:
            k=f_(t,P('b1','very')-.2);cartel(c,'EVEN FURTHER',960,170,120,k,AM)
        elif t<T('b3'):cartel(c,'? ? ? ?',480,900,150,f_(t,T('b2')),BL)
    elif s=='m_il':
        x,y=v.xy(*CEN['IL'][:2]);cartel(c,'5787',x-270,y-110,150,f_(t,P('l3','5787')-.05),AM)
        if t<T('l2')-.1:cartel(c,'THE BIGGEST NUMBER',960,170,115,f_(t,P('l1','biggest')-.1),AM)
        if T('l2')<t<T('l3'):
            x,y=v.xy(29.6,26.4)
            for i in range(3):ico(c,'great-pyramid' if 'great-pyramid' in IC() else 'pyramid' if 'pyramid' in IC() else 'papers',600+i*150,985-abs(math.sin(t*5+i))*22,120,f_(t,P('l2','pyramids')-.1+i*.1),AM)
    elif s=='m_fin':
        L=[('IN','1948',0),('ET','2019',0),('JP','nine',0),('TW','116',0),('IR','1405',0),('NP','2083',0),('TH','2570',0),('IL','5787',0)];W_=[w for w in LN['f1']['w']]
        L.append(('SA','1448',0));PF_=PF+[PF[-1]+.55]
        q3=T('f3')-.15;q2=T('f2')-.15
        for i,(iso,w_,k) in enumerate(L):
            ti=PF_[i];f=f_(t,ti,.3)
            if f<=0:continue
            lo,la,r=CEN[iso];x,y=v.xy(lo,la);ox,oy={'IN':(0,95),'ET':(0,105),'JP':(-10,105),'TW':(110,55),'IR':(-10,95),'NP':(20,-95),'TH':(30,110),'IL':(-20,-75),'SA':(-20,88)}[iso]
            s_=ANIOS[iso]
            if q2-.25<t<q3+.3:continue
            if t>q3:s_=str(int((int(s_)+abs(math.sin(i*7))*9000+(t-q3)*4300*(1+i%3*.3))%10000))
            cartel(c,s_,x+ox,y+oy,84*(1+.30*math.exp(-(t-ti)*6)),f,AM)
        if t>q3:cartel(c,'YOUR YEAR 1?',960,175,170,f_(t,P('f3','what')-.2),BL)
W2=LN['f2']['w']
# instante de cada año en f1
def _pf():
    r=[];j=0;W_=LN['f1']['w'];k=['1948','2019',('nine','9'),('116','one'),'1405','2083','2570','5787']
    for q in k:
        q=(q,) if isinstance(q,str) else q
        while j<len(W_) and not any(_n(W_[j][2]).startswith(z) for z in q):j+=1
        if j>=len(W_):print('f1 falta',q,[w[2] for w in W_]);r.append(T('f1')+LN['f1']['d']*(len(r)+1)/9);j=0;continue
        r.append(T('f1')+W_[j][0]-.05);j+=1
    return r
PF=_pf()
# ================= marcador
MARC=[('m_in','IN',1948),('s_in','IN',1948),('m_et',None,0),('s_et','ET',2019),('s_jp','JP',9),('s_tw','TW',116),('s_ir','IR',1405),('m_sa',None,0),('s_np','NP',2083),('s_th','TH',2570),('s_il','IL',5787)]
def hud(c,t,s):
    m={a:(b,v) for a,b,v in MARC}
    if s in m and m[s][0]:
        iso,val=m[s];a=sc(s);f=min(f_(t,a+.45,.45),1-ei(f_(t,fin_sc(s)-.45,.3)))
        if s=='m_in':f=min(f_(t,T('i1')+.3),1-f_(t,fin_sc(s)-.4,.2)) if 0 else 0
        V=lerp(2027,val,eio(f_(t,a+.8,.9)))
        if s=='s_jp':
            r=P('j5','back')
            if t<T('j6')-.2:V=lerp(2027,31,eio(f_(t,a+.6,.7))) if t<r else lerp(31,1,eio(f_(t,r,.45)))
            else:V=lerp(1,9,eio(f_(t,T('j6')-.2,.5)))
        anio(c,iso.lower(),V,t,f,golpe=math.exp(-max(0,t-a-1.7)*6) if t>a+1.7 else 0);ref2027(c,t,f)
# ================= escenas nuevas
BGT.update({'fi':[(0,14)],'in1':[(0,57),(T('i6')-.2,56),(T('i8')-.2,57),(T('i9')-.45,55)],'in2':[(0,53),(T('i11')-.3,56)],'et':[(0,51),(T('e8')-.35,49),(T('e9')-.35,47),(T('e10')-.3,50)],'jp1':[(0,45),(T('j7')-.3,41),(T('j8')-.25,42),(T('j9')-.3,44)],'jp2':[(0,39)],'tw':[(0,37),(T('t4')-.3,35),(T('t5')-.3,40),(T('t6')-.35,37)],'ir1':[(0,33)],'ir2':[(0,31)],'np':[(0,26),(T('n6')-.3,6),(T('n7')-.35,29)],'th':[(0,25),(T('b8')-.3,23)],'il':[(0,20),(T('l7')-.3,19),(T('l9')-.35,20)],'cn':[(0,11)],'tr':[(0,9)],'sa':[(0,17)],'eg':[(0,12)]})
def odom(c,x,y,val,tam,f=1.,color=AM):
    if f<=0:return
    z=eb(f);w=ancho('0','A',tam)*1.08;c.save();c.translate(x,y);c.scale(z,z);panel(c,skia.Rect.MakeXYWH(-w*2-46,-tam*.66,w*4+92,tam*1.32),42);c.clipRect(skia.Rect.MakeXYWH(-w*2-30,-tam*.62,w*4+60,tam*1.24))
    for i in range(4):
        e=10**(3-i);r_=(val%e)/e;fr=math.floor(val/e)%10+(max(0,(r_-(1-1/e))*e) if e>1 else val%1);kk=math.floor(fr);u=fr-kk
        for j,o in((kk,-u),(kk+1,1-u)):
            if abs(o)<.99:pon_s(c,sprite(str(j%10),tam*.9,EN._COL[color]),(i-1.5)*w,o*tam*1.3)
    c.restore()
def s_fiesta(c,t):
    im=T('h2')-.12;h3=T('h3')-.25;g=P('h3','1948');sh=0
    for a,k in((im,26),(g,14)):
        x=t-a
        if 0<x<.6:sh+=k*(1-x/.6)**2
    cam=cam_s([[0,960,470,1.32,0],[im-.35,960,540,1.06,0,1.1],[im+.2,960,600,1.24,.2,.3],[h3+.3,960,540,1.04,.15],[g+.1,960,500,1.15,.1,.4]],t);cam.cx+=sh*math.sin(t*83);cam.cy+=sh*math.cos(t*71);plato(c,'fi',cam);CO=['#ff4d5e','#ffd23f','#36c2ff','#5be08a','#c77dff']
    for i in range(14):cohete(c,[300,1620,620,1300,960][i%5]+50*math.sin(i*5),760,150+(i*83)%230,-.55+i*.47,t,CO[i%5],230+(i*37)%130,i)
    c.save();cam.aplica(c);y=300+10*math.sin(t*5);z=1+.05*abs(math.sin(t*4.2))
    if t<im:c.save();c.translate(960,y);c.scale(z,z);cartel(c,'2027',0,0,400,1,AM);c.restore()
    else:
        u=t-im
        for i,q in enumerate('2027'):
            if u<1.5:vx=[-820,-330,360,850][i];c.save();c.translate(960+(i-1.5)*215+vx*u,300-430*u*(1+.3*(i%2))+1500*u*u);c.rotate((-1)**i*320*u);pon_s(c,sprite(q,360,'oro'),0,0,cl(1.6-u));c.restore()
    CR=[('us',250,900,118),('fr',470,850,92),('jp',1450,850,92),('br',1670,905,118),('de',640,810,74),('gb',1290,810,74),('mx',90,980,120),('ng',1840,985,120)]
    for i,(cc,x,y0,r) in enumerate(CR):
        u=t-im;emp=0 if u<0 else (1 if x>960 else -1)*95*(1-math.exp(-u*5));b=abs(math.sin(t*(4.2+.5*(i%3))+i))*(1 if u<0 else .0);j=bote(t,im+.02*i,r*1.1,.5);ball(c,cc,x+emp,y0-r*.85*b-j,r,t,'risa' if u<0 else 'guau' if t<h3 or t>g else 'susto',0,0,((960-x)/900 if u>0 else 0,-.25 if u<0 else -.05),(8*math.sin(t*4+i) if u<0 else (x-960)/60*math.exp(-u*3)),.12*(1-b)*(b<.25)+apl(t,im+.5+.02*i,.15),(),i,suelo=y0)
    h,rd=voz('IN',t)
    if t>im-.32:
        k=cl((t-im+.32)/.32);y=lerp(-420,965,k*k) if t<im else 965;ball(c,'in',960,y-14*h,235,t,'enfado' if t<h3+.2 else 'listo' if t<g else 'risa',h,rd,(0,.05 if t<h3 else -.3),5*math.sin(t*9)*h,apl(t,im,.32)+apl(t,g,.12),('guirnalda',),0,suelo=965)
    c.restore();u=t-im
    if 0<u<1.1:
        for i in range(26):a=i*.2417*math.pi;d=(120+620*((i*7)%10)/10)*eo(u);c.drawCircle(960+math.cos(a)*d,965-abs(math.sin(a))*d*.32,(26+i%5*13)*(1-u/1.3),pt('#e9dcff',.55*cl(1-u/1.1),blur=12))
    confeti(c,t+1.6,150);destello(c,W,H,u,.22,a=.8)
    if t>h3:
        val=2027 if t<g-.7 else lerp(2027,1948,eio(f_(t,g-.7,.72)));odom(c,960,235,val,250*(1+.10*math.exp(-max(0,t-g)*7)*(t>g)),f_(t,h3,.28));cartel(c,"INDIA'S NATIONAL CALENDAR",960,455,58,f_(t,P('h3','national')-.1),BL);destello(c,W,H,t-g,.2,a=.5)
def humo(c,x,y,t,n=7,col_='#ffffff',R=26,alto=260):
    for i in range(n):u=(t*.38+i/n)%1;c.drawCircle(x+34*math.sin(u*5+i*2),y-alto*u,R*(.5+1.5*u),pt(col_,.34*math.sin(math.pi*u),blur=14))
def s_cn(c,t):
    a=T('j4');cam=cam_s([[a-.5,960,560,1.03,0],[a+.9,900,600,1.18,.4,1.4]],t);plato(c,'cn',cam);c.save();cam.aplica(c);habla(c,'CN','cn',640,950,215,t,'listo' if t<a+1 else 'risa',(),(.5,-.1),3,ent=a-.12);f=eb(f_(t,P('j4','teapot')-.4))
    if f>0:obj(c,'tetera',1180,955,430*f,5*math.sin(t*4),1,'b',sombra=.4);humo(c,1180+150,650,t)
    ball(c,'jp',1590,960,110,t,'meh' if t<a+1.3 else 'enfado',0,0,(-.7,-.2),0,0,('cinta',),2);c.restore();motas(c,t,40,'#ffe0a0',.5)
def s_tr(c,t):
    a=T('r2');cam=cam_s([[a-.5,960,560,1.03,0],[a+1.3,860,600,1.16,.3,1.6]],t);plato(c,'tr',cam)
    for i in range(6):cohete(c,1330+90*math.sin(i*3),600,190+(i*53)%130,a+i*.55,t,['#ffd23f','#ff4d5e','#36c2ff'][i%3],170,i)
    c.save();cam.aplica(c);habla(c,'TR','tr',620,960,210,t,'risa' if t<a+1.6 else 'listo',(),(.5,-.15),3,ent=a-.12);c.restore();q=P('r2','midnight')-.15;reloj(c,1310,500,250,lerp(10.6,12,eio(f_(t,a+.3,max(.2,q-a-.3)))),f_(t,a+.15));cartel(c,'MIDNIGHT?',1310,850,120,f_(t,q),AM)
def s_sa(c,t):
    a=T('a2');cam=cam_s([[a-.5,960,560,1.03,0],[a+1.2,900,590,1.10,.2,1.6],[a+4.5,960,560,1.03,.45,1.5]],t);plato(c,'sa',cam);c.save();cam.aplica(c);habla(c,'SA','sa',480,960,215,t,'feliz' if t<a+2 else 'listo',(),(.5,-.35),3,ent=a-.12,sal=(P('a2','eleven'),));c.restore();motas(c,t,46,'#ffd9a0',.7);rueda(c,t)
def s_eg(c,t):
    a=T('l2');cam=cam_s([[a-.5,960,560,1.04,0],[a+1.4,960,470,1.02,0,1.5],[a+2.4,900,590,1.14,.3,1.]],t);plato(c,'eg',cam);c.save();cam.aplica(c);habla(c,'EG','eg',620,960,220,t,'orgullo' if t<P('l2','big') else 'guau',(),(.4,-.3),3,ent=a-.12,sal=(P('l2','pyramids'),));ball(c,'il',1420,960,120,t,'listo',0,0,(-.6,-.1),4*math.sin(t*3),0,(),5);c.restore();motas(c,t,60,'#ffcf8a',.8);cartel(c,'HOW BIG CAN IT BE?',960,200,112,f_(t,P('l2','big')-.25),AM)
    for x,y,z,q in alea(46,4,61):X=(x*2300+t*(500+700*z))%2300-150;c.drawLine(X,y*1080,X-60-90*z,y*1080+4,pt('#ffe0ad',.20+.3*z,w=2+3*z))
# ================= mapa
def cam_m(t):
    if t<=K[0][0]:a=b=K[0];f=1
    elif t>=K[-1][0]:a=b=K[-1];f=1
    else:
        for a,b in zip(K,K[1:]):
            if a[0]<=t<b[0]:break
        f=(t-a[0])/(b[0]-a[0]);f=f if len(b)>6 and b[6]=='l' else eio(f)
    A,B=GG.v3(a[1],a[2]),GG.v3(b[1],b[2]);X=GG.slerp(A,B,f);lo,la=GG.lonlat(X);z0,z1=math.log(alt_(a[3],a[2])),math.log(alt_(b[3],b[2]));dd=math.acos(max(-1,min(1,float(A@B))));hu=cl(math.log(max(1,(dd+.02)*1.05/max(math.exp(z0),math.exp(z1)))),0,1.6);al=min(2.62,math.exp(lerp(z0,z1,f)+hu*math.sin(math.pi*f)));al*=1+.012*math.sin(t*.45);sh=0
    for t0,am in GOLPES:
        x=t-t0
        if 0<x<.5:sh+=am*(1-x/.5)**2
    pi=(9+7*(al<.5))*(1-ss((al-.75)/.6));he=(6*math.sin(t*.17))*(1-ss((al-1.2)/.6));cm=GG.Cam(lo+al*1.6*math.sin(t*.33),la-al*.4+al*math.sin(t*.27),al,pi,he,sh*math.sin(t*83),sh*math.cos(t*71));return V3(cm,lo,la,math.degrees(al/.8167/max(.05,math.cos(rad(la)))))
GOLPES=[(P('j1','nine'),14),(P('b3','2570'),14),(P('l3','5787'),18),(P('t7','stopped'),12)]
ON['IN']=0
def mundo(c,t,q):
    v=cam_m(t);act={};q2,q3=T('f2')-.3,T('f3')-.25;ti=dentro(t,q2,q3+.3,.35,.35) if t>q2 else 0
    for iso in ORD:
        a,al=encendido(iso,t)
        if al<=0:continue
        u=t-a;h,r=voz(iso,t);hb=h>0;sal=0
        for l in LN.values():
            if l['c']==iso and l['t']<=t<l['t']+.40 and l['sc'][0]=='m':sal=math.sin(math.pi*(t-l['t'])/.40)
        st=dict(h=v.cam.al*(.016+.020*GG.mue(u-.1,2.4,4.2)*(1-.55*ss((u-1.4)/.6))+.02*h+.05*sal),onda=9. if u>.8 else .001+rad(GG.G[iso]['r']*2.6)*ss(u/.7)*1.2,esc=1+.014*h+.05*sal,alfa=al,u=u,halo=(120,225,255,(.85*math.exp(-max(0,u-.3)*1.5)+.24+.4*h)*al),canto=1);act[iso]=dict(st=st,ex=gesto(iso,t),h=h,r=r,mira=(0,0) if hb else (.45*math.sin(t*.9+CEN[iso][0]),.12*math.sin(t*.7+CEN[iso][1])),a=al*(1-ti),u=u,rmin=lerp(30,44,cl((v.s-15)/10)) if v.s>9 else 24)
    viv=.55*ti+(.30*dentro(t,T('h7')-.1,sc('m_in')-.1,.5,.4));F=pinta_globo(t,v.cam,act,vivo=viv,mudos=VEC if ti>.3 else ());a_lienzo(c,F)
    for k,x in act.items():RCARA[k]=x.get('rp',36)
    if ti>0:h,r=voz('TI',t);c.save();c.translate(960,520);z=eb(ti) if t<q3 else ti;c.scale(z,z);ojos(c,440,t,'meh' if t<P('f2','stopped') else 'listo',h,r,(.1,.1),sem=3,cc='KZ');c.restore();cartel(c,'4,500,000,000',960,975,150,f_(t,P('f2','four')-.05)*(t<q3),BL)
    if q[0]=='m':m_extra(c,v,t,q)
    return v
def ventana(c,t,fn,iso,f,v):
    """el país se abre como ventana al escenario"""
    lo,la,r=CEN[iso];x,y=v.xy(lo,la);R=max(6,abs(v.xy(lo+r,la)[0]-x)*.75);p=senda_pais(v,iso);k=math.exp(math.log(max(1.02,1500/R))*ei(f)) if f>0 else 1;m=skia.Matrix();m.setTranslate(-x,-y);m.postScale(k,k);m.postTranslate(lerp(x,960,f),lerp(y,540,f));q=skia.Path();p.transform(m,q);c.save();c.clipPath(q,skia.ClipOp.kIntersect,True);fn(c,t);c.restore();c.drawPath(q,pt(TIN,.9*(1-f*.6),w=16));c.drawPath(q,pt('#ffcc42',.98*(1-f*.5),w=9))
ISO_={'s_in':'IN','s_et':'ET','s_jp':'JP','s_tw':'TW','s_ir':'IR','s_np':'NP','s_th':'TH','s_il':'IL'}
ESCN=[(-9,T('h4')-.3,'IN',s_fiesta,.36)]+[(a,fin_sc(s),ISO_[s],ESC[s],TR) for s,a in SC if s[0]=='s']+[(T('j4')-.35,sc('s_jp'),'CN',s_cn,.32),(T('r2')-.35,T('r3')-.2,'TR',s_tr,.32),(T('a2')-.35,T('a3')-.3,'SA',s_sa,.36),(T('l2')-.35,T('l3')-.3,'EG',s_eg,.32)];ESCN.sort(key=lambda e:e[0])
def cuadro(c,t):
    TNOW[0]=t;s=SC[max(k for k,(n,a) in enumerate(SC) if a<=t)][0];lle=next((e for e in ESCN if e[0]+e[4]<=t<=e[1]-e[4]),None)
    ab=next((e for e in ESCN if e[0]-e[4]<t<e[0]+e[4]),None);ce=next((e for e in ESCN if e[1]-e[4]<t<e[1]+e[4]),None)
    if lle:lle[3](c,t)
    elif ab and ce and abs(ce[1]-ab[0])<.02:ce[3](c,min(t,ce[1]+.1));ventana(c,t,ab[3],ab[2],(t-ab[0]+ab[4])/(2*ab[4]),cam_m(t))
    else:
        i=max(k for k,(n,a) in enumerate(SC) if a<=t);q=s if s[0]=='m' else SC[i-1][0] if t-SC[i][1]<1 else '-';v=mundo(c,t,q)
        if ce:ventana(c,t,ce[3],ce[2],1-(t-ce[1]+ce[4])/(2*ce[4]),v)
        if ab:ventana(c,t,ab[3],ab[2],(t-ab[0]+ab[4])/(2*ab[4]),v)
    if s[0]=='s':hud(c,t,s)
    if t>FIN-.35:c.drawRect(skia.Rect.MakeWH(W,H),pt('#000000',cl((t-FIN+.35)/.35)))
    if lle:vineta(c,W,H,.30)
