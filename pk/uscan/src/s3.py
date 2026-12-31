"""s3 (213.0-303.3): 900,000 leave Quebec / front door, back door / a better offer / two of three hug the border / 1812 / tug of war / the ruler."""
import numpy as np,cv2
from functools import lru_cache
from core import *
import rig,colour,clay,sun,air,people as pp,art_s3 as A
from film_b import FC,hit,mix,pt,path_at,slab,landmask,night,tx,lab,pin,dashes,troop,blob,shake,qp
from shapes import border_lines
USA,RED=colour.USA,colour.CANADA; USA_S,RED_S=(10,150,225),(20,30,190); GOLD=air.GOLD
Pw=lambda lo,la:np.array([float(v) for v in ll2w(lo,la)])
QC,MTL,DET,NIA,CHA=Pw(-71.2,46.8),Pw(-73.6,45.5),Pw(-83,42.3),Pw(-79,43.1),Pw(-73.4,45)
# ------------------------------------------------------------------ one single camera for the whole section: it never cuts
K=[(212.4,1750,60,2500,24,1.),(213.6,1790,130,2050,32,.8),(215.0,1800,170,1650,39,-.8),(216.6,1790,215,1120,45,-1.6),(218.5,1935,345,1010,47,1.),(219.5,1950,400,1300,40,1.4),
 (220.4,1330,590,1180,37,-1.),(221.8,1290,560,930,45,-1.8),(223.2,1250,590,800,48,.8),(224.3,1380,600,1050,41,1.8),
 (225.4,1680,520,880,50,.6),(226.3,1700,480,860,53,-.8),(227.5,1760,480,650,56,-1.6),(228.7,1960,400,1250,44,.6),(229.9,1870,330,1020,42,1.6),(230.9,1800,300,640,51,-1.),(231.7,1850,230,1600,38,.4),
 (232.8,1900,90,3000,27,-1.),(233.9,2300,20,2150,29,-1.6),(234.9,2200,40,1850,32,-.8),(236.2,1330,70,1880,32,1.2),(237.0,1350,420,2200,36,.9),
 (238.2,1500,380,2800,38,-1.),(239.8,1520,480,2050,45,.8),(241.2,1560,620,1350,49,-.8),(242.4,1500,560,2400,37,1.6),(243.6,1300,430,3300,30,.2),
 (244.5,950,150,4300,26,-.8),(245.8,450,-100,5000,30,-1.4),(247.2,950,300,3700,37,.6),(248.4,1300,430,2900,41,1.5),(249.6,250,-250,6300,28,.2),(251.0,-50,-420,6700,35,-1.2),
 (252.2,-420,-60,3700,47,-.8),(253.4,-640,-190,2150,55,.6),(254.8,-560,-180,1800,58,1.4),
 (255.7,200,300,5000,35,-1.4),(257.3,20,480,5500,42,-.5),(258.9,-120,-900,4600,30,1.3),(260.3,0,-250,5400,38,-.6),(261.4,60,-380,4200,42,-1.8),(262.3,500,150,4200,34,1.4),
 (263.3,1250,470,2850,30,.5),(264.4,1130,690,1700,39,-1.2),(265.6,1140,710,1330,44,-.4),(266.4,1370,610,1230,45,1.),(267.1,1680,420,1250,45,.3),(267.9,1430,540,1900,39,-1.4),
 (268.9,1690,345,1080,45,-1.),(270.1,1400,560,1020,47,.8),(271.6,1105,700,980,47,-.8),(273.1,1190,640,1450,42,.6),
 (274.8,1500,430,2700,34,1.),(276.3,2100,-60,5500,28,-1.),(277.3,1850,60,6200,27,.4),(278.4,1000,500,3700,35,1.4),(279.5,650,480,2700,41,.2),
 (280.6,-300,150,2500,38,-1.8),(281.8,-1500,-80,2700,34,-.8),(282.9,-1730,-190,2250,39,1.),(284.1,-1790,-240,1900,42,-.6),(285.3,-1780,-120,1950,42,1.),(286.3,-1800,-470,2150,37,-.6),(287.4,-2080,-1080,3300,28,-1.6),
 (288.4,-1880,-480,2700,33,.8),(289.6,-1560,-150,2150,40,1.),(290.7,-1580,-190,1750,44,-.5),(291.5,-1590,-150,1300,47,-1.),(292.5,-1790,-215,1080,49,1.),(293.8,-1610,-165,1020,53,-.8),(295.2,-1360,-80,1080,49,-1.6),
 (296.0,-1400,-90,1150,46,0.),(296.8,-1850,-225,1150,45,1.8),(297.5,-1500,-150,2600,38,.6),(298.6,60,260,6000,31,-.8),(299.4,150,260,6500,28,.2),(300.5,-900,20,3200,39,-1.6),(301.6,-1100,-30,2050,45,.8),(302.6,-750,60,3200,37,1.6),(303.5,-200,200,4600,31,.3),(304.2,0,260,5200,30,0.)]
TR=rig.Track(K,[],.09,1.)
def cam(T): return TR.at(T)
# ------------------------------------------------------------------ helpers
pops=lambda t,t0,t1=None,d=.3: outback(t,t0,d)*(1-(ease(t,t1,t1+.2) if t1 else 0))
def chr_(f,c,x,y,h,t,t0,t1,mood,look=(0,0),talk=False,out=(0,0),hands=None):
    """flag character with a designed entrance (pop) and exit (runs off along `out`)"""
    if not t0<t<t1+.35: return {}
    k=ease(t,t1,t1+.35); return FC(c).draw(f,x+out[0]*k*k,y+out[1]*k*k,h,t,mood,look=look,talk=talk,scale=outback(t,t0,.34)*(1-(k if out==(0,0) else 0)),hands=hands)
def puff(f,x,y,h,t,seed,a=.9,dark=.55):
    """mill smoke: round puffs that grow and lean with the wind"""
    air.smoke_plume(f,x,y,h,t,a,.55,((186,196,206),(120,128,140),(70,74,86)),seed,n=9)
def millat(f,c,t,k,p,t0,h,t1=None,smoke=True,flash=0.):
    if t<t0 or (t1 and t>t1+.25): return
    x,y,_=pt(c,p); im=A.mill(k); q=clamp((t-t0)/.34); s=(1-(ease(t,t1,t1+.22) if t1 else 0)); up=outback(t,t0,.36)
    if not -h<x<W+h: return
    blob(f,x+h*.06,y,h*.62*s,h*.10,.42*s); H_=h*max(.02,up)*s*(1+.018*np.sin((t+k)*9)*(q>=1)); sprite(f,im,x,y,H_,squash=1+.25*np.exp(-(t-t0)*7)*np.sin((t-t0)*24),anchor=(.5,A.MFOOT))
    if t<t0+1: air.dust(f,x,y,t0+.06,t,h/420,seed=k)
    if smoke and s>.9 and t>t0+.3:
        for i in range(len(A.CHIM[k])): u,v=A.mill_pt(k,i); puff(f,x+(u-.5)*H_*im.shape[1]/im.shape[0],y+(v-A.MFOOT)*H_,h*.62*ease(t,t0+.25,t0+1.),t,k*5+i,.8)
    if flash>0: pp.glow(f,x,y-h*.35,h*.7,(70,190,255),flash)
def rails(f,c,P,g):
    fn,Ln=P; s=np.arange(0,Ln*g,16.); 
    if len(s)<2: return
    q=fn(s); d=np.gradient(q,axis=0); d/=np.hypot(*d.T)[:,None]; n=np.c_[-d[:,1],d[:,0]]; l=c.project(*(q+n*11).T); r=c.project(*(q-n*11).T); I=lambda a,b:np.round(np.stack([a,b],-1)*16).astype(np.int32)
    k=max(2,int(round(5*1300/c.w))); cv2.polylines(f,list(I(np.c_[l[0],r[0]],np.c_[l[1],r[1]])),False,(40,62,92),k,cv2.LINE_AA,4)
    for a in(l,r): cv2.polylines(f,[I(a[0],a[1])],False,(38,40,52),k+2,cv2.LINE_AA,4); cv2.polylines(f,[I(a[0],a[1])],False,(205,214,222),max(1,k-2),cv2.LINE_AA,4)
def train(f,c,t,P,t0,v,h,n=3,seed=0):
    """engine and wagons follow the rails one by one; each wagon rocks on its own"""
    fn,Ln=P; items=[]; x,y,k=pt(c,P[0](Ln*.5)); gap=h*1.08/k
    for i in range(n+1):
        s=v*(t-t0)-i*gap*(1. if i else 0)-(gap*.12 if i else 0)
        if s<0 or s>Ln: continue
        a,b=fn(max(0,s-12)),fn(min(Ln,s+12)); x,y,_=pt(c,fn(s)); x0,y0,_=pt(c,a); x1,y1,_=pt(c,b); an=np.degrees(np.arctan2(y1-y0,x1-x0)); items.append((i,x,y,clamp(an,-34,34),min(1,s/40,(Ln-s)/40)))
    for i,x,y,an,al in sorted(items,key=lambda q:q[2]):
        im=A.loco() if i==0 else A.wagon((i+seed)%3); hh=h*(1. if i==0 else .92); j=abs(np.sin(t*11+i*1.7))*h*.022; blob(f,x,y,hh*.72,hh*.12,.42*al); sprite(f,im,x,y-j,hh*max(.05,al),rot=an*.62+1.2*np.sin(t*9+i*2),anchor=(.5,.90))
        if i==0 and al>.8: air.smoke_plume(f,x+h*.38,y-h*.86,h*1.5,t,.9,-1.1,air.STEAM,seed,n=10)
KIN=(0,5,3,2,7,1,8,4)
def walkers(f,c,t,P,t0,v,n,gap,h,seed=0,bag=True,side=16.,kinds=KIN,a=1.,back=False):
    """emigrants on foot: everyone has another gait (hop, waddle, limp) and most carry a suitcase"""
    fn,Ln=P; L=[]
    for i in range(n):
        r=np.random.default_rng(seed*31+i); s=v*(1+r.uniform(-.08,.08))*(t-t0)-i*gap
        if s<0 or s>Ln: continue
        p=fn(s); q=fn(min(Ln,s+6))-fn(max(0,s-6)); q/=np.hypot(*q)+1e-9; x,y,_=pt(c,p+np.array([-q[1],q[0]])*side*(1 if i%2 else -1)*(.6+.6*r.random())); x2,_,_=pt(c,p+q*9); L.append((y,x,i,min(1,s/25,(Ln-s)/25),x2<pt(c,p)[0],r.random()))
    for y,x,i,al,fl,ph in sorted(L):
        if not -80<x<W+80 or y>H+h: continue
        k=kinds[i%len(kinds)]; w=3.1+1.5*ph; hop=abs(np.sin(t*w*1.6+ph*6)); hh=h*(.93+.14*ph)*max(.05,al); blob(f,x,y,hh*.2,hh*.055,.4*a)
        if bag and i%4!=3: sprite(f,A.icon('Luggage') if i%3 else A.icon('Briefcase'),x+(-1 if fl else 1)*hh*.24,y-hop*hh*.05+4,hh*.36,rot=8*np.sin(t*w*1.6+i),a=a,anchor=(.5,.95))
        pp.draw_civilian(f,k,x,y-hop*hh*.06,hh,t,a=a,rot=5*np.sin(t*w*1.6+ph*6),flip=fl)
def ground_img(f,c,im,p0,p1,hw,z=0.,a=1.,shadow=0.,thick=0.,side=(26,60,104)):
    """lay a picture on the map: its horizontal axis runs p0->p1 (world km), hw = half height in km"""
    p0,p1=np.array(p0,float),np.array(p1,float); d=(p1-p0)/np.hypot(*(p1-p0)); n=np.array([-d[1],d[0]]); Q=np.array([p0-n*hw,p1-n*hw,p1+n*hw,p0+n*hw]); h,w=im.shape[:2]
    pr=lambda zz,o=0.:np.stack(c.project(Q[:,0]+o,Q[:,1]+o,zz)[:2],1).astype(np.float32); poly_=lambda P,col,al:(lambda m:cv2.fillPoly(m,[np.round(P*16).astype(np.int32)],col,cv2.LINE_AA,4))(f)
    if shadow>0:
        s=np.zeros((H//4,W//4),np.uint8); P=pr(0.,z*.8+8)/4; cv2.fillPoly(s,[np.round(P*16).astype(np.int32)],255,cv2.LINE_AA,4); s=cv2.resize(cv2.GaussianBlur(s,(0,0),3+z*.02),(W,H)); m=cv2.merge([cv2.convertScaleAbs(s,alpha=shadow)]*3); f[:]=cv2.multiply(f,255-m,scale=1/255.)
    top=pr(z+thick); low=pr(z)
    if thick>0:
        for q in np.linspace(0,1,8): cv2.fillPoly(f,[np.round((low+(top-low)*q)*16).astype(np.int32)],side,cv2.LINE_AA,4)
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),top); ww=max(1.,np.hypot(*(top[1]-top[0]))); m=int(np.clip(w/ww,1,6))
    if m>1: im=cv2.resize(im,(w//m,h//m),interpolation=cv2.INTER_AREA); M=M@np.diag([w/(w//m),h/(h//m),1.])
    o=cv2.warpPerspective(im,M,(W,H),flags=cv2.INTER_LINEAR); al=cv2.merge([cv2.convertScaleAbs(o[...,3],alpha=a)]*3); f[:]=cv2.add(cv2.multiply(f,255-al,scale=1/255.),cv2.multiply(o[...,:3],al,scale=1/255.))
def light(f,m,col,a=1.):
    if a>0: cv2.add(f,cv2.merge([cv2.convertScaleAbs(m,alpha=a*c/255) for c in col]),dst=f)
@lru_cache(4)
def uscan(east=True): L=border_lines('usa_canada'); return L[2] if east else L
@lru_cache(None)
def par49(n=60): lo=np.linspace(-122.8,-114,n); x,y=ll2w(lo,np.full(n,49.)); return np.stack([x,y],1)
def bline(c,pts,z=0): x,y,_=c.project(pts[:,0],pts[:,1],z); return np.stack([x,y],1)
def old(c,t,us=.6,ca=.6,a='usa',b='canada'):
    f=np.array(colour.ground(c,'sepia')); colour.tint(f,c,a,USA,us,.75,.8); colour.tint(f,c,b,RED,ca,.75,.8); return f
def cl(f,c,t,part,seed=9,d=.28,a=1.,edge=.45): air.clouds(f,c,t,d,seed,part=part,shadow=.3,edge=edge,a=a)
def plate(f,s,x,y,h,t,t0,t1,style='pop',r=-2.,w=2.): pp.pop(f,tx(s),x,y,h,t,t0,t1,style,rot=r+1.3*np.sin(t*w))
# ------------------------------------------------------------------ A 213-231.6 Quebec empties into the mills
RA=path_at([(1610,-10),(1660,130),MTL,(1800,325),(1895,395),(1990,470),(2075,560)]); RB=path_at([(1790,-60),QC,(1880,150),(1950,235),(2040,300),(2130,345)])
MILLS=[(0,(1785,525),214.95),(1,(2065,425),215.6),(2,(2030,590),216.25),(1,(1890,650),217.0),(0,(2125,250),217.6)]
ON1=path_at([(1420,420),(1340,520),(1240,590),(1130,680),(1090,760),(1060,850)]); ON2=path_at([(1500,470),(1440,560),(1400,640),(1390,740),(1430,840)])
WALK=path_at([(1560,400),(1610,440),(1660,485),(1715,520),(1775,540)])
def scene_a(f,c,t):
    imp=0.
    if t<220.2:
        rails(f,c,RA,ease(t,213.1,214.5)); rails(f,c,RB,ease(t,213.4,215.2))
    if 224.3<t<231.8: pass
    J=[]
    for i,(k,p,t0) in enumerate(MILLS):
        if t<232.2: J.append((p[1],lambda k=k,p=p,t0=t0,i=i:millat(f,c,t,k,p,t0,mix(215,250,ease(t,216,218))*(1.25 if i==0 and t>225 else 1.),231.7+.05*i,flash=.5*hit(t,229.0+.13*i,4))))
    if t<220.2: J+=[(300,lambda:train(f,c,t,RA,213.0,118,176,3)),(200,lambda:train(f,c,t,RB,214.4,100,158,2,1))]
    if 224.9<t<230: J.append((452,lambda:walkers(f,c,t,WALK,225.5,64,6,30,215,3)))
    for _,g in sorted(J,key=lambda q:q[0]): g()
    # counter and years
    plate(f,'1840 *– 1930*',345,130,150,t,213.55,217.6,'swing')
    if 215.75<t<219.5: pp.counter(f,900000,t,215.87,1.15,1470,140,140,'LEFT',a=1-ease(t,219.2,219.45)); imp=hit(t,217.02)*.5
    if 217.0<t<218.7: pin(f,lab('QUEBEC',70,1),*pt(c,QC)[:2],92,t,217.1,218.45,60,rot=1.5*np.sin(t*2))
    if 218.35<t<219.7: pp.pop(f,lab('UNITED STATES',74,2),420,880,112,t,218.42,219.4,'slide',rot=-2+np.sin(t*2)); 
    # English Canadians blend in
    if 219.7<t<224.9:
        e=ease(t,224.4,224.75); walkers(f,c,t,ON1,217.4,72,6,38,190,7,side=20,a=1-e); walkers(f,c,t,ON2,217.8,60,5,44,180,8,kinds=(8,4,1,6,2),side=20,a=1-e)
        plate(f,'ENGLISH *CANADIANS*',430,140,122,t,219.75,221.5,'slide')
        # the detective finds nobody: everyone looks the same
        if 221.3<t<224.6:
            q=(t-221.4); x=900+330*np.sin(q*2.1-.7); y=520+100*np.sin(q*3.3); s=pops(t,221.4,224.25); G=520*s
            if s>.05:
                R_=int(G*.33); cx,cy=int(x+G*.13),int(y-G*.12); x0,y0,x1,y1=max(0,cx-R_),max(0,cy-R_),min(W,cx+R_),min(H,cy+R_)
                if x1-x0>30 and y1-y0>30:
                    M=np.float32([[1/1.5,0,cx-cx/1.5],[0,1/1.5,cy-cy/1.5]]); z=cv2.warpAffine(f,np.float32([[1.5,0,cx*(1-1.5)],[0,1.5,cy*(1-1.5)]]),(W,H),borderMode=cv2.BORDER_REFLECT)[y0:y1,x0:x1]; yy,xx=np.ogrid[y0:y1,x0:x1]; m=np.clip((R_*.93-np.hypot(xx-cx,yy-cy)),0,1)[...,None]; z=np.clip(z*.96+np.array([14,10,4]),0,255); f[y0:y1,x0:x1]=(f[y0:y1,x0:x1]*(1-m)+z*m).astype(np.uint8)
                im=lens(); sprite(f,im,x,y,G)
            if 222.2<t<224: pp.pop(f,qp(),x+G*.42,y-G*.42,130,t,222.25,223.2,'spin',rot=10*np.sin(t*3))
        plate(f,'BLENDED *IN*',1500,880,140,t,223.2,224.35,'pop',2)
        if 223.2<t<224: air.sparks(f,960,560,223.25,t,1.5,seed=4)
    # not a war
    if 224.5<t<226.6:
        x=960+(1-outback(t,224.95,.4))*-0; k=ease(t,226.05,226.4); pp.pop(f,A.icon('Crossed swords'),960,430-60*k,430,t,225.05,226.2,'spin',rot=6*np.sin(t*3)); 
        if t>225.68: pp.draw_stamp(f,pp.img('red_x'),960,430-900*k*k,430,t,225.68,rot=30*k); imp=max(imp,hit(t,225.81)*.8); air.sparks(f,960,430,225.81,t,1.1,(120,130,255),seed=6)
    if 226.9<t<229:
        x,y,_=pt(c,MILLS[0][1]); air.ring(f,x,y-120,60+320*clamp((t-227.31)/.7),(150,225,255),12,max(0,1-(t-227.31)/.7)*(t>227.31),.6); plate(f,'FACTORY *TOWN*',430,150,140,t,227.3,228.4,'swing')
        pp.glow(f,x,y-150,360,(70,180,255),.35*ease(t,227.2,227.5)*(1-ease(t,228.4,229)))
    if 228.0<t<230.2:
        pp.pop(f,lab('NEW ENGLAND',80,2),1450,150,122,t,228.15,228.8,'drop',rot=2+np.sin(t*2))
        for i,(k,p,_) in enumerate(MILLS):
            x,y,_=pt(c,p)
            if 100<x<W-100 and 330<y<1050 : pp.pop(f,tx('*JOBS*'),x,y-(300 if i else 380)+6*np.sin(t*4+i),84,t,228.95+.13*i,229.8,'drop',rot=(-1)**i*4)
    # just a line
    if 229.7<t<231.9:
        b=uscan()[None][0]; s=bline(c,b); a=ease(t,229.8,230.2)*(1-ease(t,231.5,231.85)); air.glow_path(f,[s],(180,240,255),9,a,False,ease(t,229.75,230.4),t)
        for i,(k,x0,t0,d) in enumerate(((4,1745,230.5,1),(5,1800,230.72,1),(0,1850,230.95,1))):
            j=np.argmin(np.abs(b[:,0]-x0)+(b[:,1]>420)*999); q=clamp((t-t0)/.55); wx,wy=b[j]; x,y,_=pt(c,(wx+mix(-8,14,q),wy+mix(-34,38,q))); ar=np.sin(np.pi*q)*130; o=pops(t,t0-.35,231.6)
            if o>.02: blob(f,x,y,42,11,.4*o); pp.draw_civilian(f,k,x,y-ar,225,t,scale=o,rot=(12*np.sin(2*np.pi*q),-9*np.sin(np.pi*q),360*ease(q,0,1) if i==2 and 0 else 5)[i])
        plate(f,'JUST A *LINE*',1480,150,150,t,230.55,231.6,'swing',2)
    return imp
@lru_cache(1)
def lens():
    """magnifying glass with an empty lens"""
    im=A.icon('Magnifying glass tilted right').copy(); h,w=im.shape[:2]; yy,xx=np.ogrid[:h,:w]; r=np.hypot(xx-w*.63,yy-h*.38); m=np.clip((h*.285-r)/2,0,1); im[...,3]=(im[...,3]*(1-m*.86)).astype(np.uint8); return im
# ------------------------------------------------------------------ B 231.6-237 the house with two doors
HC=np.array([1750.,300.]); HKM=1560.
def house_xy(c):
    x,y,k=pt(c,HC); w=HKM*k; s=w/A.HS[0]; return x,y,s,(lambda u,v:(x+(u-750)*s,y+(v-700)*s))
def scene_house(f,c,t):
    x,y,s,q=house_xy(c); g=pops(t,231.95,237.0,.42); im,fr,pad=A.house(); imp=hit(t,232.3)*.6
    if g<.02: return imp
    s=s*g; q=lambda u,v:(x+(u-750)*s,y+(v-700)*s); h=A.HS[1]; blob(f,x,y+20*s,900*s,80*s,.4); an=.6*np.sin(t*1.7)
    sprite(f,im,x,y,im.shape[0]*s,squash=1+.12*np.exp(-(t-232)*6)*np.sin((t-232)*22),anchor=(.5,(700+pad)/im.shape[0])); 
    if t<233.2: air.dust(f,x,y,232.3,t,1.6,seed=3)
    # ships bring people to the front door
    for i in range(3):
        a=t-231.9-i*.95; X=1880+max(0,1-a/1.5)**2*900+i*190; Y=800+i*50; px,py=q(X,Y); 
        if a>0 and g>.9: sprite(f,A.ship(),px,py+10*np.sin(t*2.4+i),max(130,430*s),rot=4*np.sin(t*1.9+i*1.4),flip=True,anchor=(.5,.95),a=1-ease(t,236.6,236.9))
    # people: in through the front, along the carpet, out of the back, faster and faster
    if g>.9:
        H_=245*s; n=26; L=[]
        for i in range(n):
            t0=232.75+i*.165; sp=mix(760,1050,i/n); d=sp*(t-t0); 
            if d<0: continue
            X=1720-d; Y=700+(26 if i%2 else 0)
            if X>1440: Y=mix(790,700,clamp((1720-X)/280))+(26 if i%2 else 0)
            if X<40: Y+=(40-X)*.62
            if X<-420: continue
            L.append((Y,X,i))
        for front in(False,True):
            for Y,X,i in sorted(L):
                if (i%2==1)!=front: continue
                px,py=q(X,Y); w=5+i%4*.9; hop=abs(np.sin(t*w+i)); al=min(1,(X+420)/60)
                if not -100<px<W+100: continue
                k=KIN[(i*3+1)%8]; sprite(f,A.icon('Luggage') if i%3 else A.icon('Briefcase'),px-H_*.26,py-hop*H_*.05,H_*.36,rot=9*np.sin(t*w+i),a=al,anchor=(.5,.95)); pp.draw_civilian(f,k,px,py-hop*H_*.07,H_,t,a=al,rot=5*np.sin(t*w+i),flip=True)
            if not front: sprite(f,fr,x,y,h*s,anchor=(.5,700/h))
        a=ease(t,236.0,236.5); bx,by=q(135,600); air.rays(f,bx,by,t,air.WARM,.45*a*(1-ease(t,236.8,237)),13,600*s+200,40)
    if 232.9<t<234.5: pp.pop(f,lab('CANADA',90,1),*q(750,205),190*s+36,t,232.95,None,'swing',rot=an)
    elif t>=234.5: pp.pop(f,lab('CANADA',90,1),*q(750,205),(190*s+36),t,232.95,236.9,'swing',rot=an)
    X,Y=q(1365,330); plate(f,'FRONT *DOOR*',min(1540,max(340,X)),max(120,Y),130,t,234.55,235.6,'drop',2)
    X,Y=q(135,330); plate(f,'BACK *DOOR*',max(340,X),max(120,Y),130,t,236.1,236.95,'drop',-2)
    return imp
# ------------------------------------------------------------------ C 237-244.6 the better offer
@lru_cache(1)
def contract():
    b=pp.img('parchment_tall').copy(); h,w=b.shape[:2]; C=b.astype(np.float32); C[...,:3]*=C[...,3:]/255.
    def put(s,y,hh,look='ink'):
        im=pp.text(s,look,100); k=min(hh/im.shape[0],w*.70/im.shape[1]); im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA).astype(np.float32); X=(w-im.shape[1])//2; Y=int(h*y-im.shape[0]/2); a=im[...,3:]/255.; d=C[Y:Y+im.shape[0],X:X+im.shape[1]]; d[...,:3]=d[...,:3]*(1-a)+im[...,:3]*a
    put('A BETTER',.20,h*.17); put('OFFER',.33,h*.19)
    for i,s in enumerate(('steady work','higher pay','house near the mill')): put(s,.50+.095*i,h*.105,'hand')
    a=np.maximum(C[...,3:],1)/255.; C[...,:3]/=a; return np.clip(C,0,255).astype(np.uint8)
def scene_offer(f,c,t):
    imp=0.
    P=chr_(f,'usa',mix(500,410,ease(t,240.6,241.3)),mix(560,600,ease(t,240.4,241.3)),mix(250,285,ease(t,240.2,241)),t,237.2,243.95,[(-9,'wave'),(238.6,'curious'),(240.2,'proud'),(241.2,'point'),(242.5,'proud')],look=(.8,-.2),talk=241<t<241.9,out=(-800,60)); chr_(f,'canada',1510,430,235,t,237.35,242.75,[(-9,'curious'),(237.95,'shocked'),(238.6,'curious'),(241.3,'shocked'),(242.6,'curious')],look=(-.8,.2),out=(700,-60))
    # the ENEMY sign loses a nail and falls off
    if 237.8<t<239.3:
        if t<238.42: r=-4; X,Y=500,300
        else: q=t-238.42; r=-4+ (62*(1-np.exp(-4*q)*np.cos(q*11))); X,Y=500-60*min(1,q*2),300+30*min(1,q*3)+max(0,q-.38)**2*2600
        pp.draw_stamp(f,enemy(),X,Y,190,t,237.85,rot=r); imp=hit(t,237.98)*.6
    if 239.3<t<241.2: 
        k=ease(t,239.35,240.2); pp.glow(f,960,470,150+260*k,(70,190,255),.55*k); pp.pop(f,scroll(),960,480+8*np.sin(t*30)*k,220+90*k,t,239.4,241.05,'spin',rot=8*np.sin(t*26)*k)
        for i in range(2): pp.pop(f,qp(),(760,1160)[i],340+10*np.sin(t*4+i),110,t,239.75+.15*i,240.9,'spin',rot=(-10,10)[i])
    if 241.1<t<243.0:
        k=ease(t,242.45,242.8); air.rays(f,960,470,t,air.WARM,.6*ease(t,241.2,241.5)*(1-k),15,1100,80); pp.pop(f,contract(),970,480-900*k*k,mix(600,650,ease(t,241.3,242.4)),t,241.18,None,'swing',rot=1.6*np.sin(t*2.2)-10*k); air.sparks(f,960,470,241.3,t,1.6,seed=8); imp=max(imp,hit(t,241.3)*.6)
        for i in range(12):
            q=(t-241.45-i*.07)/1.1
            if 0<q<1: sprite(f,pp.img('coin'),960+(-1)**i*(330+i*36)*q**.7,420-420*q+900*q*q,84,rot=300*q*(-1)**i,a=min(1,(1-q)*5))
    # the pull: a magnet that never switches off
    if t>242.4:
        s=pops(t,242.5,244.25,.36); mx,my=860,790; 
        for i in range(4): q=(t*1.25+i/4)%1; air.ring(f,mx+230,my-150,520*(1-q)+40,(120,150,255),12,.85*q*(1-q)*3*s,.62)
        for i in range(11):
            q=((t-242.5)*.72+i*.137)%1; a0=-1.15+i*.115; r=mix(1050,90,q**1.8); x,y=mx+110+np.cos(a0)*r,my-150+np.sin(a0)*r*.72+50
            if t>242.55+i*.05: (pp.draw_civilian(f,KIN[i%8],x,y+70,mix(190,110,q),t,rot=-60*q+12*np.sin(t*7+i),a=min(1,q*7,(1-q)*8)*s,flip=True) if i%3 else sprite(f,A.icon('Luggage'),x,y,mix(120,70,q),rot=200*q,a=min(1,q*7,(1-q)*8)*s))
        if s>.02: sprite(f,A.icon('Magnet'),mx+6*np.sin(t*40),my,330*s,rot=52+3*np.sin(t*5)); plate(f,'THE *PULL*',330,190,160,t,242.7,244.1,'swing')
    return imp
@lru_cache(1)
def enemy(): return pp.stamp('ENEMY',200,tilt=0)
@lru_cache(1)
def scroll(): return A.icon('Scroll',6)
# ------------------------------------------------------------------ D 244.6-255.4 two of three on the edge
def h_ca(t): return 30+62*(rig.outback(t,249.5,.5)*(1-ease(t,254.8,255.3)))+(150*ease(t,258.4,259.0)*0)
def nk(t): return ease(t,247.6,248.6)*(1-ease(t,254.95,255.33))
def lights(f,c,t,z,a):
    P=A.pop_pts(); x,y,k=c.project(P[:,0],P[:,1],z); ok=(x>4)&(x<W-6)&(y>4)&(y<H-6)&(P[:,2]>0); on=np.clip((a*1.6-((P[:,0]+2600)/5600)*.6)*4,0,1); v=(P[:,2]*on*(.8+.2*np.sin(t*5+P[:,0])))[ok]; m=np.zeros((H//2,W//2),np.float32); np.maximum.at(m,((y[ok]/2).astype(int),(x[ok]/2).astype(int)),v); r=float(np.clip(4200/c.w,.8,2.4))
    core=cv2.GaussianBlur(m,(0,0),.75*r)*3.6*r*r; halo=cv2.GaussianBlur(m,(0,0),4.2*r)*30*r; g=np.clip((core+halo*.55)*255,0,255).astype(np.uint8); g=cv2.resize(g,(W,H)); light(f,g,(120,215,255),1.)
def scene_edge(f,c,t):
    imp=0.; z=h_ca(t); n=nk(t)
    u=ease(t,254.95,255.33)
    if u>0: colour.tint(f,c,'usa_lower48',USA,u,.7,u)
    if t>=245.31: slab(f,c,'canada',z,RED,RED_S)
    # glowing 100 km strip
    a=ease(t,246.85,247.3)*(1-ease(t,254.9,255.3))
    if a>0:
        b=A.band(); L=clay._Lift(c,z); L.w=c.w; m=warp(L,'full',b,('s3band',)); g=ease(t,246.85,247.9); ramp=np.clip((g*1.35-np.linspace(0,1,W))*6,0,1).astype(np.float32) if g<1 else None
        if ramp is not None: m=(m*ramp[None]).astype(np.uint8)
        light(f,m,(40,170,255),a*(.62+.14*np.sin(t*4))); 
    if n>0: night(f,.86*n); (light(f,m,(20,95,150),.55*n) if a>0 else None); lights(f,c,t,z,ease(t,247.7,249.0)*(1-ease(t,254.95,255.3)))
    # three Canadians, two of them slide to the border
    if 245.0<t<247.9:
        for i,(k,X0) in enumerate(((3,640),(2,960),(8,1280))):
            s=pops(t,(245.25,245.45,246.0)[i],247.55); d=ease(t,246.55,247.05) if i<2 else 0; e2=ease(t,246.6,247.1); gx,gy,_=pt(c,((330,250),(1330,520),(900,-650))[i]); y=mix(590,gy,d if i<2 else e2)-abs(np.sin(t*5+i))*14; h=330-90*e2; X0=mix(X0,gx,d if i<2 else e2)
            if s>.02:
                if i<2: pp.glow(f,X0,y-170,260,(60,190,255),.55*s*ease(t,245.6,245.9))
                blob(f,X0,y+8,70*s,18*s,.4); pp.draw_civilian(f,k,X0,y,h,t,scale=s,a=1 if i<2 else 1-.45*ease(t,246.1,246.5))
        plate(f,'2 *OUT OF* 3',960,140,170,t,245.3,246.8,'drop',-1)
    if 247.0<t<249.2: pp.counter(f,100,t,247.1,.4,1480,170,180,'KM',a=1-ease(t,248.95,249.15)); imp=hit(t,247.5)*.4
    if 249.3<t<251.5:
        pp.pop(f,A.icon('2nd place medal'),1530,270,400,t,249.65,251.1,'drop',rot=5*np.sin(t*2.6)); plate(f,'2ND *BIGGEST*',440,150,150,t,249.7,251.1,'slide'); air.sparks(f,1530,300,249.85,t,1.2,seed=2)
    # the whole country stands on the edge
    if 251.8<t<255.6:
        o=ease(t,255.05,255.4); lean=ease(t,253.95,254.3); xs=np.linspace(-1290,-90,15)
        for i,X in enumerate(xs):
            r=np.random.default_rng(90+i); la=49.; lo=np.interp(X,[-1298,-72],[-114,-97]); p=Pw(lo,49.0); y0=p[1]-10-26*(i%2)
            x,y,k=c.project(p[0],y0,z); t0=252.05+.075*((i*7)%15); s=pops(t,t0,None)*(1-o)
            if s<.03 or not -150<x<W+150: continue
            h=clamp(k*230,120,300)*(.92+.16*r.random()); blob(f,float(x),float(y),h*.2*s,h*.055*s,.5); pp.draw_civilian(f,KIN[(i*5)%8],float(x),float(y)-abs(np.sin(t*(3+r.random()*3)+i))*h*.05,h,t,scale=s,rot=(3*np.sin(t*2+i))+lean*8*np.sin(i*2.1),squash_=0) if 0 else pp.draw_civilian(f,KIN[(i*5)%8],float(x),float(y)-abs(np.sin(t*(3+r.random()*3)+i))*h*(.05+.05*lean),h*(1+.05*lean),t,scale=s,rot=3*np.sin(t*2+i))
        if t>253.3:
            b=uscan(); q=b[(b[:,0]>-1200)&(b[:,0]<-100)][::max(1,3)]; e=bline(c,q,z)
            if len(e)>4 and t<255.3: air.crumble(f,e[np.linspace(0,len(e)-1,18).astype(int)],253.5,t,(26,38,150),13,stagger=.8,floor=170,seed=3,dusty=False)
        plate(f,'RIGHT AT *THE EDGE*',470,140,140,t,253.05,254.95,'slide')
        if t>253.9: FC('canada').draw(f,1640+500*o,230-200*o,185,t,[(-9,'curious')],look=(-.5,.8),scale=outback(t,253.85,.34))
    return imp
# ------------------------------------------------------------------ E 255.3-262.4 why not just take it
def h2(t):
    lift=ease(t,261.0,261.7); return 30+(240+14*np.sin(t*37))*lift,60*ease(t,255.35,255.8)+420*spring(t,257.35,1.4,5.)*(1-ease(t,258.3,258.9))
def hand(f,x,y,h,kind,rot,arm):
    im=big_hand(kind); bx,by=arm; a=np.array([bx,by]); b=np.array([x,y]); q=lambda p:(int(p[0]*16),int(p[1]*16)); u=np.linspace(0,1,24)[:,None]; m=(a+b)/2+np.array([90,0]); C=((1-u)**2*a+2*u*(1-u)*m+u*u*b); C=np.round(C*16).astype(np.int32)
    sh=f.copy(); cv2.polylines(sh,[C+np.array([26*16,30*16])],False,(30,18,14),int(h*.40),cv2.LINE_AA,4); cv2.addWeighted(sh,.3,f,.7,0,f)
    for w,col in((.42,(255,255,255)),(.38,(84,40,30)),(.33,(150,78,52))): cv2.polylines(f,[C],False,col,int(h*w),cv2.LINE_AA,4)
    cv2.polylines(f,[C-np.array([int(h*.06*16),0])],False,(190,120,86),int(h*.06),cv2.LINE_AA,4); sprite(f,im,x,y,h,rot=rot,anchor=(.5,.86))
@lru_cache(4)
def big_hand(k): from artkit import finish,trim; return finish(cv2.resize(trim(cv2.imread(f'{ROOT}/assets/hand_{k}.png',-1)),None,fx=2.2,fy=2.2,interpolation=cv2.INTER_CUBIC),outline=8)
def scene_why(f,c,t):
    hc,hu=h2(t); imp=0.
    slab(f,c,'canada',hc,RED,RED_S)
    e=ease(t,258.5,259.2)*(1-ease(t,261.9,262.3))
    if e>0: air.frost(f,clay.slab_shapes(c,'canada',hc)[0],.42*e,t,c,scale=.8)
    if hu<60: colour.tint(f,c,'usa_lower48',USA,1.,.7,1.)
    slab(f,c,'usa_lower48',hu,USA,USA_S); cl(f,c,t,'cloud',3,.3)
    plate(f,'*BUT* HOLD ON',960,480,230,t,255.45,256.45,'pop',-3,3.)
    if 255.4<t<256.4: air.speed_lines(f,t,.5*(1-ease(t,255.8,256.3)),960,500,480)
    if t>256.3:
        ux,uy,_=pt(c,(-60,1000),hu); uy=min(uy,830); a=ease(t,257.3,257.6)*(1-ease(t,258.4,258.8)); air.rays(f,ux,uy,t,GOLD,.6*a,13,1300,60) if a>0 else 0
        k=ease(t,258.7,259.2); chr_(f,'usa',mix(ux,360,k),mix(uy-10,800,k),mix(225,205,k),t,256.5,261.9,[(-9,'confident'),(257.4,'proud'),(259.7,'curious'),(260.3,'marching')],look=(.2,-.5),out=(-700,0))
        for i in(0,1): 
            if t<258.7: sprite(f,bic(i),ux+(-1)**(i+1)*330,uy-20-14*abs(np.sin(t*6+i)),210*pops(t,257.42+.1*i,258.4),rot=(8,-8)[i]*np.sin(t*6))
        plate(f,'*SO* STRONG',1530,230,150,t,257.45,258.5,'pop',2); imp=max(imp,hit(t,257.5)*.4)
    if t>258.4:
        x,y,_=pt(c,(-900,-1250),hc); g=ease(t,260.95,261.15); jx=9*np.sin(t*45)*g; chr_(f,'canada',x+jx,y+10,205,t,258.6,261.9,[(-9,'curious'),(259.6,'cold'),(260.35,'shocked')],look=(0,.7) if t>260.2 else (.6,.2),out=(0,-700))
        x,y,_=pt(c,(480,-820),hc); pp.pop(f,A.icon('Moose'),x,y-8*abs(np.sin(t*2.2)),230,t,259.15,260.75,'pop',rot=4*np.sin(t*1.5)); plate(f,'*SO* EMPTY',1560,150,150,t,258.95,260.3,'drop',2)
        if t<260.9: air.snow(f,t,.6*e,.7)
    if t>260.0:
        q=ease(t,260.15,260.95); up=ease(t,261.0,261.7); tx_,ty_,_=pt(c,(-60,-520),hc); w=(1-ease(t,260.75,260.95))*30*np.sin(t*9); x,y=mix(1250,tx_,q)+w,mix(1500,ty_+90,q); kd='open' if t<260.98 else 'fist'; hand(f,x,y,430,kd,(-14*np.sin(t*7)*(1-up) if kd=='open' else 4*np.sin(t*30)*(1-up)),(1180,1300))
        imp=max(imp,hit(t,261.0)*.9)
        if t>260.98: air.sparks(f,x,y-150,261.0,t,1.4,seed=12)
    return imp
@lru_cache(2)
def bic(i): im=A.icon('Flexed biceps'); return im if i==0 else im[:,::-1]
# ------------------------------------------------------------------ F 262-278 1812, three times
AR=[(path_at,)]
A1=[(900,1020),(960,900),(1010,810),DET+(20,-40)]; A2=[(1500,900),(1470,790),(1420,690),NIA+(-15,-35)]; A3=[(1850,700),(1810,560),(1775,420),CHA+(-12,-20)]
ARR=((A1,264.55,265.42,62),(A2,265.65,266.36,58),(A3,266.45,267.02,56)); BEAT=268.1
T1,T2,T3=path_at(A1[:3]+[DET+(5,30)]),path_at(A2[:3]+[NIA+(5,30)]),path_at(A3[:3]+[CHA+(2,40)])
DEF=(('brit',CHA,268.68,'BRITISH *SOLDIERS*',(-150,-60,30,120)),('mil',NIA,269.75,'CANADIAN *MILITIA*',(-190,-100,-10,80)),('ind',DET,271.1,'INDIGENOUS *NATIONS*',(-300,-210,-120,-30,60)))
def scene_1812(f,c,t):
    imp=0.
    if t<273.6:
        for i,(P,t0,t1,wd) in enumerate(ARR):
            g=ease(t,t0,t1); 
            if g<=.02: continue
            b=0; pr=np.exp(-max(0,t-t1)*7)*np.cos(max(0,t-t1)*20)*(t>t1); br=clamp((t-BEAT-.1*i)/.55); g2=g*(1-.10*pr) if t>t1 else g; bend=(-38 if i%2 else 38)*ease(t,267.6,BEAT+.1*i)
            if br<1: air.arrow(f,c,P,max(.05,g2-.12*ease(t,267.6,268.1)),bend,1.,width=wd,color=USA,t=t,lift=26,thick=12,broken=br)
            hx,hy=P[-1]; x,y,_=pt(c,(hx,hy))
            for w in range(2):
                q=(t-t1-.13*w)/.6
                if 0<q<1: air.ring_world(f,c,hx,hy,18+130*(1-(1-q)**2),(110,120,255),13,1-q)
            air.sparks(f,x,y,t1,t,1.2,seed=20+i); imp=max(imp,hit(t,t1)*.75)
            if t>BEAT+.1*i: air.crumble(f,air.arrow_points(c,P,.88,bend,width=wd,lift=26,thick=12),BEAT+.1*i,t,USA,20,stagger=.45,floor=210,seed=i)
        imp=max(imp,hit(t,BEAT))
        for i,T_ in enumerate((T1,T2,T3)):
            t0=ARR[i][1]
            if t<268.0+.1*i: troop(f,c,t,T_,t0-.05,mix(300,330,i/2),4,42,150,seed=40+i*7,side=95,maxs=T_[1]-25)
            elif t<269.3: troop(f,c,t,rev(i),268.0+.1*i,430,5,36,150,seed=40+i*7,side=95,lean=9,dusty=True,a=1-ease(t,269.0,269.3))
    if 262.7<t<268: k=ease(t,267.3,267.6); imp=max(imp,pp.year_reel(f,1812,t,263.6,340,190-430*k*k,215,roll=.75)); (air.dust(f,340,300,263.6,t,.6,seed=4) if 263.6<t<265 else 0)
    for s,x,t0 in(('*1*',DET,265.42),('*2*',NIA,266.36),('*3*',CHA,267.02)):
        X,Y,_=pt(c,x); pp.pop(f,tx(s),X+120,Y-120,120,t,t0+.03,268.0,'drop',rot=4)
    plate(f,'BEATEN *BACK*',960,150,170,t,267.95,269.0,'drop')
    for j,(kd,p,t0,s,off) in enumerate(DEF):
        if t0<t<274.6:
            o=ease(t,274.0,274.4); own=ease(t,272.4,272.9)*(1-ease(t,274.0,274.5)) if j==2 else 0
            if own>0: 
                x,y,k=pt(c,p); pp.glow(f,x+30,y-30,560,(60,170,255),.5*own)
                for w in range(3): q=((t-272.45)*.7+w/3)%1; air.ring_world(f,c,p[0]+20,p[1]-20,40+260*q,(90,205,255),12,own*(1-q)*.9)
            for i,dx in enumerate(off):
                x,y,_=pt(c,p+np.array([0,-32-(20 if i%2 else 0)])); h=(238,226,246,232,240)[i]*(1.0 if j<2 else 1.04); s_=pops(t,t0+.07*i,None)*(1-o)
                if s_<.03 or not -200<x+dx<W+200: continue
                r=2.2*np.sin(t*(1.7+.3*i)+i+j); blob(f,x+dx,y,h*.24*s_,h*.06*s_,.42); A.defender(f,kd,x+dx,y-abs(np.sin(t*(2.3+.4*i)+i*1.3))*(9 if j==1 else 3),h*s_,.25+(.06*np.sin(t*2+i) if j else 0),flip=(i>=len(off)/2)^(j==0),rot=r)
            x,y,_=pt(c,p); 
            if t<t0+1.9: imp=max(imp,hit(t,t0+.1)*.35)
            e=(269.75,271.05,273.6)[j]; pp.pop(f,tx(s),960,890,124,t,t0+.12,e,'slide' if j!=1 else 'swing',rot=(-1.5,1.5,0)[j]+.8*np.sin(t*2))
    plate(f,'THEIR *OWN LAND*',700,140,140,t,272.65,273.65,'swing',1)
    # the empire behind Canada
    if t>274.2:
        x,y,_=pt(c,(3700,-650)); k=ease(t,275.2,276.4); o=ease(t,277.25,277.6); bx,by=mix(1720,1480,k)+900*o*o,mix(260,390,k); hb=mix(150,370,k)
        a=ease(t,275.7,276.2)*(1-o)
        if a>0:
            air.rays(f,bx,by,t,(90,110,255),.55*a,15,1300,120)
            for i,p in enumerate(((1850,60),(1330,520),(300,-100))): u=np.linspace(0,1,30); X,Y,_=pt(c,p); q=np.stack([bx-150+(X-bx+150)*u,by+90+(Y-by-90)*u-170*np.sin(np.pi*u)],1); air.glow_path(f,[q],(90,120,255),8,a,False,ease(t,275.8+.12*i,276.4+.12*i),t)
        for i in range(3):
            q=clamp((t-275.3-.22*i)/2.2); q=q*(2-q); X,Y=mix(1650,(1010,1130,1370)[i],q),mix(720,(610,770,900)[i],q); s=pops(t,275.35+.22*i,277.25); sprite(f,A.ship(),X,Y+7*np.sin(t*2.6+i),(190,215,240)[i]*s,rot=3.5*np.sin(t*2+i),flip=True) if s>.02 else 0
        FC('britain').draw(f,bx,by,hb,t,[(-9,'bored'),(275.9,'proud')],look=(-.8,.6),scale=outback(t,274.4,.36),talk=276.3<t<277.1)
        if t>276.0 and t<277.6: pp.pop(f,A.icon('Crown'),bx+4,by-hb*.70,hb*.42,t,276.05,None,'drop',rot=-5+3*np.sin(t*2))
        plate(f,'BRITISH *EMPIRE*',480,150,165,t,276.42,277.5,'slide'); imp=max(imp,hit(t,276.45)*.5)
        s=mix(230,170,k); chr_(f,'usa1812',mix(420,300,k),mix(700,850,k),s,t,274.25,277.35,[(-9,'marching'),(275.7,'shocked'),(276.8,'sad')],look=(.8,-.6),out=(-600,0))
    return imp
@lru_cache(4)
def rev(i): P=(T1,T2,T3)[i]; q=P[0](np.linspace(P[1],0,24)); return path_at(q+np.array([18,0]))
# ------------------------------------------------------------------ G 277.7-291 politics: a tug of war
def rope(f,a,b,t,sag=26):
    u=np.linspace(0,1,40); p=np.stack([a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u+sag*np.sin(np.pi*u)+3*np.sin(u*40+t*30)*np.sin(np.pi*u)],1); q=np.round(p*16).astype(np.int32)
    for w,cc in((30,(255,255,255)),(22,(40,74,116)),(16,(110,170,214))): cv2.polylines(f,[q],False,cc,w,cv2.LINE_AA,4)
    d=(p[-1]-p[0])/np.hypot(*(p[-1]-p[0])); n=np.array([-d[1],d[0]]); s=np.linspace(0,39,44); X=np.stack([np.interp(s,np.arange(40),p[:,i]) for i in(0,1)],1); cv2.polylines(f,list(np.round(np.stack([X-n*7-d*5,X+n*7+d*5],1)*16).astype(np.int32)),False,(54,96,146),4,cv2.LINE_AA,4); return p
def half(f,c,t,kn,ks,line=None,split=None):
    """Oregon Country in two colours. line = latitude where the yellow part ends (screen polygon)"""
    if line is None: return
    g=f.copy(); colour.tint(g,c,'oregon',USA,ks,.75,.0); colour.tint(f,c,'oregon',RED,kn,.75,.0)
    lo=np.linspace(-140,-106,40); x,y=ll2w(lo,np.full(40,line)); p=bline(c,np.stack([x,y],1)); m=np.zeros((H,W),np.uint8); q=np.vstack([p,[[p[-1,0]+4000,p[-1,1]],[p[-1,0]+4000,9000],[p[0,0]-4000,9000],[p[0,0]-4000,p[0,1]]]]); cv2.fillPoly(m,[np.round(q*16).astype(np.int32)],255,cv2.LINE_AA,4); m=cv2.merge([m]*3); f[:]=cv2.add(cv2.multiply(f,255-m,scale=1/255.),cv2.multiply(g,m,scale=1/255.))
def pull(t): return .55*np.sin((t-281.7)*3.1)+.25*np.sin((t-281.7)*7.3)
def tophat(f,x,y,h,t,t0,rot=0):
    if t>t0: pp.pop(f,A.icon('Top hat'),x,y-h*.79,h*.62,t,t0,None,'drop',rot=rot+3*np.sin(t*2.1))
def line_lat(t):
    a=48.5+2.6*pull(t)*ease(t,281.6,282)*(1-ease(t,284.6,284.9)); a=mix(a,54.667,ease(t,285.2,286.4)); return mix(a,49.,ease(t,290.2,290.9))
def scene_nw_ground(f,c,t):
    a=ease(t,281.2,282.0); y=line_lat(t); half(f,c,t,.68*a,.68*a,y); 
    if t<291.2: colour.tint(f,c,'oregon',USA,0.,.75,.9*a*(1-ease(t,290.8,291.2)))
def scene_nw(f,c,t):
    imp=0.
    if t<281.4:
        o=ease(t,280.35,280.75); x=960-1500*o*o; y=600; chr_(f,'usa',x,y,290,t,277.75,281,[(-9,'curious'),(278.8,'proud'),(279.5,'confident')],look=(.3,-.1),talk=278.4<t<279.8)
        if t<280.9: tophat(f,x,y,290,t,278.55); pp.pop(f,A.icon('Briefcase'),x+330,y+140-abs(np.sin(t*5))*12,210,t,279.2,None,'swing',rot=5*np.sin(t*5)); imp=hit(t,278.78)*.5
        plate(f,'*POLITICS*',960,190,190,t,278.78,280.2,'drop',-2); air.sparks(f,960,360,278.78,t,1.3,seed=9)
    plate(f,'THE *1840s*',400,150,165,t,280.45,282.4,'slide')
    if 281.3<t<291.0:
        p=pull(t)*(t<284.7)*ease(t,281.7,282); g=ease(t,285.2,286.4)*(1-ease(t,288.2,289)); m=ease(t,288.6,289.6)
        ux,uy=mix(450-60*p,430,g),mix(800+22*p,790,g); bx,by=mix(1480-60*p,1560,g),mix(270+22*p,215,g); ux,uy,bx,by=mix(ux,560,m),mix(uy,760,m),mix(bx,1370,m),mix(by,330,m); ld=max(0,-pull(t)) if t<284.7 else 0
        if t<284.95:
            aa=pops(t,281.72,284.65,.25)
            if aa>.1: P=rope(f,(ux+190,uy-20),(bx-190,by+70),t); k=P[20]; pp.pop(f,pp.img('seal'),k[0],k[1],100,t,281.8,284.6,'spin',rot=20*np.sin(t*9))
        k=ease(t,290.95,291.25); jump=-60*np.exp(-max(0,t-291.36)*4)*abs(np.sin((t-291.36)*9))*(t>291.36)
        FC('usa').draw(f,ux-900*k*k,uy+jump,235,t,[(-9,'marching'),(284.7,'point'),(286.1,'proud'),(288.4,'curious'),(290.4,'wave')],look=(.8,-.6),scale=outback(t,281.35,.36),talk=282.2<t<282.7 or 283.2<t<283.8 or 285<t<287.4); tophat(f,ux-900*k*k,uy,235,t,281.5,-4)
        FC('britain').draw(f,bx+900*k*k,by,225,t,[(-9,'marching'),(285.0,'shocked'),(287.6,'bored'),(290.4,'proud')],look=(-.8,.6),scale=outback(t,281.5,.36),talk=282.65<t<283.2 or 283.7<t<284.2)
        for i,(x,y,t0) in enumerate(((ux+300,uy-250,282.16),(bx-340,by-60,282.6),(ux+330,uy-240,283.15),(bx-330,by-30,283.65))):
            if t0<t<t0+.7: pp.pop(f,grr(i),x,y,190,t,t0,t0+.45,'pop',rot=8*np.sin(t*30))
        for ch,x,y in((0,ux,uy),(1,bx,by)):
            if 281.9<t<284.6 and int(t*6+ch)%2==0: air.dust(f,x+(-90 if ch==0 else 90),y+110,int(t*3)/3,t,.3,seed=int(t*3)+ch)
        plate(f,'PACIFIC *NORTHWEST*',1320,905,140,t,283.05,284.6,'slide',1.5)
        if t>285.4: plate(f,"54°40'",*(lambda q:(clamp(q[0]-60,300,1550),clamp(q[1]-40,150,520)))(pt(c,Pw(-133,54.667))),150,t,286.05,287.15,'swing',-3)
        plate(f,'*EVERYTHING*',1430,905,150,t,285.95,287.2,'pop',2)
    if 286.72<t<288.68: air.arrow(f,c,[(-1980,-330),(-2060,-700),(-2180,-1000),(-2300,-1300),(-2400,-1620)],max(.12,ease(t,286.6,287.45)*(1-ease(t,288.35,288.8))),0,1.,width=190,color=USA,t=t,lift=90,thick=34); q=pt(c,(-2400,-1620)); pp.pop(f,lab('ALASKA',80,2),clamp(q[0]-290,300,1500),clamp(q[1]-30,110,700),120,t,287.4,288.35,'swing',rot=-2+2*np.sin(t*2))
    return imp
@lru_cache(4)
def grr(i):
    """angry speech bubble full of scribble"""
    from artkit import paint,finish,P,L; r=np.random.default_rng(i); s='M60,95 '+' '.join(f'q{r.integers(6,18)},{(-1)**j*r.integers(30,52)} {r.integers(20,26)},0' for j in range(8)); fl=i%2; tail='M90,150 L50,225 L150,165Z' if not fl else 'M190,150 L255,215 L130,165Z'
    return finish(paint([(P(tail,'#ffffff','#22264a',6)+P('M20,95 Q18,20 150,18 Q284,20 282,95 Q284,170 150,172 Q18,170 20,95Z','#ffffff','#22264a',6)+P(tail,'#ffffff'),dict(bevel=6,k=.15)),(L(s,('#d3202c','#22408f')[fl],9),dict(bevel=0,sh=0))],300,240,1),outline=5)
# ------------------------------------------------------------------ H 288.4-303.3 the ruler
R0,R1=par49()[0],par49()[-1]
def pen_k(t): return .5*(1-np.cos(np.pi*clamp((t-292.55)/2.75)))*.25+.75*clamp((t-292.55)/2.75)
def scene_ruler_ground(f,c,t):
    if t<298.1:
        q=clamp((t-291.14)/.22); z=(1-q*q)*900 if q>0 else None; d=(R1-R0)/np.hypot(*(R1-R0)); n=np.array([-d[1],d[0]])
        if z is not None:
            of=0; o=ease(t,295.35,295.8); e=np.exp(-max(0,t-291.36)*8)*np.sin((t-291.36)*34)*(t>291.36)*14; w=33.; p0,p1=R0-d*55+n*(w+5+800*o),R1+d*75+n*(w+5+800*o)
            if o<1: ground_img(f,c,A.ruler(),p0,p1+n*e*.4,w,z+max(0,e),1.,.5,7.)
        # the pencil line
        L=par49(); k=pen_k(t)
        if k>0:
            s=bline(c,L); m=max(2,int(k*(len(s)-1))+1); s=s[:m]; u=k*(len(L)-1); i=min(int(u),len(L)-2); tip=L[i]+(L[i+1]-L[i])*(u-i); s=np.vstack([s[:i+1],[pt(c,tip)[:2]]]); I=np.round(s*16).astype(np.int32)
            cv2.polylines(f,[I],False,(250,252,255),17,cv2.LINE_AA,4); cv2.polylines(f,[I],False,(38,30,34),8,cv2.LINE_AA,4)
def scene_ruler(f,c,t):
    imp=hit(t,291.36)*1.; 
    if 288.6<t<292.3: k=ease(t,291.95,292.25); imp=max(imp,pp.year_reel(f,1846,t,289.35,330,190-430*k*k,215,roll=.85))
    if 290.1<t<291.3: pp.pop(f,A.icon('Handshake'),960,560,300,t,290.45,291.05,'pop',rot=7*np.sin(t*14)); air.sparks(f,960,540,290.6,t,1.4,seed=7)
    if 291.36<t<292.4:
        for i,l in enumerate((-121.5,-118.5,-115.5)): x,y,_=pt(c,Pw(l,48.7)); air.dust(f,x,y,291.36,t,.8,seed=i)
    k=pen_k(t)
    if 292.2<t<295.9:
        L=par49(); u=k*(len(L)-1); i=min(int(u),len(L)-2); p=L[i]+(L[i+1]-L[i])*(u-i); x,y,_=pt(c,p); q=ease(t,292.2,292.55); o=ease(t,295.4,295.8); w=np.sin(t*46)*(0<k<1); im=A.pencil(); ax,ay=A.pencil_tip(); h=620
        X,Y=x+(1-q)*500+500*o,y-(1-q)*700-800*o; blob(f,x+60,y+14,90,16,.3*q*(1-o)); sprite(f,im,X,Y-(1-abs(w))*2,h,rot=3.5*w+6*np.sin(t*3),anchor=(ax,ay))
        if 0<k<1:
            for j in range(6): a=(t*5+j/6)%1; cv2.circle(f,(int(x-10-50*a*np.cos(j)),int(y+8+34*a*a+8*np.sin(j*3))),int(5*(1-a))+1,(50,44,48),-1,cv2.LINE_AA)
    plate(f,'ONE *STRAIGHT* LINE',520,140,130,t,292.35,293.75,'slide',-1.5); plate(f,'*49TH* PARALLEL',480,140,140,t,293.95,295.3,'swing',1.5)
    # from the Rockies the light races to the sea
    if 295.3<t<297.6:
        s=bline(c,par49()[::-1]); g=ease(t,295.95,296.7); a=1-ease(t,297.2,297.5)
        if g>0:
            air.glow_path(f,[s],(120,220,255),12,a,False,max(.02,g),None); j=int(g*(len(s)-1)); x,y=s[j]; pp.glow(f,x,y,190,(110,215,255),.9*a*(1-ease(t,296.75,297.1)))
        pin(f,lab('ROCKY MOUNTAINS',70,2),*pt(c,R1)[:2],96,t,295.5,296.35,170,rot=1.5*np.sin(t*2)); pin(f,lab('THE SEA',74,0),*pt(c,R0+np.array([-14,2]))[:2],104,t,296.66,297.35,90,rot=2*np.sin(t*2))
        for i in range(3): q=(t-296.72-.12*i)/.7; air.ring_world(f,c,R0[0]-30,R0[1],10+130*q,(255,240,200),12,1-q) if 0<q<1 else 0
    return imp
def scene_long(f,c,t):
    imp=0.; B=uscan(False); g=ease(t,297.7,299.0); fr=ease(t,299.5,300.3)
    air.glow_path(f,[bline(c,l) for l in B if len(l)>5],(190,240,255),10,.95*(1-.7*fr),False,max(.02,g),t)
    if 297.8<t<300.0: pp.counter(f,8891,t,297.85,1.0,1180,140,165,'KM',a=1-ease(t,299.65,299.85)); imp=hit(t,298.85)*.4
    chr_(f,'usa',560,860,190,t,298.1,299.5,[(-9,'wave')],look=(.5,-.8),out=(-700,100)); chr_(f,'canada',430,400,190,t,298.3,299.5,[(-9,'proud'),(298.9,'wave')],look=(.3,.8),out=(-900,-100))
    # somebody drew it: the pencil goes over the western line again
    lo=np.linspace(-122.8,-95.2,90); x,y=ll2w(lo,np.full(90,49.)); L=np.stack([x,y],1); k=ease(t,300.5,302.3)
    if k>0:
        s=bline(c,L); u=k*89; i=min(int(u),88); tip=L[i]+(L[i+1]-L[i])*(u-i); X,Y,_=pt(c,tip); I=np.round(np.vstack([s[:i+1],[[X,Y]]])*16).astype(np.int32); cv2.polylines(f,[I],False,(250,252,255),20,cv2.LINE_AA,4); cv2.polylines(f,[I],False,(36,30,34),10,cv2.LINE_AA,4)
        o=ease(t,302.45,302.8); w=np.sin(t*44)*(k<1); ax,ay=A.pencil_tip(); blob(f,X+60,Y+14,90,16,.3*(1-o)); sprite(f,A.pencil(),X+500*o,Y-900*o*o,500,rot=3.5*w+7*np.sin(t*3),anchor=(ax,ay))
    plate(f,'BASICALLY *A LINE*',470,150,140,t,300.85,302.15,'slide',-1.5)
    return imp
@lru_cache(1)
def creases():
    """fold lines of a paper map over a world rectangle -> multiply texture"""
    w,h=1600,1000; m=np.full((h,w),128.,np.float32); 
    for i in range(1,8): x=i*200; s=(-1)**i; X=np.arange(w)-x; m+=s*26*np.exp(-np.abs(X)/34.)*np.sign(X)[None]; m+=70*np.exp(-(X/1.6)**2)[None]
    for i in range(1,5): y=i*200; s=(-1)**i; Y=(np.arange(h)-y)[:,None]; m+=s*22*np.exp(-np.abs(Y)/34.)*np.sign(Y); m+=60*np.exp(-(Y/1.6)**2)
    r=np.random.default_rng(3); n=cv2.resize(r.normal(size=(250,400)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); return np.clip(m+5*n,0,255).astype(np.uint8)
def paper(f,c,t):
    """the relief turns into a folded paper map"""
    k=ease(t,301.95,302.4)
    if k<=0: return
    Q=np.float32([[-4800,-3000],[4800,-3000],[4800,3000],[-4800,3000]]); p=np.stack(c.project(Q[:,0],Q[:,1],0)[:2],1).astype(np.float32); M=cv2.getPerspectiveTransform(np.float32([[0,0],[1600,0],[1600,1000],[0,1000]]),p); m=cv2.warpPerspective(creases(),M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=128); m=cv2.addWeighted(m,k,np.full_like(m,128),1-k,0); f[:]=cv2.multiply(f,cv2.merge([m]*3),scale=1/128.)
def pins(f,c,t):
    for i,(X,Y) in enumerate(((-1700,-700),(900,-700),(-1750,900),(700,900))):
        x,y,_=pt(c,(X,Y)); 
        if t>302.3: pp.pop(f,A.icon('Round pushpin'),x,y,200,t,302.42+.09*i,None,'drop',rot=(-8,8,-6,10)[i],anchor=(.5,.96))
    plate(f,'ON A *MAP*',960,480,220,t,302.48,None,'pop',-3)
# ------------------------------------------------------------------ frame
def present(c,t): return np.array(colour.ground(c,'today'))
def render(T):
    t=T; c=TR.at(t); imp=0.; cf=TR.at; st='sepia'
    if t<244.55:
        f=old(c,t,.62+.18*ease(t,218.3,218.6)*(1-ease(t,219.2,219.6)),.62); cl(f,c,t,'shadow'); f=rig.mblur(f,cf,t); cl(f,c,t,'cloud',a=.9)
        if t<232.3: imp=scene_a(f,c,t)
        if 231.9<t<237.4: imp=max(imp,scene_house(f,c,t))
        if t>237.1: imp=max(imp,scene_offer(f,c,t))
    elif t<255.35:
        st='today'; p=clamp((t-244.55)/.76); f=present(c,t); imp=0
        if p<1: slab(f,c,'canada',h_ca(t),RED,RED_S); g=old(c,t); colour.tint(f,c,'usa',USA,.0,.6,.7); f=air.map_wipe(g,f,ease(p,0,1),-14)
        z=t
        if p>=.99 or t>245.0: imp=scene_edge(f,c,t)
        cl(f,c,t,'cloud',3,.3,1-ease(t,247.4,248.2)*(1-ease(t,255.1,255.35)))
        if t<244.95: scene_offer(f,c,t)
    elif t<261.95:
        st='today'; f=present(c,t); cl(f,c,t,'shadow',3); f=rig.mblur(f,cf,t); imp=scene_why(f,c,t)
        if t<255.75:                                          # night goes away
            night(f,(1-ease(t,255.3,255.7))*.0)
    elif t<291.2:
        k=ease(t,280.15,280.75); f=old(c,t,.62,.62,*(('usa_1812','bna_1812') if k<1 else ('usa','canada')))
        if 0<k<1: f=cv2.addWeighted(old(c,t,.62,.62),k,f,1-k,0)
        if t<262.75:
            g=present(c,t); scene_why(g,c,t); f=air.map_wipe(g,f,ease(t,261.95,262.7),166)
        if t>281.1: scene_nw_ground(f,c,t)
        cl(f,c,t,'shadow'); f=rig.mblur(f,cf,t); cl(f,c,t,'cloud',a=.85)
        if 262.3<t<277.9:
            if t<263.4: pp.draw_stamp(f,tried(),960,520-1000*ease(t,263.0,263.35)**2,330,t,262.1,rot=-3+2*np.sin(t*3)); imp=hit(t,262.23)
            imp=max(imp,scene_1812(f,c,t))
        elif t<263: pp.draw_stamp(f,tried(),960,520,330,t,262.1,rot=-3+2*np.sin(t*3)); imp=hit(t,262.23)
        if t>277.7: imp=max(imp,scene_nw(f,c,t))
        if t>288.5: imp=max(imp,scene_ruler(f,c,t))
    else:
        f=old(c,t,.62,.62)
        if t<298.1: half(f,c,t,.68,.68,49.); scene_ruler_ground(f,c,t)
        st='sepia'; p=clamp((t-297.25)/.7)
        if p>0: g=present(c,t); colour.tint(g,c,'usa',USA,.86,.7,.8); colour.tint(g,c,'canada',RED,.86,.7,.8); f=air.map_wipe(f,g,ease(p,0,1),14) if p<1 else g; st='today' if p>.5 else 'sepia'
        cl(f,c,t,'shadow'); f=rig.mblur(f,cf,t)
        paper(f,c,t); cl(f,c,t,'cloud',a=.85*(1-ease(t,301.8,302.2)))
        if t<297.7: imp=scene_ruler(f,c,t)
        if t>297.6: imp=max(imp,scene_long(f,c,t))
        if t>302.2: pins(f,c,t)
        if t<291.3: imp=max(imp,scene_nw(f,c,t))
    f=shake(f,imp,t); k=ease(t,244.55,245.3)*(1-ease(t,261.95,262.7))+ease(t,297.25,297.95)     # 0 old film .. 1 present day
    if 0<k<1: g=f.copy(); colour.grade(g,'today'); colour.grade(f,'sepia'); f=cv2.addWeighted(g,k,f,1-k,0)
    else: colour.grade(f,'today' if k>=1 else 'sepia')
    air.vignette(f,.55)
    if k<1: air.film_dust(f,t,.45*(1-k))
    return f
@lru_cache(1)
def tried(): return pp.stamp('IT TRIED',300)
WHOOSH=[(215.67, 1.8, 0.3, 0.01, -0.01), (217.6, 1.8, 0.3, -0.35, 0.35), (218.97, 1.8, 0.3, -0.03, 0.03), (219.97, 0.88, 1.0, 0.7, -0.7), (221.17, 1.8, 0.3, 0.05, -0.05), (222.43, 1.8, 0.3, 0.12, -0.12), (224.83, 1.42, 0.58, -0.7, 0.7), (227.9, 1.33, 0.46, -0.7, 0.7), (230.3, 1.8, 0.3, 0.37, -0.37), (231.4, 1.62, 0.63, -0.21, 0.21), (233.37, 1.17, 0.32, -0.65, 0.65), (235.5, 1.29, 0.82, 0.7, -0.7), (236.57, 1.71, 0.41, -0.01, 0.01), (240.37, 1.8, 0.3, -0.06, 0.06), (241.9, 1.33, 0.3, 0.13, -0.13), (244.03, 1.8, 0.3, 0.35, -0.35), (246.73, 1.8, 0.3, -0.35, 0.35), (248.87, 1.17, 0.53, 0.7, -0.7), (251.7, 1.8, 0.3, 0.23, -0.23), (252.7, 1.8, 0.3, 0.28, -0.28), (255.13, 1.0, 0.76, -0.7, 0.7), (258.17, 1.5, 0.33, 0.07, -0.07), (259.53, 1.38, 0.3, -0.06, 0.06), (260.87, 1.08, 0.3, -0.04, 0.04), (262.77, 1.8, 0.43, -0.7, 0.7), (266.67, 1.42, 0.8, -0.7, 0.7), (268.47, 0.96, 0.49, -0.7, 0.7), (269.63, 1.8, 0.56, 0.7, -0.7), (275.27, 1.8, 0.3, -0.47, 0.47), (277.97, 1.54, 0.34, 0.63, -0.63), (281.0, 1.8, 0.77, 0.7, -0.7), (283.3, 1.8, 0.3, 0.08, -0.08), (284.7, 1.17, 0.3, -0.02, 0.02), (286.67, 1.8, 0.44, 0.47, -0.47), (288.0, 1.8, 0.39, -0.3, 0.3), (292.0, 0.96, 0.41, 0.7, -0.7), (294.3, 1.8, 0.38, -0.7, 0.7), (296.37, 0.83, 1.0, 0.7, -0.7), (297.83, 1.8, 0.77, -0.7, 0.7), (300.1, 1.17, 0.47, 0.7, -0.7), (302.9, 1.75, 0.3, -0.57, 0.57)]
SFX=[('data-countup-medium',215.85,-24,.4,1.2),('data-number-land',217.02,-21,.4,None),('transform-stretch',213.55,-26,-.6,None),('transform-grow',214.95,-24,-.2,None),('transform-grow',215.6,-25,.3,None),('transform-grow',216.25,-25,.2,None),('transform-grow',217.0,-26,-.1,None),('transform-grow',217.6,-27,.4,None),
('pop-small-in',217.12,-23,0,None),('pop-medium-in',218.42,-22,-.5,None),('swipe-medium-soft',219.75,-23,-.5,None),('pop-medium-in',221.4,-22,0,None),('notification-attention-soft',222.25,-25,.2,None),('pop-large-bubble',223.2,-20,.4,None),
('foley-glass-touch',225.05,-22,0,None),('impact-medium-soft',225.81,-18,0,None),('transform-inflate',227.0,-25,.1,None),('pop-medium-in',227.3,-21,-.4,None),('impact-light-soft',228.35,-21,.4,None),('pop-small-in',228.95,-22,-.2,None),('pop-small-in',229.08,-23,.1,None),('pop-small-in',229.21,-24,.2,None),('shimmer-medium-soft',229.85,-24,0,None),('move-bounce',230.6,-24,-.2,None),('move-bounce',231.05,-25,.1,None),('pop-medium-in',230.55,-22,.4,None),
('impact-heavy-soft',232.3,-18,0,None),('waves',232.0,-27,.5,3.),('pop-medium-in',232.95,-22,0,None),('door',234.45,-20,.5,None),('impact-light-soft',234.75,-22,.4,None),('door',235.95,-20,-.5,None),('impact-light-soft',236.3,-22,-.4,None),
('pop-medium-in',237.22,-22,-.5,None),('pop-medium-in',237.38,-23,.5,None),('impact-medium-soft',237.98,-18,-.4,None),('mechanical-latch-light',238.42,-21,-.4,None),('notification-failure-fall',238.75,-25,-.4,None),('foley-paper-slide',239.4,-21,0,None),('riser-1s-soft',240.15,-25,0,None),('sting-warm-short',241.27,-21,0,None),('foley-paper-touch',241.2,-20,0,None),('money-coins-pour',241.5,-23,0,1.2),('bass-rumble-short',242.5,-24,-.1,None),('swipe-medium-soft',242.7,-23,-.5,None),
('pop-medium-in',245.27,-21,-.3,None),('pop-medium-in',245.47,-21,0,None),('pop-medium-in',246.02,-21,.3,None),('transform-stretch',246.9,-23,0,None),('data-number-land',247.48,-22,.4,None),('mechanical-switch-heavy',248.0,-23,0,None),('shimmer-long-soft',248.0,-24,0,None),('impact-medium-soft',249.85,-19,.5,None),('swipe-medium-soft',249.7,-24,-.5,None),('pop-small-in',252.1,-23,-.4,None),('pop-small-in',252.4,-24,.2,None),('pop-small-in',252.7,-24,.4,None),('pop-small-in',253.0,-25,-.1,None),('swipe-medium-soft',253.05,-23,-.5,None),('pop-medium-in',253.9,-22,.6,None),
('impact-heavy-soft',255.5,-18,0,None),('pop-medium-in',256.52,-22,0,None),('boom-hit-soft',257.45,-19,0,None),('pop-medium-in',258.62,-22,-.3,None),('wind',258.5,-25,0,2.2),('pop-small-in',259.17,-22,.3,None),('riser-1s-soft',259.95,-24,0,None),('impact-medium-firm',261.0,-19,0,None),('bass-rumble-short',261.05,-23,0,None),
('impact-heavy-firm',262.23,-17,0,None),('mechanical-ratchet-light',262.95,-24,-.5,.6),('impact-medium-soft',263.6,-19,-.5,None),('impact-medium-firm',265.42,-20,-.3,None),('impact-medium-firm',266.36,-20,0,None),('impact-medium-firm',267.02,-20,.4,None),('cinematic-slam-big',268.1,-19,0,None),('pop-medium-in',268.7,-22,.3,None),('pop-medium-in',269.78,-22,0,None),('pop-medium-in',271.13,-22,-.2,None),('shimmer-medium-soft',272.5,-24,0,None),('pop-medium-in',272.65,-23,-.3,None),
('pop-medium-in',274.3,-23,-.4,None),('waves',275.3,-25,.5,2.),('brass',276.4,-22,.3,None),('impact-heavy-soft',276.45,-20,.2,None),('notification-success-pluck',276.25,-25,.4,None),
('pop-medium-in',277.8,-22,0,None),('impact-medium-soft',278.78,-18,0,None),('foley-wood-touch',279.22,-20,.3,None),('swipe-medium-soft',280.45,-23,-.5,None),('pop-medium-in',281.38,-22,-.4,None),('pop-medium-in',281.52,-22,.4,None),('foley-fabric-slide',281.75,-23,0,None),('digital-radio',282.16,-28,-.4,.4),('digital-radio',282.6,-28,.4,.4),('foley-fabric-slide',282.4,-24,0,None),('pop-medium-in',283.05,-21,.3,None),('foley-fabric-slide',283.7,-24,0,None),('transform-stretch',285.2,-22,0,None),('pop-medium-in',286.0,-21,.3,None),('riser-1s-soft',286.5,-25,-.2,None),('pop-medium-in',287.4,-22,-.4,None),
('mechanical-ratchet-light',288.6,-24,-.5,.7),('impact-medium-soft',289.35,-19,-.5,None),('click-clap-soft',290.6,-19,0,None),('foley-wood-touch',291.36,-16,0,None),('impact-heavy-soft',291.36,-18,0,None),('writing-pencil-draw',292.55,-18,-.2,1.3),('writing-pencil-draw',293.85,-18,.2,1.3),('swipe-medium-soft',292.35,-24,-.5,None),('pop-medium-in',293.95,-22,-.5,None),('foley-wood-slide',295.35,-21,0,None),('pop-small-in',295.5,-22,.2,None),('shimmer-medium-bright',295.95,-23,-.3,None),('props-splash',296.7,-22,-.4,None),
('data-countup-medium',297.85,-24,.2,1.0),('data-number-land',298.85,-21,.2,None),('pop-small-in',298.12,-23,-.4,None),('pop-small-in',298.32,-23,-.5,None),('writing-pencil-draw',300.5,-18,-.3,.9),('writing-pencil-draw',301.4,-18,.2,.9),('swipe-medium-soft',300.85,-24,-.5,None),('foley-paper-slide',301.95,-19,0,None),('impact-medium-soft',302.5,-19,0,None),('foley-wood-touch',302.62,-22,-.4,None),('foley-wood-touch',302.75,-23,.4,None)]
