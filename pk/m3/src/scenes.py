"""map / picture / split / montage shots. All functions: (spec, u=time since shot start, d=duration, at(word)->time) -> BGR frame"""
import numpy as np,cv2,json,os
from ui import *
import terra as T
from functools import lru_cache
from scipy.interpolate import PchipInterpolator
D='/home/claude/m3/data/'
# ================================================================= vectors
@lru_cache(1)
def _geo():
    f=D+'geo.npz'
    if not os.path.exists(f):
        import shapely as S; from shapely.geometry import shape,Polygon; from shapely.ops import unary_union
        U='/home/claude/uscan/data/ne_10m_'; rd=lambda n:json.load(open(U+n+'.json'))['features']; o={}
        def put(n,g,tol=.01): g=S.simplify(S.make_valid(g),tol); R=[np.array(p.exterior.coords,np.float32) for p in S.get_parts(g) if p.geom_type=='Polygon' and p.area>.02]; o[n+'|p']=np.concatenate(R); o[n+'|i']=np.cumsum([len(r) for r in R])[:-1]
        B=[]
        for q in rd('admin_0_countries'):
            g=shape(q['geometry'])
            for p in S.get_parts(g):
                if p.area>.4: B.append(np.array(S.simplify(p.exterior,.02).coords,np.float32))
        o['bord|p']=np.concatenate(B); o['bord|i']=np.cumsum([len(r) for r in B])[:-1]
        st={'DEU':{},'USA':{}}
        for q in rd('admin_1_states_provinces'):
            p=q['properties']
            if p['adm0_a3'] in st: st[p['adm0_a3']][p['name']]=shape(q['geometry'])
        g=st['DEU']; put('bavaria',g['Bayern']); put('east',unary_union([g[k] for k in g if k in('Brandenburg','Sachsen','Sachsen-Anhalt','Thüringen','Mecklenburg-Vorpommern','Berlin')]))
        for q in rd('admin_0_countries'):
            if q['properties']['ADM0_A3'] in('DEU','USA'): put(q['properties']['ADM0_A3'].lower(),shape(q['geometry']))
        L=[shape(q['geometry']) for q in rd('lakes') if (q['properties'].get('name') or '') in('Lake Superior','Lake Michigan','Lake Huron','Lake Erie','Lake Ontario')]; put('lakes',unary_union(L))
        put('alps',Polygon([(5.6,44.0),(6.6,43.75),(7.6,44.1),(7.4,45.0),(8.2,45.75),(9.6,45.8),(10.9,45.7),(12.2,45.95),(13.6,46.1),(15.2,46.5),(16.0,47.3),(15.8,47.85),(14.3,47.85),(12.6,47.75),(11.0,47.65),(9.7,47.4),(8.4,47.05),(7.1,46.5),(6.2,46.0),(5.4,45.4)]).buffer(.6).buffer(-.35),.002)
        put('inca',Polygon([(-78.6,1),(-77,.5),(-78,-3),(-76,-7),(-74.6,-10.5),(-71,-13),(-67,-15.5),(-64.3,-18.5),(-65,-24),(-67.5,-29),(-69.7,-34.5),(-71.5,-35),(-71.4,-29),(-70.2,-20),(-72.5,-16.8),(-76.4,-13.6),(-79.4,-7.8),(-81,-4.5),(-80.2,-2.5)]).buffer(2.4).buffer(-2.),.01)
        put('ruhr',Polygon([(6.45,51.35),(6.7,51.65),(7.2,51.72),(7.8,51.68),(8.0,51.5),(7.6,51.38),(7.0,51.33)]).buffer(.3).buffer(-.18),.002)
        st2=[p for k,p in st['USA'].items()]; B=[np.array(S.simplify(q.exterior,.02).coords,np.float32) for p in st2 for q in S.get_parts(p) if q.area>.3]; o['states|p']=np.concatenate(B); o['states|i']=np.cumsum([len(r) for r in B])[:-1]
        usa=unary_union([p.buffer(.005) for k,p in st['USA'].items() if k not in('Alaska','Hawaii')]); mi=[(-95.2,47.2),(-93.2,45),(-91.2,43.5),(-90.6,41.5),(-91.4,40),(-90.2,38.7),(-89.2,37),(-90,35.1),(-91,32.5),(-91.4,31),(-90.1,30),(-89.3,28)]; W_=Polygon([(-140,60),(-95.2,60)]+mi+[(-140,20)]); put('uswest',usa.intersection(W_),.02); put('useast',usa.difference(W_),.02)
        for i,(x0,x1) in enumerate(((-130,-114.5),(-114.5,-101.8),(-101.8,-86.3),(-86.3,-60))): put('tz%d'%i,usa.intersection(S.box(x0,20,x1,55)),.02)
        for nm,want in(('missi',('Mississippi',)),('rhine',('Rhine','Rhein','Rijn')),('ohio',('Ohio',))):
            R=[np.array(l.coords,np.float32)[:,:2] for q in rd('rivers_lake_centerlines') if q['geometry'] and (q['properties'].get('name') or '') in want for l in S.get_parts(shape(q['geometry']))]; o[nm+'|p']=np.concatenate(R); o[nm+'|i']=np.cumsum([len(r) for r in R])[:-1]
        np.savez_compressed(f,**o)
    z=np.load(f); return {k[:-2]:np.split(z[k],z[k[:-2]+'|i']) for k in z.files if k.endswith('|p')}
def rings(n): return _geo()[n]
CH=(-87.65,41.86)
def dens(P,step=.35):
    P=np.asarray(P,float); u=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; n=max(2,int(u[-1]/step)); s=np.linspace(0,u[-1],n); return np.stack([np.interp(s,u,P[:,i]) for i in(0,1)],1)
def smooth(P): 
    P=np.asarray(P,float); u=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; s=np.linspace(0,u[-1],max(12,int(u[-1]/.25))); return np.stack([PchipInterpolator(u,P[:,i])(s) for i in(0,1)],1)
RAIL=[[(-118.2,34),(-114.6,34.9),(-106.6,35.1),(-101.8,35.2),(-97.3,37.7),(-94.6,39.1),(-91,40.7),CH],[(-122.3,47.6),(-117.4,47.6),(-112,48.5),(-101.3,48.2),(-96.8,46.9),(-93.2,45),(-89.5,43.2),CH],[(-122.3,37.8),(-119.8,39.5),(-111.9,40.8),(-104.8,41.1),(-96,41.3),(-91.5,41.8),CH],[(-74.1,40.7),(-73.8,42.7),(-78.9,42.9),(-81.7,41.5),(-85,41.5),(-87.2,41.6),CH],[(-76.3,36.9),(-80.9,37.4),(-83,40),(-86.2,41),(-87.3,41.55),CH],[(-84.4,33.7),(-86.8,36.2),(-87.6,38),(-87.5,40),CH],[(-90.1,30),(-90,35.1),(-89.2,37.7),(-88.3,40.1),CH],[(-95.4,29.8),(-94,33.4),(-92.3,34.7),(-90.2,38.6),(-88.9,40.4),CH],[(-79.4,43.7),(-83,42.3),(-86,42.2),(-87.2,41.65),CH],[(-104.99,39.7),(-100.8,40.2),(-96,41.3)]]
PATHS={'water':[(-90.1,30),(-91,32),(-90,35.1),(-89.3,37),(-90.2,38.7),(-89.6,40.7),(-88.6,41.35),CH,(-87.2,42.4),(-86.6,44),(-85.2,45.7),(-83.6,45.4),(-82.4,43.4),(-82.9,42.2),(-79,42.8),(-75.6,43.1),(-73.8,42.7),(-74,40.7)],
 'east':[(-74.1,40.7),(-75.2,41.6),(-78.9,42.7),(-81.7,41.4),(-83.6,41.6),(-85.6,41.62),(-86.6,41.66)],'bend':[(-83.6,41.6),(-85.6,41.62),(-86.6,41.66),(-87.15,41.6),(-87.45,41.65),CH],
 'west':[(-101.5,41),(-96,41.3),(-91.5,41.8),(-89.4,41.85),CH],'merge':[(-118.2,34),(-114.6,34.9),(-106.4,31.9),(-101.8,35.2),(-97.3,37.7),(-94.6,39.1),(-91,40.7),CH,(-85,41.5),(-81.7,41.4),(-78,40.5),(-75.2,40),(-74.1,40.7)],'missi':None,'rhine':None}
def pathof(p):
    if isinstance(p,str):
        if PATHS.get(p) is None:
            if p=='missi': return smooth([(-95.2,47.2),(-93.2,45),(-91.2,43.5),(-90.6,41.5),(-91.4,40),(-90.2,38.7),(-89.2,37),(-90,35.1),(-91,32.5),(-91.4,31),(-90.1,30),(-89.3,29.2)])
            return smooth([(8.25,47.6),(7.6,47.6),(7.8,48.6),(8.45,49.5),(8.25,50),(7.6,50.36),(7.1,50.75),(6.95,50.95),(6.75,51.25),(6.7,51.48),(6.2,51.85),(5.5,51.95),(4.5,51.9),(4.0,51.98)])
        return smooth(PATHS[p])
    return smooth(p)
# ================================================================= camera
def track(s,d):
    K=np.array([(k+(0,)*5)[:5] for k in s['keys']],float); n=len(K); lon=np.unwrap(K[:,0],period=360); tt=np.linspace(0,d,n); e=s['ease']
    if n>2 and e in('dive','fly'): # wide keys take less time
        w=np.array([1.]*(n-1)); w[-1]*=1.35; tt=np.r_[0,np.cumsum(w)]/w.sum()*d
    def raw(t):
        t=clamp(t,0,d); i=min(n-2,int(np.searchsorted(tt,t,'right')-1)); u=(t-tt[i])/(tt[i+1]-tt[i]); v=u if n>2 and 0<i<n-2 else None
        a=.45; q=u*u*(3-2*u); q=(1-a)*q+a*u; w0,w1=K[i,2],K[i+1,2]; w=np.exp(mix(np.log(w0),np.log(w1),q)); r=abs(np.log(w1/w0)); g=(w0-w)/(w0-w1) if r>.03 else q
        return np.array([mix(lon[i],lon[i+1],g),mix(K[i,1],K[i+1,1],g),np.log(w),mix(K[i,3],K[i+1,3],q),mix(K[i,4],K[i+1,4],q)])
    off=np.linspace(-1,1,9)*min(.42,d*.10); g=np.exp(-(off/off[-1]*1.6)**2); g/=g.sum()
    def at(t):
        v=sum(raw(t+o)*k for o,k in zip(off,g)); w=float(np.exp(v[2])); return T.Cam(v[0]+w/111*.004*np.sin(t*1.1),v[1]+w/111*.003*np.sin(t*.8+1),w,clamp(v[3]+.4*np.sin(t*.7),0,68),v[4]+.5*np.sin(t*.6))
    return at
# ================================================================= layers on the ground
@lru_cache(12)
def layer(key):
    R=[(n,c) for n,c,_ in key]; P=np.concatenate([r for n,_ in R for r in rings(n)]); a,b,c,d=P[:,0].min()-.6,P[:,0].max()+.6,P[:,1].min()-.6,P[:,1].max()+.6; k=min(150,2600/max(b-a,(d-c))); w,h=int((b-a)*k),int((d-c)*k); L=np.zeros((h,w,6),np.uint8)
    for n,col in R:
        Q=[np.round(np.stack([(r[:,0]-a)*k,(d-r[:,1])*k],1)*8).astype(np.int32) for r in rings(n)]; m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,Q,255,cv2.LINE_AA,3); ln=np.zeros((h,w),np.uint8); cv2.polylines(ln,Q,True,255,max(2,int(k*.045)),cv2.LINE_AA,3)
        al=[q for q in key if q[0]==n][0][2]; soft=cv2.GaussianBlur(m,(0,0),k*.12) if n in('alps','ruhr','inca') else m
        L[...,:3][m>0]=col; 
        for j in range(3): L[...,j]=np.where(soft>L[...,3]//2,col[j],L[...,j])
        L[...,3]=np.maximum(L[...,3],(soft*al).astype(np.uint8)); L[...,4]=np.maximum(L[...,4],m); L[...,5]=np.maximum(L[...,5],ln if n not in('alps','ruhr','inca') else ln*0)
    return dict(img=np.ascontiguousarray(L),box=(a,b,c,d))
def seen(cam,x,y,p,vis):
    """depth test against the terrain"""
    dist=np.linalg.norm(p-cam.pos,axis=-1); H_,W_=cam.dep.shape; i=np.clip((x*W_/W).astype(int),0,W_-1); j=np.clip((y*H_/H).astype(int),0,H_-1); return vis&(dist<cam.dep[j,i]*1.012+.0008)
def pline(f,cam,P,col,w,grow=1.,a=1.,glow=0.,dash=0,t=0.,lift=.05,test=True):
    n=max(2,int(len(P)*clamp(grow))); Q=P[:n]; h=T.hgt(Q[:,0],Q[:,1])+lift; x,y,k,v=cam.proj(Q[:,0],Q[:,1],h)
    if test: v=seen(cam,x,y,T.vec(Q[:,0],Q[:,1])*(1+h*cam.ex/T.R)[:,None],v)
    v&=(np.abs(x-W/2)<W*1.2)&(np.abs(y-H/2)<H*1.2); idx=np.flatnonzero(np.diff(np.r_[0,v.astype(int),0]))
    for i,j in zip(idx[::2],idx[1::2]):
        if j-i>1: line(f,np.stack([x[i:j],y[i:j]],1),col,w,1.,a,glow,dash,t)
    return (float(x[-1]),float(y[-1]),bool(v[-1]))
def borders(f,cam,t):
    a=float(np.interp(np.log(cam.w),np.log([350,900,5000,11000]),[.25,.5,.42,0]))
    if a<.03: return
    o=f.copy(); any_=False
    for n in(('bord','states') if -128<cam.lon<-65 and 24<cam.lat<50 else ('bord',)):
        for r in rings(n):
            c=r.mean(0)
            if abs((c[0]-cam.lon+180)%360-180)>cam.w/70+25 or abs(c[1]-cam.lat)>cam.w/80+20: continue
            x,y,k,v=cam.proj(r[:,0],r[:,1],T.hgt(r[:,0],r[:,1])); v&=(x>-300)&(x<W+300)&(y>-300)&(y<H+300)
            if v.sum()<2: continue
            v=seen(cam,x,y,T.vec(r[:,0],r[:,1])*(1+T.hgt(r[:,0],r[:,1])*cam.ex/T.R)[:,None],v); idx=np.flatnonzero(np.diff(np.r_[0,v.astype(int),0])); any_=True
            for i,j in zip(idx[::2],idx[1::2]):
                if j-i>1: cv2.polylines(o,[np.round(np.stack([x[i:j],y[i:j]],1)*8).astype(np.int32)],False,(255,255,255),2 if n=='bord' else 1,cv2.LINE_AA,3)
    if any_: cv2.addWeighted(o,a,f,1-a,0,f)
def draw_pin(f,cam,lon,lat,s,t,t0,dx=0):
    dy=dict(TURIN=-190).get(s,0)
    if t<t0: return
    x,y,k,v=[q.item() if hasattr(q,'item') else q for q in cam.ground(lon,lat)]
    if not v or not -60<x<W+60 or not -20<y<H+140: return
    k=outback(t,t0,.36); im=pp.label(s,54,('#ffffff','#e4ecf8')) if 0 else pp.text(s,'plate',54); hh=98*k; up=(112+dy)*k
    for r in(1,2):
        q=((t-t0)*.7+r*.5)%1; c=f.copy(); cv2.ellipse(c,(int(x),int(y)),(int(12+58*q),int(5+26*q)),0,0,360,(120,220,255),3,cv2.LINE_AA); cv2.addWeighted(c,(1-q)*.8,f,1-(1-q)*.8,0,f)
    tx=x+dx*.7*min(1,k); cv2.line(f,(int(x),int(y)),(int(tx),int(y-up)),(20,24,40),8,cv2.LINE_AA); cv2.line(f,(int(x),int(y)),(int(tx),int(y-up)),(255,255,255),4,cv2.LINE_AA); cv2.circle(f,(int(x),int(y)),9,(20,24,40),-1,cv2.LINE_AA); cv2.circle(f,(int(x),int(y)),6,(60,200,255),-1,cv2.LINE_AA)
    w=im.shape[1]*hh/im.shape[0]; sprite(f,im,clamp(x+dx,w/2+10,W-w/2-10),y-up-hh*(.3 if up>=0 else -.3),hh)
def trains(f,cam,P,t,n=5,v=.10,col=(90,210,255),stop=0.,seed=0,red=0.):
    """little light trains that run along the rails"""
    u=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; L=u[-1]
    for i in range(n):
        s=((h1(i,seed)+t*v*(.7+.6*h1(i,seed+4))*8/L)%1)*L
        if stop>0: s=mix(s,L-(i+1)*L*.055*max(1,stop)-L*.05,clamp(stop)) if s<L-.4 else s
        q=np.linspace(max(0,s-min(1.1,cam.w/1900)),s,5); X=np.interp(q,u,P[:,0]); Y=np.interp(q,u,P[:,1]); x,y,k,vv=cam.proj(X,Y,T.hgt(X,Y)+.05)
        if vv.all() and -50<x[-1]<W+50 and -50<y[-1]<H+50: c=tuple(int(mix(a,b,clamp(red))) for a,b in zip(col,(60,60,255))); line(f,np.stack([x,y],1),c,7,glow=.8); glowdot(f,x[-1],y[-1],16,(255,255,255),.8)
PDX={'TURIN':-40,'MILAN':150,'LYON':-150,'ZURICH':-110,'MUNICH':60,'VIENNA':90}
def overlays(f,s,u,d,at,cam=None):
    imp=0.
    for o in s['ov']:
        k=o['o']; t0=at(o['at']) if o.get('at') else .15; end=d-.0
        if k=='text':
            if u<t0: continue
            x,y=o['x']*W,o['y']*H
            if o['style']=='stamp': imp=max(imp,stamp(f,o['s'],x,y,(190 if len(o['s'])<13 else 165)*1.05,u,t0,('#f2402c','#a5140c') if o['s'][:1].isdigit() or '?' in o['s'] else ('#2f7fd8','#123f8c')))
            elif o['style']=='big': word(f,o['s'],x,y,150,u,t0,color='#ffd23c')
            elif o['style']=='label': plate(f,o['s'],x,y,92,u,t0)
            else: plate(f,o['s'],x,y,118,u,t0)
        elif k=='num' and u>=t0:
            q=clamp((u-t0)/o['dur']); q=1-(1-q)**3; v=mix(o['a'],o['b'],q); v=round(v,1) if o['b']<20 and o['b']!=int(o['b']) else round(v); h=(230 if o['big'] else 170)*outback(u,t0,.3)
            counter(f,v,o['unit'],o['x']*W,o['y']*H,h,o['pre'],'#ffd23c')
        elif k=='day': 
            z=outback(u,.1,.35); rrect(f,60,60,330,250,30,((250,250,250),(225,228,236)),.96*min(1,z)); rrect(f,60,60,330,122,26,((60,60,235),(40,40,190)),min(1,z)); plate_txt(f,'DAY',195,92,44,(255,255,255)); plate_txt(f,str(o['n']),195,188,104*z,(40,30,30))
        elif cam is not None:
            if k=='pin': draw_pin(f,cam,o['lon'],o['lat'],o['s'],u,t0,PDX.get(o['s'],0))
            elif k=='arc' and u>t0:
                a,b,c,e=o['p']; q=np.linspace(0,1,70); A,B=T.vec(a,b),T.vec(c,e); om=np.arccos(np.clip(A@B,-1,1)); P=(np.sin((1-q)*om)[:,None]*A+np.sin(q*om)[:,None]*B)/np.sin(om); r=1+om*.16*np.sin(np.pi*q); p=P*r[:,None]; z=(p-cam.pos); zz=z@cam.fw; x=W/2+T.F*(z@cam.r)/zz; y=H/2-T.F*(z@cam.u)/zz; g=ease(u,t0,t0+1.3); dd=p-cam.pos; tt=-(dd@cam.pos)/np.sum(dd*dd,-1); near=cam.pos+np.clip(tt,0,1)[:,None]*dd; v=~((tt>0)&(tt<1)&(np.sum(near*near,-1)<1)); n=max(2,int(70*g)); idx=np.flatnonzero(np.diff(np.r_[0,v[:n].astype(int),0]))
                for i,j in zip(idx[::2],idx[1::2]):
                    if j-i>1: line(f,np.stack([x[i:j],y[i:j]],1),o['col'],8,glow=.9)
                if v[n-1]: glowdot(f,x[n-1],y[n-1],34,(255,255,255),.9)
            elif k=='path' and u>t0:
                P=pathof(o['pts']); g=ease(u,t0,t0+max(1.2,(d-t0)*.72)); x,y,v=pline(f,cam,P,o['col'],o['w'],g,glow=.8); 
                if v and g<.995: glowdot(f,x,y,40,(255,255,255),.95)
                if o['train'] and u>t0+.4: trains(f,cam,P[:max(4,int(len(P)*g))],u,4,.16,(255,255,255))
            elif k=='rails' and u>t0-.6:
                R=[dens(smooth(r)) for r in RAIL]; 
                for i,r in enumerate(R): pline(f,cam,r[::-1],(70,170,255),4 if cam.w>1500 else 6,ease(u,t0-.6+i*.07,t0+.7+i*.07),glow=.45); trains(f,cam,r,u,5,.10,seed=i)
                x,y,_,v=cam.ground(*CH); glowdot(f,float(x),float(y),120*(1+.12*np.sin(u*5)),(120,220,255),.8)
            elif k=='stop':
                q=ease(u,t0,t0+1.4)+(1.6*ease(u,t0,d) if o['more'] else 0)
                for i,r in enumerate(RAIL): r=dens(smooth(r)); c=ease(u,t0,t0+1.2) if not o['more'] else 1.; pline(f,cam,r[::-1],tuple(int(mix(a,b,c)) for a,b in zip((70,170,255),(50,50,235))),4,glow=.5); trains(f,cam,r,u,9 if o['more'] else 6,.10,stop=max(q,1.) if o['more'] else q,seed=i,red=c)
                x,y,_,v=cam.ground(*CH); r=70+16*np.sin(u*6); glowdot(f,float(x),float(y),r*2.4,(60,60,255),.9); icon(f,'No entry',float(x),float(y)-10,92,u,t0)
            elif k=='equator' and u>t0-.4: L=np.linspace(-140,20,220); pline(f,cam,np.stack([L,L*0],1),(60,90,255),8,ease(u,t0-.4,t0+1.),glow=1.)
            elif k=='band' and u>t0-.3:
                for la,c in((23.4,(60,170,255)),(-23.4,(60,170,255)),(0,(60,90,255))): L=np.linspace(-180,180,420); pline(f,cam,np.stack([L,L*0+la],1),c,5 if la else 8,ease(u,t0-.3,t0+1.2),glow=.8,dash=0 if not la else 34,t=u*0)
    return imp
from PIL import Image,ImageDraw,ImageFont
@lru_cache(600)
def _pt(s,size,col,fn='mont'):
    fo=pp.font(fn,max(8,int(size))); w=int(fo.getlength(s))+8; a,b=fo.getmetrics(); im=Image.new('L',(w,a+b+6),0); ImageDraw.Draw(im).text((4,2),s,font=fo,fill=255); m=np.array(im); o=np.zeros((*m.shape,4),np.uint8); o[...,:3]=col; o[...,3]=m; ys=np.where(m.max(1)>8)[0]; return o[ys[0]:ys[-1]+1] if len(ys) else o
def plate_txt(f,s,x,y,h,col,a=1.,fn='mont',align=.5):
    """plain text, h = cap height"""
    if h<4: return
    im=_pt(s,int(h/.7),tuple(col),fn); over(f,im,x-im.shape[1]*align,y-im.shape[0]/2,a)
NM={'bavaria':('BAVARIA',(11.6,48.95)),'east':('SOVIET ZONE',(12.9,52.3)),'ruhr':('THE RUHR',(7.25,51.75)),'inca':('INCA EMPIRE',(-66.5,-22.5))}
def shot_map(s,u,d,at):
    cam=track(s,d)(u); R=[(o['name'],o['col'],o['a'],at(o['at'])) for o in s['ov'] if o['o']=='reg']; L=None; la=0.; act=[r for r in R if u>=r[3]-.25]
    if [o for o in s['ov'] if o['o']=='lake']: act=[('lakes',(235,150,40),.75,at([o for o in s['ov'] if o['o']=='lake'][0]['at']))]; act=[a for a in act if u>=a[3]-.25]
    if act: L=layer(tuple((n,c,a) for n,c,a,_ in act)); last=act[-1][3]; la=ease(u,last-.25,last+.35)*1. if len(act)==1 else 1.; la*=1+.06*np.sin(u*3)*0
    f=T.draw(cam,u*1.5+s.get('seed',0)*7,L,la,sat=.88); f=np.ascontiguousarray(f); borders(f,cam,u); imp=overlays(f,s,u,d,at,cam)
    for n,_,_,t0 in R:
        if n in NM and not any(o['o']=='pin' for o in s['ov']) and u>t0+.2:
            x,y,_,v=cam.ground(*NM[n][1]); plate(f,NM[n][0],float(x),float(y),92,u,t0+.2)
    return shake(finish(f,4),imp,u)
# ================================================================= pictures
@lru_cache(6)
def pic(n):
    im=cv2.imread(f'/home/claude/m3/img/{n}.jpg'); dp=cv2.imread(f'/home/claude/m3/img/{n}_d.png',0).astype(np.float32)/255; return im,dp
_g=np.meshgrid(np.linspace(-1,1,480,dtype=np.float32),np.linspace(-1,1,270,dtype=np.float32))
def picture(n,k,move='push',size=(W,H),amp=1.,flip=False):
    """k 0..1 progress of the move. The near parts move more than the far parts."""
    k=float(k); amp=float(amp); im,dp=pic(n); X,Y=_g; w,h=size; z0=1.10; sx=sy=0.; zoom=0.; q=k
    if move=='push': zoom=.17*q; sx=.012*np.sin(k*3)
    elif move=='pull': zoom=.17*(1-q); sx=.010*np.sin(k*3)
    elif move=='pan': sx=(q-.5)*.13; zoom=.05
    elif move=='orbit': sx=.075*np.sin((q-.5)*np.pi*.9); zoom=.03+.05*q
    elif move=='tiltup': sy=(.5-q)*.17; zoom=.05
    sx*=amp;zoom*=amp;sy*=amp; ar=(w/h)/(W/H); X_,Y_=(X*min(1,ar),Y*min(1,1/ar)); u_,v_=(X_/z0).astype(np.float32),(Y_/z0).astype(np.float32); sx,sy,zoom=float(sx),float(sy),float(zoom)
    for _ in range(3):
        D_=cv2.remap(dp,(u_+1)*.5*dp.shape[1]-.5,(v_+1)*.5*dp.shape[0]-.5,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); s=1/(z0*(1+zoom*(.45+.62*D_))); u_,v_=(X_*s-sx*(D_-.35)*1.0-sx*.25).astype(np.float32),(Y_*s-sy*(D_-.4)-sy*.35).astype(np.float32)
    if flip: u_=-u_
    H_,W_=im.shape[:2]; mx=cv2.resize((u_+1)*.5*W_-.5,(w,h),interpolation=cv2.INTER_LINEAR); my=cv2.resize((v_+1)*.5*H_-.5,(w,h),interpolation=cv2.INTER_LINEAR); return cv2.remap(im,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def prog(u,d): x=clamp(u/max(d,.1)); return .55*x+.45*(1-(1-x)**2)
def shot_img(s,u,d,at):
    f=picture(s['img'],prog(u,d),s['move'],amp=clamp(d/5.5,.75,1.35),flip=s.get('flip',False)); f=np.ascontiguousarray(f); fx(f,s['fx'],u+3); f=finish(f,6)
    if any(o['o']=='text' and o['y']<.3 for o in s['ov']): g=np.linspace(.42,0,340,dtype=np.float32)[:,None,None]*ease(u,0,.4); f[:340]=(f[:340]*(1-g)).astype(np.uint8)
    return shake(f,overlays(f,s,u,d,at),u)
def shot_split(s,u,d,at):
    k=prog(u,d); e=1.; A=picture(s['a'],k,'push',(960,H),.9); B=picture(s['b'],k,'push',(960,H),.9); f=np.zeros((H,W,3),np.uint8); o1,o2=int((1-e)*960),int(0*960); f[:,:960-o1]=A[:,o1:]; f[:,960+o2:]=B[:,:960-o2]; 
    cv2.rectangle(f,(954,0),(966,int(H*ease(u,0,.45))),(255,255,255),-1); f=finish(f,5); n=max(len(q) for q in s['labels']); h=118 if n<12 else 88
    t0=.45; plate(f,s['labels'][0],480,H-120,h,u,t0,a=1) ; plate(f,s['labels'][1],1440,H-120,h,u,t0+.25)
    return shake(f,overlays(f,s,u,d,at),u)
def shot_montage(s,u,d,at):
    T_=[0.]+[max(.3*i,at(w)-.12) for i,w in enumerate(s['words'])][1:]; i=max(j for j,q in enumerate(T_) if u>=q); a=T_[i]; b=(T_+[d])[i+1]; f=picture(s['imgs'][i],prog(u-a,b-a),['push','pan','push'][i%3]); f=finish(np.ascontiguousarray(f),6); q=clamp((u-a)/.22) if i else 1.
    if q<1: f=cv2.addWeighted(f,1,np.full_like(f,255),.28*(1-q)**2,0); z=1+.10*(1-q)**2; f=cv2.warpAffine(f,cv2.getRotationMatrix2D((W/2,H/2),0,z),(W,H))
    return shake(f,overlays(f,s,u,d,at),u)
