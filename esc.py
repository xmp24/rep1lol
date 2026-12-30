from eng import *
import re
TL=json.load(open(AQ+'/tl48.json'));LN=TL['L'];SC=TL['S'];FIN=TL['F'];NF=int(round(FIN*FPS))
def T(i):return LN[i]['t']
def E(i):return LN[i]['t']+LN[i]['d']
_n=lambda s:re.sub('[^a-z0-9]','',s.lower())
def P(i,w,k=0):
    """instante en que se dice la palabra w (o la nº w) de la frase i"""
    q=LN[i]['w']
    if isinstance(w,int):return T(i)+max(0,q[w][0])
    r=[x for x in q if _n(x[2]).startswith(w)]
    if not r:z=dict(one='1',two='2',three='3',five='5',six='6',seven='7',nine='9',eleven='11',thirteen='13',four='4',thirty='30').get(w);r=[x for x in q if z and _n(x[2]).startswith(z)]
    if not r:print('SIN PALABRA',i,w,[x[2] for x in q]);return T(i)
    return T(i)+max(0,r[min(k,len(r)-1)][0])
def voz(quien,t):
    """boca de un personaje: (abierta, redonda)"""
    for l in LN.values():
        if l['c']==quien and l['t']<=t<l['t']+l['d']:
            e=l['e'];u=(t-l['t'])*30;j=min(int(u),len(e)-1);k=min(j+1,len(e)-1);f=u-j;return lerp(e[j][0],e[k][0],f),lerp(e[j][1],e[k][1],f)
    return 0.,0.
def f_(t,a,d=.35):return cl((t-a)/d)
def dentro(t,a,b,i=.3,o=.25):return min(cl((t-a)/i),cl((b-t)/o))
def bote(t,a,h=60,d=.42):
    u=(t-a)/d;return h*4*u*(1-u) if 0<u<1 else 0
def apl(t,a,k=.16,d=.35):
    """aplastón al caer en a"""
    u=t-a;return k*math.exp(-u*9)*math.cos(u*26) if 0<=u<d*2 else 0
def habla(c,quien,cc,x,y,r,t,ex='feliz',acc=(),mira=(0,0),sem=0,ent=None,sal=(),**k):
    """protagonista: entra cayendo en `ent`, da botes en `sal`, y se mueve al hablar"""
    h,rd=voz(quien,t);dy=0;sq=0;rot=0
    if ent is not None:
        if t<ent-.45:return
        if t<ent:dy-=900*(1-((t-ent+.45)/.45)**2)
        sq+=apl(t,ent,.22)
    for a in sal:dy-=bote(t,a,r*.55);sq+=apl(t,a+.42,.14)
    rot+=5*math.sin(t*6.3+sem)*min(1,h*1.6);dy-=r*.05*h;sq-=.05*h
    ball(c,cc,x,y+dy,r,t,ex,h,rd,mira,rot,sq,acc,sem,suelo=y,**k)
def minis(c,cc,L,t,r=62,ex='risa',amp=46,acc=None,vel=1.):
    """público: cada uno con su ritmo y su gesto"""
    for i,(x,y) in enumerate(sorted(L,key=lambda p:p[1])):
        q=alea(40,4,11)[i%40];w=(2.1+1.6*q[0])*vel;s=abs(math.sin(t*w+q[1]*6));R=r*(.82+.36*q[2])*(.72+.28*(y/900))
        ball(c,cc,x+14*math.sin(t*(1+q[3])+i),y-amp*s*(.5+q[0]),R,t,[ex,'feliz','guau','risa'][i%4],.55*max(0,math.sin(t*(5+3*q[1])+i*2)),0,(.3*math.sin(i),-.2),6*math.sin(t*w*.5+i),.10*(1-s)*(s<.25),(acc or ((),))[i%len(acc or ((),))],i,suelo=y,somb=.34)
def ficha(c,x,y,w,cab,num,f=1.,color='#e2463d',a=1.,rot=0,tc='#16202e',hh=1.16):
    """hoja de calendario"""
    if f<=0 or a<=0:return
    z=eb(f);h=w*hh;c.save();c.translate(x,y);c.rotate(rot);c.scale(z,z);R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2,-h/2,w,h),w*.10,w*.10);c.save();c.translate(0,w*.05);c.drawRRect(R,pt('#000000',.45*a,blur=w*.07));c.restore();c.drawRRect(R,pt('#fbf7ee',a));c.save();c.clipRRect(R,skia.ClipOp.kIntersect,True);c.drawRect(skia.Rect.MakeXYWH(-w/2,-h/2,w,h*.27),pt(color,a));c.restore()
    for s in(-1,1):c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(s*w*.25-w*.035,-h/2-w*.07,w*.07,w*.16),w*.03,w*.03),pt('#5b6472',a))
    if cab:q=min(w*.19,w*.19*w*.86/max(1,ancho(cab,'M9',w*.19)));texto(c,cab,0,-h/2+h*.135+q*.40,'M9',q,'#ffffff',a,sombra=False)
    q=min(w*.50,w*.50*w*.84/max(1,ancho(str(num),'A',w*.50)));texto(c,str(num),0,h*.135+q*.36,'A',q,tc,a,sombra=False);c.drawRRect(R,pt('#141a34',a,w=max(3,w*.028)));c.restore()
def tarjeta2(c,x,y,w,h,f,a=1.,color='#0c1829',borde=AM):
    if f<=0:return False
    z=eb(f);c.translate(x,y);c.scale(z,z);panel(c,skia.Rect.MakeXYWH(-w/2,-h/2,w,h),28,a,color if color[1] in 'ef' else None);return True
def ecu(c,partes,x,y,t,tam=120):
    """ecuación por piezas [(texto,color,instante)]"""
    A=[ancho(s,'A',tam) for s,_,_ in partes];g=tam*.30;X=x-(sum(A)+g*(len(A)-1))/2
    for (s,col_,ti),w in zip(partes,A):cartel(c,s,X+w/2,y,tam,f_(t,ti,.3),col_);X+=w+g
def reloj(c,x,y,r,hor,f=1.,a=1.,cara='#fffaf0'):
    if f<=0:return
    z=eb(f);c.save();c.translate(x,y);c.scale(z,z);c.drawCircle(0,r*.06,r*1.08,pt('#000000',.45*a,blur=16));c.drawCircle(0,0,r*1.08,pt('#c98a2b',a));c.drawCircle(0,0,r*.96,pt(cara,a))
    for i in range(12):
        an=i*math.pi/6;texto(c,str(i or 12),math.sin(an)*r*.76,-math.cos(an)*r*.76+r*.085,'M9',r*.21,'#16202e',a,sombra=False)
    for an,l,w in((hor/12*2*math.pi,.46,.075),(hor%1*2*math.pi,.70,.05)):
        q=pt('#16202e',a,w=r*w*1.3);q.setStrokeCap(skia.Paint.kRound_Cap);c.drawLine(0,0,math.sin(an)*r*l,-math.cos(an)*r*l,q)
    c.drawCircle(0,0,r*.07,pt('#e2463d',a));c.restore()
def ico(c,n,x,y,w,f=1.,color=BL,rot=0,a=1.,disco=None):
    if f<=0 or a<=0:return
    z=eb(f)
    if disco:c.drawCircle(x,y+6,w*.72*z,pt('#000000',.4*a,blur=10));c.drawCircle(x,y,w*.72*z,pt(disco,a));c.drawCircle(x,y,w*.72*z,pt('#ffffff',a,w=5))
    else:
        for dx,dy in((-3,0),(3,0),(0,-3),(0,3)):imagen(c,icono(n,'#07131f'),x+dx,y+dy,w*z,a,rot)
    imagen(c,icono(n,color),x,y,w*z,a,rot)
def sello(c,s,x,y,tam,t,color=RO,rot=-9):
    if t<0:return
    f=cl(t/.12);z=lerp(2.6,1,ei(f));a=cl(t/.07);w=ancho(s,'A',tam);c.save();c.translate(x,y);c.rotate(rot);c.scale(z,z);R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2-30,-tam*.72,w+60,tam*1.3),16,16);c.drawRRect(R,pt('#ffffff',.94*a));c.drawRRect(R,pt(color,a,w=9));texto(c,s,0,tam*.33,'A',tam,color,a,sombra=False);c.restore()
def cam_s(K,t):
    """claves [t,cx,cy,z,dof]; suave, con deriva viva"""
    j=0
    while j<len(K)-1 and t>=K[j+1][0]:j+=1
    a=K[j];f=0
    if j<len(K)-1:
        b=K[j+1];d=min(.55,b[0]-a[0]) if len(b)<6 else b[5];f=eio(cl((t-(b[0]-d))/d));q=[lerp(a[i],b[i],f) for i in range(1,5)]
    else:q=list(a[1:5])
    u=min(6,t-(a[0] or max(x for _,x in SC if x<=t+.5)))*(1-f);u=max(0,u);return Cam(q[0]+10*math.sin(t*.5),q[1]+6*math.sin(t*.63),q[2]*(1+.008*u+.004*math.sin(t*.8)),.35*math.sin(t*.4),q[3]).lim()
def rayos(c,x,y,t,color,a=.25,n=14,R=1500):
    for i in range(n):
        an=i*2*math.pi/n+t*.12;p=skia.Path();p.moveTo(x,y);p.lineTo(x+math.cos(an-.10)*R,y+math.sin(an-.10)*R);p.lineTo(x+math.cos(an+.10)*R,y+math.sin(an+.10)*R);p.close();q=skia.Paint(AntiAlias=True);q.setShader(skia.GradientShader.MakeRadial(skia.Point(x,y),R*.8,[col(color,a),col(color,0)]));c.drawPath(p,q)
def frente(c,cam,n,t,color='#1d3b16',a=.9):
    """hojas desenfocadas en primer término: profundidad"""
    c.save();cam.aplica(c,1.55)
    for x,y,rr,l in n:
        for i in range(5):
            c.save();c.translate(x,y);c.rotate(rr+i*22-44+3*math.sin(t*1.2+i+x));R=skia.Rect.MakeXYWH(-l*.13,-l,l*.26,l);c.drawOval(R,pt(color,a,blur=9));c.restore()
    c.restore()
E_FR=[(-60,1190,30,330),(1985,1200,-30,360)]
# ================= ESCENARIOS
def s_in(c,t):
    a=T('i9')-.35;sw=T('i10')-.55
    if t<sw:
        cam=cam_s([[0,960,560,1.0,0],[T('i5')+.9,960,640,1.45,.7],[T('i6')-.05,960,540,1.02,.25],[T('i7')+2.1,960,560,1.1,.4],[T('i8')-.1,820,640,1.35,.75],[T('i9')-.1,960,540,1.04,.6]],t);plato(c,'in1',cam,1-.25*dentro(t,T('i6')+1.6,T('i8')-.1))
        c.save();cam.aplica(c);motas(c,t,46,'#ffe2a0',.7);X=960 if t<P('i6','counted')-.6 else lerp(960,330,eio(f_(t,P('i6','counted')-.6,.5))) if t<T('i8')-.4 else lerp(330,620,eio(f_(t,T('i8')-.4,.45)))
        if t<T('i9')-.2:habla(c,'IN','in',X,930,205,t,'orgullo' if t<T('i6') else 'risa' if t<E('i6')+.4 else 'guau' if t<T('i8')-.2 else 'listo',('guirnalda',),(.3 if t>T('i6') else 0,-.2 if t>T('i6') else 0),0,ent=T('i5')-.35,sal=(P('i5','we'),P('i6','thirty') if 0 else E('i6')-.5))
        c.restore()
        u=t-P('i5','internet')
        if 0<u<1.6:
            for k in range(3):q=skia.Path();q.addArc(skia.Rect.MakeXYWH(1330-70-55*k,330-55*k,140+110*k,140+110*k),225,90);g=pt('#5be08a',cl(u*5-k*.8)*cl((1.6-u)/.25),w=26);g.setStrokeCap(skia.Paint.kRound_Cap);c.drawPath(q,g)
            c.drawCircle(1330,425,20,pt('#5be08a',cl(u*8)*cl((1.6-u)/.25)))
        # treinta calendarios que salen de la pared y luego se funden en uno
        t0=P('i6','counted') if any(_n(w[2]).startswith('counted') for w in LN['i6']['w']) else T('i6')+1;t1=P('i7','scientists');cc=['#e2463d','#2a7de1','#1fa35b','#f0932b','#8e44ad','#e84393','#16a085']
        if t0-.1<t<T('i8')-.05:
            for i in range(30):
                f=f_(t,t0+i*.055,.32);g=eio(f_(t,t1+.25+i*.012,.55));cx=688+(i%10)*127;cy=150+(i//10)*185;R0=alea(30,4,21)[i]
                if f>0 and g<1:ficha(c,lerp(cx,1200,g)+6*math.sin(t*2+i),lerp(cy,400,g)+5*math.sin(t*2.3+i*2),112*(1-.3*g),'',str(int(1+R0[0]*2600)) ,f,cc[i%7],1,(R0[1]-.5)*16+4*math.sin(t*3+i))
            n=int(cl((t-t0)/1.75)*30);k=dentro(t,t0,t1+.2)
            if k>0:cartel(c,str(n),1200,770,170,min(1,k*1.5),AM,1,0,'CALENDARS')
            q=f_(t,t1+.75,.35)
            if q>0:rayos(c,1200,400,t,'#ffe9a8',.4*q);ficha(c,1200,400,330+10*math.sin(t*4),'NATIONAL CALENDAR','1948',q,'#ff8a1f')
        if T('i8')-.1<t<T('i9')-.3:
            s0=P('i8','right');ficha(c,1330,330,250,'SAKA ERA','YEAR 1' ,f_(t,T('i8')) *(t<s0-.1),'#b3541e');
            if t>s0-.1:ecu(c,[('2027',BL,s0),('−',RO,P('i8','puts') if 1 else s0),('79',RO,P('i8','79')),('=',BL,P('i8','79')+.55),('1948',AM,P('i8','79')+.8)],1230,300,t,118)
        if t>a:   # equinoccio
            f=eo(f_(t,a,.4))*(1-ei(f_(t,sw-.25,.25)));c.drawRect(skia.Rect.MakeWH(W,H),pt('#050a18',.18*f));an=lerp(55,0,eo(f_(t,P('i9','right'),1.6)));c.save();c.translate(960,520);c.scale(f,f);r=290;R=skia.Rect.MakeXYWH(-r,-r,2*r,2*r);c.save();c.rotate(-an);c.drawArc(R,-90,180,True,pt('#ffcf3f'));c.drawArc(R,90,180,True,pt('#1b2a6b'));ico(c,'sun',150,0,170,1,'#fff3c4');ico(c,'moon',-150,0,150,1,'#cfd8ff');c.restore();c.drawArc(R,0,360,False,pt('#ffffff',w=9));c.restore()
            for s,x in(('12 h',960-470),('12 h',960+470)):cartel(c,s,x,520,110,f_(t,P('i9','same')-.2)*(f>.5),BL)
            ficha(c,960,150,190,'MARCH','22',f_(t,P('i9','march')-.05)*(t<sw-.1),'#1fa35b')
    else:
        cam=cam_s([[0,960,540,1.0,0],[P('i10','flowers')-.05,900,420,1.22,.2],[P('i10','colors')-.05 if any(_n(w[2])=='colors' for w in LN['i10']['w']) else T('i10')+5,960,640,1.25,.3],[T('i11')-.2,960,560,1.0,0]],t);plato(c,'in2',cam);c.save();cam.aplica(c)
        if t<T('i11')-.2:minis(c,'in',[(250,800),(430,870),(1470,800),(1660,880),(1290,770),(620,780)],t,66,acc=(('guirnalda',),(),('flor',)))
        else:minis(c,'in',[(250,800),(430,870),(1660,880)],t,66,acc=(('guirnalda',),(),('flor',)),amp=16)
        habla(c,'IN','in',960 if t<T('i11')-.3 else lerp(960,560,eio(f_(t,T('i11')-.3,.5))),950,200,t,'risa' if t<T('i11') else 'feliz' if t<P('i11','but') else 'listo',('guirnalda',),(0 if t<T('i11') else .5,-.1),0,sal=(sw+.15,P('i10','flowers'),E('i10')-.4))
        c.restore();petalos(c,t,70)
        for i in range(4):   # nubes de color
            u=t-(E('i10')-1.5+i*.28)
            if 0<u<1.6:
                for q in range(6):c.drawCircle(300+i*430+math.cos(q*1.05)*150*eo(u),760-260*eo(u)+math.sin(q*1.05)*90*eo(u),130*eo(u),pt(['#ff3d7f','#ffd23f','#2fb6ff','#3fdc7a'][i],.42*(1-u/1.6),blur=38))
        if t>T('i11')-.1:   # periódico y papel oficial
            f=f_(t,T('i11')+.1);b=P('i11','but');c.save();c.translate(1290,470);
            if t<b+.1:ficha(c,0,0,400,'DAILY LIFE','2027',f,'#2a7de1',1,3*math.sin(t*2))
            else:z=1+.05*math.exp(-(t-P('i11','1948'))*6)*(t>P('i11','1948'));c.scale(z,z);ficha(c,0,0,400,'OFFICIAL PAPER','1948' if t>P('i11','1948')-.05 else '?',f_(t,b),'#ff8a1f',1,-3)
            c.restore()
def s_et(c,t):
    e8,e9=T('e8')-.2,T('e9')-.25;cam=cam_s([[0,960,560,1.02,0],[P('e6','12') if 0 else T('e6')+1.5,960,560,1.0,.3],[e8,960,600,1.10,.7],[e9,960,600,1.06,.3],[T('e10')-.2,960,520,1.0,0],[T('e11')-.15,800,600,1.18,.35]],t);llu=dentro(t,T('e10')+.9,P('e10','end')+.5,.4,.6);plato(c,'et',cam,(1-.5*llu)*(1-.25*dentro(t,e8,e9)));c.save();cam.aplica(c);fie=dentro(t,e9+.3,T('e10')-.1)
    if fie>0 or t>P('e10','hills'):minis(c,'et',[(330,850),(520,800),(1420,800),(1610,860)],t,64,acc=(('flor',),()),amp=50)
    ex='orgullo' if t<T('e7') else 'guau' if t<e8+.3 else 'feliz' if t<e9 else 'risa' if t<T('e10') else 'feliz' if t<T('e11') else 'listo';xx=960 if t<T('e6')+1.1 else lerp(960,360,eio(f_(t,T('e6')+1.1,.5)))
    if t>e8-.2:xx=lerp(360,960,eio(f_(t,e9-.2,.5)))
    if t>T('e11')-.3:xx=lerp(960,640,eio(f_(t,T('e11')-.3,.45)))
    if not e8<t<e9-.2:habla(c,'ET','et',xx,940,205,t,ex,('flor',),(.5 if xx<800 else 0,-.15),1,ent=T('e6')-.35,sal=(P('e9','huge'),T('e10')+.2,P('e10','yellow')))
    c.restore();petalos(c,t,36,('#ffd21f','#ffe96b','#ffc107'),60,.9 if t>P('e10','rains') or t<T('e8') else .35,2,8)
    if T('e6')+1.3<t<e8:   # trece meses
        for i in range(13):
            ult=i==12;ti=T('e6')+1.5+i*.11 if not ult else P('e6','tiny');x=770+(i%5)*225 if i<10 else 770+(i-10)*225+0;y=210+(i//5)*215
            if ult:x,y=1240,655
            n='30' if not ult else ('5' if t<P('e7','six')-.05 else '6')
            z=1+(.35*math.exp(-(t-P('e7','six'))*5) if ult and t>P('e7','six') else 0);c.save();c.translate(x,y);c.scale(z,z);ficha(c,0,0,165 if not ult else 118,f'MONTH {i+1}',n,f_(t,ti,.3),'#1f9e4b' if not ult else '#e2463d',1,2.5*math.sin(t*2+i));c.restore()
        cartel(c,'13 MONTHS',1110,945,110,f_(t,P('e6','13'))*(t<e8-.2),AM)
    if e8<t<e9:   # dos cuentas distintas
        k=dentro(t,e8,e9);c.drawRect(skia.Rect.MakeWH(W,H),pt('#0a1210',.12*k));cartel(c,'WHICH YEAR WAS YEAR 1?',960,250,84,f_(t,P('e8','what')-.1),BL)
        for s,cc,nm,ti in((-1,'#2a7de1','2027',P('e8','two')),(1,'#1f9e4b','2019',P('e8','two')+.25)):
            x=960+s*430;f=f_(t,ti);c.save()
            if tarjeta2(c,x,600,560,430,f,1,'#fbf3df',cc):
                ico(c,'quill-ink',-150,-70,170,1,'#5b3a1c');ico(c,'abacus',120,-70,200,1,cc,4*math.sin(t*5+s));texto(c,f'COUNT {"A" if s<0 else "B"}',0,-150,'M9',44,cc,1,sombra=False);v=nm if t>P('e8','different')-.05 else str(int(1000+abs(math.sin(t*31+s))*8999));texto(c,v,0,160,'A',150,'#16202e',1,sombra=False)
            c.restore()
        f2=f_(t,P('e8','different'))
        if f2>0:
            z=eb(f2);c.save();c.translate(960,600);c.scale(z,z)
            for w_,cc_ in((46,'#0b1626'),(28,RO)):q=pt(cc_,w=w_);q.setStrokeCap(skia.Paint.kRound_Cap);c.drawLine(-62,-26,62,-26,q);c.drawLine(-62,26,62,26,q);c.drawLine(34,-78,-34,78,q)
            c.restore()
        kk=1-f_(t,P('e8','what')-.45,.3)
        if kk>0:
            for x_,cc_,n_,h_ in((620,'#2a7de1','2027','WORLD'),(1300,'#1f9e4b','2019','ETHIOPIA')):ficha(c,x_,560,300,h_,n_,f_(t,e8+.15+(x_>900)*.35)*kk,cc_,1,3*math.sin(t*2+x_))
            u=eo(f_(t,P('e8','gap')-.1,.5));q=pt(AM,kk,w=16);q.setStrokeCap(skia.Paint.kRound_Cap)
            if u>0:c.drawLine(960-140*u,560,960+140*u,560,q);cartel(c,'7-8 YEARS',960,460,74,u*kk,AM)
    if fie>0:cartel(c,'2000',960,290,230,f_(t,P('e9','2000'))*(t<T('e10')-.15),AM,1,-4+2*math.sin(t*3),'CELEBRATED IN SEPTEMBER 2007' if t>P('e9','2007')-.05 else None);confeti(c,t-P('e9','huge'))
    if llu>0:
        for x,y,z,q in alea(170,4,31):X=(x*2100-t*160)%2100-90;Y_=(y*1200+t*1500*(.8+z*.4))%1200-60;c.drawLine(X,Y_,X-7,Y_+46,pt('#dff0ff',.75*llu,w=3.5))
    if t>T('e10')-.2 and t<T('e11')-.2:ficha(c,1590,250,240,'SEPTEMBER','11',f_(t,P('e10','september')),'#f0a818')
    if t>T('e11')-.1:
        q=P('e11','me');h=7+0*t;f=eio(f_(t,q-.1,.7));reloj(c,1350,480,300,lerp(7,13,f),f_(t,P('e11','clock')));cartel(c,'1:00' if t>q+.5 else '7:00',1350,890,130,f_(t,P('e11','7')),AM if t>q+.5 else BL)
def campana(c,x,y,h,t,golpes):
    a=0
    for g in golpes:
        u=t-g
        if 0<=u<2.2:a+=7*math.exp(-u*1.6)*math.sin(u*7)
    obj(c,'campana',x,y,h,a,1,'t')
    for g in golpes:
        u=t-g
        if 0<=u<1.2:
            for k in range(3):
                r=(u-.12*k)*760
                if r>0:c.drawCircle(x,y+h*.6,r,pt('#ffe9a8',.55*(1-u/1.2),w=9))
def s_jp(c,t):
    am=P('j9','then')-.15
    if t<am:
        G=[P('j9','temple')+.55*i for i in range(6) if P('j9','temple')+.55*i<am];cam=cam_s([[0,960,560,1.03,0],[T('j5')+2.6,960,520,1.0,.35],[T('j6')-.2,960,540,1.06,.75],[T('j7')-.2,820,620,1.25,.6],[T('j8')-.15,960,540,1.05,.75],[T('j9')-.2,960,540,1.0,0],[P('j9','temple')-.1,1290,620,1.32,0,.7]],t);plato(c,'jp1',cam,1-.25*dentro(t,T('j6')-.2,T('j7')-.2));c.save();cam.aplica(c);X=960 if t<T('j5')+2.2 else lerp(960,430,eio(f_(t,T('j5')+2.2,.5)))
        if t>T('j9')-.7:X=lerp(430,900,eio(f_(t,T('j9')-.7,.6)))
        if t>T('j9')-.2:campana(c,1590,372,300,t,G);minis(c,'jp',[(1130,850),(1290,900),(1450,870),(700,860)],t,60,'feliz',16,acc=((),('cinta',)))
        if not T('j6')-.2<t<T('j7')-.3:habla(c,'JP','jp',X,940,200,t,'orgullo' if t<T('j6') else 'listo' if t<T('j9') else 'feliz',('cinta',),(.4 if X<800 else 0,-.15),2,ent=T('j5')-.35,sal=(P('j5','reiwa'),))
        c.restore();nieve(c,t)
        if t>T('j9')-.2:
            n=len([g for g in G if g<=t])
            if n:cartel(c,str(min(108,[1,12,37,66,91,108][min(n-1,5)])),700,300,230,1,AM,1,0)
        if T('j5')+2.4<t<T('j6')-.25:
            q=P('j5','back');k=f_(t,q+.35,.12);c.save();c.translate(1180,370)
            if k<1:ficha(c,0,0,330,'YEAR',str(31) if t<q else str(max(1,int(31-30*(t-q)/.42))),f_(t,T('j5')+2.4),'#5b6472')
            else:z=1+.25*math.exp(-(t-q-.4)*6);c.scale(z,z);ficha(c,0,0,330,'REIWA' if t>P('j5','reiwa')-.1 else 'YEAR','1',1,'#c8102e')
            c.restore();cartel(c,'2019 = YEAR 1',1180,700,90,f_(t,P('j5','2019')-.1),AM)
        if T('j6')-.15<t<T('j7')-.25:
            k=f_(t,T('j6')-.1);ap=eo(f_(t,P('j6','two')-.1,.5))*190;cartel(c,'2019',960,170,150,k,BL);ficha(c,960-ap-60,560,330,'HEISEI','31',f_(t,P('j6','two')-.15),'#5b6472',1,-4);ficha(c,960+ap+60,560,330,'REIWA','1',f_(t,P('j6','two')+.25),'#c8102e',1,4)
            for s,x in(('JAN – APR',960-ap-60),('MAY – DEC',960+ap+60)):cartel(c,s,x,860,62,f_(t,P('j6','31') if x<960 else P('j6','until')+.9),'#cfe3ff')
        if T('j7')-.15<t<T('j8')-.2:
            for i,(w,n,cc) in enumerate((('coins','two-coins','#e0a526'),('forms','papers','#2a7de1'),('train','subway-train','#1fa35b'))):
                x=900+i*350;f=f_(t,P('j7',w)-.05);ico(c,n,x,370+8*math.sin(t*3+i),190,f,'#ffffff',4*math.sin(t*2.4+i),1,cc)
                if t>P('j7','show')-.1:cartel(c,'YEAR 9',x,590,70,f_(t,P('j7','show')+i*.12),AM)
        if T('j8')-.15<t<T('j9')-.25:
            q=P('j8','change')
            for i in range(8):
                x=700+(i%4)*345;y=330+(i//4)*330;f=f_(t,T('j8')-.05+i*.09);c.save()
                if tarjeta2(c,x,y,300,235,f,1,'#101c2e','#8fb7e8'):
                    k=t>q+.35+i*.16;texto(c,'31' if not k else '1',0,38,'A',128,'#ff6b6b' if not k else '#5be08a',1,sombra=False);texto(c,'ERA YEAR',0,88,'M9',28,'#8fb7e8',1,sombra=False)
                    if not k and t>q:texto(c,'!',120,40,'A',90,AM,.5+.5*math.sin(t*18),sombra=False)
                c.restore();c.drawRect(skia.Rect.MakeXYWH(x-60*f,y+118,120*f,26),pt('#8fb7e8'))
    else:
        cam=cam_s([[0,960,560,1.0,0],[am+.2,900,500,1.12,0,3]],t);sb=eo(f_(t,am,2.4));plato(c,'jp2',cam,.55+.5*sb);rayos(c,700,430,t,'#fff0b0',.34*sb);c.save();cam.aplica(c);minis(c,'jp',[(420,900),(1230,900),(1420,940),(250,950)],t,62,'feliz',14,acc=((),('cinta',)));habla(c,'JP','jp',830,950,195,t,'feliz',('cinta',),(-.5,-.6),2,sal=(P('j9','sunrise'),));c.restore();destello(c,W,H,t-am,.3);petalos(c,t,24,('#ffd0dc','#ffe6ee'),70,.8*sb,6,8)
def cohete(c,x,y0,y1,t0,t,col_,R=250,s=0):
    u=t-t0
    if u<0 or u>2.3:return
    if u<.45:f=eo(u/.45);Y_=lerp(y0,y1,f);[c.drawCircle(x+3*math.sin(k),Y_+k*13,6-k*.6,pt('#ffe9a8',1-k*.1)) for k in range(9)]
    else:
        v=u-.45;f=eo(v/1.1);c.drawCircle(x,y1,R*.9*f,pt(col_,.20*cl(1-v/1.2),blur=60))
        for i in range(46):
            an=i*2.399+s;q=(.35+.65*((i*7)%10)/10);d=R*q*f;X=x+math.cos(an)*d;Y_=y1+math.sin(an)*d+110*v*v*.5;al=cl(1-v/1.75);c.drawLine(X,Y_,X-math.cos(an)*26*(1-f*.6),Y_-math.sin(an)*26*(1-f*.6)-6,pt(col_ if i%3 else '#ffffff',al,w=5*al+1))
def s_tw(c,t):
    t5=T('t5')-.2;t6=T('t6')-.25;q=P('t6','weeks')-.3;cam=cam_s([[0,960,560,1.03,0],[T('t3')+1.2,960,540,1.0,.3],[T('t4')-.1,900,620,1.2,.6],[t5,960,540,1.05,.8],[t6,960,470,1.0,0],[q,960,560,1.1,.1]],t);plato(c,'tw',cam,1-.3*dentro(t,t5,t6))
    if t>t6:
        CO=['#ff4d5e','#ffd23f','#36c2ff','#5be08a','#c77dff'];b=P('t6','tallest')
        for i in range(26):cohete(c,[960,960,700,1220,520,1400,960,820,1100][i%9]+40*math.sin(i*5),700,150+(i*83)%280,b+i*.23,t,CO[i%5] if t<q+1 else ['#ff3b46','#ffd23f'][i%2],210+(i*37)%120,i)
    c.save();cam.aplica(c);X=960 if t<T('t3')+.9 else lerp(960,430,eio(f_(t,T('t3')+.9,.5))) if t<t5-.5 else lerp(430,330,eio(f_(t,t5-.5,.5)))
    if t>t6:X=lerp(330,960,eio(f_(t,t6,.5)));minis(c,'tw',[(380,880),(560,930),(1390,900),(1570,870),(1230,950),(720,960)],t,60,amp=44)
    habla(c,'TW','tw',X if not t5<t<t6 else 330,940,200,t,'orgullo' if t<T('t4') else 'listo' if t<t5 else 'susto' if t<P('t5','100') else 'guau' if t<P('t5','handle') else 'feliz' if t<t6 else 'risa',(),(.45 if X<800 else 0,-.2),3,ent=T('t3')-.35,sal=(P('t3','simple'),t6+.3,q+.4,P('t6','again'),E('t6')+.2,E('t6')+1.0))
    c.restore()
    if T('t3')+.9<t<T('t4')-.2:ficha(c,1130,370,330,'1912','YEAR 1',f_(t,P('t3','1912')-.05),'#1f6fd6',1,2*math.sin(t*2));ecu(c,[('2027',BL,P('t3','founded')-.2),('−',RO,P('t3','founded')),('1911',RO,P('t3','founded')+.1),('=',BL,P('t3','founded')+.45),('116',AM,P('t3','founded')+.6)],1130,760,t,110)
    if T('t4')-.1<t<t5:
        f=f_(t,P('t4','old')-.2);a=P('t4','just');obj(c,'leche',1180,860,600*eb(f),4*math.sin(t*2)+(9*math.sin(t*38) if P('t4','milk')<t<a-.3 else 0),1,'b',sombra=.35)
        if t>P('t4','date')-.1:c.save();c.translate(1072,440);c.scale(eb(f_(t,P('t4','date')-.1)),eb(f_(t,P('t4','date')-.1)));c.rotate(3);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-92,-36,184,72),12,12),pt('#ffffff'));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-92,-36,184,72),12,12),pt('#c8102e',w=5));texto(c,'116.02.28',0,17,'A',46,'#c8102e',1,sombra=False);c.restore()
        if t<a-.1:
            if t>P('t4','date')+.3:sello(c,'EXPIRED?!',1590,330,86,t-P('t4','date')-.3)
        else:ecu(c,[('116',AM,a),('+',BL,a+.1),('1911',BL,P('t4','1911')-.05),('=',BL,P('t4','1911')+.45),('2027',VE,P('t4','1911')+.6)],1130,210,t,104)
    if t5<t<t6:
        q9=P('t5','100');c.save();sh=0 if t<q9 or t>q9+.5 else 9*math.sin(t*70)
        if tarjeta2(c,1180+sh,430,900,520,f_(t,t5+.05),1,'#0b1322','#8fb7e8'):
            texto(c,'TAIWAN YEAR',0,-180,'M9',44,'#8fb7e8',1,sombra=False)
            for k in range(3):
                x=-230+k*230;R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-95,-125,190,270),20,20);ok=t>P('t5','handle');c.drawRRect(R,pt('#16243a' if k or ok else '#3a1620'));c.drawRRect(R,pt('#5be08a' if ok else '#ff5a5f' if k==0 and t>q9-.4 and math.sin(t*14)>0 else '#33507a',w=6))
                s='199'[k] if 0 else (' 99' if t<q9 else '100')[k];texto(c,s,x,85,'A',210,BL,1,sombra=False)
                if k==0 and t<q9 and t>P('t5','jumped') if any(_n(w[2])=='jumped' for w in LN['t5']['w']) else False:texto(c,'?',x,70,'A',150,'#ff5a5f',.6+.4*math.sin(t*12),sombra=False)
        c.restore();cartel(c,'3 DIGITS!',1180,830,130,f_(t,P('t5','three')-.05),AM if 1 else BL)
    if t>t6:
        if t<q:ficha(c,1640,260,230,'JANUARY','1',f_(t,P('t6','january')),'#e2463d')
        else:petalos(c,t,60,('#ff3b46','#ffd23f'),190,1,12,11);cartel(c,'LUNAR NEW YEAR',960,215,118,f_(t,P('t6','lunar')-.1),AM)
def s_ir(c,t):
    r6,r7,r9=T('r6')-.2,T('r7')-.25,T('r9')-.35
    if t<r7:
        now=P('r5','now')
        if t<r6:
            u=cl((t-r7*0-T('r5'))/max(.1,now-T('r5')));u=min(1,max(0,u));lat=lerp(-20,0,u) if t<now else 6*eo(f_(t,now,1.6));cm=GG.Cam(53+4*math.sin(t*.4),3,2.62-.35*eio(f_(t,now-.4,.9)),0,0,-60,20);S_=GG.v3(53+72,lat);F=pinta_globo(t,cm,dict(IR=dict(st=dict(h=.03,onda=9.,u=9,halo=(120,225,255,.75)),ex='feliz',h=0,r=0,mira=(.8,0),a=1.,rmin=44)),caras=False,sol=S_*.9+GG.v3(53,3)*.45);a_lienzo(c,F);v=V3(cm,53,3,200)
            q=np.array([v.xy(lo,0) for lo in range(-36,143,3) if cm.p1(GG.v3(lo,0))[1]])
            if len(q)>2:
                p=skia.Path();p.addPoly([skia.Point(float(x),float(y)) for x,y in q],False);c.drawPath(p,pt('#1b1030',.6,w=15));e=pt(AM,1,w=8);e.setPathEffect(skia.DashPathEffect.Make([26,15],t*30));c.drawPath(p,e)
            X,Y_=q[-1];sy=Y_+lat*-15;c.drawLine(float(X)+10,float(Y_),1900,float(Y_),pt(AM,.55,w=4));c.drawCircle(1690,float(sy),150+8*math.sin(t*5),pt('#ffb020',.45,blur=46));rayos(c,1690,float(sy),t,'#ffe08a',.34,16,900);ico(c,'sun',1690,float(sy),230,1,'#ffd23f',t*20)
            cartel(c,'EQUATOR',430,float(q[0][1])-44 if len(q) else 500,50,f_(t,T('r5')+.5),BL);h,rd=voz('IR',t);habla(c,'IR','ir',250,1000,170,t,'guau' if now-.1<t<now+.9 else 'feliz',(),(.6,-.4),4,ent=T('r5')-.2);destello(c,W,H,t-now,.45)
            if t>now:
                cartel(c,'NOW!',960,170,210,f_(t,now,.2)*(t<now+1.15),AM)
                for w,hh,x in(('noon',12.,820),('4',4.,1180)):
                    b=P('r5',w)-.1
                    if t>b:reloj(c,x,870,128,hh,f_(t,b))
        else:
            w_=t-r6;cm=GG.Cam(50+w_*16,20,2.62,0,0,0,10);an=w_*.95;F=pinta_globo(t,cm,dict(IR=dict(st=dict(h=.03,onda=9.,u=9,halo=(120,225,255,.6)),ex='feliz',h=0,r=0,mira=(0,0),a=1.,rmin=44)),caras=False,sol=GG.v3(50+w_*16+math.degrees(math.cos(an))*1.2,14));a_lienzo(c,F);x,y=960+760*math.cos(an),540+190*math.sin(an)
            c.drawArc(skia.Rect.MakeXYWH(200,350,1520,380),0,180,False,pt(AM,.55,w=5));fr=math.sin(an)>-.25 or abs(x-960)>500
            if fr:c.drawCircle(x,y,120,pt('#ffb020',.45,blur=40));ico(c,'sun',x,y,210,1,'#ffd23f',t*20)
            ficha(c,290,600,300,'THE COUNT STARTS','622',f_(t,P('r6','622')-.2),'#1fa35b');cartel(c,'FOLLOWS THE SUN',960,950,100,f_(t,P('r6','sun')-.1),AM)
            if t>P('r6','most')-.1:sello(c,'SUPER ACCURATE',1500,230,84,t-P('r6','most'),VE,7)
    elif t<r9:
        g=T('r8')-.15;cam=cam_s([[0,960,540,1.1,0],[r7+.6,960,520,1.12,.35],[g,1150,560,1.15,.7]],t);plato(c,'ir1',cam);c.save();cam.aplica(c)
        habla(c,'IR','ir',430,950,195,t,'feliz' if t<g else 'listo',(),(.6,-.2),4,sal=(r7+.2,));c.restore();motas(c,t,40)
        if t<g:
            cartel(c,'7 × S',960,150,130,f_(t,P('r7','seven')),AM)
            for i,(w,n,cc,nm) in enumerate((('apple','manzana',None,'SIB'),('garlic','garlic','#7a5fc0','SIR'),('vinegar','amphora','#b3541e','SERKEH'))):
                x=900+i*340;f=f_(t,P('r7',w)-.08)
                if n=='manzana':obj(c,n,x,560,220*eb(f),4*math.sin(t*3),1,'b',sombra=.3) if f>0 else None
                else:ico(c,n,x,450,190,f,'#ffffff',4*math.sin(t*3+i),1,cc)
                if f>0:cartel(c,nm,x,650,74,f,BL)
        else:
            tr=7*math.sin(t*46)*dentro(t,P('r8','nervous')-.3,E('r8')+.3);obj(c,'pecera',1180+tr,900,520*eb(f_(t,g,.35)),0,1,'b',sombra=.4)
            for i in range(5):u=(t*.8+i*.21)%1;c.drawCircle(1210+30*math.sin(i*3+t),720-u*230,6+8*u,pt('#ffffff',.6*(1-u),w=3))
            if t>P('r8','nervous')-.1:globo_txt(c,'!!!',1490,430,f_(t,P('r8','nervous')-.1),(-150,130),80)
    else:
        cam=cam_s([[0,960,560,1.0,0],[r9+.6,960,600,1.12,0,2.5]],t);plato(c,'ir2',cam);c.save();cam.aplica(c);minis(c,'ir',[(300,870),(480,930),(640,850),(1290,860),(1450,930),(1640,870)],t,64,amp=40);habla(c,'IR','ir',960,950,195,t,'risa',(),(0,0),4,sal=(r9+.2,P('r9','picnic'),E('r9')+.3,E('r9')+1.1));c.restore();petalos(c,t,60,('#ffd0dc','#ffb3c7','#ffffff'),80);cartel(c,'DAY 13',960,190,130,f_(t,r9+.25),AM)
def s_np(c,t):
    n6,n7=T('n6')-.2,T('n7')-.25;cam=cam_s([[0,960,560,1.03,0],[T('n5')+.6,960,600,1.15,.55],[n6,960,540,1.05,.8],[n7,960,540,1.0,0],[T('n8')-.6,960,500,1.0,0]],t);plato(c,'np',cam,1-.25*dentro(t,n6,n7));c.save();cam.aplica(c)
    if t<n6+.1:habla(c,'NP','np',640,950,205,t,'guau' if t<P('n5','nobody') else 'cansado' if t<P('n5','we') else 'risa',('topi',),(.4*math.cos(t*5) if t>P('n5','31') and t<P('n5','nobody') else .5,-.3),5,ent=T('n5')-.35,sal=(P('n5','we'),))
    c.restore()
    if t<n6:
        L=[(P('n5','29'),29),(P('n5','30'),30),(P('n5','31'),31),(P('n5','32'),32)];nb=P('n5','nobody');z=0;v=None
        for a,n in L:
            if t>=a-.05:v=n;z=t-a+.05
        if v and t<nb:
            c.save();c.translate(1290,470);k=1+.28*math.exp(-z*7);c.scale(k,k);ficha(c,0,0,400,'DAYS',v,1,['#e2463d','#2a7de1','#1fa35b','#8e44ad'][v-29],1,[-5,4,-3,6][v-29]);c.restore()
        elif t>=nb:
            for i in range(12):an=i*math.pi/6+t*.6;ficha(c,1290+math.cos(an)*330,480+math.sin(an)*280,112,'',29+(i*5+int(t*7))%4,f_(t,nb+i*.02,.25),['#e2463d','#2a7de1','#1fa35b','#8e44ad'][i%4],1,8*math.sin(t*4+i))
            cartel(c,'JUST CHECK',1290,480,86,f_(t,P('n5','we')),AM)
    elif t<n7:
        k=dentro(t,n6,n7);f=(t-n6)/(n7-n6);c.drawArc(skia.Rect.MakeXYWH(260,200,1400,1240),180,180,False,pt('#ffffff',.55*k,w=6))
        for i in range(12):
            an=math.pi*(1+(i+.5)/12);x,y=960+700*math.cos(an),820+620*math.sin(an);on=f*12>i;ficha(c,x,y,104 if not on else 124,'',[31,31,31,32,31,31,30,29,30,29,30,30][i] if on else '?',f_(t,n6+i*.04,.25),'#f0a818' if on else '#5b6472',k)
        an=math.pi*(1+f);x,y=960+520*math.cos(an),820+460*math.sin(an);c.drawCircle(x,y,130,pt('#ffb020',.4*k,blur=36));ico(c,'sun',x,y,190,1,'#ffd23f',t*20,k)
    else:
        n8=T('n8')-.35;b=P('n7','both') if any(_n(w[2])=='both' for w in LN['n7']['w']) else E('n7')-1.5;car=P('n7','two')-.4;X=960+(130*math.sin((t-car)*2.6)*cl((t-car)/1) if t<n8 else 0)
        if t<n8:
            f=eo(f_(t,car,.6));x=lerp(-500,X,f)
            if t>car:
                for s in(-1,1):
                    y0=770;xs=x+s*230;xe=960+s*860;q=skia.Path();q.moveTo(xs,y0);q.quadTo((xs+xe)/2,y0+18*math.sin(t*20),xe,y0+30);c.drawPath(q,pt('#5a3a18',w=17));c.drawPath(q,pt('#d9b26a',w=10))
                obj(c,'carro',x,900,690,1.6*math.sin((t-car)*2.6+.6),1,'b',sombra=.45)
                for s in(-1,1):
                    for i in range(4):
                        xx=960+s*(430+i*145)+(X-960)*.55;g=abs(math.sin(t*(5+i*.7)+i));ball(c,'np',xx,890+i%2*40,72,t,'enfado' if i%2 else 'grito',.6*g,.3,(-s*.2,0),s*(14+5*g),.06*g,('topi',) if i%2==0 else (),i,suelo=890+i%2*40)
                if t>b-.1:
                    for s in(-1,1):globo_txt(c,'MINE!',960+s*560,520+10*math.sin(t*9+s),f_(t,b+(.0 if s<0 else .35)),(-s*10,110),58)
            else:habla(c,'NP','np',960,950,205,t,'risa',('topi',),(0,0),5,sal=(n7+.2,))
            h,rd=voz('NP',t)
            if t>car:ball(c,'np',960,1085,150,t,'risa',h,rd,(0,-.3),0,0,('topi',),5,somb=0)
            ficha(c,1690,230,220,'APRIL','14',f_(t,P('n7','april')),'#c8102e')
        else:
            up=P('n8','raise')-.2;dn=P('n8','falls') if any(_n(w[2])=='falls' for w in LN['n8']['w']) else E('n8')-1.8;ang=lerp(-84,0,eio(f_(t,up,1.3))) if t<dn else 86*ei(f_(t,dn,.75));gol=dn+.75;sh=0 if t<gol else 16*math.exp(-(t-gol)*6)*math.sin(t*60);c.save();c.translate(960+sh,900);c.rotate(ang);p=pt('#3a220f',w=52);c.drawLine(0,0,0,-800,p);c.drawLine(0,0,0,-800,pt('#8a5a2b',w=40));c.drawLine(-9,0,-9,-800,pt('#b9834a',w=9))
            for i in range(6):c.drawLine(-24,-110-i*125,24,-126-i*125,pt('#d7263d',w=16))
            for i,cc in enumerate(('#d7263d','#ffd23f')):
                q=skia.Path();q.moveTo(0,-790);q.cubicTo(90,-760+i*60,150,-690+30*math.sin(t*5+i),240,-720+i*70+22*math.sin(t*6+i));q.lineTo(225,-650+i*70+22*math.sin(t*6+i));q.cubicTo(140,-630+i*60,90,-700+i*60,0,-730);q.close();c.drawPath(q,pt(cc))
            c.restore();minis(c,'np',[(330,900),(520,940),(700,900)]+([(1240,930),(1430,900),(1600,940)] if t<dn or t>gol+.4 else []),t,70,'guau' if t<gol else 'risa',18 if t<gol else 70,acc=(('topi',),()))
            if t>gol:
                u=t-gol
                for i in range(12):c.drawCircle(1000+i*75,900-40*eo(u)*(i%3),(30+i%4*18)*(1+eo(u)),pt('#e8cfa8',.7*cl(1-u/1.1),blur=14))
                confeti(c,u+.1);cartel(c,'HAPPY 2084!' if 0 else 'NEW YEAR!',1200,240,170,f_(t,gol+.15),AM)
def s_th(c,t):
    b6,b7,b8=T('b6')-.2,T('b7')-.2,T('b8')-.1;b9=T('b9')-.2;cam=cam_s([[0,960,560,1.03,0],[T('b5')+1,960,540,1.0,.35],[b6,960,540,1.05,.8],[b8,960,600,1.2,.3],[b9,960,540,1.0,0]],t);plato(c,'th',cam,1-.25*dentro(t,b6,b8));c.save();cam.aplica(c)
    X=960 if t<T('b5')+.9 else lerp(960,420,eio(f_(t,T('b5')+.9,.5)))
    if b7<t<b8+.5:X=lerp(330,960,eio(f_(t,b8-.1,.5)))
    if t<b9 and not b6+.1<t<b7:habla(c,'TH','th',X if t<b6+.2 or t>b7 else 330,950,200,t,'listo' if t<b6 else 'feliz' if t<b8 else 'risa',('flor',),(.5 if X<800 or t<b8 else 0,-.2),6,ent=T('b5')-.35,sal=(P('b5','543'),b8+.4))
    c.restore()
    if T('b5')+1<t<b6:
        q=P('b5','its') if any(_n(w[2])=='its' for w in LN['b5']['w']) else T('b5')+5.5;ecu(c,[('2027',BL,P('b5','543')-.3),('+',VE,P('b5','543')-.1),('543',VE,P('b5','543')),('=',BL,P('b5','543')+.75),('2570',AM,P('b5','543')+.95)],1170,270,t,120)
        for i,(w,n,cc,nm) in enumerate((('id','id-card','#2a7de1','ID CARD'),('electricity','light-bulb','#f0a818','POWER BILL'))):
            f=f_(t,P('b5',w)-.05);x=970+i*400;ico(c,n if n in IC() else 'papers',x,600,180,f,'#ffffff',3*math.sin(t*3+i),1,cc)
            if f>0:cartel(c,'2570',x,800,86,f,AM)
    if b6<t<b8:
        A=['JAN','FEB','MAR','APR','MAY','JUN','JUL','AUG','SEP','OCT','NOV','DEC'];q=P('b7','three')-.1;ya=t>b7
        for i in range(12):
            x=700+(i%6)*203;y=350+(i//6)*270;gone=i<3;g=0
            if gone:g=max(0,t-q-i*.22)
            elif 0:pass
            if gone and t<b7 and t>P('b6','nine')-.2:al=.35
            else:al=1
            ficha(c,x+g*90*(i-1),y+1500*g*g-260*g,180,A[i],'1940',f_(t,b6+.05+i*.05,.25),'#e2463d' if gone else '#1fa35b',al,g*220)
        cartel(c,'9 MONTHS',1170,860,120,f_(t,P('b6','nine') if any(_n(w[2])=='nine' for w in LN['b6']['w']) else P('b6','9')),AM)
        if ya and t<q-.05:
            u=eio(f_(t,P('b7','moved') if any(_n(w[2])=='moved' for w in LN['b7']['w']) else T('b7')+3,.8));x=lerp(700+3*203,700,u);cartel(c,'NEW YEAR',x+55,120,58,f_(t,P('b7','new')),BL);ico(c,'party-popper' if 'party-popper' in IC() else 'star-formation',x,196,64,f_(t,P('b7','new')),AM)
    if t>b9:
        g=P('b9','songkran') if 0 else b9+.3;f=eo(f_(t,b9,.5));c.save();cam.aplica(c);ex=lerp(2300,1560,f);obj(c,'elefante',ex,940,560,2*math.sin(t*3),1,'b',sombra=.4,sy=1+.015*math.sin(t*6));L=[(300,860),(480,930),(690,870),(1180,880)];minis(c,'th',L,t,68,'risa',40,acc=(('flor',),('gafas',),()));[(obj(c,'pistola',x_,y_,150,r_+5*math.sin(t*22),1,'c',fl)) for x_,y_,r_,fl in((560,850,8,True),(1105,845,-6,False),(760,905,14,True))];habla(c,'TH','th',920,965,195,t,'risa',('gafas',) if t>P('b9','best')-.2 else ('flor',),(0,0),6,sal=(b9+.2,P('b9','every'),P('b9','best'),E('b9')+.4,E('b9')+1.4,E('b9')+2.4))
        agua_ch(c,ex-250,520,430,800,t-b9-.6,60,7,90,arco=230);agua_ch(c,630,835,1080,640,t-b9-1.1,34,8,60);agua_ch(c,1035,830,760,600,t-b9-1.7,34,10,60)
        for i in range(9):salpica(c,[430,1000,760,300,900,520,1150,650,960][i],[820,700,650,860,860,900,840,820,780][i],(t-b9-1.2-i*.42)%3.6 if t>b9+1.2+i*.42 else -1,24,20+i)
        c.restore();cartel(c,'SONGKRAN',1200,200,160,f_(t,b9+.3),'#7fe0ff',1,-3+2*math.sin(t*4))
        for x,y,z,q in alea(16,4,44):
            u=(t-b9-1.5-q*2)
            if u>0:a=cl(1-(u%2.6)/2.6);c.drawOval(skia.Rect.MakeXYWH(x*1900,y*900+(u%2.6)**2*26,26+30*z,34+38*z),pt('#d9f6ff',.32*a));c.drawCircle(x*1900+12,y*900+(u%2.6)**2*26+12,5,pt('#ffffff',.6*a))
_ic=[None]
def IC():
    if _ic[0] is None:_ic[0]=set(json.load(open(MT.D+'iconos.json'))['icons'])
    return _ic[0]
def luna(c,x,y,r,fase,a=1.):
    c.drawCircle(x,y,r*1.5,pt('#cfd8ff',.22*a,blur=r*.5));c.drawCircle(x,y,r,pt('#2a3158',a));c.save();p=skia.Path();p.addCircle(x,y,r);c.clipPath(p,skia.ClipOp.kIntersect,True);k=math.cos(fase*2*math.pi);q=skia.Path();s=1 if fase<.5 else -1;q.addArc(skia.Rect.MakeXYWH(x-r,y-r,2*r,2*r),-90 if s>0 else 90,180);c.drawPath(q,pt('#fdf6d8',a));c.drawOval(skia.Rect.MakeXYWH(x-abs(k)*r,y-r,2*abs(k)*r,2*r),pt('#2a3158' if k>0 else '#fdf6d8',a));c.restore()
def s_il(c,t):
    l6,l7,l9,l10=T('l6')-.2,T('l7')-.2,T('l9')-.25,T('l10')-.2;tar=P('l10','sunset')-.2;osc=eio(f_(t,tar,2.2));cam=cam_s([[0,960,560,1.03,0],[T('l5')+.8,960,560,1.0,.2],[l6,960,540,1.05,.8],[l7,960,540,1.06,.75],[l9,860,600,1.22,.35],[l10,960,520,1.0,0]],t);plato(c,'il',cam,1-.22*dentro(t,l6,l7),mz=(19,osc) if t>l10 else None)
    if osc>0:
        for x,y,z,q in alea(60,4,51):c.drawCircle(x*1920,y*380,1+2.2*z,pt('#ffffff',osc*(.2+.8*abs(math.sin(t*2+q*9)))))
    if T('l5')+.8<t<l6:rayos(c,960,300,t,'#ffe9a8',.3)
    c.save();cam.aplica(c);X=960
    if T('l7')<t+.3:X=lerp(960,640,eio(f_(t,l7,.45)))
    if t>l9:X=lerp(640,960,eio(f_(t,l9,.4)))
    if not l6+.1<t<l7:habla(c,'IL','il',X,945,195,t,'orgullo' if t<l6 else 'listo' if t<T('l8') else 'risa' if t<l9 else 'feliz' if t<l10 else 'guau' if t<tar+1.4 else 'listo',(),(.5 if X<800 else 0,-.2),7,ent=T('l5')-.35,sal=(P('l9','sweet'),),luz=1-.35*osc)
    c.restore();motas(c,t,34,'#ffd9a0',.6*(1-osc))
    if T('l5')+.8<t<l6:cartel(c,'5787',960,280,230,f_(t,P('l5','creation')-.2),AM)
    if l6<t<l7:
        c.save()
        if tarjeta2(c,960,480,860,560,f_(t,l6+.05),1,'#fbf7ee','#2a62c9'):
            ico(c,'papers',-310,-175,110,1,'#2a62c9');[c.drawRect(skia.Rect.MakeXYWH(-220,-215+i*34,[560,470,520][i],14),pt('#c8d2de')) for i in range(3)]
            for s,x,cc,ti in(('5787',-205,'#2a62c9',P('l6','official')-.1),('2027',205,'#5b6472',P('l6','next')-.1)):
                if t>ti:texto(c,s,x,110,'A',170*eb(f_(t,ti)),cc,1,sombra=False)
            c.drawLine(0,-40,0,150,pt('#c8d2de',w=5))
        c.restore();sello(c,'OFFICIAL',1360,690,90,t-P('l6','official')-.35,'#2a62c9',-10)
    if l7<t<l9:
        A=13;q=P('l7','add')-.1;h2=T('l8')-.1
        for i in range(13):
            ex=i==12;x=1060+(i%4)*208;y=140+(i//4)*212
            if ex:x,y=1060,776
            f=f_(t,l7+.3+i*.07 if not ex else P('l7','extra') if any(_n(w[2])=='extra' for w in LN['l7']['w']) else q,.3)
            if f<=0:continue
            if ex and t<h2:y=lerp(-200,776,1-(1-cl((t-(P('l7','extra')))/.45))**2) if t<P('l7','extra')+.45 else 776-bote(t,P('l7','extra')+.45,50,.35)
            zz=1+(.12*abs(math.sin(t*6)) if ex else 0);c.save();c.translate(x,y);c.scale(zz,zz);c.save()
            if tarjeta2(c,0,0,190,190,1 if ex else f,1,'#131c3d' if not ex else '#5a3a08',AM if ex else '#8fa3e8'):luna(c,0,-18,52,((i*.083)+t*.12)%1);texto(c,str(i+1),0,80,'M9',34,AM if ex else '#cfd8ff',1,sombra=False)
            c.restore();c.restore()
        cartel(c,'13 MONTHS',1470,790,120,f_(t,P('l8','13')-.1),AM)
    if l9<t<l10:
        a=P('l9','dip') if any(_n(w[2])=='dip' for w in LN['l9']['w']) else T('l9')+2;f=eb(f_(t,l9+.3));f>0 and obj(c,'miel',1480,940,430*f,0,1,'b',sombra=.4);u=cl((t-a)/1.0);y=lerp(400,590,math.sin(u*math.pi)) if u<1 else 400;obj(c,'manzana',1400+20*math.sin(t*2),y,190*eb(f_(t,a-.4)),10*math.sin(t*3),1,'b') if t>a-.4 else None
        if u>.55:
            for k in range(3):c.drawCircle(1370+k*42,y+12+ (t*120+k*50)%90,8,pt('#ffb31f',.9))
        ficha(c,300,450,230,'AUTUMN','5788',f_(t,P('l9','autumn')),'#c96a1f')
    if t>l10:cartel(c,'TOMORROW',1200,235,150,f_(t,P('l10','tomorrow')-.05),AM,1,0,'STARTS TONIGHT' if t>P('l10','tonight')-.1 else None)
ESC=dict(s_in=s_in,s_et=s_et,s_jp=s_jp,s_tw=s_tw,s_ir=s_ir,s_np=s_np,s_th=s_th,s_il=s_il)
