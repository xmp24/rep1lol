"""s7: the honest part, the recap and the open door. 556.75 <= T < 613.9 (film time)."""
import numpy as np,cv2,glob
from functools import lru_cache
from core import *
import colour,clay,sun,air,rig,people as pp,film_b as B
from film_b import pt,blob,hit,mix,tx,lab,FC,USA,RED,USA_S,RED_S,DOOR,shake,path_at,landmask
from artkit import paint,finish,P,L,E,grad
from shapes import poly
O=550.                                       # animation clock = T-550 (blink tables are finite)
ic=lru_cache(40)(lambda n:finish(cv2.resize(cv2.imread(glob.glob(f'/home/claude/microsoft/fluentui-emoji/assets/{n}/3D/*.png')[0],-1),(384,384),interpolation=cv2.INTER_CUBIC),outline=9))
A1=rig.Track([(556.2,-500,-700,8200,24,-2.),(557.4,-250,-350,7000,33,1.),(559.6,250,-150,6000,40,-2.2),(561.6,-450,260,5900,43,1.6),(563.4,-150,-150,6300,36,-1.6),(565.1,250,350,4700,36,.8),(566.7,620,1500,2700,42,2.4),(568.6,860,1560,2250,47,-1.8),(570.0,700,1430,2750,38,1.),(571.,500,1200,3600,34,0.)])
A2=rig.Track([(569.6,300,1200,4600,28,-3.),(571.1,-60,960,3150,43,1.8),(572.4,60,980,3600,38,-1.),(573.2,-20,860,2750,47,-2.4),(574.5,-250,900,3500,38,1.6),(575.6,-50,820,2900,45,2.2),(576.9,-150,-250,4700,38,-1.6),(578.1,-450,-800,3500,42,2.),(579.6,-300,-760,2900,47,-2.2),(581.1,-60,60,7300,33,0.),(582.7,-160,420,6000,45,-3.2),(584.0,120,200,6100,43,2.6),(585.0,40,-420,5200,42,-1.),(585.95,1150,620,2500,42,2.6),(586.7,640,1000,2100,47,-1.),(587.2,560,1800,2300,42,-2.4),(588.35,900,-350,2900,43,2.),(588.9,860,-300,2550,46,.6),(590.0,1050,880,2700,44,-2.4),(590.8,900,900,2450,46,-1.),(591.8,1660,260,1500,47,2.),(592.45,1660,330,1420,44,.6),(593.85,150,820,3500,40,-1.8),(594.9,40,720,3100,44,1.),(596.0,-60,-100,5000,36,2.),(598.,300,200,5200,34,0.)])
A3=rig.Track([(596.5,700,800,4600,26,3.4),(598.1,1500,420,2500,42,-1.6),(599.0,1640,170,1450,46,.8),(600.3,1650,170,1650,41,2.),(601.6,1665,170,1180,47,-2.),(603.0,1642,200,1550,41,1.4),(604.5,1560,260,2350,36,-1.2),(605.9,1480,290,2150,43,-2.6),(607.5,1790,230,2050,43,2.4),(609.2,1650,240,2300,37,.4),(610.3,1642,150,1400,44,-1.2),(611.8,1642,118,900,42,.8),(614.2,1642,108,430,36,0.)],soft=.12)
def cam(T): return (A1 if T<570.3 else A2 if T<597.45 else A3).at(T)
def char(f,c,x,y,h,T,moods,t0,t1=None,look=(0,0),talk=False,**k):
    s=outback(T,t0,.34)*(1-(ease(T,t1,t1+.24) if t1 else 0))
    if s>.02: FC(c).draw(f,x,y,h,T-O,[(a-O,m) for a,m in moods],look=look,talk=talk,scale=s,**k)
def base_today(cam_,T,hu,hc):
    f=np.array(colour.ground(cam_,'today')); air.clouds(f,cam_,T-O,.33,3,part='shadow',shadow=.3)
    for n,h,c,s in(('canada',hc,RED,RED_S),('usa_lower48',hu,USA,USA_S)):
        if h>=3: B.slab(f,cam_,n,h,c,s)
        else: colour.tint(f,cam_,n,c,1.,.7,.9)
    return f
# ------------------------------------------------------------------ 1 : none of it came free
NAT=[('HAIDA',-131,54.2),('DENE',-116,62.5),('CREE',-99,55.),('INUIT',-79,66.),('INNU',-66,53.3),("MI'KMAQ",-63.5,46.3),('BLACKFOOT',-112,49.8),('ANISHINAABE',-88.5,48.3),('HAUDENOSAUNEE',-76.5,42.9),('LAKOTA',-101.5,44.3),('DINÉ',-110,36.4),('COMANCHE',-100.,32.8),('CHEROKEE',-84.,35.3),('NEZ PERCE',-117.5,45.2),('SHAWNEE',-83.8,39.4)]
NATW=[(n,B.Pw(a,b)) for n,a,b in NAT]
@lru_cache(20)
def nlab(s): return pp.label(s,62,('#9a5f2a','#5c3212'))
def fires(f,c,T,t0,t1):
    for i,(n,p) in enumerate(NATW):
        s=t0+.09*((i*7)%15); k=ease(T,s,s+.45)*(1-ease(T,t1+.03*i,t1+.35+.03*i))
        if k<=0: continue
        x,y,_=pt(c,p)
        if not(-80<x<W+80 and 20<y<H+60): continue
        pp.glow(f,x,y-12,150*k,(60,150,255),.55*k*(1+.12*np.sin(T*11+i*3))); air.draw_flame(f,x,y,74*k,T-O+i,i,min(1,k),.5)
        sprite(f,nlab(n),x,y+34,64*(.7+.3*k),rot=1.2*np.sin(T*1.1+i),a=k)
@lru_cache(4)
def _link(kind):
    g,u=grad([(0,'#c3ccd6'),(.45,'#77828f'),(1,'#333b46')])
    if kind==0: s=P('M20,60 Q20,20 60,20 H140 Q180,20 180,60 Q180,100 140,100 H60 Q20,100 20,60Z M48,60 Q48,74 64,74 H136 Q152,74 152,60 Q152,46 136,46 H64 Q48,46 48,60Z',u,'#1a1e26',5,'fill-rule="evenodd"')
    else: s=P('M22,48 Q100,34 178,48 Q188,60 178,72 Q100,86 22,72 Q12,60 22,48Z',u,'#1a1e26',5)+L('M34,56 Q100,46 166,56','#e6edf4',4,'opacity=".7"')
    return finish(paint([(g+s,dict(bevel=11,k=.6))],200,120,1.),outline=6)
def chain(f,T):
    """an iron chain across the South; it breaks on 'people' and falls away"""
    q=ease(T,565.9,566.9)
    if q<=0 or T>571: return
    b=max(0,T-569.72); n=17
    for kind in(1,0):
        for i in range(n):
            if i%2!=(0 if kind==0 else 1) or i/n>q*1.05: continue
            u=(i-(n-1)/2)/((n-1)/2); x=960+u*1010; y=520+110*(1-u*u)+7*np.sin(T*1.7+i*.5); r=-u*11*1.2+3*np.sin(T*1.5+i)
            if b>0: sd=np.sign(u) if u else 0; d=1-abs(u); x+=sd*(260*b+170*b*b)*(1.2-.5*d); y+=(1500*b*b)*(.35+.65*d); r+=sd*150*b*(d+.2)
            if i==(n-1)//2 and b>0: continue
            sprite(f,_link(kind),x,y,(132 if kind==0 else 126),rot=r)
@lru_cache(1)
def _souls():
    R=np.random.default_rng(12); lo,la=R.uniform(-96,-75.5,1500),R.uniform(29.8,38.8,1500); x,y=ll2w(lo,la); from_=[p.astype(np.float32) for p in poly('usa_lower48',3.)[:1]]
    k=[i for i in range(1500) if cv2.pointPolygonTest(from_[0].reshape(-1,1,2),(float(x[i]),float(y[i])),False)>0 and la[i]<39-.18*abs(lo[i]+82)]
    return x[k],y[k],R.random(len(k)),R.uniform(.7,1.6,len(k))
def souls(f,c,T):
    a=ease(T,566.9,567.5)*(1-ease(T,570.2,570.6))
    if a<=0: return
    x,y,o,s=_souls(); X,Y,_=c.project(x,y); m=np.zeros((H//2,W//2),np.uint8)
    for i in range(len(x)):
        k=ease(T,567.+2.*o[i],567.5+2.*o[i])*(.75+.25*np.sin(T*(3+2*o[i])+o[i]*40)); dy=26*max(0,T-569.72)*(1+o[i])
        if k>0 and 0<X[i]<W and 0<Y[i]<H: cv2.circle(m,(int(X[i]*8),int((Y[i]-dy)*8)),int(s[i]*2.1*8),int(255*k),-1,cv2.LINE_AA,4)
    g=cv2.max(m,cv2.convertScaleAbs(cv2.GaussianBlur(m,(0,0),4),alpha=2.4)); g=cv2.resize(g,(W,H)); cv2.add(f,cv2.merge([cv2.convertScaleAbs(g,alpha=k*a) for k in(.42,.78,1.)]),dst=f)
def honest(T):
    c=A1.at(T); t=T-O; f=np.array(colour.ground(c,'sepia')); a=ease(T,562.55,563.35)*(1-ease(T,565.0,566.2)*.45)
    if a>0: colour.tint(f,c,'usa_lower48',USA,.50*a,.75,.9*a); colour.tint(f,c,'canada',RED,.50*a,.75,.9*a)
    ca=1-ease(T,564.6,565.6); air.clouds(f,c,t,.24,11,part='shadow',shadow=.34*ca); air.clouds(f,c,t,.24,11,part='cloud',edge=.8,a=.85*ca); f=rig.mblur(f,A1.at,T)
    dk=.30*ease(T,556.8,558.2)+.52*ease(T,565.0,566.4)-.0; B.night(f,dk*(1-.25*ease(T,569.75,570.3)))
    fires(f,c,T,559.75,565.05); souls(f,c,T); chain(f,T)
    if 569.7<T<570.6: x=(T-569.72)/.7; air.light_bloom(f,960,610,.55*(1-clamp(x)),.45,t); air.ring(f,960,610,40+500*ease(T,569.72,570.5),(150,220,255),9,max(0,1-x),.55)
    if T<560.2: pp.pop(f,tx('THE *HONEST* PART'),960,470,180,T,557.05,559.7,'swing',rot=1.1*np.sin(T*1.7))
    if 568.0<T<570.3: pp.pop(f,tx('ALMOST *4 MILLION*'),960,215,170,T,568.22,570.0,'pop',rot=.8*np.sin(T*1.6))
    f=shake(f,.35*hit(T,569.74),t); colour.grade(f,'sepia'); air.vignette(f,.7); air.film_dust(f,t,.35); return f
# ------------------------------------------------------------------ 2 : job, money, years, recap (today)
RV=[path_at([B.Pw(*q) for q in l]) for l in([(-80,40.44),(-82,38.6),(-84.5,39.1),(-86,38),(-88,37.5),(-89.2,37)],[(-93.2,45),(-91.2,43.5),(-91,41),(-90.2,38.7),(-89.2,37),(-90,35.1),(-91.1,33.5),(-91.4,31.5),(-90.1,29.9),(-89.3,29.2)],[(-111,47.5),(-104,48),(-100.5,46),(-98,43),(-96,41),(-94.6,39.1),(-90.2,38.7)])]
BOAT=path_at([B.Pw(*q) for q in[(-80,40.44),(-82,38.6),(-84.5,39.1),(-86,38),(-88,37.5),(-89.2,37),(-90,35.1),(-91.1,33.5),(-91.4,31.5),(-90.1,29.9),(-89.3,29.2)]])
SHIELD=np.array([B.Pw(*q) for q in[(-64,58.5),(-62,53),(-66,50),(-72,47.3),(-76,45),(-81,46),(-85,47.5),(-90,48),(-95.5,49.5),(-98,53),(-106,57),(-115,62),(-117,66),(-108,67.5),(-96,67),(-94,60),(-92,57),(-85,55.3),(-82,53),(-79,51.5),(-78.5,55),(-77,58),(-78,62),(-72,61.5),(-68,59)]])
def hus(T): return (300+330*ease(T,570.9,571.4)*(1-ease(T,572.7,573.1))+520*spring(T,582.2,1.3,5.))*(1-ease(T,584.95,585.75)) if T<586 else 360*ease(T,593.05,593.75)
def hca(T): return (60+330*ease(T,577.5,578.2)*(1-ease(T,580.4,581.2)))*(1-ease(T,584.55,585.1)) if T<586 else 60*ease(T,592.95,593.4)
def today(T):
    c=A2.at(T); t=T-O; hu,hc=hus(T),hca(T); river=ease(T,585.5,585.9)*(1-ease(T,587.6,588.)); f=base_today(c,T,hu,hc); imp=0.
    if river>0:
        for i,(fn,Ln) in enumerate(RV):
            q=fn(np.linspace(0,Ln,90)); x,y,_=c.project(q[:,0],q[:,1]); air.glow_path(f,np.stack([x,y],1),(255,232,120),(11,18,11)[i],river,False,ease(T,585.7+.1*i,586.75+.35*(i==1)),t)
    if 587.75<T<589.4:
        a=ease(T,587.8,588.1)*(1-ease(T,589.1,589.4)); x,y,_=c.project(SHIELD[:,0],SHIELD[:,1]); m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.round(np.clip(np.stack([x,y],1),-6000,8000)*16).astype(np.int32)],255,cv2.LINE_AA,4); m=cv2.multiply(cv2.resize(cv2.GaussianBlur(cv2.resize(m,(W//4,H//4)),(0,0),9),(W,H)),landmask(c),scale=a*.92/255)
        g=cv2.cvtColor(colour.ground(c,'today'),6); g=cv2.convertScaleAbs(g,alpha=1.35,beta=18); g=cv2.merge([cv2.convertScaleAbs(g,alpha=k) for k in(1.05,1.,.96)]); M=cv2.merge([m]*3); f=cv2.add(cv2.multiply(f,255-M,scale=1/255.),cv2.multiply(g,M,scale=1/255.))
    air.clouds(f,c,t,.33,3,part='cloud',edge=.55); f=rig.mblur(f,A2.at,T,9)
    # --- a prize or a job
    if 570.6<T<573.95:
        x,y,_=pt(c,(-60,1480),hu); air.rays(f,x,y-150,t,air.GOLD,.6*ease(T,570.9,571.2)*(1-ease(T,571.8,572.1)),r=900,inner=60)
        if T<572.7:
            k=max(0,T-571.95); blob(f,x,y,130*(1-min(1,k*3)),26,.4); pp.pop(f,ic('Trophy'),x+700*k+500*k*k,y-140-260*k+1500*k*k,330,T,570.95,None,'drop',rot=520*k+3*np.sin(T*3)); imp=max(imp,.6*hit(T,571.15))
        g=ease(T,572.62,572.86); e=hit(T,572.86,6); char(f,'usa',x-30,y-120+46*g,205,T,[(500,'proud'),(572.75,'shocked'),(573.25,'sad')],572.05,573.65,look=(0,-.8) if T<572.9 else (0,.5))
        if T>572.45: pp.blit if 0 else sprite(f,ic('Globe showing americas'),x-30,mix(-260,y-355+46*g+10*e*np.sin((T-572.86)*30),g*g),340,rot=6*np.sin(T*2.2)+(T-572.4)*7,a=1-ease(T,573.6,573.85)); imp=max(imp,.8*hit(T,572.86)); air.dust(f,x,y+10,572.86,T,1.,seed=3)
        if T>572.7: pp.pop(f,tx('IT\'S A *JOB*'),1500,220,175,T,572.92,573.75,'swing',rot=2+1.2*np.sin(T*2))
    # --- money / years
    if 573.7<T<577.9:
        x,y,_=pt(c,(150,1150),hu); o=1-ease(T,577.4,577.7); s=max(.02,o); (blob(f,x,y,120*o,28,.4) if T>575.1 else None)
        pp.draw_coin_tower(f,x,y+14,13,185*s,T,575.05,.055,a=min(1,o*2)); char(f,'usa',x-330,y-90,195,T,[(500,'confident'),(575.4,'proud')],573.95,577.4,look=(.8,-.2))
        x,y,_=pt(c,(-250,-650),hc)
        if T>576.5: blob(f,x,y,110*o,26,.4); pp.draw_coin_tower(f,x,y+14,8,170*s,T,576.5,.05,a=min(1,o*2))
    if 576.3<T<581.1:
        x,y,_=pt(c,(-900,-400),hc); char(f,'canada',x,y-70,205,T,[(500,'curious'),(577.9,'proud'),(579.3,'wave')],576.35,580.75,look=(.7,0))
        x,y,_=pt(c,(-90,-360),hc)
        if T>578.0:
            s=1-ease(T,580.7,580.95); blob(f,x,y,150*s,30,.4*s); pp.pop(f,ic('Birthday cake'),x,y-120,310,T,578.12,580.75,'drop',rot=1.5*np.sin(T*2.4))
            for i in range(9):
                q=((T-578.6)*.55+i*.137)%1
                if T>578.6+i*.12: sprite(f,ic('Red heart'),x+(i-4)*62+24*np.sin(T*2+i*2),y-230-300*q,58+14*(i%3),rot=12*np.sin(T*3+i),a=np.sin(np.pi*q)*s)
        pp.pop(f,tx('*+3* YEARS'),1440,850,190,T,579.32,580.75,'swing',rot=2+1.3*np.sin(T*2.1))
    # --- the question again
    if 581.2<T<585.6:
        x,y,_=pt(c,(-60,1050),hu); q=ease(T,582.0,582.5)*(1-ease(T,584.8,585.3)); air.rays(f,x,y-60,t,air.GOLD,.6*q,15,1500,60)
        char(f,'usa',330,770,205,T,[(500,'marching'),(582.4,'proud')],581.35,585.1,look=(.3,-.2)); pp.pop(f,tx('SUPERPOWER','word',150),1040,y+30,175,T,582.78,585.0,'drop',rot=-2+1.2*np.sin(T*2)); imp=max(imp,.7*hit(T,582.98))
        x,y,_=pt(c,(-420,-1150),hc); char(f,'canada',x,y,190,T,[(500,'curious'),(584.7,'sad')],583.5,585.25,look=(0,.6)); 
        if T>584.5: pp.pop(f,B.qp(),x+290,y-20,165,T,584.72,585.3,'spin',rot=7*np.sin(T*3))
    # --- river / rock
    if 585.9<T<587.8:
        s=ease(T,585.95,587.55)*BOAT[1]; p=BOAT[0](s); x,y,_=pt(c,p); sprite(f,ic('Sailboat'),x,y-6*abs(np.sin(T*5)),190*outback(T,585.95,.3)*(1-ease(T,587.5,587.7))+1,rot=6*np.sin(T*4),anchor=(.5,.86)); pp.pop(f,tx('*THE RIVER*'),400,200,180,T,586.5,587.65,'slide',rot=-2+1.2*np.sin(T*2))
    if 587.8<T<589.4:
        for i,(lo,la,h) in enumerate(((-94,53.5,250),(-86,50.2,220),(-73.5,51,270),(-103,59,210)  ,)):
            x,y,_=pt(c,B.Pw(lo,la)); t0=588.02+i*.11; s=1-ease(T,589.05+i*.02,589.25+i*.02); blob(f,x,y,h*.5*(T>t0+.15)*s+1,h*.12+1,.45); pp.pop(f,ic('Rock'),x,y-h*.32,h,T,t0,589.08+i*.02,'drop',rot=(-8,5,0,9)[i]); air.dust(f,x,y,t0+.2,T,.5,seed=i); imp=max(imp,.4*hit(T,t0+.2))
        pp.pop(f,lab('THE ROCK',90,1),1510,200,130,T,588.42,589.15,'slide',rot=2)
    # --- crowds / back door
    if 589.2<T<591.3:
        R=np.random.default_rng(5); Q=[]
        for i in range(17): x,y,_=pt(c,(180+230*(i%6)+R.uniform(-60,60)+110*(i//6%2),620+330*(i//6)+R.uniform(-50,50)),hus(T)); Q.append((y,x,i))
        for y,x,i in sorted(Q):
            t0=589.35+.055*((i*5)%17); s=outback(T,t0,.3)*(1-ease(T,590.85+.015*i,591.05+.015*i))
            if s>.03 and 60<x<W-60 and y<1010: blob(f,x,y,48*s,12*s,.4); pp.draw_civilian(f,i%9,x,y-34*np.sin(np.pi*clamp((T-t0)/.3)),178,t+i*.7,scale=s,flip=i%2==1)
        pp.pop(f,tx('*THE CROWDS*'),440,900,170,T,590.15,590.95,'slide',rot=-2)
    if 591.0<T<593.0:
        o=1-ease(T,592.75,592.95); x,y,k=pt(c,DOOR); s=outback(T,591.12,.3)*o
        if s>.03: blob(f,x,y,190*s,34*s,.45); pp.draw_door(f,x,y,440*s,.85*ease(T,591.3,591.75),t)
        for i in range(5):
            q=(T-591.5-i*.15)/1.15
            if 0<q<1.05: px,py=x+(-330,190,-110,400,60)[i]*q,y+6+(250,330,300,240,350)[i]*q; h=130+85*min(1,q*2); a=min(1,q*6)*o; blob(f,px,py,h*.26,h*.07,.4*a); pp.draw_civilian(f,(0,6,2,5,4)[i],px,py-14*abs(np.sin(T*7+i)),h,t,a=a,rot=3*np.sin(T*7+i)); sprite(f,ic('Luggage'),px+h*.36,py-h*.12-10*abs(np.sin(T*7+i)),h*.44,a=a)
        pp.pop(f,lab('THE BACK DOOR',90,1),440,870,130,T,591.75,592.75,'slide',rot=-2)
    # --- keys
    if 592.9<T<597.6:
        x,y,_=pt(c,(-100,1000),hu); char(f,'usa',x,y-20,215,T,[(500,'curious'),(593.75,'proud')],593.0,None,look=(.5,-.8) if T<593.7 else (0,0))
        k=ease(T,593.2,593.78); kx,ky=float(x+mix(700,265,k)),float(y-90-mix(700,60,k)-200*np.sin(np.pi*k))
        if T>593.15:
            if T>593.75: air.rays(f,kx,ky,t,air.GOLD,.5*ease(T,593.75,594.),r=420,inner=40); air.sparks(f,kx,ky,593.76,T,.8,seed=4)
            for i,r in enumerate((-34,0,34)): sprite(f,ic('Old key'),kx,ky,215*min(1,k*3+.1),rot=r+mix(500,0,k)+9*np.sin(T*3+i*.8),anchor=(.72,.28))
        pp.pop(f,tx('*150* YEARS EARLIER'),1440,125,135,T,594.98,None,'swing',rot=1.6+1.2*np.sin(T*2)); 
        if T>595.3: x,y,_=pt(c,(-800,-330),hc); char(f,'canada',x,y,195,T,[(500,'bored')],595.35,None,look=(.6,.6)); pp.pop(f,ic('Locked'),x+260,y,185,T,595.6,None,'spin',rot=5*np.sin(T*2.6)); 
    f=shake(f,imp,t); colour.grade(f,'today'); air.vignette(f,.5); return f
# ------------------------------------------------------------------ 3 : the door
def ending(T):
    c=A3.at(T); t=T-O; w=clamp((T-604.15)/.75)
    def ground(st):
        if st=='sepia': f=B.old_map(c,t)
        else: f=np.array(colour.ground(c,'today')); colour.tint(f,c,'usa_lower48',USA,.90,.75,.9); colour.tint(f,c,'canada',RED,.90,.75,.9)
        return f
    f=ground('sepia') if w<1 else ground('today')
    if 0<w<1: x,y,_=pt(c,DOOR); f=air.map_wipe(f,ground('today'),w,origin=(960,600))
    air.clouds(f,c,t,.28,5,part='shadow',shadow=.3); air.clouds(f,c,t,.28,5,part='cloud',edge=.7); f=rig.mblur(f,A3.at,T); imp=0.
    op=.12+.42*ease(T,597.9,598.9)+.10*ease(T,609.4,610.6); C,_=B.door(f,c,t,500-O,op,360.); hh=360*pt(c,DOOR)[2]; C=(C[0]+hh*.17*(1-op),C[1])
    # Canada comes to the door, looks in, and stays outside
    x,y,k=pt(c,DOOR); g=ease(T,600.55,601.2)-ease(T,601.75,602.4)
    if 599.7<T<604.3: air.ring if 0 else None; char(f,'canada',x+mix(620,330,g),y-mix(150,165,g),215,T,[(500,'curious'),(601.7,'bored'),(602.5,'proud')],599.85,603.95,look=(-.9,0) if T<601.9 else (.4,-.2))
    if 598.7<T<600.4: 
        k_=ease(T,600.05,600.35); (air.dust(f,370,315,599.05,T,.6,seed=2) if T>599.05 else None); imp=max(imp,pp.year_reel(f,1777,T,599.05,370,200-440*k_*k_,220,roll=.75))
    # two different dreams
    if 604.5<T<609.7:
        o=ease(T,609.1,609.55); ux,uy=430-800*o*o,700; char(f,'usa',ux,uy,235,T,[(500,'confident'),(605.7,'proud')],604.6,None,look=(.2,-.7))
        if T>605.3:
            s=outback(T,605.4,.4); air.rays(f,ux,uy-300,t,air.GOLD,.45*min(1,s)*(1-o),r=480,inner=70); sprite(f,ic('Globe showing americas'),ux+8*np.sin(T*2),uy-262+10*np.sin(T*2.7),270*s,rot=8*np.sin(T*1.8)); pp.pop(f,pp.img('crown'),ux+8*np.sin(T*2),uy-420+10*np.sin(T*2.7),150,T,606.15,None,'drop',rot=5*np.sin(T*1.8))
        cx,cy=1500+800*o*o,680
        if T>607.4:
            for i in range(10):
                q=(T-607.45-i*.13)/1.6
                if 0<q<1: sprite(f,ic('Maple leaf'),cx-330+i*72+40*np.sin(q*7+i),cy-420+560*q,84+14*(i%3),rot=200*q*(1 if i%2 else -1)+i*40,a=min(1,q*8)*min(1,(1-q)*4)*(1-o))
        char(f,'canada',cx,cy,235,T,[(500,'curious'),(607.4,'proud'),(608.3,'wave')],606.85,None,look=(-.5,-.2) if T<607.5 else (0,0))
    f=shake(f,imp,t); q=ease(T,597.9,599.)
    B.motes(f,C[0],C[1]+50,t,.7*q+.3*ease(T,609.5,610.5),90,900+200*ease(T,610,613),3)
    air.light_bloom(f,C[0],C[1],.34*q-.10*ease(T,604.2,605.)+.34*ease(T,609.6,611.5)+.22*ease(T,611.8,613.8),.36+.14*ease(T,609.6,611.)+.22*ease(T,611.5,613.9),t)
    if w<.5: colour.grade(f,'sepia')
    else: colour.grade(f,'today')
    air.vignette(f,.55); return f
def render(T):
    if T<570.0: return honest(T)
    if T<570.62: return air.map_wipe(honest(T),today(T),clamp((T-570.0)/.6))
    if T<597.15: return today(T)
    if T<597.75: return air.map_wipe(today(T),ending(T),clamp((T-597.15)/.58),angle=166)
    return ending(T)

WHOOSH=[(557.2,1.4,.45,0,0),(560.6,1.5,.35,-.3,.2),(562.6,1.3,.35,.2,-.2),(564.5,1.1,.35,0,0),(565.97,1.6,.5,-.2,.3),(568.,1.4,.3,0,.2),(570.3,1.2,.65,-.7,.7),(571.8,1.,.4,0,0),(572.83,.9,.45,0,0),(573.9,1.1,.4,.2,-.2),(575.1,1.1,.4,-.2,.2),(576.25,1.2,.6,0,0),(577.45,1.2,.55,.2,-.4),(579.,1.2,.35,-.2,.2),(580.3,1.5,.7,0,0),(582.,1.4,.5,-.5,.4),(583.5,1.2,.4,.5,-.4),(584.5,1.,.4,0,0),
 (585.6,.9,.7,-.4,.6),(586.4,1.,.5,.5,-.3),(587.,1.,.5,.2,-.2),(587.8,1.,.8,-.1,.1),(589.45,1.,.6,-.1,.2),(591.35,.9,.7,-.3,.5),(593.1,1.1,.75,.6,-.5),(594.4,1.2,.35,0,0),(595.4,1.2,.5,0,0),(597.4,1.3,.7,.7,-.4),(598.45,1.2,.6,0,.2),(599.7,1.2,.3,0,0),(600.95,1.3,.4,.2,-.1),(602.4,1.4,.35,0,0),(603.8,1.4,.45,0,-.2),(605.2,1.3,.4,.2,-.4),(606.7,1.5,.5,-.6,.6),(608.4,1.4,.4,.4,-.1),(609.85,1.4,.55,0,0),(611.4,1.7,.55,0,0),(612.8,1.8,.7,0,0)]
SFX=[('pop-medium-in',557.05,-24,0,None)]+[('fire',559.95,-27,0,2.2)]+[('pop-small-bubble',559.8+.27*i,-28,-.5+.25*i,None) for i in range(5)]+[('foley-paper-slide',562.6,-25,0,None),('mechanical-latch-heavy',565.95,-23,-.4,None),('mechanical-latch-heavy',566.45,-24,.3,None),('shimmer-long-soft',567.0,-26,0,None),('pop-small-in',568.22,-26,0,None),('cinematic-metal-big',569.72,-22,0,1.6),('shimmer-medium-soft',569.8,-23,0,None),
 ('impact-medium-soft',571.13,-20,0,None),('notification-success-sparkle',571.18,-27,0,None),('foley-wood-slide',571.95,-24,.3,None),('impact-medium-firm',572.86,-18,0,None),('pop-medium-in',572.92,-24,.5,None)]+[('money-coin-stack',575.05+.11*i,-26,.1,.3) for i in range(6)]+[('money-coin-stack',576.5+.12*i,-27,-.1,.3) for i in range(4)]+[('impact-light-soft',578.3,-21,0,None),('pop-small-bubble',578.7,-26,.1,None),('pop-small-bubble',579.0,-26,-.1,None),('data-number-land',579.32,-21,.4,None),
 ('transform-grow',582.2,-23,0,None),('sting-bold-short',582.95,-23,0,None),('pop-small-in',583.52,-24,0,None),('notification-failure-minor',584.74,-26,.2,None),('waves',585.9,-23,0,1.8),('foley-card-slide',586.5,-23,-.5,None)]+[('impact-light-firm',588.2+.11*i,-22-i%2,(-.3,0,.4,-.6)[i],None) for i in range(4)]+[('foley-card-slide',588.42,-24,.5,None)]+[('pop-small-in',589.36+.13*i,-26,-.5+.14*i,None) for i in range(7)]+[('foley-card-slide',590.15,-24,-.5,None),
 ('foley-wood-touch',591.2,-20,.1,None),('door',591.3,-22,.1,1.1),('foley-card-slide',591.75,-24,-.4,None)]+[('foley-fabric-touch',591.7+.17*i,-26,.1,None) for i in range(6)]+[('money-coin-spin',593.2,-27,.3,.6),('mechanical-lock-light',593.77,-20,.1,None),('shimmer-short-soft',593.8,-24,.1,None),('pop-medium-in',594.98,-23,.4,None),('mechanical-lock-heavy',595.66,-22,-.1,None),
 ('door',598.0,-21,0,1.5),('shimmer-long-soft',598.3,-24,0,None),('mechanical-ratchet-light',598.45,-26,-.5,.5),('impact-light-soft',599.05,-20,-.5,None),('pop-small-in',599.88,-24,.3,None),('foley-fabric-slide',600.7,-25,.2,None),('foley-fabric-slide',601.85,-25,.3,None),('shimmer-medium-soft',604.2,-24,0,None),('pop-medium-in',604.62,-24,-.5,None),('pop-medium-in',605.42,-24,-.5,None),('impact-light-soft',606.35,-22,-.5,None),('pop-medium-in',606.88,-24,.5,None),('foley-paper-slide',607.5,-26,.5,None),('door',609.6,-24,0,1.2),('shimmer-long-soft',611.0,-23,0,None)]
