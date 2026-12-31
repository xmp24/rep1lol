"""animated explainer scenes. each: fn(f?,D,u,d,at) -> frame"""
from scenes import *
import numba as nb
from ui import _num,_nz,_glyph
from scenes import _pt
R_={}
def reg_(f): R_[f.__name__.strip('_')]=f; return f
def draw(q,u,d,at):
    f=R_[q['name']](q['d'],u,d,at); f=np.ascontiguousarray(f); imp=overlays(f,q,u,d,at); return shake(finish(f,5),imp,u)
@lru_cache(12)
def _blur(n,dark,tint,b): im=cv2.resize(cv2.imread(f'/home/claude/m3/img/{n}.jpg'),(480,270),interpolation=3); im=cv2.GaussianBlur(im,(0,0),b).astype(np.float32); im=im*(1-dark)+np.array(tint,np.float32)*dark; return cv2.resize(np.clip(im,0,255).astype(np.uint8),(int(W*1.12),int(H*1.12)),interpolation=cv2.INTER_CUBIC)
def bg(n,u,dark=.55,tint=(52,30,16),b=5,t0=None,d=8):
    if t0 is not None:
        k=ease(u,t0-.35,t0+.15)
        if k<1: g=np.ascontiguousarray(picture(n,clamp(u/d),'push')); return g if k<=0 else cv2.addWeighted(bg(n,u,dark,tint,b),k,g,1-k,0)
    im=_blur(n,dark,tint,b); x=W*.06*(1+.8*np.sin(u*.16-.8)); y=H*.06*(1+.7*np.sin(u*.13)); M_=np.float32([[1,0,-x],[0,1,-y]]); return cv2.warpAffine(im,M_,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
NAVY=((74,40,22),(40,20,10)); WHITE=(255,255,255); GOLD=(60,205,255); RED=(60,60,232); BLUE=(240,160,60); GRN=(90,200,90); ORG=(50,140,250); CO={'b':((245,190,90),(200,110,30)),'o':((90,180,255),(30,100,235)),'g':((120,215,130),(50,150,60)),'r':((110,110,250),(40,40,200))}
def title(f,s,u,t0=.1,y=92,h=64): 
    k=ease(u,t0,t0+.35)
    if k>0: plate_txt(f,s,W/2,y-30*(1-k),h*.72,WHITE,k); w=_pt(s,int(h*.72/.7),WHITE).shape[1]; g=ease(u,t0+.15,t0+.6); cv2.line(f,(int(W/2-w/2*g),int(y+h*.72)),(int(W/2+w/2*g),int(y+h*.72)),GOLD,5,cv2.LINE_AA)
def card(f,x,y,w,h,a=1.,col=NAVY,edge=(150,110,70)): rrect(f,x-w/2+6,y-h/2+14,x+w/2+6,y+h/2+14,28,(8,4,2),.45*a); rrect(f,x-w/2,y-h/2,x+w/2,y+h/2,28,col,.93*a,edge,3)
def picard(f,n,x,y,w,h,u,t0,rot=0,k=None,edge=WHITE):
    s=outback(u,t0,.36)
    if s<.03: return
    P=picture(n,clamp((u-t0)/7),'push',(int(w),int(h))); m=np.full((int(h)+18,int(w)+18,4),255,np.uint8); m[...,:3]=edge; m[9:-9,9:-9,:3]=P; m=cv2.copyMakeBorder(m,3,3,3,3,cv2.BORDER_CONSTANT,value=(0,0,0,0)); shadow(f,x+8,y+20,w*.6*s,h*.62*s,.5); sprite(f,m,x,y+60*(1-min(1,s)),m.shape[0]*s,rot=rot+(1-min(1,s))*9)
def ar(f,x0,y0,x1,y1,col,w=12,g=1.,a=1.):
    x1,y1=mix(x0,x1,g),mix(y0,y1,g); L=np.hypot(x1-x0,y1-y0)
    if L<6: return
    an=np.arctan2(y1-y0,x1-x0); hd=min(L,w*3.0); bx,by=x1-hd*.8*np.cos(an),y1-hd*.8*np.sin(an); o=f if a>=1 else f.copy()
    for c,e in(((18,12,10),7),(col,0)):
        cv2.line(o,(int(x0),int(y0)),(int(bx),int(by)),c,int(w+e),cv2.LINE_AA); p=[(x1+e*np.cos(an),y1+e*np.sin(an))]+[(x1-hd*np.cos(an)+s*(hd*.62+e*.7)*np.sin(an)-e*.4*np.cos(an),y1-hd*np.sin(an)-s*(hd*.62+e*.7)*np.cos(an)-e*.4*np.sin(an)) for s in(1,-1)]; cv2.fillPoly(o,[np.round(np.array(p)*8).astype(np.int32)],c,cv2.LINE_AA,3)
    if a<1: cv2.addWeighted(o,a,f,1-a,0,f)
def fmt(v): return f'{v:,.0f}'
# ---------------------------------------------------------------- real relief cut open
@nb.njit(fastmath=True,cache=True)
def _cut(f,h,c,y0,ks,dy,px,x_off,strata,hz):
    n,m=h.shape; H,W=f.shape[:2]; top=np.full(W,H,np.int32)
    for i in range(n-1,-1,-1): # front to back, i=n-1 = front row
        z=(n-1-i)/(n-1); sc=1-.20*z; yb=y0-dy*z; 
        for x in range(W):
            U=((x-W/2)/sc+W/2+x_off*(1-.6*z))/W*(m-1)
            if U<0 or U>=m-1.01: 
                U=min(max(U,0.),m-1.02)
            a=int(U); g=U-a; hv=h[i,a]*(1-g)+h[i,a+1]*g; y=int(yb-hv*ks*sc)
            if y<0: y=0
            if y<top[x]:
                fz=z*hz
                for k in range(3):
                    v=c[i,a,k]*(1-g)+c[i,a+1,k]*g; 
                    e=(h[i,a+1]-h[i,a])*px; e=e/(1+abs(e)); v*=1+.42*e; v=v*(1-fz)+(235-k*22)*fz; v=min(255.,max(0.,v))
                    for q in range(y,top[x]): f[q,x,k]=v
                if i==n-1:
                    for q in range(y,H):
                        dd=q-y; w=np.sin((q*.050+np.sin(x*.0042)*2.2+np.sin(x*.013)*.7)); s=.86+.10*w+.05*np.sin(q*.33+x*.02)
                        if dd<7: s*=1.55
                        s*=max(.42,1-max(0,q-420)/1150.)
                        f[q,x,0]=min(255,strata[0]*s); f[q,x,1]=min(255,strata[1]*s); f[q,x,2]=min(255,strata[2]*s)
                top[x]=y
    return top
SEC={'alps':('euro',(6.0,14.6,45.6,48.0),5.2,(82,112,150)),'andes':('andes',(-72.6,-60.6,-21.2,-17.6),5.6,(78,108,156)),'sand':('andes',(-74.8,-61.5,-19.2,-16.0),5.6,(78,108,156))}
@lru_cache(3)
def _sec(k):
    r,(a,b,c,d),mx,_=SEC[k]; A,B,C_,D_,kk=T.REG[r]; mp,h=T.patch(r); n,m=220,1100; lo=np.linspace(a,b,m); la=np.linspace(d,c,n)
    X,Y=np.meshgrid(((lo-A)*60-.5).astype(np.float32),((D_-la)*60-.5).astype(np.float32)); hh=cv2.remap(h,X,Y,cv2.INTER_LINEAR); q=mp[0]; f=q.shape[1]/((B-A)); X,Y=np.meshgrid(((lo-A)*f-.5).astype(np.float32),((D_-la)*f-.5).astype(np.float32)); cc=cv2.remap(q,X,Y,cv2.INTER_LINEAR)
    if k=='alps':
        X=np.linspace(45.35,48.35,m); q=[]; # cut south -> north through the Tyrol so both plains are visible
        lon=np.linspace(9.9,12.3,n)[::-1]; Xm,Ym=np.meshgrid(X,lon); hh=cv2.remap(h,((Ym-A)*60-.5).astype(np.float32),((D_-Xm)*60-.5).astype(np.float32),cv2.INTER_LINEAR); q=mp[0]; cc=cv2.remap(q,((Ym-A)*f-.5).astype(np.float32),((D_-Xm)*f-.5).astype(np.float32),cv2.INTER_LINEAR)
    return np.ascontiguousarray(cv2.GaussianBlur(hh,(0,0),2.6 if k!='alps' else 1.7,sigmaY=1.2).astype(np.float32)),cc.astype(np.float32)
def sky(u,a=(214,150,84),b=(246,226,204)): g=np.linspace(0,1,H,dtype=np.float32)[:,None,None]; g=np.clip(g/.62,0,1); return np.broadcast_to(np.array(a,np.float32)*(1-g)+np.array(b,np.float32)*g,(H,W,3)).astype(np.uint8).copy()
def front(k,x,u,d,y0=700,ks=78):
    h,_=_sec(k); x0=-60+120*prog(u,d); U=(np.asarray(x,float)+x0)/W*(h.shape[1]-1); return y0-np.interp(U,np.arange(h.shape[1]),h[-1])*ks
def cutaway(k,u,d,rise=1.,y0=700,ks=78,dy=230):
    f=sky(u); h,c=_sec(k); x0=-60+120*prog(u,d); top=_cut(f,h*rise,c,y0,ks,dy,13.,x0,np.array(SEC[k][3],float),.55); return f,top
def ylev(ft,y0=700,ks=78): return y0-ft*.0003048*ks
def lev(f,ft,s,u,t0,x0=0,x1=W,col=GOLD,y0=700,ks=78,tx=None):
    y=ylev(ft,y0,ks); g=ease(u,t0,t0+.6)
    if g>0: line(f,[(x0,y),(x1,y)],col,5,g,dash=34); plate(f,s,tx or x0+190,y+58,92,u,t0+.2)
@reg_
def block(D,u,d,at):
    k=D['kind']; f,top=cutaway(k,u,d,mix(.12,1,outback(u,.05,.8)))
    if D['word']=='bottom':
        t0=at('live')-.1; tb=at('bottom')-.5
        for i,x in enumerate((90,230,360)): icon(f,('Houses','House with garden')[i%2],x,float(front(k,x,u,d))-44,120,u,t0+i*.07)
        for i,x in enumerate((1500,1640,1790)): icon(f,('Houses','House with garden')[i%2],x,float(front(k,x,u,d))-44,120,u,t0+.25+i*.07)
        for i,x0_ in enumerate((560,860,1130)): xs=np.arange(x0_-120,x0_+120,8); fr=front(k,xs,u,d); j=int(np.argmax(fr)); icon(f,'Houses',xs[j],fr[j]-36,96,u,at('mountains,')+i*.12); ar(f,xs[j],fr[j]-330,xs[j],fr[j]-105,GOLD,16,ease(u,tb-.8+i*.1,tb-.4+i*.1))
        plate(f,'ALMOST EVERYBODY LIVES DOWN HERE',W/2,930,100,u,tb)
    elif D['word']=='flat':
        for i,x in enumerate((560,820,1060,1330)): j=int(np.argmin(top[x-90:x+90])+x-90); icon(f,'Snowflake',j,top[j]-52,76,u,at('glaciers')+i*.1,at('deep')+.4)
        for i,x in enumerate((640,905,1190)):
            xs=np.arange(x-130,x+130,8); fr=front(k,xs,u,d); q_=int(np.argmax(fr)); j=int(xs[q_]); ar(f,j,fr[q_]-330,j,fr[q_]-14,GOLD,14,ease(u,at('deep')+i*.12,at('deep')+.4+i*.12))
        stamp(f,'NO FLAT LAND',W/2,880,170,u,at('flat')-.05)
    else:
        t0=at('stays')-.1; ar(f,120,760,420,430,GOLD,18,ease(u,at('first'),at('wall')+.5)) if u<t0+.3 else None
        lev(f,12300,'12,000 FT',u,t0,300,1330,tx=820)
        for i,x in enumerate((560,680,800,930,1060,1180)): icon(f,('Houses','Llama')[i%2],x,float(front(k,x,u,d))-36,96,u,t0+.4+i*.07)
        stamp(f,'IT STAYS UP',W/2,900,170,u,t0+.35)
    return f
@reg_
def profile(D,u,d,at):
    f,top=cutaway('alps',u,d,1.,730,110,120); y=730-4.15*110; g=ease(u,.15,1.1); line(f,[(0,y),(W,y)],GOLD,8,g,glow=.8)
    icon(f,'Houses',230,y-58,130,u,.2); plate(f,'EL ALTO  13,600 FT',620,y-64,104,u,.35); plate(f,'THE ALPS',W/2,900,130,u,at('alps')-.3)
    return f
@reg_
def sandwich(D,u,d,at):
    f,top=cutaway('sand',u,d,1.,690,82,230); 
    for (w,s,x,ics,c) in (('desert','DESERT',215,('Cactus','Sun'),1),('jungle','JUNGLE',1690,('Palm tree','Mosquito'),1),('middle','COOL HIGH STRIP',930,('Houses','Potato','Droplet'),0)):
        t0=at(w)-.15
        for i,n in enumerate(ics): xx=x+(i-(len(ics)-1)/2)*150; yy=float(front('sand',xx,u,d,690,82))-50 if n not in('Sun','Mosquito','Droplet','Potato') else max(120,top[int(clamp(xx,0,W-1))]-90); icon(f,n,xx,yy,130,u,t0+i*.1,bob=5)
        plate(f,s,x,910 if c else 880,92 if c else 124,u,t0+.15)
    return f
@reg_
def overlay(D,u,d,at):
    cam=T.Cam(-67.6+.6*prog(u,d),-18.3,mix(2300,1900,prog(u,d)),30,0); f=np.ascontiguousarray(T.draw(cam,u,sat=.88)); alt=smooth([(-70.4,-14.7),(-69.2,-15.2),(-68.2,-16.4),(-67.2,-17.6),(-66.3,-19),(-65.9,-21),(-66,-23),(-66.8,-25),(-68,-25.4),(-68.4,-23),(-68.6,-21),(-69.3,-18.6),(-70.3,-16.8),(-71.2,-15.4),(-70.4,-14.7)]); 
    def poly(P,col,a,hh=3.9):
        x,y,_,v=cam.proj(P[:,0],P[:,1],np.full(len(P),hh)); o=f.copy(); q=np.round(np.stack([x,y],1)*8).astype(np.int32); cv2.fillPoly(o,[q],col,cv2.LINE_AA,3); cv2.addWeighted(o,a,f,1-a,0,f); cv2.polylines(f,[q],True,WHITE,5,cv2.LINE_AA,3); return x.mean(),y.mean()
    x,y=poly(alt,(60,190,255),.42*ease(u,.1,.6)); plate(f,'THE ALTIPLANO',x-20,y+120,84,u,.3)
    t0=at('size')-.5; k=ease(u,t0,t0+1.1)
    if k>0:
        A=rings('alps')[0]; an=np.radians(-62*k); X=(A[:,0]-10.6)*np.cos(np.radians(46.5)); Y=A[:,1]-46.4; X,Y=X*np.cos(an)-Y*np.sin(an),X*np.sin(an)+Y*np.cos(an); cx,cy=mix(-52,-59.6,k),mix(-12,-19.5,k); P=np.stack([cx+X/np.cos(np.radians(19)),cy+Y],1); x,y=poly(P,(240,150,70),.6,.6); plate(f,'THE ALPS',x,y,84,u,t0+.5)
    return f
# ---------------------------------------------------------------- numbers
@reg_
def versus(D,u,d,at):
    f=np.zeros((H,W,3),np.uint8); A,B=D['a'],D['b']; big=B[0]=='EL ALTO'; im=('juf','elalto') if big else ('milan','potosi')
    for j,(q,n) in enumerate(((A,im[0]),(B,im[1]))):
        P=picture(n,prog(u,d),'push',(960,H)); P=(P*(.50 if j==0 else .62)).astype(np.uint8); o=0; y0=o if j else -o; a,b=max(0,y0),min(H,H+y0); f[a:b,960*j:960*j+960]=P[a-y0:b-y0]
        t0=(at('Thirty'),at('nine'))[j] if big else (at('hundred')*.6,at('hundred')*.6)[j]; k=1-(1-clamp((u-t0)/(.3 if q[1]<100 else 1.1)))**3; x=480+960*j
        if u>t0: counter(f,round(q[1]*k),None,x,470,(190 if j==0 and big else 250)*(1 if big or j else .82),color='#ffd23c' if j else None); plate(f,q[0],x,720,112,u,t0); plate_txt(f,'PEOPLE' if big else 'PEOPLE IN '+q[2],x,850,40,WHITE,ease(u,t0,t0+.3))
    cv2.rectangle(f,(955,0),(965,H),WHITE,-1); icon(f,'Vs button',W/2,H/2-60,170,u,.35) if os.path.exists(EM+'Vs button') else None; return f
@reg_
def bars(D,u,d,at):
    f=bg('grenoble' if D['rows'][0][0]=='GRENOBLE' else 'altiplano' if D['rows'][0][0]=='DAVOS' else 'quito',u,.60); title(f,D['title'],u); n=len(D['rows']); y1=900; hh=640; gap=min(400,1560/n); mx=D['mx']
    for v in range(0,mx+1,2000 if mx<12000 else 4000):
        y=y1-hh*v/mx; g=ease(u,.1,.7); cv2.line(f,(130,int(y)),(int(130+1660*g),int(y)),(150,130,110),2,cv2.LINE_AA)
        if g>.5: plate_txt(f,fmt(v)+(' FT' if v else ''),1800,y-26,24,(220,210,200),g)
    for i,(s,v,w,c) in enumerate(D['rows']):
        t0=(at(w) if w else .15); x=W/2+(i-(n-1)/2)*gap
        if u<t0: continue
        k=outback(u,t0,.75); h=hh*v/mx*k; bw=min(210,gap*.56); a,b=CO[c]; rrect(f,x-bw/2+10,y1-h+12,x+bw/2+18,y1,18,(10,6,4),.4); rrect(f,x-bw/2,y1-h,x+bw/2,y1+20,20,(a,b)); rrect(f,x-bw/2+12,y1-h+14,x-bw/2+30,y1-10,8,(255,255,255),.28); rrect(f,x-bw/2-20,y1,x+bw/2+20,y1+24,6,(60,40,28))
        icon(f,'Houses' if v<6000 else 'Cityscape',x,y1-h-58,130,u,t0+.1); plate(f,fmt(v*min(1,k))+' FT',x,y1-h+66 if h>150 else y1-h-160,84,u,t0+.1,mw=gap*.66); plate(f,s,x,y1+92,92,u,t0,mw=gap*.92)
    return f
@reg_
def bignum(D,u,d,at):
    n={'$':'chicago_night','€':'munich_now','2':'swamp'}[D['v'][0]]; t0=max(.1,at(D['a'])-.5); f=bg(n,u,.48,b=2.5,t0=min(t0,at(D['bw'])),d=d)
    for i in range(26):
        if D['v'][0] in '$€': q=(h1(i,2)+u*(.10+.1*h1(i,3)))%1; icon(f,'Money with wings' if i%3==0 else 'Coin',h1(i)*W,-80+q*(H+160),52+50*h1(i,4),a=.85*ease(u,t0,t0+.4),rot=40*np.sin(u*1.3+i),sh=False) if u>t0 else None
    if u>t0: im=_num(D['v'],'#ffd23c'); w=im.shape[1]*330/im.shape[0]; h=330*min(1,W*.88/w); e=outback(u,t0,.32); shadow(f,W/2,470,760*e,240*e,.55); sprite(f,im,W/2,450,h*e*(1+.02*np.sin(u*2)))
    plate(f,D['b'],W/2,760,130,u,at(D['bw'])-.1); plate(f,D['top'],W/2,190,120,u,t0+.2) if 'top' in D else None; return shake(f,np.exp(-(u-t0-.1)*7) if u>t0+.1 else 0,u)
@reg_
def counter_(D,u,d,at):
    f=bg('rail_yard',u,.42,b=3)
    for i,(v,s,w) in enumerate(D['rows']):
        t0=at(w)-.05; y=330+400*i; card(f,W/2,y,1500,320,ease(u,t0-.25,t0)); 
        if u>t0: k=1-(1-clamp((u-t0)/1.2))**3; counter(f,round(v*k),None,560,y,210,color='#ffd23c'); plate(f,s,1180,y-40,80,u,t0+.1); [icon(f,'Locomotive' if i==0 else 'High-speed train',(900+j*170+u*150)%850+860,y+80,100,u,t0+.2,sh=False) for j in range(5)]
    plate(f,'EVERY SINGLE DAY',W/2,985,96,u,at('every')); return f
R_['counter']=R_.pop('counter')
@reg_
def line_(D,u,d,at):
    pop='POPULATION' in D['title']; f=bg('chicago_skyline' if pop else 'krupp',u,.62); title(f,D['title'],u); P=np.array(D['pts'],float); x0,x1,y0,y1=230,1700,890,230; X=lambda q:x0+(q-P[0,0])/(P[-1,0]-P[0,0])*(x1-x0); mx=P[:,1].max()*1.08; Y=lambda v:y0-(y0-y1)*v/mx
    for i in range(6): y=y0-(y0-y1)*i/5; cv2.line(f,(x0,int(y)),(int(mix(x0,x1,ease(u,.1,.7))),int(y)),(120,100,84),2,cv2.LINE_AA)
    for q in ((1840,1850,1860,1870,1880,1890) if pop else (1955,1970,1980,1990,2000,2010,2018)): plate_txt(f,str(q),X(q),y0+48,26,(225,215,205),ease(u,.3,.7))
    xs=np.linspace(P[0,0],P[-1,0],240); ys=PchipInterpolator(P[:,0],P[:,1])(xs); Q=np.stack([X(xs),Y(ys)],1)
    if 'upto' in D: 
        t0=at('four')-.3; f=bg('krupp',u,.5,t0=.6,d=d); title(f,'COAL MINERS IN THE RUHR, 1955',u,.5); k=1-(1-clamp((u-t0)/1.2))**3
        if u>t0: counter(f,round(479316*k),None,W/2,300,220,color='#ffd23c')
        [icon(f,'Man factory worker',180+(j%16)*104,530+(j//16)*150,140,u,t0+.1+j*.025) for j in range(48)]; return f
    ks=[]; pt=0; 
    for (q,s,w) in D['marks']: ks.append((at(w),(q-P[0,0])/(P[-1,0]-P[0,0])))
    if not pop: ks=[(.4,0),(d*.45,.4),(d*.82,1.)]
    tt=[.2]+[k[0] for k in ks]; gg=[0.]+[k[1] for k in ks]; g=float(np.interp(u,tt,gg)); n=max(2,int(round(1+239*g))); a=np.vstack([Q[:n],[Q[n-1,0],y0],[Q[0,0],y0]]); o=f.copy(); cv2.fillPoly(o,[np.round(a*8).astype(np.int32)],(60,150,250) if not pop else (90,190,90),cv2.LINE_AA,3); cv2.addWeighted(o,.38,f,.62,0,f); c=(60,90,245) if not pop else (110,225,120); e=line(f,Q[:n],c,11,1.,glow=.6)
    if g>0: icon(f,'Man factory worker' if not pop else 'Cityscape',e[0],e[1]-62,110,u,.2)
    for (q,s,w),(tm,_) in zip(D['marks'],ks if pop else ks[1:]):
        if u>tm: cv2.circle(f,(int(X(q)),int(Y(np.interp(q,P[:,0],P[:,1])))),14,WHITE,-1,cv2.LINE_AA); plate(f,s,X(q)+(-190 if q>1880 else 70 if q<1840 else 30),Y(np.interp(q,P[:,0],P[:,1]))-(150 if q!=1890 else -40),84,u,tm)
    return f
R_['line']=R_.pop('line')
@reg_
def recap(D,u,d,at):
    n=len(D['rows']); f=bg(D['rows'][0][0],u,.66,t0=at(D['rows'][0][2])-.4,d=d); w=420; 
    if n: 
        for i,(im,s,wd) in enumerate(D['rows']):
            t0=max(.05,at(wd)-(.5 if i else .4)); x=W/2+(i-(n-1)/2)*455; hot=ease(u,t0,t0+.2)*(1-ease(u,t0+2.2,t0+2.6)); picard(f,im,x,500+6*np.sin(u*1.1+i),w-14,520,u,t0,rot=(-1.6,1.2,-1,1.6)[i%4],edge=(60,205,255) if hot>.5 else WHITE); 
            if u>t0+.2: stamp(f,str(i+1),x-150,270,120,u,t0+.15); plate(f,s,x,848,100,u,t0+.3,mw=440)
    return f
# ---------------------------------------------------------------- v1 specials
def tcol(T_): return np.array([np.interp(T_,[10,32,52,68,85],[250,235,150,90,50]),np.interp(T_,[10,32,52,68,85],[225,190,190,205,150]),np.interp(T_,[10,32,52,68,85],[215,120,120,130,250])],np.float32)
@reg_
def ladder(D,u,d,at):
    s0=D['start']; end=(at('freezer')-.2) if s0<60 else at('nine')+1.6; b=(at('start')+.3) if s0<60 else at('climb'); g=ease(u,b,max(b+1.5,end)); ft=9000*g; tm=s0-3*ft/1000; f=bg('alps_winter' if s0<60 else 'sun_equator',u,.45,tuple(float(v)*.55 for v in tcol(tm)),6)
    P=np.array([(-20,1000),(330,1000),(1460,300),(1700,250),(1960,250)],float); xs=np.arange(0,W,6); ys=PchipInterpolator(P[:,0],P[:,1])(xs); Q=np.vstack([np.stack([xs,ys],1),[W,H],[0,H]]); ov=f.copy(); m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.round(Q*8).astype(np.int32)],255,cv2.LINE_AA,3); al=np.clip((1000-np.arange(H,dtype=np.float32))/700*9000,0,9000); C_=np.stack([tcol(s0-3*a/1000) for a in al])[:,None,:]*.80; a=(m.astype(np.float32)/255)[...,None]; f=(f*(1-a)+C_*a).astype(np.uint8); cv2.polylines(f,[np.round(np.stack([xs,ys],1)*8).astype(np.int32)],False,WHITE,7,cv2.LINE_AA,3)
    X=lambda q:np.interp(q,[0,9000],[330,1460]); Y=lambda q:float(np.interp(X(q),xs,ys))
    for k in range(0,10,3 if 0 else 1):
        x,y=X(k*1000),Y(k*1000); on=ft>=k*1000; cv2.circle(f,(int(x),int(y)),11,GOLD if on else (190,190,190),-1,cv2.LINE_AA)
        if k%3==0: plate_txt(f,fmt(k*1000)+' FT',x+30,y+48,24,WHITE,1,align=0)
    icon(f,'Person walking facing right',X(ft)-10,Y(ft)-78,150,u,.1,bob=4 if g<1 else 0); x,y=530,330; card(f,x,y,640,300,ease(u,0,.3)); icon(f,'Thermometer',x-215,y,190,u,.1,sh=False); im=_num(f'{tm:.0f}°F','#%02x%02x%02x'%tuple(int(v) for v in np.clip(tcol(tm)[::-1]*1.1,0,255))); sprite(f,im,x+95,y,150)
    plate(f,D['label'],W-300,980,120,u,.15)
    if s0<60: plate(f,'-3°F  EVERY 1,000 FT',W/2-430,560,92,u,at('three')-.2)
    if s0<60: t=at('freezer')-.1; icon(f,'Cold face',1620,150,190,u,t); plate(f,'FREEZER',1620,340,110,u,t) ; return f
    t=at('spring')-.1; icon(f,'Blossom',1620,140,180,u,t); plate(f,'SPRING, ALL YEAR',1540,340,100,u,t); return f
@reg_
def crops(D,u,d,at):
    f=picture('altiplano',prog(u,d),'pan'); f=np.ascontiguousarray((f*.62).astype(np.uint8))
    for i,(n,s,w) in enumerate((('Bread','WHEAT','Wheat'),('Ear of corn','CORN','Corn'),('Grapes','GRAPES','dead'))):
        x=W/2+(i-1)*520; t0=.1+i*.08; td=at(w)+(.45 if i<2 else -.2); k=ease(u,td,td+.7); card(f,x,520,430,560,ease(u,t0,t0+.3)); im=ic(n).copy()
        if k>0: g=im[...,:3].mean(2,keepdims=True); im[...,:3]=np.clip(im[...,:3]*(1-k)+(g*np.array([.50,.72,.95]))*k,0,255)
        s_=outback(u,t0,.35); sprite(f,im,x+30*k,470+50*k,330*s_*(1-.12*k),rot=40*k); plate(f,s,x,735,88,u,t0+.1); icon(f,'Cross mark',x,470,250,u,td+.35)
    plate(f,'12,000 FT',W/2,130,120,u,at('twelve')); return f
@reg_
def famine(D,u,d,at):
    f=np.zeros((H,W,3),np.uint8); k=prog(u,d); f[:,:960]=picture('alps_winter',k,'push',(960,H)); f[:,960:]=picture('storehouse',k,'push',(960,H)); f=(f*.62).astype(np.uint8); cv2.rectangle(f,(955,0),(965,H),WHITE,-1)
    t=at('Europe'); plate(f,'EUROPE',480,130,120,u,.2); te=at('empty')-.1; 
    for i in range(12): icon(f,'House',150+(i%4)*220,390+(i//4)*170,140,u,t-.4+i*.03,te+.12*h1(i)*8)
    plate(f,'ONE BAD HARVEST',480,960,92,u,at('bad'))
    plate(f,'ANDES',1440,130,120,u,.3); t2=at('Andes'); 
    for i in range(12): icon(f,('Potato','Amphora')[i%3==2],1110+(i%4)*220,390+(i//4)*170,130,u,t2+.1+i*.1)
    icon(f,'Snowflake',1440,560,360,u,at('cold'),at('running')); stamp(f,'FREE REFRIGERATOR',1440,950,130,u,at('free'),('#2f7fd8','#123f8c')); return f
@reg_
def oxygen(D,u,d,at):
    f=bg('breath',u,.42,(70,40,20),4); title(f,'OXYGEN IN EVERY BREATH',u); t=at('forty')-.2; 
    for i in range(50):
        c,r=i%10,i//10; x=330+c*140; y=250+r*132; gone=h1(i,9); order=np.argsort(h1(np.arange(50),9)).tolist().index(i); k=ease(u,t+order*.03,t+order*.03+.35) if order<20 else 0; s=outback(u,.05+i*.008,.3)*(1-k*.75); yy=y-60*k+5*np.sin(u*1.7+i); 
        o=f if k==0 else f.copy(); cv2.circle(o,(int(x),int(yy)),int(54*s),(235,180,90) if k<.01 else (120,110,105),-1,cv2.LINE_AA); cv2.circle(o,(int(x),int(yy)),int(54*s),(255,240,215),4,cv2.LINE_AA); cv2.circle(o,(int(x-27*s),int(yy-27*s)),int(7*s),WHITE,-1,cv2.LINE_AA); plate_txt(o,'O₂' if 0 else 'O2',x,yy+4,24*s,WHITE)
        if k>0: cv2.addWeighted(o,1-k*.85,f,k*.85,0,f)
    stamp(f,'40% LESS',W/2,955,160,u,t+.2); return f
@reg_
def rule(D,u,d,at):
    f=np.hstack([picture('sun_equator',prog(u,d),'push',(960,H)),picture('treeline',prog(u,d),'push',(960,H))]); f=(f*.45).astype(np.uint8); f[:,960:]=(f[:,960:]*mix(.4,1,ease(u,at('Far')-.3,at('Far')))).astype(np.uint8); cv2.rectangle(f,(955,0),(965,H),WHITE,-1)
    for j,(s,t0,a,b,top,bot,ic0,ic1,t1) in enumerate((('NEAR THE EQUATOR',at('Near'),85,62,'AIR CONDITIONING','HOT','Hot face','Blossom',at('air')),('FAR FROM IT',at('Far'),50,14,'FREEZER','MILD','Slightly smiling face','Cold face',at('freezer')))):
        e=outback(u,max(.0,t0-.2),.6); cx=490+940*j; 
        if u<t0-.2: continue
        P=np.array([(-420,0),(-350,-90),(-300,-190),(-235,-240),(-190,-360),(-120,-420),(-85,-520),(-20,-640),(25,-560),(60,-570),(110,-440),(165,-410),(205,-290),(280,-220),(320,-110),(420,0)],float)*[1,e]+[cx,940]; m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.round(P*8).astype(np.int32)],255,cv2.LINE_AA,3); g=np.clip((940-np.arange(H,dtype=np.float32))/640,0,1); C_=np.stack([tcol(mix(a,b,q)) for q in g])[:,None,:]; sh=1+.12*np.sign(cx-np.arange(W,dtype=np.float32))[None,:,None]; al=(m.astype(np.float32)/255)[...,None]; f=(f*(1-al)+np.clip(C_*sh,0,255)*al).astype(np.uint8); cv2.polylines(f,[np.round(P*8).astype(np.int32)],False,WHITE,6,cv2.LINE_AA,3)
        plate(f,s,cx,1000,84,u,t0); icon(f,ic0,cx-190,860,130,u,t0+.2); icon(f,ic1,cx+10,225,150,u,t1-.1); plate(f,top,cx,430,92,u,t1)
    return f
@reg_
def flip(D,u,d,at):
    f=bg('highway',u,.6); title(f,"THE MOUNTAINS' ADVANTAGES",u)
    for i,s in enumerate(D['rows']):
        y=270+i*195; t0=.1+i*.08; card(f,W/2,y,1200,160,ease(u,t0,t0+.25)); n=('Snowflake','Mosquito','Potato','Compass')[i]; icon(f,n,W/2-470,y,120,u,t0+.1,sh=False); plate_txt(f,s,W/2-370,y,58,WHITE,ease(u,t0,t0+.3),align=0); t1=.95+i*.72; g=ease(u,t1,t1+.22)
        if g>0: line(f,[(W/2-385,y),(W/2+420,y)],RED,14,g); icon(f,'Cross mark',W/2+500,y,120,u,t1+.1)
    return f
# ---------------------------------------------------------------- v2 specials
def track_(f,y,x0=0,x1=W,h=16,u=0):
    for x in np.arange(x0-(0),x1,46): cv2.rectangle(f,(int(x),int(y-6)),(int(x+20),int(y+30)),(52,74,104),-1)
    for q in(0,20): cv2.line(f,(int(x0),int(y+q)),(int(x1),int(y+q)),(200,205,212),6,cv2.LINE_AA)
@lru_cache(8)
def _train(n,col): return None
def train(f,x,y,s=1.,n=5,col=(60,130,240),dirn=1,seed=0):
    """vector side view freight train, nose at x"""
    C_=((60,60,205),(190,120,40),(70,160,70),(40,150,235),(140,90,150)); 
    for i in range(n,0,-1):
        a=x-dirn*(i*190+20)*s; x0,x1=sorted((a,a+dirn*176*s))
        if x1<-20 or x0>W+20: continue
        c=C_[(i+seed)%5]; rrect(f,x0,y-96*s,x1,y-14*s,6*s,(tuple(int(v*1.12) for v in c),tuple(int(v*.72) for v in c)),1,(30,22,18),2)
        for k in range(1,9): cv2.line(f,(int(x0+k*(x1-x0)/9),int(y-90*s)),(int(x0+k*(x1-x0)/9),int(y-20*s)),tuple(int(v*.62) for v in c),2,cv2.LINE_AA)
        for w in(.2,.8): cv2.circle(f,(int(mix(x0,x1,w)),int(y-6*s)),int(15*s),(28,26,26),-1,cv2.LINE_AA); cv2.circle(f,(int(mix(x0,x1,w)),int(y-6*s)),int(6*s),(150,150,150),-1,cv2.LINE_AA)
    x0,x1=sorted((x-dirn*185*s,x)); 
    if x1>-20 and x0<W+20:
        rrect(f,x0,y-112*s,x1,y-14*s,14*s,(tuple(min(255,int(v*1.2)) for v in col),tuple(int(v*.7) for v in col)),1,(30,22,18),3); q=x-dirn*34*s; rrect(f,min(q,q-dirn*46*s),y-98*s,max(q,q-dirn*46*s),y-62*s,6*s,(250,235,200)); cv2.line(f,(int(x0+8*s),int(y-44*s)),(int(x1-8*s),int(y-44*s)),(245,245,245),max(2,int(8*s)),cv2.LINE_AA); glowdot(f,x-dirn*4*s,y-50*s,42*s,(200,245,255),.95)
        for w in(.2,.42,.75): cv2.circle(f,(int(mix(x0,x1,w)),int(y-6*s)),int(16*s),(28,26,26),-1,cv2.LINE_AA)
@reg_
def race(D,u,d,at):
    t0=at('two')-.2; f=bg('rail_yard',u,.6,t0=t0,d=d); t1=at('thirty')-.3; 
    for j,(y,s,a,b,ta,tb) in enumerate(((400,'2,000 MILES','LOS ANGELES','CHICAGO',t0,at('two','') if 0 else at('days')-.3),(820,'ACROSS THE CITY','WEST SIDE','EAST SIDE',t1,d-.5))):
        e=ease(u,ta-.3,ta)
        if e<=0: continue
        card(f,W/2,y-25,1740,370,e); track_(f,y+70,140,1780); g=ease(u,ta,tb) if j==0 else clamp((u-ta)/(tb-ta)); train(f,mix(420,1730,g),y+66,.95,2,(50,130,250) if j==0 else (60,60,220)); plate_txt(f,s,W/2,y-160,44,WHITE); plate(f,a,330,y-85,84,u,ta-.1); plate(f,b,1590,y-85,84,u,ta-.1); hrs=(48 if j==0 else 30)*(g if j==0 else clamp((u-ta)/(tb-ta))); counter(f,round(hrs),None,W/2-70,y-62,92,color='#ffd23c' if j==0 else '#ff7a5c'); plate_txt(f,'HOURS',W/2+95,y-60,34,WHITE)
    return f
@reg_
def divide(D,u,d,at):
    f=sky(u,(190,130,80),(225,215,205)); k=prog(u,d); x=np.arange(0,W+8,8.); hump=640-95*np.exp(-((x-960)/330)**2)*ease(u,.1,1.); wl=690
    for i,(a,c) in enumerate(((60,(120,140,110)),(30,(96,130,100)))): q=600-a+18*np.sin(x*.006+i*2)+8*np.sin(x*.02+i); cv2.fillPoly(f,[np.round(np.vstack([np.stack([x,q],1),[W,H],[0,H]])).astype(np.int32)],c,cv2.LINE_AA)
    cv2.rectangle(f,(0,wl-20),(W,H),(170,110,50),-1); w=np.stack([x,wl-20+6*np.sin(x*.02+u*3)+3*np.sin(x*.05-u*4)],1); cv2.fillPoly(f,[np.round(np.vstack([w,[W,H],[0,H]])*8).astype(np.int32)],(190,125,55),cv2.LINE_AA,3)
    g=hump+np.where(np.abs(x-960)<520,0,(np.abs(x-960)-520)*.42); G_=np.vstack([np.stack([x,g],1),[W,H+400],[0,H+400]]); cv2.fillPoly(f,[np.round(G_*8).astype(np.int32)],(58,88,122),cv2.LINE_AA,3); cv2.polylines(f,[np.round(np.stack([x,g],1)*8).astype(np.int32)],False,(70,150,110),18,cv2.LINE_AA,3)
    for i in range(5): q=np.stack([x,g+70+i*66+8*np.sin(x*.008+i)],1); cv2.polylines(f,[np.round(q*8).astype(np.int32)],False,(48,74,106),6,cv2.LINE_AA,3)
    plate(f,'MISSISSIPPI SIDE',300,860,84,u,.2); plate(f,'GREAT LAKES SIDE',1620,860,84,u,.3); ar(f,560,740,180,740,(255,220,150),16,ease(u,.4,1.)); ar(f,1360,740,1740,740,(255,220,150),16,ease(u,.5,1.1))
    t=at('mountain'); icon(f,'Snow-capped mountain',960,430,420,u,t-.4,at('low')-.1); icon(f,'Cross mark',960,430,260,u,t+.1,at('low')-.1); t=at('low'); plate(f,'JUST A MUDDY RIDGE',960,330,110,u,t); q=clamp((u-at('cross')+.4)/2.2); icon(f,'Person walking facing right',mix(560,1330,q),float(np.interp(mix(560,1330,q),x,g))-70,150,u,at('cross')-.4,bob=6); return f
@reg_
def year1848(D,u,d,at):
    f=bg('canal',u,.6); stamp(f,'1848',W/2,170,220,u,.15)
    for i,(im,s,w) in enumerate((('canal','THE CANAL','canal'),('first_train','THE RAILROAD','railroad'),('telegraph','THE TELEGRAPH','telegraph'),('trading_floor','BOARD OF TRADE','Board'))):
        t=at(w)-.15; x=W/2+(i-1.5)*455; picard(f,im,x,610,410,420,u,t,rot=(-2,1.4,-1.2,2)[i]); plate(f,s,x,880,92,u,t+.15,mw=430)
    plate(f,'12 MONTHS',W/2,1000,86,u,at('twelve')); return f
def usmap(u,d,layers=(),w=(5600,5200),c=(-96.2,38.4),tilt=18,la=1.):
    k=prog(u,d); cam=T.Cam(c[0],c[1],mix(w[0],w[1],k),tilt,0); L=layer(tuple(layers)) if layers else None; f=np.ascontiguousarray(T.draw(cam,u,L,la,sat=.85)); borders(f,cam,u); return f,cam
@reg_
def split_us(D,u,d,at):
    f,cam=usmap(u,d,(('uswest',(60,150,250),.6),('useast',(235,150,60),.6)),la=ease(u,.1,.6)); t=at('No')
    for s,(lo,la),c in(('WESTERN RAILROADS',(-107,41.5),0),('EASTERN RAILROADS',(-80.6,36.2),1)): x,y,_,_=cam.ground(lo,la); plate(f,s,float(x),float(y),76,u,.4+c*.25)
    P=pathof('missi'); pline(f,cam,P,(255,240,200),9,ease(u,.3,1.2),glow=.7); A,B=[cam.ground(*q) for q in((-121,36.5),(-75.5,39.5))]; g=ease(u,t,t+1.3); y=620
    if g>0: line(f,[(float(A[0]),y),(float(B[0]),y)],WHITE,9,g*.52 if g<1 else .52,dash=44); icon(f,'Cross mark',float(cam.ground(-90,36)[0]),y,190,u,at('one')); 
    plate(f,'NO COAST-TO-COAST RAILROAD',W/2,950,98,u,at('coast')); return f
RR=(('BNSF',1,(60,120,250),(-116,34.9)),('UNION PACIFIC',2,(50,215,255),(-111.5,41.6)),('CPKC',0,(80,80,220),(-101,34.2)),('CN',7,(90,90,240),(-95,31.8)),('CSX',3,(230,140,60),(-77.5,43.6)),('NORFOLK SOUTHERN',4,(230,230,235),(-79.5,37)))
@reg_
def sixroads(D,u,d,at):
    f,cam=usmap(u,d,w=(5400,4900)); 
    for i,(s,r,c,p) in enumerate(((RR[0][0],1,RR[0][2],(-111,48.3)),(RR[1][0],2,RR[1][2],(-111.5,41.2)),(RR[2][0],7,RR[2][2],(-96.4,30.6)),(RR[3][0],6,(90,190,90),(-89.4,33.2)),(RR[4][0],3,RR[4][2],(-77.6,43.2)),(RR[5][0],4,RR[5][2],(-79.6,37.2)))): 
        t=.35+i*.33; P=dens(smooth(RAIL[r])); pline(f,cam,P,c,10,ease(u,t,t+.9),glow=.7); x,y,_,_=cam.ground(*p); plate(f,s,float(x),float(y)-18,66,u,t+.1); trains(f,cam,P,u,3,.14,seed=i) if u>t+.9 else None
    x,y,_,_=cam.ground(*CH); t=at('Chicago')-.3; glowdot(f,float(x),float(y),130,(120,220,255),ease(u,t,t+.2)); stamp(f,'CHICAGO',float(x),float(y)-130,150,u,t); return f
def clock(f,x,y,r,hh,u,t0):
    s=outback(u,t0,.35)
    if s<.05: return
    r*=s; shadow(f,x+6,y+12,r*1.3,r*1.3,.4); cv2.circle(f,(int(x),int(y)),int(r),(60,40,26),-1,cv2.LINE_AA); cv2.circle(f,(int(x),int(y)),int(r*.88),(248,250,252),-1,cv2.LINE_AA)
    for i in range(12): a=i*np.pi/6; cv2.line(f,(int(x+r*.72*np.sin(a)),int(y-r*.72*np.cos(a))),(int(x+r*.82*np.sin(a)),int(y-r*.82*np.cos(a))),(60,40,26),4,cv2.LINE_AA)
    for a,l,w in((hh/12*2*np.pi,.46,9),(hh%1*2*np.pi,.68,6)): cv2.line(f,(int(x),int(y)),(int(x+r*l*np.sin(a)),int(y-r*l*np.cos(a))),(40,30,30),w,cv2.LINE_AA)
    cv2.circle(f,(int(x),int(y)),8,RED,-1,cv2.LINE_AA)
@reg_
def timezones(D,u,d,at):
    t=at('divided')-.4 if u>=0 else 0; L=[('tz%d'%i,c,.62) for i,c in enumerate(((210,110,190),(80,170,250),(110,200,110),(240,160,70)))]; n=int(clamp((u-t)/.25+1,0,4)) if u>t else 0; f,cam=usmap(u,d,L[:n],w=(5500,5000))
    q=(u*.35 if u<t else t*.35+(u-t)*.05); 
    for i,(lo,s) in enumerate(((-119.8,'PACIFIC'),(-108.2,'MOUNTAIN'),(-94.4,'CENTRAL'),(-80.6,'EASTERN'))): x,y,_,_=cam.ground(lo,(40.5,40.5,38.5,37.5)[i]); tt=t+.2+i*.25; clock(f,float(x),float(y),86,9+i+.25+q,u,tt); plate(f,s,float(x),float(y)+145,84,u,tt+.1)
    stamp(f,'1883',W/2,130,170,u,at('eighteen')); return f
@reg_
def river(D,u,d,at):
    tb=at('backwards')-.2; k=ease(u,tb,tb+.8); f=np.empty((H,W,3),np.uint8); f[:]=(96,146,120); r=np.random.default_rng(4)
    for i in range(170):
        x,y=r.uniform(20,1230),r.uniform(20,1060); 
        if abs(y-540)<130: continue
        s=r.uniform(40,84); g=int(r.uniform(150,215)); x0,y0=int(x//92*92+8),int(y//92*92+8); s=76; cv2.rectangle(f,(x0+9,y0+12),(x0+s+9,y0+s+12),(60,96,78),-1); cv2.rectangle(f,(x0,y0),(x0+s,y0+s),(g-24,g-10,g),-1); cv2.rectangle(f,(x0+10,y0+10),(x0+s-10,y0+s-10),(g-44,g-28,g-16),-1)
    dirty=np.array([70,110,120]); clean=np.array([205,140,60]); rv=tuple(int(v) for v in dirty*(1-k)+(clean*.8+dirty*.2)*k); X=np.arange(0,1420,20.); Yc=540+26*np.sin(X*.006); cv2.fillPoly(f,[np.round(np.vstack([np.stack([X,Yc-72],1),np.stack([X,Yc+72],1)[::-1]])).astype(np.int32)],rv,cv2.LINE_AA)
    sh=1320+16*np.sin(np.arange(0,H+20,20.)*.02+1); yy=np.arange(0,H+20,20.); cv2.fillPoly(f,[np.round(np.vstack([np.stack([sh,yy],1),[W,H],[W,0]])).astype(np.int32)],(205,140,60),cv2.LINE_AA); 
    p=clamp((u-at('sewage')+1)/1.4)*(1-k); 
    if p>0: 
        for q in range(5,0,-1): o=f.copy(); cv2.ellipse(o,(1335,560),(int(330*p*q/5),int(250*p*q/5)),0,-90,90,(70,110,120),-1,cv2.LINE_AA); cv2.addWeighted(o,.28,f,.72,0,f)
    s=mix(1,-1,k); ph=(u if u<tb else tb-(u-tb))*190
    for i in range(7): x=(i*200+ph)%1400-40; yc=540+26*np.sin(x*.006); ar(f,x-60*s,yc,x+60*s,yc,(255,250,235),16,1,.9)
    plate(f,'CHICAGO RIVER',560,300,84,u,.2); plate(f,'LAKE MICHIGAN',1625,250,84,u,.3); icon(f,'Droplet',1625,440,150,u,at('drinking'),bob=6); plate(f,'DRINKING WATER',1625,590,70,u,at('drinking')); icon(f,'Face vomiting',1625,790,170,u,at('sewage')+.3,tb); stamp(f,'IT FLOWS BACKWARDS',W/2-120,900,160,u,tb+.15); plate(f,'1900',300,100,110,u,at('nineteen')); return f
@reg_
def junction(D,u,d,at):
    f=np.empty((H,W,3),np.uint8); f[:]=(74,104,98); n=_nz(); f=np.clip(f*(.75+.5*cv2.resize(n[:,:480],(W,H)))[...,None],0,255).astype(np.uint8); z=1+.05*prog(u,d)
    def rails_(p,q):
        p,q=np.array(p,float),np.array(q,float); L=np.hypot(*(q-p)); e=(q-p)/L; nn=np.array([-e[1],e[0]]); cv2.line(f,tuple(p.astype(int)),tuple(q.astype(int)),(98,112,122),120,cv2.LINE_AA)
        for s in np.arange(0,L,34): c=p+e*s; cv2.line(f,tuple((c-nn*44).astype(int)),tuple((c+nn*44).astype(int)),(50,72,102),14,cv2.LINE_AA)
        for s in(-26,26): cv2.line(f,tuple((p+nn*s).astype(int)),tuple((q+nn*s).astype(int)),(215,220,226),8,cv2.LINE_AA)
        return p,e,nn
    A=rails_((-50,560),(W+50,500)); B=rails_((960,-50),(1010,H+50)); C2=rails_((250,-50),(1650,H+50))
    def tr(A_,s,n,col):
        p,e,nn=A_
        for i in range(n):
            c0=p+e*(s-i*250); c1=c0-e*232; q=np.array([c0+nn*42,c1+nn*42,c1-nn*42,c0-nn*42]); sh=q+[10,16]; cv2.fillPoly(f,[np.round(sh*8).astype(np.int32)],(34,44,42),cv2.LINE_AA,3); c=col if i==0 else ((190,120,50),(70,150,70),(60,70,200),(60,150,230))[i%4]; cv2.fillPoly(f,[np.round(q*8).astype(np.int32)],c,cv2.LINE_AA,3); q2=np.array([c0+nn*28-e*10,c1+nn*28+e*10,c1-nn*28+e*10,c0-nn*28-e*10]); cv2.fillPoly(f,[np.round(q2*8).astype(np.int32)],tuple(int(min(255,v*1.2)) for v in c),cv2.LINE_AA,3)
            if i==0: glowdot(f,*(c0+e*16),70,(200,245,255),.9)
    t=at('one')-.2; tr(B,min(u*260,385),4,(60,170,250)); tr(C2,min(u*300,455),4,(70,70,210)); tr(A,-100+max(0,u-.2)*(330 if u<t else 330)+0,7,(230,150,60))
    for x,y,g in((1130,300,0),(620,330,0),(760,690,1)):
        on=(60,60,240) if not g else (90,220,90); cv2.circle(f,(x,y),40,(30,26,26),-1,cv2.LINE_AA); cv2.circle(f,(x,y),24,on,-1,cv2.LINE_AA); glowdot(f,x,y,90,on,.6+.3*np.sin(u*7))
    plate(f,'ONE GOES',500,820,100,u,at('one')); stamp(f,'EVERYBODY ELSE WAITS',W/2+200,170,150,u,at('everybody')); return f
@reg_
def racewheel(D,u,d,at):
    f=sky(u,(200,130,70),(235,215,200)); cv2.rectangle(f,(0,430),(W,H),(100,150,120),-1); sp=u*40
    for i in range(14): x=(i*160-sp*2)%2240-160; hh=120+150*h1(i); cv2.rectangle(f,(int(x),int(430-hh)),(int(x+120),430),(170,150,140),-1)
    track_(f,620); cv2.rectangle(f,(0,800),(W,1000),(120,118,116),-1); [cv2.rectangle(f,(int((i*220-sp*4)%2420-220),892),(int((i*220-sp*4)%2420-90),904),(235,235,235),-1) for i in range(11)]
    g=ease(u,0,d); train(f,mix(980,1180,g),612,1.6,4,(60,60,220)); icon(f,'Person in motorized wheelchair facing right' if os.path.isdir(EM+'Person in motorized wheelchair facing right') else 'Motorized wheelchair',mix(420,1640,g),850,250,u,.1,bob=3)
    t=at('slower')-.1; plate(f,'FREIGHT TRAIN',430,360,96,u,.3); plate(f,'ELECTRIC WHEELCHAIR',520,1006,84,u,at('electric')); stamp(f,'SLOWER',1500,240,190,u,t); return f
@reg_
def trucks(D,u,d,at):
    f=bg('truck_jam',u,.62); t=at('replaces'); t2=at('four')-.3; train(f,mix(-200,1400,ease(u,.1,1.6)),240,1.25,6,(60,140,250)); plate(f,'1 TRAIN',1660,190,92,u,.6)
    n=int(clamp((u-t)/2.2)*120); n2=n if u<t2 else 120
    for i in range(n2): c,r=i%20,i//20; icon(f,'Delivery truck',110+c*90,390+r*88,84,sh=False,a=1 if u<t2 else .45)
    plate(f,'= HUNDREDS OF TRUCKS',W/2,960,96,u,t+.4,t2)
    if u>t2: k=1-(1-clamp((u-t2)/1.6))**3; shadow(f,W/2,620,900,300,.6); counter(f,round(467000*k),'EXTRA TRUCKS',W/2,600,270,color='#ffd23c'); stamp(f,'EVERY DAY',W/2,945,150,u,at('Every'))
    return f
@reg_
def detour(D,u,d,at):
    f,cam=usmap(u,d,w=(4300,3700),c=(-93,36.2),tilt=26); tb=at('busy')-.2; A=(-112,37.5); Z=(-79,38.8)
    for i,(s,lo,la,w) in enumerate((('KANSAS CITY',-94.6,39.1,'Kansas'),('ST. LOUIS',-90.2,38.6,'Saint'),('MEMPHIS',-90,35.1,'Memphis'),('NEW ORLEANS',-90.1,30,'New'))):
        t=at(w)-.2; P=smooth([(-108,37-1.2*i),((lo-108)/2,(la+37-1.2*i)/2+.8),(lo,la),((lo-79)/2,(la+38.5)/2-.8),(-79,38.5-.7*i)]); q=ease(u,tb,tb+.5); pline(f,cam,P,tuple(int(mix(a,b,q)) for a,b in zip((90,225,120),(60,60,240))),9,ease(u,t,t+.9),glow=.6); draw_pin(f,cam,lo,la,s,u,t,(-190,250,0,0)[i])
    x,y,_,_=cam.ground(*CH); icon(f,'No entry',float(x)-20,float(y)-20,84,u,.2); stamp(f,'NOT ENOUGH ROOM',W/2,930,160,u,at('none')); return f
@reg_
def progress(D,u,d,at):
    f=picture('flyover',prog(u,d),'pan'); f=np.ascontiguousarray((f*.55).astype(np.uint8)); y=560; g=ease(u,at('two'),at('still'))*.74; rrect(f,180,y-60,1740,y+60,60,(40,28,20),.95,WHITE,5); rrect(f,192,y-48,192+1536*max(.05,g),y+48,48,((90,220,255),(30,140,245)))
    for i in range(int(1536*g/70)): x=215+i*70+(u*40)%70; cv2.line(f,(int(x),y+36),(int(min(x+30,192+1536*g-20)),y-36),(120,235,255),6,cv2.LINE_AA) if x+30<192+1536*g-20 else None
    plate(f,'2003',230,y-140,100,u,at('two')); plate(f,'TODAY',192+1536*g,y-140,90,u,at('more')); 
    [icon(f,'Money bag',560+i*200,250,170,u,at('billions')-.3+i*.1) for i in range(5)]; stamp(f,'STILL NOT FINISHED',W/2,850,190,u,at('still')); return f
@reg_
def hubs(D,u,d,at):
    f=bg('chicago_night',u,.45,b=2.5); c=(W/2,560); 
    for i,(n,s,w,x,y) in enumerate((('Motorway','HIGHWAYS','Highways',380,300),('Oil drum','PIPELINES','Pipelines',1540,300),('Airplane','AIRPORT','airports',380,830),('Laptop','DATA CABLES','Data',1540,830))):
        t=at(w)-.1; g=ease(u,t-.2,t+.3)
        if g>0:
            line(f,[c,(x,y)],GOLD,9,g,glow=.8,dash=40,t=u); 
        card(f,x,y,420,330,ease(u,t,t+.25)); icon(f,n,x,y-36,190,u,t+.05,sh=False); plate(f,s,x,y+112,84,u,t+.1,mw=390)
    e=outback(u,.1,.4); cv2.circle(f,(int(c[0]),int(c[1])),int(190*e),(50,30,18),-1,cv2.LINE_AA); cv2.circle(f,(int(c[0]),int(c[1])),int(190*e),GOLD,8,cv2.LINE_AA); icon(f,'Locomotive',c[0],c[1]-20,240,u,.15,sh=False); plate(f,'CHICAGO',c[0],c[1]+140,86,u,.3); return f
# ---------------------------------------------------------------- v3 specials
@reg_
def flipflop(D,u,d,at):
    f=np.zeros((H,W,3),np.uint8); k=prog(u,d); f[:,:960]=picture('gelsen_now',k,'push',(960,H)); f[:,960:]=picture('munich_now',k,'push',(960,H)); f=(f*.5).astype(np.uint8); cv2.rectangle(f,(955,150),(965,H),WHITE,-1); title(f,'UNEMPLOYMENT TODAY',u,y=80)
    for j,(s,v,t,c) in enumerate((('GELSENKIRCHEN',15.3,at('fifteen'),'r'),('BAVARIA',4.0,at('four.'),'g'))):
        x=480+960*j; q=outback(u,t-.3,.8) if u>t-.3 else 0; h=560*v/15.3*q; rrect(f,x-130,880-h,x+130,890,22,CO[c]) if q>0 else None; plate(f,s,x,965,92,u,.2+(.3 if j==0 else at('Bavaria')-.2)*1); 
        if q>0: counter(f,round(v*min(1,q)),None,x-20,880-h-110,150,color='#ffd23c'); plate_txt(f,'%',x+(150 if j==0 else 105),880-h-110,80,GOLD)
    return f
@reg_
def strata(D,u,d,at):
    f=sky(u); xs=np.arange(0,W+8,8.); g=470+10*np.sin(xs*.004)+6*np.sin(xs*.011); lay=[(0,(92,160,110)),(26,(80,120,160)),(120,(110,150,185)),(210,(90,125,160)),(330,(70,100,140)),(470,(60,86,124))]
    dip=(xs/W)**1.25*300
    for i,(o,c) in enumerate(lay): y=g+o+(dip if i>1 else dip*0); cv2.fillPoly(f,[np.round(np.vstack([np.stack([xs,y],1),[W,H],[0,H]])*8).astype(np.int32)],c,cv2.LINE_AA,3)
    t=at('coal')-.3
    for i,o in enumerate((60,150,235)): 
        y=g+o+dip; n=max(2,int(len(xs)*ease(u,t+i*.15,t+1.3+i*.15))); q=np.vstack([np.stack([xs[:n],y[:n]],1),np.stack([xs[:n],y[:n]+36],1)[::-1]]); 
        if u>t: cv2.fillPoly(f,[np.round(q*8).astype(np.int32)],(30,24,22),cv2.LINE_AA,3); [cv2.circle(f,(int(x),int(np.interp(x,xs,y)+12+14*h1(j,i))),4,(110,100,96),-1,cv2.LINE_AA) for j,x in enumerate(np.arange(20,xs[n-1],46))]
    cv2.ellipse(f,(170,478),(120,24),0,0,360,(200,130,60),-1,cv2.LINE_AA)
    for i,x in enumerate((430,760,1080,1420,1720)): icon(f,'Factory' if i%2==0 else 'Houses',x,float(np.interp(x,xs,g))-66,150,u,.1+i*.06)
    plate(f,'SOUTH',170,170,84,u,at('south')); plate(f,'COAL NEAR THE SURFACE',470,900,80,u,at('close')); plate(f,'NORTH',1740,170,84,u,at('north')); t=at('dives'); ar(f,1560,480,1560,870,GOLD,16,ease(u,t,t+1.)); plate(f,'HALF A MILE DOWN',1440,980,96,u,at('half')); return f
@reg_
def checklist(D,u,d,at):
    f=bg('bavaria50s',u,.55); title(f,"BAVARIA'S LIST",u); IC=('Rock','Gear','Anchor','Ship','Handshake')
    for i,(s,w) in enumerate(D['rows']):
        y=235+i*160; t=.1+i*.06; card(f,W/2,y,1260,136,ease(u,t,t+.25)); icon(f,IC[i],W/2-510,y,104,u,t+.05,sh=False); plate_txt(f,s,W/2-420,y,50,WHITE,ease(u,t,t+.3),align=0); tt=at(w)+(.05 if w!='Iron' else .1); icon(f,'Cross mark',W/2+530,y,116,u,tt)
    return f
def demap(u,d,L,w=(1420,1300),c=(10.9,51.0),tilt=22,la=1.): cam=T.Cam(c[0],c[1],mix(w[0],w[1],prog(u,d)),tilt,0); f=np.ascontiguousarray(T.draw(cam,u,layer(tuple(L)),la,sat=.85)); borders(f,cam,u); return f,cam
@reg_
def transfer(D,u,d,at):
    f,cam=demap(u,d,(('deu',(120,190,235),.45),('bavaria',(235,160,60),.75))); B=cam.ground(11.6,48.9); bx,by=float(B[0]),float(B[1]); t=at('help')-.6
    for i,(s,lo,la) in enumerate((('RUHR',7.4,51.5),('HAMBURG',10,53.4),('HESSE',8.8,50.4))):
        x,y,_,_=[float(v) for v in cam.ground(lo,la)]; plate(f,s,x,y-60,82,u,.2+i*.15)
        if u>t:
            for j in range(4): q=((u-t)*.45+j/4+i*.13)%1; xx=mix(x,bx,q); yy=mix(y,by,q)-170*np.sin(np.pi*q); icon(f,'Money bag' if j%2 else 'Coin',xx,yy,80,a=min(1,8*q,8*(1-q)),sh=False)
    plate(f,'BAVARIA',bx,by+60,100,u,.5); stamp(f,'RECEIVING',bx+430,by-180,130,u,at('receiving')-.1); plate(f,'1950 - 1986',W-330,110,96,u,at('nineteen')); return f
@reg_
def magnets(D,u,d,at):
    f,cam=demap(u,d,(('east',(70,70,220),.62),('bavaria',(235,160,60),.7)),w=(1150,1040),c=(12.2,50.2)); G_=lambda a,b:[float(v) for v in cam.ground(a,b)[:2]]; bx,by=G_(11.5,48.9)
    ex,ey=G_(13.0,52.6); plate(f,'SOVIET ZONE',ex,ey-60,92,u,.2); plate(f,'BAVARIA',bx,by+110,96,u,.3)
    for i,(n,s,w,lo,la,tx,ty) in enumerate((('Bank','BANKS','banks',13.3,52.1,-250,-60),('Umbrella','INSURERS','insurers',11.6,51.6,-85,-60),('Gear','MACHINES','machine',12.4,51.1,85,-60),('Woman technologist','ENGINEERS','engineers',13.7,51.2,250,-60))):
        t=at(w)-.2; x,y=G_(lo,la); q=ease(u,t,t+1.2); xx,yy=mix(x,bx+tx,q),mix(y,by+ty,q)-150*np.sin(np.pi*q); 
        if u>t-.3: line(f,[(x,y),(xx,yy)],GOLD,6,1,glow=.5,dash=30) if 0<q<1 else None; icon(f,n,xx,yy,140,u,t-.3)
    t=at('running')-.1; stamp(f,'RUNNING AWAY',W-400,480,150,u,t); return f
@reg_
def lockin(D,u,d,at):
    f=picture('krupp',prog(u,d),'push'); f=np.ascontiguousarray((f*.45).astype(np.uint8)); title(f,'WHO WANTED CHANGE?',u)
    for i,(n,s,s2,w,tk) in enumerate((('Office building','COAL COMPANIES','OWN THE LAND','coal',at('competing')),('Raised fist','UNIONS','SAVE THE MINES','unions',at('save')),('Ballot box with ballot','POLITICIANS','WANT THE VOTES','politicians',at('both')-.3))):
        x=W/2+(i-1)*570; t=at(w)-.2; e=ease(u,t,t+.3); card(f,x,530,520,640,e); icon(f,n,x,390,260,u,t+.05,sh=False); plate(f,s,x,620,96,u,t+.1,mw=490); plate_txt(f,s2,x,735,34,WHITE,ease(u,t+.3,t+.6)); icon(f,'Locked',x+190,270,150,u,tk)
    stamp(f,'LOCKED IN',W/2,945,150,u,at('both')); return f
@reg_
def versusidea(D,u,d,at):
    f=np.zeros((H,W,3),np.uint8); k=prog(u,d); f[:,:960]=picture('politicians',k,'push',(960,H)); f[:,960:]=picture('workshop',k,'push',(960,H)); f=(f*.52).astype(np.uint8); t2=at('nothing')-.8; f[:,960:]=(f[:,960:]*mix(.35,1,ease(u,t2,t2+.4))).astype(np.uint8); cv2.rectangle(f,(955,0),(965,H),WHITE,-1)
    plate(f,'RICH FROM ONE THING',480,120,86,u,at('rich')-.2); icon(f,'Factory',480,470,330,u,at('one')-.3); icon(f,'Shield',480,490,420,u,at('protecting')-.2,a=.92); plate(f,'PROTECT IT',480,900,120,u,at('protecting'))
    plate(f,'NOTHING TO LOSE',1440,120,86,u,t2+.2); icon(f,'Magnifying glass tilted right',1440+70*np.sin(u*1.8),480+30*np.cos(u*2.1),330,u,at('looking')-.3); icon(f,'Light bulb',1440,470,300,u,at('next')); plate(f,'FIND THE NEXT ONE',1440,900,100,u,at('looking')); return f
@reg_
def clean(D,u,d,at):
    f=bg('reactor',u,.45,b=4); y=760; line(f,[(120,y),(1800,y)],WHITE,10,ease(u,.1,.8)); t=at('skip')-.2
    for i,(n,s,x,t0) in enumerate((('Cow','FARMS',300,.4),('Factory','DIRTY INDUSTRY',960,at('dirty')-.2),('Desktop computer','COMPUTERS',1620,at('computers')-.3))): cv2.circle(f,(x,y),18,GOLD,-1,cv2.LINE_AA); icon(f,n,x,y-170,280,u,t0,a=1 if i!=1 or u<t else .45); plate(f,s,x,y+90,80,u,t0+.1)
    icon(f,'Cross mark',960,y-170,260,u,at('close')); g=ease(u,at('straight')-.5,at('computers')); q=np.linspace(0,1,50); P=np.stack([300+1320*q,y-330-250*np.sin(np.pi*q)],1)
    if g>0: e=line(f,P,GOLD,12,g,glow=.8); glowdot(f,e[0],e[1],50,WHITE)
    plate(f,'SKIP A WHOLE CENTURY',960,960,104,u,t); return f
@reg_
def cross(D,u,d,at):
    f=bg('munich_now',u,.64); title(f,'MONEY PER YEAR BETWEEN RICH AND POOR STATES',u,h=48); xs=np.linspace(1950,2025,300); x0,x1=200,1720; X=lambda q:x0+(q-1950)/75*(x1-x0); z=600; bv=PchipInterpolator([1950,1965,1978,1986,1989,2000,2012,2025],[-.05,-.35,-.45,-.1,0,1.9,3.9,11.7])(xs)/11.7*350; bv=np.where(bv<0,bv*9,bv); g=float(np.interp(u,[.3,at('eighties'),at('paying')+.8],[0,.54,1.])); cv2.line(f,(x0,z),(x1,z),(230,225,220),4,cv2.LINE_AA); n=max(2,int(round(1+299*g))); Y=z-bv; plate_txt(f,'ILLUSTRATIVE, NOT TO SCALE',W-330,1020,20,(200,190,180))
    for sg,c in((-1,(70,70,235)),(1,(100,210,100))): q=np.where(np.sign(bv)==sg,Y,z)[:n]; o=f.copy(); cv2.fillPoly(o,[np.round(np.vstack([np.stack([X(xs[:n]),q],1),[X(xs[n-1]),z],[X(1950),z]])*8).astype(np.int32)],c,cv2.LINE_AA,3); cv2.addWeighted(o,.55,f,.45,0,f)
    e=line(f,np.stack([X(xs),Y],1)[:n],WHITE,10,1.,glow=.4); icon(f,'Coin',e[0],e[1],84); [plate_txt(f,str(q),X(q),930,28,(230,220,210)) for q in(1950,1970,1990,2010,2025)]; plate(f,'RECEIVES',X(1966),835,80,u,.5); plate(f,'PAYS',X(2010),330,110,u,at('paying')); plate(f,'BAVARIA',330,240,88,u,.2)
    if u>at('eighties'): glowdot(f,X(1989),z,90,GOLD,.9); plate(f,'1989',X(1989),z-90,76,u,at('eighties'))
    return f
@reg_
def football(D,u,d,at):
    f=picture('zollverein',prog(u,d),'pan'); f=bg('olympics',u,.55); cv2.rectangle(f,(955,0),(965,H),WHITE,-1) if 0 else None
    for j,(s,c,x) in enumerate((('SCHALKE 04',((230,130,40),(170,70,10)),490),('BAYERN MUNICH',((80,80,240),(30,30,180)),1430))):
        t=.15+j*.12; card(f,x,560,860,800,ease(u,t,t+.3),c); icon(f,'Soccer ball',x-300,245,130,u,t+.1,sh=False); plate(f,s,x+70,245,84,u,t+.1)
    t=at('last'); [icon(f,'Trophy',200+i*97,520,120,u,at('won')-.3+i*.1) for i in range(7)]; plate(f,'LAST TITLE: 1958',490,740,86,u,at('fifty-eight') if 1 else 0); 
    t1=at('Munich')+.3; t2=at('thirty')-1.; n=1 if u<t2 else int(clamp((u-t2)/1.3)*33)+1
    for i in range(n): icon(f,'Trophy',1085+(i%9)*86,400+(i//9)*105,100 if n>1 else 100,u,t1 if i==0 else t2,sh=False)
    plate(f,'1 TITLE BY 1958',1430,860,84,u,t1,t2) if u<t2+.2 else stamp(f,'30+ TITLES',1430,865,150,u,at('thirty'),('#ffb30f','#c46a00')); return f
@reg_
def sink(D,u,d,at):
    t=at('sunk')-.5; k=ease(u,t,t+2.2); f=sky(u,(170,130,100),(215,210,205)); xs=np.arange(0,W+8,8.); g0=430.; dep=330*k*np.exp(-((xs-760)/330)**4); g=g0+dep; cv2.fillPoly(f,[np.round(np.vstack([np.stack([xs,g],1),[W,H],[0,H]])*8).astype(np.int32)],(70,104,140),cv2.LINE_AA,3); cv2.polylines(f,[np.round(np.stack([xs,g],1)*8).astype(np.int32)],False,(90,160,110),20,cv2.LINE_AA,3)
    for i in range(4): y=860+i*62+dep*.15; q=np.stack([xs,y],1); cv2.polylines(f,[np.round(q*8).astype(np.int32)],False,(34,28,26),26,cv2.LINE_AA,3)
    for i in range(5): x=300+i*230; cv2.rectangle(f,(x,848),(x+130,872+3*62),(48,40,36),-1) if k<.9 else None
    for i,x in enumerate((90,220,470,610,760,910,1050,1300)): yy=float(np.interp(x,xs,g)); icon(f,'Houses' if i%2 else 'House',x,yy-62,140,rot=float((np.interp(x+40,xs,g)-np.interp(x-40,xs,g))/80*40),sh=False)
    if k>.02: line(f,[(0,g0),(1230,g0)],WHITE,4,1,dash=30); ar(f,760,g0+6,760,max(g0+20,g0+330*k-150),GOLD,14) 
    plate(f,'25 METERS / 82 FT',760,300,104,u,at('twenty-five')); tb=at("That's")-.2; e=outback(u,tb,.6)
    if u>tb:
        h=330*e; x=1580; rrect(f,x-150,g0-h,x+150,g0,8,((214,200,190),(170,150,140)),1,(60,50,46),4)
        for r in range(8):
            for c in range(5): yy=g0-h+(r+.28)*h/8; cv2.rectangle(f,(int(x-126+c*54),int(yy)),(int(x-92+c*54),int(yy+h/8*.5)),(120,220,255) if h1(r*5+c)>.4 else (120,90,70),-1)
        plate(f,'8 STORIES',x,540,92,u,tb+.3)
    return f
@reg_
def forever(D,u,d,at):
    f=picture('flood',prog(u,d),'push'); f=np.ascontiguousarray((f*.45).astype(np.uint8)); fx(f,'rain',u,.7); counter(f,round(300*(1-(1-clamp((u-at('three')+.3)/.9))**3)) if u>at('three')-.3 else 0,None,W/2-210,330,220,pre='€',color='#ffd23c') if u>at('three')-.3 else None; plate(f,'MILLION',W/2+350,330,110,u,at('million')-.2); plate(f,'EVERY YEAR',W/2,520,100,u,at('year'))
    t=at('no')-.2; a=np.linspace(0,2*np.pi,160); P=np.stack([W/2+330*np.sin(a)/(1+np.cos(a)**2)*1.2,720+330*np.sin(a)*np.cos(a)/(1+np.cos(a)**2)*.9],1); g=ease(u,t,t+1.2)
    if g>0: line(f,P,GOLD,18,g,glow=.8); q=int(((u-t)*50)%160); glowdot(f,*P[q],60,WHITE) if g>=1 else None
    stamp(f,'EWIGKEITSKOSTEN',W/2,930,130,u,at('word')); plate(f,'"ETERNITY COSTS"',W/2,1020,70,u,at('Eternity')) ; return f
@reg_
def mirror(D,u,d,at):
    f=bg('car_line_today',u,.5,b=4)
    for i,(n,s,w) in enumerate((('Office building','BIG COMPANIES','Big'),('Raised fist','POWERFUL UNIONS','powerful'),('Classical building','PROTECTION','protect'))):
        x=W/2+(i-1)*560; t=max(.05,at(w)-.15); card(f,x,430,500,540,ease(u,t,t+.25)); icon(f,n,x,370,290,u,t+.05,sh=False); plate(f,s,x,620,96,u,t+.1,mw=480)
    stamp(f,'REMIND YOU OF ANYWHERE?',W/2,880,170,u,at('remind')-.1); return f
