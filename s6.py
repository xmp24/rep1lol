from comun import *
def husos(c,v,L0,L1,y0=-70,y1=82,n=None,a=.32):
    pass
def e1(c,v,t,d):
    for i,(k,lo,la,cc) in enumerate((('RU',95,62,'#e0384a'),('CN',103,35,'#ff8a2b'),('FR',2.4,46.6,'#4a6cff'))):
        q=cl((t+.2-i*.35)/.3);relleno(c,v,pri(k,1),cc,.55*q,glow=q,bw=3)
        if k=='FR':x,y=v.xy(lo,la);cara(c,x,y,18,t,'feliz',q)
        else:carap(c,v,(lo,la),60 if k=='RU' else 42,t,'gafas' if k=='RU' else 'feliz',q,sem=i)
    tit(c,'WHO HAS THE MOST|*TIME ZONES?',540,265,160,BL,cl((t+.3)/.3))
def reloj(c,x,y,r,h,a=1.,color=BL):
    if r<3:return
    c.drawCircle(x,y+4,r*1.1,pt('#000000',.5*a,blur=6));c.drawCircle(x,y,r,pt(color,a));c.drawCircle(x,y,r,pt('#0b1a2b',a,w=r*.16))
    for an,l,w in((h/12*6.2832,.5,.16),((h%1)*6.2832,.74,.1)):c.drawLine(x,y,x+math.sin(an)*r*l,y-math.cos(an)*r*l,pt('#0b1a2b',a,w=r*w))
def fila(c,n,y,t,t0,paso,off0=0,cc=BL):
    """n relojes que saltan, cada uno con su hora"""
    m=min(n,6);R=62
    for i in range(n):
        f=cl((t-t0-i*paso)/.25);fi=i//6;k=min(6,n-fi*6);x=540+(i%6-(k-1)/2)*158
        if f>0:reloj(c,x,y+fi*160,R*eb(f),(off0+i+t*.25)%12,1,cc)
def cuenta(c,t,t0,paso,n,y=330):
    k=int(cl((t-t0)/paso+1,0,n)) if t>=t0 else 0
    if k:g=cl(((t-t0)%paso)/.16) if k<n else cl((t-t0-(n-1)*paso)/.2);tit(c,str(k),540,y,300,AM if k==n else BL,.55+.45*g)
def fg2(c,t):
    G=Globo(W,H,55+t*18,48,560,0,-20);G.fondo(c,t);return G
def e2(c,G,t,d):
    G.relleno(c,pri('RU',6),'#e0384a',.5,.9,3);x,y=G.xy(95,63)
    if G.cara(95,63)>.2:cara(c,x,y,60,t,'gafas')
    cuenta(c,t,.4,.2,11);fila(c,11,1125,t,.4,.2,2,'#ffe3e3')
def fg3(c,t):
    G=Globo(W,H,-95-t*13,36,520,0,-20);G.fondo(c,t);return G
def e3(c,G,t,d):
    G.relleno(c,pri('US',14),AZ,.5,.9,3)
    for s,lo,la,t0 in(('HAWAII',-157,20.6,1.6),('GUAM',144.8,13.4,2.9),('WAKE',166.6,19.3,2.5)):
        if t>t0 and G.cara(lo,la)>.12:x,y=G.xy(lo,la);eti(c,s,x,y-90,cl((t-t0)/.3),'us' if s!='GUAM' else 'gu',38,punta=(x,y))
    cuenta(c,t,.3,.2,11);fila(c,11,1125,t,.3,.2,0,'#dcebff')
def e4(c,v,t,d):
    relleno(c,v,pri('FR',3),'#4a6cff',.6,glow=1,bw=4);carap(c,v,(2.4,46.7),58,t,'feliz' if t<2.0 else 'gafas',mira=(0,-.5));ban(c,'fr',540,520,230,cl((t-.1)/.3))
    if t<2.0:tit(c,'FRANCE?',540,330,210,BL,cl((t-.05)/.3))
    else:tit(c,'*12',540,360,330,AM,cl((t-2.0)/.3))
TR=[('PARIS',2.35,48.86,1),('FRENCH GUIANA',-53,4,-3),('GUADELOUPE',-61.5,16.2,-4),('CLIPPERTON',-109.2,10.3,-8),('GAMBIER',-135,-23.1,-9),('MARQUESAS',-139.6,-9.2,-9.5),('TAHITI',-149.4,-17.7,-10),('WALLIS',-176.2,-13.3,12),('NEW CALEDONIA',-194.5,-21.3,11),('KERGUELEN',-290.5,-49.3,5),('REUNION',-304.5,-21.1,4),('MAYOTTE',-314.8,-12.8,3)]
TT=[.3,2.0,2.8,4.6,5.7,6.5,7.3,8.7,9.9,12.4,13.4,14.2]
def lonf(t):
    X=[a[1]-0 for a in TR];return float(np.interp(t,[x+.1 for x in TT],X)),float(np.interp(t,[x+.1 for x in TT],[40,12,10,6,-8,-8,-8,-8,-14,-32,-22,-14]))
_l=np.array([lonf(i/60) for i in range(-60,1100)]);_l=np.stack([np.convolve(np.pad(_l[:,k],36,mode='edge'),np.ones(73)/73,'valid') for k in(0,1)],1)
def fg5(c,t):
    i=int(t*60)+60;a=_l[min(i,len(_l)-1)];q=max(0,t-13.8);G=Globo(W,H,a[0]-6*q*min(1,q),a[1],560,0,20);G.fondo(c,t);return G
def e5(c,G,t,d):
    G.relleno(c,pri('FR',3),'#4a6cff',.6,.9,3);G.relleno(c,pais('NC'),'#4a6cff',.8,.9,3)
    n=sum(t>=x for x in TT)
    for i,(s,lo,la,u) in enumerate(TR):
        if t>=TT[i] and G.cara(lo,la)>.1:
            x,y=G.xy(lo,la);nu=i==n-1;c.drawCircle(x,y,20,pt('#4a6cff',.5));c.drawCircle(x,y,11,pt('#ffffff'))
            if nu:pulso_g(c,x,y,t);eti(c,s,x,y-110,cl((t-TT[i])/.25),'fr',50,punta=(x,y))
    if n:
        g=cl((t-TT[n-1])/.2);tit(c,str(n),400,340,280,AM,.6+.4*g);u=TR[n-1][3];h=(12+u-1)%24;reloj(c,690,250,105,h%12,1,'#ffffff');z=abs(u);tit(c,'UTC'+('+' if u>0 else '-')+(f'{int(z)}:30' if z%1 else str(int(z))),690,430,58,BL,1)
def pulso_g(c,x,y,t):
    for i in range(3):f=(t*.9+i/3)%1;c.drawCircle(x,y,20+80*f,pt(AM,.8*(1-f),w=6*(1-f)+1))
def e6(c,v,t,d):
    relleno(c,v,pais('CN'),'#e02b2b',.5,glow=1,bw=4)
    a,b=v.xy(74,39.4),v.xy(134.5,48);distancia(c,v,(74.0,17.5),(134.5,17.5),'',cl((t-.5)/.6),AM);x=(a[0]+v.xy(134.5,17.5)[0])/2;y=v.xy(104,17.5)[1]
    if .8<t<4.6:tit(c,'5,000 KM WIDE',x,y+90,76,BL,cl((t-.8)/.3))
    if t<2.6:carap(c,v,(103,36.5),66,t,'feliz',mira=(0,-.4))
    else:
        carap(c,v,(103,36.5),66,t,'enfado' if t<4.6 else 'dormido');reloj(c,540,420,150*eb(cl((t-2.6)/.3)),8+2*eio(cl((t-4.7)/.9)),1,'#ffe3e3')
        if t>4.6:X,Y2=v.xy(76,39.5);eti(c,'KASHGAR',X+120,Y2-140,cl((t-4.6)/.3),'cn',42,punta=(X,Y2));ico(c,'sun',X+20,Y2-300,150,cl((t-4.9)/.4),AM,rot=t*30)
    if t<2.6:tit(c,'CHINA',540,330,210,BL,cl((t-.05)/.3))
def fg7(c,t):
    G=Globo(W,H,10-t*24,18,500,0,-10);G.fondo(c,t);return G
def e7(c,G,t,d):
    for k,cc in(('FR','#4a6cff'),('US',AZ),('RU','#e0384a'),('BR','#19b36b'),('CN',NA)):G.relleno(c,pri(k,2),cc,.5,.9,2.4)
    tit(c,'HOW MANY DOES|*YOUR COUNTRY HAVE?',540,270,140,BL,cl((t-.05)/.3))
E=[Esc(3.6,[[0,64,47,118,2,0],[3.6,63,46,108,5,-2]],e1,'Everybody says *Russia.* Wrong.',ef=[(0,'impact_big',-7),(3.0,'buzzer',-15)]),
Esc(5.2,None,e2,[(.1,2.7,'*Russia* is huge:'),(2.7,5.1,'*11* time zones in one country.')],corte=True,fondo=fg2,ef=[(.4+i*.2,'scoreboard_beep',-19) for i in range(11)]+[(2.5,'impact_punch',-9)]),
Esc(5.2,None,e3,[(.1,2.6,'The *USA* ties it with 11,'),(2.6,5.1,'counting all its *islands.*')],corte=True,fondo=fg3,ef=[(.3+i*.2,'scoreboard_beep',-19) for i in range(11)]+[(2.4,'impact_punch',-9)]),
Esc(4.4,[[0,6,45,52,14,3],[.9,2.6,47.5,24,18,-3],[4.4,2.6,47.8,20,26,3]],e4,[(.1,1.95,'But the winner is tiny:'),(2.0,4.3,'*France. 12 time zones!*')],corte=True,ef=[(.1,'riser',-12),(2.0,'impact_big',-5),(2.1,'crowd_gasp',-13)]),
Esc(16.4,None,e5,[(.1,2.6,'How? *Little pieces* of France'),(2.6,5.6,'are spread around the *whole planet.*'),(5.7,8.6,'Three different times in *Polynesia* alone.'),(8.7,12.3,'It is already *tomorrow* over here.'),(12.4,16.3,'The sun *never sets* on France.')],corte=True,fondo=fg5,ef=[(x,'pop_in',-7) for x in TT]+[(0,'slowmo_whoosh',-10),(14.6,'trophy_shine',-9)]),
Esc(7.6,[[0,100,34,84,8,3],[7.6,102,35,72,20,-3]],e6,[(.1,2.6,'And *China?* Wide enough for 5...'),(2.6,4.6,'but it only uses *one.*'),(4.6,7.5,'So out west, winter sunrise is at *10 AM.*')],corte=True,ef=[(.5,'whoosh_heavy',-11),(2.6,'record_scratch',-12),(4.7,'pop_in',-8)]),
Esc(4.2,None,e7,'Comment your *number.*',corte=True,fondo=fg7,ef=[(0,'impact_punch',-7)])]
V=Vid('country_with_most_time_zones',E,2,40)
