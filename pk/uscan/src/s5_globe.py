"""Section 5, second half (428.6-461.72): world wars, factories, New Hampshire 1944, the dollar as sun, money and bases, what a superpower is."""
import numpy as np,cv2
from functools import lru_cache
from core import *
import colour,globe as G,air,people as pp,film_b as fb,art_s5 as A
from film_b import FC,mix,hit,blob,shake,tx,lab,pt
USA,RED=colour.USA,colour.CANADA; DC=(-77.,38.9); NH=(-71.4,44.3); GREEN=(96,190,70)
win=lambda t,a,b,c,d:ease(t,a,b)*(1-ease(t,c,d))
def puff(f,x,y,t0,t,s=1.,seed=0):
    if t0<t<t0+.95: air.dust(f,x,y,t0,t,s,seed=seed)
def spk(f,x,y,t0,t,s=1.,col=air.GOLD,seed=0):
    if t0<t<t0+.75: air.sparks(f,x,y,t0,t,s,col,seed=seed)
def year(f,v,t,t0,t1,x=350,y=190,size=215): k=ease(t,t1,t1+.35); return pp.year_reel(f,v,t,t0,x,y-430*k*k,size,roll=.7) if t0-.75<t<t1+.35 else 0.
# ------------------------------------------------------------------ globe 1: 428.6-444.2
T1=G.GTrack([(428.4,-75,42,.95,4,0),(429.3,-38,45,.80,8,-3),(430.35,12,47,.42,20,2),(431.05,72,42,.52,14,-3),(431.55,118,32,.46,16,3),(432.1,182,36,.62,10,-2),(432.65,-108,41,.42,16,0),(433.6,-98,40,.30,28,3),(434.8,-84,40,.24,36,-2.5),(435.7,-76,42,.34,26,1),(436.7,-50,46,.62,12,3),(437.9,-20,48,.58,12,-2),(438.8,-62,46,.30,26,1),(439.8,-70.5,44.6,.10,44,-2),(440.7,-71.2,44.4,.062,50,1),(442.0,-71.6,44.35,.050,52,-1.5),(443.2,-71.4,44.3,.044,50,1),(444.3,-71.4,44.3,.030,46,3)],soft=.10)
EU=[(2.4,48.9,.0),(13.4,52.5,.10),(21,52.2,.16),(-0.5,51.6,.22),(30.5,50.4,.3),(44.5,48.7,.36),(12.5,41.9,.26),(24,38,.42),(30,59.5,.4),(5.5,50.5,.14)]
AS=[(116.4,39.9,.0),(121.4,31.2,.08),(139.7,35.7,.24),(132.4,34.4,.30),(121,14.6,.34),(103.8,1.5,.40),(106.8,15.,.3),(113,23,.16),(96,20,.36),(107,30,.12)]
FA=[(-82.6,43.4),(-90.5,43.6),(-75.6,41.6),(-88.,37.6),(-117.4,35.2),(-120.5,46.6),(-98.3,31.6),(-81.4,34.4),(-106,40.6),(-98.4,38.6)]
def wartone(f,k):
    """the world goes dark and dusky, k 0..1"""
    if k<=.01: return
    q=.45*k; w=np.array([[.20,.50,.30]]); cv2.transform(f,((np.eye(3)*(1-q)+np.repeat(w,3,0)*q)*np.array([[1-.42*k],[1-.50*k],[1-.34*k]])).astype(np.float32),dst=f)
def fires(f,cam,t,L,t0,a,s=1.):
    if a<=0: return
    x,y,v,k=G.project(cam,np.array([p[0] for p in L]),np.array([p[1] for p in L])); o=np.argsort(y)
    for i in o:
        d=t0+L[i][2]*1.6
        if not v[i] or t<d or not(-80<x[i]<W+80 and -60<y[i]<H+120): continue
        g=outback(t,d,.3)*a; h=s*(118+34*((i*37)%10)/10)*(.95+.05*np.sin(t*9+i)); 
        if g>.05: air.draw_flame(f,float(x[i]),float(y[i])+8,h*g+1,t,int(i),min(1,g))
        if t<d+.7 and i%3==0: air.ring(f,float(x[i]),float(y[i]),20+230*(t-d),(90,170,255),8,max(0,1-(t-d)/.6),.6)
def smoke(f,cam,t,L,t0,a):
    x,y,v,k=G.project(cam,np.array([p[0] for p in L]),np.array([p[1] for p in L]))
    for i in range(0,len(L),3):
        if v[i] and t>t0+L[i][2]*1.6 and a>.05 and 0<x[i]<W and 0<y[i]<H+60: air.smoke_plume(f,float(x[i]),float(y[i])-40,230,t,a*.55*ease(t,t0+L[i][2],t0+L[i][2]+.8),wind=.4,seed=i,n=11,fire_lit=.4)
def factories(f,cam,t,a):
    x,y,v,k=G.project(cam,np.array([p[0] for p in FA]),np.array([p[1] for p in FA]))
    for i in np.argsort(y):
        s=outback(t,432.5+.17*((i*7)%10),.3)*a
        if s<.03 or not v[i] or not(-150<x[i]<W+150 and 0<y[i]<H+160): continue
        X,Y=float(x[i]),float(y[i]); h=clamp(640*k[i],170,240)*s; b=1+.05*np.sin(t*9+i*1.9); pp.glow(f,X,Y-h*.3,h*1.1,(40,150,255),.35*s*(.8+.2*np.sin(t*7+i)))
        for j in range(4):
            z=(t*(.8+.05*i)+j/4+i*.13)%1
            for dx in(-.31,-.09): r=h*(.09+.26*z); cx,cy=X+h*dx+h*.5*z*z,Y-h*.93-h*.72*z; blobl(f,cx,cy,r,.8*(1-z)*min(1,z*6)*min(1,s))
        sprite(f,A.get('e:Factory'),X,Y,h,squash=b,anchor=(.5,.95))
        if i%2==0: sprite(f,A.get('e:Gear'),X+h*.55,Y-h*.12,h*.46,rot=t*130*(1 if i%4 else -1))
def blobl(f,x,y,r,a):
    X0,Y0,X1,Y1=max(0,int(x-r)),max(0,int(y-r)),min(W,int(x+r)),min(H,int(y+r))
    if X1<=X0 or Y1<=Y0: return
    yy,xx=np.ogrid[Y0:Y1,X0:X1]; m=(np.clip(1-((xx-x)**2+(yy-y)**2)/r**2,0,1)**1.3)[...,None]*a; d=f[Y0:Y1,X0:X1]; l=np.clip(1-((xx-x)/r+(yy-y)/r)*.18-.12,0,1)[...,None]; d[:]=(d*(1-m)+np.array([236,240,246])*l*m).astype(np.uint8)
FLAGS=['GB','SU','CN','FR','IN','CA','AU','BR','MX','NL','BE','NO','PL','CZ','GR','YU','EG','ET','ZA','NZ','IR','IQ','PH','CU','CL','PE','CO','VE','EC','BO','PY','UY','CR','PA','NI','HN','GT','SV','DO','HT','IS','LU','LR','US']
@lru_cache(1)
def topw():
    """table top texture, square, warped to the ellipse: walnut, brass inlay, green felt"""
    n=900; yy,xx=np.mgrid[0:n,0:n].astype(np.float32); r=np.hypot(xx-n/2,yy-n/2)/(n/2); g=A.noise(n,n,((2,.3),(9,.5),(60,1)),5); wd=np.array([42,78,132],np.float32)*(1+.10*np.sin(xx*.05+g*1.6)+.05*g)[...,None]; ft=np.array([74,104,38],np.float32)*(1+.05*g)[...,None]; m=np.clip((.70-r)*60,0,1)[...,None]; b=(np.clip(1-abs(r-.72)*70,0,1)+np.clip(1-abs(r-.965)*50,0,1))[...,None]; c=wd*(1-m)+ft*m; c=c*(1-b)+np.array([90,196,240],np.float32)*b; c*=(1.12-.28*yy/n)[...,None]; a=np.clip((1-r)*n/2,0,1); return np.dstack([np.clip(c,0,255),a*255]).astype(np.uint8)
def table(f,t,cx,cy,rx,ry,s,rot,a=1.):
    """round table with the 44 flags of July 1944"""
    if s<.02: return
    rx,ry=rx*s,ry*s; im=topw(); n=im.shape[0]; c_,s_=np.cos(rot),np.sin(rot); M=np.array([[rx*c_,-rx*s_],[ry*s_,ry*c_]])/(n/2); o=np.array([cx,cy])-M@np.array([n/2,n/2])
    fb.blob(f,cx+30,cy+ry*.55,rx*1.12,ry*1.35,.5); d=max(8,ry*.20)
    for e,c in((d+7,(255,255,255)),(d,(22,40,74))): cv2.ellipse(f,(int(cx),int(cy+ (e if c[0]<99 else d*.5))),(int(rx+(6 if c[0]>99 else 0)),int(ry+(d*.5+6 if c[0]>99 else 0))),0,0,360,c,-1,cv2.LINE_AA)
    pm=im.astype(np.float32); pm[...,:3]*=pm[...,3:]/255; q=cv2.warpAffine(pm,np.hstack([M,o[:,None]]),(W,H),flags=cv2.INTER_AREA); y0,y1=max(0,int(cy-ry-3)),min(H,int(cy+ry+4)); f[y0:y1]=np.clip(f[y0:y1]*(1-q[y0:y1,:,3:]/255)+q[y0:y1,:,:3],0,255)
def flags44(f,t,cx,cy,rx,ry,s,rot,front):
    for i in sorted(range(44),key=lambda i:np.sin(i*2*np.pi/44+rot)):
        an=i*2*np.pi/44+rot; sy=np.sin(an)
        if (sy>0)!=front: continue
        t0=438.98+.032*((i*17)%44); z=outback(t,t0,.32)
        if z<=.02: continue
        q=1-min(1,(t-t0)/.32); h=(112+34*sy)*z*s; X,Y=cx+rx*.86*s*np.cos(an),cy+ry*.86*s*sy; sprite(f,A.get('f:'+FLAGS[i]),X,Y-420*q*q,h,rot=4*np.sin(t*3+i*1.3)+20*q,anchor=(.2,.93))
def scene1(t):
    cam=T1.at(t); f=G.draw(cam,'today'); w=win(t,428.9,429.7,432.3,433.1)+.55*win(t,436.6,437.4,438.4,439.2); a=1.
    na=ease(t,431.9,432.5); G.tint(f,cam,'USA',USA,.75*max(na,.35)*(1-.45*ease(t,439.2,440)),.8); G.tint(f,cam,'CAN',RED,.62*max(na,.35)*(1-.45*ease(t,439.2,440)),.6); wartone(f,min(1,w)*.85); imp=0.
    if t<433: fe=1-ease(t,432.3,432.8); smoke(f,cam,t,EU,430.1,fe); smoke(f,cam,t,AS,430.95,fe); fires(f,cam,t,EU,430.05,fe,1.15); fires(f,cam,t,AS,430.9,fe,1.1); air.embers(f,t,.8*win(t,430.1,430.6,432.0,432.5),90)
    if t<432.4: pp.pop(f,tx('TWO *WORLD WARS*'),960,150,150,t,429.45,431.95,'drop',rot=-1.5+1.2*np.sin(t*2)); imp=max(imp,hit(t,430.12)*.5,hit(t,431.0)*.4)
    if 436.4<t<439: fires(f,cam,t,EU,436.5,1-ease(t,438.4,438.8),.8)
    if 432.3<t<436.8:
        factories(f,cam,t,1-ease(t,435.6,436.1)); pp.pop(f,tx('FACTORIES *RUNNING*'),960,905,150,t,434.15,435.7,'swing',rot=-1.5+1.2*np.sin(t*2)); 
    imp=max(imp,year(f,1944,t,436.75,438.5)); puff(f,350,305,436.75,t,.6,4)
    if t>438.8:
        n=ease(t,443.35,444.0); cx,cy=960-1.5*np.sin(t),760+130*ease(t,442.0,443.6); zo=1+.16*ease(t,440.8,443.6)+.35*n; s=outback(t,438.85,.42)*zo; rot=.16*(t-439)+.5*ease(t,441.6,443.2); rx,ry=640,205+30*ease(t,441.4,443.4)
        x,y,_,k=G.project(cam,*NH); hs=outback(t,440.38,.36)
        if hs>.02: # the hotel falls behind the table
            q=1-clamp((t-440.38)/.22); hh=490*(1+.10*ease(t,440.8,443.0)); hy=575-40*ease(t,442,443.6); fb.blob(f,960,hy,hh*.95,40,.4); sprite(f,A.get('hotel'),960,hy-600*q*q,hh*min(1,hs)+1,squash=1+.07*hit(t,440.6,7)*np.cos((t-440.6)*26)*(t>440.6),anchor=(.5,.93)); puff(f,500,560,440.6,t,.9,2); puff(f,1420,560,440.6,t,.9,3); imp=max(imp,hit(t,440.6)*.7)
        flags44(f,t,cx,cy,rx,ry,s,rot,False) if 0 else None
        table(f,t,cx,cy,rx,ry,s,rot); flags44(f,t,cx,cy,rx,ry,s,rot,False)
        # money of the future: a blueprint coin drawn over the table
        g=ease(t,441.9,442.9)
        if g>0:
            r=150*(1+.9*n); X,Y=cx,cy-70-60*n; air.rays(f,float(X),float(Y),t,air.GOLD,.8*g,13,620,60); u=np.linspace(0,2*np.pi*g,90)
            if t<443.6:
                for rr,c,wd in((r,(255,236,170),7),(r*.78,(255,236,170),4)): air.glow_path(f,np.stack([X+rr*np.cos(u-1.57),Y+rr*np.sin(u-1.57)],1),c,wd,1-ease(t,443.0,443.5),closed=False)
            z=ease(t,442.55,443.25); dollar(f,X,Y,2*r*1.13,t,z,720*(1-z)); spk(f,X,Y,443.0,t,1.6,seed=5)
        flags44(f,t,cx,cy,rx,ry,s,rot,True)
        pp.pop(f,tx('*44* COUNTRIES'),960,150,160,t,439.0,440.2,'drop',rot=-1.5+1.2*np.sin(t*2)); pp.pop(f,lab('NEW HAMPSHIRE',70,2),400,120,112,t,441.1,443.2,'swing',rot=-3+1.5*np.sin(t*2)); pp.pop(f,tx('*NEW* MONEY'),1610,120,120,t,442.5,443.6,'slide',rot=2)
    f=shake(f,imp,t); colour.grade(f,'today'); air.vignette(f,.55); k=ease(t,443.75,444.12); return fb.white(f,k)
def dollar(f,x,y,h,t,a=1.,rot=0.):
    im=_dol(); wob=np.cos(np.radians(rot)); sprite(f,im,x,y,h,rot=4*np.sin(t*1.7),squash=1.,a=a) if abs(wob)>.99 else flat(f,im,x,y,h,max(.06,abs(wob)),a)
def flat(f,im,x,y,h,c,a): q=cv2.resize(im,(max(4,int(im.shape[1]*c)),im.shape[0]),interpolation=cv2.INTER_AREA); sprite(f,q,x,y,h,a=a)
@lru_cache(1)
def _dol(): return pp.img('coin')
# ------------------------------------------------------------------ 444.1-448.3 the dollar is the sun
@lru_cache(1)
def space():
    r=np.random.default_rng(8); h,w=1500,2700; im=np.zeros((h,w,3),np.float32); n=np.clip(A.noise(h,w,((300,1),(120,.5),(50,.25)),3)*.5+.35,0,1.6)[...,None]; m=np.clip(A.noise(h,w,((380,1),(150,.4)),9)*.5+.2,0,1.5)[...,None]
    im+=np.array([46,20,9])+n*np.array([54,26,14])+m*np.array([44,12,34])
    for _ in range(1500): x,y=r.integers(w),r.integers(h); s=r.pareto(2.6)+.5; c=np.array([255,235,215])*min(1,.25+s*.22); cv2.circle(im,(int(x)*4,int(y)*4),int(min(3.2,s*.75)*4),[float(v) for v in c],-1,cv2.LINE_AA,2)
    return np.clip(im+cv2.GaussianBlur(im,(0,0),4)*.25,0,255).astype(np.uint8)
def sky(dx,dy,rot,z=1.): M=cv2.getRotationMatrix2D((1350,750),rot,z); M[0,2]+=960-1350+dx; M[1,2]+=540-750+dy; return cv2.warpAffine(space(),M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
from rig import Track
T2=Track([(443.9,0,-80,620,20,0),(444.35,0,-60,1000,30,-6),(445.1,40,20,2500,58,5),(446.0,-160,80,2150,68,-4),(446.6,60,40,1700,60,2),(447.3,0,-40,1050,48,-3),(447.9,0,-60,1300,40,2),(448.5,0,-60,2600,34,3)],soft=.10,drift=.6)
PL=[('gbp',520,.95,.3,150),('frf',520,.95,3.5,140),('jpy',760,.62,1.7,150),('cad',760,.62,4.4,150),('inr',1010,.44,-.7,150),('kr',1010,.44,2.7,145),]
def scene2(t):
    cam=T2.at(t); an=(t-444)*9; f=np.array(sky(-60*(t-446),40*np.sin(t),cam_roll(t)*1.2+an*.25,1+.10*np.sin(t*.5))); imp=0.
    x,y,k=pt(cam,(0,0),70); air.rays(f,float(x),float(y),t,air.GOLD,1.,17,1500,60); pp.glow(f,x,y,900,(30,120,220),.55); pp.glow(f,x,y,460,(60,190,255),.7)
    for i,r in enumerate((520,760,1010)):
        g=ease(t,444.35+.22*i,445.1+.22*i); u=np.linspace(0,2*np.pi*g,150); X,Y,_=cam.project(r*np.cos(u+i),r*np.sin(u+i)); D=(cam.fw@(np.stack([r*np.cos(u+i),r*np.sin(u+i),0*u])-cam.pos[:,None])>60)
        P=np.stack([X,Y],1)[D]
        if g>.01 and len(P)>3: cv2.polylines(f,[np.round(P*16).astype(np.int32)],False,(150,116,70),9,cv2.LINE_AA,4); cv2.polylines(f,[np.round(P*16).astype(np.int32)],False,(255,226,170),3,cv2.LINE_AA,4)
    L=[(0,0.,x,y,k,-1)]
    for i,(n,r,w,ph,s) in enumerate(PL): a=ph+(t-444)*w*1.35; p=(r*np.cos(a),r*np.sin(a)); X,Y,K=pt(cam,p,40); L.append((p[1],0,X,Y,K,i))
    for yw,_,X,Y,K,i in sorted(L):
        if K<=0: continue
        if i<0:
            pu=1+.10*hit(t,446.3,3)+.14*hit(t,447.14,4); dollar(f,X,Y,330*K*pu*(1.05),t)
            if 446.2<t<447.9:
                for j,t0 in enumerate((446.3,447.14)):
                    q=(t-t0)/.8
                    if 0<q<1: air.ring(f,X,Y,170*K+700*q,(140,220,255),14,1-q)
        else:
            s=outback(t,444.6+.13*i,.34); n=PL[i][0]
            if s>.03 and -200<X<W+200 and -200<Y<H+200: pp.glow(f,X,Y,130*K,(200,160,90),.25*s); sprite(f,A.get('c_'+n),X,Y,PL[i][4]*K*s*1.1,rot=8*np.sin(t*2+i*2))
    if t<446.3: pp.pop(f,tx('*ONE* CURRENCY'),960,930,140,t,445.0,446.1,'swing',rot=-1.2+1.2*np.sin(t*2))
    pp.pop(f,pp_word(),960,905,170,t,447.08,447.95,'drop',rot=-2+1.3*np.sin(t*2)); spk(f,960,880,447.16,t,1.6,seed=9); imp=hit(t,447.16)*.8
    f=shake(f,imp,t); colour.grade(f,'today'); air.vignette(f,.6); return fb.white(f,(1-ease(t,444.12,444.6)))
def cam_roll(t): return float(T2.raw(t)[4])
@lru_cache(1)
def pp_word(): return pp.text('THE DOLLAR','word',150,'#ffd23a')
# ------------------------------------------------------------------ 448.1-455: billions and bases
T3=G.GTrack([(447.9,-92,34,1.25,4,2),(448.7,-70,42,.62,10,-2.5),(449.5,-42,48,.50,16,1.5),(450.4,0,48.5,.27,30,-2.5),(451.1,8,47.5,.22,34,1),(451.8,14,48,.50,16,2.5),(452.5,60,38,.80,6,-3),(453.2,122,28,.74,8,2.5),(453.9,190,26,.80,6,-2.5),(454.5,-110,32,.86,5,1.5),(455.3,-85,36,1.35,3,0)],soft=.10)
CI=[(-0.5,51.6,'GBR'),(2.4,48.9,'FRA'),(5.0,52.2,'NLD'),(8.5,50.5,'DEU'),(12.5,42.2,'ITA'),(10.5,60.,'NOR'),(15.5,47.6,'AUT')]
BA=[(9,49.5,1,0),(-2,53,1,.16),(-22,64.2,1,.1),(13,41.5,1,.3),(-6,37,0,.2),(35,38,1,.45),(50.5,26,1,.72),(45,29,0,.8),(72.4,-7.3,1,.9),(-51,76.5,0,.15),(127,37,1,1.35),(139,36,1,1.45),(128,26.5,0,1.42),(121,15,1,1.5),(101,14,0,1.3),(144.8,13.5,1,1.7),(-157.9,21.3,1,2.1),(-177,28,0,1.95),(-150,61.2,1,2.25),(-79.5,9,1,2.6),(-75,20,0,2.6),(-64,32,0,2.6),(166,-13,0,1.8),(-4,8,0,.3),(39,15,0,.6)]
def scene3(t):
    cam=T3.at(t); f=G.draw(cam,'today'); imp=0.; G.tint(f,cam,'USA',USA,.8,.9)
    if t<454: G.tint(f,cam,'CAN',RED,.6,.5)
    ar=[449.35+.10*i for i in range(7)]; a=1-ease(t,451.6,452.1)
    for i,(lo,la,c) in enumerate(CI):
        g=ease(t,ar[i]+.55,ar[i]+1.1)
        if g>0 and t<453: G.tint(f,cam,c,GREEN,.8*g*(1-ease(t,452,452.6)),.8*g*(1-ease(t,452,452.6)))
    if a>0:
        for i,(lo,la,c) in enumerate(CI):
            g=ease(t,ar[i]-.35,ar[i]+.65)
            if g>0: G.arc(f,cam,DC,(lo,la),g,(60,210,255),8,t,.24,a)
        for i,(lo,la,c) in enumerate(CI):
            for j in range(3):
                z=(t-ar[i]+.35-j*.42)/1.05
                if 0<z<1:
                    p=G.arc_point(DC,(lo,la),z*z*(3-2*z),.24); x,y,v,k=G.project(cam,*p)
                    if v: sprite(f,A.get(('e:Money bag','e:Dollar banknote')[(i+j)%2]),float(x),float(y),118*a*min(1,z*6,(1-z)*6),rot=16*np.sin(t*5+i+j))
    if 449.8<t<452.2:
        o=sorted(range(6),key=lambda i:-CI[i][1])
        for i in o:
            lo,la,c=CI[i]; x,y,v,k=G.project(cam,lo,la); s=outback(t,ar[i]+.72,.32)*(1-ease(t,451.5+.03*i,451.75+.03*i))
            if v and s>.02 and i!=2: h=clamp(330*float(k),160,225)*s; puff(f,float(x),float(y),ar[i]+.8,t,.35,i); sprite(f,A.get(('e:Building construction','e:Houses','e:Classical building','e:Factory','e:Classical building','e:Houses')[i]),float(x),float(y),h,rot=1.5*np.sin(t*3+i),anchor=(.5,.94))
    if t<451.6:
        x,y,v,k=G.project(cam,*DC); s=outback(t,448.35,.34)*(1-ease(t,449.75,450.0))
        if s>.02: FC('usa').draw(f,float(x),float(y)-60,210,t,[(-9,'proud'),(449.0,'point')],look=(.7,-.2),scale=s)
        pp.pop(f,tx('*BILLIONS* TO EUROPE'),960,905,150,t,449.42,451.4,'swing',rot=-1.5+1.2*np.sin(t*2))
    if t>451.4: # bases light up all around
        P=np.array([(b[0],b[1]) for b in BA]); x,y,v,k=G.project(cam,P[:,0],P[:,1]); e=1-ease(t,454.6,455.1)
        for i in range(1,len(BA),2):
            j=(i*7)%len(BA); t0=451.9+BA[i][3]*.95; g=ease(t,t0,t0+.5)*e
            if g>0 and v[i]: G.arc(f,cam,BA[i][:2],(BA[(i+1)%len(BA)][0],BA[(i+1)%len(BA)][1]),g,(255,200,90),4,t,.10,.75*e)
        for i in np.argsort(y):
            t0=451.75+BA[i][3]*.95; s=outback(t,t0,.3)*e
            if not v[i] or s<.03: continue
            X,Y=float(x[i]),float(y[i]); pp.glow(f,X,Y,110,(255,190,70),.8*s); z=(t*1.1+i*.37)%1; air.ring(f,X,Y,12+70*z,(255,214,120),5,(1-z)*min(1,s),.75)
            if BA[i][2]: h=138*s; sprite(f,A.get('base'),X,Y-abs(np.sin((t-t0)*9))*20*hit(t,t0+.2,5),h,anchor=(.5,.85))
        for j in range(3): # patrol planes around the limb
            u=t*(.9+.13*j)+j*2.1; r=1.13+.05*j; R=1070*.43/cam_d(t)*r; X,Y=960+R*np.cos(u),540+R*.96*np.sin(u); s=win(t,452.2,452.6,454.5,454.9)
            if s>.02 and np.sin(u*1.)>-2: sprite(f,A.get('e:Airplane'),X,Y,120*s,rot=np.degrees(u)+90+45,)
        pp.pop(f,tx('BASES *EVERYWHERE*'),960,905,150,t,452.6,454.35,'swing',rot=-1.5+1.2*np.sin(t*2))
    f=shake(f,imp,t); colour.grade(f,'today'); air.vignette(f,.55); return f
def cam_d(t): return float(np.interp(t,[452,452.5,453.2,453.9,454.5,455.3],[.6,.8,.74,.8,.86,1.35]))
# ------------------------------------------------------------------ 454.9-461.72: everybody plans around it
T4=Track([(454.6,0,-60,700,16,0),(455.2,0,-70,1150,38,-4),(456.0,60,-10,2050,60,4),(456.9,-60,-30,1750,54,-3),(457.7,120,20,1850,46,2.5),(458.6,0,20,2100,40,-2),(459.6,-120,40,2700,30,3),(460.6,80,20,2350,24,-3),(461.3,0,0,1800,34,1),(461.9,0,-20,1150,44,0)],soft=.12,drift=.8)
@lru_cache(12)
def _mini(q):
    """the turning globe as a cut-out ball (dist 1.5), one per degree"""
    g=G.draw(G.GCam(q*1.,22,1.5,0,8),'today'); r=int(918/2/1.5)+4; m=np.zeros((2*r+20,)*2,np.uint8); c=r+10; cv2.circle(m,(c*16,c*16),int((918/2/1.5-1)*16),255,-1,cv2.LINE_AA,4); return np.dstack([g[540-c:540+c,960-c:960+c],m])
WHO=['GB','FR','SU','CN','BR','IN','AU','MX','CA','EG','ZA','NO','BE','GR','PL','CL']
SL=[(-560,.0),(-380,.33),(-210,.62),(-70,.15),(70,.5),(210,.85),(380,.22),(560,.7)]
def stream(psi,n=90,R=330.):
    """flow line around a cylinder: far away it is straight, near the US it must bend"""
    x=np.linspace(-1900,1900,n); y=np.full(n,float(psi)); s=1 if psi>0 else -1; y=np.abs(y)+R*.9*np.exp(-(x/420)**2)
    for _ in range(18): r2=x*x+y*y; g=y*(1-R*R/r2)-abs(psi); d=1-R*R/r2+2*R*R*y*y/r2**2; y=np.maximum(y-g/np.maximum(d,.25),np.sqrt(np.maximum(0,(R*1.01)**2-x*x)))
    return x,y*s
@lru_cache(20)
def _stream(i): return stream(SL[i][0])
def scene4(t):
    cam=T4.at(t); f=np.array(sky(90*np.sin((t-455)*.5)-40*(t-458),50*np.cos(t*.6),float(T4.raw(t)[4])*1.4-(t-458)*2.2,1.04)); imp=0.; x,y,k=pt(cam,(0,0))
    # golden plaza and its light
    for r,c,wd in((300,(70,190,255),14),(255,(120,215,255),5)): air.ring_world(f,cam,0,0,r*outback(t,455.1,.5)+1,c,wd,.9)
    air.rays(f,float(x),float(y-120*k),t,air.GOLD,.9*ease(t,455.0,455.5),15,1200,80); pp.glow(f,x,y-120*k,620*k+100,(40,140,235),.5); L=[]
    # flow lines
    g=ease(t,458.6,460.0)
    if g>0:
        for i in range(len(SL)):
            X,Y=_stream(i); n=int(len(X)*ease(t,458.6+.08*i,460.0+.08*i)); 
            if n<4: continue
            sx,sy,_=cam.project(X[:n],Y[:n]); P=np.round(np.stack([sx,sy],1)*16).astype(np.int32); cv2.polylines(f,[P],False,(110,70,36),20,cv2.LINE_AA,4); off=int(t*26)%4; seg=[P[j:j+3] for j in range(off,n-3,4)]; cv2.polylines(f,seg,False,(255,232,170),7,cv2.LINE_AA,4)
            for j in range(2):
                q=((t-458.9)*.15+SL[i][1]*.5+j*.5)%1; t1=458.95+.07*((i*5+j*3)%16); wq=0; s=outback(t,t1,.3)*(1-ease(t,461.4,461.7)); m=q*(len(X)-1); a=int(m)
                if a<n-2 and s>.02: wx=mix(X[a],X[a+1],m-a); wy=mix(Y[a],Y[a+1],m-a); L.append((wy,'flag',wx,wy,WHO[(i*2+j)%16],s,i))
    # orbiting world
    an=-1.9+(t-454.9)*1.25; R=mix(20,570,ease(t,454.9,455.9))+490*ease(t,458.6,459.6); ga=1-ease(t,458.9,459.5); wx,wy=R*np.cos(an),R*np.sin(an)
    if ga>0: L.append((wy if t>455.25 else -900,'globe',wx,wy,None,ga,0)); air.ring_world(f,cam,0,0,max(5,R),(255,214,150),6,.8*ga)
    for i in range(4):
        a=an+1.1+i*1.2+.15*np.sin(i); r=R*(.80+.32*(i%2)); s=outback(t,456.55+.1*i,.3)*(1-ease(t,458.6,459.0)); 
        if s>.02: L.append((r*np.sin(a),'coinf',r*np.cos(a),r*np.sin(a),('gbp','frf','jpy','cad','kr')[i],s,i))
    L.append((0,'usa',0,0,None,1,0))
    for d,kind,wx,wy,n,s,i in sorted(L,key=lambda q:q[0]):
        X,Y,K=pt(cam,(wx,wy))
        if kind=='flag':
            if -100<X<W+100 and 0<Y<H+160: h=clamp(150*K,130,200)*s*(1-ease(t,460.2,460.4)*(780<Y<1080)*clamp((640-abs(X-960))/80)); h=max(h,1.); blob(f,X,Y,h*.35,h*.09,.3); sprite(f,A.get('f:'+n),X,Y-abs(np.sin(t*5+i*2))*9,h,rot=5*np.sin(t*4+i*1.7),anchor=(.2,.93))
        elif kind=='globe':
            h=mix(1500,330,ease(t,454.85,455.6))*max(.35,K)*s; e=ease(t,455.1,455.75); h=mix(728,h,e); X,Y=mix(960,X,e),mix(540+60*K,Y,e); q=int((((t-455.05)*62-88)%360)); im=_mini(q); pp.glow(f,X,Y-60*K,h*.75,(255,170,80),.5*s); sprite(f,im,X,Y-60*K,h,rot=10,a=min(1,s*1.5))
        elif kind=='coinf': sprite(f,A.get('c_'+n),X,Y-50*K-14*np.sin(t*3+i),130*max(.8,K)*s,rot=9*np.sin(t*2+i))
        else:
            hu=clamp(330*K,215,370); s0=outback(t,455.17,.32); b=22*hit(t,455.3,4)*np.sin((t-455.3)*20)*(t>455.3); blob(f,X,Y,hu*.65,hu*.14,.45); FC('usa').draw(f,X,Y-hu*.62+b,hu,t,[(-9,'proud'),(456.9,'curious'),(457.95,'confident'),(459.3,'proud')],look=(np.cos(an)*.8,-.2) if t<458.7 else (.3*np.sin(t*2),.1),scale=s0+.001,talk=False)
    if t<456.7: pp.pop(f,sup(),960,900,190,t,455.2,456.45,'drop',rot=-2+1.3*np.sin(t*2)); spk(f,960,880,455.36,t,1.9,seed=3); imp=max(imp,hit(t,455.36))
    # not just rich: the money bag gets kicked out
    if 457.0<t<459.2:
        o=clamp((t-458.3)/.5); X,Y=1490+1100*o*o,560-500*o+500*o*o; s=outback(t,457.3,.32); sprite(f,A.get('e:Money bag'),X,Y,400*s+1,rot=5*np.sin(t*3)+300*o,squash=1+.05*np.sin(t*8)); pp.pop(f,tx('JUST *RICH?*'),X,Y+262,120,t,457.4,458.25,'swing',rot=2)
        if t>457.75: pp.draw_stamp(f,pp.img('red_x'),X,Y,380,t,457.76,rot=300*o); spk(f,1490,560,457.9,t,1.2,(120,130,255),seed=5); imp=max(imp,hit(t,457.9)*.6)
    pp.pop(f,tx('PLAN *AROUND IT*'),960,925,150,t,460.42,461.75,'drop',rot=-1.5+1.2*np.sin(t*2)); imp=max(imp,hit(t,460.6)*.3)
    f=shake(f,imp,t); colour.grade(f,'today'); air.vignette(f,.6); return f
@lru_cache(1)
def sup(): return pp.text('SUPERPOWER','word',150,'#ffd23a')
def render(T):
    if T<444.12: return scene1(T)
    if T<448.05: return scene2(T)
    if T<448.45: # dive through the coin back to the planet
        p=(T-448.05)/.4; a=scene2(T) if p<.98 else None; b=scene3(T); m=np.zeros((H,W),np.uint8); r=int(1250*ease(p,0,1)**1.3); cv2.circle(m,(960,540),r,255,-1,cv2.LINE_AA); m=cv2.merge([m]*3); f=np.where(m>127,b,a if a is not None else b); air.ring(f,960,540,r,(120,215,255),22,1-.6*p); return f
    if T<454.95: return scene3(T)
    if T<455.25: p=(T-454.95)/.3; p=p*p*(3-2*p); return cv2.addWeighted(scene3(T),1-p,scene4(T),p,0)
    return scene4(T)
