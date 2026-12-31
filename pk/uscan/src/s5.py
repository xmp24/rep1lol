"""Section 5 (385.0-461.72): THE KEYS. Map part 385-428.95, then globe / space part to 461.72. render(T), cam(T), WHOOSH, SFX."""
import numpy as np,cv2
from functools import lru_cache
from core import *
import rig,colour,clay,sun,air,people as pp,film_b as fb,art_s5 as A
from film_b import FC,mix,hit,pt,blob,shake,tx,lab,pin,slab,Pw,path_at,troop
USA,RED=colour.USA,colour.CANADA; USA_S,RED_S=fb.USA_S,fb.RED_S
OTT=Pw(-75.7,45.4); BR=np.array([3420.,-1480.]); BL=('#2f5fb8','#173a7c'); CAN=np.array([350.,-420.])
bez=lambda p0,p1,p2,k:(1-k)**2*np.array(p0,float)+2*k*(1-k)*np.array(p1,float)+k*k*np.array(p2,float)
win=lambda t,a,b,c,d:ease(t,a,b)*(1-ease(t,c,d))
# ------------------------------------------------------------------ camera, map part (one single travel, no cuts)
TR=rig.Track([(384.5,1000,-80,5400,30,2.5),(385.3,800,-160,4300,33,1.6),(386.5,520,-330,3100,37,-1.2),(387.7,560,-380,2650,39,-2.),(388.3,1250,-620,2900,36,-.5),(389.0,3060,-1270,2450,33,1.6),(389.8,3220,-1270,2050,36,.8),(390.65,2880,-640,3000,38,-2.),(391.35,2780,-520,2650,41,-3.),(392.2,2250,230,2900,38,1.5),(393.4,1950,620,2300,36,1.),
 (394.7,1560,820,1650,42,-1.5),(395.7,1650,690,2050,36,.5),(396.7,1530,660,1420,45,1.8),(397.85,560,930,1450,47,-2.),(399.05,-430,1010,1350,43,2.),(400.3,-1420,900,1300,48,-2.2),(401.1,-1300,560,1900,41,-.6),(402.2,-250,-330,2100,36,2.),(403.1,200,-380,1650,40,.6),(404.0,800,-245,1520,42,-1.2),(404.6,1200,-245,1500,40,.8),(405.3,1560,-275,1620,41,2.),
 (406.2,3150,-1350,2700,34,.5),(407.3,3320,-1380,1950,40,-2.),(408.2,3180,-1240,1650,48,-1.),(409.0,2500,-560,1500,52,2.5),(409.9,1740,60,1650,46,-1.5),(410.8,1560,60,1300,43,1.6),(411.8,1540,190,1050,49,-.8),(413.45,1575,225,800,52,1.4),(414.0,2050,-200,1700,42,.4),(414.7,3180,-1280,2100,35,-2.),(415.5,3200,-1220,1850,38,-1.),(416.45,1750,-50,1700,45,2.2),(417.4,1450,10,1380,46,.3),(418.5,1330,-10,1400,41,-1.8),
 (419.3,1900,-240,2100,37,-.4),(419.95,3130,-1230,1950,39,1.8),(420.8,2800,-880,1700,47,-1.5),(421.55,1640,-60,1750,45,1.5),(422.4,1330,-75,1250,46,-1.4),(423.2,1200,330,2100,38,0.),(424.1,500,520,4300,33,1.8),(425.4,300,640,3000,42,-1.6),(426.6,-350,640,2500,45,1.6),(427.4,-330,650,4000,38,1.),(428.5,0,250,7600,20,0.),(429.2,0,250,8300,18,0.)],soft=.10)
def paper(name,sig):
    """page with its signature written up to sig 0..1"""
    return _paper(name,int(round(clamp(sig)*14)))
_SG=np.array([(96,510),(112,470),(128,505),(120,520),(140,488),(158,512),(172,484),(184,512),(204,470),(214,524),(232,490),(250,508),(268,486),(288,512),(308,478),(330,500),(392,484)],float)
@lru_cache(4)
def _sigp():
    f,L=path_at(_SG); return f(np.linspace(0,L,113))+40
@lru_cache(48)
def _paper(name,q):
    im=A.get(name).copy(); n=int(112*q/14)
    if n>1: cv2.polylines(im,[np.round(_sigp()[:n+1]*16).astype(np.int32)],False,(120,40,20,255),7,cv2.LINE_AA,4)
    return im
def sigpt(x,y,h,sig): p=_sigp()[int(112*clamp(sig))]; s=h/680.; return x+(p[0]-270)*s,y+(p[1]-340)*s
def key(f,k,x,y,h,rot=0.,a=1.,sq=1.): sprite(f,A.get('k_'+k),x,y,h,rot=rot,a=a,squash=sq,anchor=(.5,.136))
def keyring(f,x,y,h,t,keys,sw=1.,s=1.):
    """brass ring centred at (x,y), keys jangling from its lower arc, each with its own pendulum"""
    if s<.02: return
    h=h*s; sprite(f,A.get('ring'),x,y,h,rot=5*sw*np.sin(t*2.3)); r=h*.34; n=len(keys)
    for i,(k,a) in enumerate(keys):
        an=np.radians((i-(n-1)/2)*34); q=6*np.sin(t*(3.1+.5*i)+i*1.7)*sw+(i-(n-1)/2)*-15; key(f,k,x+r*np.sin(an),y+r*np.cos(an),h*1.18*a,q)
def slot(x,y,h,i,n): an=np.radians((i-(n-1)/2)*34); return x+h*.34*np.sin(an),y+h*.34*np.cos(an)
def rope(f,P,w=20):
    P=np.asarray(P,float); q=[np.round(P*16).astype(np.int32)]
    for c,ww in(((255,255,255),w+9),((24,46,84),w+2),((92,150,200),w-4),((150,205,240),max(2,w-14))): cv2.polylines(f,q,False,c,ww,cv2.LINE_AA,4)
    u=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; s=np.arange(8,u[-1],15.); X,Y=np.interp(s,u,P[:,0]),np.interp(s,u,P[:,1]); X2,Y2=np.interp(s+7,u,P[:,0]),np.interp(s+7,u,P[:,1]); d=np.hypot(X2-X,Y2-Y)+1e-6; nx,ny=-(Y2-Y)/d*w*.36,(X2-X)/d*w*.36
    cv2.polylines(f,[np.round(np.array([[x+a,y+b],[x2-a,y2-b]])*16).astype(np.int32) for x,y,x2,y2,a,b in zip(X,Y,X2,Y2,nx,ny)],False,(40,78,124),3,cv2.LINE_AA,4)
def scissors(f,x,y,h,rot,op,a=1.):
    for s in(1,-1): sprite(f,A.get('blade'),x,y,h,rot=rot+s*op,flip=s<0,a=a,anchor=(.5,.473))
def ink_label(f,s,x,y,h,t,t0,t1,c=2,rot=-2): pp.pop(f,lab(s,70,c),x,y,h,t,t0,t1,'swing',rot=rot+1.4*np.sin(t*2+x))
def year(f,v,t,t0,t1,x=350,y=190,size=215):
    k=ease(t,t1,t1+.35); return pp.year_reel(f,v,t,t0,x,y-430*k*k,size,roll=.7) if t<t1+.35 and t>t0-.75 else 0.
def puff(f,x,y,t0,t,s=1.,seed=0):
    if t0<t<t0+.95: air.dust(f,x,y,t0,t,s,seed=seed)
def spk(f,x,y,t0,t,s=1.,col=air.GOLD,seed=0):
    if t0<t<t0+.75: air.sparks(f,x,y,t0,t,s,col,seed=seed)
def helmet(f,x,y,h,t,t0,rot=-6): # falls on the head and bounces
    q=clamp((t-t0+.16)/.16)
    if q>0: e=hit(t,t0,7); sprite(f,A.get('helmet'),x,y-(1-q*q)*520-abs(np.sin((t-t0)*11))*34*e*(t>t0),h,rot=rot+9*e*np.sin((t-t0)*20),a=min(1,q*3),squash=1-.14*e*(t<t0+.12))
# dominoes: real boxes standing on the ocean, Britain -> Ottawa
ND=13; DP=path_at([(3080,-1230),(2700,-1000),(2380,-600),(2120,-260),(1850,60)]); PIP={1:[(0,0)],2:[(-.5,.5),(.5,-.5)],3:[(-.5,.5),(0,0),(.5,-.5)],4:[(-.5,.5),(.5,-.5),(-.5,-.5),(.5,.5)],5:[(-.5,.5),(.5,-.5),(-.5,-.5),(.5,.5),(0,0)],6:[(-.5,.55),(-.5,0),(-.5,-.55),(.5,.55),(.5,0),(.5,-.55)]}
def dominoes(f,cam,t):
    if not 406.6<t<411.0: return
    out=ease(t,410.3,410.9); S=np.linspace(0,DP[1],ND); w,h,th=128.,238.,42.; sh=np.zeros((H//4,W//4),np.uint8); D=[]
    for i,s in enumerate(S):
        up=outback(t,406.75+.055*i,.3)*(1-out)
        if up<=.02: continue
        p=DP[0](s); d=DP[0](min(s+20,DP[1]))-DP[0](max(s-20,0)); d/=np.hypot(*d); c=np.array([-d[1],d[0]]); lim=74. if i<ND-1 else 88.; q=clamp((t-408.12-.115*i)/.34); th_=np.radians(lim*q*q); th_-=np.radians(3*np.sin(np.pi*clamp((t-408.46-.115*i)/.2)))
        ca,sa=np.cos(th_),np.sin(th_)
        def B(a,u,v,up=up): al=u*ca+v*sa; z=(-u*sa+v*ca)*up; return np.array([p[0]+d[0]*al+c[0]*a,p[1]+d[1]*al+c[1]*a,max(0,z)])
        D.append((p[1],i,B,p,d))
    for _,i,B,p,d in D:
        q=[B(a,0,v) for a,v in((-w/2,0),(w/2,0),(w/2,h),(-w/2,h))]; g=np.array([[v[0]+v[2]*.55,v[1]+v[2]*.55] for v in q]); x,y,_=cam.project(g[:,0],g[:,1]); cv2.fillPoly(sh,[np.round(np.stack([x,y],1)*4).astype(np.int32)],150,cv2.LINE_AA,4)
    if D: sh=cv2.resize(cv2.GaussianBlur(sh,(0,0),3),(W,H)); f[:]=cv2.multiply(f,cv2.merge([255-sh]*3),scale=1/255.)
    for _,i,B,p,d in sorted(D,key=lambda q:q[0]):
        F=[('b',[(-w/2,-th,0),(-w/2,-th,h),(w/2,-th,h),(w/2,-th,0)]),('f',[(-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h)]),('t',[(-w/2,-th,h),(-w/2,0,h),(w/2,0,h),(w/2,-th,h)]),('s',[(-w/2,-th,0),(-w/2,0,0),(-w/2,0,h),(-w/2,-th,h)]),('s',[(w/2,-th,0),(w/2,-th,h),(w/2,0,h),(w/2,0,0)])]; O=[]; mid=B(0,-th/2,h/2)
        for k,V in F:
            Q=np.array([B(*v) for v in V]); n=np.cross(Q[1]-Q[0],Q[2]-Q[1]); ce=Q.mean(0)
            if np.linalg.norm(n)<1: continue
            if n@(ce-mid)<0: n=-n
            if n@(cam.pos-ce)<=0: continue
            x,y,_=cam.project(Q[:,0],Q[:,1],Q[:,2]); n/=np.linalg.norm(n); l=.62+.42*max(0,n@np.array([-.45,-.35,.82])); O.append((k,np.round(np.stack([x,y],1)*16).astype(np.int32),l))
        for k,P,l in O: cv2.polylines(f,[P],True,(255,255,255),11,cv2.LINE_AA,4)
        for k,P,l in O: cv2.fillPoly(f,[P],tuple(int(min(255,v*l)) for v in((214,240,250) if k in 'bf' else (130,196,226))),cv2.LINE_AA,4); cv2.polylines(f,[P],True,(40,58,92),2,cv2.LINE_AA,4)
        for k,P,l in O:
            if k not in 'bf': continue
            u=0 if k=='f' else -th
            def lay(a,v): q=B(a,u,v); x,y,_=pt(cam,q[:2],q[2]); return (x*16,y*16)
            cv2.polylines(f,[np.round([lay(-w*.42,h/2),lay(w*.42,h/2)]).astype(np.int32)],False,(60,80,120),4,cv2.LINE_AA,4)
            for z0,n in((.74,1+(i*3+2)%6),(.26,1+(i*5)%6)):
                for a,b in PIP[n]: cv2.fillPoly(f,[np.round([lay(a*w*.52+13*np.cos(g),h*z0+b*h*.27+13*np.sin(g)) for g in np.linspace(0,6.283,13)[:-1]]).astype(np.int32)],(44,30,214) if n%2 else (60,34,24),cv2.LINE_AA,4)
def board(f,cam,t,h):
    """game path of tiles on the raised US, USA hops from tile to tile"""
    T=[(1420,900),(1100,1080),(760,1250),(420,1110),(60,1270),(-330,1150),(-700,1290),(-1090,1170),(-1480,1270)]; r=128
    for i,(x,y) in enumerate(T):
        s=outback(t,424.0+.07*i,.3)
        if s<=0: continue
        lit=hit(t,424.75+.36*i,3) if i<8 else 0; q=np.array([(x-r*s,y-r*s*.8),(x+r*s,y-r*s*.8),(x+r*s,y+r*s*.8),(x-r*s,y+r*s*.8)]); c=[(60,60,226),(200,120,40),(80,170,60),(190,70,150)][i%4]
        for dz,col in((0,(40,60,90)),(26+20*lit,c)):
            X,Y,_=cam.project(q[:,0],q[:,1],h+dz); P=np.round(np.stack([X,Y],1)*16).astype(np.int32); cv2.polylines(f,[P],True,(255,255,255) if dz else col,10,cv2.LINE_AA,4); cv2.fillPoly(f,[P],tuple(int(v+(255-v)*lit*.6) for v in col),cv2.LINE_AA,4)
        if i<8 and t<424.75+.36*i:
            X,Y,k=pt(cam,(x,y),h+30); sprite(f,pp.img('coin'),X,Y-40-8*np.sin(t*6+i),120*k*.9*s,rot=6*np.sin(t*4+i))
    return T
def usa_h(t): return 20+430*rig.clamp(spring(t,423.75,1.1,5.)) if t>423.7 else 0
def scene_map(t):
    cam=TR.at(t); imp=0.; today=t>=405.95; st='today' if today else 'sepia'; f=np.array(colour.ground(cam,st))
    # --- countries
    old=win(t,390.35,390.75,396.9,397.6) if not today else 0; hc=0
    if t<390.8:
        hc=170*(ease(t,385.5,386.6))*(1-ease(t,388.6,389.3)); a=1-ease(t,390.35,390.75); colour.tint(f,cam,'usa_lower48',USA,.55*a,.75,.7*a)
        if hc>4: air.clouds(f,cam,t,.35,3,part='shadow',shadow=.3); slab(f,cam,'canada',hc,RED,RED_S)
        else: colour.tint(f,cam,'canada',RED,.6*a,.75,.8*a)
    if old>0: colour.tint(f,cam,'colonies',USA,.72*old,.75,.9*old+.5*hit(t,391.5,2)); colour.tint(f,cam,'bna_1812',RED,.5*old,.75,.6*old)
    if 396.9<t<405.95 or today:
        a=ease(t,396.9,397.9) if not today else 1; hu=usa_h(t)
        if t<=423.7: colour.tint(f,cam,'usa_lower48',USA,.66*a,.7,.8*a)
        if t<=423.7 or hu<4: colour.tint(f,cam,'canada',RED,.68*a,.7,.9*a+.6*hit(t,409.95,3)+.7*hit(t,422.1,2))
        else: colour.tint(f,cam,'canada',RED,.68,.7,.9)
        air.clouds(f,cam,t,.3,3,part='shadow',shadow=.3)
        if hu>4: slab(f,cam,'usa_lower48',hu,USA,USA_S)
    elif hc<=4: air.clouds(f,cam,t,.3,3,part='shadow',shadow=.3)
    f=rig.mblur(f,TR.at,t); air.clouds(f,cam,t,.3,3,part='cloud',edge=.55,a=.9*(1-ease(t,400.8,401.4)*(1-ease(t,405.4,406))))
    X=lambda p,z=0.:pt(cam,p,z)
    # --- 385 Canada looks for its keys
    if t<389.0:
        o=ease(t,388.15,388.6); x,y,k=X((420,-470),hc); pat=6*np.sin(t*15)*win(t,387.0,387.2,387.8,388.1); FC('canada').draw(f,x+pat,y+60*o,330*k*1.25,t,[(-9,'curious'),(386.95,'shocked'),(387.7,'sad')],look=(np.sin(t*4.2)*.8,.5) if t<387 else (.1,.6),scale=outback(t,385.1,.34)*(1-o)+.001)
        lx,ly,k=X((1130,-330),hc); s=outback(t,386.05,.34)*(1-o)
        if s>.02: e=hit(t,387.25,6); sprite(f,A.get('lock0'),lx+16*e*np.sin((t-387.25)*42),ly-10,470*k*s,rot=4*np.sin(t*2)+6*e*np.sin((t-387.25)*30)); spk(f,lx,ly+20,387.25,t,.8,seed=2)
        for i in range(3): pp.pop(f,fb.qp(),x+(-190,10,200)[i]*k/.62,max(95,y-(250,330,235)[i]*k/.62)+(0,-20,0)[i]+8*np.sin(t*3+i),130,t,385.45+.14*i,386.9+.05*i,'spin',rot=9*np.sin(t*2.4+i))
    # --- Britain and its ring of keys
    bx,by,k=X(BR); hb=clamp(420*k,190,400)
    B=lambda a,b:(outback(t,a,.34) if t>a else 0)*(1-ease(t,b,b+.35))
    rx,ry=bx-hb*1.35,by+hb*.05
    if 388.3<t<392.0:
        s=B(388.35,391.7); FC('britain').draw(f,bx,by,hb,t,[(-9,'bored'),(388.7,'proud'),(391.3,'shocked')],look=(-.8,.3),scale=s+.001,talk=False); keyring(f,rx,ry-hb*.2,hb*.92,t,[('plain',1),('globe',1),('scroll',1)],1+2.4*hit(t,389.0,2),s)
        spk(f,rx,ry+hb*.4,389.02,t,1.1,seed=4); pp.pop(f,tx('ITS OWN *KEYS*'),760,915,150,t,388.95,390.25,'drop',rot=-1.5+1.3*np.sin(t*2)); ink_label(f,'BRITAIN',bx+hb*.2,by+hb*.76,86,t,388.95,390.6,2)
    # --- 1776: the cord
    if 390.0<t<393.0:
        a0,b0=np.array(X((2060,560))[:2]),np.array([bx-hb*.55,by+hb*.3]); m=(a0+b0)/2; m[1]+=60*(1-hit(t,390.9,3)*.5); cut=391.42; g=ease(t,390.1,390.6); u=np.linspace(0,1,40)[:,None]; P=(1-u)**2*a0+2*u*(1-u)*(m+[0,60])+u*u*b0; P=P+np.stack([0*u[:,0],np.sin(u[:,0]*np.pi)*7*np.sin(t*9)],1); c=P[25]
        if t<cut: rope(f,P[:max(2,int(40*g))],22)
        else:
            z=t-cut; e=1-np.exp(-5*z); al=1-ease(t,392.2,392.6)
            if al>0:
                for Q,s in((P[:25],0),(P[25:][::-1],1)):
                    n=len(Q); v=np.linspace(0,1,n)[:,None]; an=(1 if s else -1)*e*1.5*v*np.exp(-.5*z)+.5*v*v*np.sin(z*13+3*v)*np.exp(-1.6*z); d=(Q-Q[0])*(1-.35*e); R=np.concatenate([d[:,:1]*np.cos(an)-d[:,1:]*np.sin(an),d[:,:1]*np.sin(an)+d[:,1:]*np.cos(an)],1)+Q[0]; rope(f,R[:max(2,int(n*al))],22)
        op=mix(30,26+6*np.sin(t*9),ease(t,390.5,390.9))*(1-ease(t,391.24,cut))+3; s=ease(t,390.45,390.95); o=ease(t,391.9,392.4); d=np.array([.55,.83]); q=c+d*(230+700*(1-s)+900*o*o-40*win(t,391.1,391.42,391.5,391.8)); 
        if t<392.4: scissors(f,q[0],q[1],720,-33.5,op)
        spk(f,c[0],c[1],cut,t,1.7,seed=7); imp=max(imp,hit(t,cut)*.9)
        if cut<t<cut+.6: z=(t-cut)/.6; air.ring(f,c[0],c[1],30+300*z,(190,240,255),12,1-z)
    if 390.6<t<396.7: imp=max(imp,year(f,1776,t,391.98,394.0)); puff(f,350,305,391.98,t,.6,4)
    if 391.55<t<396.1: # its own key
        x,y,k=X((1330,900)); hu=clamp(360*k,200,330); s=outback(t,392.15,.34)*(1-ease(t,395.75,396.05)); FC('usa1812').draw(f,x,y,hu,t,[(-9,'proud'),(393.45,'curious'),(394.75,'confident')],look=(.7,-.6) if t>393.4 else (.6,-.5),scale=s+.001,talk=394.4<t<395.6)
        q=ease(t,393.5,394.62); p=np.array([x+hu*1.45,y-hu*.75]); 
        if t>393.5:
            air.rays(f,p[0],p[1]+hu*.4,t,air.GOLD,.7*win(t,394.5,394.8,395.6,395.95),11,560,40); key(f,'star',p[0],p[1]-900*(1-q)**2,hu*1.65*(1-ease(t,395.75,396.05))+1,rot=720*(1-q)+7*np.sin(t*3)); spk(f,p[0],p[1]+hu*.5,394.62,t,1.2,seed=8)
        pp.pop(f,tx('ITS OWN *DECISIONS*'),960,890,130,t,394.6,395.8,'swing',rot=-1.5+1.2*np.sin(t*2))
    # --- army / wars / deals / mistakes, four stops westwards; USA marches along with the camera
    if 395.9<t<401.6:
        g=ease(t,395.95,396.35)
        if t<397.9: troop(f,cam,t,path_at([(2050,560),(1560,640),(900,820),(300,900)]),395.6,430,8,95,230,seed=5,side=40,a=1-ease(t,397.5,397.9),dusty=True)
        x,y,k=X((1560,790)); ink_label(f,'OWN ARMY',x+20,y+130,104,t,396.62,397.5)
        x,y,k=X((560,900)); s=outback(t,397.5,.26)*(1-ease(t,398.65,398.9))
        if t>397.5:
            c_=hit(t,397.83,7); air.rays(f,x,y-60,t,(120,190,255),.5*win(t,397.8,397.95,398.5,398.8),11,520,40); sprite(f,A.get('e:Crossed swords'),x,y-50,400*s+1,rot=-26*(1-clamp((t-397.5)/.33))+5*np.sin(t*3),squash=1-.12*c_); spk(f,x,y-90,397.84,t,1.7,seed=9); spk(f,x+20,y-90,398.2,t,1.,seed=10); puff(f,x,y+110,397.84,t,.8,5); imp=max(imp,hit(t,397.84)*.7); ink_label(f,'OWN WARS',x,y+215,104,t,397.75,398.6,1,2)
        x,y,k=X((-420,960)); s=outback(t,398.7,.3)*(1-ease(t,399.85,400.1))
        if t>398.7 and s>.01:
            sprite(f,A.get('p_law') if 0 else pp.img('parchment'),x,y-60,250*s,rot=-6+2*np.sin(t*2)); sh_=np.sin(clamp((t-399.0)/.5)*np.pi*4)*16; sprite(f,A.get('e:Handshake'),x,y-60+sh_,370*s,rot=3*np.sin(t*3)); spk(f,x,y-60,399.05,t,1.,seed=11); ink_label(f,'OWN DEALS',x,y+190,104,t,398.95,399.85,0,-2)
        # banana
        x,y,k=X((-1330,990)); s=outback(t,399.5,.3)*(1-ease(t,401.1,401.4)); sl=400.3
        if s>.01: z=max(0,t-sl); sprite(f,A.get('e:Banana'),x+(900*z if z else 0),y+40-(700*z-1500*z*z if z else 0),190*s,rot=8*np.sin(t*4)+900*z)
        q=clamp((t-399.65)/(sl-399.65)); ux=mix(x+1000,x+20,q); uy=y-130-abs(np.sin(t*9))*16; z=clamp((t-sl)/.62); r=0
        if t>sl: ux=x-120*z-10; uy=y-130-330*np.sin(np.pi*z)+0*z; r=1
        if t>399.6:
            imp=max(imp,hit(t,sl+.62)*.8*(t>sl+.62)); puff(f,ux,y+20,sl+.62,t,1.1,6)
            sc=(1-ease(t,401.15,401.45)); c0=f if not r or z>=1 else None
            if c0 is not None: FC('usa1812').draw(f,ux,uy+(28 if z>=1 else 0),235,t,[(-9,'marching'),(sl,'shocked'),(sl+.7,'sad')],look=(-.7,.1),scale=sc+.001)
            else: spin(f,ux,uy,235,t,360*z)
            ink_label(f,'OWN MISTAKES',x+30,y+215,104,t,400.2,400.8,1,2)
    # --- Canada: slowly, politely, one signature at a time
    PP=[(860,-330),(1300,-330),(1740,-330)]; TS=[403.95,404.48,404.95]
    if 401.2<t<406.0:
        x,y,k=X((-380,-430)); sn=t-401.4
        if t<404.0: a=1-ease(t,403.5,403.9); sx,sy,_=X((-420+60*sn,-60)); st_=abs(np.sin(t*3.4)); blob(f,sx,sy,130,26,.35*a); sprite(f,A.get('e:Snail'),sx,sy+8,270*outback(t,401.75,.34)*(.95+.05*st_)+1,flip=True,squash=1-.1*st_,a=a,anchor=(.5,.95))
        i=0; ps=np.array([190.,-430.]); d=[(403.3,403.9,PP[0]),(404.33,404.52,PP[1]),(404.86,404.98,PP[2])]
        for a,b,p in d: ps=ps+(np.array([p[0]-70,p[1]+340.])-ps)*ease(t,a,b)
        o=ease(t,405.38,405.62)
        for j,(p,T0,nm) in enumerate(zip(PP,TS,('p_army','p_globe','p_law'))):
            px,py,k=X(p); s=outback(t,403.35+.3*j,.32)*(1-o)
            if s>.02: sprite(f,paper(nm,(t-T0)/.42),px,py,400*k*s,rot=(-1.5,1.5,-1)[j]); spk(f,px,py+130*k,T0+.42,t,.6,seed=20+j)
        x,y,k=X(ps); cur=max([j for j in range(3) if t>TS[j]-.2],default=0); px,py,kk=X(PP[cur]); h=clamp(185*k,200,330); wr=t>403.8
        qa=sigpt(px,py,400*kk,(t-TS[cur])/.42) if wr and t<405.6 else None
        FC('canada').draw(f,x,y,h,t,[(-9,'confident'),(402.8,'wave'),(403.7,'writing'),(405.4,'proud')],look=(.6,.3),quill_at=qa,scale=outback(t,401.75,.36)*(1-o)+.001)
        pp.pop(f,A.get('b:SORRY!'),x+h*1.0,y-h*.98,190,t,402.86,403.55,'pop',rot=3*np.sin(t*3))
        pp.pop(f,tx('ONE *SIGNATURE* AT A TIME'),960,130,128,t,403.75,405.4,'slide',rot=1.2*np.sin(t*2))
    # --- 1914: dominoes
    if 405.95<t<411.1:
        imp=max(imp,year(f,1914,t,406.45,408.0)); puff(f,350,305,406.45,t,.6,4); s=B(406.0,409.0); push=win(t,407.95,408.12,408.2,408.5)
        FC('britain').draw(f,bx+30-110*push,by+40*push,hb,t,[(-9,'proud'),(407.4,'point')],look=(-.7,.5),scale=s+.001,talk=407.2<t<408.0,hands=None); 
        if t<409.4: helmet(f,bx+30-110*push,by-hb*.57+40*push,hb*.52*max(.01,s),t,407.3)
        ink_label(f,'BRITAIN',bx+30,by+hb*.8,86,t,406.4,408.4,2); dominoes(f,cam,t); pp.pop(f,tx('BRITAIN AT *WAR*'),1330,900,140,t,408.0,409.1,'slide',rot=2)
        for i in range(ND):
            t0=408.46+.115*i
            if t0<t<t0+.5: p=DP[0](DP[1]*(i+.7)/(ND-1) if i<ND-1 else DP[1]+100); x,y,_=X(p); puff(f,x,y,t0,t,.36,i)
        imp=max(imp,hit(t,409.9)*.9)
    CA=np.array([1500.,-60.])
    if 407.5<t<413.95 or 414.9<t<424.6: # Canada near Ottawa
        x,y,k=X(CA); h=clamp(300*k,190,330)
        if t<411.9:
            j=win(t,409.9,410.0,410.05,410.35); s=outback(t,409.3,.3)*(1-ease(t,411.5,411.85)); FC('canada').draw(f,x,y-60*j,h,t,[(-9,'confident'),(409.7,'shocked'),(411.0,'curious')],look=(.6,-.3) if t<409.8 else (.2,.4),scale=s+.001)
            if t>409.6: helmet(f,x,y-h*.55-60*j,h*.54*max(.01,s),t,409.98,5)
            spk(f,x,y-h*.4,409.98,t,1.4,seed=31); pp.pop(f,tx('CANADA AT *WAR*'),960,875,140,t,409.98,410.72,'drop',rot=-1.5)
            if 410.6<t<411.9: q=ease(t,411.55,411.85); pp.draw_stamp(f,autom(),960,800+500*q*q,235,t,410.72); spk(f,960,800,410.85,t,1.5,seed=32); imp=max(imp,hit(t,410.85)*.8)
    # --- nobody in Ottawa had to decide
    if 411.6<t<414.2:
        x,y,k=X(OTT); s=outback(t,411.75,.36)*(1-ease(t,413.75,414.05)); hh=clamp(330*k,330,560)*s
        if s>.02:
            blob(f,x,y,hh*.7,hh*.09,.4); y-=40; sprite(f,A.get('parl'),x,y+hh*.06,hh,anchor=(.5,.93))
            for i,(dx,kk,fl) in enumerate(((-600,2,False),(-450,6,False),(470,4,True),(620,8,True))): s2=outback(t,412.05+.09*i,.3)*(1-ease(t,413.7,413.95)); sg=6*np.sin(t*(3+.5*i)+i); blob(f,x+dx,y+70,50*s2,12,.35); s2>.02 and pp.draw_civilian(f,kk,x+dx,y+70,265,t,scale=s2,rot=sg*.6,flip=fl)
            for i,dx in enumerate((-525,545)): pp.pop(f,fb.qp(),x+dx,y-265+9*np.sin(t*3+i),130,t,412.3+.15*i,413.6,'spin',rot=9*np.sin(t*2.6+i))
        pp.pop(f,tx('NO *DECISION* NEEDED'),960,920,136,t,412.95,413.8,'drop',rot=-1.2)
    # --- 1931: the foreign policy key flies home
    if 413.95<t<417.9:
        s=B(414.4,415.75); FC('britain').draw(f,bx,by,hb,t,[(-9,'bored'),(414.8,'curious'),(415.6,'sad')],look=(-.8,.4),scale=s+.001)
        ks=[('plain',1),('scroll',1)] if t>415.35 else [('plain',1),('globe',1),('scroll',1)]; keyring(f,rx,ry-hb*.2,hb*.92,t,ks,1+2*hit(t,415.35,3)+.8*hit(t,414.7,2),s); q=ease(t,415.35,416.5); imp=max(imp,year(f,1931,t,416.62,417.75)); puff(f,350,305,416.62,t,.6,4)
    if 415.35<t<422.6: flykey(f,cam,t,'globe',415.35,416.5,slot(rx,ry-hb*.2,hb*.92,1,3),hb*1.08,'FOREIGN POLICY',0)
    if 415.6<t<424.6:
        x,y,k=X(CA); h=clamp(300*k,190,330); s=outback(t,415.9,.34)*(1-ease(t,424.2,424.55)); FC('canada').draw(f,x,y,h,t,[(-9,'curious'),(416.5,'proud'),(417.9,'curious'),(419.4,'sad'),(421.4,'shocked'),(422.1,'wave')],look=(.8,-.4) if t<417.8 or 420.3<t<422 else (-.8,0),scale=s+.001)
    # --- its own constitution? the last key, 1982
    cx,cy,k=X((1010,40)); hp=clamp(430*k,300,520)
    if 417.7<t<423.6:
        s=outback(t,417.85,.34)*(1-ease(t,423.1,423.45)); un=ease(t,422.05,422.2)
        if s>.02:
            if un>0: air.rays(f,cx,cy,t,air.GOLD,.9*un*(1-ease(t,423.0,423.4)),13,800,60)
            sprite(f,paper('p_law',(t-422.35)/.45),cx,cy,hp*s,rot=-3+1.5*np.sin(t*2)); e=hit(t,418.6,6)+hit(t,419.0,6); o=ease(t,422.2,422.75); sprite(f,A.get('lock1' if t>422.1 else 'lock0'),cx+14*e*np.sin(t*45),cy+hp*.12+700*o*o,hp*.55*outback(t,418.3,.3)+1,rot=5*e*np.sin(t*38)+60*o)
            spk(f,cx,cy,422.1,t,1.8,seed=41); imp=max(imp,hit(t,422.1)*.6)
            pp.pop(f,fb.qp(),cx+hp*.42,cy-hp*.52,170,t,418.75,419.7,'spin',rot=8*np.sin(t*3))
    if 419.3<t<423.2:
        s=B(419.45,420.75); hm=hb; FC('britain').draw(f,bx,by,hm,t,[(-9,'bored'),(420.4,'wave')],look=(-.8,.4),scale=s+.001); keyring(f,rx,ry-hb*.2,hb*.92,t,[('scroll',1)] if t<420.25 else [],1+2.2*hit(t,419.85,2),s); air.rays(f,rx,ry+hb*.3,t,air.GOLD,.6*win(t,419.7,419.9,420.1,420.4),11,480,40); pp.pop(f,tx('THE *LAST* KEY'),1420,905,140,t,419.8,420.75,'drop',rot=-1.5)
        # the little boat
        q=ease(t,420.2,421.75); p=bez((2900,-800),(2500,-360),(1960,180),q); x,y,k=X(p); s=outback(t,420.05,.3)*(1-ease(t,421.75,422.0)); h=clamp(330*k,240,380)
        if s>.02 and t>420.05:
            for i in range(5):
                z=(t*1.3+i/5)%1; w_=bez((2900,-800),(2500,-360),(1960,180),max(0,q-.10*z-.01)); wx,wy,_=X(w_); air.ring(f,wx,wy,18+60*z,(255,250,230),4,.6*(1-z)*s,.4)
            r=5*np.sin(t*4.4); sprite(f,A.get('boat'),x,y+10*np.sin(t*5),h*s,rot=r,anchor=(.5,.86))
            if 420.35<t<421.7: key(f,'scroll',x+h*.02,y-h*.66+10*np.sin(t*5),h*.62,rot=24+r)
        imp=max(imp,year(f,1982,t,421.6,422.75,1620,160,185)); puff(f,1620,250,421.6,t,.6,4)
        if t<=420.36 and t>420.24: q=(t-420.24)/.12; a_=slot(rx,ry-hb*.2,hb*.92,0,1); key(f,'scroll',mix(a_[0],x,q),mix(a_[1],y-h*.66,q),mix(hb*1.08,h*.62,q),24*q)
        if 421.7<t<422.15: q=ease(t,421.7,422.05); key(f,'scroll',mix(x,cx,q),mix(y-h*.66,cy-hp*.02,q)-160*np.sin(np.pi*q),mix(h*.62,hp*.5,q),rot=24+336*q,a=1-ease(t,422.08,422.15))
    # --- America: 200 years into the game
    if t>423.4:
        hu=usa_h(t); T=board(f,cam,t,hu) if t<427.9 else None; n=8; j=(t-424.4)/.36; i=int(clamp(np.floor(j),0,n-1)); q=clamp(j-i); 
        if t<428.2:
            T=[(1420,900),(1100,1080),(760,1250),(420,1110),(60,1270),(-330,1150),(-700,1290),(-1090,1170),(-1480,1270)]; p=np.array(T[i])+(np.array(T[i+1])-T[i])*(q*q*(3-2*q)); x,y,k=X(p,hu+30); h=clamp(420*k,150,300); jump=np.sin(np.pi*q)*(j>0)*(j<n); FC('usa').draw(f,x,y-h*.55-jump*h*.75,h,t,[(-9,'marching'),(427.3,'proud')],look=(-.6,.4),scale=outback(t,424.0,.32)*(1-ease(t,427.9,428.2))+.001)
            if 0<j<n+1 and q<.6 and i>0: puff(f,*X(T[i],hu)[:2],424.4+.36*i,t,.35,i)
        pp.pop(f,lvl(1),450,170,150,t,423.9,425.0,'swing',rot=-3); 
        if 424.95<t<427.9: pp.counter(f,200,t,425.05,1.2,1350,905,175*(1-ease(t,427.5,427.85))+1,suffix=' YEARS')
        if t>427.0: # the die
            q=ease(t,427.05,427.95); g=clamp((t-427.1)/.8); s=ease(t,428.2,429.0); x=mix(2150,960,q); y=560-330*abs(np.cos(g*np.pi*1.5))*(1-g)+0; sprite(f,A.get('e:Game die'),x,y,mix(360,430,q)*(1-.6*s)+1,rot=-620*(1-q)+8*np.sin(t*3),a=1-s); puff(f,x,y+190,427.38,t,.8,3); puff(f,x,y+190,427.9,t,1.,4); spk(f,960,560,427.92,t,1.6,seed=50); imp=max(imp,hit(t,427.92)*.7)
    f=shake(f,imp,t); colour.grade(f,st); air.vignette(f,.55)
    if not today: air.film_dust(f,t,.45)
    return f
def spin(f,x,y,h,t,rot):
    """a whole turn in the air: the character is drawn on a neutral patch and rotated"""
    im=_usa_spin(int(t*30)); sprite(f,im,x,y,h*im.shape[0]/235.,rot=-rot)
@lru_cache(24)
def _usa_spin(q):
    a,b=np.zeros((520,560,3),np.uint8),np.full((520,560,3),255,np.uint8)
    for c in(a,b): 
        C=np.zeros((H,W,3),np.uint8)+c[0,0]; FC('usa1812').draw(C,960,540,235,q/30.,[(-9,'shocked')],look=(-.7,.1)); c[:]=C[280:800,680:1240]
    al=255-(b.astype(int)-a.astype(int)).mean(2); al=np.clip(al,0,255); C=np.clip(a.astype(np.float32)*255/np.maximum(al,1)[...,None],0,255); return np.dstack([C,al]).astype(np.uint8)
def flykey(f,cam,t,k_,t0,t1,src,h0,tag,c):
    q=ease(t,t0,t1); x1,y1,k=pt(cam,(1500,-60)); h=clamp(300*k,190,330); e=np.array([x1+h*1.25,y1-h*.55]); 
    if t>t1+.0: 
        if t<417.75: key(f,k_,e[0],e[1],h*1.25,rot=6*np.sin(t*3)); spk(f,e[0],e[1]+h*.4,t1,t,1.2,seed=33); pp.pop(f,lab(tag,70,c),e[0]+40,e[1]+h*1.4,96,t,t1-.05,417.5,'swing',rot=1.5*np.sin(t*2)) 
        return
    s=np.array(src); p=s+(e-s)*q; p[1]-=260*np.sin(np.pi*q)
    for i in range(7):
        z=q-.03*(i+1)
        if z>0: g=s+(e-s)*z; air.ring(f,g[0],g[1]-260*np.sin(np.pi*z)+40,10-i,(150,225,255),5,.7*(1-i/7))
    key(f,k_,p[0],p[1],mix(h0,h*1.25,q),rot=720*q); pp.pop(f,lab(tag,70,c),960,890,104,t,t0+.3,t1+.05,'swing')
@lru_cache(2)
def autom(): return pp.stamp('AUTOMATIC',230)
@lru_cache(2)
def lvl(n): return pp.text(f'CANADA *LEVEL {n}*','plate',110)
import s5_globe as sg
def render(T):
    if T<405.6: return scene_map(T)
    if T<406.3 and T>405.6:
        p=(T-405.62)/.6
        if p<=0: return scene_map(T)
        a=scene_wipe(T,'sepia'); b=scene_wipe(T,'today'); return air.map_wipe(a,b,min(1,p),glow=(255,246,232))
    if T<428.62: return scene_map(T)
    if T<429.3: p=(T-428.62)/.68; f=scene_map(min(T,429.19)) if p<.5 else sg.render(T); air.cloud_dive(f,p,seed=2); return f
    return sg.render(T)
def scene_wipe(T,st): # both looks of the same instant, only the ground differs
    cam=TR.at(T); f=np.array(colour.ground(cam,st)); a=1.; colour.tint(f,cam,'canada',RED,.68,.7,.9); colour.tint(f,cam,'usa_lower48',USA,.66,.7,.8); air.clouds(f,cam,T,.3,3,part='shadow',shadow=.3); f=rig.mblur(f,TR.at,T); air.clouds(f,cam,T,.3,3,part='cloud',edge=.55,a=.9*ease(T,405.4,406)); 
    x,y,k=pt(cam,BR); hb=clamp(420*k,190,400)
    if T>406.0: FC('britain').draw(f,x+30,y,hb,T,[(-9,'proud')],look=(-.7,.5),scale=outback(T,406.0,.34)+.001)
    if T>405.7: year(f,1914,T,406.45,408.0)
    colour.grade(f,st); air.vignette(f,.55); return f
def cam(T): return TR.at(T) if T<428.96 else None
# one long soft whoosh per camera move (peaks measured on the tracks)
WHOOSH=[(385.75,1.5,.35,-.2,.2),(388.6,1.4,.9,-.7,.7),(390.4,1.4,.55,.5,-.3),(391.8,1.2,.45,.3,-.4),(393.95,1.5,.35,.4,-.2),(396.15,1.2,.3,.3,0),(397.45,1.1,.65,.6,-.5),(398.45,1.1,.6,.5,-.5),(399.45,1.1,.65,.6,-.6),(401.65,1.6,.7,-.6,.5),(403.65,1.3,.5,-.4,.4),(405.65,1.4,1.,-.8,.8),(408.7,1.7,.7,.7,-.5),(411.6,1.4,.35,0,.1),(414.25,1.3,.95,-.8,.7),(416.0,1.4,.9,.8,-.7),(418.1,1.4,.3,.2,-.2),(419.6,1.3,.95,-.8,.7),(421.15,1.5,.85,.7,-.6),(422.9,1.6,.6,0,-.2),(425.95,1.7,.4,.4,-.3),(427.8,1.6,.65,.2,0),(428.95,1.8,.75,0,0),
 (430.0,1.5,.6,-.5,.4),(430.95,1.2,.7,-.6,.6),(432.35,1.5,.9,-.8,.8),(434.1,1.6,.3,-.2,.3),(436.1,1.7,.5,-.3,.5),(438.5,1.7,.8,.5,-.2),(441.5,1.8,.3,0,0),(444.65,1.8,.8,0,0),(446.9,1.4,.55,.2,0),(448.15,1.1,.7,0,0),(450.0,1.6,.75,-.5,.5),(452.1,1.7,.65,-.6,.5),(454.1,1.5,.55,-.5,.3),(455.45,1.6,.8,0,0),(457.3,1.5,.35,.2,-.3),(458.95,1.7,.45,0,0),(461.3,1.2,.5,0,0)]
SFX=[('pop-medium-in',385.15,-24,-.1,None),('pop-small-bubble',385.5,-26,-.3,None),('mechanical-latch-heavy',386.15,-22,.3,None),('mechanical-lock-heavy',387.25,-20,.3,None),('foley-glass-touch',388.95,-22,.1,None),('shimmer-short-soft',389.02,-22,.1,None),('foley-fabric-slide',390.3,-25,0,None),('props-scissors',391.36,-17,.1,None),('impact-light-soft',391.43,-21,.1,None),('impact-medium-soft',391.98,-22,-.6,None),('pop-medium-in',392.2,-25,-.4,None),('shimmer-medium-soft',394.55,-21,.2,None),('foley-plastic-touch',396.62,-26,.2,None),('cinematic-metal-big',397.83,-21,.1,1.4),('writing-pen-tick',399.05,-23,-.1,None),('pop-small-in',399.5,-26,-.2,None),('move-bounce',400.3,-20,-.1,None),('impact-medium-soft',400.92,-21,-.1,None),
 ('pop-medium-in',401.8,-25,.2,None),('pop-small-bubble',402.88,-23,.2,None),('writing-pen-write',403.93,-21,0,.45),('writing-pen-write',404.46,-21,.1,.45),('writing-pen-write',404.95,-21,.2,.45),('impact-medium-soft',406.45,-22,-.6,None),('impact-light-soft',407.3,-23,.2,None),('click-snap-firm',408.45,-22,.4,None),('impact-medium-firm',409.9,-19,-.1,None),('impact-light-firm',409.98,-22,-.1,None),('cinematic-slam-big',410.85,-20,0,1.5),('pop-large-in',411.8,-24,0,None),('pop-small-bubble',412.3,-26,.3,None),('foley-plastic-slide',412.95,-25,0,None),
 ('foley-glass-touch',414.7,-23,.2,None),('shimmer-short-bright',415.4,-23,.2,None),('tone-ding-mid',416.5,-23,.2,None),('impact-medium-soft',416.62,-22,-.6,None),('foley-paper-slide',417.9,-23,-.3,None),('mechanical-lock-light',418.45,-21,-.3,None),('shimmer-medium-soft',419.85,-23,0,None),('props-splash',420.15,-25,0,None),('impact-medium-soft',421.6,-22,.6,None),('mechanical-latch-heavy',422.1,-18,-.3,None),('notification-success-sparkle',422.2,-22,-.2,None),('impact-deep-soft',423.85,-20,0,None),('data-countup-short',425.05,-25,.3,None),('impact-medium-soft',427.38,-22,.4,None),('impact-medium-firm',427.92,-20,0,None),
 ('boom-drop-soft',430.1,-20,-.2,None),('fire',430.2,-25,0,2.4),('boom-drop-soft',431.0,-21,.2,None),('mechanical-ratchet-heavy',433.0,-26,-.2,None),('mechanical-slider-heavy',433.84,-26,.2,None),('impact-medium-soft',436.75,-22,-.6,None),('fire',436.7,-28,.3,1.8),('impact-heavy-soft',439.05,-21,0,None),('foley-fabric-touch',439.4,-26,-.2,None),('foley-fabric-touch',439.9,-26,.2,None),('impact-heavy-soft',440.6,-19,0,None),('writing-pencil-draw',441.95,-24,0,.9),('money-coin-spin',442.6,-22,0,None),('shimmer-medium-bright',443.2,-23,0,None),
 ('shimmer-long-soft',444.4,-22,0,None),('sting-warm-short',446.3,-23,0,None),('impact-deep-soft',447.15,-20,0,None),('money-coins-pour',449.4,-24,.1,1.6),('money-notes',450.2,-24,.3,None),('foley-wood-touch',450.35,-25,.1,None),('foley-wood-touch',450.7,-25,.3,None),('digital-blip-subtle',451.9,-26,-.3,None),('digital-blip-subtle',452.4,-26,.2,None),('digital-blip-subtle',453.15,-26,.3,None),('digital-blip-subtle',453.7,-26,-.2,None),('cinematic-drum-big',455.36,-19,0,1.8),('pop-large-in',457.35,-23,.5,None),('notification-error-soft',457.85,-21,.5,None),('swipe-medium-soft',458.35,-23,.6,None),('pop-small-in',459.4,-26,-.4,None),('pop-small-in',459.8,-26,.4,None),('impact-medium-soft',460.6,-21,0,None)]
SFX+=[('click-snap-soft',round(408.46+.115*i,3),-26+.3*i,round(.4-.05*i,2),None) for i in range(1,12)]+[('foley-wood-touch',round(424.76+.36*i,2),-25,round(.5-.13*i,2),None) for i in range(8)]
