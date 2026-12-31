"""Section s2: geometry (Shield, its rock texture, lakes, rivers) and stickers. python3 art_s2.py builds everything."""
import numpy as np,cv2,os,json
from functools import lru_cache
from artkit import *
import core
from core import ll2w,ROOT,PLATES
CA=ROOT+'/work/cache/s2_'; AS=ROOT+'/assets/s2_'; FL='/home/claude/microsoft/fluentui-emoji/assets/'
# ------------------------------------------------------------------ geometry
SHIELD=[(-121,67.5),(-118.5,65),(-115.5,63),(-113.5,61.5),(-111.2,59.8),(-110,58.2),(-107,56),(-103.5,54.9),(-100,54.2),(-98,52.6),(-96.6,50.8),(-95.6,49.2),(-93.5,48.65),(-91.5,48.1),(-89.6,48),(-88.4,48.75),(-86.5,48.72),(-85,47.9),(-84.6,46.5),(-83,46.15),(-81,45.95),(-80,45.1),(-79.2,44.75),(-77.5,44.5),(-76.3,44.35),(-76.0,45.3),(-75.3,45.65),(-73.9,45.95),(-72.6,46.6),(-71,47.1),(-69.6,48.0),(-67.5,49.3),(-65.5,50.25),(-60,50.15),(-57,51.4),(-55.2,52.5),(-57,55),(-61,57.4),(-63.8,60.6),(-66,59),(-69.5,59.5),(-69.5,61.2),(-73,62.4),(-78.3,62.8),(-78.8,58.8),(-76.8,57),(-76.8,55.8),(-79.9,54.6),(-79.2,51.6),(-80,50.2),(-83,49.9),(-86.5,51.3),(-89.5,53.2),(-92.6,55.4),(-94.5,58.4),(-95.2,61),(-92,63),(-86.5,66),(-85.5,69.5),(-92,70.5),(-96,70),(-97,68.2),(-108,68),(-114,68.4)]
BAFFIN=[(-79,73.5),(-73,71.8),(-67,69.6),(-61,66.8),(-63.5,64.6),(-66,62),(-71,62.8),(-77.5,64.3),(-74,66.5),(-74,69.5),(-80,70.2),(-88,73.2)]
def dens(p,n=14):
    p=np.array(p+[p[0]],float); q=[p[i]+(p[i+1]-p[i])*u for i in range(len(p)-1) for u in np.linspace(0,1,n,endpoint=False)]; q=np.array(q); return np.stack(ll2w(q[:,0],q[:,1]),1)
def _geo():
    f=CA+'geo.npz'
    if not os.path.exists(f):
        import shapely as S; from shapely.geometry import Polygon; from shapely.ops import unary_union; from shapes import poly
        r=np.random.default_rng(3); ar=lambda q:.5*np.sum(q[:,0]*np.roll(q[:,1],-1)-np.roll(q[:,0],-1)*q[:,1])
        land=unary_union([S.make_valid(Polygon(q)) for q in poly('land',3.,1500,holes=False) if ar(q)>0]); L=[]
        for P in (SHIELD,BAFFIN):
            q=dens(P); n=len(q); w=np.convolve(np.tile(r.normal(size=n),3),np.hanning(9)/4,'same')[n:2*n]; d=np.roll(q,-2,0)-np.roll(q,2,0); d/=np.hypot(*d.T)[:,None]+1e-9; q=q+np.stack([d[:,1],-d[:,0]],1)*w[:,None]*11
            L.append(S.make_valid(Polygon(q)))
        sh=unary_union(L).intersection(land).buffer(0); ps=[p for p in S.get_parts(sh) if p.geom_type=='Polygon' and p.area>9000]
        out=[np.array(S.simplify(p,1.5).exterior.coords)[:-1] for p in ps]; out=[q if ar(q)>0 else q[::-1] for q in out]
        sh=unary_union([Polygon(q) for q in out]); inner=sh.buffer(-32); lk=[]
        for ftr in json.load(open(ROOT+'/data/ne_10m_lakes.json'))['features']:
            g=ftr['geometry']
            for c in (g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]):
                a=np.array(c[0])[:,:2]
                if not(-125<a[0,0]<-52 and 43<a[0,1]<75): continue
                q=np.stack(ll2w(a[:,0],a[:,1]),1); p=S.simplify(S.make_valid(Polygon(q)),1.2)
                if p.geom_type=='Polygon' and 350<p.area<60000 and sh.buffer(-8).contains(p): lk.append(np.array(p.exterior.coords)[:-1])
        bx=sh.bounds; T=S.STRtree([Polygon(q) for q in lk]); C=[]
        while len(C)<330:
            c=np.array([r.uniform(bx[0],bx[2]),r.uniform(bx[1],bx[3])]); R=11+26*r.random()**2.2
            if not inner.contains(S.Point(c)) or any(np.hypot(*(c-d[0]))<R+d[1]+14 for d in C): continue
            if len(T.query(S.Point(c).buffer(R+12),predicate='intersects')): continue
            C.append((c,R)); th=np.linspace(0,2*np.pi,26,endpoint=False); rr=1+.30*np.sin(2*th+r.uniform(0,6))+.18*np.sin(3*th+r.uniform(0,6))+.12*np.sin(5*th+r.uniform(0,6)); x,y=np.cos(th)*rr*R*1.35,np.sin(th)*rr*R*.62; an=np.radians(-50+r.normal()*16); lk.append(np.stack([c[0]+x*np.cos(an)-y*np.sin(an),c[1]+x*np.sin(an)+y*np.cos(an)],1))
        pk=lambda a:dict(p=np.concatenate(a),i=np.cumsum([len(q) for q in a])[:-1]); a,b=pk(out),pk(lk); np.savez(f,sp=a['p'],si=a['i'],lp=b['p'],li=b['i']); print('shield km2',sh.area,len(lk))
    z=np.load(f); return np.split(z['sp'],z['si']),np.split(z['lp'],z['li'])
@lru_cache(1)
def geo(): return _geo()
def ring_entry(rs):
    """same tuple as clay._rings returns, for any list of outer rings"""
    n=np.cumsum([0]+[len(r) for r in rs]); p=np.concatenate(rs).astype(float); nx=np.arange(len(p))+1; nx[n[1:]-1]=n[:-1]; N=[]
    for r in rs: m=min(3,(len(r)-1)//2) or 1; d=np.roll(r,-m,0)-np.roll(r,m,0); d=d/(np.hypot(*d.T)[:,None]+1e-9); N.append(np.stack([d[:,1],-d[:,0]],1))
    return p,n,nx.astype(np.int64),np.concatenate(N)
TX=(-1500,-2700,2700,900,1.0)  # rock texture rectangle, km/px
def rock_tex():
    """bare grey rock: real relief light + fractal cracks + ice scratches"""
    f=CA+'rock.npy'
    if not os.path.exists(f):
        from sun import shade; x0,y0,x1,y1,k=TX; w,h=int((x1-x0)/k),int((y1-y0)/k); X0,Y0,_,_,K=PLATES['full']; sh=np.asarray(shade('full'))[int((y0-Y0)/K):int((y1-Y0)/K)+2,int((x0-X0)/K):int((x1-X0)/K)+2]; sh=cv2.resize(sh.astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)/128.
        r=np.random.default_rng(8); fb=lambda s,sx=1.:cv2.resize(r.normal(size=(int(h/s)+3,int(w/s/sx)+3)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
        yy,xx=np.mgrid[0:h,0:w].astype(np.float32); wx=xx+7*fb(60)+4*fb(22); wy=yy+7*fb(60)+4*fb(22)
        S=260; pts=np.stack([r.uniform(0,w,2600),r.uniform(0,h,2600)],1); im=np.full((h,w),255,np.uint8); im[pts[:,1].astype(int),pts[:,0].astype(int)]=0; _,lb=cv2.distanceTransformWithLabels(im,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
        lb=cv2.remap(lb.astype(np.float32),wx,wy,cv2.INTER_NEAREST,borderMode=cv2.BORDER_REFLECT); e=((np.abs(np.diff(lb,axis=1,append=lb[:,-1:]))>.5)|(np.abs(np.diff(lb,axis=0,append=lb[-1:]))>.5)).astype(np.float32); tone=(np.sin(lb*12.9898)*43758.5453)%1
        cr=cv2.GaussianBlur(e,(0,0),1.1); hl=np.roll(cr,(2,2),(0,1)); a=np.radians(-52); u=(xx*np.cos(a)+yy*np.sin(a)); v=(-xx*np.sin(a)+yy*np.cos(a)); st=cv2.remap(r.normal(size=(1200,1200)).astype(np.float32),((u/85)%1199).astype(np.float32),((v/2.6)%1199).astype(np.float32),cv2.INTER_LINEAR)
        L=126*np.clip(sh,.45,1.7)**1.25*(1+.30*(tone-.5)+.05*fb(9)+.045*fb(3)+.05*st+.06*fb(120)); L=L*(1-1.05*np.clip(cr*1.3,0,.8))+30*hl; w_=np.clip(fb(150)*.35+.5,0,1)[...,None]
        C=L[...,None]*(np.array([1.03,.99,.97],np.float32)*(1-w_)+np.array([.96,.98,1.02],np.float32)*w_); np.save(f,np.clip(C,0,255).astype(np.uint8))
    return np.load(f,mmap_mode='r')
def rivers():
    """dict name -> Nx2 km, downstream"""
    f=CA+'riv.npz'
    if not os.path.exists(f):
        from shapely.geometry import shape; from shapely.ops import linemerge; from collections import defaultdict; import shapely as S
        D=defaultdict(list); W_=('Nelson','Churchill','Saskatchewan','North Saskatchewan','South Saskatchewan','Albany','Severn','Moose','Red','Mississippi','Ohio','Missouri','Hayes','Eastmain','La Grande','Winnipeg','Kazan','Thelon','Assiniboine')
        for g in json.load(open(ROOT+'/data/ne_10m_rivers_lake_centerlines.json'))['features']:
            n=g['properties'].get('name')
            if n in W_ and g['geometry']: s=shape(g['geometry']); b=s.bounds; (D[n].append(s) if -125<b[0]<-60 and 28<b[1]<68 else None)
        o={}
        for n,l in D.items():
            ls=[p for q in l for p in S.get_parts(q)]; m=linemerge(ls); ps=sorted(S.get_parts(m),key=lambda p:-p.length) if m.geom_type!='LineString' else [m]
            for i,p in enumerate(ps[:4]):
                c=np.array(p.coords)[:,:2]; q=np.stack(ll2w(c[:,0],c[:,1]),1); o[f'{n}_{i}']=q; print(n,i,len(q),round(p.length,1),c[0].round(1),c[-1].round(1))
        np.savez(f,**o)
    z=np.load(f); return {k:z[k] for k in z.files}
# ------------------------------------------------------------------ stickers
def _c(name,mk):
    f=f'{AS}{name}.png'
    if not os.path.exists(f): cv2.imwrite(f,mk())
    return cv2.imread(f,-1)
@lru_cache(60)
def icon(n):
    """Fluent 3D icon as a die-cut sticker"""
    k=n.lower().replace(' ','_')
    return _c('i_'+k,lambda:finish(cv2.resize(cv2.imread(f'{FL}{n}/3D/{k}_3d.png',-1),(420,420),interpolation=cv2.INTER_CUBIC),outline=15))
D=dict; INK='#2b2230'
def _rockman():
    g,u=grad([(0,'#c3c1c6'),(.5,'#8f8c96'),(1,'#5a5664')]); o=[(L('M560,300 L598,560',INK,26)+L('M560,300 L598,560','#9a6a3a',16)+L('M566,302 q-34,-52 -64,-8',INK,26)+L('M566,302 q-34,-52 -64,-8','#9a6a3a',16),D(bevel=5))]
    o.append((g+P('M70,560 L50,400 L96,250 L190,150 L300,96 L420,130 L510,236 L548,390 L532,560 Q300,600 70,560Z',u,INK,7),D(bevel=34,k=.55)))
    o.append((P('M96,250 L190,150 L300,96 L330,170 L240,220 L180,300Z','#d9d8dd')+L('M420,130 L400,210 L440,270 M50,400 L130,420 L150,500 M548,390 L470,420 L460,520 M300,96 L330,170',INK,5,'opacity=".55"'),D(bevel=0,sh=0)))
    o.append((P('M180,150 q30,-50 110,-52 q80,-4 120,34 q-30,18 -60,2 q-40,30 -80,6 q-40,30 -90,10Z','#6f9a4a','#33502a',4),D(bevel=8)))
    ey=lambda x:E(x,330,50,50,'#fff',INK,5)+E(x,322,50,34,'#8f8c96')+E(x+4,346,16,17,INK)+E(x+9,340,5,5,'#fff')+L(f'M{x-50},332 Q{x},318 {x+50},332',INK,6)+E(x,332,62,62,'none','#d9a93c',9)
    o.append((ey(236)+ey(376)+L('M298,330 q8,-10 16,0','#d9a93c',9),D(bevel=4,k=.25)))
    o.append((P('M160,262 q60,-46 116,-6 q-50,-4 -108,24Z','#f4f1ea',INK,4)+P('M336,256 q60,-40 116,6 l-8,18 q-56,-28 -108,-24Z','#f4f1ea',INK,4)+E(306,392,30,24,'#a5a2ac',INK,5)+P('M306,418 q-60,-24 -116,8 q-30,22 -50,6 q14,60 84,54 q50,-2 82,-34 q32,32 82,34 q70,6 84,-54 q-20,16 -50,-6 q-56,-32 -116,-8Z','#f7f4ee',INK,5),D(bevel=12,k=.35)))
    return finish(paint(o,640,620,1),outline=10)
def _soil():
    g,u=grad([(0,'#5d5a66'),(.3,'#a7a4ae'),(.7,'#86838e'),(1,'#4a4652')],0,0,1,0); s,v=grad([(0,'#4a2c16'),(.35,'#8a5a30'),(1,'#3a2110')],0,0,1,0); o=[]
    o.append((g+P('M60,150 V620 q0,60 170,60 q170,0 170,-60 V150Z',u,INK,7),D(bevel=16,k=.4)))
    o.append((L('M90,300 l60,40 l30,90 l70,30 M370,260 l-50,60 l20,80 l-60,70 M120,560 l70,-30 l50,60 M330,560 l40,30',INK,6,'opacity=".6"')+L('M94,303 l60,40 l30,90 l70,30 M374,263 l-50,60','#d6d4da',3,'opacity=".6"'),D(bevel=0,sh=0)))
    o.append((s+P('M60,140 V166 q0,60 170,60 q170,0 170,-60 V140Z',v,INK,5),D(bevel=5)))
    o.append((E(230,140,170,58,'#76a54a','#33502a',6)+''.join(L(f'M{x},{y} q-6,-24 -12,-30 M{x},{y} q2,-24 8,-34 M{x},{y} q8,-14 20,-20','#4f7d2e',6) for x,y in((130,140),(200,160),(290,150),(330,128),(250,118))),D(bevel=8)))
    return finish(paint(o,460,700,1),outline=10)
def _plough(part):
    w,wd='#a86c36','#5a3418'; o=[]
    if part=='body': o=[(L('M40,120 L250,330 L560,330',wd,34)+L('M40,120 L250,330 L560,330',w,22)+L('M110,90 L290,330',wd,30)+L('M110,90 L290,330',w,19),D(bevel=8)),(E(520,350,54,54,'none',INK,20)+E(520,350,54,54,'none','#8d8a96',10)+L('M520,300 V400 M470,350 H570',INK,10),D(bevel=6)),(P('M250,340 L330,340 L322,372 L300,362 L286,384 L270,362Z','#9aa2b4',INK,6),D(bevel=8,k=.5))]
    else: o=[(P('M60,40 L82,62 L98,40 L118,54 L132,38 L200,46 Q180,150 60,170 Q40,150 60,40Z','#b9c2d2',INK,7),D(bevel=14,k=.6))]
    return finish(paint(o,640,440,1) if part=='body' else paint(o,240,210,1),outline=9)
def _wagon(band):
    o=[]; cv,cu=grad([(0,'#fffaf0'),(.6,'#efe2c8'),(1,'#c2a67c')]); wd,wu=grad([(0,'#c08048'),(1,'#7a4722')])
    o.append((cv+P('M96,300 Q60,150 118,86 Q290,20 470,86 Q530,150 492,300Z',cu,INK,7),D(bevel=22,k=.4)))
    o.append((L('M196,296 Q172,150 206,62 M296,296 V46 M392,296 Q416,150 384,62','#b89a6c',7)+P('M84,232 Q296,196 504,232 L500,268 Q296,232 88,268Z',band),D(bevel=4,k=.2)))
    o.append((wd+P('M60,290 H530 L510,390 H84Z',wu,INK,7)+L('M72,322 H522 M78,356 H516',INK,4,'opacity=".5"')+P('M530,300 l70,-12 v16 l-66,14Z','#7a4722',INK,4),D(bevel=9)))
    return finish(paint(o,640,440,1),outline=9)
def _wheel():
    sp=''.join(L(f'M100,100 L{100+72*np.cos(a):.1f},{100+72*np.sin(a):.1f}',INK,15)+L(f'M100,100 L{100+72*np.cos(a):.1f},{100+72*np.sin(a):.1f}','#c98a4c',8) for a in np.arange(8)*np.pi/4)
    return finish(paint([(sp+E(100,100,78,78,'none',INK,26)+E(100,100,78,78,'none','#a5672f',16)+E(100,100,17,17,'#e0b070',INK,6),D(bevel=7))],200,200,1.2),outline=5)
def T_(s,x,y,sz,fill,ex=''): return f'<text x="{x}" y="{y}" font-family="Anton,Impact,DejaVu Sans" font-weight="900" font-size="{sz}" text-anchor="middle" fill="{fill}" {ex}>{s}</text>'
def _txt(im,s,cx,cy,size,col,fn='anton'):
    import people as pp; m=pp._mask(s,fn,size/.72); ys,xs=np.where(m>20); m=m[ys.min():ys.max()+1,xs.min():xs.max()+1]; h,w=m.shape; y,x=int(cy-h/2),int(cx-w/2); a=m[...,None]/255.; d=im[y:y+h,x:x+w]; d[...,:3]=(d[...,:3]*(1-a)+hx(col)[::-1]*a).astype(np.uint8); return im
def _sign(s1,s2,c0,c1,w,h):
    g,u=grad([(0,c0),(1,c1)]); po,pu=grad([(0,'#d9dce6'),(.4,'#aeb3c2'),(1,'#6d7284')],0,0,1,0); o=[(po+P(f'M{w/2-14},{h-20} h28 v210 h-28Z',pu,INK,6),D(bevel=6)),(g+f'<rect x="20" y="20" width="{w-40}" height="{h-40}" rx="34" fill="{u}" stroke="{INK}" stroke-width="6"/><rect x="38" y="38" width="{w-76}" height="{h-76}" rx="22" fill="none" stroke="#fff" stroke-width="9"/>',D(bevel=12,k=.25))]
    im=paint(o,w,h+200,1)
    if s2: _txt(im,s1,w/2,h*.34,h*.25,'#ffffff'); _txt(im,s2,w/2,h*.67,h*.25,'#ffffff')
    else: _txt(im,s1,w/2,h*.5,h*.42,'#ffffff')
    return finish(im,outline=10)
def _crate():
    o=[]; g,u=grad([(0,'#dba868'),(1,'#a06a34')]); d,v=grad([(0,'#b67c40'),(1,'#6f431e')])
    o.append((g+P('M60,170 L330,170 V500 H60Z',u,INK,8)+d+P('M330,170 L450,110 V430 L330,500Z',v,INK,8)+P('M60,170 L180,110 H450 L330,170Z','#efc68c',INK,8),D(bevel=10)))
    pl='#c48d4e'; o.append((P('M60,170 h270 v46 h-270Z M60,454 h270 v46 h-270Z M60,170 h46 v330 h-46Z M284,170 h46 v330 h-46Z',pl,INK,5)+L('M106,280 H284 M106,340 H284 M106,400 H284','#7a4c22',4,'opacity=".6"'),D(bevel=7)))
    im=paint(o,520,540,1); _txt(im,'?',196,336,170,'#5a2c10','fun'); _txt(im,'?',192,330,170,'#ffd93b','fun'); return finish(im,outline=11)
def _ellis():
    br,bu=grad([(0,'#c8603f'),(1,'#8a3423')]); st='#f0e3c6'; cp,cu=grad([(0,'#9fd6bd'),(1,'#4d8f7a')]); rf='#5a4b52'; o=[]
    rk,ru=grad([(0,'#a7b06e'),(.3,'#8f8a72'),(1,'#5a5348')]); o.append((rk+P('M30,520 q20,-50 130,-54 H840 q110,4 130,54 q-30,62 -170,60 q-330,30 -640,0 q-110,-6 -130,-60Z',ru,INK,7)+L('M60,540 q440,60 880,0','#efe6d2',7,'opacity=".6"'),D(bevel=16)))
    o.append((br+P('M110,490 V330 H890 V490Z',bu,INK,6)+P('M100,334 L130,290 H870 L900,334Z',rf,INK,6)+f'<rect x="104" y="396" width="792" height="11" fill="{st}"/>'+''.join(f'<path d="M{x},486 v-40 a13,13 0 0 1 26,0 v40Z M{x},386 v-22 a13,13 0 0 1 26,0 v22Z" fill="#3a2a38" stroke="{st}" stroke-width="5"/>' for x in list(range(132,300,48))+list(range(700,870,48))),D(bevel=8)))
    o.append((br+P('M320,492 V236 H680 V492Z',bu,INK,6)+P('M306,240 Q500,170 694,240Z',rf,INK,6)+f'<rect x="312" y="262" width="376" height="12" fill="{st}"/>'+''.join(f'<path d="M{x},490 V350 a42,42 0 0 1 84,0 V490Z" fill="#ffd98a" stroke="{st}" stroke-width="11"/><path d="M{x+42},490 V310 M{x},380 h84 M{x},430 h84" stroke="#6b4a3a" stroke-width="6"/>' for x in(338,458,578)),D(bevel=9)))
    def tw(x): return br+P(f'M{x},300 V130 H{x+72} V300Z',bu,INK,6)+f'<rect x="{x-6}" y="122" width="84" height="16" fill="{st}" stroke="{INK}" stroke-width="4"/><rect x="{x+4}" y="196" width="64" height="9" fill="{st}"/><path d="M{x+22},188 v-26 a14,14 0 0 1 28,0 v26Z" fill="#3a2a38" stroke="{st}" stroke-width="5"/>'+P(f'M{x-4},122 Q{x-2},58 {x+36},50 Q{x+74},58 {x+76},122Z',cu,INK,6)+L(f'M{x+36},50 V10',INK,9)+E(x+36,14,8,8,'#ffd34d',INK,3)
    o.append((cp+tw(292)+tw(636),D(bevel=9)))
    im=paint(o,1000,620,1); return finish(im,outline=11)
def _steamer():
    h,hu=grad([(0,'#3b4a72'),(.6,'#22305a'),(1,'#8a2a22')]); o=[]
    o.append((''.join(P(f'M{x},150 L{x+6},50 h44 L{x+58},150Z','#d8452f',INK,6)+P(f'M{x+5},72 l2,-24 h44 l3,24Z','#23202c') for x in(210,310,410))+L('M110,200 V60 M590,200 V60',INK,9)+L('M110,64 L210,60 M590,64 L470,60',INK,3),D(bevel=9)))
    o.append((P('M130,216 V160 H580 V216Z','#fdf6e6',INK,6)+P('M170,164 V134 H530 V164Z','#f3e4c4',INK,5)+''.join(E(x,190,10,10,'#3c5a86',INK,3) for x in range(160,570,40)),D(bevel=7)))
    o.append((h+P('M40,206 H680 L640,310 Q360,336 96,310Z',hu,INK,7)+L('M50,226 H672','#ffe7b0',7)+''.join(E(x,256,8,8,'#ffd98a',INK,3) for x in range(110,640,44)),D(bevel=16)))
    return finish(paint(o,720,340,1),outline=9)
def _mine():
    o=[]; g,u=grad([(0,'#a88c70'),(1,'#5b4636')])
    o.append((g+P('M30,470 L110,300 L210,240 L330,260 L430,350 L480,470 Q250,510 30,470Z',u,INK,7),D(bevel=26,k=.5)))
    b=lambda d:L(d,INK,26)+L(d,'#c58a4a',15); o.append((b('M170,330 L240,70')+b('M330,330 L262,70')+b('M196,240 H306')+b('M212,170 H290')+b('M270,90 L430,300'),D(bevel=6)))
    o.append((E(250,72,44,44,'none',INK,17)+E(250,72,44,44,'none','#d9dce6',8)+L('M250,30 V114 M208,72 H292',INK,6)+E(250,72,9,9,'#ffd34d',INK,3),D(bevel=4)))
    o.append((P('M180,480 V380 q70,-66 140,0 V480Z','#1c1420','#c58a4a',16)+L('M206,478 L236,410 M294,478 L264,410','#8f95a8',7),D(bevel=5)))
    o.append((P('M196,470 l10,-46 h88 l10,46Z','#7c8296',INK,6)+P('M208,424 q16,-24 34,-12 q16,-22 32,0 q18,-6 20,12Z','#ffcf4a',INK,5),D(bevel=8)))
    return finish(paint(o,510,510,1),outline=9)
def _factory():
    o=[]; g,u=grad([(0,'#cf6a45'),(1,'#8f3a26')])
    o.append((''.join(P(f'M{x},290 L{x+9},{y} h42 L{x+60},290Z',c,INK,6)+P(f'M{x+4},{y+16} v-22 h52 v22Z','#ead9ba',INK,5) for x,y,c in((66,60,'#a94a32'),(146,96,'#b9573a'))),D(bevel=11)))
    o.append((g+P('M40,480 V290 L170,290 V230 L270,290 V230 L370,290 V230 L480,290 V480Z',u,INK,7),D(bevel=11)))
    o.append((''.join(f'<rect x="{x}" y="326" width="46" height="54" fill="#ffd98a" stroke="{INK}" stroke-width="5"/><path d="M{x+23},326 v54 M{x},353 h46" stroke="#8a5a3a" stroke-width="4"/>' for x in(70,144,298,372))+P('M212,480 V376 h66 V480Z','#4a2a30','#f0e3c6',8)+f'<rect x="40" y="404" width="160" height="9" fill="#f0e3c6"/><rect x="290" y="404" width="190" height="9" fill="#f0e3c6"/>',D(bevel=3)))
    return finish(paint(o,520,500,1),outline=9)
def _barn():
    o=[]; g,u=grad([(0,'#d8432f'),(1,'#96241a')])
    o.append((P('M350,440 V170 q40,-50 80,0 V440Z','#c9ced9',INK,6)+P('M346,174 q44,-76 88,0Z','#8c93a6',INK,6)+L('M350,240 h80 M350,310 h80 M350,380 h80',INK,3),D(bevel=14)))
    o.append((g+P('M50,440 V240 L100,150 L200,96 L300,150 L350,240 V440Z',u,INK,7),D(bevel=10)))
    o.append((L('M36,246 L92,142 L200,82 L308,142 L364,246','#3a2a38',26)+L('M36,246 L92,142 L200,82 L308,142 L364,246','#f4ead6',13)+P('M136,440 V300 H264 V440Z','#7a1a14','#f4ead6',11)+L('M136,300 L264,440 M264,300 L136,440','#f4ead6',10)+P('M170,240 V186 h60 V240Z','#3a1a18','#f4ead6',9),D(bevel=5)))
    return finish(paint(o,470,460,1),outline=9)
def _poster():
    import people as pp; from art_props import parchment_tex
    im=parchment_tex(560,700,12)
    im=im.copy(); H_,W_=im.shape[:2]; _txt(im,'WANTED',W_/2,110,96,'#8f1d14'); _txt(im,'PEOPLE',W_/2,H_-110,96,'#2b1a12')
    s=''.join(E(x,y,r,r,c,INK,6)+P(f'M{x-r*1.7},{y+r*4.6} q-4,{-r*3.2} {r*1.7},{-r*3.3} q{r*1.8},0 {r*1.7},{r*3.3}Z',c2,INK,6) for x,y,r,c,c2 in((130,120,34,'#e9b98e','#3f6fb0'),(330,120,34,'#c98f62','#3e8a55'),(230,130,42,'#f2cba4','#d2422c')))
    q=paint([(s,D(bevel=10))],460,350,1); from core import over; b=im[...,:3].copy(); over(b,q,W_/2-230,H_/2-165); im[...,:3]=b; return finish(im,outline=9)
def _tumble():
    r=np.random.default_rng(2); s=''
    for i in range(26): a=r.uniform(0,6.28); R=r.uniform(50,96); c=(120+r.normal()*16,120+r.normal()*16); s+=E(round(c[0]),round(c[1]),round(R),round(R*r.uniform(.45,.95)),'none',['#8a6230','#b98a4a','#d8b070'][i%3],6,round(np.degrees(a)))
    return finish(paint([(s,D(bevel=3,sh=.5))],260,260,1.2),outline=6)
def _wheat():
    s=''
    for x,l,b in((60,150,-26),(100,190,-8),(140,196,8),(182,156,28)):
        tx,ty=120+(x-120)*1.25+b*.6,250-l; s+=L(f'M120,262 Q{x},{250-l*.4} {tx},{ty}','#a87a22',9)
        for j in range(5):
            y=ty+j*17; xx=tx-(tx-120)*.05*j; s+=E(round(xx-9),round(y),8,14,'#ffd24a','#a8741a',3,-28)+E(round(xx+9),round(y),8,14,'#f2b52c','#a8741a',3,28)
        s+=E(round(tx),round(ty-14),8,15,'#ffe07a','#a8741a',3)
    return finish(paint([(s,D(bevel=4))],240,280,1),outline=6)
def _pawn(i):
    c=('#d2422c','#3f6fb0','#3e8a55','#e0a02c','#7d4a9a','#c96a3a')[i]; sk=('#f2cba4','#c98f62','#8a5a3c','#e9b98e','#f2cba4','#b57a4e')[i]
    s=P('M22,130 Q18,66 50,64 Q82,66 78,130Z',c,INK,5)+E(50,40,23,24,sk,INK,5)+P('M22,34 q28,-34 56,0 l8,4 h-72Z',('#3a2a20','#2b2230','#6a4a2a')[i%3],INK,4); return finish(paint([(s,D(bevel=9))],100,140,1),outline=5)
def _months(n):
    """12 tiles, the first n frozen (Nov..Jun)"""
    import people as pp; M='NDJFMAMJJASO'; w,h=120,150; C=np.zeros((h+60,12*w+60,4),np.uint8); s=''
    g,u=grad([(0,'#2a4684'),(1,'#0f1c40')]); s+=g+f'<rect x="4" y="4" width="{12*w+52}" height="{h+52}" rx="34" fill="{u}"/>'
    for i in range(12):
        a,b=('#f4fcff','#9fd4f4') if i<n else ('#ffcf5a','#e8892c'); g,u=grad([(0,a),(1,b)]); x=30+i*w; s+=g+f'<rect x="{x+6}" y="36" width="{w-12}" height="{h-12}" rx="18" fill="{u}" stroke="#0a1430" stroke-width="4"/>'
        if i<n: s+=P(f'M{x+10},{h+20} l10,24 l10,-20 l12,34 l12,-32 l12,22 l10,-28Z','#dff4ff','#7fb8dc',2)
    im=paint([(s,D(bevel=7,k=.25))],12*w+60,h+60,1)
    for i in range(12): _txt(im,M[i],30+i*w+w/2,30+h/2,64,'#1b4a80' if i<n else '#5a2408','mont')
    return finish(im,outline=8)
MK=dict(rockman=_rockman,soil=_soil,plough=lambda:_plough('body'),blade=lambda:_plough('b'),wagon_us=lambda:_wagon('#f0b01e'),wagon_ca=lambda:_wagon('#d2322a'),wheel=_wheel,wrong=lambda:_sign('WRONG','WAY','#e8392a','#a8150f',420,330),highway=lambda:_sign('HIGHWAY','','#1f9a5a','#0c5a34',560,230),crate=_crate,ellis=_ellis,steamer=_steamer,mine=_mine,factory=_factory,barn=_barn,poster=_poster,tumble=_tumble,wheat=_wheat,**{f'pawn{i}':(lambda i=i:_pawn(i)) for i in range(6)},**{f'months{n}':(lambda n=n:_months(n)) for n in range(9)})
@lru_cache(80)
def st(n): return _c(n,MK[n])
if __name__=='__main__':
    geo(); rivers(); rock_tex(); Q=[]
    for n in list(MK)[:19]+['pawn0','pawn2','months5']:
        im=st(n); c=np.full((300,480,3),(120,160,140),np.uint8); core.sprite(c,im,240,150,min(280,460*im.shape[0]/im.shape[1])); cv2.putText(c,n,(4,16),0,.5,(0,0,0),1); Q.append(c)
    Q+=[np.zeros_like(Q[0])]*(-len(Q)%5); cv2.imwrite(ROOT+'/work/s2_art.jpg',np.vstack([np.hstack(Q[i:i+5]) for i in range(0,len(Q),5)]))
