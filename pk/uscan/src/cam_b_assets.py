"""Extra pieces for film_b (Camera layer): thirteen-colonies mask, walled town sticker, waving flag on a pole."""
import os,json,numpy as np,cv2
from functools import lru_cache
from core import *
from artkit import paint,finish,P,L,E,grad,dk,lt
CA=ROOT+'/work/cache'; AS=ROOT+'/assets'
STATES=['Maine','New Hampshire','Vermont','Massachusetts','Rhode Island','Connecticut','New York','New Jersey','Pennsylvania','Delaware','Maryland','Virginia','West Virginia','North Carolina','South Carolina','Georgia','District of Columbia']
def _colonies():
    fn=[f'{CA}/mask_{p}_colonies.npy' for p in PLATES]
    if all(map(os.path.exists,fn)): return
    from shapely.geometry import shape; from shapely.ops import unary_union
    F=[f for f in json.load(open(ROOT+'/data/ne_10m_admin_1_states_provinces.json'))['features'] if f['properties']['admin']=='United States of America' and f['properties']['name'] in STATES]
    print(len(F),'states'); g=unary_union([shape(f['geometry']).buffer(.004) for f in F]); G=list(g.geoms) if g.geom_type=='MultiPolygon' else [g]
    from shapes import mask
    for p,f in zip(PLATES,fn):
        w,h=plate_size(p); q=np.zeros((h,w),np.uint8); R_=[]
        for a in G:
            for r in [a.exterior,*a.interiors]:
                c=np.asarray(r.coords); x,y=ll2w(c[:,0],c[:,1]); u,v=w2plate(p,x,y); R_.append(np.round((np.stack([u,v],1)-.5)*16).astype(np.int32))
        cv2.fillPoly(q,R_,255,cv2.LINE_AA,4); q=cv2.min(q,cv2.subtract(np.asarray(mask(p,'land')),np.asarray(mask(p,'lakes')))); q=cv2.min(q,255-np.asarray(mask(p,'bna_1812'))); np.save(f+'.t.npy',q); os.replace(f+'.t.npy',f)
def _flag(x,y,s,w=74):
    """old British union flag, pole foot at x,y"""
    h=w*.6; t=f'translate({x},{y-s}) skewY(-5)'
    f=f'<g transform="{t}">'+P(f'M0,0 h{w} v{h} h{-w}Z','#22408f','#12204a',3)+L(f'M0,0 L{w},{h} M0,{h} L{w},0','#fff',8)+L(f'M{w/2},0 V{h} M0,{h/2} H{w}','#fff',16)+L(f'M{w/2},0 V{h} M0,{h/2} H{w}','#d3202c',9)+'</g>'
    return L(f'M{x},{y} V{y-s-10}','#4a3018',9)+L(f'M{x-1},{y} V{y-s-10}','#b98a4e',4)+f+E(x,y-s-12,6,6,'#ffd45a','#6b4a10',2)
def _house(x,y,w,h,wall,roof,snow,lit,ch=True):
    o='#3a2a20'; rh=w*.62; g,u=grad([(0,lt(wall,.35)),(1,dk(wall,.18))]); r,v=grad([(0,lt(roof,.25)),(1,dk(roof,.25))]); s=g+r
    if ch: s+=P(f'M{x+w*.68},{y-h-rh*.2} v{-rh*.62} h{w*.16} v{rh*.7}Z','#a8604a',o,3)
    s+=P(f'M{x},{y} v{-h} h{w} v{h}Z',u,o,3.5)+P(f'M{x-w*.09},{y-h+3} L{x+w*.2},{y-h-rh} H{x+w*.8} L{x+w*1.09},{y-h+3}Z',v,o,3.5)
    if snow: s+=P(f'M{x-w*.02},{y-h-rh*.28} L{x+w*.2},{y-h-rh-3} H{x+w*.8} L{x+w*1.02},{y-h-rh*.28} q{-w*.1},{rh*.2} {-w*.2},0 q{-w*.13},{rh*.26} {-w*.27},0 q{-w*.14},{rh*.18} {-w*.27},0 q{-w*.14},{rh*.24} {-w*.3},0Z','#f7fbff','#9db4cf',2)
    n=max(1,int(w//34))
    for j in range(max(1,int(h//44))):
        for i in range(n): wx=x+w*(i+.5)/n; wy=y-h+14+j*42; s+=P(f'M{wx-8},{wy+24} v-22 q8,-7 16,0 v22Z','#ffd65a' if lit else '#33445c',o if not lit else '#7a4a10',2.5)+L(f'M{wx},{wy-2} v26',o,1.6)
    return s
def _town(lit):
    snow=lit; H=dict; out=[]
    rock,ru=grad([(0,'#a89a88'),(.45,'#7d7062'),(1,'#4d443c')]) if not snow else grad([(0,'#b9c4d6'),(.45,'#77819a'),(1,'#3f4862')])
    out.append((rock+P('M40,560 L70,470 L120,430 H780 L835,475 L862,560 L820,600 L760,590 L700,618 L600,602 L520,625 L420,604 L330,622 L230,600 L150,612 L80,595Z',ru,'#352c26',4)+L('M150,480 l-20,60 M260,470 l10,80 M380,480 l-14,70 M520,475 l16,90 M650,480 l-10,70 M740,470 l18,60','#3c332c',4,'opacity=".45"'),H(bevel=16,k=.5,sh=.3)))
    st='#8fa0b5' if not snow else '#7f93b4'
    out.append((_house(120,440,92,92,'#e9d7b2','#7d8896',snow,lit)+_house(690,440,96,86,'#dccaa4','#a2543c',snow,lit)+_house(590,425,86,118,'#efe0bf','#6f7f92',snow,lit),H(bevel=7,sh=.4)))
    # cathedral
    g,u=grad([(0,'#dfe6ee'),(1,'#7f91a6')]); sp=P('M418,190 L452,20 L486,190Z',u,'#2f3b4a',4)+L('M452,20 V-6 M441,6 h22','#e8b93a',6)+P('M424,300 V188 h56 V300Z','#e6d6b4','#3a2a20',4)+P('M438,250 v-34 q14,-16 28,0 v34Z','#ffd65a' if lit else '#33445c','#3a2a20',3)
    if snow: sp+=P('M433,120 L452,22 L471,120 q-9,10 -19,2 q-10,8 -19,-2Z','#f7fbff','#9db4cf',2)
    out.append((g+f'<g transform="translate(0,24)">{sp}</g>'+_house(382,440,150,112,'#ead9b4',st,snow,lit,False),H(bevel=8,sh=.45)))
    out.append((_house(230,445,104,112,'#f0dfbb','#a2543c',snow,lit)+_house(520,450,84,74,'#e2cda2','#a2543c',snow,lit)+_house(316,452,72,72,'#d9c49a','#6f7f92',snow,lit),H(bevel=7,sh=.45)))
    out.append((_flag(168,350,170,96),H(bevel=3,sh=.3)))
    # wall with towers and gate
    w,wu=grad([(0,'#d8cbb4'),(1,'#93836d')]) if not snow else grad([(0,'#aeb9cf'),(1,'#5f6a86')]); x0,x1,y=70,832,430; cr=''.join(f'h22 v-22 h26 v22 ' for _ in range(15)); d=f'M{x0},{y+92} V{y} {cr} H{x1} V{y+92}Z'
    s=w+P(d,wu,'#3a2c20',4)+''.join(L(f'M{x0+8+(18 if j%2 else 0)+i*52},{y+20+j*20} h34','#5d4e3e' if not snow else '#4a546e',2.2,'opacity=".6"') for j in range(4) for i in range(14))
    for tx in(50,380,480,790): s+=P(f'M{tx},{y+100} V{y-34} h-7 v-26 h16 v12 h12 v-12 h16 v12 h12 v-12 h16 v26 h-7 V{y+100}Z',wu,'#3a2c20',4)
    s+=P(f'M440,{y+94} V{y+42} q26,-34 52,0 V{y+94}Z','#ffb63c' if lit else '#4a2f1a','#2c1c10',4)+L(f'M453,{y+34} V{y+92} M466,{y+28} V{y+92} M479,{y+34} V{y+92}','#2c1c10',3)
    if snow: s+=''.join(E(x,y+100+(i%3)*5,46,13,'#f4f9ff') for i,x in enumerate(range(90,840,68)))+''.join(P(f'M{tx-8},{y-58} q30,-12 72,0 l0,8 q-36,8 -72,0Z','#f8fcff') for tx in(50,380,480,790))
    out.append((s,H(bevel=9,k=.42,sh=.5)))
    return finish(paint(out,900,640,1.1),outline=10)
def _village():
    H=dict; o=[]
    rk,ru=grad([(0,'#b9a077'),(1,'#6f5a3c')]); o.append((rk+P('M40,470 q60,-44 180,-40 H640 q130,0 180,44 q-20,52 -150,46 q-90,34 -210,12 q-140,28 -240,4 q-160,12 -200,-66Z',ru,'#43331f',4),H(bevel=14,k=.45,sh=.3)))
    o.append((_house(120,440,104,96,'#e9d7b2','#a2543c',0,0)+_house(610,440,110,90,'#efe0bf','#7d8896',0,0)+_house(500,425,84,108,'#dccaa4','#a2543c',0,0),H(bevel=7,sh=.4)))
    g,u=grad([(0,'#dfe6ee'),(1,'#7f91a6')]); o.append((g+P('M352,250 L386,90 L420,250Z',u,'#2f3b4a',4)+L('M386,92 V64 M375,76 h22','#e8b93a',6)+P('M358,440 V246 h56 V440Z','#e6d6b4','#3a2a20',4)+P('M372,320 v-34 q14,-16 28,0 v34Z','#33445c','#3a2a20',3)+_house(300,452,150,92,'#ead9b4','#7d8896',0,0,False),H(bevel=8,sh=.45)))
    o.append((_house(222,458,82,66,'#e2cda2','#7d8896',0,0)+_house(456,462,92,64,'#f0dfbb','#a2543c',0,0)+_house(690,462,74,56,'#e2cda2','#a2543c',0,0),H(bevel=7,sh=.45)))
    o.append((''.join(P(f'M{x},{478+(i%2)*3} v-34 l9,-14 l9,14 v34Z','#a87844','#4a3018',3) for i,x in enumerate(range(80,780,21))),H(bevel=4,sh=.4)))
    return finish(paint(o,860,560,1.0),outline=10)
@lru_cache(None)
def village():
    f=f'{AS}/cam_village.png'
    if not os.path.exists(f): cv2.imwrite(f,_village())
    return cv2.imread(f,-1)
@lru_cache(None)
def town(lit=False):
    f=f'{AS}/cam_town_{int(lit)}.png'
    if not os.path.exists(f): cv2.imwrite(f,_town(lit))
    return cv2.imread(f,-1)
@lru_cache(None)
def _cloth():
    im=cv2.imread(f'{AS}/flag_usa1812_n.png',-1); im=im[170:1170,60:1480]; return cv2.resize(im,(568,400),interpolation=cv2.INTER_AREA)
def pole_flag(t,grey=0.):
    """BGRA waving flag on a pole, foot of the pole at (.115,1-pad); premade each frame"""
    c=_cloth(); W_,H_=700,900; x=np.arange(W_,dtype=np.float32)[None]; y=np.arange(H_,dtype=np.float32)[:,None]; u=(x-66)/568; am=np.clip(u,0,1)**.8
    ph=u*7.5-t*8.5; mx=(66+0*x+ (x-66)*1.0-66)+6*np.sin(ph)*am; my=(y-60)-(24*np.sin(ph)+9*np.sin(ph*1.9+1))*am-26*u*u
    f=cv2.remap(c,np.broadcast_to(mx,(H_,W_)).astype(np.float32),np.broadcast_to(my,(H_,W_)).astype(np.float32),cv2.INTER_LINEAR,borderValue=(0,0,0,0)).astype(np.float32)
    f[...,:3]*=np.clip(1+.24*np.cos(ph)*am,0,1.3)[...,None]; im=np.clip(f,0,255).astype(np.uint8)
    for w,cc in((22,(24,38,60)),(15,(58,104,160)),(5,(130,190,235))): cv2.line(im,(56-(w==5)*3,40),(56-(w==5)*3,870),(*cc,255),w,cv2.LINE_AA)
    cv2.circle(im,(56,32),20,(20,60,110,255),-1,cv2.LINE_AA); cv2.circle(im,(56,32),16,(60,200,255,255),-1,cv2.LINE_AA); cv2.circle(im,(51,27),5,(210,245,255,255),-1,cv2.LINE_AA)
    return finish(im,outline=9)
POLE=((56+40)/(700+80),(870+40)/(900+80))
if __name__=='__main__':
    _colonies(); a=town(); b=town(True); c=pole_flag(1.); h=700; q=np.full((h,2400,3),(130,170,200),np.uint8); q[:,820:1640]=(60,30,20); x=0
    for i in(a,b,c): sprite(q,i,x+410,350,650); x+=820
    cv2.imwrite('/tmp/t.jpg',cv2.resize(q,None,fx=.6,fy=.6)); m=np.load(CA+'/mask_full_colonies.npy'); cv2.imwrite('/tmp/m.jpg',m[2600:4400:2,4500:6200:2])
