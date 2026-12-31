"""Section 4 stickers. Everything cached in assets/s4_*. python3 src/art_s4.py builds all + work/s4_art.jpg"""
import numpy as np,cv2,os,sys,re
from functools import lru_cache
from core import ROOT,ll2w,sprite,PLATES,plate_size
from artkit import *
import people as pp
AS=ROOT+'/assets/'; C=ROOT+'/work/cache/'; FL='/home/claude/microsoft/fluentui-emoji/assets/'
def save(fn,im): t=fn+f'.{os.getpid()}.png'; cv2.imwrite(t,im,[1,4] if 0 else [cv2.IMWRITE_PNG_COMPRESSION,3]); os.replace(t,fn)
def cached(n,make):
    f=f'{AS}s4_{n}.png'
    if not os.path.exists(f): save(f,make())
    return cv2.imread(f,-1)
G=lambda d,w,h,o=None,sc=2,**k:finish(paint(d,w,h,sc,**k),outline=o)
W_='#7a4524'; IR='#2c2f3a'; BR='#e2b13c'
# ------------------------------------------------------------ soldiers: the film's walk cycle in other uniforms
def kepi(c,band,badge):
    def f(x,y,s=1,flip=1,**k):
        t=f'<g transform="translate({x} {y}) scale({s*flip} {s})">'; g,u=grad([(0,lt(c,.25)),(.5,c),(1,dk(c,.35))],0,0,1,.3)
        return [(t+g+P('M-31,2 L-27,-30 Q-4,-42 16,-47 Q38,-50 41,-40 L31,-1 Q0,9 -31,2Z',u,dk(c,.7),2.4)+P('M-31,2 L-30,-10 Q2,-4 33,-13 L31,-1 Q0,9 -31,2Z',band,dk(c,.7),1.6)+E(9,-42,29,7.5,lt(c,.12),dk(c,.7),2,-9)+'</g>',dict(bevel=8,k=.45)),
                (t+P('M4,3 Q30,-4 49,10 Q36,14 18,12 Q8,9 4,3Z','#1a1518','#08080c',2)+L('M10,4 Q30,1 43,8','#8d92a5',2)+E(12,-23,7,7,badge,'#6b4a10',1.6)+'</g>',dict(bevel=4,k=.6))]
    return f
UNI=dict(union=(dict(BL='#30488c',far='#22346a',leg='#86aede',leg2='#6488b8',red='#e2b13c',cuff='#22346a',belt='#33251f',pack='#6a6f7a',pack2='#858b98'),kepi('#30488c','#22346a',BR)),
         fenian=(dict(BL='#2f9a4c',far='#1f6f35',leg='#c9b48e',leg2='#a08d6c',red='#f0c040',cuff='#1f6f35',belt='#6b4222',pack='#7a5a38',pack2='#94704a'),kepi('#2f9a4c','#1f6f35','#f6d358')))
@lru_cache(4)
def _uni(kind):
    c,hat=UNI[kind]; s=open(ROOT+'/src/art_soldiers.py').read()
    a,b=s.split('def us_soldier(phi):'); b,_=b.split('# ---------- redcoat')
    for x,y in (("'#2f55b0'",'BL'),("'#223f86'",'far'),("'#efe9dc'",'leg'),("'#bfb6aa'",'leg2'),("'#c8402c'",'red'),("'#b83324'",'cuff'),("'#f7f3e6'",'belt'),("'#3c4a72'",'pack'),("'#4b5c8c'",'pack2')): b=b.replace(x,f"'{c[y]}'")
    ns={}; exec(a+'def us_soldier(phi):'+b,ns); ns['shako']=hat; return ns['us_soldier']
NF_=24
@lru_cache(4)
def bank(kind):
    f=f'{AS}s4_{kind}.npz'
    if not os.path.exists(f):
        fr=[finish(paint(_uni(kind)(2*np.pi*i/NF_),300,498,.8),outline=6) for i in range(NF_)]; t=f[:-4]+f'.{os.getpid()}.npz'; np.savez(t,a=np.stack(fr)); os.replace(t,f)
    return np.load(f)['a']
_sc={}
def man(kind,i,h):
    """pre-scaled frame, h = body height px (quantised)"""
    q=int(round(np.log(max(12,h))/.045)); k=(kind,i%NF_,q)
    if k not in _sc:
        im=bank(kind)[i%NF_]; hh=np.exp(q*.045)/.82; s=hh/im.shape[0]*1.0; p=im.astype(np.float32); p[...,:3]*=p[...,3:]/255; p=cv2.resize(p,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); a=np.maximum(p[...,3:],1e-3)/255; p[...,:3]=np.where(p[...,3:]>.5,p[...,:3]/a,0); _sc[k]=np.clip(p,0,255).astype(np.uint8)
        if len(_sc)>1500: _sc.clear()
        return man(kind,i,h) if not _sc else _sc[k]
    return _sc[k]
def draw_man(f,kind,x,y,h,t,ph=0.,hz=1.,flip=False,rot=0.,a=1.):
    im=bank(kind)[int((t*hz+ph)*NF_)%NF_]; sprite(f,im,x,y,h/.82,rot=rot,flip=flip,anchor=(.5,.955),a=a)
# ------------------------------------------------------------ boats
def _boat(i):
    w,h=760,470; A_=np.zeros((h,w,4),np.float32); ph=2*np.pi*i/12
    raw=paint(_uni('fenian')(.6),300,498,.8); raw=raw[:int(raw.shape[0]*.60)].copy(); hh=raw.shape[0]
    # green banner with a golden harp
    s=L('M640,330 L648,40',W_,9)+P(f'M646,46 Q690,{40+14*np.sin(ph):.0f} 742,{54+10*np.sin(ph+1):.0f} L738,150 Q692,{140+14*np.sin(ph+1):.0f} 645,150Z','#2f9a4c','#0d3a1a',3); pp.sprite4(A_,paint([(s,dict(bevel=6)),(f'<g transform="translate(668 62) scale(.15)">{harp_svg()}</g>',{})],w,h,1),w/2,h/2)
    for k,x in enumerate((215,365,515)): lean=9*np.sin(ph+.3*k); pp.sprite4(A_,raw,x+lean*1.2,216+(k%2)*8,lean-4,1.)
    pl=''.join(L(f'M{70+j*4},{318+j*32} Q380,{352+j*30} {690-j*6},{312+j*32}','#4e2a12',3.4) for j in range(3)); g,u=grad([(0,'#c98a4a'),(.5,'#96592a'),(1,'#5c3214')])
    hull=g+P('M34,276 Q380,336 726,268 Q716,372 640,410 L140,414 Q52,380 34,276Z',u,'#34180a',5)+pl+L('M34,280 Q380,340 726,272','#f0c44c',9)+L('M34,280 Q380,340 726,272','#7a4d0c',2)
    pp.sprite4(A_,paint([(hull,dict(bevel=16,k=.4))],w,h,1),w/2,h/2)
    for x in (290,470):
        a=np.radians(118+30*np.cos(ph)); y=318+0; ln=150; ex,ey=x+ln*np.cos(a),y+ln*np.sin(a)*(.62+.16*np.sin(ph)); s=cyl((x+34*-np.cos(a),y-26),(ex,ey),6,6,'#d9a566')+E(ex,ey,24,11,'#d9a566','#5a3012',3,np.degrees(np.arctan2(ey-y,ex-x))); pp.sprite4(A_,paint([(s,dict(bevel=4))],w,h,1),w/2,h/2)
    a=A_[...,3:]; return finish(np.dstack([np.clip(A_[...,:3]/np.maximum(a,1)*255,0,255),a]).astype(np.uint8),outline=7)
def boat(i): return _im(f'boat{i%12}',lambda:_boat(i%12))
@lru_cache(160)
def _im(n,mk): return cached(n,mk)
def harp_svg():
    g,u=grad([(0,'#fff0a8'),(.45,'#f2bf3a'),(1,'#a8690f')],0,0,1,.6)
    st=''.join(L(f'M{118+i*30},{92+18*np.sin(i*.9):.0f} L{118+i*30},{430-i*34}','#fff6d0',4)+L(f'M{120+i*30},{92+18*np.sin(i*.9):.0f} L{120+i*30},{430-i*34}','#a8690f',1.4) for i in range(8))
    return g+st+P('M70,96 Q60,60 96,52 Q150,40 200,82 Q262,128 330,76 Q372,46 398,84 Q408,112 382,122 Q400,96 372,98 Q350,104 338,122 Q268,176 196,128 Q144,92 104,104Z',u,'#6b4008',6)+P('M66,90 L108,98 L118,470 L70,488Z',u,'#6b4008',6)+P('M364,110 L398,118 Q380,330 110,492 L74,486 L82,452 Q330,310 364,110Z',u,'#6b4008',6)+E(84,74,26,26,u,'#6b4008',6)+E(84,74,10,10,'#fff0a8')
# ------------------------------------------------------------ props
def put_text(im,s,fn,size,x,y,col='#ffffff',rot=0.,sp=0):
    m=pp._mask(s,fn,size,sp=sp,pad=4); q=np.zeros((*m.shape,4),np.uint8); q[...,:3]=[int(v) for v in hx(col)[::-1]]; q[...,3]=m
    C_=im.astype(np.float32); C_[...,:3]*=C_[...,3:]/255; pp.sprite4(C_,q,x,y,rot); a=C_[...,3:]; return np.dstack([np.clip(C_[...,:3]/np.maximum(a,1)*255,0,255),a]).astype(np.uint8)
def _sold():
    g,u=grad([(0,'#ff6a4a'),(.5,'#e02a1c'),(1,'#98130d')]); s=g+P('M20,120 L110,26 Q120,18 134,18 L590,18 Q612,18 612,40 L612,204 Q612,226 590,226 L134,226 Q120,226 110,216Z',u,'#5a0a06',5)+P('M52,122 L122,50 L584,50 L584,196 L122,196Z','none','#ffd7a0',4,'stroke-dasharray="14 9"')
    im=paint([(L('M88,120 Q-10,60 60,8','#e9d9a8',7),dict(bevel=3)),(s,dict(bevel=12)),(E(92,122,17,17,'#3a0806','#ffd7a0',7),dict(bevel=3))],640,244,1.6); return finish(put_text(im,'SOLD','fun',240,590,206,'#ffffff'),outline=9)
def _jaw():
    n=9; w=900; tw=(w-80)/n; T=''.join(f'L{40+tw*(i+.5):.0f},232 L{40+tw*(i+1):.0f},186 ' for i in range(n)); g,u=grad([(0,'#eef3f8'),(.35,'#a5b1c0'),(1,'#4d5868')]); gy,uy=grad([(0,'#ffe070'),(1,'#e09a10')])
    return G([(cyl((450,-10),(450,80),46,46,'#8b97a6')+''.join(L(f'M404,{y} L496,{y+12}','#4d5868',6) for y in range(4,70,18)),dict(bevel=8)),(g+P('M40,70 Q40,54 58,54 L842,54 Q860,54 860,70 L860,186 '+''.join(f'L{860-tw*(i+.5):.0f},236 L{860-tw*(i+1):.0f},186 ' for i in range(n))+'Z',u,'#252c38',6),dict(bevel=14,k=.5)),(gy+P('M80,80 H820 V160 H80Z',uy,'#7a4d0c',4)+''.join(P(f'M{100+i*62},156 l34,-72 h26 l-34,72Z','#23262f') for i in range(12)),dict(bevel=5)),(''.join(E(x,120,11,11,'#dfe6ee','#252c38',3) for x in(62,838)),dict(bevel=5))],w,250,9,1.3)
def _loco(i):
    """steam locomotive + tender, side view, facing LEFT. 1000x430, rails at y=404"""
    ph=2*np.pi*i/12; Y=404; g,u=grad([(0,'#7d8496'),(.25,'#474d5c'),(.6,'#23262f'),(1,'#101218')]); gr,ur=grad([(0,'#ff7a58'),(.4,'#d92a1c'),(1,'#7e0f0a')]); gb,ub=grad([(0,'#fff0a8'),(.5,'#e8b236'),(1,'#93600e')])
    def wheel(x,r,c='#c8281c',sp=10,cr=0):
        s=E(x,Y-r,r,r,'#1a1c22','#07080a',3)+E(x,Y-r,r-3,r-3,'#c9d1da','#454b57',2)+E(x,Y-r,r-8,r-8,'#2a1414')
        for k in range(sp): a=-ph+k*2*np.pi/sp; s+=L(f'M{x},{Y-r} L{x+(r-7)*np.cos(a):.1f},{Y-r+(r-7)*np.sin(a):.1f}',c,5 if r>40 else 3.4)
        return s+E(x,Y-r,r*.24,r*.24,ub,'#5a3a08',2)
    R=56; ws=[400,520]; pin=lambda x:(x+30*np.cos(-ph),Y-R+30*np.sin(-ph))
    a,b=pin(400),pin(520); cx=248+30*np.cos(-ph)
    rods=L(f'M{a[0]:.0f},{a[1]:.0f} L{b[0]:.0f},{b[1]:.0f}','#3a404c',16)+L(f'M{a[0]:.0f},{a[1]:.0f} L{b[0]:.0f},{b[1]:.0f}','#e6ecf2',10)+L(f'M{cx:.0f},{Y-R-2} L{a[0]:.0f},{a[1]:.0f}','#3a404c',14)+L(f'M{cx:.0f},{Y-R-2} L{a[0]:.0f},{a[1]:.0f}','#e6ecf2',8)+''.join(E(p[0],p[1],9,9,ub,'#5a3a08',2) for p in(a,b))
    Ls=[(P('M640,330 L1000,330 L1000,360 L640,360Z','#1b1d24','#07080a',3),dict(bevel=5)),
     (gr+P('M676,196 L984,196 L984,334 L676,334Z',ur,'#3a0805',4)+P('M694,214 H966 V318 H694Z','none','#f2c24c',5)+P('M690,196 Q700,160 740,172 Q770,140 810,166 Q850,142 890,168 Q940,150 972,196Z','#1c1a20','#000',3),dict(bevel=12)),
     (''.join(wheel(x,30,'#c8281c',8) for x in(724,796,884,952)),dict(bevel=4)),
     (''.join(wheel(x,30,'#c8281c',8) for x in(196,276)),dict(bevel=4)),
     (P('M150,312 L640,312 L640,346 L330,346 L320,330 L150,336Z','#a81c14','#3a0805',4),dict(bevel=6)),
     (g+P('M150,150 Q150,138 162,138 L480,138 L480,300 L162,300 Q150,300 150,288Z',u,'#07080a',4)+''.join(P(f'M{x},137 h13 v164 h-13Z',ub,'#5a3a08',2) for x in(206,300,394))+E(150,219,20,82,u,'#07080a',4)+E(147,219,12,58,'#2c3140','#7d8496',3),dict(bevel=26,k=.55)),
     (g+P('M196,140 L202,78 L176,30 Q214,14 252,30 L226,78 L232,140Z',u,'#07080a',4)+P('M172,30 Q214,12 256,30 L252,42 Q214,28 176,42Z',ub,'#5a3a08',2.5)+gb+P('M322,140 L322,112 Q322,86 346,84 Q370,86 370,112 L370,140Z',ub,'#5a3a08',3)+P('M428,140 V118 h26 v22Z M432,118 q9,-20 18,0Z',ub,'#5a3a08',3),dict(bevel=11,k=.55)),
     (P('M112,90 L156,90 L156,136 L112,136Z',ub,'#5a3a08',4)+E(110,113,9,20,'#fffbe0','#e8b236',3),dict(bevel=6)),
     (gr+P('M470,96 L634,96 L634,330 L470,330Z',ur,'#3a0805',4)+P('M452,92 Q552,62 652,92 L652,106 L452,106Z','#1c1e26','#000',3)+P('M494,122 L544,122 L544,196 L494,196Z M560,122 L612,122 L612,196 L560,196Z','#ffe9a8','#5a3a08',5)+P('M490,218 H614 V312 H490Z','none','#f2c24c',5),dict(bevel=10)),
     (P('M560,130 q24,-6 36,10 l4,56 h-40Z','#2c4d8a','#14213f',2)+E(576,146,17,19,'#e8b48c','#6b3a22',2)+P('M556,140 q18,-22 42,-4 l-2,6 l-38,2Z','#2a3350','#0c1020',2),dict(bevel=4)),
     (gb+P('M176,306 L262,306 L262,350 L176,350Z',u,'#07080a',3)+P('M176,312 h12 v32 h-12Z',ub),dict(bevel=8)),
     (P('M156,322 L150,352 L56,400 L56,406 L176,406 L176,330Z','#c8281c','#3a0805',4)+''.join(L(f'M{150-i*2},{346} L{70+i*20},404','#ffcf6a',4) for i in range(5)),dict(bevel=6)),
     (''.join(wheel(x,R) for x in ws),dict(bevel=5)),(rods,dict(bevel=3,shr=3))]
    return finish(paint(Ls,1000,430,1.),outline=8)
def loco(i): return _im(f'loco{i%12}',lambda:_loco(i%12))
def _car(kind,i):
    ph=2*np.pi*i/4/8; Y=404; col=dict(coach='#8c1c1c',box='#b06a2c',flat='#7a4524')[kind]; g,u=grad([(0,lt(col,.35)),(.4,col),(1,dk(col,.4))]); w=640
    wh=''.join(E(x,Y-30,30,30,'#1a1c22','#07080a',3)+E(x,Y-30,26,26,'#c9d1da','#454b57',2)+E(x,Y-30,21,21,'#2a1414')+''.join(L(f'M{x},{Y-30} L{x+22*np.cos(-ph+k*np.pi/4):.1f},{Y-30+22*np.sin(-ph+k*np.pi/4):.1f}','#c8281c',3.4) for k in range(8))+E(x,Y-30,7,7,BR) for x in(110,186,454,530))
    Ls=[(P('M0,330 H640 V352 H0Z','#1b1d24','#07080a',3),dict(bevel=5)),(wh,dict(bevel=4))]
    if kind=='coach': Ls+=[(g+P('M30,150 H610 V334 H30Z',u,'#2a0505',4)+P('M14,150 Q26,104 90,104 H550 Q614,104 626,150Z','#2a2d38','#07080a',4)+P('M30,236 H610 V250 H30Z','#f2c24c'),dict(bevel=11)),(''.join(P(f'M{56+j*78},168 h54 v54 h-54Z','#ffe9a8','#4a1408',5) for j in range(7)),dict(bevel=3)),(''.join(E(83+j*78,204,14,15,('#e8b48c','#b97a52','#f2c9a2')[j%3],'#6b3a22',2)+P(f'M{66+j*78},196 q17,-24 34,0Z',('#3a2a20','#a8642c','#20202a')[j%3]) for j in(0,2,3,5)),dict(bevel=3))]
    elif kind=='box': Ls+=[(g+P('M30,140 H610 V334 H30Z',u,'#2f1606',4)+P('M22,140 Q320,104 618,140Z','#3a3036','#0c0a0c',4)+''.join(L(f'M{60+j*36},146 V330','#6b3a16',3) for j in range(16)),dict(bevel=10)),(P('M250,156 H390 V330 H250Z',lt(col,.18),'#2f1606',4)+L('M250,156 L390,330 M390,156 L250,330','#6b3a16',7),dict(bevel=5))]
    else: Ls+=[(g+P('M20,306 H620 V338 H20Z',u,'#2f1606',4),dict(bevel=6)),(''.join(cyl((60,294-j*30),(580-j*10,294-j*30),15,15,'#b9875a')+E(60,294-j*30,8,15,'#f0cf9c','#5a3012',2) for j in range(3))+P('M120,206 h10 v104 h-10Z M500,206 h10 v104 h-10Z','#3a404c','#101218',2),dict(bevel=7))]
    return finish(paint(Ls,w,430,1.),outline=8)
def car(kind,i): return _im(f'{kind}{i%4}',lambda:_car(kind,i%4))
def _rock(part,w=1300,h=640,seed=5):
    r=np.random.default_rng(seed); xs=np.linspace(0,w,27); top=70+150*np.abs(np.linspace(-1,1,27))**2.4+r.uniform(-34,34,27); lx=40+26*r.random(8); poly_=[(x,y) for x,y in zip(xs,top)]; poly_[0]=(40,h-60); poly_[-1]=(w-40,h-60); m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.array([(30,h-30)]+poly_[1:-1]+[(w-30,h-30)],np.int32)],255)
    n=330; P0=np.stack([r.uniform(0,w,n),r.uniform(0,h,n)],1); q=np.full((h,w),255,np.uint8)
    for x,y in P0: q[int(y),int(x)]=0
    y_,x_=np.mgrid[0:h,0:w].astype(np.float32); wob=noise(h,w,((26,1),),3)*11; _,lb=cv2.distanceTransformWithLabels(q,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); lb=cv2.remap(lb.astype(np.float32),x_+wob,y_+wob[::-1],cv2.INTER_NEAREST).astype(int); sh=r.uniform(.72,1.16,lb.max()+2); tn=r.random(lb.max()+2)
    s=sh[lb]*(1.12-.42*y_/h); base=np.array([112,112,122],np.float32)+tn[lb][...,None]*np.array([-4,3,16],np.float32); ed=cv2.morphologyEx(lb.astype(np.float32),cv2.MORPH_GRADIENT,np.ones((3,3)))>0; ed=blur(ed.astype(np.float32),1.4); hi=np.roll(ed,(2,2),(0,1)); c=base*s[...,None]*(1+.09*noise(h,w,((2,.5),(7,.6)),7))[...,None]*(1-.75*ed[...,None])+hi[...,None]*34
    # moss + snowy lip
    dtop=y_-np.interp(np.arange(w),xs,top)[None]; ms=np.clip(1-(dtop+noise(h,w,((9,1),),9)*13)/34,0,1)*(dtop>-40); c=c*(1-ms[...,None]*.9)+np.array([58,120,76],np.float32)*(.75+.35*s)[...,None]*ms[...,None]*.9
    cr=[(w*.5+r.uniform(-1,1)*0,-5)]
    for k in range(1,14): cr.append((w*.5+(38 if k%2 else -38)*r.uniform(.5,1.4),h*k/13+3))
    if part!='all': hm=np.zeros((h,w),np.uint8); cv2.fillPoly(hm,[np.array(cr+([(0,h),(0,0)] if part=='l' else [(w,h),(w,0)]),np.int32)],255); m=cv2.bitwise_and(m,hm)
    a=blur(m.astype(np.float32),.8); b=bevel_shade(a/255,20)*.4; c=c*(1+b[...,None]); return finish(np.dstack([np.clip(c,0,255),a]).astype(np.uint8),outline=9)
def rock(part='all'): return _im('rock_'+part,lambda:_rock(part))
def _dyna():
    s=[]
    for j,(x,y) in enumerate(((78,96),(126,84),(174,96),(102,120),(150,120))): s.append((cyl((x,y),(x+4,y+190),25,25,'#d92a1c',sw=4)+E(x,y,25,10,'#f6b49a','#5a0a06',3)+P(f'M{x-25},{y+66} h52 v46 h-52Z','#fbeccb','#5a0a06',2),dict(bevel=11)))
    im=paint([(L('M126,84 Q120,30 170,22 Q214,20 214,52','#e9d9a8',8)+L('M126,84 Q120,30 170,22 Q214,20 214,52','#8a744a',2.4,'stroke-dasharray="6 6"'),dict(bevel=3))]+s+[(P('M50,150 Q128,176 206,150 V170 Q128,196 50,170Z M52,232 Q130,258 208,232 V252 Q130,278 52,252Z','#33251f','#120c0a',3),dict(bevel=5))],260,330,2); return finish(put_text(im,'TNT','fun',62,254,424,'#7a120c'),outline=9)
def _peak(k):
    r=np.random.default_rng(30+k); w,h=520,430; ax,ay=w*(.5+(-.06,.05,0)[k]),20
    def jag(p,q,n,a): t=np.linspace(0,1,n+1); o=np.outer(1-t,p)+np.outer(t,q); o[1:-1]+=r.normal(size=(n-1,2))*[a,a*.4]; return o
    Lf,Rt,Rd=jag((ax,ay),(16,h-20),9,11),jag((ax,ay),(w-16,h-20),9,11),jag((ax,ay),(ax+34,h-8),10,20); pth=lambda q:'M'+' L'.join(f'{x:.0f},{y:.0f}' for x,y in q)+'Z'
    g,u=grad([(0,'#c9b8a6'),(1,'#8d7b6a')]); g2,u2=grad([(0,'#6d6470'),(1,'#4a4048')]); b=[(g+P(pth(np.r_[Lf,Rd[::-1]]),u,'#3a2c28',3),dict(bevel=8)),(g2+P(pth(np.r_[Rt,Rd[::-1]]),u2,'#2a2028',3),dict(bevel=6))]
    s=''
    for i in(2,4,6): p,q=Lf[i],Rd[i+1]; m=p*.45+q*.55+[r.uniform(-20,20),46]; s+=P(pth([p*.7+q*.3,q,m]),'#a4917e')+P(pth([Rd[i],Rt[i]*.55+Rd[i]*.45,Rd[i]*.8+Rt[i]*.2+[14,60]]),'#5a505a')
    b.append((s,dict(bevel=3)))
    def cap(A_,B_,n,fr): q=np.linspace(0,1,2*n+1); lo=np.array([A_[fr]*(1-t)+B_[fr]*t+[0,(34 if j%2 else -12)*r.uniform(.6,1.3)] for j,t in enumerate(q)]); return np.r_[A_[:fr+1],lo[1:-1],B_[fr::-1]]
    b+=[(P(pth(cap(Lf,Rd,3,4)),'#fdfcf8','#c9c2c4',1.5),dict(bevel=7)),(P(pth(cap(Rt,Rd,2,4)),'#b9c3dc','#8f98b4',1.5),dict(bevel=5))]
    return G(b,w,h,7,1.3)
def peak(k): return _im(f'peak{k%3}',lambda:_peak(k%3))
def _wheat():
    s=''; r=np.random.default_rng(3); b=[]
    for i in range(11):
        x0=130+(i-5)*9; x1=130+(i-5)*22+r.uniform(-6,6); y1=54+abs(i-5)*11+r.uniform(-10,10); s=L(f'M{x0},300 Q{x0+(x1-x0)*.3:.0f},180 {x1:.0f},{y1:.0f}','#8a6414',8)+L(f'M{x0},300 Q{x0+(x1-x0)*.3:.0f},180 {x1:.0f},{y1:.0f}','#e0ac34',5)
        for j in range(7):
            for d in(-1,1): s+=E(x1+d*8,y1+j*13,7,11,'#ffd75a','#8a5a10',2,d*28)
        b.append((s+E(x1,y1-10,6,11,'#ffe384','#8a5a10',2),dict(bevel=4,k=.4)))
    return G(b,260,310,5,1.5)
def _elev():
    g,u=grad([(0,'#ff7a58'),(.4,'#c8281c'),(1,'#7e0f0a')],0,0,1,0); return G([(g+P('M60,140 H250 V400 H60Z',u,'#3a0805',4)+P('M46,144 L110,70 H200 L264,144Z','#5a5460','#201c24',4)+P('M112,72 V34 L155,10 L198,34 V72Z',u,'#3a0805',4)+''.join(L(f'M{60+i*19},146 V398','#8a1a12',2) for i in range(10)),dict(bevel=11)),(g+P('M250,270 H350 V400 H250Z',u,'#3a0805',4)+P('M242,274 L300,236 L360,274Z','#5a5460','#201c24',4)+P('M280,320 H322 V400 H280Z','#4a1408','#200804',3),dict(bevel=7)),(P('M84,176 H226 V226 H84Z','#fbeccb','#5a0a06',3)+E(155,46,11,11,'#ffe9a8','#3a0805',3),dict(bevel=3))],370,410,7,1.4)
def _pine():
    b=[(P('M88,270 h24 v44 h-24Z',W_,'#34180a',3),dict(bevel=5))]
    for i,(y,w) in enumerate(((190,92),(130,74),(72,54),(22,34))): b.append((P(f'M100,{y-28} L{100+w},{y+92} Q{100+w*.6:.0f},{y+76} {100+w*.35:.0f},{y+96} Q100,{y+80} {100-w*.35:.0f},{y+96} Q{100-w*.6:.0f},{y+76} {100-w},{y+92}Z',('#1f5a34','#27693e','#2f7a48','#3a8c54')[i],'#0c2a18',3),dict(bevel=9)))
    return G(b,200,322,5,1.3)
def _hammer():
    g,u=grad([(0,'#f2f6fa'),(.4,'#98a4b4'),(1,'#3a4452')]); return G([(cyl((300,150),(690,150),13,17,'#b97a3c',sw=4)+L('M330,144 H660','#e8b678',3,'opacity=".7"'),dict(bevel=7)),(g+P('M236,54 h66 l8,22 v148 l-8,22 h-66 l-8,-22 v-148Z',u,'#1a2028',5)+P('M228,120 h82 v60 h-82Z','#7d8998','#1a2028',3),dict(bevel=13,k=.5))],720,300,8,1.6)
def _spike():
    g,u=grad([(0,'#f4f8fc'),(.4,'#a3afbe'),(1,'#465262')],0,0,1,0); return G([(g+P('M62,64 H108 V330 L85,392 L62,330Z',u,'#1a2028',5),dict(bevel=8,k=.45)),(g+P('M34,36 Q85,8 146,34 L140,66 Q85,78 40,66Z',u,'#1a2028',5),dict(bevel=10,k=.5))],180,404,7,1.6)
def _bed():
    """rail over ties, seen from the side/top. 2000x560"""
    w,h=2000,560; wd=lambda s:__import__('art_props').wood_leaf(w=240,h=520) ; C_=np.zeros((h,w,4),np.float32); r=np.random.default_rng(2)
    gravel=''.join(E(r.uniform(10,1990),r.uniform(300,540),r.uniform(9,24),r.uniform(7,16),('#8b8078','#a3978c','#6f655f','#b7aba0')[i%4],'#3c3430',2) for i in range(620)); pp.sprite4(C_,paint([(P('M0,300 H2000 V560 H0Z','#5e544e'),dict(bevel=0,sh=0)),(gravel,dict(bevel=5,k=.5))],w,h,1),w/2,h/2)
    for i in range(7):
        x=100+i*300; g,u=grad([(0,'#b97a48'),(.5,'#8a5028'),(1,'#5c3214')]); t=g+P(f'M{x-86},232 L{x+86},232 L{x+104},520 L{x-104},520Z',u,'#2a1408',5)+P(f'M{x-104},520 L{x+104},520 L{x+104},548 L{x-104},548Z','#4a2610','#2a1408',4)+''.join(L(f'M{x-70+j*24:.0f},240 Q{x-78+j*26+r.uniform(-8,8):.0f},380 {x-84+j*28:.0f},514','#5c3214',2.4) for j in range(7)); pp.sprite4(C_,paint([(t,dict(bevel=9,k=.4))],w,h,1),w/2,h/2)
    g,u=grad([(0,'#f8fbff'),(.3,'#c4ced8'),(.5,'#6d7886'),(1,'#39414c')]); rl=g+''.join(P(f'M{x-62},352 h124 l10,44 h-144Z','#4a525e','#14181e',4) for x in range(100,2000,300))+P('M-20,340 H2020 V384 H-20Z','#39414c','#0c1014',4)+P('M-20,262 H2020 V304 H-20Z',u,'#0c1014',4)+P('M-20,302 H2020 V346 H-20Z','#59636f','#0c1014',3)+L('M0,272 H2000','#ffffff',6,'opacity=".8"'); pp.sprite4(C_,paint([(rl,dict(bevel=8,k=.35))],w,h,1),w/2,h/2)
    a=C_[...,3:]; return np.dstack([np.clip(C_[...,:3]/np.maximum(a,1)*255,0,255),a]).astype(np.uint8)
def _tools():
    g,u=grad([(0,'#e8eef4'),(.5,'#8792a2'),(1,'#3a4452')]); return G([(cyl((60,250),(430,60),9,11,'#a8703a',sw=3)+g+P('M400,20 Q470,40 500,130 Q452,76 418,82 Q380,70 330,14 Q366,14 400,20Z',u,'#1a2028',4),dict(bevel=7)),(cyl((470,250),(150,90),9,10,'#c08a4e',sw=3)+P('M168,120 L120,134 Q50,110 38,50 Q100,30 146,66Z',u,'#1a2028',4),dict(bevel=8))],520,275,6,1.4)
def _lamp():
    """plain paper lantern that floats: warm light, no ornament"""
    g,u=rgrad([(0,'#fffbe0'),(.35,'#ffdf8a'),(.8,'#f59a3a'),(1,'#c8641e')],.5,.78,.75); im=paint([(g+P('M34,30 Q80,6 126,30 L138,150 Q80,172 22,150Z',u,'#a8561c',2)+L('M57,22 L48,158 M80,18 V163 M103,22 L112,158','#d9823a',1.6,'opacity=".5"')+P('M22,150 Q80,172 138,150 L136,160 Q80,182 24,160Z','#8a4a20'),dict(bevel=10,k=.2))],160,190,1); a=np.pad(im,((60,60),(60,60),(0,0))); al=a[...,3:].astype(np.float32)/255; yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]]; gl=np.clip(1-np.hypot((xx-140)/138,(yy-165)/148),0,1)**2*.8; A2=al[...,0]+gl*(1-al[...,0]); c=(a[...,:3]*al+np.array([90,180,255])*(gl*(1-al[...,0]))[...,None])/np.maximum(A2,1e-3)[...,None]; return np.dstack([np.clip(c,0,255),A2*255]).astype(np.uint8)
def _shape(name,col):
    def f():
        from shapes import poly
        R=[r for r in poly(name,3.) if np.ptp(r[:,0])>25]; q=np.concatenate(R); lo=q.min(0); k=860/np.ptp(q[:,0]); h=int(np.ptp(q[:,1])*k)+40; m=np.zeros((h*2,1800),np.uint8); cv2.fillPoly(m,[np.round(((r-lo)*k+20)*2*16).astype(np.int32) for r in R],255,cv2.LINE_AA,4); a=cv2.resize(m,(900,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255
        c=np.array(hx(col)[::-1],np.float32)*(1+.10*noise(h,900,((5,.5),(16,.7)),4)+.55*bevel_shade(a,14))[...,None]; return finish(np.dstack([np.clip(c,0,255),a*255]).astype(np.uint8),outline=8)
    return f
def _cal(m):
    def f():
        w,h=420,470; g,u=grad([(0,'#fffdf6'),(1,'#eadfc6')]); gr,ur=grad([(0,'#f2503a'),(1,'#b01c12')]); big=m.startswith('JUL')
        im=paint([(g+P('M20,40 H400 V450 H20Z',u,'#6b5a3c',4),dict(bevel=6)),(gr+P('M20,40 H400 V150 H20Z',ur,'#5a0a06',4)+''.join(E(x,40,12,18,'#dfe6ee','#252c38',4) for x in(90,170,250,330)),dict(bevel=6))],w,h,1.5)
        im=put_text(im,m.split()[0],'mont',104,315,146,'#ffffff'); return finish(put_text(im,m.split()[1],'mont',330 if not big else 380,315,452,'#c8281c' if big else '#2a3558'),outline=9)
    return f
def _badge(k):
    def f():
        w,h=560,740; c=('#d9281c','#8a120c') if k==0 else ('#f2b51e','#a86a08'); g,u=grad([(0,'#ffffff'),(1,'#dfe5f0')]); g2,u2=grad([(0,c[0]),(1,c[1])]); g3,u3=grad([(0,'#bfe0f6'),(1,'#5f9fd0')])
        im=paint([(P('M244,-10 H316 V70 H244Z',c[1],'#1a1010',3)+P('M236,44 H324 V92 H236Z','#aab4c2','#252c38',4),dict(bevel=6)),(g+P('M30,110 Q30,82 58,82 H502 Q530,82 530,110 V700 Q530,726 502,726 H58 Q30,726 30,700Z',u,'#1c2540',5),dict(bevel=8)),(g2+P('M30,110 Q30,82 58,82 H502 Q530,82 530,110 V196 H30Z',u2,'#1c2540',4)+P('M226,100 H334 V118 H226Z','#1c2540'),dict(bevel=5)),(g3+P('M70,222 H490 V528 H70Z',u3,'#1c2540',5),dict(bevel=5))],w,h,1.4)
        im=put_text(im,'JOB TITLE','mont',58,w*.7,222,'#ffffff')
        if k==0: im=put_text(im,'SURVIVE','fun',138,w*.7,875,'#c8281c')
        else: im=put_text(put_text(im,'RULE','fun',118,w*.7,826,'#a86a08'),'THE WORLD','fun',92,w*.7,936,'#1c2540')
        return finish(im,outline=9)
    return f
def _scale(part):
    g,u=grad([(0,'#fff0a8'),(.45,'#e8b236'),(1,'#93600e')],0,0,1,.3)
    if part=='stand': return G([(g+P('M150,560 Q160,520 230,510 L238,90 H262 L270,510 Q340,520 350,560 Q350,584 330,584 H170 Q150,584 150,560Z',u,'#5a3a08',5),dict(bevel=10)),(E(250,72,30,30,u,'#5a3a08',5),dict(bevel=12))],500,600,8,1.3)
    if part=='beam': return G([(g+P('M20,60 Q200,30 400,44 Q600,30 780,60 L780,76 Q600,60 400,86 Q200,60 20,76Z',u,'#5a3a08',5)+E(400,64,22,22,'#c8281c','#5a3a08',5)+E(26,68,15,15,u,'#5a3a08',4)+E(774,68,15,15,u,'#5a3a08',4),dict(bevel=8))],800,130,7,1.3)
    return G([(L('M200,10 L40,200 M200,10 L360,200 M200,10 L200,196','#7a4d0c',6),dict(bevel=2)),(g+P('M20,196 H380 Q360,268 200,272 Q40,268 20,196Z',u,'#5a3a08',5),dict(bevel=12))],400,284,7,1.3)
def _tent():
    g,u=grad([(0,'#fbf0d4'),(1,'#cdb88c')]); return G([(g+P('M150,20 L20,220 H280Z',u,'#5a4628',5)+P('M150,20 L280,220 L330,196 L206,12Z','#b8a274','#5a4628',4)+P('M150,70 L112,220 H188Z','#3a2c20','#201408',3)+L('M150,20 V4','#7a4524',7),dict(bevel=8))],350,232,6,1.4)
def icon(n,o=8):
    def f():
        import glob; im=cv2.imread(glob.glob(f'{FL}{n}/3D/*.png')[0],-1); im=cv2.resize(im,(420,420),interpolation=cv2.INTER_CUBIC); return finish(im,outline=o)
    return f
MK=dict(sold=_sold,jaw=_jaw,dyna=_dyna,wheat=_wheat,elev=_elev,pine=_pine,hammer=_hammer,spike=_spike,bed=_bed,tools=_tools,lamp=_lamp,tent=_tent,harp=lambda:G([(harp_svg(),dict(bevel=8,k=.4))],470,510,9,1.4),
  bna=_shape('bna_1812','#e2301f'),cake=icon('Birthday cake'),moose=icon('Moose'),bag=icon('Money bag'),drops=icon('Sweat droplets',0),clover=icon('Shamrock'),stand=lambda:_scale('stand'),beam=lambda:_scale('beam'),pan=lambda:_scale('pan'),
  badge0=_badge(0),badge1=_badge(1),cal0=_cal('MAR 30'),cal1=_cal('APR 14'),cal2=_cal('MAY 9'),cal3=_cal('JUN 21'),cal4=_cal('JUL 1'),beaver=icon('Beaver'))
def img(n): return _im(n,MK[n])
@lru_cache(8)
def puff(k):
    r=np.random.default_rng(k); n=180; y,x=np.mgrid[0:n,0:n].astype(np.float32); d=np.zeros((n,n),np.float32); z=np.zeros((n,n),np.float32)
    for i in range(12): a=r.uniform(0,6.28); q=r.uniform(0,38); cx,cy,R_=90+q*np.cos(a),90+q*np.sin(a),r.uniform(26,46); h=np.maximum(0,1-((x-cx)**2+(y-cy)**2)/R_**2); z=np.maximum(z,h**.5*R_); d=np.maximum(d,np.clip(h*4,0,1))
    z=blur(z,2.5).astype(np.float32); gx,gy=cv2.Sobel(z,cv2.CV_32F,1,0)/8,cv2.Sobel(z,cv2.CV_32F,0,1)/8; s=np.clip(.82-.0+(-gx*-.55-gy*-.83)*.22,.45,1.06)[...,None]; c=np.array([242,244,250],np.float32)*s; return np.dstack([np.clip(c,0,255),blur(d.astype(np.float32),3)*235]).astype(np.uint8)
# ------------------------------------------------------------ extra country shapes for tint / slab
NEW=('s4_alaska','s4_can67','s4_west','s4_p0','s4_p1','s4_p2','s4_p3')
def geo():
    import shapes
    if NEW[0] not in shapes.NAMES: shapes.NAMES=shapes.NAMES+NEW
    if os.path.exists(C+'s4.ok'): return
    import shapely as S; from shapely.geometry import Polygon,LineString,box; from shapely.ops import unary_union
    def G_(n):
        o=None
        rs=shapes.poly(n,.7,0); A_=[Polygon(r).buffer(0) for r in rs if shapes._shoe(r)>0]; B=[Polygon(r).buffer(0) for r in rs if shapes._shoe(r)<0]; return unary_union(A_).difference(unary_union(B))
    can,usa,l48,bna=[G_(n) for n in('canada','usa','usa_lower48','bna_1812')]
    r=np.random.default_rng(8)
    def cut(pts,amp=42,n=26):
        p=np.array([ll2w(*q) for q in pts],float); u=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; q=np.linspace(0,u[-1],n); o=np.stack([np.interp(q,u,p[:,0]),np.interp(q,u,p[:,1])],1); o[:,0]+=np.where(np.arange(n)%2,1,-1)*amp*r.uniform(.3,1.2,n); return o
    cs=[cut([(-134,72),(-127,65),(-121,58),(-117,52),(-114.6,47)]),cut([(-108,76),(-102,68),(-97,60),(-95,53),(-94.2,46)]),cut([(-82,64),(-80.5,56),(-79.6,51),(-79.2,46),(-79.6,41)])]
    left=[S.make_valid(Polygon([(-7000,-6000),(c[0][0],-6000)]+[tuple(x) for x in c]+[(c[-1][0],6000),(-7000,6000)])) for c in cs]
    p=[can.intersection(left[0]),can.intersection(left[1]).difference(left[0]),can.intersection(left[2]).difference(left[1]),can.difference(left[2]).difference(left[1])]
    nf=S.Point(*ll2w(-56.2,48.7)).buffer(420); pei=S.Point(*ll2w(-63.2,46.35)).buffer(60)
    can67=bna.difference(nf); q=can67.intersection(pei); can67=can67.difference(unary_union([g for g in S.get_parts(q) if g.geom_type=='Polygon' and g.area<9000 and g.area>2500]) if not q.is_empty else q)
    ed=Polygon([ll2w(*q) for q in((-95.1,47),(-95.1,53),(-90,57),(-88,60),(-95,66),(-102,70),(-128,72),(-145,71),(-145,45))]); west=can.intersection(ed)
    g=dict(zip(NEW,[usa.difference(l48.buffer(3)),can67,west]+p))
    def rings(x,a=0):
        o=[]
        for q in S.get_parts(x):
            if q.geom_type!='Polygon': continue
            for j,b in enumerate([q.exterior,*q.interiors]):
                c=np.asarray(b.coords)[:-1]; A_=shapes._shoe(c)
                if len(c)>=3 and abs(A_)>=a: o.append((abs(A_),c if (A_>0)==(j==0) else c[::-1]))
        return [c for _,c in sorted(o,key=lambda z:-z[0])]
    for k,x in g.items():
        for t in shapes.TOLS: rs=[np.asarray(q,np.float32) for q in rings(S.simplify(x,t),1.)]; np.savez(f'{C}shp_{k}_{t:g}.npz',p=np.concatenate(rs),i=np.cumsum([len(q) for q in rs])[:-1])
        for pl in PLATES:
            w,h=plate_size(pl); x0,y0,x1,y1,kk=PLATES[pl]; rs=rings(x.intersection(box(x0-20,y0-20,x1+20,y1+20))); m=np.zeros((h*2,w*2),np.uint8)
            if rs: cv2.fillPoly(m,[np.round(((q-(x0,y0))/kk*2-.5)*16).astype(np.int32) for q in rs],255,cv2.LINE_AA,4)
            np.save(f'{C}mask_{pl}_{k}.npy',cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA))
    np.savez(C+'s4_cuts.npz',a=cs[0],b=cs[1],c=cs[2]); open(C+'s4.ok','w').write('1')
if __name__=='__main__':
    import time; t0=time.time(); geo(); print('geo',time.time()-t0,flush=True)
    for k in('union','fenian'): bank(k)
    for i in range(12): boat(i); loco(i)
    for k in('coach','box','flat'): [car(k,i) for i in range(4)]
    for k in'l','r','all': rock(k)
    for k in range(3): peak(k)
    for k in MK: img(k)
    print('art',time.time()-t0)
    S_=[bank('union')[3],bank('fenian')[3],boat(2),loco(1),car('coach',0),car('box',0),car('flat',0),rock(),rock('l'),peak(0),peak(1),peak(2),puff(1)]+[img(k) for k in MK]; o=[]
    for im in S_:
        c=np.full((250,320,3),(110,150,120),np.uint8); s=min(230/im.shape[0],306/im.shape[1]); sprite(c,im,160,125,im.shape[0]*s); o.append(c)
    o+=[np.zeros_like(o[0])]*(-len(o)%7); cv2.imwrite(ROOT+'/work/s4_art.jpg',np.vstack([np.hstack(o[i:i+7]) for i in range(0,len(o),7)]))
