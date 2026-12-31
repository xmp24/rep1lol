"""Section 1 art: old territories, Mississippi network, close-up river plate, stickers. `python3 src/art_s1.py` builds everything once."""
import os,sys,json,heapq,numpy as np,cv2
from functools import lru_cache
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import *
import shapes,flagchar,people as pp
from artkit import paint,finish,noise,trim,P,L,E,grad,dk,lt
C=ROOT+'/work/cache'; AS=ROOT+'/assets'; FLU='/home/claude/microsoft/fluentui-emoji/assets/'
shapes.NAMES=tuple(shapes.NAMES)+('s1_us1783','s1_louis','s1_basin')
LL=lambda pts:np.array([[float(v) for v in ll2w(a,b)] for a,b in pts])
# ------------------------------------------------------------ France as an actor
if 'france' not in flagchar.PERS:
    _fs=flagchar.flag_svg
    flagchar.flag_svg=lambda c,W=1420,H=1000:''.join(f'<rect x="{i*W/3:.1f}" width="{W/3+1:.1f}" height="{H}" fill="{q}"/>' for i,q in enumerate(('#1f3f94','#faf5ea','#d3202c'))) if c=='france' else _fs(c,W,H)
    flagchar.PERS['france']=(6.,1.4,.03,.9,.03,2.4,.7,'#27407f'); flagchar.SEED['france']=7
# ------------------------------------------------------------ geography
RIV=['Mississippi','Missouri','Ohio','Arkansas','Red','Tennessee','Platte','North Platte','South Platte','Yellowstone','Bighorn','Wabash','Illinois','Cumberland','Allegheny','Monongahela','White','Kansas','Republican','Des Moines','Wisconsin','Minnesota','Canadian','Cheyenne','Holston','Kanawha','Kentucky','Osage','Cedar','Madison','Saint Croix','St. Croix','Muskingum','Scioto','Kaskaskia','Ouachita','Prairie Dog Town Fork Red','Marais des Cygnes','James','Tuscarawas','New','Black']
BASIN=[(-89.2,29.2),(-91.3,29.6),(-92.2,31.2),(-94,32.4),(-97,33.1),(-100,33.7),(-103.3,34.4),(-104.7,35.6),(-105.2,37),(-106.3,38.3),(-106,39.6),(-106.8,40.8),(-107.4,42.1),(-109.6,43.3),(-110.8,44.4),(-112.6,44.5),(-113.6,45.6),(-112.8,46.8),(-113.6,48.4),(-112.7,49.4),(-108.5,49.4),(-104.6,49.3),(-103,48.4),(-100.6,48.1),(-98.6,47.4),(-97.2,46),(-96,46.4),(-95.1,47.6),(-93.2,47.5),(-91.6,46.2),(-89.5,46),(-89.1,44.4),(-89.2,43.2),(-88,42.4),(-87.7,41.6),(-86.2,41.4),(-84.6,40.6),(-82.8,40.9),(-81.3,41.1),(-79.8,42),(-78,42),(-78.1,41),(-79.1,40),(-79.4,39.1),(-80.3,38.2),(-81,37),(-81.6,36.1),(-83,35.2),(-84.6,34.8),(-86.2,34.2),(-87.9,34.1),(-88.4,34.9),(-89,34.6),(-89.6,33),(-90.6,31.8),(-91.1,30.8),(-90.2,30.1)]
def _rivers():
    fn=C+'/s1_rivers.npz'
    if not os.path.exists(fn):
        from shapely.geometry import shape,Polygon,LineString; from shapely.ops import linemerge
        from scipy.spatial import cKDTree
        bas=Polygon(BASIN).buffer(.7); Q=[]
        for f in json.load(open(ROOT+'/data/ne_10m_rivers_lake_centerlines.json'))['features']:
            n=f['properties']['name']
            if n not in RIV or not f['geometry']: continue
            g=shape(f['geometry'])
            for l in (g.geoms if g.geom_type=='MultiLineString' else [g]):
                l=l.intersection(bas)
                for q in (l.geoms if hasattr(l,'geoms') else [l]):
                    if q.geom_type!='LineString' or q.length<.2: continue
                    c=np.asarray(q.coords); x,y=ll2w(c[:,0],c[:,1]); p=np.stack([x,y],1); u=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; s=np.linspace(0,u[-1],max(2,int(u[-1]/6)))
                    Q.append((n,f['properties']['scalerank'],np.stack([np.interp(s,u,p[:,k]) for k in (0,1)],1)))
        X=np.concatenate([q[2] for q in Q]); st=np.r_[0,np.cumsum([len(q[2]) for q in Q])]; T=cKDTree(X); lid=np.repeat(np.arange(len(Q)),np.diff(st)); adj=[[] for _ in X]
        for i in range(len(Q)):
            for j in range(st[i],st[i+1]-1): d=float(np.hypot(*(X[j]-X[j+1]))); adj[j].append((j+1,d)); adj[j+1].append((j,d))
            for j in (st[i],st[i+1]-1):
                for k in T.query_ball_point(X[j],45):
                    if lid[k]!=i: d=float(np.hypot(*(X[j]-X[k]))); adj[j].append((k,d*2)); adj[k].append((j,d*2))
        m=int(np.argmin(np.hypot(*(X-LL([(-89.2,29.1)])[0]).T))); D=np.full(len(X),1e9); D[m]=0; h=[(0.,m)]; pr=np.full(len(X),-1)
        while h:
            d,i=heapq.heappop(h)
            if d>D[i]: continue
            for k,w in adj[i]:
                if d+w<D[k]: D[k]=d+w; pr[k]=i; heapq.heappush(h,(d+w,k))
        # the boat's route: Cincinnati -> mouth
        i=int(np.argmin(np.hypot(*(X-LL([(-84.5,39.1)])[0]).T)+1e6*(np.array([Q[l][0]!='Ohio' for l in lid])))); R_=[X[i]]
        while pr[i]>=0: i=pr[i]; R_.append(X[i])
        R_=np.array(R_); u=np.r_[0,np.cumsum(np.hypot(*np.diff(R_,axis=0).T))]; s=np.arange(0,u[-1],4.); R_=np.stack([np.interp(s,u,R_[:,k]) for k in (0,1)],1)
        g=np.exp(-(np.arange(-24,25)/8.)**2); g/=g.sum(); R_=np.stack([np.convolve(np.pad(R_[:,k],24,'reflect',reflect_type='odd'),g,'valid') for k in (0,1)],1)
        keep=[i for i in range(len(Q)) if D[st[i]:st[i+1]].min()<1e8]; print('rivers',len(Q),'kept',len(keep),sorted({Q[i][0] for i in keep}),'max',max(D[D<1e8]))
        np.savez(fn,X=np.concatenate([Q[i][2] for i in keep]),D=np.concatenate([D[st[i]:st[i+1]] for i in keep]),n=np.array([len(Q[i][2]) for i in keep]),r=np.array([{'Mississippi':1,'Missouri':1.5,'Ohio':1.5}.get(Q[i][0],Q[i][1]) for i in keep]),route=R_)
    return np.load(fn)
@lru_cache(1)
def rivers():
    """[(pts Nx2 km, dist to the mouth along the water, rank)], route Nx2 (Cincinnati -> mouth, smooth)"""
    z=_rivers(); i=np.cumsum(z['n'])[:-1]; return list(zip(np.split(z['X'],i),np.split(z['D'],i),z['r'])),z['route']
def _geo():
    fn=[f'{C}/mask_{p}_{n}.npy' for p in PLATES for n in ('s1_us1783','s1_louis','s1_basin')]
    if all(map(os.path.exists,fn)): return
    import shapely as S; from shapely.geometry import Polygon; from shapely.ops import unary_union
    def G(n):
        r=[Polygon(q).buffer(0) for q in shapes.poly(n,.7,holes=False)]; h=[Polygon(q).buffer(0) for q in shapes.poly(n,.7) if shapes._shoe(q)<0]
        return unary_union(r).difference(unary_union(h))
    u=G('usa_1812'); R_=[p for p,d,r in rivers()[0] if r==1 and p[:,0].mean()>0]; mp=np.concatenate(R_); mp=mp[mp[:,0]>40]; mp=mp[np.argsort(mp[:,1])]
    lo=[(-95.2,49.6),(-95.2,47.3)]; w=LL(lo); c31=LL([(-91.5,31.0),(-89.7,31.0),(-88.0,30.9),(-88.0,28)])
    ys=np.arange(mp[0,1],c31[0,1],15.); xs=np.array([np.median(mp[np.abs(mp[:,1]-y)<14,0]) if (np.abs(mp[:,1]-y)<14).any() else np.nan for y in ys]); ok=~np.isnan(xs)
    line=np.r_[w,np.stack([xs[ok],ys[ok]],1),c31]; west=Polygon(np.r_[line,[(-5000,4000),(-5000,-1500),(line[0,0],-1500)]]).buffer(0)
    geo={'s1_louis':u.intersection(west).buffer(-.5).buffer(.5),'s1_us1783':u.difference(west).buffer(-.5).buffer(.5),'s1_basin':Polygon(LL([p for a,b in zip(BASIN,BASIN[1:]+BASIN[:1]) for p in np.linspace(a,b,9)[:-1]])).buffer(60).buffer(-60).intersection(G('land')).simplify(3).buffer(0)}
    for n,g in geo.items():
        pl=[q for q in (g.geoms if hasattr(g,'geoms') else [g]) if q.geom_type=='Polygon' and q.area>150]; print(n,len(pl),sum(q.area for q in pl)/1e6)
        for t in shapes.TOLS:
            rs=[]
            for q in pl:
                q=q.simplify(t)
                for j,r in enumerate([q.exterior,*q.interiors]):
                    c=np.asarray(r.coords)[:-1]
                    if len(c)<3 or Polygon(c).area<30: continue
                    rs.append(c if (shapes._shoe(c)>0)==(j==0) else c[::-1])
            rs.sort(key=lambda r:-abs(shapes._shoe(r))); rs=[r.astype(np.float32) for r in rs]; np.savez(f'{C}/shp_{n}_{t:g}.npz',p=np.concatenate(rs),i=np.cumsum([len(r) for r in rs])[:-1])
        for p in PLATES:
            W_,H_=plate_size(p); m=np.zeros((H_,W_),np.uint8); I=[]
            for r in shapes._load(f'{n}_0.7'): a,b=w2plate(p,r[:,0],r[:,1]); I.append(np.round((np.stack([a,b],1)-.5)*16).astype(np.int32))
            cv2.fillPoly(m,I,255,cv2.LINE_AA,4); np.save(f'{C}/mask_{p}_{n}.npy',m)
# ------------------------------------------------------------ sharper ground for the boat ride
MISS=(-250.,650.,1500.,2700.,.5)
@lru_cache(1)
def miss():
    fn=C+'/s1_miss.npy'
    if not os.path.exists(fn):
        import colour
        x0,y0,x1,y1,k=MISS; w,h=int((x1-x0)/k),int((y1-y0)/k); u,v=w2plate('full',x0,y0); A=np.float32([[k/1.5,0,u],[0,k/1.5,v]]); q=lambda im:cv2.warpAffine(im,A,(w,h),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP)
        f=q(np.asarray(colour.plate('full','today'))).astype(np.float32); land=cv2.GaussianBlur(q(shapes.mask('full','land')),(0,0),2).astype(np.float32)/255
        n=noise(h,w,((44,1.),(22,.6),(11,.35),(5,.16)),41); gx=cv2.GaussianBlur(cv2.Sobel(n,cv2.CV_32F,1,0,ksize=3)+cv2.Sobel(n,cv2.CV_32F,0,1,ksize=3),(0,0),1.); gx/=gx.std(); f*=(1+.050*np.clip(gx,-2.6,2.6)*land)[...,None]
        wd=noise(h,w,((60,1.),(18,.7),(6,.6)),42); wd=np.clip((wd-.55)*2.2,0,1)*land; sp=noise(h,w,((4,1.),(2,.6)),43); f=f*(1-wd[...,None]*.42)+np.array([46,104,72],np.float32)*(1+.22*sp[...,None])*(wd[...,None]*.42)      # woods
        yy,xx=np.mgrid[0:h,0:w]; pa=noise(h//24+2,w//24+2,((1,1.),),44); pa=cv2.resize(pa,(w,h),interpolation=cv2.INTER_NEAREST); m=np.clip(noise(h,w,((150,1.),),45)-.2,0,1)*land*(1-wd); f*=(1+.055*pa*m)[...,None]                               # farm patches
        np.save(fn,np.clip(f,0,255).astype(np.uint8))
    return np.load(fn)
# ------------------------------------------------------------ stickers
def _c(name,mk):
    fn=f'{AS}/s1_{name}.png'
    if not os.path.exists(fn): cv2.imwrite(fn+'.t.png',mk()); os.replace(fn+'.t.png',fn)
    return cv2.imread(fn,-1)
def flu(n,o=7):
    q=n.lower().replace(' ','_'); return _c('fl_'+q,lambda:finish(cv2.imread(f'{FLU}{n}/3D/{q}_3d.png',-1),outline=o))
O='#33221a'
def _wheel(r=60):
    c0=r+14; s=E(c0,c0,r,r,'none',dk('#a8703a',.55),17)+E(c0,c0,r,r,'none','#b57a40',11)
    for i in range(4): a=i*np.pi/4; c,z=np.cos(a)*r,np.sin(a)*r; s+=L(f'M{c0-c:.1f},{c0-z:.1f} L{c0+c:.1f},{c0+z:.1f}',dk('#a8703a',.55),11)+L(f'M{c0-c:.1f},{c0-z:.1f} L{c0+c:.1f},{c0+z:.1f}','#c98d4e',6)
    return paint([s+E(c0,c0,13,13,'#e0b04a',O,3)],2*c0,2*c0,1.6)
def _trunk(x,y,w,h,c): g,u=grad([(0,lt(c,.3)),(1,dk(c,.25))]); return g+P(f'M{x},{y} v{-h} q0,-12 12,-12 h{w-24} q12,0 12,12 v{h}Z',u,O,4)+L(f'M{x+w*.25},{y} v{-h-11} M{x+w*.75},{y} v{-h-11}','#e8c069',7)+E(x+w/2,y-h*.55,8,9,'#ffe08a',O,3)
def _cart(fl=True):
    g,u=grad([(0,'#c98d50'),(1,'#86552a')]); b=g+P('M60,300 L40,225 H420 L400,300Z',u,O,5)+L('M48,250 H412 M54,276 H406',dk('#a8703a',.35),4)+L('M20,268 L60,268',O,16)+L('M20,268 L60,268','#a8703a',9)
    t=_trunk(66,226,130,74,'#a3482f')+_trunk(212,226,96,56,'#3e6a8c')+_trunk(90,140,96,46,'#6b8a45')
    t+=P('M316,226 v-60 l20,-14 h50 l20,14 v60Z','#c79a63',O,4)+L('M316,166 h90',O,3)
    if fl: t+=L('M350,152 V58','#4a3018',7)+P('M352,60 h84 v50 h-84Z','#22408f',O,3)+L('M352,60 l84,50 M352,110 l84,-50','#fff',7)+L('M394,60 v50 M352,85 h84','#fff',14)+L('M394,60 v50 M352,85 h84','#d3202c',8)
    return finish(paint([t,b],470,320,1.3),outline=8)
def _ship(fl=True):
    g,u=grad([(0,'#b0703a'),(1,'#5f3419')]); s2,sv=grad([(0,'#fffaf0'),(1,'#d9c8a6')],0,0,1,.4)
    m=''.join(L(f'M{x},{370} V{y}','#5a3820',11) for x,y in ((150,70),(275,30),(395,80)))+L('M455,345 L540,290','#5a3820',9)
    sl=s2
    for x,y,w,h in ((150,96,96,70),(150,176,122,96),(275,56,108,78),(275,146,140,112),(395,104,90,66),(395,182,114,88)): sl+=P(f'M{x-w/2},{y} H{x+w/2} Q{x+w/2+26},{y+h*.55} {x+w/2+4},{y+h} H{x-w/2+4} Q{x-w/2+26},{y+h*.55} {x-w/2},{y}Z',sv,O,4)
    sl+=P('M455,335 L535,292 L440,190Z',sv,O,4)
    flg='<g transform="translate(24,262)">'+P('M0,0 h70 v44 h-70Z','#22408f',O,3)+L('M0,0 L70,44 M70,0 L0,44','#fff',6)+L('M35,0 V44 M0,22 H70','#fff',12)+L('M35,0 V44 M0,22 H70','#d3202c',7)+'</g>'+L('M96,262 V340','#5a3820',6)
    if not fl: fl_=''.join(P(f'M24,{262+i*9} h70 v9 h-70Z',c) for i,c in enumerate(('#c4202e','#fff','#c4202e','#fff','#c4202e')))+P('M24,262 h30 v27 h-30Z','#22336f')+L('M24,262 h70 v45 h-70Z',O,3)+L('M96,262 V340','#5a3820',6)
    else: fl_=flg
    h=g+P('M50,335 L66,352 H440 L490,338 Q470,440 400,452 H120 Q72,430 50,335Z',u,O,6)+P('M58,362 H478 L472,384 H66Z','#f1dfb5')+''.join(P(f'M{x},366 h18 v14 h-18Z','#3a2216') for x in range(100,440,52))
    return finish(paint([m,sl,fl_,h],570,470,1.2),outline=9)
def _sheaf():
    g,u=grad([(0,'#ffe27a'),(1,'#d1902a')]); s=g
    for i,a in enumerate(np.linspace(-34,34,11)): s+=f'<g transform="rotate({a} 100 190)">'+L('M100,230 V80','#c98a2a',9)+L('M100,230 V80','#f3c552',5)+''.join(E(100+d*9,y,7,13,u,'#8a5a14',2.5,rot=d*28) for y in (76,58,40) for d in (-1,1))+E(100,24,7,14,u,'#8a5a14',2.5)+'</g>'
    return finish(paint([s,P('M66,176 Q100,196 134,176 L132,200 Q100,218 68,200Z','#c0392b',O,4)],200,260,1.2),outline=7)
def _man(x,y,k=1.,arm='wave'):
    """farmer: straw hat, beard, blue braces; feet at x,y, 200 units tall"""
    sk='#e8b088'; s=f'<g transform="translate({x},{y}) scale({k})">'
    s+=P('M-30,-6 V-78 H30 V-6 H6 V-52 H-6 V-6Z','#3f66a0',O,4)+P('M-36,2 q2,-14 18,-12 h14 v12Z M36,2 q-2,-14 -18,-12 h-14 v12Z','#5b3a22',O,4)+P('M-36,-74 Q-40,-128 -20,-134 H20 Q40,-128 36,-74Z','#c8452f',O,4)+P('M-26,-74 V-104 H26 V-74Z','#3f66a0',O,3)+L('M-22,-104 L-20,-132 M22,-104 L20,-132','#3f66a0',9)
    if arm=='wave': s+=L('M34,-124 Q62,-130 66,-172',O,24)+L('M34,-124 Q62,-130 65,-166','#c8452f',16)+E(66,-178,12,13,sk,O,3.5)+L('M-34,-122 Q-56,-100 -44,-78',O,24)+L('M-34,-122 Q-56,-100 -44,-80','#c8452f',16)+E(-42,-74,11,11,sk,O,3.5)
    else: s+=L('M30,-118 Q54,-104 76,-112',O,24)+L('M30,-118 Q54,-104 72,-111','#c8452f',16)+E(80,-113,11,11,sk,O,3.5)
    s+=E(0,-158,30,30,sk,O,4)+P('M-27,-154 Q-28,-116 0,-114 Q28,-116 27,-154 Q12,-140 0,-142 Q-12,-140 -27,-154Z','#8a4f28',O,3.5)+P('M-9,-137 Q0,-129 9,-137Z','#fff')+E(-10,-162,4,5.5,'#2a1a14')+E(10,-162,4,5.5,'#2a1a14')+E(0,-151,6,5,dk(sk,.12))
    s+=E(0,-178,54,12,'#e9bf5a',O,4)+P('M-28,-180 Q-26,-216 0,-216 Q26,-216 28,-180 Q0,-170 -28,-180Z','#f2cf6e',O,4)+L('M-27,-184 Q0,-174 27,-184','#b8392a',7)
    return s+'</g>'
def _farmer(): return finish(paint([_man(80,226)],170,236,1.7),outline=9)
FOLK=[('m','#e8b48c','#7a3b2e','#d9c28a','#4a3220'),('w','#f0c4a0','#4f7a8c','#f4ecd8','#8a4a28'),('m','#8a5638','#3f5f8a','#c9a35a','#1f1512'),('w','#9a6240','#a34a3a','#f6ead0','#1f1512'),('m','#f0c4a0','#4d6b3c','#e6d3a4','#d9d4ca'),('w','#e9b790','#6b4a7a','#f4ecd8','#c9c4bc'),('c','#f0c4a0','#b5803a','#e9dcc0','#a8642c'),('w','#edbf98','#5f7d46','#f8efd8','#d9a040'),('m','#edbf98','#6a6f80','#b8483a','#a8642c')]
def _folk(k):
    t,sk,c1,c2,hr=FOLK[k]; x,y=85,226; s=f'<g transform="translate({x},{y}) scale({.74 if t=="c" else 1})">'; g,u=grad([(0,lt(c1,.18)),(1,dk(c1,.22))])
    if t=='w':
        s+=g+P('M-20,-92 H20 Q30,-60 52,-4 Q0,8 -52,-4 Q-30,-60 -20,-92Z',u,O,4)+P('M-14,-88 H14 Q20,-50 28,-14 Q0,-6 -28,-14 Q-20,-50 -14,-88Z',c2,O,3)+P('M-28,-86 Q-34,-128 -18,-134 H18 Q34,-128 28,-86 Q0,-78 -28,-86Z',c1,O,4)+P('M-26,-126 Q0,-100 26,-126 L18,-138 H-18Z','#f6efe0',O,3)
        for d in(-1,1): s+=L(f'M{d*27},-120 Q{d*46},-98 {d*22},-82',O,22)+L(f'M{d*27},-120 Q{d*46},-98 {d*23},-83',c1,14)+E(d*19,-80,9,9,sk,O,3)
        s+=E(0,-164,37,37,'#fbf6ea',O,4)+P('M-34,-176 Q0,-190 34,-176 Q30,-206 0,-207 Q-30,-206 -34,-176Z','#fbf6ea',O,3)+E(0,-158,26,27,sk,O,3.5)+P('M-26,-160 Q-22,-186 0,-184 Q22,-186 26,-160 Q12,-174 0,-172 Q-12,-174 -26,-160Z',hr,O,2.5)
    else:
        s+=P('M-24,-50 V-4 H-5 V-46 H5 V-4 H24 V-50Z','#f3ecdc',O,4)+P('M-28,2 q0,-14 14,-12 h12 v12Z M28,2 q0,-14 -14,-12 h-12 v12Z','#33241c',O,3.5)+P('M-26,-34 V-80 H26 V-34 H4 V-52 H-4 V-34Z',dk(c2,.35),O,3.5)
        s+=g+P('M-36,-40 Q-40,-124 -22,-136 H22 Q40,-124 36,-40 L20,-44 L14,-84 H-14 L-20,-44Z',u,O,4)+P('M-13,-134 H13 V-74 Q0,-66 -13,-74Z',c2,O,3)+P('M-9,-138 H9 L6,-112 L0,-106 L-6,-112Z','#fff',O,2.5)+''.join(E(0,yy,2.6,2.6,'#8a6a2a') for yy in(-98,-88,-78))
        for d in(-1,1): s+=L(f'M{d*32},-122 Q{d*50},-96 {d*40},-74',O,23)+L(f'M{d*32},-122 Q{d*50},-96 {d*40},-77',c1,15)+E(d*39,-68,9.5,9.5,sk,O,3)
        s+=P('M-29,-160 Q-34,-132 -20,-132 H20 Q34,-132 29,-160Z',hr,O,3)+E(0,-160,28,28,sk,O,4)
        s+=P('M-56,-176 Q-30,-190 -26,-212 Q0,-222 26,-212 Q30,-190 56,-176 Q24,-170 0,-184 Q-24,-170 -56,-176Z','#3b2c26',O,4)+L('M-50,-177 Q-24,-173 0,-187 Q24,-173 50,-177','#d9b45a',3.5) if t=='m' else P('M-31,-166 Q-30,-204 0,-204 Q30,-204 31,-166 Q0,-180 -31,-166Z',c2,O,4)+L('M-31,-168 Q0,-182 31,-168','#a34a3a',6)
    s+=E(-10,-160,4,5.5,'#2a1a14')+E(10,-160,4,5.5,'#2a1a14')+E(-17,-151,5,3.5,'#e07a5a',extra='opacity=".45"')+E(17,-151,5,3.5,'#e07a5a',extra='opacity=".45"')+L('M-7,-147 Q0,-140 7,-147',O,3)
    return finish(paint([s+'</g>'],172,240,1.6),outline=9)
def _boat(load,man=True):
    g,u=grad([(0,'#c58a4c'),(1,'#7a4a24')]); w=560
    cab=P('M70,250 V150 H200 V250Z','#b98048',O,5)+L('M70,176 H200 M70,202 H200 M70,226 H200',dk('#b98048',.35),4)+P('M54,152 L76,118 H196 L218,152Z','#8c3f2c',O,5)+P('M112,250 V188 h42 v62Z','#4a2c18',O,4)
    m=_man(258,252,.92,'oar')+L('M322,150 L545,318',O,17)+L('M322,150 L545,318','#d9a868',10)+P('M520,292 L574,330 L556,352 L506,312Z','#d9a868',O,4)
    m=m if man else ''; lay=[cab,m] if man else [cab]
    if load:
        s=''
        for i,(x,y) in enumerate(((330,252),(372,252),(414,252),(352,214),(394,214))):
            g2,v=grad([(0,'#ffe58a'),(1,'#d0922c')]); s+=g2+f'<g transform="translate({x},{y})">'+P('M-24,0 L-12,-30 Q-34,-52 -28,-70 Q0,-84 28,-70 Q34,-52 12,-30 L24,0Z',v,'#7d5212',4)+L('M-15,-68 L-6,-32 M0,-74 V-32 M15,-68 L6,-32','#a86f1c',3)+L('M-13,-31 H13','#c0392b',8)+'</g>'
        lay=[cab,s,m] if man else [cab,s]
    h=g+P('M18,238 L44,312 H478 L530,232 L500,250 H44Z',u,O,6)+L('M40,276 H494 M50,296 H484',dk('#a8703a',.4),4)
    return finish(paint(lay+[h],592,360,1.25),outline=9)
def _pin():
    g,u=grad([(0,'#fbe0b0'),(.45,'#d9a45e'),(1,'#8a5428')]); r,v=grad([(0,'#ff8a70'),(.5,'#cf3a28'),(1,'#7a170f')])
    return finish(paint([r+P('M6,78 Q6,52 30,52 H110 V108 H30 Q6,108 6,78Z M690,52 H770 Q794,52 794,80 Q794,108 770,108 H690Z',v,O,5),g+P('M100,20 H700 Q716,20 716,36 V124 Q716,140 700,140 H100 Q84,140 84,124 V36 Q84,20 100,20Z',u,O,6)+L('M120,44 H680','#fff3d8',7,'opacity=".7"')],800,160,1.2),outline=10)
def _tag():
    g,u=grad([(0,'#ffe9b0'),(1,'#e3b35c')]); im=paint([g+P('M20,110 L110,20 H700 Q716,20 716,36 V184 Q716,200 700,200 H110Z',u,O,6)+E(108,110,20,20,'#5b3a22',O,5)+E(108,110,11,11,'#f8efd8')],736,220,1.2)
    C_=im.astype(np.float32); m=pp._mask('$15,000,000','slab',84); h,w=m.shape; y,x=(im.shape[0]-h)//2,175; a=(m/255. if m.max()>1.5 else m)[...,None].astype(np.float32); C_[y:y+h,x:x+w,:3]=C_[y:y+h,x:x+w,:3]*(1-a)+np.array([30,40,150],np.float32)*a; return finish(C_.astype(np.uint8),outline=9)
def _house(): from cam_b_assets import _house as h; return finish(paint([h(40,170,130,82,'#e9d2a4','#9a4a30',False,False)+P('M88,170 v-44 h30 v44Z','#5b3a22',O,4)],210,190,1.3),outline=8)
def _foot(): return paint([P('M22,8 Q44,4 44,34 Q44,58 34,64 Q16,64 14,40 Q8,16 22,8Z M18,74 Q34,68 38,78 Q40,96 28,98 Q14,96 18,74Z','#fff6d0')],56,104,1.,tex=0)
ARTX=['Art. XI.  Canada acceding to this','confederation, and joining in the','measures of the United States, shall','be admitted into, and entitled to all','the advantages of this Union; but no','other colony shall be admitted into','the same, unless such admission be','agreed to by nine States.']
def _sheet(ink=True):
    """the Articles, 1500 x 1860, real words of article XI; ink geometry for the highlight is in AX"""
    import art_props as AP
    from PIL import Image,ImageDraw
    w,h=1500,1860; im=cv2.resize(AP.parchment_tex(760,942,33),(w,h),interpolation=cv2.INTER_CUBIC); a=Image.new('L',(w,h),0); d=ImageDraw.Draw(a); f=lambda s,y,fn,z:d.text((w/2,y),s,font=pp.font(fn,z),fill=255,anchor='mm')
    f('Articles of Confederation',170,'script',116); f('and perpetual Union',282,'ink',68); d.line((420,345,1080,345),fill=255,width=5); r=np.random.default_rng(3)
    def scr(y,x0=190,x1=1310):
        x=x0
        while x<x1-40:
            l=r.integers(40,150); q=np.arange(x,min(x+l,x1),3); d.line([(float(a_),float(y+9*np.sin(a_*.21+y)*np.sin(a_*.07)-3)) for a_ in q],fill=215,width=6); x+=l+26
    y=420
    for n in ('IX.','X.'): d.text((150,y),n,font=pp.font('ink',62),fill=255,anchor='lm'); scr(y,290); [scr(y+48*(i+1)) for i in range(2)]; y+=172
    AX['y0']=y
    for i,s in enumerate(ARTX): d.text((175,y+30+i*82),s,font=pp.font('ink',72),fill=255,anchor='lm')
    y+=82*8+60
    for n in ('XII.','XIII.'): d.text((150,y),n,font=pp.font('ink',62),fill=255,anchor='lm'); scr(y,320); [scr(y+48*(i+1)) for i in range(2)]; y+=172
    if not ink: return finish(im,outline=13)
    m=(np.array(a).astype(np.float32)/255*(.86+.10*np.clip(noise(h,w,((3,1.),(30,1.)),8),-1,1)))[...,None]; im[...,:3]=(im[...,:3]*(1-m)+np.array([22,34,62],np.float32)*m).astype(np.uint8); return finish(im,outline=13)
AX={'y0':764}
STICK=dict(wheel=_wheel,cart=_cart,ship=_ship,cart2=lambda:_cart(False),ship2=lambda:_ship(False),**{f'folk{i}':(lambda i=i:_folk(i)) for i in range(9)},trunk=lambda:finish(paint([_trunk(10,96,130,70,'#a3482f')],150,104,1.4),outline=7),sheaf=_sheaf,farmer=_farmer,boat0=lambda:_boat(False,False),boatw=lambda:_boat(True,False),boat1=lambda:_boat(True),rollpin=_pin,tag=_tag,house=_house,foot=_foot,sheet=_sheet,sheet0=lambda:_sheet(False))
@lru_cache(60)
def st(n): return _c(n,STICK[n]) if n in STICK else flu(n)
if __name__=='__main__':
    rivers(); _geo(); print('miss',miss().shape); import colour
    for n in ('s1_us1783','s1_louis','s1_basin'):
        for p in PLATES: colour._pack(n,p)
    c=np.full((1080,1920,3),(120,150,130),np.uint8); x=y=0
    for n in [*STICK,'Ox','Horse','Luggage','Light bulb','Four leaf clover','Red heart','Locomotive','Evergreen tree','Deciduous tree']:
        im=st(n); s=min(300/im.shape[0],310/im.shape[1])
        if x+320>1920: x=0; y+=310
        sprite(c,im,x+160,y+155,im.shape[0]*s); x+=320
    cv2.imwrite(ROOT+'/work/s1_art.jpg',c)
    q=np.dstack([shapes.mask('full',n) for n in ('s1_basin','s1_us1783','s1_louis')]).copy(); 
    for p,d,r in rivers()[0]: u,v=w2plate('full',p[:,0],p[:,1]); cv2.polylines(q,[np.stack([u,v],1).astype(np.int32)],False,(255,255,255),int(12-r))
    u,v=w2plate('full',*rivers()[1].T); cv2.polylines(q,[np.stack([u,v],1).astype(np.int32)],False,(0,0,255),12); cv2.imwrite(ROOT+'/work/s1_geo.jpg',cv2.resize(q[2400:5000,2000:6200],None,fx=.35,fy=.35,interpolation=cv2.INTER_AREA))
