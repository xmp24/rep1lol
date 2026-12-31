"""Section 4 (303.3-385.0): a million men next door, the Fenians, Alaska, Canada is born, the railway. One continuous camera."""
import numpy as np,cv2,os
from functools import lru_cache
from core import *
import colour,clay,sun,air,people as pp,shapes
import art_s4 as A
from film_b import FC,mix,hit,Pw,shake,blob,pt,path_at,slab,night,tx,lab,pin,landmask,USA,RED,USA_S,RED_S
from rig import Track,mblur
A.geo()
S0,S1=303.3,385.0
BUF,MTL,CRA,VAN=Pw(-78.9,42.75),Pw(-73.6,45.5),Pw(-118.7,50.97),Pw(-122.9,49.3)
IRE=Pw(-8,53.2); ANC=Pw(-151,64.3)
GREEN=(70,165,55)
# ------------------------------------------------------------------ the line: Halifax -> Pacific
LINE=path_at([Pw(*q) for q in((-63.6,44.7),(-64.8,46.1),(-67.2,48.0),(-69.5,47.8),(-71.3,46.7),(-73.6,45.55),(-75.7,45.45),(-79.0,46.3),(-81,46.5),(-84.0,47.9),(-86.4,48.8),(-89.2,48.45),(-92.0,49.3),(-94.5,49.8),(-97.1,49.9),(-100.9,49.9),(-104.6,50.45),(-107.8,50.3),(-110.7,50.05),(-114.1,51.05),(-116.3,51.4),(-118.7,50.97),(-120.3,50.7),(-121.5,49.9),(-122.9,49.3))])
_q=np.linspace(0,LINE[1],4000); _qp=LINE[0](_q)
def sat(p): return float(_q[np.argmin(np.hypot(*(_qp-np.asarray(p)).T))])
sMTL,sSUD,sMAR,sTB,sWPG,sREG,sCAL,sCRA,sVAN=[sat(Pw(*q)) for q in((-73.6,45.55),(-81,46.5),(-86.4,48.8),(-89.2,48.45),(-97.1,49.9),(-104.6,50.45),(-114.1,51.05),(-118.7,50.97),(-122.9,49.3))]
from scipy.interpolate import PchipInterpolator as PCH
_ts=PCH([352.5,353.5,354.0,354.8,355.2,356.2,356.75,357.4,357.62,358.75,359.0,360.45,361.4,364.0,364.7,366.5],
        [sMTL-60,sMTL+230,sSUD-60,sSUD+150,sSUD+215,sMAR-60,sMAR+70,sTB-40,sWPG-60,sCAL-160,sCAL-60,sCRA-60,sCRA-12,sCRA-10,sCRA+90,sVAN-8])
def strain(t): return float(_ts(clamp(t,352.5,366.5)))
WALLS=((sSUD+45,353.90),(sSUD+290,354.94),(sMAR+20,356.38))
# ------------------------------------------------------------------ camera
def _keys():
    P=lambda s,dx=0,dy=0:LINE[0](s)+[dx,dy]
    k=[(302.8,-500,500,4600,28,-1.5),(303.9,150,650,4000,32,-.5),(305.2,350,900,3500,40,1.2),(306.5,-150,1050,2900,47,2.),(307.6,250,980,3400,44,.5),(308.8,250,760,5000,36,-1.),(309.6,1000,560,2900,44,-1.6),(310.3,1480,400,1750,48,-.4),(311.3,1500,280,1700,50,1.),(312.8,1440,170,1350,46,1.8),
       (313.9,1420,230,1700,40,.2),(315.1,1350,330,2500,34,-1.4),(316.2,1390,560,1500,40,-.6),(317.0,1400,690,640,42,.6),(318.2,1350,735,560,46,1.5),(319.3,1430,735,730,53,2.4),(320.5,1370,742,570,47,-1.6),(321.4,1365,722,650,50,-2.6),(322.6,1325,685,580,47,-.8),(323.8,1296,632,520,50,1.2),
       (324.5,1450,470,1100,42,.8),(325.5,1700,150,2900,34,-.6),(326.6,2300,-900,4000,22,-1.6),(327.6,3150,-2300,3700,14,-.6),(328.7,3480,-2820,3200,11,.8),(329.15,3300,-2500,3500,14,.8),(329.95,1310,655,820,44,-1.4),(330.7,1292,628,560,50,-.6),(331.35,1262,640,530,50,1.8),(332.25,1318,612,690,56,-2.4),(333.1,1300,650,640,48,2.2),(334.3,1360,700,760,44,-.4),
       (335.3,1400,470,1500,36,-1.6),(336.6,1050,330,2500,40,-.4),(337.8,850,250,2500,46,1.4),(338.5,560,180,1500,52,.8),(339.7,-150,200,6400,34,-1.),(340.5,-900,-900,5000,28,-1.6),(341.5,-1800,-2050,3700,24,-.4),(343.0,-2050,-2230,3100,30,1.),(344.0,-1950,-2050,3300,30,1.6),(345.3,-1450,-950,4500,26,.2),(346.6,-1250,-700,3900,32,-1.4),(347.7,-1180,-640,3500,35,-1.),
       (348.5,300,-150,3600,34,1.),(349.3,1600,150,2500,42,.6),(350.5,1700,200,2050,46,-2.2),(351.4,1350,330,2700,42,-1.),(352.4,1250,300,2600,44,.6),(352.95,1500,230,1500,50,.4)]
    for t in (353.5,354.0,354.6,355.2,355.9,356.4,356.9,357.4,357.7,358.2,358.75,359.2,359.8,360.4): s=strain(t); w=(np.interp(t,[353.5,354,355.2,356.4,357.4,357.7,358.75,359.2,360.4],[1050,820,900,760,1300,1500,1450,820,700])); p=P(s-.10*w,0,-.06*w); k.append((t,p[0],p[1],w,np.interp(t,[353.5,356.4,357.5,358.7,359.8],[50,54,46,48,57]),np.interp(t,[353.5,354.6,355.9,357.4,358.4,360],[.4,-2,1.8,-1.2,1.6,-1.6])))
    c=P(sCRA)
    k+=[(361.2,c[0]+30,c[1]-40,620,54,.6),(362.6,c[0]+10,c[1]-10,500,48,2.),(363.5,c[0],c[1],430,44,1.),(364.3,c[0]-60,c[1]-10,640,48,-.8),(365.1,c[0]-190,c[1]-20,1000,46,-1.),(365.7,-1400,-280,2400,42,.2),(366.6,-150,-250,6100,32,1.),
        (367.4,-1000,-330,3000,46,1.),(368.4,-1500,-370,1500,53,-.6),(369.8,-1330,-350,1250,56,-1.6),(371.0,-1180,-350,1500,50,-.6),(371.8,-900,-450,2600,42,.4),(372.8,-150,-650,6100,34,1.),(373.6,60,-520,5100,43,1.6),(374.5,-300,-620,6200,35,-2.),(375.4,250,-450,4900,42,-.8),
        (376.3,900,-200,3600,50,-.4),(377.1,-300,-200,3300,54,1.4),(377.9,-1100,-350,3600,48,1.2),(378.8,-100,-560,6200,34,-.4),(379.7,-150,-560,5000,43,1.9),(380.7,150,-50,6500,34,-1.6),(381.8,-200,420,5600,43,1.5),(382.9,220,330,6900,35,-1.6),(384.1,-60,480,5500,44,1.2),(385.3,0,250,5600,33,-1.)]
    return k
TR=Track(_keys(),(),soft=.09)
def cam(T): return None if T0I<=T<T1I and insert_ok() else TR.at(T)
T0I,T1I=353.9,357.4
@lru_cache(1)
def insert_ok(): return all(os.path.exists(f'{ROOT}/work/train/f_{i:03d}.png') for i in(0,60,120,209))
# ------------------------------------------------------------------ helpers
def bump(t,a,b,c,d): return ease(t,a,b)*(1-ease(t,c,d))
def tint(f,cam,n,c,a,rl=.75,rim=.8):
    if a<=.01 and rim<=.01: return
    colour.tint(f,cam,n,c,a,rl,rim*min(1,a*3))
def rail(f,cam,s0,s1,glow=0.,z=0.,a=1.):
    """steel track on the map: ties (stitches when seen from far away) and two rails"""
    if s1-s0<2: return
    g=cam.w*.0062+1.5; step=2.**round(np.log2(g*2.3)); n=int((s1-s0)/step)+2
    ss=np.r_[s0,np.arange(np.ceil(s0/step)*step,s1,step),s1]; p=LINE[0](ss); q=LINE[0](np.minimum(ss+3,LINE[1]))-LINE[0](np.maximum(ss-3,0)); q/=np.hypot(*q.T)[:,None]; nn=np.stack([-q[:,1],q[:,0]],1)
    x,y,k=cam.project(p[:,0],p[:,1],z); vis=(x>-150)&(x<W+150)&(y>-150)&(y<H+150)
    if vis.sum()<2: return
    i0,i1=max(0,np.argmax(vis)-1),min(len(vis),len(vis)-np.argmax(vis[::-1])+1); p,nn,k=p[i0:i1],nn[i0:i1],k[i0:i1]; d=f if a>=1 else f.copy(); fx=lambda o:np.round(np.stack(cam.project(p[:,0]+nn[:,0]*o,p[:,1]+nn[:,1]*o,z)[:2],1)*16).astype(np.int32); px=g*float(np.median(k))
    cl=fx(0); cv2.polylines(d,[cl+np.array([40,70],np.int32)],False,(40,48,60),int(px*3.2+4),cv2.LINE_AA,4) if 0 else None
    cv2.polylines(d,[cl],False,(236,246,252),int(px*3.0+7),cv2.LINE_AA,4); cv2.polylines(d,[cl],False,(104,122,140),int(px*3.0+1),cv2.LINE_AA,4)
    A_,B_=fx(1.45*g),fx(-1.45*g); T_=[np.stack([u,v]) for u,v in zip(A_,B_)]; cv2.polylines(d,T_,False,(28,52,92),max(2,int(px*.75)),cv2.LINE_AA,4)
    for o in(.75,-.75): r=fx(o*g); cv2.polylines(d,[r],False,(44,36,34),max(2,int(px*.52)),cv2.LINE_AA,4); cv2.polylines(d,[r],False,(250,240,232),max(1,int(px*.24)),cv2.LINE_AA,4)
    if a<1: cv2.addWeighted(d,a,f,1-a,0,f)
    if glow>0: air.glow_path(f,cl[::max(1,len(cl)//160)]/16.,(150,225,255),7,glow,closed=False)
def steam(f,x,y,h,a,seed):
    if a<=0 or not(-h<x<W+h and -h<y<H+h): return
    sprite(f,A.puff(seed%5),x,y,h,rot=seed*67%360,a=a)
def train(f,cam,t,h=150,cars=('box','flat','coach','coach'),sf=strain,smoke=1.):
    """sf(t) = distance of the locomotive along the line. Every car follows the track on its own"""
    if h<4: return
    s=sf(t); v=(sf(t+.02)-sf(t-.02))/.04; x,y,k=pt(cam,LINE[0](s)); x2,y2,_=pt(cam,LINE[0](min(s+6,LINE[1]))); x1,y1,_=pt(cam,LINE[0](s-6)); pk=max(.03,np.hypot(x2-x1,y2-y1)/12); 
    # smoke left where the funnel was
    if smoke>0 and v>3:
        for i in range(13,0,-1):
            tt=np.floor(t*14)/14-(i-1)/14.; age=t-tt; px,py,_=pt(cam,LINE[0](max(0,sf(tt)))); steam(f,px-h*.52+age*26,py-h*(.98+.75*age),h*(.24+.62*age),clamp(1.05-age*1.05)*.92*smoke,int(tt*14))
    L=[]; d=0.
    for i,c in enumerate(('loco',)+cars):
        wpx=h*(1000 if c=='loco' else 640)/430; L.append((c,s-(d+wpx/2)/pk)); d+=wpx+h*.03
    s0=s
    for i in range(len(L)-1,-1,-1):
        c,si=L[i]
        if si<5: continue
        x,y,k=pt(cam,LINE[0](si)); r=h*.45/pk; x2,y2,_=pt(cam,LINE[0](min(si+r,LINE[1]))); x1,y1,_=pt(cam,LINE[0](max(0,si-r))); an=np.degrees(np.arctan2(y1-y2,x1-x2)); fl=abs(an)>90; an=an if not fl else (an-180 if an>0 else an+180); an=float(np.clip(an,-32,32)); y=(y1+y2+2*y)/4
        fr=int(si*pk/h*4.4*1.0)%12; im=A.loco(fr) if c=='loco' else A.car(c,fr); jig=1.2*np.sin(t*23+i*1.7)*min(1,v/60)
        if -h*3<x<W+h*3: blob(f,x,y+2,h*(1.1 if c=='loco' else .72),h*.07,.4); sprite(f,im,x,y+jig+h*.03,h*im.shape[0]/430,rot=an,flip=fl,anchor=(.5,.93))
    return pt(cam,LINE[0](s))
@lru_cache(1)
def crowd_pts():
    r=np.random.default_rng(12); R=np.asarray(shapes.poly('usa_lower48',3.)[0],np.float32); o=[]; st=128.; lk=shapes.mask('full','lakes')
    for j,y in enumerate(np.arange(-150,2700,st*.86)):
        for x in np.arange(-2300+(j%2)*st/2,2700,st):
            px,py=x+r.uniform(-30,30),y+r.uniform(-24,24)
            if cv2.pointPolygonTest(R,(float(px),float(py)),True)>45 and lk[int((py+18+4300)/1.5),int((px+6000)/1.5)]<128: o.append((px,py,r.random(),r.random(),r.random()))
    return np.array(o)
def crowd(f,cam,t,t0,t1,out):
    """the Union army: everyone with his own step, size and moment"""
    Q=crowd_pts(); d=np.hypot(Q[:,0]-400,Q[:,1]-1050); ta=t0+d/3300*(t1-t0)+Q[:,2]*.35; mv=min(46.,14*max(0,t-t0)); x,y,k=cam.project(Q[:,0],Q[:,1]-mv*(.5+.5*Q[:,3])+18,0.)
    vis=(x>-90)&(x<W+90)&(y>-30)&(y<H+190)&(ta<t); idx=np.flatnonzero(vis); idx=idx[np.argsort(y[idx])]
    for i in idx:
        h=float(np.clip(k[i]*150,58,172))*(.9+.2*Q[i,4]); s=outback(t,ta[i],.28)
        if out>0: s*=1-ease(t,out+Q[i,2]*.4,out+.2+Q[i,2]*.4)
        if s<.05: continue
        im=A.man('union',int((t*(.8+.35*Q[i,3])+Q[i,2])*24),h*s); hop=abs(np.sin(t*(5+2*Q[i,4])+Q[i,2]*6))*h*.05; over(f,im,x[i]-im.shape[1]/2,y[i]-hop-im.shape[0]*.955)
def confetti(f,sx,sy,t0,t,n=90,seed=0,pw=1.,cols=((40,40,225),(250,250,250),(60,200,255),(220,160,60),(90,190,90))):
    u=t-t0
    if not 0<u<2.2: return
    r=np.random.default_rng(seed); an=r.uniform(-2.7,-.44,n); v=r.uniform(500,1500,n)*pw; a=clamp((2.2-u)/.5); q=(1-np.exp(-2.6*u))/2.6; X=sx+np.cos(an)*v*q+16*np.sin(t*5+np.arange(n)); Y=sy+np.sin(an)*v*q+260*u*u; z=r.uniform(8,17,n)
    for i in range(n):
        if Y[i]>H+20 or a<.1: continue
        c=np.cos(t*9+i),np.sin(t*7+i*2); w,h=z[i],z[i]*.6*abs(c[1])+2; ro=np.radians(i*37+t*200); R_=np.array([[np.cos(ro),-np.sin(ro)],[np.sin(ro),np.cos(ro)]]); p=(np.array([[-w,-h],[w,-h],[w,h],[-w,h]])@R_.T/1.6+[X[i],Y[i]]); cv2.fillConvexPoly(f,np.round(p*16).astype(np.int32),tuple(int(v*(.75+.25*abs(c[1]))) for v in cols[i%5]),cv2.LINE_AA,4)
def sweat(f,x,y,t,t0,s=70,n=3):
    for i in range(n):
        z=((t-t0)*1.5+i/n)%1
        if t-t0<z/1.5: continue
        sd=1 if i%2 else -1; sprite(f,A.img('drops'),x+sd*(130+60*z),y-60-90*z+190*z*z,s*(1-.3*z),rot=-20*sd,a=min(1,5*(1-z))*min(1,z*8),flip=sd<0)
def fen(f,cam,t,items):
    """items: (x,y km, h px, hz, phase, flip, hop, scale)"""
    L=[]
    for x,y,h,hz,ph,fl,hop,s in items: sx,sy,_=pt(cam,(x,y)); L.append((sy,sx,h*s,hz,ph,fl,hop))
    for sy,sx,h,hz,ph,fl,hop in sorted(L):
        if h<8 or not(-150<sx<W+150): continue
        j=abs(np.sin(t*7+ph*9))*hop*h; blob(f,sx,sy,h*.28,h*.07,.36); A.draw_man(f,'fenian',sx,sy-j,h,t,ph,hz,fl,rot=(2+hop*12)*np.sin(t*5+ph*8))
def sky_cycle(t):
    """two nights in 1.6 s: 0 day .. 1 night"""
    return max(bump(t,331.35,331.6,331.8,332.05),bump(t,332.3,332.5,332.7,332.95))
# ------------------------------------------------------------------ ground
def nightk(t): return .62*sky_cycle(t)+ease(t,366.6,367.3)*(1-ease(t,371.75,372.45))
def ground(cam,t,st):
    return np.array(colour.ground(cam,st))
def lands(f,cam,t):
    tint(f,cam,'usa_lower48',USA,.62)
    born=ease(t,349.3,349.55); west=ease(t,351.7,353.4); e_=cam.w<2900 and colour._cover(cam,'east')
    if t<349.6: 
        ner=.12*np.sin(t*21)*bump(t,312.6,312.9,313.6,314.0); tint(f,cam,'bna_1812',RED,(.64+ner)*(1-born))
    if born>0 and west<1: tint(f,cam,'s4_can67',RED,.72*born*(1-west) if west<1 else 0)
    if west>0 and t<372.9: tint(f,cam,'canada',RED,.70*west)
    if not e_:
        if 343.9<t<349.6 : tint(f,cam,'s4_west',(70,90,225),(.50+.10*np.sin(t*6))*bump(t,344.2,344.9,349.0,349.5))
        if t>343.15 and t<372.9: tint(f,cam,'s4_alaska',USA,.72*ease(t,343.2,343.45))
def render(T):
    if T0I<=T<T1I and insert_ok(): return insert(T)
    return scene(T)
def insert(T):
    import seq; f=seq.frame(ROOT+'/work/train/f_%03d.png',(T-T0I)*60,210)
    if f is None: return scene(T)
    f=f[...,:3]
    if f.shape[:2]!=(H,W): f=cv2.resize(f,(W,H),interpolation=cv2.INTER_CUBIC)
    f=f.copy(); k=max(1-ease(T,T0I,T0I+.16),ease(T,T1I-.10,T1I)*.55)
    return cv2.addWeighted(f,1-k,np.full_like(f,(200,232,250)),k,0) if k>0 else f
def scene(t):
    cam=TR.at(t); imp=0.; today=t>378.45; wp=clamp((t-378.45)/.75)
    if t<378.45 or wp>=1: f=base(cam,t,'today' if today else 'sepia')
    else: f=air.map_wipe(base(cam,t,'sepia'),base(cam,t,'today'),wp,angle=-12)
    f=mblur(f,TR.at,t); nk=nightk(t)
    air.clouds(f,cam,t,.30,7,part='cloud',edge=.75,a=(.9 if cam.w>1500 else .55)*(1-.9*min(1,nk*1.3)))
    if nk>0: night(f,nk)
    for a,b,fn in ACTS:
        if a<=t<b: imp=max(imp,fn(f,cam,t) or 0.)
    f=shake(f,min(1.3,imp),t); st='today' if today else 'sepia'; colour.grade(f,st); air.vignette(f,.55+.15*(nk>.5))
    if not today: air.film_dust(f,t,.4*(1-min(1,nk)))
    if T0I-.08<t<T0I+.12 and insert_ok() or T1I<=t<T1I+.2 and insert_ok(): k=(1-ease(t,T1I,T1I+.2))*.55 if t>=T1I else ease(t,T0I-.08,T0I); f=cv2.addWeighted(f,1-k,np.full_like(f,(200,232,250)),k,0)
    return f
def base(cam,t,st):
    f=ground(cam,t,st)
    if t<372.35: lands(f,cam,t)
    air.clouds(f,cam,t,.30,7,part='shadow',shadow=.3*(1-min(1,nightk(t))))
    if 349.3<t<351.9:
        h=230*spring(t,349.32,1.5,5.5)*(1-ease(t,351.2,351.85))
        if h>4: slab(f,cam,'s4_can67',h,RED,RED_S)
    if t>=372.35: blocks(f,cam,t)
    elif t>352.75: rails(f,cam,t)
    return f
# ------------------------------------------------------------------ steel, cracks
@lru_cache(1)
def cuts(): z=np.load(ROOT+'/work/cache/s4_cuts.npz'); return z['a'],z['b'],z['c']
def rails(f,cam,t):
    head=strain(t)+6
    if t>364: head=min(LINE[1],strain(t)+10)
    rail(f,cam,0,head)
def gap(t): return 1.15*ease(t,373.35,374.95)*(1-ease(t,376.05,377.0))+.05*np.sin(t*31)*bump(t,373.35,373.5,374.6,375.0)
def blocks(f,cam,t):
    """Canada as one block, then broken in four, then stitched"""
    tint(f,cam,'usa_lower48',USA,.62); tint(f,cam,'s4_alaska',USA,.72); g=gap(t); up=ease(t,372.4,373.0); hz=150*up*(1+.9*ease(t,378.75,379.4)*(1-ease(t,380.5,381.2))); hu=20+820*ease(t,381.3,382.2)+60*np.sin((t-381.3)*3)*ease(t,381.9,382.6)
    if t<372.95: tint(f,cam,'canada',RED,.7)
    if up<.02: return
    if abs(g)<.004: slab(f,cam,'canada',hz,RED,RED_S)
    else:
        w=cam.w; r=np.radians
        for n,dx,dy,z,k in(('s4_p1',-95,-70,1.0,1),('s4_p0',-330,40,1.35,0),('s4_p2',95,60,.8,2),('s4_p3',380,-50,1.2,3)):
            b=.5+.5*np.sin(t*2.2+k*1.9); c2=Cam(cam.cx-dx*g,cam.cy-(dy+18*b)*g,cam.w,TT(t)[0],TT(t)[1]); slab(f,c2,n,max(8,hz*(1+(z-1)*g*1.6)),RED,RED_S)
    if t>375.55:
        s1=LINE[1]*ease(t,375.6,377.35); 
        if s1>10: rail(f,cam,0,s1,glow=.55*bump(t,376.0,376.4,378.0,378.6),z=hz+6)
    if t>381.25: slab(f,cam,'usa_lower48',hu,USA,USA_S)
def TT(t): v=TR.raw(t); return v[3],v[4]+.3*np.sin(t*.63+1)
# ================================================================== ACTS (foreground)
def a_army(f,cam,t):
    imp=0.
    if t>305.2: crowd(f,cam,t,305.2,308.2,313.95)
    if t<306.3: k=ease(t,305.75,306.2); imp=pp.year_reel(f,1865,t,304.04,960,330-640*k*k,300,roll=.85); (air.dust(f,960,480,304.04,t,.9,seed=2) if 304.04<t<305 else None)
    if 306.0<t<308.2: pp.pop(f,tx('CIVIL WAR *OVER*',size=100),1330,165,135,t,305.95,307.95,'swing',rot=-2+1.2*np.sin(t*2))
    if 308.1<t<310.2: pp.counter(f,1000000,t,308.28,.55,960,170-420*ease(t,309.75,310.1)**2,165,suffix='SOLDIERS')
    if t>309.7:
        x,y,_=pt(cam,(1560,430)); q=clamp((t-309.78)/.2); h=330*(1-ease(t,311.2,311.45))
        if h>4:
            y0=y-(1-q*q)*800; blob(f,x,y,h*.42,h*.07,.45*q); kn=max(hit(t,310.12,14),hit(t,310.36,14),hit(t,310.60,14)); pp.draw_door(f,x+5*kn*np.sin(t*90),y0,h,0.,t); imp=max(imp,hit(t,309.98)*.8)
            if t<310.9: air.dust(f,x,y,309.98,t,.8,seed=5)
            for i,(tk,dx,dy) in enumerate(((310.12,-250,-250),(310.36,255,-310),(310.60,-270,-90))): pp.pop(f,tx('KNOCK!','word',76),x+dx,y+dy,84,t,tk,311.0+i*.05,'pop',rot=(-9,7,-4)[i])
    if t>311.0:
        k=ease(t,314.35,314.7); x,y=1000,365-660*k*k
        if t>311.0: j=(5*np.sin(t*57) if t>312.8 else 0); FC('canada').draw(f,x+j,y,215,t,[(-9,'curious'),(312.80,'shocked'),(313.45,'cold'),(314.05,'curious')],look=(0,.9),scale=outback(t,311.02,.34)); 
        if 312.85<t<313.9: sweat(f,x,y,t,312.85,84)
        if t>311.5:
            for i,(c,px,h) in enumerate(((5,470,235),(0,1490,250),(4,1640,175))): s=outback(t,311.55+i*.14,.3)*(1-ease(t,313.7+i*.05,313.95+i*.05)); jj=(4+i)*np.sin(t*(47+9*i))*(t>312.9); blob(f,px,480+i*6,h*.3*s,h*.07*s,.35); pp.draw_civilian(f,c,px+jj,480+i*6,h,t,scale=s) if s>.02 else None
    return imp
def a_1866(f,cam,t):
    imp=0.
    if t<316.5:
        k=ease(t,316.0,316.35); pp.pop(f,tx('1866',size=170),960+1300*k*k,250,250,t,314.88,None,'drop',rot=-3+1.4*np.sin(t*2)); imp=hit(t,315.08)*.5 if t>315.08 else 0
        (air.sparks(f,960,330,315.08,t,1.1,seed=3) if t<316 else None)
    # a green cap looks out from behind the plate
    if 316.5<t<318.75:
        out=ease(t,318.45,318.75); up=(.55*ease(t,317.1,317.25)*(1-ease(t,317.45,317.55))+ease(t,317.75,317.95))*(1-out); x,y=960,560
        if up>0:
            im=A.bank('fenian')[4]; im=im[:int(im.shape[0]*.56)]; h=430; Y0=int(y-40); r_=f[Y0:Y0+540].copy(); sprite(f,im,x+20*np.sin(t*9)*(t>317.95),Y0-h*up+h*.02+8,h,anchor=(.5,0.),flip=317.45<t<318.15); f[Y0:Y0+540]=np.where(0,r_,r_); 
        pp.pop(f,lab('BUFFALO',110),x,y,190,t,316.62,318.5,'drop',rot=1.2*np.sin(t*2)); 
        if 317.2<t<318.7: [pp.pop(f,A_q(),x+dx,300+i*30,190,t,317.35+i*.42,318.5,'spin',rot=9*np.sin(t*3+i)) for i,dx in enumerate((-430,430))]
    return imp
@lru_cache(1)
def A_q(): return pp.stamp('?',220,('#2f9a4c','#14522a'),'#ffd93b',5.)
R_=np.random.default_rng(3); FEN=[(1292+(i%7)*35+R_.uniform(-8,8),753+(i//7)*30-(i%7)*4+R_.uniform(-5,5),R_.uniform(.9,1.1),R_.random()) for i in range(21)]
LAND=[(1212+(i%5)*36+(i//5)*17+R_.uniform(-5,5),646-(i//5)*30-(i%5)*3+R_.uniform(-4,4),R_.uniform(.9,1.1),R_.random()) for i in range(10)]
def boats(f,cam,t,t0,t1,back=False):
    L=[]
    for i in range(3):
        k=ease(t,t0+i*.12,t1+i*.10); k=clamp(k); a,b=np.array([1262.+i*64,758.-i*33]),np.array([1258.+i*60,676.-i*16]); p=a+(b-a)*(1-k if back else k); L.append((p,i))
    for p,i in L:
        x,y,k=pt(cam,p); s=outback(t,t0-.25+i*.07,.28)*(1-ease(t,t1+.1+i*.08,t1+.35+i*.08))
        if s<.03: continue
        h=165*s
        for r_ in range(3): z=(t*1.1+r_/3+i*.2)%1; air.ring(f,x+(30 if not back else -30)*z,y,60+110*z,(255,246,226),5,.45*(1-z)*s,.28)
        sprite(f,A.boat(int(t*17)+i*4),x,y+h*.10+4*np.sin(t*5+i*2),h,rot=3.5*np.sin(t*4.1+i*2),flip=back,anchor=(.5,.9))
def a_fen(f,cam,t):
    imp=0.
    if t<322.4:
        go=lambda i:1-ease(t,321.55+(i%5)*.08,321.8+(i%5)*.08); fen(f,cam,t,[(x,y,172*z,1.1+.3*p,p,(i%3==0),.05,outback(t,318.75+i*.045,.28)*go(i)) for i,(x,y,z,p) in enumerate(FEN)])
        pp.counter(f,1000,t,318.95,.6,640,165-420*ease(t,321.4,321.75)**2,165,suffix='FIGHTERS')
        if t>320.9: pp.pop(f,pp.stamp('FENIANS',170,('#2f9a4c','#14522a'),'#ffe9a8',-3.),1452,215,215,t,321.0,322.6,'drop',rot=1.5*np.sin(t*2))
        if 320.2<t<322.3: [pp.pop(f,A.img('clover'),x,y,130,t,320.25+i*.13,321.5,'spin',rot=14*np.sin(t*3+i)) for i,(x,y) in enumerate(((120,430),(1790,430)))]
    if 321.6<t<323.9: boats(f,cam,t,321.85,323.0)
    if t>322.85:
        out=ease(t,324.35,324.7); fen(f,cam,t,[(x,y,190*z,1.2,p,(i%2==0),.16 if t>323.7 else .04,outback(t,322.95+i*.05,.28)*(1-out)) for i,(x,y,z,p) in enumerate(LAND)])
        for i,tk in enumerate((323.82,324.0,324.14)):
            if tk<t<tk+.7:
                x,y,_=pt(cam,LAND[(1,4,7)[i]][:2]); y-=250; air.sparks(f,x,y,tk,t,.8,seed=i); steam(f,x+40*(t-tk),y-60-110*(t-tk),110+300*(t-tk),.9*(1-(t-tk)/.7),i); imp=max(imp,hit(t,tk,14)*.5)
    return imp
def scales(f,x,y,h,t,tl,left=1.,right=1.):
    """balance: tl = tilt deg (+ = left goes down). left Canada, right the harp"""
    k=h/600; a=np.radians(-tl); L=390*k; top=y-h*.88; 
    for sd,im,q,hh in((-1,'bna',left,150),(1,'harp',right,250)):
        ex,ey=x+sd*L*np.cos(a),top+sd*L*np.sin(a); sw=3*np.sin(t*2.6+sd); hp=250*k; sprite(f,A.img('pan'),ex,ey-4,hp,rot=sw,anchor=(.5,.03))
        if q>0: X=ex-np.sin(np.radians(sw))*hp*.7; Y=ey+hp*.80-(1-q)*700; sprite(f,A.img(im),X,Y,hh*k*1.05,rot=sw+3*np.sin(t*3),anchor=(.5,.93),a=min(1,q*4))
    sprite(f,A.img('stand'),x,y,h,anchor=(.5,.97)); sprite(f,A.img('beam'),x,top,130*k*1.05,rot=-tl)
def a_plan(f,cam,t):
    imp=0.
    if t<326.0: pp.pop(f,tx('THE *PLAN*?',size=130),960,190,200,t,324.72,325.75,'swing',rot=2*np.sin(t*2.4))
    # Canada is lifted off the map and carried to the pan
    x0,y0,_=pt(cam,(1800,100)); g=ease(t,326.1,327.25); X,Y=mix(x0,640,g),mix(y0,540,g)-240*np.sin(np.pi*g); sc=outback(t,325.62,.36)
    land_=t>327.25
    if t>326.75:
        o=ease(t,329.0,329.35); s=outback(t,326.8,.36)*(1-o); tl=mix(0,13*spring(t,327.27,1.1,3.2),t>327.27)-26*spring(t,328.42,1.0,3.)*(t>328.42)+1.4*np.sin(t*2)
        if s>.03: scales(f,960,960+600*o,680*s,t,tl,1. if land_ else 0.,ease(t,328.02,328.38) if t>328.02 else 0.); imp=max(imp,hit(t,327.27)*.3,hit(t,328.4)*.4)
        if 328.38<t<329.2: air.sparks(f,1390,500,328.4,t,1.1,(120,235,150),seed=6)
    if not land_:
        if sc>0:
            h=mix(330,175,g); 
            if t<326.6: air.ring(f,X,Y,120+500*ease(t,325.7,326.3),(150,235,150),10,.8*(1-ease(t,325.9,326.4)),.6)
            sprite(f,A.img('bna'),X,Y,h*sc*(1+.04*np.sin(t*9)),rot=-10*np.sin(np.pi*g)+3*np.sin(t*5))
            for i in range(4): a_=t*1.6+i*1.571; A.draw_man(f,'fenian',X+np.cos(a_)*h*1.0,Y+h*.55+np.sin(a_)*h*.18,150*sc*(1-g*.5),t,i*.2,1.3,np.sin(a_)>0) if g<.55 and t>325.85 else None
    if t>326.9:
        o=ease(t,329.0,329.35); FC('britain').draw(f,330-700*o*o,330,200,t,[(-9,'bored'),(328.45,'shocked')],look=(.7,.4),scale=outback(t,327.55,.34),talk=False)
    if t>327.7:
        xi,yi,k=pt(cam,IRE); gl=ease(t,328.15,328.4)*(1-ease(t,329.05,329.3))
        if gl>0:
            pp.glow(f,xi,yi,330,(90,230,110),.75*gl); [air.ring_world(f,cam,IRE[0],IRE[1],150+520*z,(140,240,150),12,(1-z)*gl) for z in(((t*1.1)%1),((t*1.1+.5)%1))]
            pin(f,pp.label('IRELAND',80,('#2f9a4c','#14522a')),xi,yi,105,t,328.2,329.05,60)
    return imp
def a_battle(f,cam,t):
    imp=0.; nk=sky_cycle(t); back=ease(t,333.45,333.75)
    if t<334.6:
        sit=331.35<t<333.2
        for i,(tx0,ty0) in enumerate(((1200,588),(1392,580))): 
            s=outback(t,331.4+i*.12,.3)*(1-ease(t,333.3,333.5)); x,y,_=pt(cam,(tx0,ty0)); (blob(f,x,y,150*s,22*s,.35),sprite(f,A.img('tent'),x,y,215*s,anchor=(.5,.95),flip=i==1)) if s>.02 else None
        joy=.30*bump(t,330.15,330.3,331.2,331.5); gone=lambda i:1-ease(t,333.45+(i%5)*.06,333.65+(i%5)*.06)
        fen(f,cam,t,[(x,y,195*z,.35 if sit else 1.3,p,(i%2==0),joy+.02,outback(t,329.6+i*.02,.2)*gone(i)) for i,(x,y,z,p) in enumerate(LAND)])
        if sit: x,y,_=pt(cam,(1296,668)); air.draw_flame(f,x,y,150*bump(t,331.4,331.6,333.0,333.2)+1,t,3,1.,.5+.5*nk)
        if t<331.4: 
            pp.draw_stamp(f,pp.stamp('1 WIN!',190,('#2f9a4c','#14522a'),'#ffe9a8',-4.),960,150,215*(1-ease(t,331.1,331.3)),t,330.6,rot=1.5*np.sin(t*3)); [confetti(f,x,820,330.66,t,70,i) for i,x in enumerate((260,1660))]; imp=hit(t,330.73)*.6 if t>330.73 else 0
        for i,(a,b) in enumerate(((331.55,332.25),(332.35,333.3))): pp.pop(f,tx(f'DAY *{i+1}*',size=120),960,180,190,t,a,b,'spin')
        # sun and moon race over the sky
        if 331.35<t<333.0:
            u=((t-331.4)/.95)%1; a_=np.pi*(1.08-1.16*((u*2)%1)); x,y=960+820*np.cos(a_),470-330*np.sin(a_); moon=nk>.35
            pp.glow(f,x,y,170 if not moon else 130,(120,215,255) if not moon else (255,225,190),.8); cv2.circle(f,(int(x),int(y)),46 if not moon else 38,(150,232,255) if not moon else (250,244,236),-1,cv2.LINE_AA)
        if 333.55<t: boats(f,cam,t,333.6,334.6,True)
        if 333.6<t: pp.pop(f,tx('OK, *BYE!*',size=110),960,190,170,t,333.72,334.45,'swing',rot=3*np.sin(t*4))
    return imp
GAPS=[(2060,235),(1690,330),(1210,480),(120,160),(-420,180)]
def a_point(f,cam,t):
    imp=0.; L=border(); 
    g=ease(t,336.0,336.9)*(1-ease(t,339.75,340.2))
    if g>0:
        x,y,_=cam.project(L[:,0],L[:,1],0); air.glow_path(f,np.stack([x,y],1),(255,255,255),7,.85*g,closed=False,t=t)
    if 334.95<t<336.75: FC('canada').draw(f,960,300-700*ease(t,336.4,336.75)**2,225,t,[(-9,'curious'),(335.3,'shocked'),(335.95,'sad')],look=(0,.8),scale=outback(t,334.98,.34))
    if t>336.5:
        for i,(bx,by) in enumerate(GAPS):
            q=ease(t,336.75+i*.10,337.55+i*.10); o=1-ease(t,339.65,340.0)
            if q>.02 and o>0: P=np.array([(bx+90,by+430),(bx+30,by+180),(bx-10,by-60),(bx-90,by-330)],float); air.arrow(f,cam,P,max(.05,q),0,o,width=105,color=USA,t=t,lift=50,thick=22)
    if 336.2<t<338.35: pp.pop(f,tx('EASY TO *ENTER*',size=115),960,165,165,t,336.75,338.2,'slide',rot=-1.5+np.sin(t*2))
    if t>337.95:
        # one single guard for the whole line: he shrinks with the map
        x,y,k=pt(cam,(560,205)); h=clamp(k*330,54,480)*outback(t,337.98,.3)*(1-ease(t,340.0,340.25)); jx=7*np.sin(t*37) if t>338.4 else 0
        if h>5: blob(f,x,y,h*.3,h*.06,.4); pp.draw_redcoat(f,x+jx*h/480,y,h,t,'musket',False); 
        if h>5 and t>338.9: pp.pop(f,tx('1 GUARD',size=90),x,y-h-75,105,t,338.95,339.95,'pop')
        pp.pop(f,tx('HARD TO *DEFEND*',size=115),960,900,165,t,338.62,340.0,'slide',rot=1.2*np.sin(t*2))
    return imp
@lru_cache(1)
def border():
    L=max(shapes.border_lines('usa_canada'),key=lambda l:len(l) if np.ptp(l[:,0])>2500 else 0); L=np.asarray(L,float); return L[::max(1,len(L)//260)]
def a_alaska(f,cam,t):
    imp=0.; pp.pop(f,tx('MARCH *1867*',size=120),470,160,180,t,340.7,343.0,'drop',rot=-2+1.2*np.sin(t*2)) if t<343.4 else None
    if 341.8<t<344.75:
        o=ease(t,344.25,344.7); FC('usa').draw(f,1530+800*o*o,730,225,t,[(-9,'marching'),(342.8,'point'),(343.4,'proud')],look=(-.8,-.4),scale=outback(t,341.95,.34),talk=False)
    xa,ya,_=pt(cam,ANC)
    if 342.1<t<344.0:
        for i in range(12):
            q=clamp((t-342.75-i*.045)/.5)
            if 0<q<1: x,y=mix(1430,xa,q),mix(700,ya,q)-330*np.sin(np.pi*q); sprite(f,pp.img('coin'),x,y,96,rot=360*q+i*40)
        s=outback(t,342.35,.3)*(1-ease(t,342.75,342.95)); sprite(f,A.img('bag'),1330,560,210*s,rot=8*np.sin(t*11)) if s>.02 else None
    if t>343.1:
        o=ease(t,344.5,344.75); k=1-o
        for i in range(2):
            z=clamp((t-343.28-i*.14)/.6); air.ring_world(f,cam,ANC[0],ANC[1],100+900*z,(120,225,255),16,1-z) if 0<z<1 else None
        if k>.03: pp.draw_stamp(f,A.img('sold'),xa+30,ya+10,195*k,t,343.18,rot=-7+3*np.sin(t*2.2)); imp=hit(t,343.31)*1. if t>343.31 else 0; (air.sparks(f,xa,ya,343.31,t,1.6,seed=4) if t<344.1 else None)
        if t<345.2: pp.pop(f,tx('$7.2 *MILLION*',size=100),xa+60,ya+200,135,t,343.62,344.6,'swing')
    return imp
def a_vice(f,cam,t):
    """steel jaws close on the west from Alaska and from the south"""
    imp=0.; o=ease(t,348.05,348.45); sq=.0
    if t<344.6: return 0.
    q=ease(t,346.15,346.75)+.35*ease(t,346.9,347.35)+.3*ease(t,347.5,347.85); buzz=(5*np.sin(t*71)*(t>346.9))*(1-o)
    A1,A2=pt(cam,(-1950,-1650)),pt(cam,(-1000,130)); c=pt(cam,(-1230,-620)); 
    d=np.array([A1[0]-c[0],A1[1]-c[1]]); d/=np.hypot(*d); an=np.degrees(np.arctan2(d[0],-d[1])); far=1500*(1-ease(t,345.55,346.15))+1500*o; r=mix(500,262,clamp(q/1.65))
    # the west trembles, one worried flag in the middle
    s=outback(t,345.0,.34)*(1-ease(t,348.0,348.25)); 
    if s>.02:
        j=(4+7*clamp(q-1)*1.5)*np.sin(t*63); sz=mix(190,150,clamp(q/1.65)); FC('canada').draw(f,c[0]+j,c[1],int(sz),t,[(-9,'curious'),(346.0,'shocked'),(347.2,'cold')],look=(-.6,-.6) if t<346.2 else (0,.7),scale=s)
        if t>346.4: sweat(f,c[0],c[1],t,346.4,70)
    if t>345.55:
        sprite(f,A.img('jaw'),c[0]+d[0]*(r+far)+buzz,c[1]+d[1]*(r*.82+far),205,rot=an,anchor=(.5,.5)); sprite(f,A.img('jaw'),c[0]-buzz,c[1]+r*.86+far,205,rot=180,anchor=(.5,.5)); imp=max(hit(t,346.7)*.7,hit(t,347.3)*.5)*(t<348)
    if 344.7<t<346.4:
        for i,(p,a_) in enumerate((((-1980,-1500),((-2350,-2250),(-2100,-1800),(-1820,-1330),(-1500,-1000))),((-1000,200),((-1150,900),(-1130,500),(-1180,100),(-1240,-300))))):
            g=ease(t,344.95+i*.5,345.45+i*.5); air.arrow(f,cam,np.array(a_,float),max(.04,g),0,(1-ease(t,346.05,346.35))*(g>0),width=190,color=USA,t=t,lift=60,thick=26)
    if 346.6<t: pp.pop(f,tx('*SQUEEZED*',size=120),1400,190,175,t,346.86,348.0,'pop',rot=1.5*np.sin(t*13))
    return imp
def a_born(f,cam,t):
    imp=0.; x,y=520,560
    T=(348.12,348.42,348.70,348.95,349.24)
    if t<351.4:
        out=ease(t,350.9,351.25)
        for i in range(4,-1,-1):
            if i<4:
                u=t-T[i+1]
                if u>.6 or t<T[0]-.05: continue
                if u<=0:
                    if t>=T[i]-.02 or i==0: sprite(f,A.img(f'cal{i}'),x,y,470*outback(t,T[0]-.05,.28),rot=-3)
                else: sprite(f,A.img(f'cal{i}'),x-900*u*u*2-500*u,y-700*u+900*u*u,470,rot=-3-150*u)
            elif t>T[4]-.3 and t>=T[3]: e=hit(t,T[4],8); sprite(f,A.img('cal4'),x-900*out*out,y,470*(1+.16*e*np.cos((t-T[4])*30)),rot=-3+2*np.sin(t*2))
    if t>349.3:
        imp=hit(t,349.40)*1.1 if t>349.4 else 0; cx,cy,_=pt(cam,(1700,150),230); o=ease(t,351.0,351.35)
        air.rays(f,1180,420,t,air.GOLD,.55*bump(t,349.35,349.6,350.8,351.2),15,1300,60)
        FC('canada').draw(f,1230+0*o,400,235,t,[(-9,'shocked'),(349.75,'proud'),(350.4,'wave'),(351.1,'point')],look=(0,.2) if t<351.1 else(.4,.7),scale=outback(t,349.36,.36)*(1-ease(t,352.2,352.45)))
        if t<351.2: pp.pop(f,A.img('cake'),1560,560,255,t,349.75,350.95,'drop',rot=2*np.sin(t*4)); pp.pop(f,tx('HAPPY *BIRTHDAY!*',size=110),1130,860,165,t,350.1,351.0,'swing',rot=1.5*np.sin(t*3))
        [confetti(f,a,b,c,t,80,i,1.1) for i,(a,b,c) in enumerate(((150,1000,349.42),(1780,1000,349.55),(960,1050,350.2)))]
        for i,(fx,fy,ft) in enumerate(((760,230,349.62),(1700,200,349.95),(960,140,350.3),(1500,120,350.62))): air.sparks(f,fx,fy,ft,t,1.5,((60,60,255),(255,255,255),air.GOLD)[i%3],seed=20+i,up=.1,dur=.9) if ft<t<ft+1 else None
    if 351.4<t<353.2:
        o=ease(t,352.75,353.05); FC('usa').draw(f,400-700*o*o,830,215,t,[(-9,'proud'),(352.75,'shocked')],look=(.6,-.5),scale=outback(t,351.55,.34),talk=351.7<t<352.4)
    return imp
def loco_in(t): return sMTL-420*(1-ease(t,352.3,352.8)) if t<352.8 else strain(t)
def scenery(f,cam,t,front):
    """things standing beside the line, sorted against it (front = nearer than the track)"""
    s=strain(t); r=np.random.default_rng(77); L=[]
    for i in range(46): L.append(('pine',sSUD-230+i*31+r.uniform(-9,9),(-1 if i%3 else 1)*r.uniform(26,95),r.uniform(130,215)))
    for i in range(26): L.append(('wheat',sWPG+60+i*42+r.uniform(-9,9),(-1 if i%2 else 1)*r.uniform(38,130),r.uniform(130,190)))
    for i in range(4): L.append(('elev',sWPG+150+i*270,-85,300))
    for i in range(17): L.append((f'peak{i%3}',sCAL+50+i*27+r.uniform(-6,6),(-1 if i%4 else 1)*r.uniform(62,120)-(0 if i%4 else -75),r.uniform(300,440)*(1 if i%4 else .72)))
    L.append(('moose',sMAR-105,-46,230)); L.append(('peak1',sCRA+70,-90,420)); L.append(('peak0',sCRA-60,-120,460)); o=[]
    for n,ss,off,h in L:
        if (off>0)!=front or abs(ss-s)>1500: continue
        p=LINE[0](ss); x,y,k=pt(cam,p+np.array([0,off])); 
        if not(-300<x<W+300 and 0<y<H+h): continue
        h*=clamp(k/2.35,.35,1.25); tp=np.clip((W+120-x)/420,0,1) if t<360.4 else 1; tp=1-(1-tp)**3; tp*=bump(t,353.4,353.7,360.7,361.1) if not n.startswith('peak') else bump(t,358.55,358.8,361.45,361.8)
        o.append((y,x,n,h*tp,ss))
    for y,x,n,h,ss in sorted(o):
        if h<6: continue
        im=A.peak(int(n[4])) if n.startswith('peak') else A.img(n); sw=(3.5*np.sin(t*2.6+ss) if n=='wheat' else 1.3*np.sin(t*1.7+ss) if n=='pine' else 6*np.sin(t*6) if n=='moose' else 0); blob(f,x,y,h*.33,h*.05,.3); sprite(f,im,x,y,h,rot=sw,anchor=(.5,.96),flip=n=='moose' and t>355.95)
def a_ride(f,cam,t):
    imp=0.; hh=150 if t<357.45 else 158
    if 353.3<t<361.8: scenery(f,cam,t,False)
    if t>353.35 and t<357.6:
        for i,(ws,tb) in enumerate(WALLS):          # walls of the Shield: fuse, blast, two halves thrown apart
            x,y,k=pt(cam,LINE[0](ws)); u=t-tb; h=(300,330,430)[i]*clamp(k/2.2,.5,1.2)
            if not -900<x<W+900: continue
            if u<0: blob(f,x,y+20,h*.9,h*.09,.4); sprite(f,A.rock(),x,y+26,h,anchor=(.5,.95)); s=outback(t,tb-.75,.25); sprite(f,A.img('dyna'),x+h*.12,y+34,150*s,rot=5*np.sin(t*30),anchor=(.5,.95)); air.sparks(f,x+h*.2,y-125,np.floor(t*9)/9,t,.35,seed=int(t*9)) if s>.5 else None
            elif u<1.15:
                e=1-np.exp(-3.2*u); a=1-ease(u,.55,1.1)
                for sd,n in((-1,'l'),(1,'r')): sprite(f,A.rock(n),x+sd*(h*.5+h*1.5*e),y+26-h*1.1*u*(1-u*.9),h,rot=sd*38*e,anchor=(.5,.95),a=a)
        for i,(ws,tb) in enumerate(WALLS):
            x,y,k=pt(cam,LINE[0](ws)); u=t-tb; h=(300,330,430)[i]
            if 0<=u<1.4 and -900<x<W+900:
                if u<.12: pp.glow(f,x,y-h*.4,900,(150,225,255),1.3*(1-u/.12))
                P=np.stack([x+np.linspace(-h*.8,h*.8,14),y-h*(.25+.5*np.random.default_rng(i).random(14))],1); air.crumble(f,P,tb,t,(98,100,112),34,.05,300,seed=i); air.dust(f,x,y,tb,t,1.7,col=((222,230,238),(168,176,190),(104,108,122)),seed=i+3); air.sparks(f,x,y-h*.4,tb,t,2.2,(70,170,255),seed=i+9); imp=max(imp,hit(t,tb,5)*(1.,1.,1.3)[i]) 
            if 0<u<.75: pp.pop(f,tx('BOOM!','word',150),clamp(x+(-330 if i%2 else 330),360,1560),max(170,y-h*1.15),180+30*i,t,tb,tb+.55,'pop',rot=(-8,7,-6)[i])
    if 365.3<t<367.1:
        L_=LINE[0](np.linspace(0,min(LINE[1],strain(t)+10),150)); x,y,_=cam.project(L_[:,0],L_[:,1],0); air.glow_path(f,np.stack([x,y],1),(140,225,255),9,bump(t,365.5,366.0,366.6,366.95),closed=False,t=t)
    if t>352.2 and t<361.35 or 363.9<t<366.2:
        big=clamp(1700/cam.w,.42,1.); h=(hh if t>353.2 else mix(330,hh,ease(t,352.95,353.5)))*(big if t>364 else 1); 
        if t>361: h*=1-ease(t,361.05,361.3) if t<363 else 1
        train(f,cam,t,h,sf=loco_in if t<353.2 else strain,cars=('box','flat','coach','coach') if t>352.9 else ('box','coach')); imp=max(imp,hit(t,352.8)*.9*(t>352.8))
        if 352.75<t<353.7:
            x,y,_=pt(cam,LINE[0](loco_in(t)))
            for i in range(7): z=clamp((t-352.78-i*.03)/.8); steam(f,x-h*.5+(i-3)*150*z,y-h*(1.1+.7*z)-abs(i-3)*-14*z,h*(.4+.9*z),(1-z)*.95*(z>0),i)
        if 352.7<t<353.8: pp.pop(f,tx('*A RAILWAY!*',size=130),600,170,190,t,352.76,353.6,'drop',rot=-2+1.5*np.sin(t*6))
    if t>353.3 and t<361.8: scenery(f,cam,t,True)
    if 357.45<t<360.4:
        for a,b,s_ in((357.55,358.65,'PRAIRIES'),(359.05,359.98,'ROCKY MOUNTAINS')): pp.pop(f,lab(s_,80,0 if s_[0]=='R' else 2),960,150,130,t,a,b,'slide',rot=1.2*np.sin(t*2))
    if t>364.3 and t<367.1:
        if t>365.3:
            for p,tt in(((-2900,-250),365.75),((3150,350),365.95)):
                a_=bump(t,tt-.2,tt+.1,366.6,366.95); air.wave_rings(f,cam,p[0],p[1],t,600,4,a=a_) if a_>0 else None; x,y,_=pt(cam,p); pp.pop(f,lab('PACIFIC' if p[0]<0 else 'ATLANTIC',80),clamp(x,230,1690),y,120,t,tt,366.65,'pop')
        if t>365.5 and t<366.7: x,y,_=pt(cam,VAN); air.sparks(f,x,y,366.0,t,1.,seed=2)
    return imp
HITS=(362.10,362.62,363.20)
def a_spike(f,cam,t):
    imp=0.; pp.year_reel(f,1885,t,360.86,960,235-560*ease(t,361.45,361.8)**2,250,roll=.62) if t<361.9 else None; imp=hit(t,360.9)*.8 if 360.9<t<361.6 else 0
    if t<361.45: return imp
    if 361.45<t<364.15:
        k=ease(t,361.45,361.95); o=ease(t,363.75,364.12); z=1.0+.10*ease(t,361.9,363.4); yb=752+900*(1-k)+950*o*o; x=960-40*(t-362.6); f[:]=cv2.addWeighted(f,1-.8*k*(1-o),cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(f,(480,270),interpolation=cv2.INTER_AREA),(0,0),3),(W,H)),alpha=.72),.8*k*(1-o),0); bed=A.img('bed'); e=max(hit(t,h,12) for h in HITS); sprite(f,bed,x,yb+6*e,770*z,anchor=(.5,.5)); n=sum(ease(t,h,h+.05) for h in HITS); X,Y=x-96*z,yb+140*z
        sh=A.img('spike'); d=(0,95,185,268)[0]+[0,95,185,268][int(min(3,n))]*1. if n==int(n) else np.interp(n,[0,1,2,3],[0,95,185,268]); hs=430*z; top=Y+60*z-hs+d*z; c=int(clamp((Y+62*z-top)/hs)*sh.shape[0]); sprite(f,sh[:max(30,c)],X+96*z,top,hs*max(30,c)/sh.shape[0],anchor=(.5,0.),rot=0)
        # hammer: big round swing, the head lands on the spike
        q=[(h-.40,-0.,h) for h in HITS]; an=62.
        prev=HITS[0]-.5
        for h in HITS: 
            if t<h: u=clamp((t-prev)/(h-prev)); up=ease(u,0,.62); dn=clamp((u-.66)/.34)**2.2; an=74*up*(1-dn); break
            prev=h
        else: u=t-HITS[-1]; an=10*ease(u,.05,.3)
        hx_,hy=X+96*z,top+18*z; hm=A.img('hammer'); px,py=hx_+500*z,hy-60*z; r=np.radians(an); sprite(f,hm,px,py+18*z,300*z*1.25*(hm.shape[0]/480)*.9,rot=an,anchor=(.93,.5)) if t<364.1 else None
        for i,h in enumerate(HITS):
            if h<t<h+.8: air.sparks(f,hx_,hy,h,t,(1.,1.2,2.4)[i],seed=i+30); imp=max(imp,hit(t,h,9)*(.6,.7,1.3)[i])
        if t>363.2:
            pp.glow(f,hx_,hy,520,(140,220,255),.9*hit(t,363.2,3)); [air.ring(f,hx_,hy,900*(1-(1-w_)**3),(200,240,255),16,1-w_) for w_ in(clamp((t-363.2)/.6),) if 0<w_<1]
            pp.pop(f,tx('THE LAST *SPIKE*',size=130),960,170,200,t,363.22,363.95,'drop',rot=1.2*np.sin(t*2))
    return imp
_r=np.random.default_rng(600); LA=dict(s=np.sort(_r.uniform(sCAL-620,sVAN-10,600)),o=_r.uniform(-1,1,600),p=_r.random(600),v=_r.uniform(.75,1.25,600),d=_r.random(600))
def a_night(f,cam,t):
    """15,000 lamps build the line in the dark; then 600 of them leave it, one light for each life"""
    tk=ease(t,366.75,367.3)*(1-ease(t,372.0,372.45))
    if tk<=0: return 0.
    s=LA['s']; p=LINE[0](s); n=np.zeros((H//2,W//2),np.uint8)
    r=np.random.default_rng(4); m=1500; ss=r.uniform(sCAL-900,sVAN,m); q=LINE[0](ss); wv=t*(.5+.5*r.random(m))+r.random(m)*6; x,y,k=cam.project(q[:,0]+r.uniform(-15,15,m),q[:,1]+r.uniform(-17,17,m)+3*np.sin(wv),0); on=ease(t,366.9,368.3); lit=(ss<sCAL-900+(sVAN-sCAL+900)*on)
    dim=1-.62*ease(t,370.0,371.0); tw=.65+.35*np.sin(t*2+r.random(m)*9)
    for i in np.flatnonzero(lit&(x>0)&(x<W)&(y>0)&(y<H)): cv2.circle(n,(int(x[i]*4),int(y[i]*4)),int(clamp(k[i]*2.2,1.3,3.2)*8),int(235*tw[i]*dim),-1,cv2.LINE_AA,3)
    g=cv2.max(n,cv2.convertScaleAbs(cv2.GaussianBlur(n,(0,0),6),alpha=2.2)); g=cv2.resize(g,(W,H)); cv2.add(f,cv2.merge([cv2.convertScaleAbs(g,alpha=c*tk) for c in(.34,.72,1.)]),dst=f)
    # tools laid down beside the track
    x,y,_=pt(cam,LINE[0](sCRA-230)+[0,170]); a=bump(t,368.7,369.3,371.5,371.9); 
    if a>0: sprite(f,A.img('tools'),x,y,190,a=a,anchor=(.5,.9))
    # lanterns
    x,y,k=cam.project(p[:,0],p[:,1],0.); u=np.clip((t-369.85-LA['d']*1.5)*LA['v'],0,None); Y=y-u**1.35*330-0; X=x+LA['o']*u*70+14*np.sin(t*1.3+LA['p']*9); h=np.clip(k*15,11,24)*(.6+.9*LA['p']**2)*(1+.42*u); im=A.img('lamp'); 
    for i in np.argsort(h):
        if u[i]>0 and -60<X[i]<W+60 and -60<Y[i]<H+60: 
            j=int(round(h[i]/3)); over(f,lamp_(max(3,j)),X[i]-j*4,Y[i]-j*4,min(1,u[i]*4)*tk*(.80+.2*np.sin(t*3+i)))
    b=ease(t,371.3,371.7); 
    if t<369.6: pp.counter(f,15000,t,366.97,.8,960,165,150*(1-ease(t,369.3,369.55)),suffix='WORKERS',a=tk,tilt=0)
    if t>370.1: a=ease(t,370.2,370.55)*(1-ease(t,371.75,372.1)); sprite(f,tx('AT LEAST *600* DIED',size=90),960,925,130,a=a)
    return 0.
@lru_cache(40)
def lamp_(j): im=A.img('lamp').astype(np.float32); im[...,:3]*=im[...,3:]/255; im=cv2.resize(im,(j*8,int(j*8*im.shape[0]/im.shape[1])),interpolation=cv2.INTER_AREA); a=np.maximum(im[...,3:],1); im[...,:3]=im[...,:3]/a*255; return np.clip(im,0,255).astype(np.uint8)
def a_steel(f,cam,t):
    imp=0.; g=max(0,gap(t)); hz=150
    if t<373.5: air.light_bloom(f,960,60,.5*bump(t,372.1,372.6,372.9,373.45),1.,t)
    if 372.7<t<378.6:
        x,y,_=pt(cam,(-300,-1150),hz); o=ease(t,375.6,375.95); FC('canada').draw(f,x,y-900*o*o,205,t,[(-9,'proud'),(373.45,'shocked'),(374.4,'sad')],look=(0,.8),scale=outback(t,372.7,.34)) if t<376 else None
    if 373.4<t<375.2: 
        for i,c in enumerate(cuts()): P=np.stack(cam.project(c[:,0],c[:,1],hz)[:2],1); P=P[(P[:,1]>120)&(P[:,1]<950)]; air.crumble(f,P[::2],373.42+i*.14,t,(36,46,215),24,.3,240,seed=i,dusty=False) if len(P) else None
        imp=max(imp,*(hit(t,373.42+i*.14,6)*.6*(t>373.42+i*.14) for i in range(3)))
    pp.pop(f,tx('MAKES *NO SENSE*',size=115),960,900,170,t,374.17,375.7,'swing',rot=1.5*np.sin(t*5)) if t<376 else None
    if t>375.55 and t<378.4:
        s=LINE[1]*ease(t,375.6,377.35); x,y,_=pt(cam,LINE[0](s),hz+6)
        if t<377.45: pp.glow(f,x,y,190,(150,225,255),.9); air.sparks(f,x,y,np.floor(t*8)/8,t,.7,seed=int(t*8))
        for i,c in enumerate(cuts()):
            j=np.argmin(np.hypot(*(c[:,None]-_qp[None,::20]).transpose(2,0,1)).min(1)); ti=(376.98,376.6,376.15)[i]; q=clamp((t-ti)/.55); air.ring_world(f,cam,c[j][0],c[j][1],60+420*(1-(1-q)**2),(190,240,255),14,1-q,hz) if 0<q<1 else None; imp=max(imp,hit(t,ti,8)*.4*(t>ti))
        pp.pop(f,tx('HELD BY *STEEL*',size=120),960,170,180,t,377.2,378.3,'drop',rot=1.2*np.sin(t*2))
    return imp
def a_end(f,cam,t):
    imp=0.
    if t<380.75:
        x,y,_=pt(cam,(-150,-900),250); o=ease(t,380.4,380.75); FC('canada').draw(f,x-1000*o*o,y,int(235),t,[(-9,'sad'),(378.98,'proud'),(379.85,'wave')],look=(0,-.2),scale=outback(t,378.75,.36)); 
        if t<379.4: sweat(f,x,y,t,378.8,70,2)
        pp.pop(f,pp.stamp('SURVIVED',190,('#2f9a4c','#14522a'),'#ffffff',-3.),960,880,235,t,379.3,380.4,'drop',rot=1.4*np.sin(t*2)); air.sparks(f,960,880,379.5,t,1.4,seed=3) if 379.5<t<380.4 else None
        [confetti(f,a,1000,379.5,t,50,i+5) for i,a in enumerate((200,1720))]
    if t>380.5:
        for i,(x,t0,c) in enumerate(((520,380.62,'canada'),(1400,381.66,'usa'))):
            if t<t0: continue
            u=t-t0; y=clamp(u/.22); dy=-(1-y*y)*900; sw=(1.8+9*np.exp(-2.2*u))*np.sin(u*(4.6+i*.7)+i); lift=-26*ease(t,383.7,384.0)*i; im=A.img(f'badge{i}'); h=680; ax,ay=x,40+dy+lift; r=np.radians(sw); kx=1-.0
            for sd in(-1,1): cv2.line(f,(int(x+sd*90),-10),(int(ax),int(ay+52)),((40,40,200),(30,170,235))[i],20,cv2.LINE_AA)
            sprite(f,im,ax,ay,h*(im.shape[0]/(740*1.4)),rot=sw,anchor=(.5,.03)); px,py=ax-np.sin(r)*h*.50,ay+np.cos(r)*h*.50
            FC(c).draw(f,px,py+(12 if i else 0),156,t,[(-9,'proud'),(382.4,'curious'),(383.3,'wave')] if i==0 else [(-9,'confident'),(382.17,'proud')],look=(.6,0) if i==0 else (-.2,-.3),scale=1.)
            if i: sprite(f,pp.img('crown'),px+4,py-104,92,rot=sw+3*np.sin(t*4)) if t>382.0 else None
        if 383.3<t: pp.draw_stamp(f,neq(),960,868,190,t,383.62,rot=2*np.sin(t*3)); imp=max(imp,hit(t,383.75)*.7*(t>383.75))
        imp=max(imp,hit(t,380.84)*.4*(t>380.84),hit(t,381.88)*.5*(t>381.88))
    return imp
@lru_cache(1)
def neq(): return pp.stamp('DIFFERENT JOBS',150,('#2f7fd8','#123f8c'),'#ffd93b',-2.)
ACTS=[(302,314.75,a_army),(314.0,318.8,a_1866),(318.6,324.8,a_fen),(324.6,329.5,a_plan),(329.5,334.8,a_battle),(334.6,340.4,a_point),(340.4,346.5,a_alaska),(344.5,348.6,a_vice),(348.0,353.3,a_born),(352.2,367.1,a_ride),(360.1,364.3,a_spike),(366.7,372.5,a_night),(372.0,378.7,a_steel),(378.6,386,a_end)]
# (T_peak, length, strength, pan from, pan to)
WHOOSH=[(305.87,1.5,.5,-.5,.5),(307.0,1.4,.45,.5,-.5),(308.15,1.3,.5,0,0),(309.9,1.4,.7,.6,-.4),(312.1,1.3,.35,-.3,.3),(314.4,1.4,.45,-.3,.3),(316.57,1.1,.8,0,0),(318.7,1.3,.45,.5,-.4),(319.97,1.3,.4,-.5,.4),(322.2,1.4,.35,.3,-.3),(324.13,1.4,.75,.6,-.5),(327.07,1.8,.75,.7,-.5),(329.67,1.0,1.,-.9,.8),(330.97,1.0,.35,-.4,.3),(331.77,1.2,.4,.4,-.4),(333.73,1.2,.35,.4,-.2),(334.77,1.4,.6,0,0),(335.93,1.3,.45,-.5,.4),(339.13,1.7,.85,-.3,.3),(340.9,1.5,.7,-.6,.6),(344.57,1.6,.6,.4,-.3),(346.0,1.2,.35,0,0),(348.2,1.3,.85,.8,-.7),(350.93,1.4,.5,-.5,.5),(352.77,1.2,.65,.6,-.3),(353.8,1.0,.8,-.8,.7),(356.13,1.3,.5,-.5,.4),(357.57,.9,.95,-.9,.8),(359.0,1.3,.65,-.6,.6),(361.2,1.3,.4,-.2,.2),(364.57,1.3,.5,-.5,.4),(365.93,1.7,.8,.5,-.5),(367.17,1.6,.45,-.4,.3),(369.37,1.8,.25,.3,-.3),(372.05,1.7,.55,.4,-.3),(374.0,1.3,.4,-.4,.3),(375.0,1.2,.4,.3,-.3),(375.8,1.1,.5,.4,-.4),(376.8,1.3,.8,-.7,.7),(378.27,1.4,.65,.5,-.5),(379.23,1.2,.4,0,0),(380.27,1.3,.45,.3,-.3),(381.2,1.3,.4,-.3,.3),(382.3,1.3,.4,.3,-.3),(383.55,1.4,.4,-.2,.2)]
# (name, time, dB peak, pan, dur or None)
SFX=[('mechanical-ratchet-light',303.35,-27,0,.7),('impact-medium-soft',304.04,-19,0,None),('pop-medium-in',305.95,-23,.3,None),('data-countup-short',308.25,-25,0,.6),('impact-heavy-soft',309.98,-19,.2,None),('foley-wood-touch',310.12,-19,.2,None),('foley-wood-touch',310.36,-19,.2,None),('foley-wood-touch',310.60,-19,.2,None),
 ('pop-small-in',311.05,-24,0,None),('pop-small-bubble',311.6,-26,-.4,None),('pop-small-bubble',311.75,-26,.5,None),('notification-failure-wobble',312.82,-24,0,None),('impact-medium-soft',315.08,-20,0,None),('pop-medium-in',316.7,-23,0,None),('pop-small-in',317.15,-24,.1,None),('sting-playful-short',317.78,-24,0,None),
 ('data-countup-short',318.95,-26,-.2,.6),('impact-medium-soft',321.2,-21,.3,None),('waves',321.8,-27,0,1.4),('props-splash',322.0,-26,.2,None),('impact-light-soft',323.82,-21,-.3,None),('impact-light-soft',324.0,-22,0,None),('impact-light-soft',324.14,-22,.3,None),
 ('foley-paper-slide',324.75,-22,0,None),('transform-stretch',325.66,-24,0,None),('swish-soft',326.2,-24,.2,None),('mechanical-latch-light',327.27,-21,-.3,None),('shimmer-short-soft',328.25,-23,.4,None),('money-coin-drop',328.42,-23,.4,None),
 ('impact-medium-firm',330.73,-19,0,None),('celebration-confetti',330.68,-23,0,None),('fire',331.45,-28,0,1.7),('tick',331.55,-24,0,None),('tick',332.35,-24,0,None),('notification-failure-deflate',333.6,-23,0,None),('props-splash',333.8,-26,-.2,None),
 ('pop-small-in',335.0,-25,0,None),('shimmer-medium-soft',336.05,-26,0,None),('swipe-fast-soft',336.85,-24,.6,None),('swipe-fast-soft',337.05,-24,0,None),('swipe-fast-soft',337.25,-24,-.5,None),('pop-small-in',338.0,-24,0,None),('transform-shrink',338.95,-24,0,None),
 ('impact-medium-soft',340.88,-22,-.4,None),('pop-small-in',341.98,-24,.5,None),('money-coins-pour',342.8,-24,0,.7),('impact-heavy-soft',343.31,-17,-.1,None),('money-register',343.6,-23,-.1,None),('swipe-medium-soft',345.0,-24,-.4,None),('swipe-medium-soft',345.5,-24,0,None),('mechanical-slider-heavy',345.7,-24,-.2,None),('mechanical-lock-heavy',346.7,-18,0,None),('mechanical-ratchet-heavy',346.95,-23,0,.6),
 ('props-page-turn',348.42,-22,-.5,None),('props-page-turn',348.70,-22,-.5,None),('props-page-turn',348.95,-22,-.5,None),('impact-heavy-soft',349.38,-17,0,None),('celebration-confetti',349.45,-22,0,None),('celebration-fireworks',349.65,-26,.3,1.6),('pop-medium-in',349.8,-24,.5,None),('notification-success-chime',350.1,-24,0,None),('pop-small-in',351.55,-25,-.5,None),
 ('impact-heavy-firm',352.80,-17,.2,None),('faller-1s-soft',352.85,-25,.2,None),('boom-hit-medium',353.90,-17,-.2,None),('boom-hit-medium',354.94,-17,-.2,None),('boom-hit-strong',356.38,-16,-.1,None),('foley-wood-slide',357.6,-26,0,None),('impact-deep-soft',359.0,-21,0,None),
 ('mechanical-ratchet-light',360.3,-27,0,.5),('impact-medium-soft',360.86,-20,0,None),('swish-soft',361.98,-25,.2,None),('impact-light-hard',362.10,-20,0,None),('impact-light-hard',362.62,-19,0,None),('cinematic-metal-big',363.20,-17,0,None),('shimmer-medium-bright',363.25,-24,0,None),
 ('waves',365.7,-26,-.5,1.3),('shimmer-long-soft',366.95,-26,0,None),('wind',367.0,-28,0,5.),('shimmer-long-soft',370.0,-26,0,None),
 ('impact-deep-soft',373.42,-19,-.4,None),('impact-deep-soft',373.56,-20,0,None),('impact-deep-soft',373.70,-20,.4,None),('notification-failure-minor',374.2,-26,0,None),('mechanical-ratchet-heavy',375.65,-25,.3,1.6),('mechanical-latch-heavy',376.15,-20,.4,None),('mechanical-latch-heavy',376.6,-20,.1,None),('mechanical-latch-heavy',376.98,-19,-.3,None),('impact-medium-firm',377.4,-20,0,None),
 ('shimmer-medium-soft',378.5,-24,0,None),('impact-medium-soft',379.5,-19,0,None),('notification-success-warm',379.55,-24,0,None),('foley-plastic-touch',380.84,-20,-.4,None),('foley-plastic-touch',381.88,-20,.4,None),('bass-rumble-short',381.4,-26,0,None),('shimmer-short-bright',382.02,-24,.4,None),('impact-heavy-soft',383.75,-19,0,None)]
