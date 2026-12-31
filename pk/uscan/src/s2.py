"""Section s2, 139.0-213.0 s: the Canadian Shield, the rivers, highway vs wall, PEOPLE."""
import numpy as np,cv2
from functools import lru_cache
from core import *
import rig,colour,clay,air,people as pp,art_s2 as A,film_b as fb
from film_b import FC,hit,mix,pt,blob,shake,pin,night,tx,lab
RED,RED_S,USA,USA_S=colour.CANADA,(20,30,190),colour.USA,(10,150,225); GREY_S=(118,112,108)
P=lambda lo,la:np.array([float(v) for v in ll2w(lo,la)])
bump=lambda t,a,b,c,d:ease(t,a,b)*(1-ease(t,c,d))
# ------------------------------------------------------------------ one continuous camera
KEYS=[(138.6,420,2150,2300,40,2.),(139.2,380,1750,2700,38,1.2),(140.0,260,350,4300,36,.2),(140.9,180,-420,5500,33,-1.2),(141.9,200,-560,5200,38,-.6),(142.75,380,-430,4100,45,-2.2),(143.9,820,-190,2650,52,-1.2),(144.8,640,-330,3100,46,.8),(145.6,350,-560,4900,39,2.),(146.7,380,-560,4500,42,.8),(147.45,520,-520,3400,48,-1.),
 (148.35,900,-330,2150,51,-2.2),(149.3,640,-210,1550,54,.4),(150.35,780,-215,1330,55,1.4),(151.35,1130,-190,1330,54,.2),(152.4,1420,-200,1400,53,-1.4),(153.3,1500,-205,1220,55,-.6),(153.9,1380,-230,1900,50,0.),(154.75,560,-230,4900,38,1.),(155.8,430,-330,4300,41,-.6),(156.7,300,-180,4500,46,-1.4),(157.8,420,20,3900,50,1.2),(158.9,-60,60,3700,47,.6),
 (159.55,500,650,2700,46,-1.),(160.1,850,840,1950,48,-1.6),(161.2,260,880,1850,50,-.4),(162.2,-330,900,1650,52,1.),(162.65,-200,820,1900,48,1.),(163.25,1300,440,1900,46,2.),(163.8,1520,420,1400,51,1.4),(164.75,1420,330,1080,55,-.6),(165.7,1370,270,1300,57,-2.4),(166.35,900,0,2500,46,-.6),
 (167.0,-650,-260,2700,42,1.6),(168.0,-330,-330,2500,45,.2),(169.2,-40,-420,2300,48,-1.8),(170.4,380,-760,2300,46,-.6),(171.2,620,-1010,1950,45,.8),(172.2,680,-1060,1650,48,1.8),(173.0,640,-900,2000,46,.6),(173.55,520,300,3000,42,-1.),(174.2,470,1330,2900,44,-1.8),(175.1,560,1480,2500,48,.6),(175.65,640,800,2700,48,1.8),(176.3,650,120,2900,53,2.),(177.0,560,130,3300,49,.4),
 (178.1,240,330,4900,40,-1.8),(179.4,90,440,3900,43,-.4),(180.6,60,500,3000,46,1.6),(181.05,60,500,2700,47,1.8),(181.6,160,480,4300,41,.2),(182.8,560,380,4500,40,-1.6),(183.7,1200,190,2900,46,-.8),(185.0,1500,160,2300,50,1.),(186.5,1430,140,2100,53,1.8),(187.6,900,420,3100,48,0.),(188.6,250,640,3500,46,-1.6),(189.3,250,330,5300,42,-2.),(190.3,650,330,5000,44,.4),
 (191.1,1900,620,2900,45,2.4),(192.3,1960,700,1300,49,1.),(193.6,1850,690,960,52,-1.),(194.8,1930,690,1150,48,-2.),(196.0,1800,690,1200,50,-.4),(197.0,1500,760,1600,50,1.6),(198.5,250,860,2300,46,1.8),(199.5,-760,850,2200,48,-.6),(200.0,-300,830,2500,46,-1.4),(200.7,1050,740,2050,49,-.8),(201.5,900,850,3000,45,.8),
 (202.6,300,980,4700,41,1.6),(203.9,120,760,3900,50,.2),(205.0,60,700,4500,53,-1.8),(205.8,60,600,4700,46,-.6),(206.7,250,-150,4500,41,1.2),(207.8,380,-330,3600,45,1.8),(209.0,500,-280,3100,48,.2),(209.9,900,-20,3000,48,-1.4),(210.9,1560,150,2300,50,-1.),(211.8,1640,235,2050,53,.8),(212.6,1720,345,2250,50,1.8),(213.6,1850,560,2500,46,1.)]
TR=rig.Track(KEYS,(),.10)
def cam(T):
    """track + a slow circular float, so the camera never stands still"""
    v=TR.raw(T); w=float(np.exp(v[2])); a=T*1.25; return Cam(v[0]+w*.040*np.sin(a),v[1]+w*.034*np.cos(a),w*(1+.012*np.sin(T*.9+1)),v[3],v[4]+.4*np.sin(T*.63+1))
# ------------------------------------------------------------------ slabs made of my own shapes
def wslab(f,c,name,rings,h,top,side,**k):
    e=A.ring_entry(rings) if isinstance(rings,list) else rings
    for q in(.7,3.,8.): clay._s[('s2'+name,q)]=e
    clay.slab(f,c,'s2'+name,h,top,side,**k)
@lru_cache(2)
def shield_ring(): return A.ring_entry(A.geo()[0])
def rock_top(c,h):
    x0,y0,_,_,k=A.TX; m=mip('s2rock',np.asarray(A.rock_tex())); lv=int(np.clip(np.floor(np.log2(max(1,c.w/W/k*1.2))),0,5)); q=m[lv]; r=m[0].shape[0]/q.shape[0]
    Q=np.stack([c.P[:,0],c.P[:,1],c.P[:,3]+h*c.P[:,2]],1); return cv2.warpPerspective(q,Q@np.array([[k*r,0,x0],[0,k*r,y0],[0,0,1.]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def h_sh(t):
    if t<160: return (250*fb.spring(t,142.12,1.4,4.6)-80*ease(t,143.0,143.8)+150*fb.spring(t,157.1,1.8,6.))*(1-ease(t,159.3,159.75))
    if t<170: return 330*fb.spring(t,164.55,1.7,7.)*(1-ease(t,166.2,166.6)) if t>164.55 else 0.
    return 420*fb.spring(t,176.05,1.6,6.)*(1-ease(t,177.6,178.2)) if 176.05<t<178.3 else 0.
@lru_cache(1)
def lakes():
    r=np.random.default_rng(5); return [(q,q.mean(0),r.random(),r.random()) for q in A.geo()[1]]
def ice_r(t): return 2350*ease(t,144.75,145.65)-2500*ease(t,146.45,147.5)
def ice_ring(t):
    R=ice_r(t); th=np.linspace(0,2*np.pi,260,endpoint=False); w=1+.10*np.sin(3*th+.7)+.055*np.sin(7*th+t*.9)+.03*np.sin(17*th-t*1.3)+.016*np.sin(41*th+t); x=380+np.cos(th)*R*w*1.12; y=-1150+np.sin(th)*R*w*.80; return np.stack([x,y],1)
def shield(f,c,t):
    h=h_sh(t)
    if h<4: return 0.
    T=rock_top(c,h); 
    if t<146.2:                          # still green before the ice arrives
        g=clay.warp_top(c,'full',colour.plate('full','today'),('col','full','today'),h); T=cv2.addWeighted(g,.40,T,.60,0)
    tk=t if t<160 else 999
    if tk>147.2:
        L1=[];L2=[]
        for q,m,u,v in lakes():
            s=outback(tk,147.24+1.25*u,.34) if tk<150 else 1.
            if s<=0: continue
            x,y,_=c.project(m[0]+(q[:,0]-m[0])*s,m[1]+(q[:,1]-m[1])*s,h)
            if x.max()<0 or x.min()>W or y.max()<0 or y.min()>H: continue
            L1.append(np.round(np.stack([x,y],1)*16).astype(np.int32))
        cv2.polylines(T,L1,True,(214,196,176),5,cv2.LINE_AA,4); cv2.fillPoly(T,L1,(176,104,22),cv2.LINE_AA,4); cv2.fillPoly(T,[q+[0,48] for q in L1 if q[:,1].max()-q[:,1].min()>200],(206,138,46),cv2.LINE_AA,4) if 0 else None
    wslab(f,c,'sh',shield_ring(),h,T,GREY_S,shadow=.6,rim=(236,240,244),a=min(1.,h/70)); return h
@lru_cache(1)
def _icl(): x=np.clip((np.arange(256)-60)/110.,0,1.25); return np.stack([np.clip(a+(b-a)*x,0,255) for a,b in((226,253),(188,250),(150,246))],-1).astype(np.uint8)[None]
def ice(f,c,t):
    if not 144.75<t<147.45 or ice_r(t)<60: return
    h=h_sh(t); R=ice_ring(t); g=cv2.cvtColor(rock_top(c,h+150),cv2.COLOR_BGR2GRAY); T=cv2.LUT(cv2.merge([g]*3),_icl()); wslab(f,c,'ice',[R],h+150,T,(236,196,140),shadow=.6,rim=(255,255,255),rim_px=4)
    x,y,_=c.project(R[:,0],R[:,1],h)
    for i in range(24,130,9):
        if 0<x[i]<W and 0<y[i]<H+60: z=(t*1.9+i*.37)%1; air.dust(f,x[i],y[i],t-z*.8,t,.42,air.POWDER,.9,seed=i%5)
# ------------------------------------------------------------------ ground
CHAIN=[('North Saskatchewan_0','North Saskatchewan_1','Saskatchewan_1','Saskatchewan_0','Saskatchewan_3','Saskatchewan_2','Nelson_1','Nelson_2'),('South Saskatchewan_1','South Saskatchewan_0','South Saskatchewan_2'),('Red_1','Nelson_0'),('Churchill_3','Churchill_2','Churchill_1'),('Albany_1','Albany_0'),('Severn_1','Severn_0','Severn_2'),('Winnipeg_0','Winnipeg_1'),('Eastmain_0',),('La Grande_1','La Grande_0','La Grande_2'),('Moose_0',),('Thelon_0','Thelon_1','Thelon_2')]
@lru_cache(1)
def chains():
    R=A.rivers(); o=[]
    for c in CHAIN:
        p=np.concatenate([R[k] for k in c]); k=np.ones(5)/5; p=np.stack([np.convolve(np.pad(p[:,i],2,'edge'),k,'valid') for i in(0,1)],1); o.append(p)
    return o
@lru_cache(1)
def missi():
    R=A.rivers(); p=np.concatenate([R['Mississippi_0'],R['Mississippi_1']]); u=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; q=np.linspace(0,u[-1],240); p=np.stack([np.interp(q,u,p[:,i]) for i in(0,1)],1); g=np.hanning(17); g/=g.sum(); return np.stack([np.convolve(np.pad(p[:,i],8,'edge'),g,'valid') for i in(0,1)],1)
def ground(c,t,style):
    f=np.array(colour.ground(c,style))
    if style=='today':
        k=ease(t,140.55,141.0) if t<160 else ease(t,173.4,173.9); colour.tint(f,c,'canada',RED,.74*k,.7,.9*max(k,.45)); u=.0 if t<160 else .62*ease(t,173.5,174.1)
        if u or t>173.4: colour.tint(f,c,'usa_lower48',USA,u,.7,.8)
    elif t<170: colour.tint(f,c,'usa_lower48',USA,.62,.75,.8); colour.tint(f,c,'bna_1812' if c.w<2900 else 'canada',RED,.62,.75,.8)
    else: colour.tint(f,c,'usa_lower48',USA,.68,.75,.85); colour.tint(f,c,'canada',RED,(.62 if t<206 else .62+.2*ease(t,206.3,206.8)),.75,.85)
    return f
WIPE=[(159.42,159.92,'today','sepia',None),(166.3,166.8,'sepia','today',None),(181.12,181.55,'today','sepia',(960,560))]
def base(c,t):
    for a,b,o,n,org in WIPE:
        if a<t<b: p=(t-a)/(b-a); return air.map_wipe(ground(c,t,o),ground(c,t,n),p,origin=org),(p if n=='sepia' else 1-p)
    s=(159.7<t<166.5) or t>181.3; return ground(c,t,'sepia' if s else 'today'),float(s)
# ------------------------------------------------------------------ helpers
def W3(c,x,y,z=0): return pt(c,(x,y),z)
def stand(f,im,x,y,h,s=1.,rot=0.,flip=False,a=1.,sh=.40,ay=.93):
    """sticker with its foot on (x,y)"""
    if s<.03: return
    blob(f,x,y,h*.40*s,h*.075*s,sh*a); sprite(f,im,x,y,h*s,rot=rot,a=a,anchor=(.5,ay),flip=flip)
def civ(f,k,x,y,h,t,s=1.,hop=0.,rot=0.,flip=False,a=1.):
    if s<.03: return
    blob(f,x,y,h*.2*s,h*.05*s,.4*a); pp.draw_civilian(f,k,x,y-hop,h,t,a,s,rot,flip)
def wagon(f,x,y,h,t,kind,dist,tip=0.,ox=True,wheels=2,s=1.):
    """covered wagon rolling to the left; dist px rolled"""
    k=h/520*s; bob=2.5*np.sin(dist*.021)*(tip==0); blob(f,x,y,300*k,42*k,.42); r=np.radians(tip); rt=lambda dx,dy:(x+dx*np.cos(r)-dy*np.sin(r),y+dx*np.sin(r)+dy*np.cos(r))
    if ox:
        for i,(dx,dy) in enumerate(((-590,-30),(-480,14))): hp=abs(np.sin(dist*.017+i*1.3))*13*k*(1 if tip==0 else .2); blob(f,x+dx*k,y+dy*k,130*k,22*k,.38); sprite(f,A.icon('Ox'),x+dx*k,y+dy*k-hp,345*k,rot=3*np.sin(dist*.017+i),anchor=(.5,.93))
        cv2.line(f,(int(x-400*k),int(y-95*k)),(int(x-290*k),int(y-90*k)),(40,60,100),max(2,int(9*k)),cv2.LINE_AA)
    bx,by=rt(0,bob*k); sprite(f,A.st(kind),bx,by,520*k,rot=tip+1.3*np.sin(dist*.013)*(tip==0),anchor=(.5,.895),flip=True)
    for dx in(-160,150)[:wheels] if wheels==2 else (150,): wx,wy=rt(dx*k,-52*k); sprite(f,A.st('wheel'),wx,wy if 1 else y,124*k,rot=-np.degrees(dist/(52*k)))
def puff(f,x,y,t,s=1.,seed=0,col=(236,236,240),a=.7,n=4,wind=.5):
    """little chimney smoke"""
    for i in range(n):
        z=(t*.55+i/n+seed*.31)%1; r=(9+30*z)*s; X,Y=x+wind*90*z*s+6*np.sin(z*9+seed),y-105*z*s; m=a*np.sin(np.pi*min(1,z*1.15))**.7
        x0,y0,x1,y1=int(max(0,X-r)),int(max(0,Y-r)),int(min(W,X+r)),int(min(H,Y+r))
        if x1-x0<2 or y1-y0<2: continue
        yy,xx=np.ogrid[y0:y1,x0:x1]; q=np.clip(1.25-np.hypot(xx-X,yy-Y)/r*1.25,0,1)[...,None]*m; d=f[y0:y1,x0:x1]; d[:]=(d*(1-q)+np.array(col)*q).astype(np.uint8)
def spot(f,x,y,r,k):
    """darkness with a pool of light"""
    if k<=.01: return
    yy,xx=np.mgrid[0:H:8,0:W:8].astype(np.float32); m=np.exp(-(((xx-x)/r)**2+((yy-y)/(r*.72))**2)**1.5); m=cv2.resize(m,(W,H),interpolation=cv2.INTER_LINEAR)[...,None]; q=1-k*(1-m)*np.array([.62,.76,.82],np.float32); f[:]=np.clip(f*q+m*k*np.array([10,34,46],np.float32),0,255).astype(np.uint8)
# ------------------------------------------------------------------ A: the Shield
MINE,TREE,FARM=(790.,40.),(1130.,75.),(1500.,60.)
def sc_shield(f,c,t):
    imp=0.; h=h_sh(t)
    if t<141.2: k=ease(t,139.5,140.35)*(1-ease(t,140.75,141.05)); air.arrow(f,c,[(300,1500),(230,900),(260,300),(330,-250)],max(.03,k),0,1-ease(t,140.8,141.05),width=190,color=(255,250,240),t=t,lift=80,thick=30) if t>139.45 and t<141.05 else None
    if 140.55<t<142.4: x,y,_=W3(c,-420,-520); FC('canada').draw(f,x,y,185,t,[(-9,'curious'),(141.9,'shocked')],look=(.6,.5),scale=outback(t,140.58,.34)*(1-ease(t,142.2,142.4)))
    if t>142.05: imp=max(imp,.75*hit(t,142.32,6)*(t<144)); 
    if 142.1<t<143.6:
        R=shield_ring()[0]; X,Y,_=c.project(R[:,0],R[:,1],0.)
        for i in range(0,len(X),max(1,len(X)//46)):
            if 0<X[i]<W and 0<Y[i]<H: air.dust(f,X[i],Y[i],142.12+(i%7)*.06,t,.5,seed=i%6,a=.85)
    if 140.9<t<142.0: pp.pop(f,tx('*HALF* OF CANADA'),960,905,150,t,140.88,141.78,'slide',rot=-1.5+1.2*np.sin(t*2))
    if 142.5<t<144.6: pp.pop(f,tx('CANADIAN *SHIELD*'),960,150,170,t,142.62,144.35,'drop',rot=-1.2+1.1*np.sin(t*2)); imp=max(imp,hit(t,142.84,8)*.5)
    if 143.25<t<145.2:
        x,y,_=W3(c,860,60,h); e=ease(t,144.85,145.1); stand(f,A.st('rockman'),x,y+26,340,outback(t,143.3,.4)*(1-e),rot=3.5*np.sin(t*2.6),ay=.95)
        if t>143.7: pp.counter(f,4000000000,t,143.78,.62,820,895,130,suffix='YEARS',a=1-ease(t,145.0,145.15))
    if 144.75<t<147.45: air.snow(f,t,1.2*bump(t,144.8,145.3,146.5,147.2),.5); air.snow_blast(f,144.8,t,1.1)
    if 145.65<t<147.3: pp.pop(f,tx('SCRAPED *BARE*'),1400,890,150,t,146.0,147.05,'slide',rot=1.5*np.sin(t*2.2))
    if 147.3<t<149.0:
        for i,(n,lo,la,t0) in enumerate((('Beaver',-80,48.2,147.7),('Goose',-73.5,49.6,147.95),('Moose',-86,49.6,148.15))):
            x,y,_=W3(c,*P(lo,la),h); s=outback(t,t0,.32)*(1-ease(t,148.75,148.95)); stand(f,A.icon(n),x,y-(abs(np.sin((t-t0)*(5+i)))*26),(230,235,250)[i],s,rot=(6-4*i)*np.sin(t*(4+i)))
        if 147.5<t: pp.pop(f,tx('*1000s* OF LAKES'),960,150,150,t,147.55,148.7,'swing',rot=-1+1.2*np.sin(t*2))
    if 148.75<t<150.45:
        o=ease(t,149.85,150.12); x=1330+900*o; s=outback(t,148.85,.36); sprite(f,A.st('soil'),x,560,760*s,rot=2*np.sin(t*1.8),squash=1+.06*np.sin((t-148.9)*26)*hit(t,148.9,6)); 
        if t>149.2:
            g=ease(t,149.22,149.45); q=lambda a,b:(int(a),int(b)); yy=[(355,330,'SOIL',1),(700,640,'ROCK',0)]
            for (yt,yl,s_,cc),t0 in zip(yy,(149.3,149.62)):
                if t>t0 and t<149.9: g=ease(t,t0,t0+.18); X=x-150; cv2.line(f,q(X,yt),q(X-190*g,yl),(255,255,255),13,cv2.LINE_AA); cv2.line(f,q(X,yt),q(X-190*g,yl),(40,30,60),5,cv2.LINE_AA); pp.pop(f,tx('*SOIL*' if cc else 'ROCK'),X-330,yl,118,t,t0+.05,149.85,'pop',rot=2*np.sin(t*2+cc))
    # three trades on the bare rock
    if 149.9<t<152.2:
        x,y,_=W3(c,*MINE,h); s=outback(t,150.12,.34); stand(f,A.st('mine'),x-150,y+20,400,s); sw=(t*2.6)%1; an=-62+92*(sw**2.2 if sw<.62 else (.62**2.2)*(1-(sw-.62)/.38)); sprite(f,A.icon('Pick'),x+165,y-36,270*outback(t,150.22,.3),rot=an+20,anchor=(.80,.85),flip=False)
        for j in range(5):
            tj=150.0+(j+.62)/2.6; tj=np.floor(150.0*2.6)/2.6+(j+.62)/2.6
            if 0<t-tj<.7 and tj>150.4: air.sparks(f,x+20,y-50,tj,t,.7,seed=j)
        if t>150.62: z=t-150.66; sprite(f,A.icon('Gem stone'),x+100+110*min(z,.8),y-120-520*z+900*z*z if z<.62 else y-96,150*outback(t,150.62,.25),rot=25*np.sin(z*5))
    if 150.6<t<153.1:
        for i,(dx,dy,hh,tf) in enumerate(((-250,-40,300,151.66),(-80,20,340,151.5),(150,-50,290,151.78),(300,15,320,9e9))):
            x,y,_=W3(c,*TREE,h); s=outback(t,150.75+.07*i,.32)*(1-ease(t,152.2+.03*i,152.4+.03*i)); q=clamp((t-tf)/.42); stand(f,A.icon('Evergreen tree'),x+dx,y+dy,hh,s,rot=-86*q*q+(3*np.sin(t*2+i) if q==0 else 4*hit(t,tf+.42,9)))
            if t>tf+.4: air.dust(f,x+dx-90,y+dy,tf+.42,t,.6,seed=i)
        x,y,_=W3(c,*TREE,h); sw=abs(np.sin((t-151.2)*7.5)); sprite(f,A.icon('Axe'),x+60,y-55,230*outback(t,151.12,.3)*(1-ease(t,152.4,152.6)),rot=-70+75*sw,anchor=(.72,.9))
    if 152.2<t<154.2:
        a0=1-ease(t,154.0,154.18); X=1335+135*clamp((t-152.3)/.92)-22*ease(t,153.2,153.3); x,y,_=W3(c,X,FARM[1],h); br=t>153.2; j=0 if br else 5*np.sin(t*40)
        imp=max(imp,hit(t,153.2,7)*.9*(t<154)); s=outback(t,152.36,.3)*a0; civ(f,0,x-220,y+10,330,t,s,0,(9 if not br else -10)+1.5*np.sin(t*9)); stand(f,A.st('plough'),x+40,y+30+j*.4,330,s,rot=j*.5-(13*hit(t,153.2,3) if br else 0),ay=.90)
        if not br: sprite(f,A.st('blade'),x-28,y+22+j*.4,118*s,rot=0)
        else:
            z=t-153.2; sprite(f,A.st('blade'),x+30+520*z,y-20-820*z+1050*z*z,190*a0,rot=640*z); air.sparks(f,x,y+10,153.2,t,1.5,seed=4)
            pp.draw_stamp(f,snap(),1440,260,250*a0+1,t,153.12,rot=5)
    # where it sits
    if 154.4<t<156.7: 
        x,y,k=W3(c,560,-560,h)
        for i in range(3):
            q=clamp((t-155.5-i*.2)/.8)
            if 0<q<1: air.ring_world(f,c,560,-560,200+1500*(1-(1-q)**2),(120,225,255),16,1-q,z=h)
        pp.pop(f,tx('RIGHT IN THE *MIDDLE*'),960,885,150,t,155.5,156.6,'drop',rot=-1+1.2*np.sin(t*2))
        if t<156: air.speed_lines(f,t,.35*bump(t,154.05,154.3,154.7,155.0))
    if 156.75<t<159.75:
        imp=max(imp,hit(t,157.2,6)*.8); E=[(2050,560),(1700,420),(1350,330),(930,300)]; k=ease(t,156.75,157.12)
        if t<159: br=clamp((t-157.18)/.6); air.arrow(f,c,E,max(.03,k),0,1.,width=170,color=(40,60,235),t=t,lift=40,thick=30,broken=br) if br<1 else None; air.crumble(f,air.arrow_points(c,E,1.,0,width=170,lift=40,thick=30),157.2,t,(40,60,235),24)
        x,y,_=W3(c,1720,330); pp.pop(f,lab('EASTERN CANADA',70,1),clamp(x,330,1530),y+100,104,t,157.38,159.3,'swing',rot=1.5*np.sin(t*2))
        if t>157.5: civ(f,2,clamp(x,330,1500)-60,y+20,200,t,outback(t,157.55,.3)*(1-ease(t,159.3,159.5))); civ(f,5,clamp(x,330,1500)+90,y+30,200,t,outback(t,157.68,.3)*(1-ease(t,159.3,159.5)),flip=True)
        for i,(lo,la) in enumerate(((-113,51.6),(-109.5,50.6),(-106,51.8),(-102.5,50.7),(-111,53),(-105,53.2))): x,y,_=W3(c,*P(lo,la)); stand(f,A.st('wheat'),x,y,165,outback(t,158.5+.06*i,.32),rot=6*np.sin(t*2.4+i),sh=.3)
        x,y,_=W3(c,*P(-108,49.6)); pp.pop(f,lab('PRAIRIES',70,0),max(x,260),y+70,104,t,158.86,159.4,'pop',rot=-1.5*np.sin(t*2))
    return imp
@lru_cache(1)
def snap(): return pp.stamp('SNAP!',240)
# ------------------------------------------------------------------ B: two wagons
def sc_west(f,c,t):
    imp=0.
    if 159.75<t<162.95:
        if t>162.0: x,y,_=W3(c,-810,790); stand(f,A.st('barn'),x,y,290,outback(t,162.0,.34))
        for i,(lo,dy) in enumerate([(-1050,-130),(-900,60),(-760,-60),(-620,110),(-820,190),(-560,-150),(-980,150),(-450,20),(-700,250),(-1100,40)]): x,y,_=W3(c,lo+130,1000+dy); stand(f,A.st('wheat'),x,y,175,outback(t,161.7+.05*i,.34),rot=7*np.sin(t*2.2+i),sh=.3)
        sp=lambda u:1120-1420*(u-159.7)/2.55 if u<162.25 else -300
        for i,(dx,dy,h) in enumerate(((430,-150,185),(0,0,265),(660,120,235))):
            X=sp(min(t,162.0+.1*i)+0)+dx*.75; x,y,k=W3(c,X,1010+dy); d=(1500-X)*k*.9+i*70; x+=6*np.sin(t*3+i)
            wagon(f,x,y,h,t,'wagon_us',d,s=1); 
            if t<162 and i!=0: z=(t*2.3+i*.4)%1; air.dust(f,x+130,y,t-z*.7,t,.26,a=.7,seed=i)
        x,y,_=W3(c,sp(min(t,162.05))-430,1060); hop=abs(np.sin(t*8))*22; civ(f,0,x,y+30,215,t,1.,hop,4*np.sin(t*8),True)
        if t>161.95:
            pp.pop(f,tx('*BETTER* LAND'),960,140,165,t,161.95,162.7,'drop',rot=-1.3+1.2*np.sin(t*2)); air.rays(f,960,140,t,air.GOLD,.35*ease(t,161.95,162.2),13,900,120)
        elif t>160.3: pp.pop(f,lab('AMERICANS',70,2),330,150,112,t,160.32,161.8,'slide',rot=-1.5+1.3*np.sin(t*2))
    if 162.95<t<166.75:
        h=h_sh(t); a,b=(1790.,640.),(1375.,500.); q=ease(t,162.3,164.86)**1.15 if t<164.86 else 1; w=hit(t,164.86,3.2)*(t>164.86); x,y,k=W3(c,mix(a[0],b[0],q)+26*(t>164.86)*(1-hit(t,164.86,9)),mix(a[1],b[1],q)); d=q*900
        if t>162.95: 
            br=t>164.86; tip=(11*(1-np.exp(-(t-164.86)*14))*(1+.3*np.exp(-(t-164.86)*5)*np.cos((t-164.86)*22)) if br else 0); wagon(f,x,y,285,t,'wagon_ca',d,tip=tip,wheels=1 if br else 2,ox=not br or t<9e9)
            civ(f,0,x+275,y+34,220,t,1.,abs(np.sin(t*7.3))*20*(not br),(4*np.sin(t*7.3) if not br else -9),True)
            if br:
                z=t-164.86; X=x-120-0*z; sprite(f,A.st('wheel'),x-90+430*z,y+50-abs(np.sin(z*8))*90*np.exp(-z*2.3),70,rot=560*z); imp=max(imp,hit(t,164.86,7)*1.); air.sparks(f,x-290,y-120,164.86,t,1.4,seed=3); air.dust(f,x-250,y,164.86,t,1.1,seed=5)
                for i in range(3): an=t*5+i*2.09; sprite(f,star_(),x-240+78*np.cos(an),y-190+22*np.sin(an),46*bump(t,165.0,165.2,166.1,166.3)+1,rot=t*120)
        if 163.3<t<164.8: pp.pop(f,lab('CANADIANS',70,1),1590,150,112,t,163.35,164.5,'slide',rot=1.5+1.3*np.sin(t*2))
        if t>165.55:
            x,y,_=W3(c,1330,395,h); s=outback(t,165.62,.34)*(1-ease(t,166.25,166.45)); stand(f,A.st('rockman'),x,y+22,290,s,rot=3*np.sin(t*3),ay=.95)
        if t>165.1: pp.pop(f,tx('A WALL OF *ROCK*'),440,140,130,t,165.14,166.2,'drop',rot=1.2*np.sin(t*2.1))
    return imp
@lru_cache(1)
def star_(): return A.finish(A.paint([(A.P('M50,6 L62,38 L96,38 L68,58 L79,92 L50,71 L21,92 L32,58 L4,38 L38,38Z','#ffd93b',A.INK,5),dict(bevel=8))],100,100,1.4),outline=5)
# ------------------------------------------------------------------ C: rivers the wrong way
def riv_layer(f,c,t):
    if not 166.4<t<173.9: return
    a=bump(t,166.45,166.8,173.4,173.8); G=[]
    for i,p in enumerate(chains()):
        g=ease(t,166.55+.05*i,168.9 if i<3 else 168.2+.1*i); x,y,_=c.project(p[:,0],p[:,1]); q=np.stack([x,y],1)
        if g<=.01 or x.max()<-50 or x.min()>W+50 or y.max()<-50 or y.min()>H+50: continue
        m_=len(q)*g; j_=int(m_); G.append(q if j_>=len(q)-1 else np.vstack([q[:j_+1],q[j_]+(q[j_+1]-q[j_])*(m_-j_)]))
    air.glow_path(f,G,(255,214,110),8,a,closed=False,t=t) if G else None
    if 167.5<t<173.35:   # travelling chevrons show the direction
        for p in chains():
            L=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]
            for j in range(int(L[-1]//330)):
                s=(j*330+t*300)%L[-1]; r=np.array([np.interp(s,L,p[:,m]) for m in(0,1)]); r2=np.array([np.interp(min(s+28,L[-1]),L,p[:,m]) for m in(0,1)]); r0=np.array([np.interp(max(s-28,0),L,p[:,m]) for m in(0,1)]); X,Y,_=W3(c,*r); X2,Y2,_=W3(c,*r2); X0,Y0,_=W3(c,*r0); d=np.array([X2-X0,Y2-Y0]); m_=np.hypot(*d)
                if m_<2: continue
                d/=m_; o=np.array([-d[1],d[0]]); v=np.array([X,Y]); tri=np.array([v+d*24,v-d*13+o*17,v-d*5,v-d*13-o*17]); cv2.fillPoly(f,[np.round((tri+[2,4])*16).astype(np.int32)],(70,40,10),cv2.LINE_AA,4); cv2.fillPoly(f,[np.round(tri*16).astype(np.int32)],(255,255,255),cv2.LINE_AA,4)
@lru_cache(1)
def bay_mask():
    """Hudson Bay (+James Bay) on the full plate, uint8"""
    from shapes import mask
    x0,y0,_,_,k=PLATES['full']; m=np.zeros(mask('full','land').shape,np.uint8); q=np.array([P(*v) for v in((-95.5,58),(-93.5,62.3),(-87,64.6),(-82,63.6),(-77.5,62.6),(-76,58),(-76,55),(-78.5,53),(-78,51),(-81.5,50.8),(-83,55),(-88,56.2))]); cv2.fillPoly(m,[np.round((q-(x0,y0))/k).astype(np.int32)],255); return cv2.subtract(m,mask('full','land'))
def frozen(f,c,t):
    if 171.3<t<173.9: 
        m=warp(c,'full',bay_mask(),('s2bay',)); x,y,_=W3(c,700,-1250); air.frost(f,m,.9*ease(t,171.5,172.35)*(1-ease(t,173.45,173.8)),t,c,scale=.6)
def sc_rivers(f,c,t):
    imp=0.
    if 167.4<t<169.7: k=ease(t,169.3,169.6); pp.pop(f,A.st('wrong'),1560+600*k,430,560,t,167.6,None,'drop',rot=3*np.sin(t*2.4)); imp=max(imp,hit(t,167.8,8)*.4)
    if 167.2<t<169.6: # the compass cannot believe it
        k=ease(t,169.2,169.5); pp.pop(f,A.icon('Compass'),330-600*k,250,250,t,167.05,None,'spin',rot=14*np.sin(t*9)*np.exp(-max(0,t-167.6)*.6))
    # a steamer goes down the Nelson and gets caught
    p=chains()[0]; L=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; s=mix(L[-1]*.42,L[-1],ease(t,168.3,170.9)); X=np.array([np.interp(s,L,p[:,m]) for m in(0,1)]); e=ease(t,170.75,171.65); X=X+(np.array([700,-1130])-X)*e
    if 168.2<t<173.9:
        x,y,_=W3(c,*X); z=ease(t,171.62,171.8); r=(5*np.sin(t*3.1))*(1-z)+9*z; stand(f,A.st('steamer'),x,y+18,mix(120,215,ease(t,169.8,171.3)),outback(t,168.3,.3)*(1-ease(t,173.4,173.7)),rot=r,sh=.25,ay=.86,flip=False)
        if z<1: puff(f,x-10,y-130,t,1.1,1,a=.75*(1-z)*ease(t,170,170.6))
    if 170.7<t<173.4: x,y,_=W3(c,830,-1560); pin(f,lab('HUDSON BAY',70,0),*W3(c,760,-1420)[:2],104,t,170.55,173.1,60,rot=1.5*np.sin(t*2))
    if 169.4<t<171: pp.pop(f,tx('DRAINS *NORTH*'),440,890,150,t,169.5,170.75,'slide',rot=-1.5+1.2*np.sin(t*2))
    if t>171.55:
        air.snow(f,t,1.3*bump(t,171.6,172.1,173.2,173.7),.45); n=int(clamp((t-172.0)/.85)*8.01); k=ease(t,173.35,173.6)
        if t<173.65: pp.pop(f,A.st(f'months{n}'),960,890+300*k,165,t,171.85,None,'drop',rot=.8*np.sin(t*2))
        imp=max(imp,hit(t,171.76,8)*.35)
        if 171.6<t<173.7: FC('canada').draw(f,1610+600*ease(t,173.4,173.7),520,190,t,[(-9,'cold')],look=(-.6,.1),scale=outback(t,171.95,.34))
    return imp
# ------------------------------------------------------------------ D: highway / wall / one thing
def road(f,c,t):
    g=bump(t,173.75,174.5,177.1,177.6)
    if g<.02: return
    p=missi(); n=max(3,int(len(p)*g)); x,y,k=c.project(p[:n,0],p[:n,1]); q=np.round(np.stack([x,y],1)*16).astype(np.int32); w=int(np.median(k)*62); cv2.polylines(f,[q+[48,96]],False,(40,60,60),w+22,cv2.LINE_AA,4)
    for col,ww in(((255,255,255),w+14),((70,62,58),w)): cv2.polylines(f,[q],False,col,ww,cv2.LINE_AA,4)
    ph=int(t*14)%8
    for i in range(-ph,n-4,8): j=max(0,i); cv2.polylines(f,[q[j:j+5]],False,(60,215,255),max(3,w//9),cv2.LINE_AA,4) if i+5>1 else None
def sc_split(f,c,t):
    imp=0.
    if 173.9<t<177.4:
        p=missi()
        for i,(n,v,o,h) in enumerate((('Delivery truck',.30,.08,150),('Racing car',.62,.30,120),('steamer',.34,.52,130),('Oncoming automobile',.38,.74,130),('Delivery truck',.33,.95,150),('Racing car',.55,1.2,120))):
            u=(o+v*(t-173.9))%1.; g=bump(t,173.75,174.5,177.1,177.6)
            if u>g or not .02<u<.97: continue
            q=p[int(u*(len(p)-1))]; x,y,_=W3(c,*q); im=A.st('steamer') if n=='steamer' else A.icon(n); blob(f,x,y,h*.4,h*.08,.3); sprite(f,im,x,y-abs(np.sin(t*(11+i)))*5,h*min(1,(g-u)*12),rot=2*np.sin(t*13+i),anchor=(.5,.88))
        if t<175.8: pp.pop(f,A.st('highway'),1450,400,470,t,174.52,175.55,'drop',rot=2.5*np.sin(t*2.2)); imp=max(imp,hit(t,174.72,8)*.4); FC('usa').draw(f,380,470,215,t,[(-9,'curious'),(174.5,'proud')],look=(.6,.2),scale=outback(t,174.0,.34)*(1-ease(t,175.4,175.6)))
    if 176.0<t<178.3:
        imp=max(imp,hit(t,176.18,6)*1.); pp.draw_stamp(f,wall_(),1010,470,390*(1-ease(t,177.3,177.5))+1,t,176.1,rot=2*np.sin(t*2)); 
        for i,(X,Y) in enumerate(((560,190),(900,260),(1250,420),(200,100),(1480,400))): x,y,_=W3(c,X,Y+20); air.dust(f,x,y,176.12+.03*i,t,.8,seed=i)
        x=mix(1560,1700,1-hit(t,176.2,5)) if t>176.2 else 1560; FC('canada').draw(f,x,800,200,t,[(-9,'curious'),(176.2,'shocked'),(176.9,'sad')],look=(-.7,-.6),scale=outback(t,175.75,.3)*(1-ease(t,177.4,177.65)))
    return imp
@lru_cache(1)
def wall_(): return pp.stamp('WALL',280)
def sc_crate(f,c,t):
    if not 177.7<t<181.6: return 0.
    k=ease(t,177.9,178.7)*(1-ease(t,181.1,181.35)); x,y,_=W3(c,60,640); y=min(y,800); spot(f,x,y-170,560-80*ease(t,179,181),.95*k)
    if t<181.2:
        air.rays(f,x,y-180,t,air.GOLD,.55*k,13,900,120); j=max(0,np.sin((t-178)*3.3))**3*ease(t,178.8,179.2)+2*ease(t,180.5,181.1); fall=1-clamp((t-178.2)/.2)**2; hh=430*(1+.10*ease(t,180.4,181.15)); y0=y-900*fall
        if t>178.2: blob(f,x,y,210,40,.5); sprite(f,A.st('crate'),x+4*j*np.sin(t*61),y0,hh,rot=5*j*np.sin(t*47),squash=1+.08*j*np.sin(t*38)-.18*hit(t,178.4,9)*np.cos((t-178.4)*30)*(t>178.4),anchor=(.5,.93)); air.dust(f,x,y,178.4,t,.9,seed=4)
        pp.pop(f,tx('THE *ONE* THING'),960,170,160,t,178.0,179.55,'swing',rot=1.3*np.sin(t*2)); pp.pop(f,A.icon('Crown'),x,y-500+12*np.sin(t*3),200,t,179.72,181.0,'drop',rot=5*np.sin(t*2.4))
        FC('usa').draw(f,330,640,190,t,[(-9,'curious')],look=(.9,.1),scale=outback(t,178.75,.34)*(1-ease(t,181.0,181.15))); FC('canada').draw(f,1590,640,190,t,[(-9,'curious')],look=(-.9,.1),scale=outback(t,179.05,.34)*(1-ease(t,181.0,181.15)))
    return hit(t,178.4,8)*.5*(t<179.5)
# ------------------------------------------------------------------ E: people
LAND=[(170,820,0),(395,935,3),(610,800,8),(760,965,4),(960,860,1),(1160,965,6),(1310,800,5),(1530,930,2),(1745,815,7)]
def circ(x,y,r): th=np.linspace(0,2*np.pi,72,endpoint=False); return np.stack([x+r*np.cos(th),y+r*np.sin(th)],1)
def pillar(f,c,x,y,r,h,top,side):
    if h>5: wslab(f,c,'pil',[circ(x,y,r)],h,top,side,relief=.15,shadow=.7,rim_px=4)
CA_,US_=(1420.,330.),(-150.,980.)
def h_us(t): return 1480*fb.spring(t,188.92,.9,3.6)+260*ease(t,190.0,190.9) if t>188.92 else 0.
def sc_people(f,c,t):
    imp=0.
    if 181.15<t<183.6:
        imp=max(imp,hit(t,181.22,6)*1.); a=ease(t,181.12,181.2)*(1-ease(t,181.25,181.7)); air.light_bloom(f,960,600,a*1.1,.8,t); pp.pop(f,pp.text('PEOPLE!','word',190),960,300,330,t,181.18,182.3,'pop',rot=-2+1.4*np.sin(t*2.3)); air.sparks(f,960,600,181.2,t,1.8,seed=8)
        for x,y,k in LAND:
            d=.62+.05*(k%4); u=clamp((t-181.16)/d); X=mix(960,x,u); Y=mix(640,y,u)-420*u*(1-u)*(1+.12*k); s=ease(u,0,.35)*(1-ease(t,182.95+.05*k,183.15+.05*k)); hop=abs(np.sin((t-182)*(4.4+.35*k)))*24*(u>=1)
            if u>0: civ(f,k,X,Y,255,t,s,hop,(1-u)*300*(1 if k%2 else -1)+3*np.sin(t*4+k),x>960)
    if 181.95<t<187.6:
        k=ease(t,187.0,187.4); imp=max(imp,pp.year_reel(f,1867,t,183.0,350,185-420*k,205,roll=.95)*.7)
    if 183.5<t<188.4:
        air.sparks(f,1130,300,183.78,t,1.7,(80,120,255),seed=2); x,y,_=W3(c,1700,60); o=ease(t,187.9,188.2); q=ease(t,185.2,185.6); FC('canada').draw(f,mix(1130,1480,q)+900*o,mix(430,330,q),mixi(230,190,q),t,[(-9,'proud'),(184.9,'confident'),(186.1,'curious'),(187.0,'sad')],look=(-.4,.4),scale=outback(t,183.66,.36))
        if t<185.4: pp.pop(f,A.icon('Birthday cake'),1540,650,290,t,184.36,185.1,'drop',rot=3*np.sin(t*3)); air.sparks(f,1540,520,184.55,t,1.4,seed=6)
        if t<185.3: pp.pop(f,tx('A *COUNTRY!*'),620,880,150,t,184.42,185.1,'slide',rot=1.3*np.sin(t*2))
    if 185.3<t<191.3:
        h=130*fb.spring(t,185.46,1.3,5.) if t>185.46 else 0; hu=h_us(t); a_=1-ease(t,190.95,191.3)
        ux,uy,uk=W3(c,*US_); pillar(f,c,*US_,190,hu*a_,(40,196,250),USA_S); pillar(f,c,*CA_,190,h*a_,(48,62,226),RED_S)
        x,y,k=W3(c,*CA_,h); xb,yb,_=W3(c,CA_[0],CA_[1]+230)
        for i,(k_,dx) in enumerate(((0,-46),(5,46))): civ(f,k_,x+dx*(k/.8),y+8,clamp(k*230,105,205),t,outback(t,185.62+.14*i,.3)*a_,abs(np.sin(t*(3+i)))*8,flip=i>0)
        if t<187.7: pp.pop(f,tx('*3.5* MILLION'),x,min(y+330*k/.9+60,890),150,t,185.98,187.45,'drop',rot=1.2*np.sin(t*2))
        elif t<191: pp.pop(f,tx('*3.5*M'),xb,yb+60,108,t,188.0,190.75,'pop',rot=1.2*np.sin(t*2))
        if t>187.7:
            o=ease(t,188.75,188.95); FC('usa').draw(f,mix(960,ux+330,o),mix(560,800,o),205,t,[(-9,'confident'),(188.9,'proud')],look=(.4,-.5),scale=outback(t,187.8,.34)*(1-ease(t,190.8,191.0)))
            imp=max(imp,hit(t,189.05,4)*.8*(t>188.95)); tx_,ty_,k2=W3(c,*US_,hu)
            for i in range(12):
                an=2.6*i; r=75+ (i%3)*42; X,Y,_=W3(c,US_[0]+r*np.cos(an),US_[1]+r*np.sin(an)*.8,hu); civ(f,i%9,X,Y+6,112,t,outback(t,189.1+.045*i,.3)*a_,abs(np.sin(t*(4+i%4)+i))*13,flip=i%2>0) if t>189.1 else None
            if t>188.95: air.dust(f,ux,uy+40,188.96,t,1.3,seed=3)
            pp.pop(f,tx('ALMOST *40* MILLION'),1330,170,150,t,189.36,190.9,'drop',rot=-1+1.2*np.sin(t*2))
    return imp
mixi=lambda a,b,k:int(round(mix(a,b,k)))
# ------------------------------------------------------------------ F: Ellis Island
EL=P(-73.0,40.05)
def sc_ellis(f,c,t):
    if not 190.4<t<197.9: return 0.
    imp=0.; x,y,k=W3(c,*EL); a=1-ease(t,197.3,197.7)
    for i,(o,dy,v,h) in enumerate(((0.,150,1.,200),(.30,-175,.92,180),(.58,165,1.05,215),(.86,-160,.96,185),(1.16,150,1.,220),(1.45,-180,1.,185))):
        u=clamp((t-189.4-o*3.0)/(3.5/v)); X=mix(EL[0]+1050,EL[0]+(250,240,270,250,260,230)[i],u**.8); Y=EL[1]+dy*1.2-70*(1-u); sx,sy,kk=W3(c,X,Y); e=ease(u,.0,.08)*(1-ease(u,.93,1.)); hh=h*clamp(kk/1.6,.55,1.)
        if u<=0 or sx>W+300: continue
        for j in range(3): air.ring(f,sx+hh*.75+j*26,sy+4,16+j*13,(255,240,210),4,.25*e,squash=.35)
        sprite(f,A.st('steamer'),sx,sy,hh*e+1,rot=3*np.sin(t*2.2+i*1.7),anchor=(.5,.84),flip=True); puff(f,sx+4,sy-hh*.72,t,1.,i,(90,86,92),.6*e)
    if t>192.1:
        q=clamp((t-192.18)/.34); s=outback(t,192.18,.4)*a; h=clamp(k*230,300,430); imp=max(imp,hit(t,192.3,7)*.5)
        for i in range(3):
            z=clamp((t-192.25-i*.22)/.9)
            if 0<z<1: air.ring_world(f,c,*EL,60+260*z,(255,246,214),12,1-z)
        sprite(f,A.icon('Statue of liberty'),x+h*.98,y+30,h*.95*outback(t,192.55,.36)*a+1,anchor=(.5,.93)); sprite(f,A.st('ellis'),x,y+h*.16,h*s+1,anchor=(.5,.93),squash=1+.08*np.sin((t-192.2)*24)*hit(t,192.2,6)*(t>192.2))
        if t>193.6: pp.pop(f,lab('ELLIS ISLAND',74,2),x,y+h*.34,112,t,193.68,197.2,'swing',rot=1.3*np.sin(t*2))
        # the line of people walking west
        for i in range(13):
            s_=(t-193.75-i*.30)*330
            if s_<0: continue
            r=np.random.default_rng(i); px=x-h*.42-s_*1.0; py=y+h*.10+s_*.10+(-48 if i%2 else 52)+ (W3(c,*EL)[1]-y); hh=190*(.9+.2*r.random())
            if px<-150: continue
            civ(f,(i*4+2)%9,px,py,hh,t,ease(s_,0,70)*a,abs(np.sin(t*(6+r.random()*2)+i))*17,5*np.sin(t*6.5+i),True)
            if i%2==0: sprite(f,A.icon('Luggage'),px+58,py-26-abs(np.sin(t*7+i))*12,86*ease(s_,0,70)*a+1,rot=8*np.sin(t*7+i))
    if 194.7<t<197.4: k_=ease(t,197.0,197.3); pp.counter(f,12000000,t,194.78,.85,960,150-330*k_,165,suffix='PEOPLE'); imp=max(imp,hit(t,195.62,8)*.45)
    return imp
# ------------------------------------------------------------------ G: farms, mines, factories
FA=[(560,1000),(260,1130),(-60,980),(180,800),(-330,1180),(-240,720),(450,1330),(-120,1420)]; MI=[(-780,960),(-1060,760),(-560,1150),(-1240,1060),(-900,1300),(-640,640),(-1420,800)]; FY=[(690,860),(930,1010),(1230,900),(1500,760),(1330,1130),(1760,820),(1900,640),(980,760),(470,1120)]
def sc_fill(f,c,t):
    if not 196.9<t<202.6: return 0.
    N=P(-74.5,40.8); L=[]; out=ease(t,202.0,202.4)
    for a,t0,D in((0,196.9,FA),(1,197.9,MI),(2,199.0,FY)):
        for i,d in enumerate(D):
            for j in range(5):
                u=(t-t0-i*.04-j*.21)/(1.15+.1*(i%3))
                if not 0<u<1: continue
                d_=np.array(d); m=(N+d_)/2+np.array([0,-160-40*i%90]); q=(1-u)**2*N+2*u*(1-u)*m+u*u*d_; x,y,k=W3(c,*q)
                if -40<x<W+40 and 0<y<H+40: L.append((y,x,j+i,u))
    for y,x,n,u in sorted(L): blob(f,x,y,20,6,.35); sprite(f,A.st(f'pawn{n%6}'),x,y-abs(np.sin(u*30+n))*14,84*min(1,u*8,(1-u)*8),rot=8*np.sin(u*30+n),anchor=(.5,.9))
    S=[]
    for D,t0,g in((FA,198.36,0),(MI,199.34,1),(FY,200.36,2)):
        for i,d in enumerate(D): S.append((d[1],d,t0+.075*i,g,i))
    for _,d,t0,g,i in sorted(S):
        if t<t0: continue
        x,y,k=W3(c,*d)
        if not(-160<x<W+160 and -20<y<H+240): continue
        h=clamp(k*250,112,250); z=clamp((t-t0)/.17); s=(1-out); dy=-(1-z*z)*300; sq=1-.2*hit(t,t0+.17,10)*np.cos((t-t0-.17)*34)*(t>t0+.17); n=(('barn','Cow','barn','wheat','Ear of corn','barn','wheat','Cow')[i] if g==0 else ('mine','mine','Hammer and pick','mine','mine','mine','Hammer and pick')[i] if g==1 else 'factory'); im=A.st(n) if n in A.MK else A.icon(n); hh=h*(.8 if n in('Cow','wheat','Ear of corn','Hammer and pick') else 1.1)*s
        if hh<4: continue
        blob(f,x,y,hh*.45*z,hh*.09*z,.4*z); sprite(f,im,x,y+dy,hh,rot=2.5*np.sin(t*2.5+i) if n!='factory' else 0,squash=sq,anchor=(.5,.93)); 
        if t<t0+1 and i<5: air.dust(f,x,y,t0+.17,t,.38,seed=i)
        if n=='factory' and t>t0+.25: puff(f,x-hh*.22,y-hh*.82,t,hh/170,i,(70,66,72),.75)
    for s_,t0,t1,x in(('*FARMS*',198.46,199.25,420),('*MINES*',199.42,200.2,1500),('*FACTORIES*',200.46,201.4,960)): pp.pop(f,tx(s_),x,150,165,t,t0,t1,'drop',rot=1.5*np.sin(t*2.2))
    return max(hit(t,198.55,9),hit(t,199.55,9)*(t>199.5),hit(t,200.6,9)*(t>200.6))*.35*(t>198.5)
# ------------------------------------------------------------------ H: the biggest economy
def h_e(t): return 430*(fb.spring(t,202.95,1.2,5.) if t<205 else 1.)*(1-ease(t,205.95,206.5)) if 202.95<t<206.5 else 0.
def econ_ground(f,c,t):
    h=h_e(t)
    if h>4: 
        x,y,_=W3(c,0,1050,h); air.rays(f,x,y-60,t,air.GOLD,.7*bump(t,203.3,204.4,205.8,206.2),15,1500,60); fb.slab(f,c,'usa_lower48',h,USA,USA_S)
def sc_econ(f,c,t):
    if not 201.5<t<206.6: return 0.
    imp=hit(t,203.05,6)*.6*(t>203); k=ease(t,203.0,203.3); pp.pop(f,pp.text('1890s','word',190),mix(960,235,k),mix(330,130,k),mix(330,150,k),t,201.68,205.9,'drop',rot=-2+1.4*np.sin(t*2)); imp=max(imp,hit(t,201.88,7)*.6*(t>201.85)); o=ease(t,205.95,206.3); s=1-o
    if t>202.9 and s>.03:
        pp.draw_coin_tower(f,1130,850+500*o,15,210,t,203.25,.075); FC('usa').draw(f,790,600+600*o,235,t,[(-9,'confident'),(204.35,'proud')],look=(.4,-.4),scale=outback(t,202.95,.34)); 
        FC('britain').draw(f,1670+500*o,330,150,t,[(-9,'proud'),(204.2,'bored')],look=(-.7,.4),scale=outback(t,203.2,.34)); pp.draw_coin_tower(f,1670,760+500*o,7,170,t,203.35,.075)
        if t>204.36: y=390+600*o; pp.pop(f,pp.img('crown'),795,y,210,t,204.4,None,'drop',rot=-4+3*np.sin(t*2)); air.sparks(f,795,y,204.58,t,1.6,seed=5); imp=max(imp,hit(t,204.6,7)*.7)
        pp.pop(f,tx('BIGGEST *ECONOMY*'),1140,130,150,t,204.36,205.95,'slide',rot=1.2*np.sin(t*2))
    return imp
# ------------------------------------------------------------------ I: Canada needs people, and leaks them
CP=[(2,-79.4,44.6),(0,-75.9,45.8),(6,-73.0,46.6),(4,-69.6,48.1),(1,-66.5,46.9),(8,-63.0,45.6),(7,-82.0,45.5),(5,-74.8,48.1),(3,-79.2,47.6)]
def sc_leak(f,c,t):
    if t<206.3: return 0.
    imp=0.
    if t<210.5:
        k=ease(t,208.45,209.2); q=ease(t,210.1,210.45)
        for i in range(2):
            u=(t-206.4-i*.9)/2.1
            if 0<u<1: X=mix(-150,W+150,u) if i==0 else mix(W+150,-150,u); Y=(850,640)[i]; j=abs(np.sin(u*13))*70; blob(f,X,Y,60,14,.35); sprite(f,A.st('tumble'),X,Y-70-j,(230,180)[i],rot=(900 if i==0 else -900)*u)
        FC('canada').draw(f,820-260*q,470,235,t,[(-9,'curious'),(207.2,'confident'),(208.6,'sad')],look=(.5,.2) if t<208.5 else (0,.7),scale=outback(t,206.55,.36)*(1-q))
        if t>207.3:
            g=clamp((t-209.0)/.55); pp.pop(f,A.st('poster'),1290+60*g,520+900*g*g,500,t,207.42,None,'swing',rot=3*np.sin(t*2)+50*g*g)
        if t>209.35: pp.pop(f,A.icon('Broken heart'),1290,470,300,t,209.5,210.3,'pop',rot=8*np.sin(t*3)); imp=max(imp,hit(t,209.58,8)*.35)
    if t>210.3:
        for i,(k,lo,la) in enumerate(CP):
            p=P(lo,la); x,y,kk=W3(c,*p); th=211.5+.16*((i*5)%9); s=outback(t,210.62+.05*i,.32); hh=205; op=ease(t,th-.16,th)*(1-ease(t,th+.55,th+.75)); hr=78*op
            if op>.02:
                E=lambda r,col,dy=0:cv2.ellipse(f,((float(x),float(y+dy)),(2*r,2*r*.42),0.),col,-1,cv2.LINE_AA); E(hr+7,(210,232,246)); E(hr,(22,14,18)); E(hr*.8,(8,5,8),4)
            u=t-th
            if u<0: civ(f,k,x,y,hh,t,s,abs(np.sin(t*(4.3+.4*i)+i))*24,3*np.sin(t*4+i),i%2>0)
            elif u<.42:   # falls through: hide what is below the rim
                y1=int(clamp(y+hr*.36,0,H)); sv=f[y1:].copy(); pp.draw_civilian(f,k,x,y+1700*u*u-60*np.sin(min(1,u/.18)*np.pi),hh,t,1.,1.,14*np.sin(u*20),i%2>0); f[y1:]=sv
            v=t-th-.40
            if v>0: # drops out on the US side and runs for it
                q=p+np.array([(-150,-40,30,60,90,60,-230,60,-60)[i],(430,330,330,300,250,270,420,500,560)[i]]); X,Y,_=W3(c,*q); r=clamp(v/.2); run=max(0,v-.22)*210; d=-1 if i%2 else 1; civ(f,k,X+run*d*.45,Y-(1-r*r)*210+run*.75,185,t,ease(v,0,.08),abs(np.sin(t*9+i))*22*(v>.22),6*np.sin(t*9+i),d<0); air.dust(f,X,Y,th+.6,t,.34,seed=i)
        FC('canada').draw(f,330,265,205,t,[(-9,'confident'),(211.5,'shocked'),(212.3,'sad')],look=(.7,.5),scale=outback(t,210.45,.36))
        if t<211.6: pp.pop(f,tx('IT *HAD* THEM'),1420,105,130,t,210.68,211.42,'drop',rot=1.3*np.sin(t*2))
        else: pp.pop(f,tx("COULDN'T *KEEP* THEM"),1330,890,140,t,211.8,None,'drop',rot=1.3*np.sin(t*2))
    return imp
# ------------------------------------------------------------------ frame
def render(T):
    t=float(T); c=cam(t); f,sep=base(c,t); cl=dict(density=.30,seed=3); air.clouds(f,c,t,.30,3,part='shadow',shadow=.3)
    riv_layer(f,c,t); frozen(f,c,t); road(f,c,t)
    if 142<t<178.4: shield(f,c,t); ice(f,c,t)
    econ_ground(f,c,t); f=rig.mblur(f,cam,t); air.clouds(f,c,t,.30,3,part='cloud',edge=.55,a=.9*(1-.75*ease(t,149.2,149.8)*(1-ease(t,153.8,154.5))))
    imp=0.
    if t<159.8: imp=sc_shield(f,c,t)
    if 159.7<t<166.8: imp=max(imp,sc_west(f,c,t))
    if 166.4<t<174: imp=max(imp,sc_rivers(f,c,t))
    if 173.4<t<178.4: imp=max(imp,sc_split(f,c,t))
    if 208.4<t<210.6: spot(f,900,520,900,.55*bump(t,208.5,209.2,210.2,210.6))
    for fn in(sc_crate,sc_people,sc_ellis,sc_fill,sc_econ,sc_leak):
        if t>177.6: imp=max(imp,fn(f,c,t))
    f=shake(f,min(1.,imp),t)
    if 0<sep<1: g=f.copy(); colour.grade(g,'sepia'); colour.grade(f,'today'); f=cv2.addWeighted(g,sep,f,1-sep,0)
    else: colour.grade(f,'sepia' if sep else 'today')
    air.vignette(f,.5)
    if sep>0: air.film_dust(f,t,.4*sep)
    return f
WHOOSH=[(139.5, 1.21, 0.55, 0.05, -0.05), (143.37, 1.5, 0.33, -0.09, 0.09), (145.3, 1.29, 0.35, 0.05, -0.05), (147.23, 1.79, 0.33, -0.03, 0.03), (147.9, 1.8, 0.35, -0.12, 0.12), (148.83, 1.04, 0.42, 0.21, -0.21), (150.93, 1.8, 0.48, -0.29, 0.29), (154.17, 1.21, 0.57, 0.4, -0.4), (158.33, 1.17, 0.39, 0.18, -0.18), (159.33, 1.29, 0.55, -0.3, 0.3), (160.87, 1.8, 0.46, 0.26, -0.26), (161.6, 1.58, 0.51, 0.33, -0.33), (162.93, 0.71, 1.0, -0.7, 0.7), (164.33, 1.54, 0.34, 0.11, -0.11), (166.63, 0.75, 1.0, 0.7, -0.7), (167.57, 1.71, 0.34, -0.11, 0.11), (170.73, 1.67, 0.41, -0.17, 0.17), (173.3, 1.29, 0.71, 0.11, -0.11), (175.43, 1.25, 0.5, -0.08, 0.08), (181.3, 0.7, 0.43, -0.1, 0.1), (183.33, 1.8, 0.37, -0.14, 0.14), (187.97, 1.67, 0.44, 0.24, -0.24), (188.9, 0.71, 0.38, 0.05, -0.05), (190.73, 0.92, 0.63, -0.47, 0.47), (191.67, 1.8, 0.4, -0.03, 0.03), (193.03, 1.62, 0.36, 0.14, -0.14), (198.03, 1.8, 0.56, 0.39, -0.39), (198.87, 1.58, 0.66, 0.52, -0.52), (200.33, 0.96, 0.99, -0.7, 0.7), (201.2, 1.58, 0.39, 0.03, -0.03), (201.97, 1.8, 0.34, 0.11, -0.11), (206.3, 1.67, 0.39, -0.09, 0.09), (210.4, 1.62, 0.47, -0.28, 0.28)]
SFX=[('faller-1s-soft',139.6,-24,0,None),('pop-medium-in',140.6,-22,-.3,None),('foley-card-slide',140.9,-21,0,None),('bass-rumble-medium',142.1,-19,0,None),('boom-hit-soft',142.32,-18,0,None),('impact-medium-firm',142.84,-20,0,None),('pop-large-bubble',143.32,-21,.2,None),('data-countup-short',143.8,-24,-.2,None),
('wind',144.8,-20,-.3,2.6),('reverse-whoosh-long-soft',145.2,-24,0,None),('foley-card-slide',146.0,-22,.4,None),('pop-small-bubble',147.4,-21,-.3,None),('pop-small-bubble',147.62,-22,.3,None),('pop-small-bubble',147.86,-22,-.1,None),('props-splash',147.7,-24,0,None),('pop-small-in',147.96,-23,.4,None),('pop-small-in',148.16,-23,-.3,None),
('foley-wood-touch',148.9,-20,.4,None),('writing-marker-tick',149.32,-23,.2,None),('writing-marker-tick',149.64,-23,.2,None),('impact-light-firm',150.3,-21,-.3,None),('impact-light-firm',150.62,-21,-.3,None),('shimmer-short-sparkle',150.68,-24,-.1,None),('impact-light-soft',151.0,-23,-.3,None),('foley-wood-slide',151.45,-20,0,None),('impact-medium-soft',151.92,-21,-.2,None),('impact-medium-soft',152.2,-22,.1,None),
('foley-wood-slide',152.6,-24,0,.6),('cinematic-metal-big',153.2,-22,.1,1.2),('impact-medium-firm',153.2,-19,.1,None),('swish-soft',153.4,-23,.5,None),('impact-medium-firm',155.7,-19,0,None),('shimmer-medium-soft',155.6,-25,0,None),('swish-medium',156.85,-23,.5,None),('boom-hit-soft',157.2,-18,.2,None),('foley-glass-touch',157.3,-25,.3,None),('pop-medium-in',157.4,-22,.5,None),('pop-small-in',158.55,-23,-.5,None),('pop-medium-in',158.88,-22,-.5,None),
('foley-wood-slide',160.0,-24,0,1.6),('foley-card-slide',160.34,-22,-.5,None),('sting-warm-short',161.98,-23,0,None),('foley-wood-touch',162.05,-20,-.3,None),('foley-wood-slide',163.4,-24,.2,1.2),('foley-card-slide',163.37,-22,.5,None),('bass-rumble-short',164.56,-20,0,None),('punch',164.86,-19,-.1,None),('foley-wood-touch',164.92,-18,.1,None),('move-bounce',165.1,-24,.3,None),('impact-medium-firm',165.32,-20,-.4,None),('pop-large-bubble',165.64,-22,.1,None),
('shimmer-long-soft',166.7,-24,0,None),('waves',167.0,-25,0,3.6),('move-spin',167.07,-24,-.5,None),('impact-medium-firm',167.8,-20,.5,None),('pop-small-in',168.32,-23,-.2,None),('foley-card-slide',169.52,-22,-.4,None),('pop-medium-in',170.57,-22,.1,None),('foley-glass-slide',171.55,-20,0,None),('wind',171.6,-23,0,1.9),('impact-medium-soft',172.0,-22,0,None),*[('tick',172.05+.106*i,-26,-.4+.1*i,None) for i in range(8)],
('pop-medium-in',174.02,-22,-.5,None),('zip-in-soft',174.1,-23,0,None),('impact-medium-firm',174.72,-19,.4,None),('boom-hit-medium',176.18,-17,0,None),('impact-deep-firm',176.22,-19,0,None),('notification-failure-deflate',176.9,-25,.5,None),
('riser-2s-soft',178.9,-23,0,None),('impact-heavy-soft',178.4,-19,0,None),('foley-wood-touch',179.2,-23,0,None),('foley-wood-touch',180.7,-22,0,None),('shimmer-short-bright',179.9,-24,0,None),('celebration-popper',181.2,-19,0,None),('boom-hit-soft',181.22,-18,0,None),*[('pop-small-out',181.75+.05*i,-24,-.7+.17*i,None) for i in range(9)],
('mechanical-ratchet-light',182.1,-24,-.6,.85),('mechanical-latch-heavy',183.0,-19,-.6,None),('pop-large-in',183.7,-21,.2,None),('celebration-confetti',183.8,-23,.2,None),('impact-light-soft',184.56,-22,.5,None),('transform-grow',185.46,-22,.2,None),('impact-medium-firm',186.2,-20,.2,None),('pop-medium-in',187.82,-22,0,None),('bass-rumble-short',188.92,-20,-.3,None),('riser-1s-soft',188.7,-23,-.3,None),('impact-medium-firm',189.56,-20,.4,None),('transform-grow',190.0,-24,-.4,None),
('waves',191.0,-24,.4,4.),('boom-hit-soft',192.3,-20,0,None),('pop-medium-in',192.57,-23,.3,None),('pop-medium-in',193.7,-22,0,None),('data-countup-short',194.78,-23,0,None),('data-number-land',195.62,-19,0,None),('impact-medium-soft',198.55,-20,-.3,None),('impact-medium-soft',199.55,-20,.3,None),('cinematic-metal-big',199.56,-27,.2,.9),('impact-medium-firm',200.62,-20,0,None),('mechanical-switch-heavy',200.75,-23,.3,None),
('impact-heavy-soft',201.88,-19,0,None),('bass-rumble-short',202.95,-20,0,None),*[('money-coin-stack',203.35+.22*i,-24,.1,None) for i in range(4)],('sting-bold-short',204.58,-21,0,None),('impact-light-firm',204.6,-20,-.1,None),('transform-deflate',205.98,-25,0,None),('pop-medium-in',206.57,-22,-.2,None),('wind',206.5,-27,0,2.2),('foley-paper-slide',207.44,-19,.3,None),('foley-paper-slide',209.05,-21,.3,None),('notification-failure-fall',209.5,-24,.3,None),
*[('pop-small-in',210.64+.05*i,-24,-.4+.1*i,None) for i in range(9)],('impact-light-firm',210.88,-21,.4,None),*[('pop-small-out',211.5+.16*i,-22,(-.3,.4,.1,-.2,.5,0,.3,-.4,.2)[i],None) for i in range(9)],('impact-medium-soft',212.0,-21,.2,None)]
